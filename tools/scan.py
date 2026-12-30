#!/usr/bin/env python3
"""Read a website the way a careful person would, and save what's there as facts.

    python3 scan.py FOLDER https://example.com            your business: findings/02-scan.md
    python3 scan.py FOLDER https://rival.com --rival      a competitor:  findings/10-scan-rival.com.md

It opens up to 40 public pages (6 for a rival), one at a time, and only where robots.txt allows it.
It never fills in a form or signs in. Standard library only.
"""
import collections
import datetime
import html
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

import robots_check

AGENT = "Mozilla/5.0 (compatible; MarketingReportGuide)"
SECONDS = 50  # some AI apps stop a command that runs for much longer
AI_BOTS = ("OAI-SearchBot", "GPTBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Bingbot", "Googlebot")
# (what it is, group, how it shows in the page's code)
TAGS = (("Google Analytics", "analytics", r"\bG-[A-Z0-9]{8,12}\b|google-analytics\.com|\bUA-\d{4,}-\d+\b"),
        ("Google Tag Manager", "analytics", r"\bGTM-[A-Z0-9]{4,9}\b"), ("Google Ads", "ads", r"\bAW-\d{8,12}\b|googleadservices\.com"),
        ("Meta Pixel", "ads", r"connect\.facebook\.net[^\"']*fbevents|\bfbq\("), ("LinkedIn Insight", "ads", r"snap\.licdn\.com|_linkedin_partner_id|insight\.min\.js"),
        ("Microsoft Ads", "ads", r"bat\.bing\.com"), ("TikTok Pixel", "ads", r"analytics\.tiktok\.com"), ("Pinterest Tag", "ads", r"s\.pinimg\.com/ct|\bpintrk\("),
        ("Microsoft Clarity", "analytics", r"clarity\.ms"), ("Hotjar", "analytics", r"static\.hotjar\.com|\bhotjar\b"),
        ("Matomo", "analytics", r"matomo\.(?:js|php)"), ("Plausible", "analytics", r"plausible\.io/js"),
        ("HubSpot", "email", r"js\.hs-scripts\.com|hs-scripts|js\.hsforms\.net"), ("Klaviyo", "email", r"static\.klaviyo\.com|klaviyo\.js"),
        ("Mailchimp", "email", r"list-manage\.com|chimpstatic\.com"), ("Call tracking", "calls", r"callrail|calltrk|cdn\.calltracking"))
SOCIAL = r"https?://(?:[a-z]+\.)?(?:facebook|instagram|linkedin|youtube|tiktok|pinterest|x|twitter)\.com/[^\s\"'<>?#]+"


