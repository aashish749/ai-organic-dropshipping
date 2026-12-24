"""Push translations: every translatable field whose English text matches a key in T gets de/fr/it/es.
Usage: python3 -I register_translations.py translations_core [translations_policies ...]"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
T = {}
for mod in sys.argv[1:]:
    m = importlib.import_module(mod); T.update(m.T); LANGS = m.LANGS
TYPES = ['PRODUCT','PRODUCT_OPTION','PRODUCT_OPTION_VALUE','ONLINE_STORE_THEME_JSON_TEMPLATE','ONLINE_STORE_THEME_SECTION_GROUP','ONLINE_STORE_THEME_SETTINGS_CATEGORY',
         'MENU','LINK','COLLECTION','PAGE','DELIVERY_METHOD_DEFINITION','SHOP_POLICY','METAOBJECT']
done = 0; missing = set()
for rt in TYPES:
    after = None
    while True:
        d = gql('query($t:TranslatableResourceType!,$a:String){ translatableResources(first:50, resourceType:$t, after:$a){ pageInfo{hasNextPage endCursor} nodes{ resourceId translatableContent{ key value digest } } } }', {"t": rt, "a": after})
        tr = d['translatableResources']
        for node in tr['nodes']:
            if 'password' in node['resourceId']: continue
            items = []
            for c in node['translatableContent']:
                v = (c['value'] or '').strip()
                if v in T:
                    for i, l in enumerate(LANGS):
                        items.append({"locale": l, "key": c['key'], "value": T[v][i], "translatableContentDigest": c['digest']})
            for i in range(0, len(items), 100):
                r = gql('mutation($id:ID!,$t:[TranslationInput!]!){ translationsRegister(resourceId:$id, translations:$t){ translations{key} userErrors{field message} } }', {"id": node['resourceId'], "t": items[i:i+100]})
                errs = r['translationsRegister']['userErrors']
                if errs: print(rt, node['resourceId'], errs[:2])
                done += len(r['translationsRegister']['translations'] or [])
        if not tr['pageInfo']['hasNextPage']: break
        after = tr['pageInfo']['endCursor']
print('translations saved:', done)
