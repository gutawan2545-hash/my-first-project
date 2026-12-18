"""Phase 03 sheet 4: ENV-04 cosmetics shop (S03B — Didi picks a lipstick colour).

Same technique as the approved rooms. A brighter boutique in mauve / dusty pink / ivory, balanced with
forest-green garlands so it is not all pink. Bright warm-white spots + a bulb-framed mirror.
No lipstick set on the table (PR-LIPSTICK is a Phase 04 prop) — the display table is left clear for it.
Extra (CH-EX option B): one shopper browsing the wall.

Run: python3 -I tools/env_cosmetics.py
Out: assets/environments/cosmetics.svg, cosmetics-cast.svg, src/generated/env_cosmetics.ts
"""
import json, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import extras  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, FLOOR, STAND  # noqa: E402
from env_toolshop import place  # noqa: E402

root = ch.root
rnd = random.Random(9)
PINKS = ['#b8232f', '#c9535a', '#e07a80', '#e8a7b4', '#a24a6e', '#8a78b8', '#7a1e2b', '#d995a6']

def wall():
    out = rect(0, 0, W, FLOOR, '#7d6478')
    out += f'<rect width="{W}" height="{FLOOR}" filter="url(#blotch)" opacity="0.3"></rect>'
    out += ''.join(rect(x, 0, 4, FLOOR, '#8b7186') for x in range(0, W, 96))
    out += rect(0, 0, W, 24, '#6a5266') + rect(0, FLOOR - 16, W, 18, '#4f3c4c')
    return out

def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorMauve)')
    vp = 960
    for x in range(-1200, 3200, 160):
        out += f'<path d="M{vp + (x - vp) * 0.58:.0f} {FLOOR} L{x} {H}" stroke="#6f6070" stroke-width="2" opacity="0.5"></path>'
    for i, y in enumerate([728, 764, 812, 874, 952, 1048]):
        out += f'<path d="M0 {y} L{W} {y}" stroke="#6f6070" stroke-width="{1.4 + i*0.3:.1f}" opacity="0.45"></path>'
    out += '<ellipse cx="960" cy="760" rx="560" ry="40" fill="#fff1dc" opacity="0.10" style="mix-blend-mode:screen"></ellipse>'   # polished floor sheen
    return out

def door_and_tree():
    x0, x1, y0 = 24, 224, 150
    out = rect(x0 - 12, y0 - 12, x1 - x0 + 24, FLOOR - y0 + 12, '#efe6d6')
    out += rect(x0, y0, x1 - x0, FLOOR - y0, 'url(#sky)')
    out += rect(x0, FLOOR - 70, x1 - x0, 70, '#dfe4ee') + ''.join(f'<circle cx="{rnd.uniform(x0+10, x1-10):.0f}" cy="{rnd.uniform(y0+10, FLOOR-80):.0f}" r="{rnd.choice([1.4, 2, 2.6])}" fill="#eef1f6"></circle>' for _ in range(22))
    out += rect((x0 + x1) / 2 - 4, y0, 8, FLOOR - y0, '#efe6d6') + rect(x0 + 70, 400, 10, 70, '#c99a4a', ' rx="4"') + rect(x1 - 80, 400, 10, 70, '#c99a4a', ' rx="4"')
    # themed tree: white-ish green with pink + purple baubles
    cx, top, base = 330, 300, FLOOR
    for y0_, y1_, hw in [(top, top + 120, 54), (top + 70, top + 230, 86), (top + 160, base - 30, 118)]:
        out += P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx + hw} {y1_} Z', '#2d6a52') + P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx - hw*0.2} {y1_} Z', '#3a7a62')
    out += rect(cx - 14, base - 30, 28, 30, '#7a4f38')
    for i, (x, y) in enumerate([(318, 380), (348, 420), (300, 470), (360, 500), (326, 560), (280, 600), (380, 610)]):
        out += f'<circle cx="{x}" cy="{y}" r="9" fill="{["#e8a7b4", "#8a78b8", "#f4ece2", "#c99a4a"][i % 4]}"></circle>'
    out += P(f'M{cx} {top-20} L{cx+7} {top-4} L{cx+22} {top-4} L{cx+10} {top+6} L{cx+15} {top+22} L{cx} {top+12} L{cx-15} {top+22} L{cx-10} {top+6} L{cx-22} {top-4} L{cx-7} {top-4} Z', '#c99a4a')
    return out

