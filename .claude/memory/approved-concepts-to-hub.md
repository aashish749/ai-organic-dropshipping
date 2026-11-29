---
name: approved-concepts-to-hub
description: "Concept flow: I pitch a few concepts → operator approves → each approved one goes into a Hub video slot + full how-to brief on that video"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9bcc3e39-8111-42e5-8a76-a137ffcff8b5
  modified: 2026-11-22T09:30:09.393Z
---

Flow (operator, 2026-11-22):
1. I pitch a few concepts for a product.
2. Operator says which are good.
3. For EACH approved concept, right away without being asked:
   - `add_concept` to the product's Concepts section (Library concept_id, or name/description/link for our own idea).
   - Make its video: `add_video` (product + `concept_id` / `own_idea_id`) → returns the #number. (Since Hub v5.0.0, 2026-11-27, there are no empty Day slots.)
   - `write_brief` with that `video_id`: what to do AND how to do it — original link + views, why it fits, ICP/avatar, shot list with timings and reference seconds, which existing clips to reuse, start frames/clips to generate (model, resolution), hook text options (`> Hook:` lines), music, CapCut edit notes.
Rejected concepts go nowhere. No deploy needed; the MCP tools already do this.

**Why:** the Hub is where the team works; whoever makes the video reads the brief on that video slot.
**How to apply:** one `add_video` per approved concept. See [[concept-picking-rules]], [[hub-chat-no-tables]].
