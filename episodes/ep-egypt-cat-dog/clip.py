"""Builds clip.html: every shot of the episode on one timeline, for frame-by-frame rendering (render_clip.js).
Shots 1–3 come from the upgraded shot pages (test-frame-01.html, shot-02.html, shot-03.html, CSS-animated);
the rest come from shots.py (anim.js tweens). Subtitles and the watermark are one global overlay layer.
window.seek(t) puts the whole clip at time t. Run: python3 clip.py"""
import json, re, html as H
from core import DEFS
from chars import EG_DEFS, EXTRA_CSS
from css import ANIM_CSS
from shots_polish import SHOTS
from env2 import DEFS2
from script import build_timeline

TL = build_timeline()
T = {s['id']: s for s in TL['shots']}
UPGRADED = {'s01a': 'test-frame-01.html', 's01b': 'shot-02.html', 's01c': 'shot-03.html'}

def upgraded(path):
    src = open(path).read()
    styles = '\n'.join(re.findall(r'<style>(.*?)</style>', src, re.S))
    a = src.index('<svg viewBox="0 0 540 960"'); b = src.index('</svg>', src.index('<g id="guide">')) + 6
    svg = src[a:b]
    # strip the review overlay (capsule tag, watermark, baked subtitles, guide): the clip draws its own
    if '<!-- time capsule label -->' in svg:
        svg = svg[:svg.index('<!-- time capsule label -->')] + '</svg>'
    else:
        svg = svg[:svg.index('<g transform="translate(20,22)">')] + '</svg>'
    return styles, svg

css_up, slots = '', []
for s in SHOTS:
    t = T[s['id']]
    if s['id'] in UPGRADED:
        st, svg = upgraded(UPGRADED[s['id']])
        css_up += st
        slots.append(f'<div class="slot anim" data-i="{len(slots)}" data-kind="css" hidden>{svg}</div>')
    else:
        # animation was authored for s['dur']; if the voice-timed slot is shorter, play the shot's own timeline faster to fit
        k = max(1.0, s['dur'] / t['dur'])
        slots.append(f'<div class="slot" data-i="{len(slots)}" data-kind="oh" data-k="{k:.4f}" hidden><svg class="sbsvg" viewBox="0 0 540 960" data-cam="{s["cam"]}" data-dur="{t["dur"] * k:.3f}">'
                     f'<g clip-path="url(#frame)">{s["body"]}</g></svg></div>')

META = [dict(id=s['id'], t0=T[s['id']]['t0'], dur=T[s['id']]['dur'], trans='cut' if s['id'] in UPGRADED else s['trans']) for s in SHOTS]
SUBS = [dict(t0=a, t1=b, th=th.split('|'), en=en) for a, b, th, en in TL['subs']]

CSS = '''
html,body{margin:0!important;padding:0!important;background:#000;display:block!important;overflow:hidden}
#stage{position:relative;width:540px;height:960px;overflow:hidden;background:#000}
.slot{position:absolute;inset:0}.slot svg{position:absolute;inset:0;width:100%;height:100%;display:block}
#ov{position:absolute;inset:0;width:100%;height:100%;z-index:9;pointer-events:none}
.subTH{font:700 20px "IBM Plex Sans Thai",sans-serif;fill:#ffd84a;paint-order:stroke;stroke:#140c18;stroke-width:5px;stroke-linejoin:round}
.subEN{font:600 13px Inter,sans-serif;fill:#fff;paint-order:stroke;stroke:#140c18;stroke-width:4px;stroke-linejoin:round}
'''

