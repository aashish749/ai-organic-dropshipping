"""(2026-12-26) Create the 13 football door covers (football_products.FOOTBALL), ONE photo each, same setup as Red Devil Legend
(Product/15679412535445): $24.90 / compare $45 in USD + EUR + UK/CA/AU price lists, one variant (Style = design name),
inventory untracked + continue selling, requires shipping, weight 0, taxable, template product.football, shared description.
Published on every publication (Online Store, Shop, POS + both market catalogs). Status from FOOTBALL (2469 = DRAFT).
Idempotent: an existing handle is skipped. Writes football_ids.json (handle -> hub img, product gid, variant gid, status)."""
import json, time, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
from football_products import FOOTBALL, handle, title
from translations_descriptions import FOOTBALL_DESC
from translations_football import SEO_DESC
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "../../assets/images/store/hq/football/")
PRICE, CMP = "24.90", "45.00"
PLS = [("gid://shopify/PriceList/31393284245", "EUR"), ("gid://shopify/PriceList/31393317013", "USD")]
pubs = gql("""{publications(first:20){nodes{id}} catalogs(first:20){nodes{id publication{id}}}}""")
PUB_IDS = {n["id"] for n in pubs["publications"]["nodes"]} | {c["publication"]["id"] for c in pubs["catalogs"]["nodes"] if c.get("publication")}
out_f = os.path.join(HERE, "football_ids.json")
out = json.load(open(out_f)) if os.path.exists(out_f) else {}
for img, name, status in FOOTBALL:
    h = handle(name)
    ex = gql('query($h:String!){productByHandle(handle:$h){id status variants(first:2){nodes{id}}}}', {"h": h})["productByHandle"]
    if ex:
        print("exists", h); out.setdefault(h, {"hub_img": img, "title": title(name), "product": ex["id"], "variant": ex["variants"]["nodes"][0]["id"], "status": ex["status"]})  # 2026-12-29: never overwrite (renamed titles)
        continue
    fn = h + ".png"
    url, _ = staged(D + fn)
    f = {"originalSource": url, "alt": f"{name} football door cover on a bedroom door", "contentType": "IMAGE", "filename": fn}
    inp = {"title": title(name), "handle": h, "status": status, "vendor": "Door Cover USA", "productType": "Door Cover",
           "templateSuffix": "football", "descriptionHtml": FOOTBALL_DESC[0],
           "tags": ["door cover", "football fan", "kids room", "sports room"],
           "seo": {"title": f"{title(name)} – Football Fan Door Makeover", "description": SEO_DESC},
           "productOptions": [{"name": "Style", "values": [{"name": name}]}], "files": [f],
           "variants": [{"optionValues": [{"optionName": "Style", "name": name}], "price": PRICE, "compareAtPrice": CMP,
                         "inventoryPolicy": "CONTINUE", "taxable": True, "file": {"originalSource": url, "contentType": "IMAGE", "filename": fn},
                         "inventoryItem": {"tracked": False, "requiresShipping": True, "measurement": {"weight": {"unit": "POUNDS", "value": 0}}}}]}
    r = gql("""mutation($i:ProductSetInput!){productSet(synchronous:true,input:$i){product{id variants(first:2){nodes{id}}} userErrors{field message code}}}""", {"i": inp})["productSet"]
    if r["userErrors"]: print("ERR", h, r["userErrors"]); continue
    p = r["product"]; vid = p["variants"]["nodes"][0]["id"]
    for pl, cur in PLS:
        e = gql("""mutation($pl:ID!,$p:[PriceListPriceInput!]!){priceListFixedPricesAdd(priceListId:$pl,prices:$p){userErrors{message}}}""",
                {"pl": pl, "p": [{"variantId": vid, "price": {"amount": PRICE, "currencyCode": cur}, "compareAtPrice": {"amount": CMP, "currencyCode": cur}}]})
        if e["priceListFixedPricesAdd"]["userErrors"]: print("ERR price", h, cur, e)
    e = gql("""mutation($id:ID!,$in:[PublicationInput!]!){publishablePublish(id:$id,input:$in){userErrors{message}}}""", {"id": p["id"], "in": [{"publicationId": i} for i in PUB_IDS]})
    if e["publishablePublish"]["userErrors"]: print("ERR publish", h, e)
    out[h] = {"hub_img": img, "title": title(name), "product": p["id"], "variant": vid, "status": status}
    json.dump(out, open(out_f, "w"), indent=1)
    print("created", h, p["id"], vid, status)
json.dump(out, open(out_f, "w"), indent=1)
time.sleep(5)
for h, v in out.items():
    s = gql('query($id:ID!){product(id:$id){media(first:5){nodes{status}}}}', {"id": v["product"]})["product"]["media"]["nodes"]
    print(h, [x["status"] for x in s])
