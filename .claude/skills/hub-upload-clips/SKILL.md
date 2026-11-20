---
name: hub-upload-clips
description: Use when someone wants to upload clips (hooks / body shots) to a product's clip bank in the Organic Hub, e.g. "upload the bible light clips".
---

# Upload clips to the Hub clip bank

Clips are the final, approved (upscaled) clips we build videos from. Not raw renders, not rejects.

1. Find the product: `organic-hub` → `list_products`. Match it to the folder `products/<product>/`.
2. Which files: what the person names, or `products/<product>/assets/hooks/*` (kind: hook) and `assets/body/*` (kind: body).
   Only `.mp4 .mov .webm`. Ask before uploading more than ~20 files.
3. For each file:
   - `shasum -a 256 "<file>"` → sha256; `stat -f%z "<file>"` → size; `ffprobe -v error -show_entries format=duration -of csv=p=0 "<file>"` → duration_s.
   - `start_upload` (kind: "clip", product, sha256, ext, size). If it says "Already uploaded", skip it.
   - Run the returned `curl` with `<FILE>` replaced by the quoted file path. It must print a JSON line with a `url`; if it prints an error, stop and show it.
   - `finish_upload` (kind: "clip", product, url, sha256, size, duration_s, clip_kind: hook/body, name: a descriptive name from the file name / library.json entry).
4. Report: uploaded N (hooks / body), skipped M duplicates, any failures.
