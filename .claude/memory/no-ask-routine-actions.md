---
name: no-ask-routine-actions
description: Never ask before deploying the Hub or other low-risk routine steps — just do them and report
metadata:
  node_type: memory
  type: feedback
  originSessionId: d1af0c6d-3ded-4d10-bf72-d1e36f355fc9
  modified: 2026-11-25T09:35:46.953Z
---

Deploy the Hub (`vercel deploy --prod --yes`), commit/push my own Hub changes, run checks, and read the DB without asking first. Finish the change all the way through to live, then say it's done.

**Why:** On 2026-11-25 the operator was angry after I made a Hub change and then stopped to ask about deploying. Having to say "deploy" every time wears them out.
**How to apply:** Any Hub UI/code change the operator asked for = edit → typecheck → commit → push → deploy → confirm with `vercel ls`, all in one go. Ask first only for things that are hard to undo or cost money (deleting data, destructive migrations, Higgsfield gens nobody asked for). If the auto-mode classifier blocks one of these, tell them it was the permission system, not me asking. See [[hub-deploy-vercel-cli]], [[operator-style]].
