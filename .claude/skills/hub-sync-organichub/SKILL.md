---
name: hub-sync-organichub
description: Use when asked to scrape / sync / pull the new videos from Organic Hub (organichub.us) into our Library. Admin's Mac only — needs the Organic Hub repo.
---

# Sync new organichub.us videos into our Library

1. Needs the Organic Hub repo (`~/Developer/organic-hub`). If it isn't there, stop: it runs on the admin's Mac only.
2. Needs the **organic hub** claude.ai connector signed in (`search_concepts`). If it asks to sign in again, stop and
   tell the owner to reconnect it; whatever was found is already saved.
3. Follow `~/Developer/organic-hub/docs/organichub-sync.md` step by step: find new cards with
   `scripts/pipeline/sync-list.py` → scrape-all → process-all → export-context → analysis → new mother texts →
   load-db → embed → upload-media-to-blob. Run commands from that repo.
4. Report what was added, what failed (with the reason) and any gap left.
