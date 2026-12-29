---
name: hub-captions
description: Use when someone needs on-screen captions / text hooks for a video ("captions for the dog bowl, targeting dog moms", "what text do I put on this", "I'm stuck on captions"). Copies the caption STRUCTURE of proven viral videos in our Library; doesn't invent new formats.
---

# Captions from proven viral structures

**Hand this job to Mr. Editor** (`.claude/agents/mr-editor.md`, section 4 Captions): he follows the steps below with the format playbook
`prompts/caption-formats.md` (38 families, 792 videos) + `prompts/caption-formats.json`. The steps here are the short version.

The operator gives: **product** + **audience** (and maybe the video idea / #number / clip plan).
The job: find viral Library videos with a similar audience/angle, copy their caption **structure**, swap in our product. Nothing fancy and nothing brand new.

## Data
- `prompts/caption-library.json`: ~680 Library videos, sorted by views (only ~180 have views saved; the rest are still proven picks). Each one has `captions` (exact on-screen text + timing + position), `hook_template` (e.g. `[Thing] in [old year]... Vs... [Thing] in [future year]`), `hook_type`, `niches`, `audience`, `angles`, `post_caption`, `what_happens`, `link`.
- Out of date or missing? Rebuild: `python3 .claude/skills/hub-captions/build-caption-index.py`
- Also check `products/<product>/library.json` → `on_screen_captions` of competitor reels for this exact product (best source when there are any).

## Steps
1. Filter the JSON with a short python snippet, not by reading the whole file: keep entries whose `audience` / `niches` / `angles` / `hook_type` match the product + audience. If the video idea is known, match `hook_type` too (contrast, wear-test, reaction, gift…). Take the top ~15 by views.
2. Read their `captions` and pick the **3–5 strongest structures** (aim for different ones). Keep the caption's skeleton: line count, timing, where the text sits, emoji style, length, and wording pattern ("Every NEW MOM needs this", "POV: …", "X in 1960 vs X in 2026", "Comment WORD for the link").
3. For each structure, write our version with only the nouns/audience/product swapped. Keep the timing (e.g. `0–4s`, `4–7s`) so it lines up with the clips.
4. Follow `agents/mr-editor/caption-style.md` (TikTok look + "Caption layout": y 20, 75–85% width, max 2 lines, top line wider, two-part payoff +6…+10 y lower; sheets in `agents/mr-editor/position-refs/`).

## Output (in chat, no tables; the Hub chat shows raw pipes)
For each option:
- **Option N, from [video name](link) (views)**
  - Original: `0–4s "…"`, `4–7s "…"`
  - Ours: `0–4s "…"`, `4–7s "…"`
- Add 1 post caption (description) in the same style as the original's `post_caption`, if they want one.

End with one line: which option I'd use and why (a short reason, nothing more).
Only write it into a brief (`write_brief`, mode append, `## Captions`) if they ask or give a #number.
Asked to put them ON the video (#number)? `get_timeline` to see the clips and timing, then `edit_timeline` with `add_caption` ops (start/end in seconds lined up with the clips; `y`/`x`/`size` to copy the source's spot and size, e.g. a small "Me:" next to the person, a bigger "VS"). Tell them to reload the editor if it was open.
