"""F รอบ 2 · ครอบครัวหลินนั่งเบียดกันบนโซฟาคืนคริสต์มาส (ผู้ใช้ส่งภาพอ้างอิงเกมการ์ตูนครอบครัว ใช้เป็นแนวทางเทคนิคเท่านั้น):
ท่านั่งอบอุ่นเบียดกัน · ห้องโทนม่วงน้ำเงินกลางคืน โคมไฟอุ่น · เงานุ่มขึ้นและมีแสงฟุ้งรอบตัว · รัน: python3 group_scene_v2.py -> group_scene_v2.html"""
import os, sys, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
import group_scene as G          # ใช้ต้นไม้ กล่องของขวัญ ลายกระดาษ uniq
F, X, CL = G.F, G.X, G.CL

W, H = 1600, 900
random.seed(7)
LIGHT = CL.Light(dir=(.8, -.45), rim='#ffc07a', rim_w=3.8, rim_op=1, shade='#4a3f9a', shade_op=.4, shade_w=16, char_exp=.97,
                 glows=[(1290, 470, 340, '#ffcf96', .75), (G.TREE_X, 380, 240, '#ffc68a', .5)])
SEAT = 618

# ---------------------------------------------------------------- ท่านั่ง: ตัดร่างยืนที่สะโพก แล้วต่อขาท่านั่งมองตรง
def legs_m(H0, sk, pants, shoes):
    pb, pl, pd = pants
    th = f'M -44,{H0 - 10} L -2,{H0 - 10} L -3,{H0 + 30} Q -22,{H0 + 40} -42,{H0 + 30} Z'
    sh = f'M -40,{H0 + 26} L -12,{H0 + 26} L -13,{H0 + 104} L -38,{H0 + 104} Z'
    shoe = f'M -40,{H0 + 100} L -10,{H0 + 100} C -6,{H0 + 108} -8,{H0 + 120} -12,{H0 + 122} L -44,{H0 + 122} C -48,{H0 + 116} -46,{H0 + 104} -40,{H0 + 100} Z'
    return (f'<path d="{sh}" fill="{pb}"/><path d="{sh}" fill="{pd}" transform="scale(-1,1)"/>'
            f'<path d="M -40,{H0 + 30} L -12,{H0 + 30} L -12,{H0 + 40} L -40,{H0 + 40} Z" fill="{pd}" opacity=".55"/><path d="M 40,{H0 + 30} L 12,{H0 + 30} L 12,{H0 + 40} L 40,{H0 + 40} Z" fill="#000" opacity=".2"/>'
            f'<path d="{shoe}" fill="{shoes[0]}"/><path d="{shoe}" fill="{shoes[1]}" transform="scale(-1,1)"/>'
            f'<path d="{th}" fill="{pb}"/><path d="{th}" fill="{pd}" transform="scale(-1,1)"/>'
            f'<path d="M -40,{H0 + 2} C -30,{H0 + 6} -16,{H0 + 6} -6,{H0 + 2}" stroke="{pl}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>')

