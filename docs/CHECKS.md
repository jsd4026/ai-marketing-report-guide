# What to check, and how each check goes wrong

[CHANNELS.md](CHANNELS.md) says what to look at. This page says how the most important checks are done, and how they go wrong.

**For every number, finish this sentence before you use it:** "I counted ___, on ___, and left out ___. It would be wrong if ___." If you can't finish it, don't use the number.

## The core: every business

| # | Check | How to look | How it goes wrong |
|---|---|---|---|
| C1 | **Is it clear?** Can a stranger tell in five seconds what's sold, to whom and what to do next? | View the home page at phone size, pictures included | You judge the text only. Say if you couldn't see the design |
| C2 | **Can people act, and does someone answer?** Is there a clear next step? What happens to missed calls, late messages and quotes? | Follow the path up to the last step. Never submit. Ask the owner about the rest | You can't know a form works without sending it. Say "the form is there", and ask the owner to test it |
| C3 | **Can people find it?** Does it appear when a buyer searches for what it sells, without its name? | Search 5 to 10 phrases a buyer would really use | Results change by place, person and day, and an AI's search is rarely local. Give the phrase, date and tool. Never call it a ranking. For a local business, ask the owner to search on their phone |
| C4 | **Does it match everywhere?** Name, address, phone, hours, offer | Compare the site, maps listing, social pages and directories | Old directory pages. Check which one the business controls |
| C5 | **Is anything left over?** Old pages that no longer open, a second or copied site, old phone numbers | Open the addresses that search still shows | Blaming the owner. A rebuild often causes it, and a copied site may not be theirs |
| C6 | **Is it believable?** Reviews, results, names, photos, credentials | Read the newest 10 to 20 reviews, good and bad | Star counts mix sites. Give each site alone, with its date |
| C7 | **Who else would a buyer choose?** | The same checks on two or three confirmed competitors | Comparing your deep look with a quick look at them |
| C8 | **Can it be measured?** Does the owner have a way to know what works? | Ask, or look at the data they shared | Code for a tool in the page doesn't mean it's set up, or used |
| C9 | **What's already working?** | Keep a list as you go | Reports skip this. Then someone "fixes" it |
| C10 | **Is it using the customers it already has?** Past customers, referrals, repeat orders, quotes nobody chased | Ask. You can't see it from outside | Assuming nothing is being done. For many small firms this beats any website change |

## SEO: what to look for, and what to say

| Check | A useful finding | Not useful |
|---|---|---|
| Titles and descriptions | "The home page's title is just the business name. It doesn't say roofing or name a town" | "Titles could be optimized" |
| One page for each service | "Four services share one page, so no page is about siding" | "Add more content" |
| Place pages | Only for places it really works in, with something true about each: jobs, house types, permits | The same page copied with the town changed. Google treats that as spam |
| Phrases | A table: phrase, who shows up, what kind of page wins | A search volume you can't source |
| Buyers' questions | "Three competitors answer what a roof costs. This site doesn't" | "Start a blog" |
| Being indexed | Look for a noindex tag and a robots.txt block. Only Search Console proves a page is indexed | "Google hasn't indexed it", from one search |

## Ads: what to look for, and what to say

For the business and each competitor: is it advertising, since when, how many different ads, **what do they say**, and where do they lead? Look for the message that keeps coming back. An ad that has run for months is probably working for them, but you can't know that.

The count in a public ad library covers ads it has ever shown, or shows now, depending on the filter. Say which. If the business runs no ads, say what must be true before it should: registration, tracking, a page that fits the ad, someone to answer. Then give a starter campaign in the plan.

## AI assistants

