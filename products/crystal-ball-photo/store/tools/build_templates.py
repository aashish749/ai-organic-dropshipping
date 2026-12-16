import json, os
T = "../theme/templates"
img = lambda f: f"shopify://shop_images/{f}"
vid = lambda f: f"shopify://files/videos/{f}"

def sec(order, sections, key, type_, settings, blocks=None):
    s = {"type": type_, "settings": settings}
    if blocks:
        s["blocks"] = {f"{key}_{i}": b for i, b in enumerate(blocks)}
        s["block_order"] = list(s["blocks"].keys())
    sections[key] = s; order.append(key)

def common(order, S, product_setting=None):
    prod = {"offer_1_desc": "Classic size, fits any shelf", "offer_2_desc": "Bigger photo, more detail", "offer_2_flag": "Most popular",
            "default_version": "8 cm", "benefits": "Your photo laser-engraved inside clear crystal\nGlows warm on a wooden LED base\nAdd a name or date on the base",
            "trust_1": "Free remake guarantee", "trust_2": "Free tracked shipping", "trust_3": "Secure checkout", "rating_value": "5"}
    if product_setting: prod["product"] = product_setting
    sec(order, S, "main", "hg-product", prod, [
        {"type": "tab", "settings": {"title": "Shipping", "icon": "truck", "body": "<p><strong>Free shipping on every order.</strong> Each crystal ball is made just for you: we engrave it within 2–4 business days, then it ships with tracking.</p><p>Delivery takes 5–9 business days after dispatch.</p>"}},
        {"type": "tab", "settings": {"title": "Our guarantee", "icon": "shield", "body": "<p>If your crystal ball arrives damaged or the engraving isn't right, we remake it for free or refund you. Just email us a photo within 30 days.</p>"}},
        {"type": "tab", "settings": {"title": "Photo tips", "icon": "gift", "body": "<p>Pick a sharp photo with good light where faces are clearly visible. Close-ups of 1–3 people or a pet look best.</p>"}},
    ])
    sec(order, S, "ticker", "hg-ticker", {"items": "Your photo, glowing in crystal|Name or date on the base|Free tracked shipping|Made to order"})
    sec(order, S, "family", "hg-video-grid", {"heading": "Join the Auralume family", "eyebrow": "See it glow", "sub": "Any photo you love, engraved in crystal and lit from below.", "bg": "hg-alt"}, [
        {"type": "clip", "settings": {"video": vid("customer-video-couple-ball-set-on-base-lights-up.mp4"), "caption": "Lights up in seconds"}},
        {"type": "clip", "settings": {"video": vid("crystal-ball-set-on-base-lights-up.mp4"), "caption": "Lights up on its base"}},
        {"type": "clip", "settings": {"video": vid("customer-video-crystal-ball-in-palm-by-window.mp4"), "caption": "Crystal-clear by day"}},
        {"type": "clip", "settings": {"video": vid("unboxing-luxury-black-box-ultrasound-crystal-ball.mp4"), "caption": "A gift they keep forever"}},
    ])
    sec(order, S, "steps", "hg-steps", {"eyebrow": "How it works", "heading": "How we make your keepsake", "bg": ""}, [
        {"type": "step", "settings": {"image": img("step-1-en-upload-dog-photo-base-text-best-friend-four-paws.png"), "image_de": img("step-1-de-upload-dog-photo-base-text-bester-freund-vier-pfoten.png"), "image_fr": img("step-1-fr-upload-dog-photo-base-text-meilleur-ami-quatre-pattes.png"), "image_es": img("step-1-es-upload-dog-photo-base-text-mejor-amigo-cuatro-patas.png"), "image_it": img("step-1-it-upload-dog-photo-base-text-migliore-amico-quattro-zampe.png"), "title": "Upload your photo", "text": "Pick any photo and add a name or date for the base."}},
        {"type": "step", "settings": {"image": img("step-2-we-retouch-photo-remove-background.jpg"), "title": "We retouch it for you", "text": "We remove the background and sharpen every detail."}},
        {"type": "step", "settings": {"image": img("step-3-en-dog-ball-on-nightstand-base-text-best-friend-four-paws.png"), "image_de": img("step-3-de-dog-ball-on-nightstand-base-text-bester-freund-vier-pfoten.png"), "image_fr": img("step-3-fr-dog-ball-on-nightstand-base-text-meilleur-ami-quatre-pattes.png"), "image_es": img("step-3-es-dog-ball-on-nightstand-base-text-mejor-amigo-cuatro-patas.png"), "image_it": img("step-3-it-dog-ball-on-nightstand-base-text-migliore-amico-quattro-zampe.png"), "title": "Laser-engraved in crystal", "text": "Your photo is engraved in 3D inside the ball, ready to glow."}},
    ])
    sec(order, S, "story1", "hg-story", {"dark": True, "eyebrow": "Keep it close", "heading": "Your favourite photo deserves more than a phone",
        "text": "<p>The best photos get lost in camera rolls and drawers.</p><p>Auralume engraves yours deep inside clear crystal, so it glows softly on your nightstand every night.</p>",
        "button": "Shop now", "video": vid("crystal-ball-glows-on-nightstand.mp4")})
    sec(order, S, "before_after", "hg-before-after", {"eyebrow": "Photo vs. crystal", "heading": "From your photo to a glowing keepsake",
        "text": "Drag the slider: the photo you send us on the left, the finished crystal ball on the right.",
        "before": img("before-after-white-dog-original-photo-portrait.jpg"), "after": img("before-after-white-dog-engraved-crystal-ball-portrait.jpg"),
        "before_label": "Your photo", "after_label": "Crystal ball", "bg": "hg-alt"})
    sec(order, S, "verse", "hg-verse-banner", {"image": img("crystal-ball-glowing-on-nightstand-banner.png"), "verse": "Some memories deserve to glow forever.", "ref": "Auralume", "text": ""})
    sec(order, S, "compare", "hg-compare", {"eyebrow": "Why Auralume", "heading": "More than a printed photo", "us": "Auralume", "them": "Printed photo"}, [
        {"type": "row", "settings": {"label": "Shows the photo you love", "them": True}},
        {"type": "row", "settings": {"label": "Engraved in 3D inside crystal", "them": False}},
        {"type": "row", "settings": {"label": "Glows warm at night", "them": False}},
        {"type": "row", "settings": {"label": "Name or date on the base", "them": False}},
        {"type": "row", "settings": {"label": "Never fades or tears", "them": False}},
    ])
    sec(order, S, "story2", "hg-story", {"dark": False, "flip": True, "eyebrow": "For the ones you miss", "heading": "Keep them close, every night",
        "text": "<p>A pet who left too soon.</p><p>A baby on the way.</p><p>A love you never want to forget.</p><p>One soft light, and they're right there with you.</p>",
        "button": "", "image": img("store-4-use-case-pet-memorial-golden-retriever-engraved-v1.png")})
    sec(order, S, "faq", "hg-faq", {"heading": "Questions, answered", "contact": "Still wondering about something?", "contact_link": "Write to us"}, [
        {"type": "qa", "settings": {"q": "Which photos work best?", "a": "<p>A sharp photo with good light where faces are clearly visible. Close-ups of 1–3 people or a pet look best.</p>"}},
        {"type": "qa", "settings": {"q": "Can I add text?", "a": "<p>Yes. Write a name, date or short message (up to 30 characters) in the text field and we engrave it on the front of the wooden base.</p>"}},
        {"type": "qa", "settings": {"q": "How is it powered?", "a": "<p>The base has a warm LED and runs on the included USB cable. Plug it into any USB charger or laptop.</p>"}},
        {"type": "qa", "settings": {"q": "When will it arrive?", "a": "<p>We engrave your crystal ball within 2–4 business days. Delivery then takes 5–9 business days, with tracking sent by email.</p>"}},
        {"type": "qa", "settings": {"q": "Which size should I pick?", "a": "<p>The 6 cm ball is a lovely small keepsake. The 8 cm ball shows your photo bigger with more detail, and makes an even bigger impression as a gift.</p>"}},
        {"type": "qa", "settings": {"q": "What if something is wrong?", "a": "<p>If it arrives damaged or the engraving isn't right, email us a photo within 30 days and we remake it for free or refund you.</p>"}},
    ])
    sec(order, S, "guarantee", "hg-guarantee", {"image": img("crystal-ball-glowing-cat-photo-guarantee.png"), "days": "30", "eyebrow": "Our promise",
        "heading": "Made right, or made again",
        "text": "Every crystal ball is made just for you. If it arrives damaged or the engraving isn't right, we remake it for free or refund you.",
        "p1_t": "Free remake. ", "p1": "Engraving not right? We make it again.", "p2_t": "Damaged? Replaced. ", "p2": "Send us a photo, we send a new one.",
        "p3_t": "Real people. ", "p3": "Email us and we answer within 2 business days."})
    sec(order, S, "reviews", "hg-reviews", {})


