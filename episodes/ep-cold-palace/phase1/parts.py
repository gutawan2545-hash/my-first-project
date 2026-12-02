# Odd Hours / Cold Palace: shared drawing parts for the character sheets.
# Head space follows characters/tawan.html: eye line y=0, chin y~38, skull top y~-46.
# Light comes from the viewer's left; shadow planes sit on the right of each piece.

_n = [0]
def uid(p='c'):
    _n[0] += 1
    return f'{p}{_n[0]}'

def P(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def S(d, stroke, w=1.0, extra=''):
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def G(inner, t=''):
    return f'<g transform="{t}">{inner}</g>' if t else f'<g>{inner}</g>'

def clip(d):
    i = uid('k')
    return i, f'<clipPath id="{i}"><path d="{d}"/></clipPath>'

# ---------------------------------------------------------------- eyes
# Each eye is drawn in its own space: centre (0,0), outer corner at -x, inner corner at +x.
# The image-right eye is the same drawing mirrored with scale(-1,1).
EYE = {
    # w, h, outer-corner y, iris r, lashes, crease
    # women follow the owner's beauty standard (Episode 2 bride, bride_v2.py): almond eyes about 17 wide,
    # iris filling the eye height, winged lash line with three lashes, double-lid crease
    'lin':   dict(w=16.8, h=8, oy=-0.2, r=4.7, lash=3, crease=True, line=2.4, bride=1.0),
    'tao':   dict(w=16.8, h=8, oy=-0.2, r=4.9, lash=3, crease=True, line=2.3, bride=1.12),
    'emp':   dict(w=19, h=8.2,  oy=-3.0, r=4.8, lash=0, crease=True, line=2.6),
    'eun':   dict(w=15, h=6.6,  oy=0.8,  r=3.8, lash=0, crease=False, line=2.2),
}

def eye(kind, pal, o=1.0, look=(0, 0), lid=0.0, closed=None, sparkle=False, ir=1.0, mirror=False, tear=False):
    e = EYE[kind]; w2 = e['w'] / 2; h = e['h']; oy = e['oy']
    ink = pal['lash']
    out = []
    if 'bride' in e and not (closed or o < 0.12):
        return eye_bride(e, pal, o * e['bride'], look, lid, sparkle, ir, mirror, tear)
    if closed or o < 0.12:
        if closed == 'happy':   # upturned arcs
            out.append(S(f'M {-w2-0.5},1.5 Q 0,{-h*0.62} {w2+0.5},1.5', ink, e['line']))
        else:                   # relaxed / blink, a downward curve
            out.append(S(f'M {-w2-0.5},{oy*0.5-0.5} Q 0,{h*0.42} {w2+0.5},0', ink, e['line']))
        if e['lash']:
            out.append(P(f'M {-w2},{0.5 if closed=="happy" else oy*0.5} L {-w2-4.5},{-2.5 if closed=="happy" else -0.5} L {-w2-2},{2 if closed=="happy" else 1.6} Z', ink))
    else:
        top = h * o
        white = (f'M {w2},0.6 C {w2*0.62},{-top*0.98} {-w2*0.6},{-top*1.04} {-w2},{oy*o} '
                 f'C {-w2*0.72},{h*0.46*min(o,1.1)} {w2*0.6},{h*0.5*min(o,1.1)} {w2},0.6 Z')
        cid, cdef = clip(white)
        out.append(cdef)
        out.append(P(white, pal['white']))
        lx, ly = look
        lx = -lx if mirror else lx
        r = e['r'] * ir
        cy = -top * 0.08 + ly
        iris = (f'<circle cx="{lx}" cy="{cy}" r="{r}" fill="{pal["iris"]}"/>'
                f'<circle cx="{lx}" cy="{cy+r*0.42}" r="{r*0.62}" fill="{pal["iris2"]}"/>'
                f'<circle cx="{lx}" cy="{cy}" r="{r*0.46}" fill="#140b0a"/>')
        hx = -2.2 if not mirror else 2.2
        iris += f'<circle cx="{lx+hx*r/6}" cy="{cy-r*0.42}" r="{max(1.1,r*0.3)}" fill="#fff"/>'
        iris += f'<circle cx="{lx-hx*r/7}" cy="{cy+r*0.4}" r="{max(.55,r*0.13)}" fill="#ffe8cf"/>'
        if sparkle:
            iris += (f'<circle cx="{lx+hx*r/4.5}" cy="{cy+r*0.15}" r="{r*0.17}" fill="#fff"/>'
                     f'<path d="M {lx-hx*0.3},{cy-r*0.9} l 0.8,1.8 1.8,0.8 -1.8,0.8 -0.8,1.8 -0.8,-1.8 -1.8,-0.8 1.8,-0.8 Z" fill="#fff"/>')
        # upper-lid shadow on the white
        iris += P(f'M {-w2-2},{-top-3} L {w2+2},{-top-3} L {w2+2},{-top*0.55} C 0,{-top*0.62} {-w2*0.5},{-top*0.5} {-w2-2},{oy*o+1.5} Z', pal['white2'], 'opacity=".8"')
        if lid > 0:
            ly2 = -top + lid * top * 1.5
            iris += P(f'M {-w2-2},{-top-4} L {w2+2},{-top-4} L {w2+2},{ly2} L {-w2-2},{ly2+0.8} Z', pal['skin'])
        out.append(f'<g clip-path="url(#{cid})">{iris}</g>')
        # lid line
        if lid > 0:
            ly2 = -top + lid * top * 1.5
            out.append(S(f'M {-w2-0.5},{ly2+0.8} L {w2},{ly2}', ink, e['line']))
            out.append(S(f'M {-w2},{oy*o} C {-w2*0.6},{-top*1.04} {w2*0.62},{-top*0.98} {w2},0.6', pal['crease'], 1))
        else:
            out.append(S(f'M {-w2-0.6},{oy*o+0.4} C {-w2*0.6},{-top*1.06} {w2*0.62},{-top*1.0} {w2+0.3},0.4', ink, e['line']))
        n = e['lash']
        if n:
            out.append(P(f'M {-w2+0.5},{oy*o-0.6} L {-w2-5},{oy*o-4.6} L {-w2-3},{oy*o-1.2} L {-w2-5.4},{oy*o+0.2} L {-w2},{oy*o+1.4} Z', ink))
            for k in range(n - 1):
                x = -w2 * (0.55 - k * 0.38)
                y = -top * (0.9 + k * 0.1)
                out.append(S(f'M {x},{y} L {x-1.6},{y-2.4}', ink, 1.1))
        elif kind == 'emp':
            out.append(P(f'M {-w2},{oy*o-0.2} L {-w2-4},{oy*o-2.4} L {-w2-1},{oy*o+1.2} Z', ink))
        # lower lash line
        bl = h * 0.47 * min(o, 1.1)
        out.append(S(f'M {-w2*0.82},{bl*0.55} C {-w2*0.4},{bl*1.02} {w2*0.4},{bl*1.02} {w2*0.8},{bl*0.6}', pal['lower'], 0.95))
        if e['crease'] and lid == 0:
            cy2 = -top - 1.6
            out.append(S(f'M {w2*0.45},{cy2+0.6} C {w2*0.1},{cy2-1.4} {-w2*0.5},{cy2-1.6} {-w2+0.6},{oy*o-2.8}', pal['crease'], 0.95))
    if tear:
        out.append(P(f'M {w2*0.3},{h*0.5} C {w2*0.1},{h*0.9} {w2*0.1},{h*1.3} {w2*0.4},{h*1.3} C {w2*0.75},{h*1.3} {w2*0.7},{h*0.9} {w2*0.3},{h*0.5} Z', '#bfe0f2', 'opacity=".9"'))
    t = 'scale(-1,1)' if mirror else ''
    return G(''.join(out), t)

def eye_bride(e, pal, o, look, lid, sparkle, ir, mirror, tear):
    ink = pal['lash']
    white = 'M -8.4,-1.8 C -5,-7.8 4.6,-8 8.4,-1.4 C 4.6,2.2 -4.4,2.4 -8.4,-1.8 Z'
    cid, cdef = clip(white)
    lx, ly = look
    lx = -lx if mirror else lx
    r = e['r'] * ir
    cx, cy = 0.2 + lx, -1.2 + ly
    hx = -1 if not mirror else 1
    iris = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["iris"]}"/>'
            f'<path d="M {cx-r},{cy} A{r},{r} 0 0,1 {cx+r},{cy} Z" fill="#2e1812"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{max(1.4, r*0.45)}" fill="#120808"/>'
            f'<circle cx="{cx+1.7*hx}" cy="{cy-1.8}" r="1.5" fill="#fff"/>'
            f'<circle cx="{cx-1.8*hx}" cy="{cy+2.1}" r=".8" fill="#ffe6cc"/>'
            f'<circle cx="{cx-1.4*hx}" cy="{cy-2.4}" r=".45" fill="#fff"/>')
    if sparkle:
        iris += f'<path d="M {cx+1.6*hx},{cy-4.2} l .7,1.6 1.6,.7 -1.6,.7 -.7,1.6 -.7,-1.6 -1.6,-.7 1.6,-.7 Z" fill="#fff"/><circle cx="{cx-1.2*hx}" cy="{cy+0.6}" r=".7" fill="#fff"/>'
    ly2 = None
    if lid > 0:
        ly2 = -7.8 + lid * 11
        iris += P(f'M -10,-12 L 10,-12 L 10,{ly2} L -10,{ly2+0.6} Z', pal['skin'])
    g = [cdef, P('M -8.2,-3 C -4.8,-9.6 4.6,-9.8 8.6,-2.4 C 4.6,-8 -4.4,-8 -8.2,-3 Z', '#e2a294', 'opacity=".55"'),
         P(white, pal['white']), f'<g clip-path="url(#{cid})">{iris}</g>']
    if ly2 is None:
        g.append(S('M -7.4,-6.6 C -2.8,-10 3.6,-10.2 7.2,-7.2', pal['crease'], 1))
        g.append(P('M -9.6,-1.6 C -5.6,-9.2 4.7,-9.4 9.3,-1.6 L 8.3,-0.7 C 4.2,-6.4 -4.5,-6.2 -8.2,-0.5 Z', ink))
        g.append(S('M -6,-4.8 L -8,-7.4 M -2.2,-6.6 L -3.2,-9.4 M 1.8,-7 L 1.4,-9.8', ink, 1.1))
    else:
        g.append(S('M -7.6,-7.4 C -2.8,-9.6 3.6,-9.6 7.4,-7.4', pal['crease'], 1))
        g.append(S(f'M -9.2,{ly2+0.8} C -4,{ly2-0.6} 4,{ly2-0.8} 8.8,{ly2+0.2}', ink, 2.4))
    g.append(P('M -8.6,-1.4 L -14.8,-5.8 L -13,-2.6 L -9,0.2 Z', ink))
    g.append(S('M -6.2,2.4 C -1.8,4.2 3.2,4.2 7.2,2.2', pal['lower'], .9))
    if tear:
        g.append(P('M 3,3 C 2,6 2,9 3.6,9 C 5.4,9 5.2,6 3,3 Z', '#bfe0f2', 'opacity=".9"'))
    t = f'translate(0,-1.6) scale({"-1" if mirror else "1"},{o:.3f}) translate(0,1.6)'
    return G(''.join(g), t)

