# Scene toolkit for The Contractor Survival Guide (Phase 02).
# Frame = 540x960 design units (render x4 -> 2160x3840). Subtitle band y 576-720.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'phase01'))
import rig, cast, sup  # noqa

W, H = 540, 960
UNIT = 562 / 174

def uid(p='s'):
    return rig.uid(p)

DEFS = '''
<filter id="grain" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
<filter id="dof" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="dof2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="4.5"/></filter>
<filter id="bokeh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.6"/></filter>
<filter id="haze" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="soft2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="moteFar" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="0.9"/></filter>
<filter id="moteGlow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="1.1" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="pkm" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#7a4656"/><rect width="4" height="8" fill="#4f6a8a" opacity=".55"/><rect width="8" height="4" fill="#e7dcc8" opacity=".35"/></pattern>
<pattern id="concrete" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#8d8f93"/><circle cx="8" cy="12" r="1.2" fill="#76787d"/><circle cx="40" cy="30" r="1.6" fill="#7a7c81"/><circle cx="22" cy="48" r="1" fill="#a3a5a8"/><circle cx="52" cy="8" r="1" fill="#a3a5a8"/><path d="M 0,36 C 14,34 20,40 34,37" stroke="#7f8185" stroke-width=".8" fill="none"/></pattern>
'''

GRADES = {
    # colour grade per mood (matrix), never yellow
    'day':   "1.0 0 0 0 0.0  0 1.0 0 0 0.005  0 0 1.04 0 0.02  0 0 0 1 0",
    'night': "0.82 0 0 0 0.01  0 0.84 0 0 0.02  0 0 0.98 0 0.08  0 0 0 1 0",
    'dawn':  "0.78 0 0 0 0.0  0 0.82 0 0 0.02  0 0 1.0 0 0.09  0 0 0 1 0",
    'dream': "1.02 0 0 0 0.04  0 0.98 0 0 0.03  0 0 1.02 0 0.06  0 0 0 1 0",
    'tense': "0.9 0 0 0 0.0  0 0.9 0 0 0.01  0 0 0.98 0 0.04  0 0 0 1 0",
}

def frame(body, grade='day', sub=None, tag=None, overlay='', vig=.7, label=''):
    gid = uid('gr'); vid = uid('vg')
    g = (f'<filter id="{gid}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{GRADES[grade]}"/></filter>'
         f'<radialGradient id="{vid}" gradientUnits="userSpaceOnUse" cx="270" cy="420" r="640"><stop offset=".5" stop-color="#05060a" stop-opacity="0"/><stop offset="1" stop-color="#05060a" stop-opacity="{vig}"/></radialGradient>')
    out = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><defs>{g}</defs><g filter="url(#{gid})">{body}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#{vid})"/>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".06" style="mix-blend-mode:screen"/>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".05" style="mix-blend-mode:overlay"/>')
    out += overlay
    if tag: out += pill(tag)
    if sub: out += subtitle(*sub)
    return out + '</svg>'

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')

def subtitle(th, en='', y=712):
    lines = th.split('\n'); el = en.split('\n') if en else []
    n = len(lines); y0 = y - (n - 1) * 26 / 2 - (len(el) * 17) / 2
    out = '<g class="sub" font-family="IBM Plex Sans Thai, sans-serif" text-anchor="middle">'
    for i, l in enumerate(lines):
        out += (f'<text x="270" y="{y0+i*26:.0f}" font-size="20" font-weight="700" fill="#ffd84a" stroke="#14121a" stroke-width="4.5" '
                f'stroke-linejoin="round" paint-order="stroke">{esc(l)}</text>')
    for i, l in enumerate(el):
        out += (f'<text x="270" y="{y0+(n-1)*26+22+i*17:.0f}" font-family="Inter, sans-serif" font-size="13" font-weight="500" fill="#fff" '
                f'stroke="#14121a" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke">{esc(l)}</text>')
    return out + '</g>'

def pill(text, x=24, y=34):
    w = 18 + len(text) * 8.2
    return (f'<g font-family="IBM Plex Sans Thai, sans-serif"><rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="#17151f" fill-opacity=".86" stroke="#8b6fd6" stroke-width="1.4"/>'
            f'<text x="{x+w/2:.0f}" y="{y+19}" font-size="13" font-weight="600" fill="#e9e3ff" text-anchor="middle">{esc(text)}</text></g>')

