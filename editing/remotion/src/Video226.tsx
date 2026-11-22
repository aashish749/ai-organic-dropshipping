// Hub video #226 · Book light for bible readers · "Competitor's copy" of @readgloow
// (instagram.com/reel/DSKtnhUAJ5t, 9.5M plays).
// Brief: same two-caption structure, hook text becomes "if you read bible..." with emojis,
// swap the captioned first 5.5s of the body clip for the clean hook clip, trending song.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig} from 'remotion';
import {Caption} from './Caption';

const FPS = 30;
const s = (sec: number) => Math.round(sec * FPS);

// Both clips upscaled 480p/720p -> 1080x1920 with Topaz Proteus.
const SHOTS = [
  // Hub clip 5: film peel, button press, panel over the closed Bible. No caption burned in.
  {file: 'hook-light-panel-held-over-bible-star-blanket-5s-topaz-1080p.mp4', from: 0, to: 5.0},
  // Hub clip 9 from 5.5s: its old "If you read books" caption ends at 5.5s.
  // Whip/flash, light on (~5.9s), brightness + colour modes, novel page close-up (kept, operator's call).
  {file: 'body-panel-over-bible-then-lit-page-closeups-star-blanket-11s-topaz-1080p.mp4', from: 5.5, to: 11.0},
];

export const VIDEO_226_SECONDS = SHOTS.reduce((t, x) => t + (x.to - x.from), 0);

const CAPTIONS = [
  {from: 0, to: 5.0, lines: ['if you read bible...📖🥹']},
  {from: 5.0, to: VIDEO_226_SECONDS, lines: ['Thank me later ✨📖']},
];

// Cruel Summer, as on the competitor reel. Beat drop at 5.4s in the file = light turning on.
const MUSIC = {file: 'readgloow-cruel-summer-music-from-reel-11s.m4a', startAt: 0};

export const Video226: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  let t = 0;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {SHOTS.map((shot, i) => {
        const start = t;
        t += shot.to - shot.from;
        return (
          <Sequence key={i} from={s(start)} durationInFrames={s(shot.to - shot.from)}>
            <OffthreadVideo
              src={staticFile(shot.file)}
              startFrom={s(shot.from)}
              endAt={s(shot.to)}
              muted
              style={{width: '100%', height: '100%', objectFit: 'cover'}}
            />
          </Sequence>
        );
      })}
      {CAPTIONS.map((c, i) => (
        <Sequence key={i} from={s(c.from)} durationInFrames={s(c.to - c.from)}>
          <Caption lines={c.lines} pop={false} />
        </Sequence>
      ))}
      <Audio
        src={staticFile(MUSIC.file)}
        startFrom={s(MUSIC.startAt)}
        volume={(f) => interpolate(f, [durationInFrames - 9, durationInFrames], [1, 0], {extrapolateLeft: 'clamp'})}
      />
    </AbsoluteFill>
  );
};
