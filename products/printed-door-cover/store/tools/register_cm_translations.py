"""Register translations_cm.T on the CM theme (matches theme translatable keys by English value + digest). Reports untranslated keys."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../custom-hoodie/store/tools")))
from gql import gql
from translations_cm import T, KEEP
TID = sys.argv[1] if len(sys.argv) > 1 else "gid://shopify/OnlineStoreTheme/192396001429"
c = gql('query($id:ID!){ translatableResource(resourceId:$id){ translatableContent{ key value digest } } }', {"id": TID})["translatableResource"]["translatableContent"]
mine = [x for x in c if x["key"].startswith("section.") and x["value"] and re.search(r"[A-Za-z]{2}", x["value"])
        and not x["value"].startswith(("shopify://", "http", "/")) and not re.fullmatch(r"[a-z_0-9,]+", x["value"])]
missing = sorted({x["value"] for x in mine if x["value"] not in T and x["value"] not in KEEP})
for loc in ("de", "fr", "it", "es"):
    tr = [{"locale": loc, "key": x["key"], "value": T[x["value"]][loc], "translatableContentDigest": x["digest"]} for x in mine if x["value"] in T]
    for i in range(0, len(tr), 50):
        r = gql('mutation($id:ID!,$t:[TranslationInput!]!){ translationsRegister(resourceId:$id, translations:$t){ translations{key} userErrors{field message} } }', {"id": TID, "t": tr[i:i+50]})["translationsRegister"]
        if r["userErrors"]: print(loc, r["userErrors"][:3])
    print(loc, len(tr), "registered")
print("untranslated:", missing)
