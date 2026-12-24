---
name: shopify-store-build
description: Use when building or changing a one-product Shopify store (theme sections, buy box, markets, shipping, reviews). Copies the Holy Glow setup instead of starting over.
---

# Build a one-product store (Holy Glow pattern)

Reference build: `products/printed-door-cover/store/` (the Holy Glow store, now Door Cover USA; the old `products/bible-book-light/store/` folder is gone). Design rules = "Design rules" in the Learned rules section at the end (read it first, follow it exactly).

## 0. Fast start for a new store (learned on Auralume)
- Copy the newest live theme from the last store: `pull_theme.py /tmp/x` (download `.url` assets), zip it, upload the zip as a File to the NEW store (`upload.py` staged FILE + fileCreate), `themeCreate(source: <cdn url>, role: UNPUBLISHED)`, then `fileDelete` the zip. Rebrand: hg.css `:root` vars, palette #1 in hg-topbar, settings_data colors/logo/favicon/brand text, footer-group CSS colors, `theme_name` in settings_schema.
- Personalized products: `<input type="file" name="properties[Photo]">` in the hg form (multipart) and send `new FormData(form)` to `/cart/add.js`. Shopify stores the upload and the order shows the link. Show it as a round thumbnail in the cart drawer, cart page and notification.
- If the playwright browser shows an old theme, a preview cookie is stuck: open any page with `?preview_theme_id=`.

## 1. Connect (ONE approve link per store, never a second one)
The operator gets exactly ONE approve link with EVERY scope below. Never ask for "just what's needed now" and add more later; they were annoyed at clicking 3 times.
```
SCOPES=write_products,write_themes,write_content,write_files,write_translations,write_locales,write_markets,write_markets_home,write_online_store_navigation,write_online_store_pages,write_shipping,write_inventory,write_locations,write_publications,write_metaobjects,write_metaobject_definitions,write_legal_policies,write_privacy_settings,write_discounts,write_price_rules,write_orders,write_draft_orders,write_customers,write_fulfillments,write_merchant_managed_fulfillment_orders,write_checkout_branding_settings,read_reports,read_analytics
PATH=/tmp/shopify-open-shim:$PATH shopify store auth -s <permanent>.myshopify.com --scopes $SCOPES
```
- The shim saves the approve link to `/tmp/shopify-open-shim/url.txt` → send the operator that one link.
- If the CLI rejects a scope name, remove that one and rerun BEFORE sending the link (the operator still clicks only once).
- Use the permanent `xxxx.myshopify.com` domain, not the custom domain. A renamed myshopify address (e.g. try-auralume.myshopify.com) also fails after Approve ("OAuth callback store does not match"). Before sending the link, open https://<name>.myshopify.com/admin and read the real domain, or take it from Settings → Domains.
- If a later API call says "access denied", find another way without new scopes (or batch all missing ones into one re-auth and say why). Never send several links.
- Copy `store/tools/` to the new product folder, change `STORE` in gql.py and `TID` (theme id) in push_theme.py / pull_theme.py.

## 2. Theme (copy, don't rewrite)
- Copy `store/theme/sections/hg-*.liquid` + `assets/hg.css` into the new store's theme, rename the brand text. Colors are only `--hg-*` vars at the top of hg.css.
- Sections: hg-topbar (timer + 2nd bar + palette switcher), hg-product (buy box), hg-ticker, hg-video-grid, hg-story, hg-verse-banner, hg-compare (us vs them), hg-faq, hg-guarantee (promise card), hg-reviews (Loox wall from `hg_review` metaobjects).
- Page content lives in `tools/build_templates.py` → writes product.json + index.json (home = same as product page, no hero). Edit content there, never by hand.
- Always `pull_theme.py` first if the operator touched the theme editor, then push only changed files: `push_theme.py <files>`.
- Theme text settings reject `<s>` and emoji spacing collapses: use `&nbsp;` after emojis; prefer SVG icons for labels/tabs.

