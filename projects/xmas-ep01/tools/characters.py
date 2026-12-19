"""Phase 02 character builder — the family + clerk + Delta, drawn on Xiaoyue's approved construction.

Every human uses Xiaoyue's head system (face centre x=200, chin y=264, hair top y≈106, head unit 158),
her eye drawing, ears, cheeks, outline (#4a3128 silhouette only) and grain filter.
Xiaoyue herself is NOT redrawn: the lineup uses assets/characters/xiaoyue/xiaoyue-front.svg as approved.

Run: python3 -I tools/characters.py
Out: assets/characters/<id>/<id>-front.svg, assets/characters/lineup.svg, src/generated/characters.ts
"""
import json, pathlib, re, zlib

root = pathlib.Path(__file__).resolve().parent.parent
OUT = '#4a3128'
HEAD_TOP, CHIN = 106, 264
UNIT = CHIN - HEAD_TOP

# Look direction for front-only heads (the user chose: no 3/4 or side views).
# look: -1 = toward viewer's left, +1 = toward viewer's right. Only ears, eyes, nose and mouth move, a little.
# gaze: iris shift inside the eye (eyes-only glance). Set by the sheet builder; 0 = the approved front.
VIEW = {'look': 0.0, 'gaze': 0.0, 'expr': 'base', 'mouth': None, 'outfit': 'home', 'blink': False}
SHIFT = {'eyes': 5.0, 'nose': 6.5, 'mouth': 5.5, 'cheek': 4.0, 'ear': -3.0, 'gaze': 2.8}

def tx(markup, dx):
    return markup if not dx else f'<g transform="translate({dx:.2f} 0)">{markup}</g>'

def shift_path(d, dx):
    num = re.compile(r'[A-Za-z]|-?\d*\.?\d+')
    out, i = [], 0
    for t in num.findall(d):
        if t.isalpha():
            out.append(t); i = 0; continue
        v = float(t) + (dx if i % 2 == 0 else 0)
        out.append(f'{v:.2f}'.rstrip('0').rstrip('.')); i += 1
    return ' '.join(out)

def P(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}"{extra}></path>'

def circ(cx, cy, r):
    """Circle as cubic Béziers (fit() rescales x/y pairs, so no arc commands in paths)."""
    k = 0.5523 * r
    return (f'M{cx-r} {cy} C{cx-r} {cy-k} {cx-k} {cy-r} {cx} {cy-r} C{cx+k} {cy-r} {cx+r} {cy-k} {cx+r} {cy} '
            f'C{cx+r} {cy+k} {cx+k} {cy+r} {cx} {cy+r} C{cx-k} {cy+r} {cx-r} {cy+k} {cx-r} {cy} Z')

def mirror_d(d):
    """x -> 400 - x for a path's points."""
    num = re.compile(r'[A-Za-z]|-?\d*\.?\d+')
    out, i = [], 0
    for t in num.findall(d):
        if t.isalpha():
            out.append(t); i = 0; continue
        v = (400 - float(t)) if i % 2 == 0 else float(t)
        out.append(f'{v:.2f}'.rstrip('0').rstrip('.')); i += 1
    return ' '.join(out)

def mirror(markup):
    return f'<g transform="translate(400 0) scale(-1 1)">{markup}</g>'

# ---------------------------------------------------------------- Phase 06 motion rig: arm paths
# Every path that belongs to an arm (sleeve, cuff, hand, bare forearm, coat sleeve) is registered here by its d
# string; tag_arms() wraps those paths in <g data-arm="L|R"> (side as seen on screen) so the rig can cut the
# figure into body / arms / head without redrawing anything. The wrappers do not change how the figure looks.
ARM_D = set()

def arm_d(d):
    ARM_D.add(d)
    return d

_TAG = re.compile(r'<g\b[^>]*>|</g>|<path\b[^>]*></path>')

def tag_arms(markup, extra=()):
    keys = ARM_D | set(extra)
    out, stack, last = [], [], 0
    for m in _TAG.finditer(markup):
        tok = m.group(0)
        out.append(markup[last:m.start()]); last = m.end()
        if tok.startswith('<g'):
            stack.append('scale(-1 1)' in tok and 'translate(400 0)' in tok); out.append(tok); continue
        if tok == '</g>':
            stack and stack.pop(); out.append(tok); continue
        d = re.search(r' d="([^"]*)"', tok)
        if d and d.group(1) in keys:
            xs = [float(v) for i, v in enumerate(re.findall(r'-?\d*\.?\d+', d.group(1))) if i % 2 == 0]
            cx = sum(xs) / len(xs)
            if sum(stack) % 2:
                cx = 400 - cx
            tok = f'<g data-arm="{"L" if cx < 200 else "R"}">{tok}<!--/arm--></g>'
        out.append(tok)
    out.append(markup[last:])
    return ''.join(out)

def strip_arms(markup):
    """The figure with both arms taken out (rig body layer: what is under the arms)."""
    return re.sub(r'<g data-arm="[LR]">.*?<!--/arm--></g>', '', markup, flags=re.S)

# ---------------------------------------------------------------- head kit
def face_path(hw=56, jaw=0):
    """Xiaoyue's oval (hw=56, jaw=0). jaw>0 widens the chin for men."""
    L, R = 200 - hw, 200 + hw
    cx = 16 + jaw            # chin corner offset from centre
    return (f'M200 118 C{200+hw-20} 118 {R} 146 {R} 188 C{R} 226 {R-15+jaw/2} 252 {200+cx} 261 '
            f'C{200+cx-5.5} 263 205 264 200 264 C195 264 {200-cx+5.5} 263 {200-cx} 261 '
            f'C{L+15-jaw/2} 252 {L} 226 {L} 188 C{L} 146 {L+20} 118 200 118 Z')

def face_line(hw=56, jaw=0):
    L, R = 200 - hw, 200 + hw
    cx = 16 + jaw
    return (f'M{L} 192 C{L+1} 228 {L+16-jaw/2} 252 {200-cx} 261 C{200-cx+5.5} 263 195 264 200 264 '
            f'C205 264 {200+cx-5.5} 263 {200+cx} 261 C{R-16+jaw/2} 252 {R-1} 228 {R} 192')

def ear(hw=56):
    dx = -(hw - 56)
    return (f'M{151+dx} 198 C{135+dx} 192 {124+dx} 203 {126+dx} 215 C{128+dx} 228 {138+dx} 234 {151+dx} 230 Z',
            f'M{137+dx} 209 C{132+dx} 213 {132+dx} 221 {137+dx} 224')

EYE_SHAPE = 'M191 198 C187 186.5 170 184.5 163 194 C169 203.5 186 204.5 191 198 Z'
def eyes(pid, scale=1.15, flick=True, lid=3.4, iris='#6b4128', iris2='#4a2b1b', sparkle=True, dy=8, lidtop=0, mode='open'):
    """Xiaoyue's eye, reused. flick=False for men. lidtop>0 lowers the upper lid (sleepy/smug)."""
    g = VIEW['gaze'] * SHIFT['gaze'] / scale
    T = f'translate(-5.5 {dy}) translate(177.5 195) scale({scale}) translate(-177.5 -195)'
    if VIEW.get('blink') and mode != 'closed':
        # Phase 06 motion rig: blink frame — the upper lid comes down, a soft lash line sagging a little
        arc = (f'<path d="M162.6 196.4 Q177 201.6 191.6 197.4" fill="none" stroke="#221815" stroke-width="{lid}" stroke-linecap="round"></path>'
               + ('<path d="M164 197 L157 195.6" fill="none" stroke="#221815" stroke-width="2.4" stroke-linecap="round"></path>' if flick else ''))
        return f'<g transform="{T}">{arc}</g><g transform="translate(400 0) scale(-1 1) {T}">{arc}</g>'
    if mode == 'closed':
        # happy / shy closed eye: an upward arc on the lash line (+ the flick for women)
        arc = (f'<path d="M163 197 Q177 185 191.5 197" fill="none" stroke="#221815" stroke-width="{lid}" stroke-linecap="round"></path>'
               + ('<path d="M164.5 194 L157 191" fill="none" stroke="#221815" stroke-width="2.4" stroke-linecap="round"></path>' if flick else ''))
        return f'<g transform="{T}">{arc}</g><g transform="translate(400 0) scale(-1 1) {T}">{arc}</g>'
    ir = 0.78 if mode == 'wide' else 1.0
    if mode == 'wide':
        T = f'translate(-5.5 {dy}) translate(177.5 195) scale({scale} {scale*1.18:.3f}) translate(-177.5 -195)'
    one = (P(EYE_SHAPE, '#fbf8f3') +
           f'<g clip-path="url(#eye_{pid})"><g transform="translate(GAZE 0)"><circle cx="177.5" cy="195.5" r="{7.6*ir:.2f}" fill="{iris}"></circle>'
           f'<circle cx="177.5" cy="195.5" r="{5.3*ir:.2f}" fill="{iris2}"></circle><circle cx="177.5" cy="195.8" r="{3.4*ir:.2f}" fill="#1c130f"></circle></g>'
           + (f'<path d="M160 180 L194 180 L194 {189+lidtop} C186 {186+lidtop} 170 {186+lidtop} 160 {192+lidtop} Z" fill="SKIN"></path>' if lidtop else '') +
           '</g>'
           '<path d="M189 186.5 C182 181 170 181 165 186" fill="none" stroke="#e2b79a" stroke-width="1.2" stroke-linecap="round"></path>'
           '<path d="M164.5 196.8 C170.5 203.5 185 204.5 190 200" fill="none" stroke="#9a6a58" stroke-width="1.1" stroke-linecap="round" opacity="0.75"></path>'
           + (f'<path d="M191.8 198.4 C187 {186+lidtop} 170 {184+lidtop} 162.4 {193.6}" fill="none" stroke="#221815" stroke-width="{lid}" stroke-linecap="round"></path>')
           + ('<path d="M164 192.5 L156.5 189.5" fill="none" stroke="#221815" stroke-width="2.6" stroke-linecap="round"></path>' if flick else ''))
    hl = ''
    if sparkle:
        k = scale / 1.15
        hl = (f'<g fill="#ffffff"><circle cx="{172+3.6*k:.1f}" cy="{195+dy-3.1*k+lidtop*0.6:.1f}" r="{2.6*k:.2f}"></circle>'
              f'<circle cx="{172-3.2*k:.1f}" cy="{195+dy+4.4*k:.1f}" r="{1.25*k:.2f}" opacity="0.85"></circle>'
              f'<circle cx="{228+3.6*k:.1f}" cy="{195+dy-3.1*k+lidtop*0.6:.1f}" r="{2.6*k:.2f}"></circle>'
              f'<circle cx="{228-3.2*k:.1f}" cy="{195+dy+4.4*k:.1f}" r="{1.25*k:.2f}" opacity="0.85"></circle></g>')
    return (f'<defs><clipPath id="eye_{pid}"><path d="{EYE_SHAPE}"></path></clipPath></defs>'
            f'<g transform="{T}">{one.replace("GAZE", f"{g:.2f}")}</g><g transform="translate(400 0) scale(-1 1) {T}">{one.replace("GAZE", f"{-g:.2f}")}</g>'
            + tx(hl, VIEW['gaze'] * SHIFT['gaze']))

