---
name: seedance-480p-low-bitrate
description: Seedance 2.5 at 480p looks far worse than Wan 3.0 480p (half the bitrate, 24fps); use 720p for Seedance; it also misspeaks short dialogue words
metadata:
  type: project
---

Tested 2026-12-02 on the nun boardwalk hook (Hub clips 142 Wan 480p, 145 Seedance 480p, 147 Seedance 720p, 146 Wan from 2K frames).
- Seedance 2.5 480p file = ~1.5 Mbps @ 24fps vs Wan 3.0 480p ~3.1 Mbps @ 30fps -> operator: "night and day", very soft. Seedance 720p = 2.2 Mbps, sharper than Wan 480p, but costs 42 credits for 6s (Wan 480p 4.5, Seedance 480p 18).
- Seedance said "grandpa" instead of "grandma" twice, even with "the word is GRANDMA, never grandpa" in the prompt. Wan said it right both times.
- Seedance's voice is quieter (~-27 dB mean vs Wan ~-15 dB).

**Why:** the operator thought Seedance used to look similar to Wan; the gap is the 480p encode, not the model's motion (Seedance motion was good).
**How to apply:** never run Seedance at 480p; 720p minimum. For spoken lines, prefer Wan, or check the word by ear/Whisper. Related: [[higgsfield-gen-rules]]

**1080p test 2026-12-05 (Hobby Lobby hook, clip 247 vs 246/248):** Seedance 2.5 omni_reference 5s costs 15 credits at 480p vs 80 at 1080p (1080p earns 50% Seedance cashback; cashback pays later Seedance jobs). Native 1080p keeps box/poster/Bible text sharp and readable; 480p + Topaz turns that text to mush. Same motion either way. Use 1080p only when readable text matters and the operator approves the cost.

**Bitrate test 2026-12-07 (kiss clip, same frames img 700→699, 5s 480p):** Higgsfield Seedance `bitrate_mode` standard (default) = 0.87 Mbps 24fps, soft (clip 351). `bitrate_mode: "high"` = 3.0 Mbps, same 15 credits, clearly sharper (clip 355). Dreamina Seedance 2.5 480p = 7.1 Mbps 60fps, sharpest, kiss timing closer to prompt, but 85 Dreamina credits (clip 356). Wan 3.0 480p on Higgsfield now 4–18 Mbps (was ~3 on 2 Dec). **How to apply:** every Higgsfield Seedance job gets `bitrate_mode: "high"` (free). Dreamina only if operator picks it for quality.
