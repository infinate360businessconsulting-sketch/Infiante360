"""Test series (30 sets x 10 MCQs), career assessment, free mentoring session and job-roles directory (30 Nov 2026).
Questions are crawlable HTML. Explanations, a study plan and a free mentoring session unlock after the free registration form.
Every form posts to FormSubmit (email) and the browser beacon in site.js relays it to /api/lead (CRM webhook)."""
import html as _h, json, os, random
from ts_q_aep import SETS as S1
from ts_q_ajo import SETS as S2
from ts_q_data import SETS as S3
from ts_q_more1 import SETS as S4
from ts_q_more2 import SETS as S5
from ts_q_more3 import SETS as S6
from ts_q_more4 import SETS as S7
from ts_q_more5 import SETS as S8
from ts_q_more6 import SETS as S9
from ts_q_more7 import SETS as S10
from ts_q_more8 import SETS as S11
from ts_q_more9 import SETS as S12
from ts_q_more10 import SETS as S13

e = _h.escape
EMAIL = "infinate360businessconsulting@gmail.com"
BASE = "https://infiante360techacademy.com/"
SETS = S1 + S2 + S3 + S4 + S5 + S6 + S7 + S8 + S9 + S10 + S11 + S12 + S13
N = len(SETS)
NQ = N * 10
ROLES = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "career", "roles.json"), encoding="utf-8"))
EL = "https://experienceleague.adobe.com/en/docs"

CAT = {"AEP": "Adobe Experience Platform", "AJO": "Adobe Journey Optimizer", "RTCDP": "Real-Time CDP", "CJA": "Customer Journey Analytics",
       "AA": "Adobe Analytics", "Tags": "Adobe Tags and Web SDK", "Data": "Data engineering", "AI": "Agentic AI and MCP",
       "Consulting": "Consulting skills", "Architecture": "Architecture", "Interview": "Interview preparation"}
BLURB = {"AEP": "platform data, identity and activation", "AJO": "journeys, messages and decisioning", "RTCDP": "audiences and activation",
         "CJA": "cross-channel analysis", "AA": "variables and attribution", "Tags": "data collection and tagging",
         "Data": "data engineering for customer data", "AI": "AI agents and tool use", "Consulting": "client delivery",
         "Architecture": "solution design", "Interview": "interview readiness"}
SOURCES = {"AEP": [("Adobe Experience Platform documentation", f"{EL}/experience-platform")],
           "AJO": [("Adobe Journey Optimizer documentation", f"{EL}/journey-optimizer")],
           "RTCDP": [("Real-Time CDP documentation", f"{EL}/experience-platform/rtcdp")],
           "CJA": [("Customer Journey Analytics documentation", f"{EL}/analytics-platform/using/cja-landing")],
           "AA": [("Adobe Analytics documentation", f"{EL}/analytics")],
           "Tags": [("Adobe Experience Platform Web SDK", f"{EL}/experience-platform/web-sdk/home")],
           "AI": [("Model Context Protocol", "https://modelcontextprotocol.io/")]}


def _field(i, label, typ="text", auto="", req=True, ph=""):
    r = ' required aria-required="true"' if req else ""
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ""
    pat = ' pattern="[+0-9 ()-]{7,20}" data-msg-pattern="Use digits, spaces and + only."' if typ == "tel" else ""
    p = f' placeholder="{ph}"' if ph else ""
    return (f'<div class="field"><label for="f-{i}">{label}{star}</label><input id="f-{i}" name="{i}" type="{typ}" autocomplete="{auto}"{r}{p} '
            f'aria-describedby="f-{i}-error" data-msg-required="Please fill this in."{pat}><span class="error" id="f-{i}-error" aria-live="polite"></span></div>')


