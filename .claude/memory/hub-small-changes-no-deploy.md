---
name: hub-small-changes-no-deploy
description: Small Hub UI tweaks — commit + push only, don't deploy; deploy them together with the next bigger update
metadata:
  type: feedback
---

Small Hub features/tweaks (e.g. colour changes): commit + push, but do NOT run `vercel deploy`. Deploy later, bundled with the next bigger update the operator asks for (that deploy ships the pending commits too).
**Why:** each deploy uses build compute and costs money (operator, 2026-12-06).
**How to apply:** on small changes say clearly "committed, NOT live yet — goes live with the next deploy". Overrides the "just deploy" habit in [[no-ask-routine-actions]] / [[hub-deploy-vercel-cli]] for small stuff. Remember there are TWO apps: Hub (~/Developer/organic-hub) and editor (~/Developer/organic-hub-editor) — a Hub deploy does NOT ship pending editor commits; deploy the editor separately.
2026-12-06: operator thought I never made the speed buttons + caption opacity because they sat undeployed in the editor → when the operator is waiting to use a feature, deploy it (or say plainly it isn't live). Nothing pending as of v5.46.0.
