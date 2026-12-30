#!/usr/bin/env python3
"""Instagram-story screenshots over the review photos (1080x1920), drawn with HTML + headless Chrome.
The photo is untouched (no AI); only the IG UI/text is drawn on top. Every story looks like a different person:
own text style (classic / strong / typewriter / neon / modern), position, tilt, emoji habits, mention style and music.
Usage: python3 make_story_screens.py [stem ...]   (no args = all)
"""
import html, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "assets/images/store/reviews"
OUT = SRC / "stories"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Each story: who posts, when, the IG music line (header) and/or music sticker, and "layers" (text/sticker blocks).
# layer: dict(kind=text|mention|music, style=classic|strong|typewriter|neon|modern, text, x, y (center, %), rot, size, color, bg)
STORIES = [
    dict(stem="red-devil-teen-bedroom", user="jake.mufc07", when="4h", av="jake",
         song="Travis Scott · FE!N", bars=(3, 2),
         layers=[dict(kind="text", style="classic", text="room glow up complete 😮‍💨", x=38, y=58, rot=-3, size=46),
                 dict(kind="text", style="classic", text="<u>@doorcoverusa</u>", x=33, y=62, rot=-3, size=34)]),
    dict(stem="barcelona-kid-arms-up", user="marc.garcia_", when="2h", av="marc",
         song=None, bars=(2, 1),
         layers=[dict(kind="text", style="typewriter", text="christmas morning reaction 😂", x=50, y=15, rot=0, size=40),
                 dict(kind="text", style="typewriter", text="thank u <u>@doorcoverusa</u> 💙❤️", x=50, y=19.5, rot=0, size=34),
                 dict(kind="music", song="Waka Waka (This Time for Africa)", artist="Shakira", x=68, y=80, rot=4, art=("#f6d365", "#fda085"))]),
    dict(stem="real-madrid-squad-mirror-selfie", user="adri.rmz", when="7h", av="adri",
         song="Hala Madrid y Nada Más · Real Madrid", bars=(4, 3),
         layers=[dict(kind="text", style="neon", text="hala madrid 🤍", x=40, y=30, rot=-6, size=88, color="#ffffff", glow="#8fb8ff"),
                 dict(kind="mention", x=30, y=84, rot=0, size=36)]),
    dict(stem="real-madrid-legends-dad-son-highfive", user="dan_and_leo", when="1d", av="dan",
         song=None, bars=(3, 1),
         layers=[dict(kind="text", style="classic", text="best present he's ever had he said 🥹", x=50, y=13, rot=0, size=44, w=96),
                 dict(kind="text", style="classic", text="<u>@doorcoverusa</u>", x=50, y=19, rot=0, size=36),
                 dict(kind="music", song="Viva La Vida", artist="Coldplay", x=30, y=84, rot=-3, art=("#2b5876", "#4e4376"))]),
    dict(stem="arsenal-handle-closeup-flash", user="gooner_sam14", when="3h", av="sam",
         song=None, bars=(2, 2),
         layers=[dict(kind="text", style="strong", text="2 mins. no tools.", x=50, y=16, rot=0, size=62, color="#ffffff", bg="#d5001c"),
                 dict(kind="text", style="classic", text="how did i not know these existed 😭", x=50, y=21.5, rot=0, size=40)]),
    dict(stem="liverpool-gaming-room-evening", user="kopite.ryan_", when="5h", av="ryan",
         song="Gerry & The Pacemakers · You'll Never Walk Alone", bars=(3, 2),
         layers=[dict(kind="text", style="neon", text="YNWA", x=62, y=20, rot=4, size=110, color="#ffffff", glow="#ff2a2a"),
                 dict(kind="text", style="classic", text="setup finally complete <u>@doorcoverusa</u>", x=50, y=79, rot=0, size=40)]),
    dict(stem="chelsea-hallway-dog", user="tom.miller_", when="9h", av="tom",
         song=None, bars=(2, 1),
         layers=[dict(kind="text", style="classic", text="bruno guarding the new door 😂😂", x=50, y=25, rot=-2, size=44),
                 dict(kind="music", song="Blue Is the Colour", artist="Chelsea FC", x=70, y=84, rot=3, art=("#034694", "#5aa0ff")),
                 dict(kind="mention", x=30, y=31, rot=-2, size=32)]),
    dict(stem="bayern-gift-kid-opening", user="lukas.h89", when="1d", av="lukas",
         song="Sia · Unstoppable", bars=(5, 4),
         layers=[dict(kind="text", style="modern", text="his face", x=36, y=12, rot=0, size=74),
                 dict(kind="text", style="classic", text="😭😭😭", x=36, y=17.5, rot=0, size=70),
                 dict(kind="mention", x=72, y=86, rot=5, size=34)]),
    dict(stem="psg-apartment-low-angle", user="karim.prs", when="6h", av="karim",
         song="Aya Nakamura · Djadja", bars=(3, 3),
         layers=[dict(kind="text", style="typewriter", text="new year new door ✨", x=50, y=16, rot=0, size=42),
                 dict(kind="text", style="classic", text="merci <u>@doorcoverusa</u>", x=50, y=81, rot=0, size=40)]),
    dict(stem="mbappe-door-ajar-lamp", user="mike_r.fam", when="2h", av="mike",
         song=None, bars=(2, 2),
         layers=[dict(kind="text", style="classic", text="he made me buy it for him 💀", x=50, y=40, rot=0, size=48),
                 dict(kind="text", style="classic", text="worth it tho", x=50, y=45, rot=0, size=40),
                 dict(kind="music", song="BAND4BAND", artist="Central Cee, Lil Baby", x=50, y=84, rot=-2, art=("#111111", "#555555"))]),
]

