"""Ancient Egypt set pieces in the house cut-out style: Nile, palms, reeds, pyramids, mud-brick houses,
granaries, temple columns, palace interior, tomb, lamps, birds, papyrus graphics, gold icons."""
import random, math
from core import glow, beam, motes, contact, FONT_TH, FONT_HAND_EN

def sky(kind='day'):
    gid = {'day': 'skyDay', 'dusk': 'skyDusk', 'night': 'skyNightE'}[kind]
    return f'<rect x="-120" y="-120" width="780" height="1200" fill="url(#{gid})"/>'

def sun(x, y, r=34, dusk=False):
    g_ = 'duskSun' if dusk else 'sunGlow'
    col = '#ffe2bc' if dusk else '#fff7e4'
    return f'<circle cx="{x}" cy="{y}" r="{r*7}" fill="url(#{g_})"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'

def clouds(y, seed=1, op=.5, col='#f4ece0'):
    r = random.Random(seed); out = ''
    for i in range(4):
        x = r.uniform(-60, 560); w = r.uniform(80, 160)
        out += f'<ellipse cx="{x:.0f}" cy="{y+r.uniform(-30,30):.0f}" rx="{w:.0f}" ry="{w*.12:.0f}" fill="{col}" opacity="{op}"/>'
    return f'<g class="dustdrift" style="animation-duration:60s">{out}</g>'

def birds(y=200, n=4, seed=3, col='#2a2a3a', dur=16):
    r = random.Random(seed); out = ''
    for i in range(n):
        x = -i * 34 - r.uniform(0, 20); yy = y + r.uniform(-24, 24); s = r.uniform(.7, 1.1)
        out += f'<path d="M {x-8*s:.1f},{yy:.1f} Q {x-4*s:.1f},{yy-5*s:.1f} {x:.1f},{yy:.1f} Q {x+4*s:.1f},{yy-5*s:.1f} {x+8*s:.1f},{yy:.1f}" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>'
    return f'<g class="fly" style="animation-duration:{dur}s">{out}</g>'

def pyramid(x, y, w, dusk=False, haze=0):
    h = w * .64
    lit, sh = ('#e6c992', '#b88e5c') if not dusk else ('#e2a888', '#8a6a84')
    out = (f'<path d="M {x-w/2},{y} L {x},{y-h} L {x+w/2},{y} Z" fill="{sh}"/>'
           f'<path d="M {x-w/2},{y} L {x},{y-h} L {x+w*.08},{y} Z" fill="{lit}"/>'
           + ''.join(f'<path d="M {x-w/2+i*w/24:.1f},{y-i*h/12:.1f} L {x+w/2-i*w/24:.1f},{y-i*h/12:.1f}" stroke="#000" stroke-opacity=".06" stroke-width="1"/>' for i in range(1, 12)))
    if haze:
        out += f'<path d="M {x-w/2},{y} L {x},{y-h} L {x+w/2},{y} Z" fill="{"#cfd8e6" if not dusk else "#b89ab0"}" opacity="{haze}"/>'
    return out

def palm(x, y, h, lean=0, dark=False, seed=1):
    r = random.Random(seed)
    tr, trs = ('#8a6040', '#6a4630') if not dark else ('#3a2e3a', '#2a2230')
    fr, frl, frs = ('#4f8a4a', '#6aa85e', '#2f5e36') if not dark else ('#24302e', '#2e3e38', '#18201e')
    tx, ty = x + lean, y - h
    trunk = f'<path d="M {x-6},{y} C {x-4},{y-h*.5} {tx-6},{ty+20} {tx-3},{ty} L {tx+3},{ty} C {tx+4},{ty+20} {x+6},{y-h*.5} {x+7},{y} Z" fill="{tr}"/>'
    trunk += ''.join(f'<path d="M {x-6+(tx-x)*k},{y-h*k} l 10,-3" stroke="{trs}" stroke-width="2"/>' for k in [i / 10 for i in range(1, 10)])
    fronds = ''
    for i, a in enumerate([-160, -125, -90, -55, -20, -140, -40]):
        L = h * r.uniform(.42, .55); rad = math.radians(a)
        ex, ey = L * math.cos(rad), L * math.sin(rad) + L * .35
        col = [fr, frl, frs][i % 3]
        fronds += (f'<g class="frond" style="animation-delay:-{i*.6:.1f}s;animation-duration:{4+i%3}s">'
                   f'<path d="M 0,0 Q {ex*.5:.1f},{ey*.5-L*.3:.1f} {ex:.1f},{ey:.1f} Q {ex*.55:.1f},{ey*.5-L*.12:.1f} 0,4 Z" fill="{col}"/></g>')
    return f'{trunk}<g transform="translate({tx},{ty})">{fronds}<circle r="6" fill="{trs}"/></g>'

