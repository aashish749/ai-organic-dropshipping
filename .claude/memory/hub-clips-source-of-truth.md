---
name: hub-clips-source-of-truth
description: "Know every clip we made (detailed library.json entry + frame grid each); Hub clip bank is the truth: deleted in Hub = gone for good"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9bcc3e39-8111-42e5-8a76-a137ffcff8b5
  modified: 2026-11-22T09:35:55.798Z
---

- Every clip we generate keeps a detailed description in `products/<product>/library.json` (shots with timestamps, setting, people/hands look, product look, prompt, references, Hub clip id, which video # it's for) plus its frame grid in `.frames/`. Before pitching concepts, read these so I know exactly what we already made and don't repeat it.
- The Hub clip bank is the source of truth. If the operator deletes a clip in the Hub, it's finished: they didn't need it. Never re-upload it, never suggest it for reuse; mark the library.json entry as deleted (or drop it) when I notice it's missing. Check a video's current clips with `get_video` / clip counts with `get_product` before planning reuse.
(Operator, 2026-11-22.)

**Why:** operator wants me to have a clear picture of everything made, without re-watching, and the Hub reflects their decisions.
**How to apply:** before a concept or brief, check library.json + the Hub. See [[approved-concepts-to-hub]].
