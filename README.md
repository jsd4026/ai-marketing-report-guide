# AI Marketing Report Guide

**Give your AI a website address. Check what it learned. Get a professional marketing report and a 12-month growth plan, with facts you can trust.**

**Built and tested with Claude.** Best in Claude Code. It's meant to work in ChatGPT, Grok and other AIs that can read web pages too. Our one Grok test came out too short; this version is written to fix that, and hasn't been tried there again yet. [What to expect from each](docs/TOOLS.md). Version **0.10.3**: a draft.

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
Create a marketing report for my business using the AI Marketing Report Guide:
https://github.com/jsd4026/ai-marketing-report-guide/tree/v0.10.3
Use only that official address, or the ALL_IN_ONE.md file if I've attached it. Start with
AGENTS.md and follow it. Get the exact text, not a web summary: every guide file ends with
an END OF FILE line. If that line is missing, get the rest or ask me for ALL_IN_ONE.md.
First research my business. Then show me what you believe and what you couldn't find out,
and stop. Don't write the report until I've corrected it.
After that, give me the finished report as one web page file (HTML), with all eleven
sections, the full channel map and the growth plan. Don't shorten it to fit one reply:
work in parts, and tell me when to say "continue".
My website:
```

**3. Correct what it got wrong, then say go.** It shows you a short list of what it believes: what you sell, where, to whom, and who you compete with. Fix it, answer up to five questions, and it writes the report.

**Can't open links?** Download [ALL_IN_ONE.md](ALL_IN_ONE.md), attach it to the chat, and paste the same prompt.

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
| End | Do the [10-minute check](docs/YOUR_JOB.md) before you act or send it to a client | 10 min |

---

## What's in here

| File | In plain words |
|---|---|
| [AGENTS.md](AGENTS.md) | The steps the AI follows. AI agents start here |
| [docs/FIRST_REPLY.md](docs/FIRST_REPLY.md) | How the AI shows what it believes, and stops |
| [docs/CHANNELS.md](docs/CHANNELS.md) | Every channel to look at, and the free tool for each |
| [docs/CHECKS.md](docs/CHECKS.md) | How the main checks go wrong |
| [docs/BUSINESS_TYPES.md](docs/BUSINESS_TYPES.md) | What changes for a local trade, an online shop, a regulated firm and others |
| [docs/REGULATED.md](docs/REGULATED.md) | Fields where the law limits marketing itself, such as tax and health |
| [docs/REPORT.md](docs/REPORT.md) | What the report contains, and what a good action looks like |
| [docs/QUALITY.md](docs/QUALITY.md) | How the AI checks its own work, and what only a person can judge |
| [docs/TOOLS.md](docs/TOOLS.md) | Setup for Claude, and what differs in other AIs |
| [docs/YOUR_JOB.md](docs/YOUR_JOB.md) | Your part, on one page |
| [docs/SOURCES.md](docs/SOURCES.md) | Where the facts in this guide come from |
| [examples/](examples/) | A finished report, and three made-up first replies |
| [tools/](tools/) | For coding agents: builds the web page, and refuses a report with missing sources, unexplained gaps or dead links |

## Building something that has to keep working?

If you turn an action into a tool or a weekly AI job, set it up with our sister guide, the [AI Agents Continuity Guide](https://github.com/jsd4026/ai-agents-continuity-guide). You don't need it for the report.

## License

Words: [CC BY 4.0](LICENSE). Use them, including for paid client work, with credit to "AI Marketing Report Guide" and a link. Code in `tools/` and `tests/`: [MIT](LICENSE-CODE).

<!-- END OF FILE: README.md -->
