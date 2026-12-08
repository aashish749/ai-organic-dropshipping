---
name: editor-clip-sort-default
description: Editor Assets panel must open sorted by clip number, highest first, EVERY time (not remembered); operator had to ask 3 times
metadata:
  type: feedback
---

Editor (organic-hub-editor) Assets panel: default sort = "Clip number" (parsed from "clip N" in the name), highest first, on every open. The sort choice is intentionally NOT persisted (assets-panel-store partialize keeps only view mode).

**Why:** first fix (v1 migrate + persisted sort) failed: once the operator clicked Duration it stuck forever, so they thought it was never done. They asked 3 times.
**How to apply:** never re-add persistence of mediaSortBy/mediaSortOrder; when the operator says "by default", check whether a saved user setting can override the default.
