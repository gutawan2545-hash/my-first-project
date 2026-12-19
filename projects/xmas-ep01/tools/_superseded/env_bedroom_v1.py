"""Phase 03 sheet 2: ENV-07 Gege's bedroom (S03E — where he secretly swaps the gifts).

Same technique as the approved living room (tools/env_living.py): front view, gouache / grain / paper filters.
Mood: later at night and a little sneaky — dimmer room, key light from the desk lamp, a warm wedge of hallway
light through the door left ajar, cool window light. Pink + purple come from the curtains and fairy lights.
No story props (phone box, soap, numbered gifts): those are Phase 04.

Run: python3 -I tools/env_bedroom.py
Out: assets/environments/bedroom-gege.svg, bedroom-gege-cast.svg, src/generated/env_bedroom.ts
"""
import json, math, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, FLOOR, STAND  # noqa: E402

root = ch.root
rnd = random.Random(31)

def wall():
    out = rect(0, 0, W, FLOOR, '#323d5c')
    out += f'<rect width="{W}" height="{FLOOR}" filter="url(#blotch)" opacity="0.35"></rect>'
    out += rect(0, 0, W, 26, '#28314d') + rect(0, 26, W, 5, '#3d4a6e')
    out += rect(0, FLOOR - 18, W, 20, '#222a42')
    return out

def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorOak)')
    vp = 960
    for x in range(-900, 2900, 110):
        out += f'<path d="M{vp + (x - vp) * 0.62:.0f} {FLOOR} L{x} {H}" stroke="#3f2c22" stroke-width="2" opacity="0.5"></path>'
    # round rug, forest green with ivory rings
    out += '<ellipse cx="960" cy="905" rx="430" ry="104" fill="#120e18" opacity="0.35" filter="url(#soft)"></ellipse>'
    out += '<ellipse cx="960" cy="898" rx="420" ry="98" fill="#1f4a3a"></ellipse>'
    out += '<ellipse cx="960" cy="898" rx="376" ry="84" fill="none" stroke="#f4ece2" stroke-width="5" opacity="0.8"></ellipse>'
    out += '<ellipse cx="960" cy="898" rx="300" ry="64" fill="none" stroke="#2d6a52" stroke-width="16"></ellipse>'
    out += '<ellipse cx="960" cy="898" rx="200" ry="40" fill="none" stroke="#f4ece2" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round"></ellipse>'
    return out

def window():
    x0, y0, x1, y1 = 300, 140, 600, 420
    sky = rect(x0, y0, x1 - x0, y1 - y0, 'url(#sky)')
    city = ''.join(rect(x, y, w, y1 - y, '#1a2244') for x, y, w in [(300, 330, 60), (356, 300, 44), (396, 352, 70), (462, 286, 52), (510, 340, 48), (556, 316, 44)])
    lit = ''.join(rect(x, y, 7, 9, '#ffd9a0', ' opacity="0.8"') for x, y in [(312, 344), (326, 362), (368, 316), (370, 340), (410, 368), (476, 302), (490, 326), (476, 350), (522, 356), (566, 332)])
    caps = ''.join(rect(x, y - 4, w, 6, '#dfe4ee') for x, y, w in [(300, 330, 60), (356, 300, 44), (396, 352, 70), (462, 286, 52), (510, 340, 48), (556, 316, 44)])
    flakes = ''.join(f'<circle cx="{rnd.uniform(x0+6, x1-6):.0f}" cy="{rnd.uniform(y0+6, y1-20):.0f}" r="{rnd.choice([1.4, 2, 2.8])}" fill="#eef1f6" opacity="{rnd.choice([0.55, 0.8, 1])}"></circle>' for _ in range(36))
    clip = f'<defs><clipPath id="winBed"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"></rect></clipPath></defs>'
    glass = f'{clip}<g clip-path="url(#winBed)">{sky}{city}{caps}{lit}{flakes}</g>'
    frame = (f'<rect x="{x0-12}" y="{y0-12}" width="{x1-x0+24}" height="{y1-y0+24}" fill="none" stroke="#dcd6cc" stroke-width="14"></rect>'
             f'<path d="M{(x0+x1)/2} {y0} L{(x0+x1)/2} {y1}" stroke="#dcd6cc" stroke-width="9"></path>'
             + rect(x0 - 28, y1 + 10, x1 - x0 + 56, 14, '#e6e0d6'))
    # lavender curtains, straight panels
    cur = ''
    for xa in (x0 - 78, x1 + 22):
        cur += rect(xa, 118, 56, 330, '#8a78b8') + ''.join(f'<path d="M{xa + k} 124 L{xa + k} 444" stroke="#6f5f9c" stroke-width="4"></path>' for k in (14, 30, 44))
    cur += rect(x0 - 92, 110, x1 - x0 + 184, 8, '#2a2a33')
    return glass + frame + cur

