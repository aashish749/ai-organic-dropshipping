import json
from gql import gql
OLD="gid://shopify/Product/15581528686741"
DESC="""<p>Turn any plain bedroom door into a pixel-art block door in under 2 minutes. The stretch-fabric cover slips over the door like a fitted sheet, the elastic edges grip all four sides, and one small cut lets your handle through.</p>
<ul><li><strong>Fits:</strong> most standard interior doors</li><li><strong>Material:</strong> soft, stretchy polyester fabric with elastic edges</li><li><strong>Print:</strong> bright, fade-resistant full-door print</li><li><strong>Install:</strong> no tools, no glue, no damage. Pull it over, cut a small slit for the handle, done</li><li><strong>Care:</strong> machine washable, cold, gentle cycle</li></ul>
<p>The perfect gift for gamers and kids who live in a block world.</p>"""
r=gql("""mutation($id:ID!){productDelete(input:{id:$id}){deletedProductId userErrors{message}}}""",{"id":OLD}); print(r)
r=gql("""mutation($i:ProductSetInput!){productSet(synchronous:true,input:$i){product{id handle variants(first:2){nodes{id inventoryItem{id}}}} userErrors{field message}}}""",{"i":{
 "title":"Pixel Block Door Cover","handle":"pixel-block-door-cover","status":"ACTIVE","vendor":"Puertazo","productType":"Door Cover",
 "descriptionHtml":DESC,"tags":["door cover","gamer room","kids room"],
 "productOptions":[{"name":"Style","values":[{"name":"Birch Door"}]}],
 "variants":[{"optionValues":[{"optionName":"Style","name":"Birch Door"}],"price":"35.00","compareAtPrice":"45.00","inventoryPolicy":"CONTINUE","inventoryItem":{"tracked":False,"requiresShipping":True}}]}})
print(json.dumps(r,indent=1)); p=r["productSet"]["product"]; vid=p["variants"]["nodes"][0]["id"]
for pl,cur in [("gid://shopify/PriceList/31393284245","EUR"),("gid://shopify/PriceList/31393317013","USD")]:
    print(gql("""mutation($pl:ID!,$p:[PriceListPriceInput!]!){priceListFixedPricesAdd(priceListId:$pl,prices:$p){prices{price{amount}} userErrors{message}}}""",{"pl":pl,"p":[{"variantId":vid,"price":{"amount":"35.00","currencyCode":cur},"compareAtPrice":{"amount":"45.00","currencyCode":cur}}]}))
pubs=gql("""{publications(first:20){nodes{id}} catalogs(first:20){nodes{id publication{id}}}}""")
ids={n["id"] for n in pubs["publications"]["nodes"]}|{c["publication"]["id"] for c in pubs["catalogs"]["nodes"] if c.get("publication")}
print(gql("""mutation($id:ID!,$in:[PublicationInput!]!){publishablePublish(id:$id,input:$in){userErrors{message}}}""",{"id":p["id"],"in":[{"publicationId":i} for i in ids]}))
