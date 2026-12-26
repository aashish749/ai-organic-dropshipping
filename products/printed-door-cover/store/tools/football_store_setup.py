"""(2026-12-26) Full football store: Minecraft product pixel-block-door-cover -> DRAFT (hidden everywhere, not deleted),
home grid order on all-products = Red Devil Legend first, then the 12 live football covers in FOOTBALL order (draft last).
Rerun after adding products."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from football_products import FOOTBALL, handle
COLL = "gid://shopify/Collection/518361448597"
pb = gql('{productByHandle(handle:"pixel-block-door-cover"){id status}}')["productByHandle"]
if pb and pb["status"] != "DRAFT":
    print(gql('mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{status} userErrors{message}}}', {"p": {"id": pb["id"], "status": "DRAFT"}}))
ids = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "football_ids.json")))
order = ["gid://shopify/Product/15679412535445"] + [ids[handle(n)]["product"] for _i, n, _s in FOOTBALL]
moves = [{"id": pid, "newPosition": str(i)} for i, pid in enumerate(order)]
r = gql('mutation($id:ID!,$m:[MoveInput!]!){collectionReorderProducts(id:$id,moves:$m){job{id} userErrors{message}}}', {"id": COLL, "m": moves})
print(r)
