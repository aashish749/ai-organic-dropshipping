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
    prod = {"gift_1_image": img("free-gift-adjustable-brightness.jpg"), "gift_2_image": img("free-gift-crystal-eyeshield.jpg"), "offer_2_desc": "3 light tones, dimmer + timer", "trust_2": "Free shipping on 2+ items", "gifts_title": "Included with GlowMax+", "default_version": "GlowMax+", "gifts_version": "GlowMax+", "gift_1_name": "Adjustable brightness", "gift_2_name": "Crystal EyeShield"}
    if product_setting: prod["product"] = product_setting
    sec(order, S, "main", "hg-product", prod, [
        {"type": "tab", "settings": {"title": "Shipping", "icon": "truck", "body": "<p><strong>Buy 2 to get free shipping.</strong> Orders with 2 or more items ship free. A single item ships for $5.</p><p>Every order ships with tracking, sent to you by email.</p>"}},
        {"type": "tab", "settings": {"title": "30-day guarantee", "icon": "shield", "body": "<p>Try it for 30 nights. Don't love it, or it arrives damaged? We refund or replace it.</p>"}},
        
    ])
    sec(order, S, "ticker", "hg-ticker", {})
    sec(order, S, "family", "hg-video-grid", {"heading": "Join the Holy Glow family", "eyebrow": "See it glow", "sub": "One soft light on your page. The rest of the room stays dark.", "bg": "hg-alt"}, [
        {"type": "clip", "settings": {"video": vid("reading-light-every-book-lover-needs-this.mp4"), "caption": "Lights the whole page"}},
        {"type": "clip", "settings": {"video": vid("reading-light-timer-display-close-up.mp4"), "caption": "Brightness you control"}},
        {"type": "clip", "settings": {"video": vid("reading-light-pink-on-blanket.mp4"), "caption": "Cozy reading in bed"}},
        {"type": "clip", "settings": {"video": vid("reading-light-black-standing-on-desk.mp4"), "caption": "Slim, light, rechargeable"}},
    ])
    sec(order, S, "story1", "hg-story", {"dark": True, "eyebrow": "For your quiet time", "heading": "Read His Word without waking anyone",
        "text": "<p>The lamp wakes your husband. The phone light glares.</p><p>Holy Glow lights only your page, softly, so you can stay in the Word as long as you like.</p>",
        "button": "Shop now", "video": vid("reading-light-page-glow-close-up.mp4")})
    sec(order, S, "verse", "hg-verse-banner", {"image": img("holy-glow-light-on-psalm-23-bible.png"), "text": ""})
    sec(order, S, "compare", "hg-compare", {}, [
        {"type": "row", "settings": {"label": "Lights only your page", "them": False}},
        {"type": "row", "settings": {"label": "Won't wake your spouse", "them": False}},
        {"type": "row", "settings": {"label": "Even glow, no glare", "them": False}},
        {"type": "row", "settings": {"label": "Gentle on tired eyes", "them": False}},
        {"type": "row", "settings": {"label": "Hands free while you read", "them": True}},
    ])
    sec(order, S, "story2", "hg-story", {"dark": False, "flip": True, "eyebrow": "Peaceful nights", "heading": "Your quiet time with God, every night",
        "text": "<p>Soft light only on your page.</p><p>No harsh room lights.</p><p>Less eye strain, more time in the Word.</p><p>Just you, your Bible and a peaceful night.</p>",
        "button": "", "video": vid("reading-light-on-open-book-in-bed.mp4")})
    sec(order, S, "faq", "hg-faq", {"heading": "Frequently asked questions"}, [
        {"type": "qa", "settings": {"q": "Will the light wake my husband?", "a": "<p>No. Holy Glow puts the glow only on your page and keeps the rest of the room dark, so the person next to you keeps sleeping.</p>"}},
        {"type": "qa", "settings": {"q": "Will it fit my Bible?", "a": "<p>Yes. It works with study Bibles, journaling Bibles, large-print Bibles, devotionals, hardcovers and paperbacks. Just lay it on the page.</p>"}},
        {"type": "qa", "settings": {"q": "Is it easy on older eyes?", "a": "<p>The light is spread evenly over the whole page with no hot spots or glare, so small print is easier to read. The GlowMax+ Version lets you pick warm, neutral or cool light and set the brightness.</p>"}},
        {"type": "qa", "settings": {"q": "Is it heavy?", "a": "<p>No. It's an ultra-thin, lightweight panel that's comfortable for long reading sessions.</p>"}},
        {"type": "qa", "settings": {"q": "How long does the battery last?", "a": "<p>Depending on the brightness, several nights of reading on one charge. It recharges with the included USB-C cable.</p>"}},
        {"type": "qa", "settings": {"q": "What if I don't like it?", "a": "<p>You're covered by our 30-day money-back guarantee. Just contact us and we'll make it right.</p>"}},
    ])
    sec(order, S, "guarantee", "hg-guarantee", {"image": img("grandma-reading-bible-in-bed-holy-glow-light.png"), "heading": "30 nights to fall in love with it", "text": "Read with Holy Glow for 30 nights. If it isn't for you, you get a full refund. Arrived damaged? We replace it."})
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
common(o, S, product_setting="bible-reading-light"); write("index.json", S, o)
print("ok")
