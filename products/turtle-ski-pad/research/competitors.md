# Turtle ski pad: competitors (Mr. Researcher, 2026-12-26)

Lean run: Apify hashtag scraper (8 tags: turtlebuttpad, turtlepad, snowboardbuttpad, turtlesnowboard, snowboardturtle,
turtleskipad, buttpad, snowboardbeginner, 30 reels each) → reel scraper on 15 sellers (latest 15) → profile scraper →
comment scraper on 3 reels. Store prices via Playwright `/products.json`. Organic IG only, 2025+ only.
Raw data: `research/raw/` (hashtags, sellers, profiles, comments JSON). Frame grids: `research/.frames/`.

## Bottom line
- This is a 4-day-old gold rush. bumsheell posted the first big one on **2026-12-23** (1.42M plays); since then
  **13+ brand-new stores** (most 0–400 followers, 2–15 posts) copy the exact same reels. Before Dec 23 only turtlepad.store
  (Oct 2026, best 8k) and a 2025 real UGC reel (sophandsylas, 28k) ran it.
- Demand proof from before the rush: @clubexpozed 62.9M plays "I need this giant turtle this skinny season" (2022, too old to
  copy, but it shows the turtle-on-the-slope idea can go mega viral).
- **Total 2025+ views on this product: about 2.4M**, 1 reel over 1M (bumsheell), 2 more over 200k (bumsheell 334k, tumbleback 243k).
- Content is saturating fast, the product isn't: everybody uses the same 2 templates + the same song.
- Music on every top reel: **Shaggy "Boombastic (Sting Remix)"** (Shazam on bumsheell 1.4M, tumbleback 243k, thee__sonvy 55k;
  IG shows "Original audio"). The "Mr. Lover-lover" line starts at 0.0–0.5 s.
- Videos: mostly AI (same set re-generated per store: gondola + snowboard + red jacket; ice-block unbox at sunset). bumsheell's
  original looks like real footage (shadow of the filmer, natural snow), the clones are AI re-stagings of it.

## Prices (store `/products.json`, 2026-12-26)
- bumshell.store: Full Pack (shell + 2 knees) S 55.97 / M 65.31 / L 74.65; Big Shell only 46.62–65.31; + Protected Shipping 4.58
- tumbleback.store: Full Pack 55.95 (all sizes), Big Shell only 41.95
- vilexas.com "TurtleTumble Pads": Cushion only S 37.95 / M 42.95 (green/pink/blue), + shipping protection 4.95
- sonvy.store, turtlepad.store, slopeshell.store ("50% off until MIDNIGHT"), tumblepal, crshless: blocked / SSL error
- So the market price = **$42 shell only, $56 full pack**. Our cost ~€12.59 (~$13.20) per full set → cost is ~24% of $56 (passes ≤ 1/3).

