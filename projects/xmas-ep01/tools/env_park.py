"""Phase 03 sheet 8 (v2, redesigned on request): ENV-01 Christmas amusement park at night (S01, S08).

The user asked for a new park rather than the Style Frame plate (v1 is kept in assets/environments/_superseded/).
Same technique as the approved rooms (gouache + grain + paper, cut-out shapes, real light sources), night sky
as before. Layout, back to front:
  navy night sky, moon, far hills + city lights
  left: big Ferris wheel with pink / lavender / cream / red cabins and a rim of warm bulbs
  centre-left: giant park Christmas tree with a star
  centre-right: new vintage carousel (burgundy + cream canopy, gold bulbs, cream / pink / lavender horses)
  right: two snowy market huts (热饮 hot drinks, 糖果 sweets) with striped awnings
  overhead string lights between lamp posts, a lit path with soft peach light pools, snowbanks,
  a little direction signpost (摩天轮 / 旋转木马) and falling snow.
The foreground in front of the carousel stays open for the cast. PR-CAROUSEL (the separable, spinning
carousel) is a Phase 04 prop; the one drawn here is its environment version.

Run: python3 -I tools/env_park.py
Out: assets/environments/park.svg, park-cast.svg, src/generated/env_park.ts
"""
import json, math, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import extras  # noqa: E402
from costume_sheet import xy_out  # noqa: E402
from env_living import P, rect, glow, W, H  # noqa: E402
from env_toolshop import place  # noqa: E402

root = ch.root
HZ = 690                     # snow horizon
STAND = 905                  # cast feet line (same as the rooms)
BURG, BURG_D, CREAM, CREAM_D, GOLD = '#8e2a3a', '#6e1f2c', '#f4ece2', '#d9cdb8', '#c99a4a'

def bulb(x, y, r=4.5, c='#fff1dc', g=16, op=0.55):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}"></circle>' + glow(round(x), round(y), g, op, 'bulbGlow')

# ---------------- sky + far ----------------
def sky():
    rnd = random.Random(3)
    out = rect(0, 0, W, HZ + 20, 'url(#sky)')
    out += ''.join(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(10, 360):.0f}" r="{rnd.choice([1, 1.3, 1.8])}" fill="#dfe6f6" opacity="{rnd.uniform(0.35, 0.8):.2f}"></circle>' for _ in range(70))
    out += glow(1690, 150, 170, 0.5, 'moonGlow') + '<circle cx="1690" cy="150" r="46" fill="#eef1f6"></circle><circle cx="1676" cy="138" r="9" fill="#dfe6f6"></circle><circle cx="1702" cy="166" r="6" fill="#dfe6f6"></circle>'
    # hills + city
    out += P(f'M0 560 C240 520 420 548 640 530 C900 508 1180 540 1440 518 C1660 500 1800 530 1920 520 L1920 {HZ+20} L0 {HZ+20} Z', '#27305a')
    rnd2 = random.Random(8)
    x = 0
    while x < W:
        w = rnd2.choice([40, 56, 70]); h = rnd2.choice([50, 80, 110, 140])
        out += rect(x, 600 - h, w, h + 100, '#2c3766')
        for wy in range(600 - h + 14, 600, 22):
            for wx in range(x + 8, x + w - 8, 16):
                if rnd2.random() < 0.3:
                    out += rect(wx, wy, 6, 8, rnd2.choice(['#f6d9c4', '#e8b8c8', '#cfc4ee']), ' opacity="0.7"')
        x += w + rnd2.choice([10, 30, 60])
    out += P(f'M0 620 C300 600 600 626 960 610 C1300 596 1600 622 1920 606 L1920 {HZ+20} L0 {HZ+20} Z', '#334075')
    return out

WHEEL = (330, 360, 250)       # Ferris wheel centre and rim radius (world units)
CABINS = [('#e8a7b4', '#c27f92'), ('#b9a6d6', '#9c88bf'), (CREAM, CREAM_D), ('#b8232f', '#951b26')]

def ferris_legs():
    cx, cy, R = WHEEL
    out = ''
    for dx in (-120, 120):   # A-frame legs
        out += P(f'M{cx-6} {cy} L{cx+dx-14} {HZ} L{cx+dx+8} {HZ} L{cx+6} {cy} Z', '#3f4a78')
    return out