def reeds(x, y, n=7, h=70, seed=2, col='#4a7a44', dark=False):
    r = random.Random(seed); out = ''
    c1, c2 = (col, '#6a9a58') if not dark else ('#22302c', '#2c3a34')
    for i in range(n):
        xx = x + r.uniform(-30, 30); hh = h * r.uniform(.6, 1.1)
        out += (f'<g class="reed" style="animation-delay:-{r.uniform(0,3):.1f}s"><path d="M {xx},{y} Q {xx+r.uniform(-6,6):.0f},{y-hh*.6:.0f} {xx+r.uniform(-8,8):.0f},{y-hh:.0f}" stroke="{c1 if i%2 else c2}" stroke-width="2.4" fill="none"/>'
                f'<path d="M {xx-6:.0f},{y-hh-6:.0f} L {xx:.0f},{y-hh+4:.0f} L {xx+6:.0f},{y-hh-6:.0f} Z" fill="{c2}"/></g>')
    return out

def nile(y0, y1=1080, dusk=False, sparkle='#fff6dc'):
    gid = 'nileDusk' if dusk else 'nile'
    lines = ''.join(f'<path d="M {x},{y} l 26,0" stroke="{sparkle}" stroke-width="{1.2 + (y-y0)/300:.1f}" stroke-linecap="round" opacity="{.25 + (i%3)*.12:.2f}"/>'
                    for i, (x, y) in enumerate((random.Random(4).uniform(-80, 640), y0 + 8 + j * 14) for j in range(int((y1 - y0) / 14))))
    return (f'<rect x="-120" y="{y0}" width="780" height="{y1-y0}" fill="url(#{gid})"/>'
            f'<g class="shimmer">{lines}<g transform="translate(60,0)">{lines}</g></g>')

def felucca(x, y, s=1, dark=False):
    hull, sail, sails = ('#6a4632', '#f2ead8', '#d4c6aa') if not dark else ('#2a2230', '#c8b8c0', '#8a7a90')
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="bob"><path d="M -50,0 C -30,14 30,14 54,-2 L 40,-4 L -40,-4 Z" fill="{hull}"/>'
            f'<path d="M 0,-4 L 0,-120" stroke="{hull}" stroke-width="3"/><path d="M 2,-118 C 40,-90 54,-40 50,-8 L 4,-8 Z" fill="{sail}"/>'
            f'<path d="M 2,-118 C 20,-90 30,-50 30,-8 L 50,-8 C 54,-40 40,-90 2,-118 Z" fill="{sails}"/><path d="M -24,-4 L -10,-24 L 4,-4" fill="none" stroke="{hull}" stroke-width="2"/></g></g>')

def house(x, y, w, h, seed=1, dusk=False, lit_window=False):
    wall, wl, ws = ('#d2ab80', '#e4c294', '#a8825e') if not dusk else ('#a8807c', '#c49a8a', '#6a5068')
    r = random.Random(seed)
    door = f'<path d="M {x+w*.35},{y} L {x+w*.35},{y-h*.5} L {x+w*.55},{y-h*.5} L {x+w*.55},{y} Z" fill="#3a2a26"/>'
    win = ''.join(f'<rect x="{x+w*k}" y="{y-h*.82}" width="{w*.1}" height="{h*.12}" fill="{"#ffd28a" if lit_window else "#4a3430"}"/>' for k in (.15, .7))
    awning = f'<path d="M {x+w*.6},{y-h} L {x+w*1.05},{y-h} L {x+w*1.05},{y-h-h*.08} L {x+w*.6},{y-h-h*.08} Z" fill="#8a6a3a"/><path d="M {x+w*.62},{y-h} L {x+w*.62},{y-h*.6} M {x+w*1.02},{y-h} L {x+w*1.02},{y-h*.6}" stroke="#6a4a2a" stroke-width="2"/>' if r.random() < .6 else ''
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{wall}"/><rect x="{x}" y="{y-h}" width="{w*.18}" height="{h}" fill="{wl}"/>'
            f'<rect x="{x+w*.8}" y="{y-h}" width="{w*.2}" height="{h}" fill="{ws}"/><rect x="{x-3}" y="{y-h-6}" width="{w+6}" height="7" fill="{ws}"/>'
            f'{door}{win}{awning}<rect x="{x+w}" y="{y-h+6}" width="10" height="{h-6}" fill="#000" opacity=".12"/>')

