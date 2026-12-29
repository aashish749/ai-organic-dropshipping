# Lessons (loads in every chat — keep it SHORT, one line each)

- Copy the competitor's MOTION, not their mistakes or their product type; our product keeps its real shape.
- Start image decides the look: fix the start image first, then generate the clip.
- Never captions/text in generated media; never music in generated clips (we add both), but natural sound always ON (footsteps, tearing, paper…).
- Never blur/crop/delogo competitor captions ourselves; send as is + "remove the captions" in the prompt.
- Codex images are free: redo flawed ones before showing. Paid clips: ask first.
- 480p for every clip unless the human says otherwise; Topaz only on picked clips.
- Supplier gate: AI video/IP is never a no-go. Same variant exists (exact, POD, 3D print, 50–100 MOQ custom) = GO; no base + different mechanism/structure = quick NO-GO + what it'd take. No supplier talks without a real base.
- Know the exact action + why it's funny/relevant to OUR product before making any frame; every motion gets a reference video; faces match the beat; physics real.
- Any final/posting MP4 made with ffmpeg: `-g 30 -keyint_min 30 -sc_threshold 0` (keyframe every 1 s) or IG/FB flash the first frame back in (flicker). Fix old ones: `tools/meta-safe.sh`.
- Clips approved → start editing right away (ask "edit this?" and build it); don't sit on finished clips.
