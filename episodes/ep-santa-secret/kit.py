"""Odd Hours kit for 'The Secret of Santa Claus'.
House style: flat cut-out shapes, 2-3 colour blocks per piece, no outlines.
Light passes (rim, bounce, AO, contact shadow, volumetric) are layered on top as
separate, toggleable groups so the characters stay flat and sharp."""
import random, math

W, H = 540, 960
FONT_TH = 'font-family="IBM Plex Sans Thai, Noto Sans Thai, sans-serif"'
FONT_HAND_TH = 'font-family="Sriracha, IBM Plex Sans Thai, sans-serif"'
FONT_HAND_EN = 'font-family="Caveat, Sriracha, cursive"'

# ------------------------------------------------------------------ filters / defs
def lit_filter(fid, rim='#ffe2b8', dx=-3, dy=0, rim_op=.9, bounce=None, bdy=-3, bounce_op=.45, ao=.32, tint=None):
    """Rim light on the side facing the light (dx<0 => rim on the right edge),
    optional bounce from below and an inner ambient-occlusion edge. Keeps fills flat."""
    t = ''
    src = 'SourceGraphic'
    if tint:
        t = f'<feColorMatrix in="SourceGraphic" type="matrix" values="{tint}" result="tg"/>'
        src = 'tg'
    b = ''
    merge_b = ''
    if bounce:
        b = (f'<feOffset in="SourceAlpha" dx="0" dy="{bdy}" result="bo"/>'
             f'<feComposite in="SourceAlpha" in2="bo" operator="out" result="be"/>'
             f'<feGaussianBlur in="be" stdDeviation="1.4" result="beb"/>'
             f'<feFlood flood-color="{bounce}" flood-opacity="{bounce_op}"/><feComposite in2="beb" operator="in" result="bnc"/>')
        merge_b = '<feMergeNode in="bnc"/>'
    return (f'<filter id="{fid}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">{t}'
            f'<feGaussianBlur in="SourceAlpha" stdDeviation="3.2" result="ab"/>'
            f'<feComposite in="SourceAlpha" in2="ab" operator="arithmetic" k2="1" k3="-1" result="inner"/>'
            f'<feFlood flood-color="#160c1e" flood-opacity="{ao}"/><feComposite in2="inner" operator="in" result="aoL"/>'
            f'<feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="o"/>'
            f'<feComposite in="SourceAlpha" in2="o" operator="out" result="edge"/>'
            f'<feGaussianBlur in="edge" stdDeviation=".7" result="eb"/>'
            f'<feFlood class="rimflood" flood-color="{rim}" flood-opacity="{rim_op}"/><feComposite in2="eb" operator="in" result="rimL"/>'
            f'{b}<feMerge><feMergeNode in="{src}"/><feMergeNode in="aoL"/>{merge_b}<feMergeNode in="rimL"/></feMerge></filter>')

MOON = '0.86 0 0 0 0  0 0.9 0 0 0.01  0 0 1.04 0 0.04  0 0 0 1 0'
WARM = '1.02 0 0 0 0.02  0 0.95 0 0 0  0 0 0.88 0 0  0 0 0 1 0'

