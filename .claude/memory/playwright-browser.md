---
name: playwright-browser
description: Playwright MCP set up 2026-11-18 for browser automation; separate Chrome profile the operator logs into once
metadata:
  node_type: memory
  type: reference
  originSessionId: 64f321c3-7d9f-49df-97ce-c30ab9e90d83
  modified: 2026-11-18T00:14:55.736Z
---

Playwright MCP added to project `.mcp.json` (2026-11-18): `npx -y @playwright/mcp@latest --user-data-dir ~/.playwright-profile`. Uses the installed Google Chrome with its own profile, so logins (IG, Higgsfield, etc.) made there persist. Operator wants to hand me browser tasks to do on my own.

- Sites with bot detection (Instagram, ChatGPT) may captcha/block; prefer Apify for IG data.
- Still confirm before posting, buying, or messaging anyone.
