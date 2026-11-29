---
name: hub-redo-requests
description: "Hub v4.2.0 'Not right · Redo' sends 'REDO img N' chat messages with the operator's own prompt + references: run them word for word, one image"
metadata:
  type: feedback
---

Operator (2026-11-26) wants to fix bad images themselves: Hub v4.2.0 adds 👎 "Not right · Redo" on every image (dialog + card). It opens a new Claude chat with a message starting `REDO img N (...)`, a `PROMPT: """…"""` block and the reference images attached in order.

**How to apply:** run it EXACTLY: same prompt text, same references in the same order, gpt_image_2_6 · 2k · high · 9:16, ONE image. No rewriting, no extra refs. Then log_credits, upload to Hub Images (same product + video_id, name "<old name> (redo)", the exact prompt, model, references) and reply with the new img number. Don't delete the old image. Also new in v4.2.0: Reply quotes in chat (`> …` = the message they mean), and pages auto-refresh on Hub changes (no need to tell them to reload). Related: [[one-image-at-a-time]], [[hub-media-references]]
