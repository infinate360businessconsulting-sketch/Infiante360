"""Data and AI engineering course outlines, course hub, product engineering and rapid prototyping service pages (19 Dec 2026).

Owner approval: 19 Dec 2026 ("Yes, publish outlines"). Outlines only: no fee, dates, instructor or learner counts are published.
The IBM/Udemy catalogue the owner supplied is third-party content and is NOT republished; it is used as topic research only (data/seo/catalog_topic_demand.csv).
"""
import html as _h

e = _h.escape
DATE = "2026-12-19"
OG = "logo-banner.png"
STATUS = ("<p><strong>Status: course outline.</strong> The instructor, schedule, delivery format and fee for this course are confirmed on enquiry. "
          "None of them is published yet, and we do not promise placement, certification or job outcomes.</p>"
          "<p>Use the form below to ask for the syllabus, or <a href=\"../../contact-us.html\">contact us</a> to plan a team batch.</p>")
FREE = {
    "sql": [("test-series/sql-for-data-analysts.html", "SQL for data analysts: practice set"), ("test-series/sql-window-cte-scenarios.html", "SQL window functions and CTEs: scenarios"),
            ("test-series/sql-data-quality-check-scenarios.html", "SQL data quality checks: scenarios")],
    "snowflake": [("test-series/snowflake-bigquery-basics.html", "Snowflake and BigQuery basics: practice set"), ("test-series/snowflake-governance-scenarios.html", "Snowflake governance: scenarios"),
                  ("services/snowflake-data-modernization.html", "Snowflake data modernization consulting")],
    "kafka": [("test-series/kafka-streaming-basics.html", "Kafka streaming basics: practice set"), ("test-series/kafka-event-streaming-scenarios.html", "Kafka event streaming: scenarios")],
    "spark": [("test-series/sql-window-cte-scenarios.html", "SQL window functions and CTEs: scenarios"), ("services/data-engineering.html", "Data engineering for customer data platforms")],
    "databricks": [("services/cloud-data-platforms.html", "Cloud data platforms for MarTech"), ("services/data-engineering.html", "Data engineering for customer data platforms")],
    "n8n": [("guides/what-is-mcp.html", "What is MCP for enterprise MarTech?"), ("services/agentic-ai-mcp.html", "Agentic AI and MCP consulting")],
}


def _rel(p, depth=2):
    return "../" * depth + p


def course(slug, key, name, title, desc, kws, answer, modules, projects, prereq, martech, source, faqs, interest):
    path = f"academy/courses/{slug}.html"
    mods = "".join(f'<details class="qa"><summary>Module {i + 1}: {m}</summary><ul>' + "".join(f"<li>{x}</li>" for x in t) + "</ul></details>" for i, (m, t) in enumerate(modules))
    proj = '<p>Practice exercises use sample or synthetic data only.</p><div class="grid-2">' + "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in projects) + "</div>"
    free = "<ul>" + "".join(f'<li><a href="{_rel(p)}">{l}</a></li>' for p, l in FREE[key]) + "</ul>"
    return dict(
        path=path, nav=name, title=title, desc=desc, h1=f"{name} course outline", kicker="Academy · Data & AI engineering", keywords=kws, answer=answer,
        schema="Course", course_name=name, course_workload="", teaches=[name] + [m for m, _ in modules[:3]], date=DATE, og_image=OG, bands=True,
        interest=interest, hero_cta=("Ask for the syllabus", "#enquire"), sections=[
            ("What you will learn", mods, "plain", "Curriculum"),
            ("Practice exercises", proj, "alt", "Practice"),
            ("Who it is for and prerequisites", "<ul class=\"checklist\">" + "".join(f"<li>{x}</li>" for x in prereq) + "</ul>", "plain", "Audience"),
            ("Where it fits in MarTech and customer data", f"<p>{martech}</p>", "alt", "Context"),
            ("Free practice and reading", free + f'<p>Official documentation: <a href="{e(source[1])}" rel="noopener" target="_blank">{e(source[0])}</a>.</p>', "plain", "Start free"),
            ("Course status", STATUS, "alt", "Status"),
            ("More courses", '<p><a href="index.html">All Infiante360 Tech Academy courses</a> &middot; <a href="../catalogue.html">Course catalogue</a></p>', "plain", "Courses"),
        ],
        faqs=faqs, sources=[source], related=["academy/courses/index.html", "academy/catalogue.html", "academy/index.html", "services/data-engineering.html"])