def head(pid, skin, skin_sh, hw=56, jaw=0, eye_kw=None, brows='', mouth='', cheeks=0.85, extra='', ears=True):
    e1, e2 = ear(hw)
    eye_kw = eye_kw or {}
    gz0 = VIEW['gaze']
    brows, mouth, eye_kw, cheeks, xtra = apply_expr(VIEW['expr'], brows, mouth, eye_kw, cheeks)
    mouth = apply_mouth(mouth)
    lk = VIEW['look']
    ex, nx, mx, cx_, ax = (SHIFT[k] * lk for k in ('eyes', 'nose', 'mouth', 'cheek', 'ear'))
    face = (tx((
        P(e1, skin) + mirror(P(e1, skin)) +
        f'<path d="{e2}" fill="none" stroke="#e0b898" stroke-width="1.6" stroke-linecap="round"></path>' +
        mirror(f'<path d="{e2}" fill="none" stroke="#e0b898" stroke-width="1.6" stroke-linecap="round"></path>') +
        f'<path d="{e1[:-2]}" fill="none" stroke="{OUT}" stroke-width="1.8" stroke-linecap="round"></path>' +
        mirror(f'<path d="{e1[:-2]}" fill="none" stroke="{OUT}" stroke-width="1.8" stroke-linecap="round"></path>')) if ears else '', ax) + (
        P(face_path(hw, jaw), skin) +
        f'<path d="{face_line(hw, jaw)}" fill="none" stroke="{OUT}" stroke-width="1.8" stroke-linecap="round"></path>' +
        tx(eyes(pid, **eye_kw).replace('SKIN', skin) + brows + extra, ex) +
        f'<ellipse cx="{200-32+(56-hw)*0.3+cx_:.1f}" cy="229" rx="9" ry="6.4" fill="#f5a9aa" opacity="{cheeks}"></ellipse>'
        f'<ellipse cx="{200+32-(56-hw)*0.3+cx_:.1f}" cy="229" rx="9" ry="6.4" fill="#f5a9aa" opacity="{cheeks}"></ellipse>'
        f'<circle cx="{200+nx:.2f}" cy="223" r="3.3" fill="#e9968f"></circle>' + tx(mouth, mx) + tx(xtra, cx_)))
    VIEW['gaze'] = gz0
    return face, [face_path(hw, jaw)] + ([shift_path(e1, ax)] if ears else [])

# ---------------------------------------------------------------- expressions (front only)
# name: (label, eye mode, lidtop, gaze, brow L, brow R, mouth, cheek boost, blush lines)
EXPRS = {
    'base':     ('ปกติ', None, None, 0, None, None, None, 0, False),
    'happy':    ('ดีใจ', 'open', 0, 0, 'up', 'up', 'laugh', 0.1, False),
    'surprise': ('ตกใจ', 'wide', 0, 0, 'high', 'high', 'o', 0, False),
    'confused': ('สงสัย', 'open', 0, 0.7, 'down', 'high', 'side', 0, False),
    'sad':      ('ผิดหวัง', 'open', 4.5, 0, 'sad', 'sad', 'frown', 0, False),
    'shy':      ('เขิน / ซึ้ง', 'closed', 0, 0, 'soft', 'soft', 'small', 0.2, True),
    'smug':     ('เจ้าเล่ห์', 'open', 3.6, -0.6, 'flat', 'up', 'smirk', 0, False),
}
# left-brow shapes as (y start/outer, y control, y end/inner) for Xiaoyue's brow (y 177/172/176); right brow is mirrored
BROWS = {'up': (172, 166, 171), 'high': (168, 159, 166), 'sad': (176, 172, 168.5), 'soft': (176.5, 172.5, 173.5),
         'flat': (176, 175, 176), 'down': (172, 173, 178)}

def _brow(base, kind, side):
    col = re.search(r'stroke="([^"]+)"', base).group(1)
    w = re.search(r'stroke-width="([\d.]+)"', base).group(1)
    nums = [float(v) for v in re.findall(r'-?\d+\.?\d*', re.search(r'd="([^"]+)"', base).group(1))]
    x0, y0, x1 = nums[0], nums[1], nums[4]
    dy = y0 - 177
    a, c, b = BROWS[kind]
    d = f'M{x0} {a+dy:.1f} Q{(x0+x1)/2:.1f} {c+dy:.1f} {x1} {b+dy:.1f}'
    if side == 'R':
        d = mirror_d(d)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"></path>'

def _mouth(kind, color):
    S = lambda d, w=3: f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"></path>'
    return {
        'laugh': P('M187 235 Q200 238 213 235 Q211 252 200 252 Q189 252 187 235 Z', '#8a2f36') +
                 P('M193 246 Q200 242 207 246 Q205 252 200 252 Q195 252 193 246 Z', '#e07a80'),
        'o': '<ellipse cx="200" cy="243" rx="5.2" ry="6.6" fill="#8a2f36"></ellipse><ellipse cx="200" cy="246" rx="3.2" ry="2.6" fill="#e07a80"></ellipse>',
        'side': S('M192.5 242.5 Q198 240.5 207.5 238.5'),
        'frown': S('M192 244 Q200 237.5 208 244'),
        'small': S('M195 240 Q200 243.5 205 240', 2.8),
        'smirk': S('M191 240 Q201 244 210 235'),
    }[kind]

# ---------------------------------------------------------------- lip-sync mouth shapes (visemes)
# key: (label, pinyin sounds it covers)
VISEMES = {
    'rest': ('ปิด', 'b p m · พัก/เงียบ'),
    'a':    ('A', 'a ang an ai ao(ต้น) ia'),
    'e':    ('E', 'e en eng er ei ie'),
    'i':    ('I', 'i yi in ing (ยิ้มกว้าง)'),
    'o':    ('O', 'o ou ong uo ao(ท้าย)'),
    'u':    ('U', 'u ü wu yu un ün'),
    's':    ('S', 'z c s zh ch sh j q x r (ฟันชิด)'),
    'f':    ('F', 'f (ฟันบนแตะริมฝีปากล่าง)'),
    'l':    ('L', 'd t n l g k h (ปลายลิ้น)'),
}
DARK, TONGUE, TEETH = '#8a2f36', '#e07a80', '#fbf8f3'

def lip_color(mouth):
    c = (re.search(r'stroke="(#[0-9a-fA-F]+)"', mouth) or re.search(r'fill="(#[0-9a-fA-F]+)"', mouth)).group(1)
    return '#a8554f' if c.lower() == DARK else c

def viseme(kind, lip):
    S = lambda d, w=2.8, c=lip: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"></path>'
    def opening(d, teeth_top=None, tongue=None, teeth_low=None):
        clip = f'vm{zlib.crc32((kind + d).encode()) % 10**6}'
        inner = P(d, DARK) + (P(tongue, TONGUE) if tongue else '') + (P(teeth_top, TEETH) if teeth_top else '') + (P(teeth_low, TEETH) if teeth_low else '')
        return (f'<defs><clipPath id="{clip}"><path d="{d}"></path></clipPath></defs><g clip-path="url(#{clip})">{inner}</g>' + S(d, 1.8))
    return {
        'rest': S('M193 240.5 Q200 242.5 207 240.5'),
        'a': opening('M188.5 236 Q200 234 211.5 236 Q211 255 200 255 Q189 255 188.5 236 Z',
                     teeth_top='M186 230 L214 230 L214 238.6 Q200 237.4 186 238.6 Z', tongue='M190 255 Q190 246 200 246 Q210 246 210 255 Z'),
        'e': opening('M188.5 238 Q200 235.6 211.5 238 Q209.5 249 200 249 Q190.5 249 188.5 238 Z',
                     teeth_top='M186 232 L214 232 L214 240.4 Q200 239.2 186 240.4 Z', tongue='M191 250 Q192 244 200 244 Q208 244 209 250 Z'),
        'i': opening('M186.5 239 Q200 236.2 213.5 239 Q208 246.5 200 246.5 Q192 246.5 186.5 239 Z',
                     teeth_top='M184 233 L216 233 L216 242 Q200 240.6 184 242 Z', teeth_low='M184 250 L216 250 L216 245 Q200 243.6 184 245 Z'),
        'o': opening('M200 235 C205.5 235 207.5 239.5 207.5 243.5 C207.5 248.5 204.5 251.5 200 251.5 C195.5 251.5 192.5 248.5 192.5 243.5 C192.5 239.5 194.5 235 200 235 Z',
                     tongue='M193 252 Q194 247 200 247 Q206 247 207 252 Z'),
        'u': opening('M200 239 C203 239 204.4 241.2 204.4 243.6 C204.4 246.2 202.6 248 200 248 C197.4 248 195.6 246.2 195.6 243.6 C195.6 241.2 197 239 200 239 Z')
             + S('M200 237.4 C204.6 237.4 206.4 240.6 206.4 243.6 C206.4 247.2 203.8 249.8 200 249.8 C196.2 249.8 193.6 247.2 193.6 243.6 C193.6 240.6 195.4 237.4 200 237.4 Z', 1.6),
        's': opening('M189.5 239 Q200 236.8 210.5 239 Q206.5 245.5 200 245.5 Q193.5 245.5 189.5 239 Z',
                     teeth_top='M186 234 L214 234 L214 242.2 Q200 241.2 186 242.2 Z', teeth_low='M186 250 L214 250 L214 242.8 Q200 241.8 186 242.8 Z'),
        'f': P('M191.5 239 Q200 237 208.5 239 L208 242.6 Q200 241.6 192 242.6 Z', TEETH) + S('M191.5 239 Q200 237 208.5 239', 1.6)
             + S('M192 244 Q200 246.2 208 244', 3),
        'l': opening('M189.5 238 Q200 236 210.5 238 Q208.5 247 200 247 Q191.5 247 189.5 238 Z',
                     teeth_top='M186 232 L214 232 L214 239.8 Q200 238.8 186 239.8 Z', tongue='M193 248 L193 243 Q194 238.6 200 238.6 Q206 238.6 207 243 L207 248 Z'),
    }[kind]