DEFS = f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="grain" filterUnits="userSpaceOnUse" x="0" y="0" width="700" height="1120"><feTurbulence type="fractalNoise" baseFrequency="1.5" numOctaves="1" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
<filter id="stipple" filterUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="1" seed="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="discrete" tableValues="0 0 0 1"/><feFuncG type="discrete" tableValues="0 0 0 1"/><feFuncB type="discrete" tableValues="0 0 0 1"/></feComponentTransfer></filter>
<filter id="b1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1"/></filter>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="b4" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b16" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="b30" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="moteBlur" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="1.1"/></filter>
<filter id="moteGlow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sh" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="3" seed="11"/><feColorMatrix type="matrix" values="0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .2  0 0 0 .5 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="woodgrain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".008 .16" numOctaves="2" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 .12  0 0 0 0 .06  0 0 0 0 .08  0 0 0 .55 -.08"/><feComposite in2="SourceGraphic" operator="in"/></filter>
{lit_filter('litMoon', rim='#cfe0ff', dx=-3, rim_op=.85, bounce='#9fb6e6', tint=MOON)}
{lit_filter('litMoonL', rim='#cfe0ff', dx=3, rim_op=.85, bounce='#9fb6e6', tint=MOON)}
{lit_filter('litWarm', rim='#ffd7a8', dx=3, rim_op=.9, bounce='#e9a477', bounce_op=.35)}
{lit_filter('litWarmR', rim='#ffd7a8', dx=-3, rim_op=.9, bounce='#e9a477', bounce_op=.35)}
{lit_filter('litSanta', rim='#bcd4ff', dx=3, rim_op=.95, bounce='#ffb784', bdy=-4, bounce_op=.4)}
{lit_filter('litLamp', rim='#ffe0b0', dx=-3, rim_op=.85, bounce='#f0b48a', bounce_op=.3)}
<radialGradient id="vig" gradientUnits="userSpaceOnUse" cx="270" cy="440" r="640"><stop offset=".45" stop-color="#05060a" stop-opacity="0"/><stop offset="1" stop-color="#05060a" stop-opacity=".78"/></radialGradient>
<linearGradient id="beamWarm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2bd" stop-opacity=".42"/><stop offset="1" stop-color="#ffe2bd" stop-opacity="0"/></linearGradient>
<linearGradient id="beamMoon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".34"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>
<linearGradient id="skyNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1030"/><stop offset=".55" stop-color="#1d2552"/><stop offset="1" stop-color="#3a3f72"/></linearGradient>
<linearGradient id="skyDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060a22"/><stop offset=".6" stop-color="#141c48"/><stop offset="1" stop-color="#2b3266"/></linearGradient>
<linearGradient id="aur1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8cffd2" stop-opacity="0"/><stop offset=".45" stop-color="#7ef0c4" stop-opacity=".55"/><stop offset=".8" stop-color="#5ad1b0" stop-opacity=".25"/><stop offset="1" stop-color="#a989ff" stop-opacity="0"/></linearGradient>
<linearGradient id="aur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c79bff" stop-opacity="0"/><stop offset=".5" stop-color="#b48cff" stop-opacity=".4"/><stop offset="1" stop-color="#6fe3c0" stop-opacity="0"/></linearGradient>
<radialGradient id="moonGlow"><stop offset="0" stop-color="#eef3ff" stop-opacity=".55"/><stop offset=".35" stop-color="#bcd0ff" stop-opacity=".18"/><stop offset="1" stop-color="#bcd0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="fireGlow"><stop offset="0" stop-color="#ffc48a" stop-opacity=".55"/><stop offset=".5" stop-color="#ff9a62" stop-opacity=".16"/><stop offset="1" stop-color="#ff9a62" stop-opacity="0"/></radialGradient>
<radialGradient id="lampGlow"><stop offset="0" stop-color="#fff0d6" stop-opacity=".6"/><stop offset=".4" stop-color="#ffd9a8" stop-opacity=".18"/><stop offset="1" stop-color="#ffd9a8" stop-opacity="0"/></radialGradient>
<radialGradient id="coolGlow"><stop offset="0" stop-color="#d6e2ff" stop-opacity=".45"/><stop offset="1" stop-color="#d6e2ff" stop-opacity="0"/></radialGradient>
<radialGradient id="contact"><stop offset="0" stop-color="#0a0610" stop-opacity=".75"/><stop offset="1" stop-color="#0a0610" stop-opacity="0"/></radialGradient>
<linearGradient id="snowGround" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9d4f0"/><stop offset="1" stop-color="#7d88b8"/></linearGradient>
<linearGradient id="woodWall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3a3c"/><stop offset=".6" stop-color="#3c2530"/><stop offset="1" stop-color="#241622"/></linearGradient>
<linearGradient id="table" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a4c3e"/><stop offset=".5" stop-color="#5a3436"/><stop offset="1" stop-color="#2e1a26"/></linearGradient>
<linearGradient id="paperG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4e7cc"/><stop offset="1" stop-color="#d9c3a0"/></linearGradient>
<linearGradient id="fadeUp" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0b0812" stop-opacity=".85"/><stop offset="1" stop-color="#0b0812" stop-opacity="0"/></linearGradient>
<clipPath id="cSanta"><path d="M -33,-12 C -33,-46 33,-46 33,-12 L 32,8 C 30,24 15,36 0,38 C -15,36 -30,24 -32,8 Z"/></clipPath>
<clipPath id="cTon"><path d="M -26,-8 C -26,-36 26,-36 26,-8 L 25,6 C 23,20 12,28 0,30 C -12,28 -23,20 -25,6 Z"/></clipPath>
<clipPath id="cKid"><path d="M -30,-12 C -30,-44 30,-44 30,-12 L 29,6 C 27,22 13,34 0,36 C -13,34 -27,22 -29,6 Z"/></clipPath>
<clipPath id="eSL"><path d="M -21,-4 C -17,-9.5 -9,-9.5 -5,-3 C -9,0.2 -17,0.2 -21,-4 Z"/></clipPath>
<clipPath id="eSR"><path d="M 21,-4 C 17,-9.5 9,-9.5 5,-3 C 9,0.2 17,0.2 21,-4 Z"/></clipPath>
<clipPath id="eTL"><path d="M -17,-2 C -14,-8.5 -6,-8.5 -3,-1 C -6,2.4 -14,2.4 -17,-2 Z"/></clipPath>
<clipPath id="eTR"><path d="M 17,-2 C 14,-8.5 6,-8.5 3,-1 C 6,2.4 14,2.4 17,-2 Z"/></clipPath>
<clipPath id="eKL"><path d="M -20,-2 C -16,-9 -7,-9 -3,-1 C -7,2.6 -16,2.6 -20,-2 Z"/></clipPath>
<clipPath id="eKR"><path d="M 20,-2 C 16,-9 7,-9 3,-1 C 7,2.6 16,2.6 20,-2 Z"/></clipPath>
<clipPath id="frame"><rect width="540" height="960"/></clipPath>
</defs></svg>'''

# ------------------------------------------------------------------ small helpers
def g(inner, t='', cls='', extra=''):
    a = f' transform="{t}"' if t else ''
    c = f' class="{cls}"' if cls else ''
    return f'<g{a}{c}{extra}>{inner}</g>'

def contact(cx, cy, rx, ry, op=.8):
    return f'<ellipse class="pass-contact" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#contact)" opacity="{op}"/>'

def glow(cx, cy, r, grad='lampGlow', cls='flick', op=1):
    return f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})" opacity="{op}" style="mix-blend-mode:screen"/>'

def beam(pts, grad='beamWarm', op=1, blur='b8', cls='pass-vol beam'):
    p = ' '.join(f'{x},{y}' for x, y in pts)
    return f'<polygon class="{cls}" points="{p}" fill="url(#{grad})" opacity="{op}" filter="url(#{blur})" style="mix-blend-mode:screen"/>'

def motes(seed, box, n, col='#fff3e2', cls='pass-vol'):
    """Dust in a light beam: sharp glowing near motes + soft far motes, drifting (CSS)."""
    r = random.Random(seed); x0, y0, x1, y1 = box; groups = ['', '', '']; far = ''
    for i in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1)
        if r.random() < .45:
            far += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.3,2.4):.1f}" opacity="{r.uniform(.2,.42):.2f}"/>'
        else:
            groups[i % 3] += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(.5,1.3):.1f}" opacity="{r.uniform(.5,.95):.2f}"/>'
    near = ''.join(f'<g class="drift d{k}">{s}</g>' for k, s in enumerate(groups))
    return f'<g class="{cls}" fill="{col}"><g class="drift d1" filter="url(#moteBlur)">{far}</g><g filter="url(#moteGlow)">{near}</g></g>'

def snow(seed, n, rmin, rmax, op, blur=None, dur=9, col='#eef3ff', box=(0, 0, 540, 960), sway=1):
    """Looping snowfall layer: two stacked copies fall one frame height (seamless)."""
    r = random.Random(seed); x0, y0, x1, y1 = box; hgt = y1 - y0; s = ''
    for i in range(n):
        s += f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(rmin,rmax):.1f}"/>'
    f = f' filter="url(#{blur})"' if blur else ''
    return (f'<g class="snow" fill="{col}" opacity="{op}"{f}><g class="sway" style="animation-duration:{dur*.7:.1f}s">'
            f'<g class="fall" style="--h:{hgt}px;animation-duration:{dur}s"><g>{s}</g><g transform="translate(0,{-hgt})">{s}</g></g></g></g>')

def stars(seed, n, box=(0, 0, 540, 520)):
    r = random.Random(seed); x0, y0, x1, y1 = box; out = ['', '', '']
    for i in range(n):
        out[i % 3] += f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(.4,1.3):.1f}" opacity="{r.uniform(.3,.9):.2f}"/>'
    return ''.join(f'<g class="twinkle t{k}" fill="#eef2ff">{s}</g>' for k, s in enumerate(out))

def aurora(y=120, op=1):
    return f'''<g class="aurora" opacity="{op}" style="mix-blend-mode:screen">
