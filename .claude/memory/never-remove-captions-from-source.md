---
name: never-remove-captions-from-source
description: "NEVER edit captions out of a competitor/reference video or image myself (no blur, delogo, crop); send it as is and tell the model in the prompt to remove the captions"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d8fe588c-5b22-4bcc-92db-b5332a5f3890
  modified: 2026-11-26T10:21:55.703Z
---

Operator, 2026-11-26 (very angry): never remove captions from a source video or image myself again. No ffmpeg blur, delogo, crop or masking. Upload the competitor clip/screenshot AS IS, and write in the prompt: "Remove the on-screen caption/text from the source; output has no captions, no text overlays, no watermark." The model cleans it itself.

**Why:** my delogo on clip 53 (#247) left a smeared strip, Genjutsu copied it into clip 55 and the output looked bad. The operator couldn't work out why the result was so poor.
**How to apply:** every Genjutsu / Wan video-reference / image-reference input. Muting the audio and trimming at cuts are still fine; only the captions stay untouched. Overrides the older "remove burned-in captions" line in [[genjutsu-test-results]]. Related: [[higgsfield-gen-rules]]
