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
- **Lines:** ONE line, max TWO. Long caption → break into 2 balanced lines, never 3.
- **Width:** one line takes about 55–60% of the frame width. It must never touch the edges; keep a clear margin on both sides.
- **Size:** not too big, not too small. In our 1080x1920 drafts: font size 9.
- **Position:** centred horizontally, upper part of the frame, text centre ~23% from the top (CapCut Y ≈ 0.55, operator's v1 setting). Out of the TikTok top UI, above the product.
- **Emoji:** at the end of the line, one emoji (sometimes two, like ✨📖).
- **Timing:** caption 1 for the hook; switches to caption 2 exactly on the cut where the payoff happens (light turns on).

## How the drafts get built
`build-capcut-drafts.py` writes the CapCut projects straight into
`~/Movies/CapCut/User Data/Projects/com.lveditor.draft/` (quit CapCut first).
Clips are copied into each project's `Resources/media/` because CapCut can't read the Desktop folder.
Caption settings live at the top of the `text()` function (`CAPTION_FONT`, `CAPTION_SIZE`, `CAPTION_Y`).
