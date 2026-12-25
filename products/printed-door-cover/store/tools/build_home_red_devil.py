"""Write templates/index.json (home page) = the Red Devil Legend product layout: a copy of
templates/product.red-devil-legend.json with the buy box pinned to red-devil-legend-door-cover.
The Minecraft "Shop all designs" grid is not on the home page any more. Never touches product.json."""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme/templates")
src = open(os.path.join(T, "product.red-devil-legend.json")).read()
d = json.loads(src[src.index("{"):])
d["sections"]["main"]["settings"]["product"] = "red-devil-legend-door-cover"
d["sections"].pop("designs", None)
d["order"] = [s for s in d["order"] if s != "designs"]
open(os.path.join(T, "index.json"), "w").write(json.dumps(d, indent=2, ensure_ascii=False))
print("ok", d["order"])
