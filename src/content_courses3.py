"""Course outlines for the remaining catalogue topics (19 Dec 2026), generated from data/catalogue/outlines.txt.
Each page lists its own modules and context; no fee, dates, instructor, certification or outcome claims. Programs and corporate bundles (fee/format dependent) are excluded.
Owner approval: "add all courses", 19 Dec 2026."""
import html as _h, json, os, re
from content_courses2 import HUB, DATE, OG, STATUS, e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAP = {"Agentic AI & Generative AI": "ai", "Data Engineering": "data", "Snowflake & Modern Data Cloud": "data", "Cloud Computing & DevOps": "data", "Software Development & Integration": "data"}
DEFAULT_PRE = ["Interest in the topic", "A laptop and internet access"]


def _slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower().replace("&", "and")).strip("-")
    return s + "-training"


def _parse():
    cats, cur = [], None
    for ln in open(os.path.join(ROOT, "data", "catalogue", "outlines.txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip():
            continue
        if ln.startswith("#"):
            parts = [x.strip() for x in ln[1:].split(" | ")]
            cur = {"name": parts[1], "pre": DEFAULT_PRE, "src": None, "courses": []}
            for x in parts[2:]:
                k, _, v = x.partition("=")
                if k == "pre":
                    cur["pre"] = v.split("|")
                elif k == "src":
                    n, _, u = v.partition("|")
                    cur["src"] = (n, u)
            cats.append(cur)
            continue
        meta = None
        if " ## " in ln:
            ln, meta = ln.rsplit(" ## ", 1)
            meta = [x.strip() for x in meta.split("|")]
        main, _, src = ln.partition(" :: @")
        title, mods, ctx = [x.strip() for x in main.split(" :: ")]
        modules = []
        for m in mods.split("||"):
            n, _, b = m.partition("=")
            modules.append((n.strip(), [x.strip() for x in b.split(";") if x.strip()]))
        s = tuple(src.split("|", 1)) if src else None
        cur["courses"].append((title, modules, ctx, s, meta))
    return cats


def _trim(s, n):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:")


def _page(cat, c, sibs):
    title, modules, ctx, src, meta = c
    slug = _slug(title)
    names = [m for m, _ in modules]
    t = f"{title} Course Outline: {names[0]} and {names[1]}"
    if len(t) > 65:
        t = f"{title} Course Outline"
    low = [n.lower() for n in names]
    desc = f"{title} course outline: {low[0]}, {low[1]} and {low[2]}. Instructor, schedule and fee are confirmed on enquiry."
    if len(desc) > 160:
        desc = f"{title} course outline: {low[0]}, {low[1]} and {low[2]}. Details confirmed on enquiry."
    if len(desc) > 160:
        desc = _trim(desc, 157) + "..."
    answer = f"This {title} outline covers {names[0].lower()}, {names[1].lower()} and {names[2].lower()}. {ctx} Instructor, schedule, format and fee are confirmed on enquiry and are not published."
    mods = "".join(f'<details class="qa"><summary>Module {i + 1}: {e(m)}</summary><ul>' + "".join(f"<li>{e(x)}</li>" for x in b) + "</ul></details>" for i, (m, b) in enumerate(modules))
    sib = "".join(f'<li><a href="{_slug(s[0])}.html">{e(s[0])}</a></li>'.replace(f"{_slug(s[0])}.html.html", f"{_slug(s[0])}.html") for s in sibs)
    sections = [
        ("What you will learn", mods, "plain", "Curriculum"),
        ("Who it is for and prerequisites", "<ul class=\"checklist\">" + "".join(f"<li>{e(x)}</li>" for x in cat["pre"]) + "</ul>", "alt", "Audience"),
        ("Why it matters", f"<p>{e(ctx)}</p><p>Product names are trademarks of their owners; this outline does not imply endorsement or partnership.</p>", "plain", "Context"),
        ("Course status", (f"<p>Format stated by the academy owner: {e(meta[1])} weeks, {e(meta[2].lower())}, {e(meta[3].lower())}. Confirm before relying on it.</p>" if meta else "") + STATUS, "alt", "Status"),
        ("More in this area", f'<ul>{sib}</ul><p><a href="index.html">All Tech Academy courses</a> &middot; <a href="../catalogue.html">Course catalogue</a></p>', "plain", "Related"),
    ]
    s = src or cat["src"]
    faqs = [(f"Is the {title} course fee or schedule published?", "No. Fee, dates, delivery format and instructor are confirmed on enquiry; none is published yet."),
            (f"Do you promise a certification or job from {title}?", "No. The outline does not promise certification, placement or any outcome; ask about exam alignment when you request the syllabus.")]
    return dict(path=f"academy/courses/{slug}.html", nav=title, title=t, desc=desc, h1=f"{title} course outline", kicker=f"Academy · {cat['name']}",
                keywords=[f"{title.lower()} course", f"{title.lower()} training", f"learn {title.lower()}", f"{title.lower()} course outline"], answer=answer,
                schema="Course", course_name=title, course_workload=(f"P{meta[1]}W" if meta else ""), teaches=[title] + names, date=DATE, og_image=OG, bands=True,
                interest=IMAP.get(cat["name"], "other"), hero_cta=("Ask for the syllabus", "#enquire"), sections=sections, faqs=faqs,
                sources=[s] if s else [], related=["academy/courses/index.html", "academy/catalogue.html", "academy/index.html"])


CATS = _parse()
COURSES3_ALL, _hub = [], []
for _c in CATS:
    _items = []
    for _i, _co in enumerate(_c["courses"]):
        _sibs = [x for j, x in enumerate(_c["courses"]) if j != _i][:3]
        _pg = _page(_c, _co, _sibs)
        COURSES3_ALL.append(_pg)
        _items.append((_pg["path"].split("/")[-1], _co[0]))
    _hub.append((_c["name"], _items))
NEW_COURSE3_PATHS = [p["path"] for p in COURSES3_ALL]
TITLE_BY_SLUG = {p["path"]: p["nav"] for p in COURSES3_ALL}

_body = "".join(f'<h3>{e(n)}</h3><ul class="checklist cols-2">' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in it) + "</ul>" for n, it in _hub)
HUB["sections"].insert(2, ("More course outlines by area", "<p>Each outline lists its modules. Instructor, schedule and fee are confirmed on enquiry.</p>" + _body, "plain", "All areas"))
HUB["desc"] = "All Infiante360 Tech Academy courses: Adobe MarTech, Agentic AI, data, cloud, SAP, Guidewire, Microsoft, IBM and security outlines with an enquiry form."
HUB["answer"] = "This page lists every course at Infiante360 Tech Academy. Adobe Experience Cloud and Agentic AI courses have detail pages, and outlines cover data, cloud, analytics, SAP, Guidewire, Microsoft, IBM, security and development topics. Fees, dates and instructors are confirmed on enquiry."
