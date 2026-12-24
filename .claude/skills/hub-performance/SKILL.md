---
name: hub-performance
description: Use when someone asks how videos are doing, "update the links/views", "what's working on <product>", "analyze <product>", which design/hook/format to double down on, which account/teammate isn't posting, or whether to drop a product. Also the brain of the "Ask AI" analysis tab on a product's What's working section.
---

# Video performance: what's working

Background: `.claude/skills/hub-performance/scaling-double-down-research.md` (how TTP Ant, Kevin, notmanii, smith judge + double down).
Hub tools: `get_product_analysis` (everything, all statuses), `refresh_reels`, `link_reel`, `add_post_account`, `save_post_stats`, `save_video_insight`, `write_brief` (+ `get_video`, `get_media`, `get_timeline`).
UI (v5.61.0): product page → "What's working" (folded): number cards, posting accounts + who runs each, grid of every #video with filters; Refresh; **Ask AI** = an analysis tab in the chat panel. Credits page → Apify keys (anyone adds them).

## 1. Links + views ("update the links / views")
1. Accounts live on the product (`get_product_analysis` → `accounts`). New handle from the team → `add_post_account` (link + who posts there). Never guess an account.
2. `refresh_reels` (or it already ran: daily 6:00 Portugal). It scrapes every Instagram account, stores each reel's original file + numbers, and updates linked videos. Facebook/TikTok pages are NOT scraped yet (their posts are unknown, never "zero").
3. `reels_not_in_hub`: look at the reel file/cover vs candidate videos (frames, captions, post time). Sure → `link_reel`. A reel with no Hub video at all → `add_video` + `link_reel`. Unsure → ask the operator with both pictures.
4. Problems (marked posted but no reel, duplicate post, wrong file, reel without a Hub video) → that video's **brief**: `write_brief` append `## ⚠️ Needs fixing` + what to do. Not in descriptions, not anywhere else.

## 2. Notes per video (once per posted video)
Know the product (`get_product` + open its photos). Look at the video: open the reel's frame sheet (`frames` link in get_product_analysis, a frame every `frames_every` s, 6 per row) and describe only what you SAW. Never write notes from titles/captions alone. Then `save_video_insight` with only what matters: design (often the real driver), format, visual_hook, text_hook, music, person, setting, changed (variation), notes.

## 3. Answering ("what's working", Ask AI questions)
`get_product_analysis` → think like the YouTubers' rules, with common sense:
- Compare against the **account's normal views** (`lift`), not raw views. ≥2× = outlier, <0.5× = flop. Brand-new reels (hours old): list them, skip them in conclusions.
- A pattern needs ~3+ videos; one hit = "promising, test again". Say how sure you are.
- Separate the real driver (design, format, hook, music, person) from coincidence (same account, posting minutes apart, duplicates).
- Team questions are answerable too: who runs which account, posts per account / last 3 days, edited but not posted, posted without a link.
- Product health: ~15 videos with no outlier → say drop it. Outliers → split-test (`.claude/skills/hub-performance/split-testing-sop.md`).
Answer in chat only: short, plain words, lists (Hub chat shows tables as raw pipes). No saved text report (the operator dislikes text walls; the page shows the grid + numbers).
