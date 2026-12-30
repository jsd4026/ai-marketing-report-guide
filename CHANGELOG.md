# Changes

## 0.17.1 (December 30, 2026)

- **The page is rebuilt after the check.** Step 20 accepted corrections but left the old page in place until someone noticed. It now builds the page again.
- The front page says how Grok's reports compared in our tests.

## 0.17.0 (December 30, 2026)

- **Padding is refused.** In a test, an AI met the length check by adding the same ten words to 48 steps. The tool now refuses filler, repeated findings, the same text to paste twice, and the template's own wording left in place.
- **"You told us" has to be true.** Numbers marked as told by the owner must be in the owner's saved words.
- **A fact has to say something.** Too many like "Home page clear", or one fact holding up more than five findings, are refused.
- The tool reminds the AI not to call the report finished before it prints FINISHED.

## 0.16.0 (December 30, 2026)

- **The guide now reads the website itself.** `tools/scan.py` opens up to 40 pages and saves the page list, headings, tracking code, structured data and claims as facts. In a test, an AI finished every step, but called the tracking "unknown" when it was in the page code, and suggested pages without noticing a similar one was already there.
- **Counts aren't enough, so the tool looks inside.** That report passed every count with steps such as "Draft new hero". Steps too short to follow, and plans with too few words to paste, are now refused.
- **Everything the owner wants gets a plan.** Their goals go in `start.json`. Each needs at least two actions, one of them for that goal alone, and two named rivals that were looked at.
- **Before saying something isn't on the site, look at its page list.** The tool refuses "no case studies" when the site has a page with that name, until the page has been opened.
- **The first reply needs real competitors,** each with its web address.
- The last line shows how many findings, actions, channels and sources there are.

## 0.15.0 (December 30, 2026)

- **One tool now leads the work.** `tools/next.py` says what to do, checks it, keeps the runbook and says what's next. It replaces the finish check and the hand-kept table.
- **The report is written in small files,** one for each section, and each is checked as it's written. In a test, an AI did the research, then gave up when one big file was refused, and wrote a tiny page by hand.
- **Facts are typed once.** The tool makes the source list from the saved findings, and numbers the findings, actions and questions itself.
- **The checker no longer trips on names with digits,** such as B2B, GA4 and ISO 13485, and reads 9k as 9,000. That was our mistake.
- **A plan has 30 actions at most, ten in the first month, and no repeats.** A test run by a small AI wrote 47, too many for an owner with a few hours a month.
- Only the tool can print FINISHED, with a check code the AI has to show you.

## 0.14.0 (December 30, 2026)

- **Proof that each file was opened.** In a test, an AI skipped the file that sets the first reply and worked from the prompt instead. Now every file in `docs/` ends with a code that goes in the runbook, and the finish check compares them.
- **The first reply is checked before it's sent,** and it always says how to answer.
- The prompt no longer describes the first reply in its own words, which is what misled the AI.

## 0.13.0 (December 30, 2026)

- **A finish check.** Where the AI can run code, a new tool compares the work with the runbook. It refuses skipped, reworded or unproven steps, facts that were never saved, a thin report, and a page that isn't the checked one. It names the step to go back to.
- **Every message after your corrections ends with FINISHED, or PAUSED** with the step it's on and what to say next.
- **A failed check means fix it and carry on,** not stop. The AI pauses only at a real limit, and "continue" picks up from the same step.

## 0.12.0 (December 30, 2026)

- **One stop, then it works alone.** After your corrections the AI goes through the rest of the runbook without asking for "continue". It stops early only at a real limit.
- **Findings files:** each fact is saved, with a number and its link, before the next page is opened. The report is written from those files, not from memory, and the last count shows how many were used.
- With no second checker to hand, the AI no longer stops to ask for one. It checks its own work, says so, and gives you the brief at the end.

## 0.11.1 (December 30, 2026)

