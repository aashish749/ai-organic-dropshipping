---
name: competitor-hook-used-as-is
description: When a competitor's hook already fits (e.g. older couple gasp), cut it cleanly at its natural pause and use it 1:1, no generation; our clips for the rest
metadata:
  type: feedback
---

Operator (2026-11-26, Bible light "i don't know what to buy her"): take the competitor's hook clip itself, cut cleanly where it pauses (scene change + audio dip, found at 1.7555s with ffmpeg scene/RMS), and put our existing product clips after it. No new generation, no changes to their hook. Their burned caption stays; we continue the same caption text at the same spot/size on our clips (builder caption opts x/y/size).

**Why:** a proven real hook beats an AI copy and costs nothing.
**How to apply:** in concept pitches, flag when the reference hook can be used as-is (no product in it). Find the cut with frames at 0.1s + audio RMS, not by eye. Related: [[concept-plan-format]], [[never-remove-captions-from-source]]
