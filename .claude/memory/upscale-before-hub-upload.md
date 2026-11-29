---
name: upscale-before-hub-upload
description: "Clips get Topaz-upscaled to 1080x1920 BEFORE uploading to the Hub, never after"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6805ec78-5976-4d29-aedf-8d5f27490ef9
  modified: 2026-11-22T10:06:44.991Z
---

Upscale each clip first (Topaz, see [[topaz-cli-upscale]]), then upload the upscaled clip to the Hub. Operator, 2026-11-22.

**Why:** the planned in-Hub editor (CapCut-style page) should work with 1080p clips so captions export sharp and no upscale step is needed after editing. Operator will decide the background/automatic upscale setup later — don't build it unasked.

**How to apply:** in hub-upload-clips flow, run the Topaz upscale on each clip before `start_upload`; don't propose auto-upscale pipelines until the operator brings it up.

**Always, without asking (operator 2026-11-28):** every finished generated clip gets upscaled + uploaded to the Hub right away, even ones I think are flawed. Report the flaws in chat; the operator deletes in the Hub what they don't like. Don't ask "should I upload?". Exception: only when the operator has already said a specific clip is wrong.
