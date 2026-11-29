---
name: remotion-editing-trial
description: Remotion set up in editing/remotion/ on 2026-11-21 as a trial alternative to CapCut; renders must run outside the sandbox
metadata:
  node_type: memory
  type: project
  originSessionId: 7762ac8c-295f-4331-a013-f93bc86073f6
  modified: 2026-11-21T10:30:50.327Z
---

On 2026-11-21 the operator asked for a free editor Claude can drive. I set up Remotion in `editing/remotion/` and rendered a book-light test ad (`out/`). CapCut is still the official workflow until the operator says otherwise.

**Why:** the operator wants more automation; CapCut drafts are fragile, and our ffmpeg has no text/subtitle filters.
**How to apply:** Headless Chrome crashes when it runs from a path with spaces, so it was copied to `~/.cache/remotion-chrome` (set in `remotion.config.ts`). Renders need the Bash sandbox disabled. Clips get copied into `public/` (gitignored). See [[video-export-preview]] for the (preview) copy and [[hook-rules-file-pending]] for caption text.
