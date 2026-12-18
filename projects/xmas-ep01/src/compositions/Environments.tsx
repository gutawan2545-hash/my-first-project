import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {ENV_LIVING, ENV_LIVING_CAST} from '../generated/env_living';

// Phase 03: environment plates (front view, gouache texture, real light sources).
const Plate: React.FC<{html: string}> = ({html}) => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#4a3f63'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: html}} />
    </AbsoluteFill>
  );
};
export const EnvLiving: React.FC = () => <Plate html={ENV_LIVING} />;
export const EnvLivingCast: React.FC = () => <Plate html={ENV_LIVING_CAST} />;
