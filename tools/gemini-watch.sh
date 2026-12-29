#!/bin/bash
# Ask Gemini (Antigravity CLI, our one $20 Google sub) to WATCH + LISTEN to a video/audio file.
# ON DEMAND ONLY: use when we really need sound/voice/video understanding (frames + Whisper can't answer).
# Never in automatic per-clip checks.
# Usage: tools/gemini-watch.sh <file> "question" [model]
f="$1"; q="$2"; m="${3:-gemini-4-neon-medium}"
[ -f "$f" ] || { echo "file not found: $f" >&2; exit 1; }
[ -n "$q" ] || { echo "usage: gemini-watch.sh <file> \"question\" [model]" >&2; exit 1; }
abs="$(cd "$(dirname "$f")" && pwd)/$(basename "$f")"
exec "$HOME/.gemini/bin/agy" --print-timeout 300s --model "$m" \
  -p "Open the actual file @$abs (watch AND listen, don't guess from the name). $q Be short. If you can't hear audio, say so."
