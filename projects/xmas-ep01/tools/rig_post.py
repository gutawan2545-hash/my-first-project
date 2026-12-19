"""Phase 06 motion rig, step 3: cut the sprites from the RigW / RigM renders and write the rig manifest.

In : public/rig/src/<shot>.json, src/generated/rig_jobs.ts, out/rigW/element-*.jpeg, out/rigM/element-*.png,
     data/animatic.json + public/vo/*.mp3 (lip-sync), data/script.json (pinyin)
Out: public/rig/<shot>/plate.jpg + <iid>-<piece>.webp, src/generated/rig.ts (pivots, boxes, lip-sync per frame)
Run: python3 -I tools/rig_post.py
"""
import json, re, subprocess, unicodedata, pathlib
import numpy as np
from PIL import Image, ImageFilter

root = pathlib.Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(root/'tools'))
import rig as RG  # noqa: E402

FPS = 30
jobs = (root/'src/generated/rig_jobs.ts').read_text()
JW = json.loads(re.search(r'RIG_JOBS_W[^=]*= (\[.*?\]);\n', jobs, re.S).group(1))
JM = json.loads(re.search(r'RIG_JOBS_M[^=]*= (\[.*?\]);\n', jobs, re.S).group(1))
FW = sorted((root/'out/rigW').glob('element-*.jpeg'))
FM = sorted((root/'out/rigM').glob('element-*.png'))
assert len(FW) == len(JW) and len(FM) == len(JM), (len(FW), len(JW), len(FM), len(JM))
W = {(s, i, k): f for (s, i, k), f in zip(map(tuple, JW), FW)}
M = {(s, i, k): f for (s, i, k), f in zip(map(tuple, JM), FM)}

AN = {a['shot']: a for a in json.loads((root/'data/animatic.json').read_text())}
LINES = {l['id']: l for l in json.loads((root/'data/script.json').read_text())['lines']}
SPEAKERS = {'小月': {'xy'}, '弟弟': {'dd'}, '哥哥': {'gg'}, '妈妈': {'mm'}, '爸爸': {'bb'}, '店员': {'cl'},
            '全家': {'xy', 'dd', 'gg', 'mm', 'bb'}}

def rgb(p):
    return np.asarray(Image.open(p).convert('RGB'))

def sprite(img, alpha, path):
    """Save img (H,W,3) with alpha (H,W 0..255) cropped to its box; returns [x, y, w, h] or None."""
    a = alpha.astype(np.uint8)
    ys, xs = np.where(a > 3)
    if len(ys) == 0:
        return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([img[y0:y1, x0:x1], a[y0:y1, x0:x1]])
    Image.fromarray(rgba, 'RGBA').save(path, 'WEBP', quality=92, method=4)
    return [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]

# ---------------------------------------------------------------- lip-sync
def syllables(pinyin):
    s = unicodedata.normalize('NFD', pinyin.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c)).replace('ü', 'v')
    out = []
    for w in re.findall(r'[a-z]+', s):
        out += [f for _, f in re.findall(r'(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?([aeiouv]+(?:ng|n|r)?)', w)]
    return out

def vclass(final):
    if final.startswith(('ia', 'a', 'ua')) and not final.startswith('ian'):
        return 'a'
    if final.startswith(('o', 'u', 'v')) or final.endswith('ong'):
        return 'o'
    return 'e'

def envelope(mp3):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(mp3), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = 16000 // FPS
    k = len(x) // n
    e = np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1))
    return e / max(1e-6, np.percentile(e, 95))

