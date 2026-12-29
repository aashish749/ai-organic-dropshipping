# CapCut caption style rules

Captions must look like the competitor reel's captions (native TikTok/IG text).
Reference images in this folder:
- `caption-reference-if-you-read-books-tiktok-style.png`: close-up of the target look
- `caption-reference-competitor-full-frame-hook.png`: full frame showing size + position (hook)
- `caption-reference-competitor-full-frame-thank-me-later.png`: full frame showing size + position (body)

## What went wrong the first time (don't repeat)
- Soft drop shadow read as a dark background behind the caption.
- Font was thin/regular (CapCut default `en.ttf`), so it didn't read as TikTok style.
- Size was wrong: first too small, then size 14 was so big the caption ran out of the frame.

## The look
- **Font:** bold, clean sans (TikTok "Classic" look). In CapCut: `CapCutSansText-Bold`, or `DouyinSans` (TikTok's own font, CapCut preset; the operator used it on the v1 body caption).
- **Case:** normal sentence case like TikTok ("Every Christian wants this 😍"), NEVER ALL CAPS, even if the competitor used caps (operator, 2026-11-21).
- **Colour:** pure white text, no box/background, no thick outline.
- **Outline:** thin black stroke (CapCut stroke width ~0.06). NO drop shadow and NO dark background: the soft shadow looked like a dark box behind the text (operator removed it in v1).
- **Caption layout (numbers measured on 431 caption frames from 220 Library videos, 2026-12-28; sheets in `position-refs/`: `sheet-default-height.jpg`, `sheet-line-split.jpg`, `sheet-two-part.jpg`; LOOK at them before placing).**
  Hub `y` = % of frame height from the top to the CENTRE of the caption block (`x` = 50).
  - **Height:** Library text block: top edge median 17% (middle half 14.7–19.7), centre median 20% (17.7–22.4), bottom 23%. So **default y = 20**
    for every caption, one line or two (centred block: 2 lines span ~y 16–24). Allowed y 18–22. Never below 16 (a 2-line block at y 16 reaches the
    top bar, 12% = too high, operator 2026-12-28), never above 24 unless the face/product forces it. Same y on every caption of the video.
  - **Two-part caption (hook + payoff, e.g. "Friends: don't do stupid shit" then "Us 😂"):** both centred, x 50. Part 1 at y 20.
    Part 2 sits only SLIGHTLY lower: **y2 = y1 + 8** if part 1 has 2 lines, **y1 + 6** if part 1 is 1 line (max +10). It is one line, same
    size, never a floating side label. (The Library drops "Me:/Us:" 10–30% lower beside the person; we don't, operator rule.) Never put part 2 above or level with part 1.
  - **Width:** the widest line = 75–85% of frame width (Hub caps at 84%); never under 70% for a 2-line caption. Library: 2-line median 70%, 75th
    percentile 78%; single lines of 5+ words median 76%. Type text as ONE string for caption ≤ 22 chars; otherwise add the `\n` yourself per the split rule.
  - **Lines:** 1 line or 2 lines, NEVER 3. Top line slightly longer/wider than the bottom (true in 87% of Library captions; top line ~55–62% of the
    characters, bottom 38–45%, bottom line width ~55–80% of the top).
  - **Split rule (at size 1, 1080 wide, one line holds ~22 characters at 84% width, ~19 at 75%; count an emoji as 2 characters):**
    1. Total characters (spaces included) ≤ 22 → ONE line, no `\n`.
    2. 23–44 → TWO lines. Pick the word break whose top line has ≈ 58% of the characters (top 55–62%), top ≥ bottom, top line ≥ 17 chars.
       Bottom line needs ≥ 2 words (a lone emoji or a lone word is never the bottom line; emoji goes on the end of the bottom line).
    3. Good shapes: 4+2 (+emoji), 5+3, 4+3, 5+4, 6+3. BAD: 5+1 (orphan), 3+3 (square block, equal widths), 2+2 narrow, anything 3 lines.
       6 words that would split 3+3 → move one word up (4+2) or reword.
    4. > 44 characters → cut words (keep the format's skeleton) or shrink size to 0.9; never a third line, never narrower lines.
    5. Break after punctuation / at a phrase boundary when it still fits rule 2.
  - **Self-check after placing (read the `get_timeline` y and look at a rendered frame):** y = 20 (or 22 if a face is up there)? Part 2 only +6…+10
    below part 1? ≤ 2 lines? Top line wider than bottom, widest line 75–85% of the frame? No 5+1 / 3+3 / 2-word lines? Both parts centred, nothing on the face/product?
- **Size:** not too big, not too small. In our 1080x1920 drafts: font size 9 (Hub size 1 = normal).
- **Emoji:** at the end of the line, one emoji (sometimes two, like ✨📖).
- **Timing:** caption 1 for the hook; switches to caption 2 exactly on the cut where the payoff happens (light turns on).

## How the drafts get built
`build-capcut-drafts.py` writes the CapCut projects straight into
`~/Movies/CapCut/User Data/Projects/com.lveditor.draft/` (quit CapCut first).
Clips are copied into each project's `Resources/media/` because CapCut can't read the Desktop folder.
Caption settings live at the top of the `text()` function (`CAPTION_FONT`, `CAPTION_SIZE`, `CAPTION_Y`).
