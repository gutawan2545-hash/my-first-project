import React from 'react';
import {DEFS, PARK_BG, PARK_CHAR_SHADOW, PARK_FX, XIAOYUE_FRONT, XIAOYUE_PARK_PLACEMENT} from '../generated/scene01';

type Props = {
  /** Xiaoyue placement in scene units (1920×1080 art space). Defaults to the approved spot. */
  xiaoyue?: {x: number; y: number; scale: number} | null;
};

// Scene 01 environment rebuilt from separate layers: background → character → foreground FX.
// One inline SVG keeps the grain / blend modes shared, so the character sits *in* the scene.
export const ParkScene: React.FC<Props> = ({xiaoyue = XIAOYUE_PARK_PLACEMENT}) => {
  const char = xiaoyue
    ? `${PARK_CHAR_SHADOW}<g transform="translate(${xiaoyue.x} ${xiaoyue.y}) scale(${xiaoyue.scale})">${XIAOYUE_FRONT}</g>`
    : '';
  return (
    <svg viewBox="0 0 1920 1080" width="100%" height="100%" style={{position: 'absolute', inset: 0}}
      dangerouslySetInnerHTML={{__html: DEFS + PARK_BG + char + PARK_FX}} />
  );
};
