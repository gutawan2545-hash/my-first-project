"""Phase 03 sheet 6: ENV-06 clothing shop (S03D — Baba: 冬天很冷，袜子很实用。).

Same technique as the approved rooms. A winter-wear shop: cool slate wall with muted walnut fixtures,
a hanging rail of sweaters and coats (pink / purple / burgundy / cream / green), wall cubbies with folded
knits and beanies, a headless mannequin in a Christmas sweater, a fitting room with a plum curtain and a
tall mirror, a snowy shop window and a store tree. Globe pendants give warm-white light.
No socks and no nesting boxes anywhere: PR-SOCKS / PR-NESTBOX are Phase 04 props, so the wooden
table at front-right is left clear for them. Extra (CH-EX option B): one shopper at the rail.

Run: python3 -I tools/env_clothes.py
Out: assets/environments/clothes.svg, clothes-cast.svg, src/generated/env_clothes.ts
"""
import json, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import extras  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, FLOOR, STAND  # noqa: E402
from env_toolshop import place  # noqa: E402

root = ch.root
rnd = random.Random(21)
WOOD, WOOD_D, WOOD_L = '#7a5d50', '#5e463c', '#937261'
KNITS = [('#d995a6', '#c27f92'), ('#8a78b8', '#7363a0'), ('#8e2a3a', '#741f2e'), ('#efe6d6', '#d9cdb8'),
         ('#2d6a52', '#245744'), ('#b9a6d6', '#9c88bf'), ('#b8232f', '#951b26'), ('#9fb0c8', '#8496b0')]

def wall():
    out = rect(0, 0, W, FLOOR, '#686274')
    out += f'<rect width="{W}" height="{FLOOR}" filter="url(#blotch)" opacity="0.3"></rect>'
    out += ''.join(rect(x, 0, 3, FLOOR, '#716b7e') for x in range(0, W, 64))   # board panelling
    out += rect(0, 0, W, 22, '#544e60') + rect(0, FLOOR - 70, W, 70, '#5a5468') + rect(0, FLOOR - 74, W, 6, '#756e84')
    return out

def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorWood)')
    for x in range(-600, 2600, 110):   # herringbone-ish boards in perspective
        out += f'<path d="M{960 + (x - 960) * 0.55:.0f} {FLOOR} L{x} {H}" stroke="#4a362e" stroke-width="2" opacity="0.4"></path>'
    for i, y in enumerate([730, 768, 818, 884, 968]):
        out += f'<path d="M0 {y} L{W} {y}" stroke="#4a362e" stroke-width="{1.4 + i*0.35:.1f}" opacity="0.35"></path>'
    out += f'<ellipse cx="960" cy="870" rx="420" ry="80" fill="#8e2a3a" opacity="0.8"></ellipse>'
    out += f'<ellipse cx="960" cy="870" rx="390" ry="68" fill="none" stroke="#efe6d6" stroke-width="5" opacity="0.6"></ellipse>'
    return out

def garment(x, top, c, cs, kind):
    """A hanging garment on a hanger (front view, cut-out)."""
    out = P(f'M{x-10} {top+4} L{x} {top-6} L{x+10} {top+4}', 'none', ' stroke="#c9bca5" stroke-width="3"')
    if kind == 'coat':
        out += P(f'M{x-26} {top+6} L{x+26} {top+6} L{x+32} {top+150} L{x-32} {top+150} Z', c)
        out += P(f'M{x-26} {top+6} L{x-40} {top+110} L{x-30} {top+112} L{x-18} {top+30} Z', cs)
        out += P(f'M{x+26} {top+6} L{x+40} {top+110} L{x+30} {top+112} L{x+18} {top+30} Z', cs)
        out += rect(x - 2, top + 10, 4, 140, cs)
    else:   # sweater
        out += P(f'M{x-24} {top+6} L{x+24} {top+6} L{x+26} {top+86} L{x-26} {top+86} Z', c)
        out += P(f'M{x-24} {top+6} L{x-38} {top+76} L{x-28} {top+78} L{x-16} {top+28} Z', cs)
        out += P(f'M{x+24} {top+6} L{x+38} {top+76} L{x+28} {top+78} L{x+16} {top+28} Z', cs)
        out += rect(x - 26, top + 78, 52, 8, cs) + P(f'M{x-9} {top+6} C{x-6} {top+16} {x+6} {top+16} {x+9} {top+6} Z', cs)
        if rnd.random() < 0.5:   # little knit motif band
            out += ''.join(P(f'M{x-20+k*10} {top+46} L{x-15+k*10} {top+40} L{x-10+k*10} {top+46} Z', '#f4ece2') for k in range(4))
    return out