def wall_units():
    out = ''
    for ux in (470, 1380):
        uw = 380
        out += rect(ux, 170, uw, FLOOR - 170, '#efe6d6') + rect(ux + 12, 182, uw - 24, FLOOR - 194, '#f6efe4')
        out += rect(ux, 170, uw, 16, '#c99a4a')
        for r, y in enumerate((250, 330, 410, 490)):
            out += rect(ux + 12, y, uw - 24, 8, '#d9cdb8')
            for k in range(13):
                x = ux + 26 + k * 26
                c = PINKS[(k + r * 3) % len(PINKS)]
                if r % 2 == 0:   # lipsticks
                    out += rect(x, y - 34, 12, 22, '#2a2a33', ' rx="2"') + P(f'M{x+1} {y-34} L{x+11} {y-34} L{x+11} {y-44} L{x+1} {y-40} Z', c)
                    out += rect(x - 1, y - 14, 14, 14, '#c99a4a', ' rx="2"')
                else:            # little bottles / palettes
                    out += rect(x, y - 30, 16, 30, c, ' rx="5"') + rect(x + 4, y - 38, 8, 9, '#c99a4a', ' rx="2"')
        # lower cupboard
        out += rect(ux + 12, 520, uw - 24, FLOOR - 532, '#e2d7c4') + rect(ux + uw / 2 - 2, 530, 4, FLOOR - 552, '#c9bca5')
        out += rect(ux + uw / 2 - 30, 600, 16, 6, '#c99a4a', ' rx="3"') + rect(ux + uw / 2 + 14, 600, 16, 6, '#c99a4a', ' rx="3"')
        # garland on top
        out += P(f'M{ux-8} 176 C{ux+100} 218 {ux+uw-100} 218 {ux+uw+8} 176', 'none', ' stroke="#2d5e4a" stroke-width="16" stroke-linecap="round"')
        out += ''.join(f'<circle cx="{ux + 50 + k*70}" cy="{198 + (k % 2) * 6}" r="7" fill="{["#b8232f", "#c99a4a", "#e8a7b4", "#8a78b8"][k % 4]}"></circle>' for k in range(5))
    return out

def mirror_station():
    cx, top = 1115, 180
    out = rect(cx - 150, top, 300, 330, '#c99a4a', ' rx="150"') + rect(cx - 134, top + 16, 268, 300, '#b9c6dc', ' rx="134"')
    out += P(f'M{cx-110} {top+90} L{cx-60} {top+40} L{cx-40} {top+40} L{cx-100} {top+110} Z', '#ffffff', ' opacity="0.35"')
    for k in range(11):   # bulbs around the mirror
        a = 3.1416 * (k / 10)
        x = cx - 150 * __import__('math').cos(a); y = top + 150 - 150 * __import__('math').sin(a)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#fff1dc"></circle>' + glow(round(x), round(y), 26, 0.7, 'bulbGlow')
    # vanity ledge + stool
    out += rect(cx - 190, 516, 380, 20, '#efe6d6') + rect(cx - 190, 536, 380, 8, '#c9bca5')
    out += rect(cx - 170, 544, 14, FLOOR - 544, '#c9bca5') + rect(cx + 156, 544, 14, FLOOR - 544, '#c9bca5')
    out += f'<ellipse cx="{cx}" cy="640" rx="56" ry="14" fill="#d995a6"></ellipse>' + rect(cx - 6, 646, 12, FLOOR - 650, '#c99a4a')
    # lips sign above
    out += P(f'M{cx-46} 132 C{cx-30} 108 {cx-10} 112 {cx} 122 C{cx+10} 112 {cx+30} 108 {cx+46} 132 C{cx+26} 156 {cx-26} 156 {cx-46} 132 Z', '#b8232f')
    out += P(f'M{cx-46} 132 C{cx-20} 138 {cx+20} 138 {cx+46} 132', 'none', ' stroke="#7a1e2b" stroke-width="3"') + glow(cx, 132, 90, 0.4, 'pinkGlow')
    return out