JS = '''
const SH = %s, SUB = %s;
const slots = [...document.querySelectorAll('.slot')];
const sub = document.getElementById('subs');
function trans(s){const [k,v]=(s.trans||'cut').split(':');return {k,d:+v||0}}
function place(i, lt){
  const d = slots[i];
  if (d.dataset.kind === 'oh') { OH.set(d.querySelector('svg'), lt * (+d.dataset.k || 1)); }
  for (const a of d.getAnimations({subtree:true})) { a.pause(); a.currentTime = Math.max(0, lt) * 1000; }
}
let lastSub = -2;
window.seek = function(T){
  let i = SH.findIndex((s,k) => T >= s.t0 && (k === SH.length-1 || T < SH[k+1].t0)); if (i < 0) i = 0;
  slots.forEach(d => { d.hidden = true; d.style.opacity = 1; d.style.transform = ''; d.style.filter = ''; d.style.zIndex = 0; });
  const s = SH[i], lt = T - s.t0, tr = trans(s), cur = slots[i];
  cur.hidden = false; cur.style.zIndex = 2; place(i, lt);
  if (i > 0 && tr.k !== 'cut' && lt < tr.d) {
    const prev = slots[i-1], e = OH.E.sine(lt / tr.d);
    prev.hidden = false; prev.style.zIndex = 1; place(i-1, SH[i-1].dur + lt);
    if (tr.k === 'dis') cur.style.opacity = e;
    if (tr.k === 'whoosh') { cur.style.opacity = e; cur.style.transform = 'scale(' + (1.12 - .12*e) + ')'; cur.style.filter = 'blur(' + ((1-e)*8).toFixed(1) + 'px)';
      prev.style.transform = 'scale(' + (1 + .18*e) + ')'; prev.style.filter = 'blur(' + (e*10).toFixed(1) + 'px)'; }
    if (tr.k === 'push') { cur.style.opacity = e; prev.style.transform = 'scale(' + (1 + .9*e) + ')'; prev.style.filter = 'blur(' + (e*6).toFixed(1) + 'px)'; prev.style.opacity = 1 - e; }
  }
  // subtitles: centred at y 712, quick fade in/out
  const k = SUB.findIndex(c => T >= c.t0 && T < c.t1);
  if (k !== lastSub) {
    lastSub = k; sub.innerHTML = '';
    if (k >= 0) {
      const c = SUB[k], n = c.th.length, top = 712 - ((n-1)*28 + 24)/2 + 6;
      const mk = (cls, y, txt) => { const t = document.createElementNS('http://www.w3.org/2000/svg','text'); t.setAttribute('class', cls); t.setAttribute('x', 270); t.setAttribute('y', y.toFixed(0)); t.setAttribute('text-anchor','middle'); t.textContent = txt; sub.appendChild(t); };
      c.th.forEach((l, j) => mk('subTH', top + j*28, l)); mk('subEN', top + (n-1)*28 + 24, c.en);
    }
  }
  if (k >= 0) { const c = SUB[k], a = Math.min(1, (T - c.t0)/.15, (c.t1 - T)/.12); sub.setAttribute('opacity', Math.max(0, a).toFixed(3)); }
};
window.TOTAL = %s;
seek(0);
''' % (json.dumps(META), json.dumps(SUBS, ensure_ascii=False), TL['total'])

page = ('<!doctype html><html><head><meta charset="utf-8">'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@500;700&family=Inter:wght@500;600;700&display=swap">'
        f'<style>{ANIM_CSS}{EXTRA_CSS}{css_up}{CSS}</style></head><body>{DEFS}{EG_DEFS}{DEFS2}'
        '<div id="stage">' + ''.join(slots) +
        '<svg id="ov" viewBox="0 0 540 960"><g transform="translate(504,40) scale(.62)" opacity=".85"><ellipse rx="20" ry="15" fill="#7a1fff"/>'
        '<path d="M -15,0 C -8,-8.5 8,-8.5 15,0 C 8,8.5 -8,8.5 -15,0 Z" fill="#05040a"/><circle r="4.2" fill="#d6b0ff"/></g><g id="subs"></g></svg></div>'
        f'<script>{open("anim.js").read()}</script><script>{JS}</script></body></html>')
open('clip.html', 'w').write(page)
print('ok', len(page) // 1024, 'KB', len(slots), 'shots', TL['total'], 's')