def lipsync(a):
    """Per frame of the shot: '.' (not speaking) or a mouth shape r/a/e/o for the line's speaker."""
    n = int(round(a['dur'] * FPS))
    out = ['.'] * n
    if not a['vo']:
        return ''.join(out)
    line = LINES.get(a['line_id'] or '')
    syl = [vclass(f) for f in syllables(line['pinyin'])] if line else []
    e = envelope(root/'public'/a['vo'])
    voiced = e > 0.12
    nv = max(1, int(voiced.sum()))
    seen = 0
    start = int(round(a['vo_at'] * FPS))
    for i, v in enumerate(e):
        f = start + i
        if f >= n:
            break
        if not voiced[i]:
            out[f] = 'r'; continue
        cls = syl[min(len(syl) - 1, seen * len(syl) // nv)] if syl else 'a'
        seen += 1
        out[f] = 'r' if v < 0.2 else (('o' if cls == 'o' else 'e') if v < 0.5 else cls)
    # hold each shape at least 2 frames (no flicker)
    for f in range(1, n - 1):
        if out[f] != out[f - 1] and out[f] != out[f + 1] and out[f - 1] != '.':
            out[f] = out[f - 1]
    return ''.join(out)

# ---------------------------------------------------------------- legs + steam
def split_legs(alpha, cxp, feety, unit):
    """Find the gap between the legs under the centre line of a body silhouette (frame px): the top of the highest
    empty run of the centre column in the lower half of the figure (shoes may touch below it). Hip row or None."""
    H_, W_ = alpha.shape
    x0, x1 = max(0, int(cxp) - 2), min(W_, int(cxp) + 3)
    col = alpha[:, x0:x1].max(1) > 128
    rows = np.where(alpha[:, max(0, int(cxp - 60 * unit)):min(W_, int(cxp + 60 * unit))].max(1) > 128)[0]
    if len(rows) == 0:
        return None
    top, bot = int(rows.min()), int(rows.max())
    best, y = None, bot
    while y > top + (bot - top) * 0.5:
        if not col[y]:
            y1 = y
            while y > top and not col[y]:
                y -= 1
            if y1 - y >= 8 * unit:
                best = y + 1
        y -= 1
    if best is not None and bot - best > (bot - top) * 0.16:
        return best
    # legs drawn as one block (trousers with a seam, a coat to the knees): the legs start where the figure gets wider
    # than the legs going up (jacket / coat hem)
    mask = alpha[:, max(0, int(cxp - 90 * unit)):min(W_, int(cxp + 90 * unit))] > 128
    width = mask.sum(1)
    legw = np.median(width[int(bot - (bot - top) * 0.2):int(bot - (bot - top) * 0.05)])
    for y in range(int(bot - (bot - top) * 0.08), int(top + (bot - top) * 0.45), -1):
        if width[y] > legw * 1.12 + 3:
            return y + 1
    # long skirt / coat: only the lower legs show under the hem. Narrowest part near the feet = the legs; going up,
    # the first row clearly wider than that is the hem
    h = bot - top
    lo = int(bot - h * 0.2)
    win = width[lo:int(bot - h * 0.02)]
    ylo = lo + int(np.argmin(np.where(win > 0, win, 1 << 20)))      # ankles: narrowest row above the shoes
    legw = width[ylo]
    for y in range(ylo, int(top + h * 0.45), -1):
        if width[y] > legw * 1.35 + 4:
            return y + 1 if bot - y > h * 0.05 else None
    return None

def steam_boxes(img):
    from scipy import ndimage
    m = (img[:, :, 0] > 90) & (img[:, :, 1] < 80)
    lab, n = ndimage.label(np.asarray(Image.fromarray(m.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(3))) > 0)
    out = []
    for sl in ndimage.find_objects(lab):
        y, x = sl
        if (y.stop - y.start) * (x.stop - x.start) >= 12:
            out.append([int(x.start), int(y.start), int(x.stop - x.start), int(y.stop - y.start)])
    return out

# ---------------------------------------------------------------- per shot
def parse_place(p):
    a, b, s = map(float, re.match(r'translate\(([-\d.]+) ([-\d.]+)\) scale\(([-\d.]+)\)', p).groups())
    return a, b, s

RIG = {}
shots = sorted({s for s, _, _ in W})
for sid in shots:
    d = json.loads((root/f'public/rig/src/{sid}.json').read_text())
    out = root/f'public/rig/{sid}'; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob('*'):
        f.unlink()
    Image.open(W[(sid, -1, 'plate')]).convert('RGB').save(out/'plate.jpg', 'JPEG', quality=92)
    a = AN[sid]
    speak = SPEAKERS.get(a['speaker'], set())
    lips = lipsync(a)
    order = {int(m.group(1)): m.start() for m in re.finditer(r'§R(\d+)§', d['frame'])}
    cx, cy, cw = d['cam']; k = 1920 / cw
    insts = []
    amb = None
    if d.get('amb'):
        # moving set pieces: in front of them the scene changes them per pixel as out = a * in + b (things in front,
        # light, paper texture); a = W - B and b = B from the renders with the set pieces filled white / black
        B = rgb(W[(sid, -1, 'ambB')]).astype(np.float32)
        Wt = rgb(W[(sid, -1, 'ambW')]).astype(np.float32)
        aa = np.clip(Wt - B, 0, 255)
        aa[aa < 3] = 0
        Image.fromarray(aa.astype(np.uint8)).save(out/'amb-a.png', optimize=True)
        Image.fromarray(B.astype(np.uint8)).save(out/'amb-b.webp', 'WEBP', quality=94)
        # what shows through: behind the wheel inside its circle, behind the carousel elsewhere
        bgs = {n: rgb(W[(sid, -1, f'ambBG_{n}')]) for n in d['amb']}
        bg = bgs.get('car', next(iter(bgs.values()))).copy()
        if 'wheel' in bgs:
            import env_park as PARK
            wx, wy, wr = PARK.AMB_D['wheel'][1:]
            yy, xx = np.mgrid[0:1080, 0:1920]
            inside = ((xx / k + cx - wx) ** 2 + (yy / k + cy - wy) ** 2) <= (wr + 4) ** 2
            bg[inside] = bgs['wheel'][inside]
        Image.fromarray(bg).save(out/'amb-bg.jpg', 'JPEG', quality=94)
        amb = dict(cam=[cx, cy, cw], parts=sorted(d['amb']))
    steam = steam_boxes(rgb(W[(sid, -1, 'loc')])) if (sid, -1, 'loc') in W else []
    tw = [[round((x - cx) * k, 1), round((y - cy) * k, 1), round(r * k, 1)] for x, y, r in d.get('twinkle', [])]
    tw = [t for t in tw if -40 < t[0] < 1960 and -40 < t[1] < 1120]
    for i in sorted(d['inst'], key=lambda i: order[i['iid']]):
        iid, cid = i['iid'], i['cid']
        px, py, s = parse_place(i['place'])
        P = lambda fx, fy: [round((px + fx * s - cx) * k, 1), round((py + fy * s - cy) * k, 1)]
        m1 = rgb(M[(sid, iid, 'm1')])
        # what covers this character (held props, foreground, a lid in front of the face): pixels of the silhouette
        # where the key render does not show the key colour. Those stay still on top (sprite 'occ'); under them the
        # moving pieces use the character drawn alone, so nothing of the occluder moves with the body.
        key = rgb(W[(sid, iid, 'key')]).astype(int)
        vis = (key[:, :, 0] > 140) & (key[:, :, 1] < 120) & (key[:, :, 2] > 140)
        # anti-aliased silhouette edges are not occluders: count a pixel as visible if the key is within 2 px
        vis_d = np.asarray(Image.fromarray(vis.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(5))) > 0
        alone = rgb(W[(sid, iid, 'alone')])
        clean = lambda im: np.where(vis[:, :, None], im, alone)
        raw = rgb(W[(sid, iid, 'base')])
        base = clean(raw)
        rec = dict(iid=iid, cid=cid, unit=round(s * k, 4), locks=i['locks'], spr={})
        sil = m1.max(2)
        walker = bool(i.get('walk'))
        if i['kind'] == 'cat':
            rec['spr']['body'] = sprite(base, m1[:, :, 0], out/f'{iid}-body.webp')
            rec.update(feet=P(0, 0), kind='cat')
        elif i['kind'] == 'extra':
            body_a = m1[:, :, 0].copy()
            fx, fy = P(200, i['ground'])
            hip = split_legs(body_a, fx, fy, s * k)
            if hip is not None:
                legs = body_a.copy(); legs[:hip] = 0; body_a[hip:] = 0
                xs = np.arange(body_a.shape[1])[None, :]
                rec['spr']['legL'] = sprite(base, np.where(xs < fx, legs, 0), out/f'{iid}-legL.webp')
                rec['spr']['legR'] = sprite(base, np.where(xs >= fx, legs, 0), out/f'{iid}-legR.webp')
                rec['hip'] = [fx, float(hip)]
            rec['spr']['body'] = sprite(base, body_a, out/f'{iid}-body.webp')
            rec.update(feet=[fx, fy], kind='extra', x=fx)
        else:
            m2 = rgb(M[(sid, iid, 'm2')])
            sil = np.maximum(sil, m2[:, :, 0])
            noarm = clean(rgb(W[(sid, iid, 'noarm')]))
            head = m2[:, :, 0].astype(np.float32)
            body_a = m1[:, :, 0].copy()
            fx, fy = P(200, i['ground'])
            hip = split_legs(body_a, fx, fy, s * k) if walker else None
            if hip is not None:       # walkers: legs become their own pieces (pivot at the hip, under the body)
                legs = body_a.copy(); legs[:hip] = 0; body_a[hip:] = 0
                xs = np.arange(body_a.shape[1])[None, :]
                rec['spr']['legL'] = sprite(noarm, np.where(xs < fx, legs, 0), out/f'{iid}-legL.webp')
                rec['spr']['legR'] = sprite(noarm, np.where(xs >= fx, legs, 0), out/f'{iid}-legR.webp')
                rec['hip'] = [fx, float(hip)]
            rec['spr']['body'] = sprite(noarm, body_a, out/f'{iid}-body.webp')
            rec['spr']['armL'] = sprite(base, m1[:, :, 1], out/f'{iid}-armL.webp')
            rec['spr']['armR'] = sprite(base, m1[:, :, 2], out/f'{iid}-armR.webp')
            rec['spr']['head'] = sprite(base, m2[:, :, 0], out/f'{iid}-head.webp')
            for v in ('blink', 'rest', 'a', 'e', 'o'):
                if (sid, iid, v) in W:
                    ch_ = 1 if v == 'blink' else 2
                    al = m2[:, :, ch_].astype(np.float32) * head / 255
                    rec['spr'][v] = sprite(clean(rgb(W[(sid, iid, v)])), al, out/f'{iid}-{v}.webp')
            sh = RG.SHOULDER[cid]
            rec.update(kind='human', feet=P(200, i['ground']), neck=P(*RG.NECK), shL=P(sh, RG.SHOULDER_Y),
                       shR=P(400 - sh, RG.SHOULDER_Y), behind=False,
                       x=P(200, 0)[0])
            rec['lips'] = lips if cid in speak else ''
        # occluder layer: silhouette pixels the key does not reach; thin anti-alias rings are removed (opening), then the
        # layer grows 3 px so the slightly moving edges underneath never slide out from under it. Opaque.
        F = lambda m, flt: np.asarray(Image.fromarray(m).filter(flt))
        occ0 = ((sil > 8) & ~vis).astype(np.uint8) * 255
        occ = F(F(F(occ0, ImageFilter.MinFilter(5)), ImageFilter.MaxFilter(5)), ImageFilter.MaxFilter(7))
        if walker:            # a walker leaves its final spot's occluders behind (it is not there for most of the walk)
            occ = np.zeros_like(occ)
        if not walker and i['kind'] != 'extra':
            rec['spr']['occ'] = sprite(raw, occ, out/f'{iid}-occ.webp')
        if (sid, iid, 'loc') in W:
            rec['steam'] = steam_boxes(rgb(W[(sid, iid, 'loc')]))
        if i.get('walk'):
            dxw, t0, t1 = i['walk']
            rec['walk'] = [round(dxw * k, 1), t0, t1]
        if i.get('shadow'):
            scx, scy, srx, sry, scol = i['shadow']
            rec['shadow'] = [round((scx - cx) * k, 1), round((scy - cy) * k, 1), round(srx * k, 1), round(sry * k, 1), scol]
        if i['kind'] == 'human':
            hm, mm = m2[:, :, 0] > 128, (m2[:, :, 2] > 128) & (m2[:, :, 0] > 128)
            rec['headOcc'] = round(float((occ[hm] > 0).mean()) if hm.any() else 0, 3)
            # an arm partly behind a prop/table keeps still (its cut edge would slide out from under the occ layer)
            for side, ch_ in (('L', 1), ('R', 2)):
                am = m1[:, :, ch_] > 128
                if am.any() and (occ[am] > 0).mean() > 0.02 and side not in rec['locks']:
                    rec['locks'] = rec['locks'] + [side]
            # a figure cut by the frame edge cannot turn or sway: the cut edge would move into view
            H_, W_ = sil.shape
            ex = lambda b: b and (b[0] <= 1 or b[0] + b[2] >= W_ - 1)
            rec['edgeX'] = bool(ex(rec['spr'].get('body')) or ex(rec['spr'].get('head')))
            rec['edgeY'] = bool(rec['spr'].get('head') and rec['spr']['head'][1] <= 1)
            if mm.any() and (occ[mm] > 0).mean() > 0.25:       # mouth hidden behind a prop: no lip-sync
                rec['lips'] = ''
                for v in ('rest', 'a', 'e', 'o'):
                    rec['spr'].pop(v, None)
        rec['spr'] = {k_: v for k_, v in rec['spr'].items() if v}
        insts.append(rec)
    RIG[sid] = dict(inst=insts, speaking=any(r.get('lips') for r in insts), amb=amb, steam=steam, twinkle=tw)
    print(sid, len(insts), 'instances ·', sum(len(r['spr']) for r in insts), 'sprites')

# ---------------------------------------------------------------- moving set-piece sprites (RigA: on black K / on white W)
JA = json.loads(re.search(r'RIG_JOBS_A[^=]*= (\[.*?\]);\n', jobs, re.S).group(1))
KS = float(re.search(r'RIG_A_KS = ([\d.]+)', jobs).group(1))
FA = sorted((root/'out/rigA').glob('element-*.png'))
assert len(FA) == len(JA), (len(FA), len(JA))
FAm = dict(zip(JA, FA))
SPR = json.loads((root/'public/rig/src/_amb.json').read_text())
ao = root/'public/rig/_amb'; ao.mkdir(parents=True, exist_ok=True)
AMB_SPR = {}
for name, sp in SPR.items():
    x, y, w, h = sp['box']
    pw, ph = int(round(w * KS)), int(round(h * KS))
    K = rgb(FAm[name + 'K'])[:ph, :pw].astype(np.float32)
    Wh = rgb(FAm[name + 'W'])[:ph, :pw].astype(np.float32)
    al = np.clip(255 - (Wh - K).mean(2), 0, 255)
    col = np.where(al[:, :, None] > 2, K * 255 / np.maximum(al[:, :, None], 1), 0)
    Image.fromarray(np.dstack([np.clip(col, 0, 255), al]).astype(np.uint8), 'RGBA').save(ao/f'{name}.webp', 'WEBP', quality=90, method=4)
    AMB_SPR[name] = [x, y, w, h]
import env_park as PARK  # noqa: E402
AMB_CONST = dict(ks=KS, wheel=list(PARK.WHEEL), cabinOff=0.13, spr=AMB_SPR,
                 car=len([n for n in AMB_SPR if n.startswith('car')]))
print('ok set-piece sprites', len(AMB_SPR))

(root/'src/generated/rig.ts').write_text(
    '// Generated by tools/rig_post.py — do not edit by hand.\n'
    'export type RigSprite = [number, number, number, number];\n'
    'export type RigInst = {iid: number; cid: string; kind: string; unit: number; locks: string[]; spr: Record<string, RigSprite>;\n'
    '  feet: [number, number]; neck?: [number, number]; shL?: [number, number]; shR?: [number, number]; behind?: boolean; x?: number; lips?: string; headOcc?: number; edgeX?: boolean; edgeY?: boolean;\n'
    '  hip?: [number, number]; walk?: [number, number, number]; shadow?: [number, number, number, number, string]; steam?: number[][]};\n'
    'export type RigAmb = {cam: [number, number, number]; parts: string[]} | null;\n'
    f'export const RIG: Record<string, {{inst: RigInst[]; speaking: boolean; amb?: RigAmb; steam?: number[][]; twinkle?: number[][]}}> = {json.dumps(RIG)};\n'
    f'export const RIG_AMB = {json.dumps(AMB_CONST)} as {{ks: number; wheel: [number, number, number]; cabinOff: number; spr: Record<string, [number, number, number, number]>; car: number}};\n')
print('ok rig.ts', len(RIG), 'shots')
