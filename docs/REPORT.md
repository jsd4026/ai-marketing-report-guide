# The report

It should look and read like the work of a very good marketing firm: **clear at a glance, complete underneath, and full of things the owner can do.** The facts have to stand up. That isn't enough: a correct report without a plan is a failure.

You write the content in one file, `report.json`. A tool turns it into a designed web page with a menu, working links, charts and a clean printout. Start from [templates/report.json](../templates/report.json).

```sh
python3 tools/check_report.py report.json
python3 tools/build_report.py report.json report.html
```

**Can't run code?** Copy [templates/page_shell.html](../templates/page_shell.html) and fill it in. It has the same design, menu, labels, tables and fold-up actions. Repeat its blocks, and keep its styles and the order of the parts. **If you've tried and can't make files,** give the filled-in page as HTML in a code block, split over as many replies as it needs, and tell the person to paste the parts in order into one file ending in `.html`. Plain text in the chat is the last resort. Even then it has every section, finding, table, action and source, and says at the top why there's no page.

## The parts, in order

| Part | What goes in it |
|---|---|
| **Summary** | One sentence that sums up the situation. Two or three short paragraphs. Three or four key facts. The three to five things to do first |
| **What's already working** | Real credit, before any criticism. Three to eight things |
| **Scorecard** | One row for each section: theme, verdict, why. The verdict is *Strong*, *Solid*, *Gap*, *Not yet built* or *Unknown*. **Never a mark, grade or percentage:** a mark implies a benchmark, and a new business marked against old rivals looks like it's failing when it's only new |
| **Channel map** | Every channel in [CHANNELS.md](CHANNELS.md) that fits, with its status |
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

## A section

1. **`intro`:** one or two sentences with your judgment. "You can be found by name, but not by anyone who needs a roof and hasn't heard of you."
2. **Something to look at**, where it helps: a chart of a real comparison, a table, or a screenshot. These sections must have a table:
   - `brand`: **who to win.** Two to four customer groups, the best first: what sets them looking, what worries them, and what to say to them. Take it from reviews, the owner and rivals' messages, and mark your own reasoning Inferred. Include past customers or donors if there are any: they're often the easiest to win again. Then give one sentence the business could own: for whom, what, and why them
   - `seo`: each phrase, and who shows up
   - `ai`: each question asked and who was named. If nobody could ask, show the readiness checks instead
   - `ads`: each business, what it runs, and what the ads say
   - `competitors`: the same checks for everyone, this business included. Where it helps, add a second table: rivals down the side, services or customer groups across, and mark the groups nobody serves well
   - `tracking`: **the numbers to watch.** Three to six, each with where to find it, today's figure or "Not known yet", how often to look, and what to do if it's going the wrong way. If the business has announced a goal, progress toward it comes first. Then **the year on one page:** each stage's main job, hours, money, busy dates and when it's done

   Pictures: two or three to a row, all the same shape. Phone pictures work best in pairs, such as "today" beside "a suggestion". Label anything you made up as a suggestion. Don't put a stock photo of a person beside the owner's name.
3. **Findings:** what you saw, why it matters to this business, and a link to the action.

**When a finding says something isn't there,** fill in its `absence`. The checker refuses the report without it, and if you can't run the checker, write the same things in the evidence:
   - `searched`: the exact words, place and tool, in a sentence
   - `confidence`: High, Medium or Low
   - `normal`, only if the business is under a year old: start it with "Normal at this age" or "Not explained by age"

**Pictures:** about 800 pixels wide for a phone and 1,400 for a computer is plenty. The page has to be easy to email.

A chart needs a note saying what the bars show and what they don't. Don't chart fewer than three things.

## An action

This is what the owner is paying for. Make each one good enough to hand to someone.

| Field | Good looks like |
|---|---|
| `title` | A thing to do: "Build a page for each service, starting with roofing" |
| `why` | The benefit to this business, in one or two sentences |
| `owner` | You, whoever runs the website, a photographer, a lawyer |
| `effort`, `cost`, `impact` | Low, Medium or High (`cost` can be Free). Your judgment. A few words may follow: "Low, about two hours" |
| `steps` | Two to six, in order. The first one can be done on Monday. Name the setting, page or person |
| `copy` | Words they can paste: a headline, a post, an ad, a message to a past customer. Give it wherever words are needed |
| `measure` | What they'll see when it's done, and what to watch. **Never a promised result** |
| `copy` that a rule controls | Late-order notices, consent wording, legal notices: **don't write the message.** List what the rule says it must contain, link to it, and name who should write it. "Ask a lawyer" beside the wrong words doesn't make them safe |
| Blanks in `copy` | Use round brackets for what the owner fills in: "(date)". Square ones are refused, because they look like something you forgot |
| `copy` in an ad | Count the characters. Google's limits are 30 for a headline and 90 for a description |
| Dates in `copy` | Work out the year from the day it will be **sent**, not today. Check that no deadline has passed |
| `caution` | Only if money, law or reputation is at stake |

**Cover the whole business.** Before you finish, look at each of the eleven sections and ask what a specialist in it would tell this owner to do. A specialist in ads would give a starter campaign: which service, which places, which searches, two example ads, where they lead, what must be true first, and when to stop. Do that for SEO, AI search, social, reviews and partners too.

**Already behind on work?** Then the first actions are the ones that shorten the wait or set the right date, such as pausing slow items. Bring in more buyers only after that.

**Fit the plan to the owner's hours.** Each stage has to fit the time they said they have. If they have a few hours a month, put the rest under months 4 to 12, and say which three actions matter if they do nothing else.

**Say what an action could be worth, but only with the owner's own numbers.** If they told you an average sale and how many inquiries become customers, show the sum: "An average job is $8,000 (you told us), so one extra job a year would cover this." That's arithmetic, not a promise. Never fill in a number they didn't give. Without theirs, keep Low, Medium or High, and say which number would settle it.

**Then test each action:** "Would I say this to every business?" If so, make it specific or cut it. "Post more on social media" fails. "Post the three jobs you photographed in Warren, one a week, with the street's age of house and what went wrong" passes.

An action usually answers a finding. If it answers no problem, such as following up estimates, give it a `section` instead: it's an opportunity, and it needs no made-up finding.

## The order of the plan

1. What could cause trouble now: a missing registration, a broken form, a claim that can't be shown.
2. What brings in the kind of work the owner said they want, soonest.
3. What makes later steps work: tracking before ads, photos before a gallery, a profile before reviews.
4. What builds slowly: content, links, lists.

**The owner's goal decides the first action,** unless something is causing trouble now. An easy fix in a channel you call secondary can't be first: put it lower, however quick it is.

Respect "before you start" conditions. Don't put an ad campaign before the registration it needs.

## If it's for a client

- Put the consultant's name on it, and set `hide_credit` to `true` if they want.
- Leave out anything the consultant told you in private. Tell the consultant about sensitive things in the chat instead: a home address on show, a job the founder hasn't left yet, a dispute.
- Never use one client's facts in another's report.

<!-- END OF FILE: docs/REPORT.md -->
