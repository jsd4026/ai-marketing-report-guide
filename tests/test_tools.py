import contextlib
import datetime
import http.server
import io
import json
import pathlib
import re
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sample import fresh  # noqa: E402  (also puts tools/ on the path)
import build_report  # noqa: E402
import next as guide_next  # noqa: E402
import scan  # noqa: E402
import check_report  # noqa: E402
import stamp  # noqa: E402
import robots_check  # noqa: E402

TODAY = datetime.date(2026, 12, 29)
ROOT = pathlib.Path(__file__).resolve().parent.parent


def contractor():
    return json.loads((ROOT / "examples/contractor-report.json").read_text(encoding="utf-8"))


def problems(data):
    return check_report.check(data, TODAY)


class Checker(unittest.TestCase):
    def refuses(self, change, words):
        """The sample passes, and the same sample with one change is refused for this reason."""
        data = fresh()
        self.assertEqual(problems(data), [])
        change(data)
        found = problems(data)
        self.assertTrue(any(words in p for p in found), f"wanted '{words}', got {found}")

    def finding(self, d, n=0):
        return d["sections"][n]["findings"][0]

    def test_digits_in_a_name_are_not_a_count(self):
        self.assertEqual(check_report.numbers("Clear B2B site, GA4, BSL-2 lab, ISO 13485- and ISO 9001-certified, 510(k)"), set())
        self.assertEqual(check_report.numbers("~9k followers, 35k+ feet"), check_report.numbers("9,000 followers, 35,000 feet"))
        self.assertEqual(check_report.numbers("5 km"), {"5"})

    def test_number_not_in_source(self):
        self.refuses(lambda d: self.finding(d).update(title="The menu lists 9 services"), "9 isn't in the source")

    def test_number_in_another_source_only(self):
        self.refuses(lambda d: self.finding(d).update(text="It has 212 reviews."), "212 isn't in the source")

    def test_number_in_summary(self):
        self.refuses(lambda d: d["summary"].update(headline="Lost 77 calls."), "summary: 77")

    def test_number_in_table_and_chart(self):
        self.refuses(lambda d: d["sections"][2]["tables"][0]["rows"][0].__setitem__(1, "44"), "44 isn't")
        self.refuses(lambda d: d["sections"][8]["charts"][0]["items"][0].update(value=44), "44 isn't")

    def test_no_source(self):
        self.refuses(lambda d: self.finding(d).update(e=[]), "no source")
        self.refuses(lambda d: self.finding(d).update(e=["E9"]), "isn't in the source list")
        self.refuses(lambda d: d["sources"][0].update(url=""), "no link")
        self.refuses(lambda d: d["sources"][0].update(date="2027-05-01"), "date must be real")

    def test_absence_needs_method_and_confidence(self):
        self.refuses(lambda d: self.finding(d).update(text="We found no phone number."), "not how you looked")
        self.refuses(lambda d: d["channels"][1]["absence"].update(confidence=""), "not how sure")
        self.refuses(lambda d: d["channels"][1]["absence"].update(searched="Looked"), "not how you looked")

    def test_absence_wordings_are_caught(self):
        for text in ("No Instagram account was found.", "The page doesn't show a price.", "Reviews are missing.",
                     "There are no town pages.", "It has no gallery.", "Prices aren't listed.", "It couldn't find one."):
            data = fresh()
            self.finding(data)["text"] = text
            self.assertTrue(any("not how you looked" in p for p in problems(data)), text)

    def test_plain_statements_are_not_absences(self):
        for text in ("The number is easy to see.", "This isn't a problem.", "Not every buyer reads it.",
                     "We couldn't see what happens after an estimate.", "Your two pages match."):
            data = fresh()
            self.finding(data)["text"] = text
            self.assertEqual(problems(data), [], text)

    def test_normality_rule_both_ways(self):
        def vague(d):
            d["channels"][1]["absence"]["normal"] = ""
        self.refuses(vague, "under a year old")
        old = fresh()
        vague(old)
        old["business"]["started"] = "2009-01-01"
        self.assertEqual(problems(old), [])
        for word in ("Normal at this age: few have one", "Not explained by age: a first-day job"):
            data = fresh()
            data["channels"][1]["absence"]["normal"] = word
            self.assertEqual(problems(data), [])

    def test_unknown_needs_its_own_question(self):
        self.refuses(lambda d: d["channels"][2].pop("discovery"), "needs its own open question")
        self.refuses(lambda d: d["channels"].append(dict(d["channels"][2], name="Analytics")), "One question for each")
        self.refuses(lambda d: d["discovery"].append(dict(d["discovery"][0], id="D2", channel="Email")), "no Unknown row points to it")

    def test_scorecard_has_no_marks(self):
        for basis in ("7/10 overall", "Scores 80 out of 100", "Grade B", "60% there"):
            self.refuses(lambda d: d["scorecard"][0].update(basis=basis), "no marks")
        self.refuses(lambda d: d["scorecard"][0].update(verdict="8"), "the verdict must be")

    def test_sections(self):
        self.refuses(lambda d: d["sections"].pop(5), "section 'ads' must be there once")
        for n in (0, 5, 10):
            self.refuses(lambda d: d["sections"][n].pop("tables"), "needs a table")
        self.refuses(lambda d: d["sections"][5].update(skipped="n/a"), "say why it was left out")

    def test_actions(self):
        self.refuses(lambda d: d["actions"][0].update(steps=["Do it."]), "at least two")
        self.refuses(lambda d: d["actions"][0].update(measure=""), "'measure' is empty")
        self.refuses(lambda d: d["actions"][0].update(why="This will double your calls."), "sounds like a promise")
        self.refuses(lambda d: d["actions"][0].update(cost="$500"), "'cost' must start with")
        self.refuses(lambda d: self.finding(d).update(actions=[]), "no action")
        self.refuses(lambda d: [a.update(phase="30") for a in d["actions"]], "nothing in 'Months 4 to 12'")

    def test_an_opportunity_needs_no_finding(self):
        self.refuses(lambda d: self.finding(d).update(actions=[], no_action="Nothing needed."), "no finding points to it")
        data = fresh()
        self.finding(data).update(actions=[], no_action="Nothing needed.")
        data["actions"][0].update(findings=[], section="brand")
        self.assertEqual(problems(data), [])
        self.assertIn('Based on: <a href="#brand">', Page().page(data))

    def test_a_title_may_repeat_its_own_target(self):
        self.refuses(lambda d: d["actions"][0].update(title="Have 4321 first talks"), "4321 isn't in anything")
        self.refuses(lambda d: d["actions"][0].update(why="4321 people want this.", steps=["List 4321 people.", "Call each one."]), "4321 isn't in anything")
        data = fresh()
        data["actions"][0].update(title="Have 4321 first talks", steps=["List 4321 people.", "Call each one."])
        self.assertEqual(problems(data), [])

    def test_a_title_may_name_a_planning_year(self):
        data = fresh()
        data["actions"][0].update(title="Agree the plan for 2029")
        self.assertEqual(problems(data), [])
        self.refuses(lambda d: d["actions"][0].update(title="Agree the plan for 1987"), "1987 isn't in anything")

    def test_too_new_is_not_a_gap(self):
        self.refuses(lambda d: d["method"]["too_new"].append("Instagram"), "too new to exist")

    def test_blanks_and_missing_parts(self):
        self.refuses(lambda d: d["summary"].update(headline="[Say it here]"), "a blank was left in")
        quoted = fresh()
        quoted["summary"]["headline"] = "The page shows its raw code, [give_form]."
        self.assertEqual(problems(quoted), [])
        self.refuses(lambda d: d.pop("channels"), "missing part: channels")
        self.refuses(lambda d: d.update(sections="none"), "wrong shape")
        self.assertTrue(problems([]))

    def test_templates_open(self):
        names = [p.name for p in sorted((ROOT / "templates").glob("part_*.json"))]
        self.assertEqual(names, ["part_plan.json", "part_section.json", "part_start.json", "part_summary.json"])
        for name in names:
            json.loads((ROOT / "templates" / name).read_text(encoding="utf-8"))