def rail():
    """Free-standing clothing rail at left."""
    x0, x1, bar = 300, 760, 300
    out = rect(x0, bar - 6, x1 - x0, 10, '#2f2a33', ' rx="5"')
    out += rect(x0 + 6, bar, 8, FLOOR + 40 - bar, '#2f2a33') + rect(x1 - 14, bar, 8, FLOOR + 40 - bar, '#2f2a33')
    out += rect(x0 - 20, FLOOR + 36, 60, 8, '#2f2a33', ' rx="4"') + rect(x1 - 40, FLOOR + 36, 60, 8, '#2f2a33', ' rx="4"')
    for k, x in enumerate(range(x0 + 50, x1 - 20, 56)):
        c, cs = KNITS[k % len(KNITS)]
        out += garment(x, bar + 4, c, cs, 'coat' if k % 3 == 1 else 'sweater')
    # sign above rail
    out += rect(450, 200, 160, 50, '#efe6d6', ' rx="6"') + rect(528, 178, 4, 22, '#2f2a33')
    out += '<text x="530" y="236" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="30" font-weight="700" text-anchor="middle" fill="#8e2a3a">冬装</text>'
    return out

def cubbies():
    """Wall cubbies with folded knits + beanies (behind centre-right)."""
    x0, y0, cw, chh, cols, rows = 1060, 160, 110, 110, 4, 4
    out = rect(x0 - 14, y0 - 14, cols * cw + 28, rows * chh + 28, WOOD_D) + rect(x0 - 14, y0 - 14, cols * cw + 28, 12, WOOD_L)
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * cw; y = y0 + r * chh
            out += rect(x + 4, y + 4, cw - 8, chh - 8, '#3f3a44')
            k = (r * cols + c) * 3
            if r == 0:   # beanies with pompoms
                for j in range(2):
                    cc, cs = KNITS[(k + j) % len(KNITS)]
                    bx = x + 30 + j * 48
                    out += P(f'M{bx-20} {y+chh-10} C{bx-20} {y+chh-56} {bx+20} {y+chh-56} {bx+20} {y+chh-10} Z', cc) + rect(bx - 22, y + chh - 22, 44, 12, cs, ' rx="4"')
                    out += f'<circle cx="{bx}" cy="{y+chh-58}" r="8" fill="#f4ece2"></circle>'
            else:        # stacks of folded sweaters
                for j in range(3):
                    cc, cs = KNITS[(k + j) % len(KNITS)]
                    fy = y + chh - 10 - (j + 1) * 24
                    out += rect(x + 14, fy, cw - 28, 22, cc, ' rx="4"') + rect(x + 14, fy + 16, cw - 28, 6, cs, ' rx="3"')
    # lower cabinet to the floor
    out += rect(x0 - 14, y0 + rows * chh + 14, cols * cw + 28, FLOOR - (y0 + rows * chh + 14), '#6a5044')
    for c in range(cols):
        out += rect(x0 + c * cw + 8, y0 + rows * chh + 26, cw - 16, FLOOR - (y0 + rows * chh + 40), WOOD) + rect(x0 + c * cw + cw / 2 - 12, y0 + rows * chh + 40, 24, 6, '#c99a4a', ' rx="3"')
    # garland along the top
    w = cols * cw + 28
    out += P(f'M{x0-20} {y0-10} C{x0+w*0.25} {y0+24} {x0+w*0.75} {y0+24} {x0+w-8} {y0-10}', 'none', ' stroke="#2d5e4a" stroke-width="14" stroke-linecap="round"')
    out += ''.join(f'<circle cx="{x0 + 40 + k*90}" cy="{y0 + 10 + (k % 2) * 5}" r="7" fill="{["#b8232f", "#c99a4a", "#e8a7b4", "#8a78b8"][k % 4]}"></circle>' for k in range(5))
    return out

