import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {PROPS_GIFTS, PROPS_GIFTS_SCALE} from '../generated/props_gifts';
import {PROPS_BOXES, PROPS_BOXES_SCALE} from '../generated/props_boxes';
import {PROPS_FOOD, PROPS_FOOD_SCALE} from '../generated/props_food';
import {PROPS_CAROUSEL, PROPS_CAROUSEL_LAYERS, PROPS_DECOR} from '../generated/props_set';
import {SPIN_DEFS, SPIN_FRAMES} from '../generated/props_carousel_spin';
import {useCurrentFrame} from 'remotion';

// Phase 04: prop sheets (cut-out, flat tones, gouache texture).
const Sheet: React.FC<{html: string}> = ({html}) => {
  useEpisodeFonts();
  return (
    <AbsoluteFill style={{background: '#161d36'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: html}} />
    </AbsoluteFill>
  );
};
export const PropsGifts: React.FC = () => <Sheet html={PROPS_GIFTS} />;
export const PropsGiftsScale: React.FC = () => <Sheet html={PROPS_GIFTS_SCALE} />;
export const PropsBoxes: React.FC = () => <Sheet html={PROPS_BOXES} />;
export const PropsBoxesScale: React.FC = () => <Sheet html={PROPS_BOXES_SCALE} />;
export const PropsFood: React.FC = () => <Sheet html={PROPS_FOOD} />;
export const PropsFoodScale: React.FC = () => <Sheet html={PROPS_FOOD_SCALE} />;
export const PropsCarousel: React.FC = () => <Sheet html={PROPS_CAROUSEL} />;
export const PropsCarouselLayers: React.FC = () => <Sheet html={PROPS_CAROUSEL_LAYERS} />;
export const PropsDecor: React.FC = () => <Sheet html={PROPS_DECOR} />;
// PR-CAROUSEL spin test: 135 generated frames = one 120 degree turn of the ring, looped.
export const PropsCarouselSpin: React.FC = () => {
  const f = useCurrentFrame();
  return <Sheet html={SPIN_DEFS + SPIN_FRAMES[f % SPIN_FRAMES.length]} />;
};
