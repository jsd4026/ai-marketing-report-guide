# How checks go wrong, part 2: AI search, and numbers that are guesses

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

<!-- END OF FILE: docs/CHECKS_2.md. Code: 596f -->
