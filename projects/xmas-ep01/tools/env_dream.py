"""Phase 03 sheet 7: ENV-08 imagination background (S01 "我想要一部新手机。", S05 "天啊！是手机！").

A dreamy, non-place backdrop in the same gouache + grain technique: lavender-to-rose sky, big soft colour
blooms, out-of-focus bokeh, a few small four-point twinkles (sparse), puffy cream-pink cloud banks and a
soft glowing cloud "stage" in the middle. The stage is left EMPTY: the new phone (PR-PHONE-NEW) is a
Phase 04 prop, and the bubble pop / burst animation (MG-DREAM) is Phase 07.

Three plates:
  dream          full-frame background (S05 cut-in / S01 full-frame dream)
  dream-cast     Xiaoyue standing in the dream (scale check, stage left clear)
  dream-bubble   how it sits as a thought bubble over the approved living room (S05)

Run: python3 -I tools/env_dream.py
Out: assets/environments/dream*.svg, src/generated/env_dream.ts
"""
import json, math, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import env_living as lv  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, STAND  # noqa: E402
from env_toolshop import place  # noqa: E402

root = ch.root

def sky():
    out = rect(0, 0, W, H, 'url(#dreamSky)')
    for cx, cy, r, c, op in [(380, 260, 420, '#b9a6d6', 0.55), (1560, 240, 460, '#e8a7b4', 0.5), (960, 560, 520, '#f6d9cf', 0.35),
                             (220, 820, 380, '#d995a6', 0.4), (1720, 820, 420, '#8a78b8', 0.45)]:
        out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bl{c[1:]})" opacity="{op}"></circle>'
    out += f'<rect width="{W}" height="{H}" filter="url(#blotch)" opacity="0.22"></rect>'
    return out

def rays():
    """Soft fan of light from behind the stage."""
    out = ''
    for k in range(9):
        a = math.radians(-160 + k * 17.5)
        x1, y1 = 960 + 1400 * math.cos(a), 600 + 1400 * math.sin(a)
        x2, y2 = 960 + 1400 * math.cos(a + 0.12), 600 + 1400 * math.sin(a + 0.12)
        out += P(f'M960 600 L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} Z', '#fff4ea', ' opacity="0.05" style="mix-blend-mode:screen" filter="url(#soft)"')
    return out

def bokeh(seed=4):
    rnd = random.Random(seed)
    out = ''
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.6)
        r = rnd.choice([10, 14, 20, 28, 40, 56])
        c = rnd.choice(['#fff1dc', '#f6c6d2', '#d8c8f0', '#ffffff'])
        op = 0.45 if r > 30 else 0.6
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="url(#bk{c[1:]})" opacity="{op}"></circle>'
        if r <= 20 and rnd.random() < 0.5:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*0.45:.1f}" fill="#ffffff" opacity="0.35"></circle>'
    return out

def twinkle(x, y, s, c='#fff6ea', op=0.9):
    return P(f'M{x} {y-s} C{x+s*0.12} {y-s*0.12} {x+s*0.12} {y-s*0.12} {x+s} {y} C{x+s*0.12} {y+s*0.12} {x+s*0.12} {y+s*0.12} {x} {y+s} '
             f'C{x-s*0.12} {y+s*0.12} {x-s*0.12} {y+s*0.12} {x-s} {y} C{x-s*0.12} {y-s*0.12} {x-s*0.12} {y-s*0.12} {x} {y-s} Z', c, f' opacity="{op}"')

def twinkles():
    pts = [(260, 180, 18), (520, 110, 12), (1380, 130, 16), (1690, 330, 20), (760, 300, 10), (1180, 260, 12),
           (140, 520, 14), (1820, 600, 12), (620, 520, 9), (1310, 470, 10)]
    return ''.join(twinkle(x, y, s) + glow(x, y, s * 3, 0.35, 'bulbGlow') for x, y, s in pts)

def cloud(cx, cy, w, h, c, cs, cl):
    """Puffy cut-out cloud: lit top lobes, mid body, shaded underside."""
    out = ''
    lobes = [(-0.38, 0.05, 0.30), (-0.14, -0.25, 0.36), (0.14, -0.18, 0.34), (0.38, 0.04, 0.28)]
    out += f'<ellipse cx="{cx}" cy="{cy + h*0.16:.0f}" rx="{w*0.47:.0f}" ry="{h*0.3:.0f}" fill="{cs}"></ellipse>'
    for dx, dy, r in lobes:
        out += f'<circle cx="{cx + dx*w:.0f}" cy="{cy + dy*h:.0f}" r="{r*h*1.15:.0f}" fill="{c}"></circle>'
    out += f'<ellipse cx="{cx}" cy="{cy + h*0.06:.0f}" rx="{w*0.46:.0f}" ry="{h*0.24:.0f}" fill="{c}"></ellipse>'
    for dx, dy, r in lobes[:2]:
        out += f'<circle cx="{cx + dx*w - r*h*0.25:.0f}" cy="{cy + dy*h - r*h*0.3:.0f}" r="{r*h*0.55:.0f}" fill="{cl}" opacity="0.8"></circle>'
    return out

def clouds_back():
    return (cloud(200, 760, 520, 200, '#e9c6d4', '#c9a2bf', '#f6e2ea') + cloud(1720, 740, 560, 210, '#d9c6ea', '#b6a0cf', '#eee4f6')
            + cloud(640, 860, 460, 170, '#f3d6dc', '#d6aebd', '#fbeaee') + cloud(1300, 880, 520, 180, '#efd3e4', '#cfa9c6', '#f8e8f0'))

