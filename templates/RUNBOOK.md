# Runbook: [business]

Guide version: 0.17.0

**AI, if you can run code:** `tools/next.py` keeps this table. Don't edit it yourself. Write only under the headings below it.

**If you can't run code:** keep this up to date yourself. Take the first line that isn't DONE, open the files it names, and work until its test passes. Mark it `DONE: `, the code from the last line of each file it names, and the proof ("DONE: codes 3f9a, 81bc. 14 facts, F9 to F22"). No code means you didn't open the file. Then start the next line in the same reply. Never leave a line out, reword it or swap it. **Can't make files either?** Keep it in the chat. End each reply with the lines you changed, the facts you found and the next line.

| # | Do | Open first (in docs/) | Done means | Status and proof |
|---|---|---|---|---|
| 1 | Try the tools | | You've tried to run a command, make a file and see a page as a picture. The proof says which worked | |
| 2 | Right business, first research | RESEARCH_1, ROBOTS, BUSINESS_MIXES | Site, name and listing match. About 20 pages noted, each with date and source | |
| 3 | Plan the first reply | FIRST_REPLY, QUESTIONS | Up to ten beliefs, the unknowns, five questions at most, hand checks with links. No search tool? The hand checks ask the person to try three buyer phrases | |
| 4 | Write the first reply | FIRST_REPLY | In exactly that format, with no findings or advice. Saved as `findings/04-first-reply.md` | |
| 5 | **Send it. STOP. Wait for corrections** | | The person has answered. Their words are saved below | |
| 6 | Rules and business type | BUSINESS_TYPES_1, BUSINESS_TYPES_2 | Seven answers written. Rules opened at the official page | |
| 7 | Look deeper: brand, website | RESEARCH_2, CHANNELS_1, CHECKS_1, TRAPS, NOT_FOUND | Every channel row there has a status, and F rows or the reason there are none | |
| 8 | Search, local, AI search, ads | CHANNELS_2, CHECKS_2 | The same. 8 to 12 buyer phrases tried. No search tool? Use what the person found, or mark it Unknown | |
| 9 | Social, reviews, partners, tracking | CHANNELS_3 | The same | |
| 10 | Competitors | CHANNELS_3 | At least two real firms for each thing the owner wants more of. The same checks for each, with sources | |
| 11 | Try to prove every gap wrong. Then the ten facts that matter most | NOT_FOUND, RESEARCH_2 | Each gap looked for again, and nothing in the notes says the opposite. The ten are listed below | |
| 12 | Start the report | REPORT | `report/start.json` is written, with everything the owner wants under `goals` | |
| 13 | Sections: brand, website, seo | SECTIONS, ACTIONS | Each is in its own file in `report`, with a judgment, findings, actions, its channel rows, and a table where SECTIONS asks for one | |
| 14 | Sections: local, ai, ads, social | SECTIONS | The same | |
| 15 | Sections: reviews, partners, competitors, tracking | SECTIONS | The same | |
| 16 | Growth plan. As much care as all the findings: it's what the owner pays for | ACTIONS | `report/plan.json` adds what no finding asked for. At least 15 actions, in all four stages | |
| 17 | Channel map and open questions | CHANNELS_1, CHANNELS_2, CHANNELS_3 | Every row that fits is in its section's file, with a status. One open question for each Unknown | |
| 18 | Summary, last | REPORT | `report/summary.json`. The first action fixes real trouble, or brings what the owner wants most | |
| 19 | Build the web page | | The tool has made `report.html`. Never write it by hand if you can run code | |
| 20 | Check it | QUALITY, REVIEW | Someone who didn't write it checked it. No helper? Check it yourself and say so in the report. Mistakes fixed | |
| 21 | Look at the page | QUALITY | Seen at phone and computer width, every menu link clicked | |
| 22 | Prove it's finished | | Every step above is done, and the tool built the page from the parts as they are now | |
| 23 | Hand it over | HANDOVER | The person has the file | |

## What the person told me
[Their exact words, numbered T1, T2 and so on. For a screenshot, what it shows: "T4, their screenshot: ...". These beat anything you read. Never reopen one]

## The ten facts that matter most
[Each with its source]

## Mistakes found on the way
[One line each: what was wrong, and where else you looked for the same mistake]

<!-- END OF FILE: templates/RUNBOOK.md -->
