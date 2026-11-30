"""100-question practice exams (one per track plus a mixed exam), 30 Nov 2026.
Questions are reused from the test series bank (no new copies are written). Exam pages are noindex: the questions already exist on the indexable set pages.
Before the test starts the visitor registers (name, email, phone, LinkedIn), then sees a short walkthrough. Results and explanations show after submission."""
import html as _h, json, random
from content_testseries import SETS, CAT, BLURB, SOURCES, EMAIL, BASE, HUB

e = _h.escape
PER = 100
ORDER = ["AEP", "RTCDP", "AJO", "CJA", "AA", "Tags", "Data", "AI", "Architecture", "Consulting", "Interview"]


def _pool(track):
    seen, out = set(), []
    for s in SETS:
        if s[2] != track:
            continue
        for q in s[3]:
            if q[0] not in seen:
                seen.add(q[0])
                out.append(q)
    return out


def _pick(track):
    pool = _pool(track)
    rnd = random.Random("exam-" + track)
    sel = pool if len(pool) <= PER else rnd.sample(pool, PER)
    rnd.shuffle(sel)
    return sel[:PER]


def _mixed():
    rnd = random.Random("exam-mixed")
    sel = []
    base, extra = divmod(PER, len(ORDER))
    for i, t in enumerate(ORDER):
        pool = _pool(t)
        sel += rnd.sample(pool, base + (1 if i < extra else 0))
    rnd.shuffle(sel)
    return sel


def _items(sel, seed):
    out = []
    for qi, (q, c, w, why) in enumerate(sel):
        opts = [c] + list(w)
        random.Random(f"{seed}-{qi}").shuffle(opts)
        out.append([q, opts, opts.index(c), why])
    return out


def _gate(slug, title):
    return f'''<div id="ex-gate" class="form-card"><form id="ex-form" novalidate aria-describedby="ex-note">
<div class="field"><label for="ex-name">Full name <span class="req" aria-hidden="true">*</span></label><input id="ex-name" name="name" autocomplete="name" required aria-required="true" aria-describedby="ex-name-e"><span class="error" id="ex-name-e" aria-live="polite"></span></div>
<div class="field"><label for="ex-email">Email <span class="req" aria-hidden="true">*</span></label><input id="ex-email" name="email" type="email" autocomplete="email" required aria-required="true" aria-describedby="ex-email-e"><span class="error" id="ex-email-e" aria-live="polite"></span></div>
<div class="field"><label for="ex-phone">Phone number <span class="req" aria-hidden="true">*</span></label><input id="ex-phone" name="phone" type="tel" autocomplete="tel" required aria-required="true" aria-describedby="ex-phone-e"><span class="error" id="ex-phone-e" aria-live="polite"></span></div>
<div class="field"><label for="ex-li">LinkedIn profile URL <span class="req" aria-hidden="true">*</span></label><input id="ex-li" name="linkedin" type="url" autocomplete="url" placeholder="https://www.linkedin.com/in/your-name" required aria-required="true" aria-describedby="ex-li-e"><span class="error" id="ex-li-e" aria-live="polite"></span></div>
<input type="text" name="_honey" id="ex-honey" style="display:none" tabindex="-1" autocomplete="off">
<div class="field full"><div class="consent"><input id="ex-consent" type="checkbox" required aria-required="true" aria-describedby="ex-consent-e"><label for="ex-consent" style="font-weight:500">I agree that Infiante360 Tech Academy may contact me by email, phone and WhatsApp about this test and its programmes, as described in the <a href="../privacy-policy.html">privacy policy</a>. I can unsubscribe at any time.</label></div><span class="error" id="ex-consent-e" aria-live="polite"></span></div>
<div class="field full"><button class="btn btn-primary" type="submit">Register and see the walkthrough</button><p class="hint" id="ex-note">Free. Your details are used to share your result, explanations and your free mentoring session. Your answers stay in your browser until you finish.</p><p class="form-status" id="ex-status" role="status" aria-live="polite"></p></div>
</form></div>'''


WALK = '''<div id="ex-walk" class="card" hidden aria-live="polite"><p class="muted" id="ex-wstep"></p><h3 id="ex-wtitle"></h3><p id="ex-wtext"></p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="btn btn-ghost" id="ex-wback">Back</button><button type="button" class="btn btn-primary" id="ex-wnext">Next</button><button type="button" class="btn btn-ghost" id="ex-wskip">Skip walkthrough</button></p></div>'''

