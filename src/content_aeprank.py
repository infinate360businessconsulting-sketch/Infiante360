"""Conversational answer pages (/ask/) and expert role hubs (/career-roles/) for AEP-centred search and ChatGPT discovery (30 Nov 2026).
Source: ChatGPT keyword kit (editorial heuristic only; no search volume, ranking or citation evidence exists). One page per distinct intent.
Claims are limited to what the site already offers: courses, labs, free mentoring, delivery approach. Examples are illustrative and use synthetic data."""
import html as _h

e = _h.escape
EL = "https://experienceleague.adobe.com/en/docs"
SRC = {
    "aep": ("Adobe Experience Platform documentation", f"{EL}/experience-platform"),
    "ajo": ("Adobe Journey Optimizer documentation", f"{EL}/journey-optimizer"),
    "cja": ("Customer Journey Analytics documentation", f"{EL}/analytics-platform/using/cja-landing"),
    "sdk": ("Adobe Experience Platform Web SDK", f"{EL}/experience-platform/web-sdk/home"),
    "mcp": ("Model Context Protocol", "https://modelcontextprotocol.io/"),
}
DATE = "2026-11-30"


def _ul(items):
    return "<ul class=\"checklist\">" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def _ol(items):
    return "<ol>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ol>"


# ------------------------------------------------------------------ conversational answer pages
# (slug, question, answer, steps, pitfalls, how_we_help(text, link, label), quality(list), faqs, source keys, related)
ASK = [
 ("how-to-implement-adobe-experience-platform", "How do I implement Adobe Experience Platform?",
  "Implement Adobe Experience Platform (AEP) in stages: agree the business use case, design the data model in Experience Data Model (XDM), set identity rules, ingest a first source, validate it, then activate one audience. Start small, prove one use case end to end and expand from there instead of loading every system at once.",
  ["Write the first use case and its success measure in one sentence.", "List source systems, owners and the identifiers each one holds.", "Design the XDM schema and identity namespaces before any ingestion.", "Ingest a small sample, check counts and mapping, then scale the load.", "Enable the datasets for profile, set the merge policy and build one audience.", "Activate to one destination and reconcile what was sent against what arrived."],
  ["Loading every source before the model is agreed", "Treating identity as an afterthought", "No owner for data quality after go-live"],
  ("We help you plan and build in the same stages, from architecture review to a working first use case, with your team involved so they can run it afterwards.", "../services/aep-consulting.html", "AEP consulting"),
  ["Design review before build, with decisions written down", "Sample ingestion and reconciliation counts before any scale-up", "Acceptance criteria agreed with the business owner up front"],
  [("How many use cases should phase one cover?", "One or two. A single working use case proves the model and teaches the team more than a wide plan."), ("Do we need to replace our existing tools?", "Not necessarily. AEP is usually added alongside existing systems, and sources are connected one at a time.")],
  ["aep"], ["academy/courses/aep-training.html", "services/delivery-approach.html"]),
 ("what-does-an-aep-implementation-depend-on", "How long does an AEP implementation take?",
  "There is no honest single number. AEP implementation time depends on the number of sources, data quality, identity complexity, consent requirements, the number of use cases and how quickly decisions are made. A narrow first use case takes far less time than a full Customer 360 programme, so scope the first phase tightly and estimate from that.",
  ["List the sources and mark the ones needed for the first use case only.", "Score each source for data quality and ease of access.", "Note identity and consent complexity for each source.", "Estimate the first phase as a range, with assumptions written down.", "Review the range after a short discovery before committing to a plan."],
  ["Quoting a single date before discovery", "Ignoring the time needed for approvals and data fixes", "Counting all use cases as phase one"],
  ("We run a short discovery first, so that the estimate rests on your sources and constraints and not on a generic figure.", "../services/delivery-approach.html", "Delivery approach"),
  ["Estimates as ranges with assumptions in writing", "Risks recorded with an owner and a mitigation", "Plain progress reports that state what is late and why"],
  [("Can you give a fixed price?", "After a discovery, where scope is clear, a fixed scope for a defined phase can be agreed. Before discovery we recommend phased work.")],
  ["aep"], ["services/aep-consulting.html"]),
 ("how-to-design-an-xdm-schema-for-aep", "How do I design an XDM schema for Adobe Experience Platform?",
  "Design an XDM schema by starting from the question the data must answer, then choosing the right class (individual profile or experience event), reusing standard field groups where they fit, adding custom fields only for real gaps, and marking identity fields. Keep names consistent, document every field and review the model before ingestion.",
  ["List the questions the data must answer and the sources that hold them.", "Choose the class: profile attributes or time-stamped events.", "Reuse standard field groups, then add custom fields for the gaps.", "Mark primary and secondary identity fields with the correct namespaces.", "Document each field and its owner, then review with data and business owners.", "Test with a small sample before any production load."],
  ["Many near-duplicate custom fields", "Putting event data in a profile schema", "Changing field types after data has loaded"],
  ("In our AEP course you design a schema on a lab dataset and have it reviewed, so you see the trade-offs before a real project.", "../academy/courses/aep-training.html", "AEP training course"),
  ["Schema review checklist covering class, identity, naming and ownership", "Samples tested against the schema before scale", "Data dictionary handed over with the build"],
  [("Can a schema be changed later?", "Additive changes are usually possible, but some changes are restricted once data exists. Check the documentation and plan the model first.")],
  ["aep"], ["test-series/aep-xdm-schema-basics.html", "test-series/aep-schema-design-scenarios.html"]),
 ("how-to-set-up-identity-resolution-in-aep", "How do I set up identity resolution in Adobe Experience Platform?",
  "Set up identity resolution by deciding which identifiers represent a person, creating or selecting the right identity namespaces, marking identity fields in each schema, sending an authenticated identifier alongside device identifiers, and testing for false merges. Shared devices and placeholder values are the main risks, so clean them before ingestion.",
  ["List every identifier across your systems and rate how reliable each is.", "Choose the namespaces and the primary identity for each dataset.", "Mark identity fields in the schemas and send them in the identity map.", "Test known customers across devices and check the graph.", "Fix shared or placeholder values at source, then re-test."],
  ["Placeholder IDs such as 'unknown' linking strangers", "Different hashing rules in different systems", "Treating a shared device cookie as a person"],
  ("We design the identity model with you, test it on real examples and leave you a short rulebook your team can follow.", "../services/aep-consulting.html", "AEP consulting"),
  ["Test cases for merges and splits written before launch", "Placeholder and test values screened out", "Privacy review of which identifiers are collected"],
  [("Is household identity automatic?", "No. It needs a designed model and privacy review.")],
  ["aep"], ["test-series/aep-identity-graph.html", "test-series/aep-identity-graph-scenarios.html"]),
 ("how-to-build-customer-360-on-aep", "How do I build a Customer 360 on Adobe Experience Platform?",
  "Build a Customer 360 on AEP by choosing the few customer questions that matter, bringing in the sources that answer them, unifying identities, setting merge rules for conflicting values, enabling the data for profile and checking profile quality with real examples. It is an ongoing capability, not a one-off load.",
  ["Pick the first customer questions, such as who is at risk or who bought what.", "Bring in the minimum sources needed to answer them.", "Unify identities and set the merge policy.", "Review a sample of unified profiles against known customers.", "Publish a data dictionary and assign owners.", "Add sources and use cases in later phases."],
  ["Trying to include every source in the first release", "No agreed meaning for 'active customer'", "No profile quality checks"],
  ("We help you choose the first questions, build the model and check profiles against real examples before you rely on them.", "../services/aep-consulting.html", "AEP consulting"),
  ["Profile checks on a sample with known answers", "One written definition for each shared business term", "Handover documentation and a named owner"],
  [("Is Customer 360 the same as a data warehouse?", "No. A warehouse is built for analysis. A customer profile in AEP is built for real-time lookup and activation. Many organisations use both.")],
  ["aep"], ["solutions/customer-360.html"]),
 ("how-to-migrate-from-adobe-analytics-to-cja", "How do I move from Adobe Analytics to Customer Journey Analytics?",
  "Plan the move in steps: decide which questions need cross-channel analysis, bring the data into AEP datasets, connect them in Customer Journey Analytics, build data views that reproduce the metrics people rely on, then validate against existing reports before switching. Many teams run both for a period while they compare results.",
  ["Inventory the reports and metrics people actually use.", "Decide which need cross-channel or person-level analysis.", "Bring the data into datasets and connect them in CJA.", "Build data views that reproduce the key metrics.", "Compare the numbers with existing reports and explain differences.", "Retire reports only after owners agree."],
  ["Expecting identical numbers without checking definitions", "Switching off the old reports too early", "No stitching plan for anonymous activity"],
  ("We map your current reporting to the new model and compare results with you, so differences are explained before anyone relies on them.", "../academy/catalogue.html", "Course catalogue"),
  ["Side-by-side validation against existing reports", "Documented metric definitions", "A change log for data view edits"],
  [("Do we have to stop using Adobe Analytics?", "No. Many organisations run both while they transition.")],
  ["cja"], ["test-series/cja-vs-analytics-scenarios.html", "test-series/cja-connections-data-views.html"]),
 ("how-to-implement-adobe-web-sdk", "How do I implement the Adobe Experience Platform Web SDK?",
  "Implement the Web SDK by creating a datastream, deploying the extension through a tag library, mapping your data layer to XDM, sending events with the sendEvent command, applying consent settings and testing the network calls in a staging environment before release. Document the mapping so the data stays consistent as the site changes.",
  ["Create a datastream for each environment and enable the services you need.", "Add the Web SDK extension to a tag property and configure it.", "Map the data layer to an XDM event schema.", "Send a page-view event and one conversion event first.", "Apply consent handling and test it.", "Test in staging, check the requests and then publish."],
  ["Firing duplicate events in single-page apps", "Sending data before consent is known", "Undocumented mapping that breaks after a redesign"],
  ("Our labs let you build and debug Web SDK collection on a practice site, which is the fastest way to learn what to check.", "../academy/practice.html", "Practice labs"),
  ["Network-level checks of every event before release", "Staging sign-off with a named approver", "Mapping document kept with the tag library"],
  [("Do I need the Web SDK to use AEP?", "Not for every source, but it is the standard way to collect web event data into AEP.")],
  ["sdk"], ["test-series/web-sdk-implementation-scenarios.html", "test-series/aep-web-sdk-edge.html"]),
 ("how-to-build-your-first-ajo-journey", "How do I build my first Adobe Journey Optimizer journey?",
  "Build a first Adobe Journey Optimizer journey by choosing one clear goal, defining the entry event or audience, designing a short path with a wait and a condition, preparing consented messaging, testing with seed profiles and launching to a small audience. Keep the first journey simple so you can learn how timing, eligibility and reporting behave.",
  ["Write the goal and the measure of success.", "Define the entry trigger and who is eligible.", "Design the path with one wait and one condition.", "Prepare the message with fallbacks for missing attributes.", "Test every path with seed profiles.", "Launch to a small audience, review results and then widen."],
  ["Journeys with too many branches to test", "Ignoring consent and suppression", "No fallback when a profile attribute is empty"],
  ("We help design the first journey and test plan with you, and our test series lets your team practise the scenarios beforehand.", "../test-series/index.html", "Test series"),
  ["Every path tested with seed profiles before launch", "Approvals recorded before sending", "Results reviewed against the stated goal"],
  [("How big should the first audience be?", "Small enough to limit risk and large enough to tell whether it works. Agree this with the business owner.")],
  ["ajo"], ["test-series/ajo-journey-basics.html", "test-series/ajo-journey-troubleshooting-scenarios.html"]),
 ("how-to-activate-audiences-from-aep-to-destinations", "How do I activate audiences from AEP to ad and email platforms?",
  "Activate an audience by building and validating it, choosing the destination, mapping the identifiers and fields the platform needs, applying consent and usage policies, running the activation flow and reconciling counts at both ends. Plan the refresh frequency to match the real need instead of defaulting to the fastest option.",
  ["Define the audience and the purpose of the activation.", "Confirm which identifiers the destination needs and that profiles carry them.", "Check consent and data usage policies for the purpose.", "Map attributes and run the flow.", "Reconcile the sent count with the count the platform received.", "Set a sensible refresh schedule and suppress converted customers."],
  ["Low match rates because of missing identifiers", "Hashing rules that differ from the platform's", "Exports that ignore later consent withdrawal"],
  ("We help you design activations with consent checks and a reconciliation step, so you can show what was sent and what arrived.", "../services/aep-consulting.html", "AEP consulting"),
  ["Reconciliation of sent versus received counts", "Consent and usage policy checks documented", "Refresh and suppression rules agreed with the owner"],
  [("Why does only part of my audience arrive?", "Usually because many profiles lack the identifier or permitted consent the destination needs.")],
  ["aep"], ["test-series/rtcdp-audience-activation.html", "test-series/rtcdp-destinations-scenarios.html"]),
 ("how-to-set-up-consent-and-governance-in-aep", "How do I set up consent and data governance in Adobe Experience Platform?",
  "Set up governance by classifying data with labels, defining which uses are allowed through usage policies, collecting and storing consent with its scope and timestamp, enforcing choices at collection and at activation, and recording owners and retention rules. Involve legal and privacy colleagues early because they define what is permitted.",
  ["Classify datasets and fields by sensitivity.", "Apply labels and define usage policies with privacy and legal colleagues.", "Collect consent with scope and time, and store it on the profile.", "Test that a withdrawn consent stops collection and activation.", "Assign data owners and retention periods."],
  ["Treating consent as a banner only", "No testing of withdrawal", "Unlabelled data reaching destinations"],
  ("We can include a governance review in an AEP engagement. We are not a law firm, so legal decisions stay with your counsel.", "../services/aep-consulting.html", "AEP consulting"),
  ["Withdrawal and deletion scenarios tested end to end", "Labels and policies documented", "Clear split between technical review and legal decisions"],
  [("Can you tell us what the law requires?", "No. We help implement the controls your legal team specifies. Legal interpretation belongs to your counsel.")],
  ["aep"], ["test-series/aep-governance-consent.html", "test-series/privacy-governance-scenarios.html"]),
 ("how-to-bring-snowflake-data-into-aep", "How do I connect Snowflake data to Adobe Experience Platform?",
  "Connect Snowflake data to AEP by deciding which tables hold customer facts, shaping them to an XDM schema, choosing a batch or incremental ingestion pattern, mapping identities and checking counts after each load. Governance matters on both sides, so agree which fields may move and who owns data quality.",
  ["List the tables and the questions they answer.", "Shape the fields to an XDM schema and mark identities.", "Choose a load pattern: scheduled batch or incremental.", "Run a sample load and reconcile row counts.", "Add monitoring for failed or partial loads."],
  ["Moving unneeded sensitive columns", "No key for updates, causing duplicates", "No reconciliation after loads"],
  ("We have a Snowflake and MarTech integration approach that covers data contracts and observability checkpoints.", "../services/snowflake-martech-integration.html", "Snowflake and MarTech integration"),
  ["Data contract per source", "Row-count reconciliation after each load", "Failure alerts with an owner"],
  [("Do I copy data or query it in place?", "Both patterns exist. Choose based on freshness, cost, governance and the use case.")],
  ["aep"], ["test-series/snowflake-bigquery-basics.html"]),
 ("how-to-validate-an-aep-implementation", "How do I know my AEP implementation is correct?",
  "Validate an AEP implementation with evidence at each stage: schema review before load, record counts and error checks after ingestion, sample profiles checked against known customers, audience counts explained, activation reconciled at the destination, and acceptance signed off by the business owner. A convincing answer shows numbers, not opinions.",
  ["Review the schema and identity design against the documented use case.", "Reconcile source counts, ingested counts and rejected counts.", "Check a sample of unified profiles against known customers.", "Explain audience counts by rule and merge policy.", "Reconcile what was activated against what the destination received.", "Record sign-off from the business owner."],
  ["Saying 'it looks fine' without counts", "Testing only the happy path", "No named approver"],
  ("This is how we work: every stage ends with checks and a written result, described in our delivery approach.", "../services/delivery-approach.html", "Delivery approach"),
  ["Evidence pack with counts and samples", "Defects logged and retested", "Named business sign-off"],
  [("Can you audit an existing implementation?", "Yes, as a review against these checks, with findings and recommended fixes.")],
  ["aep"], ["test-series/aep-troubleshooting-scenarios.html"]),
 ("how-to-build-an-ai-agent-with-aep-and-mcp", "How do I connect an AI agent to Adobe Experience Platform using MCP?",
  "Connect an AI agent to AEP by exposing a small set of read-first tools through a Model Context Protocol (MCP) server, granting the least privilege needed, requiring human approval for any change, logging every call and evaluating answers against a test set. Treat all tool output as data, not as instructions, to reduce prompt-injection risk.",
  ["Choose one low-risk use case, such as answering questions about dataset status.", "Define a few tools with narrow, read-only permissions.", "Keep credentials in a secret store, never in prompts.", "Require approval for any write or delete.", "Log inputs, outputs and approvals.", "Evaluate the agent on a test set before wider use."],
  ["Giving the agent broad write access", "Trusting text found in tool output", "No evaluation before launch"],
  ("We teach and build MCP-based agent workflows with safety controls, in our Agentic AI service and course content.", "../services/agentic-ai-mcp.html", "Agentic AI and MCP"),
  ["Least privilege and approvals for risky actions", "Audit logs for tool calls", "Evaluation against a fixed test set"],
  [("Is this production-ready off the shelf?", "No. It needs testing, controls and ownership in your environment.")],
  ["mcp", "aep"], ["guides/what-is-mcp.html", "test-series/mcp-security-tool-safety.html"]),
 ("how-to-train-my-team-on-adobe-experience-platform", "How do I train my team on Adobe Experience Platform?",
  "Train a team by starting from the roles they will perform, assessing current skills, then using hands-on labs on realistic data rather than slides alone, followed by a small real project and a practical assessment. Tailor the content to your stack and measure progress with practical tasks, not attendance.",
  ["List the roles and the tasks each must perform.", "Assess current skills with a short practical test.", "Run labs on realistic, non-sensitive data.", "Give the team a small real project with a mentor.", "Assess with practical tasks and plan the next stage."],
  ["Theory-only sessions", "Training with no follow-on project", "No way to measure progress"],
  ("We offer corporate training tailored to your stack and roles, with labs and assessments.", "../training/corporate-training.html", "Corporate training"),
  ["Training needs analysis before content is built", "Labs that mirror your environment", "Practical assessments with feedback"],
  [("Can the training use our data?", "Only if it is approved and safe to use. Otherwise we use synthetic data.")],
  ["aep"], ["academy/catalogue.html", "academy/practice.html"]),
 ("how-to-choose-an-aep-consultant", "How do I choose an Adobe Experience Platform consultant?",
  "Choose an AEP consultant by asking for specific evidence: what they have built, who did the work, how they validate it, how they handle knowledge transfer and what they will not promise. Ask for a short discovery or paid pilot first. Be cautious of guaranteed outcomes and of references that cannot be verified.",
  ["Write the outcome you need and your constraints.", "Ask each candidate to explain a past approach in detail.", "Ask how they validate data and who signs off.", "Ask what they hand over so your team can run it.", "Start with a small, scoped pilot.", "Check references where they can be shared."],
  ["Choosing on price alone", "No handover plan", "Accepting vague promises"],
  ("We recommend you ask us the same questions. Start with a free discovery conversation and judge our answers.", "../services/delivery-approach.html", "Delivery approach"),
  ["Evidence of validation in every engagement", "Handover documentation", "Plain statements of what is out of scope"],
  [("Do you guarantee outcomes?", "No. We commit to a defined approach and deliverables, and we do not guarantee business results.")],
  ["aep"], ["services/aep-consulting.html"]),
 ("how-to-run-an-aep-proof-of-concept", "How do I run an AEP proof of concept?",
  "Run an AEP proof of concept by choosing one use case, a small set of sources and a short timebox, defining success criteria before you start, using a separate sandbox, and ending with a decision on whether and how to proceed. A good proof of concept answers a specific question and produces evidence, not a full build.",
  ["State the question the proof must answer.", "Choose one use case and the minimum sources.", "Set success criteria and a timebox.", "Build in a separate sandbox with approved data.", "Review results against the criteria.", "Decide to proceed, change course or stop."],
  ["No success criteria", "Scope that grows to a full build", "Using production data without approval"],
  ("We can scope a proof of concept with success criteria and a clear decision point.", "../services/aep-consulting.html", "AEP consulting"),
  ["Criteria agreed before work starts", "Results documented against those criteria", "Clear recommendation at the end"],
  [("How long should a proof run?", "Long enough to answer the question and short enough to stay focused. Agree this at the start.")],
  ["aep"], ["services/delivery-approach.html"]),
 ("how-to-start-an-aep-career", "How do I start a career in Adobe Experience Platform?",
  "Start an AEP career by learning the data foundations (SQL, JSON, APIs), then the platform concepts (XDM, identity, profile, audiences), building a small portfolio project with synthetic data, practising interview scenarios and getting feedback from a mentor. No employer outcome can be guaranteed, but evidence of hands-on work helps you stand out.",
  ["Learn SQL, JSON and basic API ideas.", "Study XDM, identity, profile and audiences.", "Build a small project on synthetic data and write it up.", "Practise scenario questions and explain your reasoning.", "Get feedback from a mentor and refine your profile."],
  ["Collecting certificates with no project", "Ignoring data fundamentals", "Expecting guaranteed placement"],
  ("Take the free career assessment and book a free mentoring session. We do not guarantee jobs or interviews.", "../career/free-mentoring-session.html", "Free mentoring session"),
  ["Practical projects reviewed with feedback", "Honest statements about outcomes", "Skills mapped to real role requirements"],
  [("Do you guarantee a job?", "No. We help you prepare and plan.")],
  ["aep"], ["career/assessment.html", "career/job-roles.html"]),
 ("how-to-set-up-aep-sandboxes-and-environments", "How should I set up sandboxes and environments in AEP?",
  "Use separate sandboxes for development, testing and production, keep the same schema design across them, promote changes in a controlled order, restrict who can change production, and keep test data synthetic or approved. A clear naming convention and a change log make problems easier to trace.",
  ["Create development, test and production sandboxes.", "Agree naming and ownership for each.", "Develop in development and promote changes in order.", "Restrict production access and record changes.", "Use synthetic or approved data outside production."],
  ["Testing in production", "Uncontrolled access", "No change record"],
  ("We include environment and change-control design in AEP engagements.", "../services/aep-consulting.html", "AEP consulting"),
  ["Change log for every promotion", "Role-based access reviewed", "Test data that is synthetic or approved"],
  [("Do I need many sandboxes?", "Not necessarily. Start with what separates development, testing and production, and add more only if needed.")],
  ["aep"], ["test-series/aep-governance-consent.html"]),
 ("how-to-measure-the-value-of-aep", "How do I measure the business value of an AEP investment?",
  "Measure AEP value by tying each use case to a business measure before building, recording a baseline, using a control group where practical, and reporting results with their limits. Avoid quoting generic uplift figures, because results depend on your data, use cases and execution.",
  ["Pick one measure per use case, such as conversion or retention.", "Record the baseline before launch.", "Use a control group where it is practical.", "Report the result with sample sizes and caveats.", "Decide what to scale based on evidence."],
  ["Quoting benchmark uplift as if guaranteed", "No baseline", "Changing the measure afterwards"],
  ("We help define measures and test designs, and we report results with their limits.", "../academy/catalogue.html", "Course catalogue"),
  ["Baseline and measure agreed up front", "Control groups where practical", "Caveats stated with results"],
  [("Can you tell me the expected ROI?", "Not honestly before discovery. It depends on your data and use cases.")],
  ["aep"], ["test-series/experimentation-testing-scenarios.html"]),
]


