# Rules

- **Root layout:** `products/` (per product), `editing/` (`capcut/`, `remotion/`), `workflow/` (plans + rules: `step-2-concepts.md`, `universal-prompt.md`, `hook-rules.md`), `CLAUDE.md`, `api-keys`. Tool folders (.playwright-mcp, .claude, .vscode, .mcp.json) stay in root but are hidden in VS Code.
- **Folder layout (keep it this simple, don't add folders unasked):**
  ```
  products/<product>/
    product.md        notes on the product
    library.json      ONE file describing every video below. Read this first; don't re-watch videos.
    assets/hooks/     our hook clips
    assets/body/      our body clips
    assets/cta/       our CTA clips
    assets/images/    product + reference photos
    inspiration/      competitor reels for this product
    .frames/          hidden: one frame-grid image per video (operator doesn't need to see these)
  ```
- **Every new video (ours or competitor) gets processed right away:**
  1. Frame grid → `.frames/<video-name>--every-<N>s.jpg`. Interval: 0.5s for clips up to ~15s, then wider so the grid stays ~30 frames (`N = max(0.5, duration/30)` rounded to 0.5). One image per video, never loose frame files. Homebrew ffmpeg has no drawtext, so the interval goes in the file name instead of on the frames.
  2. Audio: check the level, and transcribe with `whisper-cli` + `~/.cache/whisper-models/ggml-large-v3-turbo-q5_0.bin`. Single words like "you" / "Oh" on quiet audio are Whisper hallucinations = no speech.
  3. Add an entry to `library.json`: file, frames, (generated clips: the exact `prompt` + `references` list of every image/video given to the model), role (hook/body/cta/inspiration), source, duration, resolution, setting, people, camera, on-screen captions (exact text + timing), audio, product look, shot-by-shot list with timestamps, edit notes (cut points, reusable bits). Competitor entries also get account, URL and plays.
- **Competitor link given → pull it myself:** use Apify (`apify~instagram-scraper`, `directUrls`; key = FIRST `apify_api_…` in `api-keys`, second is a backup) to get plays, likes, comments, post date, caption, music, and the original video WITH audio (operator's own downloads are often trimmed/muted). Save to `inspiration/` named `<account>-<views>-<what-happens>-<length>.mp4`, then do the frame grid + library entry, including stats and `why_it_works`.
- **Apify credential checks:** Whenever Apify credentials are added, validate every configured Apify key individually with the read-only authenticated endpoint `GET /v2/users/me`. Report each result by entry number, including the HTTP status and exact provider error type and message, or the transport error if no HTTP response arrived. Keep secrets out of logs and replies. If the primary and backup fail, use a validated key for the requested job. Report job errors separately from authentication.
- **Instagram download recovery:** If the primary Apify credential is invalid, try the configured backup. If the media download fails, use the public Reel permalink in Playwright for visual inspection and continue any research it supports. Confirm the account and shortcode before using frames. If the shared browser profile is busy, wait about 60 seconds and retry up to ten times. Track any missing original or audio separately from completed research. Describe DNS, certificate, authentication and approval-delivery errors accurately. Attribute a denial to the operator only when the tool explicitly reports their decision.
- **CapCut drafts:** follow `editing/capcut/caption-style-rules.md` for every caption (TikTok look, 1–2 lines, never off-frame). Build drafts with `editing/capcut/build-capcut-drafts.py`.
- **Editing happens in CapCut, done by the operator.** I don't cut/assemble final videos with ffmpeg unless asked. ffmpeg is only for analysis (frame grids, audio checks) and the Topaz upscale.
- **Upload before upscaling:** Upload every generated clip to the Hub at its original resolution as soon as it finishes. Then try Topaz and verify the 1080p dimensions, duration and audio before replacing the file in place under the same clip number. If Topaz fails, the original stays available on the Hub.
- **Descriptive file names, always.** Every file I save gets a name that tells what's inside without opening it (e.g. `holy-bible-with-white-light-bookstore.jpg`, not `photo-3.jpg`). Lowercase, words joined with dashes.

- **Just do it, don't ask:** routine, easy-to-undo steps get done without asking: Hub deploys (`vercel deploy --prod --yes` from `~/Developer/organic-hub`), commits + pushes of my own Hub changes, typecheck/lint/build, reading the DB, small UI tweaks the operator asked for. Ask first only for things that are hard to undo or cost money (deleting data/files, DB migrations that drop things, Higgsfield generations nobody asked for).

# Organic Hub (the team site)

- The Hub is where the team's work lives: products, concepts, briefs, today's videos (who makes what), clips, finished videos, chat.
  Use the `organic-hub` MCP tools for it, acting as the person who's signed in (`whoami`).
- If the `organic-hub` tools aren't there: Hub → avatar menu → **Connect Claude Code** → paste the command → restart Claude Code.
- Skills for the common jobs: `hub-my-videos` (what to make), `hub-upload-clips`, `hub-post-video` (#number + link),
  `hub-new-product`, `hub-brief`, `hub-performance` (links + views of posted videos, notes on what's in each, "what's working" reads), `hub-handpicked` (admin's Mac only), `hub-upscale-clips` (admin's Mac only: Topaz-upscales the clips tagged "Not upscaled" and swaps the file in place, same clip number).
- `products/<product>/product.md` keeps the Hub product id so folder and Hub stay matched.
- Big files (clips, finals) go to the Hub; this folder is for working files. Never commit videos to git.
- **Image model, always:** Codex first: `workflow/codex-image.sh <out.png> "<prompt>" [ref images...]` (Codex CLI on the ChatGPT Plus login, built-in GPT Image, ~940x1670 portrait, ~45s, free = Plus quota). Several images → run several at once in the background, then `wait`. If Codex fails (out of credits, usage limit, not logged in, error) → STOP and tell the operator right away (they can switch to another ChatGPT account). NEVER fall back to paid Higgsfield on my own; only when the operator says so: Higgsfield GPT Image 2.6 Sunburst (`gpt_image_2_6`), `resolution: 2k`, `quality: high`. No other model unless the operator says so. Hub upload `model` = `codex gpt-image (chatgpt plus)` or `gpt_image_2_6`. Codex images use no Higgsfield credits → no `log_credits` for them.
- **Generated images:** EVERY image I generate (start/end frames, packaging, references, anything) goes to the product's **Images** section in the Hub right away, without being asked
  (`start_upload` / `finish_upload` with kind `image`): the ORIGINAL full-quality file, `video_id` = the #number it's for,
  the exact prompt and model (no video number? leave `video_id` out). Skip rejected variants. File names start with the video number when there is one: `228-start-frame-<what>.png`.
- Product photos: `get_product` returns the Details-page photos as full-quality links.
- **Credits, always:** right after submitting ANY Higgsfield job (image, clip, audio, Genjutsu), call `log_credits` (job_id, model, kind, credits, seconds, resolution, product, video_id). When a result gets thrown away or redone, re-log it with status `rejected`. After a round of generations, run `sync_higgsfield` with Higgsfield's `transactions` (new rows) + `balance`. The team sees it all on the Hub's Credits page.
- **Exports folder:** `~/Movies/CapCut/` (CapCut default; a re-export of the same name gets `(1)` added)

# Memory (Claude Code and Codex share it)

- One memory folder for both tools: `~/.claude/projects/<project path, every / replaced by ->/memory/`
  (on the admin Mac: `~/.claude/projects/-Users-aashischalise-Desktop-Ai-organic-dropshipping/memory/`). `MEMORY.md` = the index.
- Claude Code loads it by itself. **Codex:** at the start of every session read `MEMORY.md` there, then open the notes that matter for the task.
  When the operator teaches something new, save it there in the same format (one fact per file + one line in `MEMORY.md`). Never in Codex's own memory.
- Skills live in `.claude/skills/`; `.agents/skills` points to the same folder so Codex sees them too. Edit them in one place only.

# First time on a new computer

On the first chat in a fresh clone, copy every file from `.claude/memory/` into the memory folder above (create it if missing; keep `MEMORY.md` as the index). After that, each computer keeps its own memory; nothing is synced back.
