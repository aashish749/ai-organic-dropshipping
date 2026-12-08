---
name: mac-disk-cleanup
description: Admin Mac disk is tight (228 GB); daily LaunchAgent deletes Codex/Antigravity chats >14 days; Claude cleanupPeriodDays=14; cleanup done 2026-12-08
metadata:
  node_type: memory
  type: project
  originSessionId: 24302222-c9d1-4057-8ce9-a27e5f838a5d
  modified: 2026-12-08T20:45:40.685Z
---

2026-12-08: disk was down to 2.5 GB free. Cleaned: WhatsApp data (52 GB, operator's call), app caches, Docker leftovers, Codex image-run chats, old Claude chats; old ~/Desktop/Organic Hub copy + ~/.codex/generated_images moved to Trash.

Ongoing, THIS Mac only (operator chose not to push it to the team's connector): LaunchAgent `agency.organichub.clean-chats` runs `~/.organic-hub/clean-old-chats.sh` daily 4:00 + at login, deleting Codex (all account homes) and Antigravity chats older than 14 days; log in `~/.organic-hub/clean-old-chats.log`. Claude Code `cleanupPeriodDays: 14` in ~/.claude/settings.json. codex-image.sh uses `--ephemeral`.

**Why:** operator says the disk fills fast; Codex chats with images are ~20 MB each.
**How to apply:** never delete memory/ folders. Remaining big items the operator handles in-app: Brave site data (17 GB, brave://settings/content/all), Chrome 6 GB. Operator rejected iCloud "Optimize Mac Storage". Auto mode blocks bulk deletes; moving to ~/.Trash works.
