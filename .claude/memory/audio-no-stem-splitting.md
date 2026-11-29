---
name: audio-no-stem-splitting
description: Never split/separate audio stems (voice vs music) on generated clips; mute reference videos before giving them to the model and put dialogue as text in the prompt
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1e4bf70d-4483-4b39-8175-a4d7ffb2ed2c
  modified: 2026-11-25T21:45:57.866Z
---

Operator (2026-11-25): splitting voice from music ourselves "really sucks, never ever try that".

Approved way: mute any reference/driving video before giving it to the model, write the exact spoken line in the prompt, and add "no background music, no soundtrack". Natural action sounds (box/paper opening, page turns, ambience) are WANTED: never mute them and never generate clips silent just to avoid music. Only trending/background music is banned. Music is added in CapCut.

**Why:** stem separation gave bad results; music baked into clips can't be cleanly removed.
**How to apply:** every Higgsfield clip with sound. Related: [[higgsfield-gen-rules]]
