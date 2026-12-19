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
    """Bright pastel sky: periwinkle top, lilac, pink, butter-yellow glow at the horizon."""
    out = rect(0, 0, W, H, 'url(#dreamSky)')
    for cx, cy, r, c, op in [(960, 640, 620, 'fff3c4', 0.9), (260, 220, 420, 'c9b8f2', 0.6), (1680, 200, 460, 'f6c1d4', 0.55)]:
        out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bl{c})" opacity="{op}"></circle>'
    return out

def swooshes():
    """Big soft ribbon bands sweeping across the sky (dreamy, not a real place)."""
    bands = [('M-100 330 C300 170 700 430 1100 280 C1400 170 1700 230 2020 130', '#fbeeb0', 90, 0.6),
             ('M-100 500 C380 380 760 560 1180 440 C1500 350 1760 400 2020 330', '#e4d6fa', 60, 0.55),
             ('M1100 90 C1400 20 1700 100 2020 30', '#f8cddd', 60, 0.55)]
    out = ''
    for d, c, w, op in bands:
        out += f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op}"></path>'
        out += f'<path d="{d}" stroke="#ffffff" stroke-width="{w*0.18:.0f}" fill="none" stroke-linecap="round" opacity="0.35" transform="translate(0 {-w*0.28:.0f})"></path>'
    return out

def rays():
    """Soft fan of light from behind the stage."""
    out = ''
    for k in range(9):
        a = math.radians(-160 + k * 17.5)
        x1, y1 = 960 + 1400 * math.cos(a), 600 + 1400 * math.sin(a)
        x2, y2 = 960 + 1400 * math.cos(a + 0.12), 600 + 1400 * math.sin(a + 0.12)
        out += P(f'M960 600 L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} Z', '#fffbe8', ' opacity="0.14" style="mix-blend-mode:screen" filter="url(#soft)"')
    return out

def bokeh(seed=4):
    rnd = random.Random(seed)
    out = ''
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.5)
        r = rnd.choice([10, 14, 20, 28, 40])
        c = rnd.choice(['#fff1dc', '#f6c6d2', '#d8c8f0', '#ffffff'])
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="url(#bk{c[1:]})" opacity="0.5"></circle>'
    return out

def twinkle(x, y, s, c='#fff6ea', op=0.9):
    return P(f'M{x} {y-s} C{x+s*0.12} {y-s*0.12} {x+s*0.12} {y-s*0.12} {x+s} {y} C{x+s*0.12} {y+s*0.12} {x+s*0.12} {y+s*0.12} {x} {y+s} '
             f'C{x-s*0.12} {y+s*0.12} {x-s*0.12} {y+s*0.12} {x-s} {y} C{x-s*0.12} {y-s*0.12} {x-s*0.12} {y-s*0.12} {x} {y-s} Z', c, f' opacity="{op}"')

def star5(x, y, r, c, rot=0):
    """Chunky rounded 5-point star (cut-out), with a lighter facet."""
    pts = ' '.join(f'{x + (r if k % 2 == 0 else r*0.48) * math.sin(math.radians(k*36 + rot)):.1f},{y - (r if k % 2 == 0 else r*0.48) * math.cos(math.radians(k*36 + rot)):.1f}' for k in range(10))
    hi = ' '.join(f'{x + (r if k % 2 == 0 else r*0.48) * 0.55 * math.sin(math.radians(k*36 + rot)) - r*0.12:.1f},{y - (r if k % 2 == 0 else r*0.48) * 0.55 * math.cos(math.radians(k*36 + rot)) - r*0.12:.1f}' for k in range(10))
    return (f'<polygon points="{pts}" fill="{c}" stroke="{c}" stroke-width="{r*0.22:.1f}" stroke-linejoin="round"></polygon>'
            f'<polygon points="{hi}" fill="#ffffff" opacity="0.35"></polygon>')

