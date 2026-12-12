"""F · Family Group Scene: ครอบครัวหลินหน้าต้นคริสต์มาส ห้องนั่งเล่นบ้านในไทย คืนคริสต์มาส 16:9 (1600x900)
ใช้ตัวละครที่อนุมัติแล้ว (characters/family_v2.py) + ระบบแสง pipeline/cinelight.py · รัน: python3 group_scene.py -> group_scene.html"""
import os, sys, re, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'characters'))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline'))
import family_v2 as F
import expressions as X
import cinelight as CL

W, H = 1600, 900
random.seed(12)
TREE_X, TREE_BASE, TREE_TOP = 300, 720, 70
WARM, COOL = '#ffe2bf', '#8fb6ff'
LIGHT = CL.Light(dir=(-.85, -.35), rim='#ffb36b', rim_w=3.4, shade='#4e5896', shade_op=.32, char_exp=.95,
                 glows=[(TREE_X, 380, 260, '#ffc68a', .55), (1210, 330, 80, '#ffe2bf', .8)])

def uniq(svg, suf):
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}{suf}"', svg)
    return re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{suf})' if not m.group(1).startswith(('knitV', 'ribs', 'fi', 'cable', 'clRim', 'rx2', 'wp', 'sc')) else m.group(0), svg)

def person(fn, expr, x, feet, S, suf):
    c = fn()
    if expr:
        c['back'], c['head'] = X.head_expr(c['key'], expr)
    head, back = c['head'], c['back']
    k = (c.get('kidhead') or 1) * c.get('headk', 1)
    if k != 1:
        head = f'<g transform="translate(0,46) scale({k}) translate(0,-46)">{head}</g>'
        back = f'<g transform="translate(0,46) scale({k}) translate(0,-46)">{back}</g>' if back else ''
    s = S * c['scale']; lf = c.get('lf', {'f': 470, 'm': 488}[c['kind']])
    body = f'<g filter="url(#clRim_room)">{back}{c["body"]}{head}</g>'
    return CL.contact_shadow(x, feet, s * 1.4) + f'<g transform="translate({x},{feet - lf * s:.1f}) scale({s:.3f})">{uniq(body, suf)}</g>'

# ---------------------------------------------------------------- ลายกระดาษห่อของขวัญ
WRAP_DEFS = '''
<pattern id="wpDots" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#f0a6bc"/><circle cx="3" cy="3" r="1.6" fill="#fff6f8"/><circle cx="8" cy="8" r="1.6" fill="#fff6f8"/></pattern>
<pattern id="wpSnow" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#2f7a52"/>
  <path d="M 13,6 L 13,20 M 7,9.5 L 19,16.5 M 7,16.5 L 19,9.5" stroke="#eaf4ee" stroke-width="1.4" stroke-linecap="round"/><circle cx="2" cy="24" r="1.2" fill="#eaf4ee"/></pattern>
<pattern id="wpStar" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#2d4a8c"/>
  <path d="M 6,3 L 7.2,6.2 L 10.4,6.4 L 7.9,8.4 L 8.8,11.6 L 6,9.8 L 3.2,11.6 L 4.1,8.4 L 1.6,6.4 L 4.8,6.2 Z" fill="#f2d47a"/><circle cx="16" cy="16" r="1.4" fill="#e8eefc"/></pattern>
<pattern id="wpRed" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#c22a38"/><path d="M 0,14 L 14,0" stroke="#d63c4a" stroke-width="3"/></pattern>
<pattern id="wpKraft" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#b4875a"/><path d="M 0,2 L 8,2 M 0,6 L 8,5.6" stroke="#a87a4e" stroke-width=".7"/></pattern>
<filter id="scBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="scBlur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="scDrop" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="6"/><feOffset dx="10" dy="8"/><feComponentTransfer><feFuncA type="linear" slope=".45"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="scVig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#0a0812" stop-opacity="0"/><stop offset="1" stop-color="#0a0812" stop-opacity=".72"/></radialGradient>
<linearGradient id="scWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2232"/><stop offset=".6" stop-color="#43343f"/><stop offset="1" stop-color="#3a2e38"/></linearGradient>
<linearGradient id="scFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3428"/><stop offset="1" stop-color="#2a1e1a"/></linearGradient>
<linearGradient id="scSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2552"/><stop offset=".7" stop-color="#2e4a8a"/><stop offset="1" stop-color="#4a6aa8"/></linearGradient>
<linearGradient id="scBeam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe2bf" stop-opacity=".22"/><stop offset="1" stop-color="#ffe2bf" stop-opacity="0"/></linearGradient>
'''

