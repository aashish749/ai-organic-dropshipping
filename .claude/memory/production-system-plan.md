---
name: production-system-plan
description: "Operator-approved plan (2026-11-27) to reach ~20 videos/day: Video Studio per video, product kit, hook/body split, videos list instead of Day slots, clip tags, OpenCut editor in Hub"
metadata:
  node_type: memory
  type: project
  originSessionId: d74ee785-9413-4d5a-b334-a36d3195906c
  modified: 2026-11-27T10:18:50.569Z
---

Goal: one person makes ~20 videos/day (12 videos tests a product). Approved 2026-11-27 after studying ~30 Library videos.

Findings that drive it: every video = HOOK (2–5s, people + reaction, product mostly only as BOX) + BODY (~5 shots: box → take out/turn on → close-up use → over-the-top WOW → happy person). CTA = caption change on last body shots, no own clip. Audio = song + at most one short line ("3,2,1"). Big brands reuse the SAME body under many hooks. 3 structures: contrast (old way/problem → Vs.. → box → wow), reveal (countdown/cloth/cover/blindfold), discovery (reaction in store → whip to box).

Build (operator said "create everything, ask when confused"):
1. Videos = one list with status (Idea → Hook → Body → Ready to edit → Edited → Posted), filters; NO Day 1/Day 2 placeholders, Planner page removed, extras on dashboard. Concepts page → spreadsheet-style table.
2. Hook and body are separate things; a hook can exist alone; video = hook + body.
3. Product kit per product (required + optional items); exact required/optional list still open for operator.
4. Clip bank: tags (hook/body + free tags like unboxing, whole body), filters, tagged sections inside long clips.
5. Video Studio page per video: everything to make the video; timeline (CapCut-like) with shots; per shot a "template" (image→clip default, Genjutsu motion, Genjutsu swap, video-ref, from bank, competitor as-is; seconds only when a competitor clip is used); reference tray (upload, paste, grab frame, kit, cast, Pinterest/Google search — Pinterest finds more); approve/redo per image and clip.
6. Editor = fork of OpenCut classic (MIT, archived) inside the Hub; operator tested export works. Add music track + TikTok captions; 5–6 basic transitions LATER, not now.
7. Image sourcing order: competitor frame → Pinterest/Google → edit an approved image → generate from scratch last.

Operator will later explain: cover image system, an idea about marking things on the video for image generation.

Progress: step 1 (videos list, statuses, concept table, Planner gone, `add_video` MCP tool) shipped as Hub v5.0.0 on 2026-11-27. Step 2 (product kit section, clip tags/parts/filters; kit list lives in Hub src/lib/kit.ts) shipped as v5.1.0 the same day. Operator tags old clips himself. Step 3a Video Studio (/videos/<id>: formats, inspiration + shot markers, shot cards, Make image/clip → Claude chat message "STUDIO #id …" → get_studio / set_studio_shots / set_shot_result) shipped as v5.2.0 the same day. When a "STUDIO #" chat message arrives: follow it, use those MCP tools. Step 3b Edit mode shipped as v5.3.0 (2026-11-27) — OWN editor, not an OpenCut fork: src/components/studio/video-editor.tsx + src/lib/edit-render.ts (mediabunny export 1080x1920) + src/lib/edit-project.ts; timeline saved in test_videos.edit; music under media/music/. Operator said he'll now list Studio problems and editor changes himself — wait for his list, don't add features unasked.

**How to apply:** build in this order, one step at a time, deploy each; related [[hub-deploy-vercel-cli]], [[editing-capcut-web-drive]], [[concept-plan-format]].


**2026-11-27 later:** operator had the Video Studio (and its Edit mode) REMOVED in Hub v5.6.0 ("isn't really working, maybe later"). DB tables/columns (video_shots, test_videos.format/scope/inspiration/edit) kept. Don't rebuild a Studio unless asked. Kept from that work: own confirm dialog (ask/tell in components/ui/confirm.tsx, never browser confirm), multi-select delete in clips/images, folding product sections.
Update 2026-11-27 (v5.7.0): Product kit REMOVED by operator (clips get proper tags instead; kit_slot DB columns kept, no UI/MCP). Concepts back to cards (5 per row + arrows). Test box (Testing since/Winner/Retest/Kill) removed from product page. Videos have a `title` column ("Untitled") instead of the concept picker. Clapperboard button in each video row → /editor/hub?video=<id> = OpenCut-classic fork (separate Vercel project, served via Hub rewrite /editor/*); Hub API /api/editor/video/<id> gives title + picked clips as signed links. Editor gets TikTok caption preset + only 4 transitions (zoom in/out, fade, slide).
Editor shipped as Hub v5.7.1 (2026-11-27): repo ~/Desktop/Organic Hub Editor, Vercel project organic-hub-editor (deploy from that folder with `vercel deploy --prod --yes`), Hub rewrite in next.config.ts. Projects live in each browser's IndexedDB (not shared between computers). Verified live with video #272.
