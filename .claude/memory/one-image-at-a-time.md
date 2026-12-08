---
name: one-image-at-a-time
description: "Codex images: ALWAYS generate all variations simultaneously (background jobs + wait); one-by-one only for paid Higgsfield gens"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 09d18a2c-a130-411d-a7e2-b5f612645f3b
  modified: 2026-12-04T21:22:42.024Z
---

**Current rule (2026-12-04, operator: "always generate simultaneously using Codex so we won't waste time"):** every Codex image job runs at the same time: all variations / all shots launched as background `workflow/codex-image.sh ... &`, then `wait`. Only chain when an image needs another one as reference (e.g. owner photo first, then frames that use it: two waves, each wave parallel).

**Why:** Codex is free (ChatGPT Plus), ~45s whether 1 or 5 run; waiting one by one wastes the operator's time.

**How to apply:** still check every result before uploading (see [[bible-light-product-usage]] checklist etc.) and redo only the bad ones. The old one-at-a-time rule (2026-11-26, "you ruin all of them and waste my credits") now applies only to paid Higgsfield generations (clips, gpt_image_2_6 fallback). Never wait with `pgrep -f <name>` (matches itself and hangs); wait on the background jobs. See [[codex-image-generation]].