COURSES2 = [
    course("advanced-sql-training", "sql", "Advanced SQL for analytics and data engineering",
           "Advanced SQL Course Outline: Window Functions, CTEs, Quality",
           "Advanced SQL course outline for analysts and engineers: joins, window functions, CTEs, data quality checks, performance basics and customer data queries.",
           ["advanced sql course", "sql window functions course", "sql for data analysts", "sql data quality", "sql for customer data"],
           "This advanced SQL course outline covers the queries analysts and data engineers write daily: joins, window functions, common table expressions, data quality checks and query performance basics. Exercises use sample customer and event data, not client data.",
           [("Query design", ["Joins and grain: avoiding duplicate rows", "Subqueries and common table expressions", "Set operations"]),
            ("Window functions", ["Ranking, running totals and lag/lead", "Sessionisation of event data", "Deduplication patterns"]),
            ("Data quality", ["Null, duplicate and referential checks", "Reconciling two sources", "Writing repeatable test queries"]),
            ("Performance basics", ["Reading a query plan", "Filtering early, avoiding row explosion", "Partitioning and clustering concepts"])],
           [("Customer event analysis", "Build funnel and retention queries on a synthetic event table."), ("Reconciliation pack", "Compare two customer tables and report mismatches.")],
           ["Comfort with basic SELECT, WHERE and GROUP BY", "A laptop and a free SQL environment (guidance on enquiry)"],
           "SQL is the working language of customer data. Marketing technology teams use it to inspect datasets, validate ingestion, build audiences in warehouses and check that reported numbers match the source.",
           ("PostgreSQL documentation (SQL reference)", "https://www.postgresql.org/docs/current/sql.html"),
           [("Which SQL dialect is used?", "The outline teaches standard SQL ideas first and notes dialect differences. The exact engine is confirmed with the syllabus."),
            ("Is this only for Adobe roles?", "No. It suits any analyst or engineer who works with customer or event data.")], "data"),
    course("snowflake-data-engineering-training", "snowflake", "Snowflake data engineering",
           "Snowflake Data Engineering Course Outline: Pipelines",
           "Snowflake data engineering course outline: warehouse concepts, loading and transforming data, access control, cost awareness and customer data models.",
           ["snowflake course", "snowflake data engineering training", "snowflake for beginners", "snowflake data loading", "snowflake customer 360"],
           "This Snowflake data engineering outline teaches how a cloud data warehouse stores, loads and serves data. Topics include virtual warehouses, loading and transformation, roles and access control, cost awareness and modelling customer data for analytics. Practice uses sample data.",
           [("Platform concepts", ["Databases, schemas and virtual warehouses", "Storage and compute separation", "Worksheets and basic administration"]),
            ("Loading and transforming", ["Stages and bulk loading", "Semi-structured data", "Incremental loads and tasks"]),
            ("Security and governance", ["Roles and privileges", "Masking and handling of personal data", "Auditing access"]),
            ("Modelling and cost", ["Raw, cleaned and business layers", "Customer 360 table design", "Warehouse sizing and cost awareness"])],
           [("Incremental load", "Load a sample file set and apply only new and changed rows."), ("Role design", "Design roles so analysts see masked personal data.")],
           ["Good SQL fundamentals", "Basic understanding of files and tables"],
           "Many enterprises keep customer data in a cloud warehouse and feed it to marketing platforms. Knowing how that layer is modelled and governed helps MarTech and CDP teams plan reliable integrations.",
           ("Snowflake documentation", "https://docs.snowflake.com/"),
           [("Are you a Snowflake partner?", "We do not claim Snowflake partner status. Snowflake is a trademark of Snowflake Inc."),
            ("Do I need a paid account?", "Trial options are described in the syllabus; the outline does not assume a paid account.")], "data"),
    course("apache-kafka-training", "kafka", "Apache Kafka event streaming",
           "Apache Kafka Course Outline: Topics, Streams and Event Design",
           "Apache Kafka course outline: topics, partitions, producers, consumers, delivery guarantees, schema design and streaming customer events into platforms.",
           ["apache kafka course", "kafka training", "kafka for beginners", "event streaming course", "kafka customer events"],
           "This Apache Kafka outline explains event streaming from first principles: topics and partitions, producers and consumers, delivery guarantees, event schema design and how to stream customer events to downstream platforms. Exercises run on a local sandbox with sample events.",
           [("Core concepts", ["Topics, partitions and offsets", "Producers and consumers", "Consumer groups"]),
            ("Reliability", ["Delivery guarantees and idempotency", "Retention and replay", "Handling failures and retries"]),
            ("Event design", ["Event naming and schemas", "Versioning without breaking consumers", "Personal data in events"]),
            ("Integration", ["Connectors at a conceptual level", "Streaming into a warehouse or platform", "Monitoring lag"])],
           [("Customer event stream", "Produce and consume a sample page-view and purchase stream."), ("Replay drill", "Rebuild a consumer state by replaying retained events.")],
           ["Basic programming or scripting", "Understanding of APIs and JSON"],
           "Real-time personalisation and activation depend on events arriving reliably. Kafka is one common way organisations move those events between systems before they reach a customer data platform.",
           ("Apache Kafka documentation", "https://kafka.apache.org/documentation/"),
           [("Is Kafka required for AEP?", "No. AEP offers several ingestion methods; Kafka is one way an organisation may stream events to it."),
            ("Does the course cover running Kafka in production?", "It covers design and operating concepts, not a full operations programme.")], "data"),
    course("apache-spark-pyspark-training", "spark", "Apache Spark and PySpark",
           "Apache Spark and PySpark Course Outline for Data Engineers",
           "Apache Spark and PySpark course outline: DataFrames, transformations, joins, partitioning, performance basics and building batch pipelines on sample data.",
           ["apache spark course", "pyspark training", "pyspark for data engineers", "spark dataframes course", "spark batch pipelines"],
           "This Apache Spark and PySpark outline teaches distributed data processing with DataFrames. You learn transformations and joins, how partitioning affects performance, reading and writing common file formats, and structuring a repeatable batch pipeline. Practice uses sample data on a local or hosted cluster.",
           [("Spark basics", ["Driver, executors and lazy evaluation", "DataFrames and schemas", "Reading and writing Parquet and CSV"]),
            ("Transformations", ["Select, filter, group and window", "Joins and skew", "User-defined functions and when to avoid them"]),
            ("Performance", ["Partitioning and shuffles", "Caching", "Reading the Spark UI"]),
            ("Pipelines", ["Idempotent batch jobs", "Testing transformations", "Scheduling concepts"])],
           [("Event aggregation job", "Aggregate a large synthetic event file into daily customer metrics."), ("Join and skew drill", "Diagnose and fix a slow join on uneven keys.")],
           ["Basic Python", "SQL fundamentals"],
           "Customer data volumes often exceed what a single machine handles. Spark is one tool teams use to prepare and aggregate that data before it feeds analytics or marketing platforms.",
           ("Apache Spark documentation", "https://spark.apache.org/docs/latest/"),
           [("Do I need Scala?", "No. The outline uses Python (PySpark)."), ("Is this the same as Databricks?", "Databricks is a platform that runs Spark. The Databricks outline covers that platform separately.")], "data"),
    course("databricks-lakehouse-training", "databricks", "Databricks lakehouse fundamentals",
           "Databricks Course Outline: Lakehouse, Notebooks and Pipelines",
           "Databricks course outline: workspace and notebooks, Delta tables, ingestion, transformations, governance concepts and a sample customer data pipeline.",
           ["databricks course", "databricks training", "databricks lakehouse", "delta lake course", "databricks data engineering"],
           "This Databricks outline introduces the lakehouse approach: workspaces and notebooks, Delta tables, ingesting and transforming data, and governance concepts. You build a sample customer data pipeline and learn how its output can feed analytics and marketing platforms.",
           [("Workspace basics", ["Clusters, notebooks and jobs", "Files, tables and catalogs", "Working with Spark in notebooks"]),
            ("Delta tables", ["Creating and updating tables", "Time travel and table history", "Schema changes"]),
            ("Pipelines", ["Ingesting files incrementally", "Bronze, silver and gold layers", "Scheduling jobs"]),
            ("Governance", ["Access control concepts", "Handling personal data", "Lineage and auditing basics"])],
           [("Layered pipeline", "Build raw, cleaned and business tables from sample customer files."), ("Audit drill", "Use table history to explain how a metric changed.")],
           ["SQL fundamentals", "Basic Python or Spark awareness"],
           "Some organisations keep customer data in a lakehouse and activate it through marketing platforms. Understanding that layer helps MarTech teams ask better questions about data freshness and quality.",
           ("Databricks documentation", "https://docs.databricks.com/"),
           [("Are you a Databricks partner?", "We do not claim Databricks partner status. Databricks is a trademark of Databricks, Inc."),
            ("Does it prepare for a vendor certification?", "The outline does not promise certification outcomes. Ask about exam alignment when you request the syllabus.")], "data"),
    course("n8n-ai-workflow-automation-training", "n8n", "n8n and AI workflow automation",
           "n8n AI Workflow Automation Course Outline: Agents and Webhooks",
           "n8n course outline: workflows, webhooks, APIs, scheduling, error handling and adding AI steps with human approval and safe credential handling.",
           ["n8n course", "n8n training", "ai workflow automation course", "n8n ai agents", "n8n webhooks tutorial"],
           "This n8n outline teaches workflow automation: triggers, webhooks, API calls, data transformation, scheduling and error handling. It then adds AI steps with human approval, careful credential handling and logging, using sample data and test accounts only.",
           [("Workflow basics", ["Triggers, nodes and expressions", "Webhooks and API calls", "Scheduling"]),
            ("Reliability", ["Error workflows and retries", "Idempotency and de-duplication", "Logging and monitoring"]),
            ("AI steps", ["Calling a language model from a workflow", "Human approval before actions", "Evaluating outputs"]),
            ("Security", ["Credential storage, never in workflows or Git", "Least-privilege access", "Data protection and consent"])],
           [("Lead intake workflow", "Validate a form submission, store it and notify a team using test data."), ("Approval-gated draft", "Generate a draft with an AI step and require approval before it is used.")],
           ["Comfort with JSON and basic APIs", "A test environment; no production credentials"],
           "Marketing and data teams automate routine hand-offs. A governed workflow with approvals is safer than an unattended agent, and it is a practical entry point to agentic patterns.",
           ("n8n documentation", "https://docs.n8n.io/"),
           [("Is n8n the only tool covered?", "The outline teaches concepts that transfer to other workflow tools, with n8n used for exercises."),
            ("Does it include MCP?", "MCP is covered at an introductory level. See the Agentic AI course for depth.")], "ai"),
]


