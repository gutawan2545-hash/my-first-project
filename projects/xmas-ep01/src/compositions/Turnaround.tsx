import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {TURNAROUND_XY_SHEET} from '../generated/turnaround';

// Phase 02 sheet 2 (pilot): Xiaoyue front / 3-4 / side on shared level lines.
export const TurnaroundXY: React.FC = () => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: TURNAROUND_XY_SHEET}} />
    </AbsoluteFill>
  );
};
