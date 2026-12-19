import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {Subtitle4} from '../components/Subtitle4';
import {AF_DEFS, AF_FRAMES} from '../generated/animatic_frames';
import {AN_FRAMES, AN_LINES, AN_SHOTS, type AnShot} from '../generated/animatic';
import {RIG, type RigInst} from '../generated/rig';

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

// ---------------------------------------------------------------- Phase 06 motion rig
// Sprites cut by tools/rig_post.py (frame space 1920x1080). Every character breathes and sways a little, the head
// turns/nods (more while talking, listeners tilt toward the speaker), arms swing at the shoulder (the talker
// gestures with a free hand), eyes blink, and the speaker's mouth follows the voice (rest/a/e/o per frame).
const TAU = Math.PI * 2;
const frac = (x: number) => x - Math.floor(x);
const rnd = (k: number) => frac(Math.sin(k * 12.9898) * 43758.5453);
const hashStr = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7);

const blinking = (t: number, ph: number) => {
  let T = 0.5 + rnd(ph) * 1.6;
  for (let k = 0; T <= t; k++) {
    if (t - T < 0.13) return true;
    T += 2.4 + 2.2 * rnd(ph + k * 3.1);
  }
  return false;
};
const talkEnv = (lips: string | undefined, f: number, w: number) => {
  if (!lips) return 0;
  let n = 0, c = 0;
  for (let i = f - w; i <= f + w; i++) { c++; const ch = lips[i]; if (ch && ch !== '.') n++; }
  return n / c;
};
const spr = (shot: string, i: RigInst, k: string, extra: React.CSSProperties = {}) => {
  const b = i.spr[k];
  if (!b) return null;
  return <Img key={k} src={staticFile(`rig/${shot}/${i.iid}-${k}.webp`)}
    style={{position: 'absolute', left: b[0], top: b[1], width: b[2], height: b[3], ...extra}} />;
};
const layer = (origin: [number, number], transform: string, children: React.ReactNode, key?: string) => (
  <div key={key} style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080,
    transformOrigin: `${origin[0]}px ${origin[1]}px`, transform}}>{children}</div>
);

const RigStage: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps, width} = useVideoConfig();
  const r = RIG[s.shot];
  const t = f / fps;
  const seed = hashStr(s.shot);
  const talkers = r.inst.filter((i) => i.lips);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transformOrigin: '0 0', transform: `scale(${width / 1920})`}}>
      <Img src={staticFile(`rig/${s.shot}/plate.jpg`)} style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080}} />
      {r.inst.map((i) => {
        const ph = seed * 0.01 + i.iid * 1.37;
        if (i.kind === 'cat') {
          const b = Math.sin(TAU * t / 2.8 + ph);
          return layer(i.feet, `scale(${1 + 0.006 * b}, ${1 + 0.02 * b})`, spr(s.shot, i, 'body'), `c${i.iid}`);
        }
        const env = talkEnv(i.lips, f, 4);          // mouth-level talking
        const genv = talkEnv(i.lips, f, 12);        // gesture-level talking (slower)
        const b = Math.sin(TAU * t / 3.4 + ph);
        const sway = i.edgeX ? 0 : 0.35 * Math.sin(TAU * t / 6.1 + ph);   // cut by the frame edge: no sway
        // head: idle drift + talking nods + listeners tilt toward the talker
        let head = 1.1 * Math.sin(TAU * t / 4.6 + ph) + 0.45 * Math.sin(TAU * t / 2.3 + ph * 2);
        head += genv * 1.8 * Math.sin(TAU * t / 0.9 + ph);
        const talker = talkers.find((x) => x.iid !== i.iid);
        if (!i.lips && talker) head += 2.4 * Math.sign((talker.x ?? 0) - (i.x ?? 0)) * talkEnv(talker.lips, f, 15);
        let nod = -i.unit * 1.2 * env * Math.abs(Math.sin(TAU * t / 0.9 + ph));
        if ((i.headOcc ?? 0) > 0.04) { head *= 0.25; nod = 0; }   // a prop covers the face: keep the head almost still
        if (i.edgeX) head = 0;                   // cut by the frame edge: no turn (nods only)
        if (i.edgeY) nod = 0;
        // arms: idle swing; the talker gestures with a free hand (outward: left arm +, right arm -)
        const free = ['R', 'L'].find((k) => !i.locks.includes(k));
        let aL = 1.0 * Math.sin(TAU * t / 5.2 + ph), aR = -1.0 * Math.sin(TAU * t / 4.8 + ph + 1);
        const g = genv * (9 + 3 * Math.sin(TAU * t / 1.2 + ph));
        if (free === 'R') { aR -= g; aL += genv * 2; } else if (free === 'L') { aL += g; aR -= genv * 2; }
        if (i.locks.includes('L')) aL = 0;
        if (i.locks.includes('R')) aR = 0;
        const ch = i.lips ? i.lips[f] : undefined;
        const mouth = ch === 'r' ? 'rest' : ch && ch !== '.' ? ch : null;
        const blink = blinking(t, ph);
        return layer(i.feet, `rotate(${sway}deg) scale(${i.edgeX ? 1 : 1 - 0.002 * b}, ${1 + 0.006 * b})`, <>
          {spr(s.shot, i, 'body')}
          {layer(i.shL!, `rotate(${aL}deg)`, spr(s.shot, i, 'armL'))}
          {layer(i.shR!, `rotate(${aR}deg)`, spr(s.shot, i, 'armR'))}
          {layer(i.neck!, `translateY(${nod}px) rotate(${head}deg)`, <>
            {spr(s.shot, i, 'head')}
            {blink ? spr(s.shot, i, 'blink') : null}
            {mouth ? spr(s.shot, i, mouth) : null}
          </>)}
        </>, `h${i.iid}`);
      }).flatMap((el, n) => [el, <React.Fragment key={`o${n}`}>{spr(s.shot, r.inst[n], 'occ')}</React.Fragment>])}
    </div>
  );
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
        <AbsoluteFill style={{transformOrigin: '50% 42%', transform: `${cam.transform ?? ''}${extra}`}}>
          {RIG[s.shot] ? <RigStage s={s} /> : <Img src={staticFile(`animatic/sb/${s.shot}.jpg`)} style={{width: '100%', height: '100%'}} />}
        </AbsoluteFill>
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
