# PROGRESS (checkpoint file; update after every batch)

Canonical site: https://infiante360techacademy.com/ (GitHub Pages, workflow `.github/workflows/pages.yml`). Build and validation run in CI only; `src/build.py` cannot be run in the agent session because of the privacy plugin.

## Done and verified in CI
- Workbook ingest to `data/seo/*` (12 datasets reconciled). `scripts/seo_ingest.py`.
- CI health inventory (`scripts/seo_inventory.py`, `scripts/seo_report_print.py`). Run 45557767016: 249 pages, 0 long titles, 0 orphans, 0 sitemap gaps, 0 missing H1/description/canonical, 0 broken links.
  - The earlier "46 long titles / 19 missing sitemap pages" were measurement bugs (SVG title text; the corporate section has its own sitemap). Fixed in the script, not by rewriting pages.
  - Real fixes: 3 corporate titles shortened, 2 corporate H1s made distinct, site-verification file excluded as a utility page.
- `SITE_BASE` set in the workflow; live canonical host confirmed in Chrome.
- 1,000-keyword mapping (`scripts/seo_keyword_map.py`), gap registry, generation queue, coverage report. Run 45558101783 passed.
- Agent framework: 40-agent registry, orchestrator, 15 working deterministic agents, 18 unit tests. Run 45558298932 passed: tests 18/18, pipeline 14/14 OK, JSON-LD all valid, no secret-pattern hits.

## Findings needing owner action
- Past-dated promotional content (as of 2026-11-25): `lp/martech-sme-accelerator`, `lp/enterprise-martech-demo`, `lp/martech-demo-bootcamp`, `academy/community`. Needs the next batch dates before copy is changed. No dates have been invented.
- `platform/.env.example` is tracked; confirm it holds placeholders only (the scan found no key patterns).

## Not started
New guide pages (5 queued service pages await approval; Adobe Commerce blocked on confirmation), image pipeline, social queue (90 posts), AI-visibility registry (100 queries, none tested), per-page content enhancement, admin dashboard, remaining docs.

## Needs owner input
- Open gaps in `docs/KEYWORD_COVERAGE_REPORT.md`; programme fees, schedules and durations (approved catalogue).
- Whether Adobe Commerce delivery is a real offering.
- Adobe partner-badge authorization: the supplied banners show partner wording; none is used until documented.

## 2026-11-25 batch (CI run for af98f2b: success; 231 pages built, 230 sitemap URLs, 0 orphans, 24 tests)
- Done: evergreen cohort config (CI-verified); Google verification tags served (served, NOT verified until Search Console confirms).
- Done: image engine (scripts/visual_engine.py, scripts/image_pipeline.py): deterministic SVG + Pillow, approved logo composited, WebP/PNG, manifests in data/seo/image_*.json. No generative model available here (no GPU, model hosts unreachable); vendor logos not embedded (no official files or permission on record).
- Done: five consulting pages (Snowflake, BigQuery, Databricks, Kafka, enterprise architecture) with per-page og:image and Service schema; queue PG-001..005 marked generated. Adobe Commerce stays pending_confirmation (data/seo/service_registry.json).
- Drafted, not sent/submitted: RSS submission kit (data/distribution/), press release draft (docs/PRESS_RELEASE_DRAFT.md), white-label footer link fixes (docs/WHITE_LABEL_FOOTER_LINKS.md).
- Remaining: 365 articles / 50 pillars / 30 landing intentions / 26 use cases in controlled batches; child sitemaps; 100 AI-discovery questions; AI-visibility registry (Not tested); 90-day social queue; admin dashboard; more agents; replace entdemo placeholder visuals; owner items (partner documentation, dates, fees, legal address, SPF/DKIM/DMARC).

## 2026-11-25 article batch 1
- 20 articles (A-001..A-020) from the 365-idea plan (ids 351-365, 21, 22, 235, 246, 243): src/content_articles.py, content_articles2.py, queue in data/seo/article_queue.json (345 still queued, none generated).
- Child sitemaps (sitemaps/<category>.xml, images.xml) and sitemap-index.xml added; sitemap.xml remains the complete list. robots.txt lists the index. Submission to Search Console is the owner's step.
- Article hero images not yet generated (pipeline supports it; next batch).

