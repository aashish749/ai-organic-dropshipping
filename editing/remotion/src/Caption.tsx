// TikTok-style caption, following capcut-editing/caption-style-rules.md:
// bold white sans, thin black stroke, no shadow, no box, 1-2 lines,
// ~55-60% of frame width, centred, text centre ~23% from the top.
import React from 'react';
import {AbsoluteFill, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';

const {fontFamily} = loadFont('normal', {weights: ['700'], subsets: ['latin']});

export const CAPTION = {
  fontSize: 62, // matches the competitor reel's size at 1080 wide
  strokePx: 3, // thin outline, not a thick one
  centerY: 0.23, // 23% from the top: below TikTok's top UI, above the product
  maxWidth: 0.72, // hard limit so it can never touch the frame edges
};

export const Caption: React.FC<{lines: string[]; pop?: boolean}> = ({lines, pop = true}) => {
  const frame = useCurrentFrame();
  const {fps, height} = useVideoConfig();
  // Small pop-in when the caption appears (CapCut "pop" style). Set pop=false for a hard cut.
  const scale = pop
    ? 0.85 + 0.15 * spring({frame, fps, config: {damping: 12, stiffness: 220}, durationInFrames: 8})
    : 1;

  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          top: height * CAPTION.centerY,
          left: '50%',
          transform: `translate(-50%, -50%) scale(${scale})`,
          maxWidth: `${CAPTION.maxWidth * 100}%`,
          width: 'max-content',
          textAlign: 'center',
          fontFamily,
          fontWeight: 700,
          fontSize: CAPTION.fontSize,
          lineHeight: 1.18,
          color: 'white',
          WebkitTextStroke: `${CAPTION.strokePx * 2}px black`,
          paintOrder: 'stroke fill', // stroke sits outside the letters, keeps them crisp
          letterSpacing: -0.5,
        }}
      >
        {lines.map((l) => (
          <div key={l}>{l}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
