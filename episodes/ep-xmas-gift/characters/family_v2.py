"""EP.01 คริสต์มาส · ออกแบบตัวละครใหม่ทั้งชุด (Character Redesign — Final Revision ของผู้ใช้)
ระบบลายเส้นเดิมของช่อง: การ์ตูน 2D cut-out ไม่มีเส้นขอบรอบตัว เงาบล็อกสี 2-3 ระดับ แสงกลางจากซ้าย หน้าตรง
ยกระดับรายละเอียดเท่าเจ้าสาวรอบ 2 (bride_v2) ขึ้นไป: ตามีหลายชั้น ขนตาบนล่าง จมูกมีเงา ปากสองโทนมีเงาฉ่ำ ผมมีปอยและเส้นผม
ร่างกายใช้เส้นโค้ง ไม่ใช่สี่เหลี่ยม เสื้อไหมพรมมีลายถัก Fair Isle รอยพับ และขอบยาง
ชื่อจีนใหม่: 林志远 พ่อ · 苏婉晴 แม่ · 林宇辰 พี่ชาย · 林若曦 รั่วซี · 林小宇 น้องชาย · 德尔塔 แมวเดลต้า"""

# ---------------------------------------------------------------- สีผิว (ขาวอมชมพูเป็นธรรมชาติ ไม่ซีด) และผม
SK_F = dict(b='#fde2d4', s='#f3c6b4', d='#e2a796', l='#fff2ea', blush='#f6a0a0', lip='#e27d8c', lip_d='#c25c6e', crease='#e3a898')
SK_M = dict(b='#fadfcd', s='#eec2a9', d='#daa48b', l='#fff0e4', blush='#f0a090', lip='#cf8578', lip_d='#a85c56', crease='#d9a08a')
SK_K = dict(b='#fee4d6', s='#f4c8b5', d='#e4aa96', l='#fff3eb', blush='#f8968e', lip='#e48a8c', lip_d='#c06470', crease='#e6aa98')
HAIR_BLACK = ('#16121a', '#3a3242', '#0c0a10', '#5a5066')        # กลาง แสง เงา ประกายเงา
HAIR_SOFT = ('#241a1e', '#4c3a40', '#140e12', '#6e5a60')         # ดำอมน้ำตาลเข้ม (คุณแม่)
HAIR_GRAYING = ('#1a181e', '#2e2a34', '#0e0c12', '#8a8690')

def mir(svg, fill_map=None):
    """กระจกซ้าย-ขวา สำหรับชิ้นที่วาดฝั่งซ้ายภาพ แล้วเปลี่ยนสีฝั่งขวาเป็นโทนเงาได้"""
    if fill_map:
        for a, b in fill_map.items(): svg = svg.replace(a, b)
    return f'<g transform="scale(-1,1)">{svg}</g>'

# ================================================================ ใบหน้า
FACES = {
    'ruoxi': 'M -30,-14 C -30,-46 30,-46 30,-14 L 29,5 C 27,21 13,38 0,41 C -13,38 -27,21 -29,5 Z',
    'mom':   'M -30,-14 C -30,-45 30,-45 30,-14 L 29,6 C 27,22 14,37 0,40 C -14,37 -27,22 -29,6 Z',
    'yuchen': 'M -31,-14 C -31,-47 31,-47 31,-14 L 31,4 C 30,20 16,37 0,43 C -16,37 -30,20 -31,4 Z',
    'dad':   'M -32,-14 C -32,-46 32,-46 32,-14 L 32,6 C 31,22 19,37 0,43 C -19,37 -31,22 -32,6 Z',
    'kid':   'M -31,-12 C -31,-43 31,-43 31,-12 L 30,8 C 28,23 15,36 0,38 C -15,36 -28,23 -30,8 Z',
}

def face_base(cid, sk, shape, male=False):
    fp = FACES[shape]
    neck_w = 9.5 if male else 8
    o = [f'<clipPath id="{cid}"><path d="{fp}"/></clipPath>',
         f'<path d="M -{neck_w},18 L {neck_w},18 L {neck_w + .5},54 L -{neck_w + .5},54 Z" fill="{sk["s"]}"/>',
         f'<path d="M -{neck_w},26 C -4,36 4,36 {neck_w},26 L {neck_w},40 Q 0,34 -{neck_w},44 Z" fill="{sk["d"]}" opacity=".75"/>',   # เงาใต้คาง
         f'<path d="{fp}" fill="{sk["b"]}"/>',
         f'<g clip-path="url(#{cid})">',
         f'<path d="M 15,-34 C 29,-28 33,-14 31,4 C 29,22 14,39 0,42 C 11,33 19,20 20,4 C 21,-10 19,-22 15,-34 Z" fill="{sk["s"]}"/>',   # แก้มฝั่งไกลแสง
         f'<path d="M 24,-26 L 34,-26 L 34,10 C 32,6 29,-2 26,-10 Z" fill="{sk["d"]}" opacity=".8"/>',                              # ขมับ
         f'<path d="M -34,-24 L -23,-24 L -26,-8 L -34,-6 Z" fill="{sk["l"]}" opacity=".7"/>',
         f'<path d="M -32,-12 C -32,-30 -27,-38 -21,-41 C -27,-32 -28,-20 -28,-10 L -27,6 C -26,18 -20,28 -14,34 C -22,30 -28,20 -30,6 Z" fill="{sk["l"]}"/>',  # ขอบหน้าโดนแสง
         f'<path d="M -9,37 C -4,40 4,40 9,37 C 5,41 -5,41 -9,37 Z" fill="{sk["s"]}" opacity=".7"/>',
         '</g>']
    return ''.join(o)

def nose(sk, male=False):
    w = 1.15 if male else 1
    return (f'<path d="M {2 * w},2 C {3.6 * w},7 {5.4 * w},12 {4.6 * w},15.4 L {1 * w},16.4 C {3 * w},14 {3.2 * w},10 {2 * w},2 Z" fill="{sk["s"]}" opacity=".95"/>'   # เงาข้างจมูก
            f'<path d="M -{3 * w},15.6 C -{1.6 * w},16.8 {1.6 * w},16.8 {3 * w},15.6" fill="none" stroke="{sk["d"]}" stroke-width=".9" stroke-linecap="round"/>'
            f'<ellipse cx="-.6" cy="12.6" rx="{1.1 * w}" ry=".7" fill="#ffffff" opacity=".55"/>')

def blush(sk, op=.42, lines=True, y=11.6, rx=7):
    o = f'<ellipse cx="-17.5" cy="{y}" rx="{rx}" ry="3.2" fill="{sk["blush"]}" opacity="{op}"/><ellipse cx="17.5" cy="{y}" rx="{rx}" ry="3.2" fill="{sk["blush"]}" opacity="{op * .9:.2f}"/>'
    if lines:   # เส้นแก้มแดงเล็ก ๆ แบบการ์ตูนจีน
        o += ''.join(f'<path d="M {x},{y - 1.6} l -1.4,2.8" stroke="#ef8e90" stroke-width=".7" stroke-linecap="round" opacity=".7"/>' for x in (-20.5, -17.5, -14.5, 14.5, 17.5, 20.5))
    return o