def mannequin():
    """Headless dress-form in a Christmas sweater + scarf, centre-back."""
    cx, top = 880, 300
    out = rect(cx - 4, top + 230, 8, FLOOR - top - 230 - 10, '#2f2a33') + P(f'M{cx-50} {FLOOR-6} L{cx+50} {FLOOR-6} L{cx+40} {FLOOR-16} L{cx-40} {FLOOR-16} Z', '#2f2a33')
    out += rect(cx - 8, top - 26, 16, 30, '#d9cdb8') + f'<ellipse cx="{cx}" cy="{top-26}" rx="12" ry="5" fill="#c9bca5"></ellipse>'
    out += P(f'M{cx-58} {top} L{cx+58} {top} L{cx+66} {top+120} L{cx+58} {top+230} L{cx-58} {top+230} L{cx-66} {top+120} Z', '#2d6a52')
    out += P(f'M{cx+20} {top} L{cx+58} {top} L{cx+66} {top+120} L{cx+58} {top+230} L{cx+30} {top+230} Z', '#245744')
    for row, y in enumerate((top + 70, top + 150)):   # fair-isle bands
        out += rect(cx - 64, y, 128, 26, '#b8232f')
        out += ''.join(P(f'M{cx-56+k*16} {y+20} L{cx-48+k*16} {y+6} L{cx-40+k*16} {y+20} Z', '#f4ece2') for k in range(7))
    out += rect(cx - 58, top + 214, 116, 16, '#245744')
    out += P(f'M{cx-34} {top-4} C{cx-20} {top+20} {cx+20} {top+20} {cx+34} {top-4} L{cx+30} {top+14} C{cx+10} {top+32} {cx-10} {top+32} {cx-30} {top+14} Z', '#8a78b8')   # scarf loop
    out += P(f'M{cx+12} {top+16} L{cx+30} {top+16} L{cx+34} {top+120} L{cx+16} {top+120} Z', '#8a78b8') + P(f'M{cx+16} {top+112} L{cx+34} {top+112} L{cx+34} {top+120} L{cx+16} {top+120} Z', '#b9a6d6')
    return out

