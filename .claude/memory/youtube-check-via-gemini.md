---
name: youtube-check-via-gemini
description: YouTube links → Gemini watches them directly (never Apify download); OpenRouter google/gemini-3.8-flash video_url works when Google API is 503
metadata:
  type: feedback
---

When the operator sends a YouTube video to check, have Gemini watch the URL directly. Don't download or scrape it through Apify.

**Why:** operator (2026-12-08): Apify downloads waste time; Gemini can read YouTube links itself.
**How to apply:** OpenRouter (key `sk-or-v1-…` in `api-keys`), model `google/gemini-3.8-flash`, message content `{"type":"video_url","video_url":{"url":"<youtube url>"}}` + question. Worked 2026-12-08. The direct Google API (`GOOGLE_AI_KEY` in organic-hub/.env.local, `file_data.file_uri`) returned 503 "high demand" on every model that day, so use OpenRouter first or as the fallback.
