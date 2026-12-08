---
name: editing-capcut-web-drive
description: CapCut desktop via Hub → Drive copy (history); since v5.7.1 the Hub also has a full OpenCut editor, see hub-editor-timeline-tools
metadata:
  node_type: memory
  type: project
  originSessionId: 6805ec78-5976-4d29-aedf-8d5f27490ef9
  modified: 2026-11-22T12:21:26.107Z
---

2026-11-22 (final): editing = CapCut desktop. Hub clips are auto-copied to Google Drive `Organic Hub Clips/<product>/hook-….mp4 | body-….mp4` (one flat folder per product, operator's choice; no #video or hook/body subfolders), and each Mac uses Google Drive for desktop so CapCut desktop imports from Finder with thumbnails. CapCut Web was tried and rejected: its Drive picker is one flat list of all Drive videos, no folders or thumbnails. Drive account: aashishchalise09@gmail.com (5 TB). 2–3 people share one CapCut account. Operator has ~1 TB Drive.

Tried and dropped the same day: in-Hub Twick editor (Hub rolled back to v3.12.1, force-pushed, editor tags deleted, DB columns + migration 0034 removed; local branch `backup-editor-attempt` kept) and a self-hosted OpenCut copy (deleted).

**Why:** operator wants CapCut's UX (pinch-zoom captions etc.) without downloading/re-uploading clips; patching third-party editors cost too much time.
2026-11-26: operator ASKED for a basic in-Hub clip editor → built own (no third-party editor) in v4.3.0: src/components/media/clip-editor.tsx + src/lib/video-cut.ts (mediabunny/WebCodecs in browser); trim/split/delete parts, save as new clip(s) (original untouched, ref = source clip + seconds) or download. Operator said "nothing more".

**How to apply:** 2026-11-27 operator asked for the Studio Edit mode (v5.3.0, see [[production-system-plan]]); still don't add editor features unasked; final editing stays CapCut. Hub → Drive sync built in Hub v3.13.0 (src/lib/google-drive.ts, syncDrive reconcile + drive_items table, Settings → Google Drive card, daily cron /api/cron/drive-sync). OAuth client lives in Google Cloud project `n8n-aashishchalise09` (renamed "organic hub not n8n"); GOOGLE_CLIENT_ID/SECRET + CRON_SECRET in api-keys/.env.local/Vercel. Scope drive.file only. Music: trending sounds best added in the TikTok app at posting; CapCut tracks need the "Commercial use" label. Related: [[upscale-before-hub-upload]].


2026-11-30: OUTDATED part: the Hub now has a full editor (OpenCut fork, v5.7.1) and I can edit timelines myself, see [[hub-editor-timeline-tools]].
