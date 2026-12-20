import React from 'react';
import {MG} from '../generated/mg';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {Subtitle4} from '../components/Subtitle4';
import {AF_DEFS, AF_FRAMES} from '../generated/animatic_frames';
import {AN_FRAMES, AN_LINES, AN_SHOTS, type AnShot} from '../generated/animatic';
import {RIG, RIG_AMB, type RigInst} from '../generated/rig';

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

// ---------------- moving set pieces + snow (park)
// The Ferris wheel turns (one turn in 30 s, cabins stay upright) and the carousel spins (its 120-frame loop = 4 s for a
// third of a turn). Both run on episode time so they never jump at a cut. In front of them the scene is put back per
// pixel: out = in * a + b (tools/rig_post.py), drawn with multiply + plus-lighter.
const WHEEL_TURN_S = 30;
const SetPieces: React.FC<{s: Shot; tg: number}> = ({s, tg}) => {
  const amb = RIG[s.shot].amb!;
  const [cx0, cy0, cw] = amb.cam;
  const k = 1920 / cw;
  const A = RIG_AMB;
  const box = (name: string, dx = 0, dy = 0, extra: React.CSSProperties = {}, key?: string) => {
    const [x, y, w, h] = A.spr[name];
    return <Img key={key ?? name} src={staticFile(`rig/_amb/${name}.webp`)} style={{position: 'absolute',
      left: (x + dx - cx0) * k, top: (y + dy - cy0) * k, width: w * k, height: h * k, ...extra}} />;
  };
  const th = TAU * tg / WHEEL_TURN_S;
  const [wx, wy, R] = A.wheel;
  const full: React.CSSProperties = {position: 'absolute', left: 0, top: 0, width: 1920, height: 1080};
  return (
    <div style={{...full, isolation: 'isolate'}}>
      <Img src={staticFile(`rig/${s.shot}/amb-bg.jpg`)} style={full} />
      {amb.parts.includes('wheel') ? <>
        {box('turn', 0, 0, {transform: `rotate(${th}rad)`})}
        {Array.from({length: 12}, (_, c) => {
          const a = TAU * c / 12 + A.cabinOff + th;
          return box(`cab${c % 4}`, wx + R * Math.cos(a), wy + R * Math.sin(a), {}, `cab-${c}`);
        })}
      </> : null}
      {amb.parts.includes('car') ? box(`car${Math.floor(tg * 30) % A.car}`, 0, 0, {}, 'car') : null}
      <Img src={staticFile(`rig/${s.shot}/amb-a.png`)} style={{...full, mixBlendMode: 'multiply'}} />
      <Img src={staticFile(`rig/${s.shot}/amb-b.webp`)} style={{...full, mixBlendMode: 'plus-lighter'}} />
    </div>
  );
};

// falling snow in two depths: small sharp flakes behind the cast, a few big soft ones in front
const Snow: React.FC<{tg: number; big: boolean}> = ({tg, big}) => {
  const n = big ? 22 : 120;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, pointerEvents: 'none'}}>
      {Array.from({length: n}, (_, i) => {
        const r0 = rnd(i * 7.1 + (big ? 300 : 0));
        const r1 = rnd(i * 3.3 + 11.7 + (big ? 300 : 0));
        const r2 = rnd(i * 5.9 + 2.2 + (big ? 300 : 0));
        const size = big ? 7 + r2 * 8 : 2.4 + r2 * 3;
        const speed = big ? 70 + r1 * 40 : 30 + r1 * 40;       // px per second
        const y = ((r0 * 1160 + speed * tg) % 1160) - 40;
        const x = (r1 * 2000 - 40 + 24 * Math.sin(tg * (0.5 + r2) + i)) % 2000;
        const op = big ? 0.3 + 0.2 * r0 : 0.55 + 0.4 * r0;
        return <div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: '50%',
          background: '#ffffff', opacity: op, filter: big ? 'blur(2.5px)' : undefined}} />;
      })}
    </div>
  );
};

