---
name: no-heavy-workarounds
description: "Don't download models/install tools as a workaround without asking; say the limit and offer the simple path"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5f268a6f-c5cb-4025-80ca-b6d39ae3e9a5
  modified: 2026-11-17T22:52:49.029Z
---

Don't silently download big models or install tools to get around a limitation (e.g. transcribing a voice note). Say plainly what I can't do (I can't listen to audio) and ask before any heavy workaround.

**Why:** On 2026-11-17 I downloaded ~1.6 GB of Whisper models to transcribe a Nepali voice note; the operator got angry — expected it to be simple and wasn't asked.

**How to apply:** For audio, a local Whisper model (ggml-large-v3-q5_0) now exists in ~/.cache/whisper-models and handles Nepali → reuse it without re-downloading. For anything new and heavy, ask first. See [[operator-style]].