def _tiles(items):
    return '<div class="grid-3">' + "".join(
        f'<a class="card link-card" href="{e(h)}"><h3>{e(t)}</h3><p>{e(d)}</p><span class="more">Learn more &rarr;</span></a>' for h, t, d in items) + "</div>"


HUB = dict(
    path="academy/courses/index.html", nav="All courses", date=DATE, og_image=OG, bands=True,
    title="Infiante360 Tech Academy Courses: Adobe, Data and AI Paths",
    desc="All Infiante360 Tech Academy single-tool courses: Adobe MarTech, Agentic AI, SQL, Snowflake, Kafka, Spark, Databricks and n8n, with outlines and enquiry form.",
    h1="Tech Academy courses", kicker="Academy · Course hub",
    keywords=["infiante360 courses", "adobe martech courses", "data engineering courses", "agentic ai course", "snowflake kafka spark course"],
    answer="This page lists the single-tool courses at Infiante360 Tech Academy. Adobe Experience Cloud and Agentic AI courses are listed with their detail pages, and data engineering courses (SQL, Snowflake, Kafka, Spark, Databricks, n8n) are published as outlines. Fees, dates and instructors are confirmed on enquiry.",
    schema="CollectionPage", lede="Pick one tool, or combine courses into a path. Outlines show the curriculum; fees and schedules are confirmed on enquiry.", sections=[
        ("Adobe MarTech and AI courses", _tiles([
            ("rtcdp-training.html", "Real-Time CDP", "Profiles, audiences and activation."), ("ajo-training.html", "Journey Optimizer", "Journeys, messages and decisioning."),
            ("cja-training.html", "Customer Journey Analytics", "Cross-channel analysis."), ("adobe-analytics-training.html", "Adobe Analytics", "Implementation and reporting."),
            ("web-sdk-training.html", "Web SDK and Tags", "Data layers and datastreams."), ("agentic-ai-training.html", "Agentic AI for MarTech", "Agents, tools and governance."),
            ("aep-certification-prep.html", "AEP certification preparation", "Exam-style preparation."), ("aep-training.html", "AEP training", "Platform foundations.")]), "plain", "Adobe and AI"),
        ("Data and AI engineering outlines", _tiles([
            ("advanced-sql-training.html", "Advanced SQL", "Window functions, CTEs and data quality."), ("snowflake-data-engineering-training.html", "Snowflake data engineering", "Loading, governance and modelling."),
            ("apache-kafka-training.html", "Apache Kafka", "Event streaming and event design."), ("apache-spark-pyspark-training.html", "Apache Spark and PySpark", "Distributed batch pipelines."),
            ("databricks-lakehouse-training.html", "Databricks lakehouse", "Delta tables and pipelines."), ("n8n-ai-workflow-automation-training.html", "n8n AI workflow automation", "Governed automation with approvals.")]), "alt", "Data and AI"),
        ("Programs, practice and catalogue", '<ul class="checklist"><li><a href="../../training/index.html">Career accelerator (live program)</a></li><li><a href="../catalogue.html">Full course catalogue, including topics in planning</a></li>'
         '<li><a href="../../test-series/index.html">Free MCQ test series and practice exams</a></li><li><a href="../videos.html">Demo sessions</a></li><li><a href="../simulators.html">Simulators</a></li></ul>', "plain", "Next steps"),
    ],
    faqs=[("Are all courses available now?", "Adobe MarTech and Agentic AI courses have detail pages. Data engineering courses are outlines; schedule, instructor and fee are confirmed on enquiry."),
          ("Are these courses certified or accredited?", "No accreditation or certification is claimed. Ask about exam alignment when requesting a syllabus.")],
    related=["academy/index.html", "academy/catalogue.html", "training/index.html"])

