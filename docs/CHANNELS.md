# The channel map: everything to look at

Every way a customer could find, judge or hear from a business. **Cover every row that fits.** Each one becomes a row in the report's channel map with one status:

| Status | Means |
|---|---|
| **Working** | It's live and doing its job, as far as anyone can see from outside |
| **In motion** | Started, but not finished or not steady |
| **Open lane** | Nobody has started it. An opportunity, not a fault |
| **Gap** | It should be there by now and isn't, or it's broken |
| **Unknown** | Can't be seen from outside. Needs its own open question, one for one |
| **Not relevant** | Doesn't fit this business. Say why in a few words |

**Unknown is a good answer.** The list of unknowns shows the owner exactly what to find out next, and shows a consultant what to offer.

## Before you open anything: the robots gate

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

## The map

**Check more than the home page.** Look at one list page, one product or service page and the contact page at phone size too. In one of our tests the home page was fine and the shop pages looked broken.

**Phone size really means phone size.** A narrow computer window isn't a phone: use the browser's phone mode, which also changes how the site treats the visitor. If something looks badly broken, say "in our phone test" and ask the person to confirm it on a real phone. Many browser tools go back to computer width on each new page. Set the width again after each page opens, and check it before you judge anything or take a picture.

"Hand" means a person usually has to look. Ask for all of those at once, in the first reply.

### 1. Brand and message
| Channel | Look at | With |
|---|---|---|
| Offer and message | Who it's for, what's sold, why choose it, in the first screen. Is the same promise made everywhere? | The site, at phone size |
| Name | Other businesses with the same or a similar name in the results | Your search tool, then Hand |
| Proof behind claims | Years, awards, "best", certifications: can each one be shown? | The site, registers, the certifier's own list |
| Licenses and registrations | The public register for the trade and each place it works. Is the number shown where the rule wants it? | The official register, often Hand |
| Rules for this kind of work | The two or three rules that decide **who may do or sell this, and what they must show or say**. Look for ones tied to the customer or the place, not only the trade: lead paint in older homes, food handling, health claims, selling to children | Official pages only |

