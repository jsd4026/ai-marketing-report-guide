# Runbook: [business]

Guide version: 0.14.0

**AI:** copy this, and keep it up to date. Read it at the start of every turn. End every message with the status line from AGENTS.md. Take the first line that isn't DONE, open the files it names, and work until its test passes. Then start the next line in the same reply. Mark it `DONE: `, the code from the last line of each file it names, and the proof ("DONE: codes 3f9a, 81bc. 14 facts, F9 to F22"). No code means you didn't open the file. Can't do it even another way (such as pictures, in an app that can't show them)? `BLOCKED: ` and why, then carry on. Never leave a line out, reword it or swap it.

Facts go in `findings/`, one file for each line, saved before you open the next page.

**No files?** Then do lines 6 to 23 in as few replies as you can. End each with the lines you changed, the facts you found, and the next line.

I can: run commands [yes/no, tried how] · make files [ ] · see pages as pictures [ ] · get a separate checker [ ]

| # | Do | Open first (in docs/) | Done means | Status and proof |
|---|---|---|---|---|
| 1 | Try the tools, start this file | | The line above is filled in | |
| 2 | Right business, first research | RESEARCH_1, ROBOTS, BUSINESS_MIXES | Site, name and listing match. About 20 pages noted, each with date and source | |
| 3 | Plan the first reply | FIRST_REPLY, QUESTIONS | Up to ten beliefs, the unknowns, five questions at most, hand checks with links. No search tool? The hand checks ask the person to try three buyer phrases | |
| 4 | Send the first reply | FIRST_REPLY | In exactly that format, with no findings or advice. Save it as `findings/04-first-reply.md` first. If you can run code, `tools/finish_check.py RUNBOOK.md findings/04-first-reply.md` says SEND IT | |
| 5 | **STOP. Wait for corrections** | | The person has answered. Their words are saved below | |
| 6 | Rules and business type | BUSINESS_TYPES_1, BUSINESS_TYPES_2 | Seven answers written. Rules opened at the official page | |
| 7 | Look deeper: brand, website | RESEARCH_2, CHANNELS_1, CHECKS_1, TRAPS, NOT_FOUND | Every channel row there has a status, and F rows or the reason there are none | |
| 8 | Search, local, AI search, ads | CHANNELS_2, CHECKS_2 | The same. 8 to 12 buyer phrases tried. No search tool? Use what the person found, or mark it Unknown | |
| 9 | Social, reviews, partners, tracking | CHANNELS_3 | The same | |
| 10 | Competitors | CHANNELS_3 | Three to six, the same checks for each, with sources | |
| 11 | Try to prove every gap wrong. Then the ten facts that matter most | NOT_FOUND, RESEARCH_2 | Each gap looked for again, and nothing in the notes says the opposite. The ten are listed below | |
| 12 | Start the report | REPORT, SECTIONS | The report file exists, with its sources | |
| 13 | Sections: brand, website, seo | SECTIONS | Each has a judgment, findings with sources, and a table where SECTIONS asks for one | |
| 14 | Sections: local, ai, ads, social | SECTIONS | The same | |
| 15 | Sections: reviews, partners, competitors, tracking | SECTIONS | The same | |
| 16 | Growth plan. As much care as all the findings: it's what the owner pays for | ACTIONS | Every action has why, owner, effort, cost, steps and a measure. All four stages filled | |
| 17 | Scorecard, channel map, what works, open questions | REPORT | One open question for each Unknown | |
| 18 | Summary, last | REPORT | The first action fixes real trouble, or brings what the owner wants most | |
| 19 | Build the web page | REPORT | The file opens. If you can run code, the checker passes | |
| 20 | Check it | QUALITY, REVIEW | Someone who didn't write it checked it. No helper? Don't stop: check it yourself, say so in the report, and hand over the brief at the end. Mistakes fixed, page built again, checker passes again | |
| 21 | Look at the page | QUALITY | Seen at phone and computer width, every menu link clicked | |
| 22 | Prove it's finished | | The table below is filled in from the finished file. If you can run code, `tools/finish_check.py` says FINISHED. If it says KEEP GOING, fix the line it names and run it again | |
| 23 | Hand it over | HANDOVER | The person has the file | |

## What the person told me
[Their exact words, numbered T1, T2 and so on. These beat anything you read. Never reopen one]

## The ten facts that matter most
[Each with its source]

## Mistakes found on the way
[One line each: what was wrong, and where else you looked for the same mistake]

## Count, from the finished file
| Part | Needed | Found |
|---|---|---|
| Channel map | The 52 rows, less those left out with a reason | |
| Sections | 11, each with findings or a reason | |
| Tables | Who to win, phrases, AI questions, ads, competitors, numbers to watch, the year on one page | |
| Competitors | 3 to 6 | |
| Actions | All complete, out of | |
| First action | Fixes real trouble, or brings what the owner wants most | |
| What the person told me | Every T line used in the report, or the reason it isn't | |
| Checked by | Someone who didn't write it, or the report says nobody did | |
| Unknown channels, open questions | One each | |
| Sources | Each with link, date and what was counted | |
| Findings | F rows saved, F rows used, and why the rest weren't. Count with code if you can | |

If a line falls short, go back to its step (channels 7 to 10, sections and tables 12 to 15, actions 16, questions 17, summary 18). Didn't work? Try a different way. Out of room? Pause, and carry on at "continue".

**Really not there to find?** After three different ways, add a line here, such as `SHORT sources: ` and the three ways you tried. It works for channels, sources, actions and competitors. Say so in the report. Show this table to the person when you hand over.

<!-- END OF FILE: templates/RUNBOOK.md -->
