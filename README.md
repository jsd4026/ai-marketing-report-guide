# AI Marketing Report Guide

**Give your AI a website address. Check what it learned. Get a professional marketing report and a 12-month growth plan, with facts you can trust.**

**Built and tested with Claude.** Best in Claude Code. It's meant to work in ChatGPT, Grok and other AIs that can read web pages too. Our one Grok test came out too short; this version is written to fix that, and hasn't been tried there again yet. [What to expect from each](docs/TOOLS.md). Version **0.13.0**: a draft.

---

**In a hurry? [Go straight to the prompt](#how-to-use-it-3-steps).**

## Why you should care

Ask any AI for a marketing report and you'll get one in minutes. It will look professional. Some of it will be wrong, and nothing on the page will tell you which part.

These are real mistakes from our own reports. Each number had a real source. It just measured the wrong thing.

| What the report said | What was true | Why it happened |
|---|---|---|
| Almost every page is about one topic | Far fewer pages were | The count included the menu at the top of every page |
| A page is 8,000 words long | It was about 5,400 | The count included the header, footer and pop-ups |
| The site uses three review apps | It used none of them | Their names only appeared inside another app's code |

You know your business. You'd catch mistakes like these quickly, **if the AI had shown you what it believed before writing the report.** That's the main idea here.

---

## How to use it (3 steps)

**1. Open the Claude desktop app, choose the Code tab, and pick a new, empty folder.** You won't write any code: you type to Claude there as you would anywhere else. It's where we tested the full result. Claude in a web browser or on a phone works too, but it may not see your website as a visitor does, so send it the screenshots it asks for. [Which one to use](docs/TOOLS.md).

**2. Paste this, with your website on the last line:**

```text
Create a marketing report for my business using this guide, only from this address:
https://github.com/jsd4026/ai-marketing-report-guide/tree/v0.13.0
Start here: https://raw.githubusercontent.com/jsd4026/ai-marketing-report-guide/v0.13.0/AGENTS.md
If you can run commands, download the whole guide. If not, open each
file when its step comes, and check that you can see its END OF FILE line.
Set up the runbook and findings files it describes. First show me what you believe about my
business, then stop once so I can correct it. After that, work by yourself through every line
to the end. Save what you find as you go, and write from those files, not from memory. Don't
stop to report progress or ask if you should go on. If a check fails, fix it and carry on.
Only at a real limit, pause, tell me where you are, and I'll say "continue". End each message
with PAUSED or FINISHED. The finished report is a web page file (HTML), not a summary.
My website:
```

**3. Correct what it got wrong, then say go.** It shows you a short list of what it believes: what you sell, where, to whom, and who you compete with. Fix it, answer up to five questions, and it writes the report.

**After that it should work on its own to the end.** If a message ends PAUSED, reply "continue". If it gives you a short report in the chat, paste the line from [Setup](docs/TOOLS.md).

---

## What you get

A designed web page you can click through, print or send, with:

1. **A summary** you can read in two minutes, with what to do first.
2. **What's already working,** so nobody breaks it.
3. **A scorecard and a channel map:** every way customers could find you, and where each one stands.
4. **Eleven sections:** brand, website, SEO, local search, AI search (AEO and GEO), ads, social, reviews, partners, competitors and tracking.
5. **A growth plan** for 30, 60 and 90 days and the rest of the year. Each action has steps, an owner, a cost level, words you can use and a way to tell it worked.
6. **Open questions,** and exactly how to answer each one.
7. **The evidence** behind every fact, one click away.

**Want it closer to what a paid firm would do?** Share a few of your own numbers when it asks, such as your Google search and listing figures. A firm would ask for the same. Remove customer details first.

It uses free tools only. It won't promise results, invent your traffic or guess what a competitor spends.

## Your part (about 30 minutes, our estimate)

| When | What you do | About |
|---|---|---|
| Start | Paste the prompt | 1 min |
| First reply | Correct the list, answer the questions, look at a few pages AI can't open | 20 min |
| Middle | Nothing, or "continue" if it hits a limit | 1 min |
| End | Do the [10-minute check](docs/YOUR_JOB.md) before you act or send it to a client | 10 min |

---

## What's in here

| File | In plain words |
|---|---|
| [AGENTS.md](AGENTS.md) | Where the AI starts |
| [templates/RUNBOOK.md](templates/RUNBOOK.md) | The list of steps the AI copies, works through and ticks off |
| [docs/](docs/) | Short files, one or two for each step: what to look at, how checks go wrong, how to write the plan |
| [docs/TOOLS.md](docs/TOOLS.md) | Setup for Claude, and what differs in other AIs |
| [docs/YOUR_JOB.md](docs/YOUR_JOB.md) | Your part, on one page |
| [docs/SOURCES.md](docs/SOURCES.md) | Where the facts in this guide come from |
| [examples/](examples/) | A finished report, and three made-up first replies |
| [tools/](tools/) | For AIs that can run code: build the web page, and refuse a report with missing sources or dead links |

## Building something that has to keep working?

If you turn an action into a tool or a weekly AI job, set it up with our sister guide, the [AI Agents Continuity Guide](https://github.com/jsd4026/ai-agents-continuity-guide). You don't need it for the report.

## License

Words: [CC BY 4.0](LICENSE). Use them, including for paid client work, with credit to "AI Marketing Report Guide" and a link. Code in `tools/` and `tests/`: [MIT](LICENSE-CODE).

<!-- END OF FILE: README.md -->
