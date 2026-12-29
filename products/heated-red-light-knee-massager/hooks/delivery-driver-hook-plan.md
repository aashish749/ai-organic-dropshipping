# Delivery driver hook plan
Clip 1 of 1, same method as tile-installer A / gardener B / mechanic A / nurse B / pickleball A / grandma A (Hub clips 792, 795-799). ONE gen, no variants. Operator asked explicitly.
- Model: happy_wan 480p, 16 s, native audio, 9:16, ~16 cr, mode generate.
- Wan refuses start_image with reference media, so all image_references: IMAGE 1 = Hub img 2860 (delivery driver, FIRST FRAME), IMAGE 2 = Hub img 2895 (NEW device ref: dome plain WHITE unlit, blank panel, no logo, only a tiny red LED ring; Codex from competitor-product-clean.png), IMAGE 3 = Hub img 2894 (NEW supervisor face: older man, short grey hair, glasses, brown uniform jacket, clipboard; Codex). NOT the cream-sweater woman.
  video_reference = research/reels/hook-reference-motion.mp4 muted (480x854, 16.2 s).
- No new audio analysis; beats from research/reels/hook-reference-audio-analysis.md.
- Fixes: (1) white dome ref + "dome stays white, tiny red ring only" in prompt and negatives; (2) towel goes over the coworker's own shoulder, far from her feet; (3) line "Oh my gosh, what are you doing to her? Move over, I've got what she needs." ends by 10.5 s, supervisor enters at 8 s; (4) only the coworker holds the pin, driver hands on lap/door; (5) long ~2 s "Ohhh" from 14 s + chuckle, loud clean beep 13 s; (6) short sharp gasp, loud clack 5 s, loud "Ugh!" 6.8 s.
- Risks: salon/flag leaks from motion ref, supervisor face drift, glow over dome, towel handling, first frame only approximate.
- Prompt: hooks/delivery-driver-hook-prompt.txt