def legs_f(sk, skirt, socks, shoes, long_):
    kb, kl, kd = skirt
    if long_:
        sk_ = 'M -35,148 L 35,148 L 50,206 L 46,292 Q 0,299 -46,292 L -50,206 Z'
        return (f'<path d="M -30,286 L -8,286 L -8,298 L -32,298 Z M 30,286 L 8,286 L 8,298 L 32,298 Z" fill="{shoes}"/><path d="{sk_}" fill="{kb}"/>'
                f'<path d="M -35,148 L -14,148 L -16,206 L -20,294 L -46,292 L -50,206 Z" fill="{kl}"/><path d="M 20,148 L 35,148 L 50,206 L 46,292 L 26,295 Z" fill="{kd}"/>'
                f'<path d="M -48,206 Q 0,214 48,206" stroke="{kd}" stroke-width="2" fill="none" opacity=".7"/>'
                + ''.join(f'<path d="M {x},212 L {x * 1.05:.0f},292" stroke="{kd}" stroke-width="1.2" opacity=".5"/>' for x in (-30, -10, 10, 30)))
    so, sol = socks or (sk['b'], sk['s'])
    leg = 'M -28,196 L -8,196 L -9,272 L -26,272 Z'
    shoe = 'M -28,268 L -7,268 C -4,276 -6,286 -9,288 L -31,288 C -34,282 -33,272 -28,268 Z'
    return (f'<path d="{leg}" fill="{so}"/><path d="{leg}" fill="{sol}" transform="scale(-1,1)"/><rect x="-28" y="196" width="56" height="16" fill="{sk["b"]}"/>'
            f'<path d="M 8,196 L 28,196 L 28,212 L 8,212 Z" fill="{sk["s"]}"/><rect x="-28" y="210" width="20" height="5" fill="#fff" opacity=".35"/><rect x="8" y="210" width="20" height="5" fill="#fff" opacity=".2"/>'
            f'<path d="{shoe}" fill="{shoes}"/><path d="{shoe}" fill="{shoes}" transform="scale(-1,1)"/><path d="M -27,274 L -8,274 M 27,274 L 8,274" stroke="{shoes}" stroke-width="2.4"/>'
            f'<path d="M -35,148 L 35,148 L 52,198 Q 0,208 -52,198 Z" fill="{kb}"/><path d="M -35,148 L -16,148 L -24,204 L -52,198 Z" fill="{kl}"/><path d="M 18,148 L 35,148 L 52,198 L 26,205 Z" fill="{kd}"/>'
            + ''.join(f'<path d="M {x},152 L {x * 1.4:.0f},204" stroke="{kd}" stroke-width="1.2" opacity=".55"/>' for x in (-12, 0, 12)))

SPEC = {   # สีขาท่านั่งของแต่ละคน
    'dad': dict(pants=('#5a4636', '#6e5846', '#46362a'), shoes=('#2a201c', '#1c1612'), H0=234),
    'yuchen': dict(pants=('#1c1c22', '#2c2c34', '#121216'), shoes=('#efe8dc', '#d6cfc2'), H0=246),
    'xiaoyu': dict(pants=('#e8dcc6', '#f6eedc', '#cdbfa6'), shoes=('#5a3a2c', '#46302a'), H0=234),
    'mom': dict(skirt=('#eee3d2', '#fbf4ea', '#d8c8b4'), shoes='#3a2a2c', long_=True, socks=None),
    'ruoxi': dict(skirt=('#7c1e2e', '#95303f', '#5c1220'), shoes='#141016', long_=False, socks=('#f1e8da', '#ddd0bc')),
}

def sitter(key, expr, x, seat, S, halo=True):
    tall = {f.__name__: f for f in F.FAMILY_TALL}['c_' + key]
    c = tall(); c['back'], c['head'] = X.head_expr(key, expr)
    sp = SPEC[key]; cid = key + 'SIT'
    if c['kind'] == 'm':
        H0 = sp['H0']; sk = F.SK_K if key == 'xiaoyu' else F.SK_M
        clip = f'<clipPath id="{cid}"><rect x="-200" y="-300" width="400" height="{H0 + 300}"/><rect x="-200" y="{H0 - 1}" width="155" height="60"/><rect x="45" y="{H0 - 1}" width="155" height="60"/></clipPath>'
        legs = legs_m(H0, sk, sp['pants'], sp['shoes']); hip = H0 + 8
    else:
        clip = f'<clipPath id="{cid}"><rect x="-200" y="-300" width="400" height="456"/><rect x="-200" y="155" width="163" height="80"/><rect x="37" y="155" width="163" height="80"/></clipPath>'
        legs = legs_f(F.SK_F, sp['skirt'], sp['socks'], sp['shoes'], sp['long_']); hip = 176
    hk = F.CHIBI['head'] * (c.get('kidhead') or 1) * (F.CHIBI['head_kid'] / F.CHIBI['head'] if c.get('kidhead') else 1)
    hs = lambda g: f'<g transform="translate(0,46) scale({hk:.3f}) translate(0,-46)">{g}</g>' if g else ''
    body = f'{clip}<g transform="scale({F.CHIBI["wide"]},1)">{legs}<g clip-path="url(#{cid})">{c["body"]}</g></g>'
    inner = f'<g filter="url(#clRim_sofa)">{hs(c["back"])}{body}{hs(c["head"])}</g>'
    if halo: inner = f'<g filter="url(#scHalo)">{inner}</g>'
    s = S * c['scale']
    return f'<g transform="translate({x},{seat - hip * s:.1f}) scale({s:.3f})">{G.uniq(inner, "_" + key + "2")}</g>'

