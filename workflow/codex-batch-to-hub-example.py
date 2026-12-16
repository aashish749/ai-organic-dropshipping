import sys, subprocess, threading
sys.path.insert(0, '/Users/aashischalise/Desktop/Ai organic dropshipping/workflow'); import hub_upload as hub; hub.init()
ROOT = "/Users/aashischalise/Desktop/Ai organic dropshipping"
D = ROOT + "/products/wood-slice-photo/assets/images"
SCRIPT = ROOT + "/workflow/codex-image.sh"
SIZE = "SIZE IS CRITICAL: the wood slice is SMALL, exactly 15 cm (6 inches) across including the bark, about the length of an iPhone, or an adult woman's hand from wrist to fingertip. Much smaller than a dinner plate, about the size of a small saucer. Keep it this small next to hands, faces, furniture and objects; never enlarge it."
L = "Vertical 9:16 candid iPhone 14 photo, amateur framing, ordinary existing room light, everything in sharp focus foreground and background, slight phone noise, natural imperfect exposure, true-to-life colors, real lived-in home. No bokeh, no depth of field, no studio or cinematic lighting, no color grading, no text, no watermark. The wood slice (round pine log slice with rough bark edge) and its sepia couple engraving are IDENTICAL to the product reference: same faces, same pose, same beach scene, same bark edge."
W = "The woman is EXACTLY the woman in the avatar reference (same face, long straight dark brunette hair), wearing a cream knit crew-neck sweater, bare natural nails."
H = "The man is EXACTLY the man in the boyfriend reference (same face, short messy brown hair, light stubble), wearing a navy crew-neck t-shirt."
ST = "The stand is EXACTLY the small dark-brown wooden plate stand in the stand references (two curved legs with hooked feet, about 10 cm tall); the slice rests in its hooks leaning back slightly, like the stand reference photo."
F = {"M": D+"/master-slice-couple-engraved-beach.png", "A": D+"/avatar-v2-dark-brunette-long-straight-hair.png", "B": D+"/boyfriend-v1-short-brown-hair-stubble.png",
     "C": D+"/couple-photo-v2-selfie-at-the-beach.png", "S1": D+"/product-photo-slice-on-wooden-plate-stand-grandparents.png", "S2": D+"/product-photo-wooden-plate-stand-empty.png"}
R = {"M": {"kind":"image","image_id":475,"role":"product: engraved slice (master)"}, "A": {"kind":"image","image_id":468,"role":"avatar (woman)"},
     "B": {"kind":"image","image_id":471,"role":"boyfriend (man)"}, "C": {"kind":"image","image_id":474,"role":"photo shown on phone screen"},
     "S1": {"kind":"image","image_id":499,"role":"stand with slice (operator photo)"}, "S2": {"kind":"image","image_id":500,"role":"empty stand (operator photo)"}}
def refline(keys):
    names = {"M":"product reference","A":"avatar reference","B":"boyfriend reference","C":"phone photo reference","S1":"stand reference (with slice)","S2":"stand reference (empty)"}
    return " ".join(f"Image {i+1} = {names[k]}." for i, k in enumerate(keys))
