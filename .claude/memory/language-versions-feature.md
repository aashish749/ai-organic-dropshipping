---
name: language-versions-feature
description: "Hub v5.31.0 (2026-12-03) EN/DE/FR language versions per video; next = auto-posting (IG/FB both linked + separate modes), TikTok manual for now"
metadata:
  node_type: memory
  type: project
  originSessionId: 13b27910-f650-4e86-ab5d-ebc5a99b2a4f
  modified: 2026-12-03T10:37:39.846Z
---

Shipped 2026-12-03 (Hub v5.31.0 + editor): each video = main EN timeline + DE/FR versions (table video_versions, own timeline each, element ids shared with EN). Translate/Update via EN·DE·FR tags on video rows, the editor's "EN ▾" menu, or MCP `translate_video` (get/edit_timeline take `lang`). Update keeps hand edits; captions changed in both = conflicts. Languages list = src/lib/languages.ts (one line per country). ; one click on a dashed tag = translate ALL missing languages, nothing opens (operator's wish).

Since v5.33.0 (2026-12-03) NO API: a Translate click creates a translate_jobs row + a hidden claude_chats chat (model opus) for the CLICKER's own connected Claude Code; it calls get_translation_job (whole-video frames every 0.5s ≤40 + captions + product + rules) then save_translations; UI polls GET ?job=. Not connected = error message. Measured 23s for one language. Operator chose this over the API on purpose (no API cost); don't switch back to the API unasked.

Not done yet: "Export all languages" (export is per language for now), post text per language (planned with posting). Editor repo (~/Developer/organic-hub-editor) pushes to github.com/aashish749/video-editor (branch master) since 2026-12-03; push after every editor change.

Next step agreed: posting feature — IG+FB with BOTH options (linked FB↔IG via Facebook Login, and separate: Instagram Login + Facebook Pages), dev-mode/testers (no business registration available), TikTok manual for now. Related: [[never-link-instagram-to-facebook]], [[eu-expansion-caption-research]], [[production-system-plan]]


**2026-12-04 (v5.40.0):** IT + ES added to LANGUAGES (5 total). Video rows show ONE compact language button ("EN +2") with a menu instead of a chip per language (operator found the chips cluttered).
