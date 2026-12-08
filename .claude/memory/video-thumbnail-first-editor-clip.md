---
name: video-thumbnail-first-editor-clip
description: "Video row thumbnail = first clip on the editor timeline, never the concept's picture (operator hates seeing it)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c3f6eda8-8a33-469e-a3f5-9729310ef117
  modified: 2026-12-07T02:08:12.924Z
---

A video's thumbnail in the Hub must always be the first clip on its editor timeline. The concept's thumbnail should never show on a video. Fallback order: a thumbnail someone set by hand → first editor clip → finished video → any Hub clip in the editor media → first picked clip → concept picture only if the video has none of these. Changed in commit aae39c1 (autoFrame in src/lib/ops.ts plus video-row.tsx).

**Why:** the operator said the concept thumbnail on videos "irritates me".

**How to apply:** never bring back concept-thumbnail priority on video cards (rows, schedule, pickers) when changing the Hub UI.
