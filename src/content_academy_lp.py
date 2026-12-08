"""Academy landing page refresh (8 Dec 2026): patches the existing academy/index.html page in place.
Adds a path chooser, an at-a-glance strip of verified facts and a free-practice section, and reorders sections so the decision comes first.
Structure ideas are general landing-page conventions (choose a path, proof, free try-first, pricing clarity). No text or imagery is copied from any gallery."""
from content_academy import ACADEMY
from content_testseries import N, NQ

PAGE = next(p for p in ACADEMY if p["path"] == "academy/index.html")

PATHS = ('<p class="lead">Three different journeys. Pick the one that matches you.</p><div class="grid-3">'
         '<a class="card link-card" href="../training/index.html"><span class="tag">Individuals</span><h3>Build an Adobe MarTech career</h3><p>Live career accelerator and single-tool courses with labs, projects and interview preparation.</p><p><strong>See programs &rarr;</strong></p></a>'
         '<a class="card link-card" href="../training/corporate-training.html"><span class="tag">Teams</span><h3>Upskill your team</h3><p>Customised corporate programs built around your platforms, roles and delivery needs.</p><p><strong>Corporate training &rarr;</strong></p></a>'
         '<a class="card link-card" href="programs/executive-architecture-leadership.html"><span class="tag">Leaders</span><h3>Lead MarTech and AI capability</h3><p>Executive and architecture program on centres of excellence, CDP strategy and governance.</p><p><strong>CXO Hive &rarr;</strong></p></a></div>')

GLANCE = (f'<ul class="checklist cols-2"><li><strong>Formats:</strong> live online programs and a recorded self-paced course.</li>'
          f'<li><strong>Fees published:</strong> programs from &#8377;70,000. See <a href="pricing.html">fees</a>.</li>'
          f'<li><strong>Try first:</strong> {NQ:,} free practice questions across {N} sets, plus 100-question exams.</li>'
          f'<li><strong>Honest outcomes:</strong> career guidance and interview preparation. No job, salary or certification is guaranteed.</li></ul>')

PRACTICE = (f'<p class="lead">Not sure where to start? Test yourself for free, then pick a program.</p><div class="grid-3">'
            f'<a class="card link-card" href="../test-series/index.html"><h3>Free practice sets</h3><p>{N} sets of 10 scenario-based questions on AEP, AJO, CJA, Analytics, data and Agentic AI.</p></a>'
            f'<a class="card link-card" href="../test-series/exams.html"><h3>100-question exams</h3><p>Full-length practice exams by track. Register, follow a short walkthrough, then see your score.</p></a>'
            f'<a class="card link-card" href="../career/assessment.html"><h3>Career assessment</h3><p>Find the Adobe MarTech track that fits your background.</p></a></div>'
            f'<p><a class="btn btn-primary" href="../career/free-mentoring-session.html">Book a free career mentoring session</a></p>')

by = {s[0]: s for s in PAGE["sections"]}
order = ["Programs", "What learners say", "Workshops and bootcamps", "Single-tool courses", "Why learn with Infiante360", "Your learning path", "Watch before you decide", "Free resources"]
assert all(h in by for h in order), [h for h in order if h not in by]
new = [
    ("Choose your path", PATHS, "plain", "Start here"),
    ("At a glance", GLANCE, "alt", "Facts"),
    by["Programs"],
    ("Try it free first", PRACTICE, "alt", "Free practice"),
    by["Why learn with Infiante360"],
    by["Your learning path"],
    by["Workshops and bootcamps"],
    by["Single-tool courses"],
    by["What learners say"],
    by["Watch before you decide"],
    by["Free resources"],
]
PAGE["sections"] = new
PAGE["hero_cta"] = ("Choose your path", "#choose-your-path")
