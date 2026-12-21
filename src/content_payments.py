"""Cashfree payment pages (pay/index.html, pay/status.html) and 'Pay securely' sections on priced program pages (21 Dec 2026).
Prices come from data/payments/products.json (already published on the site). Credentials live only in hosting environment variables; see docs/PAYMENTS.md."""
import html as _h, json, os

e = _h.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRODUCTS = json.load(open(os.path.join(ROOT, "data", "payments", "products.json"), encoding="utf-8"))["products"]
BY_PAGE = {p["page"]: p for p in PRODUCTS}


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        s = (",".join([s[:-3][max(i - 2, 0):i] for i in range(len(s[:-3]), 0, -2)][::-1]) + "," + s[-3:])
    return "&#8377;" + s


JS = r"""<script>(function(){
var f=document.getElementById('payform');if(!f)return;
var API=f.getAttribute('data-api')||'';var msg=document.getElementById('paymsg');var btn=document.getElementById('paybtn');
var h=(location.hash||'').replace('#','');if(h){var o=f.querySelector('select[name=product] option[value="'+h.replace(/[^a-z0-9-]/g,'')+'"]');if(o)o.selected=true;}
function say(t,bad){msg.textContent=t;msg.className='pay-msg'+(bad?' bad':'');}
function load(cb){if(window.Cashfree)return cb();var s=document.createElement('script');s.src='https://sdk.cashfree.com/js/v3/cashfree.js';s.onload=cb;s.onerror=function(){say('Could not load the secure payment window. Please check your connection and try again.',true);btn.disabled=false;};document.head.appendChild(s);}
f.addEventListener('submit',function(ev){ev.preventDefault();
 var d={product:f.product.value,name:f.name.value.trim(),email:f.email.value.trim(),phone:f.phone.value.trim(),consent:f.consent.checked,_honey:f.website.value};
 if(!d.product||d.name.length<2||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)||!/^(\+?91)?[6-9][0-9]{9}$/.test(d.phone.replace(/[\s-]/g,''))||!d.consent){say('Please choose a program and enter your name, email, a 10-digit mobile number and tick the consent box.',true);return;}
 btn.disabled=true;say('Starting secure payment...');
 fetch(API+'/api/cashfree-order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json();}).then(function(j){
  if(!j||!j.ok||!j.payment_session_id){say((j&&j.error)||'We could not start the payment. Please contact us.',true);btn.disabled=false;return;}
  load(function(){var cf=Cashfree({mode:j.mode==='production'?'production':'sandbox'});cf.checkout({paymentSessionId:j.payment_session_id,redirectTarget:'_self'});});
 }).catch(function(){say('We could not reach the payment service. Please try again or contact us.',true);btn.disabled=false;});});
})();</script>"""

STATUS_JS = r"""<script>(function(){
var box=document.getElementById('paystatus');if(!box)return;
var API=box.getAttribute('data-api')||'';var id=(new URLSearchParams(location.search)).get('order_id')||'';
function show(t,c){box.textContent=t;box.className='pay-msg '+c;}
if(!/^[A-Za-z0-9_-]{3,45}$/.test(id)){show('No order was found in this link.','bad');return;}
show('Checking your payment...','');
fetch(API+'/api/cashfree-verify?order_id='+encodeURIComponent(id)).then(function(r){return r.json();}).then(function(j){
 if(!j||!j.ok){show('We could not confirm the status yet. If money was deducted, it is safe: contact us with order '+id+'.','bad');return;}
 if(j.order_status==='PAID'){show('Payment received for order '+j.order_id+'. A confirmation will follow by email. Thank you.','ok');}
 else if(j.order_status==='ACTIVE'){show('Payment not completed for order '+j.order_id+'. You can try again from the payment page.','bad');}
 else{show('Order '+j.order_id+' status: '+j.order_status+'. Please contact us if you need help.','bad');}
}).catch(function(){show('We could not confirm the status. Please contact us with order '+id+'.','bad');});
})();</script>"""