def rule_card(n, text, y=96):
    # Rule Number graphic: red badge + title, top of frame, above the subtitle band
    return (f'<g class="rule" font-family="IBM Plex Sans Thai, sans-serif">'
            f'<rect x="40" y="{y}" width="460" height="92" rx="10" fill="#15141b" fill-opacity=".9"/>'
            f'<rect x="40" y="{y}" width="92" height="92" rx="10" fill="#8e1b24"/>'
            f'<text x="86" y="{y+30}" font-size="13" fill="#ffd9dc" text-anchor="middle" font-weight="600">กฎข้อที่</text>'
            f'<text x="86" y="{y+76}" font-size="44" fill="#fff" text-anchor="middle" font-weight="700">{n}</text>'
            f'<text x="150" y="{y+56}" font-size="27" fill="#fff" font-weight="700">{esc(text)}</text>'
            f'<rect x="150" y="{y+68}" width="70" height="3" fill="#e0404c"/></g>')

def shadow(cx, cy, rx, ry, op=.45, col='#0b0a10'):
    return f'<ellipse cx="{cx+rx*0.12:.1f}" cy="{cy+ry*0.25:.1f}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#soft)"/>'

def contact(cx, cy, rx, op=.6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{max(2, rx*0.08):.1f}" fill="#0b0a10" opacity="{op}" filter="url(#soft2)"/>'

def beam(pts, col='#fff4ea', op=.28, fade_to=None):
    """volumetric light beam: polygon pts, gradient from first point toward fade_to"""
    gid = uid('bm')
    x1, y1 = pts[0]; x2, y2 = fade_to or pts[len(pts) // 2]
    d = 'M ' + ' L '.join(f'{x},{y}' for x, y in pts) + ' Z'
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
            f'<path d="{d}" fill="url(#{gid})" style="mix-blend-mode:screen" filter="url(#soft2)"/>')

def glow(cx, cy, r, col, op=.5):
    gid = uid('gl')
    return (f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})" style="mix-blend-mode:screen"/>')

def motes(region, n=40, seed=1, col='#fff6ec', avoid=None):
    """dust in a light beam: sharp glowing specks + blurred far ones. region=(x0,y0,x1,y1)"""
    r = random.Random(seed); x0, y0, x1, y1 = region
    sharp = far = ''
    for i in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1)
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3]:
            continue
        if r.random() < .45:
            sharp += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.6,1.3):.2f}" fill="{col}" opacity="{r.uniform(.5,.95):.2f}"/>'
        else:
            far += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(1.4,3.2):.2f}" fill="{col}" opacity="{r.uniform(.15,.4):.2f}"/>'
    return f'<g class="motes" filter="url(#moteGlow)">{sharp}</g><g filter="url(#moteFar)">{far}</g>'

def person(c, view, x, ground, scale, ex=None, h_cm=174):
    """place a rig character: scale = px per rig unit for a 174 cm person; feet at ground."""
    k = scale * h_cm / 174
    return f'<g transform="translate({x},{ground-497*k:.1f}) scale({k:.4f})">{rig.figure(c, view, ex)}</g>'

def person_flip(c, view, x, ground, scale, ex=None, h_cm=174):
    k = scale * h_cm / 174
    return f'<g transform="translate({x},{ground-497*k:.1f}) scale({-k:.4f},{k:.4f})">{rig.figure(c, view, ex)}</g>'

def text(x, y, s, size=12, col='#e8e6ef', w=500, anchor='start', fam='IBM Plex Sans Thai, sans-serif', extra=''):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

# ------------------------------------------------------------------ architecture
def room(vp=(270, 420), back=(110, 150, 430, 520), wall='#6f6a74', wall_l='#857f88', wall_s='#56525c',
         floor='#5a524f', floor_line='#4a4341', ceil='#3d3940', planks=True, floor_tiles=False, ceil_on=True):
    """one-point perspective box: back wall rect, side walls, floor, ceiling."""
    bx0, by0, bx1, by1 = back
    out = (f'<path d="M 0,0 L {bx0},{by0} L {bx0},{by1} L 0,{H} Z" fill="{wall_l}"/>'
           f'<path d="M {W},0 L {bx1},{by0} L {bx1},{by1} L {W},{H} Z" fill="{wall_s}"/>'
           f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" fill="{wall}"/>'
           f'<path d="M 0,{H} L {bx0},{by1} L {bx1},{by1} L {W},{H} Z" fill="{floor}"/>')
    if ceil_on:
        out += f'<path d="M 0,0 L {W},0 L {bx1},{by0} L {bx0},{by0} Z" fill="{ceil}"/>'
    vx, vy = vp
    if planks:
        for i in range(-6, 18):
            xb = bx0 + (bx1 - bx0) * i / 11
            # extend line from vanishing point through back-wall floor edge to bottom of frame
            t = (H - vy) / (by1 - vy)
            xf = vx + (xb - vx) * t
            out += f'<path d="M {xb:.1f},{by1} L {xf:.1f},{H}" stroke="{floor_line}" stroke-width="1.2" opacity=".7"/>'
    if floor_tiles:
        y = by1; step = 10
        while y < H:
            f = (y - vy) / (by1 - vy)
            xl = vx + (bx0 - vx) * f; xr = vx + (bx1 - vx) * f
            xl = max(xl, -50); xr = min(xr, W + 50)
            out += f'<path d="M {xl - (y-by1)*2:.1f},{y:.1f} L {xr + (y-by1)*2:.1f},{y:.1f}" stroke="{floor_line}" stroke-width="1" opacity=".55"/>'
            step *= 1.35; y += step
    # skirting
    out += (f'<rect x="{bx0}" y="{by1-8}" width="{bx1-bx0}" height="8" fill="{wall_s}" opacity=".6"/>')
    return out