ICON_HEART = '<svg viewBox="0 0 24 24" width="62" height="62" fill="none" stroke="#fff" stroke-width="1.8"><path d="M12 20.5s-7.5-4.6-9.3-9.2C1.4 7.9 3.6 4.5 7 4.5c2.1 0 3.6 1.2 5 3 1.4-1.8 2.9-3 5-3 3.4 0 5.6 3.4 4.3 6.8-1.8 4.6-9.3 9.2-9.3 9.2z"/></svg>'
ICON_SEND = '<svg viewBox="0 0 24 24" width="60" height="60" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"><path d="M22 3 9.2 10.8M22 3l-7 18-4-8.4L2 9.5z"/></svg>'
ICON_DOTS = '<svg viewBox="0 0 24 24" width="58" height="58" fill="#fff"><circle cx="5" cy="12" r="1.9"/><circle cx="12" cy="12" r="1.9"/><circle cx="19" cy="12" r="1.9"/></svg>'
ICON_X = '<svg viewBox="0 0 24 24" width="62" height="62" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'
ICON_NOTE = '<svg viewBox="0 0 24 24" width="26" height="26" fill="#fff"><path d="M9 17.5a3 3 0 1 1-2-2.83V5l12-2v11.5a3 3 0 1 1-2-2.83V6.3L9 7.6z"/></svg>'
ICON_BARS = '<svg viewBox="0 0 24 24" width="30" height="30" fill="#e1306c"><rect x="3" y="9" width="3" height="9" rx="1.5"/><rect x="8.5" y="5" width="3" height="14" rx="1.5"/><rect x="14" y="8" width="3" height="10" rx="1.5"/><rect x="19.5" y="11" width="3" height="6" rx="1.5"/></svg>'

STYLE_CSS = {
    "classic": "font-family:-apple-system,'Helvetica Neue',sans-serif;font-weight:600;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.45);",
    "strong": "font-family:'Helvetica Neue',sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-1px;",
    "typewriter": "font-family:'American Typewriter','Courier New',monospace;font-weight:600;color:#111;",
    "neon": "font-family:'Snell Roundhand','Brush Script MT',cursive;font-weight:700;",
    "modern": "font-family:'Futura','Avenir Next',sans-serif;font-weight:800;text-transform:uppercase;letter-spacing:6px;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.35);",
}


def layer_html(L, src_uri):
    pos = f"left:{L['x']}%;top:{L['y']}%;transform:translate(-50%,-50%) rotate({L.get('rot', 0)}deg);"
    if L["kind"] == "mention":
        return (f'<div class="blk" style="{pos}"><div class="ment" style="font-size:{L["size"]}px">'
                f'<b>@DOORCOVERUSA</b></div></div>')
    if L["kind"] == "music":
        a1, a2 = L["art"]
        return (f'<div class="blk" style="{pos}"><div class="mus"><div class="art" style="background:linear-gradient(135deg,{a1},{a2})"></div>'
                f'<div class="mt"><div class="ms">{html.escape(L["song"])}</div><div class="ma">{html.escape(L["artist"])}</div></div>'
                f'{ICON_BARS}</div></div>')
    st = STYLE_CSS[L["style"]]
    size, w = L["size"], L.get("w", 90)
    inner = L["text"]  # may contain <u> for mentions
    if L["style"] == "typewriter":
        span = f'<span class="box" style="background:#fff;padding:6px 16px;border-radius:6px">{inner}</span>'
    elif L["style"] == "strong":
        span = f'<span class="box" style="background:{L.get("bg", "#000")};color:{L.get("color", "#fff")};padding:4px 18px;border-radius:4px">{inner}</span>'
    elif L["style"] == "neon":
        g = L.get("glow", "#fff")
        span = f'<span style="color:{L.get("color", "#fff")};text-shadow:0 0 8px {g},0 0 22px {g},0 0 44px {g}">{inner}</span>'
    else:
        span = f"<span>{inner}</span>"
    return f'<div class="blk" style="{pos}width:{w}%;text-align:center;{st}font-size:{size}px;line-height:1.35">{span}</div>'