def bed():
    out = P('M60 470 C60 444 80 434 104 434 L556 434 C580 434 600 444 600 470 L600 704 L60 704 Z', '#5a4a6e')           # headboard
    out += P('M80 470 C80 456 92 452 104 452 L556 452 C568 452 580 456 580 470 L580 560 L80 560 Z', '#6b5a82')
    out += ''.join(f'<path d="M{x} 460 L{x} 556" stroke="#5a4a6e" stroke-width="3"></path>' for x in range(150, 560, 70))
    out += P('M40 600 L620 600 L640 770 L20 770 Z', '#e9e3d8')                                                              # mattress / sheet
    out += P('M100 560 C100 540 120 534 150 536 L290 542 C312 544 318 560 314 584 L306 610 L104 606 Z', '#f4ece2')           # pillows
    out += P('M350 546 C352 532 372 526 400 528 L520 532 C548 534 556 548 552 570 L546 606 L350 606 Z', '#d9d2c6')
    duvet = 'M30 640 C120 616 520 616 630 640 L650 790 L10 790 Z'
    out += P(duvet, '#3d64b0') + P('M30 640 C120 616 520 616 630 640 L632 662 C520 640 120 640 28 662 Z', '#5a7cc2')
    out += f'<defs><clipPath id="duvet"><path d="{duvet}"></path></clipPath></defs><g clip-path="url(#duvet)">' + ''.join(ch.flake(x, y, 9, '#f4ece2', 2) for x in range(70, 640, 80) for y in (690, 750)) + '</g>'
    out += P('M10 790 L650 790 L650 800 L10 800 Z', '#2f5196')
    out += rect(22, 800, 16, 18, '#2e2420') + rect(620, 800, 16, 18, '#2e2420')
    return out

def fairy_lights():
    # purple + warm-white lights draped over the headboard
    out = '<path d="M70 440 Q180 486 330 444 Q470 486 590 440" stroke="#2a2433" stroke-width="2.2" fill="none"></path>'
    for i in range(1, 22):
        t = i / 22
        x = 70 + t * 520
        seg = (t * 2) % 1
        y = 442 + 40 * 4 * seg * (1 - seg) * 0.95
        c = '#c9b6ff' if i % 2 else '#ffe8c2'
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{c}"></circle>' + glow(round(x), round(y), 20, 0.7, 'purpleGlow' if i % 2 else 'bulbGlow')
    return out

