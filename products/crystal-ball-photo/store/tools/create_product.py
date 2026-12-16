import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gql import gql
from upload import staged
IMG = "../gallery-images"
media = [
 ("01-crystal-ball-photo-lamp-couple-engraved-white-background.png", "Personalized crystal ball with a couple's photo engraved inside, glowing on a wooden base"),
 ("02-crystal-ball-glowing-cat-photo-miss-you-baby-base.png", "Crystal ball with a cat photo glowing on a base engraved Miss you baby"),
 ("03-crystal-ball-ultrasound-glowing-on-nightstand.png", "Crystal ball with an ultrasound photo glowing on a nightstand"),
 ("04-crystal-ball-placed-on-wooden-base-glowing.png", "Placing the crystal ball on its wooden LED base"),
 ("05-crystal-ball-ultrasound-in-black-gift-box.png", "Crystal ball with ultrasound photo in a black gift box"),
 ("06-crystal-ball-ultrasound-in-white-gift-box.png", "Crystal ball with ultrasound photo in a white gift box"),
]
files = []
for f, alt in media:
    url, mt = staged(os.path.join(IMG, f))
    files.append({"originalSource": url, "alt": alt, "contentType": "IMAGE", "filename": f})
    print("uploaded", f)
desc = open("../copy/product-description.html").read()
sizes = [("6 cm", "29.95", "39.95"), ("8 cm", "39.95", "49.95")]
variants = [{"optionValues": [{"optionName": "Size", "name": s}], "price": p, "compareAtPrice": c,
             "inventoryPolicy": "CONTINUE",
             "inventoryItem": {"tracked": False, "requiresShipping": True, "measurement": {"weight": {"value": 0.45, "unit": "KILOGRAMS"}}}}
            for s, p, c in sizes]
inp = {
  "title": "Auralume™ Personalized Photo Crystal Ball",
  "handle": "photo-crystal-ball",
  "descriptionHtml": desc,
  "vendor": "Auralume", "productType": "Personalized Gift", "status": "ACTIVE",
  "tags": ["crystal ball", "personalized gift", "photo gift"],
  "seo": {"title": "Auralume™ Personalized Photo Crystal Ball – Your Photo, Glowing",
          "description": "Your photo laser-engraved inside a crystal ball that glows on a wooden LED base. Add a name or date. Free shipping, 30-day guarantee."},
  "productOptions": [{"name": "Size", "values": [{"name": s[0]} for s in sizes]}],
  "files": files, "variants": variants,
}
d = gql("""mutation($i:ProductSetInput!){ productSet(synchronous:true, input:$i){ product{ id handle variants(first:10){nodes{id title price}} } userErrors{field message code} } }""", {"i": inp})
print(json.dumps(d, indent=1))