def eye_pair(cid, iris_c, iris_d, *, r=5.1, size=1.0, lift=0.0, lashes_up=4, lashes_low=3, wing=4.2, shadow=None, aegyo=None,
             crease='#d9a08a', lash='#1a1012', male=False, round_=False):
    """ตาทั้งคู่: ทรงตา ตาดำไล่สองโทน รูม่านตา ประกาย 3 จุด เส้นขนตาบนหนามีหาง ขนตาบนล่าง ชั้นตา อายแชโดว์ ถุงใต้ตาแบบ aegyo-sal"""
    s = size
    h_top = (-8.8 if not male else -7.6) * s - lift * .5
    h_bot = (3.0 if not male else 2.2) * s * (1.15 if round_ else 1)
    shape = f'M -22.2,{-1.6 - lift} C -18.6,{h_top} -8.2,{h_top - .2} -4.2,-1.2 C -8.2,{h_bot} -18,{h_bot + .2} -22.2,{-1.6 - lift} Z'
    o = [f'<clipPath id="{cid}L"><path d="{shape}"/></clipPath>', f'<clipPath id="{cid}R"><path d="{shape}" transform="scale(-1,1)"/></clipPath>']
    one = []
    if shadow:   # อายแชโดว์ไล่สองชั้น
        one.append(f'<path d="M -23.4,{-1.4 - lift} C -19,{h_top - 4.6} -7.6,{h_top - 4.8} -3.4,-2 C -7.6,{h_top - 1.2} -19,{h_top - 1} -23.4,{-1.4 - lift} Z" fill="{shadow}" opacity=".55"/>')
        one.append(f'<path d="M -23,{-1 - lift} C -19,{h_top - 2.2} -8,{h_top - 2.4} -3.8,-1.6 C -8,{h_top} -19,{h_top + .2} -23,{-1 - lift} Z" fill="{shadow}" opacity=".7"/>')
    if aegyo:
        one.append(f'<path d="M -21,{2.6} C -16,{h_bot + 4.4} -9,{h_bot + 4.4} -5,{2.2} C -9,{h_bot + 2.4} -16,{h_bot + 2.4} -21,{2.6} Z" fill="{aegyo}" opacity=".8"/>')
    one.append(f'<path d="M -20.8,{h_top + 1.6} C -16,{h_top - 2.2} -9.4,{h_top - 2.4} -5.6,{h_top + 1.2}" fill="none" stroke="{crease}" stroke-width="1"/>')   # ชั้นตา
    one.append(f'<path d="{shape}" fill="#fdf7f1"/>')
    one.append(f'<path d="M -22.2,{-1.6 - lift} C -18.6,{h_top} -8.2,{h_top - .2} -4.2,-1.2 L -5,-.4 C -9,{h_top + 2.6} -18,{h_top + 2.6} -21.4,{-.4 - lift} Z" fill="#e8d6d2" opacity=".6"/>')  # เงาเปลือกบนตัวตาขาว
    side = 'L'
    ix = -13.1
    one.append(f'<g clip-path="url(#{cid}{side})"><circle cx="{ix}" cy="-1.1" r="{r}" fill="{iris_c}"/>'
               f'<path d="M {ix - r},-1.1 A{r},{r} 0 0,1 {ix + r},-1.1 Z" fill="{iris_d}"/>'
               f'<circle cx="{ix}" cy="-1.1" r="{r * .46:.2f}" fill="#0c0606"/>'
               f'<path d="M {ix - r * .7:.2f},{1.6} A{r * .8:.2f},{r * .8:.2f} 0 0,0 {ix + r * .7:.2f},1.6" fill="none" stroke="#ffffff" stroke-width=".7" opacity=".35"/>'
               f'<circle cx="{ix - 1.8:.2f}" cy="-3.1" r="{1.55 * (r / 5.1):.2f}" fill="#fff"/><circle cx="{ix + 2:.2f}" cy="1.2" r=".85" fill="#ffe8d8"/>'
               f'<circle cx="{ix + 1.6:.2f}" cy="-3.8" r=".5" fill="#fff"/></g>')
    # เส้นขนตาบน + หาง
    one.append(f'<path d="M -23.2,{-1.4 - lift} C -19,{h_top - 1} -8.4,{h_top - 1.2} -3.7,-1.4 L -4.8,-.5 C -9,{h_top + 2} -17.8,{h_top + 2.2} -21.6,{-.2 - lift} Z" fill="{lash}"/>')
    if wing:
        one.append(f'<path d="M -22,{-1.2 - lift} L {-22 - wing * 1.4:.1f},{-5.4 - lift - wing * .3:.1f} L {-22 - wing * .9:.1f},{-1.8 - lift} L -22.4,{.6 - lift} Z" fill="{lash}"/>')
    tips = [(-21.2, -3.6, -25, -6.4), (-19, -5.6, -22.2, -9), (-16.2, -6.9, -18.4, -10.4), (-12.8, -7.6, -13.8, -10.8), (-9.4, -7.2, -9.6, -9.8)][:lashes_up]
    for x0, y0, x1, y1 in tips:
        one.append(f'<path d="M {x0},{y0 * s - lift * .6:.1f} Q {x0 - .4:.1f},{(y0 + y1) / 2 * s - lift * .6 - .6:.1f} {x1},{y1 * s - lift * .6:.1f}" fill="none" stroke="{lash}" stroke-width="1.2" stroke-linecap="round"/>')
    one.append(f'<path d="M -20.4,{h_bot - .4:.1f} C -15.8,{h_bot + 1.8:.1f} -10,{h_bot + 1.8:.1f} -5.6,{.8}" fill="none" stroke="#b9827a" stroke-width=".85"/>')   # ขอบตาล่าง
    for x in (-20, -17.6)[:lashes_low]:
        one.append(f'<path d="M {x},{h_bot + .4:.1f} l -1.2,1.6" stroke="{lash}" stroke-width=".6" stroke-linecap="round" opacity=".6"/>')
    left = ''.join(one)
    right = left
    o.append(left)
    o.append(f'<g transform="scale(-1,1)">{right}</g>')
    return f'<g transform="translate(0,-1.5) scale(.9,.82) translate(0,1.5)">' + ''.join(o) + '</g>'

def brows(col, *, inner=-11.6, outer=-12.8, arch=2.2, t=1.9, male=False, x0=-23, x1=-5.6):
    th = t * (1.35 if male else 1)
    p = (f'M {x0},{outer + .6} C {x0 + 5.6},{outer - arch} {x1 - 5},{inner - arch * .7:.1f} {x1},{inner} '
         f'L {x1 + .2},{inner + th:.1f} C {x1 - 5},{inner - arch * .7 + th:.1f} {x0 + 5.6},{outer - arch + th:.1f} {x0 + .6},{outer + .6 + th * .7:.1f} Z')
    hair = ''.join(f'<path d="M {x1 - 2 - i * 1.6:.1f},{inner + th - .2:.1f} l -1,-2" stroke="{col}" stroke-width=".6" opacity=".6"/>' for i in range(3))
    one = f'<path d="{p}" fill="{col}"/>{hair}'
    return one + f'<g transform="scale(-1,1)">{one}</g>'

def lips_f(sk, smile=1.0, open_=0.0):
    up = (f'<path d="M -6.6,22.6 C -4.4,20.6 -1.8,20.2 0,21.6 C 1.8,20.2 4.4,20.6 6.6,22.6 Q 0,23.4 -6.6,22.6 Z" fill="{sk["lip_d"]}"/>')
    lo = (f'<path d="M -6.6,22.6 Q 0,23.4 6.6,22.6 C 5.4,26.4 2.6,27.6 0,27.6 C -2.6,27.6 -5.4,26.4 -6.6,22.6 Z" fill="{sk["lip"]}"/>'
          f'<path d="M -6.6,22.6 Q 0,23.6 6.6,22.6" fill="none" stroke="#a8485a" stroke-width=".8"/>'
          f'<path d="M -6.6,22.6 l -1.1,-{.9 * smile:.1f} M 6.6,22.6 l 1.1,-{.9 * smile:.1f}" stroke="#c0606e" stroke-width=".8" stroke-linecap="round"/>'
          f'<ellipse cx="-1.6" cy="25" rx="2" ry=".8" fill="#ffffff" opacity=".6"/><ellipse cx="2.2" cy="25.6" rx=".8" ry=".4" fill="#ffffff" opacity=".45"/>')
    return up + lo

def lips_m(sk, kind='smile'):
    if kind == 'smirk':   # ยิ้มมุมปากขี้เล่น ยกข้างเดียว
        return (f'<path d="M -6.4,24 Q -1,25.6 5,22.8 L 7.6,20.6" fill="none" stroke="{sk["lip_d"]}" stroke-width="1.6" stroke-linecap="round"/>'
                f'<path d="M -3.2,27.2 Q 0,28.4 3.4,27" fill="none" stroke="{sk["lip"]}" stroke-width="1.4" stroke-linecap="round"/>'
                f'<path d="M 8.6,19.6 Q 9.6,21.6 8.8,23" fill="none" stroke="{sk["s"]}" stroke-width=".9"/>')
    if kind == 'grin':    # เด็กยิ้มกว้างเห็นฟัน
        return (f'<path d="M -8,21.6 Q 0,23.4 8,21.6 Q 6.4,30 0,30 Q -6.4,30 -8,21.6 Z" fill="#7a2c34"/>'
                f'<path d="M -6.8,22.3 Q 0,23.9 6.8,22.3 L 6.2,24.4 Q 0,25.4 -6.2,24.4 Z" fill="#ffffff"/>'
                f'<path d="M -3.8,27.6 Q 0,29.4 3.8,27.6 Q 0,26.4 -3.8,27.6 Z" fill="{sk["lip"]}"/>')
    return (f'<path d="M -7,23.2 Q 0,26.2 7,23.2" fill="none" stroke="{sk["lip_d"]}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M -3.4,27.2 Q 0,28.4 3.4,27.2" fill="none" stroke="{sk["lip"]}" stroke-width="1.4" stroke-linecap="round"/>')

def ear(sk, male=False):
    one = f'<path d="M -30,-8 C -37,-11 -38,6 -31,10 Z" fill="{sk["s"]}"/><path d="M -31.6,-4 C -34.6,-4 -35,3 -32,5" fill="none" stroke="{sk["d"]}" stroke-width=".9"/>'
    return one + mir(one, {sk['s']: sk['d']})

