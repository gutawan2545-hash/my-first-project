"""Shot 3 (s01c, 9.93–13.61 s): punch-in on the cat, same granary room as shot 2, still licking its paw
while the narrator asks who would win. Cat from chars.py. Writes shot-03.html. Run: python3 shot03.py"""
from core import DEFS, contact, glow, motes
from chars import EG_DEFS, EXTRA_CSS, cat_sit
from css import ANIM_CSS
from env import jar, palm
from shot02 import bricks, basket, PAGE_CSS, SCRIPT, TH
from script import SUBS, build_timeline

TL = build_timeline()
SHOT = next(s for s in TL['shots'] if s['id'] == 's01c')
T0, T1 = SHOT['t0'], SHOT['t1']
DUR = T1 - T0
# subtitle chunks that fall inside this shot, in shot-local seconds
SUB = [(max(0, a - T0), min(DUR, b - T0), th, en) for a, b, th, en in TL['subs'] if a < T1 and b > T0 and min(b, T1) - max(a, T0) > .3]  # skip carry-over slivers

def room():
    # same room as shot 2's right half, seen closer: blurred wall, window behind the cat's head
    wall = ('<rect x="-40" y="-40" width="620" height="1040" fill="url(#s3-terra)"/>' + bricks(-40, -10, 580, 700, '#6e3426', 6)
            + '<g transform="translate(250,40) scale(1.5)">'
              '<rect x="0" y="0" width="128" height="170" rx="4" fill="#3a1c1c"/><rect x="8" y="8" width="112" height="154" fill="url(#s3-winSky)"/>'
              '<circle cx="80" cy="130" r="18" fill="#fff0c8"/><path d="M 8,142 L 48,112 L 86,142 Z" fill="#c96a5a" opacity=".8"/>'
              f'<g fill="#5a2a36">{palm(40, 166, 110, 6, True, 9)}</g>'
              '<rect x="8" y="150" width="112" height="12" fill="#c98a5a"/><rect x="-6" y="-6" width="140" height="10" fill="#a85a3e"/><rect x="-6" y="168" width="140" height="10" fill="#7a3a2a"/></g>'
            + '<rect x="-40" y="250" width="200" height="12" fill="#5a2a22"/>' + jar(10, 250, 1.0, '#b56a42') + jar(70, 250, .8, '#c98a5a') + jar(126, 250, .9, '#9a5a3a'))
    floor = '<path d="M -40,700 L 580,700 L 580,1000 L -40,1000 Z" fill="url(#s3-earth)"/>'
    props = basket(-10, 712, 1.4) + basket(520, 716, 1.3)
    bg = f'<g filter="url(#b2)">{wall}{floor}{props}</g>'
    beam_ = ('<g class="pass-vol" style="mix-blend-mode:screen"><path d="M 262,52 L 430,52 L 380,780 L 60,780 Z" fill="url(#s3-sunBeam)" filter="url(#b8)"/></g>'
             + glow(380, 200, 300, 'sunGlow', cls='', op=.35))
    dust = (f'<g class="dustdrift" style="animation-duration:16s">{motes(53, (80, 120, 460, 640), 26, "#ffe6c0")}</g>')
    return bg + beam_ + dust

def cat():
    # scale 2.3: head + whole upper body + paws in frame (no floating head), centred slightly left of the window
    return (contact(262, 776, 190, 18) + '<g class="s3-cat">' + cat_sit('translate(258,380) scale(2.3)', pose='lick', filt='litWarmR') + '</g>')

def fg():
    return f'<g filter="url(#b8)">{basket(40, 1010, 2.6)}</g>'

def sub_block(i, th, en):
    lines = th.split('|'); n = len(lines); top = 712 - ((n - 1) * 28 + 24) / 2 + 6
    t = ''.join(f'<text x="270" y="{top+k*28:.0f}" font-size="20" font-weight="700" fill="#ffd84a" {TH}>{l}</text>' for k, l in enumerate(lines))
    t += f'<text x="270" y="{top+(n-1)*28+24:.0f}" font-size="13" font-weight="600" fill="#fff" font-family="Inter, sans-serif">{en}</text>'
    return f'<g class="s3-sub{i}">{t}</g>'

def overlay():
    tag = ('<g transform="translate(20,22)"><rect width="132" height="28" rx="14" fill="#1b1424" fill-opacity=".82" stroke="#9b7ae0" stroke-width="1.4"/>'
           f'<text x="66" y="19" text-anchor="middle" font-size="13" font-weight="500" fill="#efe6ff" {TH}>ฉาก 01 · ช็อต 3</text></g>')
    eye = '<g transform="translate(506,36)" opacity=".75"><path d="M -14,0 C -8,-8 8,-8 14,0 C 8,8 -8,8 -14,0 Z" fill="none" stroke="#b18cff" stroke-width="1.8"/><circle r="4" fill="#b18cff"/></g>'
    subs = '<g filter="url(#s3-txt)" text-anchor="middle">' + ''.join(sub_block(i, th, en) for i, (_, _, th, en) in enumerate(SUB)) + '</g>'
    guide = ('<g id="guide"><rect x="0" y="576" width="540" height="144" fill="#ff3b6b" fill-opacity=".12" stroke="#ff3b6b" stroke-dasharray="6 5"/>'
             '<text x="10" y="592" font-size="12" fill="#ff8fab" font-family="Inter, sans-serif">subtitle zone 60–75%</text></g>')
    return tag + eye + subs + guide

