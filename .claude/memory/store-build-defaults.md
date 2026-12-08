---
name: store-build-defaults
description: Next Shopify store — who does what (operator only opens store, domain, Payments) + the default decisions from the Holy Glow build to reuse without re-asking
metadata:
  type: project
---
**Who does what (operator, 2026-12-03):** the operator ONLY opens the store, picks the domain and activates Shopify Payments, then clicks my CLI approve link. I do EVERYTHING else via API, the same way as Holy Glow:
- product, prices and variants
- theme, sections and home page
- markets, shipping and VAT
- policies and pages
- reviews
- translations
- final browser check

At the start, send them `.claude/skills/shopify-store-build/operator-checklist.md`. Follow SKILL.md section 6 (checklist B–F) and report back with ✅ / ❌.

**Defaults to reuse unless the operator says otherwise:**
- **Product:** 2 versions (basic + premium "+" version, premium selected by default). Premium features shown as "Included", never as fake gifts. Compare-at price around +$10.
- **Markets:**
  - US + "UK, Canada & Australia" in USD.
  - All 27 EU countries in EUR, same numbers, no conversion, VAT included.
- **Shipping:** $5 / €5 rate made free by an automatic discount (shown crossed out). Second announcement bar "Free shipping on all orders".
- **Sale timer:** follows the real sale calendar (Christmas → New Year → Winter → Valentine's → Spring).
- **Policies:**
  - delivery 5–9 business days after dispatch, processing 1–3 days
  - replies within 2 business days
  - returns case by case + EU 14-day withdrawal
  - privacy policy = Shopify's own, English only
- **Contact:** Holy Glow address in Bragança, Portugal and the store email, unless told otherwise.
- **Languages:** de / fr / it / es plus a first-visit auto-redirect by country; reviews translated. Follow [[translate-sentence-by-sentence]].
- **Never:** Zendrop, Meta Ads, fake review counts, nulled themes. Supplier = AliExpress, and the operator handles fulfillment.

Design rules: [[store-design-rules]]. Store state log: [[shopify-store-per-product]].
