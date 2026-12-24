import json
from gql import gql
d=json.load(open('/tmp/pz-shop.json')); pol={p['type']:p['body'] for p in d['shop']['shopPolicies']}
pages={p['handle']:p for p in d['pages']['nodes']}
contact=pol['CONTACT_INFORMATION'].replace('<strong>Holy Glow</strong>','<strong>Puertazo</strong>')
refund=pol['REFUND_POLICY'].replace('<h3>30-night money-back guarantee</h3>','<h3>30-day money-back guarantee</h3>').replace(
 "We want your Holy Glow to make every night in the Word more peaceful. If it doesn't, you have","We want you to love your new door. If you don't, you have").replace(
 "If your light arrives damaged or stops working within 30 days","If your door cover arrives damaged or faulty within 30 days")
terms=pol['TERMS_OF_SERVICE'].replace('operated by Holy Glow,','operated by Puertazo,').replace('our 30-night money-back guarantee','our 30-day money-back guarantee').replace(
 "<p>Use the reading light as described in the instructions. Don't leave it charging unattended for long periods, keep it away from water, and don't open the device.</p>",
 "<p>Install the door cover as described in the instructions. Make sure it doesn't block the door from closing, and keep it away from open flames and heat sources.</p>")
for t,b in [('CONTACT_INFORMATION',contact),('REFUND_POLICY',refund),('TERMS_OF_SERVICE',terms)]:
    assert 'Holy Glow' not in b and 'light' not in b.lower().replace('highlight',''), t
    print(t, gql("""mutation($p:ShopPolicyInput!){shopPolicyUpdate(shopPolicy:$p){userErrors{message}}}""",{"p":{"type":t,"body":b}}))
about="""<p><strong>Puertazo started with a simple idea: your door can be part of the game.</strong></p><p>Kids and gamers spend hours building block worlds, and then they walk through a plain white door. We wanted to change that without paint, glue or a weekend of work.</p><p>Our door covers are stretchy printed fabric that slips over your door like a fitted sheet. Two minutes, one small cut for the handle, and your room has a pixel block door.</p><p>Every Puertazo door cover comes with our 30-day money-back guarantee. If you don't love it, we'll make it right.</p>"""
cont="<p>Questions about your order or your door cover? We're happy to help. Send us a message below and we'll get back to you within 2 business days.</p>"
for h,title,body in [('about','About Puertazo',about),('contact','Contact us',cont)]:
    print(h, gql("""mutation($id:ID!,$p:PageUpdateInput!){pageUpdate(id:$id,page:$p){userErrors{message}}}""",{"id":pages[h]['id'],"p":{"title":title,"body":body}}))
m=gql("""{menus(first:10){nodes{id title handle items{id title url type resourceId items{id}}}}}""")['menus']['nodes']
def fix(it):
    t=it['title']; u=it['url']
    if t=='Bible Reading Light': t='Door Cover'; return {"title":t,"type":"HTTP","url":"/products/pixel-block-door-cover"}
    if t=='About Holy Glow': t='About Puertazo'
    o={"id":it['id'],"title":t,"type":it['type']}
    if it.get('resourceId'): o["resourceId"]=it['resourceId']
    if it['type']=='HTTP' or not it.get('resourceId'): o["url"]=u
    return o
for mn in m:
    if mn['handle'] in('main-menu','footer'):
        items=[fix(i) for i in mn['items']]
        print(mn['title'], gql("""mutation($id:ID!,$t:String!,$h:String!,$i:[MenuItemUpdateInput!]!){menuUpdate(id:$id,title:$t,handle:$h,items:$i){userErrors{message}}}""",{"id":mn['id'],"t":mn['title'],"h":mn['handle'],"i":items}))
