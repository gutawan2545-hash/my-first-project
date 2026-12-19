import React, {useEffect, useState} from 'react';
import {AbsoluteFill, cancelRender, continueRender, delayRender, staticFile, useCurrentFrame} from 'remotion';
import {useEpisodeFonts} from '../components/Fonts';
import {RIG_A_KS, RIG_DEFS, RIG_JOBS_A, RIG_JOBS_M, RIG_JOBS_W} from '../generated/rig_jobs';

// Phase 06 motion rig: render jobs at 1920x1080 (frame i = job i).
// RigW: the shot's world without the cast ("plate") or with one character in one variant (base, noarm, blink, mouths).
// RigM: masks of one character (m1: R body, G left arm, B right arm · m2: R head, G eyes, B mouth).
// RigA: the moving set pieces (Ferris wheel, its cabins, the carousel loop) alone, on black (K) and on white (W).
// The W jobs ambBG / ambB / ambW are the shot's world (no cast) with the set pieces left out / filled black / white,
// from which tools/rig_post.py recovers how the scene in front of them (trees, lamps, light, paper) changes them.
// tools/rig_post.py cuts the sprites from these.

type Inst = {iid: number; place: string; variants: Record<string, string>; m1: string; m2: string};
type ShotRig = {shot: string; frame: string; cam: [number, number, number] | null; inst: Inst[];
  amb: Record<string, {static: string; shape: string; behind: string}>};
const cache: Record<string, ShotRig> = {};

const useShot = (shot: string) => {
  const [data, setData] = useState<ShotRig | null>(cache[shot] ?? null);
  const [handle] = useState(() => (cache[shot] ? null : delayRender(`rig ${shot}`)));
  useEffect(() => {
    if (cache[shot]) return;
    fetch(staticFile(`rig/src/${shot}.json`)).then((r) => r.json()).then((j: ShotRig) => {
      cache[shot] = j; setData(j); if (handle !== null) continueRender(handle);
    }).catch((e) => cancelRender(e));
  }, [shot, handle]);
  return data;
};

const Job: React.FC<{job: [string, number, string]; mask: boolean}> = ({job, mask}) => {
  useEpisodeFonts();
  const [shot, iid, kind] = job;
  const d = useShot(shot);
  if (!d) return null;
  let body = '';
  const cam = () => { const [x, y, w] = d.cam!; return `scale(${(1920 / w).toFixed(5)}) translate(${-x} ${-y})`; };
  if (!mask && kind === 'loc') {
    // steam locators only (red boxes on black): of the world without the cast (iid -1) or of one character alone
    if (iid < 0) {
      body = `<rect width="1920" height="1080" fill="#000"></rect><g class="locjob">${d.frame.replace(/§A:(\w+)§/g, '').replace(/§R(\d+)§/g, '')}</g>`;
    } else {
      const i = d.inst.find((x) => x.iid === iid)!;
      body = `<rect width="1920" height="1080" fill="#000"></rect><g class="locjob"><g transform="${cam()}"><g transform="${i.place}">${i.variants.base}</g></g></g>`;
    }
  } else if (!mask && kind === 'alone') {
    const i = d.inst.find((x) => x.iid === iid)!;
    body = `<rect width="1920" height="1080" fill="#000"></rect><g transform="${cam()}"><g transform="${i.place}">${i.variants.base}</g></g>`;
  } else if (mask) {
    const i = d.inst.find((x) => x.iid === iid)!;
    const [x, y, w] = d.cam!;
    body = `<rect width="1920" height="1080" fill="#000"></rect><g transform="scale(${(1920 / w).toFixed(5)}) translate(${-x} ${-y})"><g transform="${i.place}">${kind === 'm1' ? i.m1 : i.m2}</g></g>`;
  } else if (kind.startsWith('ambBG_')) {
    body = `<g transform="${cam()}">${d.amb[kind.slice(6)].behind}</g>`;
  } else {
    const amb = (n: string) => {
      const a = d.amb?.[n];
      if (!a) return '';
      if (kind === 'ambB') return a.shape.replace('#COL', '#000000');
      if (kind === 'ambW') return a.shape.replace('#COL', '#ffffff');
      return a.static;
    };
    body = d.frame.replace(/§A:(\w+)§/g, (_m, n: string) => amb(n)).replace(/§R(\d+)§/g, (_m, id: string) => {
      if (Number(id) !== iid) return '';
      const i = d.inst.find((x) => x.iid === iid)!;
      if (kind === 'key') return `<g transform="${i.place}"><g filter="url(#rigKey)">${i.variants.base}</g></g>`;
      return `<g transform="${i.place}">${i.variants[kind]}</g>`;
    });
  }
  return (
    <AbsoluteFill style={{background: mask || kind === 'loc' ? '#000' : '#121a33'}}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" dangerouslySetInnerHTML={{__html: RIG_DEFS + body}} />
    </AbsoluteFill>
  );
};

export const RigW: React.FC = () => {
  const j = RIG_JOBS_W[Math.min(useCurrentFrame(), RIG_JOBS_W.length - 1)];
  return <Job key={j[0]} job={j} mask={false} />;
};
export const RigM: React.FC = () => {
  const j = RIG_JOBS_M[Math.min(useCurrentFrame(), RIG_JOBS_M.length - 1)];
  return <Job key={j[0]} job={j} mask />;
};
export const RIG_W_COUNT = Math.max(1, RIG_JOBS_W.length);
export const RIG_M_COUNT = Math.max(1, RIG_JOBS_M.length);

// ---------------- moving set pieces
type AmbSpr = Record<string, {box: [number, number, number, number]; svg: string}>;
let ambCache: AmbSpr | null = null;
const AmbJob: React.FC<{job: string}> = ({job}) => {
  const [d, setD] = useState<AmbSpr | null>(ambCache);
  const [handle] = useState(() => (ambCache ? null : delayRender('amb sprites')));
  useEffect(() => {
    if (ambCache) return;
    fetch(staticFile('rig/src/_amb.json')).then((r) => r.json()).then((j: AmbSpr) => {
      ambCache = j; setD(j); if (handle !== null) continueRender(handle);
    }).catch((e) => cancelRender(e));
  }, [handle]);
  if (!d) return null;
  const spr = d[job.slice(0, -1)];
  const bg = job.endsWith('K') ? '#000' : '#fff';
  const [x, y] = spr.box;
  const body = `<rect width="2600" height="2620" fill="${bg}"></rect><g transform="scale(${RIG_A_KS}) translate(${-x} ${-y})">${spr.svg}</g>`;
  return (
    <AbsoluteFill style={{background: bg}}>
      <svg viewBox="0 0 2600 2620" width="100%" height="100%" dangerouslySetInnerHTML={{__html: RIG_DEFS + body}} />
    </AbsoluteFill>
  );
};
export const RigA: React.FC = () => {
  const j = RIG_JOBS_A[Math.min(useCurrentFrame(), RIG_JOBS_A.length - 1)] ?? 'none';
  return RIG_JOBS_A.length ? <AmbJob job={j} /> : null;
};
export const RIG_A_COUNT = Math.max(1, RIG_JOBS_A.length);
