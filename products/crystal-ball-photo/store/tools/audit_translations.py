"""List every customer-facing text that has NO (or an outdated) translation in de/fr/it/es.
Usage: python3 -I audit_translations.py   -> prints 'all translated' or the gaps."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
TYPES = ['PRODUCT','PRODUCT_OPTION','PRODUCT_OPTION_VALUE','ONLINE_STORE_THEME_JSON_TEMPLATE','ONLINE_STORE_THEME_SECTION_GROUP','ONLINE_STORE_THEME_SETTINGS_CATEGORY','MENU','LINK','PAGE','DELIVERY_METHOD_DEFINITION','SHOP_POLICY','METAOBJECT','SHOP','COLLECTION','EMAIL_TEMPLATE']
LANGS = ("de", "fr", "it", "es")
KEEP = {"Auralume", "Auralume™"}  # brand words stay English
SKIP_KEY = re.compile(r"(^handle$|url|image|video|color|_id$|\.id$|icon|meta_title_tag)", re.I)  # not "link": link_list headings / contact_link labels are visible text
gaps = []
for rt in TYPES:
    after = None
    while True:
        d = gql('query($t:TranslatableResourceType!,$a:String){ translatableResources(first:25, resourceType:$t, after:$a){ pageInfo{hasNextPage endCursor} nodes{ resourceId translatableContent{ key value } de:translations(locale:"de"){key outdated} fr:translations(locale:"fr"){key outdated} it:translations(locale:"it"){key outdated} es:translations(locale:"es"){key outdated} } } }', {"t": rt, "a": after})
        tr = d['translatableResources']
        for n in tr['nodes']:
            if 'password' in n['resourceId']: continue
            for c in n['translatableContent']:
                v = (c['value'] or '').strip()
                if not v or SKIP_KEY.search(c['key']) or not re.search(r"[A-Za-z]{3}", re.sub(r"<[^>]+>|https?://\S+|\{\{.*?\}\}", "", v)): continue
                if v.startswith(("gid://", "shopify://", "/", "http", "#", "mailto:")) or v in KEEP or (rt == "METAOBJECT" and c['key'] == "name") or (rt == "MENU" and c['key'] == "title"): continue
                bad = [l for l in LANGS if not any(t['key'] == c['key'] and not t['outdated'] for t in n[l])]
                if bad: gaps.append((rt, n['resourceId'].split('/')[-1], c['key'], ",".join(bad), v[:70]))
        if not tr['pageInfo']['hasNextPage']: break
        after = tr['pageInfo']['endCursor']
for g in gaps: print(" | ".join(g))
print("all translated" if not gaps else f"{len(gaps)} gaps")
