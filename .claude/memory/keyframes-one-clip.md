---
name: keyframes-one-clip
description: "Several keyframe images for one shot → ONE Wan 3.0 clip with all of them as image_references at the shot's real length; never chain start→end segments"
metadata:
  node_type: memory
  type: feedback
  originSessionId: df0b84b5-cfe9-4eb7-b86b-b08f5f644f81
  modified: 2026-11-30T12:42:50.126Z
---

Operator, 2026-11-30 (angry): when given several keyframes (start, middle, end) for one shot, put ALL of them as `image_references` in ONE Wan 3.0 generation, with the duration of the original shot (e.g. 3s), plus a detailed motion + set prompt and no reference video. Never split it into chained start→end segments (1→2, 2→3, 3→4).

**Why:** chaining made a ~3–4s shot into 3×2s = 6s, wasted credits, and the joins start badly and look glitchy, so the parts were unusable (clips 93–95, rejected). Wan 3.0 handles several reference images in one clip fine.
**How to apply:** one gen, real shot length, all keyframes as image_references in order, and say in the prompt which image is the start / middle / end. When the operator says "Wan" / "Alibaba" + any version number by voice, it means Wan 3.0 (`wan3_0`), see [[voice-model-names]]. Related: [[genjutsu-test-results]], [[higgsfield-gen-rules]]