def desk():
    x0, x1, top = 780, 1240, 568
    out = rect(x0, top, x1 - x0, 16, '#7a5238') + rect(x0, top, x1 - x0, 5, '#946448')
    out += rect(x0 + 10, top + 16, 16, FLOOR - top - 16, '#5a3a2a') + rect(x1 - 26, top + 16, 16, FLOOR - top - 16, '#5a3a2a')
    out += rect(x1 - 170, top + 16, 144, 76, '#6b4532') + rect(x1 - 170, top + 52, 144, 3, '#4a2f22') + rect(x1 - 108, top + 30, 20, 5, '#c99a4a', ' rx="2"') + rect(x1 - 108, top + 66, 20, 5, '#c99a4a', ' rx="2"')
    # chair (back to us is not allowed by the front-only rule for characters; furniture is fine)
    out += P('M930 600 C930 586 940 580 952 580 L1068 580 C1080 580 1090 586 1090 600 L1090 664 L930 664 Z', '#3a3d48') + rect(944, 664, 132, 14, '#2c2f38') + rect(1004, 678, 12, 26, '#2c2f38') + P('M960 704 L1060 704 L1052 694 L968 694 Z', '#2c2f38')
    # desk lamp (key light)
    lx = 820
    out += P(f'M{lx-24} {top} L{lx+24} {top} L{lx+18} {top-8} L{lx-18} {top-8} Z', '#2a2a33')
    out += f'<path d="M{lx} {top-8} L{lx+18} {top-70} L{lx+60} {top-96}" stroke="#2a2a33" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
    out += P(f'M{lx+40} {top-112} L{lx+96} {top-96} L{lx+84} {top-70} L{lx+40} {top-84} Z', '#b8232f')
    out += P(f'M{lx+56} {top-76} L{lx+82} {top-70} L{lx+150} {top} L{lx+40} {top} Z', '#ffd9b0', ' opacity="0.16" style="mix-blend-mode:screen" filter="url(#soft)"')
    out += f'<ellipse cx="{lx+96}" cy="{top+2}" rx="70" ry="7" fill="#ffd9b0" opacity="0.35" style="mix-blend-mode:screen"></ellipse>'
    # laptop + mug + mini tree
    out += P('M1010 566 L1150 566 L1140 488 L1020 488 Z', '#2a2a33') + P('M1026 494 L1134 494 L1126 560 L1034 560 Z', '#3d5a8a') + rect(996, 564, 168, 6, '#4a4e5a')
    out += P('M1040 516 L1060 504 L1080 516 L1100 504 L1120 516', 'none', ' stroke="#9cc8ff" stroke-width="3" opacity="0.6"')
    out += rect(1180, 538, 28, 30, '#f4ece2', ' rx="4"') + P('M1208 546 C1222 546 1222 562 1208 560', 'none', ' stroke="#f4ece2" stroke-width="4"') + rect(1180, 546, 28, 6, '#b8232f')
    out += P('M930 566 L946 520 L962 566 Z', '#1f4a3a') + P('M934 548 L946 512 L958 548 Z', '#2d6a52') + rect(940, 566, 12, 2, '#7a4f38') + '<circle cx="946" cy="510" r="4" fill="#c99a4a"></circle><circle cx="942" cy="540" r="3" fill="#e8a7b4"></circle><circle cx="952" cy="530" r="3" fill="#b8232f"></circle>'
    # wrapping-paper roll leaning on the desk (set dressing only)
    out += f'<g transform="rotate(-14 1262 640)">' + rect(1250, 560, 26, 146, '#b8232f', ' rx="6"') + ''.join(f'<circle cx="{1256 + (k % 2) * 12}" cy="{572 + k * 14}" r="2.4" fill="#c99a4a"></circle>' for k in range(10)) + '<ellipse cx="1263" cy="560" rx="13" ry="4" fill="#8e1b24"></ellipse></g>'
    return out

def shelf_and_board():
    out = ''
    # cork board with notes (no readable text, no spoilers)
    out += rect(806, 238, 236, 156, '#a87e56', ' rx="6"') + rect(814, 246, 220, 140, '#c49a6c', ' rx="4"')
    for x, y, w, h, c, r in [(830, 262, 52, 46, '#f2c46d', -4), (896, 258, 60, 44, '#e8a7b4', 3), (968, 266, 50, 56, '#f4ece2', -2), (838, 322, 70, 48, '#9edcb0', 2), (930, 326, 56, 44, '#c9b6ff', -3)]:
        out += f'<g transform="rotate({r} {x + w/2} {y + h/2})">{rect(x, y, w, h, c)}<circle cx="{x + w/2}" cy="{y + 6}" r="4" fill="#b8232f"></circle></g>'
    # shelf with books, controller, small figure
    out += rect(1080, 300, 180, 12, '#7a5238') + rect(1080, 312, 180, 4, '#4a2f22')
    for i, (w, h, c) in enumerate([(18, 70, '#b8232f'), (14, 60, '#3d64b0'), (20, 74, '#1f4a3a'), (16, 64, '#c99a4a'), (22, 56, '#8a78b8')]):
        out += rect(1090 + sum(v[0] + 3 for v in [(18,), (14,), (20,), (16,), (22,)][:i]), 300 - h, w, h, c)
    out += P('M1196 296 C1196 284 1210 280 1220 288 L1232 288 C1242 280 1256 284 1256 296 C1256 302 1248 304 1240 300 L1212 300 C1204 304 1196 302 1196 296 Z', '#2a2a33')
    out += rect(1180, 230, 64, 48, '#e6e0d6') + P('M1186 272 L1206 248 L1222 264 L1232 254 L1240 272 Z', '#3d64b0')   # small framed print
    return out

