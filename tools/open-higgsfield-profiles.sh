#!/bin/zsh
# Opens the Higgsfield accounts, each in its own Chrome profile with its own debug port,
# so Claude/Codex can drive them via CDP (port 9400+N = acct-N).
# Windows are detached: they stay open after the chat ends. Close them yourself (Cmd+Q).
# Usage: open-higgsfield-profiles.sh          -> opens every existing profile
#        open-higgsfield-profiles.sh 1 2 3    -> opens/creates those (to log in new accounts)
if (( $# )); then nums=($@); else nums=($(ls -d $HOME/.higgsfield-profiles/acct-* 2>/dev/null | sed 's/.*acct-//' | sort -n)); fi
for i in $nums; do
  dir="$HOME/.higgsfield-profiles/acct-$i"; mkdir -p "$dir"
  port=$((9400 + i))
  if lsof -iTCP:$port -sTCP:LISTEN >/dev/null 2>&1; then echo "acct-$i already open (port $port)"; continue; fi
  nohup "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    --user-data-dir="$dir" --remote-debugging-port=$port \
    --no-first-run --no-default-browser-check \
    "https://higgsfield.ai/" >/dev/null 2>&1 &!
  echo "acct-$i opened (port $port)"
done