## 3. Store setup via API (do it, don't hand it to the operator)
- Product: options Version × Color, `inventoryPolicy CONTINUE`, untracked.
- Market per region: `marketCreate` (regions + baseCurrency) → `catalogCreate` (context.marketIds) → `priceListCreate` (currency) → `priceListFixedPricesAdd` (clean prices) → `publicationCreate(catalogId, ALL_PRODUCTS)` → `publishablePublish`.
- Shipping (2026 API): rates live on the MARKET: `marketUpdate(input:{delivery:{shipping:{isEnabled:true, optionDefinitionsToCreate:[{flatRate:{name, currency, rateGroups:[{rate:{price}, conditions:{originLocationsToAdd:[LOCATION]}}]}}]}}})`. Without `originLocationsToAdd` the product shows SOLD OUT in that market. Also keep the delivery-profile zone rates in sync.
- Free shipping with a crossed-out price: keep a $5 / €5 rate + `discountAutomaticFreeShippingCreate` (all destinations).
- Only the operator can do these (no API): store name, primary domain, sender email, checkout + email branding, Shopify Payments, taxes registration.

## 4. Languages (de/fr/it/es pattern)
- Hardcoded words in sections → `{{ 'hg.key' | t }}` + keys in `locales/<lang>.json` under "hg".
- Never match options/values by English name (`where: 'name', 'Color'`, `== 'Black'`): use position (`options_with_values[0]`, colors by `forloop.index0`) and `contains` for the default version.
- `build_templates.py` writes every schema text default into the templates (fill_defaults) — defaults are NOT translatable otherwise. Same for header-group topbar settings.
- Enable + publish locales (`shopLocaleEnable`, `shopLocaleUpdate published`), `webPresenceUpdate alternateLocales` on every web presence → /de /fr /it /es. Header `enable_language_selector: true`.
- Translations: one dict file English→(de,fr,it,es) + `register_translations.py` (matches by English text, needs digests). Policies via their own file. Shopify page cache needs ~30–60 s before checks.
- **Translate the whole text, sentence by sentence, never line by line (operator rule).** Before translating, read the full section/paragraph/review in English (heading + text + bullets + the strings around it on the page). Every sentence must make sense with the one before and after it: pronouns need a noun they point back to ("Sie stört…" / "Elle ne dérange…" with no lamp named before = wrong → "Die Lampe stört…"), and words with two meanings must match the page (German "Seite" = page AND side of the bed → "Bibelseite"; French "liseuse" = e-reader → "lampe de lecture").
- After pushing, read each language page **section by section next to the English** (one `browser_evaluate` returning EN vs DE per section) and fix what reads wrong in context.
- Translate with context, not word by word:
  - **Who speaks:** reviews follow the reviewer's name (Daniel → masculine "sûr / sicuro / seguro"; Sarah → feminine). Never change meaning ("partner" stays partner, not "husband").
  - **How we address the customer:** match Shopify's own system text (cart, cookie banner, checkout) so the store never mixes forms. DE = **du**, FR = **vous**, IT = **tu**, ES = **tú**. Legal policies can stay formal.
  - **Hardcoded words in Liquid/JS** (e.g. "SAVE 28%", "(€0 saved)") need `hg.*` keys. grep sections/snippets for English before calling it done.
  - Also register: `ONLINE_STORE_THEME_SETTINGS_CATEGORY` (footer brand text) and `COLLECTION`.
- **Gate:** `python3 -I audit_translations.py` must list 0 visible gaps, then read each language page's full text in the browser (one `browser_evaluate` dumping all visible text) and look for English and wrong grammar.

## 5. QA cheaply (tokens!)
- Check facts with `browser_evaluate` (selected variant, prices, add-to-cart status, cart currency) instead of screenshots.
- Screenshot only the section you changed (scrollIntoView + viewport shot), 390px wide first, then 1440px.
- Full-page shots only once at the end: slice with ffmpeg crop into 1500px parts, read only the parts that changed.
- Test markets with `?country=DE` / `?country=US` + `fetch('/cart/add.js')`. Clear the cart after (`/cart/clear.js`).
- Never mention the old dropshipping app or Meta Ads (see Learned rules).

## 6. Launch checklist (show this to the operator at the start, tick it off at the end)
Every line = done by me via API unless marked **(operator)**. Report it back as this list with ✅ / ❌.

**A. Operator's part:** send `operator-checklist.md` (next to this file) at the very start, word for word. Wait only for steps 1–2 (store + approve link) before starting; do B–F while they do the domain and payments.

**B. Product**
- [ ] Product created: title, short description, all photos with alt text, Version × Color options
- [ ] Prices + compare-at for every variant, inventory not tracked, continue selling
- [ ] Default variant = the one the operator wants (check in every language)
- [ ] Reviews imported (`hg_review`), no duplicates, count matches what the page says

**C. Theme**
- [ ] Our theme is MAIN, old/unused themes + leftover templates deleted
- [ ] All sections from the design rules present, home = product layout
- [ ] Timer bar + calendar sales, 2nd bar, fonts, colors, buttons
- [ ] Cart drawer: heading, close button, free shipping shown

