import json, copy, uuid, shutil, os, time, sys, subprocess

# Two ways to run:
#   python3 build-capcut-drafts.py              -> the original 3 bible-light hook variants (VARIANTS below)
#   python3 build-capcut-drafts.py <job.json>   -> one draft from a job file:
#     {"name": "...", "video": "<mp4>", "music": "<m4a or null>", "music_start_s": 0,
#      "captions": [["TEXT", start_s, end_s], ...]}

ROOT = os.path.expanduser("~/Movies/CapCut/User Data/Projects/com.lveditor.draft")
TPL = os.path.join(ROOT, ".recycle_bin", "1117")
P = "/Users/aashischalise/Desktop/Ai organic dropshipping/products/book-light/"
HOOK = P + "assets/hooks/hook-light-panel-held-over-bible-star-blanket-5s.mp4"
BODY = P + "assets/body/body-panel-over-bible-then-lit-page-closeups-star-blanket-11s.mp4"
MUSIC = P + "inspiration/readgloow-cruel-summer-music-from-reel-11s.m4a"

HOOK_DUR = 5_000_000
BODY_START, BODY_DUR = 5_500_000, 5_541_000
TOTAL = HOOK_DUR + BODY_DUR
MUSIC_START = 400_000  # song drop (~5.4s in the reel) lands on our 5.0s cut

VARIANTS = [
    ("bible-light-v1-if-you-read-your-bible", "If you read your Bible...📖", "Thank me later ✨🙏"),
    ("bible-light-v2-if-you-read-bible-at-night", "If you read your Bible\nat night...🌙", "Thank me later ✨📖"),
    ("bible-light-v3-christians-who-read-before-bed", "Christians who read\nbefore bed...🙏", "You need this ✨📖"),
]

U = lambda: str(uuid.uuid4()).upper()

base = json.load(open(os.path.join(TPL, "draft_info.json")))
vseg_t = base["tracks"][0]["segments"][0]
tseg_t = base["tracks"][1]["segments"][0]
vmat_t = base["materials"]["videos"][0]
tmat_t = base["materials"]["texts"][0]
M = base["materials"]
extra_t = {k: M[k][0] for k in ["speeds", "placeholder_infos", "canvases", "sound_channel_mappings",
                                "material_colors", "loudnesses", "vocal_separations", "material_animations"]}


def extras(mats, kinds):
    ids = []
    for k in kinds:
        e = copy.deepcopy(extra_t[k]); e["id"] = U(); mats[k].append(e); ids.append(e["id"])
    return ids


def video(mats, path, w, h, dur, src_start, tgt_start, seg_dur, has_audio):
    m = copy.deepcopy(vmat_t)
    m.update(id=U(), type="video", path=path, material_name=os.path.basename(path), width=w, height=h,
             duration=dur, has_audio=has_audio, local_material_id=str(uuid.uuid4()))
    mats["videos"].append(m)
    s = copy.deepcopy(vseg_t)
    s.update(id=U(), material_id=m["id"], volume=0.0, last_nonzero_volume=1.0,
             source_timerange={"start": src_start, "duration": seg_dur},
             target_timerange={"start": tgt_start, "duration": seg_dur},
             extra_material_refs=extras(mats, ["speeds", "placeholder_infos", "canvases", "sound_channel_mappings",
                                               "material_colors", "loudnesses", "vocal_separations"]))
    return s


# Caption style = editing/capcut/caption-style-rules.md (TikTok look, matched to the competitor reel)
CAPTION_FONT = "/Applications/CapCut.app/Contents/Resources/Font/SystemFont/CapCutSansText-Bold.otf"
CAPTION_SIZE = 9.0      # ~58% of frame width for a ~20-char line, like the competitor
CAPTION_Y = 0.55        # text centre ~22% from the top (CapCut: +1 = top edge, 0 = middle)


