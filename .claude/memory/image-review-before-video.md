---
name: image-review-before-video
description: "After generating a start frame/image, show it to the operator and WAIT for their OK before making clips from it"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 70daf680-ce72-4875-974f-8c3f885dd5d5
  modified: 2026-12-01T12:42:42.845Z
---

After I generate an image (start frame, end frame, reference), I stop, show it, and ask the operator to review it. Only after they OK it do I generate videos from it. This holds until the operator says I can judge it myself.

**Why:** 2026-12-01, #338 dog hook: I generated img 110 and went straight to two video gens without asking. The operator wants to approve images first.

**How to apply:** generate → check → upload to the Hub Images section (still automatic) → show the image in the chat → ask "OK to make the clip?" → wait. Show it in the Hub chat with a line on its own: `![img N](/media/images/<product_id>/<sha256>.png)` (the url finish_upload/start_upload returned). Hub v5.24.0 renders it as a picture, only in that chat. See [[one-image-at-a-time]].