<g class="aw a1"><path d="M -80,{y+120} C 60,{y-40} 200,{y+60} 320,{y-20} C 420,{y-80} 520,{y+20} 640,{y-60} L 640,{y+140} C 520,{y+90} 420,{y+60} 320,{y+110} C 200,{y+170} 60,{y+90} -80,{y+230} Z" fill="url(#aur1)" filter="url(#b8)"/></g>
<g class="aw a2"><path d="M -60,{y+40} C 80,{y-70} 180,{y+10} 300,{y-60} C 400,{y-110} 500,{y-50} 620,{y-100} L 620,{y-20} C 500,{y+20} 400,{y-10} 300,{y+40} C 180,{y+100} 80,{y+20} -60,{y+130} Z" fill="url(#aur2)" filter="url(#b8)"/></g>
<g class="aw a3"><path d="M 40,{y+200} C 140,{y+60} 260,{y+120} 380,{y+40} C 450,{y} 520,{y+20} 600,{y-10} L 600,{y+60} C 520,{y+80} 450,{y+60} 380,{y+110} C 260,{y+180} 140,{y+130} 40,{y+260} Z" fill="url(#aur1)" filter="url(#b16)" opacity=".7"/></g>
</g>'''

def pine(x, y, h, c1='#16223a', c2='#1f3050', c3='#0e1628', snowcap='#c9d6f2', cap=True):
    """Chunky cut-out spruce: stacked tiers, lit side left, optional snow caps."""
    w = h * .42; tiers = 4; out = f'<rect x="{x-h*.03:.1f}" y="{y-h*.12:.1f}" width="{h*.06:.1f}" height="{h*.12:.1f}" fill="{c3}"/>'
    for i in range(tiers):
        ty = y - h * .1 - i * h * .21; tw = w * (1 - i * .2); th = h * .34
        out += f'<path d="M {x-tw:.1f},{ty:.1f} L {x:.1f},{ty-th:.1f} L {x+tw:.1f},{ty:.1f} Z" fill="{c1}"/>'
        out += f'<path d="M {x-tw:.1f},{ty:.1f} L {x:.1f},{ty-th:.1f} L {x-tw*.15:.1f},{ty:.1f} Z" fill="{c2}"/>'
        out += f'<path d="M {x+tw*.2:.1f},{ty:.1f} L {x:.1f},{ty-th:.1f} L {x+tw:.1f},{ty:.1f} Z" fill="{c3}" opacity=".6"/>'
        if cap:
            out += f'<path d="M {x-tw*.62:.1f},{ty-th*.36:.1f} L {x:.1f},{ty-th:.1f} L {x+tw*.25:.1f},{ty-th*.58:.1f} L {x-tw*.1:.1f},{ty-th*.48:.1f} Z" fill="{snowcap}" opacity=".85"/>'
    return out

def gear_path(r, teeth, depth=None, hole=None):
    depth = depth or r * .16; pts = []
    n = teeth * 4
    for i in range(n):
        a = 2 * math.pi * i / n; rr = r if (i % 4) in (1, 2) else r - depth
        pts.append(f'{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}')
    d = 'M ' + ' L '.join(pts) + ' Z'
    if hole:
        d += f' M {hole},0 A {hole},{hole} 0 1 0 {-hole},0 A {hole},{hole} 0 1 0 {hole},0 Z'
    return d

def gear(cx, cy, r, teeth, col='#b07a46', lit='#d29a5c', dark='#6e4630', dur=8, rev=False, spokes=True):
    body = f'<path d="{gear_path(r, teeth, hole=r*.18)}" fill="{col}" fill-rule="evenodd"/>'
    body += f'<path d="{gear_path(r*.78, teeth, depth=0.01)}" fill="{dark}" opacity=".35"/>'
    if spokes:
        for k in range(5):
            a = k * 72
            body += f'<rect x="{-r*.07:.1f}" y="{-r*.72:.1f}" width="{r*.14:.1f}" height="{r*.54:.1f}" fill="{lit}" transform="rotate({a})"/>'
    body += f'<circle r="{r*.2:.1f}" fill="{lit}"/><circle r="{r*.09:.1f}" fill="{dark}"/>'
    # lit/shade halves are fixed to the light, not the rotation
    shade = f'<path d="M 0,{-r} A {r},{r} 0 0 1 0,{r} Z" fill="#1a0c14" opacity=".28"/>'
    sp = 'spinR' if rev else 'spin'
    return (f'<g transform="translate({cx},{cy})"><g class="{sp}" style="animation-duration:{dur}s">{body}</g>'
            f'<g clip-path="none">{shade if False else ""}</g></g>')

def grade(col, op, mode='soft-light'):
    return f'<rect width="540" height="960" fill="{col}" opacity="{op}" style="mix-blend-mode:{mode}" class="pass-grade"/>'

def finish(vig=True):
    v = '<rect width="540" height="960" fill="url(#vig)" class="pass-grade"/>' if vig else ''
    return v + ('<g class="pass-grade"><rect width="540" height="960" filter="url(#stipple)" opacity=".08" style="mix-blend-mode:overlay"/></g>')

# ------------------------------------------------------------------ eyes / lids (blink)
def lids(kind, skin):
    if kind == 'S':
        L = 'M -22,-4 C -17,-11 -9,-11 -4,-3 C -9,1.4 -17,1.4 -22,-4 Z'
        line = 'M -21,-2 C -17,1 -9,1 -5,-1.5'
    elif kind == 'T':
        L = 'M -18,-2 C -14,-10 -6,-10 -2,-1 C -6,3.4 -14,3.4 -18,-2 Z'
        line = 'M -17,0 C -13,3 -7,3 -3,0.5'
    else:
        L = 'M -21,-2 C -16,-10.5 -7,-10.5 -2,-1 C -7,3.6 -16,3.6 -21,-2 Z'
        line = 'M -20,0 C -15,3.2 -8,3.2 -3,0.6'
    R = L.replace('-', '§').replace('§', '-')  # placeholder, mirrored below
    mir = lambda d: ' '.join((('%s' % (-float(t.split(',')[0]))) + ',' + t.split(',')[1]) if ',' in t else t for t in d.split(' '))
    return (f'<g class="blink"><path d="{L}" fill="{skin}"/><path d="{mir(L)}" fill="{skin}"/>'
            f'<path d="{line} M {mir(line)[2:]}" fill="none" stroke="#2a1a1c" stroke-width="1.7" stroke-linecap="round"/></g>')

def mirror(d):
    out = []
    for t in d.split(' '):
        if ',' in t:
            a, b = t.split(',')
            out.append(f'{-float(a):g},{b}')
        else:
            out.append(t)
    return ' '.join(out)

# ------------------------------------------------------------------ SANTA (Joulupukki)
SK = dict(skin='#f6d2bd', sh='#e6b39e', deep='#cf917c', lit='#fde6d8')
RED = dict(base='#b8282e', lit='#d23c3e', sh='#8a1c26', deep='#6e1420')
FUR = dict(base='#f1eee9', lit='#ffffff', sh='#d3cfd9', deep='#b9b4c4')

def santa_head(look=0, mouth='smile'):
    s = SK; f = FUR; r = RED
    e = look  # iris offset
    eyeL = 'M -21,-4 C -17,-9.5 -9,-9.5 -5,-3 C -9,0.2 -17,0.2 -21,-4 Z'
    lash = 'M -22.5,-4 C -17,-10.5 -9,-10.5 -4,-3 L -5,-2.2 C -9,-7.6 -17,-7.6 -21,-3.2 Z'
    brow = 'M -27,-10 C -23,-19 -12,-20 -4,-14 L -5,-10.5 C -12,-14 -20,-13.5 -25,-7 Z'
    browsh = 'M -25,-7 C -20,-13.5 -12,-14 -5,-10.5 L -6,-9 C -12,-11.6 -19,-11 -24,-6 Z'
    mustL = 'M -1,14 C -6,9 -16,9 -23,15 C -29,20 -32,27 -28,30 C -24,24 -16,22 -8,23 C -4,22 -1,19 -1,14 Z'
    mustLs = 'M -28,30 C -24,24 -16,22 -8,23 C -4,22 -2,20 -1,18 C -6,24 -16,25 -24,28 Z'
    m = {'smile': '<path d="M -7,22.5 Q 0,28 7,22.5 Q 0,25 -7,22.5 Z" fill="#7a3a3c"/><path d="M -4,26 Q 0,27.6 4,26" fill="none" stroke="#d6928a" stroke-width="1.4" stroke-linecap="round"/>',
         'talk': '<ellipse cx="0" cy="25" rx="5.5" ry="4" fill="#6a2f33"/><path d="M -3.6,22.4 Q 0,21.6 3.6,22.4 L 3.2,23.6 Q 0,23 -3.2,23.6 Z" fill="#fff6ee"/>',
         'o': '<ellipse cx="0" cy="25" rx="3.6" ry="4.2" fill="#6a2f33"/>'}[mouth]
    return f'''<g class="santaHead">
<path d="M -36,-24 C -48,-10 -48,16 -38,28 L -29,20 L -30,-20 Z" fill="{f['base']}"/><path d="M -36,-24 C -44,-12 -46,6 -42,18 L -34,-16 Z" fill="{f['lit']}"/>
<path d="{mirror('M -36,-24 C -48,-10 -48,16 -38,28 L -29,20 L -30,-20 Z')}" fill="{f['sh']}"/>
<ellipse cx="-33" cy="-1" rx="5" ry="8" fill="{s['skin']}"/><ellipse cx="33" cy="-1" rx="5" ry="8" fill="{s['deep']}"/>
<path d="M -33,-12 C -33,-46 33,-46 33,-12 L 32,8 C 30,24 15,36 0,38 C -15,36 -30,24 -32,8 Z" fill="{s['skin']}"/>
<g clip-path="url(#cSanta)">
 <path d="M 16,-34 C 30,-28 34,-12 32,6 C 30,22 14,36 0,38 C 11,30 19,18 20,4 C 21,-10 19,-22 16,-34 Z" fill="{s['sh']}"/>
 <path d="M 26,-24 L 34,-24 L 34,10 C 32,6 30,0 28,-8 Z" fill="{s['deep']}"/>
 <path d="M -33,-12 C -33,-30 -28,-38 -22,-41 C -28,-32 -29,-20 -29,-10 L -28,6 C -27,18 -21,28 -15,34 C -23,30 -29,20 -31,6 Z" fill="{s['lit']}"/>
 <path d="M -27,-6 C -23,-2 -21,4 -22,8 L -26,6 Z" fill="{s['sh']}" opacity=".5"/>