def text(mats, txt, start, dur, opts=None):
    # opts (optional 4th item of a job caption): {"x": -1..1, "y": -1..1, "size": n}, to match a competitor's caption spot
    opts = opts or {}
    size = opts.get("size", CAPTION_SIZE)
    m = copy.deepcopy(tmat_t)
    content = json.loads(m["content"])
    st = content["styles"][0]
    st["range"] = [0, len(txt.encode("utf-16-le")) // 2]
    st["size"] = size
    st["bold"] = True
    st["font"] = {"id": "", "path": CAPTION_FONT}
    st["strokes"] = [{"alpha": 1.0, "content": {"render_type": "solid", "solid": {"alpha": 1.0, "color": [0.0, 0.0, 0.0]}},
                      "mode": 0, "width": 0.06}]   # thin black outline, NO shadow/background (operator's v1 edit)
    st["useLetterColor"] = True
    content["text"] = txt
    m.update(id=U(), content=json.dumps(content, ensure_ascii=False), font_size=size, font_path=CAPTION_FONT,
             bold_width=0.008, alignment=1, line_spacing=0.08,
             has_shadow=False, border_color="#000000", border_width=0.06, use_effect_default_color=False)
    mats["texts"].append(m)
    s = copy.deepcopy(tseg_t)
    s.update(id=U(), material_id=m["id"], target_timerange={"start": start, "duration": dur},
             extra_material_refs=extras(mats, ["material_animations"]))
    s["clip"]["transform"] = {"x": opts.get("x", 0.0), "y": opts.get("y", CAPTION_Y)}
    s["clip"]["scale"] = {"x": 1.0, "y": 1.0}
    return s


def audio(mats, path, dur_file, src_start, seg_dur):
    m = {"app_id": 0, "category_id": "", "category_name": "local", "check_flag": 1, "copyright_limit_type": "none",
         "duration": dur_file, "effect_id": "", "formula_id": "", "id": U(), "intensifies_path": "",
         "is_ai_clone_tone": False, "is_text_edit_overdub": False, "is_ugc": False,
         "local_material_id": str(uuid.uuid4()), "music_id": str(uuid.uuid4()), "name": os.path.basename(path),
         "path": path, "query": "", "request_id": "", "resource_id": "", "search_id": "", "source_from": "",
         "source_platform": 0, "team_id": "", "text_id": "", "tone_category_id": "", "tone_category_name": "",
         "tone_effect_id": "", "tone_effect_name": "", "tone_platform": "", "tone_second_category_id": "",
         "tone_second_category_name": "", "tone_speaker": "", "tone_type": "", "type": "extract_music",
         "video_id": "", "wave_points": []}
    mats["audios"].append(m)
    s = copy.deepcopy(vseg_t)
    s.update(id=U(), material_id=m["id"], volume=1.0, clip=None, uniform_scale=None, hdr_settings=None,
             enable_lut=False, enable_adjust=False, render_index=0, track_render_index=0,
             source_timerange={"start": src_start, "duration": seg_dur},
             target_timerange={"start": 0, "duration": seg_dur},
             extra_material_refs=extras(mats, ["speeds", "placeholder_infos", "sound_channel_mappings",
                                               "loudnesses", "vocal_separations"]))
    return s


def track(kind, segs):
    return {"id": U(), "type": kind, "segments": segs, "flag": 0, "attribute": 0, "name": "", "is_default_name": True}



def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                          "-of", "json", path], capture_output=True, text=True).stdout
    j = json.loads(out)
    v = [x for x in j["streams"] if x["codec_type"] == "video"]
    has_a = any(x["codec_type"] == "audio" for x in j["streams"])
    return (v[0]["width"] if v else 0), (v[0]["height"] if v else 0), int(float(j["format"]["duration"]) * 1e6), has_a


def save_draft(name, d, total):
    dst = d.pop("_dst")
    tl_id = d["id"]  # keep timeline id so Timelines/<id>/ and project.json still match
    s = json.dumps(d, ensure_ascii=False)
    for p in [os.path.join(dst, "draft_info.json"), os.path.join(dst, "Timelines", tl_id, "draft_info.json")]:
        open(p, "w").write(s)
    for p in ["Timelines/%s/draft_info.json.bak" % tl_id, "Timelines/%s/template-2.tmp" % tl_id,
              "Timelines/%s/template.tmp" % tl_id, "Timelines/%s/draft_cover.jpg" % tl_id]:
        p = os.path.join(dst, p)
        if os.path.exists(p): os.remove(p)

    meta = json.load(open(os.path.join(dst, "draft_meta_info.json")))
    draft_id = U()
    meta.update(draft_fold_path=dst, draft_id=draft_id, draft_name=name, tm_duration=total,
                tm_draft_create=now_us, tm_draft_modified=now_us, draft_materials=[
                    {"type": t, "value": []} for t in [0, 1, 2, 3, 6, 7, 8]])
    json.dump(meta, open(os.path.join(dst, "draft_meta_info.json"), "w"), ensure_ascii=False)

    root["all_draft_store"] = [e for e in root["all_draft_store"] if e["draft_name"] != name]
    e = copy.deepcopy(root_tpl)
    e.update(draft_cover=os.path.join(dst, "draft_cover.jpg"), draft_fold_path=dst, draft_id=draft_id,
             draft_json_file=os.path.join(dst, "draft_info.json"), draft_name=name,
             tm_draft_create=now_us, tm_draft_modified=now_us, tm_duration=total,
             draft_timeline_materials_size=len(s))
    root["all_draft_store"].insert(0, e)
    print("built", name)


