# The tools

For AI agents that can run code. Python 3.8 or later, nothing to install.

| Tool | What it does | Goes online? |
|---|---|---|
| `robots_check.py <address> ...` | Says whether a site lets automated tools open a page | Only for robots.txt |
| **`next.py FOLDER`** | **The one you need.** Says what to do next, checks each step, keeps the runbook, joins the parts and builds the page | Never |
| **`scan.py FOLDER <website>`** | Reads up to 40 public pages, and saves the page list, headings, tracking code, structured data and claims as facts. `--rival` for a competitor, 6 pages | Yes. Obeys robots.txt, never fills in a form |
| `check_report.py report.json` | Refuses a report that can't be traced or acted on | Never |
| `build_report.py report.json report.html` | Checks the report, then builds the designed web page. `--draft` builds it anyway, marked DRAFT | Never |

## What the checker refuses

- A number that isn't in the source its finding points to, even if it's somewhere else in the notes.
- "Not found" with no word on how you looked and how sure you are. For a business under a year old, also with no word on whether that's normal.
- A missing section with no reason, or brand, SEO, AI search, ads, competitors or tracking without a table.
- An Unknown channel without its own open question.
- A mark, grade or percentage in the scorecard.
- An action without steps, an owner, a cost or a measure; a finding that leads nowhere; an empty stage in the plan.
- A promised result.

**It also looks inside:** steps too short to follow, too few words to paste, a goal of the owner's with no actions or no named rivals, a rival nobody looked at, tracking called Unknown when the scan found it, the same filler in several actions, words said to be the owner's that they never wrote, and two questions that are the same.

**The floor:** 40 channels, 25 sources, 15 actions, 18 findings, 3 competitors, findings in every section, and no more than 60% of channels Unknown. It's a floor, not a target: never pad a report to reach it. If there really is less to find, `next.py FOLDER --short channels "the three ways you looked"` lets it through, and the count says so.

**What it can't do.** It can't tell whether a number means what the sentence says, or whether the advice is any good. It skips the word "one" and vague words such as "hundreds". It finds "isn't there" claims by their wording, so an unusual wording can slip past.

If it refuses something that's right, fix the source row so that it shows the number. Don't reword the report to get past it, and don't edit the tool. If you're sure the tool itself is wrong, don't go round in circles: finish everything else, build with `--draft`, and tell the person exactly what it refused and why it's mistaken.

Changed a file in `docs/`? Run `python3 tests/stamp.py` to give it a new code. Test the tools with `python3 -m unittest discover -s tests`.

<!-- END OF FILE: tools/README.md -->
