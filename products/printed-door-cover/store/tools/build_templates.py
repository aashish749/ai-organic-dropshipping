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
    prod = {"rating_value": "", "benefits": "Turns any plain door into a pixel block door\nSlips on in 2 minutes, no tools, no glue\nStretchy fabric with elastic edges, fits most doors\nWashable, removable, leaves no marks",
            "default_version": "Birch Door", "offer_1_desc": "Full-door print, fits most interior doors", "offer_1_flag": "Bestseller", "offer_2_desc": "", "offer_2_flag": "",
            "gifts_version": "none", "gifts_title": "", "gift_1_name": "", "gift_2_name": "", "gift_1_value": "", "gift_2_value": "",
            "trust_1": "30-day guarantee", "trust_2": "Tracked shipping", "trust_3": "Secure checkout"}
    if product_setting: prod["product"] = product_setting
    sec(order, S, "main", "hg-product", prod, [
        {"type": "tab", "settings": {"title": "How to install", "icon": "book", "body": "<p>1. Pull the cover over the top of the door like a fitted sheet.</p><p>2. Stretch it down the sides and tuck the bottom edge.</p><p>3. Make one small cut at the handle and push the handle through. Done.</p>"}},
        {"type": "tab", "settings": {"title": "Shipping", "icon": "truck", "body": "<p><strong>Buy 2 to get free shipping.</strong> Orders with 2 or more items ship free. A single item ships for $5.</p><p>Every order ships with tracking, sent to you by email.</p>"}},
        {"type": "tab", "settings": {"title": "30-day guarantee", "icon": "shield", "body": "<p>Don't love it, or it arrives damaged? Tell us within 30 days and we refund or replace it.</p>"}},
    ])
    sec(order, S, "ticker", "hg-ticker", {"items": "Pixel block door in 2 minutes|No tools, no glue|Fits most doors|Buy 2, free shipping"})
    sec(order, S, "story1", "hg-story", {"dark": True, "eyebrow": "2-minute makeover", "heading": "Pull it over. That's it.",
        "text": "<p>The stretch fabric slips over your door like a fitted sheet.</p><p>Elastic edges grip all four sides, so it sits tight and flat.</p>",
        "button": "Shop now", "video": vid("door-cover-install-pull-over-door.mp4")})
    sec(order, S, "compare", "hg-compare", {"eyebrow": "Why Door Cover USA", "heading": "The easiest room upgrade", "us": "Door Cover USA", "them": "Paint & stickers"}, [
        {"type": "row", "settings": {"label": "Done in 2 minutes", "them": False}},
        {"type": "row", "settings": {"label": "No tools, no mess", "them": False}},
        {"type": "row", "settings": {"label": "Comes off without a mark", "them": False}},
        {"type": "row", "settings": {"label": "Machine washable", "them": False}},
        {"type": "row", "settings": {"label": "Makes the room look cooler", "them": True}},
    ])
    sec(order, S, "story2", "hg-story", {"dark": False, "flip": True, "eyebrow": "Fits your handle", "heading": "One small cut and the handle pops through",
        "text": "<p>Cut a small slit where your handle is.</p><p>Push the handle through.</p><p>The door opens and closes like before, now as a pixel block door.</p>",
        "button": "", "video": vid("door-cover-handle-cut-and-reveal.mp4")})
    sec(order, S, "faq", "hg-faq", {"heading": "Frequently asked questions", "contact": "Still wondering about something?", "contact_link": "Write to us"}, [
        {"type": "qa", "settings": {"q": "Will it fit my door?", "a": "<p>It fits most standard interior doors. The stretchy fabric and elastic edges adjust to small differences in size and thickness.</p>"}},
        {"type": "qa", "settings": {"q": "How do I install it?", "a": "<p>Pull it over the top of the door, stretch it down the sides, tuck the bottom and cut a small slit for the handle. No tools, no glue.</p>"}},
        {"type": "qa", "settings": {"q": "Will it damage my door?", "a": "<p>No. Nothing sticks to the door, so it comes off without leaving a mark.</p>"}},
        {"type": "qa", "settings": {"q": "Does the door still close?", "a": "<p>Yes. The fabric is thin, so the door opens and closes as usual.</p>"}},
        {"type": "qa", "settings": {"q": "Can I wash it?", "a": "<p>Yes, machine wash cold on a gentle cycle and hang to dry.</p>"}},
        {"type": "qa", "settings": {"q": "What if I don't like it?", "a": "<p>You're covered by our 30-day guarantee. Just contact us and we'll make it right.</p>"}},
    ])
    sec(order, S, "guarantee", "hg-guarantee", {"image": img("door-cover-kid-opening-door.png"), "heading": "30 days to love your new door", "text": "Try it for 30 days. If it isn't for you, you get a full refund. Arrived damaged? We replace it.",
        "days": "30", "eyebrow": "Our promise", "p1_t": "Full refund. ", "p1": "Not for you? Tell us within 30 days.", "p2_t": "Damaged? Replaced. ", "p2": "We send a new one, no hassle.", "p3_t": "Real people. ", "p3": "Email us and we answer within 2 business days."})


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
common(o, S, product_setting="pixel-block-door-cover"); write("index.json", S, o)
print("ok")