// walking: a step cycle (legs lift in turn under the body, the body bobs, free arms swing against the legs)
const STEP_HZ = 1.8;                      // steps per second
const walkPose = (moving: number, t: number, ph: number) => {
  const w = Math.PI * STEP_HZ * t + ph;  // one leg per half cycle
  return {l: moving * Math.max(0, Math.sin(w)), r: moving * Math.max(0, -Math.sin(w)), bob: moving * Math.abs(Math.sin(w)), sw: moving * Math.sin(w)};
};
const ease = (x: number) => x * x * (3 - 2 * x);
// walk-in from the storyboard: [dx px, t0, t1]; slows down into the stop
const walkAt = (wk: [number, number, number] | undefined, t: number) => {
  if (!wk) return {dx: 0, moving: 0};
  const [dx, t0, t1] = wk;
  const p = Math.min(1, Math.max(0, (t - t0) / (t1 - t0)));
  const q = 1 - (1 - p) * (1 - p);                    // ease out
  const moving = t < t0 ? 0 : p < 1 ? Math.min(1, (1 - p) * 4) : 0;
  return {dx: dx * (1 - q), moving};
};
// distant strollers: walk a little way, stop, walk back
const strollAt = (i: RigInst, t: number, ph: number) => {
  const T = 15, D = 150 * i.unit * (i.iid % 2 ? 1 : -1);
  const u = ((t + ph * 3) % T + T) % T;
  const seg = (a: number, b: number) => Math.min(1, Math.max(0, (u - a) / (b - a)));
  const x = D * (ease(seg(0, 5.5)) - ease(seg(7.5, 13)));
  const moving = (u > 0.2 && u < 5.3) || (u > 7.7 && u < 12.8) ? 1 : 0;
  return {dx: x, moving};
};

// steam rising from a cup: three soft wisps that rise, sway and fade, looping (box = where the drawing had it)
const Steam: React.FC<{b: number[]; t: number; ph: number}> = ({b, t, ph}) => {
  const [x, y, w, h] = b;
  const H = Math.max(h * 3.2, 70), W = Math.max(w * 2.2, 46);
  return (
    <svg style={{position: 'absolute', left: x + w / 2 - W / 2, top: y + h - H, width: W, height: H, overflow: 'visible', pointerEvents: 'none'}}
      viewBox={`0 0 ${W} ${H}`}>
      {[0, 1, 2, 3].map((k) => {
        const u = frac(t / 2.2 + k / 4 + ph);
        const cx = W * (0.3 + 0.13 * k) + Math.sin(TAU * (u * 0.9 + k * 0.3)) * W * 0.12;
        const yb = H * 0.98 - u * H * 0.5;
        const hh = H * (0.42 + 0.12 * Math.sin(k + ph));
        const op = 0.85 * Math.sin(Math.PI * u) ** 1.2;
        const s = W * 0.14;
        const d = `M${cx} ${yb} C${cx - 1.4 * s} ${yb - hh * 0.3} ${cx + 1.6 * s} ${yb - hh * 0.6} ${cx + 0.2 * s} ${yb - hh} ` +
          `C${cx + 1.1 * s} ${yb - hh * 0.6} ${cx - 0.5 * s} ${yb - hh * 0.35} ${cx + 0.8 * s} ${yb} Z`;
        return <path key={k} d={d} fill="#fff6ee" opacity={op} style={{filter: `blur(${Math.max(1.2, W * 0.035)}px)`}} />;
      })}
    </svg>
  );
};

// bulbs that twinkle (string lights, fence garlands): a soft additive glow that comes and goes
const Twinkle: React.FC<{pts: number[][]; t: number}> = ({pts, t}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, pointerEvents: 'none'}}>
    {pts.map(([x, y, r], n) => {
      const w = 0.6 + rnd(n * 1.7) * 1.4;
      const v = Math.max(0, Math.sin(TAU * t * w / 2 + rnd(n * 3.1) * TAU));
      const op = 0.1 + 0.6 * v ** 3;
      const R = r * 1.6;
      return <div key={n} style={{position: 'absolute', left: x - R, top: y - R, width: 2 * R, height: 2 * R, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(255,244,226,0.95) 0%, rgba(255,214,200,0.45) 22%, rgba(255,214,200,0) 70%)',
        opacity: op, mixBlendMode: 'screen'}} />;
    })}
  </div>
);

const shadowEl = (i: RigInst, moving: number) => {
  if (!i.shadow) return null;
  const [x, y, rx, ry, col] = i.shadow;
  return <div style={{position: 'absolute', left: x - rx, top: y - ry, width: 2 * rx, height: 2 * ry, borderRadius: '50%',
    background: col, opacity: 0.4 - 0.08 * moving, filter: `blur(${Math.max(2, ry * 0.45)}px)`}} />;
};