</g>
<ellipse cx="-19" cy="9" rx="8.5" ry="5" fill="#ec8c7c" opacity=".48"/><ellipse cx="19" cy="9" rx="8.5" ry="5" fill="#d27666" opacity=".5"/>
<path d="{eyeL}" fill="#fbf6f0"/><path d="{mirror(eyeL)}" fill="#ece0d6"/>
<g clip-path="url(#eSL)"><circle cx="{-13+e}" cy="-3.6" r="4.3" fill="#3a2a26"/><circle cx="{-14.5+e}" cy="-5" r="1.25" fill="#fff"/></g>
<g clip-path="url(#eSR)"><circle cx="{13+e}" cy="-3.6" r="4.3" fill="#3a2a26"/><circle cx="{11.5+e}" cy="-5" r="1.25" fill="#fff"/></g>
<path d="{lash}" fill="#3a2a28"/><path d="{mirror(lash)}" fill="#3a2a28"/>
<path d="M -20,1.4 C -16,3.8 -10,3.8 -6,1.8 M 20,1.4 C 16,3.8 10,3.8 6,1.8 M -24,-2 L -27.5,0.5 M 24,-2 L 27.5,0.5" fill="none" stroke="#cf917c" stroke-width="1" stroke-linecap="round"/>
{lids('S', s['skin'])}
<path d="{brow}" fill="{f['lit']}"/><path d="{browsh}" fill="{f['sh']}"/>
<path d="{mirror(brow)}" fill="{f['base']}"/><path d="{mirror(browsh)}" fill="{f['deep']}"/>
<path d="M -35,2 C -41,30 -37,60 -23,84 L -17,74 L -11,94 L -3,80 L 4,96 L 10,79 L 17,90 L 23,73 C 37,59 41,30 35,2 C 31,18 23,26 12,24 C 6,31 -6,31 -12,24 C -23,26 -31,18 -35,2 Z" fill="{f['base']}"/>
<path d="M -35,2 C -41,30 -37,60 -23,84 L -17,74 C -27,56 -29,30 -25,14 C -30,12 -33,8 -35,2 Z" fill="{f['lit']}"/>
<path d="M 35,2 C 41,30 37,60 23,73 L 17,90 C 22,62 26,36 23,16 C 29,14 33,8 35,2 Z" fill="{f['sh']}"/>
<path d="M -9,38 L -4,66 L -13,58 Z M 6,42 L 11,72 L 2,62 Z M -20,44 L -16,62 L -23,58 Z M 16,40 L 20,58 L 13,54 Z" fill="#dcd7e1"/>
<path d="M 21,48 L 26,64 L 19,62 Z" fill="{f['deep']}"/>
<g class="mouthS">{m}</g>
<path d="{mustL}" fill="{f['lit']}"/><path d="{mustLs}" fill="{f['sh']}"/>
<path d="{mirror(mustL)}" fill="{f['base']}"/><path d="{mirror(mustLs)}" fill="{f['deep']}"/>
<circle cx="0" cy="7" r="7.2" fill="#efae9a"/><path d="M 3,0.4 C 9.5,2 9.5,12 3,13.8 C 6,10 6,4 3,0.4 Z" fill="#d48a78"/><ellipse cx="-2.6" cy="4.4" rx="2.3" ry="1.6" fill="#ffe4d8"/>
<path d="M -22,-1 L -5,-1 A 8.5,7 0 0 1 -22,-1 Z" fill="#ffffff" fill-opacity=".08" stroke="#d6b06a" stroke-width="1.1"/>
<path d="M 22,-1 L 5,-1 A 8.5,7 0 0 0 22,-1 Z" fill="#ffffff" fill-opacity=".08" stroke="#b8924e" stroke-width="1.1"/>
<path d="M -5,-1 Q 0,-3.4 5,-1 M -22,-1 L -32,-4 M 22,-1 L 32,-4" fill="none" stroke="#c9a35c" stroke-width="1.1"/>
<path d="M -36,-38 C -36,-70 -14,-90 12,-90 C 36,-90 54,-74 60,-44 L 52,-42 C 48,-62 38,-68 32,-64 C 34,-54 36,-46 36,-38 Z" fill="{r['base']}"/>
<path d="M -36,-38 C -36,-70 -14,-90 12,-90 C -6,-84 -20,-64 -20,-38 Z" fill="{r['lit']}"/>
<path d="M 32,-64 C 38,-68 48,-62 52,-42 L 60,-44 C 56,-66 44,-80 28,-86 C 34,-78 34,-70 32,-64 Z" fill="{r['sh']}"/>
<path d="M 32,-64 C 34,-54 36,-46 36,-38 L 26,-38 C 28,-48 28,-58 32,-64 Z" fill="{r['deep']}"/>
<path d="M -39,-30 C -40,-47 40,-47 39,-30 C 38,-21 30,-19 21,-21 C 11,-17 -11,-17 -21,-21 C -30,-19 -38,-21 -39,-30 Z" fill="{f['base']}"/>
<path d="M -39,-30 C -40,-47 0,-48 18,-46 C -6,-42 -26,-38 -36,-24 C -38,-26 -39,-28 -39,-30 Z" fill="{f['lit']}"/>
<path d="M 39,-30 C 38,-21 30,-19 21,-21 C 26,-26 30,-34 32,-44 C 37,-41 40,-36 39,-30 Z" fill="{f['sh']}"/>
<circle cx="57" cy="-36" r="10" fill="{f['base']}"/><path d="M 57,-46 A 10,10 0 0 1 57,-26 A 7,10 0 0 0 57,-46 Z" fill="{f['sh']}"/><circle cx="53.5" cy="-39.5" r="3.5" fill="{f['lit']}"/>
</g>'''

def santa_body_stand():
    r = RED; f = FUR
    return f'''<g class="santaBody">
