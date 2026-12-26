# 7sages-pages

Static browser-facing pages for the 7 Sages app, served via GitHub Pages.
Supabase (`*.supabase.co`) refuses to serve renderable HTML — edge functions and
storage both force `text/plain` + a sandbox CSP — so the app's edge functions
(`checkout-return`, `auth-confirmed`) 302-redirect here instead.

- `checkout-success.html` / `checkout-cancel.html` — Stripe Checkout return pages
- `confirmed.html` — email-confirmation landing; forwards Supabase session tokens
  (URL fragment) into the app via `sages://auth/callback`
- `privacy.html` / `terms.html` (+ `legal.css`) — privacy policy and terms of use,
  linked from the app's Settings and the store listings. Edit the Markdown in
  `legal-src/`, then `python3 legal-src/build.py values.json` from `legal-src/`
  (needs `pip install markdown`; writes to `legal-src/out/`) and copy the HTML here.
- `index.html` (+ `site/`) — pre-launch sign-up page with the waitlist form. Colours, fonts,
  corners and picture sit in one `:root` block at the top. Ad links: `?from=<name>`.
- `leave.html#<leave_token>` — leave-the-waitlist page, linked from every waitlist email.