def page(s):
    img = SRC / f"door-cover-review-{s['stem']}.png"
    url = img.as_uri()
    av_url = (SRC / "pfp" / f"pfp-{s['av']}.png").as_uri()
    total, cur = s["bars"]
    segs = "".join(
        f'<div class="seg"><div class="fill" style="width:{100 if i < cur - 1 else (60 if i == cur - 1 else 0)}%"></div></div>'
        for i in range(total))
    song = (f'<div class="song">{ICON_NOTE}<span>{html.escape(s["song"])}</span></div>' if s.get("song") else "")
    layers = "".join(layer_html(L, url) for L in s["layers"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;
  font-family:-apple-system,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.photo{{position:absolute;inset:0;background:url('{url}') center/cover no-repeat}}
.shade{{position:absolute;left:0;right:0;top:0;height:280px;background:linear-gradient(rgba(0,0,0,.4),rgba(0,0,0,0))}}
.shadeb{{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.4))}}
.bars{{position:absolute;top:22px;left:22px;right:22px;display:flex;gap:8px}}
.seg{{flex:1;height:5px;border-radius:3px;background:rgba(255,255,255,.38);overflow:hidden}}
.fill{{height:100%;background:#fff}}
.head{{position:absolute;top:52px;left:30px;right:24px;display:flex;align-items:center;gap:20px;color:#fff}}
.av{{width:84px;height:84px;border-radius:50%;background:url('{av_url}') center/cover no-repeat;flex:none}}
.who{{display:flex;flex-direction:column;gap:4px}}
.l1{{display:flex;gap:14px;align-items:baseline}}
.name{{font-size:35px;font-weight:600}}
.when{{font-size:35px;opacity:.7}}
.song{{display:flex;align-items:center;gap:8px;font-size:29px;opacity:.95}}
.sp{{flex:1}}
.blk{{position:absolute}}
.box{{-webkit-box-decoration-break:clone;box-decoration-break:clone}}
u{{text-decoration-thickness:3px;text-underline-offset:6px}}
.ment{{display:inline-block;background:#fff;border-radius:14px;padding:10px 22px;font-weight:800;letter-spacing:.5px;
  box-shadow:0 4px 18px rgba(0,0,0,.18);font-family:-apple-system,'Helvetica Neue',sans-serif}}
.ment b{{background:linear-gradient(90deg,#f9a03f,#e1306c 55%,#8a3ab9);-webkit-background-clip:text;color:transparent}}
.mus{{display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:12px 18px 12px 12px;
  box-shadow:0 6px 22px rgba(0,0,0,.25);font-family:-apple-system,'Helvetica Neue',sans-serif;white-space:nowrap}}
.art{{width:72px;height:72px;border-radius:9px;flex:none}}
.ms{{font-size:26px;font-weight:700;color:#111}}
.ma{{font-size:22px;color:#777;margin-top:4px}}
.foot{{position:absolute;bottom:56px;left:30px;right:30px;display:flex;align-items:center;gap:30px}}
.msg{{flex:1;height:100px;border:2px solid rgba(255,255,255,.85);border-radius:50px;color:#fff;font-size:36px;
  display:flex;align-items:center;padding-left:40px}}
</style></head><body>
<div class="photo"></div><div class="shade"></div><div class="shadeb"></div>
<div class="bars">{segs}</div>
<div class="head"><div class="av"></div><div class="who"><div class="l1"><span class="name">{html.escape(s['user'])}</span>
  <span class="when">{s['when']}</span></div>{song}</div><div class="sp"></div>{ICON_DOTS}{ICON_X}</div>
{layers}
<div class="foot"><div class="msg">Send message</div>{ICON_HEART}{ICON_SEND}</div>
</body></html>"""


def main():
    OUT.mkdir(exist_ok=True)
    want = set(sys.argv[1:])
    with tempfile.TemporaryDirectory() as tmp:
        for s in STORIES:
            if want and s["stem"] not in want:
                continue
            h = pathlib.Path(tmp) / f"{s['stem']}.html"
            h.write_text(page(s), encoding="utf-8")
            out = OUT / f"door-cover-review-story-{s['stem']}.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--force-device-scale-factor=1", "--window-size=1080,1920", f"--screenshot={out}", h.as_uri()],
                           check=True, capture_output=True)
            print(out.name)


if __name__ == "__main__":
    main()
