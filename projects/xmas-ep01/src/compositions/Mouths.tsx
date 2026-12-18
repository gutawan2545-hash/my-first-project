import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {MOUTHS_CAST_SHEET, MOUTHS_XY_SHEET} from '../generated/mouths';

// Phase 02 sheet 4: nine lip-sync mouth shapes (only the mouth changes).
const Sheet: React.FC<{html: string}> = ({html}) => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: html}} />
    </AbsoluteFill>
  );
};
export const MouthsXY: React.FC = () => <Sheet html={MOUTHS_XY_SHEET} />;
export const MouthsCast: React.FC = () => <Sheet html={MOUTHS_CAST_SHEET} />;
