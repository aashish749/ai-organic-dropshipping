---
name: hub-post-video
description: Use when a finished video is exported/posted, e.g. "post #168 https://tiktok.com/...", "upload the final for #168". Uploads the MP4 + CapCut recipe to the Hub and marks the video posted.
---

# Post a finished video (#number)

1. `organic-hub` → `get_video` (video_id) to confirm the product and that it isn't posted yet.
2. Find the exported MP4:
   - The export folder is in CLAUDE.md under "Exports folder". If it isn't there yet, ASK the person where CapCut exports go,
     then add one line to CLAUDE.md: `- **Exports folder:** <path>`.
   - Pick the newest MP4 there unless they name a file. Confirm the file name with them if there's any doubt.
3. Find the CapCut draft (the recipe): `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/<draft name>/draft_info.json`
   (ask which draft if unsure). Read it as text; it goes up as `recipe`. If there's no draft, skip the recipe.
4. Upload: `shasum -a 256`, `stat -f%z`, `ffprobe` duration → `start_upload` (kind: "finished", product, sha256, ext: mp4, size)
   → run the `curl` → `finish_upload` (kind: "finished", product, url, sha256, size, duration_s, video_id, recipe, post_url if given).
   With a `post_url`, the video is marked **posted**.
5. Reply: "#168 uploaded and marked posted" (or "uploaded, not posted yet — send me the link when it's live").
