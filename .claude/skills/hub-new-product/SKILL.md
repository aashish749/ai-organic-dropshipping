---
name: hub-new-product
description: Use when someone wants to start a new product ("new product: neck pillow"). Creates it in the Organic Hub and makes the matching products/<product>/ folder.
---

# New product

1. Ask for: the name, 2–4 lines about it (what it is, who it's for), the Shopify link if any.
2. `organic-hub` → `create_product` (name, about, shopify_url).
3. Make the folder exactly as CLAUDE.md says: `products/<slug>/product.md` (name, about, Hub id), `library.json` (`[]`),
   `assets/hooks/`, `assets/body/`, `assets/cta/`, `assets/images/`, `inspiration/`.
4. Next: **Mr. Supplier first** (is it real + sourceable, at least a base variant?). Only on GO → Mr. Researcher.
5. Offer next steps: find concepts (`search_library` with product) and add the good ones (`add_concept`), and add product photos in the Hub (Details panel).
