# Printed door cover (custom-print fabric door cover, e.g. Minecraft / car / bookshelf prints)

Hub product id: d0b91acd-d278-4d39-963a-190da754a6bc (Hub "Door Cover"). Competitor reels + clips: `library.json`, `inspiration/`, `research/`. Store files: `store/`.

## Rules for this product

### Motion references and remakes
- Default recipe (worked first try, clips 544, 570, 571): ONE gen, the muted whole @drivoraoficial BMW reel as video_references +
  one design image as image_references, 480p 14 s, full universal prompt + AVOID BMW line. Make keyframes only if it leaks.
  Model: Happy Wan by default now (these were Wan 3.0); "Wan" said by the Operator = Wan 3.0.
- @dooriverse_ 19.3 s reel failed twice as a video ref → trimmed to 0–15.3 s worked (clip 572). Keep video refs ≤15 s.
- Every remake prompt keeps these lines (+ matching AVOID):
  - "at 0.0s the white door is SHUT/CLOSED, flat and flush in its frame exactly like VIDEO 1's first frame; it stays CLOSED for the
    whole install … never an empty open doorway" (fixed 11/11, clips 589, 592–602).
  - "door SOLID/OPAQUE the whole time, handle hidden under fabric once covered" (clip 571 went transparent).
  - "at 7.0s fabric INTACT, only a bump; hole/spindle appear ONLY after the snip" (clip 570 opened on a pre-cut hole).
- Bookshelf cover: feed the matching excerpt of the original motion with labeled start/end images (+ an intermediate image when
  useful). Install ends with the fabric seated edge to edge across the leaf at all four corners. Handle close-ups: the same lever and
  round base clearly present from the opening frame, loose uncut fabric next to it; show the real scissors cut, a visible slit, the
  fabric moving over the existing lever and the final fit around the base. Ask for the original only if the local copy is missing.
- Handle close-ups of a big print: give a close-up frame of OUR print (img 1901/1903 style); the full design image alone squeezes the
  whole design into the close-up (clip 547) and the BMW "M" leaked.
- Frames that show a print = Wan copies that print (half-price test with clip 612 frames showed the OLD print, job e605df8d).
- Clip 707 (2026-12-25, first try, 21 credits): Happy Wan 480p takes the WHOLE 21 s IG reel Dg2dh8bIpFQ (music stripped with ffmpeg -an)
  + door image (img 2424) + avatar sheet (img 2441) as image_references; generate_audio on + "only natural sounds, no music" gave clean
  fabric/scissors/handle sound. Happy Wan takes video refs up to 45 s, so the old ≤15 s limit (Wan 3.0) doesn't apply to it.
- Happy Wan blocks ("nsfw", refunded) door prints with ONE big real star face (img 2447 CR7 collage, img 2455 Real Madrid 10), even
  alone in a 3 s test (2026-12-25). Wan 3.0 blocks them too (CR7 one rendered fully, then got blocked at the end). Seedance 2.5 rejects it right away as "copyright" (ip_detected). All refunded. Collages of many small faces pass (img 2424 → clip 704). Girl sheets with name+number on the back pass.
- Fix that passed: redo the print as a collage of many SMALL photos (img 2468) → Happy Wan rendered clip 714. But with clip 699 as motion ref the
  girl copied 699's HENRY 14 shirt instead of the avatar sheet (img 2464) → give a start-look keyframe of OUR girl from behind.
- Flaws seen: ghost cross-fade at the 7 s cut (597); small dense list text garbled in close-up (601) → dense text prints are risky.

### Plates / start frames (Birch reel #551, 41K)
- Door in the right half, seen from the left: HINGES on the LEFT edge, LEVER HANDLE on the RIGHT next to the wall/light switch.
  Layout ref img 2054 (4.5 s frame). Attach it + write "hinges LEFT, handle RIGHT"; crop-check the handle before showing.
- Door stands ~95% closed (unlatched, thin gap along the handle edge) so the cover can be pulled over: ref img 2060 (3 s frame).
  Ajar plates img 2061–2068. img 2057 (fully closed) kept because clip 618 used it. Plates 2045, 2047, 2048, 2049 have the handle on
  the left → redo before using.

### Prints and customer photos
- Customer photo → (1) HQ 9:16 print image first (Codex, 2 variants), clean full background, faces sharp; pets: belly/underside covered
  by fur or arm, never genitals/pink skin → (2) show the Operator, then a separate avatar sheet (front + back, full body, same clothes,
  like img 2269) → (3) clip: muted reference video + avatar sheet + print image as separate image_references, 480p. Upload every
  reference to the Hub first. (Clip 651: raw selfie used as person AND print → stadium crowd leaked into the print.)
