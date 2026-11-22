---
name: hub-brief
description: Use when someone asks to write or improve a brief in the Organic Hub — for a video (#168), for a product's concept, or the shared brief of a Library concept.
---

# Write a brief

1. Read first: `get_product` (concepts + their briefs) and/or `get_video` / `get_concept`. Watch the original if it helps (`watch_original` / `watch` link).
2. Write in short, concrete lines a teammate can shoot from. Format (Markdown):
   - `## Shot plan`, `## Set & props`, `## Cast`, `## Captions` … as headings
   - `- …` bullets for steps
   - `> Hook: …` one line per hook to try
   Follow `workflow/universal-prompt.md` and `editing/capcut/caption-style-rules.md` when relevant.
3. `write_brief` with the right target:
   - a video: `video_id`
   - a product's concept: `product` + `concept_id` (Library) or `own_idea_id` (our idea)
   - a Library concept for everyone: `concept_id` alone
   Use mode "append" unless they ask to replace the brief.
4. Show them what you wrote (short) and where it is.