const legsEl = (shot: string, i: RigInst, pose: {l: number; r: number}) => {
  if (!i.hip) return null;
  const lift = 10 * i.unit;
  return <>
    {layer(i.hip, `translateY(${-pose.l * lift}px) scaleY(${1 - 0.05 * pose.l})`, spr(shot, i, 'legL'), 'legL')}
    {layer(i.hip, `translateY(${-pose.r * lift}px) scaleY(${1 - 0.05 * pose.r})`, spr(shot, i, 'legR'), 'legR')}
  </>;
};

const RigStage: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps, width} = useVideoConfig();
  const r = RIG[s.shot];
  const t = f / fps;
  const tg = s.start + t;
  const seed = hashStr(s.shot);
  const talkers = r.inst.filter((i) => i.lips);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transformOrigin: '0 0', transform: `scale(${width / 1920})`}}>
      {r.amb ? <SetPieces s={s} tg={tg} /> :
        <Img src={staticFile(`rig/${s.shot}/plate.jpg`)} style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080}} />}
      {r.twinkle?.length ? <Twinkle pts={r.twinkle} t={tg} /> : null}
      {r.amb ? <Snow tg={tg} big={false} /> : null}
      {r.inst.map((i) => {
        const ph = seed * 0.01 + i.iid * 1.37;
        if (i.kind === 'cat') {
          const b = Math.sin(TAU * t / 2.8 + ph);
          return layer(i.feet, `scale(${1 + 0.006 * b}, ${1 + 0.02 * b})`, spr(s.shot, i, 'body'), `c${i.iid}`);
        }
        if (i.kind === 'extra') {
          const st = strollAt(i, tg, ph);
          const pose = walkPose(st.moving, tg, ph);
          const b = Math.sin(TAU * t / 3.4 + ph);
          return <div key={`x${i.iid}`} style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transform: `translateX(${st.dx}px)`}}>
            {shadowEl(i, st.moving)}
            {legsEl(s.shot, i, pose)}
            {layer(i.feet, `translateY(${-pose.bob * 3 * i.unit}px) rotate(${0.6 * pose.sw}deg) scale(1, ${1 + 0.006 * b})`, spr(s.shot, i, 'body'))}
          </div>;
        }
        const wk = walkAt(i.walk, t);
        const pose = walkPose(wk.moving, t, ph);
        const env = talkEnv(i.lips, f, 4);          // mouth-level talking
        const genv = talkEnv(i.lips, f, 12);        // gesture-level talking (slower)
        const b = Math.sin(TAU * t / 3.4 + ph);
        const sway = i.edgeX ? 0 : 0.35 * Math.sin(TAU * t / 6.1 + ph) + 0.8 * pose.sw;   // cut by the frame edge: no sway
        // head: idle drift + talking nods + listeners tilt toward the talker
        let head = 1.1 * Math.sin(TAU * t / 4.6 + ph) + 0.45 * Math.sin(TAU * t / 2.3 + ph * 2);
        head += genv * 1.8 * Math.sin(TAU * t / 0.9 + ph);
        const talker = talkers.find((x) => x.iid !== i.iid);
        if (!i.lips && talker) head += 2.4 * Math.sign((talker.x ?? 0) - (i.x ?? 0)) * talkEnv(talker.lips, f, 15);
        let nod = -i.unit * 1.2 * env * Math.abs(Math.sin(TAU * t / 0.9 + ph));
        if ((i.headOcc ?? 0) > 0.04) { head *= 0.25; nod = 0; }   // a prop covers the face: keep the head almost still
        if (i.edgeX) head = 0;                   // cut by the frame edge: no turn (nods only)
        if (i.edgeY) nod = 0;
        // arms: idle swing; the talker gestures with a free hand (outward: left arm +, right arm -); walking swings them
        const free = ['R', 'L'].find((k) => !i.locks.includes(k));
        let aL = 2.5 * Math.sin(TAU * t / 5.2 + ph), aR = -2.5 * Math.sin(TAU * t / 4.8 + ph + 1);
        const g = genv * (11 + 4 * Math.sin(TAU * t / 1.2 + ph));
        if (free === 'R') { aR -= g; aL += genv * 3; } else if (free === 'L') { aL += g; aR -= genv * 3; }
        aL += 14 * pose.sw; aR += 14 * pose.sw;
        if (i.locks.includes('L')) aL = 1.2 * pose.sw;
        if (i.locks.includes('R')) aR = 1.2 * pose.sw;
        const ch = i.lips ? i.lips[f] : undefined;
        const mouth = ch === 'r' ? 'rest' : ch && ch !== '.' ? ch : null;
        const blink = blinking(t, ph);
        const bob = -pose.bob * 4 * i.unit;
        return <div key={`h${i.iid}`} style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transform: `translateX(${wk.dx}px)`}}>
          {shadowEl(i, wk.moving)}
          {legsEl(s.shot, i, pose)}
          {layer(i.feet, `translateY(${bob}px) rotate(${sway}deg) scale(${i.edgeX ? 1 : 1 - 0.002 * b}, ${1 + 0.006 * b})`, <>
            {spr(s.shot, i, 'body')}
            {layer(i.shL!, `rotate(${aL}deg)`, spr(s.shot, i, 'armL'))}
            {layer(i.shR!, `rotate(${aR}deg)`, spr(s.shot, i, 'armR'))}
            {layer(i.neck!, `translateY(${nod}px) rotate(${head}deg)`, <>
              {spr(s.shot, i, 'head')}
              {blink ? spr(s.shot, i, 'blink') : null}
              {mouth ? spr(s.shot, i, mouth) : null}
            </>)}
            {(i.steam ?? []).map((sb, n) => <Steam key={`s${n}`} b={sb} t={tg} ph={ph + n * 0.37} />)}
          </>)}
        </div>;
      }).flatMap((el, n) => [el, <React.Fragment key={`o${n}`}>{spr(s.shot, r.inst[n], 'occ')}</React.Fragment>])}
      {(r.steam ?? []).map((sb, n) => <Steam key={`ws${n}`} b={sb} t={tg} ph={n * 0.53} />)}
      {r.amb ? <Snow tg={tg} big /> : null}
    </div>
  );
};