def ferris_turn(theta=0.0):
    """The turning part: rims, spokes, hub and rim bulbs (drawn at angle 0, turned as a whole)."""
    cx, cy, R = WHEEL
    out = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#4a5688" stroke-width="10"></circle>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{R-26}" fill="none" stroke="#4a5688" stroke-width="4"></circle>'
    for k in range(16):
        a = 2 * math.pi * k / 16 + theta
        out += f'<path d="M{cx} {cy} L{cx + R*math.cos(a):.0f} {cy + R*math.sin(a):.0f}" stroke="#4a5688" stroke-width="3"></path>'
    out += f'<circle cx="{cx}" cy="{cy}" r="22" fill="{GOLD}"></circle><circle cx="{cx}" cy="{cy}" r="9" fill="#fff1dc"></circle>'
    for k in range(32):   # rim bulbs
        a = 2 * math.pi * k / 32 + theta
        out += bulb(cx + R*math.cos(a), cy + R*math.sin(a), 4, ['#fff1dc', '#f6c6d2', '#fff1dc', '#d8c8f0'][k % 4], 12, 0.5)
    return out

def cabin(x, y, c, cs):
    """One hanging cabin; (x, y) is the point where it hangs from the rim. Always upright."""
    out = f'<path d="M{x:.0f} {y:.0f} L{x:.0f} {y+12:.0f}" stroke="#4a5688" stroke-width="3"></path>'
    out += P(f'M{x-22:.0f} {y+12:.0f} L{x+22:.0f} {y+12:.0f} L{x+26:.0f} {y+22:.0f} L{x-26:.0f} {y+22:.0f} Z', cs)
    out += rect(x - 22, y + 22, 44, 34, c, ' rx="6"') + rect(x - 14, y + 28, 28, 14, '#f6dfc4', ' opacity="0.85" rx="3"') + rect(x + 8, y + 22, 14, 34, cs, ' rx="4"')
    return out

def cabin_angle(k, theta=0.0):
    return 2 * math.pi * k / 12 + 0.13 + theta

def ferris_cabins(theta=0.0):
    cx, cy, R = WHEEL
    out = ''
    for k in range(12):   # hanging cabins (always upright)
        a = cabin_angle(k, theta)
        out += cabin(cx + R*math.cos(a), cy + R*math.sin(a), *CABINS[k % 4])
    return out

def ferris_booth():
    cx, cy, R = WHEEL
    return rect(cx - 60, HZ - 90, 120, 90, BURG) + P(f'M{cx-74} {HZ-90} L{cx} {HZ-130} L{cx+74} {HZ-90} Z', CREAM) + rect(cx - 36, HZ - 70, 72, 36, '#f6dfc4') + glow(cx, HZ - 52, 60, 0.4, 'lampGlow')

def ferris():
    return ferris_legs() + ferris_turn() + ferris_cabins() + ferris_booth()

def big_tree():
    cx, top, base = 760, 170, HZ + 10
    out = ''
    tiers = [(top, top + 150, 70), (top + 90, top + 280, 120), (top + 200, top + 410, 170), (top + 320, base - 24, 215)]
    for y0, y1, hw in tiers:
        out += P(f'M{cx} {y0} L{cx - hw} {y1} L{cx + hw} {y1} Z', '#1f5a46') + P(f'M{cx} {y0} L{cx - hw} {y1} L{cx - hw*0.25} {y1} Z', '#2d6a52')
        out += P(f'M{cx - hw} {y1} C{cx - hw*0.5} {y1 - 14} {cx + hw*0.5} {y1 - 14} {cx + hw} {y1} L{cx + hw*0.9} {y1 + 6} C{cx + hw*0.4} {y1 - 4} {cx - hw*0.4} {y1 - 4} {cx - hw*0.9} {y1 + 6} Z', '#eef1f6', ' opacity="0.9"')   # snow on each tier
    out += rect(cx - 22, base - 24, 44, 30, '#5a3c2c')
    rnd = random.Random(12)
    cols = ['#e8a7b4', '#b9a6d6', '#b8232f', GOLD, CREAM]
    for i in range(34):   # baubles
        t = rnd.uniform(0.12, 0.97); y = top + t * (base - 40 - top); hw = 20 + t * 190
        x = cx + rnd.uniform(-hw * 0.85, hw * 0.85)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([7, 9, 11])}" fill="{cols[i % 5]}"></circle>'
    for k in range(5):   # light garlands spiralling down
        y0 = top + 120 + k * 92; hw = 60 + k * 40
        out += P(f'M{cx - hw} {y0} C{cx - hw*0.3} {y0 + 30} {cx + hw*0.3} {y0 + 30} {cx + hw} {y0 + 14}', 'none', f' stroke="{GOLD}" stroke-width="3" opacity="0.8"')
        for j in range(7):
            t = j / 6; out += bulb(cx - hw + 2 * hw * t, y0 + 24 * 4 * t * (1 - t) * 0.9 + 14 * t * 0.3, 3.5, '#fff1dc', 12, 0.5)
    s = 34
    out += glow(cx, top - 10, 110, 0.6, 'lampGlow') + P(f'M{cx} {top-10-s} L{cx+s*0.3:.0f} {top-10-s*0.3:.0f} L{cx+s} {top-10-s*0.25:.0f} L{cx+s*0.45:.0f} {top-10+s*0.2:.0f} L{cx+s*0.62:.0f} {top-10+s*0.85:.0f} L{cx} {top-10+s*0.45:.0f} L{cx-s*0.62:.0f} {top-10+s*0.85:.0f} L{cx-s*0.45:.0f} {top-10+s*0.2:.0f} L{cx-s} {top-10-s*0.25:.0f} L{cx-s*0.3:.0f} {top-10-s*0.3:.0f} Z', GOLD)
    return out

