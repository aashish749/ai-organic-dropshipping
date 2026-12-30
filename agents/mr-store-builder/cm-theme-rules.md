# CM master theme: operator rules (read before ANY change, add every new operator decision here)

The "CM" theme = our own copy of the clingmates.com product page look (own code, NOT Shrine's files).
LIVE on Door Cover USA since 2026-12-30 (theme 192396001429, MAIN). Old theme 191300829333 kept unpublished = one-click backup
(files: products/printed-door-cover/store/backups/live-theme-before-cm-2026-12-30/).

## Where things live (change only here, then push)
- Theme code: `products/custom-hoodie/store/theme/` (sections cm-*.liquid, assets/cm.css = all colors/fonts as vars at the top, assets/cm.js).
  Push: `python3 products/custom-hoodie/store/tools/push_theme.py <files>` (TID inside = the theme id).
- Door Cover page content: `products/printed-door-cover/store/tools/build_cm_door_templates.py` -> writes product.json =
  product.football.json = product.red-devil-legend.json (ONE layout for every door cover), index.json, header/footer groups.
  Never edit those JSON files by hand or in the theme editor without updating the builder.
- Discounts: `products/printed-door-cover/store/tools/cm_discounts.py` (ids in cm_discount_ids.json).
- Theme images: `products/printed-door-cover/store/theme-cm-assets/web/` -> Shopify Files (ids custom-hoodie/store/tools/door_files.json).

## Look
- Palette 6 (cream + forest green) is FINAL and the default. All selected/active states are green (selected tier + radio, chosen
  design, active dots, gallery thumb, review chips). `?palette=N` only previews one page view, never stored.
- Fonts: Poppins (theme setting type_font). Door Cover USA logo (shop_images/doorcoverusa-logo.png) in the header.
- Countdown bar: "NEW YEAR SALE" + real end date (2027-01-04 23:59), never a resetting timer.
- Second bar: "BUY 2 TO GET FREE SHIPPING" (translated de/fr/it/es on the theme), one message, NOT scrolling (no marquee).
- Gallery = each product's own Shopify photos, 3:4 shape.

## Offer
- Buy 1 = $24.90 (compare $45) + shipping ($5 / €5). Buy 2 = $45 total (compare $90), BEST VALUE, preselected, FREE shipping.
- $45 is real at checkout: automatic discount "Door covers: 2 for $45" (9.64% on collection all-products, min 2) + existing
  "Free shipping on 2+ items" (min qty 2, all countries). Same numbers in EUR; UK/CA/AU market is USD.
- Gifts (written on the order as line-item property "Free gifts", never as $0 products):
  1 Shipping Protection (free reship if lost or damaged in transit), 2 Lifetime Fit Guarantee (free replacement if it doesn't fit),
  3 Priority Production (printed first). Codex gift images.
- Buy 1 unlocks ONLY Shipping Protection (ticked); Free shipping, Lifetime Fit Guarantee and Priority Production show LOCKED.
  Buy 2 unlocks all 3 + free shipping. NEXTDOOR20 / "20% off next design" removed and the code deactivated.
- Buy 2 box: gifts row first, then the 2nd-design chooser.
- 2nd-design chooser: designs from collection all-products (default = same design). ONE tap on a thumbnail selects it (green border
  + ✓ badge) AND opens the big view; big view = big image, name, price, swipe/arrows, large green button always visible at the bottom;
  under the thumbnails a line "2nd door: <design> ✓ Change". The chosen design is what goes in the cart (2 lines if different).
- Urgency line under Add to cart: "Sale ends in [timer] then back to full price" tied to the countdown end date. No emoji.
  Never "ships in 24h" (we can't).

## Social proof
- Reviews = REAL reviews only (metaobject door_review, imported from other sellers of the same product: DoorFoto + fan set).
  Real names exactly as on the source, NO review photos (the Christmas-print photos were removed), no reviews without a real name,
  verified=false, no dates. Never write or reword review text; only shorten by cutting words. No "Write a review" button.
  Stars line = real average + count from door_review.
- Mini testimonials (3, near the buy box): real review text + real names (Terry W., Dennis R., Steven C.) with the operator-chosen
  Codex avatars Hub 3547 / 3542 / 3549 (round, face crop). No Pinterest or stranger photos, no stock photos.
- "See it in real rooms" = 14 Codex room images (Hub 3562-3576 minus 3569), right ABOVE the reviews, tap to enlarge. Not labelled as
  customer photos, never attached to reviews. "Made for fan rooms" row in the buy box = AI room photos, no counts.
- Removed for good: Hub 3569 and 3559 (the Bayern gift-kid photo, also 3519) everywhere. No fake counts ("+1,000", "2,527").

## Images never to use (operator removed them; check filename AND Hub id before adding any image)
- Hub 3569 = room-08 Gunners boys room (dc-real-room-08-gunners-boys-room-low-angle.jpg).
- Hub 3559 + 3519 = Bayern gift / kid opening the door (dc-room-bayern-gift-kid-opening.jpg, dc-guarantee.jpg).
- Hub 3515 + 3555 = Real Madrid legends dad-and-son high five (dc-room-real-madrid-legends-dad-son-highfive.jpg).

## Page order (product)
buy box (gallery, stars, title, 3 lines, offer heading, tiers, gifts, chooser, ATC, payment icons, urgency, testimonials, 3 dropdowns,
"Made for fan rooms" row) -> ticker -> description band (the OLD live theme's "Pull it over. That's it." section with its pulling-on
image, instead of the 3 clingmates story blocks) -> "More designs" (other door covers, current excluded) -> FAQ -> (NO ticker after the FAQ) ->
"See it in real rooms" -> reviews -> footer.
- NO guarantee / "Love it or your money back" section. No clingmates image-with-text story blocks.
- Home = "Pick your door" card grid.

- Only ONE scrolling ticker on the page (right after the buy box). The ticker below the FAQ was removed (operator 2026-12-30).

## Languages (operator 2026-12-30)
- The WHOLE theme is translated de/fr/it/es (DE du, FR vous, IT tu, ES tú). Every NEW text (setting, block, gift, review, label) must get
  de/fr/it/es before it goes live: add it to products/printed-door-cover/store/tools/translations_cm.py (theme texts) or
  translations_door_reviews.py (review texts, names never translated), then run register_cm_translations.py /
  register_door_review_translations.py. The register script must print "untranslated: []". Hardcoded words in Liquid/JS = cm.* keys in
  every locale file. Settings must be written into the templates/groups (fill defaults) or they can't be translated.
- Read each language page next to English at 390px (text dump) after changes; fix wrong gender/pronoun reads.
- First visit only: visitors are sent to their country's language + currency (DE/AT/LU -> /de, FR/BE -> /fr, IT -> /it, ES -> /es,
  EUR via the market; everyone else stays English with their market currency). Same logic as the old theme (localStorage hgLangSet,
  never overrides a manual switch; footer language picker sets it too). Code in layout/theme.liquid.

## Always
- Live store: back up the live theme before publishing anything; preview changes on an unpublished copy when they are big.
- After every change: 390px first (clean browser, no preview cookie), then 1440px; Buy 1 / Buy 2 same / Buy 2 different design land
  right in the cart; clear the cart; cookie banner (hg-cookie) still shows for EU/UK.
