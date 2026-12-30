"""Upload local files to Shopify Files. python3 upload_files.py out.json file1 file2 ...
Writes {local_basename: {id, url, filename}} (merges into out.json). Images -> IMAGE, mp4 -> VIDEO."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
out = sys.argv[1]; files = sys.argv[2:]
res = json.load(open(out)) if os.path.exists(out) else {}
todo = [f for f in files if os.path.basename(f) not in res]
for i in range(0, len(todo), 10):
    batch = todo[i:i+10]; inp = []
    for f in batch:
        url, mt = staged(f)
        inp.append({"originalSource": url, "contentType": "VIDEO" if mt.startswith("video") else "IMAGE", "filename": os.path.basename(f), "alt": os.path.splitext(os.path.basename(f))[0].replace('-', ' ')})
    d = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{field message} } }""", {"f": inp})
    r = d["fileCreate"]
    if r["userErrors"]: print("ERR", r["userErrors"])
    for f, node in zip(batch, r["files"]): res[os.path.basename(f)] = {"id": node["id"]}
    json.dump(res, open(out, "w"), indent=1)
# poll for urls
for _ in range(40):
    pend = [k for k, v in res.items() if not v.get("url")]
    if not pend: break
    ids = [res[k]["id"] for k in pend]
    d = gql("""query($ids:[ID!]!){ nodes(ids:$ids){ id ... on MediaImage{ fileStatus image{url} } ... on Video{ fileStatus sources{url mimeType height} } } }""", {"ids": ids})
    for n in d["nodes"]:
        k = next(k for k in pend if res[k]["id"] == n["id"])
        if n.get("fileStatus") == "READY":
            if n.get("image"): u = n["image"]["url"]
            elif n.get("sources"): u = sorted([s for s in n["sources"] if s["mimeType"] == "video/mp4"], key=lambda s: -s["height"])[0]["url"]
            else: continue
            res[k]["url"] = u; res[k]["filename"] = u.split("?")[0].split("/")[-1]
        elif n.get("fileStatus") == "FAILED": res[k]["url"] = "FAILED"
    json.dump(res, open(out, "w"), indent=1)
    time.sleep(4)
print(json.dumps({k: v.get("filename") for k, v in res.items()}, indent=1))
