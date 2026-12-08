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

**Test 2026-11-30 (Crystal ball photo, clip 91 → 92 fix):** Wan 3.0 video-ref + image refs swapped the dog photo for the cat fine, but IGNORED the new base engraving ("Miss you baby"); it copied the source text "Gracias por tanto". Chained start+end gens (1→2, 2→3, 3→4, 2s each) kept the text right but the operator REJECTED them (glitchy joins, 6s instead of ~3s, wasted credits). Correct way: all keyframes as image_references in ONE gen, see [[keyframes-one-clip]]. Wan 3.0 takes only start+end, no multi-keyframe; start_image can't be combined with reference media.

**Test 2026-11-30 (crystal ball scissors-cut hook, video ref + img 87 + img 93, 6s 480p):** Wan 3.0 (clip 97, 9 cr) was REJECTED by the operator: the scissors cut through the cat's face/eyes. Seedance 2.5 omni_reference (clip 98, 18 cr) cut cleanly around the face and looked much better, but it ignored the 2nd image (wall frame kept the competitor's couple). Operator asked for Seedance 2.5 here; voice "SDXL 2.5 Poetic Mix" = Seedance 2.5 (omni reference).
→ FIX that worked (clip 99, 18 cr): make START + END frames with Codex by editing the competitor's own first/last frames (swap the photos in), then Seedance 2.5 omni_reference with start_image + end_image + the muted competitor video as video_references. Both photos stayed right in every frame and the motion stayed 1:1. Use this when loose image_references get ignored.

**Test 2026-11-30 (Bible light clip 111 → clip 114, recolor black round display to white):** an earlier Wan 3.0 video-ref try REMOVED the circle instead of recoloring it. What worked: Codex-edit the first frame (img 101, circle white + "do NOT remove the circle") → Seedance 2.5 `mode: video_edit`, 480p, muted source clip as video_references + that image as image_references (20 cr for 5.5s). Motion 1:1, circle white in every frame. → For small detail fixes on an existing clip, use Seedance 2.5 video_edit first.

**Test 2026-11-30 (Bible light nun store-discovery hook, clip 115):** Wan 3.0 with 4 keyframes (img 100/102/103/104) + the competitor video (muted, 0–4.2s) as video_reference COPIED the competitor's burned-in caption (garbled text, first 2.5s) even with "no captions" in the prompt → rejected. Redo with the 4 keyframes only (motion written in the prompt: walk, gasp+point ~1s, whip-pan to display ~2s, grab ~3s) came out clean, same motion, dialogue spoken (7.5 cr, 5s 480p). → When a captioned competitor video would be the video_reference and good keyframes exist, skip the video ref.
**Same day, operator feedback on clip 116 (one 5s gen from 4 keyframes):** first half fine, but after the whip-pan she points FAR away and then is suddenly right at the shelf (space didn't add up), and the line came too late. Operator: split such multi-beat hooks into short separate shots (2–3s) with hard cuts, or use a video ref. Done as: shot 1 (clip 117, Wan start+end img 100→102, 3s, nun line inside), shot 2 (clip 118 = clip 116 1.9–2.75s shelf reveal), shot 3 (clip 119, Wan refs img 103+107, 3s grab, opens close on hands). → For multi-location hooks: one gen per shot, cuts hide distance jumps.

**2026-12-04 (Crystal ball burn-heart box hook):** the SAME muted video ref + image refs gave a clean terrier version (clip 196) but the shiba version baked in the competitor's Spanish caption for all 8s → rejected. Redo as start+end frame (operator's 2 images) with the motion written in the prompt = clean (clip 214), and cheaper: Wan 3.0 start+end 8s 480p = 6 cr vs 12 cr with references. Caption leak from video refs is random; always check the grid for text.
Same day, 3rd try with that video ref (dachshund, job c15983cc) ALSO baked the caption in → 2 of 3 leaked. Rule for this burn-heart hook: never use the competitor video ref again; use start frame (img 368) + end frame (dog in burnt heart) + motion in the prompt.
