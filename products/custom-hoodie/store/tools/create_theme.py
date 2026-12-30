"""Zip ../theme and create it as a NEW UNPUBLISHED theme (prints the new id). python3 create_theme.py "Name" """
import sys, os, json, time, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
here = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(os.path.join(here, "../theme"))
name = sys.argv[1] if len(sys.argv) > 1 else "Master PDP"
z = os.path.join(tempfile.mkdtemp(), "master-pdp-theme.zip")
subprocess.run(["zip", "-qr", z, ".", "-x", ".*"], cwd=T, check=True)
url, mt = staged(z, "FILE")
f = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{message} } }""", {"f": [{"originalSource": url, "contentType": "FILE"}]})["fileCreate"]
fid = f["files"][0]["id"]
for _ in range(30):
    n = gql("""query($id:ID!){ node(id:$id){ ... on GenericFile{ fileStatus url } } }""", {"id": fid})["node"]
    if n.get("fileStatus") == "READY" and n.get("url"): break
    time.sleep(3)
r = gql("""mutation($s:URL!,$n:String!){ themeCreate(source:$s, name:$n, role:UNPUBLISHED){ theme{ id name role processing } userErrors{field message} } }""", {"s": n["url"], "n": name})
print(json.dumps(r, indent=1))
tid = r["themeCreate"]["theme"]["id"] if r["themeCreate"]["theme"] else None
for _ in range(40):
    if not tid: break
    t = gql("""query($id:ID!){ theme(id:$id){ processing processingFailed } }""", {"id": tid})["theme"]
    if not t["processing"]: print("processed, failed:", t["processingFailed"]); break
    time.sleep(3)
gql("""mutation($ids:[ID!]!){ fileDelete(fileIds:$ids){ deletedFileIds } }""", {"ids": [fid]})
