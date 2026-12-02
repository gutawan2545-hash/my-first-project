"""Odd Hours cut-out rig: a tiny SVG builder shared by every character in this episode.

Every drawing function takes a Map. FRONT draws as written. A three-quarter Map squeezes
the far side (x<0) and shifts the centre line, so the same parts turn the head or body
about 35 degrees toward the light. Paths given to p()/st() must use absolute "x,y" pairs
only (M L C Q Z), so they can be mapped.
"""
import itertools
import math
import re

_ids = itertools.count()


def uid(prefix='u'):
    return f'{prefix}{next(_ids)}'


def f(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Map:
    def __init__(self, cx=0.0, kp=1.0, kn=1.0):
        self.cx, self.kp, self.kn = cx, kp, kn

    def x(self, x):
        return self.cx + x * (self.kp if x >= 0 else self.kn)

    def k(self, x):
        return self.kp if x >= 0 else self.kn

    @property
    def q(self):
        return self.kn < 0.9


FRONT = Map()
HEAD_Q = Map(-8, 0.97, 0.64)
BODY_Q = Map(-4, 0.95, 0.70)

PAIR = re.compile(r'(-?\d*\.?\d+),(-?\d*\.?\d+)')


def md(d, m):
    if m is FRONT:
        return d
    return PAIR.sub(lambda g: f'{f(m.x(float(g[1])))},{g[2]}', d)


def xf(d, fx=lambda x: x, fy=lambda y: y):
    return PAIR.sub(lambda g: f'{f(fx(float(g[1])))},{f(fy(float(g[2])))}', d)


def mirror(d):
    return xf(d, fx=lambda x: -x)


def p(m, d, fill, extra=''):
    return f'<path d="{md(d, m)}" fill="{fill}"{extra}/>'


def st(m, d, col, w, extra=''):
    return (f'<path d="{md(d, m)}" fill="none" stroke="{col}" stroke-width="{f(w)}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def el(m, cx, cy, rx, ry, fill, extra=''):
    return (f'<ellipse cx="{f(m.x(cx))}" cy="{f(cy)}" rx="{f(rx * m.k(cx))}" ry="{f(ry)}" '
            f'fill="{fill}"{extra}/>')


def ci(m, cx, cy, r, fill, extra=''):
    return el(m, cx, cy, r, r, fill, extra)


def clip(m, d, inner):
    i = uid('c')
    return f'<clipPath id="{i}"><path d="{md(d, m)}"/></clipPath><g clip-path="url(#{i})">{inner}</g>'


def poly(pts):
    return 'M ' + ' L '.join(f'{f(x)},{f(y)}' for x, y in pts) + ' Z'


def qpts(a, c, b, n=6):
    """sample a quadratic curve into points (cut-out facets)."""
    out = []
    for i in range(1, n + 1):
        t = i / n
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1]
        out.append((x, y))
    return out


class Rand:
    def __init__(self, seed):
        self.s = seed

    def __call__(self):
        self.s = self.s * 16807 % 2147483647
        return (self.s - 1) / 2147483646


class Sk:
    """skin palette: hl light rim, mid base, t lit temple, sh shadow, deep, neck, neckSh, nose"""

    def __init__(self, hl, mid, t, sh, deep, neck, neckSh, nose, blush):
        self.hl, self.mid, self.t, self.sh, self.deep = hl, mid, t, sh, deep
        self.neck, self.neckSh, self.nose, self.blush = neck, neckSh, nose, blush


# ------------------------------------------------------------------ faces

def face_d(w, chin, jaw):
    a = w - 2 - 2 * (1 - jaw)
    b = 22 + 4 * jaw
    cx = 13 + 8 * jaw
    return (f'M {f(-w)},-14 C {f(-w)},-46 {f(w)},-46 {f(w)},-14 L {f(w - 1)},6 '
            f'C {f(a)},{f(b)} {f(cx)},{f(chin - 3)} 0,{f(chin)} '
            f'C {f(-cx)},{f(chin - 3)} {f(-a)},{f(b)} {f(-(w - 1))},6 Z')


SH_DS = [
    ('sh', 'M 16,-34 C 30,-28 34,-14 32,4 C 30,22 14,37 0,40 C 11,32 19,20 20,4 C 21,-10 19,-22 16,-34 Z'),
    ('deep', 'M 26,-24 L 34,-24 L 34,10 C 32,6 30,0 28,-8 Z'),
    ('t', 'M -34,-24 L -24,-24 L -27,-8 L -34,-6 Z'),
    ('deep', 'M 34,-26 L 22,-26 L 25,-6 L 34,-4 Z'),
    ('hl', 'M -33,-12 C -33,-30 -28,-38 -22,-41 C -28,-32 -29,-20 -29,-10 L -28,6 C -27,18 -21,28 -15,34 C -23,30 -29,20 -31,6 Z'),
    ('nose', 'M 2,3 L 6.5,15 L 1,17 Z'),
]


def face_shading(m, c):
    sx, sy = c.w / 32, c.chin / 40
    out = []
    for key, d in SH_DS:
        d2 = xf(d, fx=lambda x: x if key == 'nose' else x * sx, fy=lambda y: y * sy if y > 0 and key != 'nose' else y)
        out.append(p(m, d2, getattr(c.sk, key)))
    if m.q:  # nose side plane turned toward us
        out.append(p(m, 'M 0,-2 L -3,13 C -2,17 2,17.5 4,16 L 2,4 Z', c.sk.sh))
        out.append(p(m, 'M -1,-4 L -4,12 L -2.5,12.6 L 0.5,-3 Z', c.sk.hl))
    return ''.join(out)


def ear(m, c, s):
    w = c.w
    d = f'M {f(s*(w-1.5))},-9 C {f(s*(w+6))},-12 {f(s*(w+8))},5 {f(s*(w+1))},11 Z'
    di = f'M {f(s*(w+1))},-5 C {f(s*(w+5))},-6 {f(s*(w+5))},4 {f(s*(w+1.5))},6 Z'
    return p(m, d, c.sk.mid if s < 0 else c.sk.sh) + p(m, di, c.sk.sh if s < 0 else c.sk.deep)


def eye(m, c, s, kind='open', look=(0, 0)):
    """s=-1 viewer-left eye (lit), +1 right eye. c.eye holds the per-character geometry."""
    g = dict(ox=21, ix=5, oy=-3, iy=-1.5, top=-6.5, bot=0.8, ir=4, icx=13, icy=-1.6,
             iris='#2a1d1a', lid='#17151d', crease=None, lash=False, low='#dcae99')
    g.update(c.eye)
    top, bot, ir = g['top'], g['bot'], g['ir']
    if kind == 'wide':
        top, bot, ir = top - 2.6, bot + 1.6, ir * 0.72
    elif kind == 'squint':
        top, bot = top + 2.4, bot - 0.5
    elif kind == 'blank':
        ir = 1.3
    ox, ix, oy, iy = s * g['ox'], s * g['ix'], g['oy'], g['iy']
    c1 = s * (g['ox'] - (g['ox'] - g['ix']) * 0.25)
    c2 = s * (g['ix'] + (g['ox'] - g['ix']) * 0.25)
    lidc = c.sk.sh if s > 0 else c.sk.mid
    if kind in ('happy', 'closed'):
        if kind == 'happy':
            d = f'M {f(ox)},{f(oy+2)} Q {f((ox+ix)/2)},{f(top-1)} {f(ix)},{f(iy+2)}'
        else:
            d = f'M {f(ox)},{f(oy)} Q {f((ox+ix)/2)},{f(bot+2.5)} {f(ix)},{f(iy)}'
        out = st(m, d, g['lid'], 2.3)
        if g['lash']:
            out += st(m, f'M {f(ox)},{f(oy + (2 if kind == "happy" else 0))} L {f(ox + s*3.5)},{f(oy - 1.5)}', g['lid'], 1.4)
        return out
    shape = f'M {f(ox)},{f(oy)} C {f(c1)},{f(top)} {f(c2)},{f(top)} {f(ix)},{f(iy)} C {f(c2)},{f(bot)} {f(c1)},{f(bot)} {f(ox)},{f(oy)} Z'
    out = p(m, shape, '#fbf6f0' if s < 0 else '#f0e6dc')
    icx = s * g['icx'] + look[0]
    icy = g['icy'] + look[1]
    inner = ci(m, icx, icy, ir, g['iris'])
    if kind != 'blank':
        if ir > 3.2:
            inner += ci(m, icx, icy, ir * 0.48, '#120b0a')
        inner += ci(m, icx - 1.4, icy - 1.3, max(0.8, ir * 0.27), '#ffffff')
        if g['lash']:
            inner += ci(m, icx + 1.5, icy + 1.6, 0.6, '#ffe2bf')
    else:
        inner = ci(m, icx, icy, ir, '#2a1d1a')
    out += clip(m, shape, inner)
    if kind == 'half':
        cover = (f'M {f(ox + s*2)},{f(top - 3)} L {f(ix - s*1.5)},{f(top - 3)} L {f(ix - s*1.5)},{f(iy)} '
                 f'C {f(c2)},{f((top + bot)/2 - 0.4)} {f(c1)},{f((top + bot)/2 - 0.6)} {f(ox + s*2)},{f(oy)} Z')
        out += p(m, cover, lidc)
        lidline = f'M {f(ox + s*1.5)},{f(oy)} C {f(c1)},{f((top+bot)/2 - 0.6)} {f(c2)},{f((top+bot)/2 - 0.4)} {f(ix - s*0.8)},{f(iy - 0.2)}'
        out += st(m, lidline, g['lid'], 2.2)
    else:
        lid = (f'M {f(ox + s*1.5)},{f(oy)} C {f(c1)},{f(top - 1.5)} {f(c2)},{f(top - 1.5)} {f(ix - s*1)},{f(iy - 0.3)} '
               f'L {f(ix)},{f(iy + 0.5)} C {f(c2)},{f(top + 1.1)} {f(c1)},{f(top + 1.1)} {f(ox)},{f(oy + 1)} Z')
        out += p(m, lid, g['lid'])
    if g['lash'] and kind != 'half':
        out += p(m, f'M {f(ox + s*0.5)},{f(oy - 0.5)} L {f(ox + s*5.5)},{f(oy - 4.5)} L {f(ox + s*4)},{f(oy - 1.5)} L {f(ox + s*6)},{f(oy - 1)} L {f(ox)},{f(oy + 1.5)} Z', g['lid'])
    if g['crease'] and kind not in ('half', 'squint'):
        out += st(m, f'M {f(ox - s*1)},{f(oy - 4)} C {f(c1)},{f(top - 3.6)} {f(c2)},{f(top - 3.6)} {f(ix + s*1)},{f(iy - 5)}', g['crease'], 1.1)
    out += st(m, f'M {f(ox - s*2)},{f(oy + 3.6 + max(0, bot - 0.8))} C {f(c1)},{f(bot + 2.2)} {f(c2)},{f(bot + 2.2)} {f(ix + s*1)},{f(iy + 2.6)}', g['low'], 0.9)
    return out


BROW_MODES = {
    'neutral': (0, -0.5, 1.6), 'up': (-5, -4, 2.4), 'worry': (-4, 1.8, 0.4), 'angry': (3, -2.5, 0),
    'flat': (0.8, 0.8, 0), 'raise': (-4, -3, 2.6), 'down': (2, 0.5, 0.6), 'sad': (-3, 3, 0.2),
}


def brow(m, c, s, mode='neutral'):
    di, do, arch = BROW_MODES[mode]
    t = c.bt
    by = c.by
    ix, ox = s * 6, s * 21
    iy, oy = by + di, by + do + c.barch_off
    mx, my = s * 13.5, (iy + oy) / 2 - arch - c.barch
    d = (f'M {f(ix)},{f(iy)} Q {f(mx)},{f(my)} {f(ox)},{f(oy)} L {f(ox + s*0.6)},{f(oy - t*0.55)} '
         f'Q {f(mx)},{f(my - t)} {f(ix)},{f(iy - t)} Z')
    return p(m, d, c.browc)


def mouth(m, c, kind):
    y = c.my
    lip, dark, tooth, tongue = c.lip, '#6b3236', '#fbf4ec', '#c96a6c'
    sk = c.sk
    if kind == 'smile':
        return (st(m, f'M -7.5,{f(y-1.5)} Q 0,{f(y+3.4)} 7.5,{f(y-1.8)}', lip, 2) +
                st(m, f'M -3.5,{f(y+3.6)} Q 0,{f(y+5)} 3.5,{f(y+3.6)}', sk.sh, 1.4))
    if kind == 'smug':
        return (st(m, f'M -8,{f(y-1)} Q -1,{f(y+3.2)} 8,{f(y-2.6)}', lip, 2.1) +
                st(m, f'M 8,{f(y-2.6)} L 9.5,{f(y-4)}', sk.deep, 1.2) +
                st(m, f'M -3.5,{f(y+3.6)} Q 0,{f(y+5)} 3.5,{f(y+3.6)}', sk.sh, 1.4))
    if kind == 'flat':
        return st(m, f'M -6,{f(y+0.6)} L 6,{f(y+0.2)}', lip, 2) + st(m, f'M -3,{f(y+4)} L 3,{f(y+4)}', sk.sh, 1.3)
    if kind == 'hmm':
        return st(m, f'M -5,{f(y+1.4)} Q 1,{f(y+0.4)} 6.5,{f(y-1.4)}', lip, 2)
    if kind == 'wavy':
        return st(m, f'M -7,{f(y+0.5)} Q -3.5,{f(y-2)} 0,{f(y+0.5)} Q 3.5,{f(y+3)} 7,{f(y+0.5)}', lip, 1.9)
    if kind == 'frown':
        return (st(m, f'M -6.5,{f(y+2.8)} Q 0,{f(y-2.2)} 6.5,{f(y+2.8)}', lip, 2) +
                st(m, f'M -3,{f(y+5.4)} L 3,{f(y+5.4)}', sk.sh, 1.2))
    if kind == 'O':
        return (el(m, 0, y + 2.2, 4.4, 5.8, dark) + el(m, 0, y + 5.2, 2.6, 1.8, tongue) +
                st(m, f'M -3,{f(y+9.4)} Q 0,{f(y+10.4)} 3,{f(y+9.4)}', sk.sh, 1.2))
    if kind == 'smallO':
        return el(m, 0.5, y + 1, 2.6, 3, dark) + el(m, 0.5, y + 2.4, 1.6, 1, tongue)
    if kind == 'talk':
        d = f'M -5.5,{f(y-0.5)} Q 0,{f(y-1.5)} 5.5,{f(y-0.5)} Q 4,{f(y+5)} 0,{f(y+5)} Q -4,{f(y+5)} -5.5,{f(y-0.5)} Z'
        return p(m, d, dark) + clip(m, d, el(m, 0, y + 5, 3.5, 2, tongue))
    if kind in ('grin', 'shout'):
        if kind == 'grin':
            d = f'M -9,{f(y-2)} Q 0,{f(y-0.6)} 9,{f(y-2)} Q 7,{f(y+8.5)} 0,{f(y+8.5)} Q -7,{f(y+8.5)} -9,{f(y-2)} Z'
            teeth = f'M -9,{f(y-2.4)} L 9,{f(y-2.4)} L 8,{f(y+1.6)} Q 0,{f(y+2.6)} -8,{f(y+1.6)} Z'
            tg = el(m, 0, y + 8, 5, 3, tongue)
        else:
            d = f'M -10,{f(y-3)} Q 0,{f(y-4)} 10,{f(y-3)} Q 8,{f(y+12)} 0,{f(y+12.5)} Q -8,{f(y+12)} -10,{f(y-3)} Z'
            teeth = f'M -10,{f(y-3.6)} L 10,{f(y-3.6)} L 9,{f(y+0.4)} Q 0,{f(y+1.2)} -9,{f(y+0.4)} Z'
            tg = el(m, 0, y + 11, 6, 3.6, tongue)
        return (p(m, d, dark) + clip(m, d, p(m, teeth, tooth) + tg) +
                st(m, d.split(' Q ')[0] + ' Q ' + d.split(' Q ')[1], lip, 1.2))
    if kind == 'dry':
        d = f'M -8,{f(y-1.6)} Q 0,{f(y-0.4)} 8,{f(y-2.6)} L 7.4,{f(y+2.6)} Q 0,{f(y+3.6)} -7.4,{f(y+2.4)} Z'
        return (p(m, d, tooth) + st(m, f'M -7.6,{f(y+0.6)} Q 0,{f(y+1.6)} 7.6,{f(y)}', '#d9c9c0', 0.9) +
                st(m, f'M -2.5,{f(y-1)} L -2.6,{f(y+3)} M 2.5,{f(y-1.2)} L 2.6,{f(y+3.2)}', '#d9c9c0', 0.7) +
                p(m, d, 'none', f' stroke="{lip}" stroke-width="1.4" stroke-linejoin="round"'))
    raise KeyError(kind)


def extras(m, c, ex):
    out = ''
    sk = c.sk
    if 'bags' in ex:
        for s in (-1, 1):
            out += st(m, f'M {s*20},5.6 C {s*16},7.6 {s*10},7.8 {s*7},6.2', sk.sh, 1.1)
    if 'sweat' in ex:
        out += p(m, 'M 31,-24 C 27,-17 27,-13 31,-12 C 35,-13 35,-17 31,-24 Z', '#bfe1f2') + \
            p(m, 'M 30.2,-17 C 29.4,-15 29.8,-13.8 31,-13.6 Z', '#ffffff')
    if 'gloom' in ex:
        out += clip(m, face_d(c.w, c.chin, c.jaw),
                    f'<rect x="-40" y="-50" width="80" height="34" fill="#7a74b8" opacity=".38"/>' +
                    ''.join(st(m, f'M {x},-38 L {x},-22', '#5d5796', 1.3, ' opacity=".8"') for x in (-14, -7, 0, 7, 14)))
    if 'blush' in ex:
        for s in (-1, 1):
            out += el(m, s * 18, 12, 7, 3.8, sk.blush, ' opacity=".55"')
    if 'wrinkles' in ex:
        out += st(m, 'M -12,-24 Q 0,-26 12,-24', sk.sh, 1, ' opacity=".8"')
    return out


# ------------------------------------------------------------------ bodies

def torso_edge(b, sleeve):
    """right edge of a torso, top to hem, as points"""
    n, S, Ss, A, C, belly, hem, W = b['n'], b['S'], b['Ss'], b['A'], b['C'], b['belly'], b['hem'], b['W']
    pts = [(n, 49), (n + 10, 50.5), (S - 8, 56), (S, 66)]
    if sleeve == 'short':
        pts += [(Ss, A), (C, A + 6)]
    elif sleeve == 'none':
        pts = [(n, 49), (n + 9, 50), (S - 7, 55), (S - 2, 64), (C + 1, A + 4)]
    else:
        pts += [(C + 2, A + 2)]
    pts += qpts(pts[-1], (C + belly * 1.9, (A + hem) / 2 + 12), (W, hem), 7)
    return pts


def torso_d(b, sleeve):
    r = torso_edge(b, sleeve)
    left = [(-x, y) for x, y in reversed(r)]
    return poly(r + left)


def strip_d(b, sleeve, side, inset):
    r = torso_edge(b, sleeve)
    i0 = 3 if sleeve != 'none' else 2
    edge = r[i0:]
    low = [(x - inset, y) for x, y in edge if y >= b['A'] + 6]
    pts = [(b['n'] + 8, 50)] + edge + low[::-1]
    if side < 0:
        pts = [(-x, y) for x, y in pts]
    return poly(pts)


def hand_d(hx, wy, s=1):
    return (f'M {f(hx-7)},{f(wy)} L {f(hx+7)},{f(wy)} C {f(hx+8)},{f(wy+14)} {f(hx+6)},{f(wy+27)} {f(hx)},{f(wy+29)} '
            f'C {f(hx-6)},{f(wy+29)} {f(hx-9)},{f(wy+16)} {f(hx-7)},{f(wy)} Z')


def fist_d(hx, hy):
    return (f'M {f(hx-7)},{f(hy-7)} C {f(hx-2)},{f(hy-10)} {f(hx+6)},{f(hy-9)} {f(hx+8)},{f(hy-3)} '
            f'C {f(hx+9)},{f(hy+4)} {f(hx+4)},{f(hy+9)} {f(hx-2)},{f(hy+8)} C {f(hx-8)},{f(hy+7)} {f(hx-10)},{f(hy-2)} {f(hx-7)},{f(hy-7)} Z')


def arm_geo(b, s, pose):
    """returns (skin arm path, hand path, hand anchor) for side s."""
    A, C, belly, hem, Ss, S = b['A'], b['C'], b['belly'], b['hem'], b['Ss'], b['S']
    wy = hem + 2 + b.get('armdrop', 0)
    mid = (A + hem) / 2
    top_o, top_i, ty = (Ss - 2, C + 1, A - 2)
    if b['sleeve'] == 'none':
        top_o, top_i, ty = (S + 5, S - 8, 60)
    elif b['sleeve'] in ('long', 'elbow'):
        top_o, top_i, ty = (S + 6, C + 1, 70)
    if pose == 'hip':
        ex, ey = C + belly + 30, A + 46
        hx, hy = C + belly + 2, hem - 30
        d = poly([(s*top_o, ty), (s*(ex+7), ey-4), (s*(hx+8), hy-4), (s*(hx+1), hy+7), (s*(ex-7), ey+6), (s*top_i, ty+8)])
        return d, fist_d(s*hx, hy), (s*hx, hy), (s*(ex+7), ey-4), (s*(ex-7), ey+6), None
    if pose == 'front':  # forearm lifted, hand in front of the belly
        ex, ey = C + belly + 6, A + 58
        hx, hy = C - 12, A + 66
        d = poly([(s*top_o, ty), (s*(ex+7), ey), (s*(ex-7), ey-12), (s*top_i, ty+6)])
        fore = poly([(s*(ex+7), ey), (s*(hx+2), hy+8), (s*(hx-2), hy-6), (s*(ex-7), ey-12)])
        return d, fist_d(s*hx, hy), (s*hx, hy), (s*(ex+7), ey), (s*(ex-7), ey-12), fore
    pts = [(s*top_o, ty), (s*(C + belly + 15), mid), (s*(C + belly*0.8 + 15), wy),
           (s*(C + belly*0.8 + 2), wy), (s*(C + belly + 1), mid), (s*top_i, ty + 4)]
    hx = s*(C + belly*0.8 + 8.5)
    strip = poly([(s*top_o, ty), (s*(C + belly + 15), mid), (s*(C + belly*0.8 + 15), wy),
                  (s*(C + belly*0.8 + 11.5), wy), (s*(C + belly + 11.5), mid), (s*(top_o - 3.5), ty + 1)])
    return poly(pts), hand_d(hx, wy), (hx, wy + 18), (s*(C + belly + 15), mid), (s*(C + belly + 1), mid), strip


def flower(m, x, y, r, petal, centre, rot=0):
    out = ''
    for i in range(5):
        a = rot + i * 2 * math.pi / 5
        out += ci(m, x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, r * 0.62, petal)
    return out + ci(m, x, y, r * 0.45, centre)


def scatter(m, seed, box, n, fn):
    R = Rand(seed)
    x0, y0, x1, y1 = box
    out = ''
    for i in range(n):
        out += fn(x0 + R() * (x1 - x0), y0 + R() * (y1 - y0), R())
    return out


def ground(y, rx=70):
    return f'<ellipse cx="0" cy="{f(y)}" rx="{f(rx)}" ry="9" fill="#10131b"/>'