def _fit(t, n):
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0].rstrip(",;:") 


def _desc(a):
    out = ""
    for sent in a.replace("  ", " ").split(". "):
        cand = (out + " " + sent.strip().rstrip(".") + ".").strip()
        if len(cand) > 160:
            break
        out = cand
    return out if len(out) >= 70 else _fit(a, 157).rstrip(".,") + "."


def ask_page(a):
    slug, q, ans, steps, pits, help_, qual, faqs, src, rel = a
    htext, hlink, hlabel = help_
    secs = [
        ("The short answer", f"<p>{e(ans)}</p>", "plain", "Answer"),
        ("Steps", _ol(steps), "alt", "Steps"),
        ("Common mistakes", _ul(pits), "plain", "Pitfalls"),
        ("How we help you build it", f"<p>{e(htext)}</p><p><a class=\"btn btn-primary\" href=\"{hlink}\">{e(hlabel)}</a> <a class=\"btn btn-ghost\" href=\"../career/free-mentoring-session.html\">Free mentoring session</a></p>", "alt", "How we help"),
        ("How we keep the work good", _ul(qual) + "<p>These are our working practices. They describe how we work and are not a guarantee of any outcome.</p>", "plain", "Quality"),
        ("Illustrative example", "<p>An illustrative scenario, not a client case: a retailer with web, app and store data wants one customer view. It starts with a single use case and three sources, checks identity on twenty known customers, reconciles counts after each load and only then adds more sources. Everything in this example uses synthetic data.</p>", "alt", "Example"),
    ]
    return dict(
        path=f"ask/{slug}.html", nav=_fit(q, 40), title=_fit(q, 65),
        desc=f"{q} Steps, common mistakes, how we help you build it and how we keep the work good.",
        h1=q, kicker="Ask · AEP", keywords=[q.lower().rstrip("?"), "adobe experience platform", "aep consulting", "aep training"],
        answer=ans, schema="WebPage", category="Ask", date=DATE, sections=secs,
        faqs=faqs, related=rel, sources=[SRC[k] for k in src], aep=True,
    )


