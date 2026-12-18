"""Phase 03 sheet 3: ENV-03 hardware / tool shop (S03A — Xiaoyue asks the clerk for a price).

Same technique as the approved rooms. Brighter than the home scenes: warm-white pendant lamps.
Christmas dressing: garland with bows, a 圣诞快乐 pennant banner, a small tree on the counter.
Pink + purple: paint cans and toolboxes. No drill and no price tags (PR-DRILL is a Phase 04 prop).
Extras (CH-EX, option B): two shoppers browsing in the background.

Run: python3 -I tools/env_toolshop.py
Out: assets/environments/toolshop.svg, toolshop-cast.svg, src/generated/env_toolshop.ts
"""
import json, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import extras  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, FLOOR, STAND  # noqa: E402
from costume_sheet import xy_out  # noqa: E402

root = ch.root
rnd = random.Random(5)
COUNTER_TOP = 676

def wall():
    out = rect(0, 0, W, FLOOR, '#40556a')
    out += f'<rect width="{W}" height="{FLOOR}" filter="url(#blotch)" opacity="0.3"></rect>'
    out += rect(0, 0, W, 24, '#33465a') + rect(0, FLOOR - 16, W, 18, '#2a3a4c')
    return out

def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorTile)')
    vp = 960
    for x in range(-1200, 3200, 150):
        out += f'<path d="M{vp + (x - vp) * 0.58:.0f} {FLOOR} L{x} {H}" stroke="#5f6676" stroke-width="2" opacity="0.6"></path>'
    for i, y in enumerate([726, 760, 806, 866, 944, 1040]):
        out += f'<path d="M0 {y} L{W} {y}" stroke="#5f6676" stroke-width="{1.4 + i*0.3:.1f}" opacity="0.5"></path>'
    out += P('M14 712 L232 712 L250 750 L0 750 Z', '#7a1e2b', ' opacity="0.9"')                                 # door mat
    out += P('M28 718 L222 718 L236 744 L12 744 Z', 'none', ' stroke="#c99a4a" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"')
    return out

def door():
    x0, x1, y0 = 24, 214, 150
    out = rect(x0 - 12, y0 - 12, x1 - x0 + 24, FLOOR - y0 + 12, '#e6e0d6')
    out += rect(x0, y0, x1 - x0, FLOOR - y0, '#2f5a4a')
    glass = rect(x0 + 18, y0 + 18, x1 - x0 - 36, 330, 'url(#sky)')
    flakes = ''.join(f'<circle cx="{rnd.uniform(x0+24, x1-24):.0f}" cy="{rnd.uniform(y0+24, y0+330):.0f}" r="{rnd.choice([1.4, 2, 2.6])}" fill="#eef1f6"></circle>' for _ in range(16))
    street = rect(x0 + 18, y0 + 300, x1 - x0 - 36, 48, '#dfe4ee') + rect(x0 + 40, y0 + 250, 40, 50, '#1c2548') + rect(x0 + 50, y0 + 262, 8, 10, '#ffd9a0')
    out += glass + street + flakes + rect(x1 - 40, y0 + 400, 12, 46, '#c99a4a', ' rx="5"')
    # little shop bell + wreath on the door
    out += f'<path d="M{(x0+x1)/2} {y0-12} L{(x0+x1)/2} {y0+6}" stroke="#c99a4a" stroke-width="2"></path>' + P(f'M{(x0+x1)/2 - 12} {y0+22} C{(x0+x1)/2 - 12} {y0+4} {(x0+x1)/2 + 12} {y0+4} {(x0+x1)/2 + 12} {y0+22} Z', '#c99a4a')
    out += f'<circle cx="{(x0+x1)/2}" cy="{y0+420}" r="30" fill="none" stroke="#1f4a3a" stroke-width="11"></circle>' + P(f'M{(x0+x1)/2} {y0+446} L{(x0+x1)/2 - 12} {y0+464} L{(x0+x1)/2 + 12} {y0+464} Z', '#b8232f')
    return out