def box(x, y, w, h, fill, ribbon, lid=10, bow=True, tilt=0):
    """กล่องของขวัญหน้าตรง มีฝา เงาฝั่งขวา และโบว์ (x,y = มุมล่างซ้าย)"""
    t = y - h
    g = (f'<g transform="rotate({tilt} {x + w / 2} {y})" filter="url(#scDrop)">'
         f'<rect x="{x}" y="{t}" width="{w}" height="{h}" fill="url(#{fill})"/>'
         f'<rect x="{x + w * .72:.1f}" y="{t}" width="{w * .28:.1f}" height="{h}" fill="#0c0818" opacity=".28"/>'
         f'<rect x="{x - 3}" y="{t - 2}" width="{w + 6}" height="{lid}" fill="url(#{fill})"/><rect x="{x - 3}" y="{t + lid - 3}" width="{w + 6}" height="3" fill="#0c0818" opacity=".3"/>'
         f'<rect x="{x + w / 2 - 5:.1f}" y="{t - 2}" width="10" height="{h + 2}" fill="{ribbon}"/><rect x="{x + w / 2 + 1:.1f}" y="{t - 2}" width="4" height="{h + 2}" fill="#000" opacity=".15"/>')
    if bow:
        cx, cy = x + w / 2, t - 3
        g += (f'<path d="M {cx},{cy} C {cx - 22},{cy - 18} {cx - 26},{cy + 4} {cx},{cy} C {cx + 26},{cy + 4} {cx + 22},{cy - 18} {cx},{cy} Z" fill="{ribbon}"/>'
              f'<path d="M {cx},{cy} C {cx - 18},{cy - 14} {cx - 20},{cy - 2} {cx - 6},{cy - 1} Z" fill="#ffffff" opacity=".25"/>'
              f'<circle cx="{cx}" cy="{cy}" r="4" fill="{ribbon}"/><circle cx="{cx}" cy="{cy}" r="4" fill="#000" opacity=".18"/>')
    return g + '</g>'

def gifts():
    # ซ้ายไปขวาใต้ต้นไม้: 3 เขียวใหญ่สุด (กล่อง 1 แดงแบนขนาดกล่องมือถือวางซ้อนบน) · 4 น้ำเงินทรงสูง · 2 ชมพูเล็ก · 5 คราฟต์หนัก
    return (box(118, 792, 140, 104, 'wpSnow', '#e8d9b0', bow=False) + box(140, 688, 96, 32, 'wpRed', '#e2b04a', lid=8) +
            box(352, 798, 70, 122, 'wpStar', '#e8eefc') + box(432, 804, 52, 42, 'wpDots', '#ffffff', lid=7) +
            box(250, 850, 96, 76, 'wpKraft', '#b8263a', tilt=-2))

