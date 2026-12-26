"""(2026-12-26) Football store templates.
1. templates/product.football.json = shared template for every football door cover (not Red Devil): copy of
   product.red-devil-legend.json, but every picture comes from the product being viewed (hg-story / hg-guarantee
   "product_media": story = photo 2, guarantee = photo 3, both fall back to the main photo while a product has 1 photo).
2. Adds the "Other door covers" row (hg-catalog, layout row, product cards only, current product hidden) at the end of
   product.red-devil-legend.json AND product.football.json. Nothing else in the Red Devil template changes.
Idempotent. Push: push_theme.py templates/product.football.json templates/product.red-devil-legend.json"""
import json, os, copy
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme/templates")
def load(n):
    s = open(os.path.join(T, n)).read(); return json.loads(s[s.index("{"):])
OTHERS = {"type": "hg-catalog", "settings": {"heading": "Other door covers", "collection": "all-products", "columns_desktop": "4",
          "image_overrides": "", "show_variants": False, "exclude_current": True, "layout": "row", "padding_top": 44}}
def add_others(d):
    d["sections"]["others"] = copy.deepcopy(OTHERS)
    if "others" not in d["order"]: d["order"].append("others")
rd = load("product.red-devil-legend.json")
fb = copy.deepcopy(rd)
add_others(rd)
open(os.path.join(T, "product.red-devil-legend.json"), "w").write(json.dumps(rd, indent=2, ensure_ascii=False))
m = fb["sections"]["main"]["settings"]
m["benefits"] = m["benefits"].replace("Turns any plain door into a red devil legend door", "Turns any plain door into a football legend door")
m["default_version"] = ""
st = fb["sections"]["story1"]["settings"]; st.pop("image", None); st.pop("video", None); st["product_media"] = 2
gu = fb["sections"]["guarantee"]["settings"]; gu.pop("image", None); gu["product_media"] = 3
add_others(fb)
assert "red-devil" not in json.dumps(fb)
open(os.path.join(T, "product.football.json"), "w").write(json.dumps(fb, indent=2, ensure_ascii=False))
print("ok", fb["order"])
