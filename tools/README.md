# The tools

For AI agents that can run code. Python 3.8 or later, nothing to install.

| Tool | What it does | Goes online? |
|---|---|---|
| `robots_check.py <address> ...` | Says whether a site lets automated tools open a page | Only for robots.txt |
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

**What it can't do.** It can't tell whether a number means what the sentence says, or whether the advice is any good. It skips the word "one" and vague words such as "hundreds". It finds "isn't there" claims by their wording, so an unusual wording can slip past.

If it refuses something that's right, fix the source row so that it shows the number. Don't reword the report to get past it, and don't edit the tool. If it's still wrong, build with `--draft` and tell the person what it refused and why you think it's mistaken.

Test the tools with `python3 -m unittest discover -s tests`.

<!-- END OF FILE: tools/README.md -->
