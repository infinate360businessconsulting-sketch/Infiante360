# ChatGPT keyword kit: what is implemented (30 Nov 2026)
Source: owner-supplied kit (200,000 synthetic keyword ideas, 500 role hubs, 200 benchmark prompts). Scores are editorial heuristics, not rankings, search volume or citations. Nothing is measured yet.

## Implemented (src/content_aeprank.py)
- /ask/: 19 conversational AEP answer pages + hub. Each: direct answer, steps, mistakes, how Infiante360 helps, how we keep work good, illustrative synthetic example.
- /career-roles/: 20 expert role hubs (kit's P1 roles) + hub. Each: role scope, competency table, practice project, 30/60/90 plan, interview Q with answer structure, honest CTA.
- 8 existing pages from the kit's enhancement map get a "Related answers and role guides" section.
- aep.xml: sitemap of all AEP-related indexable pages (flag `aep` or AEP/RT-CDP/XDM in path); listed in sitemap-index.xml and robots.txt.
- Data: data/seo/chatgpt_p1_shortlist.csv (1,818 P1 questions, `published_page` blank until a page exists), data/seo/chatgpt_benchmark_prompts.csv (200 neutral prompts, untested).

## Deliberately not done
- No pages for the other 199,000 keywords or 50,000 variants (scaled content risk). Add hubs only when each has distinct, reviewed content.
- No JobPosting schema; no salary, ranking or citation claims.

## Measure
Log the 200 prompts on a schedule (cited yes/no, URL, date). Track utm_source=chatgpt.com referrals and Search Console impressions separately.
