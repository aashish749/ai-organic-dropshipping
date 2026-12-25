"""(v2: Codex HQ versions + operator image, 2026-12-25) Replace the Red Devil Legend product photos with real frames from the Revdoor reel (operator 2026-12-25)."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
P = "gid://shopify/Product/15679412535445"
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/images/store/")
imgs = [("hq/red-devil-legend-door-cover-hq-door-front.png", "Red devil legend football door cover on a bedroom door"),
        ("hq/red-devil-legend-door-cover-hq-door-open.png", "Red devil legend door cover on an open bedroom door"),
        ("hq/red-devil-legend-door-cover-hq-pulling-on.png", "Pulling the red devil legend door cover over the door"),
        ("hq/red-devil-legend-door-cover-hq-stretching-down.png", "Stretching the door cover down over the door"),
        ("hq/red-devil-legend-door-cover-hq-handle-closeup.png", "Door cover fabric sliding past the door handle")]
old = [n["id"] for n in gql("""query($id:ID!){product(id:$id){media(first:50){nodes{id}}}}""", {"id": P})["product"]["media"]["nodes"]]
m = []
for f, alt in imgs:
    url, _ = staged(D + f); m.append({"originalSource": url, "mediaContentType": "IMAGE", "alt": alt})
r = gql("""mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id,media:$m){media{id} mediaUserErrors{message}}}""", {"id": P, "m": m})
print(r["productCreateMedia"]["mediaUserErrors"])
for _ in range(30):
    s = gql("""query($id:ID!){product(id:$id){media(first:50){nodes{id status}}}}""", {"id": P})["product"]["media"]["nodes"]
    if all(x["status"] in ("READY", "FAILED") for x in s if x["id"] not in old): break
    time.sleep(3)
if old:
    print(gql("""mutation($id:ID!,$m:[ID!]!){productDeleteMedia(productId:$id,mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}""", {"id": P, "m": old}))
print([x["status"] for x in gql("""query($id:ID!){product(id:$id){media(first:50){nodes{status}}}}""", {"id": P})["product"]["media"]["nodes"]])