def tree():
    tiers = [(TREE_TOP + 40, 70), (180, 120), (300, 170), (430, 215), (560, 255)]
    g = f'<rect x="{TREE_X - 14}" y="{TREE_BASE - 80}" width="28" height="80" fill="#3a241a"/>'
    g += f'<path d="M {TREE_X - 70},{TREE_BASE} L {TREE_X - 58},{TREE_BASE - 52} L {TREE_X + 58},{TREE_BASE - 52} L {TREE_X + 70},{TREE_BASE} Z" fill="#7a1f30"/>'
    g += f'<path d="M {TREE_X - 62},{TREE_BASE - 32} L {TREE_X + 62},{TREE_BASE - 32}" stroke="#d9b45a" stroke-width="4"/>'
    for i, (y, hw) in enumerate(tiers):
        top = TREE_TOP if i == 0 else y - 150
        base = y + 110 if i < 4 else TREE_BASE - 52
        d = f'M {TREE_X},{top} C {TREE_X - hw * .3},{base - 60} {TREE_X - hw * .7},{base - 20} {TREE_X - hw},{base} Q {TREE_X},{base + 22} {TREE_X + hw},{base} C {TREE_X + hw * .7},{base - 20} {TREE_X + hw * .3},{base - 60} {TREE_X},{top} Z'
        g += f'<path d="{d}" fill="#1f4a34"/>'
        g += f'<path d="M {TREE_X},{top} C {TREE_X + hw * .3},{base - 60} {TREE_X + hw * .7},{base - 20} {TREE_X + hw},{base} Q {TREE_X + hw * .5},{base + 14} {TREE_X + 10},{base + 18} Z" fill="#14321f"/>'
        g += f'<path d="M {TREE_X - 4},{top + 20} C {TREE_X - hw * .3},{base - 50} {TREE_X - hw * .6},{base - 14} {TREE_X - hw + 6},{base - 2} Q {TREE_X - hw * .6},{base + 4} {TREE_X - hw * .4},{base - 2} Z" fill="#2f6a48"/>'
    # สายไฟประดับ + ลูกบอล
    lights, balls = '', ''
    for j in range(5):
        y0 = 150 + j * 115
        hw = 50 + j * 46
        lights += f'<path d="M {TREE_X - hw},{y0 + 30} Q {TREE_X},{y0 + 70} {TREE_X + hw},{y0 + 10}" fill="none" stroke="#6a5a3c" stroke-width="1.2"/>'
        for t in range(9):
            u = t / 8
            x = (1 - u) ** 2 * (TREE_X - hw) + 2 * u * (1 - u) * TREE_X + u * u * (TREE_X + hw)
            y = (1 - u) ** 2 * (y0 + 30) + 2 * u * (1 - u) * (y0 + 70) + u * u * (y0 + 10)
            lights += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="url(#clGffc68a)" opacity=".8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#fff4dc"/>'
        for t in range(3 + j):
            x = TREE_X + random.uniform(-hw * .8, hw * .8); y = y0 + random.uniform(45, 95)
            col = random.choice(['#c22a38', '#d9b45a', '#c9ccd6', '#c22a38'])
            balls += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(7, 11):.1f}" fill="{col}"/><circle cx="{x - 3:.1f}" cy="{y - 3:.1f}" r="2.4" fill="#fff" opacity=".55"/>'
    star = f'<path d="M {TREE_X},{TREE_TOP - 38} L {TREE_X + 9},{TREE_TOP - 12} L {TREE_X + 36},{TREE_TOP - 10} L {TREE_X + 14},{TREE_TOP + 6} L {TREE_X + 22},{TREE_TOP + 32} L {TREE_X},{TREE_TOP + 16} L {TREE_X - 22},{TREE_TOP + 32} L {TREE_X - 14},{TREE_TOP + 6} L {TREE_X - 36},{TREE_TOP - 10} L {TREE_X - 9},{TREE_TOP - 12} Z" fill="#f6dc8a"/>'
    star += f'<circle cx="{TREE_X}" cy="{TREE_TOP}" r="70" fill="url(#clGffc68a)" opacity=".6"/>'
    return g + balls + lights + star