class Page(unittest.TestCase):
    def page(self, data):
        with tempfile.TemporaryDirectory() as folder:
            return build_report.Page(data, folder).build()

    def test_every_link_lands(self):
        page = self.page(fresh())
        self.assertEqual(build_report.dead_links(page), [])
        self.assertTrue(build_report.dead_links(page + '<a href="#nowhere">x</a>'))
        self.assertTrue(build_report.dead_links(page + '<p id="summary">'))

    def test_nothing_is_fetched(self):
        page = self.page(fresh())
        self.assertNotRegex(page, r'<(?:script|link|img|iframe)[^>]+(?:src|href)="(?!data:)')

    def test_words_cannot_become_code(self):
        data = fresh()
        data["business"]["name"] = '<script>alert(1)</script>'
        data["sources"][0]["url"] = 'javascript:alert(1)'
        page = self.page(data)
        self.assertNotIn("<script>alert", page)
        self.assertNotIn('href="javascript', page)

    def test_pictures_only_from_beside_the_report(self):
        for name in ("../secret.png", "/etc/hosts", "missing.png", "notes.txt"):
            data = fresh()
            data["sections"][0]["images"] = [{"file": name, "alt": "", "caption": ""}]
            with self.assertRaises(ValueError):
                self.page(data)

    def test_bad_report_is_not_built(self):
        with tempfile.TemporaryDirectory() as folder:
            source, target = pathlib.Path(folder) / "r.json", pathlib.Path(folder) / "r.html"
            data = fresh()
            data["summary"]["headline"] = "Lost 77 calls."
            source.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(build_report.main(["x", str(source), str(target)]), 1)
            self.assertFalse(target.exists())
            self.assertEqual(build_report.main(["x", str(source), str(target), "--draft"]), 0)
            self.assertIn("DRAFT.", target.read_text(encoding="utf-8"))


