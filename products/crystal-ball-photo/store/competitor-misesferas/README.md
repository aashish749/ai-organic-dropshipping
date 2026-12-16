# Competitor: Mis Esferas Personalizadas (misesferaspersonalizadas.com)

Scraped 2026-12-03 via Apify (`apify~playwright-scraper`, ES residential proxy; plain curl gets 403) + Loox widget pages.
Page: /products/esfera-de-cristal (Spanish, EUR). Full-page screenshot from operator = reference layout.

## What's in this folder
- `page-images/`: all 16 page images (gallery, add-ons, how-it-works, photo-vs-ball slider, testimonial avatars, logos). Shopify CDN serves them as JPEG.
- `review-photos/`: 101 customer photos from Loox (`review-<name>-<id>.jpg`)
- `reviews-loox-168-scraped.json`: 168 reviews (name, stars, verified, text, photo, `looks_stitched`)
- `videos/`: the 3 Loox video-slider clips WITH audio (frame grids in `products/crystal-ball-photo/.frames/`)
- `raw/`: product .js JSON, visible page text, rendered HTML, Loox video-slider JS

## Offer
- Option "Tamaño": **6 cm €39.95** (compare €49.95), **8 cm €54.95** (compare €69.95)
- Add-on toggles under the size (⊕ → ✓): "Base de madera con luz" + "Caja de regalo" (separate upsell products, no price shown on page)
- Photo: **UploadKit** app button "Elige la foto que quieres grabar" (Uploadcare uploader with crop/effects) → order property
- Text: `properties[Dedicatoria personalizada]` "✍️ ¿Qué grabamos en la base de madera?" (placeholder "Ej: Con todo mi cariño")
- Claims: 4.9/5 – 3,247 reviews, "Más de 5.500 familias ya tienen la suya" ticker, 90-day guarantee, "Envío rápido gratis - Último día"
- Shipping: personalization 1–3 business days, delivery 6–10 business days

## Page order
1. Buy box: gallery (each ball image has the ORIGINAL photo as a small inset top-right, a great trick), title, stars, price, 4 icon bullets, size pills, upload button, base text, add-on toggles, ATC, 1 testimonial carousel (stock-photo avatars), collapsibles: limited offer / processing & shipping / 90-day guarantee
2. Ticker "Más de 5.500 familias…"
3. Loox video slider (3 customer videos)
4. FAQ "Todo lo que necesitas saber" (5 Qs: which photos, several people/pets, remove background? (no, we do it), engraving quality, returns)
5. "Así creamos tu recuerdo": 3 steps (upload → we edit the photo → laser engraved)
6. Guarantee band (90 days)
7. "Ilumina tu espacio con tus recuerdos": before/after drag slider Photo ↔ Ball
8. Comparison: pro photo editing / free custom wooden base / top-quality K9 crystal vs Others
9. Loox review wall (masonry)

## Reviews
- 168 scraped (of "3,247"): 164× 5★, 3× 4★, 1× 3★; 101 with photo.
- **60 text-only reviews are stitched** from the same sentences ("Pedí la de mi perro y me emocionó al verla" ×10, "Es la segunda vez que compro y todo genial" ×9…) = machine-made. All 101 photo reviews look real (pets that died, ultrasounds, LatAm shipping mentions). If we use any, only the photo ones, rewritten in our own words/translated, never the fake count.

## Worth copying (without copying 1:1)
- Original-photo inset on every gallery image (shows "your photo → this ball")
- Photo ↔ ball before/after slider
- "We remove the background and retouch for you" (kills the #1 doubt)
- 3-step "how we make it" strip
- Clear upload button right under the size
- Note: their testimonial avatars are stock photos (beach woman, champagne couple). Ours should look like real customers.
