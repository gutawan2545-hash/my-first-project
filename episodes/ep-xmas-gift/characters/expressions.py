"""สีหน้าตัวละคร (D) สร้างจากหัวที่อนุมัติแล้ว โดยไม่วาดหน้าใหม่: ปรับคิ้ว ตา ปาก และเติมเปลือกตา/เหงื่อ
EXPRS: base ยิ้มปกติ · happy ดีใจตื่นเต้น · shock ตกใจ · sad ผิดหวัง · awk อึ้งเงียบ · sly เจ้าเล่ห์/สงสัย
ใช้: head_expr('ruoxi', 'shock') -> (back, head)"""
import family_v2 as F

EXPRS = [('base', 'ยิ้มปกติ'), ('happy', 'ดีใจ ตื่นเต้น'), ('shock', 'ตกใจ'), ('sad', 'ผิดหวัง'), ('awk', 'อึ้ง เงียบ'), ('sly', 'เจ้าเล่ห์ สงสัย')]
EYE_T = 'translate(0,-1.5) scale(.9,.82) translate(0,1.5)'
LASH = '#1a1012'
BROW_TF = {'base': '', 'happy': 'translate(0,-1.6)', 'shock': 'translate(0,-3.8)', 'sad': 'translate(0,-1.2) rotate(-12 -14 -12)',
           'awk': 'translate(0,-.6)', 'sly': 'translate(0,1.2) rotate(9 -14 -12)'}

def mir(svg): return f'<g transform="scale(-1,1)">{svg}</g>'

def lid(skin, level):
    """เปลือกตาบนปิดลงมา level: .5 ครึ่งตา (อึ้ง/ผิดหวัง) .7 หรี่ (เจ้าเล่ห์)"""
    y = -9 + 8.6 * level
    one = (f'<path d="M -25,-13 L -2.6,-13 L -3.4,{y + .6:.1f} C -8,{y - 1.6:.1f} -18,{y - 1.6:.1f} -24,{y + .4:.1f} Z" fill="{skin}"/>'
           f'<path d="M -24,{y + .4:.1f} C -18,{y - 1.6:.1f} -8,{y - 1.6:.1f} -3.4,{y + .6:.1f}" fill="none" stroke="{LASH}" stroke-width="1.7" stroke-linecap="round"/>')
    return f'<g transform="{EYE_T}">{one}{mir(one)}</g>'

def happy_eyes():
    one = (f'<path d="M -21.6,-.6 Q -13,-8.6 -4.6,-.6" fill="none" stroke="{LASH}" stroke-width="2.2" stroke-linecap="round"/>'
           f'<path d="M -21.2,-1 L -24.4,-3.4" stroke="{LASH}" stroke-width="1.4" stroke-linecap="round"/>')
    return f'<g transform="{EYE_T}">{one}{mir(one)}</g>'

