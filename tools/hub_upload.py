# Hub upload helper: calls the organic-hub MCP over HTTP (same login as Claude Code). Run with SSL_CERT_FILE=/etc/ssl/cert.pem python3 -I.
# upload(path, name, prompt, model, references) -> (img number, /media url). PID = product id, change per product.
import json, hashlib, os, subprocess, urllib.request
cfg = json.load(open(os.path.expanduser("~/.claude.json")))
srv = cfg.get("mcpServers", {}).get("organic-hub")
if not srv:
    for p in cfg.get("projects", {}).values():
        if "organic-hub" in p.get("mcpServers", {}): srv = p["mcpServers"]["organic-hub"]; break
URL, AUTH = srv["url"], srv["headers"]["Authorization"]
PID = "98f0d52e-2c65-4141-b87a-c9c42c4ee79c"
SESSION = [None]
def rpc(method, params, rid=1):
    h = {"Authorization": AUTH, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if SESSION[0]: h["Mcp-Session-Id"] = SESSION[0]
    req = urllib.request.Request(URL, json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}).encode(), h)
    with urllib.request.urlopen(req) as r:
        SESSION[0] = r.headers.get("Mcp-Session-Id") or SESSION[0]; body = r.read().decode()
    if "data:" in body[:200]: body = [l[5:].strip() for l in body.splitlines() if l.startswith("data:")][-1]
    return json.loads(body) if body.strip() else {}
def init():
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "cli", "version": "1"}})
def call(name, args):
    res = rpc("tools/call", {"name": name, "arguments": args}, 2)
    if "error" in res: raise RuntimeError(res["error"])
    return res["result"]["content"][0]["text"]
def dims(path):
    o = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout.split()
    return int(o[-3]), int(o[-1])
def upload(path, name, prompt=None, model=None, refs=None):
    data = open(path, "rb").read(); sha = hashlib.sha256(data).hexdigest(); size = len(data)
    ext = path.rsplit(".", 1)[1]
    st = json.loads(call("start_upload", {"kind": "image", "product": PID, "sha256": sha, "ext": ext, "size": size}))
    if st.get("curl"):
        put = st["curl"].split('"')[-2]
        r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H", f"Content-Type: image/{'jpeg' if ext == 'jpg' else ext}", "-H", "x-vercel-blob-access: private",
            "-H", f"x-content-type: image/{'jpeg' if ext == 'jpg' else ext}", "-H", "x-api-version: 12", "--data-binary", "@" + path, put], capture_output=True, text=True)
        assert r.stdout == "200", (name, r.stdout, r.stderr)
    w, h = dims(path)
    a = {"kind": "image", "product": PID, "url": st["url"], "sha256": sha, "size": size, "name": name, "width": w, "height": h}
    if prompt: a["prompt"] = prompt
    if model: a["model"] = model
    if refs: a["references"] = refs
    fin = call("finish_upload", a)
    return fin.split("Saved image ")[1].split()[0], st["url"]