def pegboard():
    x0, y0, x1, y1 = 280, 170, 900, 560
    out = rect(x0, y0, x1 - x0, y1 - y0, '#d9c8a6') + rect(x0, y0, x1 - x0, 10, '#c2b08c')
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#a8956f"></circle>' for x in range(x0 + 16, x1, 26) for y in range(y0 + 22, y1, 26))
    t = ''
    # hammers
    for x, c in [(330, '#b8232f'), (378, '#1f4a3a')]:
        t += rect(x - 5, 220, 10, 120, c, ' rx="4"') + rect(x - 22, 206, 44, 20, '#8a8f9c', ' rx="4"')
    # wrenches
    for i, h in enumerate([110, 130, 150]):
        x = 440 + i * 34
        t += rect(x - 5, 210, 10, h, '#a9adb8', ' rx="5"') + f'<circle cx="{x}" cy="210" r="13" fill="#a9adb8"></circle><circle cx="{x}" cy="204" r="6" fill="#d9c8a6"></circle>'
    # screwdrivers with coloured handles (red, gold, pink, purple, green)
    for i, c in enumerate(['#b8232f', '#c99a4a', '#e8a7b4', '#8a78b8', '#1f4a3a']):
        x = 560 + i * 26
        t += rect(x - 7, 206, 14, 44, c, ' rx="5"') + rect(x - 2, 250, 4, 60, '#a9adb8')
    # hand saw
    t += P('M720 210 L860 210 L860 252 L736 300 Z', '#b9bec8') + P('M690 196 L736 196 L740 246 L694 246 Z', '#7a4f38') + rect(704, 210, 22, 20, '#d9c8a6', ' rx="6"')
    # pliers + tape measure + level
    t += P('M330 400 L346 480 L338 482 L322 404 Z M352 400 L336 480 L344 482 L360 404 Z', '#3a3d48') + '<circle cx="341" cy="402" r="7" fill="#8a8f9c"></circle>'
    t += '<circle cx="430" cy="430" r="30" fill="#8a78b8"></circle><circle cx="430" cy="430" r="12" fill="#5e4f90"></circle>' + rect(452, 446, 26, 8, '#c99a4a')
    t += rect(500, 410, 260, 26, '#1f4a3a', ' rx="4"') + rect(616, 416, 28, 14, '#9edcb0', ' rx="6"') + '<circle cx="630" cy="423" r="4" fill="#ffffff" opacity="0.7"></circle>'
    t += rect(780, 380, 30, 140, '#b8232f', ' rx="6"') + rect(830, 380, 30, 140, '#e8a7b4', ' rx="6"')          # paint rollers' handles / brushes
    t += rect(772, 360, 46, 30, '#f4ece2', ' rx="8"') + rect(822, 360, 46, 30, '#f4ece2', ' rx="8"')
    out += t
    # garland on top with bows
    out += P(f'M{x0-10} {y0+4} C{x0+150} {y0+52} {x1-150} {y0+52} {x1+10} {y0+4}', 'none', ' stroke="#2d5e4a" stroke-width="18" stroke-linecap="round"')
    for x in (x0 - 4, (x0 + x1) / 2, x1 + 4):
        out += P(f'M{x} {y0+20} C{x-22} {y0+4} {x-28} {y0+30} {x-6} {y0+28} Z M{x} {y0+20} C{x+22} {y0+4} {x+28} {y0+30} {x+6} {y0+28} Z', '#b8232f') + f'<circle cx="{x}" cy="{y0+22}" r="6" fill="#9b1d27"></circle>'
    return out

