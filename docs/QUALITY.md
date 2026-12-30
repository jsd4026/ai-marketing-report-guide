# Checking the report

A source next to a number proves the number exists. It doesn't prove the number means what the sentence says. So there are two kinds of check, and you need both.

## 1. What software can check

Run `tools/check_report.py` ([how](../tools/README.md)). If you can't run code, go through these by hand:

- Every finding points to a source, and every number in it is in that source.
- Everything that "isn't there" says how you looked and how sure you are. For a business under a year old, it also says whether that's normal.
- Every Unknown channel has its own open question, one for one.
- All eleven sections are there, or say why not. The scorecard has verdicts and no marks.
- Every finding leads to an action or says why not. Every action has steps, an owner, a cost and a way to tell it worked.
- No promised results.

The tool never goes online, so open the links yourself. **Passing doesn't mean the report is right,** and it doesn't mean the report is good. The mistakes in the README would all have passed.

## 2. What needs judgment

**Somebody who didn't write it has to check it.** Use a separate helper if you have one. If not, give the person this to paste into a new chat or another AI, with the report attached. In our own full test the writer checked everything and passed it. A fresh reader then found that a legal rule had been half read, that a form "problem" wasn't one while a worse one was missed, and that the plan's hours didn't add up.

```text
Check this marketing report. You didn't write it, so don't trust it.
1. Pick the 15 facts that matter most to the summary, the first 30 days,
   the ads and the competitors. Open each source again. Is the fact there,
   and does it mean what the sentence says?
2. For every law or rule: read the whole section, not the one line quoted.
   What else in it applies to this business? Does any action break it?
3. Look at the website as a visitor would, on a computer and a phone. Is
   everything the report says a visitor sees really there? Did it miss
   something obvious? Does the site already say what the report calls missing?
   For how forms behave, read the page's code. Never send anything.
4. Read the plan as a skeptical marketing director. What is generic, wrong,
   in the wrong order, risky or missing? Do the hours add up?
5. Does the ready-to-use wording claim anything the owner hasn't confirmed?
6. Does anything hint at what was meant to stay private?
7. Has something big about the business been left out? Read its news,
   notices and older pages.
List the errors, most serious first. Say plainly what is fine.
```

If nobody else can check it, say so at the top of the report's "Method and limits", and do the steps below yourself.

**First, the numbers.** For each one in the summary and the findings, open the source again and ask: what does this really count? What could have got in by accident? Does another part of the report contradict it?

**Then the plan as a whole:**

- **Add up the hours** in the first 30 days: courses, forms, messages and all. Does it fit the time the owner said they have? If not, move things or say the real figure.
- **Is the biggest news in it?** Compare the report with your notes and the first reply. Nothing big may drop out on the way.
- **Does the plan suggest something they already do?** Check each action against "What's already working" and the site.
- **Check the order.** If one action needs another, the first has to be finished before it starts. Does each deadline match its message? After a change, does the plan still do what it says, on a phone too?
- **Follow each legal condition through every action.** If a name, license or number has to be sorted out first, no earlier action, advert or ready-made sentence may use it.
- **Check the words you wrote for them.** "On site every day" is a claim. If the owner hasn't confirmed it, put the condition right beside the wording.
- **Look for hints.** A private fact can leak through a caution, an open question or an odd time of day.

**Then read it as four people:**

| Reader | Their question |
|---|---|
| The owner | What's wrong about my own business? |
| The owner, on a busy day | What do I do first? Do I understand every word? |
| Someone who knows marketing | Which of these would you tell anyone? What did you miss in SEO, AI search, ads, social, reviews and partners? Would you charge for this plan? |
| The person it could embarrass | Is this fair? Did you check, or assume? |

Change the fourth to fit: the web designer, a regulator, the founder of a three-month-old company.

Fix what comes up. Stop when a pass finds nothing important, or after three. List what you corrected, in a line or two each, in "Method and limits".

## 3. Look at the page

Open the finished page at computer and phone width. Does the first screen look like a professional's work? Can you find the plan in one click? Does every menu link land in the right place? Does anything run off the side? Is any chart or picture hard to read? Print it to PDF once.

## Not sure? Write it down

Keep a short list while you work: a count you doubt, two sources that disagree, something you couldn't find but aren't certain is missing. The report's "couldn't find out" part comes from it. An empty list usually means doubts were skipped, not that there were none.

## Don't deliver if

- The three key beliefs were never shown to the owner: before the report or, if they told you not to stop, at the top of it.
- A number in the summary can't be traced.
- A section is thin because you ran out of time. Finish it, or say plainly what's missing.
- You couldn't open the business's own website. Say so and ask for help.
- Neither you nor the person has looked at the home page, and the cover doesn't say so.

A section where the hand checks were skipped isn't "thin" if it says what wasn't checked and how to find out.

<!-- END OF FILE: docs/QUALITY.md -->
