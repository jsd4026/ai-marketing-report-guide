# Before you open anything: the robots gate

Run `python3 tools/robots_check.py <address>` on every address before you open it, **in a browser too**. It checks the rules for everyone and for Claude-User, the name Claude uses when it opens a page for a person. **Not Claude?** Add your own tool's name: `--agent ChatGPT-User`. If you can't run it, read the site's `/robots.txt` yourself and check both.

- **ALLOWED:** open it, slowly: a page every few seconds.
- **Sent on to another site?** Check that address too before you read it.
- **No robots.txt (a "not found" page):** nothing is refused. If it answers "forbidden" or won't load, treat it as UNKNOWN.
- **REFUSED or UNKNOWN:** don't open it. Put it on the hand-check list for the person. A person looking at a page in their own browser is fine. You doing it for them isn't.
- **ALLOWED, but it won't open:** some sites pass this check and then block tools anyway. Stop there. Don't change how your tool introduces itself, and don't try another way in. Count it as "blocked" in Method and limits and add it to the hand checks.
- **Your own search tool** is fine to use. Opening a search engine's results page yourself usually isn't.
- Write each refusal down: it goes in "Method and limits".

On December 29, 2026 these refused automated visits: Google and Bing results pages, Google Trends, Facebook (the Ad Library too), Instagram, TikTok, Yelp, BBB, Etsy, Nextdoor, YouTube search and LinkedIn's ad library. Google Maps, Google's Ads Transparency Center, PageSpeed Insights, the Schema.org validator, data.census.gov and Houzz allowed the pages we tried. Census QuickFacts refused. PageSpeed has a daily limit, so it may fail: mark speed Unknown and add it to the hand checks. It changes, so check. In a shell, put quotes round an address that has `?`, `*` or `&` in it.

**Looking someone up in a public register** is a search, not a contact form, so it's fine where robots rules allow it. Anything that sends the business, a rival or an office a message is never fine.

**Free tools only.** No paid tool, trial or account, even if the person has one. That keeps every report repeatable. The owner's own data is welcome.

<!-- END OF FILE: docs/ROBOTS.md. Code: c276 -->