def stander(key, expr, x, feet, S):
    """ยืนหลังพนักโซฟา (ใช้สัดส่วนเตี้ยปุ๊กลุก)"""
    c = {f.__name__: f for f in F.FAMILY}['c_' + key]()
    c['back'], c['head'] = X.head_expr(key, expr)
    k = c.get('headk', 1)
    hs = lambda g: f'<g transform="translate(0,46) scale({k}) translate(0,-46)">{g}</g>' if g else ''
    inner = f'<g filter="url(#scHalo)"><g filter="url(#clRim_sofa)">{hs(c["back"])}{c["body"]}{hs(c["head"])}</g></g>'
    s = S * c['scale']
    return f'<g transform="translate({x},{feet - c["lf"] * s:.1f}) scale({s:.3f})">{G.uniq(inner, "_" + key + "2")}</g>'

# ---------------------------------------------------------------- ห้องโทนม่วงน้ำเงิน
DEFS2 = '''
<linearGradient id="v2Wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262250"/><stop offset=".65" stop-color="#3c3674"/><stop offset="1" stop-color="#34306a"/></linearGradient>
<linearGradient id="v2Floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3264"/><stop offset="1" stop-color="#1e1a3a"/></linearGradient>
<linearGradient id="v2Sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141c48"/><stop offset="1" stop-color="#3a5aa6"/></linearGradient>
<radialGradient id="v2Sofa" cx=".75" cy=".3" r=".9"><stop offset="0" stop-color="#e8a07c"/><stop offset=".6" stop-color="#c47a62"/><stop offset="1" stop-color="#8e5254"/></radialGradient>
<radialGradient id="v2Seat" cx=".8" cy=".2" r="1"><stop offset="0" stop-color="#f0b08a"/><stop offset="1" stop-color="#b06a5c"/></radialGradient>
<radialGradient id="v2Pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd9a8" stop-opacity=".5"/><stop offset="1" stop-color="#ffd9a8" stop-opacity="0"/></radialGradient>
<radialGradient id="v2Shade" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#fff6e6"/><stop offset=".7" stop-color="#ffd7a2"/><stop offset="1" stop-color="#f0ae70"/></radialGradient>
<filter id="scHalo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="7"/><feComponentTransfer><feFuncA type="linear" slope=".55"/></feComponentTransfer>
  <feComposite in2="SourceAlpha" operator="out" result="h"/><feFlood flood-color="#c9b8ff"/><feComposite in2="h" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="v2Vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#0a0820" stop-opacity="0"/><stop offset="1" stop-color="#0a0820" stop-opacity=".7"/></radialGradient>
'''

