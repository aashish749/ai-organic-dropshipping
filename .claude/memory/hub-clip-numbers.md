---
name: hub-clip-numbers
description: Operator refers to clips by Hub number ("clip 12") like images ("img 24"); the number is the Hub clips.id
metadata:
  type: project
---

Hub clip bank cards show "clip N" (added 2026-11-25, Hub commit 8cc76f5), images show "img N", finished videos show "final N" (finished_videos.id; not the same as the #video number). N = the Hub `clips.id` / `generated_images.id`, returned by `finish_upload` ("Saved clip N").

**Why:** operator wants to say "clip 12" and have me know exactly which clip.
**How to apply:** after every clip upload, store the Hub number in that clip's library.json entry (`hub_clip`) and mention it to the operator. When they name a clip number, look it up in library.json (or the Hub). See [[hub-clips-source-of-truth]].