# ================================================================ ทรงผม
def hair_ruoxi(c, bow=True):
    """รั่วซี: ผมดำยาวตรงถึงเอว แสกข้างเล็กน้อย ปอยข้างหน้ากรอบหน้า โบแดงเล็ก ๆ ข้างหนึ่ง"""
    m, l, d, sh = c
    back = (f'<path d="M -39,-6 C -42,-46 -22,-64 0,-64 C 22,-64 42,-46 39,-6 L 50,120 L 52,176 L 40,186 L 30,180 L 20,190 L 8,182 L -4,190 L -16,182 L -28,190 L -40,182 L -52,176 L -50,120 Z" fill="{m}"/>'
            f'<path d="M -39,-6 L -50,120 L -52,176 L -44,180 L -42,120 L -33,0 Z" fill="{l}" opacity=".7"/>'
            f'<path d="M 39,-6 L 50,120 L 52,176 L 44,180 L 42,120 L 33,0 Z" fill="{d}"/>'
            + ''.join(f'<path d="M {x},40 C {x + 1},90 {x - 1},140 {x + 1},{176 + (x % 3)}" fill="none" stroke="{l}" stroke-width=".8" opacity=".5"/>' for x in (-36, -26, -14, 12, 24, 34)))
    front = (f'<path d="M -39,-6 C -42,-46 -22,-64 0,-64 C 22,-64 42,-46 39,-6 L 32,-6 C 31,-22 22,-36 6,-41 C -2,-34 -14,-28 -22,-20 C -26,-16 -29,-10 -31,-6 Z" fill="{m}"/>'
             # หน้าม้าบาง ๆ ปอยปัดข้าง (ไม่ใช่หน้าม้าตัดตรง)
             f'<path d="M 6,-41 C -4,-34 -16,-28 -24,-18 C -22,-26 -12,-36 0,-41 Z" fill="{d}" opacity=".9"/>'
             f'<path d="M 6,-41 C 20,-36 28,-24 31,-8 C 26,-20 18,-31 6,-41 Z" fill="{d}"/>'
             f'<path d="M -30,-40 C -22,-54 -10,-60 0,-61 C -10,-56 -20,-49 -26,-36 Z" fill="{sh}"/>'                            # ประกายผม
             f'<path d="M -27,-30 C -20,-44 -8,-52 4,-54" fill="none" stroke="{sh}" stroke-width=".8" opacity=".7"/>'
             f'<path d="M 12,-58 C 22,-54 30,-44 34,-30" fill="none" stroke="{l}" stroke-width=".8" opacity=".6"/>'
             # ปอยผมกรอบหน้าสองข้าง ยาวลงถึงคาง แล้วม่านผมยาวลงบนไหล่
             f'<path d="M -31,-8 C -32,8 -31,22 -26,36 C -30,36 -34,30 -35,22 C -36,10 -35,-2 -33,-8 Z" fill="{m}"/>'
             f'<path d="M 31,-8 C 32,8 31,22 26,36 C 30,36 34,30 35,22 C 36,10 35,-2 33,-8 Z" fill="{d}"/>'
             f'<path d="M -39,-8 L -30,-8 C -28,30 -28,90 -26,170 L -33,178 L -42,170 C -43,90 -42,30 -39,-8 Z" fill="{m}"/>'
             f'<path d="M -37,4 L -34.6,4 C -35,60 -35,120 -34,164 L -36.4,166 C -37,120 -37.4,60 -37,4 Z" fill="{sh}" opacity=".8"/>'
             f'<path d="M 39,-8 L 30,-8 C 28,30 28,90 26,170 L 33,178 L 42,170 C 43,90 42,30 39,-8 Z" fill="{d}"/>'
             f'<path d="M 35,6 L 37,6 C 37,60 37.4,120 37,164 L 35,166 C 34.6,120 35,60 35,6 Z" fill="{m}"/>'
             + ''.join(f'<path d="M {x},10 C {x + .6},60 {x - .4},120 {x + .4},166" fill="none" stroke="{l}" stroke-width=".6" opacity=".55"/>' for x in (-38.4, -31.4, 31.6, 38.6)))
    if bow:
        front += ('<g transform="translate(25,-50) rotate(18)"><path d="M 0,0 C -10,-8 -12,6 0,2 C 12,6 10,-8 0,0 Z" fill="#b8263a"/>'
                  '<path d="M 0,0 C -10,-8 -11,-1 -6,1 Z" fill="#d8404e"/><circle r="2.2" fill="#8e1a2c"/><path d="M -1,2 L -4,10 M 1,2 L 4,9" stroke="#b8263a" stroke-width="1.6"/></g>')
    return back, front

def hair_mom(c):
    """คุณแม่: ผมประบ่าลอนเล็กน้อย แสกข้าง ทันสมัย"""
    m, l, d, sh = c
    wave = lambda s, col: (f'<path d="M {s * 34},-6 C {s * 44},14 {s * 38},30 {s * 46},48 C {s * 50},60 {s * 44},70 {s * 36},72 L {s * 22},70 '
                           f'C {s * 30},56 {s * 24},40 {s * 28},22 C {s * 29},10 {s * 28},0 {s * 30},-6 Z" fill="{col}"/>'
                           f'<path d="M {s * 40},6 C {s * 46},24 {s * 38},40 {s * 44},58" fill="none" stroke="{l}" stroke-width="1.1" opacity=".7"/>')
    back = f'<path d="M -38,-6 C -40,-45 -21,-63 0,-63 C 21,-63 40,-45 38,-6 L 42,52 L -42,52 Z" fill="{m}"/>' + wave(-1, m) + wave(1, d)
    front = (f'<path d="M -38,-6 C -40,-45 -21,-63 0,-63 C 21,-63 40,-45 38,-6 L 32,-6 C 30,-24 18,-36 -6,-39 C -18,-34 -28,-24 -32,-6 Z" fill="{m}"/>'
             f'<path d="M -6,-39 C 12,-38 26,-28 32,-10 C 24,-24 10,-32 -6,-39 Z" fill="{d}"/>'
             f'<path d="M -28,-44 C -20,-55 -8,-59 2,-58 C -8,-54 -18,-48 -24,-40 Z" fill="{sh}"/>'
             f'<path d="M -6,-39 C -16,-36 -26,-28 -31,-14" fill="none" stroke="{l}" stroke-width=".9" opacity=".7"/>'
             f'<path d="M -32,-8 C -36,8 -34,24 -28,36 C -33,34 -36,26 -36,16 C -36,4 -35,-4 -34,-8 Z M 32,-8 C 36,8 34,24 28,36 C 33,34 36,26 36,16 C 36,4 35,-4 34,-8 Z" fill="{m}"/>')
    return back, front

def hair_yuchen(c):
    """อวี่เฉิน: ทรงทันสมัยแบบพระเอกซีรีส์จีน ด้านบนมีวอลุ่ม หน้าม้าปัดเฉียงเป็นปอย เห็นหน้าผากบางส่วน ด้านข้างสั้นเรียบ"""
    m, l, d, sh = c
    return (f'<path d="M -34,-8 C -38,-44 -22,-66 2,-66 C 26,-66 40,-46 35,-8 L 32,-14 C 31,-24 28,-32 22,-36 C 20,-30 18,-26 15,-23 C 14,-28 12,-33 9,-36 C 2,-36 -6,-33 -12,-28 C -14,-24 -16,-20 -18,-18 C -19,-22 -20,-26 -21,-28 C -26,-26 -30,-20 -31,-14 Z" fill="{m}"/>'
            f'<path d="M 26,-38 C 18,-24 6,-16 -8,-13 C -4,-20 2,-26 8,-30 C 0,-28 -8,-24 -14,-19 C -8,-30 6,-38 26,-38 Z" fill="{m}"/>'                          # ปอยหน้าม้าตกเฉียงลงหน้าผาก
            f'<path d="M 26,-38 C 18,-24 6,-16 -8,-13 C 6,-20 16,-28 22,-36 Z" fill="{d}"/><path d="M 20,-34 C 12,-26 4,-21 -4,-18" fill="none" stroke="{l}" stroke-width=".8" opacity=".8"/>'
            f'<path d="M -24,-52 C -14,-62 2,-64 14,-60 C 2,-58 -10,-52 -18,-44 Z" fill="{sh}"/>'
            f'<path d="M -28,-40 C -18,-54 0,-58 16,-54 M -22,-34 C -12,-46 4,-50 20,-46 M 6,-62 C 18,-60 28,-52 32,-40" fill="none" stroke="{l}" stroke-width=".9" opacity=".75"/>'
            f'<path d="M -34,-8 L -31,-22 L -30,-6 Z" fill="{m}"/><path d="M 35,-8 L 32,-24 L 31,-6 Z" fill="{d}"/>'
            f'<path d="M 30,-40 C 36,-34 37,-24 36,-14 L 33,-18 C 33,-26 32,-34 30,-40 Z" fill="{d}"/>')

def hair_dad(c):
    """คุณพ่อ: แสกข้างเรียบร้อยทันสมัย ผมดำแซมเทาที่จอนและด้านข้าง"""
    m, l, d, gray = c
    return (f'<path d="M -34,-10 C -37,-44 -20,-62 2,-62 C 24,-62 38,-46 35,-10 L 32,-20 C 29,-34 18,-42 4,-44 C -8,-44 -18,-38 -24,-30 L -31,-18 Z" fill="{m}"/>'
            f'<path d="M -24,-30 C -14,-44 4,-48 22,-44 C 6,-44 -10,-40 -20,-30 Z" fill="{l}"/>'
            f'<path d="M -18,-50 C -8,-57 8,-58 20,-54 M -22,-42 C -10,-50 6,-52 22,-48" fill="none" stroke="{l}" stroke-width=".9" opacity=".8"/>'

            f'<path d="M -34,-10 L -31,-20 L -30,-2 Z M 35,-10 L 32,-20 L 31,-2 Z" fill="{gray}"/>'
            f'<path d="M -33,-22 C -32,-14 -31,-10 -30,-6 M 34,-22 C 33,-14 32,-10 31,-6" stroke="#b6b0ba" stroke-width="1.2"/>')

