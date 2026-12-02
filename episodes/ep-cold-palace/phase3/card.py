# A/B question card (channel ending) as an animated page: the highlight hops between A and B like a game menu.
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'phase2'))
os.chdir(os.path.join(HERE, '..', 'phase2'))
from palace import courtyard, WIDE, frame
from world import Cam
os.chdir(HERE)
TL = json.load(open('timeline.json'))
T0 = TL['total']; DUR = 4.4
THAI = 'font-family="IBM Plex Sans Thai, sans-serif"'
bg = f'<g filter="url(#dof2)">{courtyard(Cam(**WIDE), 4, "dusk")}</g><rect width="540" height="960" fill="#0c0a18" opacity=".55"/>'
def opt(y, tag, txt, i):
    return (f'<g class="opt" data-i="{i}"><rect class="box" x="44" y="{y}" width="452" height="96" rx="18" fill="#1a1530" stroke="#9a86ff" stroke-width="2"/>'
            f'<circle cx="96" cy="{y+48}" r="26" fill="#c9a8ff"/><text x="96" y="{y+57}" text-anchor="middle" font-size="26" font-weight="700" fill="#1a1530" {THAI}>{tag}</text>'
            f'<text x="138" y="{y+44}" font-size="21" font-weight="700" fill="#f2eefa" {THAI}>{txt[0]}</text>'
            f'<text x="138" y="{y+72}" font-size="16" font-weight="500" fill="#b9b2d6" {THAI}>{txt[1]}</text></g>')
card = (bg + f'<g id="card" opacity="0"><text x="270" y="300" text-anchor="middle" font-size="18" font-weight="600" fill="#c9a8ff" {THAI}>ถ้าเป็นคุณ</text>'
        f'<text x="270" y="346" text-anchor="middle" font-size="30" font-weight="700" fill="#ffffff" {THAI}>ถูกส่งไปอยู่ตำหนักเย็น</text>'
        f'<text x="270" y="388" text-anchor="middle" font-size="30" font-weight="700" fill="#ffffff" {THAI}>คุณจะเลือกทางไหน?</text>'
        + opt(440, 'A', ('รีโนเวทให้น่าอยู่แบบหลินเยว่', 'อยู่สบาย ไม่ต้องแย่งใคร'), 0)
        + opt(556, 'B', ('รีบหาทางกลับไปเอาใจฮ่องเต้', 'ตำแหน่งสำคัญกว่า'), 1)
        + f'<text x="270" y="700" text-anchor="middle" font-size="17" font-weight="600" fill="#ffd84a" {THAI}>ตอบ A หรือ B ในคอมเมนต์</text></g>')
JS = '''
const T0=%s, D=%s; const ease=x=>x<0?0:x>1?1:x*x*(3-2*x);
window.setT=function(T){const t=T-T0; document.getElementById('card').setAttribute('opacity',ease(t/0.4));
 const step=Math.floor(Math.max(0,t-0.6)/0.8); const sel = t<0.6? -1 : step%%2;
 document.querySelectorAll('.opt').forEach(o=>{const on=+o.dataset.i===sel; const b=o.querySelector('.box');
   b.setAttribute('fill',on?'#3a2e66':'#1a1530'); b.setAttribute('stroke',on?'#ffd84a':'#9a86ff'); b.setAttribute('stroke-width',on?3:2);
   o.setAttribute('transform',on?'translate(270,0) scale(1.03,1) translate(-270,0)':'');});};
window.setT(T0);''' % (T0, DUR)
html = ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600;700&display=swap">'
        '<style>html,body{margin:0;background:#000}svg{display:block}</style>' + frame(card) + f'<script>{JS}</script>')
open('pages/card.html', 'w').write(html)
# click times for the mix: every hop of the highlight
clicks = [round(T0 + 0.6 + 0.8 * k, 2) for k in range(int((DUR - 0.6) / 0.8) + 1)]
json.dump(dict(t0=T0, dur=DUR, clicks=clicks), open('card.json', 'w'))
print('card', T0, clicks)
