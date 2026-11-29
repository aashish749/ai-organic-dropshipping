---
name: mac-control-permissions
description: "Hub chats run via /usr/local/bin/node; it has Accessibility, Screen Recording, Full Disk Access so I can drive CapCut (export) with osascript/cliclick/screencapture"
metadata:
  node_type: memory
  type: project
  originSessionId: d9e23aaf-139a-4491-90fd-1cbf3d2edac7
  modified: 2026-11-25T20:25:28.739Z
---

Set up 2026-11-25. Hub chats (organichub.agency) run on the Mac through a background `/usr/local/bin/node` process (launchd), which spawns `claude`. node was granted Accessibility, Screen & System Audio Recording, Full Disk Access (all worked without restart). App Management is off (not needed).

Tools: `osascript` (System Events keystrokes), `cliclick` (/opt/homebrew/bin), `screencapture -x` + Read to see the screen. Google Drive for desktop at ~/Library/CloudStorage/GoogleDrive-*/My Drive — exporting there = uploaded to Drive.

**Why:** operator wants me to edit AND export CapCut videos and drop them in Drive, while the project stays in CapCut for their small fixes.
**How to apply:** for exports, drive CapCut (Cmd+E export dialog) with screenshots to verify; export to the product's Drive folder. Related: [[editing-capcut-web-drive]].

Tested export flow (2026-11-25, #228 → Hub finished video 7): `osascript activate CapCut` FIRST (clicks otherwise land in Brave), close the "CapCut Teams" promo popup (red dot top-left of popup), double-click the project row on Home, Export button top right → dialog (defaults 1080p/H.264/mp4/30fps, export to ~/Movies/CapCut) → Export → "Video is saved" → Close. Screenshot is 2940px wide retina; cliclick points = displayed-2000px coords × 0.735.

Decision 2026-11-25: operator chose CapCut GUI export on request ("export #___") over a background Remotion re-render of the draft. Don't build/pitch the Remotion converter again unless asked. Export only when they ask (it takes over the screen ~30s); afterwards put their previous app back in front.
