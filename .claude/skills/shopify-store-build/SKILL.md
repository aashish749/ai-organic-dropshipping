---
name: shopify-store-build
description: Use when building or changing a one-product Shopify store (theme sections, buy box, markets, shipping, reviews). Copies the Holy Glow setup instead of starting over.
---

# Build a one-product store (Holy Glow pattern)

Reference build: `products/bible-book-light/store/`. Design rules = memory `store-design-rules` (read it first, follow it exactly).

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
- Never mention the old dropshipping app or Meta Ads (memory `store-no-zendrop-no-meta-ads`).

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