def wardrobe():
    x0, x1 = 1330, 1620
    out = rect(x0, 210, x1 - x0, FLOOR - 210, '#6b4532') + rect(x0, 210, x1 - x0, 14, '#7a5238')
    out += rect(x0 + 12, 232, (x1 - x0) / 2 - 18, FLOOR - 250, '#7a5238') + rect((x0 + x1) / 2 + 6, 232, (x1 - x0) / 2 - 18, FLOOR - 250, '#7a5238')
    out += rect((x0 + x1) / 2 - 16, 430, 6, 50, '#c99a4a', ' rx="3"') + rect((x0 + x1) / 2 + 10, 430, 6, 50, '#c99a4a', ' rx="3"')
    # wreath-sticker + Santa-hat hook on the door
    out += '<circle cx="1400" cy="300" r="26" fill="none" stroke="#2d5e4a" stroke-width="10"></circle><circle cx="1400" cy="276" r="5" fill="#b8232f"></circle>'
    # hoodie on a hook (blue, matches his sweater family)
    out += rect(1540, 254, 8, 14, '#c99a4a') + P('M1514 268 L1574 268 L1590 330 L1580 400 L1508 400 L1498 330 Z', '#2f5196') + P('M1526 268 C1530 292 1558 292 1562 268 Z', '#24427a')
    return out

def door():
    # bedroom door on the right, left ajar: warm hallway light slips in
    out = rect(1700, 150, 210, FLOOR - 150, '#2b2236')                                              # dark frame opening
    out += P('M1716 166 L1760 166 L1760 704 L1716 704 Z', '#ffd9b0', ' opacity="0.9"')                   # lit hallway slice
    out += P('M1760 160 L1900 140 L1900 716 L1760 704 Z', '#5a3a2a') + P('M1772 176 L1888 162 L1888 420 L1772 420 Z', '#6b4532') + P('M1772 440 L1888 440 L1888 700 L1772 694 Z', '#6b4532')
    out += '<circle cx="1782" cy="440" r="7" fill="#c99a4a"></circle>'
    out += rect(1688, 140, 12, FLOOR - 140, '#dcd6cc') + rect(1688, 136, 226, 14, '#dcd6cc')
    # light wedge on the floor
    out += P('M1716 704 L1760 704 L1540 1080 L1300 1080 Z', '#ffd9b0', ' opacity="0.22" style="mix-blend-mode:screen"')
    return out

def lighting():
    return (glow(900, 540, 340, 0.75, 'lampGlow') + glow(1740, 430, 280, 0.35, 'lampGlow') + glow(330, 470, 260, 0.35, 'purpleGlow')
            + P('M300 434 L600 434 L700 704 L250 704 Z', '#9cc8ff', ' opacity="0.05" style="mix-blend-mode:screen"')
            + f'<rect width="{W}" height="{H}" fill="#0b1230" opacity="0.06"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)"></rect>')

DEFS = (EXTRA_DEFS +
        '<linearGradient id="floorOak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f3a30"></stop><stop offset="1" stop-color="#6e5444"></stop></linearGradient>'
        '<radialGradient id="purpleGlow"><stop offset="0" stop-color="#c9b6ff" stop-opacity="0.7"></stop><stop offset="1" stop-color="#c9b6ff" stop-opacity="0"></stop></radialGradient>')

def scene():
    base = rect(0, 0, W, FLOOR, '#323d5c') + rect(0, FLOOR, W, H - FLOOR, '#4f3a30')
    back = wall() + window() + shelf_and_board() + wardrobe() + door() + floor()
    mid = bed() + desk()
    return (base + f'<g filter="url(#gouache)">{back}</g><g filter="url(#gouacheFine)">{mid}</g>'
            + fairy_lights() + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def cast():
    g, ground = ch.gege()
    sc = 1.1
    x = 960
    return (f'<ellipse cx="{x+8}" cy="{STAND+4}" rx="{68*sc:.0f}" ry="10" fill="#120e18" opacity="0.5" filter="url(#soft)"></ellipse>'
            f'<g transform="translate({x - 200*sc:.1f} {STAND - ground*sc:.1f}) scale({sc:.3f})">{g}</g>')

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    alldefs = f'<defs>{defs}{DEFS}</defs>'
    bg = scene(); wc = bg + cast()
    for name, body in (('bedroom-gege', bg), ('bedroom-gege-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_bedroom.ts').write_text('// Generated by tools/env_bedroom.py — do not edit by hand.\n'
                                                     f'export const ENV_BEDROOM = {json.dumps(alldefs + bg)};\n'
                                                     f'export const ENV_BEDROOM_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok bedroom · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
