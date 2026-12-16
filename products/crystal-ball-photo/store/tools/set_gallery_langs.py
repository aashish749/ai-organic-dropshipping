"""Upload by-language gallery images to Shopify Files and set product metafields auralume.gallery_<lang>
(list in the same order as the live product media; theme hg-product swaps them per locale)."""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from upload import staged
from gen_gallery_langs import IMGS, OUT
PID = "gid://shopify/Product/16759226368391"
langs = sys.argv[1].split(",") if len(sys.argv) > 1 else ["de", "fr", "it", "es"]
for lang in langs:
    files = [os.path.join(OUT, f"store-gallery-{s}-{lang}.png") for s, *_ in IMGS]
    inp = []
    for f, (s, src, keep, texts) in zip(files, IMGS):
        url, mt = staged(f)
        alt = list(texts.values())[0][lang]
        inp.append({"originalSource": url, "contentType": "IMAGE", "alt": alt, "filename": os.path.basename(f)})
    d = gql('mutation($f:[FileCreateInput!]!){fileCreate(files:$f){files{id} userErrors{message}}}', {"f": inp})["fileCreate"]
    if d["userErrors"]: raise SystemExit(d["userErrors"])
    ids = [x["id"] for x in d["files"]]
    for _ in range(20):
        st = gql('query($i:[ID!]!){nodes(ids:$i){... on MediaImage{fileStatus}}}', {"i": ids})["nodes"]
        if all(n["fileStatus"] == "READY" for n in st): break
        time.sleep(3)
    d = gql('mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){metafields{key} userErrors{message}}}',
            {"m": [{"ownerId": PID, "namespace": "auralume", "key": f"gallery_{lang}", "type": "list.file_reference", "value": json.dumps(ids)}]})
    print(lang, ids, d["metafieldsSet"]["userErrors"])
