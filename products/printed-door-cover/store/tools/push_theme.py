import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
TID = "gid://shopify/OnlineStoreTheme/191300829333"
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../theme")
files = sys.argv[1:]
delete = [f[1:] for f in files if f.startswith("-")]
up = [f for f in files if not f.startswith("-")]
if up:
    inp = [{"filename": f, "body": {"type": "TEXT", "value": open(os.path.join(root, f)).read()}} for f in up]
    for i in range(0, len(inp), 10):
        d = gql("""mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{filename} userErrors{filename code message} } }""", {"id": TID, "f": inp[i:i+10]})
        r = d["themeFilesUpsert"]; print("ok:", [x["filename"] for x in r["upsertedThemeFiles"] or []]); 
        for e in r["userErrors"]: print("ERR", e)
if delete:
    d = gql("""mutation($id:ID!,$f:[String!]!){ themeFilesDelete(themeId:$id, files:$f){ deletedThemeFiles{filename} userErrors{filename code message} } }""", {"id": TID, "f": delete})
    print(d)
