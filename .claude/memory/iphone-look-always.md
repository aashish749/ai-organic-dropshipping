---
name: iphone-look-always
description: "Every image + clip prompt must look like amateur iPhone footage, never studio; always use workflow/universal-prompt.md STYLE/LOCK/NEGATIVES"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 70daf680-ce72-4875-974f-8c3f885dd5d5
  modified: 2026-12-01T13:30:27.514Z
---

Every generated image (start/end frames) and every clip must look like an ordinary person filmed it on an iPhone, never studio-polished. For clips, paste the STYLE + LOCK + NEGATIVES block from `workflow/universal-prompt.md` unchanged at the end of the prompt and avoid its banned words. Image prompts get the same idea: "candid iPhone photo, ordinary room light, everything sharp, slight phone noise, no bokeh, no cinematic or studio lighting, no color grading".

**Why:** 2026-12-01, #338 dog hooks (clips 123, 128): the operator liked the action but said they look "properly shot in a studio". My prompts skipped universal-prompt.md, and the start frames (dusk glow, lamp, perfect framing) were already polished, so the clips inherited that look.

**How to apply:** the look is set mostly by the START IMAGE. Fix it there first (phone-photo prompt, messier real room, flatter light), then add the universal STYLE block to the video prompt. Related: [[image-review-before-video]], [[codex-image-generation]].
