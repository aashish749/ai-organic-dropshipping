---
name: video-marks-variations
description: Hub video rows — Winner/Iterate mark (test_videos.mark), Create variation moves family to bottom, drag variation out = own video; operator wants it minimalist
metadata:
  type: project
---

Shipped 2026-12-06 (operator request). `test_videos.mark` = winner | iterate | null (migration 0064). UI: "…" menu → Winner / Iterate; marked row = small trophy/repeat icon after #id + thin coloured left edge, not faded when posted; click icon = remove. MCP update_video takes `mark` (winner/iterate/none), list_videos returns it.
Create variation → the whole family (top video + variations) moves to the END of the product list so editors see new work (operator's problem: variation of video #10 stayed in the middle).
Variation → own video: drag a nested row left (>40px) or to another spot ("own video" label on the drop line), or "…" → "Make it its own video" (moveVideo detach=true clears variationOf).
**Why:** operator wants it very minimalist, no clutter. **How to apply:** keep marks quiet; don't add badges/columns unasked.
Also (2026-12-06): "Move to bottom" in the row ⋯ menu (moveToBottom = whole family to the end, switches view to Custom). Order toggle "Posted · Custom" in the Videos header (video-order.tsx, localStorage per browser, default Posted). Posted = by postedAt (NOT created), unposted after in custom order; drag only in Custom view.