def lead_form(form_type, interest, next_url, button, note, extra="", mentoring=False):
    req_li = mentoring
    return f'''<div class="form-card"><form class="form js-validate" action="https://formsubmit.co/{EMAIL}" method="POST" aria-describedby="f-note">
<input type="hidden" name="_subject" value="New lead: {e(interest)}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="{next_url}"><input type="hidden" name="form_type" value="{form_type}"><input type="hidden" name="interest" value="{e(interest)}"><input type="hidden" name="source_page" value="">
<input type="hidden" name="score" value=""><input type="hidden" name="test_set" value="{e(interest)}"><input type="hidden" name="assessment_result" value="">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
{_field("name", "Full name", auto="name")}{_field("email", "Email", "email", "email")}{_field("phone", "Phone", "tel", "tel")}{_field("whatsapp", "WhatsApp number", "tel", "tel")}
{_field("company", "Company", auto="organization")}{_field("current_role", "Current role", auto="organization-title")}
{_field("linkedin", "LinkedIn profile URL", "url", "url", req=req_li, ph="https://www.linkedin.com/in/your-name")}{extra}
<div class="field full"><div class="consent"><input id="f-consent" name="consent" type="checkbox" value="yes" required aria-required="true" aria-describedby="f-consent-error" data-msg-required="Please confirm to continue.">
<label for="f-consent" style="font-weight:500">I agree that Infiante360 Tech Academy may contact me by email, phone and WhatsApp about this request and its programmes, as described in the <a href="../privacy-policy.html">privacy policy</a>. I can unsubscribe at any time.</label></div><span class="error" id="f-consent-error" aria-live="polite"></span></div>
<div class="field full"><button class="btn btn-primary" type="submit">{button}</button><p class="hint" id="f-note">{note}</p><p class="form-status" role="status" aria-live="polite"></p></div>
</form></div>'''


def _opts(opts, seed):
    o = list(opts)
    random.Random(seed).shuffle(o)
    return o


def question_html(si, qi, q, c, w, why):
    opts = _opts([c] + w, si * 100 + qi)
    ci = opts.index(c)
    btns = "".join(f'<button type="button" class="btn btn-ghost ts-opt" data-k="{k}" style="text-align:left;white-space:normal">{e(o)}</button>' for k, o in enumerate(opts))
    return (f'<article class="ts-q" data-c="{ci}"><h3 style="font-size:1.05rem">Q{qi + 1}. {e(q)}</h3><div class="choice" role="group" aria-label="Answer options for question {qi + 1}" style="display:grid;gap:8px">{btns}</div>'
            f'<div class="ts-fb" role="status" aria-live="polite"></div><p class="ts-why" hidden><strong>Why:</strong> {e(why)}</p></article>')


TS_JS = """<script>(function(){var qs=document.querySelectorAll('.ts-q'),done=0,score=0,box=document.getElementById('ts-score'),total=qs.length;
function unlock(){document.querySelectorAll('.ts-why').forEach(function(x){x.hidden=false});var u=document.getElementById('ts-unlocked');if(u)u.hidden=false}
if(/[?&]unlocked=1/.test(location.search))unlock();
qs.forEach(function(q){var c=+q.dataset.c,bs=q.querySelectorAll('.ts-opt');bs.forEach(function(b){b.addEventListener('click',function(){if(q.dataset.done)return;q.dataset.done=1;done++;var ok=(+b.dataset.k===c);if(ok)score++;
bs.forEach(function(x){x.disabled=true;if(+x.dataset.k===c)x.style.outline='3px solid #10B981'});q.querySelector('.ts-fb').innerHTML='<p><strong>'+(ok?'Correct.':'Not quite.')+'</strong></p>';
if(done===total){box.hidden=false;box.innerHTML='<h2>Your score: '+score+' / '+total+'</h2><p>Register below (free) to unlock the explanations, a study plan and a free career mentoring session.</p>';var f=document.querySelector('input[name=score]');if(f)f.value=score+'/'+total;
window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'test_complete',test_score:score,test_total:total});if(/[?&]unlocked=1/.test(location.search))unlock()}})})})})();</script>"""