def room():
    g = f'<rect width="{W}" height="{H}" fill="url(#scWall)"/>'
    # ไม้บัว ผนังบัวล่าง
    g += '<rect y="520" width="1600" height="150" fill="#4b3a44"/><rect y="516" width="1600" height="8" fill="#5e4a52"/>'
    g += ''.join(f'<rect x="{x}" y="540" width="170" height="110" rx="2" fill="none" stroke="#3a2c36" stroke-width="3"/>' for x in range(20, 1600, 200))
    # หน้าต่างบานเลื่อนไม้ (บ้านไทย) เห็นฟ้ากลางคืน ต้นมะพร้าว หลังคาบ้านข้าง ๆ
    wx, wy, ww, wh = 1250, 110, 300, 360
    g += f'<rect x="{wx - 16}" y="{wy - 16}" width="{ww + 32}" height="{wh + 40}" fill="#5a3e2c"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#scSky)"/>'
    g += f'<circle cx="{wx + 220}" cy="{wy + 70}" r="22" fill="#e8eefc" opacity=".9"/><circle cx="{wx + 220}" cy="{wy + 70}" r="60" fill="#8fb6ff" opacity=".12"/>'
    g += f'<path d="M {wx},{wy + 300} L {wx + 90},{wy + 250} L {wx + 180},{wy + 300} L {wx + 180},{wy + wh} L {wx},{wy + wh} Z" fill="#141a34"/>'
    g += f'<rect x="{wx + 40}" y="{wy + 300}" width="18" height="14" fill="#ffd9a0" opacity=".7"/><rect x="{wx + 110}" y="{wy + 304}" width="18" height="14" fill="#ffd9a0" opacity=".5"/>'
    g += (f'<path d="M {wx + 250},{wy + wh} C {wx + 246},{wy + 260} {wx + 240},{wy + 200} {wx + 232},{wy + 150}" stroke="#121830" stroke-width="7" fill="none"/>'
          + ''.join(f'<path d="M {wx + 232},{wy + 150} Q {wx + 232 + dx * .5},{wy + 150 + dy - 20} {wx + 232 + dx},{wy + 150 + dy}" stroke="#121830" stroke-width="6" fill="none" stroke-linecap="round"/>'
                    for dx, dy in ((-70, 20), (-50, 50), (60, 30), (70, 0), (20, 60), (-30, -10))))
    g += f'<rect x="{wx + ww / 2 - 4}" y="{wy}" width="8" height="{wh}" fill="#5a3e2c"/><rect x="{wx}" y="{wy + wh / 2 - 3}" width="{ww}" height="6" fill="#5a3e2c"/>'
    g += f'<rect x="{wx - 24}" y="{wy + wh + 16}" width="{ww + 48}" height="12" fill="#6a4a34"/>'
    # ม่านผ้าครีมสองข้าง
    for side, x0 in ((-1, wx - 40), (1, wx + ww + 40)):
        g += f'<path d="M {x0},{wy - 30} L {x0 - side * 60},{wy - 30} C {x0 - side * 40},{wy + 140} {x0 - side * 70},{wy + 300} {x0 - side * 50},{wy + 420} L {x0 + side * 4},{wy + 420} C {x0 + side * 10},{wy + 260} {x0 - side * 4},{wy + 120} {x0},{wy - 30} Z" fill="#cdb9a8"/>'
        g += f'<path d="M {x0 - side * 30},{wy - 20} C {x0 - side * 22},{wy + 140} {x0 - side * 38},{wy + 300} {x0 - side * 26},{wy + 418}" stroke="#a8907e" stroke-width="5" fill="none"/>'
    g += f'<rect x="{wx - 110}" y="{wy - 36}" width="{ww + 220}" height="8" rx="4" fill="#3a2a22"/>'
    # กรอบรูปครอบครัวบนผนัง + นาฬิกาแขวน + ไฟประดับพาดผนัง
    for fx, fy, fw, fh in ((640, 160, 120, 90), (790, 140, 90, 120), (910, 170, 130, 90)):
        g += f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#2a2024"/><rect x="{fx + 8}" y="{fy + 8}" width="{fw - 16}" height="{fh - 16}" fill="#6c5c62"/>'
        g += f'<path d="M {fx + 8},{fy + fh - 8} L {fx + fw * .35},{fy + fh * .5} L {fx + fw * .6},{fy + fh * .7} L {fx + fw - 8},{fy + fh * .45} L {fx + fw - 8},{fy + fh - 8} Z" fill="#54464e"/>'
    g += '<circle cx="1110" cy="200" r="34" fill="#e6dccf"/><circle cx="1110" cy="200" r="34" fill="none" stroke="#3a2a22" stroke-width="5"/><path d="M 1110,200 L 1110,178 M 1110,200 L 1124,206" stroke="#2a2024" stroke-width="3" stroke-linecap="round"/>'
    pts = [(560 + i * 40, 80 + 22 * (1 - ((i - 6) / 6) ** 2)) for i in range(13)]
    g += '<path d="M ' + ' L '.join(f'{x},{y:.0f}' for x, y in pts) + '" fill="none" stroke="#4a3a30" stroke-width="1.4"/>'
    g += ''.join(f'<circle cx="{x}" cy="{y + 4:.0f}" r="10" fill="url(#clGffc68a)" opacity=".7"/><circle cx="{x}" cy="{y + 4:.0f}" r="2.4" fill="#fff0d6"/>' for x, y in pts)
    # พื้นไม้ปาร์เก้
    g += f'<rect y="670" width="{W}" height="{H - 670}" fill="url(#scFloor)"/>'
    g += ''.join(f'<path d="M {800 + (x - 800) * .55:.0f},670 L {x},900" stroke="#3a2820" stroke-width="2"/>' for x in range(-400, 2100, 110))
    g += ''.join(f'<path d="M 0,{y} L 1600,{y}" stroke="#3e2c22" stroke-width="1.4" opacity=".7"/>' for y in (700, 740, 792, 856))
    g += '<rect y="664" width="1600" height="10" fill="#2a1e1a"/>'
    return g

