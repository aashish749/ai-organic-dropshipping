"""Write templates/index.json (home page) = ONLY the "Pick your door" card grid (section hg-catalog):
one card per product of the "All products" collection (handle all-products, smart: price > 0, manual order,
Red Devil first), each followed by one card per real design variant (variant with its own image, links ?variant=<id>).
No hero, no ticker, no guarantee (operator 2026-12-25). Header/announcement + footer come from the section groups.
Never touches the product templates. Text translations: translations_home.py ("Pick your door").
(Old home = Red Devil product layout: build_home_red_devil.py.)"""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme/templates")
d = {"sections": {
  "grid": {"type": "hg-catalog", "settings": {
    "heading": "Pick your door", "collection": "all-products", "columns_desktop": "3",
    # Pixel Block product card = kid-opening-door photo (media 3) so it doesn't repeat the Birch Door variant card
    "image_overrides": "pixel-block-door-cover:3", "padding_top": 44}},
}, "order": ["grid"]}
open(os.path.join(T, "index.json"), "w").write(json.dumps(d, indent=2, ensure_ascii=False))
print("ok", d["order"])
