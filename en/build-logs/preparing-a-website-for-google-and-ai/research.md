# SEO and AEO research: what's proven, what isn't

[All resources for this Build Log](README.md)

By Joey Lalonde, Du clic au revenu (https://duclicaurevenu.com/en). Research done with Claude, sources consulted on December 27, 2026.

AEO stands for “answer engine optimization”: being read and cited by ChatGPT, Claude, Gemini, Perplexity or Google's AI answers.

## How to read this document

- **Confirmed**: written by the platform itself.
- **Study**: measured by someone, often a company that sells SEO tools. It's almost always a correlation, not proof.
- **Opinion**: my judgment, with no proof found.

This field moves fast. Check the figures at the source before relying on them.

## The essentials

1. There's no proven recipe for getting cited by an AI.
2. The foundation: be readable without JavaScript, be indexed, and publish specific, first-hand content.
3. AEO studies often contradict each other. Be wary of percentages with no method.

## Being found

- **Confirmed.** To appear in Google's AI answers, a page must be indexed and eligible to show with a snippet. No special file or markup is required. [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **Study.** About 38% of pages cited in AI Overviews were also in Google's top 10, versus about 76% in the previous study. The method changed between the two. [Ahrefs, March 2026](https://ahrefs.com/blog/ai-overview-citations-top-10/)
- **Study.** Between 1.74% and 6.11% of new pages reach Google's top 10 within a year, depending on the sample. [Ahrefs, May 2025](https://ahrefs.com/pt/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/)

## The crawlers to let in

| Platform | Crawler | Source |
|---|---|---|
| Google, including AI answers | Googlebot | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| ChatGPT | OAI-SearchBot | [OpenAI](https://developers.openai.com/api/docs/bots) |
| Claude | Claude-SearchBot and Claude-User | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Perplexity | PerplexityBot | [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |

**The Cloudflare trap (confirmed).** Googlebot, Bingbot and Applebot each handle both search and training. Blocking training therefore blocks them too. [Cloudflare, July 2026](https://blog.cloudflare.com/content-independence-day-ai-options/)

**Notifying search engines (confirmed).** Crawler Hints, available on every Cloudflare plan, notifies search engines that use IndexNow when a page seems to have changed. [Cloudflare](https://developers.cloudflare.com/cache/advanced-configuration/crawler-hints/)

## The technical side

- **JavaScript (study).** The crawlers from ChatGPT, Claude and Perplexity almost never run it. [Vercel, December 2024](https://vercel.com/blog/the-rise-of-the-ai-crawler), [Tygart Media, November 2026](https://tygartmedia.com/do-ai-crawlers-render-javascript-server-log-white-paper/)
- **Pre-filled HTML (confirmed).** Google still recommends it, because not all crawlers run JavaScript. [Google](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- **Titles (confirmed).** Descriptive, concise and different from page to page. [Google](https://developers.google.com/search/docs/appearance/title-link)
- **Sitemap (confirmed).** Google uses the `lastmod` date if it's accurate. It ignores `priority` and `changefreq`. [Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **Speed (confirmed).** It counts in ranking, but relevance comes first. Chasing a perfect score just for SEO may not be the best use of your time. [Google](https://developers.google.com/search/docs/appearance/page-experience)
- **Structured data (study).** Ahrefs tracked 1,885 pages that added it: no major gain in citations. Those pages were already heavily cited, so it proves nothing for a small site. [Ahrefs, May 2026](https://ahrefs.com/blog/schema-ai-citations/)

## The content

- **Confirmed.** Google values first-hand experience and a unique point of view. There's no ideal length, and no need to chop up text for AI. [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **Confirmed.** Google strongly encourages naming the author where readers would expect it. E-E-A-T is not a ranking factor in itself. [Google](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **Confirmed.** Writing with AI is allowed. Producing many pages without added value can violate the spam policies. Everything has to be checked by hand. [Google](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- **Study.** A review of the research on the topic finds no technique with a stable effect across all platforms. Single author, preprint. [arXiv, July 2026](https://arxiv.org/abs/2607.14035)

## A site in two languages

- **Confirmed.** Google recommends a different address for each language, and avoiding automatic redirects based on the assumed language. [Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **Confirmed.** Hreflang tags must go both ways, otherwise they're ignored. Each page also names itself. [Google](https://developers.google.com/search/docs/specialty/international/localized-versions)
- **Study.** In November 2026, ChatGPT searched only in English for 16.5% of its answers to questions asked in French. The size of the French sample isn't given. [Peec AI](https://peec.ai/blog/chatgpt-searches-in-english-even-when-you-don-t)

## The myths

- **“You need an llms.txt file.”** Google ignores it for its search. 97% of the files studied got no visits in May 2026. [Ahrefs](https://ahrefs.com/blog/llmstxt-study/)
- **“You're third in ChatGPT.”** The same question gives the same list less than once in 100 times. [SparkToro, via Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076)
- **Never do this:** buy links for ranking, mass-produce pages, hide text to fool search engines or try to manipulate AI answers. [Google](https://developers.google.com/search/docs/essentials/spam-policies)

## The limits

- Most studies cover English and large sites.
- I found no measurement specific to Quebec French in AI answers.
- Nothing here guarantees a ranking or a citation.

---

Next: [the checklist](plan.md)
