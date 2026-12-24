import os, sys, json, time
sys.path.insert(0, os.path.dirname(__file__))
from gql import gql
from upload import staged
items = [(p, n) for p, n in (a.split("=") for a in sys.argv[1:])]
inp = []
for path, name in items:
    url, mt = staged(path)
    inp.append({"originalSource": url, "filename": name, "contentType": "VIDEO" if mt.startswith("video") else "IMAGE", "alt": name.rsplit(".",1)[0].replace("-", " ")})
d = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{field message} } }""", {"f": inp})
print(d["fileCreate"]["userErrors"])
ids = [f["id"] for f in d["fileCreate"]["files"]]
for _ in range(40):
    r = gql("""query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage{ id fileStatus image{url} } ... on Video{ id fileStatus filename sources{url mimeType height} } } }""", {"ids": ids})
    if all(n["fileStatus"] in ("READY", "FAILED") for n in r["nodes"]): break
    time.sleep(5)
for n in r["nodes"]:
    print(n["fileStatus"], n.get("image", {}) and n["image"]["url"] if "image" in n else n.get("filename"), n["id"])
