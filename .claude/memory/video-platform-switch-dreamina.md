---
name: video-platform-switch-dreamina
description: Operator plans to drop Higgsfield and move video gens to CapCut Dreamina from January 2027 (decided 2026-12-07 after Seedance bitrate test)
metadata:
  type: project
---

2026-12-07: after the kiss-clip test (Higgsfield Seedance 480p standard 0.87 Mbps / high 3.0 Mbps vs Dreamina Seedance 2.5 480p 7.1 Mbps, clips 351/355/356) the operator decided to stop using Higgsfield from next month (January 2027) and switch to Dreamina.

**Why:** Dreamina Seedance output is far sharper; operator believes Higgsfield compresses on purpose to push 720p.
**How to apply:** until the switch, Higgsfield Seedance always with bitrate_mode "high" ([[seedance-480p-low-bitrate]]). Before/at the switch, check Dreamina cost per clip (Seedance 480p 5s = 85 Dreamina credits; Dreamina Wan 3.0 has no 480p, 720P 5s = 95) against the plan price, and move the gen flow to the Dreamina CLI ([[dreamina-cli]]). Credit logging ([[credit-tracking]]) is Higgsfield-only today; Dreamina spends need a home in the Hub.
