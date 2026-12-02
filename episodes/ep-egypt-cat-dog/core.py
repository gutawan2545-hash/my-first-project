"""Odd Hours shared kit (copied from the Santa episode): filters, light passes, particles, helpers.
House style: flat cut-out shapes, 2-3 colour blocks per piece, no outlines.
Light passes (rim, bounce, AO, contact shadow, volumetric) are layered on top as
separate, toggleable groups so the characters stay flat and sharp."""
import random, math

W, H = 540, 960
FONT_TH = 'font-family="IBM Plex Sans Thai, Noto Sans Thai, sans-serif"'
FONT_HAND_TH = 'font-family="IBM Plex Sans Thai, Noto Sans Thai, sans-serif"'
FONT_HAND_EN = 'font-family="Caveat, cursive"'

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

def eyemark(x=500, y=40, s=.62):
    return (f'<g class="eyemark" transform="translate({x},{y}) scale({s})" opacity=".85"><ellipse rx="20" ry="15" fill="#7a1fff"/>'
            f'<path d="M -15,0 C -8,-8.5 8,-8.5 15,0 C 8,8.5 -8,8.5 -15,0 Z" fill="#05040a"/><circle r="4.2" fill="#d6b0ff"/></g>')

def tag(text, x=24, y=30):
    w = 18 + len(text) * 9.2
    return (f'<g class="tag" transform="translate({x},{y})"><rect width="{w:.0f}" height="30" rx="15" fill="#120e1c" fill-opacity=".82" stroke="#8a6cff" stroke-width="1.4"/>'
            f'<text x="{w/2:.0f}" y="20" text-anchor="middle" font-size="13.5" font-weight="500" fill="#e8e0ff" {FONT_TH}>{text}</text></g>')
