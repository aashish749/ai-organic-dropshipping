#!/bin/zsh
# Generate ONE image with Codex (ChatGPT Plus login, built-in image_gen = GPT Image).
# Usage: workflow/codex-image.sh <output.png> "<prompt>" [reference-image ...]
# Exit 0 + file exists = success. Anything else = fall back to Higgsfield gpt_image_2_6.
# Run several of these at once (background jobs) for parallel images.
set -u
out="$1"; prompt="$2"; shift 2
out_abs="${out:A}"
mkdir -p "${out_abs:h}"
refs=()
for r in "$@"; do refs+=(-i "${r:A}"); done

refline=""
(( $# > 0 )) && refline="The $# attached image(s) are references, in this order: ${(j:, :)@:t}. Follow the prompt for how to use them."
instructions="Use your built-in image_gen tool to create exactly ONE image. Do not write code, do not use SVG/HTML, do not use the CLI fallback.
${refline}
Save the final image as PNG to: ${out_abs}
Do not crop, resize or edit it after generation. Reply with only the absolute path.

PROMPT:
${prompt}"

log="${out_abs:r}.codex.log"
codex exec --skip-git-repo-check --sandbox workspace-write \
  -C "${out_abs:h}" "${refs[@]}" -- "$instructions" > "$log" 2>&1
code=$?

if [[ $code -eq 0 && -s "$out_abs" ]]; then
  rm -f "$log"
  sips -g pixelWidth -g pixelHeight "$out_abs" | tail -2 | tr -s ' ' | tr '\n' ' '; echo
  echo "OK $out_abs"
  exit 0
fi
echo "FAILED (codex exit $code) - see $log" >&2
grep -i -E "limit|429|error" "$log" | tail -3 >&2
exit 1
