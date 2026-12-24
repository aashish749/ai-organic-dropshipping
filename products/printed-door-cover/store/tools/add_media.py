import time
from gql import gql
from upload import staged
P="gid://shopify/Product/15665453498517"; D="../../assets/images/store/"
imgs=[("birch-door-cover-hallway-closed-door-front-a.png","Pixel block door cover installed on a closed bedroom door"),
("birch-door-cover-before-after-split-a.png","Plain white door before and the same door with the pixel block cover after"),
("birch-door-cover-kid-opening-door-b.png","Boy opening his bedroom door with the pixel block door cover"),
("birch-door-cover-teen-bedroom-door-front-b.png","Pixel block door cover in a gamer bedroom"),
("birch-door-cover-folded-on-bed-b.png","Folded door cover with elastic edges next to scissors")]
m=[]
for f,alt in imgs:
    url,_=staged(D+f); m.append({"originalSource":url,"mediaContentType":"IMAGE","alt":alt})
r=gql("""mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id,media:$m){media{id status} mediaUserErrors{message}}}""",{"id":P,"m":m})
print(r)
for _ in range(20):
    s=gql("""query($id:ID!){product(id:$id){media(first:10){nodes{status alt}}}}""",{"id":P})["product"]["media"]["nodes"]
    if all(x["status"] in ("READY","FAILED") for x in s): break
    time.sleep(3)
print(s)