**D. Selling setup**
- [ ] Markets: every country we sell to, right currency, fixed prices (no conversion)
- [ ] Tax: prices include VAT where required (EU)
- [ ] Shipping rate in every market WITH origin location (else "sold out") + free-shipping discount
- [ ] Policies: refund, shipping, terms, contact, privacy; footer links work
- [ ] Contact page + sender email

**E. Languages**
- [ ] Locales enabled + published, URLs /de /fr /it /es, language picker on
- [ ] Everything translated (theme keys, templates, header/footer, product, options, menus, pages, policies, reviews, collections)
- [ ] `audit_translations.py` = 0 visible gaps
- [ ] Context check (who speaks, du/vous/tu/tú) done
- [ ] First-visit auto language works (FR visitor → /fr, repeat visit stays)

**F. Final browser check (always last, in the Playwright browser, every language × mobile 390px + desktop 1440px)**
- [ ] Read every page's full visible text: no English on /de /fr /it /es, no broken grammar
- [ ] Click through: variant + color switch → price/SAVE update → add to cart → cart drawer → checkout opens with right currency, free shipping crossed out
- [ ] Test country per market (`?country=US/GB/CA/AU/DE/FR/PL`): not sold out, right currency
- [ ] Every footer link + policy page opens, no 404
- [ ] Screenshot each section at 390px, fix anything cramped, then 1440px
- [ ] Console: no errors from our code
- [ ] Clear the test cart
- [ ] Report the checklist with ✅ / ❌, and give the operator a list of anything still open

## Learned rules

