---
name: hub-delete-media-tool
description: "Hub MCP has delete_media (img/clip, up to 100 ids) since 2026-12-08; images still referenced get hidden, clips used in videos skipped unless force"
metadata:
  type: project
---

Operator asked 2026-12-08 for an MCP delete tool. Built `delete_media` (kind image|clip, ids[], force?) in ~/Developer/organic-hub/src/app/api/mcp/route.ts; shared logic in src/lib/media-delete.ts (the Hub's Delete buttons use the same functions). Commit 8f89911, deployed.

**Why:** before this I had to delete Hub images straight in the DB + blob store.
**How to apply:** only delete what the operator asks for, or my own rejected/duplicate uploads. Images referenced by another clip/image are only hidden (file kept). Related: [[hub-clips-source-of-truth]], [[hub-media-references]].
