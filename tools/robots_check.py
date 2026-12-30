#!/usr/bin/env python3
"""Ask a site's robots.txt whether a page may be opened by an automated tool.

    python3 robots_check.py https://example.com/page [more addresses]
    python3 robots_check.py --agent ChatGPT-User https://example.com/page

Prints one line for each address: ALLOWED, REFUSED or UNKNOWN. Run it before you
open any address yourself, a browser included. REFUSED and UNKNOWN both mean: don't
open it. Put it on the hand-check list for the person instead.

It checks the rules for everyone (*) and for Claude-User, the name Claude uses when it opens
a page for a person. If either is refused, the page is refused. In another AI, give its own
name with --agent.

Python 3.8 or later, no other packages. It fetches robots.txt files and nothing else.
"""
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; report-robots-check)"


def groups(text):
    """[(agents, [(allow?, path)])], in the order the file gives them."""
    found, agents, rules, open_group = [], [], [], False
    for line in text.lstrip("\ufeff").splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, value = (part.strip() for part in line.split(":", 1))
        key = key.lower()
        if key == "user-agent":
            if not open_group:
                agents, rules, open_group = [], [], True
                found.append((agents, rules))
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            open_group = False
            if found and value:
                rules.append((key == "allow", value))
    return found


def matches(pattern, path):
    end = pattern.endswith("$")
    body = ".*".join(re.escape(piece) for piece in (pattern[:-1] if end else pattern).split("*"))
    return re.match(body + ("$" if end else ""), path) is not None


def allowed(text, path, agent="*"):
    """The longest matching rule wins; a tie goes to allow (RFC 9309)."""
    every = groups(text)
    name = agent.lower()
    own = [r for agents, rules in every if name != "*" and name in agents for r in rules]
    has_own = any(name != "*" and name in agents for agents, _ in every)
    rules = own if has_own else [r for agents, rs in every if "*" in agents for r in rs]
    best = max(((len(p), ok) for ok, p in rules if matches(p, path)), default=(0, True))
    return best[1]


def fetch(origin):
    request = urllib.request.Request(origin + "/robots.txt", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(request, timeout=20) as reply:
            return reply.read(600000).decode("utf-8", "replace"), None
    except urllib.error.HTTPError as error:
        if 400 <= error.code < 500 and error.code not in (401, 403, 429):
            return "", None                      # no robots.txt: nothing is refused
        return None, f"robots.txt answered {error.code}"
    except (urllib.error.URLError, OSError, ValueError) as error:
        return None, f"robots.txt couldn't be read ({error})"


def main(argv):
    agent, urls = "Claude-User", argv[1:]
    if "--agent" in urls[:-1]:
        at = urls.index("--agent")
        agent, urls = urls[at + 1], urls[:at] + urls[at + 2:]
    if not urls:
        print(__doc__)
        return 2
    seen, worst = {}, 0
    for url in urls:
        part = urllib.parse.urlsplit(url)
        if part.scheme not in ("http", "https") or not part.netloc:
            print(f"UNKNOWN  {url}  (not a web address)")
            worst = 1
            continue
        origin = f"{part.scheme}://{part.netloc}"
        if origin not in seen:
            seen[origin] = fetch(origin)
        text, trouble = seen[origin]
        path = (part.path or "/") + (f"?{part.query}" if part.query else "")
        if text is None:
            print(f"UNKNOWN  {url}  ({trouble})")
            worst = 1
        else:
            refused = [name for name in dict.fromkeys(("*", agent)) if not allowed(text, path, name)]
            print(f"REFUSED  {url}  (for {' and '.join(refused)})" if refused else f"ALLOWED  {url}  (for any tool, and {agent})")
            worst = 1 if refused else worst
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv))
