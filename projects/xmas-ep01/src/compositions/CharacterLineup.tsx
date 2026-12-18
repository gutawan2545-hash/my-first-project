import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {LINEUP_SHEET} from '../generated/characters';

// Phase 02 sheet 1: whole cast, front view, on one ground line with Xiaoyue head units.
export const CharacterLineup: React.FC = () => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: LINEUP_SHEET}} />
    </AbsoluteFill>
  );
};