def granary(x, y, r_, dusk=False):
    c, cl, cs = ('#c9a070', '#dcb886', '#9a7652') if not dusk else ('#9a7a80', '#b49090', '#5a4a60')
    return (f'<path d="M {x-r_},{y} C {x-r_},{y-r_*1.5} {x-r_*.3},{y-r_*2.1} {x},{y-r_*2.1} C {x+r_*.3},{y-r_*2.1} {x+r_},{y-r_*1.5} {x+r_},{y} Z" fill="{c}"/>'
            f'<path d="M {x-r_},{y} C {x-r_},{y-r_*1.5} {x-r_*.3},{y-r_*2.1} {x},{y-r_*2.1} C {x-r_*.5},{y-r_*1.6} {x-r_*.6},{y-r_} {x-r_*.5},{y} Z" fill="{cl}"/>'
            f'<path d="M {x+r_*.4},{y} C {x+r_*.6},{y-r_} {x+r_*.4},{y-r_*1.7} {x},{y-r_*2.1} C {x+r_*.3},{y-r_*2.1} {x+r_},{y-r_*1.5} {x+r_},{y} Z" fill="{cs}"/>'
            f'<rect x="{x-r_*.18}" y="{y-r_*.5}" width="{r_*.36}" height="{r_*.32}" fill="#3a2a22"/>')

def field(y0, y1, dusk=False):
    c1, c2 = ('#8aa04a', '#a8b85a') if not dusk else ('#5a6058', '#6a6a60')
    rows = ''.join(f'<path d="M -120,{y} L 660,{y-10}" stroke="{c2}" stroke-width="3" opacity=".6"/>' for y in range(int(y0) + 10, int(y1), 12))
    stalks = ''.join(f'<g class="reed" style="animation-delay:-{(i%7)*.4:.1f}s"><path d="M {x},{y1} l 0,-26 M {x},{y1-26} l -3,-8 M {x},{y1-26} l 3,-8" stroke="#c8b05a" stroke-width="2"/></g>' for i, x in enumerate(range(-100, 640, 14)))
    return f'<rect x="-120" y="{y0}" width="780" height="{y1-y0}" fill="{c1}"/>{rows}{stalks}'

def glyph_band(x, y, w, h, seed=1, col='#2f5fa8', bg='#e8d8b0', vertical=True):
    """Decorative hieroglyph-like marks (stylised, not real text)."""
    r = random.Random(seed); out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
    shapes = ['M -6,-6 L 6,-6 L 6,6 L -6,6 Z', 'M -7,4 Q 0,-10 7,4 Z', 'M -7,0 L 7,0 M 0,-7 L 0,7', 'M -6,6 L 0,-7 L 6,6 Z',
              'M -7,-3 C -3,-9 3,-9 7,-3 C 3,3 -3,3 -7,-3 Z M -1,-3 A 1.5,1.5 0 1 0 1,-3', 'M -6,-7 L -6,7 M 0,-7 L 0,7 M 6,-7 L 6,7', 'M -7,5 C -7,-6 7,-6 7,5']
    n = int((h if vertical else w) / 20)
    for i in range(n):
        cx = x + w / 2 if vertical else x + 12 + i * 20; cy = y + 12 + i * 20 if vertical else y + h / 2
        out += f'<path d="{r.choice(shapes)}" transform="translate({cx:.0f},{cy:.0f})" fill="none" stroke="{col}" stroke-width="1.8"/>'
    return out