def horse(x, y, c, cs, flip=False, s=1.0):
    """Side-view carousel horse (prop, not a character), cut-out, on a gold pole."""
    f = -1 if flip else 1
    X = lambda dx: x + f * dx * s
    Y = lambda dy: y + dy * s
    def poly(pts, fill):
        return P('M' + ' L'.join(f'{X(px):.1f} {Y(py):.1f}' for px, py in pts) + ' Z', fill)
    def path(d, fill):   # d uses (x,y) tuples with C segments
        return P(d.format(**{f'x{i}': f'{X(px):.1f}' for i, (px, py) in enumerate(PTS)}, **{f'y{i}': f'{Y(py):.1f}' for i, (px, py) in enumerate(PTS)}), fill)
    PTS = [(-42, -2), (-42, -20), (-22, -22), (0, -20), (18, -20), (30, -50), (34, -62), (50, -66), (58, -58), (72, -44),
           (76, -40), (74, -32), (66, -32), (52, -36), (44, -8), (42, 10), (30, 16), (0, 16), (-26, 16), (-42, 12)]
    body = path('M{x0} {y0} C{x1} {y1} {x2} {y2} {x3} {y3} L{x4} {y4} L{x5} {y5} C{x6} {y6} {x7} {y7} {x8} {y8} L{x9} {y9} '
                'C{x10} {y10} {x11} {y11} {x12} {y12} L{x13} {y13} L{x14} {y14} C{x15} {y15} {x16} {y16} {x17} {y17} C{x18} {y18} {x19} {y19} {x0} {y0} Z', c)
    belly = poly([(-34, 4), (34, 4), (28, 13), (-30, 12)], cs)
    legs = (poly([(-34, 6), (-58, 30), (-48, 38), (-22, 12)], cs) + poly([(-16, 10), (-22, 42), (-10, 43), (-2, 12)], cs)
            + poly([(22, 6), (40, 24), (56, 16), (60, 26), (36, 38), (12, 14)], cs)
            + poly([(-58, 30), (-62, 36), (-52, 42), (-48, 38)], GOLD) + poly([(-22, 42), (-23, 48), (-9, 48), (-10, 43)], GOLD)
            + poly([(56, 16), (64, 14), (66, 24), (60, 26)], GOLD))
    ear = poly([(42, -62), (44, -78), (52, -64)], c)
    mane = poly([(36, -60), (26, -44), (18, -20), (26, -19), (34, -40), (44, -58)], GOLD)
    tail = poly([(-40, -6), (-56, -4), (-62, 10), (-58, 26), (-50, 10), (-38, 2)], GOLD)
    saddle = poly([(-16, -18), (16, -18), (18, 2), (-18, 2)], BURG) + poly([(-18, 0), (18, 0), (18, 5), (-18, 5)], GOLD)
    eye = f'<circle cx="{X(54):.1f}" cy="{Y(-52):.1f}" r="{2.2*s:.1f}" fill="#2a2230"></circle>'
    bridle = poly([(50, -48), (70, -38), (69, -34), (49, -44)], BURG)
    return tail + legs + body + belly + ear + mane + saddle + bridle + eye

