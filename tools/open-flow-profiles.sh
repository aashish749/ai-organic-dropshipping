#!/bin/zsh
# Opens the Google Flow accounts, each in its own Chrome profile with its own debug port,
# so Claude/Codex can drive them via CDP (port 9300+N = acct-N).
# Usage: open-flow-profiles.sh            -> opens every existing profile
#        open-flow-profiles.sh 11         -> opens/creates acct-11 (to log in a new account)
if (( $# )); then nums=($@); else nums=($(ls -d $HOME/.flow-profiles/acct-* 2>/dev/null | sed 's/.*acct-//' | sort -n)); fi
for i in $nums; do
  dir="$HOME/.flow-profiles/acct-$i"; mkdir -p "$dir"
  port=$((9300 + i))
  if lsof -iTCP:$port -sTCP:LISTEN >/dev/null 2>&1; then echo "acct-$i already open (port $port)"; continue; fi
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    --user-data-dir="$dir" --remote-debugging-port=$port \
    --no-first-run --no-default-browser-check \
    "https://flow.google.com/" >/dev/null 2>&1 &!
  echo "acct-$i opened (port $port)"
done