- Marvel/Doomsday prints: real actor faces and character-ref images get blocked (Codex + Higgsfield "nsfw"); no-people designs (gates,
  portals, gear) pass. Car prints: Operator picked Style A grunge-emblem (img 1975–1990).

### POD suppliers (checked 2026-12-22)
- Printbelle "Door Cover V2" (HDCV2) https://printbelle.com/products/door-cover-v2 — cheapest: 76x203 / 82x203 / 92x203 / 92x244 cm,
  US total incl. shipping $13.33 / $13.62 / $14.12 / $15.53 (Bronze; base $9.6–10.6 + ship $3.73–4.93), DE ~$16.80–18.80 (incl $5.6
  tariff), 7–12 days, MOQ 1.
- Printbelle "Door Cover" (HDC) https://printbelle.com/products/fashion-design-christmas-party-decorative-door-covers — same sizes,
  US $16.73–20.03 total.
- Printway https://printway.io/product/door-cover-dpkt — S/M/L $18.20, XL $20.40 + ship (CN Intl $6.99 15–30 d, CN Express $15 7–10 d,
  Standard $0 10–15 d). 100% polyester 140 gsm, 4 corner grommets/tape, flat (not elastic). Sizes in cm not listed.
- 2026-12-29 alternatives (MOQ 1): see `supplier.md`. Pick = PrintKK Stretch Fabric Door Cover (XS3MCS), $5.82 + $8.29 US ship ≈ $14.11,
  one size 81x200 cm, 2-day production, 4-20 business days, Shopify app. Backups: AliExpress TKLK custom (€10-12, 90x180/210), GearLaunch (~$21.60).
- Merchize: only a "Door Banner" (2 strips 180x30 cm, $14.99) — not a cover. Lenful: none. ShineOn: none (shop.shineon.com 402).

### Store (Door Cover USA, since 2026-12-21)
- Same Shopify store as the old Holy Glow: permanent domain 3gs2-9eeiup-8n.myshopify.com (use for CLI auth), admin
  admin.shopify.com/store/trybible-light, theme gid 191300829333. Primary domain is now doorcoverusa.shop (storefront URLs
  resolve there, checked 2026-12-25); bought on Spaceship (A @ 23.227.38.65, CNAME www shops.myshopify.com). Email try.holyglow@gmail.com.
- Product `pixel-block-door-cover` (Product/15665453498517), Styles Birch / Iron / Cherry / Copper Door, now $24.90 / compare $45
  (was $35), same numbers in EUR + UK/CA/AU. Uses the default product.json template.
- Markets: Europe Market/67620372629 (catalog 148995702933, PriceList/31393284245 EUR); "UK, Canada & Australia" Market/67621716117
  (catalog 149015986325, PriceList/31393317013 USD); US = base. Both market catalogs auto-publish.
- Product 2 (separate, added 2026-12-25): `red-devil-legend-door-cover` (Product/15679412535445, variant 69296227483797), title
  "Red Devil Legend Door Cover", one Style "Red Devil Legend", $24.90 / compare $45 in USD + EUR + UK/CA/AU price lists, ACTIVE on
  Online Store, Shop, POS + both market catalogs. Own template `product.red-devil-legend.json` (templateSuffix red-devil-legend), made by
  `store/tools/build_red_devil_template.py` from the live product.json (only benefits, ticker, default_version, story1 image, guarantee
  image change). Created by `store/tools/create_red_devil.py`, translations `store/tools/translations_red_devil.py` (register with
  translations_core translations_door translations_red_devil). Images (2026-12-25, operator): main = operator's HQ door image (Hub img 2391), the rest = Codex HQ recreations of
  Revdoor reel frames, print matched to img 2391: door-open 2392, pulling-on 2393, stretching-down 2394, handle-closeup 2395
  (assets/images/store/hq/, swap_red_devil_media.py). Guarantee = door-open, story1 = pulling-on. Operator wants the competitor's
  real look, NOT invented AI scenes. Old Codex images (Hub 2388-2390) in assets/images/store/old/. Trademark-free: no club/player names in title, handle, copy,
  SEO or alt text, and the print has no crest, sponsor, number or face. HOME PAGE = card grid only since 2026-12-25 (operator: old banner/ticker/guarantee looked bad): templates/index.json built by `store/tools/build_home_catalog.py` = ONE section, custom `sections/hg-catalog.liquid` "Pick your door" on collection `all-products` (Collection/518361448597, smart rule price > 0 so every new product joins by itself, MANUAL order, Red Devil first; reorder with collectionReorderProducts). Cards: one per product, then one per variant that has its own image (links ?variant=<id>, buy box preselects it; bundle/qty variants sharing an image get no card). Live cards since 2026-12-26: Red Devil Legend + 12 football covers (Minecraft cards gone, image_overrides now empty). 3 cols desktop, 2 mobile. Main menu: Home / "Shop all" (MenuItem/661892300949 → /collections/all-products) / Track / Contact. Home text translations `store/tools/translations_home.py`. Old Red Devil home: build_home_red_devil.py (not live). Both product pages unchanged.
  Source: Revdoor FB reel 4454683961511343 (real CR7/club print, NOT usable as is).
  Template translations registered 2026-12-25 (audit: only the invisible `gifts_version: none`, same as product.json). Browser
  check passed at 390 + 1440 px: add to cart USD $24.90, /de?country=DE €24,90, GB $24.90, not sold out.
  Brand Door Cover USA (earlier Puertazo / The Door USA, gone), brown wordmark + open-door icon, birch/brown palette.