TEST = '''<div id="ex-test" hidden><div class="card"><p id="ex-prog" role="status" aria-live="polite"></p><div style="background:#E2E8F0;border-radius:99px;height:8px" aria-hidden="true"><div id="ex-bar" style="height:8px;border-radius:99px;background:#4F46E5;width:0"></div></div></div>
<article class="card" id="ex-q"><h3 id="ex-qt" style="font-size:1.05rem" tabindex="-1"></h3><div id="ex-opts" class="choice" role="group" aria-labelledby="ex-qt" style="display:grid;gap:8px"></div></article>
<p style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="btn btn-ghost" id="ex-prev">Previous</button><button type="button" class="btn btn-ghost" id="ex-flag" aria-pressed="false">Flag for review</button><button type="button" class="btn btn-primary" id="ex-next">Next</button><button type="button" class="btn btn-primary" id="ex-submit">Submit test</button></p>
<details class="card"><summary>Jump to a question</summary><div id="ex-grid" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"></div></details></div>
<div id="ex-result" hidden></div>'''

JS = r"""<script>(function(){
var D=JSON.parse(document.getElementById('ex-data').textContent),T=D.q,N=T.length,A=new Array(N).fill(-1),F=new Array(N).fill(false),cur=0,user={};
function $(i){return document.getElementById(i)}
var W=[['Welcome','This is a '+N+'-question multiple-choice practice exam on '+D.topic+'. Each question has one best answer. Many are short scenarios, so read them carefully.'],
['How to move around','You see one question at a time. Choose an answer, then use Next and Previous. You can change an answer, flag a question to come back to it, or use Jump to a question to go anywhere. There is no timer.'],
['Submitting','Press Submit test when you are ready. If some questions are unanswered you will be told how many before you confirm. Unanswered questions count as not correct.'],
['Your results','You get your score, the questions you missed with the correct answer and a short explanation, and a link to book your free career mentoring session. This is practice material, not a certification, and it is not an official exam.']];
var w=0;
function err(id,m){var x=$(id);if(x)x.textContent=m||''}
function show(id,on){var x=$(id);if(x)x.hidden=!on}
function walk(){var s=W[w];$('ex-wstep').textContent='Step '+(w+1)+' of '+W.length;$('ex-wtitle').textContent=s[0];$('ex-wtext').textContent=s[1];$('ex-wback').hidden=w===0;$('ex-wnext').textContent=w===W.length-1?'Start the test':'Next';$('ex-wtitle').setAttribute('tabindex','-1');$('ex-wtitle').focus()}
function start(){show('ex-walk',false);show('ex-test',true);draw()}
function send(extra){var d=Object.assign({},user,extra||{});d.form_type='exam';d.interest='Exam: '+D.topic;d.test_set='Exam: '+D.topic;d.source_page=location.href;
try{fetch('https://formsubmit.co/ajax/'+D.mail,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(Object.assign({_subject:'Exam lead: '+D.topic,_captcha:'false'},d))}).catch(function(){})}catch(x){}
try{navigator.sendBeacon&&navigator.sendBeacon('/api/lead',new Blob([JSON.stringify(d)],{type:'application/json'}))}catch(x){}}
$('ex-form').addEventListener('submit',function(ev){ev.preventDefault();var f=ev.target,ok=true,v=function(n){return f.elements[n].value.trim()};
['ex-name-e','ex-email-e','ex-phone-e','ex-li-e','ex-consent-e'].forEach(function(i){err(i)});
if(v('name').length<2){err('ex-name-e','Please enter your name.');ok=false}
if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v('email'))){err('ex-email-e','Please enter a valid email.');ok=false}
if(!/^[+0-9 ()-]{7,20}$/.test(v('phone'))){err('ex-phone-e','Use digits, spaces and + only.');ok=false}
if(!/^https?:\/\/([a-z]{2,3}\.)?linkedin\.com\/.+/i.test(v('linkedin'))){err('ex-li-e','Please enter your LinkedIn profile URL.');ok=false}
if(!$('ex-consent').checked){err('ex-consent-e','Please confirm to continue.');ok=false}
if(!ok){$('ex-status').textContent='Please fix the highlighted fields.';return}
if($('ex-honey').value)return;
user={name:v('name'),email:v('email'),phone:v('phone'),linkedin:v('linkedin'),consent:'yes'};
try{sessionStorage.setItem('i360_exam_user',JSON.stringify({name:user.name}))}catch(x){}
send({stage:'registered'});window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'generate_lead',form_interest:'Exam: '+D.topic});
show('ex-gate',false);show('ex-walk',true);w=0;walk()});
$('ex-wnext').addEventListener('click',function(){if(w<W.length-1){w++;walk()}else start()});
$('ex-wback').addEventListener('click',function(){if(w>0){w--;walk()}});
$('ex-wskip').addEventListener('click',start);
function draw(){var q=T[cur];$('ex-qt').textContent='Q'+(cur+1)+'. '+q[0];$('ex-prog').textContent='Question '+(cur+1)+' of '+N+' · answered '+A.filter(function(x){return x>=0}).length;
$('ex-bar').style.width=((cur+1)/N*100)+'%';var o=$('ex-opts');o.textContent='';
q[1].forEach(function(t,k){var b=document.createElement('button');b.type='button';b.className='btn btn-ghost ts-opt';b.style.cssText='text-align:left;white-space:normal';b.textContent=t;b.setAttribute('aria-pressed',A[cur]===k?'true':'false');if(A[cur]===k)b.style.outline='3px solid #4F46E5';b.addEventListener('click',function(){A[cur]=k;draw()});o.appendChild(b)});
$('ex-prev').disabled=cur===0;$('ex-next').hidden=cur===N-1;$('ex-submit').hidden=cur!==N-1&&false;$('ex-flag').setAttribute('aria-pressed',F[cur]?'true':'false');$('ex-flag').textContent=F[cur]?'Unflag':'Flag for review';grid()}
function grid(){var g=$('ex-grid');g.textContent='';T.forEach(function(_,i){var b=document.createElement('button');b.type='button';b.className='btn btn-ghost';b.style.cssText='padding:4px 10px;min-width:44px';b.textContent=(i+1)+(F[i]?'*':'');b.setAttribute('aria-label','Question '+(i+1)+(A[i]>=0?', answered':', not answered')+(F[i]?', flagged':''));if(A[i]>=0)b.style.background='#EEF2FF';if(i===cur)b.style.outline='2px solid #4F46E5';b.addEventListener('click',function(){cur=i;draw();$('ex-qt').focus()});g.appendChild(b)})}
$('ex-prev').addEventListener('click',function(){if(cur>0){cur--;draw()}});
$('ex-next').addEventListener('click',function(){if(cur<N-1){cur++;draw();$('ex-qt').focus()}});
$('ex-flag').addEventListener('click',function(){F[cur]=!F[cur];draw()});
$('ex-submit').addEventListener('click',function(){var un=A.filter(function(x){return x<0}).length;if(un&&!confirm(un+' question(s) are unanswered. Submit anyway?'))return;finish()});
function finish(){var s=0,miss=[];T.forEach(function(q,i){if(A[i]===q[2])s++;else miss.push(i)});var pct=Math.round(s/N*100),r=$('ex-result');
show('ex-test',false);r.hidden=false;r.textContent='';
var h=document.createElement('h2');h.textContent='Your score: '+s+' / '+N+' ('+pct+'%)';r.appendChild(h);h.setAttribute('tabindex','-1');
var p=document.createElement('p');p.textContent=(user.name?user.name.split(' ')[0]+', t':'T')+'his is a practice score, not a certification. Review what you missed below, then use the next steps to keep going.';r.appendChild(p);
var d=document.createElement('div');miss.forEach(function(i){var q=T[i],a=document.createElement('article');a.className='card';var t=document.createElement('h3');t.style.fontSize='1.05rem';t.textContent='Q'+(i+1)+'. '+q[0];a.appendChild(t);
var y=document.createElement('p');y.textContent='Your answer: '+(A[i]>=0?q[1][A[i]]:'Not answered');a.appendChild(y);var c=document.createElement('p');c.textContent='Correct answer: '+q[1][q[2]];c.style.fontWeight='600';a.appendChild(c);var x=document.createElement('p');x.textContent='Why: '+q[3];a.appendChild(x);d.appendChild(a)});
if(!miss.length){var all=document.createElement('p');all.textContent='You answered every question correctly.';d.appendChild(all)}r.appendChild(d);
var n=$('ex-next-steps');if(n){n.hidden=false;r.appendChild(n)}h.focus();
send({stage:'completed',score:s+'/'+N});window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'test_complete',test_score:s,test_total:N})}
})();</script>"""