def set_page(i, slug, name, cat, qs):
    qhtml = "".join(question_html(i, k, *q) for k, q in enumerate(qs))
    topics = "".join(f"<li>{e(q[0].split('?')[0][:110])}?</li>" for q in qs[:5])
    nxt = f"{BASE}test-series/{slug}.html?unlocked=1#results"
    unlocked = ('<div id="ts-unlocked" hidden><h2>Unlocked: your next steps</h2><p>Thank you. Explanations are now shown under each question. '
                'Book your <a href="../career/free-mentoring-session.html">free career mentoring session</a>, take the <a href="../career/assessment.html">career assessment</a>, '
                'or try another set from the <a href="index.html">test series</a>.</p></div>')
    return dict(
        path=f"test-series/{slug}.html", nav=name, title=f"{name}: 10 Practice MCQs and Scenarios"[:65],
        desc=f"Free test: 10 MCQs and scenarios on {name.lower()}. See your score, then unlock explanations and a free career mentoring session."[:160],
        h1=f"{name}: 10 practice MCQs with scenarios", kicker=f"Test series · {CAT[cat]} · Set {i + 1} of {len(SETS)}",
        keywords=[f"{name.lower()} mcq", f"{name.lower()} test", f"{CAT[cat].lower()} interview questions", f"{CAT[cat].lower()} practice test", "martech test series"],
        answer=f"This free practice set has 10 multiple-choice questions on {name.lower()}, including scenario questions that mirror real project and interview situations. Choose an answer to see if it is correct, finish to get your score, then register free to unlock written explanations, a study plan and a free career mentoring session.",
        schema="WebPage", category="Test series", date="2026-11-30",
        sections=[
            ("Take the test", f'<div id="ts-set">{qhtml}</div><div id="ts-score" class="card" hidden></div>{TS_JS}', "plain", "Test"),
            ("Unlock explanations and your free session", '<div id="results"></div>' + unlocked + lead_form("test_series", f"Test series: {name}", nxt, "Unlock explanations and my free session",
             "Free. We use your details to send explanations, a study plan and details of your free mentoring session. Your answers stay in your browser until you submit."), "alt", "Register"),
            ("What this set covers", f'<ul class="checklist">{topics}</ul><p>The questions test concepts and judgement, not memorised screens. They are practice material, not a certification.</p>', "plain", "Topics"),
            ("Keep practising", '<p>See the <a href="index.html">full test series</a>, the <a href="../academy/catalogue.html">course catalogue</a>, <a href="../academy/practice.html">practice labs</a> and <a href="../academy/pricing.html">fees</a>.</p>', "alt", "Next step"),
        ],
        faqs=[("Is this test free?", "Yes. You can answer all ten questions and see your score without registering. Registration unlocks the explanations and your free mentoring session."),
              ("Does a good score certify me?", "No. This is practice material for learning and interview preparation, not a certification."),
              ("Are the scenarios real client cases?", "No. They are teaching examples written for practice.")],
        related=["test-series/index.html", "career/assessment.html", "career/free-mentoring-session.html"],
        sources=SOURCES.get(cat),
    )


SET_PAGES = [set_page(i, *s) for i, s in enumerate(SETS)]


def _grouped_links():
    out = []
    order = []
    for s in SETS:
        if s[2] not in order:
            order.append(s[2])
    for cat in order:
        items = "".join(f'<li><a href="{s[0]}.html">{e(s[1])}</a> <span class="muted">10 questions</span></li>' for s in SETS if s[2] == cat)
        out.append(f'<h3>{e(CAT[cat])}</h3><ul class="checklist">{items}</ul>')
    return "".join(out)


HUB = dict(
    path="test-series/index.html", nav="Test series", bands=True,
    title="Adobe MarTech Test Series: Free MCQs and Scenarios",
    desc=f"Free Adobe MarTech test series: {N} sets of 10 MCQs and scenario questions on AEP, AJO, CJA, Analytics, data engineering, Agentic AI and interviews.",
    h1=f"Adobe MarTech test series: {N} free practice sets",
    kicker="Test your knowledge", keywords=["aep test series", "adobe experience platform mcq", "martech interview questions", "ajo practice test", "cja mcq", "agentic ai mcq"],
    answer=f"This free test series has {N} practice sets of 10 multiple-choice questions each, {NQ} in total, covering Adobe Experience Platform, Journey Optimizer, Customer Journey Analytics, Adobe Analytics, data engineering, Agentic AI and interview scenarios. Many questions are scenario based. Take a set, see your score, then register free for explanations and a free career mentoring session.",
    schema="WebPage", category="Test series", date="2026-11-30",
    sections=[
        (f"All {N} test sets", _grouped_links(), "plain", "Sets"),
        ("How the series works", '<ol><li>Pick a set and answer 10 questions. You see right or wrong straight away.</li><li>Finish to see your score.</li><li>Register free to unlock explanations and a study plan.</li><li>Book your free career mentoring session and share your LinkedIn profile and resume link beforehand.</li></ol><p>The questions are original practice material written for learning. They are not a certification and do not reproduce any exam.</p>', "alt", "Process"),
        ("More question sets are on the way", '<p>This page lists the sets that are live today. New sets are added as they are written and reviewed. Join the <a href="../academy/community.html">community</a> to hear when they are published.</p>', "plain", "Roadmap"),
        ("Career tools", '<div class="grid-3"><a class="card link-card" href="../career/assessment.html"><h3>Career assessment</h3><p>Find the Adobe MarTech track that fits you.</p></a><a class="card link-card" href="../career/free-mentoring-session.html"><h3>Free mentoring session</h3><p>One free session per person.</p></a><a class="card link-card" href="../career/job-roles.html"><h3>Job roles directory</h3><p>200 role titles across 20 tracks.</p></a></div>', "alt", "Next step"),
    ],
    faqs=[("Is the test series free?", "Yes. Every set is free to take. Registration unlocks explanations and a free mentoring session."),
          ("How many questions are there?", f"{NQ} questions across {N} sets of 10 today, with more planned."),
          ("Is this the same as the 3,500-question bank in paid programmes?", "No. This is a separate free practice series.")],
    related=["academy/catalogue.html", "academy/pricing.html", "lp/batches.html"],
)