<rect x="-44" y="244" width="36" height="40" fill="#2c2632"/><rect x="8" y="244" width="36" height="40" fill="#211c27"/>
<path d="M -50,278 L -6,278 L -4,300 C -4,309 -10,313 -18,313 L -58,313 C -64,313 -64,300 -56,295 Z" fill="#221c26"/><path d="M -56,295 L -40,293 L -40,313 L -58,313 C -64,313 -64,300 -56,295 Z" fill="#3a3240"/>
<path d="M 50,278 L 6,278 L 4,300 C 4,309 10,313 18,313 L 58,313 C 64,313 64,300 56,295 Z" fill="#17131b"/>
<rect x="-50" y="272" width="45" height="11" rx="4" fill="{f['base']}"/><rect x="5" y="272" width="45" height="11" rx="4" fill="{f['sh']}"/>
<path d="M -60,50 C -80,60 -93,100 -95,150 L -93,198 L -69,199 L -67,150 C -65,112 -62,80 -56,60 Z" fill="{r['lit']}"/>
<path d="M -60,50 C -80,60 -93,100 -95,150 L -93,198 L -86,198 C -88,140 -82,90 -70,64 Z" fill="#e15050"/>
<path d="{mirror('M -60,50 C -80,60 -93,100 -95,150 L -93,198 L -69,199 L -67,150 C -65,112 -62,80 -56,60 Z')}" fill="{r['sh']}"/>
<path d="M -30,36 C -58,40 -74,62 -78,100 C -82,150 -80,200 -74,250 L 74,250 C 80,200 82,150 78,100 C 74,62 58,40 30,36 Z" fill="{r['base']}"/>
<path d="M -30,36 C -58,40 -74,62 -78,100 C -82,150 -80,200 -74,250 L -52,250 C -58,190 -60,120 -46,62 Z" fill="{r['lit']}"/>
<path d="M 46,62 C 60,120 58,190 52,250 L 74,250 C 80,200 82,150 78,100 C 74,62 58,40 46,44 Z" fill="{r['sh']}"/>
<path d="M 20,120 C 24,160 22,200 16,240 L 26,240 C 30,200 30,160 26,120 Z" fill="{r['deep']}" opacity=".5"/>
<rect x="-10" y="86" width="20" height="160" fill="{f['base']}"/><rect x="2" y="86" width="8" height="160" fill="{f['sh']}"/>
<path d="M -80,236 L 80,236 L 81,256 C 50,263 -50,263 -81,256 Z" fill="{f['base']}"/><path d="M 30,240 L 80,236 L 81,256 C 66,259 48,261 32,262 Z" fill="{f['sh']}"/><path d="M -80,236 L -40,238 L -42,260 C -60,259 -72,258 -81,256 Z" fill="{f['lit']}"/>
<path d="M -81,158 L 81,158 L 80,178 L -80,178 Z" fill="#221a24"/><path d="M 40,158 L 81,158 L 80,178 L 40,178 Z" fill="#150f18"/>
<rect x="-14" y="153" width="28" height="30" rx="3" fill="none" stroke="#d6b06a" stroke-width="4.5"/><path d="M 0,153 L 14,153 L 14,183 L 0,183" fill="none" stroke="#a8823e" stroke-width="4.5"/>
<rect x="-97" y="189" width="31" height="16" rx="6" fill="{f['lit']}"/><rect x="66" y="189" width="31" height="16" rx="6" fill="{f['sh']}"/>
<ellipse cx="-82" cy="220" rx="13" ry="16" fill="#6a4434"/><path d="M -95,216 C -95,206 -88,204 -84,205 L -86,232 C -92,230 -95,224 -95,216 Z" fill="#8a5a44"/>
<ellipse cx="82" cy="220" rx="13" ry="16" fill="#4a2e24"/>
</g>'''

def santa_stand(t='', head_look=0, mouth='smile', filt=None):
    fl = f' filter="url(#{filt})"' if filt else ''
    return f'<g transform="{t}"><g{fl}>{santa_body_stand()}<g class="breathe">{santa_head(head_look, mouth)}</g></g></g>'

def letter_paper(t='', w=70, h=84, ink='#4a3a5a', drawing=True, cls=''):
    lines = ''.join(f'<path d="M {-w/2+9},{-h/2+16+i*9} q {w*.2},-2 {w*.35},0 t {w*.32},0" fill="none" stroke="{ink}" stroke-width="1.3" stroke-linecap="round" opacity=".75"/>' for i in range(4))
    dr = (f'<g transform="translate({w/2-20},{h/2-20})"><rect x="-8" y="-6" width="16" height="12" fill="#c8383c"/><rect x="-1.5" y="-6" width="3" height="12" fill="#f4d36a"/>'
          f'<path d="M -6,-6 C -6,-12 0,-10 0,-6 C 0,-10 6,-12 6,-6" fill="none" stroke="#f4d36a" stroke-width="1.6"/></g>') if drawing else ''
    return (f'<g transform="{t}" class="{cls}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="2" fill="#f6ecd6"/>'
            f'<path d="M {w/2-16},{-h/2} L {w/2},{-h/2} L {w/2},{h/2} L {w/2-12},{h/2} Z" fill="#dfcfb2"/>'
            f'<path d="M {-w/2},{-h/2+4} L {w/2},{-h/2+4}" stroke="#e8d8bc" stroke-width="1"/>{lines}{dr}</g>')

def santa_reading(t='', filt='litSanta', mouth='smile', look=2):
    """Seated, half body, letter held in both hands at chest height."""
    r = RED; f = FUR; s = SK
    fl = f' filter="url(#{filt})"' if filt else ''
    body = f'''<path d="M -30,36 C -58,40 -76,62 -82,104 C -86,150 -86,200 -84,260 L 84,260 C 86,200 86,150 82,104 C 76,62 58,40 30,36 Z" fill="{r['base']}"/>
