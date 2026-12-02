# Camera photo keychain (custom photo)

- **What it is:** a clear acrylic keychain printed to look like a compact digital camera (back view, with buttons and a "MENU" label). The customer's photo shows on the camera "screen", and it has a split ring on top. It ships with a protective film (remove it for clarity), and there are 4 styles. It does NOT take photos.
- **Reference photo:** the supplier listing screenshot from the operator (2026-11-30) shows two girls making a heart with their hands, plus the caption "Comes with protective film – remove before use for better clarity."
- **Planned price:** buy at about $5, sell at about $20.
- **Hub:** not created yet (no Hub product id).

## Research 2026-11-30 (Apify + Meta Ad Library)

- **Data pulled:**
  - TikTok search (Apify `clockworks~tiktok-scraper`): 4 queries ("custom photo keychain", "camera keychain photo", "personalized keychain gift", "photo keychain gift for boyfriend"). That gave 120 videos from 106 accounts, 80.8M plays in total. Median is 107k plays; 19 videos have 1M+ and 26 have 500k+.
  - Instagram hashtags (Apify `apify~instagram-hashtag-scraper`): #customkeychain #photokeychain #camerakeychain #personalizedkeychain. That gave 91 reels from 87 accounts. Instagram hides play counts on most of them; the median is 403 likes.
  - Facebook Ad Library (US, videos, "custom photo keychain", sorted by impressions): about 22,000 ads match. I scraped the top 128 (about 25 advertisers).
- **Raw data:** `/tmp/kc-research/raw/` (temporary). The 45 downloaded videos are in `inspiration/` and their notes are in `library.json`.
- **How audiences were sorted:** keywords in the caption plus a manual check of every video over about 50k plays. The 45 downloaded videos were then re-checked from their frame grids. Small counts per half-year mean the trend lines are a direction, not proof.

### Audience split, TikTok (share of videos · median plays · trend from 2026 H1 to H2)
- Couples / boyfriend-girlfriend: **34%** · 103k · 162k → 60k, **falling**. OVER-TARGETED.
- General "gift idea" / Christmas: 19% · 109k · 56k → 128k, up for the season. MODERATE.
- Camera & gadget lovers / aesthetic girls: 18% · 139k (top 11.7M) · 328k → 60k, cooling. Almost all of these are WORKING mini cameras, not our product. MODERATE, and risky.
- DIY / crafters: 13% · 81k. They are not buyers.
- Event / photo-booth businesses (B2B): 8% · 130k · 130k → 38k, falling. They are not our buyers.
- Best friends / besties: 4% · 59k. FRESH but weak.
- Graduation / school memories: **2% · median 4.25M** (both videos 2.6M+). FRESH and big.
- Parents / moms with baby photos: **2% · median 498k** (975k top). FRESH.
- Memorial / pets: about 1% organic. FRESH organically, but HEATING UP on paid ads (see below).
- Grandparents: **0 videos found**. Untested white space.

### Audience split, Facebook ads (top 128 by impressions; 85 with readable copy)
- General "turn your photo into a keychain" / sale promos (mostly 3D-figure brands like My 3D Figure, SnapFig, Soufeel, Dodowish): **76%**, but only 7 of 65 are still active. That wave is over: My 3D Figure stopped all its ads by Jul 2026, and SnapFig got disabled.
- Couples / loved one: 11% (2 of 9 active).
- Memorial (pets + family): 7%, but **5 of 6 are active**, all started Sep–Oct 2026 (Gift Soul ×4, Pawfect House, Silvercut). This is the growing paid angle.
- Pets (alive): 4% (0 active). Parents / family: 2% (Woohops 42 copies, Happary 14; both stopped in May and Aug 2026).
- **Longest-running winner:** Dodowish's "Turn 1 photo into a custom portrait keychain" has run since 12 Apr 2026 (7+ months) with 37 copies.

### Price check
- Personalized photo keychains in shops cost $4–13: Walmart, PersonalizationMall $7.69, Etsy $5–20. A camera-shaped multi-photo keyring (TINYSOME) is $8.50 on Walmart.
- Necklace Offical's FB ads ran "From $15.95". The 3D-figure brands charge "From $25.95".
- Working keychain cameras (the big viral videos) cost $17–40; Kodak Charmera is $34.99–39.99.
- **Verdict:** $20 for a single flat acrylic keychain is at the very top of the range. It works as a gift bundle: 2-pack (his & hers, bestie pair, grandma + mom) for $19.99, or a single for $14.99–16.99. It also needs a gift box/card and fast shipping.

### Risks
- "Camera keychain" viewers expect a working camera. Say clearly that it **keeps** photos and doesn't take them (cretebliss: "A camera that doesn't take pictures… it keeps them").
- Print quality / glare: the protective film has to come off before filming.

### What the viral videos look like (45 downloaded, notes in library.json)
- **Hands only, one shot:** close-up on the product in a palm or both hands, one caption on screen the whole video, a love song or "memories" song, no voiceover. This hits 1–2M even on accounts with under 25k followers (mistaprints, gwynibear).
- **The hook names a person or occasion:** "POV: your boyfriend is thoughtful", "best graduation gift", "what she expects on Feb 14th", "a wedding favor they'll actually keep".
- **Proof it's personalized in about 1 second:** the original photo shown next to the finished keychain.
- **A reveal pulls viewers through:** photo slides out (kahelmanu), album unfolds into a 13-photo strip (kecotienda), film strip pulled out, flip screen.
- **Extra beats:** size check next to AirPods or a thumb, clipped onto a bag or keys at the end, satisfying making-of (laser, press), "how to order with your photo".
- **Settings:** clean table, satin, café, warm lamp, gift box, Christmas bokeh. Two winners (vibe-cove, woohops) look AI-made or like mockups.
- **Closest to our product:** kahelmanu 162k (3D camera, photo slides out), kecotienda 225k (camera that unfolds into 13 photos), arcoiris 49k, cretebliss 4k (baby photo, "a camera that doesn't take pictures… it keeps them").