def apply_mouth(mouth):
    if not VIEW.get('mouth'):
        return mouth
    keep = ''.join(re.findall(r'<path d="[^"]*" fill="#1d1c21"></path>', mouth))   # Dad's moustache stays on top
    return viseme(VIEW['mouth'], lip_color(mouth)) + keep

def apply_expr(name, brows, mouth, eye_kw, cheeks):
    """Swap brows / eyes / mouth for an expression. Returns (brows, mouth, eye_kw, cheeks, extra)."""
    if name == 'base':
        return brows, mouth, eye_kw, cheeks, ''
    label, mode, lidtop, gaze, bl, br, mk, boost, lines = EXPRS[name]
    paths = re.findall(r'<path [^>]*></path>', brows)
    if len(paths) == 1:   # one path holding both brows: split into L and R
        d = re.search(r'd="([^"]+)"', paths[0]).group(1)
        dl = d[:d.index('M', 1)].strip()
        paths = [paths[0].replace(d, dl)]
    new_brows = _brow(paths[0], bl, 'L') + _brow(paths[0], br, 'R')
    color = (re.search(r'stroke="(#[0-9a-fA-F]+)"', mouth) or re.search(r'fill="(#[0-9a-fA-F]+)"', mouth)).group(1)
    if color.lower() in ('#8a2f36',):   # Didi's base is an open grin: use his lip tone for lines
        color = '#a8554f'
    keep = ''.join(re.findall(r'<path d="[^"]*" fill="#1d1c21"></path>', mouth))   # Dad's moustache stays
    new_mouth = _mouth(mk, color) + keep
    kw = dict(eye_kw)
    kw['mode'] = mode
    kw['lidtop'] = max(kw.get('lidtop', 0), lidtop) if mode == 'open' else 0
    VIEW['gaze'] = gaze
    extra = ''
    if lines:
        extra = ''.join(f'<path d="M{x} 224 L{x-3} 233" stroke="#e98a8f" stroke-width="1.6" stroke-linecap="round"></path>'
                        for x in (161, 167, 173, 227, 233, 239))
    return new_brows, new_mouth, kw, min(1.0, cheeks + boost if cheeks > 0.5 else cheeks + boost + 0.25 * lines), extra

def neck(skin_sh, w=11, bottom=273):
    d = f'M{200-w} 246 C{200-w} 256 {200-w} 264 {200-w-0.5} {bottom} C{200-w/2} {bottom+2.5} {200+w/2} {bottom+2.5} {200+w+0.5} {bottom} C{200+w} 264 {200+w} 256 {200+w} 246 Z'
    shade = f'<path d="M{200-w} 257 L{200+w} 257 L{200+w} 267 C{200+w/2} 270.5 {200-w/2} 270.5 {200-w} 267 Z" fill="#e6c0a4"></path>'
    return d, shade

# ---------------------------------------------------------------- body kit
def torso(top, hem, sh, ch):
    return (f'M{200-sh} {top+8} C{200-sh-10} {top+12} {200-ch} {top+24} {200-ch} {top+44} '
            f'C{200-ch} {top+70} {200-ch+1} {hem-30} {200-ch+2} {hem} L{200+ch-2} {hem} '
            f'C{200+ch-1} {hem-30} {200+ch} {top+70} {200+ch} {top+44} C{200+ch} {top+24} {200+sh+10} {top+12} {200+sh} {top+8} '
            f'C{200+22} {top-2} {200-22} {top-2} {200-sh} {top+8} Z')

def sleeve(top, cuff, sh, ch, w=30):
    o, i = 200 - ch - 21, 200 - ch - 21 + w
    return (f'M{200-sh+6} {top+8} C{o+8} {top+12} {o+4} {top+30} {o+1} {top+60} '
            f'C{o-1} {cuff-24} {o} {cuff-8} {o+1} {cuff} L{i} {cuff} C{i} {cuff-30} {i-1} {top+60} {i} {top+30} '
            f'C{i+2} {top+20} {200-sh+2} {top+12} {200-sh+6} {top+14} Z')

def hand(x, y, s=1.0):
    return (f'M{x-10*s} {y-8*s} C{x-17*s} {y} {x-16*s} {y+20*s} {x-1*s} {y+25*s} '
            f'C{x+14*s} {y+27*s} {x+20*s} {y+14*s} {x+13*s} {y-2*s} C{x+12*s} {y-9*s} {x-6*s} {y-12*s} {x-10*s} {y-8*s} Z')

def leg(top, bottom, x_out, x_in):
    return f'M{x_out} {top} L{x_in} {top} L{x_in-1} {bottom} L{x_out+3} {bottom} Z'

def shoe(x, ground, w=19, h=17, toe=1):
    return (f'M{x-w*0.75} {ground-h} L{x+w*0.65} {ground-h} C{x+w*1.05} {ground-h*0.7} {x+w*1.15} {ground} {x+w*0.6} {ground} '
            f'L{x-w*0.9} {ground} C{x-w*1.2} {ground} {x-w*1.15} {ground-h*0.6} {x-w*0.75} {ground-h} Z')

def assemble(pid, sil, back='', body='', headm='', front='', after='', light=False):
    """sil = silhouette paths for the outline pass. Order: outline → back hair → body → head → front hair."""
    outline = f'<g fill="{OUT}" stroke="{OUT}" stroke-width="5.4" stroke-linejoin="round">' + ''.join(f'<path d="{d}"></path>' for d in sil) + '</g>'
    glow = '<path d="M120 300 C116 340 116 380 122 420 C124 450 130 470 150 470 L150 300 Z" fill="#ffcf8a" opacity="0.10" style="mix-blend-mode:screen"></path>' if light else ''
    # invisible frame: the grain filter region is the bbox (strokes excluded), so give it room above the hair
    frame = '<rect x="90" y="40" width="260" height="10" fill="#000" opacity="0"></rect>'
    return f'<g id="char-{pid}"><g filter="url(#grain)">{frame}{outline}{back}{body}{headm}{front}{after}</g>{glow}</g>'

XY_GROUND = 566

# ---------------------------------------------------------------- Christmas knit details
def zigzag(x0, x1, y, amp=3.5, step=8, color='#b8232f', w=2.2):
    pts = ' '.join(f'{x} {y + (amp if i % 2 else -amp)}' for i, x in enumerate(range(x0, x1 + 1, step)))
    return f'<path d="M{pts}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"></path>'

def diamonds(x0, x1, y, r=3.4, step=10, color='#b8232f'):
    return ''.join(P(f'M{x} {y-r} L{x+r} {y} L{x} {y+r} L{x-r} {y} Z', color) for x in range(x0, x1 + 1, step))

def flake(x, y, r=4, color='#f4ece2', w=1.3):
    return (f'<path d="M{x-r} {y} L{x+r} {y} M{x} {y-r} L{x} {y+r} M{x-r*.7:.1f} {y-r*.7:.1f} L{x+r*.7:.1f} {y+r*.7:.1f} '
            f'M{x-r*.7:.1f} {y+r*.7:.1f} L{x+r*.7:.1f} {y-r*.7:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"></path>')

def tree(x, y, h=12, color='#1f4a3a'):
    return P(f'M{x} {y-h} L{x+h*0.55} {y} L{x-h*0.55} {y} Z', color)

def holly(x, y, s=1.0):
    leaf = f'M{x} {y} C{x-6*s} {y-8*s} {x-14*s} {y-8*s} {x-18*s} {y-3*s} C{x-12*s} {y-1*s} {x-6*s} {y+2*s} {x} {y} Z'
    leaf2 = f'M{x} {y} C{x+6*s} {y-8*s} {x+14*s} {y-8*s} {x+18*s} {y-3*s} C{x+12*s} {y-1*s} {x+6*s} {y+2*s} {x} {y} Z'
    return (P(leaf, '#2d6a4f') + P(leaf2, '#1f4a3a') +
            f'<circle cx="{x-3*s:.1f}" cy="{y-2*s:.1f}" r="{3*s:.1f}" fill="#c4262f"></circle>'
            f'<circle cx="{x+3*s:.1f}" cy="{y-2*s:.1f}" r="{3*s:.1f}" fill="#c4262f"></circle>'
            f'<circle cx="{x:.1f}" cy="{y-6*s:.1f}" r="{3*s:.1f}" fill="#d8323b"></circle>')

def tartan(x0, y0, x1, y1, base='#8e1b24'):
    """Red/green tartan fill as stripes (caller clips or keeps inside a straight-sided shape)."""
    out = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{base}"></rect>']
    for x in range(x0 + 6, x1, 22):
        out.append(f'<rect x="{x}" y="{y0}" width="9" height="{y1-y0}" fill="#1f4a3a" opacity="0.75"></rect>')
    for y in range(y0 + 8, y1, 26):
        out.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="9" fill="#1f4a3a" opacity="0.6"></rect>')
    for x in range(x0 + 17, x1, 22):
        out.append(f'<path d="M{x} {y0} L{x} {y1}" stroke="#c99a4a" stroke-width="1.2" opacity="0.8"></path>')
    return ''.join(out)