def twinkles():
    stars = [(250, 170, 34, '#f8d86a', -8), (1700, 300, 40, '#f6a9c4', 12), (560, 90, 22, '#a9b8f5', 5),
             (1420, 110, 26, '#bfe3a8', -14), (150, 520, 24, '#c9b8f2', 10), (1820, 600, 22, '#f8d86a', -6)]
    out = ''.join(star5(x, y, r, c, rot) for x, y, r, c, rot in stars)
    pts = [(760, 300, 14), (1180, 260, 16), (620, 520, 11), (1310, 470, 12), (420, 330, 12), (1560, 470, 14), (900, 140, 12)]
    out += ''.join(twinkle(x, y, s) + glow(x, y, s * 3, 0.35, 'bulbGlow') for x, y, s in pts)
    return out

def cloud(cx, cy, w, h, c, cs, cl, seed=1, deep=None):
    """Full, solid cut-out cumulus: a scalloped top of many round lobes merged on a flat base (one fat mass, no gaps).
    Three flat tones: underside shade, body, and thin lit crescents on the top-left of the lobes."""
    rnd = random.Random(seed)
    n = max(6, int(w / (h * 0.36)))
    lobes = []
    for i in range(n):
        t = i / (n - 1)
        x = cx - w / 2 + w * (0.06 + 0.88 * t) + rnd.uniform(-h * 0.04, h * 0.04)
        bump = math.sin(t * math.pi) ** 0.8
        r = h * (0.20 + 0.30 * bump) * rnd.uniform(0.8, 1.15)
        y = cy - h * (0.02 + 0.36 * bump) + rnd.uniform(-h * 0.05, h * 0.05)
        lobes.append((x, y, r))
    depth = h * 0.42 if not (cy >= 600 if deep is None else deep) else H + 60 - (cy - h * 0.14)       # low clouds run off the bottom: no hard flat underside
    def mass(k=1.0, dy=0.0):
        return (''.join(f'<circle cx="{x:.0f}" cy="{y + dy:.0f}" r="{r*k:.0f}"></circle>' for x, y, r in lobes)
                + f'<rect x="{cx - w*0.47:.0f}" y="{cy - h*0.14 + dy:.0f}" width="{w*0.94:.0f}" height="{depth:.0f}" rx="{h*0.21:.0f}"></rect>')
    dy = -h * 0.1
    out = f'<g fill="#8a6ab0" opacity="0.14" transform="translate(10 {h*0.1:.0f})">{mass()}</g>'          # soft cast shadow
    out += f'<g fill="{cs}">{mass()}</g>'                                                                 # underside
    out += f'<g fill="{c}">{mass(0.96, dy)}</g>'                                                          # body
    # lit crescents: highlight disc, then body colour pushed down-right on top of it
    for x, y, r in lobes:
        if x > cx + w * 0.3 or r < h * 0.24:
            continue
        out += (f'<circle cx="{x - r*0.06:.0f}" cy="{y + dy - r*0.06:.0f}" r="{r*0.86:.0f}" fill="{cl}"></circle>'
                f'<circle cx="{x + r*0.06:.0f}" cy="{y + dy + r*0.1:.0f}" r="{r*0.84:.0f}" fill="{c}"></circle>')
    return out

CL = dict(pink=('#fff0f5', '#eeb2c9', '#ffffff'), lilac=('#f5f0ff', '#bca8ee', '#ffffff'), cream=('#fffaf0', '#f0c7cf', '#ffffff'),
          blue=('#eef2ff', '#a9b6f0', '#ffffff'), rose=('#fbdbe7', '#e39ebc', '#fff3f8'), sky=('#dfe6ff', '#9aa9ec', '#f6f8ff'))

