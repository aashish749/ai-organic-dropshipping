---
name: operator-review-flow-images
description: Operator reviews images by naming only the bad ones (unmentioned = OK); upload each image to the Hub the moment it finishes so they can stop me early
metadata:
  type: feedback
---

2026-12-06 (wood slice): operator names only the images with problems; any image not mentioned is approved and I may use it. Never delete rejected images unless asked. Don't make several avatar options. Pick one and go.
Operator also wants every image uploaded the moment it's ready (not after the whole batch), so they can watch the Hub Images section and stop me before I repeat a mistake.

**How to apply:** run Codex batches with workflow/codex-batch-to-hub-example.py pattern (threads: codex-image.sh -> workflow/hub_upload.py upload right after each image). Always state real product dimensions in prompts; ask for them if unknown. Related: [[image-review-before-video]], [[one-image-at-a-time]], [[wood-slice-avatar-showcase]].
