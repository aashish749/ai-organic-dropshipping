"""Tiny wrapper: run Admin GraphQL on the Holy Glow store via Shopify CLI.
from gql import gql; data = gql(query, variables)"""
import json, subprocess, tempfile, os, sys
STORE = "mywvrg-kv.myshopify.com"

def gql(query, variables=None, mutate=None):
    if mutate is None:
        mutate = query.lstrip().startswith("mutation")
    with tempfile.TemporaryDirectory() as d:
        qf = os.path.join(d, "q.graphql"); open(qf, "w").write(query)
        of = os.path.join(d, "out.json")
        cmd = ["shopify", "store", "execute", "-s", STORE, "--query-file", qf, "--output-file", of, "--no-color", "--no-input"]
        if variables is not None:
            vf = os.path.join(d, "v.json"); open(vf, "w").write(json.dumps(variables)); cmd += ["--variable-file", vf]
        if mutate:
            cmd.append("--allow-mutations")
        for attempt in range(4):
            p = subprocess.run(cmd, capture_output=True, text=True, cwd=d)
            if os.path.exists(of) or "ECONNRESET" not in (p.stdout + p.stderr) and "ETIMEDOUT" not in (p.stdout + p.stderr): break
            import time; time.sleep(3 * (attempt + 1))
        if not os.path.exists(of):
            raise RuntimeError(p.stdout[-3000:] + p.stderr[-3000:])
        return json.loads(open(of).read())

if __name__ == "__main__":
    q = sys.stdin.read()
    v = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
    print(json.dumps(gql(q, v), indent=1))
