---
name: wan-gaze-to-camera-fix
description: Wan 3.0 turns side characters to face the camera mid-clip; fix with a head-angle LOCK block in the prompt, not a new start frame
metadata:
  type: feedback
---

Wan 3.0 start+end clips: a bystander character (nun in clip 142/231) turned her face to the camera right after the start frame, which looks fake. Operator: keep the start frame as is (a new image makes it worse), fix it in the PROMPT.

**Why:** 2026-12-05, clip 231 → fixed as clip 232. Try 1 ("smiles toward the boy") still faced camera at 0.75–1.5s. Try 2 worked.

**How to apply:** for any person who reacts to others, add a "<NAME>'S HEAD (most important)" block: head angle from start image LOCKED, turned toward <side of frame>, three-quarter profile, never rotates to the camera, only tilts up/down toward <who>. Repeat "face stays turned to the left/right side of the frame" in every timeline beat, avoid "smiles toward X" wording, and add negatives "X looking at the camera, X facing forward, eye contact with the viewer". Check with a 4fps face crop before uploading. Related: [[higgsfield-gen-rules]], [[start-end-frame-same-outline]]