def clouds_front():
    return (cloud(80, 1010, 620, 230, '#f6e4e6', '#dcbcc8', '#fff4f4') + cloud(1860, 1000, 640, 240, '#ece0f4', '#cbb8de', '#f8f2fc')
            + cloud(960, 1080, 900, 200, '#f8e8ea', '#e0c4cc', '#fff6f6'))

def stage():
    """Glowing cloud stage, centre. Left EMPTY for PR-PHONE-NEW (Phase 04)."""
    cx, cy = 960, 700
    out = glow(cx, cy - 120, 330, 0.65, 'stageGlow')
    out += cloud(cx, cy, 520, 150, '#fff3ef', '#e6cbd6', '#ffffff')

    # ring of tiny hearts / dots floating round the empty spot
    for k in range(10):
        a = math.radians(k * 36 + 10)
        x, y = cx + 250 * math.cos(a), cy - 170 + 110 * math.sin(a)
        if k % 3 == 0:
            out += P(f'M{x:.0f} {y+8:.0f} C{x-14:.0f} {y-4:.0f} {x-8:.0f} {y-14:.0f} {x:.0f} {y-6:.0f} C{x+8:.0f} {y-14:.0f} {x+14:.0f} {y-4:.0f} {x:.0f} {y+8:.0f} Z', '#e8a7b4', ' opacity="0.85"')
        else:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{5 if k % 2 else 7}" fill="{["#fff1dc", "#d8c8f0"][k % 2]}" opacity="0.8"></circle>'
    return out

def _rg(prefix, c, inner, edge):
    return (f'<radialGradient id="{prefix}{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity="{inner}"></stop>'
            f'<stop offset="0.6" stop-color="{c}" stop-opacity="{inner*0.55:.2f}"></stop><stop offset="1" stop-color="{c}" stop-opacity="{edge}"></stop></radialGradient>')

GRADS = (''.join(_rg('bl', c, 1, 0) for c in ('#b9a6d6', '#e8a7b4', '#f6d9cf', '#d995a6', '#8a78b8'))
         + ''.join(_rg('bk', c, 0.9, 0.15) for c in ('#fff1dc', '#f6c6d2', '#d8c8f0', '#ffffff')))

DEFS = (EXTRA_DEFS + GRADS +
        '<linearGradient id="dreamSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d4c8c"></stop><stop offset="0.55" stop-color="#a77fae"></stop><stop offset="1" stop-color="#e3a9b8"></stop></linearGradient>'
        '<radialGradient id="stageGlow"><stop offset="0" stop-color="#fff4ea" stop-opacity="0.9"></stop><stop offset="1" stop-color="#ffd9e2" stop-opacity="0"></stop></radialGradient>'
        '<clipPath id="dreamCloud"><circle cx="1180" cy="330" r="170"></circle><circle cx="1400" cy="270" r="190"></circle><circle cx="1620" cy="330" r="160"></circle>'
        '<circle cx="1300" cy="470" r="150"></circle><circle cx="1520" cy="480" r="150"></circle><ellipse cx="1400" cy="390" rx="330" ry="170"></ellipse></clipPath>')

def dream(people=''):
    return (f'<g filter="url(#gouache)">{sky()}{clouds_back()}</g>' + rays() + bokeh()
            + f'<g filter="url(#gouacheFine)">{stage()}</g>' + twinkles()
            + people
            + f'<g filter="url(#gouacheFine)">{clouds_front()}</g>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)" opacity="0.35"></rect>'
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def xiaoyue():
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    return re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)

def bubble_plate():
    """Approved living room + Xiaoyue, with the dream inside a thought bubble (S05)."""
    room = lv.scene()
    xy = place(xiaoyue(), 566, 620, lv.STAND, 1.1, '#1d1424')
    # rim: a slightly larger cream copy of the cloud shape behind the clipped dream
    rim = ''.join(f'<circle cx="{x}" cy="{y}" r="{r+14}" fill="#fbf2ea"></circle>' for x, y, r in
                  [(1180, 330, 170), (1400, 270, 190), (1620, 330, 160), (1300, 470, 150), (1520, 480, 150)])
    rim += '<ellipse cx="1400" cy="390" rx="344" ry="184" fill="#fbf2ea"></ellipse>'
    inner = f'<g clip-path="url(#dreamCloud)"><g transform="translate(1040 90) scale(0.375)">{dream()}</g></g>'
    trail = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fbf2ea"></circle>' for x, y, r in [(700, 300, 12), (760, 262, 19), (840, 236, 27)])
    shadow = f'<g transform="translate(14 18)" opacity="0.25" filter="url(#soft)">{rim.replace("#fbf2ea", "#1d1424")}</g>'
    return room + xy + f'<g filter="url(#gouacheFine)">{shadow}{trail}{rim}</g>' + inner

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    alldefs = f'<defs>{defs}{xy_defs}{DEFS}</defs>'
    base = rect(0, 0, W, H, '#5d4c8c')
    bg = base + dream()
    cast = base + dream(place(xiaoyue(), 566, 640, 1065, 1.1, '#5a3d6e'))
    bub = bubble_plate()
    for name, body in (('dream', bg), ('dream-cast', cast), ('dream-bubble', bub)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_dream.ts').write_text('// Generated by tools/env_dream.py — do not edit by hand.\n'
                                                   f'export const ENV_DREAM = {json.dumps(alldefs + bg)};\n'
                                                   f'export const ENV_DREAM_CAST = {json.dumps(alldefs + cast)};\n'
                                                   f'export const ENV_DREAM_BUBBLE = {json.dumps(alldefs + bub)};\n')
    full = alldefs + cast + bub
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok dream · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