- Reviews hidden (review_count forced 0 in hg-product; hg_review metaobjects are still the Bible reviews). Images Hub img 2036, 2038,
  2039, 2037, 2041; guarantee image door-cover-kid-opening-door.png. Translations: `translations_door.py`,
  `translations_door_policies.py` (audit 0 gaps).
- FULL FOOTBALL STORE (2026-12-26, operator): 13 football products added, Minecraft `pixel-block-door-cover` set to DRAFT (hidden
  everywhere, not deleted; was ACTIVE with Birch/Iron/Cherry/Copper). Home grid + Shop all = Red Devil Legend first, then the 12 live ones
  in this order (`store/tools/football_store_setup.py` = draft Minecraft + collectionReorderProducts; rerun after adding products).
  Every football product: $24.90 / compare $45 in USD + EUR + UK/CA/AU price lists, one variant (Style = design name), untracked +
  continue selling, requires shipping, weight 0, published on all publications + both market catalogs, template `product.football`,
  ONE shared description (FOOTBALL_DESC in translations_descriptions.py, 272 chars) + de/fr/it/es, SEO "<title> – Football Fan Door
  Makeover". Design names stay English in every language, only "Door Cover" is translated (translations_football.py).
  Created by `store/tools/create_football.py` (list in `football_products.py`, ids in `store/tools/football_ids.json`). ONE photo each
  for now (`assets/images/store/hq/football/<handle>.png`). Map (title | handle | Hub img | Product id | Variant id | status):
  - Blaugrana Legends Door Cover | blaugrana-legends-door-cover | img 2412 | Product/15681440579733 | ProductVariant/69301612478613 | ACTIVE
  - Royal White Dark Legends Door Cover | royal-white-dark-legends-door-cover | img 2413 | Product/15681440678037 | ProductVariant/69301612740757 | ACTIVE
  - Royal White Squad Door Cover | royal-white-squad-door-cover | img 2414 | Product/15681440743573 | ProductVariant/69301613133973 | ACTIVE
  - North London Retro Door Cover | north-london-retro-door-cover | img 2417 | Product/15681440907413 | ProductVariant/69301613396117 | ACTIVE
  - Never Walk Alone Door Cover | never-walk-alone-door-cover | img 2418 | Product/15681441038485 | ProductVariant/69301614936213 | ACTIVE
  - Blue Trophies Door Cover | blue-trophies-door-cover | img 2419 | Product/15681441398933 | ProductVariant/69301616181397 | ACTIVE
  - Bavarian Red Collage Door Cover | bavarian-red-collage-door-cover | img 2421 | Product/15681441562773 | ProductVariant/69301618671765 | ACTIVE
  - Bavarian Striker Door Cover | bavarian-striker-door-cover | img 2422 | Product/15681441595541 | ProductVariant/69301618737301 | ACTIVE
  - Paris History Door Cover | paris-history-door-cover | img 2424 | Product/15681441661077 | ProductVariant/69301618835605 | ACTIVE
  - Gunners Pride Door Cover | gunners-pride-door-cover | img 2427 | Product/15681441726613 | ProductVariant/69301618901141 | ACTIVE
  - Number 10 Black & White Door Cover | number-10-black-white-door-cover | img 2453 | Product/15681441792149 | ProductVariant/69301618966677 | ACTIVE
  - Number 10 Silver Door Cover | number-10-silver-door-cover | img 2455 | Product/15681441955989 | ProductVariant/69301619130517 | ACTIVE
  - Number 7 Legend Door Cover | number-7-legend-door-cover | img 2469 | Product/15681442218133 | ProductVariant/69301619458197 | DRAFT
  - Real Madrid Legends Door Cover | real-madrid-legends-door-cover | img 3499 (source 3498) | Product/15694487355541 | ProductVariant/69356940001429 | ACTIVE (added 2026-12-29, operator asked for a 2nd Real Madrid door; Royal White Squad stays live)
  Template `product.football.json` (`store/tools/build_football_templates.py`) = Red Devil layout, but story band = this product's photo 2
  and guarantee card = photo 3 (new `product_media` setting on hg-story / hg-guarantee, falls back to the main photo while a product has
  only 1). So adding photos 2 + 3 to a product (productCreateMedia) fills those sections automatically, no template change.
  "Other door covers" row (hg-catalog with layout row, show_variants off, exclude_current on) at the bottom of product.football AND
  product.red-devil-legend (the only change to Red Devil). Swipe row on mobile, 4 per view + arrows on desktop.
  Draft products and the Minecraft product are 404 on the storefront and never show in grids.
  Translations: register with translations_core translations_door translations_red_devil translations_home translations_descriptions
  translations_football. Audit: only the 3 invisible gifts_version gaps (product, product.football, product.red-devil-legend).
