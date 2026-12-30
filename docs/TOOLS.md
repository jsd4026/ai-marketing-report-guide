# Setup for your AI

**One guide and one prompt for every AI.** What changes is how much of the work the AI can do by itself. Checked December 29, 2026. These apps change often, so trust what you see on your screen over this page.

## Claude (start here: it's the one we've tested)

| Where | What you get | Before you start |
|---|---|---|
| **Claude Code**, in the Claude desktop app's Code tab or a terminal | **The full result.** It runs the robots check, takes the pictures, builds the page, runs the checker and can start a separate helper to check the report | Open a new, empty folder for the report |
| **Claude Cowork**, in the Claude desktop app | Should be close to the full result: it can use a folder, a browser and code. Not tested yet | Give it a new, empty folder. If a step fails because a website is blocked, let it carry on: it adds that page to your hand checks |
| **Claude chat**, in a browser or on a phone | **A starting point, not the full report.** It reads the words on a site but may not see the page, so it can get the website part wrong. Send it the home page screenshots it asks for. In our test without them, its first recommendation was wrong. With them, the report was far better, though the check still found mistakes to fix | Turn on web search, and file creation in Settings, under Capabilities. Attach [ALL_IN_ONE.md](../ALL_IN_ONE.md) if it can't open the link |

**Which model:** use the strongest one your plan offers for the report. A faster one is fine for collecting pages.

**The separate check:** in Claude Code, ask for a helper that didn't write the report. Anywhere else, open a **new chat**, attach the report and paste the checking prompt from [QUALITY.md](QUALITY.md). Don't skip this: it found mistakes that mattered in all four reports we've tested with this version.

**If Claude stops partway:** say "carry on from the last finished part". The corrected list is saved, so nothing has to be agreed again.

## Other AIs (not tested with this version)

The method is the same, so there's no separate version to keep up to date. Expect these differences:

| AI | What to know |
|---|---|
| **ChatGPT** | Use a mode that can browse and create files. If it can't run the tools, ask for the report as one HTML file, as [REPORT.md](REPORT.md) describes |
| **Grok** | Grok Build can make the web page. Ask it to research first and build second, and check that it really stops for your corrections |
| **Codex, Cursor, Grok's command-line tool** | They can run code, so follow the Claude Code row. Pictures and browsing depend on your setup |
| **Any other** | Attach ALL_IN_ONE.md. If it can't open websites at all, don't use it for this |

**Two signs it isn't following the guide:** it writes the report without stopping for your corrections, or it gives you a number with no source. Stop it and paste the matching line from [YOUR_JOB.md](YOUR_JOB.md).

Tried it with another AI? [Tell us what happened](../CONTRIBUTING.md).

<!-- END OF FILE: docs/TOOLS.md -->