# ---------------------------------------------------------------- brows
def brow(kind, pal, inner=0.0, outer=0.0, arch=0.0, mirror=False):
    """inner/outer: vertical offsets (negative = raised). Drawn with outer end at -x."""
    c = pal['brow']
    if kind in ('lin', 'tao'):
        # soft straight filled brow, close above the crease (bride_v2)
        y0 = -12.6 if kind == 'lin' else -13.6
        k = lambda v: v if v < 0 else v * 0.5
        i, o_ = k(inner), k(outer)
        a = (i + o_) / 2 - arch
        d = (f'M -12.6,{y0+o_} C -7,{y0-2+a} -0.6,{y0-2+a} 4.6,{y0-0.2+i} '
             f'L 4.2,{y0+1.8+i} C -0.6,{y0+0.2+a} -6.6,{y0+0.2+a} -12,{y0+2+o_} Z')
        g = P(d, c)
    elif kind == 'emp':
        y0 = -11.5
        d = (f'M 6,{y0+inner} C 0,{y0-3.2+inner-arch} -7,{y0-3.6+outer-arch} -13.5,{y0-1+outer} '
             f'L -12.5,{y0+1.4+outer} C -7,{y0-0.4+outer-arch} -1,{y0+inner-arch} 6.5,{y0+3.4+inner} Z')
        g = P(d, c)
    else:  # eunuch: thin, high, sparse
        y0 = -13
        d = f'M 5,{y0+inner} Q -2,{y0-3.2+(inner+outer)/2-arch} -10,{y0+1.6+outer}'
        g = S(d, c, 1.6)
    return G(g, 'scale(-1,1)' if mirror else '')