def shelves():
    x0, x1 = 960, 1290
    out = rect(x0, 170, x1 - x0, FLOOR - 170, '#5a3a2a') + rect(x0 + 10, 180, x1 - x0 - 20, FLOOR - 190, '#3a2a1e')
    for y in (300, 430, 560, 690):
        out += rect(x0, y, x1 - x0, 12, '#7a5238')
    # paint cans
    for i, c in enumerate(['#e8a7b4', '#8a78b8', '#b8232f', '#1f4a3a', '#f4ece2']):
        x = x0 + 22 + i * 62
        out += rect(x, 236, 50, 64, c, ' rx="4"') + rect(x, 244, 50, 18, '#f4ece2' if c != '#f4ece2' else '#c99a4a') + rect(x + 4, 230, 42, 8, '#a9adb8', ' rx="3"')
    # boxes
    for i, (w, h, c) in enumerate([(90, 80, '#c49a6c'), (70, 60, '#b8232f'), (80, 96, '#c49a6c'), (60, 70, '#3d64b0')]):
        x = x0 + 18 + sum([90, 70, 80, 60][:i]) + i * 10
        out += rect(x, 430 - h, w, h, c) + rect(x, 430 - h + 8, w, 6, '#000000', ' opacity="0.12"')
    # toolboxes (purple, red, pink)
    for i, c in enumerate(['#8a78b8', '#b8232f', '#e8a7b4']):
        x = x0 + 22 + i * 102
        out += rect(x, 498, 90, 62, c, ' rx="6"') + rect(x + 30, 486, 30, 12, '#3a3d48', ' rx="5"') + rect(x, 520, 90, 5, '#000000', ' opacity="0.18"')
    # coiled ropes / buckets on the bottom shelf
    for i, c in enumerate(['#c99a4a', '#f4ece2', '#1f4a3a']):
        x = x0 + 70 + i * 100
        out += f'<ellipse cx="{x}" cy="660" rx="40" ry="28" fill="{c}"></ellipse><ellipse cx="{x}" cy="660" rx="16" ry="10" fill="#3a2a1e"></ellipse>'
    # garland on top
    out += P(f'M{x0-10} 176 C{x0+80} 216 {x1-80} 216 {x1+10} 176', 'none', ' stroke="#2d5e4a" stroke-width="16" stroke-linecap="round"')
    out += ''.join(f'<circle cx="{x0 + 40 + k*60}" cy="{196 + (k % 2) * 6}" r="7" fill="{["#b8232f", "#c99a4a", "#e8a7b4", "#8a78b8"][k % 4]}"></circle>' for k in range(5))
    return out

def drawers():
    # small-parts drawer cabinet behind the counter
    x0, y0 = 1400, 200
    out = rect(x0, y0, 420, 330, '#6b4532') + rect(x0, y0, 420, 10, '#7a5238')
    for r in range(5):
        for c in range(6):
            x, y = x0 + 12 + c * 68, y0 + 20 + r * 62
            out += rect(x, y, 60, 52, '#7a5238', ' rx="3"') + rect(x + 22, y + 36, 16, 5, '#c99a4a', ' rx="2"') + rect(x + 14, y + 12, 32, 14, '#f4ece2', ' rx="2" opacity="0.85"')
    return out

def banner():
    # 圣诞快乐 pennants across the top
    out = '<path d="M520 60 Q960 120 1400 60" stroke="#2a2433" stroke-width="2.4" fill="none"></path>'
    cols = ['#b8232f', '#1f4a3a', '#e8a7b4', '#8a78b8']
    for i, chh in enumerate('圣诞快乐'):
        t = (i + 0.5) / 4
        x = 520 + t * 880
        y = 60 + 60 * 4 * t * (1 - t) * 0.98 - 4
        out += P(f'M{x-42:.0f} {y:.0f} L{x+42:.0f} {y:.0f} L{x:.0f} {y+92:.0f} Z', cols[i])
        out += f'<text x="{x:.0f}" y="{y+44:.0f}" text-anchor="middle" font-size="34" fill="#f4ece2" font-family="EP Hanzi, sans-serif">{chh}</text>'
    return out

def pendants():
    out = ''
    for x in (420, 960, 1640):
        out += rect(x - 2, 0, 4, 110, '#2a2433') + P(f'M{x-46} 150 L{x+46} 150 L{x+22} 108 L{x-22} 108 Z', '#1f4a3a') + f'<ellipse cx="{x}" cy="150" rx="46" ry="6" fill="#fff1dc"></ellipse>'
        out += P(f'M{x-44} 152 L{x+44} 152 L{x+190} {FLOOR} L{x-190} {FLOOR} Z', '#fff1dc', ' opacity="0.07" style="mix-blend-mode:screen" filter="url(#soft)"')
        out += glow(x, 160, 170, 0.6, 'lampGlow')
    return out