def clouds_back():
    return (cloud(230, 700, 600, 220, *CL['sky'], 3) + cloud(1700, 680, 640, 240, *CL['rose'], 5)
            + cloud(640, 840, 600, 200, *CL['rose'], 7) + cloud(1320, 850, 660, 210, *CL['sky'], 9)
            + cloud(1500, 250, 360, 110, *CL['cream'], 11) + cloud(420, 240, 300, 95, *CL['cream'], 13))

def clouds_front():
    return (cloud(140, 1010, 820, 280, *CL['cream'], 21) + cloud(1800, 1000, 820, 290, *CL['pink'], 23)
            + cloud(960, 1085, 1150, 250, *CL['cream'], 25))

def stage():
    """Glowing cloud stage, centre. Left EMPTY for PR-PHONE-NEW (Phase 04)."""
    cx, cy = 960, 700
    out = glow(cx, cy - 120, 360, 0.75, 'stageGlow')
    out += cloud(cx, cy, 560, 170, '#fffaf4', '#f0cfdc', '#ffffff', 31, deep=False)
    for k in range(10):
        a = math.radians(k * 36 + 10)
        x, y = cx + 260 * math.cos(a), cy - 180 + 110 * math.sin(a)
        if k % 3 == 0:
            out += P(f'M{x:.0f} {y+8:.0f} C{x-14:.0f} {y-4:.0f} {x-8:.0f} {y-14:.0f} {x:.0f} {y-6:.0f} C{x+8:.0f} {y-14:.0f} {x+14:.0f} {y-4:.0f} {x:.0f} {y+8:.0f} Z', '#f28fb0')
        else:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{5 if k % 2 else 7}" fill="{["#f8d86a", "#b9a6ef"][k % 2]}"></circle>'
    return out

def _rg(prefix, c, inner, edge):
    return (f'<radialGradient id="{prefix}{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity="{inner}"></stop>'
            f'<stop offset="0.6" stop-color="{c}" stop-opacity="{inner*0.55:.2f}"></stop><stop offset="1" stop-color="{c}" stop-opacity="{edge}"></stop></radialGradient>')

GRADS = (''.join(_rg('bl', c, 1, 0) for c in ('#fff3c4', '#c9b8f2', '#f6c1d4'))
         + ''.join(_rg('bk', c, 0.9, 0.15) for c in ('#fff1dc', '#f6c6d2', '#d8c8f0', '#ffffff')))

DEFS = (EXTRA_DEFS + GRADS +
        '<linearGradient id="dreamSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ea0ee"></stop><stop offset="0.38" stop-color="#c4b6f2"></stop>'
        '<stop offset="0.68" stop-color="#f3bfd6"></stop><stop offset="1" stop-color="#fde3b4"></stop></linearGradient>'
        '<radialGradient id="stageGlow"><stop offset="0" stop-color="#fffbea" stop-opacity="0.95"></stop><stop offset="1" stop-color="#ffe6ee" stop-opacity="0"></stop></radialGradient>'
        '<clipPath id="dreamCloud"><circle cx="1180" cy="330" r="170"></circle><circle cx="1400" cy="270" r="190"></circle><circle cx="1620" cy="330" r="160"></circle>'
        '<circle cx="1300" cy="470" r="150"></circle><circle cx="1520" cy="480" r="150"></circle><ellipse cx="1400" cy="390" rx="330" ry="170"></ellipse></clipPath>')

def dream(people=''):
    return (f'<g filter="url(#gouache)">{sky()}{swooshes()}</g>' + rays() + bokeh()
            + f'<g filter="url(#gouacheFine)">{clouds_back()}</g>' + twinkles()
            + f'<g filter="url(#gouacheFine)">{stage()}</g>'
            + people
            + f'<g filter="url(#gouacheFine)">{clouds_front()}</g>'
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.3" style="mix-blend-mode:multiply"></rect>')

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
    base = rect(0, 0, W, H, '#bba9ee')
    bg = base + dream()
    cast = base + dream(place(xiaoyue(), 566, 640, 1065, 1.1, '#9a7fc4'))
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