J = [
 ("showcase-02a-15cm-hands-lift-slice-out-of-box", "Replaces img 479. POV: a woman's two hands (cream knit sleeves, bare nails) lifting the engraved wood slice out of a small kraft gift box (box about 18 cm square) with crinkle paper on a white duvet. Her hands are close together; her fingers wrap around the bark edge and her two hands together are about as wide as the slice. Engraving tilted toward the camera, fully visible.", ["M"]),
 ("showcase-02b-15cm-hands-hold-slice-toward-camera", "Replaces img 480. POV: a woman's two hands holding the engraved wood slice toward the camera at chest height in a bedroom, arm's length from the lens; the slice is only slightly wider than her open palm with fingers, bed and window behind.", ["M"]),
 ("showcase-04a-15cm-phone-photo-next-to-slice", "Replaces img 483. POV: a woman's hand holding an iPhone upright next to the engraved wood slice that lies on a wooden table. The slice diameter is THE SAME as the phone's height. The phone screen shows the original color couple selfie (phone photo reference). Side by side the photo and the engraving match exactly.", ["M","C"]),
 ("showcase-04b-15cm-phone-photo-held-next-to-slice-on-duvet", "Replaces img 484. POV from above: on a white duvet, a woman's hand holds an iPhone next to the engraved wood slice; the slice is the same size as the phone's height, the phone screen shows the original color couple selfie (phone photo reference), engraving fully visible.", ["M","C"]),
 ("showcase-05a-15cm-avatar-holds-slice-next-to-face", "Replaces img 485. Phone propped on a dresser: " + W + " She stands in her bedroom holding the engraved wood slice next to her face, smiling proudly at the camera, waist-up. The slice is SMALLER than her face (her face from chin to top of head is bigger than the slice).", ["M","A"]),
 ("showcase-05b-15cm-avatar-sitting-on-bed-showing-slice", "Replaces img 486. Handheld by a friend: " + W + " She sits cross-legged on her bed holding the small engraved wood slice in both hands at her chest, tilting it toward the camera, smiling. The slice is smaller than her face and fits between her two hands.", ["M","A"]),
 ("showcase-06a-15cm-avatar-wrapping-slice-brown-paper", "Replaces img 487. Phone propped on the table: " + W + " She sits at a wooden kitchen table wrapping the small engraved wood slice in brown kraft paper, the paper folded over half of it, engraving still half visible; the slice is about as wide as her hand is long, a roll of twine and normal scissors next to it (scissors are longer than the slice).", ["M","A"]),
 ("showcase-06b-15cm-wrapped-gift-with-twine-on-table", "Replaces img 488. Above-angle photo of a wooden kitchen table: a small round gift wrapped in brown kraft paper tied with a natural twine bow, next to it the unwrapped engraved wood slice partly peeking out of loose paper; a woman's hand rests on the bow and her hand covers most of the wrapped gift; a coffee mug nearby for scale.", ["M"]),
 ("showcase-07b-15cm-boyfriend-opens-gift-box-at-table", "Replaces img 490. Handheld by the woman across the table: " + H + " He sits at a kitchen table lifting the lid of a small kraft gift box (about 18 cm square), looking inside with a surprised smile, the small engraved wood slice visible inside on crinkle paper.", ["M","B"]),
 ("showcase-08b-15cm-couple-on-couch-with-slice", "Replaces img 492. Phone propped on a coffee table: on a grey couch, " + W + " " + H + " She hugs his arm and leans on his shoulder, he holds the small engraved wood slice in both hands at his chest, both smiling at it. The slice is smaller than his face.", ["M","A","B"]),
 ("showcase-09a-15cm-slice-on-stand-bedside-table", "Replaces img 493. Photo of a bedside table next to an unmade bed: the small engraved wood slice on its wooden plate stand, next to a coffee mug and a small lamp (off). The slice on its stand is only a little taller than the mug and much shorter than the lamp. " + ST, ["M","S1","S2"]),
 ("showcase-09b-15cm-hand-placing-slice-on-stand-nightstand", "Replaces img 494. POV: a woman's hand (cream knit sleeve, bare nails) setting the small engraved wood slice onto its wooden plate stand on a white nightstand next to a small lamp; her hand is about the same size as the slice. " + ST, ["M","S1","S2"]),
 ("showcase-10a-15cm-slice-on-stand-bookshelf", "Replaces img 495. Photo of a wooden living-room bookshelf shot from about 1 m away: the small engraved wood slice on its wooden plate stand on a middle shelf between upright paperback books and a small potted plant; the slice on its stand is about as tall as the paperbacks next to it. " + ST, ["M","S1","S2"]),
 ("showcase-10b-15cm-slice-on-stand-tv-console", "Replaces img 496. Photo of a living room shot from about 1 m away: the small engraved wood slice on its wooden plate stand on a light wooden TV console against the wall, a jar candle and a small plant beside it; the slice is about twice the height of the candle jar. " + ST, ["M","S1","S2"]),
 ("showcase-11a-15cm-avatar-hugs-slice-to-chest", "Replaces img 497. Phone propped on a dresser: " + W + " She sits on her bed holding the small engraved wood slice against the middle of her chest with both hands, engraving facing the camera, eyes closed, happy smile. The slice covers only the center of her chest, smaller than her face.", ["M","A"]),
 ("showcase-11b-15cm-avatar-looking-at-slice-smiling", "Replaces img 498. Handheld by a friend, side angle: " + W + " She stands by a window holding the small engraved wood slice in front of her chest with both hands, looking down at it with a soft smile, engraving visible to the camera; the slice is smaller than her face.", ["M","A"]),
 ("showcase-12a-15cm-hand-puts-slice-on-stand-desk", "New stand scene. POV: on a light wooden desk next to a laptop and a coffee mug, a woman's hand (cream knit sleeve, bare nails) is lowering the small engraved wood slice into its wooden plate stand. The slice is about as wide as her hand is long, only a bit taller than the mug. " + ST, ["M","S1","S2"]),
 ("showcase-12b-15cm-avatar-adjusts-slice-on-stand-shelf", "New stand scene. Handheld by a friend: " + W + " She stands at a white wall shelf adjusting the small engraved wood slice on its wooden plate stand with one hand, smiling at it; next to it a small plant and a framed photo. The slice is smaller than her face. " + ST, ["M","A","S1","S2"]),
]
lock = threading.Lock()
def run(name, body, keys):
    prompt = f"{body} {SIZE} {refline(keys)} {L}"
    out = f"{D}/{name}.png"
    r = subprocess.run(["zsh", SCRIPT, out, prompt] + [F[k] for k in keys], capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        with lock: print("FAILED", name, r.stderr.strip()[-300:], flush=True); return
    try:
        num, url = hub.upload(out, name.replace("-", " "), prompt, "codex gpt-image (chatgpt plus)", [R[k] for k in keys])
        with lock: print(f"img {num} {name} {url}", flush=True)
    except Exception as e:
        with lock: print("UPLOAD FAILED", name, e, flush=True)
ts = [threading.Thread(target=run, args=j) for j in J]
[t.start() for t in ts]; [t.join() for t in ts]
