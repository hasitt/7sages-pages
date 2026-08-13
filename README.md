# 7sages-pages

Static browser-facing pages for the 7 Sages app, served via GitHub Pages.
Supabase (`*.supabase.co`) refuses to serve renderable HTML — edge functions and
storage both force `text/plain` + a sandbox CSP — so the app's edge functions
(`checkout-return`, `auth-confirmed`) 302-redirect here instead.

- `checkout-success.html` / `checkout-cancel.html` — Stripe Checkout return pages
- `confirmed.html` — email-confirmation landing; forwards Supabase session tokens
  (URL fragment) into the app via `sages://auth/callback`
