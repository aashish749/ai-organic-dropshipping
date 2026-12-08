---
name: dreamina-cli
description: Dreamina (CapCut) CLI at ~/.local/bin/dreamina-canvas, signed in; how to make an image and what it cost (GPT Image 2.6 2K high = 30 Dreamina credits)
metadata:
  type: reference
---

Operator calls it "Dreamina CLI" (dictation: "dremia cli"). Binary: `~/.local/bin/dreamina-canvas` (v1.4.0), OAuth login in keyring, canvas "Claude test" is current. Account: standard VIP until 2027-01-02, 1,406 credits left on 2026-12-05.

Image flow (tested 2026-12-05, Hub img 435):
1. `node create image --node-id node_<10 lowercase base32 chars> --title ... --mode t2i|i2i --model dreamina_gpt_image_2_6_sunburst --ratio 9:16 --resolution 2K --quality high --prompt "..."` (i2i refs via `--ref res:<id>` after `resource upload`)
2. `node quote --node-id <id>` → maxCredits
3. `node run --node-id <id> --yes --non-interactive` → submitId
4. `operation wait <submitId>` → resourceId; `resource download <resourceId> -o file.png`
5. Charged credits: `node show` → creditsAmount; balance: `auth account`.

Price seen: GPT Image 2.6 Sunburst 2K high = 30 Dreamina credits (Higgsfield same model = 2 credits). Output 1440x2560. Also has Nano Banana Pro/2.1, Seedream 4.5–5.5, video models. Not the default image tool; Codex stays first ([[codex-image-generation]]). Related: [[credit-tracking]]

Video: has Wan 3.0 (`wan_3.0`) + Wan 3.0 Prime (`wan_3.0_prime`): 720P/1080P only (no 480p), 4–15s, modes t2v / first_last_frame (1 or 2 images) / m2v (up to 10 images, 5 videos, 5 audio). Quotes 2026-12-05, 9:16 5s: Wan 3.0 720P = 95, 1080P = 235; Prime 720P = 175, 1080P = 350 Dreamina credits. Node IDs use Crockford base32 (0-9 + a-z minus i,l,o,u). Delete = `node delete confirm` → token → `node delete --delete-token --update-id`.
Ref-video quotes 2026-12-05 (Wan 3.0, 9:16, 5s, 3s ref clip): Dreamina 720P no ref 95 / with video ref 152; 480P silently becomes 1080P (235 / 376). Higgsfield wan3_0 (no audio): 480p 3.75 / with ref 7.5; 720p 7.5 / with ref 15 → Higgsfield is far cheaper.
Gemini Omni Flash on Dreamina = only `gemini_omni_1.1_flash` (no 1.2 as of 2026-12-05), text-only (no image/video refs), 4–10s. 9:16 5s: 360P 40, 720p 125, 1080p 190, 4k 375 (10s = double).
Dreamina Seedance-backup quotes 2026-12-05 (9:16, 4s, start image / video ref+image): Seedance 2.5 720p 148/259, 480p 68; Seedance 2.5 Flash 720p 68/119, 480p ref 56; Wan 3.0 720P 76/133; Wan Prime 140/245; HappyHorse 1.1 720P 76 (images only); Grok 1.5 Lite 720P 32 (images only). ALL Dreamina video models min 4s (Seedance too) → trim in CapCut. Only Seedance + Wan take video refs.
Re-checked 2026-12-07: price is linear per second. Wan 3.0 720P 19/s, 1080P 47/s; Prime 720P 35/s, 1080P 70/s (15s Wan 720P = 285). Quote without generating: create node, `node edit video ...` per setting (create again = conflict), `node quote`; delete needs the same --update-id on confirm + delete, token field = deleteConfirmationToken.
