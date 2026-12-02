"""Shot 2 (s01b, 6.65–9.93 s): split screen. Dog side = cool lapis temple hall, cat side = warm granary room.
Characters come from chars.py (house cut-out style). Writes shot-02.html. Run: python3 shot02.py"""
import random
from core import DEFS, contact, glow, motes, FONT_TH
from chars import EG_DEFS, EXTRA_CSS, cat_sit, dog_sit
from css import ANIM_CSS
from env import column, glyph_band, jar, papyrus_card, palm

SPLIT_L = '0,0 318,0 222,960 0,960'
SPLIT_R = '318,0 540,0 540,960 222,960'
TH = 'font-family="IBM Plex Sans Thai, Noto Sans Thai, sans-serif"'

def bricks(x0, y0, x1, y1, col, seed=4):
    r = random.Random(seed); out = ''
    for row, y in enumerate(range(y0, y1, 22)):
        off = 0 if row % 2 else 26
        for x in range(x0 - off, x1, 52):
            out += f'<rect x="{x + r.uniform(-2, 2):.0f}" y="{y}" width="50" height="20" rx="2" fill="{col}" opacity="{r.uniform(.25, .55):.2f}"/>'
    return out

def basket(x, y, s=1, grain=True):
    g_ = ('<path d="M -34,-40 C -20,-60 20,-60 34,-40 Z" fill="#e8c27a"/><path d="M -10,-52 C 0,-58 14,-56 30,-42 L 34,-40 L 0,-40 Z" fill="#c89a52"/>'
          + ''.join(f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="#a87a3a"/>' for cx, cy in [(-18, -46), (-4, -50), (10, -47), (20, -44), (-10, -43), (4, -44)])) if grain else ''
    return (f'<g transform="translate({x},{y}) scale({s})">{g_}<path d="M -38,-40 L 38,-40 L 30,0 L -30,0 Z" fill="#b07a42"/>'
            '<path d="M 10,-40 L 38,-40 L 30,0 L 8,0 Z" fill="#8a5a30"/><path d="M -38,-40 L -20,-40 L -16,0 L -30,0 Z" fill="#cc955a"/>'
            + ''.join(f'<path d="M {-36+i*2},{-32+i*8} L {36-i*2},{-32+i*8}" stroke="#6e4426" stroke-width="2" opacity=".55"/>' for i in range(4))
            + '<rect x="-40" y="-44" width="80" height="7" rx="3" fill="#8a5a30"/></g>')

def left_side():
    r = random.Random(7)
    wall = ('<rect x="-20" y="-20" width="360" height="1000" fill="url(#s2-lapis)"/>'
            # carved wall panel with stylised glyph columns
            + '<rect x="20" y="120" width="250" height="420" fill="#1a2a5e"/>'
            + ''.join(glyph_band(34 + i * 40, 136, 28, 380, 20 + i, '#5a78c0', 'none') for i in range(6))
            + '<g opacity=".55">' + ''.join(f'<rect x="{30 + i*40}" y="128" width="2" height="404" fill="#2c3f80"/>' for i in range(7)) + '</g>'
            + '<rect x="14" y="112" width="262" height="10" fill="#e0b04a"/><rect x="14" y="538" width="262" height="8" fill="#b07e2a"/>'
            # winged sun disc over the panel
            + '<g transform="translate(145,84)"><path d="M -90,0 C -60,-14 -30,-14 -14,-4 L -14,6 C -40,0 -66,4 -90,8 Z" fill="#e0b04a"/>'
              '<path d="M 90,0 C 60,-14 30,-14 14,-4 L 14,6 C 40,0 66,4 90,8 Z" fill="#b07e2a"/><circle r="13" fill="#f4d27a"/><circle r="13" fill="#c86a3a" opacity=".35"/></g>')
    cols = f'<g filter="url(#b1)">{column(-6, 70, 620, 54, True, 3)}{column(296, 70, 620, 54, True, 5)}</g>'
    floor = ('<path d="M -20,600 L 340,600 L 340,980 L -20,980 Z" fill="url(#s2-lapisFloor)"/>'
             + ''.join(f'<path d="M -20,{y} L 340,{y}" stroke="#2d4180" stroke-width="1.4"/>' for y in (640, 700, 780, 880))
             + ''.join(f'<path d="M {x},600 L {x + (x-150)*1.2:.0f},980" stroke="#2d4180" stroke-width="1.4"/>' for x in (30, 110, 190, 270)))
    beamL = ('<g class="pass-vol" style="mix-blend-mode:screen"><path d="M 40,-20 L 150,-20 L 260,640 L 30,640 Z" fill="url(#s2-moonBeam)" filter="url(#b8)" opacity=".55"/></g>'
             + glow(140, 330, 260, 'coolGlow', cls='', op=.3))
    pool = '<ellipse cx="140" cy="632" rx="130" ry="20" fill="#9fc0ff" opacity=".16" filter="url(#b8)"/>'
    dust = f'<g class="dustdrift" style="animation-duration:20s">{motes(31, (40, 60, 260, 600), 22, "#dce8ff")}</g>'
    dog = '<g class="s2-dogIn">' + contact(140, 612, 76, 9) + dog_sit('translate(136,364) scale(1.3)', 'serious', look=2, filt='litMoonL', chest_out=True) + '</g>'
    fg = ('<g filter="url(#b4)"><path d="M -20,760 C 20,740 60,748 80,780 L 80,980 L -20,980 Z" fill="#0c1430"/>'
          '<path d="M 30,780 C 26,720 34,690 44,670 C 52,700 50,740 46,780 Z" fill="#1d3a5a"/><path d="M 44,670 C 30,650 40,630 56,640 C 58,654 52,664 44,670 Z" fill="#6aa0d8"/></g>')
    return f'<g clip-path="url(#s2-clipL)">{wall}{cols}{floor}{beamL}{pool}{dust}{dog}{fg}<rect x="-20" y="-20" width="360" height="1000" fill="#203a8a" opacity=".12" style="mix-blend-mode:soft-light"/></g>'

def right_side():
    wall = ('<rect x="200" y="-20" width="360" height="1000" fill="url(#s2-terra)"/>' + bricks(200, 0, 560, 620, '#6e3426')
            # window with sunset view + palm, its light falls down-left
            + '<rect x="372" y="120" width="128" height="170" rx="4" fill="#3a1c1c"/>'
            + '<rect x="380" y="128" width="112" height="154" fill="url(#s2-winSky)"/>'
            + '<circle cx="452" cy="250" r="18" fill="#fff0c8"/>'
            + '<path d="M 380,262 L 420,232 L 458,262 Z" fill="#c96a5a" opacity=".8"/>'
            + f'<g fill="#5a2a36" transform="translate(-6,0)">{palm(418, 286, 110, 6, True, 9)}</g>'
            + '<rect x="380" y="270" width="112" height="12" fill="#c98a5a"/>'
            + '<rect x="366" y="114" width="140" height="10" fill="#a85a3e"/><rect x="366" y="288" width="140" height="10" fill="#7a3a2a"/>'
            # shelf with jars
            + '<rect x="220" y="300" width="130" height="10" fill="#5a2a22"/>' + jar(250, 300, .7, '#b56a42') + jar(290, 300, .55, '#c98a5a') + jar(326, 300, .62, '#9a5a3a'))
    floor = ('<path d="M 200,600 L 560,600 L 560,980 L 200,980 Z" fill="url(#s2-earth)"/>'
             + ''.join(f'<path d="M {x},{y} l 14,-3" stroke="#e0a868" stroke-width="1.4" opacity=".6"/>' for x, y in [(260, 660), (330, 700), (450, 650), (500, 760), (300, 820), (420, 880), (360, 760)]))
    beamR = ('<g class="pass-vol" style="mix-blend-mode:screen"><path d="M 380,130 L 492,130 L 400,660 L 210,660 Z" fill="url(#s2-sunBeam)" filter="url(#b8)"/></g>'
             + '<path d="M 230,610 L 420,610 L 470,680 L 250,690 Z" fill="#ffd9a0" opacity=".28" filter="url(#b8)"/>')
    props = basket(500, 600, 1.0) + basket(250, 606, .8) + jar(536, 604, 1.0, '#a05a36')
    dust = f'<g class="dustdrift" style="animation-duration:18s">{motes(41, (240, 140, 500, 620), 22, "#ffe6c0")}</g>'
    cat = '<g class="s2-catIn">' + contact(398, 640, 84, 9) + cat_sit('translate(392,428) scale(1.22)', pose='lick', filt='litWarmR') + '</g>'
    fg = f'<g filter="url(#b4)">{basket(500, 990, 2.2)}</g>'
    return f'<g clip-path="url(#s2-clipR)">{wall}{floor}{beamR}{props}{dust}{cat}{fg}<rect x="200" y="-20" width="360" height="1000" fill="#7a2a4a" opacity=".1" style="mix-blend-mode:soft-light"/></g>'

def centre():
    rays = ''.join(f'<path d="M 0,0 L {12*__import__("math").cos(a/57.3)*9.5:.1f},{12*__import__("math").sin(a/57.3)*9.5:.1f} L {12*__import__("math").cos((a+6)/57.3)*9.5:.1f},{12*__import__("math").sin((a+6)/57.3)*9.5:.1f} Z" fill="#ffe6a0"/>' for a in range(0, 360, 20))
    split = ('<path d="M 318,-10 L 222,970" stroke="#1a0e14" stroke-width="12" opacity=".5"/>'
             '<path class="s2-split" d="M 318,-10 L 222,970" pathLength="1" stroke="#f6e2b0" stroke-width="5"/>')
    vs = ('<g class="s2-vs"><g transform="translate(272,262)"><g class="spin" style="animation-duration:24s" opacity=".28">' + rays + '</g>'
          '<circle r="52" fill="#120e1c" opacity=".55" filter="url(#b4)" transform="translate(4,6)"/>'
          '<circle r="50" fill="url(#goldG)"/><circle r="42" fill="#1b1430"/><circle r="42" fill="none" stroke="#f4d27a" stroke-width="2"/>'
          f'<text y="16" text-anchor="middle" font-size="44" font-weight="700" fill="#f4d27a" font-family="Inter, sans-serif" letter-spacing="1">VS</text></g></g>')
    def plaque(x, label, cls):
        return f'<g class="{cls}">' + papyrus_card(x, 92, 132, 44, f'<text x="{x+66}" y="121" text-anchor="middle" font-size="20" font-weight="700" fill="#2a1e14" {TH}>{label}</text>') + '</g>'
    return split + vs + plaque(26, 'ฝ่ายหมา', 's2-pl') + plaque(382, 'ฝ่ายแมว', 's2-pr')

def overlay():
    tag = ('<g transform="translate(20,22)"><rect width="132" height="28" rx="14" fill="#1b1424" fill-opacity=".82" stroke="#9b7ae0" stroke-width="1.4"/>'
           f'<text x="66" y="19" text-anchor="middle" font-size="13" font-weight="500" fill="#efe6ff" {TH}>ฉาก 01 · ช็อต 2</text></g>')
    eye = '<g transform="translate(506,36)" opacity=".75"><path d="M -14,0 C -8,-8 8,-8 14,0 C 8,8 -8,8 -14,0 Z" fill="none" stroke="#b18cff" stroke-width="1.8"/><circle r="4" fill="#b18cff"/></g>'
    lines = ['แต่รู้ไหมคะว่า', 'สุนัขเองก็มีความสำคัญไม่แพ้กัน']; top = 712 - (28 + 24) / 2 + 6
    sub = ('<g class="s2-sub" filter="url(#s2-txt)" text-anchor="middle">'
           + ''.join(f'<text x="270" y="{top+i*28:.0f}" font-size="20" font-weight="700" fill="#ffd84a" {TH}>{l}</text>' for i, l in enumerate(lines))
           + f'<text x="270" y="{top+52:.0f}" font-size="13" font-weight="600" fill="#fff" font-family="Inter, sans-serif">But did you know dogs mattered just as much?</text></g>')
    guide = ('<g id="guide"><rect x="0" y="576" width="540" height="144" fill="#ff3b6b" fill-opacity=".12" stroke="#ff3b6b" stroke-dasharray="6 5"/>'
             '<text x="10" y="592" font-size="12" fill="#ff8fab" font-family="Inter, sans-serif">subtitle zone 60–75%</text></g>')
    return tag + eye + sub + guide

SVG_DEFS = '''<defs>
<clipPath id="s2-clipL"><polygon points="%s"/></clipPath><clipPath id="s2-clipR"><polygon points="%s"/></clipPath>
<linearGradient id="s2-lapis" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1838"/><stop offset=".6" stop-color="#1c2c66"/><stop offset="1" stop-color="#243a7a"/></linearGradient>
<linearGradient id="s2-lapisFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22336e"/><stop offset="1" stop-color="#0c1430"/></linearGradient>
<linearGradient id="s2-terra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a2a"/><stop offset=".55" stop-color="#8a4636"/><stop offset="1" stop-color="#a65a3e"/></linearGradient>
<linearGradient id="s2-earth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b87048"/><stop offset="1" stop-color="#5e2e26"/></linearGradient>
<linearGradient id="s2-winSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a8a"/><stop offset=".5" stop-color="#e07a6a"/><stop offset="1" stop-color="#ffc98a"/></linearGradient>
<linearGradient id="s2-sunBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe2b0" stop-opacity="0"/></linearGradient>
<linearGradient id="s2-moonBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>
<filter id="s2-txt" x="-10%%" y="-30%%" width="120%%" height="160%%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.4" result="d"/>
<feFlood flood-color="#160c14"/><feComposite in2="d" operator="in" result="o"/><feGaussianBlur in="o" stdDeviation=".6" result="ob"/>
<feMerge><feMergeNode in="ob"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''' % (SPLIT_L, SPLIT_R)

PAGE_CSS = '''
:root { color-scheme: dark; --stage:#0d0f14; --ink:#c9cbd6; --muted:#7d8191; --line:#2a2e3a; }
* { box-sizing: border-box; min-width: 0; }
html, body { background: var(--stage); color: var(--ink); }
body { font-family: "IBM Plex Sans Thai", system-ui, sans-serif; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 20px 28px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.frame { width: min(100%, 470px, calc((100vh - 110px) * 0.5625)); min-width: 260px; aspect-ratio: 9 / 16; position: relative; overflow: hidden; box-shadow: 0 0 0 1px var(--line), 0 20px 50px rgba(0,0,0,.5); }
.frame svg { display: block; width: 100%; height: 100%; }
#guide { display: none; } .frame.show-guide #guide { display: inline; }
.bar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; justify-content: center; font-size: 13px; color: var(--muted); }
button { font: inherit; font-size: 13px; color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 6px; padding: 8px 14px; cursor: pointer; min-height: 40px; }
button:hover { border-color: var(--muted); } button:focus-visible { outline: 2px solid #b18cff; outline-offset: 2px; } button[aria-pressed="true"] { border-color: #b18cff; color: #fff; }
.cap { font-size: 13px; color: var(--muted); max-width: 470px; text-align: center; margin: 0; }
/* shot timing: 3.28 s (timeline 6.65–9.93 s) */
.anim .s2-dogIn { animation: inL .9s cubic-bezier(.22,1,.36,1) both; }
.anim .s2-catIn { animation: inR .9s .1s cubic-bezier(.22,1,.36,1) both; }
.s2-split { stroke-dasharray: 1; }
.anim .s2-split { animation: draw .5s cubic-bezier(.65,0,.35,1) both; }
.anim .s2-vs { transform-box: fill-box; transform-origin: center; animation: pop .55s .95s cubic-bezier(.34,1.56,.64,1) both; }
.anim .s2-pl { animation: plq .5s 1.3s cubic-bezier(.22,1,.36,1) both; }
.anim .s2-pr { animation: plq .5s 1.5s cubic-bezier(.22,1,.36,1) both; }
.anim .s2-sub { animation: subin .5s .1s cubic-bezier(.22,1,.36,1) both; }
.anim .cam2 { transform-origin: 270px 420px; animation: push2 3.28s linear both; }
@keyframes inL { from { transform: translateX(-280px); } to { transform: none; } }
@keyframes inR { from { transform: translateX(280px); } to { transform: none; } }
@keyframes draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes pop { from { transform: scale(0); opacity: 0; } to { transform: scale(1); opacity: 1; } }
@keyframes plq { from { opacity: 0; transform: translateY(-12px); } to { opacity: 1; transform: none; } }
@keyframes subin { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
@keyframes push2 { from { transform: scale(1); } to { transform: scale(1.04); } }
@media (prefers-reduced-motion: reduce) { .anim * { animation: none !important; } }
'''

SCRIPT = '''<script>
{
  const f = document.getElementById('frame'), g = document.getElementById('gbtn'), m = document.getElementById('motion');
  g.addEventListener('click', () => { const on = f.classList.toggle('show-guide'); g.setAttribute('aria-pressed', on); });
  m.addEventListener('click', () => { const on = f.classList.toggle('anim'); m.setAttribute('aria-pressed', on); });
  document.getElementById('replay').addEventListener('click', () => { f.classList.remove('anim'); void f.offsetWidth; f.classList.add('anim'); m.setAttribute('aria-pressed', 'true'); });
}
</script>'''

def build():
    pic = left_side() + right_side()
    svg = (f'<svg viewBox="0 0 540 960" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ช็อต 2: จอแบ่งทแยง ฝั่งซ้ายหมาดำเทานั่งยืดอกในวิหารสีลาพิส ฝั่งขวาแมวส้มเลียขาในห้องเก็บข้าว ป้าย VS ทองตรงกลาง">'
           f'{SVG_DEFS}<g class="cam2">{pic}{centre()}</g>'
           '<rect width="540" height="960" fill="url(#vig)"/><rect width="540" height="960" filter="url(#stipple)" opacity=".06" style="mix-blend-mode:overlay"/>'
           f'{overlay()}</svg>')
    html = ('<title>อียิปต์ ช็อต 02</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@500;700&family=Inter:wght@500;600;700&display=swap">\n'
            f'<style>{PAGE_CSS}{ANIM_CSS}{EXTRA_CSS}</style>\n{DEFS}{EG_DEFS}\n'
            f'<div class="frame anim" id="frame">{svg}</div>\n'
            '<p class="cap">ฉาก 01 · ช็อต 2 · 0:06.7–0:09.9 (3.3 วินาที) · ตัดชนจากช็อต 1</p>\n'
            '<div class="bar"><button id="replay" type="button">เล่นใหม่</button><button id="motion" type="button" aria-pressed="true">การเคลื่อนไหว</button>'
            '<button id="gbtn" type="button" aria-pressed="false">เส้นช่วงซับ</button></div>\n' + SCRIPT)
    open('shot-02.html', 'w').write(html)
    print('ok', len(html))

if __name__ == '__main__':
    build()