def mouth(kind, lip, lip_d, male=False):
    w = 1.1 if male else 1
    if kind == 'happy':
        return (f'<path d="M {-8 * w},21.6 Q 0,23.6 {8 * w},21.6 Q {6.6 * w},30.8 0,30.8 Q {-6.6 * w},30.8 {-8 * w},21.6 Z" fill="#7a2c34"/>'
                f'<path d="M {-6.8 * w},22.3 Q 0,24 {6.8 * w},22.3 L {6.2 * w},24.4 Q 0,25.6 {-6.2 * w},24.4 Z" fill="#ffffff"/>'
                f'<path d="M -4,28.2 Q 0,30.2 4,28.2 Q 0,26.8 -4,28.2 Z" fill="{lip}"/>')
    if kind == 'shock':
        return (f'<ellipse cx="0" cy="25.6" rx="{3.8 * w:.1f}" ry="5" fill="#6a2430"/><ellipse cx="0" cy="25.6" rx="{3.8 * w:.1f}" ry="5" fill="none" stroke="{lip}" stroke-width="1.6"/>'
                f'<path d="M -2,28.6 Q 0,29.6 2,28.6" stroke="#c45a68" stroke-width="1.2" fill="none"/>')
    if kind == 'sad':
        return f'<path d="M {-5.6 * w},26.2 Q 0,23.2 {5.6 * w},26.2" fill="none" stroke="{lip_d}" stroke-width="1.8" stroke-linecap="round"/>'
    if kind == 'awk':
        return (f'<path d="M {-5.4 * w},25 L {-2 * w},24.4 L {1.4 * w},25.4 L {5.4 * w},24.6" fill="none" stroke="{lip_d}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == 'sly':
        return (f'<path d="M {-5 * w},25.2 Q 0,26.6 {4 * w},24.2 L {6.6 * w},22.2" fill="none" stroke="{lip_d}" stroke-width="1.7" stroke-linecap="round"/>'
                f'<path d="M -2.6,27.6 Q 0,28.4 2.6,27.6" fill="none" stroke="{lip}" stroke-width="1.2" stroke-linecap="round"/>')
    return ''

SWEAT = '<path d="M 27,-22 C 31,-15 32,-11 28.5,-9 C 25,-11 25.5,-16 27,-22 Z" fill="#cfe6ff" stroke="#9cc4ee" stroke-width=".6"/>'
SPARK = ''.join(f'<path d="M {x},{y} l 1.2,3 l 3,1.2 l -3,1.2 l -1.2,3 l -1.2,-3 l -3,-1.2 l 3,-1.2 Z" fill="#fff6c8"/>' for x, y in ((-34, -30), (32, -36)))

# ---------------------------------------------------------------- หัวแบบ eye_pair (แม่ พ่อ พี่ชาย น้องชาย): สลับฟังก์ชันชั่วคราวตอนสร้างหัว
def _wrap_eye_brow_lips(expr, skin):
    o_eye, o_brow, o_lf, o_lm = F.eye_pair, F.brows, F.lips_f, F.lips_m
    def eye_pair(*a, **k):
        out = o_eye(*a, **k)
        if expr == 'happy': return happy_eyes()
        if expr == 'shock': return f'<g transform="translate(0,-1.5) scale(1.08,1.22) translate(0,1.5)">{out}</g>'
        if expr in ('sad', 'awk'): return out + lid(skin, .45)
        if expr == 'sly': return out + lid(skin, .62)
        return out
    def brows(col, **k):
        out = o_brow(col, **k); tf = BROW_TF[expr]
        if not tf: return out
        one = out[:(len(out) - len('<g transform="scale(-1,1)"></g>')) // 2]
        return f'<g transform="{tf}">{one}</g>' + mir(f'<g transform="{tf}">{one}</g>')
    def lips_f(sk, **k):
        return o_lf(sk, **k) if expr == 'base' else mouth(expr, sk['lip'], sk['lip_d'])
    def lips_m(sk, kind='smile'):
        return o_lm(sk, kind) if expr == 'base' else mouth(expr, sk['lip'], sk['lip_d'], male=True)
    F.eye_pair, F.brows, F.lips_f, F.lips_m = eye_pair, brows, lips_f, lips_m
    return lambda: (setattr(F, 'eye_pair', o_eye), setattr(F, 'brows', o_brow), setattr(F, 'lips_f', o_lf), setattr(F, 'lips_m', o_lm))

# ---------------------------------------------------------------- หัวรั่วซี (หน้าเจ้าสาวรอบ 2): แก้ตามเครื่องหมายในสตริง
def _ruoxi(expr):
    h = F._small_eyes(F._HH)
    if expr != 'base':
        b0 = h.index('<!-- soft straight brows -->'); b1 = h.index(f'<g transform="{EYE_T}">')
        brow_block = h[b0:b1].split('\n')
        paths = [l for l in brow_block if l.strip().startswith('<path')]
        L, R = paths[0], paths[1]
        tf = BROW_TF[expr]
        new_brows = f'<g transform="{tf}">{L}</g><g transform="scale(-1,1)"><g transform="{tf}"><g transform="scale(-1,1)">{R}</g></g></g>'
        h = h[:b0] + new_brows + '\n' + h[b1:]
        e0 = h.index(f'<g transform="{EYE_T}">'); e1 = h.index('<!-- beauty mark')
        eyes = h[e0:e1]
        if expr == 'happy': eyes = happy_eyes()
        elif expr == 'shock': eyes = eyes.replace(EYE_T, 'translate(0,-1.5) scale(1.0,1.08) translate(0,1.5)', 1)
        elif expr in ('sad', 'awk'): eyes = eyes + lid('#fbe2cf', .45)
        elif expr == 'sly': eyes = eyes + lid('#fbe2cf', .62)
        h = h[:e0] + eyes + h[e1:]
        m0 = h.index('<!-- lips:'); m1 = h.index('<!-- crown:')
        h = h[:m0] + mouth(expr, '#d97884', '#9a4052') + '\n' + h[m1:]
    head = h.replace('b2face', 'rx2face').replace('b2eyeL', 'rx2eyeL').replace('b2eyeR', 'rx2eyeR') + F.RX_BOW
    return f'<g>{F._HB}</g>', f'<g>{head}</g>'

SKIN = {'mom': F.SK_F['b'], 'dad': F.SK_M['b'], 'yuchen': F.SK_M['b'], 'xiaoyu': F.SK_K['b']}
HEADS = {'mom': F.head_mom, 'dad': F.head_dad, 'yuchen': F.head_yuchen, 'xiaoyu': F.head_kid}

def head_expr(key, expr):
    if key == 'ruoxi':
        back, head = _ruoxi(expr)
    else:
        restore = _wrap_eye_brow_lips(expr, SKIN[key])
        try: back, head = HEADS[key]()
        finally: restore()
    extra = ''
    if expr == 'awk': extra = SWEAT
    if expr == 'happy': extra = SPARK
    if expr == 'shock': extra = '<path d="M -36,-44 l -5,-5 M -38,-36 l -7,-2 M 36,-44 l 5,-5 M 38,-36 l 7,-2" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>'
    return back, head + extra
