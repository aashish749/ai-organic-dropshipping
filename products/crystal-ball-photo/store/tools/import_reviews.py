"""Import supplier-product reviews (scraped from misesferas Loox, machine-stitched + off-market ones removed) as hg_review metaobjects.
English = base text; de/fr/it/es registered as translations. verified=false (not Auralume buyers). Featured = 3 under ATC."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
import reviews_part1, reviews_part2
H = os.path.dirname(os.path.abspath(__file__))
SKIP = {42}; FEATURED = {2, 94, 97}
scr = [x for x in json.load(open(os.path.join(H, "../competitor-misesferas/reviews-loox-168-scraped.json"))) if not x["looks_stitched"]]
photos = json.load(open(os.path.join(H, "review_photo_ids.json")))
R = sorted([x for x in reviews_part1.REVIEWS + reviews_part2.REVIEWS if x["i"] not in SKIP], key=lambda x: x["i"])
made = []
for x in R:
    src = scr[x["i"]]
    handle = "r-%03d-" % x["i"] + re.sub(r"[^a-z0-9]+", "-", x["name"].lower()).strip("-") + "-" + src["id"].lower()
    fields = [{"key": "name", "value": x["name"]}, {"key": "body", "value": x["en"]}, {"key": "rating", "value": str(src["rating"] or 5)},
              {"key": "verified", "value": "false"}, {"key": "featured", "value": "true" if x["i"] in FEATURED else "false"}]
    if src["id"] in photos: fields.append({"key": "photo", "value": photos[src["id"]]})
    d = gql('mutation($h:MetaobjectHandleInput!,$m:MetaobjectUpsertInput!){metaobjectUpsert(handle:$h, metaobject:$m){metaobject{id} userErrors{field message}}}',
            {"h": {"type": "hg_review", "handle": handle}, "m": {"fields": fields}})
    r = d["metaobjectUpsert"]
    if r["userErrors"]: print(x["i"], r["userErrors"]); continue
    made.append((r["metaobject"]["id"], x))
print("upserted", len(made))
n = 0
for mid, x in made:
    tc = gql('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key value digest}}}', {"id": mid})["translatableResource"]["translatableContent"]
    body = [c for c in tc if c["key"] == "body"]
    if not body: print("no body key", mid); continue
    t = [{"locale": l, "key": "body", "value": x[l], "translatableContentDigest": body[0]["digest"]} for l in ("de", "fr", "it", "es")]
    r = gql('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id, translations:$t){translations{key} userErrors{message}}}', {"id": mid, "t": t})["translationsRegister"]
    if r["userErrors"]: print(x["i"], r["userErrors"])
    n += len(r["translations"] or [])
print("translations", n)
