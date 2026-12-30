"""Writes the page content of the master PDP theme (clingmates placeholders) into the theme JSON files:
templates/product.json, templates/index.json (home = product page), sections/cm-header-group.json, sections/cm-footer-group.json.
Edit content here, then push those files."""
import json, os
here = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(here, "../theme")
C = json.load(open(os.path.join(here, "../reference/clingmates/content.json")))
F = json.load(open(os.path.join(here, "test_files.json")))
img = lambda k: "shopify://shop_images/" + F[k]["filename"]
TEST = json.load(open(os.path.join(here, "test_ids.json")))
PINK, WHITE = "#f8c9cc", "#ffffff"
def strip(h): return h.replace('<div class="accordion__content__inner rte block-margins">', '').replace('</div>', '').strip()

blocks, order = {}, []
def b(key, type_, **settings): blocks[key] = {"type": type_, "settings": settings}; order.append(key)
b("rating", "rating", rating=5, text="4.8/5 | 2,527+ Happy Couples")
b("title", "title", title="Robe for Two")
b("lines", "lines", text="<p>💝 The Valentine's gift you both wear</p><p>🫂 One robe, zero personal space</p><p>🫶 Slip a hand into their pocket</p>")
b("offer_head", "offer_heading", text="NEW YEAR SALE")
b("tier_basic", "tier", title="<p>Cuddle Basic</p>", variant_position=1, quantity=1, gifts_unlocked=1, badge="", benefits="", selected=False)
b("tier_premium", "tier", title="<p>Cuddle Premium</p>", variant_position=2, quantity=1, gifts_unlocked=3, badge="BEST VALUE",
  benefits="Velvet-Soft Plush\nDouble-Layer Warmth for Two\n30 After-Dark Nights", selected=True)
for i, (k, t, f) in enumerate([("gift1", "Question & Dare Game", "clingmates-30-nights.jpg"), ("gift2", "Priority Shipping", "clingmates-priority-shipping.jpg"), ("gift3", "DIY Love Coupons", "clingmates-love-coupons.jpg")]):
    b(k, "gift", title=t, image=img(f), product=TEST[k]["handle"], value="", label="Free", locked_text="Locked")
b("atc", "buy_button", label="Add to cart")
b("pay", "payment", list="visa,master,paypal,apple_pay,klarna,google_pay")
b("urgency", "urgency", strong="Last units with gift:", rest="order before we sell out!")
avatars = ["28e11fb10c49a8adbd5616c9b31c0b15.jpg", "b8c0491e287d0207f73bedcc3e0ced96.webp", "4ef9a0deb481549eadb9bad80e8828b1.jpg"]
for i, q in enumerate(C["revAv"]):
    b(f"quote{i+1}", "quote", image=img(avatars[i]), text=q["txt"], author=q["author"], rating=5)
for i, a in enumerate(C["acc"][:3]):
    html = a["html"].split('margin-bottom: 1.5rem; ">', 1)[-1].replace("</div>", "").strip()
    b(f"acc{i+1}", "accordion", icon=a["icon"], title=a["title"], content=html)
b("vs_head", "heading", text="+2,000 Happy Couples")
for i in range(4):
    b(f"video{i+1}", "video", video_url=F[f"ugc-video-{i+1}.mp4"]["url"])
main = {"type": "cm-product", "blocks": blocks, "block_order": order, "settings": {"sticky": True, "sticky_label": "Add to cart"}}

S, O = {}, []
def s(key, type_, blocks=None, **settings):
    S[key] = {"type": type_, "settings": settings}
    if blocks: S[key]["blocks"] = {k: {"type": "text" if type_ == "cm-ticker" else "question", "settings": v} for k, v in blocks}; S[key]["block_order"] = [k for k, _ in blocks]
    O.append(key)