# ---------------- Career assessment ----------------
TRACKS = [("platform", "Adobe Experience Platform and data", "AEP & Experience Cloud Mastery", "../academy/courses/aep-training.html"),
          ("journey", "Journey orchestration and marketing technology", "RT-CDP & Journey Engineering", "../academy/catalogue.html"),
          ("analytics", "Analytics, measurement and experimentation", "CJA & Adobe Analytics Practicum", "../academy/catalogue.html"),
          ("architect", "Architecture, consulting and leadership", "Executive Architecture Leadership", "../academy/catalogue.html"),
          ("ai", "Agentic AI, MCP and automation", "Agentic AI and AEP Lab Series", "../academy/catalogue.html")]
AQ = [
    ("Which task would you enjoy most this week?", ["Designing a data model and identity rules", "Building a multi-step customer journey", "Finding why conversions dropped", "Presenting an architecture to executives", "Building an AI workflow that calls tools"]),
    ("Which tool do you most want to master?", ["Adobe Experience Platform", "Adobe Journey Optimizer", "Customer Journey Analytics or Adobe Analytics", "Reference architectures and design reviews", "AI agents and MCP"]),
    ("When a project fails, you most often look at...", ["The data and integrations", "The message and timing", "The numbers and definitions", "The design and governance", "The automation and guardrails"]),
    ("Your strongest background is...", ["Data or software engineering", "Marketing or campaign operations", "Analytics or BI", "Consulting or solution design", "Automation or AI experimentation"]),
    ("Which deliverable do you want in your portfolio?", ["A schema and ingestion design", "A journey with tested branches", "A measurement plan and dashboard", "An architecture document", "An agent workflow with logging"]),
    ("Which problem excites you?", ["Unifying many customer IDs", "Sending the right message at the right time", "Proving what drives results", "Aligning teams on a roadmap", "Letting AI do routine work safely"]),
    ("In a team you prefer to...", ["Build and debug pipelines", "Plan and run campaigns", "Analyse and advise", "Lead and decide trade-offs", "Prototype and automate"]),
    ("Your next career step is...", ["Platform engineer or architect", "Journey or campaign specialist", "Analytics consultant", "Solution architect or lead", "AI automation specialist"]),
]


def assessment_html():
    qs = ""
    for i, (q, opts) in enumerate(AQ):
        radios = "".join(f'<label style="display:block;margin:6px 0"><input type="radio" name="aq{i}" value="{k}" required> {e(o)}</label>' for k, o in enumerate(opts))
        qs += f'<fieldset style="margin:0 0 14px"><legend><strong>{i + 1}. {e(q)}</strong></legend>{radios}</fieldset>'
    names = json.dumps([t[1] for t in TRACKS]); progs = json.dumps([t[2] for t in TRACKS]); links = json.dumps([t[3] for t in TRACKS])
    js = ("<script>(function(){var N=%s,P=%s,L=%s,f=document.getElementById('as-form'),r=document.getElementById('as-result');"
          "f.addEventListener('submit',function(ev){ev.preventDefault();var c=[0,0,0,0,0],n=0;for(var i=0;i<%d;i++){var s=f.querySelector('input[name=aq'+i+']:checked');if(s){c[+s.value]++;n++}}"
          "if(n<%d){r.hidden=false;r.innerHTML='<p>Please answer every question.</p>';return}var b=0;for(var k=1;k<5;k++)if(c[k]>c[b])b=k;"
          "r.hidden=false;r.innerHTML='<h2>Your best-fit track: '+N[b]+'</h2><p>Suggested programme: <a id=\"as-prog\">'+P[b]+'</a>. This is a guide based on your interests, not a verdict on your ability.</p><p>Register below to get your personalised plan and a free mentoring session.</p>';"
          "document.getElementById('as-prog').setAttribute('href',L[b]);var h=document.querySelector('input[name=assessment_result]');if(h)h.value=N[b];window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'assessment_complete',track:N[b]});"
          "document.getElementById('as-lead').hidden=false;document.getElementById('as-lead').scrollIntoView()})})();</script>") % (names, progs, links, len(AQ), len(AQ))
    return f'<form id="as-form" class="form">{qs}<button class="btn btn-primary" type="submit">Show my best-fit track</button></form><div id="as-result" class="card" hidden role="status" aria-live="polite"></div>{js}'


