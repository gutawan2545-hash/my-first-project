import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {EXPR_FAMILY_SHEET, EXPR_OTHERS_SHEET, EXPR_XY_SHEET} from '../generated/expressions';

// Phase 02 sheet 3: front-only expressions (eyes, brows, mouth, blush change; nothing else).
const Sheet: React.FC<{html: string}> = ({html}) => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: html}} />
    </AbsoluteFill>
  );
};
export const ExprXY: React.FC = () => <Sheet html={EXPR_XY_SHEET} />;
export const ExprFamily: React.FC = () => <Sheet html={EXPR_FAMILY_SHEET} />;
export const ExprOthers: React.FC = () => <Sheet html={EXPR_OTHERS_SHEET} />;