def hair_kid(c):
    """เสี่ยวอวี่: ผมดำสั้นทรงธรรมชาติ ยุ่งนิด ๆ ปอยชี้ขึ้นหนึ่งปอยแบบทะเล้น"""
    m, l, d, sh = c
    return (f'<path d="M -34,-8 C -38,-44 -20,-62 0,-62 C 20,-62 38,-44 34,-8 L 31,-14 C 28,-22 22,-26 14,-27 L 10,-18 L 6,-28 L -2,-18 L -6,-28 C -16,-27 -26,-22 -31,-14 Z" fill="{m}"/>'
            f'<path d="M 6,-61 C 8,-68 12,-71 16,-70 C 14,-67 13,-64 13,-60 Z M -4,-62 C -4,-67 -1,-70 2,-70 C 1,-67 1,-64 2,-61 Z" fill="{m}"/>'
            f'<path d="M -24,-48 C -14,-56 -2,-58 8,-57 C -2,-53 -12,-48 -18,-40 Z" fill="{sh}"/>'
            f'<path d="M 6,-28 L 10,-18 L 14,-27 L 11,-22 Z" fill="{d}"/>'
            f'<path d="M -34,-8 L -31,-18 L -30,-4 Z M 34,-8 L 31,-18 L 30,-4 Z" fill="{m}"/>')

GLASSES = ('<g fill="none" stroke="#9aa2ae" stroke-width="1.3"><path d="M -24,-7.6 L -5.4,-7.6 C -5,-2 -6,2.6 -8,3.2 L -21,3.2 C -23.4,2.4 -24.4,-2 -24,-7.6 Z"/>'
           '<path d="M 24,-7.6 L 5.4,-7.6 C 5,-2 6,2.6 8,3.2 L 21,3.2 C 23.4,2.4 24.4,-2 24,-7.6 Z"/><path d="M -5.4,-5 Q 0,-7 5.4,-5 M -24,-6 L -31,-8 M 24,-6 L 31,-8"/></g>'
           '<path d="M -22,-6 L -15,-6 L -20,1 Z M 7,-6 L 14,-6 L 9,1 Z" fill="#ffffff" opacity=".22"/>')

# ================================================================ หัวตัวละคร (คืนค่า back, head)
# ผู้ใช้สั่ง: หน้ารั่วซีให้เหมือนหน้าเจ้าสาวรอบ 2 ในคลิปงานแต่งทุกอย่าง (bride_v2) เอามงกุฎและผ้าคลุมออก ใส่โบแดงเล็กแทน
import os as _os, sys as _sys, re as _re
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'ep-wedding-ring', 'characters'))
import bride_v2 as _B2
_HB = _re.search(r'<g id="b2back">(.*?)</g>', _B2.HEAD, _re.S).group(1)
_HB = '\n'.join(l for l in _HB.split('\n') if 'fill="#ffffff"' not in l)          # เอาผ้าคลุมออก
_HH = _re.search(r'<g id="b2head">(.*)</g>', _B2.HEAD, _re.S).group(1)
_HH = _re.sub(r'\s*<!-- thin silver tiara.*?(?=<g>)', '\n', _HH, flags=_re.S)          # เอามงกุฎออก เหลือต่างหู
RX_DEFS = (f'<clipPath id="rx2face"><path d="{_B2.FACE}"/></clipPath><clipPath id="rx2eyeL"><path d="{_B2.EYE_L}"/></clipPath>'
           f'<clipPath id="rx2eyeR"><path d="{_B2.EYE_R}"/></clipPath>')
RX_BOW = ('<g transform="translate(25,-50) rotate(18)"><path d="M 0,0 C -10,-8 -12,6 0,2 C 12,6 10,-8 0,0 Z" fill="#b8263a"/>'
          '<path d="M 0,0 C -10,-8 -11,-1 -6,1 Z" fill="#d8404e"/><circle r="2.2" fill="#8e1a2c"/><path d="M -1,2 L -4,10 M 1,2 L 4,9" stroke="#b8263a" stroke-width="1.6"/></g>')

def _small_eyes(h):   # ย่อส่วนตา (อายแชโดว์ ชั้นตา ตา ขนตา ขอบตาล่าง) ของหน้าเจ้าสาวรอบ 2
    i = h.index('<path d="M -21.4,-3 C'); j = h.index('<!-- beauty mark')
    return h[:i] + '<g transform="translate(0,-1.5) scale(.9,.82) translate(0,1.5)">' + h[i:j] + '</g>' + h[j:]

def head_ruoxi(expr='smile'):
    head = _small_eyes(_HH).replace('b2face', 'rx2face').replace('b2eyeL', 'rx2eyeL').replace('b2eyeR', 'rx2eyeR') + RX_BOW
    return f'<g>{_HB}</g>', f'<g>{head}</g>'

def head_ruoxi_old(expr='smile'):
    sk = SK_F; hb, hf = hair_ruoxi(HAIR_BLACK)
    face = face_base('rxF', sk, 'ruoxi') + blush(sk, .4) + nose(sk)
    eyes = eye_pair('rxE', '#5a3428', '#2a1410', r=5.3, size=1.04, lift=.3, lashes_up=5, lashes_low=3, wing=4.6, shadow='#e9a6a8', aegyo='#fff1ec', crease='#e0a092')
    head = f'<g transform="scale(.9 1.02)">{ear(sk)}{face}{brows("#2a1c1e", inner=-12, outer=-12.4, arch=2.6, t=1.7)}{eyes}{lips_f(sk)}{hf}</g>'
    return f'<g transform="scale(.9 1.02)">{hb}</g>', head

def head_mom():
    sk = SK_F; hb, hf = hair_mom(HAIR_SOFT)
    face = face_base('maF', sk, 'mom') + blush(sk, .3, lines=False) + nose(sk)
    eyes = eye_pair('maE', '#4a2c22', '#24120e', r=4.9, size=.98, lashes_up=4, lashes_low=2, wing=3, shadow='#dca0a0', aegyo='#fff0ea', crease='#d89a8c')
    stud = '<circle cx="-30.6" cy="9" r="1.6" fill="#f6efe6"/><circle cx="30.6" cy="9" r="1.6" fill="#e8dfd4"/>'
    head = f'<g transform="scale(.9 1.02)">{ear(sk)}{face}{brows("#2c1e20", inner=-11.8, outer=-12.6, arch=2.2, t=1.8)}{eyes}{lips_f(sk, smile=1.3)}{hf}{stud}</g>'
    return f'<g transform="scale(.9 1.02)">{hb}</g>', head

def head_yuchen(expr='smirk'):
    sk = SK_M
    face = face_base('ycF', sk, 'yuchen', male=True) + nose(sk, male=True) + blush(sk, .16, lines=False)
    jaw = f'<path d="M 26,14 C 22,26 12,36 2,41" fill="none" stroke="{sk["s"]}" stroke-width="1.2" opacity=".8"/>'
    eyes = eye_pair('ycE', '#3a2018', '#1a0c08', r=4.7, size=.92, lift=.8, lashes_up=0, lashes_low=0, wing=1.6, crease='#d39a84', male=True)
    head = (f'<g transform="scale(.9 1.02)">{ear(sk, True)}{face}{jaw}{brows("#16121a", inner=-10.8, outer=-13.4, arch=1.1, t=2.1, male=True)}{eyes}'
            f'{lips_m(sk, "smirk")}{hair_yuchen(HAIR_BLACK)}</g>')
    return '', head

def head_dad():
    sk = SK_M
    face = face_base('baF', sk, 'dad', male=True) + nose(sk, male=True)
    lines = f'<path d="M -12,14 C -14,18 -14,22 -12,26 M 12,14 C 14,18 14,22 12,26" fill="none" stroke="{sk["s"]}" stroke-width=".9" opacity=".7"/>'
    eyes = eye_pair('baE', '#3a2018', '#1a0c08', r=4.5, size=.9, lift=.4, lashes_up=0, lashes_low=0, wing=0, crease='#d09a84', male=True)
    head = (f'<g transform="scale(.9 1.02)">{ear(sk, True)}{face}{lines}{brows("#1e1a22", inner=-11.2, outer=-13, arch=1.2, t=2, male=True)}{eyes}'
            f'{lips_m(sk, "smile")}{hair_dad(HAIR_GRAYING)}{GLASSES}</g>')
    return '', head

def head_kid():
    sk = SK_K
    face = face_base('xyF', sk, 'kid') + nose(sk) + blush(sk, .55, rx=6.6, y=13)
    eyes = eye_pair('xyE', '#4a2a1e', '#221008', r=5.6, size=1.06, lashes_up=2, lashes_low=0, wing=0, crease='#e0a896', round_=True)
    head = f'<g transform="scale(.92 1.0)">{ear(sk)}{face}{brows("#1e1820", inner=-12.8, outer=-13.4, arch=2.4, t=1.8)}{eyes}{lips_m(sk, "grin")}{hair_kid(HAIR_BLACK)}</g>'
    return '', head

