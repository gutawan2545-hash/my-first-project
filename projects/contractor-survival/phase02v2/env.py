# Art Direction v2 toolkit for The Contractor Survival Guide.
# Real one-point perspective: world units are centimetres, X right, Y up (floor = 0), Z away from camera.
# Frame is 540x960 design units (render x4 -> 2160x3840).
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'phase02'))
from scene import uid, person as _person, motes, subtitle, pill, esc, W, H, cast, sup, rig, DEFS as _DEFS  # noqa

TH = 'IBM Plex Sans Thai, sans-serif'; EN = 'Inter, sans-serif'

def T(x, y, s, size=12, col='#2b2a28', w=500, anchor='start', fam=TH, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

def P(pts):
    return 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'

def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(a[i] + (b[i] - a[i]) * t):02x}' for i in range(3))

def shade(c, t):   # t<0 darker (toward a cool deep tone, never black), t>0 lighter (toward warm white)
    return mix(c, '#2a2f3a', -t) if t < 0 else mix(c, '#fffaf2', t)

class Cam:
    def __init__(s, hy=400, f=470, h=130, cx=270):
        s.hy, s.f, s.h, s.cx = hy, f, h, cx

    def p(s, x, y, z):
        return (s.cx + s.f * x / z, s.hy - s.f * (y - s.h) / z)

    def k(s, z):
        return s.f / z

    def poly(s, pts3, fill, extra=''):
        return f'<path d="{P([s.p(*q) for q in pts3])}" fill="{fill}" {extra}/>'

    def rect(s, x0, y0, x1, y1, z, fill, extra='', rx=0):
        """axis-aligned rectangle on a plane parallel to the picture plane (front faces)"""
        ax, ay = s.p(x0, y1, z); bx, by = s.p(x1, y0, z)
        r = f' rx="{rx * s.k(z):.1f}"' if rx else ''
        return f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx-ax:.1f}" height="{by-ay:.1f}" fill="{fill}"{r} {extra}/>'

    def side(s, x, y0, y1, z0, z1, fill, extra=''):
        """rectangle on a plane x = const (side wall / side of a cabinet)"""
        return s.poly([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], fill, extra)

    def flat(s, y, x0, x1, z0, z1, fill, extra=''):
        """rectangle on a horizontal plane y = const (floor, table top, shelf)"""
        return s.poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], fill, extra)

    def line(s, a, b, col, w=1, extra=''):
        (x0, y0), (x1, y1) = s.p(*a), s.p(*b)
        return f'<path d="M {x0:.1f},{y0:.1f} L {x1:.1f},{y1:.1f}" stroke="{col}" stroke-width="{w}" {extra}/>'

    def box(s, x0, x1, y0, y1, z0, z1, col, top=None, sidec=None, bottom=None, front=True):
        """solid box, faces chosen by visibility; col = front colour"""
        out = ''
        if y1 < s.h:
            out += s.flat(y1, x0, x1, z0, z1, top or shade(col, .18))
        if y0 > s.h:
            out += s.flat(y0, x0, x1, z0, z1, bottom or shade(col, -.3))
        if x0 > 0:
            out += s.side(x0, y0, y1, z0, z1, sidec or shade(col, -.16))
        if x1 < 0:
            out += s.side(x1, y0, y1, z0, z1, sidec or shade(col, -.1))
        if front:
            out += s.rect(x0, y0, x1, y1, z0, col)
        return out

    def contact(s, x0, x1, z0, z1, op=.35, grow=6, col='#3a2f2a', blur='soft2'):
        """contact shadow / AO pad on the floor under an object"""
        return s.flat(0.1, x0 - grow, x1 + grow, z0 - grow * .5, z1 + grow, col, f'opacity="{op}" filter="url(#{blur})"')

    def cast(s, x0, x1, z0, z1, h, sun=(0.55, 0.35), op=.22, col='#4a3a40'):
        """soft cast shadow of a box of height h on the floor, pushed away from the light (sun dx, dz per cm of height)"""
        dx, dz = sun[0] * h, sun[1] * h
        pts = [(x0, 0.1, z0), (x1, 0.1, z0), (x1 + dx, 0.1, z0 + dz), (x1 + dx, 0.1, z1 + dz), (x0 + dx, 0.1, z1 + dz), (x0, 0.1, z1)]
        return s.poly(pts, col, f'opacity="{op}" filter="url(#soft)"')

    def feet(s, x, z, w=46, op=.38):
        """soft elliptical contact shadow under a standing person"""
        px_, py_ = s.p(x, 0, z); k = s.k(z)
        return (f'<ellipse cx="{px_+4*k:.1f}" cy="{py_:.1f}" rx="{w*k*.62:.1f}" ry="{w*k*.12:.1f}" fill="#3a2e2a" opacity="{op*.6:.2f}" filter="url(#soft)"/>'
                f'<ellipse cx="{px_+1*k:.1f}" cy="{py_:.1f}" rx="{w*k*.42:.1f}" ry="{w*k*.06:.1f}" fill="#3a2e2a" opacity="{op:.2f}" filter="url(#soft2)"/>')

    def scale(s, z):
        return s.k(z) * 174 / 562

    def person(s, c, x, z, ex=None, h_cm=174, y=0):
        sx, sy = s.p(x, y, z)
        return _person(c, 'front', sx, sy, s.scale(z), ex, h_cm)

