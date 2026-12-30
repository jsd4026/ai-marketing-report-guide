#!/usr/bin/env python3
"""Say whether the job is really finished, and if not, where to go back to.

    python3 finish_check.py RUNBOOK.md report.json report.html

It looks for the ways an AI stops early: a step skipped, swapped or ticked without
proof, facts that were never saved, a thin report, or a page that isn't the checked
report. It expects a folder called findings beside the runbook.
Run it at any time: it names the first thing to go back to.

Python 3.8 or later, no other packages. It never goes online.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_report  # noqa: E402
import check_report  # noqa: E402

TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "templates" / "RUNBOOK.md"
LAST = 21                               # 22 is this check, and 23 is handing over
MUST = {1, 2, 4, 5, *range(7, 20)}      # these can't be BLOCKED in a finished report
SAVED = {2: 5, 7: 5, 8: 5, 9: 3, 10: 3}  # line: fewest facts saved
# A floor, well under what our own test reports had. Reaching it doesn't make a report good.
CHANNELS, SOURCES, ACTIONS, RIVALS, SKIPPED = 40, 25, 15, 3, 3


def rows(text):
    """The runbook's steps: {number: (what to do, status and proof)}."""
    found = {}
    for line in text.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) >= 5 and cells[0].isdigit():
            found[int(cells[0])] = (cells[1], " | ".join(cells[4:]).strip(" |"))
    return found


def part(text, title):
    match = re.search(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def steps(text, template):
    want, have, bad = rows(template), rows(text), []
    for n in range(1, LAST + 1):
        if n not in have:
            bad.append((n, "the line is missing from the runbook"))
            continue
        do, status = have[n]
        if do != want[n][0]:
            bad.append((n, f"the line was changed. It should be: {want[n][0]}"))
        word = re.match(r"\W*(DONE|BLOCKED)\b\W*(.*)", status, re.S)
        if not word:
            bad.append((n, "not done yet"))
        elif len(word.group(2)) < 10:
            bad.append((n, f"marked {word.group(1)} with no " + ("proof" if word.group(1) == "DONE" else "reason")))
        elif word.group(1) == "BLOCKED" and n in MUST:
            bad.append((n, "BLOCKED, and the report can't be finished without it"))
    if not re.search(r"^\W*T1\b.{3,}", part(text, "What the person told me"), re.M):
        bad.append((5, "the person's own words aren't saved (T1, T2)"))
    facts = [x for x in part(text, "The ten facts that matter most").splitlines() if len(x.strip()) > 20 and "[Each with its source]" not in x]
    if len(facts) < 5:
        bad.append((11, f"only {len(facts)} of the facts that matter most are listed"))
    count = [[c.strip() for c in r.split("|")[1:-1]] for r in part(text, "Count, from the finished file").splitlines() if r.startswith("|")]
    empty = [r[0] for r in count[2:] if len(r) < 3 or not r[2]]
    if len(count) < 5 or empty:
        bad.append((22, "the count table isn't filled in" + (f": {', '.join(empty)}" if empty else "")))
    return bad


def tidy(url):
    return re.sub(r"^https?://(www\.)?", "", str(url).strip().rstrip(".,;)>")).split("#")[0].rstrip("/").lower()


def findings(folder):
    bad, ids, links = [], [], set()
    for n, least in SAVED.items():
        text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted(folder.glob(f"{n:02d}-*.md")))
        facts = re.findall(r"^[\W_]*(F\d+)\b.*$", text, re.M)
        ids += facts
        links |= {tidy(u) for u in re.findall(r"https?://[^\s|<>\"\]]+", text)}
        if len(facts) < least:
            bad.append((n, f"{len(facts)} facts saved in findings/{n:02d}-*.md. {least} is the least that shows the work was done"))
    for one in sorted({i for i in ids if ids.count(i) > 1}):
        bad.append((2, f"{one} is used for two different facts"))
    return bad, links


def short(text):
    """What the AI looked for three ways and really couldn't find more of."""
    return {what.lower() for what, why in re.findall(r"^\W*SHORT (\w+)\W+(.*)$", text, re.M) if len(why) >= 40}


def depth(data, links, excused=()):
    bad = []
    live = [s for s in data["sections"] if not s.get("skipped")]
    if len(data["sections"]) - len(live) > SKIPPED:
        bad.append((13, f"{len(data['sections']) - len(live)} sections were left out"))
    for s in live:
        if not s.get("findings"):
            line = 13 if s["id"] in ("brand", "website", "seo") else 14 if s["id"] in ("local", "ai", "ads", "social") else 15
            bad.append((line, f"section '{s['id']}' has no findings"))
        if s["id"] == "competitors" and "competitors" not in excused and max([len(t["rows"]) for t in s.get("tables", [])] or [0]) < RIVALS:
            bad.append((10, f"fewer than {RIVALS} rows in the competitors table"))
    for line, what, have, least in ((7, "channels", len(data["channels"]), CHANNELS), (2, "sources", len(data["sources"]), SOURCES),
                                    (16, "actions", len(data["actions"]), ACTIONS)):
        if have < least and what not in excused:
            bad.append((line, f"thin: {have} {what}. {least} is the least"))
    unknown = sum(str(c.get("status", "")).lower() == "unknown" for c in data["channels"])
    if unknown * 5 > len(data["channels"]) * 3:
        bad.append((7, f"{unknown} of {len(data['channels'])} channels are Unknown. Go back and look"))
    lost = [s["id"] for s in data["sources"] if s.get("url") and tidy(s["url"]) not in links]
    if lost:
        bad.append((12, f"these sources were never saved in the findings: {', '.join(lost)}"))
    return bad


def check(book, report, page):
    book, report, page = map(pathlib.Path, (book, report, page))
    if not book.exists():
        return [(1, f"no runbook at {book}")]
    bad = steps(book.read_text(encoding="utf-8"), TEMPLATE.read_text(encoding="utf-8"))
    more, links = findings(book.resolve().parent / "findings")
    bad += more
    try:
        data = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return sorted(bad + [(12, f"no report to check: {error}")])
    form = check_report.check(data)
    if form:
        return sorted(bad + [(19, f"the report checker refuses it: {len(form)} problem(s). Run check_report.py")])
    bad += depth(data, links, short(book.read_text(encoding="utf-8")))
    try:
        built = build_report.Page(data, report.parent).build()
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        return sorted(bad + [(19, f"the web page can't be built: {error}")])
    if not page.exists() or page.read_text(encoding="utf-8") != built:
        bad.append((19, "the web page is missing, a draft, or not built from this report. Run build_report.py"))
    return sorted(bad)


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    bad = check(*argv[1:])
    if not bad:
        print("FINISHED. Every step has its proof and nothing is thin. This can't tell whether the advice is any good.")
        return 0
    print(f"KEEP GOING: {len(bad)} thing(s) left. Go back to line {bad[0][0]}, fix it, then run this again.")
    for line, why in bad:
        print(f" - line {line}: {why}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