// Animated motion graphics on top of the plate (tools/mg_overlay.py): number tiles that light up with the voice,
// quiz cards with pinyin + Thai, a highlight stepping A/B/C and a running timer bar.
const svgFull: React.CSSProperties = {position: 'absolute', left: 0, top: 0, width: '100%', height: '100%', overflow: 'visible'};
const MG_DEFS = '<defs><filter id="mgsoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"></feGaussianBlur></filter></defs>';
const Raw: React.FC<{svg: string; style?: React.CSSProperties}> = ({svg, style}) =>
  <g style={style} dangerouslySetInnerHTML={{__html: svg}} />;
const bump = (dt: number, len = 0.35, amt = 0.14) => (dt < 0 || dt > len ? 0 : amt * Math.sin(Math.PI * dt / len));

const NumberTiles: React.FC<{m: typeof MG.numbers['S04-SH03']; t: number}> = ({m, t}) => (
  <svg viewBox="0 0 1920 1080" style={svgFull}>
    <g dangerouslySetInnerHTML={{__html: MG_DEFS}} />
    {m.tiles.map((tl, i) => {
      const t0 = m.zh[i], t1 = i < 4 ? m.zh[i + 1] : 1e9;
      const active = t >= t0 - 0.05 && t < t1 - 0.05;
      const dt = t - t0;
      // waiting tiles are faded, the spoken one pops and blinks twice then stays lit, finished ones stay cream
      const wait = t < t0 - 0.05;
      const hi = active ? (dt < 0.7 ? 0.5 + 0.5 * Math.cos(2 * Math.PI * dt / 0.35) : 1) : 0;
      const s = 1 + bump(dt) + (active ? 0.04 : 0);
      const cx = tl.x + tl.w / 2, cy = tl.y + tl.h / 2;
      const ring = dt >= 0 && dt < 0.6 ? dt / 0.6 : -1;
      const tb = bump(t - m.th[i], 0.4, 0.22);
      return <g key={i} transform={`translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`}>
        {ring >= 0 ? <rect x={tl.x - 14 - 30 * ring} y={tl.y - 14 - 30 * ring} width={tl.w + 28 + 60 * ring} height={tl.h + 28 + 60 * ring}
          rx={44} fill="none" stroke="#f2c46d" strokeWidth={10 * (1 - ring)} opacity={1 - ring} /> : null}
        <Raw svg={tl.normal} />
        <Raw svg={tl.hi} style={{opacity: hi}} />
        <text x={cx} y={tl.y + 202} textAnchor="middle" fontFamily="EP Thai Bold, sans-serif" fontSize={36}
          fill={active ? '#8e2a3a' : '#2a1f3a'} transform={`translate(${cx} ${tl.y + 190}) scale(${1 + tb}) translate(${-cx} ${-(tl.y + 190)})`}>{tl.thai}</text>
        {wait ? <rect x={tl.x} y={tl.y} width={tl.w} height={tl.h} rx={34} fill="#fbf2ea" opacity={0.5} /> : null}
      </g>;
    })}
  </svg>
);

