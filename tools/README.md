# The tools

For AI agents that can run code. Python 3.8 or later, nothing to install.

| Tool | What it does | Goes online? |
|---|---|---|
| `robots_check.py <address> ...` | Says whether a site lets automated tools open a page | Only for robots.txt |
| `check_report.py report.json` | Refuses a report that can't be traced or acted on | Never |
| `finish_check.py RUNBOOK.md report.json report.html` | Says FINISHED, or KEEP GOING and the step to go back to: skipped, swapped or unproven steps, unsaved facts, a thin report | Never |
| `finish_check.py RUNBOOK.md findings/04-first-reply.md` | Says SEND IT, or what the first reply is missing | Never |
| `build_report.py report.json report.html` | Checks the report, then builds the designed web page. `--draft` builds it anyway, marked DRAFT | Never |

## What the checker refuses

- A number that isn't in the source its finding points to, even if it's somewhere else in the notes.
- "Not found" with no word on how you looked and how sure you are. For a business under a year old, also with no word on whether that's normal.
- A missing section with no reason, or brand, SEO, AI search, ads, competitors or tracking without a table.
- An Unknown channel without its own open question.
- A mark, grade or percentage in the scorecard.
- An action without steps, an owner, a cost or a measure; a finding that leads nowhere; an empty stage in the plan.
- A promised result.

**The finish check's floor:** 40 channels, 25 sources, 15 actions, 3 competitors, findings in every section, and no more than 60% of channels Unknown. It's a floor, not a target: never pad a report to reach it. If there really is less to find, a `SHORT` line in the runbook says what was tried, and the check lets it through.

**What it can't do.** It can't tell whether a number means what the sentence says, or whether the advice is any good. It skips the word "one" and vague words such as "hundreds". It finds "isn't there" claims by their wording, so an unusual wording can slip past.

If it refuses something that's right, fix the source row so that it shows the number. Don't reword the report to get past it, and don't edit the tool. If you're sure the tool itself is wrong, don't go round in circles: finish everything else, build with `--draft`, and tell the person exactly what it refused and why it's mistaken.

Changed a file in `docs/`? Run `python3 tests/stamp.py` to give it a new code. Test the tools with `python3 -m unittest discover -s tests`.

<!-- END OF FILE: tools/README.md -->