- **Try to prove every gap wrong** before it goes in the report: a new runbook step, with how to do it in [NOT_FOUND.md](docs/NOT_FOUND.md). A test report made without this guide called three things missing that were there.
- We compared this guide with our [AI Agents Continuity Guide](https://github.com/jsd4026/ai-agents-continuity-guide) and brought over what fits one report: prove a check can find things before trusting "nothing found", number what the owner said and account for every line, look for a mistake everywhere once it turns up, and make the second checker quote what each claim rests on.
- **The first reply now ends with the guide's name and version,** so you can see at once whether the AI is using it.
- The AI may not swap a runbook line for something else. In the same test, one part was quietly replaced.

## 0.11.0 (December 30, 2026)

Everything is now in the prompt and on GitHub. Nobody has to attach a file.

- **The AI sets up a runbook** and works through it, one line at a time. Each line names the files to open and what "done" means. It ends with a count of what's in the finished report.
- **Every guide file is under 6,000 characters.** In our Grok test the page reader cut four longer files at about 7,000 to 7,700 without saying so, and the AI worked from what was left. A test now refuses a longer file.
- AIs that can run commands download the whole guide first. Others open each file when its step comes.
- [LINKS.md](LINKS.md) gives the full address of every file, for AIs that can only open a link they've been shown.
- The long pages were split, not cut: the checks, channels and rules are the same.
- `ALL_IN_ONE.md` is gone. The fill-in page for AIs that can't run code is now a short, simpler one.

## 0.10.3 (draft)

From a test in Grok, which could make files and run code but handed over a short summary in the chat.

- The prompt itself now asks for the finished web page, all eleven sections, and no shortening to fit one reply.
- "Use the same headings in the chat" was an easy way out. It's now the last resort, and the full content is still needed.
- The AI has to try its tools before saying it can't do something, and can't go on with a guide file that was cut short.
- A completion table, filled in by counting, comes before the report may be called ready.
- The first action has to serve what the owner said they want, unless something is causing trouble now.
- What to paste when an AI gives you a short report.

## 0.10.2 (draft)

Compared with what high-end marketing firms deliver.

- The report now says who to win and what to tell them, and lists the numbers to watch each month.
- The AI asks for the owner's own numbers by name, and says what each one shows.
- With the owner's own figures, the report can show what an action could be worth. It still never promises a result.
- Charities have their own page section: several audiences, giving, trust, season, stories and rules. Tested on one.
- Counting SPF records is now part of the email check.
- Before writing, the AI reads back through its notes so that nothing big is left out. In the charity test, a closed site was.
- Prompts for after the report: a walk through the first 30 days, and a monthly review.

## 0.10.1 (draft)

Fixes from an outside review of 0.10.0.

- The robots check now looks at the rules for Claude as well as the rules for everyone. Before, a site that refused only Claude was passed as allowed. In our own tests that was one site out of 66.
- Setup page corrected: Claude chat and Cowork are now one.
- New checks: price and offer, YouTube, press, and the platforms each kind of business lives on. Google Ad Grants for charities.
- Rules for tax, health, lab tests and medical products moved to their own page, read only when needed.
- The fill-in page now has all eleven sections ready.
- The example report's data file is included, so anyone can rebuild and check it. Its pictures are smaller.
- The AI keeps a dated copy of what it relied on, and checks for a newer version of this guide.

## 0.10.0 (draft)

The first full test on a real client showed that 0.9.0 made reports that were correct but thin: a plain text page, few actions, one light check of search, and nothing on ads or AI search. Its own limits caused that.

- The report is now a designed web page, with a menu, charts, screenshots and a clean printout.
- Eleven sections, always. New: SEO in depth, local search, AI search, ads, social, partners and tracking.
- A channel map, a scorecard of verdicts (never marks), and an open question for every unknown.
- A growth plan for a year, with no limit on actions. Each one has steps, words to use and a measure.
- Every "not found" says how we looked and how sure we are.
- Rules for AIs that can't see web pages, and a ready-made page for AIs that can't run code.
- Marketing limits for tax preparers, test makers, drug developers, laboratories and health businesses.
- A finished example report.
- A setup page: Claude first, then what differs in other AIs.
- A check by somebody who didn't write the report is now a step, with a ready-made brief.
- Tested with Claude on a contractor, an online shop and an accounting firm (twice). The separate check found mistakes that mattered in all four reports, and each lesson went into this guide. The last fixes haven't been through another full test, and no business owner has yet used it alone from start to finish.
- Robots.txt is checked before any page is opened. A person does the rest from one short list.


## 0.9.0 (draft)

First version. Tested with Claude on three real businesses (a trade, an online shop and a regulated service), once as far as a full report. Not yet tested end to end by a business owner who hadn't seen it before: version 1.0.0 waits for that.

<!-- END OF FILE: CHANGELOG.md -->