# ------------------------------------------------------------------ light
def grad(stops, x1=0, y1=0, x2=0, y2=1, user=False):
    gid = uid('g')
    u = ' gradientUnits="userSpaceOnUse"' if user else ''
    st = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return gid, f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>'

def rgrad(stops, cx, cy, r):
    gid = uid('r')
    st = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return gid, f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}">{st}</radialGradient>'

def glow(cx, cy, r, col, op=.5, blend='screen'):
    gid, g = rgrad([(0, col, op), (1, col, 0)], cx, cy, r)
    return g + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="url(#{gid})" style="mix-blend-mode:{blend}"/>'

def hull(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def sun_through(cam, win, sun, col='#fff4e2', beam_op=.22, patch_op=.55, patch_col='#fff3dd', floor_y=0):
    """window = 4 world points; sun = direction (dx, dy<0, dz). Returns (floor patch, volumetric beam)."""
    fl = []
    for (x, y, z) in win:
        t = (floor_y - y) / sun[1]
        fl.append((x + sun[0] * t, floor_y + .2, z + sun[2] * t))
    patch = cam.poly(fl, patch_col, f'opacity="{patch_op}" filter="url(#soft2)" style="mix-blend-mode:soft-light"')
    patch += cam.poly(fl, patch_col, f'opacity="{patch_op*.45:.2f}" filter="url(#soft2)"')
    sp = [cam.p(*q) for q in win + fl]
    h = hull(sp)
    wc = cam.p(*win[0]); fc = cam.p(*fl[2])
    gid, g = grad([(0, col, beam_op), (1, col, beam_op * .15)], wc[0], wc[1], fc[0], fc[1], user=True)
    beam = g + f'<path d="{P(h)}" fill="url(#{gid})" style="mix-blend-mode:screen" filter="url(#soft)"/>'
    return patch, beam, fl

def blur(svg, f='dof'):
    return f'<g filter="url(#{f})">{svg}</g>'

# ------------------------------------------------------------------ materials (front-face textures in screen space)
def wood_grain(x, y, w, h, base, seed=1, dens=7, vertical=True, op=.35):
    """hand-drawn wavy grain lines over a screen-space rect"""
    r = random.Random(seed); out = ''
    dark = shade(base, -.22); lite = shade(base, .2)
    n = max(2, int((w if vertical else h) / dens))
    for i in range(n):
        if vertical:
            xx = x + (i + r.random() * .6) * w / n; a = r.uniform(-1.2, 1.2)
            out += f'<path d="M {xx:.1f},{y:.1f} C {xx+a*2:.1f},{y+h*.3:.1f} {xx-a*2:.1f},{y+h*.65:.1f} {xx+a:.1f},{y+h:.1f}" stroke="{dark if i%3 else lite}" stroke-width="{r.uniform(.4,1.1):.2f}" fill="none" opacity="{op}"/>'
        else:
            yy = y + (i + r.random() * .6) * h / n; a = r.uniform(-1.2, 1.2)
            out += f'<path d="M {x:.1f},{yy:.1f} C {x+w*.3:.1f},{yy+a*2:.1f} {x+w*.65:.1f},{yy-a*2:.1f} {x+w:.1f},{yy+a:.1f}" stroke="{dark if i%3 else lite}" stroke-width="{r.uniform(.4,1.1):.2f}" fill="none" opacity="{op}"/>'
    # a knot or cathedral arch now and then
    if w > 30 and h > 30:
        cx, cy = x + w * r.uniform(.25, .75), y + h * r.uniform(.2, .8)
        out += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{min(w,h)*.06:.1f}" ry="{min(w,h)*.16:.1f}" fill="none" stroke="{dark}" stroke-width=".7" opacity="{op}"/>'
    return out

def clip(x, y, w, h, inner, rx=0):
    cid = uid('cl')
    return f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'

def marble(x, y, w, h, base='#efe8df', vein='#b9ada3', seed=3):
    r = random.Random(seed); out = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{base}"/>'
    for i in range(4):
        x0 = x + r.uniform(0, w); pts = []
        for j in range(5):
            pts.append((x0 + r.uniform(-w * .15, w * .25) * j / 2, y + h * j / 4))
        out += f'<path d="M {pts[0][0]:.1f},{pts[0][1]:.1f} ' + ' '.join(f'L {px:.1f},{py:.1f}' for px, py in pts[1:]) + f'" stroke="{vein}" stroke-width="{r.uniform(.4,1):.2f}" fill="none" opacity=".55"/>'
    return clip(x, y, w, h, out)

def fabric(x, y, w, h, base, op=.18):
    out = ''
    for i in range(0, int(h), 3):
        out += f'<path d="M {x:.1f},{y+i:.1f} L {x+w:.1f},{y+i:.1f}" stroke="{shade(base,-.2)}" stroke-width=".5" opacity="{op}"/>'
    return out

def plant(x, y, s=1.0, pot='#e9e2d6', leaf='#5f9a6a', leaf2='#7fb47f', kind='fiddle', seed=2):
    """potted plant, base at (x,y) screen, s = px per cm"""
    r = random.Random(seed)
    out = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{18*s:.1f}" ry="{4*s:.1f}" fill="#3a2f2a" opacity=".3" filter="url(#soft2)"/>'
    out += f'<path d="M {x-14*s:.1f},{y-30*s:.1f} L {x+14*s:.1f},{y-30*s:.1f} L {x+11*s:.1f},{y:.1f} L {x-11*s:.1f},{y:.1f} Z" fill="{pot}"/>'
    out += f'<path d="M {x+4*s:.1f},{y-30*s:.1f} L {x+14*s:.1f},{y-30*s:.1f} L {x+11*s:.1f},{y:.1f} L {x+3*s:.1f},{y:.1f} Z" fill="{shade(pot,-.12)}"/>'
    if kind == 'fiddle':
        out += f'<path d="M {x:.1f},{y-30*s:.1f} L {x+2*s:.1f},{y-110*s:.1f}" stroke="#6b5040" stroke-width="{2*s:.1f}"/>'
        for i in range(11):
            a = r.uniform(-1, 1); yy = y - (40 + i * 7) * s; xx = x + a * 26 * s
            c = leaf if i % 2 else leaf2
            out += f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{9*s:.1f}" ry="{12*s:.1f}" fill="{c}" transform="rotate({a*40:.0f} {xx:.1f} {yy:.1f})"/>'
    elif kind == 'olive':
        out += f'<path d="M {x:.1f},{y-30*s:.1f} C {x-4*s:.1f},{y-70*s:.1f} {x+6*s:.1f},{y-100*s:.1f} {x:.1f},{y-140*s:.1f}" stroke="#6b5a4a" stroke-width="{2*s:.1f}" fill="none"/>'
        for i in range(60):
            a = r.uniform(0, 6.28); d = r.uniform(0, 28) * s; xx = x + math.cos(a) * d; yy = y - 120 * s + math.sin(a) * d * .8
            out += f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{1.5*s:.1f}" ry="{4.2*s:.1f}" fill="{leaf if i%2 else leaf2}" transform="rotate({r.uniform(-60,60):.0f} {xx:.1f} {yy:.1f})"/>'
    else:  # monstera / snake
        for i in range(7):
            a = -60 + i * 20; L = r.uniform(50, 80) * s
            ex, ey = x + math.sin(math.radians(a)) * L, y - 30 * s - math.cos(math.radians(a)) * L
            out += f'<path d="M {x:.1f},{y-30*s:.1f} Q {(x+ex)/2+6*s:.1f},{(y-30*s+ey)/2:.1f} {ex:.1f},{ey:.1f}" stroke="#5a7a50" stroke-width="{1.4*s:.1f}" fill="none"/>'
            out += f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{14*s:.1f}" ry="{10*s:.1f}" fill="{leaf if i%2 else leaf2}" transform="rotate({a:.0f} {ex:.1f} {ey:.1f})"/>'
    return out

ENV_DEFS = '''
<filter id="dofS" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="dofL" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="ao" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix type="matrix" values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .22  0 0 0 .9 -.35"/></filter>
'''

def frame(body, sub=None, tag=None, label='', vig=.22, warm=None, overlay=''):
    """v2 frame: no colour-crushing grade. Light vignette, fine film grain, optional warm/cool wash."""
    vid = uid('vg')
    out = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><defs><radialGradient id="{vid}" gradientUnits="userSpaceOnUse" cx="270" cy="440" r="620">'
           f'<stop offset=".6" stop-color="#2a2430" stop-opacity="0"/><stop offset="1" stop-color="#2a2430" stop-opacity="{vig}"/></radialGradient></defs>{body}')
    if warm:
        out += f'<rect width="{W}" height="{H}" fill="{warm[0]}" opacity="{warm[1]}" style="mix-blend-mode:soft-light"/>'
    out += (f'<rect width="{W}" height="{H}" fill="url(#{vid})"/>'
            f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity=".5" style="mix-blend-mode:multiply"/>'
            f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".05" style="mix-blend-mode:overlay"/>')
    out += overlay
    if tag: out += pill(tag)
    if sub: out += subtitle(*sub)
    return out + '</svg>'

DEFS = _DEFS + ENV_DEFS
