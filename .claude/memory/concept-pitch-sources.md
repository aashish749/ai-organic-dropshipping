---
name: concept-pitch-sources
description: "Every concept I pitch must show its source - original video link, Hub concept link, exact seconds referenced - or say plainly it's my own idea"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bff5ea2e-3418-46b7-af9a-d3d9d444ae3f
  modified: 2026-11-23T01:02:27.320Z
---

When pitching concepts (any product), for EACH concept give:
- the original video link (IG/TikTok/FB) + views,
- the Hub concept link: `https://organichub.agency/library/concept/<uuid>` (uuid from search_library / get_concept; get_concept rejects con-… hubIds, find the uuid via search_library). Do not give get_concept "watch" blob links, they expire after 2h,
- the exact seconds of that video I'm referencing (e.g. "0.0–2.3s: dog turns around"),
- seconds must come from MY OWN look at a frame grid of the video (download via get_concept `watch`, ffmpeg fps=2 tile), never only from the analysis-JSON text. Its timestamps were off by 1-2.5s on 2 of 5 videos (2026-11-23). If I haven't looked at the frames, say so.
- OR say clearly "my own idea, no reference video" when it isn't based on one.

Links must open in a new tab: Hub chat (`claude-panel.tsx` inline()) only turns `[text](https://...)` markdown into `target="_blank"` links; bare URLs are NOT clickable. So always write links as `[text](url)`.

**Also for strategy/audience questions** (2026-11-26, operator furious at 3 invented 'grandma' ideas): never answer "what videos can we make" with own ideas alone; go to the library first.

**Why:** operator (2026-11-23) wants to watch the source themselves and know what's proven vs invented; my first dog-mask pitch was 5 own ideas with no sources.
**Process every time concepts are asked for (operator, 2026-11-23: "based on transcripts you give shitty output"):**
1. Text pass over the whole Library (list.json + analysis summaries) only to SHORTLIST, ~15 candidates (rough number, not fixed).
2. Download each shortlisted video and LOOK at its frame grid myself. Judge fit, hook, timing and on-screen text from the frames, not from the text notes.
3. Pick the final concepts only after that, and write every second, caption and claim from what I saw. Never pitch from text/transcripts alone.
Then get_concept for link + uuid. Related: [[concept-picking-rules]], [[approved-concepts-to-hub]], [[hub-chat-no-tables]]