## Buy intent (comments)
- bumsheell 1.42M: 297 comments, most = "Bum"/"BUM" (the comment-to-get-link keyword). 42 comments read across 3 reels:
  ~20 keyword comments, "Where can i get it", "I need this", "Гле купить?" (where to buy), tags of friends ("we need this for the
  winter", "necesitamos la tortuga"), "that turtle is making me want to switch to snowboarding".
- Objections seen: "Skateboarder? You mean snowboarder?" (caption mistake), "How does it work getting on the ski lift?",
  "This will not help with catching the front edge and headbutting the snow", "Girl doesn't board like a newbie".
- Comments are in DE / ES / RU / CZ too → EU ski countries buy (Alps).

## Top sellers by views (2025+)
1. @bumsheell https://www.instagram.com/bumsheell/ : 383 followers, 6 reels, 1.84M plays total, store bumshell.store, $56–75. Started 2026-12-23.
2. @tumbleback.co https://www.instagram.com/tumbleback.co/ : 396 followers, age-restricted profile, ~520k plays seen via hashtags, store tumbleback.store, $42–56.
3. @thee__sonvy https://www.instagram.com/thee__sonvy/ : 29 followers, 7 reels, 148k plays, sonvy.store (pink turtle). All 13.7 s ice-unbox clones.
4. @_vilexas_ https://www.instagram.com/_vilexas_/ : 261 followers, general gadget store (vilexas.com), turtle reels 32k total, best 16k.
5. @turtlepad.store https://www.instagram.com/turtlepad.store/ : 17 followers, the early one (Oct 2026), 42k total, best 8.2k, pink shell for skiers.
6. @sophandsylas https://www.instagram.com/sophandsylas/ : 1,775 followers, real ski instructor UGC (Canada), 28k (2025-01-13). Not a seller of this pad.
7. @turtleski.shop 29k total (15 reels, all ~2–3k), @tumblepal.co 28k (best 18k), @crshless 18k, @slopeshell1 15k, @tumbleturtle.co 10k,
   @tulenia.us 6k, @shoptumbleshell 4k, @shellsquad.us (restricted), @frostshell.us 163. All created Dec 22–25.

Still posting? Yes, every one of them posted on Dec 24–25. Most new stores get 150–3,000 plays per reel → the copy-paste
template is already wearing out after 3 days; only the first movers broke out.

---

## Reel blocks (frame grids every 0.5 s; scene cuts from `select='gt(scene,0.3)'`)

### 1. @bumsheell 1.42M, "DO not show this to a beginner skateboarder"
- Link: https://www.instagram.com/p/DhRmZdfIBNa/ · posted 2026-12-23 · 11.7 s · 30.1k likes · 297 comments
- File: `reels/bumsheell-1.4m-gondola-board-fall-ride-12s.mp4` · grid `.frames/bumsheell-1.4m--every-0.5s.jpg`, hook `--hook-0.25s.jpg`
- 0.0–3.3 s (one shot): woman in red jacket, white helmet, wearing the big green/yellow shell (back) + 2 turtle knee pads, slots her
  snowboard into the gondola's outside rack (board clicks in at ~1.5 s), steps into the gondola (~2.5 s, her boot passes the lens).
- cut 3.3 s → 3.5–4.5 s: she stands on the board at the bottom of the slope, arms out, smiling to camera.
- 4.5–6.5 s: tips backwards, lands flat on the shell, makes a snow angel with arms (shell yellow edge shows), sits up laughing.
- 6.5–11.7 s: ride from behind, the shell bouncing on her back, carves down the piste past the lift.
- Caption: "DO not show this to a beginner skateboarder 😳" 0.0–6.5 s (top centre, white, small); "No more fear of falling while skiing! 💪" 6.5–11.7 s.
- Speech: none (Whisper = song lyrics "Mr. Lover-lover").
- Music: Shaggy "Boombastic (Sting Remix)" from 0.0 s.
- Why it works: the shell is HUGE and absurd on a grown woman (wow in frame 1), the board-into-gondola is a "real life" moment,
  the fall is the payoff at 4.5 s (soft landing = the product proof), the song is goofy and known. Caption mistakes
  ("skateboarder", "skiing" on a snowboard) farm comments.

### 2. @bumsheell 334k, "DO not send this to a snowboarder"
- Link: https://www.instagram.com/p/DhTon9bIznG/ · 2026-12-23 · 11.8 s · 9.2k likes · 49 comments
- File: `reels/bumsheell-334k-gondola-board-fall-ride-12s.mp4`
- Same footage as #1 mirrored, cut at 3.3 s. Caption "DO not send this to a snowboarder 🏂😱" fixed. Same song. Re-post of a winner = 334k.

### 3. @tumbleback.co 243k, ice-block unbox
- Link: https://www.instagram.com/p/DhWWD-IKv06/ · 2026-12-24 · 13.7 s · 959 likes · 3 comments (views high, engagement low = AI-feel)
- File: `reels/tumbleback-243k-ice-block-unbox-fall-ride-14s.mp4` · hook `.frames/tumbleback-243k--hook-0.25s.jpg`
- 0.0–1.5 s: POV gloved hands on a snow/ice dome with a green hexagon inside, sunset slope.
- 1.5–5.0 s: a red pocket knife flies into frame (1.5 s), hand catches it, scores the ice down the middle.
- 5.0–6.5 s: cracks it open → the plush turtle shell pops out, held up to camera, 3 baby turtles appear behind it (AI).
- 6.5–9.0 s: snowboarder lies on the shell in powder, arms out, sits up.
- cut 6.9 s → 9.0–13.7 s: rides away from behind, shell on back, "No more fear of falling on the ski hill 😎".
- Caption: "“It's JUST a turtle…”" 0–9 s, "No more fear of falling on the ski hill 😎" 9–13.7 s. Music: Boombastic.
- Why it works: satisfying ASMR "cut it open" hook + reveal; this is the reel the Operator sent (31k-like version DhVAQXUqgAf is the same).

### 4. @tumbleback.co 114k, Problem vs Solution
- Link: https://www.instagram.com/p/DhUKC5GKvV1/ · 2026-12-24 · 11.2 s · 1.3k likes · 23 comments
- File: `reels/tumbleback-114k-problem-vs-solution-11s.mp4`
- 0.0–2.5 s "The Problem 😮‍💨": a guy on a snowboard wobbles, slams sideways into the snow (2.0 s).
- cut 2.5 s → 2.5–4.2 s: walks stiffly holding his lower back, kid on skis next to him; "VS…" at 3.0 s.
- cut 4.2 s → 4.2–7.6 s "The Solution 🥳": same guy clips the chest strap of the shell, knee pads on, jumps, falls back on the shell, laughs.
- cut 7.6 s → 7.6–11.2 s: rides away, shell bouncing.
- Music: Boombastic. Why it works: pain first (relatable), then the same person happy → clear before/after.

### 5. @bumsheell 50k, ski shop wall reaction
- Link: https://www.instagram.com/p/DhUII7wovHA/ · 2026-12-24 · 15.2 s · 960 likes
- File: `reels/bumsheell-50k-shop-wall-reaction-gondola-fall-15s.mp4`
- 0.0–2.0 s: young woman with a coffee in a ski rental shop, gasps, points off-screen.
- 2.0–3.4 s: whip pan → a wooden wall full of hanging green turtle shells + knee pads (AI).
- cut 3.4 s → reel #1's footage (gondola, fall, ride).
- Caption: "Every snowboarder NEEDS this… 🏂😱" whole reel. Music: Boombastic.
- Why it works less: the reaction hook is a good idea but it's stuck on old footage; 50k.

### 6. @thee__sonvy 55k + 23k, pink ice-block unbox
- https://www.instagram.com/p/DhWaFWNgC3L/ (55k, 2026-12-24) and https://www.instagram.com/p/DhYYT2ZgChT/ (23k, "Real men ride with a pink turtle 😎🐢")
- Files: `reels/theesonvy-55k-pink-ice-block-unbox-14s.mp4`, `reels/theesonvy-23k-pink-ice-unbox-real-men-14s.mp4`
- Frame-for-frame AI copy of #3 with a pink shell (knife toss 1.5 s, crack 5.5 s, fall 6.5 s, ride 7 s+). Same captions/song.
- The "Real men ride with a pink turtle" caption = the only new angle (man in pink).

### 7. @tumblepal.co 18k, "A turtle won't make you better."
- https://www.instagram.com/p/DhXbUKYsqAx/ · 2026-12-25 · 14.0 s · file `reels/tumblepal-18k-ice-unbox-wont-make-you-better-14s.mp4`
- Same ice-unbox template, frosted bag instead of ice, caption "“A turtle won't make you better.”" → "Confidence level: turtle mode 🐢".

### 8. @_vilexas_ 16k, gondola + flip
- https://www.instagram.com/p/DhTuHmeprgb/ · 2026-12-23 · 12.6 s · file `reels/vilexas-16k-gondola-flip-fall-ride-13s.mp4`
- AI copy of #1 at a yellow gondola (Lake Tahoe look). New bit: 6.5–7.5 s she falls so hard the board flips over her head and she
  lands rolled up on the shell, then cheers with both arms. Caption "DO NOT show this to a beginner snowboarder 😳" → "No more fear of falling while skiing! 💪".

### 9. @crshless 17k / @tumbleback.co 67k: more AI copies of #1
- https://www.instagram.com/p/DhTsGa1tMlw/ , https://www.instagram.com/p/DhTgSgizoa6/ (red gondola, Rockies at sunset). Same timings (cut 3.3 s), same captions, same song.

### 10. @turtlepad.store 8.2k, pink unbag + ski squad
- https://www.instagram.com/p/DeMw7IFRE8N/ · 2026-10-07 · 9.7 s · file `reels/turtlepadstore-8k-pink-unbag-ski-squad-10s.mp4`
- 0.0–3.0 s POV on chairlift, pulls pink turtle pad out of a plastic bag; 3.0–6.0 s skier straps it on his hip (smaller,
  waist-belt version); 6.0–8.2 s two skiers ride with pink turtles, one face-plants into powder; 8.2–9.7 s a group of 4 friends
  walks to the lodge all wearing pink turtles. Caption "POV: You just found the perfect skiing accessorie" → "Comment “TURTLE” to get yours".
- Why it matters: the "squad" ending is the most shareable shot nobody else has used (tag-your-ski-group).

### 11. @sophandsylas 28k (real UGC, 2025)
- https://www.instagram.com/p/DExYMZHP1CL/ · 2025-01-13 · 8.8 s · file `reels/sophandsylas-28k-real-ugc-ski-school-pov-9s.mp4`
- Back view of a beginner woman with a green turtle shell + knee pads in a busy ski school area, glides slowly past kids.
  Caption "POV: You've cracked the code to learning how to snowboard injury-free". Music: "Vivaldi Winter Drill #2" (veneris).
- Why it matters: real-world proof that beginners actually buy and wear it in lessons; calm, relatable, not AI.

## Ceiling math (guess)
- Views likely for us: 1–3M total over the next 6–8 weeks (first movers got 1.8M in 3 days; the clones get 2–20k each).
- Revenue per million views (guess): $700–1,500 (impulse novelty at $42–56, comment-to-link flow, seasonal urgency).
- → about $1k–4.5k revenue/month while the season lasts. Upside if we land one 1M+ outlier: ~$1.5k from that reel alone.
