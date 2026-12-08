---
name: codex-images-self-upload
description: "workflow/codex-image.sh runs Codex in a temp folder outside the repo (no AGENTS.md) and returns the moment the PNG is saved; I upload each image myself right after"
metadata:
  type: project
---

Until 2026-12-08, codex-image.sh ran Codex inside the repo, so Codex read AGENTS.md and kept working after saving the image (uploading it to the Hub itself, without video_id). The script waited for Codex to exit, which made uploads lag minutes behind the finished files (#wood-slice text batch: 33 files done, 13 uploaded).

Fix (2026-12-08): the script runs Codex with `-C` an empty `/tmp/codex-image.XXXX` folder, watches for the PNG, kills Codex once the file is complete (size stable + sips reads it), then moves it to the target path. Test: ~35s per image.

**Why:** operator wants every image in the Hub the moment it's done.
**How to apply:** per-image worker = codex-image.sh then upload right away (workflow/hub_upload.py; it now sends image/jpeg for .jpg). Codex no longer self-uploads, but still check start_upload's "Already uploaded" for older files. Related: [[codex-image-generation]], [[hub-media-references]].
