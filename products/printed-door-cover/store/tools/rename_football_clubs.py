"""(2026-12-26) Rename the live football products to the real club/player name (title, Style value, SEO title, image alt). Handles unchanged."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from football_products import FOOTBALL, handle, title, display
from translations_football import SEO_DESC
ids = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "football_ids.json")))
for _i, old, _s in FOOTBALL:
    new = display(old)
    if new == old: continue
    v = ids[handle(old)]; pid = v["product"]
    r = gql("mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{title} userErrors{message}}}",
            {"p": {"id": pid, "title": title(new), "seo": {"title": f"{title(new)} – Football Fan Door Makeover", "description": SEO_DESC}}})
    print(r["productUpdate"])
    q = gql("""query($id:ID!){product(id:$id){options{id optionValues{id name}} media(first:20){nodes{id alt}}}}""", {"id": pid})["product"]
    o = q["options"][0]
    r = gql("""mutation($pid:ID!,$o:OptionUpdateInput!,$u:[OptionValueUpdateInput!]){productOptionUpdate(productId:$pid,option:$o,optionValuesToUpdate:$u){userErrors{message}}}""",
            {"pid": pid, "o": {"id": o["id"]}, "u": [{"id": o["optionValues"][0]["id"], "name": new}]})
    print(" option", r["productOptionUpdate"]["userErrors"])
    upd = [{"id": m["id"], "alt": m["alt"].replace(old.lower(), new).replace(old, new)} for m in q["media"]["nodes"] if m["alt"]]
    if upd:
        r = gql("""mutation($pid:ID!,$m:[UpdateMediaInput!]!){productUpdateMedia(productId:$pid,media:$m){mediaUserErrors{message}}}""", {"pid": pid, "m": upd})
        print(" alt", r["productUpdateMedia"]["mediaUserErrors"])
    v["title"] = title(new)
json.dump(ids, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "football_ids.json"), "w"), indent=1, ensure_ascii=False)
