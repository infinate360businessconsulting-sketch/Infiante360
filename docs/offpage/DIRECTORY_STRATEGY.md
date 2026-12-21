# Off-page and directory strategy (why 50 curated listings, not 120,000)

## Decision
We do not submit to 120,000 directories. Reasons:
1. **Google's spam policies** treat large-scale directory and link schemes as link spam. Mass submission can lead to links being ignored or, at worst, manual actions against the site.
2. **No verified list exists.** A list of 120,000 real, working, relevant directories cannot be checked or maintained, and many bulk lists are dead, paid-only or spam.
3. **Most mass directories add no ranking value** and attract spam traffic to the contact forms.
4. **Platform terms** require the owner to create and verify accounts; Claude cannot do this on the owner's behalf.

## What we do instead (`data/offpage/directories.csv`)
A curated registry of 50 real profiles, directories, communities and publishing platforms, in four waves, plus four "do not submit" entries (Wikipedia, Wikidata, bulk submission services, paid link networks).

| Wave | Focus | Examples |
|---|---|---|
| 1 | Owned profiles, search tools, authority publishing | Google Business Profile, Bing Places, LinkedIn, YouTube, GitHub, Medium, DEV, Search Console |
| 2 | Business and local citations, reviews | Crunchbase, Clutch, GoodFirms, Sulekha, Justdial, Facebook, Quora |
| 3 | Secondary directories and community | DesignRush, Class Central, SlideShare, Reddit (rules permitting) |
| 4 | Optional or conditional | Software directories (only if a software product exists), IndiaMART, Udemy (only if a course is published there) |

## Process (per listing)
1. Check eligibility in the registry notes; skip if the business does not qualify (for example software-only directories).
2. Owner approves, creates and verifies the account.
3. Claude drafts the text from `docs/offpage/listing-kit.md` (same name, website, location and description everywhere).
4. Owner submits; record `live_url`, status and date.
5. Re-check every 90 days that the listing is live and the details match.

## Earning links, not buying them
Original, useful pages attract references: the answers hub, test series, course outlines and guides. Use `docs/offpage/articles.md` and the pitch templates for contributed articles and podcasts, and `docs/offpage/review-request-kit.md` for consented reviews.

## Measure honestly
Google Search Console (links report, impressions for non-branded queries, indexed pages) and Bing Webmaster Tools. Rankings cannot be guaranteed, and "first on Google" is not a promise anyone can make. Report what is observed, per domain.

## Third-party lists (for example the FutureGenApps "directory submission sites" list)
Pasted lists go through `scripts/offpage_triage.py` into `data/offpage/unvetted_candidates.csv`. Nothing in that file may be submitted to. Names that match spam patterns are marked `rejected_pattern`; the rest stay `unvetted` until a person checks each one: editorial review, real audience, topical fit, no paid or reciprocal links, a working site, and a clean look in Search Console-style spam terms. Listed DA numbers are third-party figures and unverified. A vetted directory graduates to `directories.csv`. The list's own advice (no automation, no mass submission, avoid low-quality directories) is the policy here.