def window(x, y, w, h, sky='#cfe0ee', frame='#e9e6e2', bars=2, view=''):
    out = f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" fill="{frame}"/>'
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>' + view
    for i in range(1, bars):
        out += f'<rect x="{x + w*i/bars - 2:.1f}" y="{y}" width="4" height="{h}" fill="{frame}"/>'
    out += f'<rect x="{x}" y="{y + h*0.55:.1f}" width="{w}" height="4" fill="{frame}"/>'
    out += f'<rect x="{x-10}" y="{y+h+4}" width="{w+20}" height="8" fill="{frame}" opacity=".9"/>'
    return out

def plywood_stack(x, y, w=150, n=6, face='#d7b48d', edge='#b98f63', top=14, lean=False):
    out = shadow(x + w / 2, y + 4, w * 0.6, 10, .5)
    for i in range(n):
        yy = y - i * 6
        out += f'<rect x="{x}" y="{yy-6}" width="{w}" height="6" fill="{edge if i%2 else "#c79d70"}"/>'
        out += ''.join(f'<rect x="{x+j}" y="{yy-5}" width="1" height="4" fill="#9c7650" opacity=".5"/>' for j in range(4, w, 9))
    yt = y - n * 6
    out += f'<path d="M {x},{yt} L {x+w},{yt} L {x+w-top*0.6},{yt-top} L {x+top*0.6},{yt-top} Z" fill="{face}"/>'
    out += f'<path d="M {x+20},{yt-4} C {x+50},{yt-8} {x+80},{yt-3} {x+120},{yt-9}" stroke="#c49f75" stroke-width="1" fill="none"/>'
    out += f'<text x="{x+w/2}" y="{yt-4}" font-family="Inter" font-size="6" fill="#8a6a46" text-anchor="middle" font-weight="700">HMR 16mm</text>'
    return out

def board_leaning(x, y, w, h, face='#d7b48d', edge='#a7825a', lam=None):
    out = shadow(x + w * 0.7, y + h, w * 0.6, 8, .45)
    out += f'<path d="M {x},{y+h} L {x+w*0.25},{y} L {x+w*0.25+w},{y} L {x+w},{y+h} Z" fill="{face}"/>'
    out += f'<path d="M {x+w},{y+h} L {x+w*0.25+w},{y} L {x+w*0.25+w+5},{y+2} L {x+w+5},{y+h} Z" fill="{edge}"/>'
    if lam: out += f'<path d="M {x+4},{y+h-4} L {x+w*0.25+4},{y+4} L {x+w*0.25+w-4},{y+4} L {x+w-4},{y+h-4} Z" fill="{lam}"/>'
    return out

def sawhorse(x, y, s=1.0, col='#a77a4d'):
    d = col
    return (shadow(x, y, 46 * s, 6, .45) +
            f'<g transform="translate({x},{y}) scale({s})"><rect x="-48" y="-44" width="96" height="8" fill="{d}"/><rect x="-48" y="-44" width="96" height="3" fill="#c49a6b"/>'
            f'<path d="M -40,-36 L -50,0 L -44,0 L -34,-36 Z M 40,-36 L 50,0 L 44,0 L 34,-36 Z" fill="#8a603a"/>'
            f'<path d="M -30,-36 L -36,0 L -31,0 L -25,-36 Z M 30,-36 L 36,0 L 31,0 L 25,-36 Z" fill="#6e4b2c"/></g>')

def toolbox(x, y, s=1.0, col='#c4433c'):
    return (shadow(x, y, 30 * s, 5, .5) +
            f'<g transform="translate({x},{y}) scale({s})"><rect x="-30" y="-26" width="60" height="26" rx="3" fill="{col}"/>'
            f'<rect x="-30" y="-26" width="60" height="7" rx="2" fill="#d8605a"/><rect x="-30" y="-6" width="60" height="6" fill="#8d2c28"/>'
            f'<path d="M -12,-26 L -12,-34 L 12,-34 L 12,-26" fill="none" stroke="#2b2b30" stroke-width="3"/><rect x="-4" y="-21" width="8" height="5" fill="#c9cdd4"/></g>')