_opts = '<option value="">Choose a program</option>' + "".join(f'<option value="{e(p["id"])}">{e(p["name"])} ({_inr(p["amount_inr"])})</option>' for p in PRODUCTS)
FORM = f"""<form id="payform" class="card" data-api="" novalidate>
<div class="field full"><label for="pay-product">Program <span class="req" aria-hidden="true">*</span></label><select id="pay-product" name="product" required>{_opts}</select></div>
<div class="field"><label for="pay-name">Full name <span class="req" aria-hidden="true">*</span></label><input id="pay-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="pay-email">Email <span class="req" aria-hidden="true">*</span></label><input id="pay-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="pay-phone">Mobile number (India) <span class="req" aria-hidden="true">*</span></label><input id="pay-phone" name="phone" type="tel" autocomplete="tel" inputmode="numeric" required></div>
<div class="field full" style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="field full"><label><input type="checkbox" name="consent" required> I agree to the <a href="../terms-and-conditions.html">terms</a>, <a href="../refund-policy.html">refund policy</a> and <a href="../privacy-policy.html">privacy policy</a>.</label></div>
<p id="paymsg" class="pay-msg" role="status" aria-live="polite"></p>
<button id="paybtn" class="btn btn-primary" type="submit">Pay securely with Cashfree</button>
<p class="muted small">You are taken to Cashfree Payments' secure window. We never see or store your card, UPI or bank details.</p></form>{JS}"""

INDEX = dict(
    path="pay/index.html", nav="Pay securely", robots="noindex,follow", date="2026-12-21", bands=True,
    title="Pay Securely Online with Cashfree | Infiante360 Tech Academy",
    desc="Pay for an Infiante360 Tech Academy program online through Cashfree Payments using UPI, cards or net banking. Amounts are fixed by us, not by the browser.",
    h1="Pay securely online", kicker="Payments", keywords=["infiante360 payment", "pay course fee online"],
    answer="Use this page to pay the published fee for an Infiante360 Tech Academy program through Cashfree Payments. Choose the program, enter your details and complete payment by UPI, card or net banking in Cashfree's secure window. Fees are set on our server. Please read the refund policy before paying.",
    schema="WebPage", sections=[("Payment details", FORM, "plain", "Pay"),
        ("Before you pay", '<ul><li>Only programs with a published fee can be paid here. For other courses, <a href="../contact-us.html">contact us</a> first.</li><li>The <a href="../refund-policy.html">refund policy</a> and <a href="../terms-and-conditions.html">terms</a> apply.</li><li>Payments are processed by Cashfree Payments; we do not see your card, UPI or bank details.</li></ul>', "alt", "Notes")],
    related=["academy/catalogue.html", "refund-policy.html"])

STATUS = dict(
    path="pay/status.html", nav="Payment status", robots="noindex,follow", date="2026-12-21", bands=True,
    title="Payment Status | Infiante360 Tech Academy",
    desc="Check the status of your Infiante360 Tech Academy payment after returning from Cashfree. If the status is unclear, contact us with your order number.",
    h1="Payment status", kicker="Payments", keywords=["infiante360 payment status"],
    answer="This page shows the status of your payment after you return from Cashfree Payments. The status is read from our server, not from the address bar. If money was deducted but the status is unclear, contact us with your order number and we will check it.",
    schema="WebPage", sections=[("Your payment", '<div id="paystatus" class="pay-msg" data-api="" role="status" aria-live="polite">Checking your payment...</div><p><a href="../contact-us.html">Contact us</a> &middot; <a href="../refund-policy.html">Refund policy</a></p>' + STATUS_JS, "plain", "Status")],
    related=["pay/index.html", "refund-policy.html"])

PAY_ALL = [INDEX, STATUS]


def attach(pages):
    """Append a 'Pay securely' section to program pages whose fee is published and listed in products.json."""
    for p in pages:
        prod = BY_PAGE.get(p["path"])
        if not prod:
            continue
        up = "../" * p["path"].count("/")
        p.setdefault("sections", []).append((
            "Pay securely online",
            f'<p>The published fee is {_inr(prod["amount_inr"])}. You can pay online through Cashfree Payments (UPI, cards or net banking). Please read the <a href="{up}refund-policy.html">refund policy</a> first.</p>'
            f'<p><a class="btn btn-primary" href="{up}pay/index.html#{e(prod["id"])}">Pay securely</a></p>', "alt", "Payment"))