def fitting_room_and_window():
    out = ''
    # fitting room far right
    fx0, fx1 = 1600, 1900
    out += rect(fx0 - 14, 120, fx1 - fx0 + 28, FLOOR - 120, WOOD_D) + rect(fx0, 140, fx1 - fx0, FLOOR - 140, '#3f3a44')
    out += rect(fx0 - 20, 130, fx1 - fx0 + 40, 10, '#c99a4a', ' rx="5"')
    for k in range(9):   # curtain folds (left two-thirds drawn)
        x = fx0 + k * 24
        out += P(f'M{x} 140 L{x+24} 140 L{x+26} {FLOOR-6} L{x-2} {FLOOR-6} Z', '#7a4a7a' if k % 2 else '#8c5a8c')
    out += P(f'M{fx0+216} 140 C{fx0+230} 300 {fx0+200} 420 {fx0+214} {FLOOR-6} L{fx0+190} {FLOOR-6} C{fx0+180} 420 {fx0+206} 300 {fx0+196} 140 Z', '#6a3e6a')
    out += rect(fx0 + 234, 200, 50, 360, '#b9c6dc') + P(f'M{fx0+240} 260 L{fx0+270} 220 L{fx0+278} 220 L{fx0+246} 274 Z', '#ffffff', ' opacity="0.35"')
    # shop window between rail sign and cubbies (top)
    x0, x1, y0, y1 = 120, 280, 140, 520
    out += rect(x0 - 14, y0 - 14, x1 - x0 + 28, y1 - y0 + 28, '#efe6d6') + rect(x0, y0, x1 - x0, y1 - y0, 'url(#sky)')
    out += P(f'M{x0} {y1-40} C{x0+60} {y1-60} {x0+110} {y1-40} {x1} {y1-56} L{x1} {y1} L{x0} {y1} Z', '#dfe4ee')
    out += ''.join(f'<circle cx="{rnd.uniform(x0+8, x1-8):.0f}" cy="{rnd.uniform(y0+8, y1-50):.0f}" r="{rnd.choice([1.4, 2, 2.6])}" fill="#eef1f6"></circle>' for _ in range(18))
    out += rect((x0 + x1) / 2 - 4, y0, 8, y1 - y0, '#efe6d6') + rect(x0, 320, x1 - x0, 8, '#efe6d6')
    out += f'<circle cx="{(x0+x1)/2}" cy="{y0+70}" r="44" fill="none" stroke="#2d5e4a" stroke-width="15"></circle>' + P(f'M{(x0+x1)/2-10} {y0+108} L{(x0+x1)/2} {y0+98} L{(x0+x1)/2+10} {y0+108} L{(x0+x1)/2+5} {y0+128} L{(x0+x1)/2} {y0+116} L{(x0+x1)/2-5} {y0+128} Z', '#b8232f')
    # small store tree between rail and window
    cx, top, base = 130, 560, FLOOR
    for y0_, y1_, hw in [(top - 60, top + 30, 40), (top, base - 24, 70)]:
        out += P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx + hw} {y1_} Z', '#2d6a52') + P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx - hw*0.2} {y1_} Z', '#3a7a62')
    out += rect(cx - 10, base - 24, 20, 24, '#7a4f38')
    for i, (x, y) in enumerate([(122, 530), (146, 590), (104, 640), (160, 650)]):
        out += f'<circle cx="{x}" cy="{y}" r="7" fill="{["#e8a7b4", "#8a78b8", "#b8232f", "#c99a4a"][i % 4]}"></circle>'
    return out

def swag():
    """Warm string-light swags across the upper wall + a row of scarves on wall hooks."""
    out = ''
    for xa, xb in ((280, 860), (860, 1590)):
        out += P(f'M{xa} 96 C{xa+(xb-xa)*0.3} 150 {xa+(xb-xa)*0.7} 150 {xb} 96', 'none', ' stroke="#2d5e4a" stroke-width="10" stroke-linecap="round"')
        for k in range(9):
            t = (k + 0.5) / 9; x = xa + (xb - xa) * t; y = 96 + 54 * 4 * t * (1 - t) * 0.75 + 8
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{["#fff1dc", "#e8a7b4", "#fff1dc", "#b9a6d6"][k % 4]}"></circle>' + glow(round(x), round(y), 16, 0.5, 'bulbGlow')
    # scarf hooks between rail and mannequin
    out += rect(640, 168, 120, 8, WOOD_L, ' rx="4"')
    for k, (c, cs) in enumerate([KNITS[0], KNITS[1], KNITS[4]]):
        x = 660 + k * 40
        out += f'<circle cx="{x}" cy="180" r="4" fill="#c99a4a"></circle>' + rect(x - 9, 182, 18, 70 + k * 8, c, ' rx="3"') + rect(x - 9, 240 + k * 8, 18, 6, cs) + ''.join(rect(x - 8 + j * 5, 252 + k * 8, 2, 10, c) for j in range(4))
    return out

