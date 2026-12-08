---
name: drafts-viral-reels
description: "Hub Drafts hold viral reels per product idea (v5.19.0); operator wants \"pull top N viral videos → put in drafts\", no analysis/transcripts"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 21f92b6b-0b37-4bf2-a588-c1b358001350
  modified: 2026-11-30T07:20:50.667Z
---

When the operator asks to pull a niche's viral videos "into drafts", the reels go onto the product idea's Draft in the Hub (/drafts/<id>, ranked by plays). Pull them with Apify (hashtags + seller profiles), check the covers so only the right product niche is kept, download each video with its audio and cover, and attach them. Do NOT transcribe, make frame grids or write library.json entries for these unless asked.

**Why:** On 2026-11-30 the operator said: just pull the top 30, put them all in drafts, and they'll watch them to learn what works. They don't want the full upload pipeline for this.

**How to apply:** Add the idea first with `add_drafts` (it gives the draft id). Then attach the reels with the MCP tools `start_draft_upload` + `add_draft_videos`, or locally with `npx tsx scripts/add-draft-videos.mts <draftId> <manifest.json>` from ~/Developer/organic-hub. Give each reel a one-line note (hook text + what happens). Related: [[research-meta-only]]

**Drafts = anything (2026-12-01):** Drafts aren't only products. The page holds ANYTHING the operator asks me to look for (products, videos, ideas…), so whenever they say "look for xyz and put it there", add each find with `add_drafts`. Thumbs-down = not interested; the card is hidden right away.
