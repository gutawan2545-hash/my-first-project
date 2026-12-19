import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {ENV_LIVING, ENV_LIVING_CAST} from '../generated/env_living';
import {ENV_BEDROOM, ENV_BEDROOM_CAST} from '../generated/env_bedroom';
import {ENV_TOOLSHOP, ENV_TOOLSHOP_CAST} from '../generated/env_toolshop';
import {EXTRAS_SHEET} from '../generated/extras';
import {ENV_COSMETICS, ENV_COSMETICS_CAST} from '../generated/env_cosmetics';
import {ENV_DOLLSHOP, ENV_DOLLSHOP_CAST} from '../generated/env_dollshop';
import {ENV_CLOTHES, ENV_CLOTHES_CAST} from '../generated/env_clothes';
import {ENV_DREAM, ENV_DREAM_CAST, ENV_DREAM_BUBBLE} from '../generated/env_dream';
import {ENV_PARK, ENV_PARK_CAST} from '../generated/env_park';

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
export const EnvBedroom: React.FC = () => <Plate html={ENV_BEDROOM} />;
export const EnvBedroomCast: React.FC = () => <Plate html={ENV_BEDROOM_CAST} />;
export const EnvToolshop: React.FC = () => <Plate html={ENV_TOOLSHOP} />;
export const EnvToolshopCast: React.FC = () => <Plate html={ENV_TOOLSHOP_CAST} />;
export const ExtrasSheet: React.FC = () => <Plate html={EXTRAS_SHEET} />;
export const EnvCosmetics: React.FC = () => <Plate html={ENV_COSMETICS} />;
export const EnvCosmeticsCast: React.FC = () => <Plate html={ENV_COSMETICS_CAST} />;
export const EnvDollshop: React.FC = () => <Plate html={ENV_DOLLSHOP} />;
export const EnvDollshopCast: React.FC = () => <Plate html={ENV_DOLLSHOP_CAST} />;
export const EnvClothes: React.FC = () => <Plate html={ENV_CLOTHES} />;
export const EnvClothesCast: React.FC = () => <Plate html={ENV_CLOTHES_CAST} />;
export const EnvDream: React.FC = () => <Plate html={ENV_DREAM} />;
export const EnvDreamCast: React.FC = () => <Plate html={ENV_DREAM_CAST} />;
export const EnvDreamBubble: React.FC = () => <Plate html={ENV_DREAM_BUBBLE} />;
export const EnvPark: React.FC = () => <Plate html={ENV_PARK} />;
export const EnvParkCast: React.FC = () => <Plate html={ENV_PARK_CAST} />;
