#!/usr/bin/env python3
"""Build workflow/caption-library.json: every Library video's on-screen captions + who it's for + views.
Source: ~/Developer/organic-hub/data (analysis/*.json, hub/list.json, sources.json). Re-run after new videos get analysed."""
import json, glob, os
HUB = os.path.expanduser("~/Developer/organic-hub/data")
OUT = os.path.join(os.path.dirname(__file__), "../../../workflow/caption-library.json")

meta = {}
for row in json.load(open(f"{HUB}/hub/list.json")):
    meta[row["hubId"]] = {"name": row.get("name"), "views": row.get("views"), "link": row.get("link")}
for row in json.load(open(f"{HUB}/sources.json")):
    m = meta.setdefault(row["hubId"], {})
    m["views"] = m.get("views") or row.get("views")
    m["link"] = m.get("link") or row.get("link")
    m["post_caption"] = row.get("caption")

out = []
for f in glob.glob(f"{HUB}/analysis/*.json"):
    d = json.load(open(f))
    texts = d["facts"].get("onScreenText") or []
    if not texts:
        continue
    m = meta.get(d["hubId"], {})
    th = d.get("textHook") or {}
    out.append({
        "id": d["hubId"], "name": m.get("name"), "views": m.get("views"), "link": m.get("link"),
        "hook_type": d.get("hookType"), "niches": d.get("niches"), "audience": d.get("icp"), "angles": d.get("angles"),
        "hook_template": th.get("template"),
        "captions": [{"t": x.get("t"), "text": x.get("text"), "where": x.get("where")} for x in texts],
        "post_caption": m.get("post_caption"),
        "what_happens": d.get("summary", "")[:300],
    })
out.sort(key=lambda r: -(r["views"] or 0))
json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"{len(out)} videos -> {os.path.normpath(OUT)}")
