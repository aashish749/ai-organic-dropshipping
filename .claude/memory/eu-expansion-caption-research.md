---
name: eu-expansion-caption-research
description: "EU (DE/FR/IT) expansion idea — same videos, translated captions; research result Dec 2026: translate captions, keep English music"
metadata:
  node_type: memory
  type: project
  originSessionId: d6838087-b3c5-4302-8416-0a0410e3610a
  modified: 2026-12-02T01:29:57.644Z
---

Operator's idea (2026-12-01): reuse the ~15 US videos/day for Germany, France, Italy (later Spain) by only translating the captions → 15×4 = 60 videos/day.

Research done 2026-12-02, report in `~/Desktop/eu-caption-research/report.md` (1,200 Meta Ad Library ads with EU age data + 421 IG reels, Apify + Gemini via OpenRouter):
- Captions: ~90% local language in product ads; English gets only 3–8% of views even for 18–24 → translate captions; age gap small (3–5 pts).
- Music: local-language songs almost never used (0–2%); instrumental 72–80%, English songs the rest → keep English trending music.
- Spoken English lines should be cut or moved into the local caption.

**Why:** decides whether the 4x multiplier is just caption work.
**How to apply:** when making EU versions, translate every caption, keep the music, separate account per country. The OpenRouter key is in `api-keys` (from the Hub's Vercel env); Gemini 2.5 Flash is retired on OpenRouter, so use `google/gemini-3.8-flash` for audio.