def column(x, y_top, y_bot, w=50, dark=False, seed=1):
    base, lit, sh = ('#d8c49a', '#ecdcb6', '#a8926a') if not dark else ('#4a4a62', '#5e5e7a', '#2c2c42')
    cap = (f'<path d="M {x-w*.9},{y_top+30} C {x-w*.9},{y_top} {x+w*.9},{y_top} {x+w*.9},{y_top+30} Z" fill="{lit}"/>'
           f'<path d="M {x},{y_top+4} C {x+w*.5},{y_top+4} {x+w*.9},{y_top+12} {x+w*.9},{y_top+30} L {x},{y_top+30} Z" fill="{sh}"/>')
    return (f'<rect x="{x-w/2}" y="{y_top+28}" width="{w}" height="{y_bot-y_top-28}" fill="{base}"/>'
            f'<rect x="{x-w/2}" y="{y_top+28}" width="{w*.25}" height="{y_bot-y_top-28}" fill="{lit}"/>'
            f'<rect x="{x+w*.22}" y="{y_top+28}" width="{w*.28}" height="{y_bot-y_top-28}" fill="{sh}"/>'
            + glyph_band(x - w * .18, y_top + 60, w * .36, (y_bot - y_top) * .45, seed, '#2f5fa8' if not dark else '#7a7aa8', bg='none')
            + f'<rect x="{x-w*.6}" y="{y_top+28}" width="{w*1.2}" height="10" fill="{sh}"/>{cap}'
            + f'<rect x="{x-w*.6}" y="{y_bot-10}" width="{w*1.2}" height="10" fill="{sh}"/>')

def oil_lamp(x, y, s=1, glowr=180):
    return (f'{glow(x, y-14*s, glowr, "fireGlow")}<g transform="translate({x},{y}) scale({s})"><path d="M -18,0 C -18,-12 18,-12 22,-4 L 30,-8 L 26,0 Z" fill="#a87a4a"/>'
            f'<path d="M -18,0 C -18,-12 0,-12 4,-10 C -6,-6 -10,-2 -12,0 Z" fill="#c8945a"/>'
            f'<g class="flameE"><path d="M 26,-8 C 32,-14 30,-26 26,-34 C 22,-26 20,-14 26,-8 Z" fill="#ffc870"/><path d="M 26,-10 C 29,-14 28,-21 26,-25 C 24,-21 23,-14 26,-10 Z" fill="#fff2cc"/></g></g>')

