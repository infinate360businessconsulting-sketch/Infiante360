# Payments (Cashfree)

Status: code prepared; not verified against a live Cashfree account. Nothing is charged until you set the variables below and switch the mode.

## Files
- `api/cashfree-order.js` creates an order. The amount comes from `data/payments/products.json`, never from the browser.
- `api/cashfree-verify.js` returns only the order status (used by `pay/status.html`).
- `api/cashfree-webhook.js` verifies Cashfree's signature (HMAC-SHA256 of timestamp + raw body, Base64) and relays `PAYMENT_SUCCESS_WEBHOOK` to `LEAD_WEBHOOK_URL`.
- `pay/index.html` and `pay/status.html` (noindex). Priced program pages get a "Pay securely" section.

## Environment variables (hosting dashboard only, never in Git or chat)
`CASHFREE_APP_ID`, `CASHFREE_SECRET_KEY`, `CASHFREE_ENV` (`sandbox` default, `production` to go live), `SITE_URL`, optional `LEAD_WEBHOOK_URL` and `LEAD_WEBHOOK_SECRET`.

## Go-live checklist
1. Rotate the production secret if it was ever pasted in chat or emailed; use the new one.
2. Test in `sandbox` with Cashfree test credentials and test payment methods.
3. In the Cashfree dashboard add the webhook URL `https://<your-domain>/api/cashfree-webhook` and enable the payment success event.
4. Confirm the domain serves `/api/*` (the site runs functions on Vercel; GitHub Pages alone cannot). If the API is on another origin, set `data-api` on the forms.
5. Confirm terms, privacy and refund pages are accurate; Cashfree reviews them.
6. Set `CASHFREE_ENV=production`, make one small real payment, and refund it from the dashboard.

## Adding a payable product
Add it to `data/payments/products.json` with a published price. A product without an amount cannot be paid online.