ASSESS = dict(
    path="career/assessment.html", nav="Career assessment", bands=True,
    title="Adobe MarTech Career Assessment: Find Your Best-Fit Track",
    desc="Free Adobe MarTech career assessment: answer 8 questions to find the best-fit track across AEP, journeys, analytics, architecture and Agentic AI.",
    h1="Free Adobe MarTech career assessment",
    kicker="Career tools", keywords=["adobe martech career", "aep career path", "martech career assessment", "adobe consultant career", "agentic ai career"],
    answer="This free career assessment asks eight short questions about your interests and strengths, then suggests the best-fit Adobe MarTech track: platform and data, journeys, analytics, architecture or Agentic AI. It is a guide for planning, not a judgement of your ability. Register afterwards to get a personalised plan and a free career mentoring session.",
    schema="WebPage", category="Career", date="2026-11-30",
    sections=[
        ("Answer 8 questions", assessment_html(), "plain", "Assessment"),
        ("Get your personalised plan", '<div id="as-lead" hidden>' + lead_form("career_assessment", "Career assessment", f"{BASE}career/free-mentoring-session.html?from=assessment", "Send my plan and book my free session",
         "Free. We use your details to send your plan and arrange your free mentoring session.") + "</div>", "alt", "Register"),
        ("After the assessment", '<p>See the <a href="job-roles.html">job roles directory</a>, practise with the <a href="../test-series/index.html">test series</a> and read about the <a href="../academy/catalogue.html">programmes</a>.</p>', "plain", "Next step"),
    ],
    faqs=[("Is the assessment free?", "Yes."), ("Does it guarantee a job or role?", "No. It suggests a direction based on your answers. We do not promise jobs or placements.")],
    related=["career/job-roles.html", "career/free-mentoring-session.html", "test-series/index.html"],
)

# ---------------- Free mentoring ----------------
EXTRA = (_field("target_role", "Target role", ph="e.g. AEP Solution Architect") + _field("target_company", "Target company (optional)", req=False)
         + _field("years_experience", "Years of experience", "number") + _field("resume_link", "Resume link (Drive, Dropbox or LinkedIn)", "url", "url", ph="https://")
         + '<div class="field"><label for="f-preferred_time">Preferred time</label><select id="f-preferred_time" name="preferred_time"><option>Weekday morning</option><option>Weekday evening</option><option>Weekend</option></select></div>')

