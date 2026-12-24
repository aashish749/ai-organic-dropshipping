# Trending music → Hub editor Music list

Scripts expect a work dir `/tmp/trending-music/` (change `root` at the top to move it).
Python with `shazamio`: the venv at `/tmp/ig-DgniAqJCIr5/env` (recreate: `python3 -m venv env && env/bin/pip install shazamio`). Run with `SSL_CERT_FILE=/etc/ssl/cert.pem`.

1. **Find niche reels.** Hub Library (`concepts` table, `video_url` = private Blob → presign) + Apify `instagram-reel-scraper` on the competitor accounts in the Library (and/or `instagram-hashtag-scraper`). Apify keys are free $5/month accounts: check `/v2/users/me/limits` before a run.
2. **Licensed Instagram songs** (`musicInfo.uses_original_audio=false`): name + clean file come from Instagram's own catalog (`music_asset_info.progressive_download_url` = full clean track). No Shazam needed for the file; the name belongs to the file.
3. **"Original audio" reels** (music added in CapCut): `shazam_seq.py <tsv> 20` (tsv: id, views, posted, url-or-local-path, label, src). ONE request every 20 s. Faster bursts get the Mac blocked by Shazam (`RateLimited`) for ~10–20 min; the script pauses 10 min and retries.
4. `build_candidates.py` merges + ranks by number of niche reels, then views. Dedupes by base title (version tags removed). Clean fallback = Apple's official 30 s preview (iTunes Search API, ≤20 req/min).
5. `process_songs.py [limit]` downloads the clean file → mp3 → rejects silent/short → Gemini (OpenRouter `google/gemini-3.8-flash`, audio input) writes the description → `start_music_upload` + curl + `finish_music_upload` with description (via `hubmcp.py`, same token as the MCP config). Skips anything already in `list_music`. Skips Hindi/Punjabi/etc. vocals (our markets are US/AU/EU).

Never upload audio cut from a reel: it carries voiceovers and noise.
