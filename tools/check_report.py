#!/usr/bin/env python3
"""Refuse a marketing report that can't be traced, checked or acted on.

    python3 check_report.py report.json

Exit code 0 means every form check passed, 1 means problems were found, 2 means the
file couldn't be read. A pass does NOT say the report is right: only a person can
judge whether a number measures what the sentence claims.

Python 3.8 or later. No other packages. Reads one file, writes nothing, and never
goes online.
"""
import datetime
import json
import re
import sys
from decimal import Decimal

KINDS = {"seen", "search", "told", "estimate", "inferred"}
VERDICTS = {"strong", "solid", "gap", "not yet built", "unknown"}
STATES = {"working", "in motion", "open lane", "gap", "unknown", "not relevant"}
PHASES = {"30": "First 30 days", "60": "Days 31 to 60", "90": "Days 61 to 90", "365": "Months 4 to 12"}
SECTIONS = ("brand", "website", "seo", "local", "ai", "ads", "social", "reviews", "partners",
            "competitors", "tracking")
NEED_TABLE = ("brand", "seo", "ai", "ads", "competitors", "tracking")

SMALL = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
         "fourteen fifteen sixteen seventeen eighteen nineteen").split()
WORDS = {w: str(n) for n, w in enumerate(SMALL)}
WORDS.update(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(),
                 map(str, range(20, 100, 10))))

MONTH = (r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?"
         r"|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b\.?")
DAY = r"(?:3[01]|[12]\d|0?[1-9])(?:st|nd|rd|th)?"
YEAR = r"(?:19|20)\d\d"
DATES = re.compile(
    rf"\b{YEAR}-\d\d-\d\d\b|\b{DAY} {MONTH}(?:,? {YEAR}\b)?"
    rf"|\b{MONTH} {DAY}\b(?:,? {YEAR}\b)?|\b{MONTH} {YEAR}\b"
    rf"|(?<=\bin )\b{YEAR}\b|(?<=\bsince )\b{YEAR}\b|(?<=\bdated )\b{YEAR}\b"
    r"|\b24/7\b", re.I)

PROMISE = re.compile(
    r"\bguarantee[sd]?\b"
    r"|(?:\bwill|'ll) (?:\w+ )?(?:increase|boost|double|triple|grow|rank|improve|raise|lift"
    r"|bring|go up|rise)\b"
    r"|(?:\bwill|'ll) (?:get|see|win|have) more\b"
    r"|\b(?:doubles|triples|boosts) your\b"
    r"|\bexpect (?:about |around |up to )?\d"
    r"|\brank(?:ing)? (?:#\s?1|number one|first)\b"
    r"|\b(?:increase|boost|grow|raise|lift)\b[^.\n]{0,40}\bby (?:about |up to )?\d[\d.,]*\s?"
    r"(?:%|percent|x\b|times)", re.I)
NOT = re.compile(r"\b(?:not|no|never|cannot|without)\b|n't\b", re.I)


def numbers(text):
    """Every number in the text, without dates, links and reference tags.

    20% and 20 are different. The word 'one' is ignored, because it's rarely a
    count ("one of the best"): that's a known gap.
    """
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"\[?\b[EF]\d+\b\]?", " ", text)
    text = re.sub(r"(?:\+?1[ .-]?)?\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b", " ", text)  # phone
    text = DATES.sub(" ", text)
    # Digits in a name aren't a count: B2B, GA4, H2, BSL-2, ISO 13485, 510(k).
    text = re.sub(r"\b(?:ISO|IEC|EN|IVDR|CFR|RFC)[ -]?\d[\d:.-]*\b|\b\d+\([a-z]\)|\b[A-Z]{2,}[-\u2010-\u2013]\d+\b", " ", text)
    text = re.sub(r"\b[A-Za-z]+\d+[A-Za-z]*\b", " ", text)
    text = re.sub(r"\b(\d[\d,]*(?:\.\d+)?)\s?([KkM])\b(?!\w)", lambda m: format(
        (Decimal(m.group(1).replace(",", "")) * (1000000 if m.group(2) == "M" else 1000)).normalize(), "f"), text)
    text = re.sub(r"\b\d+[A-Z][A-Za-z]*\b", " ", text)  # 3D
    text = re.sub(r"\bdays 31 to 60\b|\bdays 61 to 90\b|\bmonths 4 to 12\b|\bfirst 30 days\b", " ", text, flags=re.I)
    # "Your two pages" points at something already counted.
    text = re.sub(r"\b(your|his|her|its|their|our|both|these|those) (?:two|three|four)\b", " ", text, flags=re.I)
    # "Two things come first" counts the report's own parts, not the business.
    text = re.sub(r"\b(?:two|three|four|five|six|seven) (?:things|actions|steps|reasons)\b", " ",
                  text, flags=re.I)
    text = re.sub(r"[a-z]+", lambda m: WORDS.get(m.group(0).lower(), m.group(0))
                  if m.group(0).lower() != "one" else " ", text, flags=re.I)
    found = set()
    for value, percent in re.findall(r"(\d[\d,]*(?:\.\d+)?)\s?(%|percent\b)?", text, re.I):
        value = format(Decimal(value.replace(",", "")).normalize(), "f")
        found.add(value + ("%" if percent else ""))
    return found

