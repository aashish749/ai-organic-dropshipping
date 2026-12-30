"""Register translations_door_reviews.R on the door_review metaobjects (field body), matched by handle."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from translations_door_reviews import R
nodes = gql('{ metaobjects(type:"door_review", first:100){ nodes{ id handle } } }')["metaobjects"]["nodes"]
for n in nodes:
    if n["handle"] not in R: print("NO TRANSLATION", n["handle"]); continue
    tc = gql('query($id:ID!){ translatableResource(resourceId:$id){ translatableContent{ key digest } } }', {"id": n["id"]})["translatableResource"]["translatableContent"]
    body = [x for x in tc if x["key"] == "body"]
    if not body: print("not translatable?", n["handle"], [x["key"] for x in tc]); continue
    t = [{"locale": l, "key": "body", "value": v, "translatableContentDigest": body[0]["digest"]} for l, v in R[n["handle"]].items()]
    e = gql('mutation($id:ID!,$t:[TranslationInput!]!){ translationsRegister(resourceId:$id, translations:$t){ userErrors{message} } }', {"id": n["id"], "t": t})["translationsRegister"]["userErrors"]
    if e: print(n["handle"], e)
print("done", len(nodes))
