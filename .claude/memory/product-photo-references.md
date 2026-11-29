---
name: product-photo-references
description: "Whenever the product appears in an image/clip, GIVE the real product photos from the Hub product Details as references (never describe the product in text only); missing photos = stop and tell the operator"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2428c658-d03c-4c4c-ac5a-2edbb9120a2f
  modified: 2026-11-26T06:58:18.126Z
---

Operator (2026-11-26), after finding clip 47 (Bible light) was made from a start image that had NO product photo, only a text description of the light:

- Whenever our product appears (start/end frames, any image, any clip input), attach the REAL product photos as reference images. Never rely on describing the product in the prompt.
- Source = the Hub product **Details** photos (`get_product` → full-quality links, each with the operator's description of what the photo shows). The operator keeps there: clean white-background product photos + a few in-use photos showing how it's used. Read the descriptions to pick the right ones.
- Photo notes: written by the operator on Details, or by me with `set_photo_notes` (Hub v3.19.0, 2026-11-26). Photos under 1000px get a red "Low quality" badge: tell the operator to replace them before relying on them.
- Other generated images (Hub img N) can be extra references, but the Details photos are the source of truth for how the product looks and is used.
- If Details doesn't have the photos needed to show the product clearly (e.g. no in-use photo for how it's held/placed), STOP and tell the operator what's missing. Don't generate around it.
- Wan 3.0 takes only start/end images: so the product must already be correct IN the start (or end) frame, made with the Details photos as references. If the product appears mid-clip, make an end frame with it.
- Record every reference in `finish_upload` references ([[hub-media-references]]).

**Why:** text-only product descriptions produced wrong-looking products and wasted credits.
**How to apply:** every generation that shows the product. Related: [[bible-light-product-usage]], [[clip-generation-method]]
