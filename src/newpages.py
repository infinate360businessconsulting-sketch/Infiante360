"""Pages added or substantially expanded since 26 Nov 2026. Feeds sitemap-new.xml (a subset of sitemap.xml, for Search Console tracking).
Add new paths here; build.py skips any path that is not a real, indexable page."""
NEW_PATHS = [
    # new pages
    "academy/catalogue.html", "academy/pricing.html", "lp/batches.html", "academy/practice.html", "lp/labs.html",
    "lp/meetup.html", "practices/index.html", "lp/enterprise-martech-demo.html",
    "services/snowflake-data-modernization.html", "capabilities.html", "services/delivery-approach.html", "academy/courses/aep-training.html",
    # expanded 27 Nov 2026
    "guides/ecid-data-element-adobe-tags.html", "guides/evars-vs-props-adobe-analytics.html", "guides/backfill-months-aep-cja.html",
    "guides/aep-ingestion-methods-batch-streaming.html", "guides/adobe-analytics-source-connector-aep.html",
    "guides/hashed-email-identity-aep.html", "guides/validate-large-batch-ingestion.html", "guides/profile-merge-policies-unification.html",
    "guides/ajo-campaigns-vs-journeys.html", "insights/cloud-for-customer-data.html", "insights/workflow-automation.html",
    "services/adobe-analytics.html", "stacks/crm-marketing-automation.html", "adobe-experience-platform/datasets.html",
    "solutions/customer-360.html", "academy/community.html",
    # test series and career tools, 30 Nov 2026
    "test-series/index.html", "test-series/exams.html", "career/assessment.html", "career/free-mentoring-session.html", "career/job-roles.html",
    "ask/index.html", "career-roles/index.html",
    # courses, product engineering and prototyping, 19 Dec 2026
    *__import__("content_courses2").NEW_COURSE_PATHS,
    *__import__("content_courses3").NEW_COURSE3_PATHS,
]
