"""Create the separate Red Devil Legend Door Cover product (same setup as pixel-block-door-cover, own template)."""
import json, time, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/images/store/")
PRICE, CMP = "24.90", "45.00"   # same as the Minecraft product today
imgs = [("red-devil-legend-door-cover-hallway-front-a.png", "Red devil legend door cover with a football stadium collage on a closed door"),
        ("red-devil-legend-door-cover-hallway-front-b.png", "Red and black football legend print door cover with trophy and floodlit stadium"),
        ("red-devil-legend-door-cover-kid-opening-door-a.png", "Boy opening his bedroom door with the red devil legend door cover")]
DESC = """<p>Turn any plain bedroom door into a red devil legend door in under 2 minutes. The full-door print brings the floodlit stadium, the roaring red crowd, the trophy and the legend celebrating on the pitch right into your room. The stretch-fabric cover slips over the door like a fitted sheet, the elastic edges grip all four sides, and one small cut lets your handle through.</p>
<ul><li><strong>Fits:</strong> most standard interior doors</li><li><strong>Material:</strong> soft, stretchy polyester fabric with elastic edges</li><li><strong>Print:</strong> bright, fade-resistant full-door print</li><li><strong>Install:</strong> no tools, no glue, no damage. Pull it over, cut a small slit for the handle, done</li><li><strong>Care:</strong> machine washable, cold, gentle cycle</li></ul>
<p>The perfect gift for football fans who bleed red.</p>"""

files = []
for f, alt in imgs:
    url, _ = staged(D + f)
    files.append({"originalSource": url, "alt": alt, "contentType": "IMAGE", "filename": f})
inp = {
  "title": "Red Devil Legend Door Cover", "handle": "red-devil-legend-door-cover", "status": "ACTIVE",
  "vendor": "Door Cover USA", "productType": "Door Cover", "templateSuffix": "red-devil-legend",
  "descriptionHtml": DESC, "tags": ["door cover", "football fan", "sports room", "kids room"],
  "seo": {"title": "Red Devil Legend Door Cover – Football Fan Door Makeover",
          "description": "Turn your bedroom door into a red devil football legend door in 2 minutes. Stretch fabric, elastic edges, no tools, no marks. 30-day guarantee."},
  "productOptions": [{"name": "Style", "values": [{"name": "Red Devil Legend"}]}],
  "files": files,
  "variants": [{"optionValues": [{"optionName": "Style", "name": "Red Devil Legend"}], "price": PRICE, "compareAtPrice": CMP,
                "inventoryPolicy": "CONTINUE", "file": {"originalSource": files[0]["originalSource"], "contentType": "IMAGE", "filename": imgs[0][0]},
                "inventoryItem": {"tracked": False, "requiresShipping": True}}],
}
r = gql("""mutation($i:ProductSetInput!){productSet(synchronous:true,input:$i){product{id handle variants(first:2){nodes{id}}} userErrors{field message code}}}""", {"i": inp})
print(json.dumps(r, indent=1))
p = r["productSet"]["product"]; vid = p["variants"]["nodes"][0]["id"]
for pl, cur in [("gid://shopify/PriceList/31393284245", "EUR"), ("gid://shopify/PriceList/31393317013", "USD")]:
    print(gql("""mutation($pl:ID!,$p:[PriceListPriceInput!]!){priceListFixedPricesAdd(priceListId:$pl,prices:$p){prices{price{amount}} userErrors{message}}}""",
              {"pl": pl, "p": [{"variantId": vid, "price": {"amount": PRICE, "currencyCode": cur}, "compareAtPrice": {"amount": CMP, "currencyCode": cur}}]}))
pubs = gql("""{publications(first:20){nodes{id}} catalogs(first:20){nodes{id publication{id}}}}""")
ids = {n["id"] for n in pubs["publications"]["nodes"]} | {c["publication"]["id"] for c in pubs["catalogs"]["nodes"] if c.get("publication")}
print(gql("""mutation($id:ID!,$in:[PublicationInput!]!){publishablePublish(id:$id,input:$in){userErrors{message}}}""", {"id": p["id"], "in": [{"publicationId": i} for i in ids]}))
for _ in range(20):
    s = gql("""query($id:ID!){product(id:$id){media(first:10){nodes{status alt}}}}""", {"id": p["id"]})["product"]["media"]["nodes"]
    if all(x["status"] in ("READY", "FAILED") for x in s): break
    time.sleep(3)
print(s)
