# Builds one animated HTML page per shot (pages/NN.html). Each page exposes setT(globalT) for the renderer.
# Motion: blink, mouth from each speaker's own voice, breathing, walk-ins, camera moves, dust, lantern flicker,
# koi and ripples, graphic reveals, timed subtitles.
import sys, os, json, math, subprocess, struct
HERE = os.path.dirname(os.path.abspath(__file__))
P2 = os.path.join(HERE, '..', 'phase2')
sys.path.insert(0, P2)
os.chdir(P2)
import chars as C
C.ANIM = True
import shots as SH
import graphics as GR
from palace import frame
os.chdir(HERE)

FPS = 30
TL = json.load(open('timeline.json'))
WHO = {'L': 'lin', 'E': 'eun', 'K': 'emp'}

def envelope(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout
    n = len(raw) // 2
    smp = struct.unpack(f'<{n}h', raw[:n * 2])
    step = 8000 // FPS
    out = []
    for i in range(0, n, step):
        seg = smp[i:i + step]
        out.append((sum(x * x for x in seg) / max(1, len(seg))) ** 0.5)
    pk = max(out) or 1
    return [1 if v / pk > 0.16 else 0 for v in out]

# talk[ch] = list of (frame0, mask) for every line that character speaks
TALK = {}
for ln in TL['lines']:
    ch = WHO.get(ln['who'])
    if not ch:
        continue
    TALK.setdefault(ch, []).append((int(round(ln['t'] * FPS)), envelope(os.path.join(HERE, ln['path']))))

def talk_frames(ch, f0, f1):
    m = [0] * (f1 - f0)
    for s, env in TALK.get(ch, []):
        for i, v in enumerate(env):
            k = s + i - f0
            if 0 <= k < len(m):
                m[k] = v
    # smooth: flap open/closed at most every 2 frames
    return [m[i] if i % 2 == 0 else m[i - 1] for i in range(len(m))]

# per-shot motion settings
CFG = {
    1: dict(cam=('push', 1.0, 1.06)), 2: dict(cam=('push', 1.0, 1.05)), 3: dict(cam=('push', 1.0, 1.04), walk=[(0, 'side', -1)]),
    4: dict(cam=('push', 1.0, 1.08)), 5: dict(cam=('push', 1.0, 1.12), whoosh=True), 6: dict(cam=('pan', 0, -24)),
    7: dict(cam=('push', 1.0, 1.04)), 8: dict(cam=('push', 1.0, 1.07)), 9: dict(cam=('push', 1.0, 1.12)),
    10: dict(cam=('pan', -14, 14)), 11: dict(cam=('push', 1.0, 1.06)), 12: dict(gfx='reveal'), 13: dict(gfx='reveal'), 14: dict(gfx='rise'),
    15: dict(cam=('push', 1.0, 1.05)), 16: dict(cam=('push', 1.0, 1.06)), 17: dict(gfx='reveal'), 18: dict(cam=('push', 1.0, 1.03), walk=[(0, 'depth', 1), (1, 'depth', 1)]),
    19: dict(cam=('pan', 10, -10)), 20: dict(cam=('tilt', -16, 0)), 21: dict(cam=('pan', -18, 0)), 22: dict(cam=('push', 1.0, 1.05)),
    23: dict(gfx='rise'), 24: dict(cam=('pan', 12, -6)), 25: dict(cam=('push', 1.0, 1.05)), 26: dict(cam=('pan', -12, 8)), 27: dict(cam=('push', 1.0, 1.08)),
    28: dict(cam=('push', 1.0, 1.1), whoosh=True), 29: dict(cam=('pull', 1.12, 1.0)), 30: dict(gfx='slider'), 31: dict(cam=('track', 30, -30)),
    32: dict(cam=('push', 1.0, 1.06)), 33: dict(cam=('push', 1.0, 1.05)), 34: dict(cam=('track', 24, -24)), 35: dict(gfx='p2p'), 36: dict(cam=('pull', 1.08, 1.0), lanterns_on=True),
    37: dict(cam=('pan', 14, -14), whoosh=True), 38: dict(cam=('push', 1.0, 1.05)), 39: dict(cam=('push', 1.0, 1.06)), 40: dict(cam=('push', 1.0, 1.04), walk=[(0, 'depth', 1)]),
    41: dict(cam=('push', 1.0, 1.05), whoosh=True), 42: dict(cam=('push', 1.0, 1.1)), 43: dict(cam=('push', 1.0, 1.03), walk=[(0, 'depth', 1), (1, 'depth', 1)], whoosh=True),
    44: dict(cam=('pan', 18, -18)), 45: dict(cam=('push', 1.0, 1.06)), 46: dict(cam=('push', 1.0, 1.06)), 47: dict(cam=('push', 1.0, 1.04)), 48: dict(cam=('pull', 1.1, 1.0)),
}

JS = r'''
const S = window.SHOT;
const svg = document.querySelector('svg');
const cam = document.getElementById('cam');
const actors = [...document.querySelectorAll('.actor')];
const breaths = [...document.querySelectorAll('.breath')];
const placed = [...document.querySelectorAll('.placed')];
const koi = [...document.querySelectorAll('.koi')];
const ripples = [...document.querySelectorAll('.ripple')];
const glows = [...document.querySelectorAll('[fill="url(#lantG)"]')];
const motes = [...document.querySelectorAll('g[filter="url(#moteGlow)"], g[filter="url(#moteBlur)"]')];
const subs = [...document.querySelectorAll('.sub')];
const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
let gfxEls = null;
function prepGfx() {
  const g = document.getElementById('gfx'); if (!g) return;
  gfxEls = [...g.querySelectorAll('path,rect,circle,ellipse,text,polygon')].filter(e => !e.closest('clipPath') && !e.closest('defs'));
  gfxEls.forEach(e => { if (e.getAttribute('fill') === 'none' && e.getAttribute('stroke')) { try { const L = e.getTotalLength(); e.dataset.len = L; e.style.strokeDasharray = L; } catch (x) {} } });
}
prepGfx();
function blinkAt(f, seed) {               // blink every ~3.4 s, 4 frames long, offset per actor
  const p = (f + seed * 37) % 102; return p < 4;
}
window.setT = function (T) {
  const t = T - S.t0, d = S.t1 - S.t0, u = Math.max(0, Math.min(1, t / d)), e = ease(u);
  const f = Math.round(T * 30);
  // camera
  let tr = '';
  const c = S.cam || ['push', 1, 1];
  if (c[0] === 'push' || c[0] === 'pull') { const k = c[1] + (c[2] - c[1]) * e; tr = `translate(270,430) scale(${k}) translate(-270,-430)`; }
  if (c[0] === 'pan' || c[0] === 'track') { const dx = c[1] + (c[2] - c[1]) * e; tr = `translate(${dx},0) translate(270,480) scale(1.06) translate(-270,-480)`; }
  if (c[0] === 'tilt') { const dy = c[1] + (c[2] - c[1]) * e; tr = `translate(0,${dy}) translate(270,480) scale(1.05) translate(-270,-480)`; }
  const wrap = document.getElementById('wrap');
  if (S.whoosh && t < 0.4) { const w = 1 - t / 0.4; tr = `translate(270,480) scale(${1 + 0.18 * w}) translate(-270,-480) ` + tr;
    document.getElementById('wb').setAttribute('stdDeviation', (7 * w).toFixed(2)); wrap.setAttribute('filter', 'url(#wbf)'); } else wrap.removeAttribute('filter');
  cam.setAttribute('transform', tr);
  // actors: blink + mouth from that character's own voice
  actors.forEach((a, i) => {
    const ch = a.dataset.ch, tk = (S.talk[ch] || [])[f - S.f0] || 0, bl = blinkAt(f, i + ch.length) ? 1 : 0;
    const v = tk * 2 + bl;
    for (let k = 0; k < 4; k++) { const g = a.querySelector(':scope > .v' + k); if (g) g.setAttribute('display', k === v ? 'inline' : 'none'); }
  });
  breaths.forEach((b, i) => { const F = +b.dataset.feet, k = 1 + 0.007 * Math.sin(T * 2 * Math.PI / 3.4 + i);
    b.setAttribute('transform', `translate(0,${F}) scale(1,${k.toFixed(4)}) translate(0,${-F})`); });
  // walk-ins
  (S.walk || []).forEach(([idx, kind, dir]) => {
    const p = placed[idx]; if (!p) return; const w = ease(t / 1.4), bob = Math.abs(Math.sin(t * 7)) * 5 * (1 - w);
    if (kind === 'side') p.setAttribute('transform', `translate(${(1 - w) * 260 * dir},${-bob})`);
    else { const bb = p.getBBox(), fx = bb.x + bb.width / 2, fy = bb.y + bb.height, k = 0.62 + 0.38 * w;
      p.setAttribute('transform', `translate(${fx},${fy - (1 - w) * 40 - bob}) scale(${k}) translate(${-fx},${-fy})`); p.setAttribute('opacity', Math.min(1, 0.3 + w)); }
  });
  // environment
  koi.forEach((k, i) => { const s = +k.dataset.s || 4; k.setAttribute('transform', `translate(${(Math.sin(T * 0.9 + i * 1.7) * s * 2.2).toFixed(1)},${(Math.cos(T * 0.7 + i) * s * 0.8).toFixed(1)})`); });
  ripples.forEach((r, i) => { const ph = ((T * 0.5 + i * 0.27) % 1); r.setAttribute('opacity', (0.6 * (1 - ph)).toFixed(2));
    const cx = +r.getAttribute('cx'), cy = +r.getAttribute('cy'); r.setAttribute('transform', `translate(${cx},${cy}) scale(${0.6 + ph}) translate(${-cx},${-cy})`); });
  glows.forEach((g, i) => { let o = 0.85 + 0.15 * Math.sin(T * 6 + i * 2.1);
    if (S.lanterns_on) o *= ease((t - i * 0.12) / 0.5); g.setAttribute('opacity', o.toFixed(2)); });
  motes.forEach((m, i) => m.setAttribute('transform', `translate(${(Math.sin(T * 0.4 + i) * 8).toFixed(1)},${(-((T * 6 + i * 13) % 40)).toFixed(1)})`));
  // graphics
  if (gfxEls && S.gfx !== 'slider' && S.gfx !== 'p2p') {
    const n = gfxEls.length, span = d * 0.7;
    gfxEls.forEach((el, i) => {
      const st = (i < 6 ? 0 : (i / n) * span), p = ease((t - st) / 0.35);
      if (el.dataset.len) el.style.strokeDashoffset = (+el.dataset.len * (1 - p)).toFixed(1);
      else el.setAttribute('opacity', p.toFixed(3));
      if (S.gfx === 'rise' && i >= 6) el.setAttribute('transform', `translate(0,${((1 - p) * 26).toFixed(1)})`);
    });
  }
  if (S.gfx === 'slider') { const x = 540 * (0.08 + 0.84 * ease((t - 0.3) / (d - 0.8)));
    document.querySelector('#slL rect').setAttribute('width', x); const r = document.querySelector('#slR rect'); r.setAttribute('x', x); r.setAttribute('width', 540 - x);
    const h = document.getElementById('handle'); if (h) h.setAttribute('transform', `translate(${x - 270},0)`); }
  if (S.gfx === 'p2p') { const k = Math.min(S.kf - 1, Math.floor(e * S.kf)); document.querySelectorAll('.kf').forEach((g, i) => g.setAttribute('display', i === k ? 'inline' : 'none')); }
  // subtitles follow the voice, not the shot
  subs.forEach(s => { const a = +s.dataset.t0, b = +s.dataset.t1; const o = Math.min(ease((T - a) / 0.18), ease((b - T) / 0.18)); s.setAttribute('opacity', Math.max(0, o).toFixed(2)); });
};
window.setT(S.t0);
'''

def wrap_lines(text, n):
    words = text.replace('...', '… ').split(' ')
    lines, cur = [], ''
    for w in words:
        if len(cur) + len(w) > n and cur:
            lines.append(cur.strip()); cur = ''
        cur += w + ' '
    if cur.strip():
        lines.append(cur.strip())
    return lines

def sub_layer(shot):
    """subtitles for voice lines overlapping this shot (Thai + English from the storyboard)."""
    o = ''
    en_by_shot = {s['n']: s['en'] for s in TL['shots']}
    th_by_shot = {s['n']: s['th'] for s in TL['shots']}
    first_shot = {'E1': 3, 'L1': 4, 'N1': 8, 'L2': 9, 'L3': 13, 'N2': 16, 'N3': 36, 'E2': 41, 'K1': 45, 'L4': 46}
    for ln in TL['lines']:
        a, b = ln['t'], ln['t'] + ln['dur'] + 0.25
        if b < shot['t0'] or a > shot['t1']:
            continue
        n = first_shot[ln['key']]
        th = th_by_shot.get(n) or ''
        if ln['key'] == 'L3':
            th = 'ตรงนี้ทำห้องนอน ตรงนั้นทำสวน|ส่วนตรงนี้… ทำบ่อปลา!'
        if ln['key'] == 'N2':
            th = 'เมื่อมีแผนแล้ว นางนำเครื่องประดับ|ไปแลกวัสดุ และขอความช่วยเหลือ|จากคนดูแลตำหนัก'
        en = {'L3': 'Bedroom here, garden there,|and here… a fish pond!', 'N2': 'With a plan, she traded jewelry for materials|and asked the caretakers for help.',
              'N1': "The Cold Palace is where no consort|wants to live. But for her…"}.get(ln['key'], en_by_shot.get(n) or '')
        o += f'<g class="sub" data-t0="{a:.2f}" data-t1="{b:.2f}" opacity="0">{SH.subs(th, en)}</g>'
    return o

def build(s, tl):
    cfg = CFG.get(s['n'], {})
    if cfg.get('gfx') == 'p2p':
        kf = 14
        inner = ''.join(f'<g class="kf" display="none">{GR.plan_to_persp(i / (kf - 1))}</g>' for i in range(kf))
    else:
        inner = s['build']()
    is_g = s['kind'].startswith('กราฟิก')
    if is_g and cfg.get('gfx') in ('reveal', 'rise'):
        inner = f'<g id="gfx">{inner}</g>'
    body = f'<defs><filter id="wbf" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur id="wb" stdDeviation="0"/></filter></defs>'
    body += f'<g id="wrap"><g id="cam">{inner}</g></g>'
    if not is_g:
        body += SH.chip(s['sc'])
    body += sub_layer(tl) + SH.EYE
    f0 = int(round(tl['t0'] * FPS)); f1 = int(round(tl['t1'] * FPS))
    talk = {ch: talk_frames(ch, f0, f1) for ch in ('lin', 'eun', 'emp')}
    meta = dict(n=s['n'], t0=tl['t0'], t1=tl['t1'], f0=f0, talk=talk, kf=14, **{k: v for k, v in cfg.items()})
    page = ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600;700&family=Inter:wght@500;600&display=swap">'
            '<style>html,body{margin:0;background:#000}svg{display:block}</style>' + frame(body)
            + f'<script>window.SHOT={json.dumps(meta)};{JS}</script>')
    open(f'pages/{s["n"]:02d}.html', 'w').write(page)

if __name__ == '__main__':
    os.makedirs('pages', exist_ok=True)
    only = set(int(a) for a in sys.argv[1:]) if len(sys.argv) > 1 else None
    tls = {x['n']: x for x in TL['shots']}
    os.chdir(P2)
    allshots = SH.shots()
    os.chdir(HERE)
    for s in allshots:
        if not only or s['n'] in only:
            build(s, tls[s['n']])
            print('page', s['n'], flush=True)
