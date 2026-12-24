#!/bin/zsh
# Generate ONE image with Codex (ChatGPT Plus login, built-in image_gen = GPT Image).
# Usage: tools/codex-image.sh <output.png> "<prompt>" [reference-image ...]
# Exit 0 + file exists = success. Rotates through the Hub's ChatGPT accounts on "out of credits"/limits; if all fail: STOP and tell the operator (never fall back to paid Higgsfield).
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
# Which ChatGPT account: the one the Hub connector says is in use (Hub chat panel → AI accounts → Switch).
# "Out of credits" / usage limit → that account is parked for 6 h and the next signed-in account is tried.
CONN="$HOME/.organic-hub/organic-hub-connector.mjs"
LIMIT_RE='out of credits|credit balance|usage limit|rate limit|quota|429'
skip=""
for attempt in 1 2 3 4 5 6; do
  slot=0; home=""
  if [[ -f "$CONN" ]]; then
    if line=$(node "$CONN" codex-home ${skip:+--skip "$skip"} 2>/dev/null); then
      slot="${line%%$'\t'*}"; home="${line#*$'\t'}"
    elif [[ $attempt -gt 1 ]]; then
      echo "FAILED: every ChatGPT account is out of credits / at its limit (tried slots ${skip}). Switch or add an account in the Hub." >&2
      exit 1
    fi
  fi
  # Run Codex in an empty temp folder OUTSIDE the repo, so it doesn't read AGENTS.md and
  # start extra work (Hub uploads etc.) after saving. Return as soon as the PNG is written.
  work=$(mktemp -d /tmp/codex-image.XXXXXX)
  tmp_out="$work/${out_abs:t}"
  run_instructions="${instructions//${out_abs}/${tmp_out}}"
  if [[ -n "$home" ]]; then
    CODEX_HOME="$home" codex exec --ephemeral --skip-git-repo-check --sandbox workspace-write \
      -C "$work" "${refs[@]}" -- "$run_instructions" < /dev/null > "$log" 2>&1 &
  else
    codex exec --ephemeral --skip-git-repo-check --sandbox workspace-write \
      -C "$work" "${refs[@]}" -- "$run_instructions" < /dev/null > "$log" 2>&1 &
  fi
  pid=$!
  last=-1; stable=0
  while kill -0 $pid 2>/dev/null; do
    sleep 2
    if [[ -s "$tmp_out" ]]; then
      size=$(stat -f %z "$tmp_out")
      if [[ $size == $last ]] && sips -g pixelWidth "$tmp_out" >/dev/null 2>&1; then
        (( stable++ )); (( stable >= 2 )) && { kill $pid 2>/dev/null; break; }
      else stable=0; fi
      last=$size
    fi
  done
  wait $pid 2>/dev/null
  [[ -s "$tmp_out" ]] && mv -f "$tmp_out" "$out_abs"
  rm -rf "$work"
  if [[ -s "$out_abs" ]]; then
    rm -f "$log"
    sips -g pixelWidth -g pixelHeight "$out_abs" | tail -2 | tr -s ' ' | tr '\n' ' '; echo
    echo "OK $out_abs (ChatGPT account ${slot:-1})"
    exit 0
  fi
  if [[ $slot -gt 0 ]] && grep -qiE "$LIMIT_RE" "$log"; then
    echo "ChatGPT account $slot: $(grep -iE "$LIMIT_RE" "$log" | tail -1 | cut -c1-160) → trying the next account" >&2
    node "$CONN" codex-limit "$slot" 6 >/dev/null 2>&1
    skip="${skip:+$skip,}$slot"
    continue
  fi
  break
done
echo "FAILED - see $log" >&2
grep -i -E "limit|429|error|credits" "$log" | tail -3 >&2
exit 1
