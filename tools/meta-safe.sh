#!/bin/bash
# Re-encode a finished video so Instagram/Facebook don't flicker it.
# ffmpeg's default puts a keyframe only every ~8 s; Meta's converter then sometimes flashes the FIRST frame back in
# during the first seconds (seen 2026-12-29 on #671 IG and the knee gardener FB reel). A keyframe every second fixes it.
# Usage: tools/meta-safe.sh in.mp4 [out.mp4]   (default out: in-meta.mp4 next to it). Same look, ~13% bigger.
set -euo pipefail
in="$1"; out="${2:-${in%.*}-meta.mp4}"
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$in")
g=$(( (${fps%/*} + ${fps#*/} - 1) / ${fps#*/} ))   # keyframe every 1 s at the file's own frame rate
ffmpeg -v error -y -i "$in" -map 0:v:0 -map 0:a? -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p \
  -g "$g" -keyint_min "$g" -sc_threshold 0 -bf 2 -c:a copy -movflags +faststart "$out"
echo "$out"
