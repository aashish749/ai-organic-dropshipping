import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BookLightTestAd, TOTAL_SECONDS} from './BookLightTestAd';
import {Video226, VIDEO_226_SECONDS} from './Video226';
import {Video235, VIDEO_235_SECONDS} from './Video235';

const Root: React.FC = () => (
  <>
    <Composition
      id="book-light-test-ad"
      component={BookLightTestAd}
      durationInFrames={Math.round(TOTAL_SECONDS * 30)}
      fps={30}
      width={1080}
      height={1920}
    />
    <Composition
      id="video-226"
      component={Video226}
      durationInFrames={Math.round(VIDEO_226_SECONDS * 30)}
      fps={30}
      width={1080}
      height={1920}
    />
    <Composition
      id="video-235"
      component={Video235}
      durationInFrames={Math.round(VIDEO_235_SECONDS * 30)}
      fps={30}
      width={1080}
      height={1920}
    />
  </>
);

registerRoot(Root);