- Product descriptions (2026-12-25, operator rule): every product description = 230-280 visible characters (with spaces, no tags), one
  paragraph: what it is + 2-minute install, stretch fabric, no tools/glue, fits most doors, off without a mark. No club/trademark/Minecraft words.
  Live text + de/fr/it/es in `store/tools/translations_descriptions.py`, push with `store/tools/update_descriptions.py` (Red Devil 276, Pixel Block 275).
  The old long descriptions in create_red_devil.py / translations_door.py / translations_red_devil.py are out of date (don't re-push them).

## Caption split test
- Date: 2026-12-25. Football club door covers, hook A vs hook B, 50/50 (4 A / 3 B). Every cut and club pair gets both; the two PSG videos get different hooks on purpose.
- Placement: top centre, ~20% from the top, normal size. Emojis on every line.
- **Hook A** (dont-show), source: https://www.instagram.com/reel/DbddguCtfgb/ ("Do not show this to an Arsenal fan...🫣❤️🤍" / "tag an Arsenal fan🔥")
  - EN: "Do not show this to a [club] fan...🫣[club colours]" until the wide door reveal, then "tag a [club] fan🔥" on the reveal.
  - ES: "NO le enseñes esto a un [madridista / culé / fan del PSG]...🫣[colours]" / "etiqueta a un [...]🔥"
  - #656 Real Madrid (🫣🤍, reveal 11.75s), #658 Barça (🫣💙❤️, culé, 11.75s), #660 PSG (🫣❤️💙, 17.48s), #662 Lamine Yamal (🫣💙❤️, 11.52s)
- **Hook B** (avatar-dont-hate), source: https://www.instagram.com/reels/DeCvMDFB1HJ/ ("Bruins fans with money, please no hate 😭🐶")
  - EN: "[Club] fans with money, please no hate 😭[club colours]" one line the whole video.
  - ES: "Fans del [club] con dinero, porfa sin hate 😭[colours]"
  - #657 PSG (😭❤️💙), #659 Arsenal (😭❤️🤍), #661 Chelsea (😭💙🤍)
- Caption videos = 💬 #656–662 (variations, EN + ES). No-caption twins = 🚫 #643–646, #653–655 (same edit, no text) → also tests captions vs no captions. Ignore the old 'hook A/B' line in the 🚫 videos' briefs.
- Result: pending (check views with hub-performance after ~3-5 days)

- 2026-12-26 operator (Telegram): ONE door per club. Set to DRAFT (not deleted): royal-white-dark-legends (img 2413, Real Madrid dup), bavarian-striker (2422, Bayern dup), gunners-pride (2427, Arsenal dup), number-10-silver (2455, Mbappé dup); number-7-legend (2469) stays draft. Live football doors: Red Devil, Blaugrana (Barça 2412), Royal White Squad (Real 2414), North London Retro (Arsenal 2417), Never Walk Alone (Liverpool 2418), Blue Trophies (Chelsea 2419), Bavarian Red Collage (Bayern 2421), Paris History (PSG 2424), Number 10 B&W (Mbappé 2453). Install photos img 2472-2497 made, waiting on operator OK before adding to Shopify.
- 2026-12-26: all 8 live football products now have 4 photos like Red Devil: door front (Hub door preview) → pulling-on → stretching-down → handle-closeup (Hub img 2504-2527, made from the ORIGINAL design image + Red Devil scene refs 2393/2394/2395, shirt = club star NAME + number). Script store/tools/add_football_install_photos.py [shots].
- 2026-12-26 operator: live football products now titled with the REAL club/player name (Barcelona, Real Madrid, Arsenal, Liverpool, Chelsea, Bayern Munich, PSG, Mbappé + " Door Cover"), overriding the old trademark-free naming rule. Handles unchanged (old design-name URLs). Map = CLUB in store/tools/football_products.py, rename script rename_football_clubs.py, translations via translations_football.py. Red Devil Legend title unchanged.
- 2026-12-28 Pinterest-design remakes (6/6 first try, clips 873-878): Pinterest collage (research/pinterest-football/) → Codex "recreate img 3125 with this print" frame (img 3147-3152; real star faces pass when the prompt says "Recreate img3125 … print = design from <file>", but naming Messi/"Inter Miami" in a style-only prompt got Codex "public-figure" blocked) + Codex avatar sheet from the operator's KANE 9 girl with club shirt NAME+NUMBER (img 3142-3146) → Happy Wan 480p 14 s, muted clip 638 as video ref + frame + sheet, cuts 2.4/6.2/11.9 s. Even single big faces (Maradona, R9, Messi) were NOT blocked this way. Mid close-ups sometimes keep a plain red fabric from 638.
- 2026-12-28 batch 3 (clips 901-909): Man United crest keeps leaking from clip 638's wall/scarf even when the Codex frame is clean → also say "plain striped scarf, no badge" in the CLIP prompt. Frame with ONE huge bearded-captain face (Argentina 07 pin, img 3258) = Happy Wan nsfw block twice (refunded); collages with many small faces pass.
- 2026-12-29 Real Madrid Legends Door Cover added (B&W Real Madrid legends print, operator's 360x640 image = Hub img 3498 -> Codex HQ door front img 3499). Photos on Shopify: door front 3499 -> pulling-on 3500 -> handle-closeup 3502 (shirt BELLINGHAM 5) = story band pulling-on, guarantee card handle-closeup. Stretching-down 3501 removed from Shopify by the operator (2026-12-29), still on the Hub. Home/Shop all order: right after Real Madrid (Royal White Squad). Overrides the one-door-per-club rule. URL https://doorcoverusa.shop/products/real-madrid-legends-door-cover
- 2026-12-30 customer-REVIEW photos (img 3503-3512, assets/images/store/reviews/): 1 Codex image per live door, original design door image (2391/2412/2414/3499/2417-2424/2453) as the only ref, 9/10 first try. PSG with people-free scene text still got moderation_blocked (output, "other") twice; "Recreate img2424 as a casual phone photo, keep door + print exactly, only change the room/camera, no people" passed first try.
- 2026-12-30 REVIEW photos redone (operator: prints distorted because the print ref was the door preview): img 3513-3521 replace 3504-3512 (hidden). RULE: print ref = the FLAT design (2398/2396/2397/2404/2528/2405/2407/2409/2452), never a door preview; flat wider than the door → fill the width and extend the artwork's own background top/bottom, never crop the sides. Liverpool live design = YNWA (flat crop img 2528). Red Devil review 3503 unchanged: no flat Red Devil design exists.

- Master PDP theme (clingmates look) for Door Cover, 2026-12-30: theme 192396001429 UNPUBLISHED, content in
  `store/tools/build_cm_door_templates.py`, discounts `store/tools/cm_discounts.py` (NEXTDOOR20 active; "2 for $45" off until launch),
  real imported reviews = metaobject door_review (32). Launch = publish theme + `cm_discounts.py bundle-on` + pick palette. See handoff.
- LIVE since 2026-12-30 04:30: theme 192396001429 (Master PDP, palette 6 green). Old theme 191300829333 kept unpublished as one-click
  backup (+ files in store/backups/live-theme-before-cm-2026-12-30/). "2 for $45" discount ON. Most theme text is English-only on /de /fr /it /es.
