import React, {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';
import {FONTS} from '../style/tokens';

// Loads the bundled subtitle fonts before any frame is captured.
export const useEpisodeFonts = () => {
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(Object.values(FONTS).map(async (f) => {
      const face = new FontFace(f.family, `url(${staticFile(f.file)})`, {weight: f.weight});
      await face.load();
      document.fonts.add(face);
    })).then(() => continueRender(handle)).catch((e) => { console.error(e); continueRender(handle); });
  }, [handle]);
};
