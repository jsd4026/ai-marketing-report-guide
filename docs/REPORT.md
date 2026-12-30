# The report

It should look and read like the work of a very good marketing firm: **clear at a glance, complete underneath, and full of things the owner can do.** The facts have to stand up. That isn't enough: a correct report without a plan is a failure.

You write the content in one file, `report.json`, a section at a time, saving after each. A tool turns it into a designed web page with a menu, working links, charts and a clean printout. Start from [templates/report.json](../templates/report.json).

```sh
python3 tools/check_report.py report.json
python3 tools/build_report.py report.json report.html
```

**Can't run code?** Copy [templates/page_shell.html](../templates/page_shell.html) and fill it in. It's a simpler design with the same parts. Repeat its blocks, and keep its styles and the order. **If you've tried and can't make files,** give the filled-in page as HTML in a code block, split over as many replies as it needs, and tell the person to paste the parts in order into one file ending in `.html`. Plain text in the chat is the last resort. Even then it has every section, finding, table, action and source, and says at the top why there's no page.

## The parts, in order

| Part | What goes in it |
|---|---|
| **Summary** | One sentence that sums up the situation. Two or three short paragraphs. Three or four key facts. The three to five things to do first |
| **What's already working** | Real credit, before any criticism. Three to eight things |
| **Scorecard** | One row for each section: theme, verdict, why. The verdict is *Strong*, *Solid*, *Gap*, *Not yet built* or *Unknown*. **Never a mark, grade or percentage:** a mark implies a benchmark, and a new business marked against old rivals looks like it's failing when it's only new |
| **Channel map** | Every channel in the channel map ([part 1](CHANNELS_1.md), [2](CHANNELS_2.md), [3](CHANNELS_3.md)) that fits, with its status |
| **Eleven sections** | `brand`, `website`, `seo`, `local`, `ai`, `ads`, `social`, `reviews`, `partners`, `competitors`, `tracking`. Keep all eleven. If one doesn't fit, fill in `skipped` with the reason |
| **Growth plan** | Every action worth doing: first 30 days, 60, 90, then months 4 to 12 |
| **Open questions** | One for each Unknown channel, and any others: who can answer, how, and what it would change. Put the five that would change the plan most at the top |
| **Method and limits** | How it was done, every source that refused, what would settle it, what's too new to count |
| **Sources** | Behind a click at the end |

**Write in the owner's own English.** Use the spelling, dates, money and measures of the country the business is in.

**Speak to one reader.** The report talks to the owner as "you", from the cover to the last line, even when a consultant asked for it. Facts the consultant gave you are *Told by the consultant*, not "told by you". Never put "you" and "he" or "she" for the same person in one report.

**A lookup with no page of its own**, such as a DNS record: link to the public lookup tool you used, and put the exact name you looked up in `counted`.

**If you worked a number out yourself** ("3 of 5 rivals"), make it its own source row of the kind *Inferred* that says what you counted. Don't slip it into what a page showed.

**Defaults nobody confirmed** go under `agreed` with "No, we used our own guess".

**If only the owner told you something important,** say so in the same sentence every time it appears, the summary included: "you told us".

**General claims need a source too**, not only numbers. "Most buyers check three quotes" is a claim. Find a source, say it's your judgment, or cut it.

There's no length limit. There is a rule: **every paragraph earns its place.** Say a thing once, in the part where it belongs, and link to it. Detail goes behind the evidence click.

<!-- END OF FILE: docs/REPORT.md. Code: 6bf4 -->