# Words that say something isn't there. Each one needs "absence": how we looked, and how sure.
GONE = re.compile(
    r"\b(?:not found|missing|absent|nowhere|none|nothing)\b"
    r"|\b(?:found|saw|has|have|had|with|there is|there are|there's|shows?|lists?|runs?) no\b"
    r"|\bno [\w' -]{2,40}?(?:was|were|is|are|appears?|showed|found|seen|listed|exists?)\b"
    r"|\b(?:couldn't|could not|didn't|did not|don't|do not|doesn't|does not|isn't|is not|aren't|are not) "
    r"(?:\w+ )?(?:find|see|have|show|appear|mention|list|name|there|listed|shown|claimed|published|set up)\b(?! (?:what|how|whether|why|who|from outside))"
    r"|\bwithout (?:a|an|any)\b", re.I)
SCORE = re.compile(r"\b\d+(?:\.\d+)?\s?(?:/|out of)\s?(?:5|10|100)\b|\d\s?(?:%|percent)|\bgrade [a-f]\b|\bpoints?\b", re.I)
BLANK = re.compile(r"\bTODO\b|\bTBD\b|\blorem ipsum\b|\[(?!\d+\]|[a-z0-9]+_[a-z0-9_]+[ \]])[^\]\n]{3,}\]", re.I)


def words(item, *keys):
    return " . ".join(str(item.get(k) or "") for k in keys)


