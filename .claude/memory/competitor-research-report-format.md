---
name: competitor-research-report-format
description: Competitor research = 2-page data-only PDF from ORGANIC Instagram (top 10 by views + IG links, countries, angles by views, AliExpress Choice check, pricing, similar products); template + team prompt in workflow/
metadata:
  type: feedback
---
Competitor research = short PDF, data only, no AI-slop prose. Layout (crystal ball, 2026-12-04): KPI row, 3-bullet bottom line, top 10 organic sellers ranked by reel views (Instagram @handle + link is the MOST important column, plus followers, country, views, best reel, angle, price, store), competition by country (sellers + views, say where none was found), angles (sellers / reels / views / 1M+ reels / verdict), AliExpress Choice check (exact product Choice yes/no, best 2 suppliers, which similar items ARE Choice), pricing + max 5 moves, similar products to copy.
Template: workflow/competitor-research-template.html. Team prompt: workflow/competitor-research-prompt.md.
Skip: customer complaints, shape comparison, Etsy/Amazon numbers.

**Why:** the operator decides from data and wants it easy to read. The first version used the Ad Library and was rejected (see [[research-meta-only]]).
**How to apply:** use Apify instagram-hashtag-scraper, then instagram-reel-scraper (latest ~24 per seller), then instagram-profile-scraper. Free keys run out fast, so check `/users/me/limits` and spread runs across keys 3–5. Verify every seller's product on a thumbnail sheet. AliExpress Choice filter = `&selectedSwitches=filterCode%3Achoice_atm`. Store prices: `/products.json` in the Playwright browser (curl is blocked).