def sofa():
    x, y, w = 560, 460, 600
    g = f'<g filter="url(#scDrop)"><rect x="{x}" y="{y}" width="{w}" height="150" rx="26" fill="#a89a96"/>'
    g += f'<rect x="{x - 30}" y="{y + 70}" width="70" height="150" rx="24" fill="#9a8c88"/><rect x="{x + w - 40}" y="{y + 70}" width="70" height="150" rx="24" fill="#8c7e7a"/>'
    g += f'<rect x="{x + 30}" y="{y + 110}" width="{w - 60}" height="90" rx="14" fill="#b6a8a2"/><rect x="{x + 30}" y="{y + 180}" width="{w - 60}" height="40" fill="#8a7c78"/>'
    g += f'<rect x="{x + w / 2 - 2}" y="{y + 20}" width="4" height="100" fill="#8a7c78"/>'
    g += f'<rect x="{x + 70}" y="{y + 40}" width="90" height="78" rx="16" fill="#8e2a36" transform="rotate(-8 {x + 115} {y + 80})"/>'
    g += f'<rect x="{x + w - 170}" y="{y + 40}" width="90" height="78" rx="16" fill="#2f6a48" transform="rotate(7 {x + w - 125} {y + 80})"/>'
    g += f'<path d="M {x + w - 160},{y + 60} L {x + w - 90},{y + 100} M {x + w - 160},{y + 100} L {x + w - 90},{y + 60}" stroke="#e8dcc8" stroke-width="3" transform="rotate(7 {x + w - 125} {y + 80})"/>'
    g += f'<rect x="{x}" y="{y + 220}" width="14" height="14" fill="#3a2820"/><rect x="{x + w - 14}" y="{y + 220}" width="14" height="14" fill="#3a2820"/></g>'
    return g

