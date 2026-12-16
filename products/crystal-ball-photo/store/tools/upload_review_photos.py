"""Upload the kept competitor-supplier review photos to Files once; cache scraped-id -> MediaImage gid in review_photo_ids.json."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../competitor-misesferas")
EXCL = {13, 21, 39, 57, 58, 62, 106, 107}
r = [x for x in json.load(open(os.path.join(SRC, "reviews-loox-168-scraped.json"))) if not x["looks_stitched"]]
cache_p = os.path.join(H, "review_photo_ids.json"); cache = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
todo = [(i, x) for i, x in enumerate(r) if i not in EXCL and x.get("local") and x["id"] not in cache]
for k in range(0, len(todo), 15):
    batch = todo[k:k+15]; inp = []
    for i, x in batch:
        p = os.path.join(SRC, x["local"][0]); url, mt = staged(p)
        inp.append({"originalSource": url, "contentType": "IMAGE", "filename": "customer-photo-" + os.path.basename(p)[7:], "alt": "Customer photo of a personalized crystal ball"})
    d = gql('mutation($f:[FileCreateInput!]!){fileCreate(files:$f){files{id} userErrors{message}}}', {"f": inp})
    for (i, x), f in zip(batch, d["fileCreate"]["files"]): cache[x["id"]] = f["id"]
    json.dump(cache, open(cache_p, "w"), indent=1); print("batch", k, d["fileCreate"]["userErrors"])
print("cached", len(cache))