def drill(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -18,-30 L 16,-30 L 18,-20 L -6,-20 L -2,0 L -14,0 L -16,-20 Z" fill="#2e7d6b"/>'
            f'<path d="M -18,-30 L 16,-30 L 16,-26 L -18,-26 Z" fill="#3d9a85"/><rect x="-16" y="-2" width="16" height="7" rx="1" fill="#26282f"/>'
            f'<rect x="16" y="-27" width="10" height="4" fill="#9aa0aa"/><rect x="26" y="-26" width="10" height="2" fill="#c9cdd4"/></g>')

def bucket(x, y, s=1.0, col='#e8e4dc', label='#6e8fb0'):
    return (shadow(x, y, 16 * s, 4, .45) +
            f'<g transform="translate({x},{y}) scale({s})"><path d="M -14,-30 L 14,-30 L 12,0 L -12,0 Z" fill="{col}"/><path d="M 4,-30 L 14,-30 L 12,0 L 3,0 Z" fill="#c4bfb4"/>'
            f'<rect x="-13" y="-22" width="26" height="9" fill="{label}"/><ellipse cx="0" cy="-30" rx="14" ry="3" fill="#cfcac0"/></g>')

def cable(x0, y0, x1, y1, col='#2b2b30', sag=20):
    return f'<path d="M {x0},{y0} C {x0+(x1-x0)*0.3},{y0+sag} {x0+(x1-x0)*0.7},{y1+sag} {x1},{y1}" fill="none" stroke="{col}" stroke-width="2"/>'

def wall_clock(x, y, r, hh, mm, face='#efece6', rim='#2c2b31'):
    import math
    ah = math.radians((hh % 12 + mm / 60) * 30 - 90); am = math.radians(mm * 6 - 90)
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rim}"/><circle cx="{x}" cy="{y}" r="{r-3}" fill="{face}"/>'
    for i in range(12):
        a = math.radians(i * 30)
        out += f'<rect x="{x-0.7}" y="{y-r+5}" width="1.4" height="{3 if i%3 else 5}" fill="#4a4950" transform="rotate({i*30} {x} {y})"/>'
    out += f'<path d="M {x},{y} L {x+math.cos(ah)*r*0.5:.1f},{y+math.sin(ah)*r*0.5:.1f}" stroke="#222" stroke-width="2.4" stroke-linecap="round"/>'
    out += f'<path d="M {x},{y} L {x+math.cos(am)*r*0.75:.1f},{y+math.sin(am)*r*0.75:.1f}" stroke="#222" stroke-width="1.6" stroke-linecap="round"/>'
    return out + f'<circle cx="{x}" cy="{y}" r="1.8" fill="#c33c3c"/>'

def phone_hand(x, y, s=1.0, skin=None, screen='#2b3a5e', flip=False):
    sk = skin or cast.TAWAN_SKIN
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({s*f},{s})"><rect x="-9" y="-16" width="18" height="32" rx="3" fill="#1b1d25"/>'
            f'<rect x="-7" y="-14" width="14" height="27" rx="2" fill="{screen}"/>'
            f'<path d="M -12,-4 C -16,0 -16,12 -10,18 L 6,18 C 10,14 10,8 8,4 Z" fill="{sk["b"]}"/><path d="M -10,6 L 2,6 M -10,11 L 2,11" stroke="{sk["s"]}" stroke-width="1.6"/></g>')

def arm_to_ear(c, side='R', k=1.0):
    """pose overlay in rig units (front view): raise the viewer-left (character's right) arm to hold a phone at the ear"""
    sk = c['skin']; sh = c['shirt']
    s = -1 if side == 'L' else 1  # viewer-left arm is at negative x
    s = -1
    return (f'<path d="M -48,70 C -60,90 -62,120 -56,150 L -40,150 C -44,124 -42,96 -34,76 Z" fill="{sh["l"]}"/>'
            f'<path d="M -56,148 L -40,148 C -34,120 -36,70 -38,34 L -50,32 C -54,70 -58,110 -56,148 Z" fill="{sk["b"]}"/>'
            f'<path d="M -50,32 L -46,32 C -48,70 -50,110 -52,148 L -56,148 C -58,110 -54,70 -50,32 Z" fill="{sk["l"]}"/>'
            f'<rect x="-44" y="-14" width="11" height="26" rx="2.5" fill="#1b1d25" transform="rotate(-8 -38 0)"/>'
            f'<path d="M -52,36 C -56,24 -54,8 -46,0 L -36,4 C -38,14 -38,26 -38,36 Z" fill="{sk["b"]}"/>'
            f'<path d="M -44,6 L -36,8 M -46,14 L -37,15 M -46,22 L -37,22" stroke="{sk["s"]}" stroke-width="1.6"/>')

def blur(svg, f='dof'):
    return f'<g filter="url(#{f})">{svg}</g>'