def sub_css():
    out = ''
    for i, (a, b, _, _) in enumerate(SUB):
        pa, pb = a / DUR * 100, b / DUR * 100
        out += (f'.s3-sub{i} {{ opacity: 0; }} .frame:not(.anim) .s3-sub{i} {{ opacity: 1; }}\n'
                f'.anim .s3-sub{i} {{ animation: s3sub{i} {DUR:.2f}s linear both; }}\n'
                f'@keyframes s3sub{i} {{ 0%, {pa:.1f}% {{ opacity: 0; transform: translateY(8px); }} {min(pa+5,pb):.1f}% {{ opacity: 1; transform: none; }} '
                f'{max(pb-1.5,pa):.1f}% {{ opacity: 1; }} {pb:.1f}%, 100% {{ opacity: 0; }} }}\n')
    return out

DEFS3 = '''<defs>
<linearGradient id="s3-terra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a2a"/><stop offset=".55" stop-color="#8a4636"/><stop offset="1" stop-color="#a65a3e"/></linearGradient>
<linearGradient id="s3-earth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b87048"/><stop offset="1" stop-color="#5e2e26"/></linearGradient>
<linearGradient id="s3-winSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a8a"/><stop offset=".5" stop-color="#e07a6a"/><stop offset="1" stop-color="#ffc98a"/></linearGradient>
<linearGradient id="s3-sunBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2b0" stop-opacity="0"/></linearGradient>
<filter id="s3-txt" x="-10%" y="-30%" width="120%" height="160%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.4" result="d"/>
<feFlood flood-color="#160c14"/><feComposite in2="d" operator="in" result="o"/><feGaussianBlur in="o" stdDeviation=".6" result="ob"/>
<feMerge><feMergeNode in="ob"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>'''

CSS3 = f'''
/* shot timing: {DUR:.2f} s (timeline {T0:.2f}–{T1:.2f} s). Punch-in: quick snap zoom, then a slow drift in. */
.anim .cam3 {{ transform-origin: 262px 330px; animation: punch .28s cubic-bezier(.16,1,.3,1) both, drift3 {DUR:.2f}s .28s linear both; }}
@keyframes punch {{ from {{ transform: scale(.86); }} to {{ transform: scale(1); }} }}
@keyframes drift3 {{ from {{ transform: scale(1); }} to {{ transform: scale(1.05); }} }}
@media (prefers-reduced-motion: reduce) {{ .anim * {{ animation: none !important; }} }}
'''

def build():
    svg = (f'<svg viewBox="0 0 540 960" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ช็อต 3: ภาพใกล้แมวส้มในห้องเก็บข้าว ยังนั่งเลียขาอย่างไม่สนใจ แสงพระอาทิตย์ตกส่องจากหน้าต่างด้านหลัง">'
           f'{DEFS3}<g class="cam3">{room()}{cat()}{fg()}</g>'
           '<rect width="540" height="960" fill="#7a2a4a" opacity=".08" style="mix-blend-mode:soft-light"/>'
           '<rect width="540" height="960" fill="url(#vig)"/><rect width="540" height="960" filter="url(#stipple)" opacity=".06" style="mix-blend-mode:overlay"/>'
           f'{overlay()}</svg>')
    html = ('<title>อียิปต์ ช็อต 03</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@500;700&family=Inter:wght@500;600;700&display=swap">\n'
            f'<style>{PAGE_CSS}{ANIM_CSS}{EXTRA_CSS}{CSS3}{sub_css()}</style>\n{DEFS}{EG_DEFS}\n'
            f'<div class="frame anim" id="frame">{svg}</div>\n'
            f'<p class="cap">ฉาก 01 · ช็อต 3 · 0:{T0:04.1f}–0:{T1:04.1f} ({DUR:.1f} วินาที) · ตัดชนจากช็อต 2 แล้วซูมกระแทกเข้าหาแมว</p>\n'
            '<div class="bar"><button id="replay" type="button">เล่นใหม่</button><button id="motion" type="button" aria-pressed="true">การเคลื่อนไหว</button>'
            '<button id="gbtn" type="button" aria-pressed="false">เส้นช่วงซับ</button></div>\n' + SCRIPT)
    open('shot-03.html', 'w').write(html)
    print('ok', len(html), [(round(a, 2), round(b, 2), th) for a, b, th, _ in SUB])

if __name__ == '__main__':
    build()