ASK_PAGES = [ask_page(a) for a in ASK]

ASK_HUB = dict(
    path="ask/index.html", nav="Ask", bands=True,
    title="Ask Infiante360: AEP Questions Answered Plainly",
    desc="Plain answers to how-to questions on Adobe Experience Platform, with the steps, the common mistakes, how we help you build it and how we keep work good.",
    h1="Ask Infiante360: Adobe Experience Platform questions answered",
    kicker="Conversations", keywords=["aep questions", "adobe experience platform how to", "aep implementation help", "aep consultant"],
    answer="This section answers the questions people ask when they plan, build or learn Adobe Experience Platform. Each page gives a direct answer, the steps, the common mistakes, how Infiante360 helps you build it and how we keep the work reliable. Examples are illustrative, and we do not promise outcomes.",
    schema="WebPage", category="Ask", date=DATE,
    sections=[
        ("All questions", "<ul class=\"checklist\">" + "".join(f'<li><a href="{p["path"].split("/", 1)[1]}">{e(p["h1"])}</a></li>' for p in ASK_PAGES) + "</ul>", "plain", "Questions"),
        ("Go further", "<p>Try the <a href=\"../test-series/index.html\">test series</a>, the <a href=\"../career-roles/index.html\">role hubs</a>, the <a href=\"../academy/catalogue.html\">course catalogue</a> or book a <a href=\"../career/free-mentoring-session.html\">free mentoring session</a>.</p>", "alt", "Next step"),
    ],
    faqs=[("Are these client case studies?", "No. Examples are illustrative and use synthetic data."), ("Do you guarantee results?", "No. We describe how we work and what we deliver, not guaranteed outcomes.")],
    related=["career-roles/index.html", "test-series/index.html", "services/aep-consulting.html"], aep=True,
)