# ================================================================ ลายถักไหมพรม (Fair Isle / Nordic)
KNIT_DEFS = RX_DEFS + '''
<pattern id="knitV" width="5" height="6" patternUnits="userSpaceOnUse"><path d="M .4,0 L 2.5,4 L 4.6,0" fill="none" stroke="#000" stroke-width=".7" opacity=".13"/></pattern>
<pattern id="ribs" width="3.2" height="10" patternUnits="userSpaceOnUse"><rect width="1.4" height="10" fill="#000" opacity=".16"/></pattern>
<pattern id="fiSnowG" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#1f4a38"/>
  <path d="M 11,3 V 19 M 3,11 H 19 M 5.4,5.4 L 16.6,16.6 M 16.6,5.4 L 5.4,16.6" stroke="#f1e6d2" stroke-width="1.6"/><circle cx="11" cy="11" r="2" fill="#c43a40"/></pattern>
<pattern id="fiDiaG" width="12" height="10" patternUnits="userSpaceOnUse"><rect width="12" height="10" fill="#c43a40"/><path d="M 6,1 L 11,5 L 6,9 L 1,5 Z" fill="#f1e6d2"/></pattern>
<pattern id="fiZigG" width="10" height="8" patternUnits="userSpaceOnUse"><rect width="10" height="8" fill="#1f4a38"/><path d="M 0,6 L 5,2 L 10,6" fill="none" stroke="#f1e6d2" stroke-width="1.6"/></pattern>
<pattern id="fiDeerG" width="34" height="26" patternUnits="userSpaceOnUse"><rect width="34" height="26" fill="#1f4a38"/>
  <path d="M 9,19 L 9,13 L 20,13 L 22,9 L 25,9 L 24,13 L 24,19 L 22,19 L 22,15 L 12,15 L 12,19 Z M 22,9 L 21,4 L 23,6 L 24,3 L 25,7 Z" fill="#f1e6d2"/></pattern>
<pattern id="fiDeerR" width="34" height="26" patternUnits="userSpaceOnUse"><rect width="34" height="26" fill="#7c1e2e"/>
  <path d="M 9,19 L 9,13 L 20,13 L 22,9 L 25,9 L 24,13 L 24,19 L 22,19 L 22,15 L 12,15 L 12,19 Z M 22,9 L 21,4 L 23,6 L 24,3 L 25,7 Z" fill="#f3e9da"/></pattern>
<pattern id="fiSnowR" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#f3e9da"/>
  <path d="M 10,2 V 18 M 2,10 H 18 M 4.4,4.4 L 15.6,15.6 M 15.6,4.4 L 4.4,15.6" stroke="#7c1e2e" stroke-width="1.5"/></pattern>
<pattern id="fiCheckR" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#7c1e2e"/><rect width="4" height="4" fill="#f3e9da"/><rect x="4" y="4" width="4" height="4" fill="#f3e9da"/></pattern>
<pattern id="fiTreeK" width="26" height="30" patternUnits="userSpaceOnUse"><rect width="26" height="30" fill="#d8283a"/>
  <path d="M 13,3 L 20,13 L 17,13 L 22,21 L 4,21 L 9,13 L 6,13 Z" fill="#2f7a4e"/><rect x="11.5" y="21" width="3" height="4" fill="#f4ece0"/><circle cx="13" cy="3" r="1.6" fill="#f6d27a"/></pattern>
<pattern id="fiManK" width="26" height="30" patternUnits="userSpaceOnUse"><rect width="26" height="30" fill="#d8283a"/>
  <circle cx="13" cy="9" r="4" fill="#f4ece0"/><circle cx="13" cy="19" r="6" fill="#f4ece0"/><path d="M 9,13 L 17,13" stroke="#2f7a4e" stroke-width="2"/><path d="M 12,9 l 4,1 l -4,1 Z" fill="#f08a3a"/></pattern>
<pattern id="fiDotK" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#2f7a4e"/><circle cx="4" cy="4" r="1.6" fill="#f4ece0"/></pattern>
<pattern id="cable" width="14" height="16" patternUnits="userSpaceOnUse"><path d="M 3,0 C 3,5 11,3 11,8 C 11,13 3,11 3,16 M 11,0 C 11,5 3,3 3,8" fill="none" stroke="#000" stroke-width="1" opacity=".12"/></pattern>
'''

def band(cid, y, h, pat, x0=-80, w=160):
    return f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="url(#{pat})" clip-path="url(#{cid})"/>'

# ================================================================ ร่างกาย
def body_female(cid, sk, *, sweater, skirt, skirt_hem, socks=None, shoes='#141016', long_skirt=False, cable=True, extra=''):
    """หญิง: ไหล่ลาด เอวคอด ไหมพรมทรงสวยเหน็บกระโปรง แขนเสื้อพองนิด ๆ ขาเรียวโค้งตามธรรมชาติ"""
    sb, sl, sd = sweater; kb, kl, kd = skirt
    torso = 'M -13,46 C -26,48 -38,53 -42,63 C -45,88 -41,118 -36,152 L 36,152 C 41,118 45,88 42,63 C 38,53 26,48 13,46 Z'
    o = [f'<clipPath id="{cid}T"><path d="{torso}"/></clipPath>']
    # ขา (ต่อเนื่องจากใต้กระโปรง) ต้นขา น่อง ข้อเท้า
    if not long_skirt:
        leg = 'M -25,{h} C -27,280 -25,316 -21,346 C -19,384 -20,420 -17,452 L -7,452 C -8,420 -8,386 -7,356 C -7,316 -8,280 -5,{h} Z'
        o.append(f'<path d="{leg.format(h=skirt_hem - 8)}" fill="{sk["b"]}"/>')
        o.append(f'<path d="{leg.format(h=skirt_hem - 8)}" fill="{sk["s"]}" transform="scale(-1,1)"/>')
        o.append(f'<path d="M -12,{skirt_hem} C -12,300 -12,330 -11,350" fill="none" stroke="{sk["s"]}" stroke-width="1.2" opacity=".7"/>')
        if socks:
            so, sol = socks
            sock = 'M -23.6,326 C -21,360 -20,420 -17.4,452 L -7,452 C -8,420 -8,386 -7.4,326 Z'
            o.append(f'<path d="{sock}" fill="{so}"/><path d="{sock}" fill="{sol}" transform="scale(-1,1)"/>')
            o.append(f'<path d="M -23.8,326 L -7.4,326 L -7.4,333 L -23.4,333 Z" fill="#ffffff" opacity=".35"/><path d="M 23.8,326 L 7.4,326 L 7.4,333 L 23.4,333 Z" fill="#000" opacity=".06"/>')
            o.append(f'<path d="M -23.6,326 C -21,360 -20,420 -17.4,452 L -7,452 C -8,420 -8,386 -7.4,326 Z" fill="url(#ribs)" opacity=".5"/>')
        # รองเท้าแมรีเจน
        shoe = f'M -19.6,448 C -24,450 -25.4,462 -21,468 L -4.6,468 C -2.6,462 -3.6,452 -7,448 Z'
        o.append(f'<path d="{shoe}" fill="{shoes}"/><path d="{shoe}" fill="{shoes}" transform="scale(-1,1)"/>')
        o.append(f'<path d="M -19,454 L -6,454" stroke="{shoes}" stroke-width="2.4"/><path d="M 19,454 L 6,454" stroke="{shoes}" stroke-width="2.4"/>'
                 f'<circle cx="-8" cy="454" r="1.2" fill="#c8c2c8"/><circle cx="8" cy="454" r="1.2" fill="#a8a2a8"/>'
                 f'<path d="M -21,464 L -6,464" stroke="#ffffff" stroke-width="1" opacity=".25"/>')
    else:
        o.append(f'<path d="M -16,{skirt_hem - 2} L -6,{skirt_hem - 2} L -6,460 L -17,460 Z" fill="{sk["b"]}"/><path d="M 16,{skirt_hem - 2} L 6,{skirt_hem - 2} L 6,460 L 17,460 Z" fill="{sk["s"]}"/>'
                 f'<path d="M -20,456 C -24,458 -24,466 -20,468 L -5,468 C -4,462 -5,458 -6,456 Z" fill="{shoes}"/><path d="M 20,456 C 24,458 24,466 20,468 L 5,468 C 4,462 5,458 6,456 Z" fill="{shoes}"/>')
    # กระโปรง A-line มีจีบและรอยพับ
    flare = 22 if not long_skirt else 14
    sk_path = f'M -35,148 L 35,148 L {36 + flare},{skirt_hem} Q 0,{skirt_hem + 9} {-36 - flare},{skirt_hem} Z'
    o.append(f'<path d="{sk_path}" fill="{kb}"/>')
    o.append(f'<path d="M -35,148 L -18,148 L {-24 - flare * .5:.0f},{skirt_hem + 5} L {-36 - flare},{skirt_hem} Z" fill="{kl}"/>')
    o.append(f'<path d="M 18,148 L 35,148 L {36 + flare},{skirt_hem} L {22 + flare * .5:.0f},{skirt_hem + 6} Z" fill="{kd}"/>')
    for x0, x1 in ((-12, -16), (0, 0), (12, 16)):
        o.append(f'<path d="M {x0},152 L {x1 * (1 + flare / 40):.1f},{skirt_hem + 6}" stroke="{kd}" stroke-width="1.2" opacity=".55"/>')
    o.append(f'<path d="M -35,148 L 35,148 L 35.6,155 L -35.6,155 Z" fill="{kd}" opacity=".6"/>')
    # ตัวเสื้อไหมพรม
    o.append(f'<path d="{torso}" fill="{sb}"/>')
    o.append(f'<path d="M -42,63 C -38,53 -26,48 -16,47 C -24,80 -28,120 -26,152 L -36,152 C -41,118 -45,88 -42,63 Z" fill="{sl}" clip-path="url(#{cid}T)"/>')
    o.append(f'<path d="M 22,48 C 32,52 40,57 42,63 C 45,88 41,118 36,152 L 26,152 C 30,110 28,70 22,48 Z" fill="{sd}" clip-path="url(#{cid}T)"/>')
    o.append(f'<rect x="-50" y="40" width="100" height="120" fill="url(#knitV)" clip-path="url(#{cid}T)"/>')
    if cable:
        o.append(f'<rect x="-8" y="58" width="16" height="96" fill="url(#cable)" clip-path="url(#{cid}T)"/><path d="M -9,58 V 150 M 9,58 V 150" stroke="#000" stroke-width=".7" opacity=".1"/>')
    o.append(f'<path d="M -13,46 Q 0,57 13,46 L 15,49 Q 0,61 -15,49 Z" fill="{sd}"/><path d="M -13,46 Q 0,57 13,46" fill="none" stroke="{sl}" stroke-width="1"/>')
    o.append(f'<path d="M -36,146 Q 0,152 36,146 L 36,152 L -36,152 Z" fill="{sd}" opacity=".5"/>')                       # ชายเสื้อเหน็บ
    o.append(f'<path d="M -26,96 C -20,104 -18,118 -20,130 M 26,98 C 20,106 18,120 20,132" fill="none" stroke="{sd}" stroke-width="1.1" opacity=".6"/>')  # รอยพับข้างตัว
    # แขนเสื้อพองนิด ๆ มือ
    sleeve = 'M -39,58 C -52,62 -57,82 -57,104 C -57,136 -54,168 -51,196 L -37,197 C -37,170 -39,140 -39,112 Z'
    o.append(f'<path d="{sleeve}" fill="{sl}"/><path d="{sleeve}" fill="{sd}" transform="scale(-1,1)"/>')
    o.append(f'<path d="M -55,120 C -50,128 -45,130 -40,128 M 55,122 C 50,130 45,132 40,130" fill="none" stroke="{sd}" stroke-width="1.1" opacity=".7"/>')
    o.append(f'<path d="M -52,190 L -37,190 L -37,200 L -52,200 Z" fill="{sb}"/><path d="M 52,190 L 37,190 L 37,200 L 52,200 Z" fill="{sd}"/>'
             f'<rect x="-52" y="190" width="15" height="10" fill="url(#ribs)"/><rect x="37" y="190" width="15" height="10" fill="url(#ribs)"/>')
    hand = 'M -50,199 C -52,210 -50,221 -45,225 C -40,223 -38,212 -38,199 Z'
    o.append(f'<path d="{hand}" fill="{sk["b"]}"/><path d="{hand}" fill="{sk["s"]}" transform="scale(-1,1)"/>'
             f'<path d="M -39.4,203 C -36,206 -36,211 -38.4,213" fill="none" stroke="{sk["s"]}" stroke-width="1"/>')
    o.append(extra)
    return ''.join(o)

