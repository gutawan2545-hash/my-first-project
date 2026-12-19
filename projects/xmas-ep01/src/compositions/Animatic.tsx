import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {Subtitle4} from '../components/Subtitle4';
import {AF_DEFS, AF_FRAMES} from '../generated/animatic_frames';
import {AN_FRAMES, AN_LINES, AN_SHOTS, type AnShot} from '../generated/animatic';

// Phase 06 animatic: clean storyboard plates (AnimaticFrames, frame i = shot i) re-timed to the scratch VO,
// with simple camera moves, transitions, the 4-line subtitles and a small cue HUD (shot, timecode, SFX/BGM).

type Shot = AnShot;
const TR = 8; // transition length in frames

export const AnimaticFrames: React.FC = () => {
  useEpisodeFonts();
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#121a33'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: AF_DEFS + AF_FRAMES[Math.min(f, AF_FRAMES.length - 1)]}} />
    </AbsoluteFill>
  );
};
export const AF_COUNT = AF_FRAMES.length;

const camera = (s: Shot, f: number, n: number): React.CSSProperties => {
  const p = Math.min(1, f / Math.max(1, n - 1));
  const ease = (x: number) => x * x * (3 - 2 * x);
  switch (s.move) {
    case 'in': return {transform: `scale(${1 + 0.08 * ease(p)})`};
    case 'out': return {transform: `scale(${1.08 - 0.08 * ease(p)})`};
    case 'snap': return {transform: `scale(${1 + 0.12 * ease(Math.min(1, f / 6))})`};
    case 'pan': return {transform: `scale(1.06) translateX(${2.5 - 5 * ease(p)}%)`};
    case 'up': return {transform: `scale(1.06) translateY(${2.5 - 5 * ease(p)}%)`};
    case 'shake': {
      const k = f > n * 0.35 && f < n * 0.35 + 12 ? 1 : 0;
      return {transform: `translate(${k * 14 * Math.sin(f * 2.1)}px, ${k * 10 * Math.cos(f * 2.7)}px) scale(1.02)`};
    }
    default: return {};
  }
};

const Plate: React.FC<{s: Shot; inTr: string}> = ({s, inTr}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const n = Math.round(s.dur * fps);
  let opacity = 1, filter = '', extra = '';
  if (inTr === 'fade' || inTr === 'black') opacity = interpolate(f, [0, TR], [0, 1], {extrapolateRight: 'clamp'});
  if (inTr === 'zoomblur') {
    const k = interpolate(f, [0, TR], [1, 0], {extrapolateRight: 'clamp'});
    filter = `blur(${k * 24}px)`; extra = ` scale(${1 + 0.25 * k})`;
  }
  if (inTr === 'whip') {
    const k = interpolate(f, [0, TR], [1, 0], {extrapolateRight: 'clamp'});
    filter = `blur(${k * 30}px)`; extra = ` translateX(${k * 30}%)`;
  }
  const cam = camera(s, f, n);
  const line = s.line_id ? AN_LINES[s.line_id] : null;
  const subIn = Math.round(s.vo_at * fps) - 3;
  const subOp = line ? interpolate(f, [subIn, subIn + 5, n - 4, n], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const t = s.start + f / fps;
  const tc = `${String(Math.floor(t / 60)).padStart(2, '0')}:${(t % 60).toFixed(1).padStart(4, '0')}`;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity, filter, overflow: 'hidden'}}>
        <Img src={staticFile(`animatic/sb/${s.shot}.jpg`)} style={{width: '100%', height: '100%', transformOrigin: '50% 42%',
          transform: `${cam.transform ?? ''}${extra}`}} />
      </AbsoluteFill>
      {s.vo ? <Sequence from={Math.round(s.vo_at * fps)} layout="none"><Audio src={staticFile(s.vo)} /></Sequence> : null}
      {line ? <Subtitle4 line={line} speaker={s.speaker ?? undefined} opacity={subOp} /> : null}
      <div style={{position: 'absolute', left: 40, top: 34, display: 'flex', gap: 16, fontFamily: 'EP Pinyin', fontSize: 40, color: '#fff'}}>
        <span style={{background: 'rgba(12,16,38,.72)', padding: '6px 18px', borderRadius: 12}}>{s.shot}</span>
        <span style={{background: 'rgba(12,16,38,.72)', padding: '6px 18px', borderRadius: 12}}>{tc}</span>
      </div>
      <div style={{position: 'absolute', right: 40, top: 34, maxWidth: 1500, background: 'rgba(12,16,38,.72)', padding: '8px 20px', borderRadius: 12,
        fontFamily: 'EP Thai', fontSize: 34, color: '#f4ece2', lineHeight: 1.35}}>
        <div><b style={{color: '#f2c46d'}}>SFX</b> {s.sfx}</div>
        <div><b style={{color: '#9cc8ff'}}>BGM</b> {s.bgm}</div>
      </div>
    </AbsoluteFill>
  );
};

export const Animatic: React.FC = () => {
  useEpisodeFonts();
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {AN_SHOTS.map((s, i) => (
        <Sequence key={s.shot} from={Math.round(s.start * fps)} durationInFrames={Math.round(s.dur * fps)}>
          <Plate s={s} inTr={i > 0 ? AN_SHOTS[i - 1].trans : 'black'} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
export const ANIMATIC_FRAMES = AN_FRAMES;
