---
name: codex-9x16-format
description: "Codex images come out square-ish when refs are square; always start the prompt with a FORMAT line asking for tall vertical 9:16 (gives ~887x1774)"
metadata:
  type: feedback
---

2026-12-08 wood slice batch: 68 hand-held slice images came out ~1200x1300 (near square, likely because the master slice ref img 686 is square). Operator: "did you generate square or 4:5 instead of 9:16? redo them".

**Why:** videos are 9:16; square frames can't fill the screen.
**How to apply:** every Codex image prompt for video use starts with "FORMAT: tall vertical 9:16 phone photo (portrait orientation, much taller than wide, like a full-screen iPhone photo). NOT square, NOT 4:5." Output ~887x1774 (1:2, crops to 9:16). Check dims with sips before showing. When a hand holds the product, say how much of the frame WIDTH it fills ("~65%, room visible left and right") or it fills edge to edge. Related: [[codex-image-generation]], [[iphone-look-always]].
