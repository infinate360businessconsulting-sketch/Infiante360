// Returns only the status of an order (no personal data). Used by pay/status.html after the customer returns from Cashfree.
const BASE = { sandbox: "https://sandbox.cashfree.com/pg", production: "https://api.cashfree.com/pg" };

module.exports = async (req, res) => {
  res.setHeader("Access-Control-Allow-Origin", process.env.SITE_URL || "https://infiante360techacademy.com");
  res.setHeader("Cache-Control", "no-store");
  const id = process.env.CASHFREE_APP_ID, secret = process.env.CASHFREE_SECRET_KEY;
  const orderId = String((req.query && req.query.order_id) || "");
  if (!id || !secret) { res.status(503).json({ ok: false }); return; }
  if (!/^[A-Za-z0-9_-]{3,45}$/.test(orderId)) { res.status(400).json({ ok: false }); return; }
  const mode = process.env.CASHFREE_ENV === "production" ? "production" : "sandbox";
  try {
    const r = await fetch(BASE[mode] + "/orders/" + encodeURIComponent(orderId), { headers: { "x-api-version": "2023-08-01", "x-client-id": id, "x-client-secret": secret } });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) { res.status(404).json({ ok: false }); return; }
    res.status(200).json({ ok: true, order_id: d.order_id, order_status: d.order_status, order_amount: d.order_amount, order_currency: d.order_currency });
  } catch (e) { res.status(502).json({ ok: false }); }
};