def pendants():
    out = ''
    for x in (560, 960, 1330):
        out += rect(x - 1.5, 0, 3, 34, '#2f2a33') + f'<circle cx="{x}" cy="56" r="24" fill="#fff1dc"></circle>' + rect(x - 8, 30, 16, 8, '#c99a4a', ' rx="2"')
        out += P(f'M{x-24} 60 L{x+24} 60 L{x+150} {FLOOR} L{x-150} {FLOOR} Z', '#fff1dc', ' opacity="0.06" style="mix-blend-mode:screen" filter="url(#soft)"')
        out += glow(x, 58, 120, 0.55, 'lampGlow')
    return out

def table():
    """Front-right wooden display table, left CLEAR for PR-SOCKS / PR-NESTBOX (Phase 04)."""
    x0, x1, top = 1250, 1700, 690
    out = f'<ellipse cx="{(x0+x1)/2 + 20}" cy="900" rx="250" ry="16" fill="#1b1220" opacity="0.45" filter="url(#soft)"></ellipse>'
    out += rect(x0, top, x1 - x0, 22, WOOD_L) + rect(x0, top + 22, x1 - x0, 8, WOOD_D)
    out += rect(x0 + 18, top + 30, 26, 870 - top, WOOD) + rect(x1 - 44, top + 30, 26, 870 - top, WOOD)
    out += rect(x0 + 44, top + 30, x1 - x0 - 88, 40, '#6a5044') + rect(x0 + 44, top + 150, x1 - x0 - 88, 14, WOOD_D)
    # lower shelf: a folded plaid blanket at one end only (keeps the top clear)
    out += rect(x0 + 60, top + 118, 130, 32, '#8e2a3a', ' rx="5"') + ''.join(rect(x0 + 60 + k * 26, top + 118, 6, 32, '#b8232f') for k in range(5)) + rect(x0 + 60, top + 130, 130, 5, '#2d6a52')
    # garland + bows on the apron
    out += P(f'M{x0} {top+30} C{x0+110} {top+68} {x1-110} {top+68} {x1} {top+30}', 'none', ' stroke="#2d5e4a" stroke-width="12" stroke-linecap="round"')
    for x in (x0, (x0 + x1) / 2, x1):
        y = top + 32 + (26 if x not in (x0, x1) else 0)
        out += P(f'M{x} {y} C{x-18} {y-14} {x-22} {y+8} {x-4} {y+6} Z M{x} {y} C{x+18} {y-14} {x+22} {y+8} {x+4} {y+6} Z', '#b8232f')
    return out

def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#roomWarm)" style="mix-blend-mode:screen"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)" opacity="0.7"></rect>')

DEFS = EXTRA_DEFS

def scene(people=''):
    base = rect(0, 0, W, FLOOR, '#686274') + rect(0, FLOOR, W, H - FLOOR, '#6b4f44')
    back = wall() + swag() + fitting_room_and_window() + cubbies() + mannequin() + floor()
    return (base + f'<g filter="url(#gouache)">{back}</g>' + pendants()
            + f'<g filter="url(#gouacheFine)">{rail()}</g>'
            + people
            + f'<g filter="url(#gouacheFine)">{table()}</g>'
            + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def people():
    ex_a, ga = extras.ex_a()
    ch.VIEW.update(outfit='out'); bb, gb = ch.baba(); ch.VIEW.update(outfit='home')
    return f'<g opacity="0.96">{place(ex_a, ga, 1460, 790, 0.92)}</g>' + place(bb, gb, 1010, STAND, 1.1)

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    alldefs = f'<defs>{defs}{DEFS}</defs>'
    bg = scene(); wc = scene(people())
    for name, body in (('clothes', bg), ('clothes-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_clothes.ts').write_text('// Generated by tools/env_clothes.py — do not edit by hand.\n'
                                                     f'export const ENV_CLOTHES = {json.dumps(alldefs + bg)};\n'
                                                     f'export const ENV_CLOTHES_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok clothes · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