# ---------------------------------------------------------------- outdoor coats + scarves (option B)
COATS = {  # id: coat colours (base, shade, light), trim, scarf (base, stripe), style
    'xy': dict(col=('#f3eee6', '#d8cfc2', '#ffffff'), trim='#c99a4a', scarf=('#b8232f', '#f4ece2'), style='wool'),
    'mm': dict(col=('#2a282f', '#1a191e', '#3d3a44'), trim='#c99a4a', scarf=('#b8232f', '#f4ece2'), style='wool'),
    'bb': dict(col=('#a8794e', '#8a5f3a', '#bd8f62'), trim='#5a3a2a', scarf=('#b8232f', '#1f4a3a'), style='wool'),
    'gg': dict(col=('#3a3d48', '#2c2f38', '#4a4e5a'), trim='#c99a4a', scarf=('#b8232f', '#f4ece2'), style='wool'),
    'dd': dict(col=('#2b3768', '#212a52', '#38467e'), trim='#c99a4a', scarf=None, style='puffer'),
}

def coat(cid, top, hem, sh, ch, cuff, w, hands=(), skin='#fbe7d3', split=False):
    """Open-front coat over the indoor outfit: sleeves, re-drawn hands, two front panels with lapels, scarf.
    Returns (silhouette paths incl. mirrored, art)."""
    c = COATS[cid]; base, dark, light = c['col']
    S = sh + 6; C = ch + 5
    panel = (f'M{200-13} {top+1} C{200-30} {top-1} {200-S} {top+4} {200-S} {top+10} '
             f'C{200-C-8} {top+16} {200-C} {top+30} {200-C} {top+50} '
             f'C{200-C} {top+86} {200-C-4} {hem-40} {200-C-9} {hem} L{200-6} {hem+2} L{200-6} {top+74} Z')
    sl = arm_d(sleeve(top, cuff + 2, S - 6, C, w + 6))
    o = 200 - C - 21
    cuff_band = P(arm_d(f'M{o-0.5} {cuff-11} L{o+w+6.5} {cuff-11} L{o+w+6.5} {cuff+2} L{o+1} {cuff+2} Z'), dark)
    lapel = P(f'M{200-14} {top+2} L{200-40} {top+30} L{200-7} {top+74} L{200-6} {top+60} Z', dark)
    lapel_hi = f'<path d="M{200-36} {top+31} L{200-9} {top+71}" stroke="{light}" stroke-width="2" stroke-linecap="round" opacity="0.8"></path>'
    side = P(f'M{200-C} {top+50} C{200-C} {top+86} {200-C-4} {hem-40} {200-C-9} {hem} L{200-C+5} {hem} C{200-C+7} {hem-40} {200-C+6} {top+86} {200-C+6} {top+52} Z', dark, ' opacity="0.7"')
    art_l = side + lapel + lapel_hi
    if c['style'] == 'puffer':
        quilt = ''.join(f'<path d="M{200-C+2} {y} Q{200-C/2-3} {y+4} {200-7} {y}" stroke="{dark}" stroke-width="2.4" fill="none" stroke-linecap="round"></path>'
                        for y in range(top + 40, hem - 4, 22))
        squilt = ''.join(f'<path d="{arm_d(f"M{o+2} {y} Q{o+(w+6)/2} {y+3} {o+w+5} {y}")}" stroke="{dark}" stroke-width="2.2" fill="none" stroke-linecap="round"></path>'
                         for y in range(top + 40, cuff - 14, 22))
        hem_band = P(f'M{200-C-8} {hem-9} L{200-6} {hem-7} L{200-6} {hem+2} L{200-C-9} {hem} Z', dark)
        zip_ = f'<path d="M{200-7.5} {top+74} L{200-7.5} {hem}" stroke="{c["trim"]}" stroke-width="1.8"></path>'
        art_l = art_l + quilt + hem_band + zip_
        sl_art = P(sl, base) + squilt + cuff_band
    else:
        buttons = ''.join(f'<circle cx="{200-17}" cy="{y}" r="3.2" fill="{c["trim"]}"></circle><circle cx="{200-17.8}" cy="{y-0.8}" r="1" fill="#ffffff" opacity="0.5"></circle>'
                          for y in (top + 88, top + 116))
        pocket = (P(f'M{200-C+8} {hem-58} L{200-24} {hem-58} L{200-24} {hem-50} L{200-C+8} {hem-50} Z', dark) +
                  f'<path d="M{200-C+9} {hem-49} L{200-25} {hem-49}" stroke="{light}" stroke-width="1.4" opacity="0.6"></path>')
        belt = P(f'M{200-C-1} {top+116} L{200-6} {top+118} L{200-6} {top+128} L{200-C-1.5} {top+126} Z', dark)
        art_l = art_l + buttons + pocket + belt
        sl_art = P(sl, base) + cuff_band
    hands_art = ''.join(P(h, skin) + mirror(P(h, skin)) for h in hands)
    art = (hands_art + sl_art + mirror(sl_art) + P(panel, base) + mirror(P(panel, base)) + art_l + mirror(art_l))
    sil = [panel, mirror_d(panel), sl, arm_d(mirror_d(sl))]
    if c['scarf']:
        sb, ss = c['scarf']
        wrap = f'M{170} {top-6} C{182} {top+8} {218} {top+8} {230} {top-6} L{237} {top+8} C{220} {top+26} {180} {top+26} {163} {top+8} Z'
        tail = f'M{205} {top+18} L{222} {top+16} L{227} {top+78} L{209} {top+80} Z'
        stripes = ''.join(f'<path d="M{a} {b} L{a+17} {b-1}" stroke="{ss}" stroke-width="3.4"></path>' for a, b in [(206, top+34), (207.5, top+48), (209, top+62)])
        wstripe = f'<path d="M{168} {top+1} C{182} {top+15} {218} {top+15} {233} {top+1}" stroke="{ss}" stroke-width="3" fill="none"></path>'
        fringe = ''.join(f'<path d="M{x} {top+80} L{x} {top+88}" stroke="{sb}" stroke-width="2.2" stroke-linecap="round"></path>' for x in (211, 215.5, 220, 224.5))
        fold = f'<path d="M{186} {top+20} Q{200} {top+24} {214} {top+19}" stroke="#000" stroke-opacity="0.18" stroke-width="2" fill="none"></path>'
        scarf_art = P(tail, sb) + stripes + fringe + P(wrap, sb) + wstripe + fold
        sil += [wrap, tail]
    else:
        scarf_art = ''
    return (sil, art, scarf_art) if split else (sil, art + scarf_art)

def fit(markup, og, hands, shoes, ng=XY_GROUND, top=272):
    """Stretch/squash everything below the collar (y>top) so the feet land on ng.
    Hands and shoes are moved, not resized."""
    f = (ng - top) / (og - top)
    Y = lambda y: y if y <= top else top + (y - top) * f
    num = re.compile(r'[A-Za-z]|-?\d*\.?\d+')
    def path(d, dy=None):
        out, i = [], 0
        for t in num.findall(d):
            if t.isalpha():
                out.append(t); i = 0; continue
            v = float(t)
            if i % 2 == 1:
                v = v + dy if dy is not None else Y(v)
            out.append(f'{v:.2f}'.rstrip('0').rstrip('.')); i += 1
        return ' '.join(out)
    moves = {h: Y(float(num.findall(h)[2])) - float(num.findall(h)[2]) for h in hands}
    moves.update({sh: ng - og for sh in shoes})
    markup = re.sub(r'(?<![\w-])d="([^"]*)"', lambda m: f'd="{path(m.group(1), moves.get(m.group(1)))}"', markup)
    def rect(m):
        y, h = float(m.group(2)), float(m.group(4))
        return f'<rect{m.group(1)}y="{Y(y):.2f}"{m.group(3)}height="{Y(y+h)-Y(y):.2f}"'
    markup = re.sub(r'<rect([^>]*?)y="([\d.]+)"([^>]*?)height="([\d.]+)"', rect, markup)
    markup = re.sub(r' cy="([\d.]+)"', lambda m: f' cy="{Y(float(m.group(1))):.2f}"', markup)
    return markup