def carousel():
    cx, roof_top, band, deck = 1250, 200, 330, 600
    R = 300
    out = f'<ellipse cx="{cx+20}" cy="{deck+56}" rx="{R+30}" ry="34" fill="#141b33" opacity="0.4" filter="url(#soft)"></ellipse>'
    out += glow(cx, 430, 420, 0.55, 'lampGlow')
    # inner back wall (mirror panels) + centre column
    out += rect(cx - R + 30, band + 40, 2 * R - 60, deck - band - 40, '#3a2a3e')
    for k in range(7):
        px = cx - R + 50 + k * 80
        out += rect(px, band + 60, 56, 130, '#6a5a86', ' rx="26"') + rect(px + 8, band + 70, 40, 110, '#8a7ab0', ' rx="20" opacity="0.7"')
    out += rect(cx - 46, band + 30, 92, deck - band - 30, CREAM) + rect(cx + 18, band + 30, 28, deck - band - 30, CREAM_D)
    for y in (band + 70, band + 150, band + 230):
        out += rect(cx - 30, y, 60, 50, '#e8a7b4', ' rx="8"') + rect(cx - 22, y + 8, 44, 34, '#f6dfc4', ' rx="6" opacity="0.8"')
    # poles + horses (two rows: back row smaller/dimmer)
    for k, (dx, hy, c, cs, fl) in enumerate([(-200, 470, CREAM, CREAM_D, False), (-70, 500, '#e8a7b4', '#c27f92', True),
                                            (70, 460, '#b9a6d6', '#9c88bf', False), (205, 490, CREAM, CREAM_D, True)]):
        x = cx + dx
        out += rect(x - 4, band + 40, 8, deck - band - 40, GOLD) + rect(x - 2, band + 40, 3, deck - band - 40, '#e6c07a')
        out += horse(x, hy, c, cs, fl, 1.25)
    # deck
    out += f'<ellipse cx="{cx}" cy="{deck}" rx="{R}" ry="26" fill="#9a7460"></ellipse>'
    out += P(f'M{cx-R} {deck} L{cx-R} {deck+40} C{cx-R*0.6} {deck+82} {cx+R*0.6} {deck+82} {cx+R} {deck+40} L{cx+R} {deck} C{cx+R*0.6} {deck+42} {cx-R*0.6} {deck+42} {cx-R} {deck} Z', BURG)
    for k in range(13):
        t = k / 12; x = cx - R + 2 * R * t; y = deck + 30 + 40 * 4 * t * (1 - t) * 0.9
        out += bulb(x, y, 4, '#fff1dc', 12, 0.5)
    out += P(f'M{cx-R} {deck+40} C{cx-R*0.6} {deck+82} {cx+R*0.6} {deck+82} {cx+R} {deck+40} L{cx+R} {deck+48} C{cx+R*0.6} {deck+90} {cx-R*0.6} {deck+90} {cx-R} {deck+48} Z', GOLD)
    # canopy: striped cone roof
    n = 10
    for k in range(n):
        x0 = cx - R - 20 + k * (2 * R + 40) / n; x1 = x0 + (2 * R + 40) / n
        out += P(f'M{cx} {roof_top} L{x0:.0f} {band} L{x1:.0f} {band} Z', BURG if k % 2 else CREAM)
    out += P(f'M{cx} {roof_top} L{cx + R + 20} {band} L{cx + R*0.55:.0f} {band} Z', '#000', ' opacity="0.12"')
    out += P(f'M{cx} {roof_top} L{cx - R - 20} {band} L{cx - R + 40} {band} Z', '#fff', ' opacity="0.08"')
    # snow cap on roof
    out += P(f'M{cx} {roof_top-4} L{cx-120} {roof_top+48} C{cx-60} {roof_top+40} {cx+60} {roof_top+44} {cx+120} {roof_top+48} Z', '#eef1f6')
    # spire
    out += rect(cx - 3, roof_top - 60, 6, 60, GOLD) + f'<circle cx="{cx}" cy="{roof_top-64}" r="13" fill="{GOLD}"></circle>' + P(f'M{cx+3} {roof_top-112} L{cx+36} {roof_top-102} L{cx+3} {roof_top-92} Z', '#e8a7b4') + rect(cx - 1.5, roof_top - 112, 3, 50, GOLD)
    # band with bulbs + scallop valance
    out += rect(cx - R - 20, band, 2 * R + 40, 40, GOLD) + rect(cx - R - 14, band + 6, 2 * R + 28, 28, BURG_D)
    for k in range(15):
        out += bulb(cx - R - 4 + k * (2 * R + 8) / 14, band + 20, 5, '#fff1dc', 18, 0.6)
    for k in range(12):
        x0 = cx - R - 20 + k * (2 * R + 40) / 12; x1 = x0 + (2 * R + 40) / 12
        out += P(f'M{x0:.0f} {band+40} L{x1:.0f} {band+40} C{x1:.0f} {band+62} {x0:.0f} {band+62} {x0:.0f} {band+40} Z', CREAM if k % 2 else '#e8a7b4')
    # wreaths on the band
    for x in (cx - 180, cx, cx + 180):
        out += f'<circle cx="{x}" cy="{band+20}" r="0" fill="none"></circle>'
    return out