def mummy(x, y, s=1, kind='cat'):
    """Wrapped animal mummy: tall cat shape with painted face, or a long canine bundle."""
    if kind == 'cat':
        body = ('<path d="M -14,0 C -18,-40 -16,-70 -10,-80 L -12,-98 L -4,-86 L 4,-86 L 12,-98 L 10,-80 C 16,-70 18,-40 14,0 Z" fill="#c8b088"/>'
                + ''.join(f'<path d="M -16,{-y_} L 16,{-y_-6}" stroke="#9a8460" stroke-width="2"/><path d="M -16,{-y_-6} L 16,{-y_}" stroke="#a89068" stroke-width="1.4"/>' for y_ in range(8, 70, 12))
                + '<ellipse cx="0" cy="-84" rx="9" ry="8" fill="#3a2a22"/><circle cx="-3.5" cy="-86" r="1.8" fill="#e8d8b0"/><circle cx="3.5" cy="-86" r="1.8" fill="#e8d8b0"/>')
    else:
        body = ('<path d="M -40,0 C -44,-14 -30,-24 0,-24 C 30,-24 44,-14 40,0 Z" fill="#b8a07a"/>'
                + ''.join(f'<path d="M {x_},-22 L {x_+8},0" stroke="#8a7656" stroke-width="2"/>' for x_ in range(-36, 36, 9))
                + '<path d="M 32,-18 L 52,-30 L 50,-8 Z" fill="#2a2228"/><path d="M 38,-24 L 40,-40 L 46,-26 Z" fill="#2a2228"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{body}</g>'

def jar(x, y, s=1, col='#a8744a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -14,0 C -26,-20 -24,-50 -10,-60 L -10,-68 L 10,-68 L 10,-60 C 24,-50 26,-20 14,0 Z" fill="{col}"/>'
            f'<path d="M 4,-60 C 18,-50 20,-20 10,0 L 14,0 C 26,-20 24,-50 10,-60 Z" fill="#000" opacity=".25"/><rect x="-12" y="-72" width="24" height="6" rx="2" fill="#6a4630"/></g>')

def papyrus_card(x, y, w, h, extra=''):
    return (f'<g><rect x="{x+6}" y="{y+8}" width="{w}" height="{h}" rx="6" fill="#0a0612" opacity=".35" filter="url(#b4)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#papyrusG)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#000" filter="url(#papyrus)" opacity=".55"/>'
            f'<rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="4" fill="none" stroke="#b8862e" stroke-width="1.6"/>{extra}</g>')

# gold line icons (24-unit box, centred)
ICON = {
    'nile': 'M -11,-2 C -6,-6 -2,2 3,-2 C 7,-5 9,-1 11,-2 M -11,5 C -6,1 -2,9 3,5 C 7,2 9,6 11,5 M -11,-9 C -6,-13 -2,-5 3,-9 C 7,-12 9,-8 11,-9',
    'field': 'M -10,10 L -10,-4 M -10,-4 L -14,-10 M -10,-4 L -6,-10 M 0,10 L 0,-6 M 0,-6 L -4,-12 M 0,-6 L 4,-12 M 10,10 L 10,-4 M 10,-4 L 6,-10 M 10,-4 L 14,-10',
    'grain': 'M -11,10 C -11,-6 -5,-12 0,-12 C 5,-12 11,-6 11,10 Z M -4,4 L 4,4',
    'mouse': 'M -10,4 C -9,-4 4,-6 8,2 C 9,5 7,6 5,6 L -8,6 C -10,6 -11,5 -10,4 Z M -5,-2 A 3,3 0 1 1 -4.9,-2.1 M 8,4 C 12,4 13,0 14,-2',
    'cat': 'M -8,10 C -12,0 -10,-6 -6,-8 L -8,-14 L -3,-10 L 3,-10 L 8,-14 L 6,-8 C 10,-6 12,0 8,10 Z',
    'dog': 'M -10,10 L -8,-2 L -10,-14 L -4,-6 L 4,-6 L 10,-12 L 8,-2 L 12,2 L 6,4 L 4,10 Z',
    'shield': 'M 0,-12 L 10,-8 C 10,4 6,9 0,12 C -6,9 -10,4 -10,-8 Z',
    'family': 'M -6,-6 A 3.5,3.5 0 1 1 -5.9,-6.1 M 6,-6 A 3.5,3.5 0 1 1 6.1,-6.1 M -12,10 C -12,2 0,2 0,10 M 0,10 C 0,2 12,2 12,10 M 0,4 A 2.5,2.5 0 1 1 0.1,3.9',
    'lotus': 'M 0,10 C -2,0 -2,-6 0,-12 C 2,-6 2,0 0,10 M 0,10 C -8,4 -12,-2 -12,-8 C -6,-6 -2,0 0,10 M 0,10 C 8,4 12,-2 12,-8 C 6,-6 2,0 0,10',
    'ankh': 'M 0,-2 C -6,-6 -6,-14 0,-14 C 6,-14 6,-6 0,-2 Z M 0,-2 L 0,13 M -8,1 L 8,1',
    'eye': 'M -12,0 C -6,-7 6,-7 12,0 C 6,6 -6,6 -12,0 Z M 0,0 A 3,3 0 1 1 0.1,-0.1 M -2,5 L -5,12 M 6,4 C 8,8 11,8 12,6',
    'hunt': 'M -12,8 L 4,-8 M 4,-8 L 0,-8 M 4,-8 L 4,-4 M -6,8 C -2,2 4,2 10,6',
    'guard': 'M -10,10 L -10,-4 L 0,-12 L 10,-4 L 10,10 Z M -3,10 L -3,2 L 3,2 L 3,10',
    'heart': 'M 0,10 C -10,2 -12,-4 -8,-9 C -4,-12 0,-8 0,-5 C 0,-8 4,-12 8,-9 C 12,-4 10,2 0,10 Z',
    'feather': 'M 0,12 C -2,4 -6,-6 0,-13 C 6,-6 2,4 0,12 Z M 0,12 L 0,-10',
    'scale': 'M 0,-12 L 0,10 M -10,-6 L 10,-6 M -10,-6 L -14,2 L -6,2 Z M 10,-6 L 6,2 L 14,2 Z M -6,10 L 6,10',
    'pet': 'M -10,10 C -10,-2 10,-2 10,10 M -4,-6 A 4,4 0 1 1 -3.9,-6.1 M 6,-2 L 10,-8 L 12,-2',
}
def icon(name, x, y, s=1.6, col='#e0b04a', w=2):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="{ICON[name]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></g>'
