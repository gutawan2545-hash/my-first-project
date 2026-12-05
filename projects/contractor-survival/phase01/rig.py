# Odd Hours cut-out rig for "The Contractor Survival Guide".
# Every character is built from the same parts (head, body, clothes) so
# Phase 2/3 can reuse them. Units match characters/james.html:
# head centred at (0,0), chin y40, neck base y49, feet bottom y~495.
# Light comes from the left: left = light tone, right = shadow tone.

_uid = [0]
def uid(p='u'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'

def mir(svg):
    return f'<g transform="scale(-1,1)">{svg}</g>'

# ---------------------------------------------------------------- faces
FACE = {
    'oval':   "M -32,-14 C -32,-46 32,-46 32,-14 L 31,6 C 29,22 13,37 0,40 C -13,37 -29,22 -31,6 Z",
    'square': "M -33,-14 C -33,-46 33,-46 33,-14 L 33,8 C 32,24 17,37 0,39 C -17,37 -32,24 -33,8 Z",
    'round':  "M -35,-12 C -35,-47 35,-47 35,-12 C 36,14 22,40 0,41 C -22,40 -36,14 -35,-12 Z",
    'soft':   "M -30,-14 C -30,-45 30,-45 30,-14 L 29,6 C 27,22 13,36 0,39 C -13,36 -27,22 -29,6 Z",
    'long':   "M -30,-16 C -30,-48 30,-48 30,-16 L 30,8 C 28,26 13,40 0,43 C -13,40 -28,26 -30,8 Z",
}
FACE34 = {
    'oval':   "M -31,-14 C -31,-47 29,-48 30,-14 L 30,-3 L 32,3 L 29,7 L 29,11 C 27,24 16,36 5,39 C -9,38 -25,26 -29,8 Z",
    'square': "M -32,-14 C -32,-47 30,-48 31,-14 L 31,-3 L 33,3 L 30,7 L 30,12 C 29,25 18,36 6,38 C -10,37 -27,26 -31,9 Z",
    'round':  "M -34,-12 C -34,-48 31,-48 32,-12 L 33,0 L 34,5 L 32,9 C 32,24 20,39 4,40 C -14,40 -32,22 -34,-12 Z",
    'soft':   "M -30,-14 C -30,-46 28,-47 29,-14 L 29,-3 L 31,3 L 28,7 L 28,11 C 26,24 15,35 5,38 C -9,37 -24,26 -28,8 Z",
    'long':   "M -30,-16 C -30,-49 28,-49 29,-16 L 29,-3 L 31,3 L 28,7 L 28,13 C 26,27 15,39 5,42 C -9,41 -24,28 -28,10 Z",
}
# profile facing right
FACESIDE = {
    'oval':   "M -30,-14 C -32,-40 -10,-48 8,-46 C 22,-44 31,-32 31,-16 L 31,-7 L 37,6 L 32,9 L 32,13 L 34,17 L 31,20 L 32,24 L 30,27 C 30,33 26,38 18,40 C 10,41 2,37 -4,31 L -12,24 C -24,18 -30,4 -30,-14 Z",
    'square': "M -31,-14 C -33,-40 -10,-48 8,-46 C 22,-44 31,-32 31,-16 L 31,-7 L 37,6 L 32,9 L 32,13 L 34,17 L 31,20 L 32,24 L 30,27 C 31,33 28,38 20,39 C 10,40 0,36 -6,30 L -14,24 C -26,18 -31,4 -31,-14 Z",
    'round':  "M -32,-12 C -34,-40 -10,-49 8,-47 C 24,-45 33,-32 33,-14 L 33,-6 L 38,6 L 33,9 L 33,13 L 35,17 L 32,20 L 33,25 L 30,29 C 30,35 24,41 14,41 C 4,41 -4,36 -10,29 C -24,22 -32,8 -32,-12 Z",
    'soft':   "M -29,-14 C -31,-40 -10,-47 8,-45 C 21,-43 30,-32 30,-16 L 30,-7 L 35,5 L 31,8 L 31,13 L 33,17 L 30,20 L 31,24 L 29,27 C 29,33 25,37 17,39 C 10,40 2,36 -4,30 L -12,24 C -23,18 -29,4 -29,-14 Z",
    'long':   "M -30,-16 C -32,-42 -10,-50 8,-48 C 22,-46 30,-34 30,-18 L 30,-8 L 36,6 L 31,9 L 31,14 L 33,18 L 30,21 L 31,26 L 29,29 C 29,36 25,41 17,43 C 9,44 1,40 -5,33 L -12,26 C -24,20 -30,4 -30,-16 Z",
}

def ears(c, view):
    s = c['skin']
    if view == 'front':
        L = f'<path d="M -30,-9 C -38,-13 -41,-1 -38,8 C -36,14 -31,14 -29,10 Z" fill="{s["b"]}"/><path d="M -32,-5 C -36,-6 -37,2 -35,6" fill="none" stroke="{s["s"]}" stroke-width="1.6"/>'
        R = f'<path d="M 30,-9 C 38,-13 41,-1 38,8 C 36,14 31,14 29,10 Z" fill="{s["s"]}"/><path d="M 32,-5 C 36,-6 37,2 35,6" fill="none" stroke="{s["ss"]}" stroke-width="1.6"/>'
        return L + R
    if view == '34':
        return f'<path d="M -27,-8 C -35,-13 -39,-1 -36,8 C -34,14 -29,14 -27,10 Z" fill="{s["b"]}"/><path d="M -30,-4 C -34,-5 -35,3 -33,7" fill="none" stroke="{s["s"]}" stroke-width="1.6"/>'
    return ''

def ear_side(c):
    s = c['skin']
    return (f'<path d="M -12,-10 C -2,-14 4,-4 2,6 C 1,12 -6,15 -11,12 C -14,8 -15,-4 -12,-10 Z" fill="{s["b"]}"/>'
            f'<path d="M -8,-6 C -3,-6 -1,0 -3,6 C -5,8 -7,6 -6,3" fill="none" stroke="{s["s"]}" stroke-width="1.8"/>')

def neck(c, view):
    s = c['skin']; w = c.get('neck', 9)
    if view == 'side':
        return (f'<path d="M -12,18 L 8,22 L 12,58 L -10,58 Z" fill="{s["b"]}"/>'
                f'<path d="M 8,22 L 12,58 L 4,58 L 2,30 Z" fill="{s["s"]}"/>')
    x = 2 if view == '34' else 0
    return (f'<rect x="{x-w}" y="20" width="{2*w}" height="38" fill="{s["b"]}"/>'
            f'<path d="M {x-w},26 L {x+w},26 L {x+w},46 Q {x},41 {x-w},49 Z" fill="{s["s"]}"/>')

def face_base(c, view):
    s = c['skin']; shape = c.get('face', 'oval')
    cid = uid('fc')
    if view == 'front':
        d = FACE[shape]
        shade = (f'<path d="M 16,-34 C 30,-28 34,-14 32,4 C 30,22 14,37 0,40 C 11,32 19,20 20,4 C 21,-10 19,-22 16,-34 Z" fill="{s["s"]}"/>'
                 f'<path d="M 26,-24 L 36,-24 L 36,10 C 32,6 30,0 28,-8 Z" fill="{s["ss"]}"/>'
                 f'<path d="M -36,-24 L -24,-24 L -27,-8 L -36,-6 Z" fill="{s["b"]}" opacity=".6"/>'
                 f'<path d="M -34,-12 C -34,-30 -28,-38 -22,-41 C -28,-32 -29,-20 -29,-10 L -28,6 C -27,18 -21,28 -15,34 C -23,30 -30,20 -32,6 Z" fill="{s["l"]}"/>'
                 f'<path d="M 2,3 L 6.5,15 L 1,17 Z" fill="{s["s"]}"/>'
                 f'<path d="M -12,38 C -6,42 6,42 12,38 L 14,46 L -14,46 Z" fill="{s["s"]}"/>')
    elif view == '34':
        d = FACE34[shape]
        shade = (f'<path d="M 20,-36 C 30,-28 33,-14 31,2 C 29,22 16,36 5,40 C 14,30 20,18 21,2 C 22,-12 22,-24 20,-36 Z" fill="{s["s"]}"/>'
                 f'<path d="M -33,-12 C -33,-30 -27,-38 -21,-41 C -27,-32 -28,-20 -28,-10 L -27,6 C -25,18 -18,28 -10,35 C -20,30 -28,20 -31,6 Z" fill="{s["l"]}"/>'
                 f'<path d="M 9,1 L 15,15 L 8,16.5 Z" fill="{s["s"]}"/>'
                 f'<path d="M 9,1 L 14,4 L 17,13 L 15,15 Z" fill="{s["ss"]}" opacity=".5"/>')
    else:
        d = FACESIDE[shape]
        shade = (f'<path d="M -34,-20 C -30,4 -20,20 -6,28 L -14,40 L -40,40 Z" fill="{s["s"]}"/>'
                 f'<path d="M 22,-30 C 30,-20 31,-10 30,-6 L 26,-6 C 27,-14 25,-22 22,-30 Z" fill="{s["l"]}"/>'
                 f'<path d="M 12,18 C 18,26 24,30 28,30 L 26,36 C 20,38 12,34 8,28 Z" fill="{s["s"]}" opacity=".7"/>')
    return (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{s["b"]}"/>'
            f'<g clip-path="url(#{cid})">{shade}</g>')

# ---------------------------------------------------------------- eyes
def _eye_shape(t=6.5, b=2.3):
    # left eye (viewer left): outer corner -21, inner -5
    return f"M -21,-3 C -17,-{t} -9,-{t} -5,-1.5 C -9,{b-1.5} -17,{b-1.5} -21,-3 Z"

def eye_left(c, ex, light=True, scale=1.0, cx=None):
    """one eye in viewer-left coordinates; ex: expression key"""
    s = c['skin']; ink = c.get('lid', '#17151d'); iris = c.get('iris', '#3a241c')
    white = '#fbf6f0' if light else '#efe4d9'
    st = ex.get('eye', 'open')
    px, py = ex.get('look', (0, 0))
    out = ''
    if st in ('happy',):
        return f'<path d="M -21,-1 Q -13,-9 -5,-1" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
    if st == 'closed':
        return f'<path d="M -21,-2 Q -13,1.5 -5,-2" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    if st == 'tight':
        return f'<path d="M -21,-4 L -13,-1 L -5,-3" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    t, b, r = 6.5, 2.3, 4.2
    if st == 'wide': t, b, r = 9.5, 5, 2.8
    if st == 'squint': t, b, r = 3.5, 1.6, 4.0
    if c.get('eyeshape') == 'big': t, b, r = t + 1.5, b + 0.8, r + 0.5
    d = _eye_shape(t, b)
    cid = uid('ec')
    out += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{white}"/>'
    out += (f'<g clip-path="url(#{cid})"><circle cx="{-13+px}" cy="{-1.4+py}" r="{r}" fill="{iris}"/>'
            f'<circle cx="{-13+px}" cy="{-1.4+py}" r="{r*0.5:.2f}" fill="#120c0c"/>'
            f'<circle cx="{-14.4+px}" cy="{-2.9+py}" r="{1.2 if st!="wide" else 0.9}" fill="#fff"/></g>')
    # half lid (tired / dry / proud)
    lid = ex.get('lid', 0)  # 0..1 how far the lid drops
    if lid:
        y = -t + (t + 1) * lid
        out += f'<g clip-path="url(#{cid})"><rect x="-23" y="-12" width="20" height="{12+y:.2f}" fill="{s["s"]}"/></g>'
        out += f'<path d="M -22,{y-0.5:.2f} C -17,{y-2:.2f} -9,{y-2:.2f} -4,{y+0.5:.2f}" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    else:
        out += f'<path d="M -22.5,-3 C -17,-{t+1.5} -9,-{t+1.5} -4,-1.8 L -5,-1 C -9,-{t-1.1} -17,-{t-1.1} -21,-2 Z" fill="{ink}"/>'
    if c.get('crease'):
        out += f'<path d="M -20,-{t+0.8} C -16,-{t+4} -9,-{t+4} -6,-{t+1.2}" fill="none" stroke="{s["ss"]}" stroke-width="1.1"/>'
    if c.get('lashes'):
        out += f'<path d="M -20.5,-2 L -25.5,-5.5 L -24,-2.5 L -26,-2 L -21.5,0.3 Z" fill="{ink}"/>'
    out += f'<path d="M -19,{b-0.6:.2f} C -15,{b+1.4:.2f} -10,{b+1.6:.2f} -6,{b-0.3:.2f}" fill="none" stroke="{s["ss"]}" stroke-width="0.9"/>'
    if ex.get('bags'):
        out += (f'<path d="M -21,{b+1:.1f} C -16,{b+5.5:.1f} -9,{b+5.5:.1f} -5,{b+1.5:.1f} C -9,{b+3.4:.1f} -16,{b+3.4:.1f} -21,{b+1:.1f} Z" fill="#9c6f7a" opacity=".55"/>')
    if c.get('wrinkles'):
        out += f'<path d="M -23,-1 L -27,-3 M -23,1.5 L -27,2.5" stroke="{s["ss"]}" stroke-width="0.9" stroke-linecap="round"/>'
    return out

def brow_left(c, ex):
    ink = c.get('brow', '#17151d'); th = c.get('browth', 3.0)
    yi, yo = ex.get('brow', (0, 0))  # inner / outer offsets (negative = up)
    xi, xo = -6, -22
    bi, bo = -11.5 + yi, -12.0 + yo
    return f'<path d="M {xo},{bo} C {xo+5},{bo-1.5} {xi-5},{bi-1.2} {xi},{bi} L {xi},{bi+th} C {xi-5},{bi+th-1.2} {xo+5},{bo+th-1.2} {xo+1},{bo+th*0.8} Z" fill="{ink}"/>'

def eyes_front(c, ex):
    exL = dict(ex); exR = dict(ex)
    if 'browR' in ex: exR['brow'] = ex['browR']
    if 'look' in ex:
        lx, ly = ex['look']; exR['look'] = (-lx, ly)
    L = eye_left(c, exL, True) + brow_left(c, exL)
    R = eye_left(c, exR, False) + brow_left(c, exR)
    return L + mir(R)

def eyes_34(c, ex):
    # near eye (viewer left) full size shifted right; far eye compressed
    exR = dict(ex)
    if 'browR' in ex: exR['brow'] = ex['browR']
    if 'look' in ex: exR['look'] = (-ex['look'][0], ex['look'][1])
    near = f'<g transform="translate(5,0)">{eye_left(c, ex, True)}{brow_left(c, ex)}</g>'
    far = f'<g transform="translate(19,0) scale(-0.62,1) translate(-13,0)"><g transform="translate(13,0)"></g>{eye_left(c, exR, False)}{brow_left(c, exR)}</g>'
    far = f'<g transform="translate(9.5,0) scale(-0.62,1)">{eye_left(c, exR, False)}{brow_left(c, exR)}</g>'
    return near + far

def eye_side(c, ex):
    s = c['skin']; ink = c.get('lid', '#17151d'); iris = c.get('iris', '#3a241c')
    st = ex.get('eye', 'open')
    out = ''
    if st == 'happy':
        out = f'<path d="M 15,-2 Q 20,-7 26,-3" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    else:
        cid = uid('es')
        d = "M 15,-3 C 18,-7 24,-7 27,-2 C 24,0 19,0 15,-3 Z"
        out += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="#f6efe6"/>'
        out += f'<g clip-path="url(#{cid})"><ellipse cx="23" cy="-2.6" rx="2.6" ry="3.6" fill="{iris}"/><circle cx="22.6" cy="-3.6" r=".9" fill="#fff"/></g>'
        out += f'<path d="M 14,-3 C 18,-8.5 24,-8.5 28,-2.5 L 27,-2 C 24,-6.5 18,-6.5 15,-2.4 Z" fill="{ink}"/>'
        if c.get('lashes'): out += f'<path d="M 27,-3 L 31,-5.5 L 28,-1.5 Z" fill="{ink}"/>'
        if c.get('crease'): out += f'<path d="M 16,-7 C 19,-10 24,-10 26,-7.5" fill="none" stroke="{s["ss"]}" stroke-width="1"/>'
        if c.get('wrinkles'): out += f'<path d="M 12,-1 L 9,-3 M 12,2 L 9,3" stroke="{s["ss"]}" stroke-width="0.9"/>'
    th = c.get('browth', 3.0); ib = c.get('brow', '#17151d')
    out += f'<path d="M 13,-12 C 18,-14 24,-14 29,-12 L 29,{-12+th*0.8:.1f} C 24,{-14+th:.1f} 18,{-14+th:.1f} 13,{-12+th:.1f} Z" fill="{ib}"/>'
    return out

# ---------------------------------------------------------------- mouths
def mouth(c, ex, view='front'):
    lip = c.get('lip', '#a05a50'); s = c['skin']
    m = ex.get('mouth', 'smile')
    cx = {'front': 0, '34': 8, 'side': 27}[view]
    k = 0.75 if view == '34' else 1.0
    def P(d):
        return f'<g transform="translate({cx},0) scale({k},1)">{d}</g>'
    if view == 'side':
        if m in ('grin', 'open', 'o'):
            return f'<path d="M 22,23 L 30,22 L 29,28 C 26,28 23,27 22,23 Z" fill="#5a2a2c"/><path d="M 23,23 L 29.5,22.5 L 29.4,24 L 23.5,24.4 Z" fill="#f3ede4"/>'
        return f'<path d="M 23,24 Q 27,25 30,23" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/><path d="M 26,27.5 L 29,27" stroke="{s["s"]}" stroke-width="1.3" stroke-linecap="round"/>'
    low = f'<path d="M -3.5,27.4 Q 0,28.8 3.5,27.4" fill="none" stroke="{s["s"]}" stroke-width="1.4" stroke-linecap="round"/>'
    if m == 'neutral':
        return P(f'<path d="M -6,23.5 Q 0,24.6 6,23.5" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/>' + low)
    if m == 'smile':
        return P(f'<path d="M -7,22 Q 0,26.5 7,22" fill="none" stroke="{lip}" stroke-width="1.9" stroke-linecap="round"/>' + low)
    if m == 'smirk':
        return P(f'<path d="M -6,24.4 Q 1,25.6 7.5,21.4" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/>' + low)
    if m == 'proud':
        return P(f'<path d="M -9,21.5 Q 0,27.5 9,20.5" fill="none" stroke="{lip}" stroke-width="2" stroke-linecap="round"/><path d="M 9,20.5 L 10.5,19.4" stroke="{s["ss"]}" stroke-width="1.2" stroke-linecap="round"/>' + low)
    if m == 'grin':
        return P(f'<path d="M -10,20 Q 0,21.5 10,20 C 9,29 4,32 0,32 C -4,32 -9,29 -10,20 Z" fill="#5a2a2c"/>'
                 f'<path d="M -9.4,20.6 Q 0,22 9.4,20.6 L 8.8,23.4 Q 0,24.6 -8.8,23.4 Z" fill="#f6f0e8"/>'
                 f'<path d="M -5,29.6 Q 0,27 5,29.6 Q 0,31.6 -5,29.6 Z" fill="#c8676a"/>')
    if m == 'o':
        return P(f'<ellipse cx="0" cy="26" rx="5" ry="6.5" fill="#5a2a2c"/><path d="M -3.5,30.5 Q 0,28.5 3.5,30.5 Q 0,32.4 -3.5,30.5 Z" fill="#c8676a"/>')
    if m == 'dry':
        return P(f'<path d="M -11,23 Q 0,24.5 11,23" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/>'
                 f'<path d="M -11,23 L -12.5,21 M 11,23 L 12.5,21" stroke="{lip}" stroke-width="1.5" stroke-linecap="round"/>'
                 f'<path d="M -13.5,24 Q -14.5,22 -13.5,20 M 13.5,24 Q 14.5,22 13.5,20" fill="none" stroke="{s["ss"]}" stroke-width="1"/>')
    if m == 'wavy':
        return P(f'<path d="M -6,24 Q -3,22 0,24 Q 3,26 6,23.5" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/>' + low)
    if m == 'flat':
        return P(f'<path d="M -6,25 Q 0,23.6 6,25" fill="none" stroke="{lip}" stroke-width="1.8" stroke-linecap="round"/>' + low)
    if m == 'grimace':
        return P(f'<path d="M -10,21.5 L 10,21.5 L 9,27.5 L -9,27.5 Z" fill="#f3ede4"/><path d="M -10,24.5 L 10,24.5 M -5,21.5 L -5,27.5 M 0,21.5 L 0,27.5 M 5,21.5 L 5,27.5" stroke="#cdbfb2" stroke-width=".9"/>'
                 f'<path d="M -10,21.5 L 10,21.5 L 9,27.5 L -9,27.5 Z" fill="none" stroke="{lip}" stroke-width="1.6" stroke-linejoin="round"/>')
    if m == 'pressed':
        return P(f'<path d="M -7,24 L 7,24" stroke="{lip}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M -7,24 L -9,25.5 M 7,24 L 9,25.5" stroke="{lip}" stroke-width="1.4" stroke-linecap="round"/>'
                 f'<ellipse cx="-14" cy="20" rx="5" ry="4" fill="{s["l"]}" opacity=".7"/><ellipse cx="14" cy="20" rx="5" ry="4" fill="{s["l"]}" opacity=".35"/>')
    if m == 'talk':
        return P(f'<path d="M -8,21 Q 0,22.5 8,21 C 7,27 3,29 0,29 C -3,29 -7,27 -8,21 Z" fill="#5a2a2c"/><path d="M -7.4,21.6 Q 0,23 7.4,21.6 L 7,23.2 Q 0,24.2 -7,23.2 Z" fill="#f6f0e8"/>')
    return ''

def blush(c, view, strong=False):
    col = c.get('blushc', '#e08a78'); o = c.get('blusho', .32) * (1.6 if strong else 1)
    if view == 'front':
        return f'<ellipse cx="-18" cy="12" rx="6" ry="3" fill="{col}" opacity="{o:.2f}"/><ellipse cx="18" cy="12" rx="6" ry="3" fill="{col}" opacity="{o:.2f}"/>'
    if view == '34':
        return f'<ellipse cx="-12" cy="12" rx="6" ry="3" fill="{col}" opacity="{o:.2f}"/><ellipse cx="23" cy="12" rx="3.6" ry="2.8" fill="{col}" opacity="{o:.2f}"/>'
    return f'<ellipse cx="14" cy="12" rx="5.5" ry="3" fill="{col}" opacity="{o:.2f}"/>'

def head(c, view='front', ex=None):
    ex = dict(c.get('default', {}), **(ex or {}))
    out = neck(c, view)
    out += c['hair'].get(view + '_back', '')
    if view == 'side':
        out += face_base(c, view) + ear_side(c)
    else:
        out += ears(c, view) + face_base(c, view)
    out += c.get('face_extra', {}).get(view, '')
    if view == 'front': out += eyes_front(c, ex)
    elif view == '34': out += eyes_34(c, ex)
    else: out += eye_side(c, ex)
    out += blush(c, view, ex.get('blush'))
    out += mouth(c, ex, view)
    out += ex.get('extra_' + view, '')
    out += c['hair'].get(view, '')
    out += c.get('acc', {}).get(view, '')
    return out

# ---------------------------------------------------------------- bodies
def T(c, k):  # tone triple
    return c[k]['b'], c[k]['l'], c[k]['s']

def hand(x, skin, side=1, y=234, open_=False):
    b, l, s = skin['b'], skin['l'], skin['s']
    col = b if side < 0 else s
    if side < 0:
        return (f'<path d="M {x-7},{y} L {x+7},{y} C {x+8},{y+14} {x+6},{y+28} {x},{y+30} C {x-6},{y+30} {x-9},{y+16} {x-7},{y} Z" fill="{b}"/>'
                f'<path d="M {x+6},{y+4} C {x+10},{y+8} {x+10},{y+14} {x+7},{y+17} L {x+5},{y+12} Z" fill="{s}"/>')
    return (f'<path d="M {x+7},{y} L {x-7},{y} C {x-8},{y+14} {x-6},{y+28} {x},{y+30} C {x+6},{y+30} {x+9},{y+16} {x+7},{y} Z" fill="{s}"/>'
            f'<path d="M {x-6},{y+4} C {x-10},{y+8} {x-10},{y+14} {x-7},{y+17} L {x-5},{y+12} Z" fill="{skin["ss"]}"/>')

def shoe_front(kind, cols, x, side):
    b, l, s = cols[:3]
    if kind == 'sneaker':
        return (f'<path d="M {x-17},474 L {x+15},474 C {x+20},480 {x+20},490 {x+17},495 L {x-19},495 C {x-22},488 {x-21},479 {x-17},474 Z" fill="{b if side<0 else s}"/>'
                f'<rect x="{x-20}" y="489" width="40" height="7" rx="2" fill="#cfcbc4"/>'
                f'<path d="M {x-8},478 L {x+6},478 M {x-8},482 L {x+6},482" stroke="#b9b4ab" stroke-width="1.2"/>')
    if kind == 'boot':
        return (f'<path d="M {x-15},452 L {x+15},452 L {x+16},480 C {x+21},484 {x+21},492 {x+18},496 L {x-19},496 C {x-21},488 {x-19},482 {x-16},480 Z" fill="{b if side<0 else s}"/>'
                f'<rect x="{x-20}" y="490" width="40" height="7" rx="2" fill="#24201d"/>'
                f'<path d="M {x-15},452 L {x-7},452 L {x-8},480 L {x-16},480 Z" fill="{l}" opacity="{.8 if side<0 else .3}"/>')
    if kind == 'sandal':
        return (f'<rect x="{x-7}" y="470" width="14" height="14" fill="{cols[3] if len(cols)>3 else "#d39b70"}"/>'
                f'<path d="M {x-17},484 L {x+17},484 C {x+19},490 {x+17},495 {x+13},496 L {x-15},496 C {x-19},495 {x-19},488 {x-17},484 Z" fill="{s}"/>'
                f'<path d="M {x-15},482 L {x+15},482 L {x+14},488 L {x-14},488 Z" fill="{b}"/>')
    if kind == 'loafer':
        return (f'<path d="M {x-14},478 L {x+14},478 C {x+18},484 {x+17},492 {x+14},494 L {x-15},494 C {x-18},490 {x-18},482 {x-14},478 Z" fill="{b if side<0 else s}"/>'
                f'<rect x="{x-13}" y="492" width="26" height="4" rx="1" fill="#5a4636"/>'
                f'<rect x="{x+6 if side>0 else x-10}" y="494" width="5" height="3" fill="#5a4636"/>')
    return ''


def skirt(c, view):
    """ankle-length wrap skirt (pha thung): one tube, no crotch gap"""
    pb, pl, ps = T(c, 'pants'); sk = c['skin']; raw = c.get('skirt_pat', '')
    D = {'front': "M -40,226 L 40,226 C 46,300 46,400 43,466 L -43,466 C -46,400 -46,300 -40,226 Z",
         'side': "M -22,226 L 22,226 C 28,300 28,400 24,466 L -20,466 C -24,400 -26,300 -22,226 Z",
         '34': "M -38,226 L 34,226 C 40,300 40,400 36,466 L -40,466 C -43,400 -43,300 -38,226 Z"}[view]
    cid = uid('sk')
    pat = f'<clipPath id="{cid}"><path d="{D}"/></clipPath><g clip-path="url(#{cid})">{raw}</g>' if raw else ''
    if view == 'front':
        d = "M -40,226 L 40,226 C 46,300 46,400 43,466 L -43,466 C -46,400 -46,300 -40,226 Z"
        return (f'<rect x="-20" y="440" width="11" height="36" fill="{sk["b"]}"/><rect x="9" y="440" width="11" height="36" fill="{sk["s"]}"/>'
                f'<path d="{d}" fill="{pb}"/>{pat}'
                f'<path d="M -40,226 L -26,226 C -30,300 -30,400 -30,466 L -43,466 C -46,400 -46,300 -40,226 Z" fill="{pl}" opacity=".85"/>'
                f'<path d="M 24,226 L 40,226 C 46,300 46,400 43,466 L 28,466 C 30,400 30,300 24,226 Z" fill="{ps}" opacity=".9"/>'
                f'<path d="M 6,232 C 10,300 12,400 10,466" fill="none" stroke="{ps}" stroke-width="2"/>')
    if view == 'side':
        d = "M -22,226 L 22,226 C 28,300 28,400 24,466 L -20,466 C -24,400 -26,300 -22,226 Z"
        return (f'<rect x="-2" y="440" width="15" height="40" fill="{sk["b"]}"/><path d="{d}" fill="{pb}"/>{pat}'
                f'<path d="M -22,226 L -12,226 C -14,300 -14,400 -10,466 L -20,466 C -24,400 -26,300 -22,226 Z" fill="{pl}" opacity=".85"/>'
                f'<path d="M 14,226 L 22,226 C 28,300 28,400 24,466 L 16,466 C 18,400 18,300 14,226 Z" fill="{ps}"/>')
    d = "M -38,226 L 34,226 C 40,300 40,400 36,466 L -40,466 C -43,400 -43,300 -38,226 Z"
    return (f'<rect x="-24" y="440" width="11" height="36" fill="{sk["b"]}"/><rect x="14" y="440" width="10" height="34" fill="{sk["s"]}"/>'
            f'<path d="{d}" fill="{pb}"/>{pat}'
            f'<path d="M -38,226 L -24,226 C -28,300 -28,400 -27,466 L -40,466 C -43,400 -43,300 -38,226 Z" fill="{pl}" opacity=".85"/>'
            f'<path d="M 20,226 L 34,226 C 40,300 40,400 36,466 L 24,466 C 26,400 26,300 20,226 Z" fill="{ps}" opacity=".9"/>')

def body_front(c):
    sb, sl, ss = T(c, 'shirt'); pb, pl, ps = T(c, 'pants')
    sk = c['skin']; sw = c.get('sw', 47); cw = c.get('cw', 42); bl = c.get('belly', 0)
    hem = c.get('hem', 234); sleeve = c.get('sleeve', 'short')
    ax = cw + 6 + bl * 0.55  # arm centre offset
    out = ''
    # legs
    legend = 462
    if c.get('pantslen') == 'shorts':
        legend = 336
    hw = cw + 1 + bl * 0.3
    out += (f'<path d="M -{hw},228 L {hw},228 L {hw+3},300 L {hw-5 if legend==462 else hw+2},{legend} L 9,{legend} L 2,292 L -2,292 L -9,{legend} L -{hw-5 if legend==462 else hw+2},{legend} L -{hw+3},300 Z" fill="{pb}"/>'
            f'<path d="M -{hw},228 L -{hw-17},228 L -{hw-13},300 L -{hw-15},{legend} L -{hw-5 if legend==462 else hw+2},{legend} L -{hw+3},300 Z" fill="{pl}"/>'
            f'<path d="M {hw-19},236 L {hw},228 L {hw+3},300 L {hw-5 if legend==462 else hw+2},{legend} L {hw-15},{legend} C {hw-13},380 {hw-15},300 {hw-19},236 Z" fill="{ps}"/>'
            f'<path d="M -2,292 L 2,292 L 6,340 L -6,340 Z" fill="{ps}"/>')
    if legend == 336:
        out += (f'<path d="M -34,{legend} L -12,{legend} L -14,472 L -30,472 Z" fill="{sk["b"]}"/><path d="M -34,{legend} L -28,{legend} L -27,472 L -30,472 Z" fill="{sk["l"]}"/>'
                f'<path d="M 12,{legend} L 34,{legend} L 30,472 L 14,472 Z" fill="{sk["s"]}"/><path d="M 28,{legend} L 34,{legend} L 30,472 L 26,472 Z" fill="{sk["ss"]}"/>')
        out += f'<path d="M -{hw+2},{legend-6} L -9,{legend-6} L -9,{legend} L -{hw+2},{legend} Z M 9,{legend-6} L {hw+2},{legend-6} L {hw+2},{legend} L 9,{legend} Z" fill="{ps}" opacity=".6"/>'
    else:
        out += f'<rect x="-{hw-4}" y="460" width="{hw-13}" height="12" rx="2" fill="{pb}"/><rect x="9" y="460" width="{hw-13}" height="12" rx="2" fill="{ps}"/>'
    if c.get('pantslen') == 'skirt': out = skirt(c, 'front')
    shoe = c.get('shoe', 'sneaker'); shc = T(c, 'shoes') + (sk['b'],)
    out += shoe_front(shoe, shc, -22, -1) + shoe_front(shoe, shc, 22, 1)
    out += c.get('legs_extra', '')
    # arms
    _a0 = len(out)
    armcol_l = sk['b'] if sleeve == 'short' else sb
    armcol_r = sk['s'] if sleeve == 'short' else ss
    out += (f'<path d="M -{ax+7},112 L -{ax-7},116 L -{ax-6},170 L -{ax-7},236 L -{ax+7},236 L -{ax+9},170 Z" fill="{armcol_l}"/>'
            f'<path d="M -{ax+7},112 L -{ax+3},113 L -{ax+3},236 L -{ax+7},236 L -{ax+9},170 Z" fill="{sk["l"] if sleeve=="short" else sl}"/>'
            f'<path d="M {ax+7},112 L {ax-7},116 L {ax-6},170 L {ax-7},236 L {ax+7},236 L {ax+9},170 Z" fill="{armcol_r}"/>'
            f'<path d="M {ax+7},112 L {ax+2},113 L {ax+2},236 L {ax+7},236 L {ax+9},170 Z" fill="{sk["ss"] if sleeve=="short" else ps if False else ss}" opacity=".8"/>')
    if sleeve in ('rolled', 'three'):
        cy = 176 if sleeve == 'rolled' else 196
        out += (f'<path d="M -{ax+8},{cy} L -{ax-7},{cy} L -{ax-7},236 L -{ax+7},236 Z" fill="{sk["b"]}"/><path d="M -{ax+8},{cy} L -{ax+3},{cy} L -{ax+3},236 L -{ax+7},236 Z" fill="{sk["l"]}"/>'
                f'<path d="M {ax+8},{cy} L {ax-7},{cy} L {ax-7},236 L {ax+7},236 Z" fill="{sk["s"]}"/>'
                f'<rect x="-{ax+9}" y="{cy-8}" width="18" height="10" rx="2" fill="{sl}"/><rect x="{ax-9}" y="{cy-8}" width="18" height="10" rx="2" fill="{ss}"/>')
    elif sleeve == 'long':
        out += f'<rect x="-{ax+8}" y="224" width="16" height="10" rx="2" fill="{sl}"/><rect x="{ax-8}" y="224" width="16" height="10" rx="2" fill="{ss}"/>'
    out += hand(-ax, sk, -1) + hand(ax, sk, 1)
    hide = c.get('hide_arm')  # 'L' = viewer-left arm, 'R' = viewer-right, 'LR' = both (pose drawn by the scene)
    if hide:
        x0 = -(cw - 6) if 'L' in hide else -400
        x1 = (cw - 6) if 'R' in hide else 400
        cid = uid('ha')
        out = out[:_a0] + f'<clipPath id="{cid}"><rect x="{x0}" y="0" width="{x1-x0}" height="600"/></clipPath><g clip-path="url(#{cid})">' + out[_a0:] + '</g>'
    # torso
    b = bl
    torso = (f"M -12,49 L 12,49 C 28,51 42,56 {sw},66 L {sw+10},116 L {cw-2},122 C {cw+b},160 {cw+b},200 {cw},{hem} "
             f"L -{cw},{hem} C -{cw+b},200 -{cw+b},160 -{cw-2},122 L -{sw+10},116 L -{sw},66 C -42,56 -28,51 -12,49 Z")
    if sleeve != 'short':
        torso = (f"M -12,49 L 12,49 C 28,51 42,56 {sw},66 C {sw+4},80 {cw+2},100 {cw-2},122 C {cw+b},160 {cw+b},200 {cw},{hem} "
                 f"L -{cw},{hem} C -{cw+b},200 -{cw+b},160 -{cw-2},122 C -{cw+2},100 -{sw+4},80 -{sw},66 C -42,56 -28,51 -12,49 Z")
        # shoulder caps over the arms
        out_caps = (f'<path d="M -{sw},66 C -{sw+6},72 -{ax+8},92 -{ax+7},114 L -{ax-6},116 C -{ax-6},98 -{sw-4},80 -{sw-6},70 Z" fill="{sl}"/>'
                    f'<path d="M {sw},66 C {sw+6},72 {ax+8},92 {ax+7},114 L {ax-6},116 C {ax-6},98 {sw-4},80 {sw-6},70 Z" fill="{ss}"/>')
    else:
        out_caps = ''
    out += f'<path d="{torso}" fill="{sb}"/>'
    out += (f'<path d="M -{sw},66 C -42,56 -28,51 -18,50 C -26,72 -30,110 -{cw-14},{hem} L -{cw},{hem} C -{cw+b},200 -{cw+b},160 -{cw-2},122 L -{sw+10 if sleeve=="short" else cw},{116 if sleeve=="short" else 110} Z" fill="{sl}"/>'
            f'<path d="M 20,50 C 32,53 43,58 {sw},66 L {sw+10 if sleeve=="short" else cw},{116 if sleeve=="short" else 110} L {cw-2},122 C {cw+b},160 {cw+b},200 {cw},{hem} L {cw-16},{hem} C {cw-14},180 {cw-14},100 20,50 Z" fill="{ss}"/>')
    out += out_caps
    if b:
        out += f'<path d="M -{cw-6},{hem-36} C -10,{hem-26} 10,{hem-26} {cw-6},{hem-36} L {cw},{hem} L -{cw},{hem} Z" fill="{ss}" opacity=".35"/>'
    out += c.get('torso_extra', '')
    return out

def body_side(c):
    sb, sl, ss = T(c, 'shirt'); pb, pl, ps = T(c, 'pants'); sk = c['skin']
    bl = c.get('belly', 0); f = 24 + bl * 0.7; hem = c.get('hem', 234); sleeve = c.get('sleeve', 'short')
    shoe = c.get('shoe', 'sneaker'); hb, hl, hs = T(c, 'shoes')
    out = ''
    legend = 336 if c.get('pantslen') == 'shorts' else 462
    # far leg (behind, darker)
    out += f'<path d="M -16,228 L 18,228 L 22,300 L 20,{legend} L 0,{legend} L -6,300 Z" fill="{ps}" transform="translate(-6,0)"/>'
    if legend == 336:
        out += f'<path d="M -6,336 L 12,336 L 10,472 L -4,472 Z" fill="{sk["s"]}"/>'
        out += f'<path d="M 2,336 L 18,336 L 16,472 L 4,472 Z" fill="{sk["b"]}"/><path d="M 2,336 L 7,336 L 6,472 L 4,472 Z" fill="{sk["l"]}"/>'
    # near leg
    out += (f'<path d="M -20,228 L 22,228 L 24,300 L 18,{legend} L -4,{legend} L -12,300 Z" fill="{pb}"/>'
            f'<path d="M -20,228 L -8,228 L -2,300 L 2,{legend} L -4,{legend} L -12,300 Z" fill="{pl}"/>'
            f'<path d="M 14,232 L 22,228 L 24,300 L 18,{legend} L 12,{legend} C 14,380 16,300 14,232 Z" fill="{ps}"/>')
    if c.get('pantslen') == 'skirt': out = skirt(c, 'side'); legend = 0
    # shoe pointing right
    if shoe == 'boot':
        out += (f'<path d="M -6,450 L 18,450 L 20,474 C 32,476 40,482 40,490 L 40,497 L -8,497 L -8,476 Z" fill="{hb}"/>'
                f'<rect x="-9" y="490" width="50" height="7" rx="2" fill="#24201d"/><path d="M -6,450 L 2,450 L 0,490 L -8,490 Z" fill="{hl}" opacity=".7"/>')
    elif shoe == 'sandal':
        out += (f'<rect x="-2" y="462" width="16" height="22" fill="{sk["b"]}"/><path d="M -2,476 C 14,474 30,478 38,488 L 38,492 L -4,492 Z" fill="{sk["b"]}"/>'
                f'<rect x="-6" y="490" width="46" height="6" rx="2" fill="{hs}"/><path d="M 6,476 L 24,482 L 22,488 L 6,486 Z" fill="{hb}"/>')
    elif shoe == 'loafer':
        out += (f'<rect x="-2" y="460" width="15" height="18" fill="{sk["b"]}"/><path d="M -4,476 C 10,474 28,478 34,488 L 34,493 L -4,493 Z" fill="{hb}"/>'
                f'<rect x="-6" y="491" width="42" height="4" rx="1" fill="#5a4636"/><rect x="-6" y="491" width="8" height="6" fill="#5a4636"/>')
    else:
        out += (f'<path d="M -6,470 L 16,470 C 26,472 36,478 39,486 L 39,496 L -8,496 L -8,480 Z" fill="{hb}"/>'
                f'<rect x="-9" y="489" width="50" height="7" rx="2" fill="#cfcbc4"/><path d="M 8,476 L 22,480 M 8,481 L 24,484" stroke="#b9b4ab" stroke-width="1.2"/>')
    if legend == 462:
        out += f'<rect x="-5" y="458" width="24" height="12" rx="2" fill="{pb}"/>'
    out += c.get('legs_extra_side', '')
    # torso
    back = -22 - bl * 0.15
    torso = (f"M -8,50 L 10,50 C 20,54 25,62 {f},80 C {f+2},120 {f+bl*0.6},170 {f-2+bl*0.4},{hem} L {back+2},{hem} "
             f"C {back},180 {back-2},120 {back},80 C {back+2},62 -14,52 -8,50 Z")
    out += f'<path d="{torso}" fill="{sb}"/>'
    out += f'<path d="M -8,50 C -14,52 {back+2},62 {back},80 C {back-2},120 {back},180 {back+2},{hem} L {back+12},{hem} C {back+8},180 {back+8},110 {back+12},70 Z" fill="{sl}"/>'
    out += f'<path d="M {f-6},70 C {f},76 {f+2},90 {f+2},120 C {f+bl*0.6},170 {f+bl*0.6},200 {f-2+bl*0.4},{hem} L {f-10},{hem} C {f-6},180 {f-6},110 {f-6},70 Z" fill="{ss}"/>'
    out += c.get('torso_extra_side', '')
    # near arm hanging, slightly forward
    ac = sk['b'] if sleeve == 'short' else sb
    out += f'<path d="M -10,64 C -2,58 10,58 14,66 L 12,170 L 10,236 L -6,236 L -8,170 Z" fill="{ac}"/>'
    out += f'<path d="M -10,64 C -6,62 -4,62 -2,62 L -2,236 L -6,236 L -8,170 Z" fill="{sk["l"] if sleeve=="short" else sl}"/>'
    if sleeve == 'short':
        out += f'<path d="M -14,62 C -4,54 14,56 18,68 L 18,116 L -12,116 Z" fill="{sb}"/><path d="M -14,62 C -10,58 -6,57 -2,56 L -4,116 L -12,116 Z" fill="{sl}"/>'
    elif sleeve in ('rolled', 'three'):
        cy = 176 if sleeve == 'rolled' else 196
        out += f'<path d="M -9,{cy} L 11,{cy} L 10,236 L -6,236 Z" fill="{sk["b"]}"/><rect x="-10" y="{cy-8}" width="22" height="10" rx="2" fill="{sl}"/>'
    else:
        out += f'<rect x="-8" y="224" width="20" height="10" rx="2" fill="{sl}"/>'
    out += (f'<path d="M -6,234 L 10,234 C 13,248 10,262 3,264 C -4,264 -8,250 -6,234 Z" fill="{sk["b"]}"/>'
            f'<path d="M 8,238 C 12,244 11,252 7,255 L 6,246 Z" fill="{sk["s"]}"/>')
    out += c.get('arm_extra_side', '')
    return out

def body_34(c):
    sb, sl, ss = T(c, 'shirt'); pb, pl, ps = T(c, 'pants'); sk = c['skin']
    bl = c.get('belly', 0); hem = c.get('hem', 234); sleeve = c.get('sleeve', 'short')
    shoe = c.get('shoe', 'sneaker'); hb, hl, hs = T(c, 'shoes')
    out = ''
    legend = 336 if c.get('pantslen') == 'shorts' else 462
    # far leg
    out += f'<path d="M 2,228 L 34,228 L 37,300 L 31,{legend} L 10,{legend} L 4,300 Z" fill="{ps}"/>'
    # near leg
    out += (f'<path d="M -38,228 L 4,228 L 1,300 L -6,{legend} L -32,{legend} L -40,300 Z" fill="{pb}"/>'
            f'<path d="M -38,228 L -24,228 L -26,300 L -24,{legend} L -32,{legend} L -40,300 Z" fill="{pl}"/>')
    if legend == 336:
        out += (f'<path d="M 12,336 L 30,336 L 27,470 L 14,470 Z" fill="{sk["s"]}"/>'
                f'<path d="M -32,336 L -8,336 L -10,472 L -27,472 Z" fill="{sk["b"]}"/><path d="M -32,336 L -26,336 L -25,472 L -27,472 Z" fill="{sk["l"]}"/>')
    else:
        out += f'<rect x="-31" y="458" width="24" height="12" rx="2" fill="{pb}"/><rect x="11" y="458" width="19" height="12" rx="2" fill="{ps}"/>'
    if c.get('pantslen') == 'skirt': out = skirt(c, '34')
    shc = (hb, hl, hs, sk['b'])
    out += f'<g transform="translate(-19,0)">{shoe_front(shoe, shc, 0, -1)}</g>'
    out += f'<g transform="translate(24,-4) scale(.86,1)">{shoe_front(shoe, shc, 0, 1)}</g>'
    out += c.get('legs_extra_34', '')
    # far arm (behind torso)
    farc = sk['s'] if sleeve == 'short' else ss
    out += f'<path d="M 30,70 L 42,74 L 44,170 L 42,232 L 32,232 L 30,170 Z" fill="{farc}"/>'
    if sleeve in ('rolled', 'three'):
        cy = 176 if sleeve == 'rolled' else 196
        out += f'<path d="M 30,{cy} L 44,{cy} L 42,232 L 32,232 Z" fill="{sk["s"]}"/>'
    out += f'<g transform="translate(37,0) scale(.8,1)">{hand(0, sk, 1, 230)}</g>'
    # torso
    b = bl
    torso = (f"M -10,49 L 12,49 C 24,51 33,56 37,66 C 40,90 36,110 33,122 C {35+b*0.6},160 {35+b*0.6},200 33,{hem} "
             f"L -38,{hem} C -{40+b},200 -{40+b},160 -36,122 C -38,100 -46,80 -45,66 C -40,56 -26,51 -10,49 Z")
    out += f'<path d="{torso}" fill="{sb}"/>'
    out += f'<path d="M -45,66 C -40,56 -26,51 -16,50 C -24,72 -28,110 -26,{hem} L -38,{hem} C -{40+b},200 -{40+b},160 -36,122 C -38,100 -46,80 -45,66 Z" fill="{sl}"/>'
    out += f'<path d="M 20,50 C 28,53 35,58 37,66 C 40,90 36,110 33,122 C {35+b*0.6},160 {35+b*0.6},200 33,{hem} L 22,{hem} C 24,180 24,100 20,50 Z" fill="{ss}"/>'
    if b:
        out += f'<path d="M -34,{hem-38} C -10,{hem-24} 14,{hem-26} 32,{hem-38} L 33,{hem} L -38,{hem} Z" fill="{ss}" opacity=".35"/>'
    out += c.get('torso_extra_34', '')
    # near arm
    ac = sk['b'] if sleeve == 'short' else sb
    out += f'<path d="M -54,112 L -40,116 L -39,170 L -41,236 L -55,236 L -57,170 Z" fill="{ac}"/>'
    out += f'<path d="M -54,112 L -50,113 L -51,236 L -55,236 L -57,170 Z" fill="{sk["l"] if sleeve=="short" else sl}"/>'
    if sleeve == 'short':
        out += f'<path d="M -45,66 C -50,80 -56,100 -58,116 L -40,121 C -38,100 -40,80 -42,70 Z" fill="{sl}"/>'
    else:
        out += f'<path d="M -45,66 C -52,76 -57,96 -57,114 L -40,118 C -40,100 -40,80 -42,70 Z" fill="{sl}"/>'
        if sleeve in ('rolled', 'three'):
            cy = 176 if sleeve == 'rolled' else 196
            out += f'<path d="M -56,{cy} L -40,{cy} L -41,236 L -55,236 Z" fill="{sk["b"]}"/><rect x="-57" y="{cy-8}" width="18" height="10" rx="2" fill="{sl}"/>'
        else:
            out += f'<rect x="-57" y="224" width="17" height="10" rx="2" fill="{sl}"/>'
    out += hand(-48, sk, -1)
    out += c.get('arm_extra_34', '')
    return out

def figure(c, view='front', ex=None, head_only=False):
    hb = {'front': (0, 0), '34': (2, 0), 'side': (2, 0)}[view]
    hd = f'<g transform="translate({hb[0]},{hb[1]})">{head(c, view, ex)}</g>'
    if head_only:
        return hd
    bod = {'front': body_front, 'side': body_side, '34': body_34}[view](c)
    after = c.get('over', {}).get(view, '')
    collar = c.get('collar', {}).get(view, '')
    return bod + hd + collar + after
