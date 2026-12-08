---
name: showcase-clips
description: "Showcase clips (v5.48.0) = base product clips made once (unboxing, setup, in use) and reused; clips.showcase flag; use them first when planning bodies"
metadata:
  node_type: memory
  type: project
  originSessionId: 14d6090d-42b6-4841-b03b-28bb54b95c53
  modified: 2026-12-06T20:03:18.208Z
---

Since v5.48.0 (2026-12-06) clips have a `showcase` flag (clips.showcase). Showcase = base product footage made once per product (unboxing, take out, setup/turn on, close-up in use) and reused in many videos. Hub Clips: ☆ under a clip marks it; "Showcase" button next to All/Hooks/Body puts showcase clips on top, divider, then the rest. get_media clip returns `showcase`.

**Why:** operator wants base clips made once at the start of a product and reused, without UI clutter. Operator rejected a fixed per-product checklist idea implicitly (old product kit was removed in v5.7.0) — don't rebuild a kit.
**How to apply:** when planning/briefing a video, reuse showcase clips for body shots first, only propose new gens for gaps. When I generate base product clips for a new product, mark them showcase (no MCP setter yet — ask/operator stars them, or add a tool if needed).
