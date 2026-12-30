# Setup for your AI

**One guide and one prompt for every AI.** What changes is how much of the work the AI can do by itself. Checked December 29, 2026. These apps change often, so trust what you see on your screen over this page.

## Claude (start here: it's the one we've tested)

| Where | What you get | Before you start |
|---|---|---|
| **Claude desktop app, Code tab** | **The full result, and the one we've tested.** It runs the robots check, takes the pictures, builds the page, runs the checker and can start a separate helper to check the report. You don't write any code | Open a new, empty folder for the report |
| **Claude desktop app, ordinary conversation** | Should be close to the full result: it can use a folder, run code and open websites in a browser. **Not tested yet.** Claude Cowork is now part of this. If you still see separate "Chat" and "Cowork" choices, pick Cowork | Give it a new, empty folder. If a website is blocked, let it carry on: it adds that page to your hand checks |
| **Claude in a web browser or on a phone** | It can research and write, but it may not see your website the way a visitor does, or run our tools. **Send it the home page screenshots it asks for.** In our test of a Claude with no browser or code, its first recommendation was wrong without them. With them the report was far better, though the check still found mistakes to fix | Turn on web search.  |

**Which model:** use the strongest one your plan offers for the report. A faster one is fine for collecting pages.

**The separate check:** in Claude Code, ask for a helper that didn't write the report. Anywhere else, open a **new chat**, attach the report and paste the checking prompt from [REVIEW.md](REVIEW.md). Don't skip this: it found mistakes that mattered in all five test reports we've had checked.

**If Claude stops partway:** say "continue". It keeps a runbook, so nothing has to be agreed again.

## Other AIs

The method is the same, so there's no separate version to keep up to date. Only Grok has been tried, once, with version 0.10.2. Expect these differences:

| AI | What to know |
|---|---|
| **ChatGPT** | Use a mode that can browse and create files. If it can't run the tools, ask for the report as one HTML file, as [REPORT.md](REPORT.md) describes |
| **Grok** | In our one test, on 0.10.2, it stopped for corrections as it should. Then it gave a short summary in the chat, although it could make files and run code. Its page reader had also cut four guide files short. Version 0.11.0 is built to prevent both: short files, and a runbook. Later, in a small test of the runbook with findings files, it opened five pages, saved 15 facts and built a page from them in one reply. With 0.13.0 it skipped the file that sets the first reply, and admitted it when asked. With 0.14.0 the first reply was good, but it gave up at the report file and wrote a tiny page by hand. With 0.15.0 it finished every step in one run, but the report was shallow. With 0.16.0 it covered every goal, but padded the steps with one repeated phrase to pass a length check. 0.17.0 refuses that. Not tried there yet |
| **Codex, Cursor, Grok's command-line tool** | They can run code, so follow the Claude Code row. Pictures and browsing depend on your setup |
| **Any other** | It has to be able to open web pages. If it can't, don't use it for this |

**Five signs it isn't following the guide:**

- Its first reply has no "CHECK THESE THREE FIRST", or doesn't end with PAUSED and the guide's version. Then it skipped the guide, or part of it. Start a new chat and paste the whole prompt from the [README](../README.md) again.
- It writes the report without stopping for your corrections. Paste: *"Stop. Show me what you believe first, and wait for my corrections."*
- A message after your corrections doesn't end with a line saying FINISHED or PAUSED. Say "continue".
- It gives you a number with no source. Paste the matching line from [YOUR_JOB.md](YOUR_JOB.md).
- It says FINISHED with no check code, gives you a short report in the chat, or sends a page with no menu at the top. Paste: *"This isn't the finished report. Open your runbook, find the first line that isn't really done, and work through the rest. Then give me the web page file."*

Tried it with another AI? [Tell us what happened](../CONTRIBUTING.md).

<!-- END OF FILE: docs/TOOLS.md. Code: b5f6 -->
