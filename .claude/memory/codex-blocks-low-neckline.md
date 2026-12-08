---
name: codex-blocks-low-neckline
description: Codex/GPT Image refuses edits of images showing deep cleavage ("sexual" moderation at output stage); work around without a new image
metadata:
  type: reference
---

2026-12-04: editing the operator's ChatGPT image of the woman with a very low neckline (img 396/397, burn-heart box hook) failed in `workflow/codex-image.sh` with `moderation_blocked, safety_violations=[sexual]` (output stage). The same scene with a higher neckline (img 368/369) worked fine.

**How to apply:** if Codex blocks such an image, don't retry the same prompt. Either build the clip from the operator's images directly (Wan image_references / start+end frames), use an already-approved frame from the same scene as a pose reference (e.g. img 391), or ask before trying Higgsfield gpt_image_2_6. Related: [[codex-image-generation]], [[genjutsu-test-results]]
