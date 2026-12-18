import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {COSTUME_OUT_SHEET} from '../generated/costumes';

// Phase 02 sheet 5: outdoor costumes (option B: coat + scarf over the approved indoor Christmas outfits).
export const CostumeOut: React.FC = () => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: COSTUME_OUT_SHEET}} />
    </AbsoluteFill>
  );
};