# ---------------------------------------------------------------- mouths
def mouth(kind, pal, m='smile', x=0, y=23, sc=1.0):
    lip = pal['lip']; dark = '#5c2129'; tongue = '#d9707a'
    if m == 'lips':   # small soft lips, lifted corners, glossy lower lip (bride_v2)
        g = (P('M -5.8,-0.6 C -3.8,-2.2 -1.6,-2.6 0,-1.6 C 1.6,-2.6 3.8,-2.2 5.8,-0.6 Q 0,0.2 -5.8,-0.6 Z', lip)
             + P('M -5.8,-0.6 Q 0,0.2 5.8,-0.6 C 4.8,2.8 2.4,3.8 0,3.8 C -2.4,3.8 -4.8,2.8 -5.8,-0.6 Z', pal['lip2'])
             + S('M -5.8,-0.6 Q 0,0.4 5.8,-0.6', pal['lipline'], .8) + S('M -5.8,-0.6 l -1,-.8 M 5.8,-0.6 l 1,-.8', lip, .8)
             + '<ellipse cx="-1.4" cy="1.6" rx="1.8" ry=".75" fill="#fff" opacity=".55"/>')
    elif m == 'lipsmile':
        g = (P('M -6.6,-1.6 C -4,-2.6 -1.6,-2.4 0,-1.6 C 1.6,-2.4 4,-2.6 6.6,-1.6 Q 0,0.6 -6.6,-1.6 Z', lip)
             + P('M -6.6,-1.6 Q 0,0.6 6.6,-1.6 C 5,2.6 2.4,3.6 0,3.6 C -2.4,3.6 -5,2.6 -6.6,-1.6 Z', pal['lip2'])
             + S('M -6.6,-1.6 Q 0,0.8 6.6,-1.6', pal['lipline'], .8) + S('M -6.6,-1.6 l -1.2,-1.2 M 6.6,-1.6 l 1.2,-1.2', lip, .9)
             + '<ellipse cx="-1.4" cy="1.6" rx="1.8" ry=".7" fill="#fff" opacity=".5"/>')
    elif m == 'smile':
        g = S('M -6.5,-1 Q 0,3.4 6.5,-1.4', lip, 2) + S('M -3.2,2.6 Q 0,4.2 3.2,2.4', pal['lip2'], 1.5)
    elif m == 'soft':
        g = S('M -5.5,-0.4 Q 0,2.4 5.5,-0.8', lip, 2) + S('M -2.6,2.4 Q 0,3.6 2.6,2.2', pal['lip2'], 1.4)
    elif m == 'smirk':
        g = S('M -5,0.6 Q 0,1.6 3.6,-0.2 Q 6,-1.4 7.6,-3.6', lip, 2) + S('M -1.5,3 Q 1,3.6 3.2,2.4', pal['lip2'], 1.3)
    elif m == 'o':
        g = '<ellipse rx="2.8" ry="3.4" fill="#6a2730"/><ellipse cy="1.6" rx="1.8" ry="1.3" fill="#c8606a"/>'
    elif m == 'O':
        g = (P('M -5,-3 C -5,-9 5,-9 5,-3 C 5.6,6 2.5,9.5 0,9.5 C -2.5,9.5 -5.6,6 -5,-3 Z', dark)
             + P('M -4.2,-4.6 C -2,-6.6 2,-6.6 4.2,-4.6 L 3.8,-3.2 C 1.5,-4.4 -1.5,-4.4 -3.8,-3.2 Z', '#fbf4ee')
             + P('M -3.4,6 C -1.6,3.6 1.6,3.6 3.4,6 C 2,8.6 -2,8.6 -3.4,6 Z', tongue))
    elif m == 'flat':
        g = S('M -5,0.4 L 5,0', lip, 2)
    elif m == 'line':   # pressed, holding a laugh
        g = S('M -6,0.8 Q -2,-0.6 0,0.4 Q 2.5,1.4 6,-0.6', lip, 2) + S('M -7.5,-0.4 L -6.4,1.6 M 7.4,-1.6 L 6.4,0.4', lip, 1.2)
    elif m == 'frown':
        g = S('M -5.2,1.6 Q 0,-1.8 5.2,1.6', lip, 2)
    elif m == 'pout':
        g = S('M -3.6,0.8 Q 0,-1 3.6,0.8', lip, 2) + S('M -2.2,2.8 Q 0,3.6 2.2,2.8', pal['lip2'], 1.3)
    elif m == 'wavy':
        g = S('M -5.5,0.4 Q -2.8,-2 0,0.2 Q 2.8,2.4 5.5,-0.2', lip, 1.9)
    elif m == 'grin':
        g = (P('M -8,-1.6 Q 0,0.6 8,-1.6 Q 6.5,9 0,9.6 Q -6.5,9 -8,-1.6 Z', dark)
             + P('M -7,-0.9 Q 0,1 7,-0.9 L 6.3,1.8 Q 0,3.2 -6.3,1.8 Z', '#fbf4ee')
             + P('M -4,7.4 Q 0,4.6 4,7.4 Q 2,9.3 0,9.3 Q -2,9.3 -4,7.4 Z', tongue))
    elif m == 'open':
        g = (P('M -5.5,-1 Q 0,0.4 5.5,-1 Q 4.4,6 0,6.4 Q -4.4,6 -5.5,-1 Z', dark)
             + P('M -2.8,4.6 Q 0,2.8 2.8,4.6 Q 1.4,6.1 0,6.1 Q -1.4,6.1 -2.8,4.6 Z', tongue))
    elif m == 'exhale':
        g = '<ellipse cx="1.5" cy="0.6" rx="3.6" ry="2.2" fill="#6a2730"/>'
    elif m == 'wide':   # closed, wide content smile
        g = S('M -8,-2.4 Q 0,4.4 8,-2.4', lip, 2.1) + S('M -9,-3.6 L -7.6,-1.4 M 9,-3.6 L 7.6,-1.4', lip, 1.2)
    elif m == 'gasp':   # small open, nervous
        g = P('M -3.6,-0.6 Q 0,-2 3.6,-0.6 Q 3,3.8 0,4 Q -3,3.8 -3.6,-0.6 Z', dark)
    else:
        g = ''
    return G(g, f'translate({x},{y}) scale({sc})')