<path d="M -30,36 C -58,40 -76,62 -82,104 C -86,150 -86,200 -84,260 L -56,260 C -62,190 -62,120 -48,62 Z" fill="{r['lit']}"/>
<path d="M 48,62 C 62,120 62,190 56,260 L 84,260 C 86,200 86,150 82,104 C 76,62 58,40 48,44 Z" fill="{r['sh']}"/>
<rect x="-10" y="86" width="20" height="180" fill="{f['base']}"/><rect x="2" y="86" width="8" height="180" fill="{f['sh']}"/>
<path d="M -86,178 L 86,178 L 86,198 L -86,198 Z" fill="#221a24"/><rect x="-14" y="173" width="28" height="30" rx="3" fill="none" stroke="#d6b06a" stroke-width="4.5"/>
<g class="armL"><path d="M -62,52 C -84,62 -98,96 -98,134 C -98,150 -92,160 -80,162 L -36,150 L -40,128 L -72,134 C -72,108 -68,84 -58,64 Z" fill="{r['lit']}"/>
<path d="M -42,124 L -30,124 L -30,156 L -44,158 Z" fill="{f['base']}"/></g>
<g class="armR"><path d="M 62,52 C 84,62 98,96 98,134 C 98,150 92,160 80,162 L 36,150 L 40,128 L 72,134 C 72,108 68,84 58,64 Z" fill="{r['sh']}"/>
<path d="M 42,124 L 30,124 L 30,156 L 44,158 Z" fill="{f['sh']}"/></g>'''
    hands = (f'<g class="letterHold">{letter_paper("translate(0,132) rotate(-4)", 78, 92)}'
             f'<path d="M -46,128 C -38,120 -28,122 -26,130 L -26,150 C -30,156 -42,156 -46,148 Z" fill="{s["skin"]}"/><path d="M -30,126 C -24,128 -22,134 -26,140 L -30,138 Z" fill="{s["lit"]}"/>'
             f'<path d="M 46,124 C 38,116 28,118 26,126 L 26,146 C 30,152 42,152 46,144 Z" fill="{s["sh"]}"/><path d="M 30,122 C 24,124 22,130 26,136 L 30,134 Z" fill="{s["deep"]}"/></g>')
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{santa_head(look, mouth)}{hands}</g></g></g>'

# ------------------------------------------------------------------ TONTTU (Finnish household spirit helpers)
TSK = dict(skin='#f2c7a5', sh='#dba184', lit='#fbdcc4', deep='#c48668')
GREY = dict(base='#8d8f9c', lit='#a9abb7', sh='#6b6d7b', deep='#55566a')
CAP = dict(base='#b5333b', lit='#cf4a4c', sh='#852232', band='#9a2a32')

def tonttu_head(kind='old', look=0, mouth='smile'):
    s = TSK
    hair = {'old': '#efece6', 'girl': '#7a4a2e', 'boy': '#c9692e'}[kind]
    hairsh = {'old': '#c9c4cf', 'girl': '#5a3420', 'boy': '#9a4a22'}[kind]
    eye = 'M -17,-2 C -14,-8.5 -6,-8.5 -3,-1 C -6,2.4 -14,2.4 -17,-2 Z'
    lash = 'M -18.4,-2 C -14,-10 -6,-10 -2,-1 L -3,-0.4 C -6,-7 -14,-7 -17,-1.2 Z'
    extra = ''
    if kind == 'old':
        extra = (f'<path d="M -24,6 C -27,30 -14,48 0,50 C 14,48 27,30 24,6 C 18,16 10,21 0,21 C -10,21 -18,16 -24,6 Z" fill="{hair}"/>'
                 f'<path d="M 24,6 C 27,30 14,48 0,50 C 10,42 17,30 18,14 Z" fill="{hairsh}"/>'
                 f'<path d="M 0,14 C -5,11 -13,12 -17,17 C -13,17 -6,18 0,18 Z" fill="#fff"/><path d="M 0,14 C 5,11 13,12 17,17 C 13,17 6,18 0,18 Z" fill="{hairsh}"/>')
    side = (f'<path d="M -31,-14 C -36,-4 -34,8 -28,14 L -24,-12 Z" fill="{hair}"/>'
            f'<path d="M 31,-14 C 36,-4 34,8 28,14 L 24,-12 Z" fill="{hairsh}"/>')
    braid = ''
    if kind == 'girl':
        braid = ''.join(f'<ellipse cx="{30+i*1.5}" cy="{14+i*11}" rx="6.5" ry="7" fill="{hair if i%2==0 else hairsh}"/>' for i in range(5)) + \
                '<rect x="31" y="66" width="8" height="5" rx="2" fill="#7fae8f"/>'
    freck = ''
    if kind == 'boy':
        freck = '<g fill="#c9805e" opacity=".7"><circle cx="-16" cy="6" r=".9"/><circle cx="-12" cy="8" r=".9"/><circle cx="-18" cy="9" r=".9"/><circle cx="16" cy="6" r=".9"/><circle cx="12" cy="8" r=".9"/><circle cx="18" cy="9" r=".9"/></g>'
    m = {'smile': '<path d="M -5,17 Q 0,21.5 5,17" fill="none" stroke="#9a4a44" stroke-width="2" stroke-linecap="round"/>',
         'talk': '<ellipse cx="0" cy="18" rx="4" ry="3.2" fill="#7a3434"/>',
         'o': '<ellipse cx="0" cy="18.5" rx="2.6" ry="3" fill="#7a3434"/>'}[mouth]
    if kind == 'old':
        m = ''
    return f'''<g class="tonHead">
{braid}<circle cx="-26" cy="1" r="6" fill="{s['skin']}"/><circle cx="26" cy="1" r="6" fill="{s['deep']}"/><circle cx="-26" cy="1" r="2.6" fill="{s['sh']}"/>
<path d="M -26,-8 C -26,-36 26,-36 26,-8 L 25,6 C 23,20 12,28 0,30 C -12,28 -23,20 -25,6 Z" fill="{s['skin']}"/>
<g clip-path="url(#cTon)"><path d="M 13,-28 C 24,-22 28,-10 26,6 C 24,20 12,30 0,30 C 9,24 16,14 17,2 C 18,-10 16,-20 13,-28 Z" fill="{s['sh']}"/>
<path d="M -27,-10 C -27,-24 -23,-30 -18,-33 C -23,-26 -24,-16 -24,-8 L -23,6 C -22,14 -18,22 -12,27 C -19,24 -24,16 -25,6 Z" fill="{s['lit']}"/></g>
{side}{freck}
<ellipse cx="-15" cy="9" rx="6.5" ry="3.6" fill="#ec8a78" opacity=".45"/><ellipse cx="15" cy="9" rx="6.5" ry="3.6" fill="#d77462" opacity=".45"/>
<path d="{eye}" fill="#fbf6f0"/><path d="{mirror(eye)}" fill="#efe4da"/>
<g clip-path="url(#eTL)"><circle cx="{-10+look}" cy="-2.4" r="4" fill="#2e211e"/><circle cx="{-11.4+look}" cy="-3.8" r="1.2" fill="#fff"/></g>
<g clip-path="url(#eTR)"><circle cx="{10+look}" cy="-2.4" r="4" fill="#2e211e"/><circle cx="{8.6+look}" cy="-3.8" r="1.2" fill="#fff"/></g>
<path d="{lash}" fill="#2a1d1c"/><path d="{mirror(lash)}" fill="#2a1d1c"/>
{lids('T', s['skin'])}
<path d="M -17,-12 C -13,-15 -7,-15 -4,-12.5 L -4.5,-10.8 C -8,-12.6 -13,-12.6 -16.4,-10.4 Z" fill="{hair if kind!='old' else '#e4e0e8'}"/><path d="{mirror('M -17,-12 C -13,-15 -7,-15 -4,-12.5 L -4.5,-10.8 C -8,-12.6 -13,-12.6 -16.4,-10.4 Z')}" fill="{hairsh}"/>
{extra}<g class="mouthT">{m}</g>
<circle cx="0" cy="7" r="5.6" fill="#eba48a"/><path d="M 2,2 C 7,3 7,11 2,12.4 C 4,9 4,5 2,2 Z" fill="#cf8670"/><ellipse cx="-2" cy="4.6" rx="1.8" ry="1.3" fill="#ffe2d2"/>
<path d="M -30,-18 C -30,-48 -14,-74 6,-100 C 12,-94 18,-84 22,-70 C 28,-50 30,-32 30,-18 Z" fill="{CAP['base']}"/>
<path d="M -30,-18 C -30,-48 -14,-74 6,-100 C -4,-80 -14,-52 -14,-18 Z" fill="{CAP['lit']}"/>
<path d="M 12,-50 C 18,-40 20,-28 20,-18 L 30,-18 C 30,-32 28,-50 22,-70 C 18,-82 14,-92 8,-98 C 12,-82 12,-64 12,-50 Z" fill="{CAP['sh']}"/>
<path d="M 6,-100 C 16,-106 28,-100 34,-86 C 26,-90 16,-90 10,-88 Z" fill="{CAP['sh']}"/>
<path d="M -32,-14 C -32,-26 32,-26 32,-14 C 32,-8 -32,-8 -32,-14 Z" fill="{CAP['band']}"/><path d="M 10,-21 C 22,-21 32,-18 32,-14 C 32,-11 22,-10 10,-10 Z" fill="#701a24"/>
</g>'''

def tonttu(kind='old', t='', pose='stand', look=0, mouth='smile', filt=None, prop=''):
    g_ = GREY; s = TSK
    fl = f' filter="url(#{filt})"' if filt else ''
    apron = kind != 'old'
    legs = (f'<rect x="-22" y="98" width="18" height="26" fill="#4a4b57"/><rect x="4" y="98" width="18" height="26" fill="#3a3b46"/>'
            f'<path d="M -28,120 L -2,120 L -2,131 C -2,136 -6,138 -10,138 L -32,138 C -37,138 -37,129 -28,120 Z" fill="#6a4632"/>'
            f'<path d="M 28,120 L 2,120 L 2,131 C 2,136 6,138 10,138 L 32,138 C 37,138 37,129 28,120 Z" fill="#4e3224"/>')
    tunic = (f'<path d="M -10,26 L 10,26 C 24,28 34,36 36,48 L 40,102 L -40,102 L -36,48 C -34,36 -24,28 -10,26 Z" fill="{g_["base"]}"/>'
             f'<path d="M -10,26 C -24,28 -34,36 -36,48 L -40,102 L -24,102 C -26,80 -24,52 -16,30 Z" fill="{g_["lit"]}"/>'
             f'<path d="M 22,32 C 30,38 34,44 36,50 L 40,102 L 28,102 C 30,80 28,54 22,32 Z" fill="{g_["sh"]}"/>'
             f'<path d="M -40,96 L 40,96 L 40,102 L -40,102 Z" fill="{g_["deep"]}"/>'
             f'<path d="M -38,72 L 38,72 L 38,80 L -38,80 Z" fill="#6a4430"/><rect x="-5" y="71" width="10" height="10" rx="1.5" fill="none" stroke="#c9a35c" stroke-width="2"/>')
    if apron:
        tunic += (f'<path d="M -20,44 L 20,44 L 25,104 L -25,104 Z" fill="#7a4e36"/><path d="M 8,44 L 20,44 L 25,104 L 12,104 Z" fill="#5e3a28"/>'
                  f'<path d="M -20,44 L -12,28 M 20,44 L 12,28" stroke="#5e3a28" stroke-width="3"/><rect x="-10" y="70" width="20" height="14" rx="2" fill="#5e3a28"/>')
    tunic += '<path d="M -12,27 C -8,33 8,33 12,27" fill="none" stroke="#55566a" stroke-width="3"/>'
    # arms: pivot at shoulders (+-32,44)
    def arm(side, ang, col):
        sx = -1 if side == 'L' else 1
        return (f'<g class="arm{side}" transform="translate({sx*31},44) rotate({ang})">'
                f'<path d="M {-7},-4 C {-9},14 {-9},30 {-8},44 L 8,44 C 9,30 9,14 7,-4 Z" fill="{col}"/>'
                f'<circle cx="0" cy="49" r="7.5" fill="{s["skin"] if side=="L" else s["sh"]}"/></g>')
    if pose == 'stand':
        arms = arm('L', 10, g_['lit']) + arm('R', -10, g_['sh'])
    elif pose == 'hammer':
        hm = '<g transform="translate(0,52) rotate(90)"><rect x="-2.5" y="-34" width="5" height="40" fill="#8a5a3a"/><rect x="-11" y="-44" width="22" height="12" rx="2" fill="#5c6070"/><rect x="-11" y="-44" width="22" height="4" fill="#8a90a4"/></g>'
        arms = arm('L', 20, g_['lit']) + f'<g class="hammerArm">' + arm("R", -150, g_["sh"]).replace('</g>', hm + '</g>') + '</g>'
    elif pose == 'hold':      # both hands forward at chest (letter / box)
        arms = arm('L', -38, g_['lit']) + arm('R', 38, g_['sh'])
    elif pose == 'point':
        arms = arm('L', 10, g_['lit']) + arm('R', -118, g_['sh'])
    else:
        arms = arm('L', 10, g_['lit']) + arm('R', -10, g_['sh'])
    return f'<g transform="{t}"><g{fl}>{legs}<g class="breathe">{tunic}{arms}{tonttu_head(kind, look, mouth)}{prop}</g></g></g>'

# ------------------------------------------------------------------ KIDS writing letters (half body at a desk)
KIDS = {
    'th': dict(skin='#f3cfae', sh='#ddb08c', lit='#fde0c6', hair='#16151c', hl='#34324a', top='#4a6fb0', topl='#6489cc', tops='#33508a'),
    'fi': dict(skin='#fbe3d6', sh='#ecc2ae', lit='#fff1e8', hair='#e0b464', hl='#f2d48e', top='#c43b42', topl='#de5a5e', tops='#8f2a34'),
    'ke': dict(skin='#94603f', sh='#774a30', lit='#ad7550', hair='#17120f', hl='#3a2c24', top='#e8b84a', topl='#f4cc6a', tops='#b88c2e'),
}

def kid(k, t='', filt=None, look=0, mouth='focus'):
    c = KIDS[k]
    fl = f' filter="url(#{filt})"' if filt else ''
    eye = 'M -20,-2 C -16,-9 -7,-9 -3,-1 C -7,2.6 -16,2.6 -20,-2 Z'
    lash = 'M -21.5,-2 C -16,-10.6 -7,-10.6 -2,-1 L -3,-0.4 C -7,-7.6 -16,-7.6 -20,-1.2 Z'
    if k == 'th':
        hair = (f'<path d="M -34,-4 C -38,-38 -22,-56 0,-56 C 22,-56 38,-38 34,-4 L 30,-16 L 24,-8 L 20,-22 L 12,-12 L 6,-26 L -2,-13 L -8,-25 L -14,-12 L -20,-23 L -26,-10 L -30,-18 Z" fill="{c["hair"]}"/>'
                f'<path d="M -26,-40 C -18,-50 -6,-53 4,-52 C -6,-46 -14,-40 -20,-30 Z" fill="{c["hl"]}"/><path d="M 4,-54 L 10,-64 L 12,-52 Z" fill="{c["hair"]}"/>')
        back = ''
    elif k == 'fi':
        hair = (f'<path d="M -34,0 C -38,-38 -22,-54 0,-54 C 22,-54 38,-38 34,0 L 28,-20 C 20,-30 8,-34 2,-36 C -6,-32 -20,-30 -28,-20 Z" fill="{c["hair"]}"/>'
                f'<path d="M -28,-38 C -20,-48 -8,-52 0,-52 L 2,-36 C -6,-32 -18,-30 -26,-22 Z" fill="{c["hl"]}"/>'
                f'<path d="M 2,-36 C 14,-34 24,-28 30,-18 L 34,0 C 38,-36 24,-52 4,-54 Z" fill="#c49548"/>')
        back = ''.join(f'<ellipse cx="{s*(31+i*.6)}" cy="{10+i*11}" rx="7" ry="7.5" fill="{c["hair"] if (i+ (s>0))%2==0 else "#c49548"}"/>' for s in (-1, 1) for i in range(5)) + \
               '<rect x="-36" y="64" width="9" height="5" rx="2" fill="#5a8ad0"/><rect x="28" y="64" width="9" height="5" rx="2" fill="#5a8ad0"/>'
    else:
        curls = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x, y, r in
                        [(-28, -22, 9), (-22, -36, 10), (-10, -44, 10), (4, -46, 10), (17, -42, 10), (27, -32, 9), (31, -20, 7), (-31, -12, 6), (0, -36, 9), (-14, -30, 8), (14, -30, 8)])
        hair = curls + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{c["hl"]}"/>' for x, y in [(-22, -40), (-10, -48), (4, -50)])
        back = ''
    m = {'focus': f'<path d="M -4,22 Q 1,24.5 5,21.5" fill="none" stroke="#8a4a46" stroke-width="1.8" stroke-linecap="round"/><ellipse cx="5.5" cy="23" rx="2" ry="1.4" fill="#e07a7a"/>',
         'smile': '<path d="M -6,20.5 Q 0,26 6,20.5" fill="none" stroke="#8a4a46" stroke-width="1.9" stroke-linecap="round"/>'}[mouth]
    head = f'''<g class="kidHead" transform="rotate(-6)">{back}