def hut(x0, sign, aw1, aw2):
    w, top = 220, HZ - 200
    out = f'<ellipse cx="{x0 + w/2 + 14}" cy="{HZ + 6}" rx="{w*0.6:.0f}" ry="12" fill="#141b33" opacity="0.4" filter="url(#soft)"></ellipse>'
    out += rect(x0, top + 40, w, 160, '#7a5642') + ''.join(rect(x0, y, w, 3, '#694838') for y in range(top + 60, HZ, 24))
    out += P(f'M{x0-24} {top+46} L{x0+w/2} {top-20} L{x0+w+24} {top+46} Z', '#5a3c2c') + P(f'M{x0-28} {top+46} L{x0+w/2} {top-26} L{x0+w+28} {top+46} L{x0+w+10} {top+30} L{x0+w/2} {top-8} L{x0-10} {top+30} Z', '#eef1f6')
    out += rect(x0 + 20, top + 80, w - 40, 70, '#f6dfc4') + glow(x0 + w / 2, top + 115, 120, 0.55, 'lampGlow')
    for k in range(4):   # mugs / jars silhouettes on the shelf
        out += rect(x0 + 40 + k * 38, top + 118, 18, 24, ['#b8232f', '#2d6a52', '#e8a7b4', '#8a78b8'][k], ' rx="3"')
    for k in range(6):   # striped awning
        ax = x0 + 10 + k * (w - 20) / 6
        out += P(f'M{ax:.0f} {top+62} L{ax + (w-20)/6:.0f} {top+62} L{ax + (w-20)/6:.0f} {top+84} C{ax + (w-20)/9:.0f} {top+98} {ax + (w-20)/18:.0f} {top+98} {ax:.0f} {top+84} Z', aw1 if k % 2 else aw2)
    out += rect(x0 + 10, top + 150, w - 20, 16, '#5a3c2c')
    out += rect(x0 + w / 2 - 54, top + 4, 108, 34, CREAM, ' rx="5"')
    out += f'<text x="{x0 + w/2}" y="{top + 31}" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="25" font-weight="700" text-anchor="middle" fill="{BURG}">{sign}</text>'
    out += f'<circle cx="{x0 + 30}" cy="{top + 112}" r="0"></circle>'
    return out

def lamp(x, foot, h):
    out = rect(x - 5, foot - h, 10, h, '#1f2440') + rect(x - 14, foot - 12, 28, 12, '#1f2440', ' rx="3"')
    out += P(f'M{x-20} {foot-h} L{x+20} {foot-h} L{x+14} {foot-h-44} L{x-14} {foot-h-44} Z', '#1f2440') + rect(x - 12, foot - h - 38, 24, 32, '#fff1dc')
    out += P(f'M{x-24} {foot-h-44} L{x} {foot-h-62} L{x+24} {foot-h-44} Z', '#1f2440')
    out += glow(x, foot - h - 22, 150, 0.7, 'lampGlow') + glow(x, foot - h - 22, 50, 0.8, 'bulbGlow')
    out += P(f'M{x-12} {foot-h+40} C{x-30} {foot-h+30} {x-30} {foot-h+60} {x-8} {foot-h+54} Z M{x+12} {foot-h+40} C{x+30} {foot-h+30} {x+30} {foot-h+60} {x+8} {foot-h+54} Z', '#b8232f')
    return out

def string_lights():
    """Overhead swags between the near lamp posts and the tree / carousel."""
    out = ''
    swags = [((40, 300), (560, 250)), ((560, 250), (1060, 230)), ((1060, 230), (1880, 290))]
    for (xa, ya), (xb, yb) in swags:
        mx, my = (xa + xb) / 2, max(ya, yb) + 70
        out += P(f'M{xa} {ya} Q{mx} {my} {xb} {yb}', 'none', ' stroke="#1f2440" stroke-width="2.5"')
        for k in range(1, 12):
            t = k / 12
            x = (1 - t) ** 2 * xa + 2 * (1 - t) * t * mx + t * t * xb
            y = (1 - t) ** 2 * ya + 2 * (1 - t) * t * my + t * t * yb + 6
            out += bulb(x, y, 5, ['#fff1dc', '#f6c6d2', '#fff1dc', '#d8c8f0', '#f4b0b8'][k % 5], 16, 0.6)
    return out

