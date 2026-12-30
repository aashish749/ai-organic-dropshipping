"""Door Cover USA content for the master PDP theme (clingmates look, theme 192396001429, UNPUBLISHED).
ONE layout for every door cover: product.json + product.football.json + product.red-devil-legend.json are the same file
(so every live templateSuffix lands on it). Only the gallery changes per product (each product's own photos); every section
below uses the same shared images. index.json = "Pick your door" card grid (several products -> home = grid only).
Writes into products/custom-hoodie/store/theme/ (the master theme folder). Then push with custom-hoodie/store/tools/push_theme.py."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
T = os.path.abspath(os.path.join(here, "../../../custom-hoodie/store/theme"))
F = json.load(open(os.path.abspath(os.path.join(here, "../../../custom-hoodie/store/tools/door_files.json"))))
img = lambda k: "shopify://shop_images/" + F[k]["filename"]
COLL = "all-products"

blocks, order = {}, []
def b(key, type_, **st): blocks[key] = {"type": type_, "settings": st}; order.append(key)
b("rating", "rating", rating=5, text="[avg]/5 | [count] reviews", from_reviews=True, metaobject_type="door_review")
b("title", "title", title="")
b("lines", "lines", text="<p>🚪 Turns a plain door into your dream door</p><p>⚡ Slips on in 60 seconds, no tools</p><p>🧺 Stretch fabric, machine washable</p>")
b("offer_head", "offer_heading", text="NEW YEAR SALE")
b("tier_1", "tier", title="<p>Buy 1</p>", subtitle="+ shipping", variant_position=1, quantity=1, gifts_unlocked=1, badge="",
  benefits="Shipping Protection", locked="Free shipping\nLifetime Fit Guarantee\nPriority Production", bundle_percent=0, show_picker=False, selected=False)
b("tier_2", "tier", title="<p>Buy 2 – mix any designs</p>", subtitle="", variant_position=1, quantity=2, gifts_unlocked=3, badge="BEST VALUE",
  benefits="FREE shipping\nPick any 2 designs\nAll 3 free gifts", locked="", bundle_percent=9.64, show_picker=True, selected=True)
b("gift1", "gift", title="Shipping Protection", image=img("dc-gift-shipping-protection.jpg"), value="", value_cents=495,
  order_text="Shipping Protection (free reship if lost or damaged in transit)", label="Free", locked_text="Locked")
b("gift2", "gift", title="Lifetime Fit Guarantee", image=img("dc-gift-lifetime-fit-guarantee.jpg"), value="", value_cents=995,
  order_text="Lifetime Fit Guarantee (free replacement if it doesn't fit)", label="Free", locked_text="Locked")
b("gift3", "gift", title="Priority Production", image=img("dc-gift-skip-the-line.jpg"), value="", value_cents=500,
  order_text="Priority Production (printed first)", label="Free", locked_text="Locked")
b("picker", "design_picker", heading="Tap a design for your 2nd door", same_label="Same design", choose_label="Choose this design", chosen_label="✓ Chosen – done", chosen_prefix="2nd door", change_label="Change", collection=COLL, limit=24)
b("atc", "buy_button", label="Add to cart")
b("pay", "payment", list="visa,master,paypal,apple_pay,klarna,google_pay")
b("urgency", "urgency", strong="Sale ends in [timer]", rest="then back to full price")
# real review texts (DoorFoto), names exactly as on the source, only shortened by cutting words.
# Avatars = Hub 3547 / 3542 / 3549 (Codex faces, illustrative) - operator decision 2026-12-30, signed off by the coordinator.
b("quote1", "quote", image=img("dc-avatar-1.jpg"), text="I have bought 3 and will continue to buy more when they have more design's for my Team. They work great for my Football Room.", author="Terry W.", rating=5)
b("quote2", "quote", image=img("dc-avatar-2.jpg"), text="Looks fantastic. Was more than easy to install and we have received nothing but complements on its appearance.", author="Dennis R.", rating=5)
b("quote3", "quote", image=img("dc-avatar-3.jpg"), text="It's not often that an online product looks just like it's picture and is as easy to install as claimed. But this one achieves both.", author="Steven C.", rating=5)
b("acc1", "accordion", icon="local_shipping", title="Shipping & Delivery",
  content="<p>Buy 2 or more and shipping is free. A single door cover ships for $5 (€5 in Europe).</p><p>Your order is made and dispatched in 1–3 business days, then delivered in about 5–9 business days. The tracking link comes by email.</p>")
b("acc2", "accordion", icon="verified_user", title="30-Day Returns",
  content="<p>Not happy? Tell us within 30 days of delivery and we refund or replace it. Arrived damaged? We send a new one.</p>")
b("acc3", "accordion", icon="straighten", title="Size & Fit",
  content="<p>One size: about 81 × 200 cm (32 × 79 in) of stretch fabric with elastic edges.</p><p>It fits most standard interior doors, usually 76–86 cm (30–34 in) wide and 198–203 cm (78–80 in) tall. You cut one small slit for the handle.</p>")
b("row_head", "heading", text="Made for fan rooms")
rooms = ["dc-room-red-devil-teen-bedroom.jpg", "dc-room-barcelona-kid-arms-up.jpg",
         "dc-room-liverpool-gaming-room-evening.jpg", "dc-room-chelsea-hallway-dog.jpg",
         "dc-room-psg-apartment-low-angle.jpg", "dc-room-arsenal-handle-closeup-flash.jpg", "dc-room-mbappe-door-ajar-lamp.jpg",
         "dc-room-real-madrid-squad-mirror-selfie.jpg"]
for i, r in enumerate(rooms):
    b(f"room{i+1}", "video", image=img(r))
main = {"type": "cm-product", "blocks": blocks, "block_order": order, "settings": {"media_ratio": "3 / 4", "sticky": True, "sticky_label": "Add to cart"}}

S, O = {"main": main}, ["main"]
def s(key, type_, blocks=None, btype="text", **st):
    S[key] = {"type": type_, "settings": st}
    if blocks: S[key]["blocks"] = {k: {"type": btype, "settings": v} for k, v in blocks}; S[key]["block_order"] = [k for k, _ in blocks]
    O.append(key)
ticker = [("t1", {"text": "🚚 Free Shipping on 2"}), ("t2", {"text": "⚡ 60-Second Install"}), ("t3", {"text": "🎁 Free Gifts"})]
dv = lambda flip: {"top_role": "bg", "wave_role": "bg2", "top_color": "#ffffff", "wave_color": "#f8c9cc", "flip": flip}
band = lambda top, wave, flip: {"top_role": top, "wave_role": wave, "top_color": "#ffffff", "wave_color": "#f8c9cc", "flip": flip}
s("div_a", "cm-divider", **dv(False))
s("ticker_1", "cm-ticker", blocks=ticker, speed=40, repeat=6)
s("div_b", "cm-divider", **band("band", "bg2", True))
# description band = the live theme's hg-story section on the Red Devil page (same copy + same image), restyled
s("desc", "cm-band", eyebrow="2-minute makeover", heading="Pull it over. That's it.",
  text="<p>The stretch fabric slips over your door like a fitted sheet.</p><p>Elastic edges grip all four sides, so it sits tight and flat.</p>",
  button="Shop now", link="", flip=False,
  image="shopify://shop_images/red-devil-legend-door-cover-hq-pulling-on_7fac9333-eb2c-40c3-8de2-3e9dc51ade96.png")
s("div_c", "cm-divider", **band("band", "bg", False))
s("more", "cm-more", heading="More designs", collection=COLL, limit=16)
s("div_more", "cm-divider", **dv(False))
faq = [("help", "Will it fit my door?", "<p>It fits most standard interior doors (about 76–86 cm / 30–34 in wide and 198–203 cm / 78–80 in tall). The stretch fabric and elastic edges adjust to small differences in size and thickness.</p>"),
       ("help", "Will it damage my door?", "<p>No. Nothing sticks to the door: no glue, no tape, no nails. It comes off without leaving a mark.</p>"),
       ("help", "Can I wash it?", "<p>Yes. Machine wash cold on a gentle cycle and hang it to dry.</p>"),
       ("help", "What about the door handle?", "<p>Pull the cover on, find the handle with your hand and cut one small slit. Push the handle through and the door opens and closes as usual.</p>"),
       ("help", "How long does shipping take?", "<p>Orders are made and dispatched in 1–3 business days, then delivered in about 5–9 business days with tracking. Shipping is free when you buy 2 or more.</p>"),
       ("help", "Can I return it?", "<p>Yes. You have 30 days from delivery. Tell us and we refund or replace it.</p>")]
s("faq", "cm-faq", blocks=[(f"q{i+1}", {"icon": ic, "question": q, "answer": a}) for i, (ic, q, a) in enumerate(faq)], btype="question", heading="FAQs")
s("div_h", "cm-divider", **dv(True))
rooms_files = sorted(k for k in F if k.startswith("dc-real-room-") and "room-08-gunners" not in k)  # Hub 3569 removed (operator)
if rooms_files:
    s("rooms", "cm-rooms", blocks=[(f"r{i+1}", {"image": img(k), "alt": "Door cover in a room"}) for i, k in enumerate(rooms_files)], btype="image", heading="See it in real rooms")
s("reviews", "cm-reviews", metaobject_type="door_review", per_page=20, more_step=10, default_sort="photos", count_label="Reviews",
  all_label="Show all reviews", sort_title="Sort by", sort_recent="Most recent", sort_high="Highest rating", sort_low="Lowest rating",
  sort_photos="Photos first", filter_label="Only reviews with photos", showing_label="Showing [n] reviews", clear_label="Clear", more_label="Show more reviews",
  verified_label="Verified", date_format="%d/%m/%Y")
tpl = {"sections": S, "order": O}
for name in ("product.json", "product.football.json", "product.red-devil-legend.json"):
    json.dump(tpl, open(os.path.join(T, "templates", name), "w"), indent=1, ensure_ascii=False)

home = {"sections": {"catalog": {"type": "cm-catalog", "settings": {"heading": "Pick your door", "collection": COLL, "limit": 24}}}, "order": ["catalog"]}
json.dump(home, open(os.path.join(T, "templates/index.json"), "w"), indent=1, ensure_ascii=False)

hg = {"type": "header", "name": "CM header group", "sections": {
  "countdown": {"type": "cm-countdown", "settings": {"title": "NEW YEAR SALE", "end_date": "2027-01-04T23:59", "hide_when_over": True}},
  "announcement": {"type": "cm-announcement", "blocks": {"a1": {"type": "text", "settings": {"text": "BUY 2 TO GET FREE SHIPPING"}}}, "block_order": ["a1"], "settings": {"speed": 5}},
  "header": {"type": "cm-header", "settings": {"logo": "shopify://shop_images/doorcoverusa-logo.png", "logo_width_mobile": 150, "logo_width_desktop": 200, "menu": "main-menu"}}},
  "order": ["countdown", "announcement", "header"]}
json.dump(hg, open(os.path.join(T, "sections/cm-header-group.json"), "w"), indent=1, ensure_ascii=False)
fg = {"type": "footer", "name": "CM footer group", "sections": {
  "footer_divider": {"type": "cm-divider", "settings": dv(False)},
  "footer": {"type": "cm-footer", "settings": {"show_payment": True, "payment_list": "", "show_policies": True, "language_label": "Language"}},
  "cart_drawer": {"type": "cm-cart-drawer", "settings": {"title": "Your Cart", "save_text": "(You save [amount])", "gifts_title": "Your free gifts ([count])",
    "free_text": "FREE", "savings_label": "Savings", "subtotal_label": "Subtotal", "checkout_label": "Check out", "empty_text": "Your cart is empty",
    "continue_text": "Continue shopping", "payment_list": "visa,master,paypal,apple_pay,klarna,google_pay"}}},
  "order": ["footer_divider", "footer", "cart_drawer"]}
json.dump(fg, open(os.path.join(T, "sections/cm-footer-group.json"), "w"), indent=1, ensure_ascii=False)
track = {"sections": {"main": {"type": "cm-track", "settings": {"heading": "Track your order", "sub": "Enter your tracking number to see where your order is.",
  "label": "Tracking number", "placeholder": "e.g. YT2412345678901234", "error": "Please enter your tracking number.", "button": "Track my order",
  "help": "<p>Your tracking number is in your shipping confirmation email. Can't find it? <a href=\"/pages/contact\">Contact us</a> and we'll help right away.</p>"}}}, "order": ["main"]}
json.dump(track, open(os.path.join(T, "templates/page.track.json"), "w"), indent=1, ensure_ascii=False)
contact = {"sections": {"main": {"type": "cm-contact", "settings": {"name": "Name", "email": "Email", "message": "Message", "button": "Send",
  "success": "Thanks! We'll get back to you within 2 business days."}}}, "order": ["main"]}
json.dump(contact, open(os.path.join(T, "templates/page.contact.json"), "w"), indent=1, ensure_ascii=False)
print("ok", len(order), "blocks", len(O), "sections")