| Check | What's true | Don't say |
|---|---|---|
| Does robots.txt block AI search? | OpenAI uses separate names for search (OAI-SearchBot) and training (GPTBot). Blocking the first keeps a site out of ChatGPT's search answers, though it can still appear as a plain link. Read which pages are blocked too: many sites only block the cart or account pages | "They block AI" without saying which, and from what |
| Is the important text in the page itself? | In a study from late 2024, now old, most AI crawlers didn't run JavaScript, so text loaded by scripts can be missed. Google's can run it | "AI can't read this site" |
| Do assistants mention the business? | Answers change nearly every time. A 2026 study found under a 1 in 100 chance of getting the same list twice from ChatGPT or Google's AI | Any "AI ranking" or position |
| Is the site switched off for Google's AI features? | It's a setting in Google Search Console, on by default. Only the owner can see it | That it's off, unless the owner checked |
| Is it easy to quote? | Assistants draw on clear statements and on pages other sites trust. Plain facts, prices, credentials, questions with short answers, and a mention on the lists they cite | That any markup or file gets you into an answer |
| Is there an llms.txt file? | Google says it neither helps nor hurts in its search | That they need one |

If you test mentions: use 3 to 5 real buyer questions, ask each at least 5 times in new chats, and report "mentioned in 4 of 15 answers", with the assistant and date. If the person ran each question once, say so: it's a snapshot, and confidence is Low. If nobody could run it, mark the channel Unknown and show the readiness checks. Look at **who was named instead and which pages were cited:** that tells you where to get listed. You are one of these assistants, and you've just read the site, so **don't test it by asking yourself.**

Sources: [SOURCES.md](SOURCES.md).

## Numbers that are nearly always estimates

| Number | What it really is | What to do |
|---|---|---|
| Website traffic from a tool | A guess that only partly follows the real figure | Use only to compare sizes, from one tool, labelled Estimate |
| A competitor's ad spend | Unknown from outside | Say which ads are running and since when. Never a spend figure |
| Number of employees | A directory's range or a profile count | Label it a signal |
| Search volume | A tool's range | Label it Estimate, and name the tool |
| Market size | Often unsourced | Leave it out unless an official source counts exactly that |

Never multiply two estimates together.

## Traps we've fallen into

- **Counting the whole page.** Before counting words or topics, drop every line that repeats on more than about half the pages you read. That takes out the menu, header, footer and pop-ups. Do the same to rivals' pages before you compare.
- **A name in the code isn't an installed tool.** Look for it working on the page, or say "mentioned in the code".
- **Not finding something isn't proof that it's missing.** Say "I didn't find it on these pages". If your tool can't see scripts or images, say that too.
- **Same name, different business or town.** Check the address or phone number.
- **Old copies.** Note the date on the page, and when you looked.
- **A percentage with no total.** "7 of 9 service pages", never "78%" alone.
- **Too new to have it.** A three-month-old business has no history. That isn't a weakness; leave it out of any count of gaps.
- **A box marked "required" that isn't.** Read the page's code before you say a form insists on something. Look for `noValidate`, for what the send code checks, and for **what it really sends**: a consent box that's never sent leaves no record of consent, which is worse than an awkward box.
- **Half a rule.** Read the whole section of a law, not the line a search found. The next line may matter more. Look for rules on the **name** a business may trade or advertise under, as well as its number.
- **The same place name twice.** Two counties or towns can share a name across a border. Always write the state.
- **A picture that changes.** Many home pages rotate their first picture. Look at every slide before you say what the first screen shows or leaves out. We once judged a shop on slide three. Slide two said exactly what we called missing.
- **Small print nobody reads.** Open every product or service page and each policy page once, and look for dates that have passed, blanks never filled in ("within a certain amount of days"), and a title, price and description that disagree. We missed all three in one shop, and they mattered more than most of what we'd found.
- **Naming the cause of a fault.** Say what you saw. Only say what causes it if you tested that.
- **Trusting a printed total.** Add up any table of figures you rely on. Totals in published documents can be wrong too.
- **One price isn't a comparison.** Compare at least three like-for-like items before you say a business is cheap or expensive.
- **A menu link that jumps down the page** isn't a broken link. Open it before you say so.

<!-- END OF FILE: docs/CHECKS.md -->