def fetch(url, limit=3_000_000):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,application/xml;q=0.9,*/*;q=0.8"})
    with urllib.request.urlopen(request, timeout=20) as answer:
        body = answer.read(limit)
        return answer.geturl(), body.decode(answer.headers.get_content_charset() or "utf-8", "replace")


def host(url):
    return re.sub(r"^www\.", "", urllib.parse.urlsplit(url).netloc.lower())


def clean(text, most=160):
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text or ""))).replace("|", "/").strip()
    return text if len(text) <= most else text[:most].rsplit(" ", 1)[0] + "..."


def attribute(tag, name):
    found = re.search(rf"\b{name}\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s>]+)", tag, re.I)
    return found.group(1).strip("\"'") if found else ""


def look(url, code):
    """What one page shows."""
    body = re.sub(r"(?is)<(script|style|noscript|svg|template)\b.*?</\1>|<!--.*?-->", " ", code)
    metas = {(attribute(t, "name") or attribute(t, "property")).lower(): attribute(t, "content") for t in re.findall(r"(?is)<meta\b[^>]*>", code)}
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", code)
    images = re.findall(r"(?is)<img\b[^>]*>", body)
    words = clean(re.sub(r"(?is)<(?:nav|header|footer)\b.*?</(?:nav|header|footer)>", " ", body), 10 ** 7)
    return {"url": url, "title": clean(title.group(1) if title else ""), "description": clean(metas.get("description", "")),
            "h1": [clean(x, 100) for x in re.findall(r"(?is)<h1\b[^>]*>(.*?)</h1>", body) if clean(x)], "words": len(words.split()), "text": words,
            "noindex": "noindex" in metas.get("robots", "").lower(), "images": len(images),
            "no_alt": sum(not re.search(r"\balt\s*=", t, re.I) for t in images), "forms": len(re.findall(r"(?i)<form\b|hbspt\.forms\.create", code)),
            "links": [urllib.parse.urljoin(url, html.unescape(x)).split("#")[0] for x in re.findall(r"(?i)<a\b[^>]*?href=[\"']([^\"']+)", body)],
            "phones": set(re.findall(r"(?i)href=[\"']tel:([^\"']+)", code)), "emails": {x.lower() for x in re.findall(r"(?i)href=[\"']mailto:([^\"'?]+)", code)},
            "social": {x.rstrip("/") for x in re.findall(SOCIAL, body) if not re.search(r"/(?:share|sharer|intent|dialog)\b", x)},
            "address": {clean(" ".join(x), 120) for x in re.findall(r"\"streetAddress\"\s*:\s*\"([^\"]+)\"(?:[^{}]*?\"addressLocality\"\s*:\s*\"([^\"]+)\")?", code)},
            "types": set(re.findall(r"\"@type\"\s*:\s*\"([A-Za-z]+)\"", code)), "tags": {name: re.search(how, code) for name, _, how in TAGS if re.search(how, code)}}


def sitemap(start, allowed):
    """Every address in the site's own list, with the newest date in it."""
    queue, pages, dates, seen = list(start), [], [], set()
    while queue and len(seen) < 25:
        one = queue.pop(0)
        if one in seen or not allowed(one):
            continue
        seen.add(one)
        try:
            _, xml = fetch(one)
        except (urllib.error.URLError, OSError, ValueError):
            continue
        found = [html.unescape(x.strip()) for x in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</loc>", xml, re.S)]
        dates += re.findall(r"<lastmod>\s*(\d{4}-\d\d-\d\d)", xml)
        if "<sitemapindex" in xml:
            queue += found
        else:
            pages += found
    return list(dict.fromkeys(pages)), max(dates, default="")


def scan(site, most, moved=False):
    site = site if re.match(r"https?://", site) else "https://" + site
    began, site_host = time.time(), host(site)
    rules = urllib.robotparser.RobotFileParser()
    root = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(site))
    robots, trouble = robots_check.fetch(root)  # the same question robots_check.py asks, so both get the same answer
    if robots is None:
        raise OSError(f"{trouble}, so it isn't known whether tools may open this site, and nothing on it was opened")
    rules.parse(robots.splitlines())

    def allowed(url):
        part = urllib.parse.urlsplit(url)
        path = (part.path or "/") + (f"?{part.query}" if part.query else "")
        return all(robots_check.allowed(robots, path, name) for name in ("*", "Claude-User", "MarketingReportGuide"))
    if not allowed(site):
        raise OSError("robots.txt doesn't let tools open this site")
    wait = min(float(rules.crawl_delay("*") or 0.3), 10)
    listed, newest = sitemap(rules.site_maps() or [root + "/sitemap.xml", root + "/sitemap_index.xml"], allowed)
    queue, seen, pages, broken = [site], set(), [], []
    skip = re.compile(r"\.(?:pdf|jpe?g|png|gif|webp|svg|zip|mp4|docx?|xlsx?)$|/(?:cart|checkout|my-account|wp-admin|wp-login|login|account|feed|tag|author)\b|[?&](?:add-to-cart|replytocom)=", re.I)
    while queue and len(pages) < most and time.time() - began < SECONDS:
        url = queue.pop(0)
        key = re.sub(r"^https?://(?:www\.)?", "", url).rstrip("/")
        if key in seen or host(url) != site_host or skip.search(url) or not allowed(url):
            continue
        seen.add(key)
        try:
            final, code = fetch(url)
        except urllib.error.HTTPError as error:
            if not pages:
                raise OSError(f"the home page answered {error.code}")
            broken.append(f"{url} ({error.code})")
            continue
        except (urllib.error.URLError, OSError, ValueError) as error:
            if not pages:
                raise OSError(f"the home page couldn't be opened: {error}")
            continue
        if not pages:
            if host(final) != site_host:  # it forwards to another address, which has its own robots.txt
                if moved:
                    raise OSError("the address keeps forwarding to another one")
                return scan(final, most, True)
        page = look(final, code)
        pages.append(page)
        # What the menu links to matters most. Then the rest of the site's own list, a few from each part.
        if len(pages) == 1:
            parts = collections.defaultdict(list)
            for x in listed:
                parts[urllib.parse.urlsplit(x).path.strip("/").split("/")[0] if urllib.parse.urlsplit(x).path.strip("/").count("/") else ""].append(x)
            turns = [x for group in zip(*[iter(sorted(parts.values(), key=len))]) for x in group]
            mixed = [group[i] for i in range(max(map(len, turns), default=0)) for group in turns if i < len(group)]
            queue += page["links"] + mixed
        elif not listed:
            queue += page["links"]
        time.sleep(wait)
    if not pages:
        raise OSError("no page of it could be opened")
    return pages, listed, newest, broken, robots, rules


def facts(site, most):
    """The rows to save: (what it showed, link, what was counted)."""
    pages, listed, newest, broken, robots, rules = scan(site, most)
    home, count = pages[0]["url"], f"{len(pages)} pages opened"
    rows, found = [], []

    def row(text, link=home, counted=count):
        rows.append((clean(text, 900), link, counted))
        return len(rows)
    row(f"The site's own list (sitemap) has {len(listed)} pages" + (f", newest change {newest}" if newest else "") if listed else "No sitemap was found at the usual addresses")
    tags = {}
    for p in pages:
        for name, hit in p["tags"].items():
            tags.setdefault(name, hit.group(0) if re.match(r"(?:G|GTM|AW|UA)-", hit.group(0)) else "")
    groups = {name: group for name, group, _ in TAGS}
    for group, label in (("analytics", "Visitor counting"), ("ads", "Ad tracking"), ("email", "Email or customer system"), ("calls", "Call tracking")):
        mine = [n + (f" ({i})" if i else "") for n, i in tags.items() if groups[n] == group]
        if mine:
            found.append(f"{group} F{{{row(label + ' code is on the site: ' + ', '.join(mine) + '. This shows it is installed, not that it works' + (' or that ads are running' if group == 'ads' else ''), counted='page code of ' + count)}}}")
    if not tags:
        row("No common analytics, ad or email code was found in the page code. A tag loaded later, or through a consent banner, wouldn't show", counted="page code of " + count)
    types = sorted(set().union(*(p["types"] for p in pages)))
    if types:
        found.append(f"schema F{{{row('Structured data is in the page code, of these types: ' + ', '.join(types[:20]), counted='page code of ' + count)}}}")
    else:
        row("No structured data (JSON-LD) was found in the page code", counted="page code of " + count)
    shut = [b for b in AI_BOTS if not rules.can_fetch(b, home)] if robots else []
    row("robots.txt keeps these out of the home page: " + ", ".join(shut) if shut else "robots.txt lets search engines and AI assistants open the home page" if robots else "There is no robots.txt, so nothing is blocked",
        urllib.parse.urljoin(home, "/robots.txt"), f"{len(AI_BOTS)} bots checked")
    names = lambda some: ", ".join(urllib.parse.urlsplit(p["url"]).path or "/" for p in some[:8]) + (f" and {len(some) - 8} more" if len(some) > 8 else "")
    for some, what in (([p for p in pages if not p["title"]], "no title"), ([p for p in pages if not p["description"]], "no description for search results"),
                       ([p for p in pages if not p["h1"]], "no main heading (H1)"), ([p for p in pages if len(p["h1"]) > 1], "more than one main heading (H1)"),
                       ([p for p in pages if p["noindex"]], "a noindex tag, so search engines leave them out"), ([p for p in pages if p["words"] < 150], "under 150 words of their own in the page code")):
        if some:
            row(f"{len(some)} of {len(pages)} pages have {what}: {names(some)}")
    same = [t for t, n in collections.Counter(p["title"] for p in pages if p["title"]).items() if n > 1]
    if same:
        row(f"{len(same)} titles are used on more than one page: " + "; ".join(same[:4]))
    if sum(p["no_alt"] for p in pages):
        row(f"{sum(p['no_alt'] for p in pages)} of {sum(p['images'] for p in pages)} images have no alt text attribute")
    if broken:
        row("Links on the site that don't open: " + ", ".join(broken[:8]))
    for key, label in (("address", "Addresses in the site's own structured data"), ("phones", "Phone numbers linked on the site"), ("emails", "Email addresses linked on the site"), ("social", "Social profiles linked on the site")):
        every = sorted(set().union(*(p[key] for p in pages)))
        if every:
            row(f"{label}: " + ", ".join(every[:10]))
    forms = [p for p in pages if p["forms"]]
    row(f"{len(forms)} of {len(pages)} pages have a form in the page code" + (f": {names(forms)}" if forms else ""))
    claims = collections.OrderedDict()
    for p in pages:
        for m in re.finditer(r"(?:more than |over |nearly |about )?\$?\d[\d,.]*[+MKk%]*\+?\s(?:[a-z][\w-]*\s){0,3}(?:years|programs|projects|clients|customers|assays|organizations|companies|reviews|patients|specimens|samples|members|locations|countries|employees|jobs|homes|families|orders|studies|sites)\b", p["text"]):
            claims.setdefault(clean(m.group(0), 60), urllib.parse.urlsplit(p["url"]).path or "/")
    if claims:
        row("Claims with a number, to compare with each other and with the news: " + "; ".join(f"{c} ({p})" for c, p in list(claims.items())[:14]))
    for p in pages:
        row(f"Page: {p['title'] or 'no title'}. Heading: {'; '.join(p['h1'][:2]) or 'none'}. Description: {p['description'] or 'none'}. About {p['words']} words", p["url"], "1 page")
    return rows, found, pages, listed


def main(argv):
    rival = "--rival" in argv
    argv = [a for a in argv if a != "--rival"]
    if len(argv) != 3:
        print(__doc__)
        return 2
    folder = pathlib.Path(argv[1]).expanduser() / "findings"
    folder.mkdir(parents=True, exist_ok=True)
    name = (host(argv[2]) or host("https://" + argv[2])).replace(":", "-")
    path = folder / (f"10-scan-{name}.md" if rival else "02-scan.md")
    # Its own numbers: 501 and up for the business, then the next free fifty for each rival.
    mine = (path, path.with_name(path.stem + "-pages.md"))
    taken = [int(x) for p in folder.glob("*.md") if p not in mine for x in re.findall(r"^[\s*|-]*F(\d+)\b[\s*]*\|", p.read_text(encoding="utf-8"), re.M)]
    first = 501 if not rival else max(551, max(taken, default=0) // 50 * 50 + 51)
    today = datetime.date.today().isoformat()
    try:
        rows, found, pages, listed = facts(argv[2], 6 if rival else 40)
    except (OSError, ValueError) as error:
        path.write_text(f"# Scan of {argv[2]}, {today}\n\nCOULDN'T SCAN: {error}. If the reason is robots.txt, leave the site alone. Otherwise do these checks by hand: docs/CHECKS_1.md.\n", encoding="utf-8")
        print(f"Couldn't scan {argv[2]}: {error}\nThat's a fact about this app or the site, not a failure. If the reason is robots.txt, don't open the site any other way either: use what others say about it, and put it on the owner's list to look at. Otherwise look at it with your own page reader, and do the checks in docs/CHECKS_1.md by hand.")
        return 1
    lines = [f"F{first + i} | {text} | {link} | {today} | {counted} | Seen | High" for i, (text, link, counted) in enumerate(rows)]
    about, each = lines[:-len(pages)], lines[-len(pages):]
    more = path.with_name(path.stem + "-pages.md")
    body = [f"# Scan of {argv[2]}, {today}", "", f"Made by tools/scan.py. {len(pages)} pages opened: they're listed in {more.name}. Use these F numbers like any other fact.", "", *about]
    body += ["", *(re.sub(r"\{(\d+)\}", lambda m: str(first + int(m.group(1)) - 1), f"FOUND {x}") for x in found)]
    opened = {p["url"].rstrip("/") for p in pages}
    left = [x for x in listed if x.rstrip("/") not in opened]
    each = [f"# The pages of {argv[2]}, {today}", "", *each]
    if left and not rival:
        each += ["", f"## On the site, but not opened ({len(left)})", "", *(f"- {x}" for x in left[:150])]
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    more.write_text("\n".join(each) + "\n", encoding="utf-8")
    print(f"Saved {len(rows)} facts from {len(pages)} pages in {path} and {more.name}. Read both.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