import re as _re
def _schema(t):
    src=open(os.path.join("../theme/sections", t + ".liquid")).read()
    return json.loads(src.split("{% schema %}")[1].split("{% endschema %}")[0])
def fill_defaults(sections):
    """Write schema text defaults into the template so Shopify can translate them."""
    for sec_ in sections.values():
        sch=_schema(sec_["type"])
        for st in sch.get("settings", []):
            if st.get("type") in ("text","textarea","richtext","inline_richtext") and "default" in st and st["id"] not in sec_["settings"]:
                sec_["settings"][st["id"]] = st["default"]
        bdefs={b["type"]: b for b in sch.get("blocks", [])}
        for b in sec_.get("blocks", {}).values():
            for st in bdefs.get(b["type"], {}).get("settings", []):
                if st.get("type") in ("text","textarea","richtext","inline_richtext") and "default" in st and st["id"] not in b["settings"]:
                    b["settings"][st["id"]] = st["default"]

def write(name, sections, order):
    fill_defaults(sections)
    open(os.path.join(T, name), "w").write(json.dumps({"sections": sections, "order": order}, indent=2, ensure_ascii=False))

o, S = [], {}; common(o, S); write("product.json", S, o)
o, S = [], {}
common(o, S, product_setting="photo-crystal-ball"); write("index.json", S, o)
print("ok")
