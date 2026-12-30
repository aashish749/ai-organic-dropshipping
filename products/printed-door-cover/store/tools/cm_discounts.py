"""Discounts for the master PDP (clingmates-style) theme on Door Cover USA.
- NEXTDOOR20: code, 20% off everything, once per customer (the '20% OFF your next design' gift; printed on the order as a line property).
- 'Door covers: 2 for $45': automatic 9.64% off door covers (collection all-products) when 2+ are in the cart -> 2 x 24.90 = 45.00
  in USD and EUR (same numbers in every price list). Free shipping on 2+ already exists (DiscountAutomaticNode/1691777237141).
Usage: python3 cm_discounts.py create | bundle-on | bundle-off | status"""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
IDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cm_discount_ids.json")
ids = json.load(open(IDS)) if os.path.exists(IDS) else {}
COLL = "gid://shopify/Collection/518361448597"
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
if cmd == "create":
    if "code" not in ids:
        r = gql("""mutation($d:DiscountCodeBasicInput!){ discountCodeBasicCreate(basicCodeDiscount:$d){ codeDiscountNode{id} userErrors{field message} } }""",
            {"d": {"title": "NEXTDOOR20 (free gift: 20% off the next design)", "code": "NEXTDOOR20", "startsAt": now, "appliesOncePerCustomer": True,
                   "customerSelection": {"all": True}, "customerGets": {"value": {"percentage": 0.2}, "items": {"all": True}},
                   "combinesWith": {"productDiscounts": False, "orderDiscounts": False, "shippingDiscounts": True}}})
        print(r); ids["code"] = r["discountCodeBasicCreate"]["codeDiscountNode"]["id"]
    if "bundle" not in ids:
        r = gql("""mutation($d:DiscountAutomaticBasicInput!){ discountAutomaticBasicCreate(automaticBasicDiscount:$d){ automaticDiscountNode{id} userErrors{field message} } }""",
            {"d": {"title": "Door covers: 2 for $45", "startsAt": now, "minimumRequirement": {"quantity": {"greaterThanOrEqualToQuantity": "2"}},
                   "customerGets": {"value": {"percentage": 0.0964}, "items": {"collections": {"add": [COLL]}}},
                   "combinesWith": {"productDiscounts": False, "orderDiscounts": False, "shippingDiscounts": True}}})
        print(r); ids["bundle"] = r["discountAutomaticBasicCreate"]["automaticDiscountNode"]["id"]
    json.dump(ids, open(IDS, "w"), indent=1)
elif cmd in ("bundle-on", "bundle-off"):
    m = "discountAutomaticActivate" if cmd == "bundle-on" else "discountAutomaticDeactivate"
    print(gql(f"""mutation($id:ID!){{ {m}(id:$id){{ automaticDiscountNode{{ automaticDiscount{{ ... on DiscountAutomaticBasic{{ status }} }} }} userErrors{{message}} }} }}""", {"id": ids["bundle"]}))
print(gql("""{ discountNodes(first:20){ nodes{ id discount{ __typename ... on DiscountAutomaticBasic{title status} ... on DiscountAutomaticFreeShipping{title status} ... on DiscountCodeBasic{title status} } } } }"""))