class Robots(unittest.TestCase):
    TEXT = "User-agent: *\nDisallow: /private\nAllow: /private/open\nDisallow: /*.pdf$\n\nUser-agent: BadBot\nUser-agent: Worse\nDisallow: /\n"

    def test_rules(self):
        for path, want in (("/", True), ("/private/x", False), ("/private/open/x", True), ("/a.pdf", False), ("/a.pdf?x", True)):
            self.assertEqual(robots_check.allowed(self.TEXT, path), want, path)
        self.assertFalse(robots_check.allowed(self.TEXT, "/", "Worse"))
        self.assertTrue(robots_check.allowed("", "/anything"))
        self.assertTrue(robots_check.allowed("User-agent: *\nDisallow:\n", "/x"))


class Next(unittest.TestCase):
    """A whole job, driven through the tool from the first step to FINISHED."""

    scan = "F501 | Google Ads code is on the site | https://example.com | 2026-12-14 | 40 pages | Seen | High\n"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name) / "my report"
        self.run_it()

    def run_it(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = guide_next.main(["next.py", str(self.dir), *map(str, args)])
        return code, out.getvalue()

    def done(self, n):
        names = re.findall(r"\w+", guide_next.rows((ROOT / "templates/RUNBOOK.md").read_text(encoding="utf-8"))[n][2])
        return self.run_it("--done", n, " ".join(guide_next.codes(names).values()) + " seen in the files")

    def passes(self, *steps):
        for n in steps:
            out = self.done(n)[1]
            self.assertIn(f"Step {n} is done", out, out)

    def refuses(self, n, words):
        out = self.done(n)[1]
        self.assertIn("NOT DONE YET", out)
        self.assertIn(words, out)

    def save(self, name, value):
        (self.dir / name).write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def under(self, title, text):
        book = (self.dir / "RUNBOOK.md").read_text(encoding="utf-8")
        self.save("RUNBOOK.md", re.sub(rf"(## {title}\n)", lambda m: m.group(1) + text + "\n", book))

    @staticmethod
    def reply():
        text = re.search(r"```text\n(.*?)```", (ROOT / "docs/FIRST_REPLY.md").read_text(encoding="utf-8"), re.S).group(1)
        return re.sub(r"\| +(?=\|)", "| yes ", text).replace("[link, ready to click]", "https://example.com/map")\
            .replace("[three to five real firms, each with its web address]", "Acme (acme.com), Bolt (bolt.co.uk), Crane (crane.net)")

    def example(self):
        """The example report, taken apart into the small files an AI would write."""
        d = json.loads((ROOT / "examples/contractor-report.json").read_text(encoding="utf-8"))
        parts, acts, asks = {}, {a["id"]: a for a in d["actions"]}, {q["id"]: q for q in d["discovery"]}

        def ref(item):
            return dict(item, e=["F" + e[1:] for e in item.get("e", [])])
        used = set()
        for s in d["sections"]:
            row = next(x for x in d["scorecard"] if x["section"] == s["id"])
            mine = ref(dict(s, images=[], verdict=row["verdict"], verdict_why=row["basis"], channels=[]))
            mine["e"] += [e for e in ref(row)["e"] if e not in mine["e"]]
            mine["tables"], mine["charts"] = [ref(x) for x in s["tables"]], [ref(x) for x in s["charts"]]
            mine["findings"] = []
            for f in s["findings"]:
                f = ref(f)
                f["actions"] = [acts[a]["title"] if a in used else ref(acts[a]) for a in f["actions"]]
                used |= {a["id"] for a in f["actions"] if isinstance(a, dict)}
                mine["findings"].append(f)
            parts[s["id"]] = mine
        section = {v: k for k, v in guide_next.GROUP.items()}
        for c in d["channels"]:
            c = ref(c)
            if c.get("discovery"):
                c["question"] = asks[c.pop("discovery")]
            parts[section[c["group"]]]["channels"].append(c)
        parts["start"] = {k: d[k] for k in ("business", "prepared", "agreed")}
        parts["start"]["goals"] = [{"id": "G1", "goal": "More of the best jobs"}]
        for a in d["actions"][:3]:
            next(x for x in [*(f for p in parts.values() for y in p.get("findings", []) for f in y["actions"] if isinstance(f, dict)), a] if x["title"] == a["title"])["goal"] = "G1"
        parts["competitors"]["rivals"] = [{"name": x, "url": f"https://{x.lower()}.example", "goal": "G1"} for x in ("Rivalone", "Rivaltwo")]
        parts["plan"] = {"intro": d["plan_intro"], "actions": [ref(a) for i, a in acts.items() if i not in used]}
        parts["summary"] = dict(ref(d["summary"]), first=[acts[a]["title"] for a in d["summary"]["priorities"]], working=[ref(x) for x in d["working"]],
                                questions=[q for q in d["discovery"] if not q.get("channel")], method=d["method"])
        rows = [" | ".join(str(x).replace("|", "/") for x in ("F" + s["id"][1:], s["showed"], s.get("url") or s["name"], s["date"], s["counted"], s["kind"], "High")) for s in d["sources"]]
        rows += [f"F{n} | {x} sells the same work | https://{x.lower()}.example | 2026-12-14 | home page | Seen | High" for n, x in ((901, "Rivalone"), (902, "Rivaltwo"))]
        return parts, rows

    def write(self, *names):
        for name in names:
            self.save(f"report/{name}.json", self.parts[name])

    def research(self):
        self.parts, rows = self.example()
        self.passes(1)
        for k, n in enumerate((2, 7, 8, 9, 10)):
            self.save(f"findings/{n:02d}-facts.md", "\n".join(rows[k::5]))
        self.refuses(2, "scan.py")
        self.save("findings/02-scan.md", self.scan)
        self.passes(2, 3)
        self.save("findings/04-first-reply.md", self.reply())
        self.passes(4)
        self.under("What the person told me", "T1: yes, that's right\n" + "\n".join(f"T{n}: {s['showed']}" for n, s in enumerate((s for s in contractor()["sources"] if s["kind"] == "Told"), 2)))
        self.passes(5, 6, 7, 8, 9, 10)
        self.under("The ten facts that matter most", "\n".join(f"{n}. A fact that matters to this business, F{n}" for n in range(1, 11)))
        self.passes(11)

    def test_whole_job(self):
        self.research()
        self.refuses(12, "write report/start.json")
        self.write("start")
        self.passes(12)
        self.write("brand")
        self.assertIn("parts so far are fine", self.run_it()[1])
        self.refuses(13, "write report/website.json")
        self.write("website", "seo")
        self.passes(13)
        self.write("local", "ai", "ads", "social")
        self.passes(14)
        self.write("reviews", "partners", "competitors", "tracking")
        self.passes(15)
        self.write("plan")
        self.passes(16, 17)
        self.write("summary")
        self.passes(18, 19)
        # The check changes a part: step 20 has to put the correction on the page.
        self.parts["seo"]["intro"] = "Corrected after the check."
        self.write("seo")
        self.passes(20)
        self.assertIn("Corrected after the check.", (self.dir / "report.html").read_text(encoding="utf-8"))
        self.assertNotIn("FINISHED: step", self.run_it()[1])
        self.assertEqual(self.run_it("--blocked", 16, "I ran out of room for this one")[0], 1)
        self.assertIn("step 22", self.run_it("--blocked", 21, "this app can't show me a page as a picture")[1])
        self.passes(22)
        code, out = self.run_it()
        self.assertEqual(code, 0)
        self.assertRegex(out, r"FINISHED: step 23 of 23\. Check code [0-9a-f]{4}\.")
        self.assertIn("| Not done | Look at the page", out)
        page = (self.dir / "report.html").read_text(encoding="utf-8")
        self.assertGreater(len(page), 60000)
        # The page swapped for a short one by hand, then a part changed after the build.
        self.save("report.html", "<h1>A short summary</h1>")
        self.assertIn("isn't the page this tool built", self.run_it()[1])
        self.passes(19)
        self.assertEqual(self.run_it()[0], 0)
        self.parts["seo"]["intro"] = "Changed later."
        self.write("seo")
        self.assertEqual(self.run_it()[0], 1)

    def test_steps_cannot_be_skipped_or_ticked_by_hand(self):
        self.assertIn("isn't next. Step 1 is", self.done(8)[1])
        self.passes(1)
        self.assertIn("no code from docs/RESEARCH_1.md", self.run_it("--done", 2, "all done")[1])
        self.refuses(2, "0 facts of your own saved")
        self.save("findings/02-first-look.md", "F1 | short row\nF2 | a | https://example.com | 2026-12-14 | b | Seen | High\nF2 | a | https://example.com | 2026-12-14 | b | Seen | High")
        self.refuses(2, "a fact has 7 parts")
        self.refuses(2, "already used")

    def test_a_plan_too_long_or_repeating_itself(self):
        self.research()
        self.write("start", *guide_next.GROUP)
        self.passes(12, 13, 14, 15)
        one = self.parts["plan"]["actions"][0]
        extra = [dict(one, title=f"Job{n} alpha{n} beta{n} gamma{n}", phase="30") for n in range(30)]
        self.parts["plan"]["actions"] = [one] + extra + [dict(one, title="Alpha3 beta3 gamma3 for later", phase="90")]
        self.write("plan")
        out = self.done(16)[1]
        for words in ("30 is the most", "10 is the most", "nearly the same thing: 'Job3 alpha3"):
            self.assertIn(words, out)

    def test_shallow_work_is_refused(self):
        def fresh():
            self.parts, _ = self.example()
        self.scan += "FOUND analytics F501\nFOUND ads F501\n"
        self.research()
        good = self.parts["start"].pop("goals")
        self.write("start")
        self.refuses(12, "one to eight things the owner wants")
        self.parts["start"]["goals"] = [{"id": "G1", "goal": "more " * 30}]
        self.write("start")
        self.refuses(12, "several goals in one")
        self.parts["start"]["goals"] = good + [{"id": "G2", "goal": "More kitchen jobs"}]
        self.write("start")
        self.passes(12)
        one = self.parts["brand"]["findings"][0]
        kept = dict(one)
        one.update(title="There are no customer case studies", text="There are none.")
        for s in ("brand", "website"):
            for f in self.parts[s]["findings"]:
                f["matters"] = "It matters to the owner."
        self.save("findings/02-scan-pages.md", "- https://example.com/case-studies/\n- https://example.com/showcase-studio/\n")
        self.write("brand", "website", "seo")
        out = self.done(13)[1]
        self.assertIn("look like the thing you say isn't there: https://example.com/case-studies/. Open", out)
        self.assertIn("write 'you'", out)
        for s in ("brand", "website"):
            for f in self.parts[s]["findings"]:
                f["matters"] = "It matters to you."
        self.write("website")
        one.update(how="Seen. Opened https://example.com/case-studies/, which is empty", text=kept["text"])
        self.write("brand")
        self.assertNotIn("look like the thing", self.done(13)[1])
        one.update(kept)
        self.parts["seo"]["skipped"] = "Not needed"
        self.write("brand", "seo")
        self.refuses(13, "'skipped' is filled in")
        self.parts["seo"]["skipped"] = ""
        self.write("seo")
        self.passes(13)
        self.write("local", "ai", "ads", "social")
        self.refuses(14, "the scan found ad tracking code")
        self.parts["ads"]["e"].append("F501")
        self.write("ads")
        self.passes(14)
        for c in self.parts["tracking"]["channels"]:
            if "nalytics" in c["name"]:
                c.update(status="Unknown", question={"question": "Is it on?", "who": "You", "how": "Look", "changes": "The plan"})
                break
        else:
            self.fail("the example has no analytics channel")
        self.parts["competitors"]["rivals"].append({"name": "Nobody Looked", "url": "https://nobody.example", "goal": "G2"})
        self.write("reviews", "partners", "competitors", "tracking")
        out = self.done(15)[1]
        for words in ("is Unknown, but the scan found it", "nothing is saved about the rival 'Nobody Looked'", "fewer than 2 real firms for G2"):
            self.assertIn(words, out)
        self.scan = Next.scan
        self.save("findings/02-scan.md", self.scan)
        fresh()
        self.parts["start"]["goals"] = good
        self.write("start", "competitors", "tracking")
        self.passes(15)
        thin = self.parts["plan"]["actions"][0]
        thin["steps"] = ["Draft new hero", "Update CTAs"]
        self.write("plan")
        self.refuses(16, "steps are too short to follow")
        thin["steps"] = ["Ask you which of the pages you owns should serve G1 first", "Check each one with a test you runs on a phone"]
        self.parts["brand"]["findings"][0]["matters"] = "It decides which jobs you wants most."
        for a in self.parts["plan"]["actions"]:
            a["phase"] = "90" if a["phase"] == "365" else a["phase"]
        for name in (*guide_next.GROUP, "plan"):
            for a in [a for f in self.parts[name].get("findings", []) for a in f["actions"]] + self.parts[name].get("actions", []):
                if isinstance(a, dict):
                    a["goal"] = ["G1", "G9"]
                    a["phase"] = "90" if a["phase"] == "365" else a["phase"]
        self.write(*guide_next.GROUP, "plan")
        out = self.done(16)[1]
        for words in ("the pages you owns", "jobs you wants most", "uses the codes G1", "no action is for G1 alone", "0 actions for months 4 to 12"):
            self.assertIn(words, out)
        for name in (*guide_next.GROUP, "plan"):
            for a in [a for f in self.parts[name].get("findings", []) for a in f["actions"]] + self.parts[name].get("actions", []):
                if isinstance(a, dict):
                    a.update(copy="", goal="")
        self.write(*guide_next.GROUP, "plan")
        out = self.done(16)[1]
        self.assertIn("have words the owner can paste", out)
        self.assertIn("fewer than 2 actions are for G1", out)

    def test_padding_is_refused(self):
        """What a real AI did to get past the counts: the same filler in every step, and a rating nobody gave it."""
        job = guide_next.Job(self.dir)
        self.under("What the person told me", "\n".join(f"T{n}: {s['showed']}" for n, s in enumerate(contractor()["sources"], 1) if s["kind"] == "Told"))
        self.assertEqual(guide_next.Job(self.dir).padded(contractor()), [])

        def refused(change, words):
            data = contractor()
            change(data)
            out = " ".join(guide_next.Job(self.dir).padded(data))
            self.assertIn(words, out)

        def filler(d):
            for a in d["actions"]:
                a["steps"] = [s.rstrip(".") + " on the relevant service page or in the CRM." for s in a["steps"]]
        refused(filler, "'on the relevant service page or'")
        refused(lambda d: [a.update(copy="Contact us to talk about your next project.") for a in d["actions"][:2]], "2 actions have the same words to paste")
        refused(lambda d: [s["findings"][0].update(title="Profile confirmed") for s in d["sections"][:3]], "3 findings have the same title")
        refused(lambda d: d["plan"].update(intro="One or two sentences on why the plan is in this order") if "plan" in d else d["sections"][0].update(intro="One or two sentences on why the plan is in this order"), "the template's own text")
        refused(lambda d: [s.update(showed="Home page clear.") for s in d["sources"][:12]], "say almost nothing")
        refused(lambda d: [f.update(e=["E1"]) for s in d["sections"] for f in s["findings"]], "rest on the one fact F1")
        refused(lambda d: d["sources"][0].update(kind="Told", showed="The profile has 4.7 stars from 4321 reviews."), "the person told you 4.7, 4321")

    def test_first_reply(self):
        good = self.reply()
        self.assertEqual(guide_next.first_reply(good), [])
        for old, new, words in (("CHECK THESE THREE FIRST", "Beliefs", "CHECK THESE"), ("\nB. ", "\n", "A, B and C"),
                                ("PAUSED at step 5 of 23", "PAUSED", "PAUSED at step"), ("Default:", "", "no default"),
                                ("https://example.com/map", "Google Maps", "no links"), ("| 2 | Who buys it | yes |", "| 2 | Who buys it | |", "belief 2"),
                                ("Acme (acme.com), Bolt (bolt.co.uk), Crane (crane.net)", "Other firms (names not fully confirmed)", "three real firms")):
            self.assertIn(old, good)
            self.assertIn(words, " / ".join(guide_next.first_reply(good.replace(old, new, 1))))

    def test_thin_and_broken_parts(self):
        self.research()
        self.write("start")
        self.passes(12)
        self.save("report/brand.json", "{not json")
        self.assertIn("isn't valid JSON", self.run_it()[1])
        self.parts["brand"]["findings"][0]["text"] = "There are 4321 of them."
        self.write("brand")
        out = self.run_it()[1]
        self.assertIn("4321 isn't in the source", out)
        self.assertIn("report/brand.json, finding", out)
        self.parts, _ = self.example()
        self.parts["brand"]["findings"][0]["e"] = ["F999"]
        self.write("brand")
        self.assertIn("no fact has that number", self.run_it()[1])
        self.parts, _ = self.example()
        self.parts["seo"]["findings"] = []
        self.write("brand", "website", "seo")
        self.refuses(13, "report/seo.json: no findings")
        self.parts, _ = self.example()
        for name in guide_next.GROUP:
            self.parts[name]["channels"] = self.parts[name]["channels"][:2]
        self.write(*guide_next.GROUP)
        self.passes(13, 14, 15)
        self.write("plan")
        self.passes(16)
        self.refuses(17, "channels. 40 is the least")
        self.assertIn("three ways", self.run_it("--short", "channels", "too few")[1])
        self.run_it("--short", "channels", "tried the site, a search and the trade directory: there are no more")
        self.passes(17)


class Scan(unittest.TestCase):
    """The website reader, on a small site served from this computer."""

    PAGES = {"/robots.txt": "User-agent: *\nDisallow: /secret\n\nUser-agent: GPTBot\nDisallow: /\n",
             "/sitemap.xml": "<urlset><url><loc>http://HOST/kitchens/</loc><lastmod>2026-11-02</lastmod></url><url><loc>http://HOST/secret/</loc></url></urlset>",
             "/": "<title>Acme | Homes</title><h1>We help</h1><script>gtag('config','G-ABCDE12345');gtag('config','AW-123456789')</script><a href='/about/'>About</a> 650 programs <!-- 999 clients -->",
             "/about/": "<title>About</title><meta name='description' content='Who we are'><h1>One</h1><h1>Two</h1>560 programs<script type='application/ld+json'>{\"@type\": \"Organization\", \"address\": {\"streetAddress\": \"1 Main St\", \"addressLocality\": \"Salem\"}}</script>",
             "/kitchens/": "<title>Kitchens</title><h1>Kitchens for homes</h1><img src='a.png'>", "/secret/": "<title>Secret</title>"}

    def setUp(self):
        pages, opened = self.PAGES, []

        class Site(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                opened.append(self.path)
                body = pages.get(self.path)
                self.send_response(200 if body else 404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write((body or "no").replace("HOST", self.headers["Host"]).encode())

            def log_message(self, *args):
                pass
        self.opened, self.server = opened, http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir, self.site = pathlib.Path(tmp.name), f"http://127.0.0.1:{self.server.server_port}/"

    def run_it(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return scan.main(["scan.py", str(self.dir), *args])

    def test_reads_the_site(self):
        self.assertEqual(self.run_it(self.site), 0)
        text = (self.dir / "findings/02-scan.md").read_text(encoding="utf-8")
        for words in ("G-ABCDE12345", "AW-123456789", "FOUND analytics F502", "FOUND ads F503", "FOUND schema F504", "Organization",
                      "GPTBot", "1 Main St Salem", "650 programs (/)", "560 programs (/about/)", "newest change 2026-11-02"):
            self.assertIn(words, text)
        self.assertNotIn("999", text)
        pages = (self.dir / "findings/02-scan-pages.md").read_text(encoding="utf-8")
        self.assertIn("Kitchens for homes", pages)
        self.assertNotIn("/secret/", self.opened)
        job = guide_next.Job(self.dir)
        saved, wrong = job.facts()
        self.assertEqual(wrong, [])
        self.assertIn("F501", saved)
        self.assertEqual(job.facts(2)[0], {})
        self.assertEqual(job.scan()["analytics"], "F502")

    def test_rivals_get_their_own_numbers(self):
        self.run_it(self.site)
        self.run_it(self.site, "--rival")
        self.run_it(self.site.replace("127.0.0.1", "localhost"), "--rival")
        saved, wrong = guide_next.Job(self.dir).facts()
        self.assertEqual(wrong, [])
        self.assertTrue({"F501", "F551", "F601"} <= set(saved))

    def test_a_robots_file_that_is_refused_closes_the_site(self):
        real, robots_check.fetch = robots_check.fetch, lambda origin: (None, "robots.txt answered 403")
        self.addCleanup(setattr, robots_check, "fetch", real)
        self.assertEqual(self.run_it(self.site), 1)
        self.assertEqual(self.opened, [])
        self.assertIn("robots.txt answered 403", (self.dir / "findings/02-scan.md").read_text(encoding="utf-8"))

    def test_a_site_that_cannot_be_read(self):
        self.PAGES = {}
        self.server.shutdown()
        self.server.server_close()
        self.assertEqual(self.run_it(self.site), 1)
        self.assertIn("COULDN'T SCAN", (self.dir / "findings/02-scan.md").read_text(encoding="utf-8"))


class Guide(unittest.TestCase):
    def test_a_refusal_for_claude_alone_counts(self):
        text = "User-agent: *\nAllow: /\nUser-agent: Claude-User\nDisallow: /\n"
        old = robots_check.fetch
        robots_check.fetch = lambda origin: (text, None)
        try:
            self.assertEqual(robots_check.main(["x", "https://example.com/a"]), 1)
            self.assertEqual(robots_check.main(["x", "--agent", "Other", "https://example.com/a"]), 0)
        finally:
            robots_check.fetch = old

    def test_example_passes_and_rebuilds_the_same(self):
        folder = ROOT / "examples"
        data = json.loads((folder / "contractor-report.json").read_text(encoding="utf-8"))
        self.assertEqual(check_report.check(data, TODAY), [])
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "copy.html"
            self.assertEqual(build_report.main(["x", str(folder / "contractor-report.json"), str(out)]), 0)
            self.assertEqual(out.read_text(encoding="utf-8"), (folder / "contractor-report.html").read_text(encoding="utf-8"))

    def test_fill_in_page_has_every_section(self):
        page = (ROOT / "templates/page_shell.html").read_text(encoding="utf-8")
        for key in check_report.SECTIONS:
            self.assertEqual(page.count(f'<section id="{key}">'), 1, key)
            self.assertIn(f'href="#{key}"', page)


class Guide(unittest.TestCase):
    """What an AI reads has to survive a page reader that cuts long files."""

    FILES = [ROOT / "AGENTS.md", ROOT / "LINKS.md", ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "templates").iterdir()),
             *sorted((ROOT / "examples").glob("*.md"))]

    def test_every_file_is_short_and_has_its_end_line(self):
        for path in self.FILES:
            text = path.read_text(encoding="utf-8")
            name = path.relative_to(ROOT).as_posix()
            self.assertLessEqual(len(text.encode("utf-8")), 6000, name)
            if path.parent.name == "docs":
                self.assertEqual(text, stamp.stamped(text), f"{name}: run python3 tests/stamp.py")
            elif path.suffix != ".json":
                self.assertTrue(text.rstrip().endswith(f"<!-- END OF FILE: {name} -->"), name)

    def test_links_between_files_work(self):
        for path in self.FILES:
            for link in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", path.read_text(encoding="utf-8")):
                self.assertTrue((path.parent / link).exists(), f"{path.name}: {link}")

    def test_runbook_names_real_files_and_misses_none(self):
        book = (ROOT / "templates/RUNBOOK.md").read_text(encoding="utf-8")
        rows = [r.split("|") for r in re.findall(r"^\| \d+ \|.*$", book, re.M)]
        named = {n.strip() for r in rows for n in r[3].split(",") if n.strip()}
        for name in named:
            self.assertTrue((ROOT / "docs" / f"{name}.md").exists(), name)
        elsewhere = {"REGULATED", "CHARITIES", "SOURCES", "TOOLS", "YOUR_JOB"}
        self.assertEqual({p.stem for p in (ROOT / "docs").glob("*.md")} - named, elsewhere)

    def test_list_of_links_is_complete(self):
        listed = set(re.findall(r"/v[\d.]+/(\S+)", (ROOT / "LINKS.md").read_text(encoding="utf-8")))
        real = {p.relative_to(ROOT).as_posix() for f in ("docs", "templates") for p in (ROOT / f).iterdir()}
        self.assertEqual(real - listed, {"docs/TOOLS.md", "docs/YOUR_JOB.md"})
        self.assertEqual(listed - real, set())

    def test_one_version_everywhere(self):
        version = re.search(r'version: "(.+)"', (ROOT / "CITATION.cff").read_text(encoding="utf-8")).group(1)
        for name in ("README.md", "AGENTS.md", "LINKS.md"):
            found = set(re.findall(r"v(\d+\.\d+\.\d+)", (ROOT / name).read_text(encoding="utf-8")))
            self.assertEqual(found, {version}, name)
        for name in ("templates/RUNBOOK.md", "docs/FIRST_REPLY.md", "docs/HANDOVER.md"):
            found = set(re.findall(r"\b(\d+\.\d+\.\d+)", (ROOT / name).read_text(encoding="utf-8")))
            self.assertEqual(found, {version}, name)


if __name__ == "__main__":
    unittest.main()