def exam_page(slug, topic, blurb, items, track):
    data = json.dumps({"topic": topic, "mail": EMAIL, "q": items}, ensure_ascii=False).replace("</", "<\\/")
    nxt = ('<div id="ex-next-steps" hidden><h2>Next steps</h2><p>Book your <a href="../career/free-mentoring-session.html">free career mentoring session</a>, take the '
           '<a href="../career/assessment.html">career assessment</a>, or try another <a href="exams.html">100-question exam</a> or a short set from the <a href="index.html">test series</a>.</p></div>')
    return dict(
        path=f"test-series/exam-{slug}.html", nav=f"{topic} exam", robots="noindex,follow",
        title=f"{topic} Practice Exam: 100 MCQs"[:65],
        desc=f"Take a free 100-question practice exam on {topic.lower()}. Register, follow a short walkthrough, then see your score and explanations."[:160],
        h1=f"{topic}: 100-question practice exam", kicker=f"Practice exam · {blurb}",
        keywords=[f"{topic.lower()} practice exam", f"{topic.lower()} mcq"],
        answer=f"This is a free practice exam of 100 multiple-choice questions on {topic.lower()}. You register first with your name, email, phone number and LinkedIn profile, follow a short walkthrough, then answer the questions one at a time. At the end you see your score, the questions you missed and short explanations. It is practice material, not a certification.",
        schema="WebPage", category="Test series", date="2026-11-30",
        sections=[
            ("Register to start", f'<p>Step 1 of 3: register. Step 2: a short walkthrough. Step 3: the 100 questions.</p>{_gate(slug, topic)}{WALK}{TEST}{nxt}<script type="application/json" id="ex-data">{data}</script>{JS}', "plain", "Start"),
            ("About this exam", f'<ul class="checklist"><li>100 multiple-choice questions on {e(blurb)}.</li><li>One question at a time, no timer, and you can go back and change answers.</li><li>Results and explanations appear when you submit.</li><li>Questions are original practice material, concept level, and not drawn from any official exam.</li></ul>', "alt", "Details"),
        ],
        faqs=[("Is the exam free?", "Yes. It is free after you register."),
              ("Why do you ask for my details first?", "So we can share your result, explanations and your free career mentoring session. See the privacy policy."),
              ("Is this a certification?", "No. It is practice for learning and interview preparation.")],
        related=["test-series/exams.html", "test-series/index.html", "career/free-mentoring-session.html"],
        sources=SOURCES.get(track),
    )