def lamp():
    x = 1210
    return (f'<rect x="{x - 3}" y="300" width="6" height="370" fill="#2a2024"/><ellipse cx="{x}" cy="670" rx="30" ry="7" fill="#2a2024"/>'
            f'<path d="M {x - 46},330 L {x - 30},260 L {x + 30},260 L {x + 46},330 Z" fill="#f2dcc0"/><path d="M {x + 10},260 L {x + 30},260 L {x + 46},330 L {x + 22},330 Z" fill="#d8bca0"/>'
            f'<path d="M {x - 46},330 L {x + 46},330 L {x + 160},670 L {x - 170},670 Z" fill="url(#scBeam)"/>')

def plant():
    x, y = 1520, 670
    g = f'<path d="M {x - 34},{y} L {x - 40},{y - 70} L {x + 40},{y - 70} L {x + 34},{y} Z" fill="#7a5a44"/>'
    for a, l in ((-60, 150), (-30, 190), (0, 210), (30, 180), (60, 140), (-80, 110), (80, 120)):
        import math
        ex = x + math.sin(math.radians(a)) * l; ey = y - 70 - math.cos(math.radians(a)) * l
        g += f'<path d="M {x},{y - 70} Q {(x + ex) / 2},{ey + 20} {ex:.0f},{ey:.0f}" stroke="#1f4030" stroke-width="3" fill="none"/>'
        g += f'<ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="34" ry="22" fill="#24503a" transform="rotate({a} {ex:.0f} {ey:.0f})"/><ellipse cx="{ex - 6:.0f}" cy="{ey - 4:.0f}" rx="16" ry="9" fill="#2f6a48" transform="rotate({a} {ex:.0f} {ey:.0f})"/>'
    return g

def rug():
    return ('<ellipse cx="860" cy="820" rx="560" ry="70" fill="#6a1e2c"/><ellipse cx="860" cy="820" rx="530" ry="60" fill="none" stroke="#d9b45a" stroke-width="3" stroke-dasharray="14 10"/>'
            '<ellipse cx="860" cy="820" rx="480" ry="50" fill="#7a2434"/>')

def stipple(n=5200):
    out = []
    for _ in range(n):
        x, y = random.uniform(0, W), random.uniform(0, H)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5, 1.1):.1f}" fill="{random.choice(["#ffffff", "#000000"])}" opacity="{random.uniform(.03, .08):.2f}"/>')
    return '<g>' + ''.join(out) + '</g>'

def dust():
    out = []
    for _ in range(26):   # ในลำแสงโคมไฟ และรอบต้นไม้
        if random.random() < .5: x, y = random.uniform(1080, 1340), random.uniform(360, 640)
        else: x, y = random.uniform(160, 460), random.uniform(160, 560)
        if random.random() < .65:
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1, 1.8):.1f}" fill="#fff2dc" opacity="{random.uniform(.5, .85):.2f}"/>')
        else:
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(3, 5):.1f}" fill="#fff2dc" opacity="{random.uniform(.12, .25):.2f}" filter="url(#scBlur2)"/>')
    return '<g>' + ''.join(out) + '</g>'

FEET = 846; S = 1.14
cast = (person(F.c_dad, 'base', 650, FEET - 18, S * .97, '_dad') +
        person(F.c_yuchen, 'sly', 1170, FEET - 16, S * .97, '_yc') +
        person(F.c_mom, 'base', 815, FEET - 6, S * .99, '_ma') +
        person(F.c_ruoxi, 'base', 990, FEET + 4, S, '_rx') +
        person(F.c_xiaoyu, 'happy', 540, FEET + 22, S * .96, '_xy'))
cat = f'{CL.contact_shadow(182, 884, .9, 40)}<g transform="translate(180,{884 - 125 * .55:.0f}) scale(-.55,.55)">{F.delta_sit()}</g>'

svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ครอบครัวหลินกับแมวเดลต้าหน้าต้นคริสต์มาส">'
       f'<defs>{WRAP_DEFS}</defs>'
       f'<g filter="url(#scBlur)">{room()}{lamp()}{plant()}{sofa()}</g>'
       f'{rug()}{tree()}'
       f'<rect width="{W}" height="{H}" fill="{LIGHT.ambient}" opacity=".2" style="mix-blend-mode:multiply"/>'
       f'{gifts()}{cast}{cat}'
       '<g style="mix-blend-mode:screen">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#clG{c[1:]})" opacity="{op}"/>' for x, y, r, c, op in LIGHT.glows) + '</g>'
       f'{dust()}{stipple()}<rect width="{W}" height="{H}" fill="url(#scVig)"/></svg>')

