import React from 'react';
import {AbsoluteFill} from 'remotion';
import script from '../../data/script.json';
import {useEpisodeFonts} from '../components/Fonts';
import {ParkScene} from '../components/ParkScene';
import {Subtitle4, Line} from '../components/Subtitle4';

// Phase 01 style frame: approved Scene 01 art + the 4-line subtitle system on S01-L01.
export const StyleFrame: React.FC<{lineId: string}> = ({lineId}) => {
  useEpisodeFonts();
  const line = script.lines.find((l) => l.id === lineId) as Line & {speaker_hanzi: string};
  return (
    <AbsoluteFill style={{background: '#121a33'}}>
      <ParkScene />
      <Subtitle4 line={line} speaker={line.speaker_hanzi} />
    </AbsoluteFill>
  );
};
