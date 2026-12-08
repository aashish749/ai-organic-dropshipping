---
name: higgsfield-gen-rules
description: "Operator's rules for Higgsfield generations — Wan 3.0 for clips, 480p default, 720p ONLY for readable book text, ask if unsure, shortest duration, never generate unasked"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc472d50-7cc0-421c-a6a1-2625cb524cc4
  modified: 2026-11-21T20:25:51.975Z
---

- **Clip model: Wan 3.0 (`wan3_0`, operator says "Alibaba 3.0") is the DEFAULT whenever the operator names no model** (set 2026-11-21, confirmed again 2026-12-01). Use another model only when they name it.
- **Resolution: 480p is the DEFAULT for every clip (operator 2026-11-22, repeated angrily 2026-11-25).** 720p ONLY when readable Bible/book text is on screen. Redos/extensions of a 720p clip still go 480p unless there's book text. NOT "match the original's resolution" (that's how I wrongly made the clip 16 redo + extension at 720p). If unsure, ASK before generating.
- **Duration:** only as many seconds as the action needs, never longer.
- **Clip prompts:** short and specific to the action (e.g. "thumb presses +, display 25→26→27→28"); no need to follow universal-prompt.md for simple shots. When the start frame already shows the product in use clearly, don't add the white-bg product photo as a reference.
- **Images: ALWAYS GPT Image 2.6 Sunburst (`gpt_image_2_6`), `resolution: 2k`, `quality: high`** — operator confirmed 2026-11-22 for every image (start frames, packaging, anything). Use the operator's/brief screenshots + Hub product photo as references.
- **Every generated image → Hub right away (operator 2026-11-22: "always push to our site"):** organic-hub `start_upload` → curl → `finish_upload` kind image, original file, prompt + model, video_id if any. Don't wait to be asked.
- **Every generated clip/image I add (library.json + Hub): record the EXACT prompt and the list of reference images/videos used** (operator 2026-11-22). library.json gets `prompt` + `references` fields; Hub finish_upload gets prompt + model.
- **Competitor screenshots/videos used as references have captions: send them AS IS and tell the model in the prompt to remove them. Never blur/delogo/crop them myself ([[never-remove-captions-from-source]]).**
- **NEVER captions/text overlays in any generated image or video** (operator 2026-11-22: "we provide the captions ourselves"). Always tell the model: no captions, no overlaid text; strip them from competitor references.
- **NO background music in generated clips (operator 2026-11-25).** Music can't be removed later without losing the voice. Every clip prompt must say: no background music, no soundtrack. If a character speaks, generate ONLY the voice (plus natural ambient/action sound at most); if no speech is needed, no music either. We add music ourselves in CapCut. **Never split stems or mute speech windows to fix music (operator 2026-11-25: "really sucks, never ever").** Prevent music instead: mute reference/driving videos before upload, and put the spoken line + "no background music, no soundtrack" in the prompt. KEEP natural action sounds (box/paper opening, page turns, footsteps); those are wanted. See [[audio-no-stem-splitting]].
- Never generate images or videos without the operator explicitly asking. Show images first (in the Hub Images section), and only generate the clip after they approve. On 2026-11-15 Claude generated an image unasked and the operator was angry.

**Why:** credits are tight and operator wants control over what gets spent.
**How to apply:** before any generate_* call, confirm it's requested; pick resolution by whether text matters. See [[project-setup]], [[operator-style]].

**Seedance 2.5 = ask first (operator 2026-12-04):** Seedance is too expensive (13s 720p = 91 credits vs Wan 480p 19.5). Default to Wan 3.0 480p for everything; ALWAYS ask the operator before any Seedance gen, even if Wan made a mistake. Wan text/base bugs get fixed with short Wan start+end-frame shots (pattern: clip 91 + fix clips 93/96/95).