def display_table():
    x0, x1, top = 1180, 1660, 640
    out = f'<ellipse cx="{(x0+x1)/2 + 18}" cy="866" rx="260" ry="16" fill="#1b1220" opacity="0.4" filter="url(#soft)"></ellipse>'
    out += rect(x0, top, x1 - x0, 20, '#f6efe4') + rect(x0, top + 20, x1 - x0, 8, '#d9cdb8')
    out += rect(x0 + 20, top + 28, x1 - x0 - 40, 190, '#d995a6') + ''.join(rect(x, top + 40, 4, 166, '#c77f92') for x in range(x0 + 60, x1 - 40, 40))
    out += rect(x0 + 20, top + 212, x1 - x0 - 40, 10, '#c99a4a')
    # empty tester trays (the hero lipstick set arrives in Phase 04)
    out += rect(x0 + 40, top - 10, 150, 10, '#efe6d6', ' rx="3"') + rect(x1 - 190, top - 10, 150, 10, '#efe6d6', ' rx="3"')
    # garland skirt with bows
    out += P(f'M{x0} {top+30} C{x0+80} {top+70} {x0+160} {top+70} {x0+240} {top+30} C{x0+320} {top+70} {x0+400} {top+70} {x1} {top+30}', 'none', ' stroke="#2d5e4a" stroke-width="12" stroke-linecap="round"')
    for x in (x0, x0 + 240, x1):
        out += P(f'M{x} {top+30} C{x-18} {top+16} {x-22} {top+38} {x-4} {top+36} Z M{x} {top+30} C{x+18} {top+16} {x+22} {top+38} {x+4} {top+36} Z', '#b8232f')
    return out

def spots():
    out = ''
    for x in (480, 860, 1240, 1620):
        out += rect(x - 22, 24, 44, 14, '#efe6d6', ' rx="6"') + f'<ellipse cx="{x}" cy="40" rx="18" ry="5" fill="#fff1dc"></ellipse>'
        out += P(f'M{x-18} 40 L{x+18} 40 L{x+120} {FLOOR} L{x-120} {FLOOR} Z', '#fff1dc', ' opacity="0.06" style="mix-blend-mode:screen" filter="url(#soft)"')
        out += glow(x, 50, 120, 0.5, 'lampGlow')
    return out

def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#roomWarm)" style="mix-blend-mode:screen"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)" opacity="0.7"></rect>')

DEFS = (EXTRA_DEFS +
        '<linearGradient id="floorMauve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7a8a"></stop><stop offset="1" stop-color="#a596a4"></stop></linearGradient>'
        '<radialGradient id="pinkGlow"><stop offset="0" stop-color="#f6a9bf" stop-opacity="0.7"></stop><stop offset="1" stop-color="#f6a9bf" stop-opacity="0"></stop></radialGradient>')

def scene(people=''):
    base = rect(0, 0, W, FLOOR, '#7d6478') + rect(0, FLOOR, W, H - FLOOR, '#8a7a8a')
    back = wall() + door_and_tree() + wall_units() + mirror_station() + floor()
    return (base + f'<g filter="url(#gouache)">{back}</g>' + spots()
            + people
            + f'<g filter="url(#gouacheFine)">{display_table()}</g>'
            + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def people():
    ex_c, gc = extras.ex_c()
    ch.VIEW.update(outfit='out'); dd, gd = ch.didi(); ch.VIEW.update(outfit='home')
    return place(ex_c, gc, 640, 790, 0.92) + place(dd, gd, 960, STAND, 1.1 * 0.9 * 566 / 508 * 508 / 566)

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    alldefs = f'<defs>{defs}{DEFS}</defs>'
    bg = scene(); wc = scene(people())
    for name, body in (('cosmetics', bg), ('cosmetics-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_cosmetics.ts').write_text('// Generated by tools/env_cosmetics.py — do not edit by hand.\n'
                                                       f'export const ENV_COSMETICS = {json.dumps(alldefs + bg)};\n'
                                                       f'export const ENV_COSMETICS_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok cosmetics · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
