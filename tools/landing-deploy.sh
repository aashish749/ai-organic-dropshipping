#!/bin/bash
# Deploy a product's landing page to Cloudflare (Workers static assets) (free, unlimited traffic).
# Usage: tools/landing-deploy.sh <product-folder-name> [cloudflare-project-name]
# Needs: products/<product>/landing/config.js (+ landing/images/). Page = tools/landing-template/index.html.
# Images are shrunk to max 1400px JPG on the way out so the page loads fast on phones.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PRODUCT="${1:?usage: landing-deploy.sh <product> [project-name]}"
SRC="$ROOT/products/$PRODUCT/landing"
[ -f "$SRC/config.js" ] || { echo "missing $SRC/config.js"; exit 1; }
SLUG=$(sed -n 's/^ *slug: *"\([^"]*\)".*/\1/p' "$SRC/config.js" | head -1)
PROJECT="${2:-${SLUG:-$PRODUCT}}"
OUT=$(mktemp -d /tmp/landing-XXXX)

cp "$ROOT/tools/landing-template/index.html" "$OUT/"
cp "$SRC/config.js" "$OUT/"
if [ -d "$SRC/images" ]; then
  mkdir -p "$OUT/images"
  for f in "$SRC"/images/*; do
    [ -f "$f" ] || continue
    name=$(basename "$f")
    case "$name" in
      *.png|*.PNG|*.jpg|*.jpeg|*.webp)
        # shrink + JPG (fast on phones); config.js is rewritten below to point at the .jpg
        sips -Z 1400 -s format jpeg -s formatOptions 82 "$f" --out "$OUT/images/${name%.*}.jpg" >/dev/null ;;
      *.txt) ;;  # prompts stay local
      *) cp "$f" "$OUT/images/" ;;
    esac
  done
fi
sed -i '' -E 's#(images/[^"]+)\.(png|PNG|jpeg|webp)"#\1.jpg"#g' "$OUT/config.js"
# browser cache: images 1 week, page always fresh
printf '/images/*\n  Cache-Control: public, max-age=604800\n/\n  Cache-Control: no-cache\n/config.js\n  Cache-Control: no-cache\n' > "$OUT/_headers"

# Cloudflare Pages now runs on Workers: static assets only = free, unlimited requests
cd "$OUT"
wrangler deploy --name "$PROJECT" --assets "$OUT" --compatibility-date 2026-12-01 2>&1 | tee "$OUT.log" | grep -E "https://|ERROR|error" || true
cd - >/dev/null
rm -rf "$OUT"
