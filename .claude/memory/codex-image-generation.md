---
name: codex-image-generation
description: Images are generated with Codex CLI (ChatGPT Plus) via workflow/codex-image.sh first; Higgsfield gpt_image_2_6 only as fallback
metadata:
  node_type: memory
  type: project
  originSessionId: 6c898a28-5626-49aa-b33b-690c5bb64cf9
  modified: 2026-11-30T14:49:18.085Z
---

Since 2026-11-30 every image goes through Codex first: `workflow/codex-image.sh <out.png> "<prompt>" [refs...]`.
Codex CLI installed via `brew install --cask codex` (npm global needs sudo, don't use), logged in with the operator's ChatGPT Plus account.
Tested: ~45s per image, 3 in parallel also ~45s total, output 941x1672, reference images (-i) are followed closely (crystal ball engraving + cat matched).
Built-in tool has no size/quality control (that needs an OpenAI API key = paid, not set up).

**Why:** operator has ChatGPT Plus ($20) and wants to save Higgsfield credits and skip the browser.
**How to apply:** use the script; on failure (usage limit / logged out) fall back to Higgsfield gpt_image_2_6 2k high and tell the operator. Codex images: no log_credits, Hub model = "codex gpt-image (chatgpt plus)". Plus quota is unpublished (~few dozen/day for Codex), so if limit errors show up, report the reset time. ALWAYS run all images at once in the background (operator 2026-12-04); see [[one-image-at-a-time]] for checking and [[product-photo-references]].