def room2():
    g = f'<rect width="{W}" height="{H}" fill="url(#v2Wall)"/>'
    g += '<rect y="540" width="1600" height="180" fill="#463f80"/><rect y="534" width="1600" height="10" fill="#5a52a0"/>'
    g += ''.join(f'<rect x="{x + 6}" y="560" width="14" height="150" rx="6" fill="#3a3470"/>' for x in range(0, 1600, 46))
    # หน้าต่างบานไม้ วิวกลางคืน ต้นมะพร้าว
    wx, wy, ww, wh = 560, 90, 380, 300
    g += f'<rect x="{wx - 14}" y="{wy - 14}" width="{ww + 28}" height="{wh + 28}" fill="#4a3a66"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#v2Sky)"/>'
    g += ''.join(f'<circle cx="{random.uniform(wx, wx + ww):.0f}" cy="{random.uniform(wy, wy + 160):.0f}" r="1.2" fill="#e8eefc" opacity=".7"/>' for _ in range(24))
    g += f'<path d="M {wx},{wy + 250} L {wx + 120},{wy + 200} L {wx + 240},{wy + 250} L {wx + 240},{wy + wh} L {wx},{wy + wh} Z" fill="#141838"/><rect x="{wx + 60}" y="{wy + 250}" width="20" height="16" fill="#ffd9a0" opacity=".75"/>'
    g += (f'<path d="M {wx + 310},{wy + wh} C {wx + 306},{wy + 220} {wx + 300},{wy + 160} {wx + 292},{wy + 110}" stroke="#10142e" stroke-width="7" fill="none"/>'
          + ''.join(f'<path d="M {wx + 292},{wy + 110} Q {wx + 292 + dx * .5},{wy + 110 + dy - 20} {wx + 292 + dx},{wy + 110 + dy}" stroke="#10142e" stroke-width="6" fill="none" stroke-linecap="round"/>'
                    for dx, dy in ((-70, 20), (-50, 50), (60, 30), (70, 0), (20, 60))))
    g += f'<rect x="{wx + ww / 2 - 4}" y="{wy}" width="8" height="{wh}" fill="#4a3a66"/><rect x="{wx - 20}" y="{wy + wh + 12}" width="{ww + 40}" height="10" fill="#54446e"/>'
    for side, x0 in ((-1, wx - 30), (1, wx + ww + 30)):
        g += f'<path d="M {x0},{wy - 30} L {x0 - side * 70},{wy - 30} C {x0 - side * 50},{wy + 120} {x0 - side * 80},{wy + 260} {x0 - side * 60},{wy + 360} L {x0 + side * 4},{wy + 360} C {x0 + side * 10},{wy + 220} {x0 - side * 4},{wy + 100} {x0},{wy - 30} Z" fill="#7a5aa0"/>'
        g += f'<path d="M {x0 - side * 34},{wy - 20} C {x0 - side * 26},{wy + 120} {x0 - side * 44},{wy + 260} {x0 - side * 32},{wy + 358}" stroke="#5e4486" stroke-width="6" fill="none"/>'
    # กรอบรูป ไฟประดับ
    for fx, fy, fw, fh in ((1060, 150, 110, 84), (1190, 130, 84, 110), (1300, 170, 120, 80), (300, 140, 90, 110)):
        g += f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#2a2450"/><rect x="{fx + 7}" y="{fy + 7}" width="{fw - 14}" height="{fh - 14}" fill="#5c5490"/>'
    pts = [(80 + i * 60, 46 + 26 * math.sin(i * .9) ** 2) for i in range(25)]
    g += '<path d="M ' + ' L '.join(f'{x},{y:.0f}' for x, y in pts) + '" fill="none" stroke="#2a2440" stroke-width="1.4"/>'
    g += ''.join(f'<circle cx="{x}" cy="{y + 4:.0f}" r="14" fill="url(#clGffc68a)" opacity=".8"/><circle cx="{x}" cy="{y + 4:.0f}" r="2.6" fill="#fff0d6"/>' for x, y in pts)
    # พื้นไม้ พรม
    g += f'<rect y="720" width="{W}" height="{H - 720}" fill="url(#v2Floor)"/>'
    g += ''.join(f'<path d="M {800 + (x - 800) * .5:.0f},720 L {x},900" stroke="#2c2654" stroke-width="2"/>' for x in range(-400, 2100, 120))
    g += '<rect y="714" width="1600" height="8" fill="#241e44"/>'
    return g

def lamp2():
    x, ty = 1290, 600
    g = f'<ellipse cx="{x}" cy="760" rx="150" ry="22" fill="#000" opacity=".25"/>'
    g += f'<rect x="{x - 80}" y="{ty}" width="160" height="16" rx="4" fill="#8a5a46"/><rect x="{x - 80}" y="{ty + 12}" width="160" height="6" fill="#5e3a30"/>'
    g += f'<path d="M {x - 70},{ty + 16} L {x - 76},760 L {x - 62},760 L {x - 56},{ty + 16} Z M {x + 70},{ty + 16} L {x + 76},760 L {x + 62},760 L {x + 56},{ty + 16} Z" fill="#6a4236"/>'
    g += f'<path d="M {x - 22},{ty} C {x - 34},{ty - 30} {x - 28},{ty - 70} {x},{ty - 80} C {x + 28},{ty - 70} {x + 34},{ty - 30} {x + 22},{ty} Z" fill="#4a3a7a"/><path d="M {x + 4},{ty - 78} C {x + 26},{ty - 66} {x + 30},{ty - 30} {x + 20},{ty} L {x + 10},{ty} C {x + 18},{ty - 30} {x + 16},{ty - 60} {x + 4},{ty - 78} Z" fill="#2e2456"/>'
    g += f'<path d="M {x - 60},{ty - 80} L {x - 40},{ty - 170} L {x + 40},{ty - 170} L {x + 60},{ty - 80} Z" fill="url(#v2Shade)"/>'
    g += f'<ellipse cx="{x}" cy="{ty + 4}" rx="160" ry="26" fill="url(#v2Pool)"/>'
    # กล่องของขวัญ 2 ชมพูกับ 1 แดงวางบนโต๊ะข้างไม่ได้ ใช้แค่ถ้วยโกโก้
    g += f'<rect x="{x + 34}" y="{ty - 22}" width="22" height="22" rx="4" fill="#efe6da"/><path d="M {x + 56},{ty - 16} q 9,3 0,11" stroke="#efe6da" stroke-width="3" fill="none"/>'
    return g

