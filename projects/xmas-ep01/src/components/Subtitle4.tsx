import React from 'react';
import {FONTS, SEMANTIC, SUBTITLE, SemanticKey} from '../style/tokens';

export type Segment = {hanzi: string; pinyin: string; thai_phonetic: string; color: string};
export type Line = {hanzi: string; pinyin: string; thai_phonetic: string; thai: string; segments?: Segment[]};

const outline = '0 0 3px rgba(10,12,30,.95), 0 0 10px rgba(10,12,30,.85), 0 4px 14px rgba(10,12,30,.7)';
const row: React.CSSProperties = {whiteSpace: 'nowrap', textShadow: outline, lineHeight: 1.18};

const Colored: React.FC<{segs: Segment[]; field: 'hanzi' | 'pinyin' | 'thai_phonetic'; sep: string}> = ({segs, field, sep}) => (
  <>{segs.map((s, i) => (
    <span key={i} style={{color: SEMANTIC[s.color as SemanticKey]}}>{s[field]}{i < segs.length - 1 ? sep : ''}</span>
  ))}</>
);

// Four full-sentence lines: Hanzi / Pinyin / Thai phonetic / Thai translation.
export const Subtitle4: React.FC<{line: Line; speaker?: string; opacity?: number}> = ({line, speaker, opacity = 1}) => {
  const segs = line.segments ?? [{hanzi: line.hanzi, pinyin: line.pinyin, thai_phonetic: line.thai_phonetic, color: 'grammar'}];
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 760, opacity,
      background: 'linear-gradient(to top, rgba(12,16,38,.82) 0%, rgba(12,16,38,.55) 55%, rgba(12,16,38,0) 100%)'}}>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: SUBTITLE.bottom, display: 'flex', flexDirection: 'column',
        alignItems: 'center', gap: SUBTITLE.gap}}>
        {speaker ? (
          <div style={{fontFamily: FONTS.hanzi.family, fontSize: 44, color: '#1b1630', background: '#f4ece2',
            padding: '6px 30px', borderRadius: 40, marginBottom: 14, boxShadow: '0 6px 18px rgba(0,0,0,.35)'}}>{speaker}</div>
        ) : null}
        <div style={{...row, fontFamily: FONTS.hanzi.family, fontSize: SUBTITLE.hanzi, letterSpacing: 4}}>
          <Colored segs={segs} field="hanzi" sep="" /></div>
        <div style={{...row, fontFamily: FONTS.pinyin.family, fontSize: SUBTITLE.pinyin}}>
          <Colored segs={segs} field="pinyin" sep=" " /></div>
        <div style={{...row, fontFamily: FONTS.thai.family, fontSize: SUBTITLE.thaiPhonetic}}>
          <Colored segs={segs} field="thai_phonetic" sep=" " /></div>
        <div style={{...row, fontFamily: FONTS.thaiBold.family, fontSize: SUBTITLE.thai, color: SUBTITLE.translationColor}}>
          {line.thai}</div>
      </div>
    </div>
  );
};