const QuizCard: React.FC<{q: typeof MG.quiz[keyof typeof MG.quiz]; t: number}> = ({q, t}) => {
  const [x, y, w, h] = q.box;
  let step = -1;
  q.steps.forEach((s, j) => { if (t >= s) step = j; });
  const timer = q.timer as readonly number[] | null;
  const left = timer ? Math.min(1, Math.max(0, 1 - (t - timer[0]) / timer[1])) : 0;
  const secs = Math.ceil(left * 5 - 1e-6);
  const inT = interpolate(t, [0, 0.35], [0, 1], {extrapolateRight: 'clamp'});
  return <svg viewBox="0 0 1920 1080" style={svgFull}>
    <g dangerouslySetInnerHTML={{__html: MG_DEFS}} />
    <Raw svg={q.card} />
    {q.rows.map((r, i) => {
      const on = step >= 0 && step % q.rows.length === i && left > 0;
      const s = on ? 1 + bump(t - q.steps[step], 0.25, 0.03) : 1;
      const cx = x + w / 2, cy = y + 272 + i * 96 + 40;
      return <g key={i} transform={`translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`}>
        <Raw svg={on ? r.hi : r.normal} />
      </g>;
    })}
    {timer ? <>
      <rect x={x + 60} y={y + h - 32} width={w - 120} height={12} rx={6} fill="#e3d8e6" />
      <rect x={x + 60} y={y + h - 32} width={(w - 120) * left} height={12} rx={6} fill="#e8a7b4" />
      <text x={x + w - 60} y={y + h - 46} textAnchor="end" fontFamily="EP Thai Bold, sans-serif" fontSize={26} fill="#7b6a9a" opacity={inT}>
        {t < timer[0] ? 'นับถอยหลัง 5 วินาที' : left > 0 ? `นับถอยหลัง ${secs} วินาที` : 'หมดเวลา!'}</text>
    </> : null}
  </svg>;
};

const Overlay: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const num = (MG.numbers as Record<string, typeof MG.numbers['S04-SH03']>)[s.shot];
  const qz = (MG.quiz as Record<string, typeof MG.quiz[keyof typeof MG.quiz]>)[s.shot];
  if (num) return <NumberTiles m={num} t={t} />;
  if (qz) return <QuizCard q={qz} t={t} />;
  return null;
};

const Plate: React.FC<{s: Shot; inTr: string; hud: boolean}> = ({s, inTr, hud}) => {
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
          <Overlay s={s} />
        </AbsoluteFill>
      </AbsoluteFill>
      {line ? <Subtitle4 line={line} speaker={s.speaker ?? undefined} opacity={subOp} /> : null}
      {hud ? <div style={{position: 'absolute', left: 40, top: 34, display: 'flex', gap: 16, fontFamily: 'EP Pinyin', fontSize: 40, color: '#fff'}}>
        <span style={{background: 'rgba(12,16,38,.72)', padding: '6px 18px', borderRadius: 12}}>{s.shot}</span>
        <span style={{background: 'rgba(12,16,38,.72)', padding: '6px 18px', borderRadius: 12}}>{tc}</span>
      </div> : null}
    </AbsoluteFill>
  );
};

// hud: shot code + timecode for review copies. The YouTube master (composition "Episode") renders without it.
export const Animatic: React.FC<{hud?: boolean}> = ({hud = true}) => {
  useEpisodeFonts();
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {/* voice + music + effects, mixed by tools/sound.py */}
      <Audio src={staticFile('audio/mix_animatic.mp3')} />
      {AN_SHOTS.map((s, i) => (
        <Sequence key={s.shot} from={Math.round(s.start * fps)} durationInFrames={Math.round(s.dur * fps)}>
          <Plate s={s} inTr={i > 0 ? AN_SHOTS[i - 1].trans : 'black'} hud={hud} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
export const ANIMATIC_FRAMES = AN_FRAMES;
