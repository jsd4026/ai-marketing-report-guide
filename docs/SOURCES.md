# Sources

Checked December 29, 2026. These things change, so look again before relying on one.

| What we say | Source |
|---|---|
| OpenAI uses separate names for search (OAI-SearchBot) and training (GPTBot). Sites that opt out of the first aren't shown in ChatGPT search answers, though they can still appear as links | [OpenAI: crawlers](https://developers.openai.com/api/docs/bots) |
| On long jobs, AI models tend to try too much at once or call it finished too early. A written list of what's needed, one item at a time, and a progress file helped | [Anthropic: long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), read December 30, 2026. About building software |
| None of the major AI crawlers tested ran JavaScript; Google's Gemini uses Googlebot, which does | [Vercel, December 2024](https://vercel.com/blog/the-rise-of-the-ai-crawler). An older snapshot |
| Asked again and again, ChatGPT and Google's AI have less than a 1 in 100 chance of giving the same list of brands twice. How often a brand is mentioned was steadier than its position | [SparkToro and Gumshoe, January 2026](https://sparktoro.com/blog/new-research-ais-are-highly-inconsistent-when-recommending-brands-or-products-marketers-should-take-care-when-tracking-ai-visibility/) |
| For Google Search, an llms.txt file neither helps nor harms. A site must be allowed into Google's AI features: it is by default, but a Search Console setting can turn that off | [Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and [Search Console help](https://support.google.com/webmasters/answer/16908024) |
| Outside traffic estimates only partly follow the real figures. Across 641 sites, how closely they rose and fell with Google Analytics scored 0.50 to 0.79, where 1 is perfect. The tool scored 0.50 measures search visits only | [SparkToro, November 2022](https://sparktoro.com/blog/which-3rd-party-traffic-estimate-best-matches-google-analytics/) |
| A US rule bans fake reviews, and paying for reviews that must be positive or negative. In force since October 21, 2024 | [FTC: questions and answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) |
| Google doesn't allow asking only for positive reviews, or asking for particular content | [Google Maps review policy](https://support.google.com/contributionpolicy/answer/7400114) |
| US investment advisers may use testimonials only if they meet set conditions, such as clear notices | [SEC: marketing rule guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/investment-adviser-marketing) |
| Two SPF records on one domain make the check fail | [RFC 7208, sections 3.2 and 4.5](https://www.rfc-editor.org/rfc/rfc7208) |
| Google Ad Grants gives groups that qualify $10,000 a month of search ads | [Google Ad Grants questions](https://www.google.com/grants/faq/) |
| Claude opens pages for a person as Claude-User. ClaudeBot collects training data, and Claude-SearchBot improves search results | [Claude Help Center: crawlers](https://support.claude.com/en/articles/8896518) |
| Claude chat and Cowork are now one Claude, rolled out in stages | [Claude Help Center](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) |
| How a business should show its name, address and service area on Google | [Google Business Profile guidelines](https://support.google.com/business/answer/3038177) |

## Our own practice, not research

- The three mistakes in the README come from our own reports. Details that could identify a business were removed.
- Stopping for corrections, the eleven sections, the channel map, the order of the plan and the split between cheaper and stronger models are our judgment.
- We haven't yet measured typical cost or time. If you do, please [tell us](../CONTRIBUTING.md).

## Work we learned from

Open projects that do related things well. We copied no text or code from them.

- [REM: Reverse Engineer Marketing](https://github.com/dansugc/reverse-engineer-marketing): numbered evidence for every claim, and an open list of unknowns.
- [marketingskills](https://github.com/coreyhaines31/marketingskills): a wide set of marketing skills for coding agents.
- [AI Marketing Suite for Claude Code](https://github.com/zubair-trabzada/ai-marketing-claude): full website audits with client-ready reports.

<!-- END OF FILE: docs/SOURCES.md. Code: 1fc6 -->
