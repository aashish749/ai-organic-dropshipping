---
name: gpt-two-accounts
description: "Hub chat fails over between 2 ChatGPT (v5.49.0) and 2 Google/Antigravity accounts (v5.50.0, connector 1.12.0); usage gauge → AI accounts; up to 6 per provider with + Add account (v5.51.0, connector 1.13.0)"
metadata:
  node_type: memory
  type: project
  originSessionId: 24302222-c9d1-4057-8ce9-a27e5f838a5d
  modified: 2026-12-08T19:58:02.962Z
---

Shipped 2026-12-08 (Hub v5.49.0, connector 1.11.0): GPT chats use account 1 (~/.codex) or account 2 (CODEX_HOME = ~/.organic-hub/accounts/codex-2, config/skills symlinked). On a usage-limit error the reply restarts on the other account with chat history (op "history"); full account parked until reset (~/.organic-hub/accounts.json). UI: usage gauge → AI accounts (Sign in / Sign out, both engines, any model). CLI: `gpt-login 2`, `accounts`.

Google (v5.50.0, operator approved the Keychain swap): agy has ONE login per Mac user (Keychain service "gemini" acct "antigravity" + ~/.gemini/google_accounts.json). Connector saves each account in its own Keychain entries (service organic-hub-connector, acct google-account-N) and swaps them only when no agy job runs; sign-in = `google-login N` in a Terminal window (opened from the Hub). Tested only with fake keychain; first real sign-in may show a macOS "Always Allow" prompt. I (Claude) am blocked by auto mode from reading that Keychain item directly — don't try.

**Why:** operator has 2 ChatGPT Plus + 2 Gemini Pro and wants no downtime at limits.
**How to apply:** real Hub repo is ~/Developer/organic-hub (the ~/Desktop/Organic Hub copy is stale v5.7.1). See [[hub-deploy-vercel-cli]], [[codex-claude-dual-setup]].

v5.52.0 / connector 1.14.0: on a switch the SAME conversation continues (tested for real 2026-12-08: an account-1 Codex rollout copied into codex-2/sessions resumed with full memory incl. tool output). Codex = copy rollout file; Antigravity = conversations are local, only the login swaps, resume same id. Text history (100 msgs / 80k chars) only as fallback.
