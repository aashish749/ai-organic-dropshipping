---
name: show-images-in-chat
description: "Every generated image must also be shown inline in the Hub chat reply — use the SHORT /media/images/... path on its own line, never the full blob URL"
metadata:
  node_type: memory
  type: feedback
  originSessionId: aa40ab8d-80db-4c91-be98-7e4b284bb5d9
  modified: 2026-12-01T13:51:13.350Z
---

After generating + uploading an image, show it in the chat reply as its own line:
`![img 114](/media/images/<product_id>/<sha>.png)` — the short `url` that start_upload returns (or the get_media url cut down to its `/media/...` path, no `https://…blob…` and no `?query`). Hub v5.24.0 renders only lines matching `^![..](/media/...)$` as a picture (click = full size). Full blob URLs show as plain links.

**Why:** 2026-12-01, img 114–117 (#338): operator wants every generated image visible in the chat. I first pasted full signed blob URLs, which the Hub doesn't render.

**2026-12-07 mistake:** I put the image lines inside bullet points and several on one line (`- Overhead pile: ![img 583](...) ![img 584](...)`). The Hub showed raw text. The line must be ONLY the image: no bullet, no label, no second image. Put the label on the line above.

**How to apply:** one image line per generated image, with the "img N" number in the alt text, plain text around it. Related: [[image-review-before-video]], [[codex-image-generation]].