S["main"] = main; O.append("main")
ticker = [("t1", {"text": "🎁 30% OFF 🎁"}), ("t2", {"text": "⚡ Priority Shipping ⚡"})]
s("div_a", "cm-divider", top_color=WHITE, wave_color=PINK, flip=False)
s("ticker_1", "cm-ticker", blocks=ticker, speed=40, repeat=6)
s("div_b", "cm-divider", top_color=WHITE, wave_color=PINK, flip=True)
for i, p in enumerate(C["pas"][:1]):
    s("story_1", "cm-story", image=img(p["img"].split("?")[0].split("/")[-1]), heading=p["h"], text=p["p"], media_left=False)
s("div_c", "cm-divider", top_color=WHITE, wave_color=PINK, flip=False)
s("faq", "cm-faq", blocks=[(f"q{i+1}", {"icon": "help", "question": q["q"], "answer": strip(q["a"])}) for i, q in enumerate(C["faq"])], heading="FAQs")
s("div_d", "cm-divider", top_color=WHITE, wave_color=PINK, flip=True)
p = C["pas"][1]; s("story_2", "cm-story", image=img(p["img"].split("?")[0].split("/")[-1]), heading=p["h"], text=p["p"], media_left=False)
s("div_e", "cm-divider", top_color=WHITE, wave_color=PINK, flip=False)
s("trust", "cm-trust", image=img("clingmates-robe-trust-30day.jpg"), heading=C["trust"]["h"], text=C["trust"]["p"])
s("div_f", "cm-divider", top_color=WHITE, wave_color=PINK, flip=True)
p = C["pas"][2]; s("story_3", "cm-story", image=img(p["img"].split("?")[0].split("/")[-1]), heading=p["h"], text=p["p"], media_left=False)
s("div_g", "cm-divider", top_color=WHITE, wave_color=PINK, flip=False)
s("ticker_2", "cm-ticker", blocks=ticker, speed=40, repeat=6)
s("div_h", "cm-divider", top_color=WHITE, wave_color=PINK, flip=True)
s("reviews", "cm-reviews", metaobject_type="cm_review", per_page=20, more_step=10, count_label="Reviews", verified_label="Verified",
  date_format="%d/%m/%Y", filter_label="Only reviews with photos", more_label="Show more reviews")
json.dump({"sections": S, "order": O}, open(os.path.join(T, "templates/product.json"), "w"), indent=1, ensure_ascii=False)
home = json.loads(json.dumps({"sections": S, "order": O}))
home["sections"]["main"]["settings"]["product"] = TEST["robe"]["handle"]
json.dump(home, open(os.path.join(T, "templates/index.json"), "w"), indent=1, ensure_ascii=False)

hg = {"type": "header", "name": "CM header group", "sections": {
  "countdown": {"type": "cm-countdown", "settings": {"title": "NEW YEAR SALE", "end_date": "2027-01-04T23:59", "hide_when_over": True}},
  "announcement": {"type": "cm-announcement", "blocks": {"a1": {"type": "text", "settings": {"text": "🏷️ LAST 20 UNITS – 30% OFF 🏷️"}}}, "block_order": ["a1"], "settings": {"speed": 5}},
  "header": {"type": "cm-header", "settings": {"logo": "shopify://shop_images/doorcoverusa-logo.png", "logo_width_mobile": 150, "logo_width_desktop": 200, "menu": "main-menu"}}},
  "order": ["countdown", "announcement", "header"]}
json.dump(hg, open(os.path.join(T, "sections/cm-header-group.json"), "w"), indent=1, ensure_ascii=False)
fg = {"type": "footer", "name": "CM footer group", "sections": {
  "footer_divider": {"type": "cm-divider", "settings": {"top_color": WHITE, "wave_color": PINK, "flip": False}},
  "footer": {"type": "cm-footer", "settings": {"show_payment": True, "payment_list": "", "show_policies": True}}},
  "order": ["footer_divider", "footer"]}
json.dump(fg, open(os.path.join(T, "sections/cm-footer-group.json"), "w"), indent=1, ensure_ascii=False)
print("ok", len(order), "blocks,", len(O), "sections")
