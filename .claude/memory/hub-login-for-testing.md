---
name: hub-login-for-testing
description: "Operator's Hub login is saved in ~/Developer/organic-hub/.env.local (HUB_LOGIN_EMAIL / HUB_LOGIN_PASSWORD); use it to sign in Playwright, never ask again"
metadata:
  node_type: memory
  type: reference
  originSessionId: 6202f2e2-f970-4b93-86f3-54c435fe25aa
  modified: 2026-11-28T22:36:04.928Z
---

The operator's Organic Hub login lives in `~/Developer/organic-hub/.env.local` as `HUB_LOGIN_EMAIL` and `HUB_LOGIN_PASSWORD` (git- and Vercel-ignored). Use it to sign the Playwright browser in at https://organichub.agency/login (OUR Hub; organichub.us is a DIFFERENT, outside site we scrape — never type the login there) whenever a Hub/editor change needs testing — don't ask the operator for the password again, and don't mint session cookies (the auto-mode classifier blocked that).

**Why:** operator asked (2026-11-28) so Claude can test Hub features end to end itself.
**How to apply:** read the two vars from .env.local, fill the login form in Playwright; never print the password in chat or commit it. See [[playwright-browser]].