def sofa2():
    g = '<ellipse cx="790" cy="760" rx="480" ry="34" fill="#0c0a20" opacity=".45"/>'
    g += '<path d="M 420,600 C 410,470 440,430 520,428 L 1060,428 C 1140,430 1170,470 1160,600 Z" fill="url(#v2Sofa)"/>'
    g += ''.join(f'<path d="M {x},446 C {x + 30},440 {x + 150},440 {x + 180},446 L {x + 182},596 L {x - 2},596 Z" fill="#000" opacity="{op}"/>' for x, op in ((520, .0), (700, .06), (880, .0)))
    g += '<path d="M 700,440 L 700,600 M 880,440 L 880,600" stroke="#8e5254" stroke-width="3" opacity=".6"/>'
    g += '<path d="M 450,596 L 1130,596 C 1150,600 1150,640 1130,644 L 450,644 C 430,640 430,600 450,596 Z" fill="url(#v2Seat)"/>'
    g += '<path d="M 446,644 L 1134,644 L 1134,724 L 446,724 Z" fill="#9a5a54"/><path d="M 446,644 L 1134,644 L 1134,656 L 446,656 Z" fill="#000" opacity=".15"/>'
    for x0 in (366, 1114):
        g += f'<path d="M {x0},560 C {x0},520 {x0 + 100},520 {x0 + 100},560 L {x0 + 100},724 L {x0},724 Z" fill="url(#v2Sofa)"/><path d="M {x0},560 C {x0},530 {x0 + 100},530 {x0 + 100},560" stroke="#f4c0a0" stroke-width="4" fill="none" opacity=".5"/>'
    g += '<rect x="380" y="724" width="16" height="22" rx="4" fill="#3a2430"/><rect x="1184" y="724" width="16" height="22" rx="4" fill="#3a2430"/>'
    g += '<rect x="560" y="470" width="96" height="86" rx="20" fill="#2f6a48" transform="rotate(-10 608 513)"/><rect x="940" y="474" width="96" height="86" rx="20" fill="#8e2a36" transform="rotate(9 988 517)"/>'
    g += '<path d="M 950,500 L 1024,540 M 950,540 L 1024,500" stroke="#e8dcc8" stroke-width="3" transform="rotate(9 988 517)"/>'
    g += '<path d="M 446,656 C 600,700 960,700 1134,656" stroke="#7a4448" stroke-width="2" fill="none"/>'   # ผ้าห่มพาด
    g += '<path d="M 990,596 L 1100,596 L 1110,690 C 1080,700 1020,700 994,690 Z" fill="#ece2d4"/><path d="M 990,610 L 1104,610 M 992,640 L 1107,640 M 994,670 L 1109,670" stroke="#b8263a" stroke-width="5"/>'
    return g

def rug2():
    return '<ellipse cx="800" cy="820" rx="620" ry="70" fill="#4a4690"/><ellipse cx="800" cy="820" rx="590" ry="58" fill="none" stroke="#7a74c8" stroke-width="3" stroke-dasharray="12 10"/>'

def dust2():
    out = []
    for _ in range(30):
        x, y = (random.uniform(1150, 1450), random.uniform(330, 700)) if random.random() < .6 else (random.uniform(100, 360), random.uniform(120, 560))
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1, 1.8):.1f}" fill="#fff2dc" opacity="{random.uniform(.5, .85):.2f}"/>' if random.random() < .65 else
                   f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(3, 5):.1f}" fill="#fff2dc" opacity=".18" filter="url(#scBlur2)"/>')
    return '<g>' + ''.join(out) + '</g>'

