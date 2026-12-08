---
name: voice-model-names
description: "Operator dictates with Gemini voice; \"Alibaba 3.0\" = Wan 3.0, \"Claude 3.5\"/\"Sedans 2.5\" = Seedance 2.5, \"Genjitsu\"/\"higgsfeed\" = Higgsfield Genjutsu"
metadata:
  node_type: memory
  type: user
  originSessionId: cef80497-8baa-4222-8a23-a17afcc278b3
  modified: 2026-11-28T20:48:01.061Z
---

The operator dictates via Gemini voice recorder, which mangles model names (operator said so 2026-11-28):
- "Alibaba 3.0" / "1.3.0" = **Wan 3.0** (`wan3_0`)
- "Sedans 2.5" / "Claude 3.5" / "SDXL 2.5 (Poetic Mix)" (in a model context) = **Seedance 2.5** (`seedance_2_5`, omni_reference)
- "Genjitsu", "higgsfeed genjitsu" = Higgsfield Genjutsu

**How to apply:** map these silently; only ask if a name could match two models. Related: [[higgsfield-gen-rules]]

- 2026-11-30: "Wan"/"Alibaba" + any version number (2.0, 2.1, "1") by voice = Wan 3.0 (`wan3_0`). There is no Wan 2.1 on Higgsfield.
- 2026-12-02: added a VOCAB glossary to the Hub mic prompt (organic-hub `src/lib/ai/transcribe.ts`) so Gemini writes Higgsfield ("x field"), Seedance 2.5 ("sedans"), Wan 3.0 ("1 3.0"), Genjutsu correctly. New misheard names → add them to VOCAB there.

2026-12-07: dictation turned "Wan 3.0" into "Wan 1.0"; the operator never says Wan 1.0. Any "Wan" + number = Wan 3.0 (`wan3_0`). Don't correct them on it, just use Wan 3.0.
