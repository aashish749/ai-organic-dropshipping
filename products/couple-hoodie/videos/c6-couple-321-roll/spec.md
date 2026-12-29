# c6 Couple 3-2-1 behind the roll: spec (Hub video #667) · Mr. Editor 2026-12-27

From Mr. Director's blueprint (research/concepts.md #6) + body-bank.md Default Body A. Final = Hub finished 22, local couple-hoodie-c6-final-321.mp4 (12.79 s, 1080x1920, 24 fps).

## Shots (timeline s · clip in-out · what)
- 0.00-2.625 · 769 0-2.625 · roll across both faces, she counts "three (0.4) two (1.45) one (2.3)" (clip audio, +4 dB)
- 2.625-4.54 · 769 3.125-5.04 · JUMP CUT on the drop (skips the robe pop-in flaw 2.71-3.04): robe held open, HERS/HIS + NO PERSONAL SPACE, both laughing
- 4.54-6.29 · 765 5.0-6.75 · he pops into his hood, she laughs
- 6.29-7.09 · 767 3.75-4.55 · USB plug (click at 6.64)
- 7.09-8.29 · 765 7.8-9.0 · controller LEDs (light at 7.34, beep)
- 8.29-9.79 · 767 7.4-8.9 · NO PERSONAL SPACE + Stress Relief chest
- 9.79-10.79 · 767 10.0-11.0 · Mine pocket. CHANGED from 9.6-10.6: 767 shows the brunette couple's faces until ~9.9 (different cast), 10.0-11.0 is faceless
- 10.79-12.79 · 765 11.5-13.5 · popcorn, she leans in (ender)
Hard cuts only. Blueprint flow had A7 ender too; dropped (Body A per operator brief).

## Music
L-O-V-E – Nat King Cole (Hub 73, 30 s clean preview), from 0.38 s (strong hit) placed at 2.62 = the jump cut / "one" + roll drop. 0 dB. Fade out last 0.37 s.
Male "three, two, one" layer: not done (no clean male voice source; robotic TTS would sound fake). Her voice alone.

## SFX (finished file only; the Hub editor timeline can't hold SFX) · Epidemic Sound via Higgsfield
whoosh "Cloth, Flap, Flap, Blanket, Whoosh" peak ~2.55 (-6 dB) · fleece rustle 4.6-6.3 (+22 dB, quiet file) · USB plug-in 6.64 · button beep 7.34 · popcorn crunch 10.85 (+3 dB).

## Captions (format dont-let-see)
- 0-9.79 `Don't let your boyfriend who / "doesn't cuddle" see this...🙄😭` top centre y 12% (heads start at ~18%, 23% would cover faces), normal size
- 9.79-12.79 `Comment "CUDDLE" / if you need one! 🤣` same spot
- Sources: "Don't let a mechanic who works long shifts see this...🤣😭🧰" (dont-let-see, the "who ..." qualifier) + CTA from "Do NOT let your husband see this... 🤣 / Comment "TUSH" if you need one! 🤣".
  Blueprint said "Don't show this to..."; changed to "Don't let ... see this" because the proven source with a "who" clause uses that skeleton. 🤣→🙄 (eye-roll at "doesn't cuddle").
- Read out loud: a girlfriend warning other girlfriends; her "non-cuddler" is about to get trapped in a NO PERSONAL SPACE robe. On screen: the guy laughing inside it.

## Render recipe (this Mac: ffmpeg has no drawtext/subtitles/ass)
Captions = HTML → PNG with headless Chrome (TikTok Sans 800, 52 px, 5 px black stroke with paint-order, emoji in Apple Color Emoji with no stroke, 120 px side padding), overlaid with ffmpeg `overlay` enable=. Script: src/c6-final-build.sh, caption HTML in src/captions/.
