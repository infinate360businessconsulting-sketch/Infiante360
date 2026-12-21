// Creates a Cashfree order. The amount comes from data/payments/products.json (server side), never from the browser.
// Env vars (set in the hosting dashboard, never in Git): CASHFREE_APP_ID, CASHFREE_SECRET_KEY,
// CASHFREE_ENV = sandbox | production (default sandbox), SITE_URL (default https://infiante360techacademy.com).
const products = require("../data/payments/products.json").products;
const BASE = { sandbox: "https://sandbox.cashfree.com/pg", production: "https://api.cashfree.com/pg" };
const hits = new Map();

function cors(req, res) {
  const origin = process.env.SITE_URL || "https://infiante360techacademy.com";
  res.setHeader("Access-Control-Allow-Origin", origin);
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  res.setHeader("Cache-Control", "no-store");
}

module.exports = async (req, res) => {
  cors(req, res);
  if (req.method === "OPTIONS") { res.status(204).end(); return; }
  if (req.method !== "POST") { res.status(405).json({ ok: false }); return; }
  const id = process.env.CASHFREE_APP_ID, secret = process.env.CASHFREE_SECRET_KEY;
  if (!id || !secret) { res.status(503).json({ ok: false, error: "Payments are not configured yet." }); return; }
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "unknown";
  const now = Date.now();
  const recent = (hits.get(ip) || []).filter((t) => now - t < 60000);
  if (recent.length >= 5) { res.status(429).json({ ok: false }); return; }
  hits.set(ip, recent.concat(now));

  let b = req.body || {};
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  if (b._honey) { res.status(200).json({ ok: true }); return; }
  const product = products.find((p) => p.id === b.product);
  const name = String(b.name || "").trim(), email = String(b.email || "").trim();
  const phone = String(b.phone || "").replace(/[^0-9]/g, "").replace(/^91(?=[6-9][0-9]{9}$)/, "");
  if (!product || !(product.amount_inr > 0)) { res.status(400).json({ ok: false, error: "This item cannot be paid online. Please contact us." }); return; }
  if (name.length < 2 || name.length > 80 || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || !/^[6-9][0-9]{9}$/.test(phone) || b.consent !== true) {
    res.status(400).json({ ok: false, error: "Please check your name, email, 10-digit mobile number and consent." }); return;
  }
  const site = (process.env.SITE_URL || "https://infiante360techacademy.com").replace(/\/$/, "");
  const mode = process.env.CASHFREE_ENV === "production" ? "production" : "sandbox";
  const orderId = "I360-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 8);
  const payload = {
    order_id: orderId, order_amount: product.amount_inr, order_currency: "INR",
    customer_details: { customer_id: "c" + Math.random().toString(36).slice(2, 12), customer_name: name, customer_email: email, customer_phone: phone },
    order_meta: { return_url: site + "/pay/status.html?order_id={order_id}", notify_url: site + "/api/cashfree-webhook" },
    order_note: product.name.slice(0, 120)
  };
  try {
    const r = await fetch(BASE[mode] + "/orders", { method: "POST", headers: { "Content-Type": "application/json", "x-api-version": "2023-08-01", "x-client-id": id, "x-client-secret": secret }, body: JSON.stringify(payload) });
    const d = await r.json().catch(() => ({}));
    if (!r.ok || !d.payment_session_id) { console.error("cashfree order failed", r.status, d && d.code); res.status(502).json({ ok: false, error: "The payment gateway could not start this payment. Please try again or contact us." }); return; }
    res.status(200).json({ ok: true, order_id: d.order_id || orderId, payment_session_id: d.payment_session_id, mode });
  } catch (err) {
    console.error("cashfree order error", err && err.message);
    res.status(502).json({ ok: false, error: "The payment gateway is unreachable. Please try again." });
  }
};
