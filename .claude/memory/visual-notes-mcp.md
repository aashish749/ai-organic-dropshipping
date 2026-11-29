---
name: visual-notes-mcp
description: "Operator's notes live in their own Brave extension (Visual Tabbed Notes Pro); read them via the visual-notes MCP"
metadata:
  node_type: memory
  type: reference
  originSessionId: 5f268a6f-c5cb-4025-80ca-b6d39ae3e9a5
  modified: 2026-11-17T22:22:45.283Z
---

Operator keeps research notes (hooks, ad books, founders, an "Ai organic dropshipping" note in the Work workspace) in their self-built extension "Visual Tabbed Notes Pro" (~/Desktop/notes chrome ext 2.0), loaded in **Brave**, not Chrome.

Read-only MCP server at ~/Desktop/notes-mcp/server.js, registered as `visual-notes` in the project .mcp.json. Tools: list_notes, search_notes, read_note. It snapshots Brave's Local Extension Settings LevelDB (ext id mhmolnlpnamldnhcdnipbckhbahilihi, key tabbedRichNotesData). The README's MongoDB sync server is not used/running.
