// Book light test ad (10.5s). Same two-beat structure as the 9.5M-play @readgloow reel:
// satisfying film peel + "If you read..." caption, then a hard cut to the light turning on
// with "Thank me later" exactly on the music beat drop.
import React from 'react';
import {
  AbsoluteFill,
  Audio,
  OffthreadVideo,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {Caption} from './Caption';

const FPS = 30;
const s = (sec: number) => Math.round(sec * FPS);

// The timeline. "from"/"to" are seconds inside the source clip.
const SHOTS = [
  {file: 'hook-light-panel-held-over-bible-star-blanket-5s.mp4', from: 0, to: 5.0, zoom: [1.0, 1.04]}, // film peel, buttons, panel over Bible
  {file: 'body-hand-slides-light-onto-psalm-23-in-bed-glow-3s.mp4', from: 0, to: 3.0, zoom: [1.1, 1.0]}, // PAYOFF: light slides on, page glows
  {file: 'body-bible-reading-outdoors-then-night-psalm-philippians-10s.mp4', from: 5.5, to: 7.0, zoom: [1.0, 1.05]}, // colour modes on Philippians 4
  {file: 'body-bible-reading-outdoors-then-night-psalm-philippians-10s.mp4', from: 9.0, to: 10.0, zoom: [1.0, 1.04]}, // desk-lamp mode, closer
];

const CAPTIONS = [
  {from: 0, to: 5.0, lines: ['If you read your Bible', 'at night...📖']},
  {from: 5.0, to: 10.5, lines: ['Thank me later ✨🙏']},
];

// Music: the reel's beat drop is at 5.4s in the file, our payoff cut is at 5.0s,
// so start the song 0.4s in.
const MUSIC = {file: 'readgloow-cruel-summer-music-from-reel-11s.m4a', startAt: 0.4};

export const TOTAL_SECONDS = SHOTS.reduce((t, x) => t + (x.to - x.from), 0);

const Shot: React.FC<{file: string; from: number; to: number; zoom: number[]}> = ({file, from, to, zoom}) => {
  const frame = useCurrentFrame();
  const len = s(to - from);
  // Slow push-in / pull-out so every shot feels alive.
  const scale = interpolate(frame, [0, len], zoom, {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{transform: `scale(${scale})`}}>
      <OffthreadVideo
        src={staticFile(file)}
        startFrom={s(from)}
        endAt={s(to)}
        muted
        style={{width: '100%', height: '100%', objectFit: 'cover'}}
      />
    </AbsoluteFill>
  );
};

export const BookLightTestAd: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  let t = 0;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {SHOTS.map((shot, i) => {
        const start = t;
        t += shot.to - shot.from;
        return (
          <Sequence key={i} from={s(start)} durationInFrames={s(shot.to - shot.from)}>
            <Shot {...shot} />
          </Sequence>
        );
      })}

      {CAPTIONS.map((c, i) => (
        <Sequence key={i} from={s(c.from)} durationInFrames={s(c.to - c.from)}>
          <Caption lines={c.lines} />
        </Sequence>
      ))}

      <Audio
        src={staticFile(MUSIC.file)}
        startFrom={s(MUSIC.startAt)}
        volume={(f) => interpolate(f, [durationInFrames - 12, durationInFrames], [1, 0], {extrapolateLeft: 'clamp'})}
      />
    </AbsoluteFill>
  );
};
