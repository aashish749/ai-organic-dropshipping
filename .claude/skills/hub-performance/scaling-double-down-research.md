# How they scale + double down on what works (research, 2026-12-21)

Source: ~190 YouTube transcripts in `~/Desktop/Youtube-transcripts/`:
- `ttp-ant-ecom` (77, read in full)
- `kevin-martins-ecom` (45; 4 read in full, the rest keyword-searched)
- `notmanii-ecom` (25)
- `smith-rees-ecom` (14)
- `jake-dabrowski-ecom` (4)
- `spencer-ecom` (paid ads; only the creative-testing parts)

Related: our existing `.claude/skills/hub-performance/split-testing-sop.md`, the 5-variable split test from TTP Ant's $1M video. This file adds the tracking, decision, posting and scaling side.

Quotes come from auto-captions, so the wording is rough. Tags are [creator date].

---

## 1. How they decide what works

**Outlier = relative to the account's own average, never a fixed number.** Everyone agrees.
- "Averaging 2K, a video does 8K → outlier → split test it" [Ant 07-07, 08-31].
- "Averaging 1K, a 7K video is still an outlier" [notmanii 01-18].
- Kevin: 3 videos at 1K and one at 5K → the 5K one is the outlier [Kevin BP].
- Any outlier gets split tested, whether it's 10K or 1M.

**Product kill rules (number of videos before dropping):**

| Creator | Rule |
|---|---|
| Ant (standard) | **15 videos**. No outlier or sale by video 15 → drop. Range 10–20 [Ant 07-30, 10-02, 10-26]. |
| Ant, checkpoint at 8 | Under 2K views on IG within 8 videos → new account. Same on the new account → drop the product [Ant 08-16]. |
| Ant, outliers appear | Extend to 25 videos [Ant 02-10]. |
| notmanii | 3 days × 6 videos = 18. Healthy account but no outlier in 9–10 → next product. Keeps going while "where can I buy" comments keep coming [notmanii 08-09, 11-07]. |
| smith-rees | 5 videos over 2 days, faster [smith 09-11]. |
| Kevin | Slower: 30–40 posts, 2–3 weeks [Kevin 05-22, 04-25]. |
| Facebook (all) | Slower: traction often comes at video 15–30 [Ant 03-28, notmanii 12-18]. |

**Account kill rules:**
- IG: 5–8 videos with almost no views (under ~1K) → the account or phone is "fried" → new account. The same thing on the new account means it's the product.
- Comments full of GIFs, kids, "AI slop" or foreign languages = fried account [Ant 02-27, notmanii 08-16].
- Videos capped at 2–3K = a content problem, not the account [notmanii 10-19].

**Metrics that matter (their ranking):**
1. **Watch time, comments, shares.** Likes count least [Ant 05-11, 08-17]. The decision happens in the first 3 seconds.
2. **Buy-intent comments** ("where can I buy", "link?") = the demand signal.
   - Roughly 100 per 100K views or more [notmanii 11-20].
   - 300 per 100K = good [smith 10-27].
   - Halve the count when ManyChat ("comment X for the link") is used.
3. **$ per 1M views ("per mill")** = Shopify revenue ÷ total views. The main money number for Ant, smith and Kevin.
   - Broad niches: 1–2K.
   - Passionate niches: 3–10K.
   - Bangers: 10–20K.
   - Low per mill = change the angle, not necessarily kill the product [notmanii 03-02].
4. **Retention graph** (Instagram insights): find the second where viewers leave, cut or replace that clip, repost [Ant 09-07, notmanii 11-12].
5. **Shopify funnel** [Ant guest 08-01]: add to cart 5–8%, checkout 2–4%, purchase 1–3%. Facebook usually converts around 0.5–1%.

**No one uses a "views after X hours" rule.** They judge by the next morning or the next day, against the account's average.

## 2. How they track (barely covered, so nobody has a real system)

- Ant: no spreadsheet. He checks Shopify a few times a day, Instagram post insights (audience country plus retention), and does a "post-mortem" per product: concepts used, competitors, outliers, comment ratio, targeting [Ant 04-04].
- smith-rees: **a Google Sheet per creator, sorted by views, with orders, commission and country columns.** Creators are judged on views vs orders, and a creator with the most views but no sales gets fired [smith 07-10]. Real conversion rate = Shopify sessions filtered to US/UK/CA/AU/DE/FR only [smith 05-05].
- Kevin: reads the profile grid, numbers each video and colour-codes it by concept type to count which concept hits [Kevin BP]. He also keeps a profit sheet.
- Spencer (paid ads, but the best system):
  - The file name encodes batch / idea / format / new-vs-iteration / editor / version, so results roll up by any of them.
  - Each creative is labelled after 7 days: breakthrough / winner / loser. Losers almost never come back (36 of 42 retested losers stayed dead).
  - The spreadsheet calculates the hit rate.
- Team: daily check-ins with creators, one doc per creator (product, accounts, videos to copy 1:1, texts, sounds) [Ant guest Kane 08-04].

**→ The gap is exactly what we want to build:** one place where every posted video has its link, account, product, concept and variable changed, plus views over time.

## 3. How they double down

**Daily mix once a product has an outlier:**
- Ant: 3 a day = 2 split tests + 1 new concept. 5 a day = 2–3 split tests + 2–3 new.
- notmanii / Manny: of 6 a day, about 4 are "damn near the same video" and 1–2 are new. "Most 100K weeks are people doubling down… 100 variations."
- Spencer (paid): 76% of spend went to **iterations of their own winners**, 22% to new ideas, 1% to copies.

**Split-test method** (same as our SOP):
- Change ONE variable per copy: text hook, sound, visual hook (first 2–3 clips), background, movement.
- Keep the winners, then test the next variable.
- Kevin's order: text hook → audio → background → hand movements → length. "Most of the time switching the audio does the job."
- Re-make each variant as a new edit; never re-export the same file [Ant 02-27].

