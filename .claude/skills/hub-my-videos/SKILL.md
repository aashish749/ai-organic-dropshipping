---
name: hub-my-videos
description: Use when someone asks what to make today, "my videos", "what's next", or wants the brief for a video number (#168). Reads their queue and briefs from the Organic Hub.
---

# What should I make? (Organic Hub)

1. `organic-hub` → `list_videos` (who: "me"). This is every video not posted yet, assigned to this person or to nobody, in list order per product (no days any more). Status steps: planned = idea, hook, body, ready = ready to edit, made = edited, posted.
   If they ask about everyone, use who: "all". For one product, pass `product`.
2. For each video that isn't edited or posted yet, call `get_video` and read: the concept (and its `type`),
   the description, the brief (Markdown, with `> Hook:` lines), and `watch_original` (a link to the original video, valid ~2 hours).
3. Answer as a short to-do list, most overdue first:
   `#168 · Bible book light · 3-2-1 countdown — <description>. Hooks: … Brief: <2–3 line summary>`
4. Offer, don't do unasked:
   - "Take #170" → `update_video` (assign: "me")
   - "#168 is edited" / "made" (said by the human, after watching it) → `update_video` (status: "made"). Never set "made" because an AI finished an edit: it stays "ready" until a human checks it; hook done → "body"; all clips done → "ready"
   - download the original to `products/<product>/inspiration/` to study it (follow CLAUDE.md naming + frame grid + library.json).

If the `organic-hub` tools are missing, tell them: Hub → avatar menu → **Connect Claude Code**, paste the command, restart Claude Code.
