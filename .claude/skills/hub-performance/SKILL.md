---
name: hub-performance
description: Use when someone asks how videos are doing, "update the links/views", "what's working on <product>", "analyze <product>", which design/hook/format to double down on, or whether to drop a product. Tracks posted videos (link, account, views over time) and Claude's notes on what's in each video, then reads the patterns.
---

# Video performance: what's working

Background: `workflow/scaling-double-down-research.md` (how TTP Ant, Kevin, notmanii, smith judge + double down).
Hub tools: `get_performance`, `save_post_stats`, `save_video_insight`, `save_performance_report` (+ `get_video`, `get_timeline`).
UI: views chip on posted video rows (click = notes), "What's working" fold at the top of the product page (only when a read is saved).

## 1. Links + views ("update the links / views")
1. `get_performance` (product) → `missing_link`, `missing_views`, accounts.
2. Accounts: the product's socials / connected accounts (`get_product`) or handles the operator gave. Never guess an account.
3. Playwright (shared browser, own tab): open `instagram.com/<handle>/reels/`. The grid shows plays under each reel: read them from screenshots, open as few reels as possible (a logged-in open = a real view).
4. Match each reel to its #video by looking: cover/first frames + hook caption vs the Hub video (`autoFrame`/finished file via `get_video`, captions in the description/timeline). Account + post date narrow it down. Unsure between two → ask the operator with both thumbnails; never guess.
5. `save_post_stats` per video: post_url, account, views, likes, comments, posted_at. Re-checks later just add new numbers (history = views after ~1 day / 3 days / 7 days).

## 2. Notes per video (do once per posted video)
Know the product first (`get_product`: designs/variants, photos). Look at the video (finished file frames or timeline + captions + music). Then `save_video_insight` with only what matters — judgment, not a form:
- **design**: which product design / variant / print is shown (often the real driver: door cover design, shoe print, color)
- **format**: 3-2-1, run to store, reaction, POV install, gift reveal…
- **visual_hook** (first 2–3 s), **text_hook** (exact caption), **music**, **person**, **setting** — only when they stand out
- **changed**: for a variation, what's different from the parent
- **notes**: anything else that might explain views (product barely visible, very long, odd cut…)
Skip fields that don't matter (length usually doesn't).

## 3. The read ("what's working on X")
`get_performance` → think like the YouTubers' rules, with common sense:
- Compare against the **account's normal views** (`lift`), not raw views. ≥2× = outlier, <0.5× = flop.
- A pattern needs ~3+ videos. One hit = "promising, test again", not a rule. Say how sure you are.
- Look across design, format, hook, music, person; separate the real driver from coincidence (same day / same account effects).
- Product health: ~15 videos with no outlier → say drop it. Outliers → split-test them (one change per copy, `workflow/split-testing-sop.md`).
Answer conversationally (Hub chat: no tables, use lists): what's working + numbers, what to double down on (concrete next videos: which design + format + hook), what to stop, keep/drop. Then save a short version with `save_performance_report` so the team sees it on the product page.
