---
name: no-transitions-by-default
description: "Hub editor timelines: hard cuts only; add transitions only when strictly necessary"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0d8ba7e2-6031-4b72-b222-cfc57bfaa63d
  modified: 2026-11-30T17:52:42.420Z
---

When building or editing video timelines (edit_timeline, CapCut drafts), use plain hard cuts. Don't add transitions (slide, zoom, fade) unless one is strictly necessary. If a timeline I touch already has one I didn't need, point it out or remove it.

**Why:** operator said so on 2026-11-30 after seeing slide-left transitions on #314/#317/#323.
**How to apply:** default `transition` = none; only add one when a cut is visibly broken without it, and say why. Related: [[hub-editor-timeline-tools]].
