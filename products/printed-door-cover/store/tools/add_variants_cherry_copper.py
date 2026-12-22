"""Add Cherry Door + Copper Door styles (videos #550, #580) to the Pixel Block Door Cover, same price as Birch/Iron."""
import time, json
from gql import gql
from upload import staged
P="gid://shopify/Product/15665453498517"; D="../../assets/images/store/"
new=[("Cherry Door","cherry-door-cover-hallway-closed-door-front.jpg","Cherry door pink pixel block door cover installed on a closed bedroom door"),
     ("Copper Door","copper-door-cover-hallway-closed-door-front.jpg","Copper door pixel block door cover installed on a closed bedroom door")]
m=[]
for _,f,alt in new:
    url,_=staged(D+f); m.append({"originalSource":url,"mediaContentType":"IMAGE","alt":alt})
r=gql("""mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id,media:$m){media{id status} mediaUserErrors{message}}}""",{"id":P,"m":m})
ids=[x["id"] for x in r["productCreateMedia"]["media"]]; print(r)
for _ in range(30):
    s=gql("""query($id:ID!){product(id:$id){media(first:30){nodes{id status}}}}""",{"id":P})["product"]["media"]["nodes"]
    if all(x["status"] in ("READY","FAILED") for x in s if x["id"] in ids): break
    time.sleep(3)
vs=[{"optionValues":[{"optionName":"Style","name":n}],"price":"35.00","compareAtPrice":"45.00","inventoryPolicy":"CONTINUE",
     "mediaId":mid,"inventoryItem":{"tracked":False,"requiresShipping":True}} for (n,_,_),mid in zip(new,ids)]
r=gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v){productVariants{id title price} userErrors{field message}}}""",{"p":P,"v":vs})
print(json.dumps(r,indent=1))
vids=[v["id"] for v in r["productVariantsBulkCreate"]["productVariants"]]
for pl,cur in [("gid://shopify/PriceList/31393284245","EUR"),("gid://shopify/PriceList/31393317013","USD")]:
    print(gql("""mutation($pl:ID!,$p:[PriceListPriceInput!]!){priceListFixedPricesAdd(priceListId:$pl,prices:$p){prices{price{amount}} userErrors{message}}}""",
      {"pl":pl,"p":[{"variantId":v,"price":{"amount":"35.00","currencyCode":cur},"compareAtPrice":{"amount":"45.00","currencyCode":cur}} for v in vids]}))
