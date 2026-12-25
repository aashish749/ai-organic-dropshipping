"""Write templates/product.red-devil-legend.json: a copy of the live product.json (Minecraft layout) with
the Minecraft-only text swapped for the Red Devil Legend product. Never touches product.json / index.json."""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme/templates")
src = open(os.path.join(T, "product.json")).read()
d = json.loads(src[src.index("{"):])
m = d["sections"]["main"]["settings"]
m["benefits"] = ("Turns any plain door into a red devil legend door\nSlips on in 2 minutes, no tools, no glue\n"
                 "Stretchy fabric with elastic edges, fits most doors\nWashable, removable, leaves no marks")
m["default_version"] = "Red Devil Legend"
d["sections"]["ticker"]["settings"]["items"] = "Legend door in 2 minutes|No tools, no glue|Fits most doors|Buy 2, free shipping"
d["sections"]["guarantee"]["settings"]["image"] = "shopify://shop_images/red-devil-legend-door-cover-hq-door-open_dba93996-f513-4b3b-a2ef-02e6379ce44d.png"
st = d["sections"]["story1"]["settings"]; st.pop("video", None)   # Minecraft install video -> our print photo
st["image"] = "shopify://shop_images/red-devil-legend-door-cover-hq-pulling-on_7fac9333-eb2c-40c3-8de2-3e9dc51ade96.png"
open(os.path.join(T, "product.red-devil-legend.json"), "w").write(json.dumps(d, indent=2, ensure_ascii=False))
print("ok")
