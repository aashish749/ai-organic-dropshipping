# One-page landing sites (Cloudflare Workers static assets, free) → Shopify checkout

One template for every product. Each product only has its own `config.js` + images.

- Page: `tools/landing-template/index.html` (don't copy it per product, it's shared)
- Product: `products/<product>/landing/config.js` + `products/<product>/landing/images/`
- Deploy: `tools/landing-deploy.sh <product>` → live at `https://<slug>.landing-1z.workers.dev` in ~30 s
  (Cloudflare Pages moved into Workers; `wrangler pages …` fails now, the script uses `wrangler deploy --assets`)
  (images shrunk to 1400px JPG automatically; Cloudflare is logged in on the admin Mac via `wrangler login`)

## Checkout
Buy button = Shopify cart permalink: `https://<shopDomain>/cart/<variantId>:<qty>?ref=…&attributes[utm_*]=…`
- `shopDomain` = the mother store's permanent `xxxx.myshopify.com`
- `variantId` per variant (Shopify admin → product → variant → number at the end of the URL)
- Product must be published to the **Online Store** sales channel, store on a paid plan, no password
- The reel's `?utm_content=c1-gift` (or `?ref=`) is passed on, so the Shopify order shows which reel sold it
- `?discount=CODE` in the page link (or `discount` in config) applies a code at checkout

## New product
1. `mkdir -p products/<p>/landing/images`, copy another product's `config.js`, change text/prices/IDs/slug
2. Images in `landing/images/` (Mr. Generator, no logos/text on them)
3. `tools/landing-deploy.sh <p>`
4. Custom domain (optional): domain on Cloudflare → Workers → <slug> → Settings → Domains & Routes

Rules: no fake ratings/reviews (`rating` and `reviews` stay empty until real), no medical claims.
Icons: real SVG icons only (names in config: flame sun waves truck returns lock gift battery timer heart shield check), never emojis.