def new_draft(name, files):
    dst = os.path.join(ROOT, name)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(TPL, dst)
    for f in ["draft_cover.jpg", "draft_info.json.bak", "template-2.tmp"]:
        p = os.path.join(dst, f)
        if os.path.exists(p): os.remove(p)
    media_dir = os.path.join(dst, "Resources", "media")
    os.makedirs(media_dir, exist_ok=True)
    copied = [shutil.copy2(f, media_dir) for f in files]
    d = copy.deepcopy(base)
    for k in d["materials"]:
        if isinstance(d["materials"][k], list): d["materials"][k] = []
    d["_dst"] = dst
    d["canvas_config"] = {"ratio": "9:16", "width": 1080, "height": 1920, "background": None}
    d["config"]["video_mute"] = True
    return d, copied


def build_multi_job(job):
    # Several clips cut back to back: "clips": [{"file": "<mp4>", "start": s, "end": s, "volume": 0|1}, ...]
    us = lambda sec: int(round(sec * 1e6))
    clips = job["clips"]
    files = list(dict.fromkeys(c["file"] for c in clips)) + ([job["music"]] if job.get("music") else [])
    d, copied = new_draft(job["name"], files)
    where = dict(zip(files, copied))
    mats = d["materials"]
    segs, t = [], 0
    for c in clips:
        w, h, fdur, has_a = probe(c["file"])
        seg_dur = us(c["end"]) - us(c["start"])
        s = video(mats, where[c["file"]], w, h, fdur, us(c["start"]), t, seg_dur, has_a)
        if c.get("volume", 0) > 0 and has_a:
            s["volume"] = float(c["volume"])
        segs.append(s)
        t += seg_dur
    tracks = [track("video", segs)]
    if job.get("music"):
        _, _, adur, _ = probe(job["music"])
        start = us(job.get("music_start_s", 0))
        tracks.append(track("audio", [audio(mats, where[job["music"]], adur, start, min(t, adur - start))]))
    tracks.append(track("text", [text(mats, c[0], us(c[1]), us(c[2]) - us(c[1]), c[3] if len(c) > 3 else None)
                                  for c in job["captions"]]))
    d["tracks"] = tracks
    d["duration"] = t
    d["config"]["video_mute"] = not any(c.get("volume", 0) > 0 for c in clips)
    save_draft(job["name"], d, t)


def build_job(job):
    if "clips" in job:
        return build_multi_job(job)
    us = lambda sec: int(round(sec * 1e6))
    files = [job["video"]] + ([job["music"]] if job.get("music") else [])
    d, copied = new_draft(job["name"], files)
    mats = d["materials"]
    w, h, vdur, has_a = probe(job["video"])
    tracks = [track("video", [video(mats, copied[0], w, h, vdur, 0, 0, vdur, has_a)])]
    if job.get("music"):
        _, _, adur, _ = probe(job["music"])
        start = us(job.get("music_start_s", 0))
        tracks.append(track("audio", [audio(mats, copied[1], adur, start, min(vdur, adur - start))]))
    tracks.append(track("text", [text(mats, t, us(a), us(b) - us(a)) for t, a, b in job["captions"]]))
    d["tracks"] = tracks
    d["duration"] = vdur
    save_draft(job["name"], d, vdur)


root = json.load(open(os.path.join(ROOT, "root_meta_info.json")))
root_tpl = [e for e in root["all_draft_store"] if e["draft_name"].startswith("bible-light")][0]
now_us = int(time.time() * 1e6)

if len(sys.argv) > 1:
    build_job(json.load(open(sys.argv[1])))
    json.dump(root, open(os.path.join(ROOT, "root_meta_info.json"), "w"), ensure_ascii=False)
    sys.exit(0)

for name, hook_txt, body_txt in VARIANTS:
    d, (hook_p, body_p, music_p) = new_draft(name, (HOOK, BODY, MUSIC))
    mats = d["materials"]
    vtrack = track("video", [
        video(mats, hook_p, 480, 854, 5_038_000, 0, 0, HOOK_DUR, True),
        video(mats, body_p, 720, 1280, 11_041_667, BODY_START, HOOK_DUR, BODY_DUR, False),
    ])
    atrack = track("audio", [audio(mats, music_p, 10_958_367, MUSIC_START, TOTAL)])
    ttrack = track("text", [text(mats, hook_txt, 0, HOOK_DUR), text(mats, body_txt, HOOK_DUR, BODY_DUR)])
    d["tracks"] = [vtrack, atrack, ttrack]
    d["duration"] = TOTAL
    save_draft(name, d, TOTAL)

json.dump(root, open(os.path.join(ROOT, "root_meta_info.json"), "w"), ensure_ascii=False)