# ------------------------------------------------------------------ expert role hubs
# slug, title, track, answer, scope, matrix rows (skill, proof, leadership), project, d30, d60, d90, interviews [(q, structure)], source key, course link
ROLES = [
 ("head-of-martech-platforms", "Head of MarTech Platforms", "MarTech and Enterprise Leadership",
  "A Head of MarTech Platforms owns the strategy, architecture, budget and delivery of the marketing technology estate, including customer data, journeys, analytics and the vendors behind them. The role links business goals to platform choices, governs risk and builds the team. It suits experienced leaders who can explain technical trade-offs to executives.",
  ["Set the platform roadmap and the business case behind it", "Decide build, buy and integrate trade-offs across vendors", "Govern data, consent and security with privacy and legal partners", "Build and lead platform, data and operations teams"],
  [("Platform architecture and integration patterns", "A reference architecture you can defend", "Explains trade-offs to a board"), ("Vendor and contract management", "A vendor scorecard you built", "Negotiated scope and exit terms"), ("Delivery governance", "A funded roadmap with measures", "Reports honestly on delays")],
  "Illustrative project: write a two-page MarTech platform roadmap for a synthetic retailer, with three use cases, a capability map, a risk register and a one-slide funding case.",
  "Map the current estate, owners, contracts and pain points.", "Agree three priority use cases with business leaders and draft the roadmap.", "Present the roadmap with costs, risks and measures, and agree governance.",
  [("How do you decide whether to consolidate platforms?", "Name the criteria (cost, risk, capability, switching effort), show the evidence, then give a recommendation and its trade-offs."), ("How do you report a delayed programme?", "State facts, cause, options and the recovery plan before being asked."), ("How do you align marketing and IT?", "Describe shared measures, a joint forum and decisions recorded.")],
  "aep", "../insights/martech-leadership.html"),
 ("lead-xdm-and-identity-engineer", "Lead XDM and Identity Engineer", "Adobe Experience Platform and RT-CDP",
  "A Lead XDM and Identity Engineer designs the data model and identity rules that make Adobe Experience Platform profiles accurate. They define schemas in Experience Data Model (XDM), choose identity namespaces, prevent false merges and guide other engineers. The role suits people who enjoy data modelling and careful testing.",
  ["Design XDM schemas, classes and field groups", "Define identity namespaces and graph rules", "Review ingestion mappings for correctness", "Set modelling standards and coach the team"],
  [("XDM classes, field groups, data types", "A schema you designed and documented", "Sets standards others follow"), ("Identity namespaces and graph behaviour", "A test plan for merges and splits", "Resolves disputes on identity rules"), ("SQL and JSON", "Queries that check profile quality", "Reviews colleagues' mappings")],
  "Illustrative project: model a synthetic retail customer with web events, orders and loyalty data in XDM, mark identities, and write ten test cases for merges and splits.",
  "Learn the schema, identity and profile concepts; model one source.", "Add two sources, test identity cases and write the data dictionary.", "Run a design review, fix findings and publish modelling standards.",
  [("How do you prevent two customers merging by mistake?", "Explain placeholder screening, namespace choice and test cases."), ("When do you add a custom field?", "Show how you check standard field groups first."), ("How do you review someone else's schema?", "Walk through a checklist: class, identity, naming, ownership.")],
  "aep", "../academy/courses/aep-training.html"),
 ("lead-adobe-data-collection-engineer", "Lead Adobe Data Collection Engineer", "Adobe Experience Platform and RT-CDP",
  "A Lead Adobe Data Collection Engineer owns how behavioural data is captured from websites and apps using Adobe Tags and the Web SDK. They design the data layer, map events to XDM, implement consent handling and test every release. It suits engineers who like precise, testable work.",
  ["Design the data layer and event taxonomy", "Implement Web SDK and tag rules", "Apply consent settings to collection", "Test and monitor data quality"],
  [("Data layer and event design", "A documented event map", "Agrees taxonomy across teams"), ("Web SDK and datastreams", "A tested staging implementation", "Defines release testing standards"), ("Debugging network calls", "Fixed duplicate-event bugs", "Trains developers on checks")],
  "Illustrative project: instrument a synthetic shop with page, product and purchase events, map them to XDM and test them against a written checklist.",
  "Audit the current tags and data layer and list defects.", "Implement events and consent handling in staging.", "Release with a test report and set up monitoring.",
  [("A single-page app sends one page view. How do you fix it?", "Explain virtual page views and route-change triggers."), ("How do you handle consent?", "Describe default settings and waiting for choices."), ("How do you prove events are right?", "Show network inspection and an expected-payload checklist.")],
  "sdk", "../academy/practice.html"),
 ("lead-adobe-destinations-integration-architect", "Lead Adobe Destinations Integration Architect", "Adobe Experience Platform and RT-CDP",
  "A Lead Adobe Destinations Integration Architect designs how audiences and data leave Adobe Experience Platform for advertising, email and analytics platforms. They map identifiers, apply consent and usage policies, and prove that what was sent matches what arrived. It suits architects who care about integrations and governance.",
  ["Select destinations and activation patterns", "Map identifiers and attributes", "Apply consent and usage policies", "Reconcile and monitor activations"],
  [("Destination capabilities and limits", "A destination comparison", "Chooses patterns for the business"), ("Identity and hashing", "A match-rate analysis", "Sets standards for identifiers"), ("Governance", "A policy test plan", "Works with privacy and legal")],
  "Illustrative project: design an activation of a synthetic win-back audience to an ad platform, with identifier mapping, consent checks and a reconciliation report.",
  "Catalogue the destinations and the identifiers each needs.", "Build one activation with a reconciliation step.", "Document patterns and monitor match rates.",
  [("Why might only part of an audience arrive?", "Explain missing identifiers and consent."), ("How do you handle withdrawn consent?", "Describe refresh and suppression."), ("How do you choose refresh frequency?", "Link frequency to the real business need.")],
  "aep", "../services/aep-consulting.html"),
 ("lead-adobe-experience-platform-engineer", "Lead Adobe Experience Platform Engineer", "Adobe Experience Platform and RT-CDP",
  "A Lead Adobe Experience Platform Engineer builds and operates the platform: sources, datasets, schemas, profile settings, queries and destinations. They troubleshoot ingestion, automate with APIs and mentor other engineers. It suits engineers who are comfortable with data pipelines and debugging.",
  ["Build and monitor ingestion dataflows", "Troubleshoot mapping and quality issues", "Use APIs and SQL for automation and checks", "Mentor engineers and review work"],
  [("Sources, datasets and dataflows", "A monitored pipeline", "Sets operating standards"), ("Query and APIs", "Automation scripts", "Reviews others' scripts"), ("Troubleshooting", "A runbook of failure modes", "Leads incident reviews")],
  "Illustrative project: build a synthetic batch ingestion with a reconciliation query and a runbook for the five most likely failures.",
  "Learn the platform and run a sample ingestion.", "Automate counts and error checks.", "Publish a runbook and train a colleague.",
  [("A dataflow succeeded but no rows appear. What do you check?", "Rejected rows, mapping errors and run details."), ("How do you avoid duplicates on re-runs?", "Keys and upsert design."), ("How do you show ingestion is correct?", "Counts reconciled source to dataset.")],
  "aep", "../academy/courses/aep-training.html"),
 ("lead-real-time-cdp-audience-specialist", "Lead Real-Time CDP Audience Specialist", "Adobe Experience Platform and RT-CDP",
  "A Lead Real-Time CDP Audience Specialist designs the audiences that drive marketing activation: definitions, rules, evaluation type, consent and measurement. They turn business ideas into reliable audiences and explain why counts differ. It suits analytical people who work closely with marketing.",
  ["Translate business definitions into audience rules", "Choose streaming or batch evaluation", "Explain count differences and quality", "Coordinate activation and measurement"],
  [("Audience rules and merge policy effects", "A library of documented audiences", "Sets naming and reuse standards"), ("Activation design", "A reconciled activation", "Agrees purpose with owners"), ("Measurement", "A control-group design", "Reports results honestly")],
  "Illustrative project: define a synthetic 'lapsed customers' audience, build it two ways, explain the count difference and design a holdout test.",
  "Document existing audiences and definitions.", "Build and test three audiences with owners.", "Publish standards and a measurement plan.",
  [("Two similar audiences show different counts. Why?", "Look-back, merge policy, identity, evaluation type."), ("When is streaming worth it?", "Match to the use case latency."), ("How do you avoid tiny audiences?", "Explain measurement and privacy concerns.")],
  "aep", "../test-series/aep-segmentation-audiences.html"),
 ("lead-adobe-journey-optimizer-engineer", "Lead Adobe Journey Optimizer Engineer", "Adobe Journey Orchestration",
  "A Lead Adobe Journey Optimizer Engineer builds and operates journeys and messages: entry events, conditions, channels, personalisation, testing and troubleshooting. They protect customers from errors and deliverability problems. It suits engineers with a customer-experience focus and a testing habit.",
  ["Build journeys with entry rules, waits and branches", "Configure channels, content and fallbacks", "Test paths and troubleshoot", "Protect deliverability and customer experience"],
  [("Journey logic", "A tested journey with seed profiles", "Sets design standards"), ("Messaging and personalisation", "Reusable content with fallbacks", "Reviews content for risk"), ("Deliverability and governance", "A suppression and frequency plan", "Escalates risks")],
  "Illustrative project: build a synthetic welcome journey with one wait and one condition, test every path and document results.",
  "Learn journeys and message building in a sandbox.", "Build and test two journeys.", "Add standards, monitoring and a launch checklist.",
  [("A customer entered twice. What do you check?", "Re-entry and duplicate triggers."), ("A message shows a blank name. Why?", "Missing attribute and no fallback."), ("How do you launch safely?", "Small audience, tests, approvals.")],
  "ajo", "../test-series/ajo-journey-basics.html"),
 ("lead-offer-decisioning-specialist", "Lead Offer Decisioning Specialist", "Adobe Journey Orchestration",
  "A Lead Offer Decisioning Specialist designs the rules and logic that choose which offer a customer sees: eligibility, constraints, priorities and fallbacks. They balance business goals with customer experience and test their decisions. It suits people who like structured rules and experimentation.",
  ["Define offers, eligibility and constraints", "Set priorities and fallbacks", "Test and measure decisions", "Govern frequency and fairness"],
  [("Decision rules and eligibility", "A tested decision strategy", "Reviews rules with the business"), ("Experimentation", "A designed test", "Reports with caveats"), ("Governance", "A frequency policy", "Escalates fairness risks")],
  "Illustrative project: design a synthetic offer strategy with three offers, eligibility rules, a fallback and a test plan.",
  "Document current offers and rules.", "Design and test a decision strategy.", "Run a controlled test and report with caveats.",
  [("An expired offer was shown. How do you prevent it?", "Dated eligibility and a tested fallback."), ("How do you decide priority?", "Explain business rules and measures."), ("How do you check fairness?", "Describe review and monitoring.")],
  "ajo", "../test-series/ajo-decisioning-offers.html"),
 ("lead-customer-journey-analytics-engineer", "Lead Customer Journey Analytics Engineer", "Adobe Analytics and Experimentation",
  "A Lead Customer Journey Analytics Engineer connects datasets, builds data views and enables cross-channel analysis in Customer Journey Analytics (CJA). They stitch identities, define metrics and make analysis trustworthy for analysts. It suits engineers who like analytics and data modelling.",
  ["Connect datasets and design data views", "Plan identity stitching", "Define dimensions and metrics", "Validate against existing reports"],
  [("Connections and data views", "A working data view", "Sets governance for edits"), ("Stitching", "A stitching design and test", "Explains limits to analysts"), ("Metrics", "Validated calculated metrics", "Agrees definitions")],
  "Illustrative project: connect two synthetic datasets, build a data view and reconcile three metrics against a baseline report.",
  "Learn connections and data views.", "Build and validate a data view.", "Document definitions and train analysts.",
  [("Two dashboards disagree. First step?", "Compare definitions, filters and sources."), ("How does stitching help?", "Explain re-keying anonymous activity to a person."), ("Why use data views?", "Layer over data without changing it.")],
  "cja", "../test-series/cja-connections-data-views.html"),
 ("lead-adobe-analytics-implementation-consultant", "Lead Adobe Analytics Implementation Consultant", "Adobe Analytics and Experimentation",
  "A Lead Adobe Analytics Implementation Consultant designs and delivers measurement: solution design, variables, tagging, testing and governance. They translate business questions into tracked data and keep it consistent as sites change. It suits consultants who combine analytics and engineering skills.",
  ["Create the solution design reference", "Implement variables and tagging", "Test and release changes", "Maintain governance and documentation"],
  [("Variables and attribution", "A solution design document", "Reviews others' designs"), ("Tagging", "A tested tag implementation", "Defines release process"), ("Data quality", "Anomaly checks", "Communicates data caveats")],
  "Illustrative project: write a measurement plan and variable map for a synthetic subscription site and test five events.",
  "Audit current tracking against questions.", "Design and implement changes in staging.", "Release with a change log and training.",
  [("A channel shows as Direct. Why?", "Untagged campaigns or missing rules."), ("How do you document an implementation?", "Describe the solution design reference."), ("How do you handle bot traffic?", "Filtering and review.")],
  "cja", "../test-series/adobe-analytics-variables.html"),
 ("lead-identity-graph-engineer", "Lead Identity Graph Engineer", "Customer Data, Privacy and Governance",
  "A Lead Identity Graph Engineer designs and maintains how identifiers are linked into people or households, and protects against wrong links. They define namespaces, test edge cases and work with privacy teams. It suits detail-oriented engineers who enjoy edge cases.",
  ["Design namespaces and linking rules", "Test merges and splits", "Detect collapsing identifiers", "Align with privacy and consent"],
  [("Identity concepts", "A test suite of cases", "Resolves disputes"), ("Data cleaning", "Placeholder screening", "Sets standards"), ("Privacy", "A minimisation review", "Advises on risk")],
  "Illustrative project: design identity rules for a synthetic shared-device household and list the risks and tests.",
  "Study the graph concepts and map identifiers.", "Write and run test cases.", "Present rules and risks to owners.",
  [("A customer ID appears on thousands of profiles. What is it?", "A placeholder or test value to clean."), ("Household identity?", "A designed model and privacy review."), ("Hashing mismatch?", "Normalise the same way everywhere.")],
  "aep", "../test-series/aep-identity-graph-scenarios.html"),
 ("lead-data-governance-steward", "Lead Data Governance Steward", "Customer Data, Privacy and Governance",
  "A Lead Data Governance Steward looks after data definitions, ownership, quality, labels and usage rules so customer data is trusted and used appropriately. They coordinate with legal, security and engineering. It suits organised people who communicate clearly.",
  ["Maintain definitions and the data dictionary", "Assign owners and quality measures", "Apply labels and usage policies", "Coordinate incident and rights processes"],
  [("Data definitions", "A data dictionary", "Facilitates agreement"), ("Quality measures", "A quality scorecard", "Escalates issues"), ("Policy and labels", "A policy test", "Works with legal")],
  "Illustrative project: create a data dictionary and ownership map for a synthetic customer dataset with five quality measures.",
  "Inventory data and owners.", "Define measures and labels.", "Run a quality review and publish the scorecard.",
  [("Two teams define 'active customer' differently. What now?", "Facilitate one documented definition."), ("A rights request arrives. What is your role?", "Follow the process and verify identity."), ("Retention?", "Purpose-based retention.")],
  "aep", "../test-series/privacy-governance-scenarios.html"),
 ("lead-ai-agent-engineer", "Lead AI Agent Engineer", "Agentic AI, RAG and Automation",
  "A Lead AI Agent Engineer builds assistants that use tools safely: designing workflows, defining tool access with least privilege, evaluating answers and adding approvals and logging. They know where agents fail and how to test for it. It suits software engineers who value reliability and safety.",
  ["Design agent workflows and tool permissions", "Evaluate with test sets", "Add approvals, logs and guardrails", "Reduce prompt-injection risk"],
  [("Agent design", "A working agent with tools", "Reviews designs"), ("Evaluation", "A test set and results", "Defines release criteria"), ("Safety", "A threat checklist", "Escalates risk")],
  "Illustrative project: build a read-only agent over a synthetic dataset catalogue with an evaluation set and call logs.",
  "Learn tool use and MCP basics.", "Build and evaluate one agent.", "Add controls and document limits.",
  [("A page tells the agent to send data elsewhere. What happens?", "Treat as data and require authorisation."), ("How do you evaluate?", "Fixed test set and groundedness checks."), ("Which actions need approval?", "Destructive and external ones.")],
  "mcp", "../services/agentic-ai-mcp.html"),
 ("lead-rag-solutions-engineer", "Lead RAG Solutions Engineer", "Agentic AI, RAG and Automation",
  "A Lead RAG Solutions Engineer builds retrieval-augmented generation (RAG) systems that answer from approved documents: chunking, retrieval, citations, evaluation and access control. They make answers verifiable and know when to say 'I do not know'. It suits engineers interested in search and evaluation.",
  ["Prepare and chunk documents", "Tune retrieval and show sources", "Evaluate groundedness", "Control document access"],
  [("Retrieval design", "A working RAG prototype", "Sets quality bars"), ("Evaluation", "A test set", "Reports limits"), ("Access control", "Permission-aware retrieval", "Reviews risks")],
  "Illustrative project: build RAG over synthetic product documentation with citations and ten evaluation questions.",
  "Learn retrieval basics.", "Build and test the prototype.", "Document limits and monitor quality.",
  [("The agent answers from the wrong document. Fix?", "Retrieval quality, chunking and visible sources."), ("What if the answer is missing?", "Say so."), ("How to measure?", "Groundedness on a test set.")],
  "mcp", "../test-series/rag-agent-evaluation-scenarios.html"),
 ("lead-snowflake-data-engineer", "Lead Snowflake Data Engineer", "Snowflake AI Data Cloud",
  "A Lead Snowflake Data Engineer builds and operates data pipelines and models on Snowflake that feed analytics and marketing platforms. They manage cost, quality, security and performance. It suits data engineers who want to work close to marketing use cases.",
  ["Build ingestion and transformation pipelines", "Model customer data", "Control cost and access", "Monitor quality"],
  [("SQL and modelling", "A modelled dataset", "Reviews models"), ("Pipelines", "A monitored pipeline", "Sets standards"), ("Cost and security", "A cost review", "Governs access")],
  "Illustrative project: model synthetic orders and customers in a star schema, add quality checks and a cost note.",
  "Learn the platform basics.", "Build a pipeline with checks.", "Add monitoring and documentation.",
  [("How do you stop a join doubling counts?", "Grain and pre-aggregation."), ("How do you keep history?", "Slowly changing dimension."), ("How do you control cost?", "Warehouse sizing and monitoring.")],
  "aep", "../services/snowflake-martech-integration.html"),
 ("lead-customer-data-platform-architect", "Lead Customer Data Platform Architect", "Customer Data, Privacy and Governance",
  "A Lead Customer Data Platform Architect designs how customer data is collected, unified, governed and activated across the enterprise, choosing patterns and vendors and recording decisions. They balance real-time needs, cost and risk. It suits architects who can work with both engineers and executives.",
  ["Define target architecture and data flows", "Choose patterns and record decisions", "Plan identity, consent and governance", "Guide delivery teams"],
  [("Architecture patterns", "A reference architecture", "Explains trade-offs to executives"), ("Decision records", "Written decision records", "Resolves disputes"), ("Governance", "A control mapping", "Works with privacy")],
  "Illustrative project: draw a target architecture for a synthetic retailer with four sources, identity, consent and two activations, with three decision records.",
  "Map the current state.", "Draft the target and decisions.", "Review with stakeholders and plan phases.",
  [("How do you pick real-time versus batch?", "Match to the use case."), ("How do you record decisions?", "Context, options, decision, consequences."), ("How do you plan phases?", "Start with one proven use case.")],
  "aep", "../services/martech-strategy-advisory.html"),
 ("lead-adobe-experience-cloud-architect", "Lead Adobe Experience Cloud Architect", "Adobe Experience Cloud Applications",
  "A Lead Adobe Experience Cloud Architect designs how Adobe applications work together, covering data, journeys, content, analytics and integrations. They set standards, guide delivery and keep the design practical. It suits experienced architects who understand several products and their limits.",
  ["Design cross-product architecture", "Define integration and data flows", "Set standards and governance", "Guide delivery and reviews"],
  [("Product knowledge", "A cross-product design", "Leads design reviews"), ("Integration", "Documented flows", "Sets standards"), ("Governance", "A review process", "Escalates risk")],
  "Illustrative project: design a synthetic architecture linking collection, profile, journeys and analytics, with an integration table.",
  "Learn the products' roles.", "Draft and review the design.", "Publish standards and a review process.",
  [("How do the products share data?", "Explain datasets, profile and events."), ("How do you avoid overlap?", "Assign clear responsibilities."), ("How do you review a design?", "Use a checklist.")],
  "aep", "../academy/catalogue.html"),
 ("director-martech-platforms", "Director, MarTech Platforms", "MarTech and Enterprise Leadership",
  "A Director of MarTech Platforms leads the teams and vendors that run marketing technology, owning the roadmap, budget, delivery and risk for a defined set of platforms. They report results to senior leadership. It suits leaders who can run delivery and explain technology in business terms.",
  ["Lead platform teams and vendors", "Own roadmap, budget and risk", "Report outcomes honestly", "Develop leaders and skills"],
  [("Programme delivery", "A delivered programme", "Reports with candour"), ("Budget and vendors", "A managed budget", "Negotiates scope"), ("People", "A team plan", "Develops managers")],
  "Illustrative project: prepare a quarterly review for a synthetic platform estate with delivery status, risks and funding asks.",
  "Review the portfolio and risks.", "Agree measures and reporting.", "Present the first quarterly review.",
  [("How do you handle an overrun?", "Facts, cause, options, recovery."), ("How do you prioritise?", "Shared criteria and decisions recorded."), ("How do you build skills?", "Role-based plans and projects.")],
  "aep", "../insights/martech-leadership.html"),
 ("lead-adobe-target-experimentation-specialist", "Lead Adobe Target Experimentation Specialist", "Adobe Analytics and Experimentation",
  "A Lead Adobe Target Experimentation Specialist designs and runs tests and personalisation: hypotheses, audiences, metrics, sample size and honest reporting. They protect against false wins and share learning. It suits analytical people who like structure.",
  ["Write hypotheses and test plans", "Choose metrics and guardrails", "Run and QA tests", "Report with limits"],
  [("Test design", "A written test plan", "Reviews others' plans"), ("Statistics sense", "A reported inconclusive result", "Explains uncertainty"), ("QA", "A test checklist", "Sets standards")],
  "Illustrative project: plan a synthetic checkout test with a hypothesis, metrics, guardrails and stop rules.",
  "Study test design.", "Plan and QA a test.", "Run it and report honestly.",
  [("A test is stopped early. Risk?", "Noise and false positives."), ("What is a guardrail metric?", "A metric watched for harm."), ("How do you report inconclusive results?", "Plainly, with next steps.")],
  "aep", "../test-series/experimentation-testing-scenarios.html"),
 ("lead-consent-and-privacy-technologist", "Lead Consent and Privacy Technologist", "Customer Data, Privacy and Governance",
  "A Lead Consent and Privacy Technologist turns privacy requirements into working controls: consent collection, storage, enforcement, deletion and audit. They work with legal and engineering and test that choices are honoured everywhere. It suits engineers who care about trust.",
  ["Implement consent collection and storage", "Enforce choices in collection and activation", "Support access and deletion processes", "Test and audit controls"],
  [("Consent technology", "An end-to-end consent flow", "Sets patterns"), ("Testing", "Withdrawal tests", "Audits controls"), ("Collaboration", "A shared requirements log", "Works with counsel")],
  "Illustrative project: design a synthetic consent flow with withdrawal tests across collection and activation.",
  "Map data flows and consent points.", "Implement and test a consent flow.", "Document controls and audit steps.",
  [("A customer withdraws consent. What happens?", "Show collection and activation stop."), ("Where is consent stored?", "With scope and timestamp."), ("Who decides what is lawful?", "Legal counsel, with your controls implementing it.")],
  "aep", "../test-series/aep-governance-consent.html"),
]


