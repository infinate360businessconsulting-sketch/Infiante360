// Cashfree server-to-server notification. The signature is HMAC-SHA256(timestamp + raw body) keyed with the client secret, Base64 encoded.
// Only a verified PAYMENT_SUCCESS_WEBHOOK is treated as confirmation of payment. It is relayed to LEAD_WEBHOOK_URL (n8n / CRM) if set.
const crypto = require("crypto");

function raw(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(c));
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", reject);
  });
}

module.exports = async (req, res) => {
  if (req.method !== "POST") { res.status(405).end(); return; }
  const secret = process.env.CASHFREE_SECRET_KEY;
  if (!secret) { res.status(503).end(); return; }
  const body = await raw(req);
  const ts = String(req.headers["x-webhook-timestamp"] || ""), sig = String(req.headers["x-webhook-signature"] || "");
  const expected = crypto.createHmac("sha256", secret).update(ts + body).digest("base64");
  const a = Buffer.from(expected), b = Buffer.from(sig);
  let n = Number(ts); if (n && n < 1e12) n *= 1000;
  if (!ts || a.length !== b.length || !crypto.timingSafeEqual(a, b) || !n || Math.abs(Date.now() - n) > 10 * 60 * 1000) { res.status(401).end(); return; }
  let evt = {}; try { evt = JSON.parse(body); } catch (e) { res.status(400).end(); return; }
  if (evt.type === "PAYMENT_SUCCESS_WEBHOOK" && process.env.LEAD_WEBHOOK_URL) {
    const d = evt.data || {}, o = d.order || {}, p = d.payment || {}, c = d.customer_details || {};
    const out = { form_type: "payment_success", order_id: o.order_id, amount: p.payment_amount || o.order_amount, currency: p.payment_currency || o.order_currency,
      cf_payment_id: p.cf_payment_id, name: c.customer_name, email: c.customer_email, phone: c.customer_phone, received_at: new Date().toISOString() };
    const headers = { "Content-Type": "application/json" };
    if (process.env.LEAD_WEBHOOK_SECRET) headers["X-Webhook-Secret"] = process.env.LEAD_WEBHOOK_SECRET;
    try { await fetch(process.env.LEAD_WEBHOOK_URL, { method: "POST", headers, body: JSON.stringify(out) }); } catch (e) { console.error("relay failed"); }
  }
  res.status(200).json({ ok: true });
};
module.exports.config = { api: { bodyParser: false } };