def body_male(cid, sk, *, sweater, pants, shoes, bands, oversized=False, kid=False, socks=None, extra=''):
    """ชาย: ไหล่กว้าง เสื้อไหมพรมคอกลม ขอบยางที่คอ ปลายแขน และชายเสื้อ ลาย Fair Isle เป็นแถบ กางเกงมีรอยพับ"""
    sb, sl, sd = sweater; pb, pl, pd = pants
    hem = 246 if oversized else 234
    wide = 4 if oversized else 0
    torso = f'M -15,48 C -33,50 -{50 + wide},55 -{54 + wide},69 C -{57 + wide},110 -{53 + wide},180 -{51 + wide},{hem} L {51 + wide},{hem} C {53 + wide},180 {57 + wide},110 {54 + wide},69 C {50 + wide},55 33,50 15,48 Z'
    o = [f'<clipPath id="{cid}T"><path d="{torso}"/></clipPath>']
    # กางเกง
    leg = f'M -42,{hem - 10} L -3,{hem - 10} L -4,300 L -9,468 L -37,468 C -40,400 -44,320 -44,{hem} Z'
    o.append(f'<path d="{leg}" fill="{pb}"/><path d="{leg}" fill="{pd}" transform="scale(-1,1)"/>')
    o.append(f'<path d="M -42,{hem} C -44,320 -40,400 -37,468 L -30,468 C -33,400 -36,320 -34,{hem} Z" fill="{pl}"/>')
    o.append(f'<path d="M -22,{hem + 10} L -23,466 M 22,{hem + 10} L 23,466" stroke="{pd}" stroke-width="1" opacity=".6"/>'
             f'<path d="M -36,{hem + 60} C -30,{hem + 64} -20,{hem + 64} -12,{hem + 60} M 12,{hem + 62} C 20,{hem + 66} 30,{hem + 66} 36,{hem + 62}" fill="none" stroke="{pd}" stroke-width="1" opacity=".5"/>')
    if socks:
        o.append(f'<rect x="-37" y="458" width="27" height="8" fill="url(#{socks})"/><rect x="10" y="458" width="27" height="8" fill="url(#{socks})"/>')
    sh = 'M -38,464 L -8,464 C -4,472 -6,484 -10,488 L -44,488 C -48,482 -46,470 -38,464 Z'
    o.append(f'<path d="{sh}" fill="{shoes[0]}"/><path d="{sh}" fill="{shoes[1]}" transform="scale(-1,1)"/>'
             f'<path d="M -44,484 L -10,484 M 44,484 L 10,484" stroke="#000" stroke-width="2" opacity=".18"/>')
    # ตัวเสื้อ
    o.append(f'<path d="{torso}" fill="{sb}"/>')
    o.append(f'<path d="M -54,69 C -50,56 -34,50 -20,49 C -30,90 -34,160 -32,{hem} L -51,{hem} C -53,180 -57,110 -54,69 Z" fill="{sl}" clip-path="url(#{cid}T)"/>')
    o.append(f'<path d="M 26,50 C 40,54 50,60 54,69 C 57,110 53,180 51,{hem} L 34,{hem} C 36,160 32,90 26,50 Z" fill="{sd}" clip-path="url(#{cid}T)"/>')
    for y, h, pat in bands:
        o.append(band(f'{cid}T', y, h, pat))
    o.append(f'<rect x="-70" y="40" width="140" height="{hem}" fill="url(#knitV)" clip-path="url(#{cid}T)"/>')
    o.append(f'<path d="M -40,{hem - 60} C -30,{hem - 50} -28,{hem - 36} -30,{hem - 20} M 38,{hem - 62} C 30,{hem - 52} 28,{hem - 38} 30,{hem - 22}" fill="none" stroke="{sd}" stroke-width="1.3" opacity=".55"/>')
    o.append(f'<path d="M -{51 + wide},{hem - 12} L {51 + wide},{hem - 12} L {51 + wide},{hem} L -{51 + wide},{hem} Z" fill="{sb}"/><rect x="-{51 + wide}" y="{hem - 12}" width="{102 + 2 * wide}" height="12" fill="url(#ribs)"/>')
    o.append(f'<path d="M -15,48 Q 0,60 15,48 L 17,52 Q 0,65 -17,52 Z" fill="{sd}"/><rect x="-17" y="48" width="34" height="14" fill="url(#ribs)" clip-path="url(#{cid}T)" opacity=".6"/>')
    # แขนเสื้อ
    end = 236 if oversized else 224
    sleeve = f'M -{48 + wide},64 C -{61 + wide},70 -{65 + wide},96 -{65 + wide},126 C -{65 + wide},164 -{63 + wide},198 -{61 + wide},{end} L -45,{end + 2} C -45,196 -47,160 -47,124 Z'
    o.append(f'<path d="{sleeve}" fill="{sl}"/><path d="{sleeve}" fill="{sd}" transform="scale(-1,1)"/>')
    sb_bands = ''.join(f'<rect x="-{66 + wide}" y="{y}" width="{22 + wide}" height="{h}" fill="url(#{pat})"/><rect x="{44}" y="{y}" width="{22 + wide}" height="{h}" fill="url(#{pat})"/>'
                       for y, h, pat in bands[:1] if not kid)
    o.append(f'<path d="M -63,140 C -58,148 -52,150 -47,148 M 63,142 C 58,150 52,152 47,150" fill="none" stroke="{sd}" stroke-width="1.2" opacity=".7"/>')
    o.append(f'<path d="M -{61 + wide},{end - 12} L -45,{end - 12} L -45,{end + 2} L -{61 + wide},{end + 2} Z" fill="{sb}"/><path d="M {61 + wide},{end - 12} L 45,{end - 12} L 45,{end + 2} L {61 + wide},{end + 2} Z" fill="{sd}"/>'
             f'<rect x="-{61 + wide}" y="{end - 12}" width="{16 + wide}" height="14" fill="url(#ribs)"/><rect x="45" y="{end - 12}" width="{16 + wide}" height="14" fill="url(#ribs)"/>')
    hand = f'M -60,{end + 1} C -62,{end + 14} -59,{end + 26} -53,{end + 30} C -47,{end + 28} -45,{end + 16} -46,{end + 1} Z'
    o.append(f'<path d="{hand}" fill="{sk["b"]}"/><path d="{hand}" fill="{sk["s"]}" transform="scale(-1,1)"/>')
    o.append(extra)
    return ''.join(o)

