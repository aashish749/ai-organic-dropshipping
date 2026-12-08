---
name: hub-editor-timeline-tools
description: Hub video editor = OpenCut fork at /editor (repo ~/Developer/organic-hub-editor); I edit a video's timeline via get_timeline / edit_timeline MCP tools (v5.20), not Playwright
metadata:
  type: project
---

Since v5.7.1 (2026-11-27) the Hub has a full editor: our OpenCut fork at organichub.agency/editor (opens via `/editor/hub?video=N`, repo ~/Developer/organic-hub-editor, own Vercel project). Timelines are saved in `test_videos.editor_project` (shared, last save wins). The operator uses it now instead of CapCut for many videos.

2026-11-30 (v5.20.0): operator asked me to be able to edit videos myself → built MCP tools `get_timeline` + `edit_timeline` (code: organic-hub src/lib/editor-timeline.ts). Captions use the editor's TikTok caption preset; clips by clip number with from/to trim, speed, mute; transitions; shared music; remove. Writing sets editor_saved_at = now, so the editor pulls it on next open.

**Why:** operator: driving the editor through Playwright "doesn't make sense".
**How to apply:** "add captions / put clip X first / cut at 2.5s on #N" → get_timeline, then edit_timeline (pick captions with the hub-captions skill). Tell them to reload the editor if it was open (their next autosave would overwrite mine). Ticks = 120,000/s; project version 31 (bump PROJECT_VERSION in editor-timeline.ts if the editor's CURRENT_PROJECT_VERSION changes). Testing on a teammate's real video was blocked by the auto-mode classifier, so test on a video with no timeline and reset it after. Related: [[editing-capcut-web-drive]].
