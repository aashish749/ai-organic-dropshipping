---
name: concept-picking-rules
description: "How the operator wants Claude to pick concepts for products (step 2 automation), incl. what NOT to do"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 682afa7d-41ce-4f35-96ea-5d532dae356c
  modified: 2026-11-21T17:23:12.643Z
---

Goal (2026-11-21): 12–20 videos/day, 2 people; Claude writes 4 concepts/product/day, humans only approve/give feedback. Plan lives in `workflow/step-2-concepts.md` (project root).

- Don't rely on Hub vector search to pick concepts — Claude reads the whole concept list itself and judges fit.
- Never add a "can AI generate this cleanly?" filter — operator says AI can do it with good prompts; wants it removed from the site too.
- Don't plan posting/results steps yet — nothing posted; add later.

**Why:** operator found vector search inaccurate and the AI-feasibility filter useless.
**How to apply:** when picking concepts, use `~/Desktop/Organic Hub/data/hub/list.json` + `data/analysis/*.json`; one concept per family, mix types, keep original movement/timing 1:1. Related: [[project-setup]]