# ---------------------------------------------------------------- characters
def mama():
    skin, sh = '#f8e0cc', '#ecc9ae'
    hair, hair_hi = '#1d1c21', '#302f36'
    ground = 556
    back = P('M200 108 C148 108 124 148 124 204 C124 246 128 274 138 294 C148 306 166 304 172 292 L228 292 C234 304 252 306 262 294 C272 274 276 246 276 204 C276 148 252 108 200 108 Z', hair)
    t = torso(270, 400, 46, 60)
    crew = '<path d="M178 271 C186 281 214 281 222 271" fill="none" stroke="#f4ece2" stroke-width="6" stroke-linecap="round"></path>'
    yoke = (P('M140 316 L260 316 L260 344 L140 344 Z', '#f4ece2') + diamonds(146, 256, 323, 3.2, 10, '#b8232f') +
            ''.join(flake(x, 336.5, 3.6, '#1f4a3a', 1.3) for x in range(151, 256, 20)) +
            ''.join(f'<circle cx="{x}" cy="336.5" r="1.8" fill="#b8232f"></circle>' for x in range(161, 250, 20)))
    hearts = ''.join(flake(x, y, 3.6, '#fbf6ee', 1.2) for x, y in [(160, 300), (240, 300), (166, 364), (234, 366), (200, 378)])
    brooch = holly(170, 296, 0.75)
    hem_band = P('M142 386 L258 386 L258 400 L142 400 Z', '#b8232f') + zigzag(142, 258, 393, 2.5, 7, '#f4ece2', 1.6)
    sl = arm_d(sleeve(270, 372, 46, 60)); cuff = P(arm_d('M118 360 L148 360 L148 374 L118 374 Z'), '#b8232f')
    hd = arm_d(hand(133, 382))
    skirt = 'M146 396 L254 396 L272 520 L128 520 Z'
    pleats = ''.join(f'<path d="M{x} 400 L{x+(x-200)*0.18} 518" stroke="#5e1018" stroke-width="2" fill="none" opacity="0.7"></path>' for x in (162, 181, 200, 219, 238))
    skirt_art = (f'<defs><clipPath id="skirt_mm"><path d="{skirt}"></path></clipPath></defs>'
                 f'<g clip-path="url(#skirt_mm)">{tartan(124, 396, 276, 522)}</g>')
    l1 = leg(518, 542, 176, 194); sh1 = shoe(184, ground, 16, 15)
    body = (P(l1, '#e9cdb8') + mirror(P(l1, '#e9cdb8')) + P(sh1, '#5a3a2a') + mirror(P(sh1, '#5a3a2a')) +
            skirt_art + pleats + P(t, '#e8a7b4') + yoke + hearts + brooch + hem_band + crew +
            P(sl, '#e8a7b4') + mirror(P(sl, '#e8a7b4')) + cuff + mirror(cuff) + P(hd, skin) + mirror(P(hd, skin)))
    nk, nks = neck(sh)
    body = P(nk, sh) + nks + body
    brows = '<path d="M163.5 176 Q172 171 180.5 175 M219.5 175 Q228 171 236.5 176" fill="none" stroke="#3a2a24" stroke-width="2.8" stroke-linecap="round"></path>'
    lips = P('M191.5 238 Q195.5 235 200 237 Q204.5 235 208.5 238 Q200 246.5 191.5 238 Z', '#b8232f')
    studs = '<circle cx="133.5" cy="229" r="2.6" fill="#d4a64a"></circle><circle cx="266.5" cy="229" r="2.6" fill="#d4a64a"></circle>'
    CS = []
    if VIEW.get('outfit') == 'out':
        CS, cart = coat('mm', 270, 470, 46, 60, 372, 30, [hd], skin)
        body += cart
    hm, hs = head('mm', skin, sh, eye_kw=dict(scale=1.08), brows=brows, mouth=lips, ears=False)
    front = (P('M126 214 C118 160 146 110 194 108 C246 106 282 150 274 214 L266 206 C262 180 250 162 230 154 C214 150 196 152 184 158 C170 150 156 156 146 170 C138 182 134 196 132 210 Z', hair) +
             P('M126 206 C116 236 122 270 140 292 C148 300 162 298 166 288 C150 274 142 246 144 214 Z', hair) +
             mirror(P('M126 206 C116 236 122 270 140 292 C148 300 162 298 166 288 C150 274 142 246 144 214 Z', hair)) +
             '<path d="M150 136 Q176 118 206 120 M140 160 Q164 140 190 138 M232 128 Q256 140 266 170" stroke="#302f36" stroke-width="2.4" fill="none" stroke-linecap="round"></path>' +
             '<path d="M136 236 Q132 258 146 280 M264 236 Q268 258 254 280" stroke="#302f36" stroke-width="2.2" fill="none" stroke-linecap="round"></path>' +
             holly(252, 150, 1.05))
    sil = ['M200 108 C148 108 124 148 124 204 C124 246 128 274 138 294 C148 306 166 304 172 292 L228 292 C234 304 252 306 262 294 C272 274 276 246 276 204 C276 148 252 108 200 108 Z',
           nk, t, sl, 'M282 0 Z', skirt, l1, sh1, hd] + hs
    sil += CS
    sil_m = [sl, l1, sh1, hd]
    g = assemble('mm', sil, back, body, hm, front).replace('<path d="M282 0 Z"></path>', mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)))
    return fit(tag_arms(g), ground, [hd], [sh1]), XY_GROUND

def antlers():
    """Reindeer-antler headband (front layer, own dark edge)."""
    a = 'M164 128 C158 112 152 98 150 82 M153 100 C144 96 138 90 136 80 M156 112 C166 104 170 96 170 88'
    def drawn(d, c, w):
        return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"></path>'
    one = drawn(a, OUT, 11) + drawn(a, '#9a6a44', 6.5) + drawn('M160 124 C156 112 152 100 151 88', '#b8875c', 2)
    band = 'M142 160 C146 120 254 120 258 160'
    return (mirror(one) + one + drawn(band, OUT, 9) + drawn(band, '#b8232f', 5.5) +
            '<circle cx="164" cy="128" r="4.5" fill="#c99a4a" stroke="#4a3128" stroke-width="1.4"></circle>'
            '<circle cx="236" cy="128" r="4.5" fill="#c99a4a" stroke="#4a3128" stroke-width="1.4"></circle>')

def baba():
    skin, sh = '#f3d6bd', '#e3bd9e'
    hair = '#1d1c21'
    ground = 627
    t = torso(272, 430, 52, 67)
    crew = '<path d="M176 273 C186 284 214 284 224 273" fill="none" stroke="#b8232f" stroke-width="6" stroke-linecap="round"></path>'
    band = (P('M133 320 L267 320 L267 356 L133 356 Z', '#f4ece2') + zigzag(133, 267, 326, 3, 8, '#b8232f', 2.2) +
            ''.join(tree(x, 351, 15) for x in range(145, 260, 22)) + zigzag(133, 267, 352.5, 2, 8, '#b8232f', 1.6))
    flakes_ = ''.join(flake(x, y, 4.2) for x, y in [(152, 300), (248, 300), (158, 384), (200, 374), (242, 386), (178, 400), (222, 402)])
    stars = ''.join(P(f'M{x} {y-5} L{x+1.6} {y-1.6} L{x+5} {y} L{x+1.6} {y+1.6} L{x} {y+5} L{x-1.6} {y+1.6} L{x-5} {y} L{x-1.6} {y-1.6} Z', '#c99a4a') for x, y in [(200, 300)])
    vest_rib = P('M135 414 L265 414 L264 430 L136 430 Z', '#b8232f')
    sl = arm_d(sleeve(272, 418, 52, 67, 30)); cuff = P(arm_d('M113 406 L144 406 L144 420 L113 420 Z'), '#b8232f')
    sl_band = P('M115 330 L143 330 L143 344 L115 344 Z', '#f4ece2') + zigzag(115, 143, 337, 2.5, 7, '#b8232f', 1.8)
    hd = arm_d(hand(129, 428, 1.05))
    l1 = leg(428, ground - 15, 140, 198); sh1 = shoe(171, ground, 21, 17)
    crease = '<path d="M168 440 L167 600 M232 440 L233 600" stroke="#4a2f22" stroke-width="1.6" opacity="0.6" fill="none"></path>'
    belt = P('M135 424 L265 424 L265 434 L135 434 Z', '#3a2a1e')
    nk, nks = neck(sh, 13)
    body = (P(nk, sh) + nks + P(l1, '#5a3a2a') + mirror(P(l1, '#5a3a2a')) + crease + belt + P(sh1, '#2e2420') + mirror(P(sh1, '#2e2420')) +
            P(sl, '#1f4a3a') + mirror(P(sl, '#1f4a3a')) + cuff + mirror(cuff) + P(hd, skin) + mirror(P(hd, skin)) +
            P(t, '#1f4a3a') + band + flakes_ + stars + vest_rib + crew)
    brows = '<path d="M161 176 Q172 171.5 183 174.5 M217 174.5 Q228 171.5 239 176" fill="none" stroke="#2e2a2c" stroke-width="4.4" stroke-linecap="round"></path>'
    mous = P('M184 233 Q192 227.5 200 230.5 Q208 227.5 216 233 Q208 237.5 200 235 Q192 237.5 184 233 Z', '#1d1c21')
    mouth = '<path d="M189 240 Q200 248 211 240" fill="none" stroke="#b05a55" stroke-width="3" stroke-linecap="round"></path>' + mous
    glasses = ('<g fill="none" stroke="#3a2a24" stroke-width="2"><rect x="153" y="188" width="38" height="29" rx="11"></rect>'
               '<rect x="209" y="188" width="38" height="29" rx="11"></rect><path d="M191 199 Q200 195 209 199 M153 196 L141 192 M247 196 L259 192"></path></g>'
               '<path d="M157 192 L166 190" stroke="#ffffff" stroke-width="2" opacity="0.5" stroke-linecap="round"></path>')
    CS = []
    if VIEW.get('outfit') == 'out':
        CS, cart = coat('bb', 272, 505, 52, 67, 418, 30, [hd], skin)
        body += cart
    hm, hs = head('bb', skin, sh, hw=58, jaw=6, eye_kw=dict(scale=1.0, flick=False, lid=2.8, lidtop=1.5), brows=brows, mouth=mouth, cheeks=0.35, extra=glasses)
    front = (P('M134 200 C122 150 150 108 200 108 C252 108 280 150 266 200 L262 188 C258 164 246 150 228 146 C210 142 188 140 168 146 C152 152 142 168 140 188 Z', hair) +
             '<path d="M170 128 Q196 116 230 124 M178 118 L166 146" stroke="#302f36" stroke-width="2.4" fill="none" stroke-linecap="round"></path>' +
             (antlers() if VIEW.get('outfit') != 'out' else ''))
    sil = ['M134 200 C122 150 150 108 200 108 C252 108 280 150 266 200 Z', nk, t, sl, l1, sh1, hd] + hs
    sil += CS
    sil_m = [sl, l1, sh1, hd]
    g = assemble('bb', sil, '', body, hm, front).replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)), 1)
    return fit(tag_arms(g), ground, [hd], [sh1]), XY_GROUND

