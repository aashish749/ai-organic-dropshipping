# Step 2 — Concept framework

## Goal
- 15–20 concepts a day across 3+ products (~5 per product).
- Claude finds and writes them. We only approve / reject / give feedback.

## Rules
- No vector search. Claude reads the full descriptions itself.
- No "can AI make this?" filter. AI can make it with good references.
- Read the FULL analysis (summary + shot-by-shot timeline), not just the short tags.
- Don't re-watch the library: descriptions (`~/Desktop/Organic Hub/data/analysis/`) and grids
  (`~/Desktop/Organic Hub/data/processed/<id>/grid.jpg`) already exist. Only quick-check the grids of the final picks.
- Ignore the ~280 concepts with no local video/analysis (duplicates or failed scrapes).

## 1. Understand the product (thinking aid, not a strict rule)
Ask: why would someone buy this, and what's the "wow" you can see on camera? Some ways to think about it:
- Funny / impulse → wow = people reacting (stranger, partner, officer reactions, wear-tests, costume).
- Problem-solver → wow = before / after (contrast, makeshift fail vs real, problem → solution).
- Wow gadget → wow = the moment it works / lights up (dark-room reveal, 3-2-1 pull, cheap one fails → real one).
- Gift / seasonal / identity → wow = the person receiving it (partner hand-off, "don't let X see this", store discovery).
Products can mix these, or be something else entirely. Use judgment.
Write the product's wow + buyer in `product.md`.

## 2. Use several sources (no fixed split)
Don't rely on one source. Mix, e.g.:
- Competitor videos of this exact product (links we add in the Hub).
- Library matches: proven videos from other products, adapted.
- Variations of what we already made, or a type we haven't tried.
Balance depends on what's available for that product. Shift toward what works once we have views.

## 3. Finding library matches
1. Narrow the library to types that could show this product's wow.
2. Read their full descriptions.
3. Judge: does the movement show OUR wow? Does it reach OUR buyer?
4. Spread across families (no 4 versions of the same video); higher views first.
5. Quick look at the final picks' grids.

## 4. Generation method (decided per concept)
- **A — Genjutsu swap:** keep the original video, replace the product. Only when our product fits the same spot / shape / size.
- **B — Video reference + our product photos:** copy the movement from exact seconds of the original. Most concepts.
- **C — Idea only:** product can't be swapped in; keep structure and timing, generate from our own stills.

## 5. Every concept brief contains
- Original (Hub id, views, link) + why it fits this product.
- Method: A / B / C.
- Shot list with EXACT reference seconds per shot (from the analysis timeline + `processed/<id>/cuts.txt`):
  what gets swapped, what stays 1:1 (movement, timing, camera).
- 2–3 hook text options.
- Stills / clips to generate.

## 6. Daily flow
1. Claude makes ~5 concepts per product → writes them into the Hub product's concept slots.
2. We approve / reject / voice-note.
3. Claude fixes, and adds the reason to Taste notes below so picks get closer to our taste.

## Taste notes (filled from our feedback)
- (empty)