DEFS = CL.defs({'room': LIGHT}) + f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{F.KNIT_DEFS}</defs></svg>'
page = f'''<title>ครอบครัวหลินหน้าต้นคริสต์มาส</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&display=swap">
<style>
/* Single 16:9 scene with notes below; dark single theme to match channel sheets. */
:root {{ --bg:#11141c; --fg:#eceaf2; --muted:#9a98ac; color-scheme:dark; }}
body {{ background:var(--bg); color:var(--fg); font-family:"IBM Plex Sans Thai",sans-serif; }}
.wrap {{ max-width:1280px; margin:0 auto; padding:24px max(16px,env(safe-area-inset-right,0px)) 60px max(16px,env(safe-area-inset-left,0px)); display:grid; gap:18px; }}
h1 {{ margin:0; font-size:1.5rem; text-wrap:balance; }} h1 span {{ display:block; font-size:.9rem; color:var(--muted); font-weight:400; margin-top:4px; }}
svg {{ display:block; width:100%; height:auto; border-radius:8px; }}
ul {{ margin:0; padding-left:1.2em; color:var(--muted); line-height:1.75; max-width:80ch; }} li b {{ color:var(--fg); font-weight:600; }}
</style>
{DEFS}
<div class="wrap">
<h1>F · ครอบครัวหลินหน้าต้นคริสต์มาส<span>ห้องนั่งเล่นบ้านในไทย คืนวันคริสต์มาส · 16:9 · แสงหลักจากไฟต้นคริสต์มาสฝั่งซ้าย แสงรองจากโคมตั้งพื้น หน้าต่างเป็นฟ้ากลางคืนสีคราม</span></h1>
{svg}
<ul>
<li><b>ตำแหน่งคน</b> ซ้ายไปขวา: น้องชาย (หน้าสุด ใกล้กองของขวัญ) · คุณพ่อ · คุณแม่ · รั่วซี (กลางภาพ) · พี่ชาย (ยิ้มเจ้าเล่ห์) · เดลต้านั่งหน้ากองของขวัญฝั่งซ้าย</li>
<li><b>กองของขวัญใต้ต้นไม้</b> ซ้ายไปขวา: กล่อง 3 เขียวลายเกล็ดหิมะใหญ่สุด มีกล่อง 1 แดงแบนขนาดกล่องมือถือ ริบบิ้นทอง วางซ้อนบน · กล่อง 4 น้ำเงินลายดาวทรงสูง · กล่อง 2 ชมพูลายจุดเล็ก · ด้านหน้า กล่อง 5 กระดาษคราฟต์หนัก ริบบิ้นแดง</li>
<li><b>ห้อง</b> หน้าต่างบานไม้ มองเห็นต้นมะพร้าวกับหลังคาบ้านข้าง ๆ · โซฟาผ้าเทาครีม หมอนแดงเขียว · ผนังบัว · กรอบรูปครอบครัว · นาฬิกาแขวน · ไฟประดับพาดผนัง · ต้นมอนสเตอร่า · พรมแดงขอบทอง · พื้นไม้ปาร์เก้</li>
<li>โทนช่อง: ห้องน้ำตาลอมม่วง แสงอุ่นขาวพีช ไม่ออกเหลือง · ฉากหลังเบาเบลอ · เม็ดเกรน · ฝุ่นในลำแสง · เงาตกเยื้องขวาล่าง · แสงขอบส้มทองที่ตัวละครฝั่งต้นไม้</li>
</ul>
</div>'''
open(os.path.join(HERE, 'group_scene.html'), 'w').write(page)
print('group_scene.html', len(page))
