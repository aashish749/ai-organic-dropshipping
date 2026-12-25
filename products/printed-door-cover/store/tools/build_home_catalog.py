"""Write templates/index.json (home page) = simple catalog: short hero, then every product of the
"All products" collection (handle all-products, smart: price > 0, manual order, Red Devil first) in the
theme's featured-collection grid, then a short trust ticker + the guarantee card.
Never touches the product templates. Text translations: translations_home.py.
(Old home = Red Devil product layout: build_home_red_devil.py.)"""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme/templates")
src = open(os.path.join(T, "product.red-devil-legend.json")).read()
rd = json.loads(src[src.index("{"):])

d = {"sections": {
  "hero": {"type": "hg-hero", "settings": {
    "eyebrow": "Door Cover USA",
    "heading": "Turn any door into a legend",
    "sub": "Printed stretch door covers. On in 2 minutes, off without a mark.",
    "button": "Shop all designs",
    "link": "shopify://collections/all-products",
    "proof": "Buy 2, free shipping · 30-day money-back guarantee",
    "image": "shopify://shop_images/red-devil-legend-door-cover-hq-door-front.png",
    "size": "hg-hero--short"}},
  "grid": {"type": "featured-collection", "settings": {
    "title": "Pick your door", "heading_size": "h1",
    "description": "<p>Every door, same easy 2-minute install.</p>", "show_description": False, "description_style": "body",
    "collection": "all-products", "products_to_show": 24, "columns_desktop": 4, "full_width": False,
    "show_view_all": False, "view_all_style": "solid", "enable_desktop_slider": False, "color_scheme": "scheme-1",
    "image_ratio": "portrait", "image_shape": "default", "show_secondary_image": True, "show_vendor": False,
    "show_rating": False, "enable_quick_add": False, "columns_mobile": "2", "swipe_on_mobile": False,
    "padding_top": 44, "padding_bottom": 36},
    "custom_css": [".collection__title {justify-content: center; text-align: center;}",
                   ".collection__description {text-align: center;}",
                   ".product-grid {justify-content: center;}"]},
  "ticker": {"type": "hg-ticker", "settings": {
    "items": "Slips on in 2 minutes|No tools, no glue|Fits most doors|Buy 2, free shipping"}},
  # guarantee card = same text as the product pages, but the Pixel Block photo so home isn't 3x the same image
  "guarantee": {**rd["sections"]["guarantee"], "settings": {**rd["sections"]["guarantee"]["settings"],
                "image": "shopify://shop_images/door-cover-kid-opening-door.png"}},
}, "order": ["hero", "grid", "ticker", "guarantee"]}
open(os.path.join(T, "index.json"), "w").write(json.dumps(d, indent=2, ensure_ascii=False))
print("ok", d["order"])
