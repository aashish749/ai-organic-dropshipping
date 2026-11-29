---
name: credit-tracking
description: "Hub v3.17 credit tracking - one shared Higgsfield account; log every job with log_credits, mark rejects, sync_higgsfield; prices seen"
metadata:
  node_type: memory
  type: project
  originSessionId: bff5ea2e-3418-46b7-af9a-d3d9d444ae3f
  modified: 2026-11-24T15:30:42.031Z
---

Operator, 2026-11-24: the team uses ONE shared Higgsfield account, 2–3 people, generating via Claude Code for now (the Higgsfield site may be used later and must still be tracked). Credit stats are visible to everyone.

- Hub v3.17.0: coin counter next to the Claude button, `/credits` page (by person / model / product / video, plus every spend). Tables `credit_spends`, `credit_account`. MCP tools: `log_credits`, `sync_higgsfield`, `credits`.
- Higgsfield `transactions` gives model display name + credits + time only (NO job id or person), so attribution only works through our own `log_credits`. The sync matches by model + credits + time; unmatched rows become "Higgsfield site (not logged)".
- Prices seen (2026-11-24): GPT Image 2.6 2k high = 2 credits; Wan 3.0 480p = 0.75 credits per second.
- Hub repo files had turned "dataless" (unreadable, Resource deadlock avoided) on 2026-11-24; rebuilt from git/snapshots. If a Hub file read fails with EDEADLK, check `ls -lO` for dataless.

Related: [[higgsfield-gen-rules]], [[hub-deploy-vercel-cli]]

**Method choice rule (operator 2026-11-25):** per clip pick by credits + time + first-try quality (fewest retries). Real past costs: Genjutsu Motion Transfer 30–42 credits/job (one 200), Object Swap 77–84; Wan 3.0 480p 0.75/s + 2 per GPT image. Genjutsu always at 480p. When a video uses Genjutsu, run the clip on BOTH Genjutsu normal and the cheaper "light" option so the operator can compare.

**Exact quotes 2026-11-25 (6s clip):** Genjutsu Motion Transfer `hf_mult_motion_control` 480p = 18 (3/s); **Genjutsu Lite Motion Transfer `hf_mult_motion_control_flash` (Wan 3.0, max 15s) 480p = 6 (1/s)**; Genjutsu Object Swap `hf_mult_replace_object` 480p = 18; Genjutsu Lite Object Swap `hf_mult_replace_object_flash` (Kling 4.0, NO 480p, min 720p) = 12; Editing Room Genjutsu `videoshop_genjutsu` 480p = 18. Wan 3.0 `wan3_0`: 480p 0.75/s, 720p 1.5/s. Genjutsu Lite isn't found by models_explore search, only by `list`.
