"""Add pulling-on + stretching-down (and handle-closeup if present) to each live football product, after its main photo. 2026-12-26."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/images/store/football/")
ids = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "football_ids.json")))
shots = sys.argv[1].split(",") if len(sys.argv) > 1 else ["pulling-on", "stretching-down"]
ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else None  # optional handle filter (2026-12-29)
if ONLY: ids = {h: v for h, v in ids.items() if h in ONLY}
alts = {"pulling-on": "Pulling the {t} over the door", "stretching-down": "Stretching the {t} down over the door", "handle-closeup": "{t} fabric sliding past the door handle"}
for h, v in ids.items():
    if v["status"] != "ACTIVE": continue
    slug = h.replace("-door-cover", "").replace("number-10-black-white", "number-10-bw")
    m = []
    for s in shots:
        f = f"{D}{slug}-door-cover-{s}.png"
        if not os.path.exists(f): print("missing", f); continue
        url, _ = staged(f); m.append({"originalSource": url, "mediaContentType": "IMAGE", "alt": alts[s].format(t=v["title"].lower())})
    if not m: continue
    r = gql("""mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id,media:$m){media{id} mediaUserErrors{message}}}""", {"id": v["product"], "m": m})
    print(h, len(m), r["productCreateMedia"]["mediaUserErrors"])
time.sleep(15)
for h, v in ids.items():
    if v["status"] != "ACTIVE": continue
    s = gql("""query($id:ID!){product(id:$id){media(first:20){nodes{status alt}}}}""", {"id": v["product"]})["product"]["media"]["nodes"]
    print(h, [x["status"] for x in s])
