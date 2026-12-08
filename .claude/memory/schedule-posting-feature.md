---
name: schedule-posting-feature
description: "Hub v5.34.0 Schedule page (2026-12-03): browser-rendered MP4s via hidden /editor/render frame, pg_cron posts to IG/FB; Meta app keys still missing"
metadata:
  node_type: memory
  type: project
  originSessionId: 7d342906-aaff-4795-91d4-c9ba9f329258
  modified: 2026-12-03T13:42:41.120Z
---

Shipped 2026-12-03 (Hub v5.34.0 + editor): sidebar → **Schedule**. Ready videos (edited, not posted) by product → tick → Schedule dialog (time, "then every N min", each language → its accounts, post text per language). One `scheduled_posts` row per video×lang×account; one `post_renders` row per video×lang.

How it works (operator chose this after a long discussion; don't switch to a paid render server or Playwright unasked):
- Rendering = in the browser, no Export click: `RenderRunner` (Hub layout) polls `/api/schedule/render` every 20s, mounts a hidden iframe `/editor/render` (editor's `src/hub/render-queue.ts`, same export code as the Export button), one job at a time, soonest post first, Web Lock = one per browser, beforeunload warning, corner progress box. Uploads to Finished videos with `lang`. Tested live: 10s video rendered + uploaded in ~35s.
- Editing a scheduled video → `timelineChanged()` re-renders after 2 min of no edits.
- Posting = server: Supabase **pg_cron job "hub-publish"** every minute → pg_net GET `/api/cron/publish` (CRON_SECRET; set up by `scripts/setup-publish-cron.ts`). IG = container → poll → media_publish; FB = Page Reels (file_url). IG Login tokens auto-refresh.
- Accounts tab: per language (optionally per product): Instagram Login (no FB link, per [[never-link-instagram-to-facebook]]), Facebook Page, or Page + linked IG. Tokens AES-encrypted.

**SWITCHED OFF (v5.40.0, 2026-12-04, operator: "we can't properly use it"):** `AUTO_POSTING = false` in organic-hub src/lib/features.ts hides Schedule page/nav, Scheduled status, RenderRunner banner. Code, accounts, Meta app kept. Don't re-enable unasked. Meta dev account got 2 "unusual activity" checkpoints — never open Meta developer pages in the Playwright browser again.

**Meta app (2026-12-04, Hub v5.35.1 deployed):** "Organic Hub" app id 2431352770959109 (Development mode), business portfolio "Organic hub" 1580424493894200; owner FB login saved in ~/.playwright-profile. New apps can't use old Instagram Login → IG = "Unified login" config 2238225913738059 (system-user token, never expires); FB Pages = config 1625194495590849 (user token → page tokens, also has instagram_basic/content_publish for Page+linked IG). Vercel env: META_APP_ID, META_APP_SECRET, META_IG_CONFIG_ID, META_FB_CONFIG_ID (also in organic-hub/.env.local). Both redirect URIs saved. Connect flow tested up to Meta's asset picker: it lists only IG Pro accounts that are in the business portfolio → operator must add IG accounts in Business Suite (business.facebook.com → Settings → Instagram accounts). Fixed v5.35.2: IG accounts read from /me/assigned_instagram_accounts; @holyglow_deutschland connected (DE). v5.36.0: scheduled_posts.options jsonb (hashtags, coverAtS→thumb_offset, collaborators, tagPeople→user_tags, trial→trial_params SS_PERFORMANCE, audioName, feed→share_to_feed); "Write with AI" = claude-sonnet-5-5 (operator chose Sonnet for cost) in src/lib/ai/post-text.ts, writes natively per language + English check line. Not possible via API: Instagram library music, location without a Page id, alt text on reels, product tags, paid-partnership label. Not yet: first real test post (ask before posting).

**Earlier note:** Meta app not created → env vars META_APP_ID/SECRET + INSTAGRAM_APP_ID/SECRET missing, so no account can connect and real posting is untested. Redirect URIs: https://organichub.agency/api/social/{facebook,instagram}/callback. Also open: TikTok drafts, auto-translated post text, music (API can't add IG/FB library songs).

Related: [[language-versions-feature]], [[hub-deploy-vercel-cli]]