**Other levers:**
- Change the avatar (other gender, other age, mom → dad) [notmanii 08-04, smith 09-27].
- Change the location (1.8M → 3.4M by moving it to a beach).
- Combine 2 winning formats into one (about 6M and about 40M views) [Ant 04-22, 10-02].
- Re-niche the hook word ("moms" → "girlfriends", "Rapunzel lover" → "princess lover").
- Trim to where viewers drop off. Mirror the video.
- New product variants or new niches for the same product (a cross necklace kept running 14 months: Christian → goth → Y2K → punk).

**Reposting:**
- IG: Ant says don't repost on IG except as trial reels. Kevin says a 1:1 repost 2–3 days later works "8 of 10 times". They disagree.
- FB: reposting works. Repost the most viral video every 2–3 days, 1:1 or with one emoji changed.
- TikTok: never reuse clips.

**Platform life:** a format lasts weeks on IG/FB and about 1 week on TikTok. "Products don't die, concepts do."

## 4. Posting

- 3–6 videos a day per product account. Up to 20 a day on IG/TikTok. FB max about 6 a day.
- Products at once: solo 3–5. With a team, 20–35 a month.
- Posting time doesn't matter (a 2am post made a $4K day). Don't use the scheduler (Kevin: "never get views if I schedule").
- No warm-up (Ant, notmanii, jake) vs keep aged warm accounts ready (smith). Never link IG to FB.
- Upload manually to each platform. Don't use Meta's cross-post toggle.
- Call to action: story every 24h + "link in bio" + pinned highlight, link in the caption on FB.

## 5. Targeting / country

**How they check:** only the in-app insights.
- IG post insights → audience → top countries.
- FB professional dashboard.
- Rule of thumb: if the US isn't in the top 5 after day 1 → new account [notmanii 11-07]. More than half from Mexico/Spain with about 10% US → fried [Ant 02-27].

**Fixes on every post:**
1. Add a US city as the location (NYC, Miami, LA, Tampa). Ant says this fixed 7 of 10 accounts.
2. Set the IG minimum age to 25 for low-value countries (Settings → Business tools).
3. Block countries on FB Pages: India, Philippines, Bangladesh, Egypt, Nigeria, South America. Expect a 2–3 day dip. Never block US, CA, UK, AU, DE, FR, NL, SE, CH, NZ or IT.

**US cues inside the video:**
- A US flag in the first frame or background (one video went from 5% to 60% US).
- Songs by US artists. Country music gives about 98% US.
- Check a sound's recent videos and commenters before using it. Avoid phonk, anime, soccer and non-English sounds.
- An avatar that looks like the buyer.

**Patience:** the first ~8 posts often have bad targeting, which fixes around post 15–18. Drop the account if it's still bad by 8–20 posts.

**Some bad targeting is OK if it converts**, e.g. 30% FR, 20% US, 10% DE was still profitable.

## 6. Scaling the winner

**Gate:** about $10K made, or $2–3K days [Ant]. Kevin: $50–100K over 6–8 months before "scaling".

**Become all the competitors: 3–5 accounts on one winner by day 3** [Ant 08-16]:
- Account 1: copy the competitor 1:1 plus split tests.
- Account 2: a new angle.
- Account 3: a new niche or audience (e.g. grandparents, from the comments).
- Account 4: new concepts.
- Account 5: Germany or another language.

Claimed: $80K in 4 days, and 4 extra accounts at about 200K views each took $1K days to $10K days.

**Countries:**
- Germany is "slept on": translate the captions naturally. They disagree on music (keep English music vs local music).
- Results vary. One student did $105K in a month from DE + ES; others got 1M views in FR/NL with 0 sales.

**People:**
- Creators come at about $20–50K/month: 15–35% commission or about $800–1K/month retainer for 3 videos a day.
- Owners keep access to every account (Ant lost 3 creator accounts).

**Backend:** Kevin uses upsells, bundles and an email abandoned-cart flow. smith-rees: product reviews on the store raised revenue per 1M views from $3K to $8K.

---

## What this means for us

### Tracking feature (to build)

Per posted video, the Hub needs:
- link, account, product, concept (C-number)
- parent video + which variable changed (text / sound / visual hook / background / movement / avatar / location)
- views over time (at about 24h, 48h, 72h, 7d)
- comments (and buy-intent comments if possible)
- post date

Then show:
- each account's average, with **outliers flagged automatically** (for example 3× the account's average)
- product status vs the kill rule ("9 of 15 videos, no outlier yet")
- which variable won, per split-test family (that already ties to Winner/Iterate marks + variations)
- per product: Shopify revenue ÷ total views = **$ per 1M views**

### Current state (2026-12-21)

**142 videos are marked posted in the Hub and 0 have a post link.** So today we can't see the performance of any of our videos.

Posted per product:
- Crystal ball photo 28
- Door Cover 23
- Bible book light 21
- Teacher High-Top Sneakers 14
- Custom wooden photo art 12
- Custom Photo Fridge Magnet 11
- DogsMask 9
- Green Monster shoes 9
- Monster x GTA6 8
- Baby Handprint Keepsake Frame 7

Fill in links + views here or in the Hub once the account handles are known.

### Can Apify see the country?

**No.** Apify only gets public data: views (plays), likes, comments, caption, post time, music, and the location tag if one was added.

Audience country is private to the account owner:
- Instagram app → reel → View insights → audience/top countries. That's account-level, and per reel where Instagram shows it.
- The Instagram Graph API (our Instagram Login) gives account-level audience demographics by country.

So the country check = the poster checks insights on the phone, or the Hub reads it through Instagram Login.
