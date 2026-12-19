import React from 'react';
import {AbsoluteFill} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {PROPS_GIFTS, PROPS_GIFTS_SCALE} from '../generated/props_gifts';
import {PROPS_BOXES, PROPS_BOXES_SCALE} from '../generated/props_boxes';
import {PROPS_FOOD, PROPS_FOOD_SCALE} from '../generated/props_food';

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
