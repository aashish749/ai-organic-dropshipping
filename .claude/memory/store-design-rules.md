---
name: store-design-rules
description: "Operator's Shopify store design rules (Holy Glow feedback 2026-12-03) — minimalist, Shrine-like look, no landing-page vibe; apply to every future store build"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1523ccdc-c6d9-421a-8af3-7cf2361745dc
  modified: 2026-12-03T19:04:40.131Z
---

Operator feedback on the Holy Glow build (2026-12-03). Apply to EVERY store I build.

- **Look:** very minimalist + beautiful, like the Shrine theme. Fonts like Shrine: Poppins (bold) headings, Harmonia Sans body (both in Shopify's font library). Never "landing page vibe": no gradient/pill/shadow/uppercase giant buttons, no wave dividers, no tacky pills/badges.
- **Buttons:** Shopify default theme buttons (theme colors), not custom landing-page buttons.
- **Announcement bar:** countdown timer always ("Sale ends in Xd Xh Xm Xs"), clearly visible. (I keep it tied to a real end date, not a fake resetting timer.)
- **Colors:** give a palette shuffle button (10–15 preset schemes, preview only, hidden from customers) so operator picks one.
- **Product page top:** no Bestseller / "Made for…" badges, no verse/tagline under title. Rating line = stars + score + review count (no "Loved by…" fluff). 3–4 benefit bullets, 1 line each (max 2).
- **Variant/offer cards:** minimal and clean, not cluttered.
- **Trust row** under ATC: icons (SVG), not emojis. Then ~3 short testimonials with photos that look like the target customer and not fake.
- **Collapsibles:** text max ~4–5 lines (never over 8). FAQ must not look landing-page-ish (no emoji questions, no heavy cards).
- **Emojis:** sparing.
- **Mobile first:** operator checks mobile. Gallery arrows small (no white gaps), thumbnails ONE row (horizontal scroll, never wrap to 2 lines), comparison table must not wrap single words per line (wide first column, smaller text).
- **Reviews:** Loox-style layout (photo cards masonry, name + Verified Buyer check on every review, stars).
- **Buy box (round 2, 2026-12-03):** the premium version is selected by default; color picker + free gifts sit INSIDE the selected version card; NO payment icons; testimonials = swipe carousel with dots (not stacked); thumbnails aligned with the text (20px), not touching the screen edge; a few emojis on labels/tabs (🎨 🎁 📖 🚚 🛡️), with &nbsp; after them or the space collapses.
- **Home page:** no hero banner on top; home = same layout as the product page (buy box first). Explanation sections go lower down.
- **Palette switcher:** 15 presets + "Custom" color pickers (background, buttons, text, dark bands, stars), preview only via ?palettes=1.
- **Round 3 (2026-12-03):** free gifts ONLY inside the premium version card; real SVG icons (not emojis) on Description/Shipping/Guarantee tabs and on Color/Gifts labels; rating line "18 reviews" (no "verified"); second announcement bar "Free shipping on all orders" + shipping is a $5/€5 rate made free by an automatic discount (checkout shows it crossed out); video wall on mobile starts with the 2nd card centered and both neighbours peeking; comparison = clean "Us vs Others" 2-column table; FAQ = rounded cards with +/− and a contact line; guarantee = promise card (image + 30-night badge + 3 icon points), not a basic seal. Operator wants these remembered for every store. Build guide: `.claude/skills/shopify-store-build/SKILL.md`.
- **QA:** look at the site myself (desktop + mobile screenshots) before saying it's done; never hand over something that looks bad.

**Why:** operator wants stores that look like a real premium brand, not a funnel. **How to apply:** build from these rules up front; see [[shopify-store-per-product]].

## Translations (operator complaint 2026-12-03: "not translated properly")
- Translate with context: review gender follows reviewer name; never change meaning (partner ≠ husband).
- Address form must match Shopify's system text: DE du, FR vous, IT tu, ES tú (I had mixed German Sie with Shopify's du).
- Hardcoded Liquid/JS words ("SAVE", "saved") and footer brand text were left English: grep + audit_translations.py + full-text read of every language page in the browser before saying done.
- Operator wants a start-to-end launch checklist shown up front and ticked at the end (skill shopify-store-build section 6), with a final thorough Playwright browser check.
- Operator rule (2026-12-03): translate sentence by sentence with the whole paragraph/section in view, NEVER line by line — line-by-line loses context (pronouns with no noun, "Seite" read as bed side, "liseuse" read as e-reader). Applies to ALL translation work, not just stores. Verify by reading each section EN vs translation side by side in the browser.
- **Cookie banner (2026-12-03):** own small card (snippet `hg-cookie.liquid`, theme colors + theme buttons, equal Decline/Accept, privacy link), bottom-left on desktop, full width bottom on mobile, translated via hg.cookie_* keys. Shopify's banner switched off (`privacyFeaturesDisable COOKIE_BANNER`); ours uses the Customer Privacy API so it shows ONLY where consent is required (EU + UK, by IP) and hides once the visitor chose. Never make it faint/delayed/hidden — operator wants it clearly visible.
- **Round 4 (Auralume, 2026-12-03):** review wall "Show more" adds only 4 at a time (hg-reviews `more_step`, also on Holy Glow). Product-page video wall = mostly CUSTOMER-style clips (1–2 of ours OK). Add a photo↔product **before/after drag slider** (hg-before-after) when the product transforms something (operator loves it); "How we make it" 3-step strip (hg-steps). Scraped competitor media may be used as placeholders, replaced with ours later.
- **Reviews from the supplier product (operator OK, 2026-12-03):** competitor/supplier photo reviews of the SAME product may be imported (Auralume: 99 from misesferas Loox via tools/import_reviews.py, en base + de/fr/it/es translations). Drop machine-stitched/duplicate texts, test entries, other-shop names, off-market countries. Imported ones get `verified=false` → no "Verified buyer" badge (badge only for real buyers). Liquid: wrap hg_review loops in `{% paginate shop.metaobjects.hg_review.values by 250 %}` or only 50 load (wrong average). Handles `r-NNN-…` control wall order (values sort by handle).