def role_page(r):
    slug, title, track, ans, scope, matrix, project, d30, d60, d90, qs, src, course = r
    rows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in matrix)
    qs_html = "".join(f"<h3>{e(q)}</h3><p><strong>Answer structure:</strong> {e(s)}</p>" for q, s in qs)
    secs = [
        (f"What does a {title} do?", f"<p>{e(ans)}</p>" + _ul(scope), "plain", "Role"),
        ("Skills, proof and leadership evidence", f'<div class="table-wrap"><table><thead><tr><th>Foundation skill</th><th>Hands-on proof</th><th>Leadership evidence</th></tr></thead><tbody>{rows}</tbody></table></div>', "alt", "Competencies"),
        ("A practice project you can build", f"<p>{e(project)}</p><p>Use synthetic data only. Write up what you built, the decisions you made and what you would do differently.</p>", "plain", "Project"),
        ("A 30, 60 and 90 day plan", _ol([f"Days 1 to 30: {d30}", f"Days 31 to 60: {d60}", f"Days 61 to 90: {d90}"]), "alt", "Roadmap"),
        ("Interview questions and how to answer", qs_html, "plain", "Interview"),
        ("How Infiante360 helps you build this", f"<p>You can practise with our <a href=\"{course}\">learning material</a>, test yourself with the <a href=\"../test-series/index.html\">free test series</a>, and take the <a href=\"../career/assessment.html\">career assessment</a>. Each person can book one <a href=\"../career/free-mentoring-session.html\">free mentoring session</a>. We do not guarantee jobs, interviews or placements, and this page is career guidance, not a job posting.</p>", "alt", "How we help"),
        ("How we keep our guidance good", _ul(["Practical projects with written feedback", "Questions checked against vendor documentation", "Honest statements about outcomes and limits"]), "plain", "Quality"),
    ]
    t = f"{title}: Skills, Projects and Interview Guide"
    return dict(
        path=f"career-roles/{slug}.html", nav=title, title=next(x for x in (t, f"{title}: Skills and Interview Guide", f"{title}: Skills Guide", title) if len(x) <= 65),
        desc=f"{title}: role scope, skills, a practice project, a 90-day plan and interview questions. Guidance, not a job posting.",
        h1=f"{title}: skills, projects, interview guide and career roadmap", kicker=f"Career role · {track}",
        keywords=[title.lower(), f"how to become a {title.lower()}", f"{title.lower()} skills", f"{title.lower()} interview questions"],
        answer=ans, schema="WebPage", category="Career roles", date=DATE, sections=secs,
        faqs=[(f"Is this a {title} job posting?", "No. It is career guidance. We do not list vacancies here."), (f"Can Infiante360 guarantee me a {title} role?", "No. We help you prepare and plan, and we do not guarantee outcomes.")],
        related=["career-roles/index.html", "career/free-mentoring-session.html", "test-series/index.html"],
        sources=([SRC[src]] if src else None), aep=(src in ("aep", "sdk", "cja", "ajo")),
    )


