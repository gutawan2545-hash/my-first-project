import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {SB_DEFS, SB_FRAMES} from '../generated/storyboard';

// Phase 05: storyboard frames. Frame i of this composition is shot i (render as an image sequence).
export const Storyboard: React.FC = () => {
  useEpisodeFonts();
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#121a33'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: SB_DEFS + SB_FRAMES[Math.min(f, SB_FRAMES.length - 1)]}} />
    </AbsoluteFill>
  );
};
export const SB_COUNT = SB_FRAMES.length;
