// Hub video #235 · Dog mask · "Wearing it in public"
// Structure from the bare-feet slippers reel (instagram.com/reel/DeT1S7IOwWV, 28M):
// put it on (POV) -> 3 public places, a stranger losing it in each.
// Clips: AI (Wan 3.0 480p) upscaled to 1080x1920 with Topaz Proteus. Hub clips 23-27.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig} from 'remotion';
import {Caption} from './Caption';

const FPS = 30;
const s = (sec: number) => Math.round(sec * FPS);

const SHOTS = [
  // 0.0-2.5s: POV, hands slip the mask on, dog looks up (V2 0.0-2.5s)
  {file: '235-clip1-pov-mask-goes-on-dog-hallway-1080p.mp4', from: 0, to: 2.5},
  // 2.5-4.0s: wide coffee shop line, dog at the owner's feet (V2 3.0-3.5s)
  {file: '235-clip2-coffee-shop-line-dog-in-mask-wide-1080p.mp4', from: 0.3, to: 1.8},
  // 4.0-6.5s: old lady stares, double take, hand over mouth (V2 4.0-6.0s)
  {file: '235-clip3-old-lady-stares-then-laughs-coffee-shop-1080p.mp4', from: 0.5, to: 3.0},
  // 6.5-8.5s: vet waiting room, receptionist laughing (V2 6.5-8.5s, our location)
  {file: '235-clip4-vet-waiting-room-receptionist-laughs-1080p.mp4', from: 0, to: 2.0},
  // 8.5-11.5s: hardware store checkout, cashier + customers crack up (V2 9.0-11.5s)
  {file: '235-clip5-hardware-store-cashier-laughs-1080p.mp4', from: 0, to: 3.0},
];

export const VIDEO_235_SECONDS = SHOTS.reduce((t, x) => t + (x.to - x.from), 0);

const CAPTIONS = [
  {from: 0, to: 9.5, lines: ['POV: You found the best', 'dog mask ever 😭😂']},
  {from: 9.5, to: VIDEO_235_SECONDS, lines: ['Comment "SMILE"', 'if you want one 😂']},
];

// Soft love song from the 28M bare-feet reel ("Oh my love, my love..."), same as the competitor.
const MUSIC = {file: 'bare-feet-28m-reel-soft-love-song-12s.m4a', startAt: 0};

export const Video235: React.FC = () => {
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
