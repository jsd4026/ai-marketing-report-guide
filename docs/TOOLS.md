# Setup for your AI

**One guide and one prompt for every AI.** What changes is how much of the work the AI can do by itself. Checked December 29, 2026. These apps change often, so trust what you see on your screen over this page.

## Claude (start here: it's the one we've tested)

| Where | What you get | Before you start |
|---|---|---|
| **Claude desktop app, Code tab** | **The full result, and the one we've tested.** It runs the robots check, takes the pictures, builds the page, runs the checker and can start a separate helper to check the report. You don't write any code | Open a new, empty folder for the report |
| **Claude desktop app, ordinary conversation** | Should be close to the full result: it can use a folder, run code and open websites in a browser. **Not tested yet.** Claude Cowork is now part of this. If you still see separate "Chat" and "Cowork" choices, pick Cowork | Give it a new, empty folder. If a website is blocked, let it carry on: it adds that page to your hand checks |
| **Claude in a web browser or on a phone** | It can research and write, but it may not see your website the way a visitor does, or run our tools. **Send it the home page screenshots it asks for.** In our test of a Claude with no browser or code, its first recommendation was wrong without them. With them the report was far better, though the check still found mistakes to fix | Turn on web search. Attach [ALL_IN_ONE.md](../ALL_IN_ONE.md) if it can't open the link |

**Which model:** use the strongest one your plan offers for the report. A faster one is fine for collecting pages.

**The separate check:** in Claude Code, ask for a helper that didn't write the report. Anywhere else, open a **new chat**, attach the report and paste the checking prompt from [QUALITY.md](QUALITY.md). Don't skip this: it found mistakes that mattered in all five test reports we've had checked.

**If Claude stops partway:** say "carry on from the last finished part". The corrected list is saved, so nothing has to be agreed again.

## Other AIs

The method is the same, so there's no separate version to keep up to date. Only Grok has been tried, once, with version 0.10.2. Expect these differences:

| AI | What to know |
|---|---|
| **ChatGPT** | Use a mode that can browse and create files. If it can't run the tools, ask for the report as one HTML file, as [REPORT.md](REPORT.md) describes |
| **Grok** | In our one test it stopped for corrections, as it should. Then it gave a short summary in the chat instead of the web page, although it could make files. It had also read shortened copies of the guide. Version 0.10.3 is written to prevent both, and hasn't been tried again yet. Attach [ALL_IN_ONE.md](../ALL_IN_ONE.md) to be safe |
| **Codex, Cursor, Grok's command-line tool** | They can run code, so follow the Claude Code row. Pictures and browsing depend on your setup |
| **Any other** | Attach ALL_IN_ONE.md. If it can't open websites at all, don't use it for this |

**Three signs it isn't following the guide:**

- It writes the report without stopping for your corrections. Paste: *"Stop. Show me what you believe first, and wait for my corrections."*
- It gives you a number with no source. Paste the matching line from [YOUR_JOB.md](YOUR_JOB.md).
- It gives you a short report in the chat, or offers the web page "on request". Paste: *"This isn't the finished report. Open AGENTS.md again, fill in the table in step 6 by counting, finish every line that falls short, and give me the web page file. Work in parts if you need to."*

Tried it with another AI? [Tell us what happened](../CONTRIBUTING.md).

<!-- END OF FILE: docs/TOOLS.md -->
