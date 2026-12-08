---
name: topaz-cli-upscale
description: Working Topaz Video CLI command to upscale 480p clips to 1080x1920 with Proteus (tested 2026-11-17)
metadata:
  node_type: memory
  type: reference
  originSessionId: 64f321c3-7d9f-49df-97ce-c30ab9e90d83
  modified: 2026-11-17T14:27:51.839Z
---

Operator owns Topaz Video (app at `/Applications/Topaz Video.app`, permanent license). Upscale via its bundled ffmpeg, no GUI needed. Tested 2026-11-17: 5s 480x854 clip → 1080x1920 in ~13s, clearly sharper.

```
APP="/Applications/Topaz Video.app/Contents"
export TVAI_MODEL_DIR="$APP/Resources/models" TVAI_MODEL_DATA_DIR="$APP/Resources/models"
"$APP/MacOS/ffmpeg" -hide_banner -nostdin -y -i IN.mp4 -filter_complex "tvai_up=model=prob-4:scale=0:w=1080:h=1920:preblur=0:noise=0:details=0:halo=0:blur=0:compression=0:estimate=8:device=-2:vram=1:instances=1,scale=w=1080:h=1920:flags=lanczos,format=yuv420p" -c:v h264_videotoolbox -b:v 14M -profile:v high -c:a copy -movflags +faststart OUT.mp4
```

- Clips are vertical → 1080x1920 (not 1920x1080). For landscape sources swap w/h.
- Topaz's ffmpeg has no libopus; make the preview copy ([[video-export-preview]]) with Homebrew `/opt/homebrew/bin/ffmpeg -c:v copy -c:a libopus`.

## "Iris setting" (ONLY when the operator asks for it)
Default stays Proteus above. When the operator says "use the Iris setting" / "the denoise setting" / "the clip 127 setting", swap the tvai_up part for:
`tvai_up=model=iris-3:scale=0:w=1080:h=1920:preblur=0:noise=0.4:details=0:halo=0:blur=0:compression=0.4:estimate=8:device=-2:vram=1:instances=1`
- Tested 2026-12-01 on clip 121 (grainy first second from a Seedance start frame): Proteus noise 0 = blotchy grain, Proteus noise 0.7 = too blurry, Iris noise 0.4 = clean + sharp. Result = Hub clip 127. Operator: "better than the original, not amazing".
- In zsh write `${1}` not `$1:` inside filter strings (`$1:s...` is a zsh modifier and breaks the args).
