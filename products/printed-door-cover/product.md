# Printed door cover (custom-print fabric door cover, e.g. Minecraft / car / bookshelf prints)

Hub product id: no information yet. Competitor reels + clips: `library.json`, `inspiration/`, `research/`. Store files: `store/`.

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
  SEO or alt text, and the print has no crest, sponsor, number or face. HOME PAGE = card grid only since 2026-12-25 (operator: old banner/ticker/guarantee looked bad): templates/index.json built by `store/tools/build_home_catalog.py` = ONE section, custom `sections/hg-catalog.liquid` "Pick your door" on collection `all-products` (Collection/518361448597, smart rule price > 0 so every new product joins by itself, MANUAL order, Red Devil first; reorder with collectionReorderProducts). Cards: one per product, then one per variant that has its own image (links ?variant=<id>, buy box preselects it; bundle/qty variants sharing an image get no card). Live cards: Red Devil Legend, Pixel Block (kid photo via image_overrides pixel-block-door-cover:3), Birch, Iron, Cherry, Copper. 3 cols desktop, 2 mobile. Main menu: Home / "Shop all" (MenuItem/661892300949 → /collections/all-products) / Track / Contact. Home text translations `store/tools/translations_home.py`. Old Red Devil home: build_home_red_devil.py (not live). Both product pages unchanged.
  Source: Revdoor FB reel 4454683961511343 (real CR7/club print, NOT usable as is).
  Template translations registered 2026-12-25 (audit: only the invisible `gifts_version: none`, same as product.json). Browser
  check passed at 390 + 1440 px: add to cart USD $24.90, /de?country=DE €24,90, GB $24.90, not sold out.
  Brand Door Cover USA (earlier Puertazo / The Door USA, gone), brown wordmark + open-door icon, birch/brown palette.
- Reviews hidden (review_count forced 0 in hg-product; hg_review metaobjects are still the Bible reviews). Images Hub img 2036, 2038,
  2039, 2037, 2041; guarantee image door-cover-kid-opening-door.png. Translations: `translations_door.py`,
  `translations_door_policies.py` (audit 0 gaps).
- Product descriptions (2026-12-25, operator rule): every product description = 230-280 visible characters (with spaces, no tags), one
  paragraph: what it is + 2-minute install, stretch fabric, no tools/glue, fits most doors, off without a mark. No club/trademark/Minecraft words.
  Live text + de/fr/it/es in `store/tools/translations_descriptions.py`, push with `store/tools/update_descriptions.py` (Red Devil 276, Pixel Block 275).
  The old long descriptions in create_red_devil.py / translations_door.py / translations_red_devil.py are out of date (don't re-push them).