def gege():
    skin, sh = '#f6dcc6', '#e8c4a8'
    hair = '#1d1c21'
    ground = 643
    t = torso(272, 440, 54, 69)
    hood = P('M160 268 C164 250 236 250 240 268 C232 282 168 282 160 268 Z', '#2f5196')
    # big reindeer face, ugly-Christmas-sweater style
    ant = 'M188 330 C182 320 178 312 176 302 M179 314 C172 312 168 306 166 300 M182 320 C188 314 190 308 189 302'
    antl = (f'<path d="{ant}" fill="none" stroke="#c99a4a" stroke-width="4.2" stroke-linecap="round"></path>' +
            mirror(f'<path d="{ant}" fill="none" stroke="#c99a4a" stroke-width="4.2" stroke-linecap="round"></path>'))
    deer = (antl +
            P('M176 334 C170 330 164 334 166 340 C170 342 176 340 180 337 Z', '#7a4a30') + mirror(P('M176 334 C170 330 164 334 166 340 C170 342 176 340 180 337 Z', '#7a4a30')) +
            P('M182 336 C182 324 218 324 218 336 C218 358 210 378 200 378 C190 378 182 358 182 336 Z', '#8a5a3a') +
            P('M188 362 C188 354 212 354 212 362 C212 374 206 380 200 380 C194 380 188 374 188 362 Z', '#c99a6a') +
            '<circle cx="192" cy="344" r="3.6" fill="#f4ece2"></circle><circle cx="208" cy="344" r="3.6" fill="#f4ece2"></circle>'
            '<circle cx="192.6" cy="344.6" r="2" fill="#1c130f"></circle><circle cx="208.6" cy="344.6" r="2" fill="#1c130f"></circle>'
            '<circle cx="200" cy="362" r="6.4" fill="#e0303a"></circle><circle cx="198" cy="359.6" r="1.8" fill="#ffd0d0"></circle>'
            '<path d="M195 372 Q200 375 205 372" stroke="#5a3220" stroke-width="1.6" fill="none" stroke-linecap="round"></path>')
    band = (P('M131 398 L269 398 L269 420 L131 420 Z', '#f4ece2') + diamonds(137, 263, 404, 3, 9, '#b8232f') +
            ''.join(tree(x, 418, 10, '#1f4a3a') for x in range(140, 262, 14)))
    flakes_ = ''.join(flake(x, y, 4) for x, y in [(150, 310), (250, 310), (152, 350), (248, 352), (164, 382), (236, 382)])
    strings = ''
    pocket = ''
    patch = deer + band + flakes_
    rib = P('M134 428 L266 428 L266 442 L134 442 Z', '#1f4a3a')
    sl = arm_d(sleeve(272, 424, 54, 69, 31)); cuff = P(arm_d('M110 412 L141 412 L141 426 L110 426 Z'), '#1f4a3a')
    sl_band = P('M112 344 L140 344 L140 358 L112 358 Z', '#f4ece2') + zigzag(112, 140, 351, 2.5, 7, '#b8232f', 1.8)
    hd = arm_d(hand(126, 434, 1.05))
    l1 = leg(440, ground - 16, 138, 198); sh1 = shoe(169, ground, 22, 18)
    seam = '<path d="M150 450 L152 620 M250 450 L248 620" stroke="#1b2644" stroke-width="2" opacity="0.6" fill="none"></path>'
    sole = P(f'M147 {ground-4} L191 {ground-4} L191 {ground} L147 {ground} Z', '#d9d4cc')
    nk, nks = neck(sh, 13)
    body = (P(nk, sh) + nks + P(l1, '#26345a') + mirror(P(l1, '#26345a')) + seam + P(sh1, '#f4f1ec') + mirror(P(sh1, '#f4f1ec')) + sole + mirror(sole) +
            P(sl, '#3d64b0') + mirror(P(sl, '#3d64b0')) + cuff + mirror(cuff) + P(hd, skin) + mirror(P(hd, skin)) +
            P(t, '#3d64b0') + hood + strings + pocket + patch + rib)
    brows = ('<path d="M161 177 Q172 172.5 183 175.5" fill="none" stroke="#1d1c21" stroke-width="4.2" stroke-linecap="round"></path>'
             '<path d="M217 173 Q228 167 239 171" fill="none" stroke="#1d1c21" stroke-width="4.2" stroke-linecap="round"></path>')
    mouth = '<path d="M191 240 Q201 244 210 235" fill="none" stroke="#b5615c" stroke-width="3" stroke-linecap="round"></path>'
    CS = []
    if VIEW.get('outfit') == 'out':
        CS, cart = coat('gg', 272, 520, 54, 69, 424, 31, [hd], skin)
        body += cart
    hm, hs = head('gg', skin, sh, hw=57, jaw=5, eye_kw=dict(scale=1.05, flick=False, lid=3.0, lidtop=3), brows=brows, mouth=mouth, cheeks=0.4)
    front = (P('M128 204 C116 142 150 100 202 100 C256 100 288 142 274 204 L266 192 C262 170 252 154 238 146 L230 162 L216 144 L202 160 L188 144 L176 160 L164 148 C150 162 140 178 136 196 Z', hair) +
             P('M206 104 C214 84 232 76 244 82 C234 88 224 96 218 108 Z', hair) +
             P('M128 204 C122 190 122 176 126 166 L136 196 Z', hair) + mirror(P('M128 204 C122 190 122 176 126 166 L136 196 Z', hair)))
    sil = ['M128 204 C116 142 150 100 202 100 C256 100 288 142 274 204 Z', 'M206 104 C214 84 232 76 244 82 C234 88 224 96 218 108 Z', nk, t, sl, l1, sh1, hd] + hs
    sil += CS
    sil_m = [sl, l1, sh1, hd]
    g = assemble('gg', sil, '', body, hm, front).replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)), 1)
    return fit(tag_arms(g), ground, [hd], [sh1]), XY_GROUND

ELF_CONE = 'M146 136 C148 96 188 66 232 60 C262 56 286 70 302 98 C288 86 270 84 258 92 C248 102 252 122 254 136 Z'
ELF_BRIM = 'M130 166 C126 110 274 110 270 166 C252 146 148 146 130 166 Z'
ELF_CONE_ART = (P(ELF_CONE, '#1f4a3a') + P('M160 132 C164 100 192 76 226 68 C200 84 182 104 176 132 Z', '#2d6a52') +
                P('M234 62 C254 60 272 66 286 80 C272 76 258 78 248 86 Z', '#173a2d') +
                '<circle cx="300" cy="107" r="9" fill="#d4a64a"></circle><circle cx="297" cy="104" r="2.6" fill="#f6dc95"></circle>'
                '<path d="M296 112 L304 112" stroke="#8a6a2a" stroke-width="1.6"></path>')
ELF_BRIM_ART = (P(ELF_BRIM, '#b8232f') +
                '<path d="M136 158 C134 122 266 122 264 158" fill="none" stroke="#f4ece2" stroke-width="2.4" stroke-dasharray="7 5" stroke-linecap="round"></path>'
                '<path d="M140 149 C140 126 260 126 260 149" fill="none" stroke="#c99a4a" stroke-width="3" stroke-dasharray="0 12" stroke-linecap="round"></path>')

def didi():
    skin, sh = '#fbe4d0', '#efcab0'
    hair = '#1d1c21'
    ground = 508
    t = torso(270, 384, 44, 57)
    flakes = ''.join(
        f'<path d="M{x-4} {y} L{x+4} {y} M{x} {y-4} L{x} {y+4} M{x-3} {y-3} L{x+3} {y+3} M{x-3} {y+3} L{x+3} {y-3}" stroke="#f4ece2" stroke-width="1.3" stroke-linecap="round"></path>'
        for x, y in [(168, 322), (200, 342), (232, 318), (180, 364), (222, 362)])
    band = P('M144 298 L256 298 L256 306 L144 306 Z', '#f4ece2')
    rib = P('M144 374 L256 374 L256 386 L144 386 Z', '#9b1d27')
    scarf = (P('M168 266 C180 280 220 280 232 266 L238 280 C220 296 180 296 162 280 Z', '#1f4a3a') +
             P('M206 284 L222 284 L226 336 L208 336 Z', '#1f4a3a') +
             ''.join(f'<path d="M{a} {b} L{c} {b}" stroke="#c99a4a" stroke-width="3.4"></path>' for a, b, c in [(207, 300, 223), (208, 316, 225)]) +
             '<path d="M170 274 L176 287 M190 279 L191 292 M210 279 L209 292 M230 274 L224 287" stroke="#c99a4a" stroke-width="3.4"></path>' +
             '<path d="M209 336 L209 344 M214 336 L214 345 M219 336 L219 344 M224 336 L224 343" stroke="#c99a4a" stroke-width="2" stroke-linecap="round"></path>')
    sl = arm_d(sleeve(270, 368, 44, 57, 28)); cuff = P(arm_d('M122 358 L150 358 L150 370 L122 370 Z'), '#9b1d27')
    hd = arm_d(hand(136, 378, 0.95))
    l1 = leg(384, ground - 16, 148, 197); sh1 = shoe(172, ground, 19, 17)
    stripe = '<path d="M150 392 L152 488 M250 392 L248 488" stroke="#c99a4a" stroke-width="3" fill="none"></path>'
    sole = P(f'M155 {ground-4} L192 {ground-4} L192 {ground} L155 {ground} Z', '#b8232f')
    nk, nks = neck(sh, 11)
    body = (P(nk, sh) + nks + P(l1, '#2f3a4a') + mirror(P(l1, '#2f3a4a')) + stripe + P(sh1, '#f4f1ec') + mirror(P(sh1, '#f4f1ec')) + sole + mirror(sole) +
            P(sl, '#b8232f') + mirror(P(sl, '#b8232f')) + cuff + mirror(cuff) + P(hd, skin) + mirror(P(hd, skin)) +
            P(t, '#b8232f') + band + flakes + rib + scarf)
    brows = '<path d="M162 174 Q172 168 182 172 M218 172 Q228 168 238 174" fill="none" stroke="#2a2226" stroke-width="3.6" stroke-linecap="round"></path>'
    mouth = P('M190 236 Q200 238 210 236 Q208 250 200 250 Q192 250 190 236 Z', '#8a2f36') + P('M194 245 Q200 242 206 245 Q204 250 200 250 Q196 250 194 245 Z', '#e07a80')
    CS = []
    if VIEW.get('outfit') == 'out':
        CS, cart = coat('dd', 270, 398, 44, 57, 368, 28, [hd], skin)
        body += cart + scarf
    hm, hs = head('dd', skin, sh, hw=55, jaw=2, eye_kw=dict(scale=1.22, flick=False, lid=3.0), brows=brows, mouth=mouth, cheeks=0.8)
    front = (P('M130 206 C118 146 148 104 200 104 C254 104 284 146 270 206 L262 192 L256 166 L244 156 L238 168 L224 150 L212 166 L200 150 L188 166 L176 152 L164 168 L156 158 L144 170 L138 196 Z', hair) +
             ELF_CONE_ART + ELF_BRIM_ART)
    sil = ['M130 206 C118 146 148 104 200 104 C254 104 284 146 270 206 Z', ELF_CONE, ELF_BRIM, circ(300, 107, 9), nk, t, sl, l1, sh1, hd] + hs
    sil += CS
    sil_m = [sl, l1, sh1, hd]
    g = assemble('dd', sil, '', body, hm, front).replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)), 1)
    return tag_arms(g), ground

