import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gql import gql
from upload import staged
IMG = "../readglow-images"
media = [
 ("product-black-white-background.jpg", "Holy Glow Bible reading light in black"),
 ("mp4/gif-light-on-book-pages.mp4", "Holy Glow light lying on an open book in bed"),
 ("mp4/gif-features-info.mp4", "Soft even glow across the whole page"),
 ("product-white-white-background.jpg", "Holy Glow Bible reading light in white"),
 ("product-pink-white-background.jpg", "Holy Glow Bible reading light in pink"),
 ("mp4/gif-read-without-waking-banner.mp4", "Reading at night with Holy Glow"),
]
files = []
srcs = {}
for f, alt in media:
    url, mt = staged(os.path.join(IMG, f))
    srcs[f] = url
    files.append({"originalSource": url, "alt": alt, "contentType": "VIDEO" if mt.startswith("video") else "IMAGE", "filename": os.path.basename(f)})
    print("uploaded", f)

desc = open("../copy/product-description.html").read()
colors = {"Black": "product-black-white-background.jpg", "White": "product-white-white-background.jpg", "Pink": "product-pink-white-background.jpg"}
versions = [("Starter Version", "22.95", "52.95"), ("GlowMax+ Version", "24.95", "54.95")]
variants = []
for v, price, cmp in versions:
    for c, img in colors.items():
        variants.append({
            "optionValues": [{"optionName": "Version", "name": v}, {"optionName": "Color", "name": c}],
            "price": price, "compareAtPrice": cmp,
            "inventoryPolicy": "CONTINUE",
            "file": {"originalSource": srcs[img], "contentType": "IMAGE", "filename": img},
            "inventoryItem": {"tracked": False, "requiresShipping": True,
                              "measurement": {"weight": {"value": 0.35, "unit": "KILOGRAMS"}}},
        })
inp = {
  "title": "Holy Glow™ Bible Reading Light",
  "handle": "bible-reading-light",
  "descriptionHtml": desc,
  "vendor": "Holy Glow",
  "productType": "Reading Light",
  "status": "ACTIVE",
  "tags": ["bible light", "reading light", "christian gift"],
  "seo": {"title": "Holy Glow™ Bible Reading Light – Read His Word at Night",
          "description": "The ultra-thin page light that lays right on your Bible. Soft, even glow on every verse, without waking anyone. 30-day money-back guarantee."},
  "productOptions": [
     {"name": "Version", "values": [{"name": v[0]} for v in versions]},
     {"name": "Color", "values": [{"name": c} for c in colors]}],
  "files": files,
  "variants": variants,
}
d = gql("""mutation($i:ProductSetInput!){ productSet(synchronous:true, input:$i){ product{ id handle variants(first:10){nodes{id title price}} } userErrors{field message code} } }""", {"i": inp})
print(json.dumps(d, indent=1))
