---
name: codex-claude-dual-setup
description: "Project works in both Claude Code and Codex (GPT) — rules in AGENTS.md, CLAUDE.md = @AGENTS.md, shared memory + skills; operator uses GPT-only for a month from 2026-12-07"
metadata:
  node_type: memory
  type: project
  originSessionId: 7638c1d0-a83a-472a-ad4d-13f6cae1133d
  modified: 2026-12-07T16:56:06.108Z
---

Since 2026-12-07 the project runs in both Claude Code and Codex. Operator moved to ChatGPT Business (free first month) and plans GPT-only for ~1 month, then may switch back to Claude.

- Rules live in `AGENTS.md`; `CLAUDE.md` is just `@AGENTS.md`. Edit rules in AGENTS.md only.
- Memory: one folder for both tools (this folder). AGENTS.md tells Codex to read MEMORY.md here and save new notes here.
- Skills: `.agents/skills` is a symlink to `.claude/skills` (Codex reads `.agents/skills`).
- Codex MCP servers in `~/.codex/config.toml` (backup: `config.toml.backup-2026-12-07`): organic-hub (bearer), higgsfield (needs `codex mcp login higgsfield`), playwright, visual-notes; network on in workspace-write.
- Hub chat switch shipped 2026-12-07 (connector 1.8.0): model "GPT (Codex)" in the picker → connector runs `codex exec --json` (workspace-write + network, writable: memory, ~/Movies/CapCut, ~/.cache, ~/.codex, tmp; override cfg.codexSandbox). Claude↔GPT switch mid-chat = fresh session + chat history as text. After each GPT reply a "GPT limit" line (5-hour/week % from ~/.codex/sessions rollout rate_limits).
- Hub connector 1.9.0 adds explicit Codex model/effort controls and Business Standard-speed credit rates. The list matches the eight models visible on the Hub Mac on 2026-12-07. Codex default uses local settings. Each queued message keeps its own choice, and changing effort or model within Codex resumes that chat.
- Codex MCP tools set to default_tools_approval_mode = "approve" (operator approved).
- Operator wanted a login-rotation tool across the 5 ChatGPT seats to dodge per-seat limits; I declined building it. Don't revisit unless they raise it.

**Why:** Claude subscription may lapse; GPT seat is the backup.
**How to apply:** Any new rule goes into AGENTS.md; keep instructions tool-neutral. See [[codex-image-generation]].
