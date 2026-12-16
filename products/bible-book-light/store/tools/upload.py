"""Staged upload of local files to Shopify. upload(path) -> resourceUrl (use as originalSource)."""
import os, sys, json, mimetypes, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from gql import gql

def staged(path, resource=None):
    mt = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if resource is None:
        resource = "VIDEO" if mt.startswith("video") else ("IMAGE" if mt.startswith("image") else "FILE")
    size = str(os.path.getsize(path))
    d = gql("""mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{name value} } userErrors{field message} } }""",
            {"i": [{"filename": os.path.basename(path), "mimeType": mt, "resource": resource, "httpMethod": "POST", "fileSize": size}]})
    r = d["stagedUploadsCreate"]
    if r["userErrors"]: raise RuntimeError(r["userErrors"])
    t = r["stagedTargets"][0]
    cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", t["url"]]
    for p in t["parameters"]:
        cmd += ["-F", f"{p['name']}={p['value']}"]
    cmd += ["-F", f"file=@{path};type={mt}"]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    if not code.startswith("2"): raise RuntimeError(f"upload {path} http {code}")
    return t["resourceUrl"], mt

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, staged(p))
