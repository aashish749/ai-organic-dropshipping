---
name: clip-generation-method
description: "Per clip choose 1 start image, start+end images, or Higgsfield Genjutsu (motion transfer / object replacement); start image = competitor's first frame of the shot; always flag Genjutsu options"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bff5ea2e-3418-46b7-af9a-d3d9d444ae3f
  modified: 2026-11-24T09:25:54.545Z
---

Operator, 2026-11-24, after the #231 dog-mask hooks started with the prop ALREADY in the dog's mouth (the competitor starts with nothing on the mouth: the dog looks around and side-eyes, then the hand brings the prop in):

1. **Start image = the competitor shot's FIRST frame state** (before the action). Check the frame grid before writing the image prompt.
2. **Per clip, pick the method. Not every clip needs two frames.**
   - **One start image + prompt:** short or simple clips (about 2s, small motion, nothing changes state). Example: #235 coffee-shop line, vet receptionist laughing.
   - **Start + end image** (Wan 3.0 `start_image` + `end_image`): only when something changes during the shot (goes on or off, gets revealed, transforms) and one image + prompt won't land it. Examples: mask going onto the dog, prop pushed into the mouth.
   - **Genjutsu (Higgsfield, `generate_video`):** `hf_mult_motion_control` copies the exact motion and camera of a driving video (e.g. the competitor's clip) onto our reference images. `hf_mult_replace_object` swaps an object or character in a source video for our product or dog. The operator says it gives better results. **ALWAYS tell the operator which clips could use Genjutsu** (when we want a competitor shot's exact motion, or their footage with our product swapped in). Read `get_preset_instructions('/genjutsu')` and price it first.
3. In every clip plan, state the method per clip: "start = …, end = …" or "1 image" or "Genjutsu (driving video X, Ys–Zs)".

**Why:** a start image showing the middle or end of the action kills the hook's build-up, and wasted gens cost credits.
**How to apply:** every clip plan or brief. Related: [[concept-plan-format]], [[higgsfield-gen-rules]], [[shot-breakdown-from-frames]]
