import datetime
import json
import pathlib
import re
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sample import fresh  # noqa: E402  (also puts tools/ on the path)
import build_report  # noqa: E402
import check_report  # noqa: E402
import finish_check  # noqa: E402
import stamp  # noqa: E402
import robots_check  # noqa: E402

TODAY = datetime.date(2026, 12, 29)
ROOT = pathlib.Path(__file__).resolve().parent.parent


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

    def test_template_is_refused(self):
        self.assertTrue(problems(json.loads((ROOT / "templates/report.json").read_text(encoding="utf-8"))))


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


class Finish(unittest.TestCase):
    """A finished job passes. The same job with one thing left undone doesn't."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.data = json.loads((ROOT / "examples/contractor-report.json").read_text(encoding="utf-8"))
        for section in self.data["sections"]:
            section.pop("images", None)
        book = (ROOT / "templates/RUNBOOK.md").read_text(encoding="utf-8")
        book = re.sub(r"^(\| (?:\d|1\d|2[01]) \|.*\| )\|$", lambda m: f"{m.group(1)}DONE: seen in the file{self.codes(m.group(1))} |", book, flags=re.M)
        book = book.replace("[Their exact words", "T1: yes, that's right\n[Their exact words")
        book = book.replace("[Each with its source]", "\n".join(f"{n}. A fact that matters to this business, F{n}" for n in range(1, 11)))
        head, count = book.split("## Count, from the finished file")
        self.book = head + "## Count, from the finished file" + re.sub(r"\| \|$", "| counted |", count, flags=re.M)
        links = [s["url"] for s in self.data["sources"] if s.get("url")]
        self.saved = {f"{n:02d}": [f"F{n * 100 + i} | what it showed | {u} | 2026-12-14 | words | Seen | High" for i, u in enumerate(links[k::5])]
                      for k, n in enumerate((2, 7, 8, 9, 10))}

    @staticmethod
    def codes(row):
        names = [n.strip() for n in row.split("|")[3].split(",") if n.strip()]
        return "".join(", " + re.search(r"Code: (\w+)", (ROOT / f"docs/{n}.md").read_text(encoding="utf-8")).group(1) for n in names)

    def reply(self, text=None):
        if text is None:
            text = re.search(r"```text\n(.*?)```", (ROOT / "docs/FIRST_REPLY.md").read_text(encoding="utf-8"), re.S).group(1)
            text = re.sub(r"\| +(?=\|)", "| yes ", text).replace("[link, ready to click]", "https://example.com/map")
        (self.dir / "RUNBOOK.md").write_text(self.book, encoding="utf-8")
        (self.dir / "reply.md").write_text(text, encoding="utf-8")
        return text, " / ".join(why for _, why in finish_check.first_reply(self.dir / "RUNBOOK.md", self.dir / "reply.md"))

    def test_first_reply(self):
        good, found = self.reply()
        self.assertEqual(found, "")
        for old, new, words in (("CHECK THESE THREE FIRST", "Beliefs", "CHECK THESE"), ("\nB. ", "\n", "A, B and C"),
                                ("PAUSED at step 5 of 23", "PAUSED", "PAUSED at step"), ("Default:", "", "no default"),
                                ("https://example.com/map", "Google Maps", "no links"), ("| 2 | Who buys it | yes |", "| 2 | Who buys it | |", "belief 2")):
            self.assertIn(old, good)
            self.assertIn(words, self.reply(good.replace(old, new, 1))[1])
        self.step(3, "DONE: planned it from the prompt")
        self.assertIn("no code from FIRST_REPLY, QUESTIONS", self.reply(good)[1])

    def test_file_not_opened(self):
        self.step(16, "DONE: 30 actions, all complete")
        self.catches(16, "no code from ACTIONS")

    def left(self):
        (self.dir / "findings").mkdir(exist_ok=True)
        for n, facts in self.saved.items():
            (self.dir / f"findings/{n}-facts.md").write_text("\n".join(facts), encoding="utf-8")
        (self.dir / "RUNBOOK.md").write_text(self.book, encoding="utf-8")
        (self.dir / "report.json").write_text(json.dumps(self.data), encoding="utf-8")
        page = self.dir / "report.html"
        if not page.exists():
            page.write_text(build_report.Page(self.data, self.dir).build(), encoding="utf-8")
        return finish_check.check(self.dir / "RUNBOOK.md", self.dir / "report.json", page)

    def catches(self, line, words):
        found = self.left()
        self.assertTrue(any(n == line and words in why for n, why in found), f"wanted line {line} '{words}', got {found}")

    def step(self, n, status):
        changed = re.sub(rf"^(\| {n} \|.*\| )DONE: seen.*\|$", lambda m: m.group(1) + status + " |", self.book, flags=re.M)
        self.assertNotEqual(changed, self.book)
        self.book = changed

    def test_finished_job_passes(self):
        self.assertEqual(self.left(), [])

    def test_step_not_done(self):
        self.step(8, "NEXT")
        self.catches(8, "not done yet")

    def test_done_without_proof(self):
        self.step(9, "DONE")
        self.catches(9, "no proof")

    def test_blocked(self):
        self.step(16, "BLOCKED: I ran out of room for this")
        self.catches(16, "BLOCKED")

    def test_blocked_is_fine_where_a_picture_is_needed(self):
        self.step(21, "BLOCKED: this app can't show me a page as a picture" + self.codes("| 21 | Look | QUALITY |"))
        self.assertEqual(self.left(), [])

    def test_swapped_and_missing_steps(self):
        self.book = self.book.replace("| 9 | Social, reviews, partners, tracking |", "| 9 | What is missing |")
        self.book = re.sub(r"^\| 16 \|.*\n", "", self.book, flags=re.M)
        self.catches(9, "changed")
        self.catches(16, "missing")

    def test_facts_not_saved(self):
        self.saved["10"] = []
        self.catches(10, "0 facts saved")
        self.catches(12, "never saved")

    def test_persons_words_and_count(self):
        self.book = self.book.replace("T1: yes, that's right", "").replace("| counted |", "| |", 1)
        self.catches(5, "own words")
        self.catches(22, "count table")

    def test_thin_report(self):
        self.data["channels"] = [c for c in self.data["channels"] if c["status"] != "Unknown"]
        for q in self.data["discovery"]:
            q.pop("channel", None)
        self.catches(7, "thin")
        self.book += "\nSHORT channels: too few"
        self.catches(7, "thin")
        self.book += "\nSHORT channels: tried the site, a search and the trade directory. There are no more"
        self.assertEqual(self.left(), [])

    def test_page_that_is_not_the_report(self):
        (self.dir / "report.html").write_text("<h1>A short summary</h1>", encoding="utf-8")
        self.catches(19, "web page")

    def test_nothing_there(self):
        self.assertEqual(finish_check.main(["x", str(self.dir / "no.md"), "a", "b"]), 1)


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

    def test_channel_count_is_right(self):
        rows = 0
        for n in (1, 2, 3):
            part = (ROOT / f"docs/CHANNELS_{n}.md").read_text(encoding="utf-8").split("\n### ", 1)[1]
            rows += sum(1 for r in part.splitlines() if r.startswith("| ") and not r.startswith("| Channel"))
        self.assertIn(f"The {rows} rows", (ROOT / "templates/RUNBOOK.md").read_text(encoding="utf-8"))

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
