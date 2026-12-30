"""Import real door cover reviews (reviews/imported-door-reviews.json, from DoorFoto + AliExpress listings of the same product)
as metaobject type door_review (separate from hg_review = old Bible-light reviews). verified=false (not our buyers), no dates
(the originals are from 2022-2026, older than this store). Dropped: custom/made-to-size orders, other-store shipping-speed claims,
'haven't hung it yet', Xmas-design-specific. 'Verified Buyer' (AliExpress placeholder) shown as 'Customer'."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
sys.path.insert(0, "/Users/aashischalise/Desktop/Ai organic dropshipping/products/custom-hoodie/store/tools")
from upload import staged
here = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(here, "../reviews/imported-door-reviews.json")))
DROP = {4, 15, 21, 24, 28, 29, 31, 37}
if not gql('{ metaobjectDefinitionByType(type:"door_review"){ id } }')["metaobjectDefinitionByType"]:
    print(gql("""mutation($d:MetaobjectDefinitionCreateInput!){ metaobjectDefinitionCreate(definition:$d){ metaobjectDefinition{id} userErrors{message} } }""",
        {"d": {"type": "door_review", "name": "Door cover review", "access": {"storefront": "PUBLIC_READ"}, "capabilities": {"translatable": {"enabled": True}},
               "fieldDefinitions": [{"key": "name", "name": "Name", "type": "single_line_text_field"}, {"key": "body", "name": "Review", "type": "multi_line_text_field"},
                                    {"key": "rating", "name": "Rating", "type": "number_integer"}, {"key": "photo", "name": "Photo", "type": "file_reference"},
                                    {"key": "verified", "name": "Verified", "type": "boolean"}, {"key": "date", "name": "Date", "type": "date"},
                                    {"key": "source", "name": "Source URL (internal)", "type": "url"}]}}))
M = """mutation($h:MetaobjectHandleInput!,$m:MetaobjectUpsertInput!){ metaobjectUpsert(handle:$h, metaobject:$m){ metaobject{id} userErrors{message} } }"""
n = 0
for i, r in enumerate(R):
    if i in DROP: continue
    name = "Customer" if r["name"].strip().lower() == "verified buyer" else r["name"]
    f = [{"key": "name", "value": name}, {"key": "body", "value": r["body"]}, {"key": "rating", "value": str(r["rating"])},
         {"key": "verified", "value": "false"}, {"key": "source", "value": r["source_url"]}]
    if r.get("photo_file"):
        url, mt = staged(r["photo_file"])
        fc = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{message} } }""", {"f": [{"originalSource": url, "contentType": "IMAGE", "alt": "Customer photo of the door cover"}]})["fileCreate"]
        f.append({"key": "photo", "value": fc["files"][0]["id"]})
    e = gql(M, {"h": {"type": "door_review", "handle": f"d-{i:03d}"}, "m": {"fields": f}})["metaobjectUpsert"]["userErrors"]
    if e: print(i, e)
    n += 1
print("imported", n)