def twinkle_points():
    """(x, y, r) of the bulbs that twinkle in the animatic: overhead string lights and the fence garlands."""
    pts = []
    swags = [((40, 300), (560, 250)), ((560, 250), (1060, 230)), ((1060, 230), (1880, 290))]
    for (xa, ya), (xb, yb) in swags:
        mx, my = (xa + xb) / 2, max(ya, yb) + 70
        for k in range(1, 12):
            t = k / 12
            pts.append((round((1 - t) ** 2 * xa + 2 * (1 - t) * t * mx + t * t * xb, 1),
                        round((1 - t) ** 2 * ya + 2 * (1 - t) * t * my + t * t * yb + 6, 1), 16))
    for xa, xb in ((300, 820), (1240, 1700)):
        pts += [(x, 784, 12) for x in range(xa + 35, xb, 70)]
    return pts

def ground():
    out = rect(0, HZ, W, H - HZ, 'url(#ground)')
    out += P(f'M0 {HZ+10} C400 {HZ-6} 900 {HZ+14} 1400 {HZ} C1640 {HZ-8} 1800 {HZ+6} 1920 {HZ} L1920 {HZ+40} L0 {HZ+40} Z', '#c9d2e6', ' opacity="0.7"')
    # swept path (cool lilac-grey) widening to the viewer
    out += P(f'M900 {HZ+24} C960 {HZ+20} 1060 {HZ+20} 1120 {HZ+24} C1240 {HZ+140} 1340 {HZ+260} 1420 {H} L520 {H} C620 {HZ+260} 760 {HZ+140} 900 {HZ+24} Z', '#c3c8dc', ' opacity="0.55"')
    rnd = random.Random(31)
    for k in range(26):   # footprints along the path
        t = k / 25; y = HZ + 40 + t * (H - HZ - 60); xc = 1010 + 30 * math.sin(k * 0.7) + (rnd.random() - 0.5) * 40
        out += f'<ellipse cx="{xc + (14 if k % 2 else -14) * (1 + t):.0f}" cy="{y:.0f}" rx="{4 + 6*t:.1f}" ry="{2 + 3*t:.1f}" fill="#a9b1cb" opacity="0.6"></ellipse>'
    for x, y, rx in ((1250, 690, 380), (760, 720, 300), (330, 720, 240), (1650, 720, 260)):
        out += f'<ellipse cx="{x}" cy="{y + 30}" rx="{rx}" ry="{rx*0.22:.0f}" fill="url(#peachPool)"></ellipse>'
    return out