MENTOR = dict(
    path="career/free-mentoring-session.html", nav="Free mentoring", bands=True,
    title="Free Career Mentoring Session for Adobe MarTech Roles",
    desc="Book one free career mentoring session for Adobe MarTech roles. Share your LinkedIn and resume, and we shape the session around your target role.",
    h1="Book your free career mentoring session",
    kicker="Career mentoring", keywords=["adobe career mentoring", "free career mentoring", "martech career guidance", "aep interview preparation", "resume review adobe"],
    answer="Each person can book one free career mentoring session. You share your LinkedIn profile and resume link first, and tell us your target role and company, so we can focus the session on the skills that role needs. You leave with a skills gap list and a next-step plan. We do not guarantee jobs, interviews or placements.",
    schema="WebPage", category="Career", date="2026-11-30",
    sections=[
        ("Request your session", '<div class="contact-grid lp-grid"><div><ul class="checklist"><li>One free session per person</li><li>Based on your LinkedIn profile, resume and target role</li><li>Skills gap list and a next-step plan</li><li>Optional interview practice for your target role</li></ul><p>Session length and format are confirmed by email after you apply.</p></div>'
         + lead_form("career_mentoring", "Free career mentoring session", f"{BASE}career/free-mentoring-session.html?submitted=1", "Request my free session",
                     "Free, one per person. We review your LinkedIn and resume before the session.", EXTRA, mentoring=True) + '</div>', "plain", "Apply"),
        ("How it works", '<ol><li>Apply with your details, LinkedIn URL and resume link.</li><li>We review your profile against your target role.</li><li>We confirm a time by email or WhatsApp.</li><li>In the session we cover skills gaps, evidence to build, and interview preparation for the role.</li></ol>', "alt", "Process"),
        ("What to prepare", '<ul class="checklist"><li>A current resume the link can open without a password</li><li>A LinkedIn profile that is visible to us</li><li>Two or three roles or companies you are targeting</li><li>A short list of projects you can discuss</li></ul><p>Do not send passwords, ID numbers or other sensitive documents.</p>', "plain", "Prepare"),
        ("Before your session", '<p>Take the <a href="assessment.html">career assessment</a> and a few <a href="../test-series/index.html">practice sets</a> so we can use your results.</p>', "alt", "Next step"),
    ],
    faqs=[("Is the session really free?", "Yes. It is one free session per person. Any paid programme is optional and priced on the fees page."),
          ("Do you guarantee a job after mentoring?", "No. We help you plan and prepare. We do not guarantee jobs, interviews or placements."),
          ("Can you tell me what a specific company will ask?", "We can prepare you for the typical skills a role needs. We do not claim inside knowledge of any company's hiring process.")],
    related=["career/assessment.html", "career/job-roles.html", "test-series/index.html"],
)

# ---------------- Roles directory ----------------
def _anchor(t):
    import re
    return 't-' + re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def roles_html():
    by = {}
    for r in ROLES["roles"]:
        by.setdefault(r["track"], []).append(r)
    toc = "".join(f'<li><a href="#{_anchor(t)}">{e(t)}</a> ({len(v)})</li>' for t, v in by.items())
    body = ""
    for t, v in by.items():
        items = "".join(f"<li>{e(r['title'])} <span class='muted'>({e(r['level'])})</span></li>" for r in v)
        body += f'<h3 id="{_anchor(t)}">{e(t)}</h3><ul class="checklist cols-2">{items}</ul>'
    return f'<p>Jump to a track:</p><ul class="checklist cols-2">{toc}</ul>{body}'


def _stable_ids():
    # replace Python hash (randomised per process) with a stable id for anchors
    return None


ROLES_PAGE = dict(
    path="career/job-roles.html", nav="Job roles", bands=True,
    title="Adobe MarTech Job Roles Directory: 200 Roles, 20 Tracks",
    desc="Browse 200 Adobe MarTech, data and Agentic AI role titles across 20 tracks and five levels, and find the right skills path for your next move.",
    h1="Adobe MarTech job roles directory",
    kicker="Career tools", keywords=["adobe martech job roles", "aep job roles", "martech career roles", "adobe consultant roles", "customer data platform job titles"],
    answer="This directory lists 200 role titles across 20 Adobe MarTech, data and Agentic AI tracks, from foundation to executive level. It is a learning taxonomy to help you plan skills and career moves. It is not a list of live vacancies or salaries, and titles vary between employers. Use the career assessment to find your track.",
    schema="WebPage", category="Career", date="2026-11-30",
    sections=[
        ("All roles by track", roles_html(), "plain", "Roles"),
        ("How to use this directory", '<ol><li>Find the track closest to your experience.</li><li>Note the next level up and what it asks of you.</li><li>Take the <a href="assessment.html">career assessment</a> to confirm the fit.</li><li>Practise with the <a href="../test-series/index.html">test series</a> and book your <a href="free-mentoring-session.html">free mentoring session</a>.</li></ol><p>Role titles here are used for learning and planning. They are not job postings, and we do not claim any employer uses these exact titles.</p>', "alt", "Use it"),
    ],
    faqs=[("Are these live job openings?", "No. They are role titles for career planning, not vacancies."),
          ("Do roles have salaries here?", "No. We do not publish salary data because we have not verified any.")],
    related=["career/assessment.html", "career/free-mentoring-session.html", "test-series/index.html"],
)

TESTSERIES_ALL = [HUB] + SET_PAGES + [ASSESS, MENTOR, ROLES_PAGE]