def blush(x, y, rx=7, ry=3.6, op=0.5, c='#ee8c86'):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{op}"/>'

def sweat(x, y, s=1.0):
    return G(P('M 0,-6 C 2.5,-2 4,0.5 4,2.4 C 4,5 2,6.4 0,6.4 C -2,6.4 -4,5 -4,2.4 C -4,0.5 -2.5,-2 0,-6 Z', '#bfe0f2', 'opacity=".95"')
             + P('M -1.6,1 C -1.8,2.6 -1,3.8 0.2,4.2', '#fff'), f'translate({x},{y}) scale({s})')

# ---------------------------------------------------------------- expressions
# Lin Yue's nine, reused with tweaks for the others.
EXPR = {
    'neutral':  dict(eye=dict(o=1.0), br=(0, 0, 0, 0), mo='lips'),
    'shock':    dict(eye=dict(o=1.25, ir=0.78), br=(-5, -4.5, -5, -4.5), mo='O'),
    'confused': dict(eye=dict(o=1.0, look=(1.4, -1.6)), eyeR=dict(o=0.82, look=(1.4, -1.6)), br=(-4, -1, 2.5, 1.5), mo='wavy', sweat=True),
    'sad':      dict(eye=dict(o=0.82, look=(0, 2), lid=0.18), br=(-3.5, 2, -3.5, 2), mo='frown'),
    'idea':     dict(eye=dict(o=1.18, sparkle=True, look=(0, -1)), br=(-4, -3, -4, -3), mo='grin'),
    'confident':dict(eye=dict(o=0.85, lid=0.16, look=(-0.6, 0)), eyeR=dict(o=0.9, lid=0.08, look=(-0.6, 0)), br=(1.2, -0.6, -1.2, -1.8), mo='smirk'),
    'tired':    dict(eye=dict(o=0.85, lid=0.42, look=(0, 1.2)), br=(-1.2, 2.6, -1.2, 2.6), mo='exhale', sweat=True),
    'happy':    dict(eye=dict(closed='happy'), br=(-2.5, -1.5, -2.5, -1.5), mo='grin', blush=0.75),
    'proud':    dict(eye=dict(closed='relax'), br=(-1, -2.5, -1, -2.5), mo='lipsmile', blush=0.6),
    'deadpan':  dict(eye=dict(o=0.95, lid=0.4), br=(0.8, 0.8, 0.8, 0.8), mo='flat'),
}