def foreground():
    out = ''
    out += P(f'M0 900 C90 860 220 866 300 910 C340 940 350 1000 340 {H} L0 {H} Z', '#f1f3f7') + P(f'M0 950 C100 930 210 934 280 966 L290 {H} L0 {H} Z', '#c6cfe2', ' opacity="0.6"')
    out += P(f'M{W} 930 C1830 890 1720 900 1660 940 C1630 970 1626 1030 1636 {H} L{W} {H} Z', '#f1f3f7') + P(f'M{W} 980 C1840 960 1740 966 1680 990 L1670 {H} L{W} {H} Z', '#c6cfe2', ' opacity="0.6"')
    # dark framing pines in the near corners (depth)
    for px, pb, ph, pw in ((40, H + 40, 520, 190), (1890, H + 40, 560, 200)):
        for k in range(4):
            y0 = pb - ph + k * ph * 0.2; y1 = y0 + ph * 0.38; hw = pw * (0.45 + k * 0.2)
            out += P(f'M{px} {y0:.0f} L{px - hw:.0f} {y1:.0f} L{px + hw:.0f} {y1:.0f} Z', '#14302a') + P(f'M{px} {y0:.0f} L{px - hw:.0f} {y1:.0f} L{px - hw*0.3:.0f} {y1:.0f} Z', '#1c3d34')
            out += P(f'M{px - hw:.0f} {y1:.0f} C{px - hw*0.4:.0f} {y1 - 12:.0f} {px + hw*0.4:.0f} {y1 - 12:.0f} {px + hw:.0f} {y1:.0f} L{px + hw*0.8:.0f} {y1 + 6:.0f} C{px:.0f} {y1 - 4:.0f} {px - hw*0.6:.0f} {y1 - 2:.0f} {px - hw*0.8:.0f} {y1 + 6:.0f} Z', '#cfd6e8', ' opacity="0.85"')
    # low wooden fence with a light garland, both sides of the path
    for xa, xb in ((300, 820), (1240, 1700)):
        out += rect(xa, 772, xb - xa, 10, '#5a3c2c') + rect(xa, 800, xb - xa, 8, '#5a3c2c')
        for x in range(xa, xb + 1, 70):
            out += rect(x - 6, 760, 12, 66, '#6e4a36') + P(f'M{x-8} 760 C{x-4} 750 {x+4} 750 {x+8} 760 Z', '#eef1f6')
        out += P(f'M{xa} 768 ' + ' '.join(f'Q{x + 35} 790 {x + 70} 768' for x in range(xa, xb, 70)), 'none', ' stroke="#2d5e4a" stroke-width="7" stroke-linecap="round"')
        for x in range(xa + 35, xb, 70):
            out += bulb(x, 784, 4, ['#fff1dc', '#f6c6d2', '#d8c8f0'][(x // 70) % 3], 12, 0.5)
    # snowman near the right fence end
    sx = 1770
    out += f'<ellipse cx="{sx+12}" cy="842" rx="60" ry="10" fill="#7d88aa" opacity="0.5" filter="url(#soft)"></ellipse>'
    out += f'<circle cx="{sx}" cy="800" r="44" fill="#f1f3f7"></circle><circle cx="{sx}" cy="738" r="30" fill="#f1f3f7"></circle><circle cx="{sx+14}" cy="806" r="34" fill="#d6dcea" opacity="0.6"></circle>'
    out += P(f'M{sx-34} 752 L{sx+34} 752 L{sx+30} 764 L{sx-30} 764 Z', '#b8232f') + P(f'M{sx+16} 760 L{sx+26} 790 L{sx+12} 790 L{sx+8} 762 Z', '#b8232f')
    out += P(f'M{sx} 736 L{sx+20} 741 L{sx} 744 Z', '#e0874a') + f'<circle cx="{sx-9}" cy="728" r="3" fill="#2a2230"></circle><circle cx="{sx+9}" cy="728" r="3" fill="#2a2230"></circle>'
    out += rect(sx - 22, 700, 44, 12, '#2a2230') + rect(sx - 15, 676, 30, 26, '#2a2230')
    # signpost bottom-left
    x, y = 330, 960
    out += rect(x - 6, y - 170, 12, 175, '#5a3c2c')
    out += P(f'M{x-6} {y-160} L{x+150} {y-160} L{x+170} {y-140} L{x+150} {y-120} L{x-6} {y-120} Z', CREAM) + P(f'M{x+6} {y-110} L{x-150} {y-110} L{x-170} {y-90} L{x-150} {y-70} L{x+6} {y-70} Z', '#e8a7b4')
    out += f'<text x="{x+76}" y="{y-131}" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="24" font-weight="700" text-anchor="middle" fill="{BURG}">旋转木马</text>'
    out += f'<text x="{x-74}" y="{y-81}" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="24" font-weight="700" text-anchor="middle" fill="#5a2b3e">摩天轮</text>'
    out += P(f'M{x-14} {y-172} C{x-8} {y-182} {x+8} {y-182} {x+14} {y-172} Z', '#eef1f6')
    return out

def snow(seed=5, n=120, big=False):
    rnd = random.Random(seed)
    out = ''
    for _ in range(n):
        r = rnd.choice([1.6, 2.2, 3]) if not big else rnd.choice([3.5, 5, 7])
        op = rnd.uniform(0.5, 0.9) if not big else rnd.uniform(0.25, 0.45)
        flt = ' filter="url(#soft)"' if big else ''
        out += f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, H):.0f}" r="{r}" fill="#ffffff" opacity="{op:.2f}"{flt}></circle>'
    return out

def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#parkWarm)" style="mix-blend-mode:screen"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)"></rect>')

DEFS = ('<radialGradient id="moonGlow"><stop offset="0" stop-color="#cfe0ff" stop-opacity="0.6"></stop><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"></stop></radialGradient>'
        '<radialGradient id="peachPool"><stop offset="0" stop-color="#ffd9c4" stop-opacity="0.45"></stop><stop offset="1" stop-color="#ffd9c4" stop-opacity="0"></stop></radialGradient>'
        '<radialGradient id="parkWarm" cx="0.55" cy="0.5" r="0.55"><stop offset="0" stop-color="#ffc9b8" stop-opacity="0.18"></stop><stop offset="1" stop-color="#ffc9b8" stop-opacity="0"></stop></radialGradient>'
        '<filter id="soft2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="0.9"></feGaussianBlur></filter>')

# Motion mode (Phase 06 rig): the Ferris wheel's turning part and the carousel become placeholders §A:wheel§ / §A:car§
# that the rig fills with moving layers, and the baked snow is left out (it falls as an animated layer instead).
AMB = False
CAR_AT = (1250, 600)                      # PR-CAROUSEL deck centre in the park
AMB_D = {'wheel': ('circle', WHEEL[0], WHEEL[1], WHEEL[2] + 70),       # area each moving part can cover
         'car': ('rect', 820, 0, 860, 870)}

def amb_static(name):
    if name == 'wheel':
        return f'<g filter="url(#gouacheFine)">{ferris_turn()}{ferris_cabins()}</g>'
    import prop_carousel as pc
    return f'<g filter="url(#gouacheFine)"><g transform="translate({CAR_AT[0]} {CAR_AT[1]})">{pc.assembled(0.0, 0)}</g></g>'

def amb_behind(name):
    """Everything drawn behind a moving set piece (no overlays): what the rig shows through it."""
    gf = lambda m: f'<g filter="url(#gouacheFine)">{m}</g>'
    out = rect(0, 0, W, HZ, '#1b2446') + rect(0, HZ, W, H - HZ, '#dfe4ee')
    out += f'<g filter="url(#gouache)">{sky()}{ground()}</g>' + gf(ferris_legs())
    if name == 'car':
        out += gf(ferris_booth() + big_tree() + hut(1500, '热饮', '#b8232f', CREAM) + hut(1720, '糖果', '#e8a7b4', CREAM))
    return out

def scene(people=''):
    base = rect(0, 0, W, HZ, '#1b2446') + rect(0, HZ, W, H - HZ, '#dfe4ee')
    far = sky()
    if AMB:
        gf = lambda m: f'<g filter="url(#gouacheFine)">{m}</g>'
        mids = (gf(ferris_legs()) + '§A:wheel§'
                + gf(ferris_booth() + big_tree() + hut(1500, '热饮', '#b8232f', CREAM) + hut(1720, '糖果', '#e8a7b4', CREAM))
                + '§A:car§')
        return (base + f'<g filter="url(#gouache)">{far}{ground()}</g>' + mids
                + lamp(560, HZ + 20, 260) + lamp(1722, HZ + 70, 300)
                + string_lights()
                + people
                + f'<g filter="url(#gouacheFine)">{foreground()}</g>'
                + lighting()
                + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')
    mid = ferris() + big_tree() + hut(1500, '热饮', '#b8232f', CREAM) + hut(1720, '糖果', '#e8a7b4', CREAM)
    return (base + f'<g filter="url(#gouache)">{far}{ground()}</g>'
            + f'<g filter="url(#gouacheFine)">{mid}{carousel()}</g>'
            + lamp(560, HZ + 20, 260) + lamp(1722, HZ + 70, 300)
            + string_lights() + snow(5, 110)
            + people
            + f'<g filter="url(#gouacheFine)">{foreground()}</g>'
            + snow(9, 26, big=True)
            + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def people():
    ex_a, ga = extras.ex_a(); ex_b, gb = extras.ex_b(); ex_c, gc = extras.ex_c()
    far = (place(ex_b, gb, 420, 728, 0.52, '#2c3350') + place(ex_c, gc, 1250, 722, 0.5, '#2c3350')
           + place(ex_a, ga, 1385, 730, 0.53, '#2c3350'))
    far = f'<g opacity="0.95" filter="url(#soft2)">{far}</g>'
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_g = xy_out(re.search(r'</defs>(.*)</svg>', xy, re.S).group(1))
    ch.VIEW.update(outfit='out'); dd, gd = ch.didi(); ch.VIEW.update(outfit='home')
    near = place(xy_g, 566, 880, STAND, 1.1, '#5e6a90') + place(dd, gd, 1110, STAND + 6, 1.1 * 0.9, '#5e6a90')
    return far + near

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    alldefs = f'<defs>{defs}{xy_defs}{DEFS}</defs>'
    bg = scene(); wc = scene(people())
    for name, body in (('park', bg), ('park-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_park.ts').write_text('// Generated by tools/env_park.py — do not edit by hand.\n'
                                                  f'export const ENV_PARK = {json.dumps(alldefs + bg)};\n'
                                                  f'export const ENV_PARK_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok park v2 · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