<circle cx="-29" cy="1" r="5.5" fill="{c['skin']}"/><circle cx="29" cy="1" r="5.5" fill="{c['sh']}"/>
<path d="M -30,-12 C -30,-44 30,-44 30,-12 L 29,6 C 27,22 13,34 0,36 C -13,34 -27,22 -29,6 Z" fill="{c['skin']}"/>
<g clip-path="url(#cKid)"><path d="M 15,-32 C 28,-26 31,-12 29,6 C 27,22 13,34 0,36 C 10,28 18,16 19,4 C 20,-10 18,-22 15,-32 Z" fill="{c['sh']}"/>
<path d="M -31,-12 C -31,-28 -26,-36 -20,-39 C -26,-30 -27,-18 -27,-10 L -26,6 C -25,16 -20,26 -14,32 C -22,28 -27,18 -29,6 Z" fill="{c['lit']}"/></g>
<ellipse cx="-17" cy="11" rx="6.5" ry="3.4" fill="#ec8a7a" opacity="{.25 if k=='ke' else .42}"/><ellipse cx="17" cy="11" rx="6.5" ry="3.4" fill="#d87462" opacity="{.25 if k=='ke' else .42}"/>
<path d="{eye}" fill="#fbf6f0"/><path d="{mirror(eye)}" fill="#efe4da"/>
<g clip-path="url(#eKL)"><circle cx="{-11.5+look}" cy="-1" r="4.6" fill="#2a1d1a"/><circle cx="{-13+look}" cy="-2.6" r="1.3" fill="#fff"/><circle cx="{-9.6+look}" cy="0.8" r=".6" fill="#fff"/></g>
<g clip-path="url(#eKR)"><circle cx="{11.5+look}" cy="-1" r="4.6" fill="#2a1d1a"/><circle cx="{10+look}" cy="-2.6" r="1.3" fill="#fff"/><circle cx="{13.4+look}" cy="0.8" r=".6" fill="#fff"/></g>
<path d="{lash}" fill="#1d1416"/><path d="{mirror(lash)}" fill="#1d1416"/>
{lids('K', c['skin'])}
<path d="M -20,-13 C -15,-15.5 -9,-15.5 -5,-13 L -5.5,-11.2 C -9.4,-13 -14.6,-13 -19.4,-11.2 Z" fill="{c['hair'] if k!='fi' else '#b08038'}"/>
<path d="{mirror('M -20,-13 C -15,-15.5 -9,-15.5 -5,-13 L -5.5,-11.2 C -9.4,-13 -14.6,-13 -19.4,-11.2 Z')}" fill="{c['hair'] if k!='fi' else '#a07030'}"/>
<path d="M 1,6 L 4.5,13 L 0,14 Z" fill="{c['sh']}"/>
<g class="mouthK">{m}</g>{hair}</g>'''
    body = (f'<rect x="-9" y="22" width="18" height="20" fill="{c["sh"]}"/>'
            f'<path d="M -14,36 L 14,36 C 34,40 46,50 50,66 L 56,130 L -56,130 L -50,66 C -46,50 -34,40 -14,36 Z" fill="{c["top"]}"/>'
            f'<path d="M -14,36 C -34,40 -46,50 -50,66 L -56,130 L -36,130 C -38,96 -34,62 -24,40 Z" fill="{c["topl"]}"/>'
            f'<path d="M 30,42 C 42,48 48,56 50,66 L 56,130 L 40,130 C 42,96 38,64 30,42 Z" fill="{c["tops"]}"/>'
            f'<path d="M -14,36 C -8,46 8,46 14,36" fill="none" stroke="{c["tops"]}" stroke-width="4"/>')
    if k == 'fi':
        body += ''.join(f'<path d="M {x},64 l 5,-6 l 5,6 l -5,6 Z" fill="#f4ecdc"/>' for x in range(-40, 40, 14))
    if k == 'ke':
        body += '<circle cx="-20" cy="70" r="7" fill="#f4ecdc" opacity=".85"/><path d="M -24,70 L -20,66 L -16,70 L -20,74 Z" fill="#e8b84a"/>'
    # forearms on the desk: left flat on paper, right writing with a pencil (anim)
    arms = (f'<path d="M -50,70 C -62,84 -64,104 -56,118 L -20,122 L -18,108 L -40,104 C -42,94 -40,84 -36,76 Z" fill="{c["topl"]}"/>'
            f'<ellipse cx="-14" cy="116" rx="11" ry="8" fill="{c["skin"]}"/>'
            f'<g class="writeHand"><path d="M 50,70 C 62,84 64,104 56,118 L 22,120 L 20,106 L 40,104 C 42,94 40,84 36,76 Z" fill="{c["tops"]}"/>'
            f'<path d="M 28,96 L 8,124" stroke="#f2c24a" stroke-width="4.5" stroke-linecap="round"/><path d="M 10,121 L 7,126" stroke="#3a2a2a" stroke-width="2" stroke-linecap="round"/>'
            f'<ellipse cx="18" cy="114" rx="10" ry="8" fill="{c["sh"]}"/></g>')
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{g(head,"translate(0,-6)")}{arms}</g></g></g>'

# ------------------------------------------------------------------ REINDEER (side view, facing right)
def reindeer(t='', filt=None, silhouette=None, gallop=False, cls=''):
    col = dict(base='#7d5c45', lit='#9b7758', sh='#5a4030', belly='#c9b096', mane='#ece2d0', manesh='#c9bca6', ant='#d8c4a0', antsh='#a8946e')
    if silhouette:
        col = {k: silhouette for k in col}
    fl = f' filter="url(#{filt})"' if filt else ''
    if gallop:
        legs = (f'<path d="M 44,10 L 56,10 L 78,46 L 70,52 Z" fill="{col["sh"]}"/><path d="M 52,12 L 62,12 L 92,34 L 86,42 Z" fill="{col["base"]}"/>'
                f'<path d="M -52,8 L -40,10 L -74,44 L -82,38 Z" fill="{col["sh"]}"/><path d="M -60,6 L -48,8 L -92,30 L -96,22 Z" fill="{col["base"]}"/>')
    else:
        legs = ''
        for x, c_ in ((40, col['sh']), (-62, col['sh']), (54, col['base']), (-48, col['base'])):
            legs += (f'<path d="M {x-10},8 L {x+10},8 L {x+6},40 L {x+5},70 L {x-4},70 L {x-5},40 Z" fill="{c_}"/>'
                     f'<path d="M {x-6},68 L {x+7},68 L {x+8},78 L {x-7},78 Z" fill="#2a2024"/><path d="M {x-6},64 L {x+6},64 L {x+6},68 L {x-6},68 Z" fill="{col["belly"]}"/>')
    body = f'''{legs}
