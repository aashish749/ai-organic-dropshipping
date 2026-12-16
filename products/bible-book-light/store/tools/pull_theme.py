import sys, os, json, base64
sys.path.insert(0, os.path.dirname(__file__))
from gql import gql
TID = "gid://shopify/OnlineStoreTheme/191300829333"
out = sys.argv[1]
after = None; n = 0
while True:
    d = gql("""query($id:ID!,$after:String){ theme(id:$id){ files(first:50, after:$after){ pageInfo{hasNextPage endCursor} nodes{ filename body{ __typename ... on OnlineStoreThemeFileBodyText{content} ... on OnlineStoreThemeFileBodyBase64{contentBase64} ... on OnlineStoreThemeFileBodyUrl{url} } } } } }""", {"id": TID, "after": after})
    f = d["theme"]["files"]
    for node in f["nodes"]:
        p = os.path.join(out, node["filename"]); os.makedirs(os.path.dirname(p), exist_ok=True)
        b = node["body"]
        if b["__typename"].endswith("Text"): open(p, "w").write(b["content"])
        elif b["__typename"].endswith("Base64"): open(p, "wb").write(base64.b64decode(b["contentBase64"]))
        else: open(p + ".url", "w").write(b["url"])
        n += 1
    if not f["pageInfo"]["hasNextPage"]: break
    after = f["pageInfo"]["endCursor"]
print("files", n)
