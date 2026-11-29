---
name: hub-media-references
description: Every Hub clip/image upload must carry prompt + model + references (img N / clip N / competitor link+seconds); reference images must be in the Hub first; deleted images stay as hidden references
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2428c658-d03c-4c4c-ac5a-2edbb9120a2f
  modified: 2026-11-26T07:48:57.754Z
---

Operator (2026-11-25) wants to click any clip or image in the Hub and see the model, the exact prompt and EVERY reference given to the model. Built in Hub v3.18.0.

- `finish_upload` (clip AND image) takes `prompt`, `model` (+ settings, e.g. "wan3_0 · 480p · Topaz upscale 1080x1920") and `references`: `{kind:"image", image_id, role:"start frame"}`, `{kind:"clip", clip_id}`, `{kind:"video", url, label, seconds, role:"Genjutsu driving video"}`.
- Product Details photo as reference: `{kind:"photo", photo:N, role}` (N = number in get_product). NEVER write references only as text in the prompt (operator was angry 2026-11-26: img 54–60 showed "References (0)").
- If finish_upload says "WARNING: no references saved", fix it right away with set_media_info.
- Old refs can be recovered from Higgsfield: each job's `params.medias` lists the exact inputs (image_job / media_input); match outputs to Hub images by sha256.
- A local reference image (product photo, ChatGPT image…) gets uploaded to the Hub Images first (no video_id), then referenced by its img id. Otherwise there's no thumbnail.
- Fix or fill in old ones with `set_media_info` (needs a Claude Code restart to appear after 2026-11-25).
- Chat "+ → From the Hub" (v3.20.0): picked images/product photos arrive as real images; picked clips/finals arrive as "[From the Hub: clip 47 …]": open them with `get_media` (kind, id).
- Deleting an image that something references only hides it (`deleted_at`). The file is kept and shown as "deleted image" on those clips. `start_upload` says when an image was deleted: never reuse it ([[hub-clips-source-of-truth]]).

**Why:** the team must be able to see and redo exactly how each clip was made.
**How to apply:** every Hub upload of a generated clip or image. Related: [[hub-clip-numbers]], [[credit-tracking]]
