"""Temporary test products for the master PDP preview in the Door Cover USA store (UNLISTED, delete after).
Robe for Two (theme test): Bundle = Cuddle Basic 66.95/95.95, Cuddle Premium 76.95/114.95 + 3 free gift products at 0."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
F = json.load(open(os.path.join(os.path.dirname(__file__), "test_files.json")))
ids_path = os.path.join(os.path.dirname(__file__), "test_ids.json")
ids = json.load(open(ids_path)) if os.path.exists(ids_path) else {}
pub = [p["id"] for p in gql("{ publications(first:20){ nodes{ id name } } }")["publications"]["nodes"] if p["name"] == "Online Store"][0]
loc = gql("{ locations(first:1){ nodes{ id } } }")["locations"]["nodes"][0]["id"]
M = """mutation($i:ProductSetInput!){ productSet(synchronous:true, input:$i){ product{ id handle variants(first:5){ nodes{ id title } } } userErrors{ field message } } }"""
def make(key, title, handle, options, variants, files, desc):
    i = {"title": title, "handle": handle, "status": "UNLISTED", "descriptionHtml": desc, "vendor": "Theme test",
         "productOptions": [{"name": options[0], "values": [{"name": v[0]} for v in variants]}],
         "variants": [{"optionValues": [{"optionName": options[0], "name": v[0]}], "price": v[1], "compareAtPrice": v[2], "inventoryPolicy": "CONTINUE"} for v in variants],
         "files": [{"originalSource": F[f]["url"], "contentType": "IMAGE", "alt": title} for f in files]}
    if key in ids: i["id"] = ids[key]["id"]
    r = gql(M, {"i": i})["productSet"]
    if r["userErrors"]: print(key, r["userErrors"]); return
    p = r["product"]; ids[key] = {"id": p["id"], "handle": p["handle"], "variants": {v["title"]: v["id"] for v in p["variants"]["nodes"]}}
    gql("""mutation($id:ID!,$p:[PublicationInput!]!){ publishablePublish(id:$id, input:$p){ userErrors{message} } }""", {"id": p["id"], "p": [{"publicationId": pub}]})
    print(key, p["handle"], ids[key]["variants"])
make("robe", "Robe for Two (theme test)", "robe-for-two-theme-test", ["Bundle"],
     [("Cuddle Basic", "66.95", "95.95"), ("Cuddle Premium", "76.95", "114.95")],
     ["clingmates-robe-main.jpg", "clingmates-robe-benefits.jpg", "clingmates-robe-steps.jpg", "clingmates-robe-details.jpg", "clingmates-robe-guarantee.jpg", "clingmates-robe-size.jpg"],
     "<p>One oversized plush robe built for two people at once: two hoods, one shared pocket and a double layer of velvet-soft fleece. Slip in together, pull the hoods up and stay close on the couch, the porch or movie night without fighting over the blanket.</p>")
for k, t, h, img, cmp in [("gift1", "Question & Dare Game", "question-dare-game-theme-test", "clingmates-30-nights.jpg", "5.95"),
                         ("gift2", "Priority Shipping", "priority-shipping-theme-test", "clingmates-priority-shipping.jpg", "3.95"),
                         ("gift3", "DIY Love Coupons", "diy-love-coupons-theme-test", "clingmates-love-coupons.jpg", "4.95")]:
    make(k, t, h, ["Title"], [("Default Title", "0.00", cmp)], [img], "<p>Free gift.</p>")
json.dump(ids, open(ids_path, "w"), indent=1)