def every_text(value):
    if isinstance(value, dict):
        for inner in value.values():
            yield from every_text(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from every_text(inner)
    elif isinstance(value, str):
        yield value


def day(text):
    try:
        return datetime.date.fromisoformat(str(text))
    except ValueError:
        return None


class Checker:
    def __init__(self, data, today):
        self.d, self.today, self.bad = data, today, []
        self.src, self.known = {}, set()
        made = day(data["prepared"].get("date"))
        born = day(data["business"].get("started"))
        self.young = bool(made and born and (made - born).days < 365)

    def say(self, text):
        self.bad.append(text)

    def need(self, name, item, *keys):
        for key in keys:
            if not item.get(key):
                self.say(f"{name}: '{key}' is empty")

    def sources(self):
        for s in self.d["sources"]:
            name = s.get("id", "?")
            if not re.fullmatch(r"E\d+", name):
                self.say(f"source {name}: ids look like E1")
            if name in self.src:
                self.say(f"{name}: listed twice")
            self.need(name, s, "name", "date", "counted", "showed")
            kind = str(s.get("kind", "")).lower()
            if kind not in KINDS:
                self.say(f"{name}: 'kind' must be Seen, Search, Told, Estimate or Inferred")
            if kind in ("seen", "estimate") and not re.match(r"https?://\S+\.\S+", str(s.get("url", ""))):
                self.say(f"{name}: no link")
            when = day(s.get("date"))
            if not when or when > self.today + datetime.timedelta(days=1):
                self.say(f"{name}: the date must be real, not in the future, and look like 2026-12-14")
            self.src[name] = numbers(words(s, "counted", "showed"))

    def trace(self, name, text, refs, loose=False, required=True):
        """Every number in the text has to be in the sources this item points to."""
        if required and not refs:
            self.say(f"{name}: no source")
        for ref in refs:
            if ref not in self.src:
                self.say(f"{name}: {ref} isn't in the source list")
        have = set().union(*(self.src.get(r, set()) for r in refs)) | (self.known if loose else set())
        used = numbers(text)
        for number in sorted(used - have):
            self.say(f"{name}: {number} isn't in " + ("anything the report has shown" if loose else "the source it points to"))
        if not loose:
            self.known |= used & have

    def cited(self, item):
        return set().union(*(self.src.get(r, set()) for r in item.get("e", [])))

    def absence(self, name, text, item):
        if not GONE.search(text):
            return
        gone = item.get("absence") or {}
        if len(str(gone.get("searched", ""))) < 20:
            self.say(f"{name}: says something isn't there ('{GONE.search(text).group(0)}') but not how you looked (absence.searched)")
        if str(gone.get("confidence", "")).lower() not in ("high", "medium", "low"):
            self.say(f"{name}: says something isn't there but not how sure you are (absence.confidence)")
        if self.young and not re.match(r"(?:Normal at this age|Not explained by age)\b", str(gone.get("normal", ""))):
            self.say(f"{name}: the business is under a year old, so absence.normal must start 'Normal at this age' or 'Not explained by age'")

    def ids(self, name, items, letter):
        found = [str(i.get("id")) for i in items]
        for one in found:
            if not re.fullmatch(letter + r"\d+", one):
                self.say(f"{name} {one}: ids look like {letter}1")
            if found.count(one) > 1:
                self.say(f"{one}: used twice")
        return set(found)

    def promises(self, name, text):
        text = re.sub(r"\"[^\"\n]*\"|\u201c[^\u201d\n]*\u201d", " ", text)
        for match in PROMISE.finditer(text):
            if not NOT.search(re.split(r"[.!?\n]", text[:match.start()])[-1]):
                self.say(f"{name}: sounds like a promise: '{match.group(0)}'")

    def run(self):
        d = self.d
        self.need("business", d["business"], "name", "url", "what")
        self.need("prepared", d["prepared"], "title", "for", "by", "date")
        if not day(d["prepared"].get("date")):
            self.say("prepared: the date must look like 2026-12-14")
        if "started" not in d["business"]:
            self.say("business: say when it started, such as 2026-12-07, or null if it isn't known")
        elif d["business"]["started"] and not day(d["business"]["started"]):
            self.say("business: 'started' must look like 2026-12-07, or be null")
        self.sources()
        for x in d.get("agreed", []):
            if re.match(r"yes\b", str(x.get("confirmed", "")), re.I):
                self.known |= numbers(words(x, "what", "answer"))

        findings = [f for s in d["sections"] for f in s.get("findings", [])]
        fids, aids = self.ids("finding", findings, "F"), self.ids("action", d["actions"], "A")
        dids = self.ids("open question", d["discovery"], "D")

        # Sections: all of them, or a reason.
        have = [s.get("id") for s in d["sections"]]
        for one in SECTIONS:
            if have.count(one) != 1:
                self.say(f"section '{one}' must be there once. If it doesn't fit, keep it and say why in 'skipped'")
        for s in d["sections"]:
            name = f"section {s.get('id')}"
            self.need(name, s, "title")
            if s.get("skipped"):
                if len(s["skipped"]) < 25:
                    self.say(f"{name}: say why it was left out")
                continue
            self.need(name, s, "intro")
            if not (s.get("findings") or s.get("tables")):
                self.say(f"{name}: no findings and no table")
            if s.get("id") in NEED_TABLE and not s.get("tables"):
                self.say(f"{name}: needs a table of what was checked")
            for t in s.get("tables", []):
                label = f"{name}, table '{t.get('title')}'"
                for r in t["rows"]:
                    if len(r) != len(t["columns"]):
                        self.say(f"{label}: a row has {len(r)} cells for {len(t['columns'])} columns")
                self.trace(label, " ; ".join(str(c) for r in t["rows"] for c in r) + " ; " + str(t.get("note") or ""), t.get("e", []))
            for c in s.get("charts", []):
                label = f"{name}, chart '{c.get('title')}'"
                if not c.get("note"):
                    self.say(f"{label}: the note must say what the bars do and don't show")
                self.trace(label, " ; ".join(f"{i['value']} ; {i.get('shown') or ''}" for i in c["items"]) + " ; " + str(c.get("note") or ""), c.get("e", []))
            for f in s.get("findings", []):
                self.need(f["id"], f, "title", "text", "matters", "how", "sure", "wrong_if")
                text = words(f, "title", "text", "matters")
                self.trace(f["id"], text, f.get("e", []))
                self.absence(f["id"], words(f, "title", "text"), f)
                if not f.get("actions") and not f.get("no_action"):
                    self.say(f"{f['id']}: no action. Link one, or say in 'no_action' why nothing needs doing")
                for a in f.get("actions", []):
                    if a not in aids:
                        self.say(f"{f['id']}: action {a} doesn't exist")
            self.trace(name, s["intro"], s.get("e", []), loose=True, required=False)

        if not d["working"]:
            self.say("what's working: empty. Lead with credit")
        for x in d["working"]:
            self.trace(f"working '{x.get('title')}'", words(x, "title", "text"), x.get("e", []))

        for x in d["scorecard"]:
            name = f"scorecard '{x.get('theme')}'"
            self.need(name, x, "theme", "verdict", "basis")
            if str(x.get("verdict", "")).lower() not in VERDICTS:
                self.say(f"{name}: the verdict must be Strong, Solid, Gap, Not yet built or Unknown")
            if SCORE.search(words(x, "theme", "verdict", "basis")):
                self.say(f"{name}: no marks, grades or percentages here. A mark implies a benchmark")
            if x.get("section") not in have:
                self.say(f"{name}: 'section' must be one of the report's sections")
            self.trace(name, x["basis"], x.get("e", []), loose=True, required=False)
        for one in SECTIONS:
            live = [s for s in d["sections"] if s.get("id") == one and not s.get("skipped")]
            if live and one not in [x.get("section") for x in d["scorecard"]]:
                self.say(f"scorecard: no row for '{one}'")

        # Every unknown channel has its own open question, one to one.
        asked = {}
        for c in d["channels"]:
            name = f"channel '{c.get('name')}'"
            self.need(name, c, "group", "name", "status", "what")
            state = str(c.get("status", "")).lower()
            if state not in STATES:
                self.say(f"{name}: the status must be Working, In motion, Open lane, Gap, Unknown or Not relevant")
            if state == "unknown":
                if c.get("discovery") not in dids:
                    self.say(f"{name}: Unknown, so it needs its own open question ('discovery': 'D1')")
                elif c["discovery"] in asked:
                    self.say(f"{name}: shares {c['discovery']} with {asked[c['discovery']]}. One question for each")
                else:
                    asked[c["discovery"]] = name
                    match = next(q for q in d["discovery"] if q.get("id") == c["discovery"])
                    if match.get("channel") != c.get("name"):
                        self.say(f"{c['discovery']}: 'channel' must be '{c.get('name')}'")
            elif c.get("discovery"):
                self.say(f"{name}: only an Unknown channel points to an open question")
            self.trace(name, c.get("what", ""), c.get("e", []), required=state not in ("unknown", "not relevant"))
            if state not in ("unknown", "not relevant"):
                self.absence(name, c.get("what", ""), c)
        for q in d["discovery"]:
            self.need(q["id"], q, "question", "who", "how", "changes")
            if q.get("channel") and q["id"] not in asked:
                self.say(f"{q['id']}: names channel '{q['channel']}', but no Unknown row points to it")

        method = d["method"]
        self.need("method", method, "paragraphs")
        if "refused" not in method:
            self.say("method: list every source that refused, or an empty list if none did")
        for x in method.get("refused", []):
            self.need(f"refused '{x.get('source')}'", x, "source", "what", "settle")
        named = {str(c.get("name")).lower() for c in d["channels"] if str(c.get("status")).lower() != "not relevant"}
        named |= {str(x.get("theme")).lower() for x in d["scorecard"]}
        for x in method.get("too_new", []):
            if x.lower() in named:
                self.say(f"'{x}' is too new to exist, so it can't also be a channel or a scorecard row")

        pointed = {a for f in findings for a in f.get("actions", [])}
        for a in d["actions"]:
            self.need(a["id"], a, "title", "why", "owner", "effort", "cost", "impact", "steps", "measure")
            if str(a.get("phase")) not in PHASES:
                self.say(f"{a['id']}: 'phase' must be 30, 60, 90 or 365")
            for key, choices in (("effort", ("low", "medium", "high")), ("impact", ("low", "medium", "high")),
                                 ("cost", ("free", "low", "medium", "high"))):
                if str(a.get(key, "")).lower().split(" ")[0].strip(",.:") not in choices:
                    self.say(f"{a['id']}: '{key}' must start with one of: {', '.join(choices)}")
            if len(a.get("steps", [])) < 2:
                self.say(f"{a['id']}: give the steps, at least two")
            for f in a.get("findings", []):
                if f not in fids:
                    self.say(f"{a['id']}: {f} doesn't exist")
            if a["id"] not in pointed and a.get("section") not in have:
                self.say(f"{a['id']}: no finding points to it. Link one, or name the 'section' this opportunity belongs to")
            # Steps, wording and targets are advice, so their numbers need no source.
            # A title may repeat a target its own steps set ("Have 30 first conversations"). The reason may not.
            goals = numbers(" . ".join(a.get("steps", [])))
            for number in sorted(numbers(re.sub(r"\b20[2-4]\d\b", " ", a.get("title", ""))) - goals - self.known - self.cited(a)):
                self.say(f"{a['id']}: {number} isn't in anything the report has shown")
            self.trace(a["id"], a.get("why", ""), a.get("e", []), loose=True, required=False)
            self.promises(a["id"], words(a, "title", "why", "measure") + " . " + " . ".join(a.get("steps", [])))
        for key, title in PHASES.items():
            if key not in [str(a.get("phase")) for a in d["actions"]]:
                self.say(f"growth plan: nothing in '{title}'")
        self.need("growth plan", d, "plan_intro")

        s = d["summary"]
        self.need("summary", s, "headline", "paragraphs", "priorities")
        if not 3 <= len(s["priorities"]) <= 5:
            self.say("summary: choose three to five priorities")
        for one in s["priorities"]:
            if one not in aids:
                self.say(f"summary: action {one} doesn't exist")
        text = " . ".join([s["headline"]] + s["paragraphs"] + [f"{f['value']} {f['label']}" for f in s.get("facts", [])])
        self.trace("summary", text, s.get("e", []), loose=True, required=False)
        self.promises("summary", text)
        for text in every_text(d):
            if BLANK.search(text):
                self.say(f"a blank was left in: {BLANK.search(text).group(0)}")
        return self.bad


PARTS = ("business", "prepared", "summary", "working", "scorecard", "channels", "sections", "actions",
         "discovery", "method", "sources")


def straight(value):
    if isinstance(value, dict):
        return {k: straight(v) for k, v in value.items()}
    if isinstance(value, list):
        return [straight(v) for v in value]
    return value.replace("\u2019", "'") if isinstance(value, str) else value


def check(data, today=None):
    if not isinstance(data, dict):
        return ["the report must be one JSON object"]
    gone = [f"missing part: {p}" for p in PARTS if p not in data]
    if gone:
        return gone
    try:
        return Checker(straight(data), today or datetime.date.today()).run()
    except (KeyError, TypeError, AttributeError, IndexError) as error:
        return [f"a part has the wrong shape ({type(error).__name__}: {error}). See docs/REPORT.md"]


def show(problems):
    print(f"REFUSED: {len(problems)} problem(s)")
    for problem in problems:
        print(" -", problem)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        print(f"Couldn't read the report: {error}")
        return 2
    problems = check(data)
    if problems:
        show(problems)
        return 1
    print("Every form check passed. Now have a person check what the numbers mean: this tool can't.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