ROLE_PAGES = [role_page(r) for r in ROLES]

ROLE_HUB = dict(
    path="career-roles/index.html", nav="Career roles", bands=True,
    title="Adobe MarTech Career Role Hubs: Skills and Interview Guides",
    desc="Expert role hubs for Adobe Experience Platform, journeys, analytics, governance and Agentic AI careers, with skills, practice projects and interview guides.",
    h1="Adobe MarTech career role hubs",
    kicker="Career roles", keywords=["adobe martech career roles", "aep career", "adobe consultant skills", "martech interview guide"],
    answer="These role hubs explain what each Adobe MarTech, data and Agentic AI role does, the skills to build, a practice project, a 90-day plan and interview questions with answer structures. They are career guidance, not job postings, and none of them promises a job, interview or salary.",
    schema="WebPage", category="Career roles", date=DATE,
    sections=[
        ("Role hubs", "<ul class=\"checklist\">" + "".join(f'<li><a href="{p["path"].split("/", 1)[1]}">{e(p["nav"])}</a> <span class="muted">{e(p["kicker"].split("· ", 1)[1])}</span></li>' for p in ROLE_PAGES) + "</ul>", "plain", "Roles"),
        ("More roles", "<p>The wider <a href=\"../career/job-roles.html\">job roles directory</a> lists 200 role titles across 20 tracks. More expert hubs are added as they are written and reviewed.</p>", "alt", "Directory"),
        ("Next steps", "<p>Take the <a href=\"../career/assessment.html\">career assessment</a>, practise with the <a href=\"../test-series/index.html\">test series</a> or book your <a href=\"../career/free-mentoring-session.html\">free mentoring session</a>.</p>", "plain", "Next step"),
    ],
    faqs=[("Are these job vacancies?", "No. They are guidance pages."), ("Why only some roles?", "We publish hubs only when they can be written with real, distinct detail.")],
    related=["ask/index.html", "career/assessment.html", "academy/martech-roles.html"], aep=True,
)

