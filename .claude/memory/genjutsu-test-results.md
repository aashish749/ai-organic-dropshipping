---
name: genjutsu-test-results
description: "Genjutsu normal vs Lite results (2026-11-25) + competitor captions get baked into Genjutsu output unless removed from the source video first"
metadata:
  type: project
---

First normal-vs-Lite test (2026-11-25, Bible light #248/#249, 480p where possible):
- Motion Transfer (#248, 5s): normal (15 cr) won. It copied the "cover eyes, lift off" move but changed the girl into a boy-ish toddler. Lite (5 cr) carried the competitor's caption + watermark into the output and didn't cover the eyes.
- Object Swap (#249, 6s): Lite (12 cr, 720p min) won with no caption. Normal (18 cr, 480p) kept the competitor's "Do not show this to Christians" caption burned in.
- Both kept the source's last cut (competitor's wall cross) → cut the source clip BEFORE the competitor's next shot.
- Genjutsu outputs come back with NO audio track.

**Rule:** before giving a competitor clip to Genjutsu, mute it AND trim it to end before the next cut. Do NOT touch the captions yourself (no blur/delogo/crop, see [[never-remove-captions-from-source]]); say in the prompt to remove the captions. Captions are never allowed in our clips.
**Test 2026-11-26 (#247, clip 53 → granny + Holy Bible swap, 480p):** Wan 3.0 with `video_references` (muted source) + 2 `image_references` (9 credits for 6s = 1.5/s) BEAT Genjutsu Object Swap (18 cr). Wan: exact face + exact Bible cover, same motion/cut, removed caption leftovers. Genjutsu: copied the ffmpeg delogo smear strip, changed gift paper, put the Bible inside the gift early. → For person/object swaps in a competitor clip, try Wan 3.0 video-reference first. My delogo smear is what ruined the Genjutsu one: never edit captions out myself again.
Related: [[clip-generation-method]], [[credit-tracking]]

**Test 2026-11-28 (#288 pillow-stack hook, 4s 480p), NOT a rule:** video-ref prompts put the pillows on her back until placement was spelled out. Start-frame-only tries (clips 66 Seedance, 67 Wan) were rejected by the operator (pillows slide before she rests on them, low quality); operator found the earlier Seedance 2.5 video-ref one (clip 64) better. Video-ref vs start-frame is still undecided; keep testing, don't pick a default.