<path d="M -70,-10 C -72,-34 -40,-44 0,-42 C 40,-42 66,-36 72,-14 C 76,6 66,22 40,24 L -40,24 C -64,22 -70,10 -70,-10 Z" fill="{col['base']}"/>
<path d="M -70,-10 C -72,-34 -40,-44 0,-42 C 40,-42 66,-36 72,-14 C 40,-30 -30,-32 -70,-10 Z" fill="{col['lit']}"/>
<path d="M -60,12 C -30,26 30,26 60,14 C 56,22 48,24 40,24 L -40,24 C -50,22 -56,18 -60,12 Z" fill="{col['belly']}"/>
<path d="M -70,-14 C -78,-20 -80,-12 -74,-8 Z" fill="{col['mane']}"/>
<path d="M 46,-34 C 56,-56 64,-78 70,-92 L 92,-84 C 88,-64 82,-36 70,-10 Z" fill="{col['base']}"/>
<path d="M 46,-34 C 56,-56 64,-78 70,-92 L 76,-90 C 70,-70 62,-50 56,-30 Z" fill="{col['lit']}"/>
<path d="M 70,-10 C 80,-30 86,-52 88,-70 C 96,-60 98,-40 92,-24 L 98,-26 C 94,-8 84,6 66,8 Z" fill="{col['mane']}"/>
<path d="M 92,-24 L 98,-26 C 94,-8 84,6 66,8 C 80,0 88,-10 92,-24 Z" fill="{col['manesh']}"/>
<g class="rdHead"><path d="M 86,-108 C 80,-130 68,-146 74,-172 M 79,-138 L 93,-150 M 73,-155 L 60,-166 M 76,-124 L 66,-130" fill="none" stroke="{col['antsh']}" stroke-width="5" stroke-linecap="round" transform="translate(-10,4)"/>
<path d="M 66,-94 C 70,-108 92,-112 104,-104 L 128,-92 C 136,-88 136,-78 128,-76 L 104,-74 C 92,-72 76,-76 66,-94 Z" fill="{col['base']}"/>
<path d="M 66,-94 C 70,-108 92,-112 104,-104 L 128,-92 C 110,-96 86,-100 66,-94 Z" fill="{col['lit']}"/>
<path d="M 112,-90 L 128,-92 C 136,-88 136,-78 128,-76 L 112,-76 Z" fill="{col['belly']}"/>
<ellipse cx="131" cy="-86" rx="4.5" ry="3.4" fill="#2a2024"/>
<circle cx="97" cy="-95" r="3.2" fill="#1a1216"/><circle cx="96" cy="-96" r="1" fill="#fff"/>
<path d="M 82,-104 L 68,-118 L 90,-110 Z" fill="{col['sh']}"/>
<path d="M 88,-108 C 82,-130 72,-146 78,-172 M 81,-138 L 96,-150 M 76,-155 L 62,-168 M 80,-124 L 70,-131" fill="none" stroke="{col['ant']}" stroke-width="5.5" stroke-linecap="round"/></g>
<path d="M 56,-36 C 60,-20 64,-6 66,8" fill="none" stroke="{'#b8282e' if not silhouette else silhouette}" stroke-width="7"/>
<circle cx="64" cy="12" r="5" fill="{'#d6b06a' if not silhouette else silhouette}"/>'''
    return f'<g transform="{t}" class="{cls}"><g{fl}><g class="breathe">{body}</g></g></g>'

def eyemark(x=500, y=40, s=.62):
    return (f'<g class="eyemark" transform="translate({x},{y}) scale({s})" opacity=".85"><ellipse rx="20" ry="15" fill="#7a1fff"/>'
            f'<path d="M -15,0 C -8,-8.5 8,-8.5 15,0 C 8,8.5 -8,8.5 -15,0 Z" fill="#05040a"/><circle r="4.2" fill="#d6b0ff"/></g>')

def tag(text, x=24, y=30):
    w = 18 + len(text) * 9.2
    return (f'<g class="tag" transform="translate({x},{y})"><rect width="{w:.0f}" height="30" rx="15" fill="#120e1c" fill-opacity=".82" stroke="#8a6cff" stroke-width="1.4"/>'
            f'<text x="{w/2:.0f}" y="20" text-anchor="middle" font-size="13.5" font-weight="500" fill="#e8e0ff" {FONT_TH}>{text}</text></g>')