PRODUCT_ENG = dict(
    path="services/product-engineering.html", nav="Product engineering", date=DATE, og_image=OG, bands=True, interest="data",
    title="Product Engineering for MarTech and Customer Data Products",
    desc="Scoped product engineering for MarTech and customer data: discovery, architecture, pipelines, APIs, internal tools and AI-assisted workflows.",
    h1="Product engineering for MarTech and customer data", kicker="Services · Engineering",
    keywords=["product engineering consulting", "martech product engineering", "customer data product development", "data pipeline development", "ai workflow engineering"],
    answer="Infiante360 product engineering helps teams design and build the data and workflow products around their marketing technology: pipelines, APIs, internal tools and AI-assisted workflows. Work is scoped in writing, built with your team and reviewed against security, privacy and maintainability requirements before release.",
    schema="Service", hero_cta=("Discuss your product", "#enquire"), sections=[
        ("What we help build", '<ul class="checklist cols-2"><li>Data pipelines into and out of customer data platforms</li><li>Event collection and validation layers</li><li>APIs and integration services</li><li>Internal tools for marketing and data teams</li><li>AI-assisted workflows with human approval</li><li>Dashboards and quality monitors</li></ul>', "plain", "Scope"),
        ("How an engagement runs", '<div class="grid-2"><div class="card"><h3>1. Discover</h3><p>Clarify users, outcomes, data sources, constraints and risks.</p></div><div class="card"><h3>2. Design</h3><p>Agree architecture, data model, security and success measures.</p></div>'
         '<div class="card"><h3>3. Build</h3><p>Deliver in small, reviewed increments in your repositories and environments.</p></div><div class="card"><h3>4. Hand over</h3><p>Documentation, tests, runbooks and training for your team.</p></div></div>', "alt", "Approach"),
        ("Engineering standards", '<ul><li>Secrets stay in your credential manager, never in code or Git.</li><li>Personal data is minimised and handled under your consent and retention rules.</li><li>Changes are tested and reversible; production is not changed without a backup and your approval.</li><li>We state what is tested and what is not.</li></ul>', "plain", "Standards"),
        ("What this page does not claim", "<p>We publish no client names, delivery counts or performance figures here. Outcomes depend on your data, systems and team, and are agreed per engagement.</p>", "alt", "Honesty"),
        ("Related", '<p><a href="data-engineering.html">Data engineering</a> &middot; <a href="rapid-prototyping.html">Rapid prototyping</a> &middot; <a href="cloud-data-platforms.html">Cloud data platforms</a> &middot; <a href="delivery-approach.html">Delivery approach</a> &middot; <a href="staff-augmentation.html">Staff augmentation</a></p>', "plain", "Next"),
    ],
    faqs=[("Do you build full products or advise only?", "Both are possible. Engagement shape, scope and ownership are agreed in writing before work starts."),
          ("Who owns the code?", "Ownership is set in the agreement; typical arrangements place it in your repository.")],
    related=["services/data-engineering.html", "services/rapid-prototyping.html", "services/index.html"])

