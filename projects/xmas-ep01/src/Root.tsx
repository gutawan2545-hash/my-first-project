import React from 'react';
import {Composition, Still} from 'remotion';
import {VIDEO} from './style/tokens';
import {StyleFrame} from './compositions/StyleFrame';

export const RemotionRoot: React.FC = () => (
  <>
    <Still id="StyleFrame" component={StyleFrame} width={VIDEO.width} height={VIDEO.height}
      defaultProps={{lineId: 'S01-L01'}} />
    <Composition id="StyleFrameMotionTest" component={StyleFrame} width={VIDEO.width} height={VIDEO.height}
      fps={VIDEO.fps} durationInFrames={30} defaultProps={{lineId: 'S01-L03'}} />
  </>
);