### 2. Website and inquiries
| Channel | Look at | With |
|---|---|---|
| Home page | The five-second test, phone and computer. Take a screenshot of each. At 390 pixels wide: does the page slide sideways, and how far down is the first phone number or button that works? | A browser |
| Service or product pages | One page for each main thing sold? Price guidance, photos, questions answered | The site and its sitemap |
| Calls, forms, booking, checkout | Where the phone button is on a phone, how many fields, what happens after. Read the form's code for consent boxes that aren't checked. **Never submit** | A browser, the page source |
| Photos and video | The business's own work, or stock? | Page source, picture addresses |
| Speed and accessibility | Lab results for phone. Say "lab test", not "visitors wait" | [PageSpeed Insights](https://pagespeed.web.dev) |
| Price and offer | Is there a price, a range or a "from" figure? A guarantee, financing, a free first step, a reason to act now? How does it compare with rivals on at least three like-for-like items? A missing price is a question for the owner, not always a fault | The site, rivals' sites |
| Trust pages | Insurance, warranty, returns, privacy, terms, who's behind it | The site |

### 3. Search engines (SEO)
| Channel | Look at | With |
|---|---|---|
| Technical SEO | robots.txt, sitemap, page titles and descriptions, one main heading, canonical tag, www and non-www, redirects, pages that open with an error, indexing blocks | Page source |
| Structured data | Is it there, is it the right type, are there errors? | [Schema.org validator](https://validator.schema.org), page source |
| Search visibility | 8 to 12 phrases a buyer would use, by service and by place. Who shows up instead? | Your search tool, then Hand for local results |
| Content | Pages that answer buyers' real questions: cost, comparisons, how to choose, timing | The site, "people also ask" by Hand |
| Links from other sites | Who mentions it: press, partners, suppliers, chambers, charities | Your search tool |

### 4. Local search (if customers are local)
| Channel | Look at | With |
|---|---|---|
| Google Business Profile | **Its own check, not part of "Maps".** Is it allowed one? Google requires meeting customers in person, so an online-only shop [doesn't qualify](https://support.google.com/business/answer/13763036): ask before praising or building one. Is there one? Claimed? Main and extra categories, area, hours, services, photos, posts, questions, newest reviews and replies | Google Maps, then Hand |
| Google Maps results | Who fills the first three places for each main service and town | Google Maps, Hand for the owner's own area |
| Bing Places, Apple Maps | Is it listed, and right? | Hand |
| Directories | Yelp, Houzz, Angi, BBB, Nextdoor, the chamber, and the ones for this trade. Same name, address and phone? | The ones that allow it, the rest Hand |

### 5. AI search (AEO and GEO)
AEO means being the answer an assistant gives. GEO means being a source it draws on. Checks are in [CHECKS.md](CHECKS.md#ai-assistants).

| Channel | Look at | With |
|---|---|---|
| Can assistants read it? | robots.txt rules for OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot and Googlebot. Is the text in the page itself, or added by scripts? | robots.txt, page source |
| Is it easy to quote? | Clear facts on the page: what, where, price range, who, credentials. Questions with short answers. The same facts everywhere | The site, profiles |
| Do assistants mention it? | 3 to 5 buyer questions, each asked several times in new chats. Who do they name instead, and which pages do they cite? | Hand: ChatGPT, Google's AI, Perplexity |
| Where assistants look | The lists, directories and articles they cite for these questions. Is the business on them? | Your search tool, the cited pages |

### 6. Ads
| Channel | Look at | With |
|---|---|---|
| Google Ads, own and competitors' | How many ads, since when, what they say, where they lead. If a big rival shows none, look for its parent company: the ads may run under that address | [Ads Transparency Center](https://adstransparency.google.com), by web address |
| Meta ads, own and competitors' | The same: message, picture, offer, start date | [Ad Library](https://www.facebook.com/ads/library), Hand |
| Local Services Ads | Do competitors show at the top with a Google badge? What would this business need to qualify? | Hand |
| LinkedIn, TikTok, Microsoft, marketplaces | Only where this kind of buyer is | Each one's public library, Hand |
| Paid leads | Angi, Thumbtack and others for the trade | The ones that allow it |
| Following up visitors | Ad tags on the page. A name in the code isn't proof that it's in use | Page source |

Never guess what anyone spends. Do say what the ads say: it shows which messages competitors pay to repeat.

### 7. Social and video
| Channel | Look at | With |
|---|---|---|
| Facebook, Instagram | Followers, last post, how often, what gets a reply. **Ask the owner for the links before saying there's no account** | Hand |
| YouTube | People search it like Google for how-tos, comparisons and reviews. Is there a channel? What comes up for the main buyer questions, and who made it? | Your search tool, then Hand |
| TikTok, LinkedIn, Pinterest | Where buyers of this thing really look | Hand |
| Local and interest groups | Town groups, trade groups, forums | Hand |

### 8. Reviews and reputation
| Channel | Look at | With |
|---|---|---|
| Google reviews | Count, rating, newest date, replies, what people praise and complain about | Google Maps |
| Other review sites | Yelp, Houzz, Angi, BBB, Facebook, and the trade's own | The ones that allow it, the rest Hand |
| Asking for reviews | Is there a habit of asking every customer? | Ask |
| Complaints and record | Public complaints or actions under this name and earlier ones | Registers, BBB by Hand |

### 9. Referrals, partners and email
| Channel | Look at | With |
|---|---|---|
| Referrals | Is there an offer? Is it clear and easy to pass on? | The site, ask |
| Partners | Businesses that serve the same customer first | Ask, your search tool |
| Makers' and suppliers' lists | "Find a contractor" or "where to buy" lists. **A credential check and a free source of leads.** Who's on it nearby, and what does it take to join? For roofing and exteriors: GAF, Owens Corning, CertainTeed, James Hardie, Andersen | The maker's own site |
| Email and text list | A way to join, a welcome, follow-up on quotes, news to past customers | The site, ask |
| Email that arrives | SPF, DKIM and DMARC records. **Count the SPF records: two make that check fail** ([RFC 7208](https://www.rfc-editor.org/rfc/rfc7208)). It's common, and a quick fix. DKIM can still carry the mail, so don't call it an emergency. DKIM can't be listed from outside. Try the usual names (`google._domainkey`, `selector1._domainkey`); finding none is a question for whoever runs the email, not proof | DNS lookup |
| Press | Local news, trade magazines and podcasts that cover this field. Have they covered this business or a rival, and why? Which awards or "best of" lists are open to enter? | Your search tool |
| Community, events, print | Sponsoring, talks, signs, vans, mail | Ask, your search tool |

### 10. Competitors and market
| Channel | Look at | With |
|---|---|---|
| Three to six competitors | The same checks for each: reviews, services, message word for word, ads, maker lists, credentials | All of the above |
| The market | Only official figures that count the right thing. For homes: owner-occupied homes, age, value and income by town | [Census](https://data.census.gov), or the local equivalent |
| Season and events | When people buy, and what sets it off | Official or news sources, Trends by Hand |

### 11. Tracking
| Channel | Look at | With |
|---|---|---|
| Analytics | Is there any? Is it set up? | Page source, ask |
| Search Console, Bing Webmaster | Only the owner can see | Ask |
| Calls and forms counted | Does the owner know which inquiries came from where? | Page source, ask |

## Before you say something isn't there

A search that finds nothing proves little. We once reported that a business had no Instagram account. The owner found it in seconds.

For every "not found", write three things beside it:

1. **How you looked:** the exact words, place and tool.
2. **How sure you are:** High only if you read the whole of the place where it would have to be. For social accounts and listings, Low until the owner says so.
3. **For a business under a year old, whether that's normal.** Start with "Normal at this age" or "Not explained by age". Few reviews, few links and little content are normal. A missing registration, an unclaimed Google profile and no tracking are first-day jobs, and age doesn't explain them.

**Say it once, beside the evidence.** Don't repeat the business's age all through the report.

Some things **can't** exist yet for a new business: past versions of the site, trends, review speed. List them once under "too new" in Method and limits. Never count them as gaps.

<!-- END OF FILE: docs/CHANNELS.md -->
