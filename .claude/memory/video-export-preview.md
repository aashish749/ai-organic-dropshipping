---
name: video-export-preview
description: "Every video Claude exports for the operator needs a \"(preview)\" copy with Opus audio so it plays with sound inside VS Code"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 05d97502-7c5f-4099-b9c9-1e9c2f7c214e
  modified: 2026-11-15T11:52:12.696Z
---

Operator watches videos in VS Code's built-in preview, which can't play AAC audio (warning banner). They want to always hear sound there.

**Rule:** whenever Claude exports/stitches a video with audio, also make `<name> (preview).mp4` with Opus audio (`ffmpeg -i in.mp4 -c:v copy -c:a libopus -b:a 128k out.mp4`). Keep the normal AAC file as the one for Instagram/TikTok upload (they expect AAC).

**Why:** set 2026-11-15 after the AAC warning on the Bible reel. VS Code itself can't be fixed.
**How to apply:** applies to every final/exported video, not raw Higgsfield downloads unless the operator asks. See [[higgsfield-gen-rules]].
