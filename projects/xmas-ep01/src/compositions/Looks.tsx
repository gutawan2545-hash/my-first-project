import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {LOOKS_CAST_SHEET, LOOKS_XY_SHEET} from '../generated/looks';

// Phase 02 sheet 2: front-only look poses (features shift a little; body, hair and face shape stay).
const Sheet: React.FC<{html: string}> = ({html}) => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: html}} />
    </AbsoluteFill>
  );
};
export const LooksXY: React.FC = () => <Sheet html={LOOKS_XY_SHEET} />;
export const LooksCast: React.FC = () => <Sheet html={LOOKS_CAST_SHEET} />;