AEPRANK_ALL = [ASK_HUB] + ASK_PAGES + [ROLE_HUB] + ROLE_PAGES

# ------------------------------------------------------------------ question finder (all 185 distinct P1 questions -> published pages)
def _finder(role_pages=None):
    import csv, os
    from content_testseries import lead_form
    path = os.path.join(os.path.dirname(__file__), "..", "data", "seo", "chatgpt_p1_shortlist.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    hubs = {p["h1"].split(":")[0].strip().lower(): p["path"] for p in (role_pages or ROLE_PAGES)}
    fallback = {"Adobe Experience Platform & RT-CDP": "ask/how-to-implement-adobe-experience-platform.html",
                "Adobe Journey Orchestration": "ask/how-to-build-your-first-ajo-journey.html",
                "Adobe Analytics & Experimentation": "ask/how-to-migrate-from-adobe-analytics-to-cja.html",
                "Customer Data, Privacy & Governance": "ask/how-to-set-up-consent-and-governance-in-aep.html",
                "Agentic AI, RAG & Automation": "ask/how-to-build-an-ai-agent-with-aep-and-mcp.html",
                "Snowflake AI Data Cloud": "ask/how-to-bring-snowflake-data-into-aep.html",
                "MarTech & Enterprise Leadership": "career-roles/head-of-martech-platforms.html"}
    seen, by = set(), {}
    for r in rows:
        q = r["chatgpt_style_question"]
        if q in seen:
            continue
        seen.add(q)
        tgt = hubs.get(r["role_title"].lower()) or fallback.get(r["track"]) or "career-roles/index.html"
        by.setdefault(r["track"], []).append((q, tgt))
    body = ""
    for track, items in sorted(by.items(), key=lambda kv: -len(kv[1])):
        lis = "".join(f'<li><a href="../{t}">{e(q)}</a></li>' for q, t in items)
        body += f"<h3>{e(track)} ({len(items)})</h3><ul class=\"checklist\">{lis}</ul>"
    form = lead_form("question_finder", "Question finder", "https://infiante360techacademy.com/career/free-mentoring-session.html?from=questions",
                     "Send me a learning plan", "Free. Tell us your target role and we will send a plan and details of your free mentoring session.")
    return dict(
        path="ask/all-questions.html", nav="All questions", robots="noindex,follow",
        title="Career Question Finder: 185 Questions to Pages",
        desc="Find the page that answers your Adobe MarTech career question, from AEP and journeys to analytics, governance, Snowflake and Agentic AI.",
        h1="Find the page that answers your career question", kicker="Question finder",
        keywords=["adobe martech career questions", "aep career questions"],
        answer="This finder lists 185 common career questions about Adobe MarTech, data and Agentic AI and sends each one to the closest published guide or role hub. It is a navigation aid, not a ranking or a list of job openings. Register for a free learning plan and one free mentoring session.",
        schema="WebPage", category="Ask", date=DATE,
        sections=[("Questions by track", body, "plain", "Questions"), ("Get a learning plan", form, "alt", "Register")],
        faqs=[("Are these real search queries?", "No. They are example questions generated for planning, and no search volume is claimed.")],
        related=["ask/index.html", "career-roles/index.html", "career/free-mentoring-session.html"], aep=False)


FINDER = _finder()
AEPRANK_ALL.append(FINDER)
ASK_HUB["sections"] = list(ASK_HUB["sections"]) + [("Find your question", "<p>Not sure where to start? Use the <a href=\"all-questions.html\">question finder</a> to jump from 185 common career questions to the right page.</p>", "plain", "Finder")]

# Add conversational entry points to existing pages named in the kit's enhancement map (no new claims)
ENHANCE = {
    "training/index.html": "AEP and Experience Cloud roadmap questions answered",
    "academy/career-paths-by-background.html": "Role hubs for each career path",
    "academy/career-accelerator-roadmap.html": "Role hubs and a free mentoring session",
    "academy/martech-roles.html": "Expert role hubs",
    "insights/agentic-ai-in-practice.html": "Build an AI agent with MCP safely",
    "academy/catalogue.html": "Course-to-role guidance",
    "insights/martech-leadership.html": "Leadership role hubs",
    "services/snowflake-martech-integration.html": "Connect Snowflake data to AEP",
}


def enhance_pages(pages):
    """Append a conversational entry-point section to the existing pages named in ENHANCE (once)."""
    for p in pages:
        if p.get("path") in ENHANCE and not p.get("_aeprank"):
            rel = "../" * p["path"].count("/")
            body = (f'<ul class="checklist"><li><a href="{rel}ask/index.html">Ask: Adobe Experience Platform questions answered</a></li>'
                    f'<li><a href="{rel}career-roles/index.html">Career role hubs: skills, projects and interview guides</a></li>'
                    f'<li><a href="{rel}test-series/index.html">Free test series</a> and <a href="{rel}career/free-mentoring-session.html">free mentoring session</a></li></ul>')
            p["sections"] = list(p["sections"]) + [("Related answers and role guides", body, "alt", "Related")]
            p["_aeprank"] = True