SANTA_CONE = 'M144 136 C150 96 190 70 236 72 C266 74 284 94 290 116 C278 106 264 102 254 106 C258 116 258 126 256 136 Z'
SANTA_BRIM = 'M128 170 C122 108 278 108 272 170 C254 148 146 148 128 170 Z'

def clerk():
    skin, sh = '#e9c4a2', '#d8ab86'
    hair = '#1d1c21'
    ground = 612
    t = torso(272, 424, 50, 64)
    apron = (P('M160 300 L240 300 L246 470 L154 470 Z', '#b8232f') + P('M160 300 L240 300 L240.4 310 L159.6 310 Z', '#f4ece2') +
             P('M154.6 458 L245.4 458 L246 470 L154 470 Z', '#f4ece2') + zigzag(156, 244, 452, 2.5, 8, '#1f4a3a', 1.8))
    straps = '<path d="M164 302 L176 272 M236 302 L224 272" stroke="#f4ece2" stroke-width="5" stroke-linecap="round"></path>'
    apocket = P('M168 380 L232 380 L232 414 L168 414 Z', '#8e1b24') + '<path d="M200 380 L200 414" stroke="#b8232f" stroke-width="2"></path>'
    tools = (P('M176 366 L180 366 L180 388 L176 388 Z', '#c99a4a') + P('M184 360 L188 360 L188 386 L184 386 Z', '#f4ece2') +
             '<rect x="214" y="372" width="14" height="12" rx="3" fill="#d4a64a"></rect>')
    tag = ('<rect x="204" y="318" width="30" height="13" rx="2" fill="#c99a4a"></rect><rect x="208" y="322.5" width="15" height="2" fill="#8e1b24"></rect>' +
           holly(176, 330, 0.7))
    sl = arm_d(sleeve(272, 340, 50, 64, 30))
    arm = arm_d('M118 334 L146 334 L146 410 L120 410 Z')
    hd = arm_d(hand(132, 418, 1.0))
    l1 = leg(424, ground - 15, 144, 198); sh1 = shoe(172, ground, 21, 16)
    nk, nks = neck(sh, 13)
    body = (P(nk, sh) + nks + P(l1, '#b49a72') + mirror(P(l1, '#b49a72')) + P(sh1, '#4a3a2e') + mirror(P(sh1, '#4a3a2e')) +
            P(arm, skin) + mirror(P(arm, skin)) + P(sl, '#1f4a3a') + mirror(P(sl, '#1f4a3a')) + P(hd, skin) + mirror(P(hd, skin)) +
            P(t, '#1f4a3a') + P('M176 272 C186 282 214 282 224 272', 'none', ' stroke="#173a2d" stroke-width="3"') + apron + straps + apocket + tools + tag)
    brows = '<path d="M161 176 Q172 172 183 175 M217 175 Q228 172 239 176" fill="none" stroke="#1f1b1c" stroke-width="4" stroke-linecap="round"></path>'
    mouth = '<path d="M193 239 Q200 244 207 239" fill="none" stroke="#a8554f" stroke-width="3" stroke-linecap="round"></path>'
    pencil = P('M262 178 L290 160 L293 164 L265 182 Z', '#d4a64a') + P('M290 160 L297 157 L293 164 Z', '#3a2a24')
    hm, hs = head('cl', skin, sh, hw=57, jaw=5, eye_kw=dict(scale=1.0, flick=False, lid=2.8, iris='#4a3020'), brows=brows, mouth=mouth, cheeks=0.35)
    front = (P('M132 198 C122 146 152 108 200 108 C250 108 280 146 268 198 L262 186 C258 166 246 152 230 148 C212 144 190 144 172 148 C154 152 144 166 140 186 Z', hair) + pencil +
             P(SANTA_CONE, '#b8232f') + P('M236 74 C262 76 280 92 286 112 C276 102 264 98 254 100 Z', '#8e1b24') +
             P(SANTA_BRIM, '#f4ece2') + '<path d="M136 160 C134 126 266 126 264 160" stroke="#dcd2c2" stroke-width="2" fill="none" stroke-linecap="round"></path>' +
             '<circle cx="288" cy="118" r="11" fill="#f4ece2"></circle><circle cx="285" cy="114" r="4" fill="#ffffff" opacity="0.7"></circle>')
    sil = ['M132 198 C122 146 152 108 200 108 C250 108 280 146 268 198 Z', SANTA_CONE, SANTA_BRIM, circ(288, 118, 11), nk, t, sl, arm, l1, sh1, hd, 'M262 178 L290 160 L297 157 L293 164 L265 182 Z'] + hs
    sil_m = [sl, arm, l1, sh1, hd]
    g = assemble('cl', sil, '', body, hm, front).replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)), 1)
    return fit(tag_arms(g), ground, [hd], [sh1]), XY_GROUND

def cat_eyes(expr, cg, fur):
    """Delta's eyes per expression (front only)."""
    lid = lambda x, d: f'<path d="{d}" stroke="#5a3220" stroke-width="1.8" fill="none" stroke-linecap="round"></path>'
    out = ''
    for x in (-9.5, 9.5):
        if expr in ('happy', 'shy'):
            out += f'<path d="M{x-4.6} -46.5 Q{x} -52.5 {x+4.6} -46.5" stroke="#5a3220" stroke-width="2.2" fill="none" stroke-linecap="round"></path>'
            continue
        big = expr == 'surprise'
        rx, ry = (5.2, 5.8) if big else (4.4, 4.6)
        pr = (1.5, 1.9) if big else (1.8, 3.2)
        g = cg + (1.4 if expr == 'confused' else 0) + (-1.2 if expr == 'smug' else 0)
        out += (f'<ellipse cx="{x}" cy="-48" rx="{rx}" ry="{ry}" fill="#dba23c"></ellipse>'
                f'<ellipse cx="{x+g:.2f}" cy="-47.6" rx="{pr[0]}" ry="{pr[1]}" fill="#1c130f"></ellipse>')
        hl = f'<circle cx="{x+1.4+g:.2f}" cy="-49.4" r="1" fill="#fff"></circle>'
        if expr in ('sad', 'smug'):   # heavy lid: fur over the top half
            out += P(f'M{x-5.6} -54 L{x+5.6} -54 L{x+5.6} -48 Q{x} -46.6 {x-5.6} -48 Z', fur) + lid(x, f'M{x-4.8} -48 Q{x} -46.4 {x+4.8} -48')
        elif expr == 'confused' and x > 0:
            out += P(f'M{x-5.6} -54 L{x+5.6} -54 L{x+5.6} -49.5 Q{x} -48 {x-5.6} -49.5 Z', fur) + lid(x, f'M{x-4.8} -49.5 Q{x} -48 {x+4.8} -49.5')
        else:
            out += lid(x, f'M{x-rx-0.2:g} -{49.5 + (1.4 if big else 0):g} Q{x} -{53.4 + (2 if big else 0):g} {x+rx+0.2:g} -{49.5 + (1.4 if big else 0):g}')
        out += hl if expr not in ('sad', 'smug') else ''
    return out

def cat_mouth(expr):
    S = lambda d, w=1.3: f'<path d="{d}" stroke="#7a4a3a" stroke-width="{w}" fill="none" stroke-linecap="round"></path>'
    return {
        'happy': S('M-4.6 -37 Q-2.3 -34.6 0 -37 Q2.3 -34.6 4.6 -37') + P('M-2.2 -36 Q0 -31.5 2.2 -36 Z', '#e07a80'),
        'surprise': '<ellipse cx="0" cy="-35" rx="1.9" ry="2.4" fill="#7a4a3a"></ellipse>',
        'confused': S('M-3.6 -35.8 Q0 -37 3.8 -36.4'),
        'sad': S('M-4 -35 Q0 -38 4 -35'),
        'smug': S('M-4.6 -37 Q-2.3 -34.6 0 -37 Q2.8 -35.4 5 -38.2'),
    }.get(expr, S('M-4.6 -37 Q-2.3 -34.6 0 -37 Q2.3 -34.6 4.6 -37'))

