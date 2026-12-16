"""Product gallery = old white-background shot + the 12 store images, in this order. Old portrait shots removed (files stay in ../gallery-images)."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
PID = "gid://shopify/Product/16759226368391"
KEEP_FIRST = "gid://shopify/MediaImage/78344329003399"
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/images/store")
NEW = [
 ("store-1-lifestyle-glowing-on-living-room-shelf-evening-v2.png", "Photo crystal ball glowing warm on a living room shelf in the evening"),
 ("store-info-1-features-callouts-around-glowing-ball.png", "Your photo engraved in 3D, crystal-clear glass, warm LED wooden base, personal text engraved"),
 ("store-2-your-photo-to-crystal-ball-printed-photo-in-hand-v2.png", "Printed couple photo held next to the same photo engraved in a crystal ball"),
 ("store-info-4-perfect-for-couples-pets-babies-family.png", "Crystal balls engraved with a couple, a dog, a newborn and a family"),
 ("store-3-gift-hands-holding-glowing-ball-receiving-present-v2.png", "Woman holding a glowing photo crystal ball she received as a gift"),
 ("store-info-5-light-on-vs-light-off-day-night.png", "Crystal ball with the light off by day and glowing at night"),
 ("store-4-use-case-pet-memorial-golden-retriever-engraved-v1.png", "Crystal ball engraved with a golden retriever as a pet memorial"),
 ("store-info-7-vs-ordinary-photo-frame-comparison.png", "Photo crystal ball compared with an ordinary photo frame"),
 ("store-3-gift-open-box-with-ribbon-crystal-ball-inside-v1.png", "Crystal ball and wooden base in an open black gift box with a red ribbon"),
 ("store-info-8-fits-in-your-hand-size-scale.png", "Crystal ball resting in a hand to show its size"),
 ("store-4-use-case-new-baby-family-engraved-nursery-v2.png", "Crystal ball engraved with parents and their newborn in a nursery"),
 ("store-info-6-gift-occasions-anniversary-birthday-christmas.png", "Gift for anniversaries, birthdays, Valentine's Day, Christmas, Mother's Day and in loving memory"),
]
cur = gql('query($id:ID!){product(id:$id){media(first:50){nodes{id alt}}}}', {"id": PID})["product"]["media"]["nodes"]
have = {m["alt"] for m in cur}
media = []
for f, alt in NEW:
    if alt in have: continue
    url, mt = staged(os.path.join(IMG, f)); media.append({"originalSource": url, "alt": alt, "mediaContentType": "IMAGE"}); print("staged", f)
if media:
    d = gql('mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id, media:$m){media{id} mediaUserErrors{message}}}', {"id": PID, "m": media})
    print(d["productCreateMedia"]["mediaUserErrors"])
old = [m["id"] for m in cur if m["id"] != KEEP_FIRST and m["alt"] not in {a for _, a in NEW}]
if old:
    d = gql('mutation($id:ID!,$m:[ID!]!){productDeleteMedia(productId:$id, mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}', {"id": PID, "m": old}); print("deleted", d)
time.sleep(8)
cur = gql('query($id:ID!){product(id:$id){media(first:50){nodes{id alt status}}}}', {"id": PID})["product"]["media"]["nodes"]
byalt = {m["alt"]: m["id"] for m in cur}
order = [KEEP_FIRST] + [byalt[a] for _, a in NEW]
moves = [{"id": i, "newPosition": str(n)} for n, i in enumerate(order)]
d = gql('mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id, moves:$m){userErrors{message}}}', {"id": PID, "m": moves}); print(d)
time.sleep(4)
for m in gql('query($id:ID!){product(id:$id){media(first:50){nodes{alt status}}}}', {"id": PID})["product"]["media"]["nodes"]: print(m["status"], m["alt"][:70])