## 2026-11-25 batch 2
- Article diagrams: 20 specs (scripts/make_article_specs.py) -> SVG/WebP/OG via visual_engine + image_pipeline (25 images total, quality gate 0 failures); each article now has its own og:image and an inline diagram.
- data/seo/pillar_decisions.json: all 50 pillars map to an existing hub (no new pillar pages; decision per pillar recorded).
- data/seo/ai_visibility_registry.json/.csv: 100 neutral queries mapped to target URLs, every result "Not tested" (no fabricated results).

## 2026-11-25 research engine (phase 1)
- data/research/topic_registry.json: 50 topics checked against existing pages (26 exist, 21 new candidates, 2 blocked on data, 1 needs sources).
- /research/ hub + first research article (MCP and CDPs) with diagram; scripts/validate_research.py + tests (33 pass).
- docs/adr/ADR-001 (approval-gated pipeline; proposed), RESEARCH_OPERATIONS, EDITORIAL_STANDARDS, SOURCE_VERIFICATION.
- marketing/config/* and one LinkedIn draft set (pending_review; auto-publish/comment/connect/message all false, tested).
- NOT built: 25 research agents (only deterministic checks exist), source registry, research RSS, whitepapers, dashboard, scheduled runs, daily LinkedIn routines. Need owner decisions in ADR-001.

## 2026-11-25 demo video + banner slider
- Created: assets/media/infinate360-demo.mp4 (+poster), src/banners.py, content/banners.json (empty), assets/banners/, tests/test_banners.py
- Updated: src/content_home.py (Watch the demo section; slider only if approved banners), assets/site.css, assets/site.js
- Banners NOT published: supplied banners carry unverified claims (Adobe Solution Partner badge, learner counts, placement, salary, lifetime access). Add with approved=true after owner review.
- 8 banners published in slider (content/banners.json). Held back: CJA (invented dashboard figures), Agentic dark (third-party logos), 'certification'/'Get Certified'/'Industry Certification' banners, 'Download Syllabus/Curriculum' banners, 'Career/Interview/Talent support' banners, duplicates.

## 2026-11-25 use-case library
- Created: data/usecases/martech_use_cases.csv (4000 rows, owner-supplied, all 'Illustrative design pattern'), src/content_usecase_library.py (hub + 40 industry pages at use-cases/library/), tests/test_usecase_library.py
- Updated: banners slider prefix, content_growth.py hub link, content_kb.py, build.py (sitemap2.xml = all use-cases/ URLs; in sitemap-index + robots)
- Decision: 4000 rows published as 40 industry pages x 100 patterns, NOT 4000 pages (rows repeat across industries: 1686 distinct patterns; per-row pages would be near-duplicates, CLAUDE.md rule).
- Not used: 50,000-keyword sitemap/CSV in the website zips (mass keyword pages); Trustpilot quotes about another company (OAD Solutions) in career-accelerator HTML; Unsplash stock images.

## 2026-11-25 extra pages (sitemap3)
- Created: src/content_extra.py (2 academy pages, flagged sitemap3), data/seo/extra_pages_register.json (disposition of every supplied file), data/distribution/rss_source_candidates.csv (unvalidated), tests/test_extra_pages.py
- Updated: build.py (sitemap3.xml + robots), content_kb.py, content_industry.py (inbound links)
- Not published: duplicate about/contact pages, standalone package site, other company's Trustpilot reviews, 50k keyword files, apps/agents (not run). See register.

## 2026-11-25 top-of-page rolling slider
- Created: assets/banners/research-ai-agent-orchestration.webp (9th banner, "TM" mark only)
- Updated: src/banners.py (select() matches banner `topics` to page path/title/category/keywords, skips self-link, fallback fill to 3; top_slider()), content/banners.json (topics, fallback), build.py (top_slider first in <main>), assets/site.css, assets/site.js (5s auto-roll, pause button, swipe, arrow keys, pauses off-screen/hidden tab, none under reduced-motion), tests
- Removed in-body sliders from home, use-case library and extra pages (now one slider per page, at top). No slider on lp/, corporate/, 404, legal pages.
- Held: new "Explore Courses" banner (Industry Certification + Adobe logo), 5 research banners carrying the registered-trademark symbol (no registration documented), research banner with "RDSEARCH" typo, text-free globe, plus earlier 12 held.

## 2026-11-25 community and events (from 2027 strategy docs)
- Phone: +91 82968 93895 / wa.me/918296893895 confirmed as the only number in src, lms-site, assets (no change needed).
- Created: academy/community-tracks.html (10 Adobe/MarTech/AI topic tracks), academy/event-calendar.html (3 proposed weekly slots, 10 event concepts, none scheduled); both in sitemap3.xml, in content_extra.py
- Updated: content_cases.py (inbound links from academy/community.html), extra_pages_register.json, tests
- Not published: SkillSurf 500-course catalog, Startup Studio, Explorer, other-brand communities/events, LinkedIn member counts (unverified, overlapping). Needs owner: legal entity/domain per brand.

## 2026-11-25 ecosystem + locations (sitemap4.xml)
- Owner said "yes add more pages as my company names ... localities ... sitemap4.xml". Legal entities/domains still unconfirmed, so brand pages claim no structure, offices, counts, dates or fees.
- Created: src/content_group.py (24 pages: ecosystem hub, SkillSurf, Infinate360Explorer, Startup Studio, CXO Hive; locations hub, 17 countries, Bengaluru), data/seo/sitemap4_keyword_map.csv (page -> keywords), tests/test_group_pages.py
- Updated: build.py (sitemap4.xml in index + robots; footer links to ecosystem/ and locations/), content_kb.py, extra_pages_register.json
- Country pages: real law + regulator + channel rule + design note per country, guidance not legal advice, no local office claimed. Sources are regulator home pages (not link-checked from CI).
- Deferred: jobs RSS/newsroom/PR engines (need sources/approvals), city pages (thin duplicates).

## 2026-11-25 products + events (sitemap4.xml)
- Owner: "create my company website as separate products ... go-ahead ... build it, make it live, create multiple events" (+ MarTechJobs-style Explorer spec). Legal entity/domain per brand still unconfirmed, so "being confirmed" wording stays.
- Created: src/content_products.py (16 pages: products hub; Explorer jobs-by-technology, jobs-by-role, resume scanner, employers, course-to-role map; CXO Hive programme; events hub + 8 proposed events across the 4 products), tests/test_product_pages.py; 16 rows in data/seo/sitemap4_keyword_map.csv
- Updated: content_group.py (hub rows, inbound links), content_kb.py, build.py (footer links to products/ and events/)
- Events: all "date to be announced", no fees, speakers, counts. Startup events: no funding/investor promise.
- Not built/claimed: live jobs feed (needs owner-named sources with checked terms), resume upload/scanner, employer portal, salary data, CXO fees (Rs 1,00,000 vs 1,50,000 conflict unresolved), Salesforce/Braze courses.

## 2026-11-25 jobs, event categories, 180-day plan, marketing OS
- Owner prompts: remove "being confirmed" from marketing pages (done in content_group.py/content_products.py; no legal-entity claims made); job portal only via permitted sources; events platform; master execution.
- Created: jobs/index.html (7 official portal links, no scraped listings), events/categories.html (20 categories), events/180-day-calendar.html (relative months, no dates), docs/MARKETING_OS.md; 3 keyword rows.
- Not done: 300 articles/30 pillars (backlog, distinct angles only), live job feed, event registration/payment/attendance (needs backend), SkillSurf domain, legal pages' entity details, analytics access.

## 2026-11-25 SEO/AEO/GEO + video-sitemap brief
- Already in place (reused, not regenerated): robots.txt with AI search bots separated from AI training bots, llms.txt + llms-full.txt + answers.json, sitemap-index + category sitemaps (events/ in sitemaps/training.xml) + images.xml, RSS feeds, JSON-LD validation in CI.
- Created: src/videos.py (video sitemap + VideoObject generator from content/videos.json), content/videos.json (empty), tests/test_videos.py. build.py writes sitemaps/videos.xml only when a video is approved + transcribed.
- Not registered: infinate360-demo.mp4 / promo.mp4 (10 s, silent, same footage, garbled on-screen text, no transcript): decorative, not educational; fake video watch pages would be thin.
- Not done: 300 articles/30 pillars/705 images/one-minute videos (backlog), IndexNow key + submissions and Search Console/Bing submission (owner accounts), AI-citation benchmark of 100 questions (needs permitted sampling, owner go-ahead), admin dashboard, feed.json.

## 2026-11-25 approval-to-proceed: batch 1 of the article programme + IndexNow + benchmark
- Owner approved content/images/videos/IndexNow/benchmark/dashboard. Done this session:
  - Guide batch 1 (10 distinct guides, XDM, sandboxes, audience evaluation, destinations, governance, CJA vs AA, Web SDK datastreams, MCP vs REST, AI coworker scope, Customer 360 layers): src/content_batch1.py, scripts/make_batch1_specs.py, 10 specs + 40 image files (deterministic SVG -> WebP/PNG via visual_engine + image_pipeline), tests/test_batch1.py. Images auto-listed in image sitemap (og_image).
  - IndexNow: indexnow/<key>.txt (public token), scripts/indexnow.py (dry run by default), pages.yml copies key to site root and runs a best-effort post-deploy submit of URLs with lastmod in the last 2 days.
  - AI citation benchmark: 100 questions in data/seo/ai_citation_benchmark.csv (results EMPTY), docs/AI_CITATION_BENCHMARK.md manual workflow.
- Blocked: voiceover (Piper installs but voice models cannot be downloaded: huggingface/github blocked from this workspace; no TTS engine present) => no narrated videos, no video-sitemap entries; admin dashboard (not started; admin/ is the CMS config); Search Console/Bing need owner accounts.
- Remaining article programme: 290 articles + 30 pillars + ~695 images, in batches of 25 (this batch: 10).
- Fix: live domain is served by Vercel (vercel.json, build output only), not GitHub Pages; key file copy moved into build.py so both hosts serve it. IndexNow submit step runs after the GitHub Pages deploy only, so confirm the key URL serves before relying on it. An admin/dashboard.html already exists in build.py (dashboard_html()).

## Identity update (legal name)
- Legal name PAVAN BABU GANDLA; brand "Infiante360 Business Consulting & Tech Academy"; email + phone (+91 82968 93895) shown in footer (mailto/tel links), privacy, about, contact, FAQ, corporate training, services and legal pages; corporate/, lms-site/ and email templates updated.
- Second number +91 9490164044 only in Organization JSON-LD (not visible). Structured data normally should match visible content - review.
- Open: payment/billing and refund terms not supplied (no policy invented); no checkout pages exist; SEO section of the brief not received.

## Course catalogue (2026-11-26)
- `data/catalogue/catalogue.json`: owner's 15 categories / 150 topics from the TrainerCentral brief. All draft except 11 mapped to existing live pages.
- `src/content_catalogue.py` renders `academy/catalogue.html`: names only published courses (Know more links), counts the rest as "in planning". Linked from links.html.
- Open: SAP, Guidewire, Microsoft, IBM, cybersecurity, software courses need curriculum, instructor, fee, schedule before any page. Banners for them not made. TrainerCentral email not sent (recipient not given). Not built locally (CI validates).

## Batches landing (2026-11-26)
- `lp/batches.html` from `src/content_batches.py` (reuses `landing()`); linked from links.html. No dates or fees stated (none confirmed).
- Lead routing doc: `docs/growth/batch-lead-routing.md`. Open: confirm `LEAD_WEBHOOK_URL` is set on Vercel and which CRM; supply next batch dates and fees.

## Social calendar (2026-11-26)
- `data/social/calendar-100.csv` (100 posts, 27 Nov 2026 to 24 Jan 2027), `scripts/build_social_calendar.py`, `docs/growth/social-calendar-guide.md`, 20 banner PNGs in `assets/social/` (new, deploy with the site). Nothing posted. Open: confirm upload tool timezone, owner review before upload, specific YouTube video URLs, batch dates.
- YouTube titles and descriptions for all 100 calendar posts: `data/social/youtube-descriptions-100.csv` (+ script). Chapters to be added after recording.

## Practice hub (2026-11-26)
- Owner shared another company's site (AdsBot) as reference. Not copied. Built an original `academy/practice.html` (src/content_practice.py) that links only existing resources: simulators, lab guides, quiz, handout, interview questions, LMS test series. No sandbox, badge or graded-mission claims. Linked from links.html.
- Not built: private per-learner sandboxes, auto-checked missions, verifiable credentials, MCP lab access. These need product work; scope and owner decision pending.

## Practice labs (2026-11-26)
- Owner wants paid labs. Not built. Added waitlist `lp/labs.html` (src/content_labs.py) and `docs/labs/LABS_PRODUCT_SCOPE.md`. No price, no checkout, no feature claims. Open: Phase 1 topic, delivery model, price, refund terms, payment path.

## Practice Lab Phase 1 (2026-11-26)
- Owner approved defaults: Lab 1 identity and XDM, browser-only simulation, free beta, new simple sign-in, invite emails approved by owner. AdsBot content was reference only and not copied.
- Built `labs-private/identity-xdm/`, `api/lab-login.js`, `api/lab-app.js`, `api/_labauth.js`, `assets/lab-login.html`, `scripts/make_lab_invites.py`, vercel.json rewrites, tests, `docs/labs/PHASE1_SETUP.md`. Waitlist page text updated.
- Open: owner sets `LAB_SECRET` in Vercel; generates invites; sends emails after review. Live sign-in not tested until then. Backend (accounts, DB, payments) not built.

## Meetup landing (2026-11-26)
- `lp/meetup.html` (src/content_meetup.py): interest form (name, email, phone via site form -> CRM webhook). Date, venue, agenda null (not supplied). Linked from links.html.
- Owner typed a lab secret value in chat: not stored anywhere; advised to set a long random LAB_SECRET in Vercel and treat the typed value as exposed.
- Meetups are online at Rs 250 each (owner). Meetup page updated: fee stated, payment not taken on the form, payment details by email. No checkout, no refund terms yet. Owner also pasted another company's site (MarTech Mastery) asking to make it "mine": not copied; its claims (salaries, certification rates, learner counts) must not be reused.

## Practices page (2026-11-26)
- Owner pasted Bhasaka Technologies' site as a format reference. Used the layout idea only (hero, services, practices, insights, next step). Not copied: text, Adobe Silver Partner status, certified-engineer and project counts. New original `practices/index.html` (src/content_practices.py) links existing service and guide pages; linked from links.html.

## Price ladder update (26 Nov 2026, owner decision)
- Launchpad ₹5,000; Bronze stays ₹30,000 (owner confirmed no change; reverted); Career Accelerator ₹70,000; Foundation+Advanced ₹70,000; Leadership/Corporate ₹1,50,000/custom; Agentic AI 30-hour ₹53,000.
- Terms: exclusive of 18% GST; credit card +2%; UPI no extra charge.
- New page academy/pricing.html (src/content_pricing.py), linked from links hub. Unchanged: Live Customised ₹1,00,000, meetup ₹250, demo ₹500. No refund terms or checkout built.

## Legal name update (27 Nov 2026, owner request)
- Legal name now "Infiante360 Business Consulting & Tech Academy" (build.py LEGAL_NAME / LEGAL_NAME_HTML, footer, JSON-LD legalName, "Who operates" sections, outreach email footers). Email infinate360businessconsulting@gmail.com and phone +91 82968 93895 / WhatsApp were already in place.

## Search Console 404 fix (27 Nov 2026)
- Coverage drilldown "Not found (404)": 485 URLs = 482 retired mass-generated /pages/<intent>-...-<n>.html, /news, 2 wp-content wildcards.
- Fix: permanent redirects in vercel.json by intent prefix to the closest existing hub (no pages regenerated, per no-near-duplicate rule); /news -> /insights/. wp-content/* left as 404 (no such files exist).
- After deploy: in Search Console, Validate Fix on the 404 issue.

## Content depth batch 1 (27 Nov 2026)
- Audit (72 pages in content modules): 39 under 300 words, 26 under 600. Thinnest were 14 guides and the events/products/lp pages.
- Done: 9 thin guides roughly doubled (160-240 -> 370-480 words) via src/content_depth.py, applied at end of content_kb.py. Documentation-level content only; no results or numbers.
- Not done: events/*, products/*, lp/* pages (dates, prices, outcomes need owner facts); hub pages; pages generated elsewhere. Not expanded to avoid invented detail.

## Content depth batch 2 (27 Nov 2026): "Discovered - currently not indexed"
- GSC export (1000 of ~2470 URLs): 978 were retired /pages/ URLs (now 301-redirected, see 404 fix); 22 real pages.
- Expanded 7 thinnest real pages (insights x2, services/adobe-analytics, stacks/crm-marketing-automation, aep/datasets, solutions/customer-360, academy/community) with keyword-specific sections, FAQs and CTAs linking to live batch registration / architecture review / fees (src/content_depth.py DEPTH2).
- Indexing is Google's decision; sitemap submission and internal links only improve odds. Re-request indexing for the 22 in Search Console after deploy.

## Enterprise demo campaign kit (28 Nov 2026)
- lp/enterprise-martech-demo.html already live; reused, not rebuilt. Kit page not published (front-end-only form, no date).
- Hosted 7 of 10 ad creatives at /assets/campaign/enterprise-demo/; held 02, 04 (Adobe logo) and 09 (partner wording). See docs/growth/enterprise-demo-ads.md.

## sitemap-new.xml (28 Nov 2026)
- build.py writes /sitemap-new.xml (listed in sitemap-index.xml) from src/newpages.py (24 new or expanded pages). sitemap.xml remains the complete list. Pitch doc pushed per owner.

## Brochure pages (28 Nov 2026)
- Source: Infiante360_Company_Brochure.pptx (15 slides, 11 are image banners). New pages: capabilities.html, services/delivery-approach.html, academy/courses/aep-training.html (src/content_brochure_pages.py). Linked from links hub; added to sitemap-new.xml.
- Existing pages reused for RTCDP, AJO, CJA, Agentic AI/MCP, Career Accelerator, corporate training, research. Brochure PDF not hosted: slides carry the Adobe logo (no documented authorisation) and show "Infiante360 / Infinate360" spelling variants.
- Also fixed academy index text: leadership programs up to Rs 1,50,000 (was 1,00,000).

## Snowflake page + sitemapauto.xml (30 Nov 2026)
- New original page services/snowflake-data-modernization.html (no partner claims, no performance figures; competitor page not copied).
- build.py now writes /sitemapauto.xml: all indexable pages, deduped, regenerated every build; listed in sitemap-index.xml. sitemap.xml and sitemap-new.xml unchanged.

## Test series, career assessment, free mentoring, job roles (30 Nov 2026)
- src/content_testseries.py: hub + 30 sets x 10 MCQs (300 of 1,000 requested; 700 remain), career assessment, free mentoring, roles directory (200 roles, 20 tracks).
- Banks: src/ts_q_*.py; roles: data/career/roles.json; api/lead.js ALLOWED extended.
- Sitemaps: sitemap-tests.xml, sitemap-career.xml, sitemap-new.xml, sitemapauto.xml.
- Open: distractor pass on sets 11-30; verify vs Experience League; LEAD_WEBHOOK_URL unverified; no leads until real submissions.
- Batch 2 (30 Nov 2026): sets 31-40 in src/ts_q_more1.py; test series now 40 sets / 400 questions; 600 of 1,000 remain.
- Batch 3 (30 Nov 2026): sets 41-50 in src/ts_q_more2.py; test series now 50 sets / 500 questions; 500 of 1,000 remain.
- AEP conversational layer (30 Nov 2026): src/content_aeprank.py (19 /ask/ pages, 20 /career-roles/ hubs, 8 existing pages enhanced); aep.xml sitemap; kit data in data/seo/; docs/seo/chatgpt-keyword-kit.md. Unmeasured; no ranking claims.
- Batch 4 (30 Nov 2026): role hubs 21-40 (src/content_aeprank2.py, now 40 hubs) and test sets 51-60 (src/ts_q_more3.py, now 60 sets / 600 questions; 400 remain). Finder maps only the first 20 hubs.
- Batch 5 (30 Nov 2026): role hubs 41-60 (content_aeprank3.py, 60 hubs) and sets 61-70 (ts_q_more4.py; 70 sets / 700 questions; 300 remain). Finder remapped to all 60 hubs.
- Batch 6 (30 Nov 2026): sets 71-80 in src/ts_q_more5.py; 80 sets / 800 questions; 200 remain.
- Batch 7 (30 Nov 2026): sets 81-90 in src/ts_q_more6.py; 90 sets / 900 questions; 100 remain.
- Test series sets 91-100 (1,000 questions total) added: src/ts_q_more7.py
- 30 Nov 2026: 310 new questions (sets 101-131; every track now has 100+), src/content_exams.py: 11 track exams + mixed exam of 100 questions each, registration gate (name, email, phone, LinkedIn) + 4-step walkthrough, test-series/exams.html. Exam pages noindex; local build not run (CI validates).
- 6 Dec 2026: replaced the personal name with the company name site-wide (src, corporate, lms-site, content, scripts); footer legal-name line now shows the company only. Person schema name now holds the company name (owner decision); CI validates.
- 6 Dec 2026: Android TWA package prepared (pwa/, android/, docs/android). Not built or published; needs owner Play account and signing key.
- 8 Dec 2026: academy/index.html refreshed via src/content_academy_lp.py (path chooser, at-a-glance facts, free-practice section, reordered). Gallery fetch returned only an index, so layout follows general landing-page conventions.
- 14 Dec 2026: legal name restored to Pavan Babu Gandla in legal-name lines (footers in corporate/ and lms-site/, LEGAL_NAME in src/build.py, Who operates this website section). Other mentions still use the company name.
- 19 Dec 2026: owner approved course outlines. src/content_courses2.py: 6 data/AI course outlines (SQL, Snowflake, Kafka, Spark/PySpark, Databricks, n8n), course hub academy/courses/index.html, services/product-engineering.html, services/rapid-prototyping.html; sitemap-courses.xml; 7 catalogue entries draft->published; logo-banner.png as share image. No fee, dates or instructor published. Course schema omits hasCourseInstance when course_workload is empty. IBM/Udemy xlsx (13,644 third-party courses, IBM-login links) NOT republished; aggregate topic counts only in data/seo/catalog_topic_demand.csv (scripts/catalog_topic_demand.py). Video sitemap still empty: no approved video with transcript in content/videos.json. CI validates (local build not run).
- 19 Dec 2026: owner said add all courses. src/content_courses3.py + data/catalogue/outlines.txt: 120 further course outlines (Adobe, AI, MarTech, data, Snowflake, cloud, SAP, Guidewire, Microsoft, IBM, security, analytics, development) each with its own modules; hub lists them by area; catalogue entries published. Excluded 12 fee/format-dependent programs and corporate bundles (still draft). No fee, dates, instructor or outcome claims; no partner claims. CI validates.
- 20 Dec 2026: owner pasted Simplilearn and Udemy (Snowflake) catalogue pages and asked to add them. Third-party courses are NOT republished (no titles, instructors, prices, ratings or learner counts copied); topics not yet covered got 20 original outlines in data/catalogue/outlines.txt (Agile/Scrum, PMI-ACP prep, SAFe concepts, business analysis, time series, NLP, GenAI essentials, cloud basics, Puppet, Chef, 8 Snowflake specialist topics). Catalogue now lists them. CI validates.
- 21 Dec 2026: Cashfree payments prepared (not verified live): api/cashfree-order|verify|webhook.js, pay/index.html, pay/status.html (noindex), 'Pay securely' on 4 priced program pages, data/payments/products.json (published prices only), docs/PAYMENTS.md, tests/test_payments.py (fails if a Cashfree key is committed). Defaults to sandbox. Credentials only in hosting env vars; the key file the owner uploaded was not used or stored; owner advised to rotate it.
- 21 Dec 2026: Cashfree 'Pay securely' extended to every program with a published fee (7 products: accelerator, foundation+advanced, CXO Hive, customised, Bronze, AEP Launchpad, 30-hour Agentic AI). 3-day demo bootcamp keeps its existing Cashfree hosted form. Courses without a published fee are enquiry-only.
- 21 Dec 2026: off-page kit. data/offpage/directories.csv (50 curated listings in 4 waves + 4 do-not-submit entries), docs/offpage/listing-kit.md (NAP + 50/160/300/750-char descriptions), docs/offpage/DIRECTORY_STRATEGY.md, tests/test_offpage.py. Owner asked for 120,000 directories: declined (link-spam policy, no verifiable list); nothing submitted; account creation and submission are owner actions. Street address unconfirmed (null).
- 21 Dec 2026: owner pasted a third-party list of ~290 directory sites and asked to add and submit. Added as an unvetted pool only (scripts/offpage_triage.py -> data/offpage/unvetted_candidates.csv; spam-pattern names rejected); nothing submitted. Strategy doc updated.
- 21 Dec 2026: owner pasted the course list of infinite360techacademy.vercel.app (12 tracks). 8 already covered by existing pages (AEM, Campaign, Target, Analytics, RTCDP, Agentic AI, LLM/RAG, AI for marketers, workflow automation); added 4 gap outlines (Marketo Engage, Voice and Conversational AI, AI Engineering Bootcamp, MarTech and AI Flagship) with owner-stated weeks/level/format. Not linked to the vercel.app domain (canonical and ownership unconfirmed).