PROTO = dict(
    path="services/rapid-prototyping.html", nav="Rapid prototyping", date=DATE, og_image=OG, bands=True, interest="advisory",
    title="Rapid Prototyping for MarTech, Data and AI Ideas",
    desc="Test a journey, data flow or AI agent idea before you commit: a time-boxed prototype on synthetic or approved sample data, with findings and a go or no-go view.",
    h1="Rapid prototyping for MarTech, data and AI", kicker="Services · Prototypes",
    keywords=["martech prototype", "ai agent prototype", "customer data proof of concept", "journey prototype", "data pipeline proof of concept"],
    answer="A prototype tests an idea cheaply before you invest in a full build. Infiante360 rapid prototyping produces a working demonstration of a journey, data flow or AI agent on synthetic or approved sample data, plus architecture notes, risks and a clear recommendation on whether to proceed.",
    schema="Service", hero_cta=("Scope a prototype", "#enquire"), sections=[
        ("What a prototype delivers", '<ul class="checklist cols-2"><li>A working demonstration of the core idea</li><li>Architecture sketch and data flow</li><li>Assumptions, risks and open questions</li><li>A go, adjust or stop recommendation</li><li>Estimated effort for a production build</li><li>Notes your team can reuse</li></ul>', "plain", "Outputs"),
        ("Typical prototype topics", '<div class="grid-2"><div class="card"><h3>Customer data</h3><p>Identity matching rules, profile design, audience logic.</p></div><div class="card"><h3>Journeys</h3><p>Trigger, decision and message flows on test data.</p></div>'
         '<div class="card"><h3>AI agents</h3><p>A tool-using assistant with approval steps and logging.</p></div><div class="card"><h3>Pipelines</h3><p>Ingestion, validation and transformation of sample data.</p></div></div>', "alt", "Ideas"),
        ("Ground rules", "<ul><li>Prototypes use synthetic or explicitly approved sample data.</li><li>A prototype is not production software and is not presented as such.</li><li>No live customer messaging or production changes are made.</li><li>Scope and duration are agreed in writing first.</li></ul>", "plain", "Rules"),
        ("Existing demos", '<p>See the <a href="../academy/simulators.html">simulators</a>, <a href="../academy/videos.html">demo sessions</a> and <a href="../use-cases/index.html">use-case library</a>.</p>', "alt", "Explore"),
        ("Related", '<p><a href="product-engineering.html">Product engineering</a> &middot; <a href="agentic-ai-mcp.html">Agentic AI and MCP</a> &middot; <a href="data-engineering.html">Data engineering</a></p>', "plain", "Next"),
    ],
    faqs=[("How long does a prototype take?", "Duration depends on scope and is agreed in the proposal; we do not quote a standard duration here."),
          ("Can a prototype become the production build?", "Sometimes parts are reused, but production needs its own design, testing and security review.")],
    related=["services/product-engineering.html", "services/agentic-ai-mcp.html", "services/index.html"])

COURSES2_ALL = COURSES2 + [HUB, PRODUCT_ENG, PROTO]
NEW_COURSE_PATHS = [p["path"] for p in COURSES2_ALL]