EXAMS = []
for t in ORDER:
    pool_n = len(_pool(t))
    EXAMS.append((t.lower(), CAT[t], BLURB[t], _items(_pick(t), "ex-" + t), t))
EXAMS.append(("mixed", "Mixed MarTech", "all eleven tracks in one paper", _items(_mixed(), "ex-mixed"), None))

EXAM_PAGES = [exam_page(*x) for x in EXAMS]

_cards = "".join(f'<li><a href="exam-{s}.html">{e(n)}: 100-question exam</a> <span class="muted">{e(b)}</span></li>' for s, n, b, _, _ in EXAMS)
EXAM_HUB = dict(
    path="test-series/exams.html", nav="100-question exams", bands=True,
    title="Free 100-Question Adobe MarTech Practice Exams"[:65],
    desc="Free 100-question practice exams for AEP, RTCDP, AJO, CJA, Adobe Analytics, Tags, data, Agentic AI, architecture and interviews, plus a mixed paper."[:160],
    h1="100-question Adobe MarTech practice exams", kicker="Test series · Full-length exams",
    keywords=["aep practice exam", "adobe martech mock test", "100 question mcq adobe", "rtcdp practice test", "cja practice exam"],
    answer="Choose a track and take a free 100-question practice exam. You register first with your name, email, phone number and LinkedIn profile, follow a short walkthrough, then answer one question at a time. You get a score, the questions you missed and short explanations. The exams are practice material for learning and interviews, not certifications.",
    schema="WebPage", category="Test series", date="2026-11-30",
    sections=[
        ("Choose an exam", f'<ul class="checklist">{_cards}</ul>', "plain", "Exams"),
        ("How the exams work", '<ol><li>Pick a track and register with your name, email, phone number and LinkedIn profile.</li><li>Read the short walkthrough, or skip it.</li><li>Answer the 100 questions at your own pace. Flag any you want to revisit.</li><li>Submit to see your score and explanations, then book your free mentoring session.</li></ol><p>Each exam reuses questions from the shorter <a href="index.html">10-question sets</a>, so you can also practise topic by topic first.</p>', "alt", "Process"),
    ],
    faqs=[("How many questions are in each exam?", "100, except nothing is padded: each track has at least 100 distinct questions in the bank."),
          ("Are the exams official?", "No. They are original practice material and not an official or certification exam.")],
    related=["test-series/index.html", "career/free-mentoring-session.html", "academy/catalogue.html"],
)
EXAM_HUB["faqs"][0] = ("How many questions are in each exam?", "Each exam has 100 questions, drawn from the free test series bank.")

# link the exams from the main test series hub (in-place, hub is built first)
HUB["sections"].insert(1, ("Full-length 100-question exams", '<p>Ready for more? Take a <a href="exams.html">100-question practice exam</a> on any track. Registration (name, email, phone and LinkedIn) is required before you start, and a short walkthrough shows how it works.</p>', "alt", "Exams"))

EXAMS_ALL = [EXAM_HUB] + EXAM_PAGES
