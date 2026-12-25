"""Set the v2 product descriptions (translations_descriptions.DESC) and register their de/fr/it/es translations on the PRODUCT body_html."""
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
from translations_descriptions import DESC, LANGS
def vis(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
for handle, (en, tr) in DESC.items():
    p = gql('query($h:String!){ productByHandle(handle:$h){ id descriptionHtml } }', {"h": handle})['productByHandle']
    print(handle, 'old visible length', len(vis(p['descriptionHtml'])), '-> new', len(vis(en)))
    r = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ id } userErrors{ field message } } }', {"p": {"id": p['id'], "descriptionHtml": en}})
    print(' update errors:', r['productUpdate']['userErrors'])
    c = gql('query($id:ID!){ translatableResource(resourceId:$id){ translatableContent{ key value digest } } }', {"id": p['id']})['translatableResource']['translatableContent']
    body = next(x for x in c if x['key'] == 'body_html')
    if body['value'].strip() != en: print(' WARNING stored html differs:', repr(body['value']))
    items = [{"locale": l, "key": "body_html", "value": tr[i], "translatableContentDigest": body['digest']} for i, l in enumerate(LANGS)]
    r = gql('mutation($id:ID!,$t:[TranslationInput!]!){ translationsRegister(resourceId:$id, translations:$t){ translations{ locale key } userErrors{ field message } } }', {"id": p['id'], "t": items})
    print(' translations:', [t['locale'] for t in r['translationsRegister']['translations'] or []], r['translationsRegister']['userErrors'])
