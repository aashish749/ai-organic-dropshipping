#!/usr/bin/env python3
"""Build prompts/caption-library.json: every ENGLISH Library video's on-screen captions + what happens second by second,
music, vibe, who's in it, who it's for, views. Source: ~/Developer/organic-hub/data (analysis/*.json, hub/list.json,
sources.json). Re-run after new videos get analysed. Non-English caption videos are skipped (we write captions in English,
then translate)."""
import json, glob, os, re
HUB = os.path.expanduser("~/Developer/organic-hub/data")
OUT = os.path.join(os.path.dirname(__file__), "../../../prompts/caption-library.json")

NON_EN = re.compile(r"\b(que|por|una|los|las|para|esto|mis|del|und|der|die|das|nicht|ich|est|pour|avec|les|não|você|seu|sua|mi|tu|el|la)\b", re.I)
def english(caps):
    txt = " ".join(c.get("text") or "" for c in caps)
    words = re.findall(r"[A-Za-zÀ-ÿ']+", txt)
    if not words: return True          # emoji-only
    hits = len(NON_EN.findall(txt))
    return hits / len(words) < 0.12 and not re.search(r"[ñãõçáéíóú¿¡ß]", txt.lower().replace("pokémon",""))

def secs(t):
    m = re.findall(r"[\d.]+", t or "")
    return (float(m[0]), float(m[1])) if len(m) >= 2 else None

meta = {}
for row in json.load(open(f"{HUB}/hub/list.json")):
    meta[row["hubId"]] = {"name": row.get("name"), "views": row.get("views"), "link": row.get("link")}
for row in json.load(open(f"{HUB}/sources.json")):
    m = meta.setdefault(row["hubId"], {})
    m["views"] = m.get("views") or row.get("views")
    m["link"] = m.get("link") or row.get("link")
    m["post_caption"] = row.get("caption")

out, skipped = [], 0
for f in glob.glob(f"{HUB}/analysis/*.json"):
    d = json.load(open(f))
    facts = d.get("facts") or {}
    texts = facts.get("onScreenText") or []
    if not texts:
        continue
    if not english(texts):
        skipped += 1; continue
    tl = facts.get("timeline") or []
    ends = [secs(x.get("t")) for x in tl if secs(x.get("t"))]
    m = meta.get(d["hubId"], {})
    th = d.get("textHook") or {}
    out.append({
        "id": d["hubId"], "name": m.get("name"), "views": m.get("views"), "link": m.get("link"),
        "seconds": round(max(e for s, e in ends), 1) if ends else None,
        "hook_type": d.get("hookType"), "niches": d.get("niches"), "audience": d.get("icp"), "angles": d.get("angles"),
        "vibe": d.get("emotions"), "music": d.get("music"), "sound": facts.get("audio"), "voice": d.get("voice"),
        "people": facts.get("people"), "setting": facts.get("setting"),
        "hook_template": th.get("template"),
        "captions": [{"t": x.get("t"), "text": x.get("text"), "where": x.get("where")} for x in texts],
        "timeline": [{"t": x.get("t"), "what": (x.get("what") or "")[:220]} for x in tl],
        "post_caption": m.get("post_caption"),
        "what_happens": (d.get("summary") or "")[:400],
    })
out.sort(key=lambda r: -(r["views"] or 0))
json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"{len(out)} English videos -> {os.path.normpath(OUT)} ({skipped} non-English skipped)")
