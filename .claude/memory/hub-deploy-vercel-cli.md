---
name: hub-deploy-vercel-cli
description: "Organic Hub (work in ~/Developer/organic-hub since 2026-11-27) goes live only via `vercel deploy --prod`; git push does NOT deploy"
metadata:
  node_type: memory
  type: reference
  originSessionId: bbeb9ee9-975d-47d2-9aca-247e9268d3eb
  modified: 2026-11-21T16:57:23.469Z
---

The Organic Hub repo: work in `~/Developer/organic-hub` (clone of GitHub aashish749/Organic-Hub + copied .env.local/.vercel). On 2026-11-27 the Desktop moved into iCloud Drive (~/Library/Mobile Documents/com~apple~CloudDocs/Desktop/) and many files there became 'dataless' (reads fail: Resource deadlock avoided), so the old `~/Desktop/Organic Hub` copy is stale/unreliable. Editor fork: ~/Developer/organic-hub-editor (Vercel project organic-hub-editor). Was (Vercel project `concept-finder`, team aashish09). Pushing to GitHub `main` does not trigger a deploy. After committing/pushing a release, run `vercel deploy --prod --yes` from that folder and confirm with `vercel ls`.

**Why:** On 2026-11-21 I pushed v3.11.0 and said it would auto-deploy; it didn't, and the operator reloaded and saw nothing new.
**How to apply:** Every Hub release = commit, push, then `vercel deploy --prod`. Connector changes need CONNECTOR_VERSION in src/lib/claude-chat.ts and VERSION in public/organic-hub-connector.mjs bumped together.

**Pipeline data (2026-12-01):** the gitignored pipeline folders live only in the Desktop copy, so ~/Developer/organic-hub has symlinks to them: `data`, `Api_keys`, `public/media`, `.venv`, `models` → `~/Desktop/Organic Hub/...` (listed in .git/info/exclude). Run hub-handpicked / pipeline scripts from ~/Developer/organic-hub. If a symlink is missing (fresh clone), recreate it before running anything.
