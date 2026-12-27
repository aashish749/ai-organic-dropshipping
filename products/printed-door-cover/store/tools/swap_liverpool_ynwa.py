"""Swap the Liverpool product photos for the new YNWA set (door-front, pulling-on, stretching-down, handle-closeup). 2026-12-26."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/images/store/football/")
PID = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "football_ids.json")))["never-walk-alone-door-cover"]["product"]
shots = [("door-front", "Liverpool football door cover on a bedroom door"), ("pulling-on", "Pulling the Liverpool door cover over the door"),
         ("stretching-down", "Stretching the Liverpool door cover down over the door"), ("handle-closeup", "Liverpool door cover fabric sliding past the door handle")]
old = [n["id"] for n in gql("query($id:ID!){product(id:$id){media(first:30){nodes{id}}}}", {"id": PID})["product"]["media"]["nodes"]]
m = []
for s, alt in shots:
    url, _ = staged(f"{D}liverpool-ynwa-door-cover-{s}.png"); m.append({"originalSource": url, "mediaContentType": "IMAGE", "alt": alt})
r = gql("mutation($id:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$id,media:$m){media{id} mediaUserErrors{message}}}", {"id": PID, "m": m})
print("created", r["productCreateMedia"])
new = [x["id"] for x in r["productCreateMedia"]["media"]]
for _ in range(20):
    time.sleep(5)
    st = gql("query($id:ID!){product(id:$id){media(first:30){nodes{id status}}}}", {"id": PID})["product"]["media"]["nodes"]
    if all(n["status"] == "READY" for n in st if n["id"] in new): break
print(gql("mutation($p:ID!,$m:[ID!]!){productDeleteMedia(productId:$p,mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}", {"p": PID, "m": old}))
print(gql("query($id:ID!){product(id:$id){media(first:30){nodes{status alt ... on MediaImage{image{url}}}}}}", {"id": PID}))