### Principles
- One branded store PER product, never multi-product stores (don't suggest again). Target ~15 min per store via the master theme +
  scripts (Shopify CLI + Admin API). English first, then /de /fr /it /es via Shopify's built-in subfolders; each language IG/TikTok
  account links to its subfolder. We translate once ourselves (`translationsRegister`), no paid/live translation apps. Product images
  with text get remade per language with Codex.
- Operator uses a NEW email/account per store ($1 / 3-month deal), so no org-wide app. The claude.ai Shopify connector is one store at
  a time and can't edit theme/settings/payments/domains: use the CLI (`shopify store auth` + `shopify store execute --allow-mutations`).
- Operator ONLY opens the store, picks the domain, activates Shopify Payments and clicks the one approve link. I do everything else via
  API and list only what the API truly can't do, saying why. Trigger phrase: "New store: xxxx.myshopify.com, connect with full access".
- Store name has no Admin API mutation: change it in Playwright at admin.shopify.com/store/<handle>/settings/general → store name → Save
  (the Operator is usually signed in), don't hand it back.
- Never: Zendrop (never mention it, even though the base theme came from it), Meta Ads / pixel / Conversions API in to-do lists, fake
  review counts, nulled themes (refused the nulled Shrine Pro zip: malware/ToS risk), dark mode (reverted, don't suggest).
  Supplier = AliExpress, the Operator handles fulfillment.

### Defaults (reuse unless told otherwise)
- Product: 2 versions (basic + premium "+", premium selected by default); premium features shown as "Included with …", never fake gifts.
  Compare-at about +$10.
- Markets: US + "UK, Canada & Australia" in USD; all 27 EU countries in EUR; same numbers everywhere, no conversion; EU VAT included
  (`priceInclusions INCLUDES_TAXES_IN_PRICE`).
- Shipping: $5 / €5 rate made free by an automatic discount (crossed out at checkout) + second bar "Free shipping on all orders".
- Sale timer follows the real sale calendar: Christmas → New Year (1/4) → Winter (1/31) → Valentine's (2/14) → Spring (3/31).
- Policies: delivery 5–9 business days after dispatch, processing 1–3 days, replies within 2 business days, returns case by case + EU
  14-day withdrawal; privacy policy = Shopify's own, English only. Contact: Holy Glow address in Bragança, Portugal + the store email.
- Languages de/fr/it/es + first-visit auto redirect by country in hg-topbar (DE/AT/LU→de, FR/BE→fr, IT→it, ES→es; localStorage
  `hgLangSet`, never overrides a manual switch). Reviews translated (hg_review definition made translatable, `translations_reviews.py`,
  METAOBJECT in register_translations.py). Checkout branding default is fine.

### Design rules (every store)
- Very minimalist + premium like Shrine, never "landing page vibe": no gradient/pill/shadow/uppercase giant buttons, no wave dividers, no
  tacky badges. Fonts Poppins (bold) headings + Harmonia Sans body. Shopify default theme buttons. Emojis sparing.
- Announcement bar: countdown "Sale ends in Xd Xh Xm Xs", clearly visible, tied to a real end date (no fake resetting timer).
- Palette switcher: 15 presets + "Custom" pickers (background, buttons, text, dark bands, stars), preview only via `?palettes=1`
  (`?palettes=0` off, localStorage only), hidden from customers.
- Product page top: no Bestseller / "Made for…" badges, no tagline under the title. Rating line = stars + score + "18 reviews" (no
  "verified", no "Loved by…"). 3–4 benefit bullets, 1 line each (max 2).
- Buy box: premium selected by default; color picker + included extras INSIDE the selected version card (extras only in the premium
  card); NO payment icons; trust row = SVG icons (not emojis); then ~3 short testimonials with photos that look like the buyer, as a swipe
  carousel with dots. Real SVG icons on Description/Shipping/Guarantee tabs and Color/Gifts labels.
- Collapsibles max ~4–5 lines (never over 8). FAQ = rounded cards with +/− and a contact line, no emoji questions. Comparison = clean
  "Us vs Others" 2-column table (wide first column, no single-word wrapping). Guarantee = promise card (image + 30-night badge + 3 icon
  points). Home = same layout as the product page (buy box first, no hero); explanations lower down.
- Mobile first (Operator checks mobile): small gallery arrows, thumbnails ONE row (horizontal scroll, aligned 20px with text), video
  wall starts with the 2nd card centered and neighbours peeking; product-page video wall = mostly customer-style clips (1–2 of ours).
- Reviews: Loox-style masonry photo cards, name + Verified Buyer check + stars; "Show more" adds 4 at a time (hg-reviews `more_step`).
- Transforming products: add a before/after drag slider (hg-before-after, Operator loves it) and a "How we make it" 3-step strip (hg-steps).
  Scraped competitor media OK as placeholders until ours exist.
- Cookie banner: own small card (snippet `hg-cookie.liquid`, theme colors/buttons, equal Decline/Accept, privacy link), bottom-left on
  desktop, full-width bottom on mobile, `hg.cookie_*` keys; Shopify's banner off (`privacyFeaturesDisable COOKIE_BANNER`); Customer
  Privacy API so it shows only where consent is required (EU + UK) and hides after a choice. Never faint/delayed/hidden.
- QA: look at the site yourself (mobile + desktop) before saying done; never hand over something that looks bad.

### Technical gotchas
- Reviews from the supplier/competitor of the SAME product may be imported (`tools/import_reviews.py`, e.g. 99 from misesferas Loox):
  drop machine-stitched/duplicate texts, test entries, other shop names, off-market countries; imported ones `verified=false` (badge only
  for real buyers). Wrap hg_review loops in `{% paginate shop.metaobjects.hg_review.values by 250 %}` (else only 50 load, wrong average).
  Handles `r-NNN-…` set the wall order. ReadGlow's Loox reviews were ~220/240 machine-generated: check before importing.
- Translated gallery images: product metafields `<ns>.gallery_<lang>` (list.file_reference, namespace ≥3 chars) replace media 1–4 by
  position in hg-product.liquid. `list[index]` on a metafield list returns nothing → `for li in list offset: i limit: 1`. og:image stays English.
- Product templateSuffix set to a Zendrop Atlas AI page = mess → reset templateSuffix to "".
- `codex exec` from a subprocess needs stdin=DEVNULL (`< /dev/null`) or it hangs on "Reading additional input from stdin".
- Storefront password-protected → can't preview without the password. Shopify CLI 5.2.0 via Homebrew; the shim at
  `/tmp/shopify-open-shim` is a fake `open` that saves the authorize URL.
- Past store states (Holy Glow → now Door Cover USA: `products/printed-door-cover/product.md`; Auralume crystal ball: permanent
  domain mywvrg-kv.myshopify.com, sizes 6/8 cm, photo upload as line-item property).- Holy Glow Bible light (product deleted 2026-12-21): Starter $22.95 / GlowMax+ $24.95, compare $34.95, Black/White/Pink; Starter =
  1 WHITE light tone (not warm). Markets: Market/67621716117 "UK, Canada & Australia", Europe catalog 148995702933, location
  Location/94770593941, free-ship DiscountAutomaticNode/1691777237141. Operator has a Portuguese NIF, no atividade yet; VAT status →
  told to ask an accountant.
