---
name: start-end-frame-same-outline
description: Wan 3.0 start+end frame clips ghost/crossfade when an object's outline differs between the two frames; keep shapes identical
metadata:
  type: feedback
---

Wan 3.0 start+end frame gens dissolve (crossfade, see-through lid) when an object changes size/shape/position between start and end frame. Seen 2026-12-02 on #359 unboxing: closed box landscape in start, portrait in end → lid ghosted 1.9-2.4s. Fixed by making the end frame from the START frame ("box stays exactly where it is, same outline") → clean (Hub clip 171).

**Why:** a ghosting frame looks obviously AI and the operator rejects it.
**How to apply:** make end frames by editing the chosen start frame (attach it as image 1), and say the unchanged objects keep the exact same outline and position. After each gen, check the motion part at 8–10 fps for transparency/doubles. Related: [[keyframes-one-clip]].
