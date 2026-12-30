#!/usr/bin/env python3
"""Tells you what to do next, checks it, and keeps the runbook. Run it after every step.

    python3 next.py FOLDER                         what to do now
    python3 next.py FOLDER --done 7 "codes, proof"  check step 7, then mark it and say what's next
    python3 next.py FOLDER --blocked 21 "why"       a step this app really can't do
    python3 next.py FOLDER --short channels "the three ways you looked for more"

FOLDER is where the person's report goes. This makes RUNBOOK.md there, and the folders
findings and report. It builds report.html itself when every part passes.
Python 3.8 or later, no other packages. It never goes online.
"""
import hashlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_report  # noqa: E402
import check_report  # noqa: E402

GUIDE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = GUIDE / "templates" / "RUNBOOK.md"
WRITE = {13: ("brand", "website", "seo"), 14: ("local", "ai", "ads", "social"), 15: ("reviews", "partners", "competitors", "tracking")}
GROUP = {"brand": "Brand and message", "website": "Website and inquiries", "seo": "Search engines", "local": "Local search",
         "ai": "AI search", "ads": "Ads", "social": "Social and video", "reviews": "Reviews and reputation",
         "partners": "Referrals, partners and email", "competitors": "Competitors and market", "tracking": "Tracking"}
SAVED = {2: 8, 7: 8, 8: 8, 9: 6, 10: 6}  # step: fewest facts that show the work was done
# A floor, well under what our own test reports had. Reaching it doesn't make a report good.
CHANNELS, SOURCES, ACTIONS, RIVALS, SKIPPED = 40, 25, 15, 3, 3
# More than this isn't a plan: an owner can't tell what matters. Merge, move later or cut.
MOST_ACTIONS, MOST_FIRST = 30, 10
# A shallow report passes a count. These look at what's inside: good reports had 10 to 18 words in a step, a thin one had 2.
FINDINGS, STEP_WORDS, COPY_WORDS, COPIES, PER_GOAL, LATER = 18, 7, 20, 5, 2, 3
CAN_BLOCK = {3, 20, 21}
STAGE = {5: "1 of 5, the first reply", 11: "2 of 5, the research", 15: "3 of 5, the sections", 18: "4 of 5, the plan and summary"}
REPLY = ("CHECK THESE THREE FIRST", "WHAT I BELIEVE", "WHERE SOURCES DISAGREE", "WHAT I COULDN'T FIND OUT", "QUESTIONS",
         "A FEW THINGS ONLY YOU CAN LOOK AT", "Reply with corrections", "PAUSED at step 5 of 23")


class Bad(Exception):
    """A file that can't be read. The message says how to fix it."""


def read(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def rows(text):
    """The runbook's steps: {number: [cells]}."""
    found = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) >= 5 and cells[0].isdigit():
            found[int(cells[0])] = cells
    return found


def codes(names):
    return {n: re.search(r"Code: (\w+) -->\s*\Z", read(GUIDE / "docs" / f"{n}.md")).group(1) for n in names}


