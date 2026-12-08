---
name: watch-video-before-captions
description: Always WATCH the video (frame grid of every clip at its timeline position + audio) BEFORE suggesting any caption/text hook; never pitch from timeline text alone
metadata:
  node_type: memory
  type: feedback
  originSessionId: 765a8ad1-8db7-459e-80f4-42e13a93e46d
  modified: 2026-12-06T17:45:36.396Z
---

Before pitching ANY caption or text hook for a video, watch it first: get_timeline → get_media for each clip used → frame grid + whisper → match what's on screen to each caption slot's start/end. Only then pitch. Say in the pitch what's on screen during each slot.

**Why:** 2026-12-06 I pitched new hooks for #309/#349/#371/#354 from timeline text only; one idea ("Husband: turn off the light") didn't match the footage at all. Operator: "first always look at the video and then only tell me the caption."

**How to apply:** finished exports usually aren't on the Hub (finished_files empty), so watch the source clips at the timeline in/out points. Related: [[text-hooks-from-structures]], [[captions-in-description]].
