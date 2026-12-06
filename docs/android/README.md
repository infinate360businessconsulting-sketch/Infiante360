# Android app (Play Store) for Infiante360 Tech Academy

Type: Trusted Web Activity (TWA). The app opens https://infiante360techacademy.com/ full screen. Nothing is built or published yet.

## Already in the repo
- `pwa/manifest.webmanifest`, `pwa/sw.js`, `pwa/offline.html`: copied to the site root by `src/build.py`.
- `assets/icon-192.png`, `icon-512.png`, `icon-maskable-512.png`: resized from the existing logo.
- `android/twa-manifest.json`: Bubblewrap config. The package ID `com.infiante360.techacademy` is a proposal. It cannot change after the first upload.
- `android/assetlinks.template.json`: the Digital Asset Links file. Do not deploy it with the placeholder.

## Owner steps (need your accounts and keys)
1. Play Console developer account (one-time fee, identity verification). New personal accounts must run a closed test before production; check current Play rules.
2. Install Bubblewrap (needs JDK 17 and the Android SDK): `npm i -g @bubblewrap/cli`, then in `android/`: `bubblewrap init --manifest=https://infiante360techacademy.com/manifest.webmanifest` (accept the package ID or change it), then `bubblewrap build`.
3. Create the signing key yourself: `keytool -genkeypair -v -keystore release.keystore -alias infiante360 -keyalg RSA -keysize 2048 -validity 10000`. Keep the keystore and passwords private. Never commit them. `release.keystore` is git-ignored.
4. Upload `app-release-bundle.aab` to Play Console. Enable Play App Signing. Copy the SHA-256 fingerprint of the app signing key (Play Console > App integrity).
5. Copy `assetlinks.template.json` to `pwa/.well-known/assetlinks.json` (the build copies only top-level files, so ask me to add the folder copy), replace the placeholder with that fingerprint, deploy, and confirm `https://infiante360techacademy.com/.well-known/assetlinks.json` returns it. Without this the app shows a browser address bar.
6. Fill the store listing (see `listing.md`), content rating, Data safety form, and the privacy policy URL: https://infiante360techacademy.com/privacy-policy.html

## Risks
- Play can reject apps that are only a website wrapper (minimum functionality). The offline page, shortcuts and the test series help but do not guarantee approval.
- Data safety: forms collect name, email, phone, WhatsApp, LinkedIn and resume links; analytics may run. Declare these accurately after checking `analytics_head()` in `src/build.py`.
- Do not claim certifications, job placement, learner counts or Adobe partnership in the listing.