# ================================================================ ตัวละครทั้งหมด
def c_dad():
    back, head = head_dad()
    body = body_male('baB', SK_M, sweater=('#1f4a38', '#2c6048', '#163628'), pants=('#5a4636', '#6e5846', '#46362a'), shoes=('#2a201c', '#1c1612'),
                     bands=[(74, 12, 'fiDiaG'), (86, 22, 'fiSnowG'), (108, 8, 'fiZigG'), (116, 26, 'fiDeerG'), (142, 8, 'fiZigG')],
                     extra='<rect x="40" y="214" width="12" height="5" rx="1.5" fill="#c3c8cf" transform="rotate(0)"/>')
    return dict(key='dad', zh='林志远', py='Lín Zhìyuǎn', th='หลิน จื้อหย่วน', role='คุณพ่อ 爸爸 · 52 ปี', kind='m', back=back, head=head, body=body, scale=1.0,
                note='หล่อภูมิฐาน ผิวขาวเป็นธรรมชาติ กรอบหน้าชัด ผมดำแซมเทาที่จอน แสกข้างเรียบร้อย แว่นกรอบบางสีเงิน สุขุม จริงจังแต่มีมุมตลก ชอบเครื่องมือช่าง · เสื้อไหมพรมสีเขียวเข้มลาย Nordic Fair Isle (เกล็ดหิมะ กวางเรนเดียร์ ลายเรขาคณิตครีมกับแดง) กางเกงน้ำตาลเข้ม รองเท้าหนัง')

def c_mom():
    back, head = head_mom()
    pearl = '<path d="M -10,52 Q 0,62 10,52" fill="none" stroke="#efe6da" stroke-width="1"/><circle cx="0" cy="59" r="2" fill="#f6efe6"/>'
    body = body_female('maB', SK_F, sweater=('#7a1f33', '#93324a', '#5c1424'), skirt=('#eee3d2', '#fbf4ea', '#d8c8b4'), skirt_hem=436, long_skirt=True,
                       shoes='#3a2a2c', cable=False, extra=pearl + '<rect x="-52" y="186" width="15" height="4" rx="1.4" fill="#c3c8cf"/>')
    return dict(key='mom', zh='苏婉晴', py='Sū Wǎnqíng', th='ซู หว่านฉิง', role='คุณแม่ 妈妈 · 50 ปี', kind='f', back=back, head=head, body=body, scale=1.0,
                note='สวยสมวัย ผิวขาวอมชมพู หน้าเรียวละมุน ตาอบอุ่น ขนตางอนธรรมชาติ ผมดำอมน้ำตาลประบ่าลอนเล็กน้อย แต่งหน้าบาง · เสื้อไหมพรมสีแดงไวน์เรียบหรู กระโปรงยาวสีครีม สร้อยจี้มุกเล็ก ต่างหูมุก กำไลเงินบาง (ผ้ากันเปื้อนใส่เฉพาะฉากทำอาหาร)')

def c_yuchen():
    back, head = head_yuchen()
    watch = '<rect x="44" y="224" width="16" height="6" rx="2" fill="#24242c"/><circle cx="52" cy="227" r="2" fill="#c3c8cf"/>'
    body = body_male('ycB', SK_M, sweater=('#7c1e2e', '#95303f', '#5c1220'), pants=('#1c1c22', '#2c2c34', '#121216'), shoes=('#efe8dc', '#d6cfc2'),
                     bands=[(70, 10, 'fiCheckR'), (80, 26, 'fiDeerR'), (106, 22, 'fiSnowR'), (128, 26, 'fiDeerR'), (154, 10, 'fiCheckR')], oversized=True, extra=watch)
    return dict(key='yuchen', zh='林宇辰', py='Lín Yǔchén', th='หลิน อวี่เฉิน', role='พี่ชาย 哥哥 · 27 ปี', kind='m', back=back, head=head, body=body, scale=1.02,
                note='หล่อแบบพระเอกซีรีส์จีน ผิวขาว กรอบหน้าชัด คิ้วเข้มสวย ตาสองชั้นมีเสน่ห์ จมูกได้รูป ผมดำทรงทันสมัยมีวอลุ่มด้านบน หน้าม้าปัดเฉียง ยิ้มมุมปากขี้เล่นเจ้าเล่ห์ สูง ไหล่กว้างเล็กน้อย · เสื้อไหมพรมโอเวอร์ไซซ์สีแดง Burgundy สลับครีม ลายกวางเรนเดียร์ เกล็ดหิมะ และลายตาราง Nordic กางเกงดำ รองเท้าผ้าใบสีครีม')

def c_ruoxi():
    back, head = head_ruoxi()
    neck = '<path d="M -9,52 Q 0,62 9,52" fill="none" stroke="#e8e0e6" stroke-width=".8"/><path d="M 0,59 l 2,2.6 l -2,3 l -2,-3 Z" fill="#f4f6fa"/>'
    ear_ = ''
    body = body_female('rxB', SK_F, sweater=('#f3ebe0', '#fffaf3', '#dccfbe'), skirt=('#7c1e2e', '#95303f', '#5c1220'), skirt_hem=248,
                       socks=('#f1e8da', '#ddd0bc'), shoes='#141016', extra=neck + ear_)
    return dict(key='ruoxi', zh='林若曦', py='Lín Ruòxī', th='หลิน รั่วซี', role='ตัวละครหลักหญิง 姐姐 · 24 ปี', kind='f', back=back, head=head, body=body, scale=1.0,
                note='ใช้หน้าแบบเดียวกับเจ้าสาวรอบ 2 ในคลิปงานแต่งตามที่ผู้ใช้เลือก (ตาสองชั้นมีประกายสามจุด อายแชโดว์ชมพูน้ำตาลบาง ๆ ขนตาสามเส้น คิ้วตรงนุ่ม ไฝใต้ตา ปากเล็กอิ่มฉ่ำ ต่างหูเพชรหยดน้ำ) ไม่มีมงกุฎกับผ้าคลุม · เดิม: สวยโดดเด่นแบบนางเอกการ์ตูนจีนร่วมสมัย หน้ารูปไข่ ผิวขาวอมชมพู ตาทรงสวยมีประกาย ขนตาบนยาวงอนเรียงสวยและขนตาล่างบาง ๆ คิ้วเรียว จมูกเล็ก ปากชมพูธรรมชาติฉ่ำ แก้มอมชมพู แต่งหน้า Soft Chinese Beauty มีถุงใต้ตาแบบ aegyo-sal · ผมดำยาวตรงถึงเอว แสกข้างเล็กน้อย ปอยกรอบหน้า โบแดงเล็กข้างหนึ่ง · เสื้อไหมพรมขาวครีมลายถักเกลียวตรงกลาง เหน็บในกระโปรงสั้น A-line สีแดง Burgundy ถุงเท้ายาวสีครีม รองเท้า Mary Jane สีดำ สร้อยจี้เพชรเม็ดเล็ก')

def c_xiaoyu():
    back, head = head_kid()
    body = body_male('xyB', SK_K, sweater=('#d8283a', '#ea4252', '#a81c2c'), pants=('#e8dcc6', '#f6eedc', '#cdbfa6'), shoes=('#5a3a2c', '#46302a'),
                     bands=[(70, 8, 'fiDotK'), (80, 30, 'fiTreeK'), (112, 30, 'fiManK'), (144, 8, 'fiDotK')], kid=True, socks='fiDotK')
    return dict(key='xiaoyu', zh='林小宇', py='Lín Xiǎoyǔ', th='หลิน เสี่ยวอวี่', role='น้องชาย 弟弟 · 9 ปี', kind='m', back=back, head=head, body=body, scale=.7, kidhead=1.3,
                note='เด็กผู้ชายหน้าตาน่ารัก ผิวขาวอมชมพู ตากลมโตสดใส แก้มนิด ๆ ผมดำสั้นทรงธรรมชาติมีปอยชี้ทะเล้นหนึ่งปอย ยิ้มกว้างซุกซน · เสื้อไหมพรมสีแดงสดลายต้นคริสต์มาสกับตุ๊กตาหิมะ แถบจุดเขียวขาว กางเกงสีครีม ถุงเท้าลายจุดคริสต์มาส')

# ---------------------------------------------------------------- สัดส่วนเตี้ยปุ๊กลุก (ผู้ใช้สั่ง: ตัวเตี้ย อวบ ดูน่ารัก)
# บีบช่วงขาเฉพาะแนวตั้ง (มือ เสื้อ รองเท้าไม่บิด) ขยายตัวออกข้างนิด ๆ และขยายหัวรอบคอ ฉบับสัดส่วนเดิม family_v2_r3.py
CHIBI = dict(cut_f=232, cut_m=272, shoe=440, k=.45, k_kid=.55, head=1.36, head_kid=1.16, wide=1.14)