def counter():
    x0, x1 = 1330, 1850
    out = f'<ellipse cx="{(x0+x1)/2 + 20}" cy="906" rx="290" ry="18" fill="#141019" opacity="0.4" filter="url(#soft)"></ellipse>'
    out += rect(x0, COUNTER_TOP, x1 - x0, 900 - COUNTER_TOP, '#7a5238') + rect(x0, COUNTER_TOP + 30, x1 - x0, 6, '#5a3a2a')
    out += ''.join(rect(x, COUNTER_TOP + 50, 150, 130, 'none', ' stroke="#946448" stroke-width="5" rx="4"') for x in (x0 + 24, x0 + 186, x0 + 348))
    out += rect(x0 - 16, COUNTER_TOP - 14, x1 - x0 + 32, 18, '#e6dccb') + rect(x0 - 16, COUNTER_TOP + 2, x1 - x0 + 32, 5, '#b9ab95')
    # garland along the counter front
    out += P(f'M{x0} {COUNTER_TOP+10} C{x0+90} {COUNTER_TOP+60} {x0+170} {COUNTER_TOP+60} {x0+260} {COUNTER_TOP+10} C{x0+350} {COUNTER_TOP+60} {x0+430} {COUNTER_TOP+60} {x1} {COUNTER_TOP+10}', 'none', ' stroke="#2d5e4a" stroke-width="14" stroke-linecap="round"')
    out += ''.join(f'<circle cx="{x0 + 60 + k*100}" cy="{COUNTER_TOP + 40 + (k % 2) * 4}" r="7" fill="{["#b8232f", "#c99a4a", "#e8a7b4", "#8a78b8"][k % 4]}"></circle>' for k in range(5))
    # register + bell + mini tree on the counter
    y = COUNTER_TOP - 14
    out += P(f'M1690 {y} L1820 {y} L1810 {y-56} L1700 {y-56} Z', '#3a3d48') + rect(1712, y - 50, 86, 24, '#9cc8ff', ' opacity="0.7"') + P(f'M1700 {y-56} L1810 {y-56} L1790 {y-96} L1720 {y-96} Z', '#4a4e5a')
    out += P(f'M1440 {y} L1470 {y} C1470 {y-24} 1440 {y-24} 1440 {y} Z', '#c99a4a') + f'<circle cx="1455" cy="{y-26}" r="4" fill="#c99a4a"></circle>'
    out += P(f'M1530 {y} L1556 {y-64} L1582 {y} Z', '#1f4a3a') + P(f'M1536 {y-24} L1556 {y-72} L1576 {y-24} Z', '#2d6a52') + f'<circle cx="1556" cy="{y-74}" r="5" fill="#c99a4a"></circle><circle cx="1548" cy="{y-28}" r="3.4" fill="#e8a7b4"></circle><circle cx="1566" cy="{y-40}" r="3.4" fill="#b8232f"></circle>'
    return out

def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#roomWarm)" style="mix-blend-mode:screen"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)" opacity="0.8"></rect>')

DEFS = (EXTRA_DEFS +
        '<linearGradient id="floorTile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7686"></stop><stop offset="1" stop-color="#8d93a2"></stop></linearGradient>')

def scene(people=''):
    base = rect(0, 0, W, FLOOR, '#40556a') + rect(0, FLOOR, W, H - FLOOR, '#6f7686')
    back = wall() + door() + pegboard() + shelves() + drawers() + floor()
    return (base + f'<g filter="url(#gouache)">{back}</g>' + banner() + pendants()
            + people
            + f'<g filter="url(#gouacheFine)">{counter()}</g>'
            + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def place(g, ground, x, feet, sc, shade='#141019'):
    return (f'<ellipse cx="{x+8}" cy="{feet+4}" rx="{68*sc:.0f}" ry="{9*sc:.0f}" fill="{shade}" opacity="0.4" filter="url(#soft)"></ellipse>'
            f'<g transform="translate({x - 200*sc:.1f} {feet - ground*sc:.1f}) scale({sc:.3f})">{g}</g>')

def people():
    ex_a, ga = extras.ex_a(); ex_b, gb = extras.ex_b()
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_g = xy_out(re.search(r'</defs>(.*)</svg>', xy, re.S).group(1))
    cl, gcl = ch.clerk()
    back_people = place(ex_a, ga, 560, 790, 0.92) + place(ex_b, gb, 1200, 800, 0.92)
    return (f'<g opacity="0.96">{back_people}</g>'
            + place(cl, gcl, 1590, 860, 1.06)
            + place(xy_g, 566, 880, STAND, 1.1))

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    alldefs = f'<defs>{defs}{xy_defs}{DEFS}</defs>'
    bg = scene(); wc = scene(people())
    for name, body in (('toolshop', bg), ('toolshop-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_toolshop.ts').write_text('// Generated by tools/env_toolshop.py — do not edit by hand.\n'
                                                      f'export const ENV_TOOLSHOP = {json.dumps(alldefs + bg)};\n'
                                                      f'export const ENV_TOOLSHOP_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok toolshop · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
