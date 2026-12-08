---
name: hub-handpicked
description: Use when asked to process Hand picked videos (links the team pasted into the Library). Admin's Mac only — needs the Organic Hub repo.
---

# Process Hand picked

1. `organic-hub` → `handpicked` (no arguments) to see what's queued. If nothing is queued, say so and stop.
2. This runs on the admin's Mac only, in the Organic Hub repo (`~/Developer/organic-hub`). If that folder isn't there, stop
   and say it has to be done on the admin's computer.
3. Follow `~/Developer/organic-hub/docs/handpicked.md` step by step (queue → scrape-all → process-all → export-context →
   analysis per docs/analysis-instructions.md → load-db → embed → upload-media-to-blob → finish). Run commands from that repo.
4. Report what was added, and anything that failed (with the reason).
