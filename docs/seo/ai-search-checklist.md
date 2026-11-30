# AI search visibility checklist (30 Nov 2026)
Rankings, citations and inclusion in Claude, ChatGPT, Brave or any engine are not guaranteed and are controlled by each platform. The claim that Claude relies on Brave's index comes from third-party blogs and is unverified here.

## 1. Index and crawler access
| Item | Status (checked live 30 Nov 2026) |
|---|---|
| robots.txt allows Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot; disallows only private paths | Done |
| XML sitemaps: index, sitemap.xml, sitemapauto.xml, sitemap-new/tests/career.xml | Done |
| Bing verification (meta tag + BingSiteAuth.xml) | Done, owner must click Verify |
| Google Search Console / Bing: submit sitemap-index.xml | Owner action |
| Brave Search: no verified submission console; keep pages crawlable, public and fast | Not verifiable |
| IndexNow key served at site root | Done |
| llms.txt present (large, about 190k characters) | Done; consider trimming to key pages |

## 2. Write for extraction
- Direct answer box (25-90 words) on every page, enforced by the build validator.
- Descriptive H1/H2, FAQs, tables, checklists; JSON-LD (Organization, WebSite, WebPage, BreadcrumbList; Article/FAQ where visible).
- Test series questions are crawlable HTML; explanations unlock after registration (not indexable by design).

## 3. Authority (owner and content work, no shortcuts)
- Publish original, verifiable material only: real workflows, labs, sourced explainers. No invented benchmarks or case studies.
- Named author bio, sources to Adobe Experience League, last-reviewed dates only when a review happened.
- Third-party mentions: listings and profiles the owner genuinely controls, see docs/offpage and data/citations/tracker.csv. Do not buy or fake mentions.
- Measure: crawl access, non-brand impressions, referral visits, sampled AI citations logged in docs/AI_CITATION_BENCHMARK.md.