class Job:
    def __init__(self, folder):
        self.dir = pathlib.Path(folder)
        self.book = self.dir / "RUNBOOK.md"
        self.plan = rows(read(TEMPLATE))
        if not self.book.exists():
            for name in ("findings", "report"):
                (self.dir / name).mkdir(parents=True, exist_ok=True)
            self.book.write_text(read(TEMPLATE), encoding="utf-8")

    # The runbook -----------------------------------------------------------------
    def status(self, n):
        return rows(read(self.book)).get(n, [""] * 5)[4]

    def now(self):
        return next((n for n in self.plan if not re.match(r"(DONE|BLOCKED): ", self.status(n))), None)

    def mark(self, n, text):
        """Write one status. The steps themselves always come from the template."""
        said = {k: self.status(k) for k in self.plan}
        said[n] = text.replace("|", "/").replace("\n", " ")
        out = []
        for line in read(TEMPLATE).splitlines():
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if len(cells) >= 5 and cells[0].isdigit():
                line = "| " + " | ".join(cells[:4] + [said[int(cells[0])]]) + " |"
            out.append(line)
        steps = "\n".join(out)
        # What the AI wrote under the table stays as it is.
        mine = read(self.book)
        cut = "\n## What the person told me"
        if cut in mine:
            steps = steps.split(cut)[0] + mine[mine.index(cut):]
        self.book.write_text(steps.rstrip("\n") + "\n", encoding="utf-8")

    def notes(self, title):
        match = re.search(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", read(self.book), re.M | re.S)
        return match.group(1) if match else ""

    def excused(self):
        return {w.lower() for w in re.findall(r"^SHORT (\w+): .{40,}$", read(self.book), re.M)}

    # The facts -------------------------------------------------------------------
    def facts(self, n=None):
        """Every saved fact as a source: {"F12": {...}}, and what's wrong with any row."""
        found, bad = {}, []
        for path in sorted((self.dir / "findings").glob("*.md" if n is None else f"{n:02d}-*.md")):
            if n is not None and "-scan" in path.name:
                continue  # the scan's facts don't count as the step's own
            for line in read(path).splitlines():
                if not re.match(r"[\s*|-]*F\d+\b[\s*]*\|", line):
                    continue
                cells = [c.strip() for c in line.strip(" -*|").split("|")]
                one = cells[0].strip("* ")
                if len(cells) < 7:
                    bad.append(f"{path.name}, {one}: a fact has 7 parts: number | what it showed | link | date | what was counted | how you know | how sure")
                    continue
                url = re.search(r"https?://[^\s,;>)]+", cells[-5])
                url = url.group(0) if url else ""
                if one in found:
                    bad.append(f"{path.name}, {one}: that number is already used for another fact")
                kind = cells[-2].strip("* .").capitalize()
                name = re.sub(r"^https?://(www\.)?", "", url).rstrip("/") or ("The owner" if kind == "Told" else cells[-5] or "Our own working")
                found[one] = {"id": "E" + one[1:], "kind": kind, "name": name, "url": url, "date": cells[-4], "counted": cells[-3], "showed": " / ".join(cells[1:-5])}
        return found, bad

    def scan(self):
        """What tools/scan.py found in the site's code: {"analytics": "F502"}."""
        return dict(re.findall(r"^FOUND (\w+) (F\d+)$", read(self.dir / "findings" / "02-scan.md"), re.M))

    # The report ------------------------------------------------------------------
    def part(self, name):
        path = self.dir / "report" / f"{name}.json"
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            raise Bad(f"report/{name}.json isn't valid JSON: {error}")
        if not isinstance(data, dict):
            raise Bad(f"report/{name}.json must be one object, like templates/part_{name if name in ('start', 'plan', 'summary') else 'section'}.json")
        return data

    def join(self):
        """Put the parts together. Numbers the findings, actions and questions, so nobody has to."""
        self.label = {}
        start, plan, last = (self.part(n) or {} for n in ("start", "plan", "summary"))
        data = {"business": start.get("business", {}), "prepared": start.get("prepared", {}), "agreed": start.get("agreed", []),
                "summary": {}, "working": last.get("working", []), "scorecard": [], "channels": [], "sections": [], "actions": [],
                "plan_intro": plan.get("intro", ""), "discovery": [], "method": last.get("method", {}), "sources": []}
        used, titles, waiting = set(), {}, []

        def cite(item):
            item["e"] = [str(e).strip() for e in item.get("e") or []]
            used.update(item["e"])
            item["e"] = ["E" + e[1:] if re.fullmatch(r"F\d+", e) else e for e in item["e"]]
            return item

        def action(item, where, section, finding=None):
            if isinstance(item, str):
                waiting.append((item, where, finding))
                return
            item = cite(dict(item, id=f"A{len(data['actions']) + 1}", section=item.get("section") or section, findings=[finding["id"]] if finding else []))
            item["phase"] = str(item.get("phase", ""))
            self.label[item["id"]] = f"{where}, action '{item.get('title')}'"
            titles[str(item.get("title")).strip().lower()] = item
            data["actions"].append(item)
            if finding:
                finding["actions"].append(item["id"])

        def question(item, where, channel=None):
            item = dict(item, id=f"D{len(data['discovery']) + 1}")
            if channel:
                item["channel"] = channel
            self.label[item["id"]] = f"{where}, question '{str(item.get('question'))[:40]}'"
            data["discovery"].append(item)
            return item["id"]

        total = 0
        for name in check_report.SECTIONS:
            raw = self.part(name)
            if raw is None:
                continue
            where = f"report/{name}.json"
            section = {k: raw.get(k) for k in ("title", "intro", "skipped", "images", "charts", "tables", "findings")}
            section.update(id=name, e=raw.get("e") or [])
            cite(section)
            for key in ("tables", "charts"):
                section[key] = [cite(dict(x)) for x in section[key] or []]
            section["images"], kept = section["images"] or [], []
            for one in section["findings"] or []:
                total += 1
                mine = one.get("actions") or []
                one = cite(dict(one, id=f"F{total}", actions=[]))
                self.label[one["id"]] = f"{where}, finding '{one.get('title')}'"
                for a in mine:
                    action(a, where, name, one)
                kept.append(one)
            section["findings"] = kept
            data["sections"].append(section)
            for a in raw.get("actions") or []:
                action(a, where, name)
            for c in raw.get("channels") or []:
                c = cite(dict(c, group=GROUP[name]))
                if str(c.get("status")).lower() == "unknown":
                    if c.get("question"):
                        c["discovery"] = question(c.pop("question"), where, c.get("name"))
                else:
                    c.pop("question", None)
                data["channels"].append(c)
            if not raw.get("skipped"):
                data["scorecard"].append(cite({"theme": GROUP[name], "section": name, "verdict": raw.get("verdict"), "basis": raw.get("verdict_why"), "e": raw.get("e")}))
        for a in plan.get("actions") or []:
            action(a, "report/plan.json", None)
        self.lost = []
        for title, where, finding in waiting:
            known = titles.get(title.strip().lower())
            if not known:
                self.lost.append(f"{where}: no action is called '{title}'")
            elif finding:
                finding["actions"].append(known["id"])
                known["findings"].append(finding["id"])
        for q in last.get("questions") or []:
            question(q, "report/summary.json")
        data["working"] = [cite(dict(x)) for x in data["working"]]
        summary = cite({k: last.get(k) or ("" if k == "headline" else []) for k in ("headline", "paragraphs", "facts", "e")})
        summary["priorities"] = []
        for title in last.get("first") or []:
            known = titles.get(str(title).strip().lower())
            if known:
                summary["priorities"].append(known["id"])
            else:
                self.lost.append(f"report/summary.json: 'first' names an action that doesn't exist: '{title}'. Copy its title exactly")
        data["summary"] = summary
        facts, _ = self.facts()
        self.lost += [f"{e} is used as a source, but no fact has that number" for e in sorted(used - set(facts))]
        data["sources"] = [facts[e] for e in sorted(used & set(facts), key=lambda x: int(x[1:]))]
        return data

    def refusals(self, data):
        """What the report checker says about the parts written so far, in the writer's own terms."""
        data = json.loads(json.dumps(data))
        there = {n for n in ("start", "plan", "summary") if self.part(n) is not None}
        have = {s["id"] for s in data["sections"]}
        wait = []
        if have != set(check_report.SECTIONS):
            wait += [f"section '{s}' must be there" for s in check_report.SECTIONS if s not in have]
        if "plan" not in there:
            wait.append("growth plan")
        if "summary" not in there:
            wait += ["summary", "method", "what's working"]
        if not data["prepared"].get("date"):
            return ["report/start.json: 'prepared' needs today's date, like 2026-12-14"]
        out = []
        for text in check_report.check(data):
            # A number shown in a part that isn't written yet can only be judged at the end.
            if any(text.startswith(w) for w in wait) or wait and "isn't in anything the report has shown" in text:
                continue
            text = re.sub(r"\b([FAD]\d+|E\d+)\b", lambda m: self.label.get(m.group(1), "F" + m.group(1)[1:] if m.group(1)[0] == "E" else m.group(1)), text)
            text = re.sub(r"^section (\w+)", r"report/\1.json", text)
            if "isn't in the source it points to" in text or "isn't in anything the report has shown" in text:
                text += ". Add the F number of the fact that has it to 'e', or correct the number (a number in words counts too)"
            out.append(text)
        return self.lost + out

    # The checks for each step ----------------------------------------------------
    def check(self, n, said=""):
        need = codes(re.findall(r"\w+", self.plan[n][2]))
        bad = [f"no code from docs/{name}.md. Open the whole file, do the step the way it says, then put the code from its last line in the words after --done"
               for name, code in need.items() if not re.search(rf"\b{code}\b", said)]
        if n in SAVED:
            facts, wrong = self.facts(n)
            bad += wrong
            if len(facts) < SAVED[n] and "facts" not in self.excused():
                bad.append(f"{len(facts)} facts of your own saved in findings/{n:02d}-*.md (the scan's facts don't count). {SAVED[n]} is the least that shows the work was done")
        if n == 2 and not (self.dir / "findings" / "02-scan.md").exists() and "scan" not in self.excused():
            bad.append(f'run python3 {GUIDE / "tools/scan.py"} "{self.dir}" [their website]. It reads the site for you and saves what it finds')
        if n == 4:
            bad += first_reply(read(self.dir / "findings" / "04-first-reply.md"))
        if n == 5 and not re.search(r"^\W*T1\b.{3,}", self.notes("What the person told me"), re.M):
            bad.append("save the person's own words in RUNBOOK.md, numbered T1, T2. If they haven't answered yet, stop and wait")
        if n == 11:
            told = [x for x in self.notes("The ten facts that matter most").splitlines() if len(x.strip()) > 20 and "[Each with its source]" not in x]
            if len(told) < 5:
                bad.append(f"{len(told)} of the ten facts that matter most are listed in RUNBOOK.md")
        if 12 <= n <= 20 or n == 22:
            bad += self.report(n)
        if n == 22 and not bad and read(self.dir / "report.html") != self.page(self.join()):
            bad.append("report.html isn't the page this tool built. Run --done 19 again")
        return bad

    def report(self, n):
        wanted = {12: ("start",), 16: ("plan",), 18: ("summary",), **WRITE}.get(n, ())
        gone = [f"write report/{w}.json from templates/part_{w if n not in WRITE else 'section'}.json" for w in wanted if self.part(w) is None]
        if n >= 19:
            gone += [f"report/{w}.json is missing" for w in ("start", "plan", "summary", *check_report.SECTIONS) if self.part(w) is None]
        if gone:
            return gone
        data, free = self.join(), self.excused()
        bad = self.refusals(data)
        for s in data["sections"]:
            if n in WRITE and s["id"] not in WRITE[n] or s.get("skipped"):
                continue
            if not s["findings"]:
                bad.append(f"report/{s['id']}.json: no findings")
            if s["id"] == "competitors" and "competitors" not in free and max([len(t.get("rows", [])) for t in s["tables"]] or [0]) < RIVALS:
                bad.append(f"report/competitors.json: fewer than {RIVALS} rows in the table")
        bad += self.depth(n, data)
        if n == 16 or n >= 19:
            if len(data["actions"]) > MOST_ACTIONS:
                bad.append(f"{len(data['actions'])} actions in the whole report, counting the ones under findings. {MOST_ACTIONS} is the most. Merge the ones that belong together and cut the ones that matter least")
            first = sum(a["phase"] == "30" for a in data["actions"])
            if first > MOST_FIRST:
                bad.append(f"{first} actions in the first 30 days. {MOST_FIRST} is the most. Keep the ones the owner has time for, and move the rest to 60, 90 or 365")
            for a, b in alike([a["title"] for a in data["actions"]]):
                bad.append(f"two actions say nearly the same thing: '{a}' and '{b}'. Keep one, and give its exact title where the other was")
            if len(data["actions"]) < ACTIONS and "actions" not in free:
                bad.append(f"{len(data['actions'])} actions. {ACTIONS} is the least. What would a specialist in each section tell this owner to do?")
        if n >= 17:
            total, unknown = len(data["channels"]), sum(str(c.get("status")).lower() == "unknown" for c in data["channels"])
            if total < CHANNELS and "channels" not in free:
                bad.append(f"{total} channels. {CHANNELS} is the least. Go through CHANNELS_1, 2 and 3 row by row")
            if unknown * 5 > total * 3:
                bad.append(f"{unknown} of {total} channels are Unknown. Go back and look")
            if sum(bool(s.get("skipped")) for s in data["sections"]) > SKIPPED:
                bad.append(f"more than {SKIPPED} sections were left out")
        if n >= 19 and len(data["sources"]) < SOURCES and "sources" not in free:
            bad.append(f"{len(data['sources'])} facts used as sources. {SOURCES} is the least")
        if n in (19, 20) and not bad:  # 20 too: the check changes the parts, and the page has to show it
            page = self.page(data)
            (self.dir / "report.html").write_text(page, encoding="utf-8")
            (self.dir / "report.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        return bad

    def depth(self, n, data):
        """Is it deep enough to be worth paying for? Counts can't show that, so look inside."""
        bad, found = [], self.scan()
        goals = {str(g.get("id")): g.get("goal") for g in (self.part("start") or {}).get("goals") or [] if isinstance(g, dict) and str(g.get("goal") or "").strip()}
        for one, goal in goals.items():
            if len(str(goal).split()) > 25:
                bad.append(f"report/start.json: goal {one} is several goals in one. Split it, so each gets its own actions: 25 words at most")
        if not 1 <= len(goals) <= 8:
            bad.append('report/start.json: "goals" needs one to eight things the owner wants, in their order, like {"id": "G1", "goal": "More kitchen jobs"}. Take them from T1, T2 and so on')
        for c in data["channels"]:
            for kind, name in (("analytics", r"analytics"), ("schema", r"structured data")):
                if kind in found and re.search(name, str(c.get("name")), re.I) and str(c.get("status")).lower() in ("unknown", "gap", "open lane"):
                    bad.append(f"channel '{c.get('name')}' is {c.get('status')}, but the scan found it on the site ({found[kind]}). Say what's there, and what only the owner can see")
        paths = re.findall(r"https?://[^\s|)]+", read(self.dir / "findings" / "02-scan-pages.md"))
        for s in data["sections"]:
            if s.get("skipped") and s["findings"]:
                bad.append(f"report/{s['id']}.json: 'skipped' is filled in, so its findings would be left out of the page. Empty 'skipped', or move the findings")
            for f in s["findings"]:
                there = same_name(f.get("title"), paths) if f.get("absence") or re.search(r"\b(?:no|not|none|without|missing|lacks?)\b", str(f.get("title")), re.I) else []
                looked = str((f.get("absence") or {}).get("searched")) + str(f.get("how"))
                if there and not any(p in looked for p in there):
                    bad.append(f"{self.label[f['id']]}: the site has pages that look like the thing you say isn't there: {', '.join(there[:3])}. Open them. Then correct the finding, or name the page you opened in 'how'")
        voice = [self.label[x["id"]] for x in [*(f for s in data["sections"] for f in s["findings"]), *data["actions"]]
                 if re.search(r"\bthe owner\b", json.dumps([x.get(k) for k in ("title", "text", "matters", "why", "steps", "measure")]), re.I)]
        if len(voice) > 3:  # a few can be right: "the owner of the house"
            bad.append(f"these say 'the owner', but the report speaks to them: write 'you', and change the verb with it. {'; '.join(voice[:6])}")
        slips = re.findall(r"(?:\S+ ){0,3}\byou (?:runs|knows|controls|owns|sells|wants|needs|offers|names|chooses|spends|has|does)\b(?: \S+)?|\bAsk you\b(?: \S+){0,2}", said([data["sections"], data["actions"]]))
        if len(slips) > 1:  # one can be right: "a firm that calls you wants an answer"
            bad.append("these read as if a word was swapped without reading the sentence: '" + "'; '".join(dict.fromkeys(slips[:8])) + "'. Rewrite each sentence")
        coded = sorted({c for c in goals if c != "G2" and re.search(rf"\b{re.escape(c)}\b", said([data["sections"], data["actions"]]))})  # G2 is also a review site
        if coded:
            bad.append(f"the report's text uses the codes {', '.join(coded)}, which mean nothing to the reader. Name the goal in words. The codes belong only in \"goal\"")
        ads = next((s for s in data["sections"] if s["id"] == "ads"), None)
        if ads and "ads" in found and "E" + found["ads"][1:] not in [e for x in [ads, *ads["findings"], *ads["tables"]] for e in x.get("e") or []]:
            bad.append(f"report/ads.json: the scan found ad tracking code on the site ({found['ads']}). Say so, use that fact, and say what it does and doesn't show")
        if (n == 15 or n >= 19) and "competitors" not in self.excused():
            facts = " ".join(f"{s['showed']} {s['name']} {s['url']}" for s in self.facts()[0].values() if s["kind"] != "Told").lower()
            rivals = [r for r in (self.part("competitors") or {}).get("rivals") or [] if isinstance(r, dict)]
            for r in rivals:
                site = re.sub(r"^https?://(?:www\.)?|/.*$", "", str(r.get("url") or "").lower())
                if not r.get("name") or str(r["name"]).lower() not in facts and (not site or site not in facts):
                    bad.append(f"report/competitors.json: nothing is saved about the rival '{r.get('name')}'. Look at it (tools/scan.py with --rival), and save what you see")
            for one, goal in goals.items():
                if sum(serves(r, one) for r in rivals) < PER_GOAL:
                    bad.append(f'report/competitors.json: "rivals" names fewer than {PER_GOAL} real firms for {one}, "{goal}". A kind of firm isn\'t a name. Search for who else a buyer of that would ask')
        for a in data["actions"]:
            steps = [len(str(s).split()) for s in a.get("steps") or []]
            if steps and sum(steps) < STEP_WORDS * len(steps):
                bad.append(f"{self.label[a['id']]}: the steps are too short to follow. Name the page, the setting, the person or the words, so someone else could do it on Monday")
        if n == 16 or n >= 19:
            if sum(len(str(a.get("copy") or "").split()) >= COPY_WORDS for a in data["actions"]) < COPIES:
                bad.append(f"fewer than {COPIES} actions have words the owner can paste ({COPY_WORDS} words or more in 'copy'): a headline with its first lines, a post, an email, an ad")
            for one, goal in goals.items():
                if sum(serves(a, one) for a in data["actions"]) < PER_GOAL:
                    bad.append(f'fewer than {PER_GOAL} actions are for {one}, "{goal}". Give each action that serves it "goal": "{one}"')
                elif not any(a.get("goal") in (one, [one]) for a in data["actions"]):
                    bad.append(f'no action is for {one} alone, "{goal}". What would someone do this month if that were the only goal? Add it')
            later = sum(str(a.get("phase")) == "365" for a in data["actions"])
            if later < LATER:
                bad.append(f"{later} actions for months 4 to 12. {LATER} is the least: this is a plan for a year. What do the first 90 days make possible?")
            total = sum(len(s["findings"]) for s in data["sections"])
            if total < FINDINGS:
                bad.append(f"{total} findings. {FINDINGS} is the least. Go back to the saved facts you haven't used")
        bad += self.padded(data)
        if n >= 18:
            for a, b in alike([str(q.get("question")) for q in data["discovery"]]):
                bad.append(f"two open questions ask nearly the same thing: '{a}' and '{b}'. Keep one")
        return bad

    def padded(self, data):
        """Text that fills a space instead of saying something. Good reports have almost none of it."""
        bad, where, facts = [], {}, {s["id"]: s for s in data["sources"]}
        for i, a in enumerate(data["actions"]):
            for step in a.get("steps") or []:
                w = str(step).split()
                for k in range(len(w) - 5):
                    where.setdefault(" ".join(w[k:k + 6]).lower().strip(".,"), set()).add(i)
        most = max(where, key=lambda x: len(where[x]), default=None)
        if most and len(where[most]) > 3:
            bad.append(f"{len(where[most])} actions have the same words in their steps: '{most}'. That's filler, and the owner will see it. Take it out, and say what to do in each one: which page, which list, who, what words")
        for what, texts in (("actions have the same words to paste", [a.get("copy") for a in data["actions"]]),
                            ("findings have the same title", [f.get("title") for s in data["sections"] for f in s["findings"]])):
            for text in sorted({str(t) for t in texts if t and texts.count(t) > 1}):
                bad.append(f"{texts.count(text)} {what}: '{text[:80]}'. Write each one for its own place, or leave it out")
        left = {x for p in (GUIDE / "templates").glob("part_*.json") for x in strings(json.loads(read(p))) if len(x.split()) > 5} & set(strings(data))
        for x in sorted(left):
            bad.append(f"this is still the template's own text: '{x}'. Write yours")
        thin = [e for e, s in facts.items() if len(str(s["showed"]).split()) < 5]
        if len(thin) > 3 and len(thin) * 10 > len(facts):
            bad.append(f"{len(thin)} of the facts used say almost nothing, such as " + "; ".join(f"F{e[1:]} '{facts[e]['showed']}'" for e in thin[:4]) + ". Open the page again, and save what it says, in its own words, with the numbers and names")
        uses = [e for s in data["sections"] for f in s["findings"] for e in set(f.get("e") or [])]
        for e in sorted({e for e in uses if uses.count(e) > 5}):
            bad.append(f"{uses.count(e)} findings rest on the one fact F{e[1:]}. Give each finding the fact that shows it")
        said_so = check_report.numbers(self.notes("What the person told me"))
        for e, s in facts.items():
            made_up = check_report.numbers(str(s["showed"])) - said_so
            if s["kind"] == "Told" and made_up:
                bad.append(f"F{e[1:]} says the person told you {', '.join(sorted(made_up))}, but that isn't in their words in RUNBOOK.md. If they sent it, add it there, and say how (T4, from their screenshot). If they didn't, it isn't Told: say where you saw it, or take it out")
        return bad

    def page(self, data):
        try:
            page = build_report.Page(json.loads(json.dumps(data)), self.dir).build()
        except (KeyError, TypeError, ValueError, AttributeError) as error:
            raise Bad(f"the page can't be built: {error}")
        dead = build_report.dead_links(page)
        if dead:
            raise Bad("; ".join(dead))
        return page

    def line(self):
        d = self.join()
        return f"{sum(len(s['findings']) for s in d['sections'])} findings, {len(d['actions'])} actions, {len(d['channels'])} channels, {len(d['sources'])} sources."

    def count(self):
        d = self.join()
        return "\n".join(("| Part | In the report |", "|---|---|", f"| Channels | {len(d['channels'])} |",
                          f"| Sections | {sum(not s.get('skipped') for s in d['sections'])} of 11 |",
                          f"| Findings | {sum(len(s['findings']) for s in d['sections'])} |", f"| Actions | {len(d['actions'])} |",
                          f"| Open questions | {len(d['discovery'])} |", f"| Facts saved, facts used | {len(self.facts()[0])}, {len(d['sources'])} |",
                          *(f"| Less than usual | {x} |" for x in re.findall(r"^SHORT .*$", read(self.book), re.M)),
                          *(f"| Not done | {self.plan[n][1]}: {self.status(n)} |" for n in self.plan if self.status(n).startswith("BLOCKED"))))


def strings(x):
    """Every piece of text in it."""
    if isinstance(x, (dict, list)):
        return [s for v in (x.values() if isinstance(x, dict) else x) for s in strings(v)]
    return [x] if isinstance(x, str) else []


def said(x):
    """Everything the reader sees in it."""
    if isinstance(x, dict):
        return " ".join(said(v) for k, v in x.items() if k != "goal")
    return " ".join(map(said, x)) if isinstance(x, list) else str(x)


def serves(item, goal):
    return goal in (item["goal"] if isinstance(item.get("goal"), list) else [item.get("goal")])


def same_name(title, urls):
    """Pages whose address has two neighboring words of the title: "customer case studies" and /case-studies/."""
    words = re.findall(r"[a-z]{4,}", str(title).lower())
    pairs = [f"{a[:4]}[a-z]*-{b[:4]}" for a, b in zip(words, words[1:])]
    return [u for u in urls if any(re.search(rf"[/-]{p}", u.lower()) for p in pairs)]


def alike(titles):
    """Pairs of action titles that share most of their words."""
    words = [{w for w in re.findall(r"[a-z0-9]+", t.lower()) if len(w) > 3} for t in titles]
    return [(titles[i], titles[j]) for i in range(len(titles)) for j in range(i + 1, len(titles))
            if min(len(words[i]), len(words[j])) >= 3 and len(words[i] & words[j]) >= 0.75 * min(len(words[i]), len(words[j]))]


def first_reply(text):
    """What's wrong with the first reply, before the person sees it."""
    if not text:
        return ["save the first reply as findings/04-first-reply.md before you send it"]
    text = text.replace("\u2019", "'")
    bad = [f"the first reply has no '{p}'. Use the format in docs/FIRST_REPLY.md word for word" for p in REPLY if p not in text]
    if not all(re.search(rf"^\W*{x}\. ", text, re.M) for x in "ABC"):
        bad.append("the three to check first must be A, B and C")
    beliefs = re.findall(r"^\|\s*\d+\s*\|.*$", text, re.M)
    if len(beliefs) < 5:
        bad.append(f"{len(beliefs)} beliefs in the table. Five is the least")
    for row in beliefs:
        cells = [c.strip() for c in row.strip(" |").split("|")]
        if len(cells) < 5 or not all(cells):
            bad.append(f"belief {cells[0]} needs what you think, where you saw it and how sure you are")
        elif "compete" in cells[1].lower() and len(set(re.findall(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}\b", " ".join(cells[2:4]).lower()))) < 3:
            bad.append("competitors: give at least three real firms, each with its web address, like 'Acme Tiles (acmetiles.com)'. Search for who else sells this")
    asked = re.search(r"^\W*QUESTIONS.*?$(.*?)^\W*A FEW THINGS", text, re.M | re.S)
    for one in re.findall(r"^\s*\d+\..*(?:\n(?!\s*\d+\.).+)*", asked.group(1) if asked else "", re.M):
        if "Default:" not in one:
            bad.append(f"a question has no default: {one.strip()[:50]}")
    if not re.search(r"https?://", text):
        bad.append("no links for the person to open")
    return bad


def tell(job):
    """The next step, in full."""
    n = job.now()
    if n is None or n == 23:
        page = read(job.dir / "report.html")
        code = hashlib.sha256(page.encode()).hexdigest()[:4]
        print(f"FINISHED. Check code {code}. Read docs/HANDOVER.md, give the person report.html and this count, and end your message with:\n\n"
              f"FINISHED: step 23 of 23. Check code {code}. {job.line()}\n\n{job.count()}")
        return 0
    _, do, files, done = job.plan[n][:4]
    print(f"NOT FINISHED. NOW: step {n} of 23. {do}")
    names = re.findall(r"\w+", files)
    if names:
        print("Open and read whole: " + ", ".join(str(GUIDE / "docs" / f"{x}.md") for x in names))
    print(f"Done means: {done}")
    if n == 2:
        print(f'First run: python3 {GUIDE / "tools/scan.py"} "{job.dir}" [their website]\nThen read what it saved. It saves you 40 page visits: spend them on what it can\'t see.')
    if n == 10:
        print(f'For each one, run: python3 {GUIDE / "tools/scan.py"} "{job.dir}" [their website] --rival')
    if n in WRITE:
        left = [s for s in WRITE[n] if job.part(s) is None]
        if left:
            print(f"Write one at a time: {', '.join(f'report/{s}.json' for s in left)}. Copy {GUIDE / 'templates/part_section.json'}. Run this again after each one.")
    if n in CAN_BLOCK:
        print(f'Really can\'t do it in this app? Then don\'t stop: use --blocked {n} "why, in a sentence" in place of --done. The report will say so.')
    if n == 5:
        print("Send the first reply now, then STOP. This is the one planned stop.")
    else:
        print(f'Then run: python3 {pathlib.Path(__file__).resolve()} "{job.dir}" --done {n} "the code of each file, and your proof"')
        if n > 5:
            if n >= 20:
                print("The report isn't finished yet. Don't say it is, and don't send it, until this tool prints FINISHED.")
            print(f'Keep going in this same reply. Only at a real limit, save and end with:\nPAUSED at step {n} of 23. Next: {do[0].lower() + do[1:]}. Say "continue" and I\'ll carry on.')
    return 1


def main(argv):
    if len(argv) not in (2, 5) or len(argv) == 5 and argv[2] not in ("--done", "--blocked", "--short"):
        print(__doc__)
        return 2
    job = Job(argv[1])
    try:
        if len(argv) == 5 and argv[2] == "--short":
            if argv[3] not in ("channels", "sources", "actions", "competitors", "facts", "scan") or len(argv[4]) < 40:
                print("Say what there's less of (channels, sources, actions, competitors, facts or scan), and the three ways you looked for more.")
                return 1
            job.book.write_text(read(job.book).rstrip("\n") + f"\n\nSHORT {argv[3]}: " + argv[4].replace("\n", " ") + "\n", encoding="utf-8")
        elif len(argv) == 5:
            n = int(argv[3]) if argv[3].isdigit() else 0
            now = job.now()
            if n not in job.plan or now is not None and n > now:
                print(f"Step {argv[3]} isn't next. Step {now} is.")
                return tell(job)
            if argv[2] == "--blocked":
                if n not in CAN_BLOCK or len(argv[4]) < 20:
                    print(f"Step {n} can't be left out. Try a different way." if n not in CAN_BLOCK else "Say why, in a sentence.")
                    return 1
                job.mark(n, "BLOCKED: " + argv[4])
            else:
                bad = job.check(n, argv[4])
                if bad:
                    print(f"NOT DONE YET: step {n} has {len(bad)} thing(s) to fix. That's normal: fix them and run this again.")
                    for one in bad[:12]:
                        print(" -", one)
                    if len(bad) > 12:
                        print(f" - and {len(bad) - 12} more, once these are fixed")
                    return 1
                job.mark(n, "DONE: " + argv[4])
                print(f"Step {n} is done." + (f" That's stage {STAGE[n]}." if n in STAGE else ""))
        else:
            n = job.now()
            if n in WRITE and any(job.part(s) is not None for s in WRITE[n]):
                bad = job.refusals(job.join())
                if bad:
                    print(f"So far, {len(bad)} thing(s) to fix. That's normal:")
                    for one in bad[:12]:
                        print(" -", one)
                    return 1
                print("The parts so far are fine.")
        if job.now() in (None, 23):
            bad = job.check(22)
            if bad:
                print("Something changed since it was checked:")
                for one in bad[:12]:
                    print(" -", one)
                return 1
        return tell(job)
    except Bad as error:
        print(f"NOT DONE YET: {error}")
        return 1
    except (KeyError, TypeError, AttributeError, IndexError) as error:
        print(f"NOT DONE YET: a part has the wrong shape ({type(error).__name__}: {error}). Compare it with the matching templates/part_ file")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