S = .9
G.TREE_X = 200
cast = (stander('yuchen', 'sly', 960, 628, S * .98) +                     # ยืนพิงหลังพนักโซฟา
        sofa2() +
        sitter('ruoxi', 'happy', 432, 566, S) +                           # นั่งบนที่วางแขนซ้าย เอนเข้าหาครอบครัว
        sitter('mom', 'base', 600, SEAT, S) +
        sitter('dad', 'happy', 830, SEAT, S) +
        sitter('xiaoyu', 'happy', 712, SEAT - 4, S * 1.02) +
        f'<g transform="translate(985,{SEAT + 4 - 125 * .5:.0f}) scale(-.5,.5)" filter="url(#scHalo)">{F.delta_sit()}</g>')                # นั่งเบียดกลางระหว่างพ่อแม่
cat = ''   # เดลต้านั่งบนเบาะโซฟาข้างพ่อ (อยู่ใน cast)
gifts = (G.box(70, 790, 130, 96, 'wpSnow', '#e8d9b0', bow=False) + G.box(88, 692, 92, 30, 'wpRed', '#e2b04a', lid=8) +
         G.box(212, 794, 66, 116, 'wpStar', '#e8eefc') + G.box(290, 800, 50, 40, 'wpDots', '#ffffff', lid=7) + G.box(170, 846, 96, 74, 'wpKraft', '#b8263a', tilt=-3))

svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ครอบครัวหลินนั่งเบียดกันบนโซฟาคืนคริสต์มาส">'
       f'<defs>{G.WRAP_DEFS}{DEFS2}</defs>'
       f'<g filter="url(#scBlur)">{room2()}{G.tree()}</g>{rug2()}{lamp2()}'
       f'<rect width="{W}" height="{H}" fill="#3a3080" opacity=".18" style="mix-blend-mode:multiply"/>'
       f'{cast}{cat}{gifts}'
       '<g style="mix-blend-mode:screen">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#clG{c[1:]})" opacity="{op}"/>' for x, y, r, c, op in LIGHT.glows) + '</g>'
       f'{dust2()}{G.stipple(4200)}<rect width="{W}" height="{H}" fill="url(#v2Vig)"/></svg>')

DEFS = CL.defs({'sofa': LIGHT}) + f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{F.KNIT_DEFS}</defs></svg>'
page = G.page.replace(G.svg, svg).replace(G.DEFS, DEFS)
page = page.replace('<title>ครอบครัวหลินหน้าต้นคริสต์มาส</title>', '<title>ครอบครัวหลินบนโซฟา</title>')
page = page[:page.index('<h1>')] + '''<h1>F รอบ 2 · ครอบครัวหลินนั่งเบียดกันบนโซฟา<span>ท่านั่งอบอุ่นเบียดกัน · ห้องโทนม่วงน้ำเงินกลางคืน แสงอุ่นจากโคมไฟขวาและไฟต้นคริสต์มาสซ้าย · เงานุ่มขึ้น มีแสงฟุ้งม่วงอ่อนรอบตัวละคร · ใช้ภาพอ้างอิงเป็นแนวทางเทคนิคเท่านั้น ตัวละครและฉากออกแบบเอง</span></h1>
''' + svg + '''
<ul>
<li><b>ตำแหน่ง</b> รั่วซีนั่งที่วางแขนซ้ายเอนเข้าหาครอบครัว · คุณแม่ · น้องชายนั่งเบียดกลาง · คุณพ่อ · พี่ชายยืนพิงหลังพนักโซฟา ยิ้มเจ้าเล่ห์ · เดลต้านั่งบนเบาะโซฟาข้างคุณพ่อ</li>
<li><b>ของขวัญ</b> ยังกองใต้ต้นไม้ฝั่งซ้ายตามตำแหน่งเดิม: 3 เขียวใหญ่ (1 แดงแบนซ้อนบน) · 4 น้ำเงินทรงสูง · 2 ชมพูเล็ก · 5 คราฟต์ด้านหน้า</li>
<li><b>ห้อง</b> ผนังม่วงน้ำเงิน หน้าต่างบานไม้เห็นฟ้ากลางคืนกับต้นมะพร้าว ม่านม่วง ไฟประดับพาดผนัง โซฟาส้มอิฐนุ่ม หมอนเขียวแดง ผ้าห่มลายแถบ โต๊ะข้างกับโคมไฟอุ่นและแก้วโกโก้ พรมม่วงน้ำเงิน</li>
</ul>
</div>'''
open(os.path.join(HERE, 'group_scene_v2.html'), 'w').write(page)
print('group_scene_v2.html', len(page))