def delta():
    """Sitting front view, local origin = bottom centre. Sitting height 64 ≈ Xiaoyue's knee."""
    fur, lite, dark, cream, stripe = '#e08a3c', '#f0a65a', '#c06f2a', '#f7e3c4', '#b5622a'
    lk, cg = VIEW['look'], VIEW['gaze'] * 1.5
    body = 'M-27 0 C-32 -16 -28 -34 -17 -42 L17 -42 C28 -34 32 -16 27 0 Z'
    headd = 'M-25 -46 C-25 -60 -14 -68 0 -68 C14 -68 25 -60 25 -46 C25 -34 14 -28 0 -28 C-14 -28 -25 -34 -25 -46 Z'
    earL = 'M-21 -58 C-22 -66 -16 -70 -10 -66 C-13 -63 -16 -60 -21 -58 Z'
    tail = 'M22 -3 C38 -2 40 8 26 9 C10 10 -6 8 -20 4 C-6 4 10 3 22 -3 Z'
    hat = 'M-13 -64 C-10 -78 2 -88 15 -88 C19 -84 18 -78 14 -72 C14 -69 13 -66 12 -64 Z'
    brim = 'M-16 -63 C-16 -69 15 -69 15 -63 C15 -60 -16 -60 -16 -63 Z'
    sil = [tail, body, headd, earL, 'M21 -58 C22 -66 16 -70 10 -66 C13 -63 16 -60 21 -58 Z', hat, brim, circ(17, -88, 4.2)]
    outline = f'<g fill="{OUT}" stroke="{OUT}" stroke-width="3.2" stroke-linejoin="round">' + ''.join(f'<path d="{d}"></path>' for d in sil) + '</g>'
    art = (P(tail, fur) + '<path d="M30 -1 Q33 4 29 7 M20 0 Q22 5 19 8" stroke="' + stripe + '" stroke-width="2" fill="none"></path>' +
           P(body, fur) + P('M-12 -40 C-14 -24 -12 -8 -8 0 L8 0 C12 -8 14 -24 12 -40 Z', cream) +
           ''.join(f'<path d="M{s*29} {y} Q{s*22} {y-2} {s*19} {y+4}" stroke="{stripe}" stroke-width="2.6" fill="none" stroke-linecap="round"></path>' for s in (-1, 1) for y in (-30, -20, -10)) +
           P('M-14 -6 C-14 -1 -6 0 -4 -3 C-4 -8 -12 -10 -14 -6 Z', cream) + P('M14 -6 C14 -1 6 0 4 -3 C4 -8 12 -10 14 -6 Z', cream) +
           P(earL, dark) + P('M21 -58 C22 -66 16 -70 10 -66 C13 -63 16 -60 21 -58 Z', dark) +
           P(headd, fur) + P('M-25 -46 C-25 -56 -19 -63 -10 -66 C-18 -58 -21 -50 -20 -40 C-22 -42 -25 -44 -25 -46 Z', lite) +
           ''.join(f'<path d="M{x} -67 L{x*0.7} -60" stroke="{stripe}" stroke-width="2.4" stroke-linecap="round"></path>' for x in (-5, 0, 5)) +
           tx(P('M-13 -38 C-13 -46 -4 -48 0 -44 C4 -48 13 -46 13 -38 C13 -32 6 -30 0 -32 C-6 -30 -13 -32 -13 -38 Z', cream) +
              P('M-2.4 -42 L2.4 -42 L0 -39.6 Z', '#c98377') +
              cat_mouth(VIEW['expr']), 2.2 * lk) +
           tx(cat_eyes(VIEW['expr'], cg, fur), 1.8 * lk) +
           tx(f'<ellipse cx="-15" cy="-40" rx="4" ry="2.4" fill="#f5a9aa" opacity="{0.95 if VIEW["expr"] in ("shy", "happy") else 0.7}"></ellipse><ellipse cx="15" cy="-40" rx="4" ry="2.4" fill="#f5a9aa" opacity="{0.95 if VIEW["expr"] in ("shy", "happy") else 0.7}"></ellipse>', 1.4 * lk) +
           P('M-14 -30 C-6 -26 6 -26 14 -30 L13 -27 C6 -23 -6 -23 -13 -27 Z', '#b8232f') + '<circle cx="0" cy="-23.5" r="3.2" fill="#d4a64a"></circle><path d="M-1.5 -22.5 L1.5 -22.5" stroke="#8a6a2a" stroke-width="1"></path>' +
           P(hat, '#b8232f') + P('M2 -86 C8 -88 14 -86 16 -82 C12 -80 8 -78 6 -74 Z', '#8e1b24') + P(brim, '#f4ece2') +
           '<circle cx="17" cy="-88" r="4.2" fill="#f4ece2"></circle>')
    return f'<g id="char-dt"><g filter="url(#grain)">{outline}{art}</g></g>'

# ---------------------------------------------------------------- lineup sheet
def main():
    defs = re.search(r'<defs>.*?</defs>', (root/'assets/reference/scene01-approved-v5.svg').read_text(), re.S).group(0)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_inner = re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)
    chars = {'bb': baba(), 'mm': mama(), 'gg': gege(), 'xy': (xy_inner, 566), 'dd': didi(), 'cl': clerk()}
    for cid, (g, ground) in chars.items():
        if cid == 'xy':
            continue
        d = root/f'assets/characters/{cid}'; d.mkdir(parents=True, exist_ok=True)
        (d/f'{cid}-front.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="90 40 260 {ground-30}" width="520" height="{2*(ground-30)}">{defs}{g}</svg>')
    dl = root/'assets/characters/dt'; dl.mkdir(parents=True, exist_ok=True)
    (dl/'dt-front.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-45 -80 90 95" width="360" height="380">{defs}{delta()}</svg>')

    S = 1.32; GROUND = 905
    INFO = {  # id: (hanzi, pinyin, thai, age, scale-to-sheet, x)
        'bb': ('爸爸', 'Bàba', 'คุณพ่อ', '53 ปี', 1.0, 320),
        'mm': ('妈妈', 'Māma', 'คุณแม่', '50 ปี', 1.0, 585),
        'gg': ('哥哥', 'Gēge', 'พี่ชาย', '27 ปี', 1.0, 850),
        'xy': ('小月', 'Xiǎoyuè', 'เสี่ยวเยว่', '24 ปี', 1.0, 1115),
        'dd': ('弟弟', 'Dìdi', 'น้องชาย', '12 ปี', 0.9, 1375),
        'cl': ('店员', 'diànyuán', 'พนักงานร้าน', 'ตัวละครรอง', 1.0, 1720),
    }
    unit_px = UNIT * S
    guides = ''.join(
        f'<line x1="70" x2="1860" y1="{GROUND - i*unit_px:.1f}" y2="{GROUND - i*unit_px:.1f}" stroke="#c99a4a" stroke-width="1.2" stroke-dasharray="6 8" opacity="0.55"/>'
        f'<text x="1878" y="{GROUND - i*unit_px + 6:.1f}" fill="#f2c46d" font-size="20" font-family="EP Pinyin, sans-serif">{i}</text>' for i in range(1, 4))
    guides += f'<line x1="70" x2="1860" y1="{GROUND}" y2="{GROUND}" stroke="#f4ece2" stroke-width="2"/>'
    body, labels = '', ''
    for cid, (hz, py, th, age, k, x) in INFO.items():
        g, ground = chars[cid]
        sc = S * k
        tx, ty = x - 200 * sc, GROUND - ground * sc
        body += f'<ellipse cx="{x}" cy="{GROUND+4}" rx="{70*sc:.0f}" ry="9" fill="#0b1020" opacity="0.45"/>'
        body += f'<g transform="translate({tx:.1f} {ty:.1f}) scale({sc:.3f})">{g}</g>'
        heads = (ground - HEAD_TOP) * sc / unit_px
        labels += (f'<text x="{x}" y="{GROUND+62}" text-anchor="middle" fill="#f4ece2" font-size="40" font-family="EP Hanzi, sans-serif">{hz}</text>'
                   f'<text x="{x}" y="{GROUND+94}" text-anchor="middle" fill="#f2c46d" font-size="22" font-family="EP Pinyin, sans-serif">{py}</text>'
                   f'<text x="{x}" y="{GROUND+124}" text-anchor="middle" fill="#d8d2e6" font-size="22" font-family="EP Thai, sans-serif">{th} · {age} · สูง {heads:.1f} หัว</text>')
    # Delta: real cat size, sitting height ≈ knee of Xiaoyue
    dsc = S * 0.92
    body += f'<ellipse cx="135" cy="{GROUND+3}" rx="{34*dsc:.0f}" ry="7" fill="#0b1020" opacity="0.45"/><g transform="translate(135 {GROUND}) scale({dsc:.3f})">{delta()}</g>'
    labels += (f'<text x="135" y="{GROUND+62}" text-anchor="middle" fill="#f4ece2" font-size="34" font-family="EP Hanzi, sans-serif">德尔塔</text>'
               f'<text x="135" y="{GROUND+94}" text-anchor="middle" fill="#f2c46d" font-size="22" font-family="EP Pinyin, sans-serif">Dé\'ěrtǎ</text>'
               f'<text x="135" y="{GROUND+124}" text-anchor="middle" fill="#d8d2e6" font-size="22" font-family="EP Thai, sans-serif">เดลต้า · แมว</text>')
    knee = GROUND - (566 - 505) * S
    body += f'<line x1="95" x2="1060" y1="{knee:.1f}" y2="{knee:.1f}" stroke="#f6a9bf" stroke-width="1.4" stroke-dasharray="3 6" opacity="0.7"/>' \
            f'<text x="1050" y="{knee-8:.1f}" text-anchor="end" fill="#f6a9bf" font-size="18" font-family="EP Thai, sans-serif">ระดับเข่าเสี่ยวเยว่</text>'
    divider = f'<line x1="1545" x2="1545" y1="220" y2="{GROUND+120}" stroke="#33406c" stroke-width="2" stroke-dasharray="4 8"/>' \
              f'<text x="1720" y="214" text-anchor="middle" fill="#9aa3c0" font-size="22" font-family="EP Thai, sans-serif">ตัวละครรอง (ฉาก 03A)</text>'
    title = ('<text x="70" y="86" fill="#f4ece2" font-size="46" font-family="EP Thai Bold, sans-serif">Character Lineup · EP.01</text>'
             '<text x="70" y="128" fill="#b9b3c9" font-size="24" font-family="EP Thai, sans-serif">มุมหน้าตรง ชุดคริสต์มาสในบ้าน · เส้นประ = หน่วยหัวของเสี่ยวเยว่ · Phase 02 แผ่นที่ 1 · รออนุมัติ</text>')
    bg = '<rect width="1920" height="1080" fill="#161d36"/><rect width="1920" height="1080" filter="url(#paper)" opacity="0.25" style="mix-blend-mode:multiply"/>'
    sheet = bg + title + guides + divider + body + labels
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{defs}{sheet}</svg>'
    (root/'assets/characters/lineup.svg').write_text(svg)
    (root/'src/generated/characters.ts').write_text(
        '// Generated by tools/characters.py — do not edit by hand.\n'
        f'export const LINEUP_SHEET = {json.dumps(defs + sheet)};\n')
    print('ok', {k: v[1] for k, v in chars.items()})

if __name__ == '__main__':
    main()