def chibify(c):
    C = CHIBI; kid = bool(c.get('kidhead'))
    cut = C['cut_f'] if c['kind'] == 'f' else C['cut_m']
    if kid: cut = 270
    k = C['k_kid'] if kid else C['k']
    d = (C['shoe'] - cut) * (1 - k)
    cid = c['key'] + 'CH'; b = c['body']
    clips = (f'<clipPath id="{cid}a"><rect x="-200" y="-300" width="400" height="{cut + 300}"/></clipPath>'
             f'<clipPath id="{cid}b"><rect x="-200" y="{cut - 2}" width="400" height="{C["shoe"] - cut + 2.5}"/></clipPath>'
             f'<clipPath id="{cid}c"><rect x="-200" y="{C["shoe"]}" width="400" height="200"/></clipPath>')
    body = (f'{clips}<g clip-path="url(#{cid}a)">{b}</g>'
            f'<g transform="translate(0,{cut}) scale(1,{k}) translate(0,{-cut})"><g clip-path="url(#{cid}b)">{b}</g></g>'
            f'<g transform="translate(0,{-d:.1f})"><g clip-path="url(#{cid}c)">{b}</g></g>')
    c = dict(c)
    c['body'] = f'<g transform="scale({C["wide"]},1)">{body}</g>'
    c['lf'] = {'f': 470, 'm': 488}[c['kind']] - d
    c['headk'] = C['head_kid'] if kid else C['head']
    return c

def _chibi(fn):
    def w(): return chibify(fn())
    w.__name__ = fn.__name__; return w

FAMILY_TALL = [c_dad, c_mom, c_yuchen, c_ruoxi, c_xiaoyu]
c_dad, c_mom, c_yuchen, c_ruoxi, c_xiaoyu = [_chibi(f) for f in FAMILY_TALL]
FAMILY = [c_dad, c_mom, c_yuchen, c_ruoxi, c_xiaoyu]

# ================================================================ แมวเดลต้า 德尔塔: แมวส้มลายสลิด หูตั้ง หางยาวลายปล้อง
D_FUR, D_LIGHT, D_STRIPE, D_SHADE, D_CREAM = '#ee9a4c', '#f8b468', '#c8692a', '#d17d3a', '#fbe6c6'
def delta_sit():
    stripes_body = ''.join(f'<path d="M {x},{y} C {x + 6},{y + 4} {x + 6},{y + 12} {x + 2},{y + 18}" fill="none" stroke="{D_STRIPE}" stroke-width="4" stroke-linecap="round"/>'
                           for x, y in ((-46, 40), (-52, 62), (-50, 86), (38, 44), (44, 66), (42, 90)))
    tail = ('<path d="M 40,120 C 76,118 92,92 86,60 C 84,48 76,40 70,44 C 76,56 78,84 56,98 C 50,102 44,106 38,108 Z" fill="' + D_FUR + '"/>'
            + ''.join(f'<path d="M {x0},{y0} L {x1},{y1}" stroke="{D_STRIPE}" stroke-width="5" stroke-linecap="round"/>' for x0, y0, x1, y1 in ((50, 104, 56, 114), (66, 96, 74, 106), (78, 80, 88, 84), (80, 62, 88, 60)))
            + '<path d="M 70,44 C 76,40 82,46 84,54" fill="none" stroke="' + D_STRIPE + '" stroke-width="6" stroke-linecap="round"/>')
    body = (f'{tail}<path d="M -50,120 C -66,90 -62,40 -36,22 C -20,12 20,12 36,22 C 62,40 66,90 50,120 Z" fill="{D_FUR}"/>'
            f'<path d="M -50,120 C -66,90 -62,40 -36,22 C -44,50 -46,90 -40,120 Z" fill="{D_LIGHT}"/>'
            f'<path d="M 36,22 C 62,40 66,90 50,120 L 40,120 C 46,90 46,52 36,22 Z" fill="{D_SHADE}"/>{stripes_body}'
            f'<path d="M -22,24 C -26,60 -20,96 -12,118 L 12,118 C 20,96 26,60 22,24 C 10,18 -10,18 -22,24 Z" fill="{D_CREAM}"/>'
            # ขาหน้า มีลายปล้อง อุ้งเท้าสีครีม
            f'<path d="M -26,70 C -30,96 -28,114 -26,124 L -10,124 C -10,108 -12,90 -12,72 Z" fill="{D_LIGHT}"/><path d="M 26,70 C 30,96 28,114 26,124 L 10,124 C 10,108 12,90 12,72 Z" fill="{D_FUR}"/>'
            + ''.join(f'<path d="M {s * 27},{y} L {s * 12},{y}" stroke="{D_STRIPE}" stroke-width="3"/>' for s in (-1, 1) for y in (92, 104))
            + f'<ellipse cx="-18" cy="124" rx="10" ry="5" fill="{D_CREAM}"/><ellipse cx="18" cy="124" rx="10" ry="5" fill="{D_CREAM}"/>'
            f'<path d="M -22,124 v -3 M -18,124 v -3 M -14,124 v -3 M 22,124 v -3 M 18,124 v -3 M 14,124 v -3" stroke="#e0c6a2" stroke-width=".8"/>')
    head = (f'<path d="M -40,-62 L -28,-98 L -12,-70 Z" fill="{D_FUR}"/><path d="M -34,-68 L -27,-90 L -18,-72 Z" fill="#f4b8a8"/>'
            f'<path d="M 40,-62 L 28,-98 L 12,-70 Z" fill="{D_SHADE}"/><path d="M 34,-68 L 27,-90 L 18,-72 Z" fill="#e8a898"/>'
            f'<path d="M -44,-34 C -46,-70 -22,-80 0,-80 C 22,-80 46,-70 44,-34 C 44,-6 26,12 0,14 C -26,12 -44,-6 -44,-34 Z" fill="{D_FUR}"/>'
            f'<path d="M -44,-34 C -46,-60 -32,-74 -18,-78 C -30,-66 -36,-50 -34,-30 C -32,-14 -24,0 -16,8 C -32,4 -44,-12 -44,-34 Z" fill="{D_LIGHT}"/>'
            f'<path d="M 30,-74 C 44,-66 46,-50 44,-34 C 44,-14 34,2 20,10 C 30,-4 36,-20 36,-38 C 36,-54 34,-66 30,-74 Z" fill="{D_SHADE}"/>'
            # ลายตัว M ที่หน้าผาก
            f'<path d="M -14,-50 L -10,-70 L -2,-56 L 0,-74 L 2,-56 L 10,-70 L 14,-50" fill="none" stroke="{D_STRIPE}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<path d="M -24,-60 C -22,-66 -20,-70 -18,-72 M 24,-60 C 22,-66 20,-70 18,-72" stroke="{D_STRIPE}" stroke-width="2.4" stroke-linecap="round"/>'
            # ลายแก้ม
            + ''.join(f'<path d="M {s * 44},{y} C {s * 36},{y + 1} {s * 30},{y + 2} {s * 26},{y + 4}" fill="none" stroke="{D_STRIPE}" stroke-width="2.6" stroke-linecap="round"/>' for s in (-1, 1) for y in (-30, -20))
            + f'<path d="M -20,-6 C -20,-20 -8,-24 0,-18 C 8,-24 20,-20 20,-6 C 20,6 10,12 0,12 C -10,12 -20,6 -20,-6 Z" fill="{D_CREAM}"/>'
            # ตาอำพัน ขี้สงสัย กวนนิด ๆ (เปลือกตาบนข้างหนึ่งต่ำกว่า)
            + ''.join(f'<g transform="translate({s * 18},-36)"><ellipse rx="9.6" ry="9" fill="#f0b23a"/><ellipse rx="9.6" ry="9" fill="#d8922a" clip-path="inset(0 0 50% 0)"/>'
                      f'<ellipse rx="3.2" ry="7.6" fill="#1a1008"/><circle cx="-3" cy="-3.6" r="2.4" fill="#fff"/><circle cx="3" cy="3" r="1" fill="#fff" opacity=".8"/>'
                      f'<path d="M -10,-2 C -6,{-9 if s < 0 else -7} 6,{-9 if s < 0 else -7} 10,-2 L 10,{-10 if s < 0 else -6} L -10,{-10 if s < 0 else -6} Z" fill="{D_FUR}"/>'
                      f'<path d="M -10,{-2 if s < 0 else 0} C -6,{-9 if s < 0 else -5.6} 6,{-9 if s < 0 else -5.6} 10,{-2 if s < 0 else 0}" fill="none" stroke="#5a3010" stroke-width="1.4"/></g>' for s in (-1, 1))
            + '<path d="M -4,-8 L 4,-8 L 0,-3 Z" fill="#e88a8a"/><path d="M 0,-3 L 0,1 M 0,1 C -2,4 -6,4 -7,1 M 0,1 C 2,4 6,4 7,1" fill="none" stroke="#7a4430" stroke-width="1.3" stroke-linecap="round"/>'
            + ''.join(f'<path d="M {s * 14},{y} L {s * 42},{y + d}" stroke="#ffffff" stroke-width=".9" opacity=".75"/>' for s in (-1, 1) for y, d in ((-2, -6), (2, 0), (6, 6))))
    return f'<g>{body}<g transform="translate(0,0)">{head}</g></g>'
