---
name: hub-upscale-clips
description: Use when asked to upscale the clips that aren't upscaled yet ("upscale the not-upscaled clips", "upscale the raw clips", "upscale clip 57"). Admin's Mac only — needs Topaz Video.
---

# Upscale the "Not upscaled" Hub clips (swap in place)

Teammates on slow laptops upload raw clips (480p/720p); the Hub tags them **Not upscaled**. This Mac upscales them and
replaces each clip's file. The clip keeps its number, name, prompt, references, tags and parts; the editor swaps it on its
timelines next time the video is opened; the Google Drive copy is overwritten in place (CapCut picks it up).

1. Check Topaz is here: `/Applications/Topaz Video.app`. Missing → stop: this only runs on the admin's Mac.
2. `organic-hub` → `clips_to_upscale` (optional `product`). Named clips only ("clip 57") → just those (`get_media` kind clip for the link).
   Nothing listed → say so and stop. If it says `size_not_read_yet`, mention it (sizes fill in a few seconds after upload).
3. Work folder: `/tmp/hub-upscale/` (raw files are temporary; the Hub keeps the raw original itself).
   For each clip, ONE AT A TIME (3 parallel Topaz runs crash with "ANE inference operation failed"; downloads/uploads can run in parallel):
   - Download: `curl -sSL -o "/tmp/hub-upscale/clip-<N>-raw.mp4" "<url>"`.
   - Upscale with Topaz (vertical → 1080x1920; landscape → w=1920:h=1080):
     ```
     APP="/Applications/Topaz Video.app/Contents"
     export TVAI_MODEL_DIR="$APP/Resources/models" TVAI_MODEL_DATA_DIR="$APP/Resources/models"
     "$APP/MacOS/ffmpeg" -hide_banner -nostdin -y -i RAW.mp4 -filter_complex "tvai_up=model=prob-4:scale=0:w=1080:h=1920:preblur=0:noise=0:details=0:halo=0:blur=0:compression=0:estimate=8:device=-2:vram=1:instances=1,scale=w=1080:h=1920:flags=lanczos,format=yuv420p" -c:v h264_videotoolbox -b:v 14M -profile:v high -c:a copy -movflags +faststart OUT.mp4
     ```
     Name the output `clip-<N>-<clip name>-upscaled-1080x1920.mp4`.
   - Check: `ffprobe` size is 1080x1920 (or 1920x1080) and the duration is within 0.1s of the raw one. Not → don't replace, report it.
   - `shasum -a 256`, `stat -f%z` → `start_upload` (kind "clip", the clip's product, sha256, ext "mp4", size) → run the curl.
   - `replace_clip_file` (clip_id N, url, sha256, duration_s). NEVER `finish_upload` here: that would make a second clip.
   - If `products/<product>/library.json` has an entry with `hub_clip: N`, add `"upscaled": "Topaz prob-4 → 1080x1920, replaced in Hub <date>"`.
4. Delete `/tmp/hub-upscale/` when done.
5. Report as a list (no tables): clip N → 1080x1920 swapped, plus any failures. Remind: the editor swaps them when the video is opened next
   (already open → reload the page); CapCut users: reopen the project once Google Drive has synced.
