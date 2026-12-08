---
name: cloudflare-r2-academy
description: "Hub Academy — since 2026-12-06 YouTube links play via hidden-UI YouTube embed in our own player (no download); old R2/Apify download path kept for existing videos; watch tracking"
metadata:
  node_type: memory
  type: project
  originSessionId: 8fe9707e-0c2b-4e49-ae99-d0a669ccff6e
  modified: 2026-12-05T16:58:53.293Z
---

Shipped 2026-12-05 as Hub v5.43.0. **Academy** page (sidebar under Chat): admin pastes a YouTube link → queued → the **admin's Mac connector (v1.7.0)** claims it (`academy-next` op on /api/claude/device), downloads with yt-dlp (≤1080p H.264+AAC, ffmpeg faststart) and PUTs to R2 with a signed URL from the Hub (R2 secret never leaves the server). Own player, no ads/YouTube UI. Tracks real played seconds (skips don't count, tab hidden = pause, max 2x, server rejects growth faster than 2.1x real time); done = 90%. Red/orange/green + red sidebar count; admin Team progress grid. Docs/prompts (Copy)/links/files (browser PUT to R2, ≤2 GB). **No quizzes** (operator said no).

Storage: bucket `organic-hub-academy`, Hub-enforced 10 GB cap (academy_settings), meter + "Change limit" admin-only. Env: R2_ACCOUNT_ID/R2_ACCESS_KEY_ID/R2_SECRET_ACCESS_KEY/R2_BUCKET/APIFY_TOKEN (Vercel prod+dev, .env.local). CORS on bucket for organichub.agency + localhost:3000.

**Since v5.44.0 (2026-12-05) downloads run on the server via Apify** (src/lib/academy-apify.ts): addVideo/retry start actor `memo23~youtube-video-downloader` (1080p, H.264+AAC faststart) with a signed webhook → /api/academy/apify → Hub streams the file from Apify's key-value store into R2 (R2 keys never go to Apify). If Apify can't start, the item stays queued and the Mac connector takes it. Real cost ≈ $0.04 + ~$0.007 per 10 MB (hidden 'large-file-10mb' event) ≈ $0.70/GB; 268 MB video = $0.19. Apify keys (2026-12-05, all others removed): main APIFY_TOKEN + APIFY_TOKEN_BACKUP (backup ONLY when main can't start a run; v5.44.1 tries main then backup, key index k signed into webhook URL). Both free $5/month.

R2 token is NOT bucket-scoped (can reach `storagefornotesapplication` too) — operator may re-create it scoped.
Wrangler at `~/.local/bin/wrangler` (npm -g needs `--prefix ~/.local`), logged in. Local testing of server libs: `npx tsx --conditions=react-server --env-file=.env.local script.ts` (wrap in async main).

**2026-12-06 change (operator's idea):** new YouTube links are NOT downloaded anymore. addVideo saves status "ready" with no r2Key; academy-player.tsx plays it through the YouTube IFrame API (youtube-nocookie, controls=0, iframe 140px taller so title bar/"more videos" are cropped off, our click layer on top, thumbnail cover before start/after end) so teammates think it's our own server. Same watch tracking; duration comes from the player on first progress report (recordWatch sets durationSec when null). "Retry" on a failed download now converts it to YouTube playback. Old R2 videos still play from R2. Limits: monetized videos can show YouTube ads; private/embedding-off videos can't be added (oEmbed check).

**Ad guard (2026-12-06):** operator wants YouTube link only, NO downloads (Apify cost + big-file failures) and no ads. Ads inside the cross-origin embed can't be removed, so academy-player.tsx watches YouTube's video clock: asked to play but clock frozen >0.9s → mute + cover with our thumbnail + "Loading…"; clock moves → uncover + sound back. Tested by freezing the player via postMessage. In tests no ads appeared at all in the embed (even MrBeast). Don't propose Apify/R2 copies again unless asked.
