# Architectural presentation graphics, all from the same metric layout as world/palace.py.
import math, random
from world import *

PAPER, PAPER2, INK, INK2 = '#f3eee4', '#e8e0d2', '#34304a', '#7a7390'
JADE, ROSE, STONE, WOOD, WATER, LAV = '#a9cfba', '#e9c3c8', '#cfc8bb', '#b08a6a', '#9fc3cf', '#c9a8ff'
FT = 'font-family="IBM Plex Sans Thai, sans-serif"'

def T(x, y, s, txt, size=13, fill=INK, w=600, anchor='middle', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {FT} {extra}>{txt}</text>'

# plan transform: metres -> frame px (north up)
PS, PX, PY = 18.5, 270, 772
def pp(X, Z): return PX + X * PS, PY - Z * PS
def prect(x0, z0, x1, z1, fill, extra=''):
    a = pp(x0, z1); b = pp(x1, z0)
    return f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0]-a[0]:.1f}" height="{b[1]-a[1]:.1f}" fill="{fill}" {extra}/>'
def pline(pts, stroke=INK, w=2, extra=''):
    d = 'M ' + ' L '.join(f'{pp(*q)[0]:.1f},{pp(*q)[1]:.1f}' for q in pts)
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="none" stroke-linecap="square" {extra}/>'

def paper_bg(title, sub=''):
    o = f'<rect width="540" height="960" fill="#221d30"/><rect x="18" y="120" width="504" height="760" rx="6" fill="{PAPER}"/>'
    o += '<g opacity=".35">' + ''.join(f'<path d="M {x},120 L {x},880" stroke="#d9d0c0" stroke-width=".6"/>' for x in range(36, 522, 18)) \
         + ''.join(f'<path d="M 18,{y} L 522,{y}" stroke="#d9d0c0" stroke-width=".6"/>' for y in range(138, 880, 18)) + '</g>'
    o += T(270, 62, 1, title, 24, '#f2eefa', 700) + (T(270, 92, 1, sub, 14, '#b9b2d6', 500) if sub else '')
    return o

def compass(x, y):
    return (f'<g transform="translate({x},{y})"><circle r="16" fill="none" stroke="{INK}" stroke-width="1.2"/><path d="M 0,-14 L 5,4 L 0,0 L -5,4 Z" fill="{INK}"/>'
            + T(0, -20, 1, 'N', 10, INK, 700) + '</g>')

def scalebar(x, y):
    o = f'<g transform="translate({x},{y})">'
    for i in range(4):
        o += f'<rect x="{i*PS*2:.1f}" y="0" width="{PS*2:.1f}" height="5" fill="{INK if i%2==0 else PAPER}" stroke="{INK}" stroke-width=".8"/>'
    o += T(0, 18, 1, '0', 9, INK2, 500) + T(PS * 8, 18, 1, '8 ม.', 9, INK2, 500) + '</g>'
    return o

def walls_existing(fill=True):
    """thick poché walls with openings; broken bits for the 'before' survey."""
    o = ''
    F = PAPER2 if fill else 'none'
    # outer compound wall
    o += pline([(-1.4, 1), (-12, 1), (-12, 29), (12, 29), (12, 1), (1.4, 1)], INK, 5)
    # main hall
    o += prect(-9, 20, 9, 25, F) + pline([(-9, 21.2), (-9, 25), (9, 25), (9, 21.2), (1.4, 21.2)], INK, 3.4) + pline([(-1.4, 21.2), (-9, 21.2)], INK, 3.4)
    for x in (-9, -5.4, -1.8, 1.8, 5.4, 9):
        c = pp(x, 20); o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.6" fill="{INK}"/>'
    o += pline([(0, 21.2), (0, 25)], INK, 2.2)
    # wings
    for m in (-1, 1):
        xa, xb = (-11, -8.2) if m < 0 else (8.2, 11)
        o += prect(xa, 6, xb, 18.6, F) + pline([(xb if m < 0 else xa, 7.0), (xb if m < 0 else xa, 6), (xa if m < 0 else xb, 6), (xa if m < 0 else xb, 18.6), (xb if m < 0 else xa, 18.6), (xb if m < 0 else xa, 10.2)], INK, 3.2)
        o += pline([(xa, 12.6), (xb, 12.6)], INK, 2)
        for z in (6.2, 9.4, 12.6, 15.8, 18.6):
            c = pp(7 * m, z); o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.2" fill="{INK}"/>'
    # gate
    o += prect(-2.4, 0.4, 2.4, 1.6, F) + pline([(-2.4, 0.4), (-2.4, 1.6)], INK, 3) + pline([(2.4, 0.4), (2.4, 1.6)], INK, 3)
    return o

def plan_existing():
    o = paper_bg('แปลนเดิม · Existing Plan', 'สำรวจสภาพตำหนักเย็นก่อนปรับปรุง')
    o += prect(-7, 1.5, 7, 19.2, '#e4dccb')
    r = random.Random(3)
    for _ in range(90):   # weeds survey marks
        x, z = r.uniform(-6.6, 6.6), r.uniform(2, 18.8)
        if 1 < x < 6 and 8.6 < z < 14.4: continue
        c = pp(x, z); o += f'<path d="M {c[0]-3:.0f},{c[1]:.0f} l 3,-5 l 3,5" stroke="#8a9160" stroke-width="1.1" fill="none"/>'
    c = pp(3.5, 11.5)
    o += f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{2.6*PS:.1f}" ry="{3.0*PS:.1f}" fill="#d6c8b0" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    o += prect(3.6, 14.6, 6.4, 17.4, 'none', f'stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"')
    c = pp(-4.2, 10); o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{2.0*PS:.1f}" fill="none" stroke="{INK2}" stroke-width="1.2" stroke-dasharray="2 3"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3" fill="{INK2}"/>'
    o += walls_existing()
    # damage markers
    for (x, z, n) in ((-6, 23, 1), (5, 23.5, 2), (-9.6, 11, 3), (9.6, 14, 4), (5, 16, 5), (3.5, 11.5, 6)):
        c = pp(x, z)
        o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="9" fill="#8e1b24"/>' + T(c[0], c[1] + 4, 1, str(n), 10, '#fff', 700)
    notes = ['1 หลังคารั่ว กระเบื้องหลุด', '2 ผนังร้าว ประตูหน้าต่างพัง', '3 ปีกตะวันตก ปลวกกินเสา', '4 ปีกตะวันออก ฝุ่นและหยากไย่', '5 ศาลาหลังคาพัง ราวหัก', '6 บ่อปลาแห้ง ดินแตก']
    for i, t in enumerate(notes):
        o += T(40 + (i % 2) * 240, 812 + (i // 2) * 22, 1, t, 12, INK, 500, 'start')
    o += compass(484, 160) + scalebar(40, 150)
    return o

ZONES = [
    ('ห้องนอน', (-9, 21.2, 0, 25), ROSE, (-4.5, 23.1)),
    ('ห้องนั่งเล่น', (0, 21.2, 9, 25), '#d8cdea', (4.5, 23.1)),
    ('มุมจิบชา', (8.2, 6, 11, 12.6), JADE, (9.6, 9.3)),
    ('ห้องเสี่ยวเถา · ครัว', (-11, 6, -8.2, 18.6), '#efdcc4', (-9.6, 12.3)),
    ('ห้องเก็บของ', (8.2, 12.6, 11, 18.6), '#ddd6ca', (9.6, 15.6)),
]

def plan_proposed(zoning=True, callouts=True, reveal=1.0):
    o = paper_bg('แปลนใหม่ · Proposed Plan', 'แบ่งพื้นที่ใช้สอยใหม่ทั้งตำหนัก')
    o += prect(-7, 1.5, 7, 19.2, '#e9e4d8')
    o += '<g opacity=".5">' + ''.join(pline([(x, 1.5), (x, 19.2)], '#cfc8bb', .6) for x in range(-6, 7)) + ''.join(pline([(-7, z), (7, z)], '#cfc8bb', .6) for z in range(2, 20)) + '</g>'
    if zoning:
        for name, (x0, z0, x1, z1), col, _ in ZONES:
            o += prect(x0, z0, x1, z1, col, 'opacity=".85"')
        o += prect(-6.6, 6, -5.6, 18.6, '#b9d3a8') + prect(5.6, 6, 6.6, 18.6, '#b9d3a8')
    # path, pond, pavilion, tree, garden
    o += prect(-0.9, 1.6, 0.9, 19.2, '#d9d3c6')
    for k in range(14):
        o += pline([(-0.9, 2 + k * 1.22), (0.9, 2 + k * 1.22)], '#b5ae9f', 0.8)
    c = pp(3.5, 11.5)
    o += f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{2.3*PS:.1f}" ry="{2.7*PS:.1f}" fill="{WATER}" stroke="{INK}" stroke-width="1.6"/>'
    o += prect(3.6, 14.6, 6.4, 17.4, '#cfe2d7', f'stroke="{INK}" stroke-width="1.6"')
    pc = pp(5, 16); o += f'<path d="M {pc[0]-26:.0f},{pc[1]-26:.0f} L {pc[0]+26:.0f},{pc[1]+26:.0f} M {pc[0]+26:.0f},{pc[1]-26:.0f} L {pc[0]-26:.0f},{pc[1]+26:.0f}" stroke="{INK2}" stroke-width=".8"/>'
    c = pp(-4.2, 10); o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{2.0*PS:.1f}" fill="#b9d3a8" opacity=".9"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3" fill="{INK2}"/>'
    for (x, z) in ((-3.4, 4.6), (-4.4, 5), (4.2, 4.6), (6.1, 9.4)):
        c = pp(x, z); o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="6" fill="#b9d3a8" stroke="{INK2}" stroke-width=".8"/>'
    o += walls_existing(not zoning)
    # furniture symbols
    o += prect(-8.6, 22.4, -6.6, 24.6, '#fff', f'stroke="{INK}" stroke-width="1.2"')   # bed
    o += prect(2.2, 22.4, 5.0, 23.6, '#fff', f'stroke="{INK}" stroke-width="1.2"')    # tea table
    o += prect(9.0, 8.4, 10.4, 10.2, '#fff', f'stroke="{INK}" stroke-width="1.2"')
    if callouts:
        cards = [('ห้องนอน', (-4.5, 23.1), (60, 170)), ('ห้องนั่งเล่น', (4.5, 23.1), (370, 170)), ('สวนกลางตำหนัก', (-3, 14.5), (40, 420)),
                 ('บ่อปลา', (3.5, 11.5), (390, 560)), ('ศาลาพักผ่อน', (5, 16), (390, 330)), ('มุมจิบชา', (9.6, 9.3), (400, 660))]
        for name, (x, z), (cx, cy) in cards:
            p = pp(x, z)
            w = 18 + len(name) * 9.6
            o += f'<path d="M {p[0]:.0f},{p[1]:.0f} L {cx + w/2:.0f},{cy + 14:.0f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="3.4" fill="{INK}"/>'
            o += f'<rect x="{cx}" y="{cy}" width="{w:.0f}" height="28" rx="14" fill="#fffaf2" stroke="{INK}" stroke-width="1.2"/>' + T(cx + w / 2, cy + 19, 1, name, 13, INK, 600)
    o += compass(484, 160) + scalebar(40, 150)
    leg = [(ROSE, 'พักผ่อน'), ('#d8cdea', 'นั่งเล่น'), (JADE, 'จิบชา'), (WATER, 'น้ำ'), ('#b9d3a8', 'สวน')]
    for i, (c, t) in enumerate(leg):
        o += f'<rect x="{40 + i*96}" y="820" width="14" height="14" rx="3" fill="{c}" stroke="{INK}" stroke-width=".8"/>' + T(60 + i * 96, 832, 1, t, 12, INK, 500, 'start')
    o += T(270, 862, 1, 'พื้นที่รวม 24 × 28 ม. · ลานกลาง 14 × 17 ม.', 12, INK2, 500)
    return o

# ------------------------------------------------------------------ isometric
IS = 12.5
def iso(X, Y, Z, ox=270, oy=560):
    u, v = X, Z - 14
    return ox + (u - v) * 0.866 * IS, oy - (u + v) * 0.5 * IS - Y * IS

def ipoly(pts, fill, extra='', **k):
    d = 'M ' + ' L '.join(f'{iso(*q, **k)[0]:.1f},{iso(*q, **k)[1]:.1f}' for q in pts) + ' Z'
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def ibox(x0, x1, z0, z1, y0, y1, top, south, west, **k):
    return (ipoly([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], south, **k)
            + ipoly([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], west, **k)
            + ipoly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], top, **k))

def iroof_x(x0, x1, z0, z1, y, ridge, c1, c2, **k):
    zm = (z0 + z1) / 2
    return (ipoly([(x0, y, z1), (x1, y, z1), (x1, ridge, zm), (x0, ridge, zm)], c2, **k)
            + ipoly([(x0, y, z0), (x0, ridge, zm), (x0, y, z1)], '#4a4c58', **k)
            + ipoly([(x0, y, z0), (x1, y, z0), (x1, ridge, zm), (x0, ridge, zm)], c1, **k))

def iroof_z(x0, x1, z0, z1, y, ridge, c1, c2, **k):
    xm = (x0 + x1) / 2
    return (ipoly([(x1, y, z0), (x1, y, z1), (xm, ridge, z1), (xm, ridge, z0)], c2, **k)
            + ipoly([(x0, y, z0), (x0, y, z1), (xm, ridge, z1), (xm, ridge, z0)], c1, **k)
            + ipoly([(x0, y, z0), (x1, y, z0), (xm, ridge, z0)], '#4a4c58', **k))

def iso_view(cut=True, k=None):
    k = k or {}
    o = ''
    # site
    o += ipoly([(-12, 0, 1), (12, 0, 1), (12, 0, 29), (-12, 0, 29)], '#d9d3c6', **k)
    o += ipoly([(-7, 0.02, 1.5), (7, 0.02, 1.5), (7, 0.02, 19.2), (-7, 0.02, 19.2)], '#e8e2d6', **k)
    o += ipoly([(-0.9, 0.03, 1.6), (0.9, 0.03, 1.6), (0.9, 0.03, 19.2), (-0.9, 0.03, 19.2)], '#cfc8bb', **k)
    for m in (-1, 1):
        o += ipoly([(m * 6.6, 0.03, 6), (m * 5.6, 0.03, 6), (m * 5.6, 0.03, 18.6), (m * 6.6, 0.03, 18.6)], '#a9c79a', **k)
    pts = [(3.5 + 2.3 * math.cos(a), 0.04, 11.5 + 2.7 * math.sin(a)) for a in [i * math.pi / 18 for i in range(36)]]
    o += ipoly(pts, '#8fb9c6', **k)
    # walls (back and sides) low
    o += ibox(-12, 12, 28.6, 29, 0, 3, '#c9c1b2', '#e9e3d6', '#bdb4a4', **k)
    o += ibox(-12, -11.6, 1, 29, 0, 3, '#c9c1b2', '#e9e3d6', '#d6cfc2', **k)
    # main hall: interior cut open to show rooms
    o += ibox(-9, 9, 20, 25, 0, 0.45, '#cfc8bb', '#a7a39c', '#b9b4ab', **k)
    if cut:
        o += ipoly([(-9, 0.46, 21.2), (0, 0.46, 21.2), (0, 0.46, 25), (-9, 0.46, 25)], ROSE, **k)
        o += ipoly([(0, 0.46, 21.2), (9, 0.46, 21.2), (9, 0.46, 25), (0, 0.46, 25)], '#d8cdea', **k)
        o += ibox(-9, 9, 24.8, 25, 0.45, 2.0, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
        o += ibox(-0.1, 0.1, 21.2, 25, 0.45, 2.0, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
        o += ibox(-8.4, -6.6, 22.6, 24.6, 0.45, 1.0, '#f2ede2', '#4a3226', '#6a4836', **k)
        o += ibox(2.2, 5.0, 22.4, 23.6, 0.45, 0.85, '#6a4836', '#4a3226', '#5a3e30', **k)
        o += ibox(-9, -8.8, 21.2, 25, 0.45, 2.0, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
    else:
        o += ibox(-9, 9, 21.2, 25, 0.45, 3.5, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
        o += iroof_x(-9.9, 9.9, 19.1, 26.4, 3.8, 6.4, '#585b68', '#3d3f4a', **k)
    # wings with roofs
    for m in (-1, 1):
        xa, xb = (-11, -8.2) if m < 0 else (8.2, 11)
        o += ibox(xa, xb, 6, 18.6, 0, 3.2, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
        o += iroof_z(xa - 0.8, xb + 0.8, 5.7, 18.9, 3.4, 5.6, '#585b68', '#3d3f4a', **k)
    # tree
    tx, ty = iso(-4.2, 3.6, 10, **{kk: v for kk, v in k.items()})
    o += f'<path d="M {iso(-4.2,0,10,**k)[0]:.1f},{iso(-4.2,0,10,**k)[1]:.1f} L {tx:.1f},{ty:.1f}" stroke="#4a3a36" stroke-width="3"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="{IS*2:.1f}" fill="#7fa774"/><circle cx="{tx-6:.1f}" cy="{ty-6:.1f}" r="{IS*1.1:.1f}" fill="#9cc08c"/>'
    # pavilion
    o += ibox(3.6, 6.4, 14.6, 17.4, 0, 0.4, '#cfc8bb', '#a7a39c', '#b9b4ab', **k)
    for (x, z) in ((3.8, 14.8), (6.2, 14.8), (3.8, 17.2), (6.2, 17.2)):
        o += ibox(x - 0.1, x + 0.1, z - 0.1, z + 0.1, 0.4, 2.8, '#4a3226', '#4a3226', '#6a4836', **k)
    pk = (5, 4.6, 16)
    o += ipoly([(3.0, 2.8, 18.0), (7.0, 2.8, 18.0), pk], '#3d3f4a', **k) + ipoly([(7.0, 2.8, 14.0), (7.0, 2.8, 18.0), pk], '#3d3f4a', **k)
    o += ipoly([(3.0, 2.8, 14.0), (3.0, 2.8, 18.0), pk], '#585b68', **k) + ipoly([(3.0, 2.8, 14.0), (7.0, 2.8, 14.0), pk], '#6c6f7c', **k)
    # gate
    o += ibox(-2.4, 2.4, 0.4, 1.6, 0, 3.4, '#bdb4a4', '#ece6da', '#cfc6b8', **k)
    o += iroof_x(-2.8, 2.8, 0.1, 1.9, 3.4, 4.6, '#585b68', '#3d3f4a', **k)
    return o

def iso_page():
    o = paper_bg('มุมมองไอโซเมตริก · Isometric', 'ผ่าหลังคาตำหนักหลักให้เห็นห้องด้านใน')
    o += iso_view(True)
    labs = [('ห้องนอน', (-4.5, 0.5, 23), (60, 190)), ('ห้องนั่งเล่น', (4.5, 0.5, 23), (360, 160)), ('ศาลาพักผ่อน', (5, 3.4, 16), (400, 320)),
            ('บ่อปลา', (3.5, 0, 11.5), (420, 540)), ('สวนกลาง', (-3, 0, 13), (44, 520)), ('มุมจิบชา', (9.6, 3.2, 9), (420, 700))]
    for name, q, (cx, cy) in labs:
        p = iso(*q); w = 18 + len(name) * 9.6
        o += f'<path d="M {p[0]:.0f},{p[1]:.0f} L {cx + w/2:.0f},{cy + 14:.0f}" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4 3"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="3" fill="{INK}"/>'
        o += f'<rect x="{cx}" y="{cy}" width="{w:.0f}" height="28" rx="14" fill="#fffaf2" stroke="{INK}" stroke-width="1.1"/>' + T(cx + w / 2, cy + 19, 1, name, 13, INK, 600)
    return o

# ------------------------------------------------------------------ material board
def material_board():
    o = paper_bg('บอร์ดวัสดุและสี · Material Board', 'ของจริงที่หลินเยว่แลกมาจากเครื่องประดับ')
    cards = [
        (40, 150, 'ไม้เนื้อแข็งสีเข้ม', 'เสา ประตู เฟอร์นิเจอร์', 'wood'),
        (282, 150, 'กระเบื้องหลังคาเทาเข้ม', 'เปลี่ยนแผ่นที่แตก', 'tile'),
        (40, 400, 'ผ้าทอลินินขาวนวล', 'ม่าน เบาะ ผ้าปูเตียง', 'linen'),
        (282, 400, 'หินธรรมชาติ', 'ทางเดิน ขอบบ่อ', 'stone'),
        (40, 650, 'เครื่องเคลือบเขียวหยก', 'ถ้วยชา แจกัน', 'celadon'),
    ]
    for x, y, t, s, kind in cards:
        o += f'<rect x="{x+6}" y="{y+8}" width="218" height="200" rx="8" fill="#000" opacity=".12" filter="url(#sh)"/>'
        o += f'<rect x="{x}" y="{y}" width="218" height="200" rx="8" fill="#fffaf2" stroke="#d6ccbb"/>'
        sw = f'<clipPath id="sw{kind}"><rect x="{x+10}" y="{y+10}" width="198" height="130" rx="5"/></clipPath><g clip-path="url(#sw{kind})">'
        if kind == 'wood':
            sw += f'<rect x="{x}" y="{y}" width="218" height="150" fill="#5a3e30"/>' + ''.join(
                f'<path d="M {x},{y+14+i*11} C {x+60},{y+8+i*11} {x+140},{y+22+i*11} {x+218},{y+12+i*11}" stroke="{["#4a3226","#6a4836","#3f2a20"][i%3]}" stroke-width="{2+i%3}" fill="none"/>' for i in range(14))
            sw += f'<ellipse cx="{x+140}" cy="{y+70}" rx="16" ry="7" fill="none" stroke="#3f2a20" stroke-width="2"/>'
        elif kind == 'tile':
            sw += f'<rect x="{x}" y="{y}" width="218" height="150" fill="#3d3f4a"/>' + ''.join(
                f'<path d="M {x+j*22-(i%2)*11},{y+20+i*18} a 11,11 0 0,0 22,0" fill="{"#585b68" if (i+j)%3 else "#4a4c58"}" stroke="#2a2b33" stroke-width="1.4"/>' for i in range(8) for j in range(12))
        elif kind == 'linen':
            sw += f'<rect x="{x}" y="{y}" width="218" height="150" fill="#efe9de"/>' + ''.join(
                f'<path d="M {x},{y+i*3} L {x+218},{y+i*3}" stroke="#e0d8ca" stroke-width="1"/>' for i in range(50)) + ''.join(
                f'<path d="M {x+i*3},{y} L {x+i*3},{y+150}" stroke="#e6dfd2" stroke-width=".8"/>' for i in range(74))
            sw += f'<path d="M {x+120},{y} C {x+110},{y+60} {x+160},{y+90} {x+150},{y+150}" stroke="#d6ccbb" stroke-width="6" fill="none" opacity=".6"/>'
        elif kind == 'stone':
            r = random.Random(4)
            sw += f'<rect x="{x}" y="{y}" width="218" height="150" fill="#8f8a84"/>'
            for i in range(5):
                for j in range(4):
                    px, py = x + 6 + i * 44 + r.uniform(-4, 4), y + 6 + j * 38 + r.uniform(-4, 4)
                    sw += f'<path d="M {px},{py+6} L {px+20},{py} L {px+40},{py+8} L {px+38},{py+32} L {px+14},{py+34} L {px},{py+26} Z" fill="{r.choice(["#b4afa5","#cdc8be","#a39e95"])}"/>'
        else:
            sw += f'<rect x="{x}" y="{y}" width="218" height="150" fill="#e9f1ec"/>'
            sw += f'<path d="M {x+50},{y+40} C {x+50},{y+110} {x+110},{y+110} {x+110},{y+40} Z" fill="#a9cfba"/><path d="M {x+80},{y+42} C {x+90},{y+90} {x+104},{y+96} {x+110},{y+40} Z" fill="#7fae96"/>'
            sw += f'<path d="M {x+140},{y+20} C {x+136},{y+50} {x+120},{y+60} {x+122},{y+100} C {x+124},{y+130} {x+180},{y+130} {x+182},{y+100} C {x+184},{y+60} {x+168},{y+50} {x+164},{y+20} Z" fill="#bcd9ca"/>'
            sw += f'<ellipse cx="{x+80}" cy="{y+40}" rx="30" ry="6" fill="#7fae96"/><path d="M {x+124},{y+70} L {x+180},{y+70}" stroke="#5f8f80" stroke-width="2"/>'
        sw += '</g>'
        o += sw + T(x + 14, y + 166, 1, t, 14, INK, 600, 'start') + T(x + 14, y + 186, 1, s, 11, INK2, 500, 'start')
    # palette column
    pal = [('#4a3226', 'ไม้เข้ม'), ('#ece6da', 'ขาวนวล'), ('#9a958c', 'เทาหิน'), ('#7fae96', 'เขียวหยกหม่น'), ('#3d3f4a', 'กระเบื้อง'), ('#e9c3c8', 'ชมพูอ่อน')]
    for i, (c, n) in enumerate(pal):
        y = 662 + i * 32
        o += f'<rect x="290" y="{y}" width="40" height="24" rx="4" fill="{c}" stroke="#d6ccbb"/>' + T(340, y + 17, 1, n, 12, INK, 500, 'start') + T(500, y + 17, 1, c, 10, INK2, 500, 'end')
    return o

# ------------------------------------------------------------------ exploded axonometric: tea table + cushion + tea set
def exploded(gap=1.0):
    o = paper_bg('แยกชิ้นส่วน · Exploded Axonometric', 'โต๊ะน้ำชาตัวเก่า ขัดใหม่และเสริมขา')
    k = dict(ox=270, oy=640)
    def B(x0, x1, z0, z1, y0, y1, top, s, w):
        return ibox(x0, x1, z0 + 14, z1 + 14, y0, y1, top, s, w, **k)
    g = gap
    parts = []
    # legs
    legs = ''
    for (x, z) in ((-5, -3), (5, -3), (-5, 3), (5, 3)):
        legs += B(x - 0.6, x + 0.6, z - 0.6, z + 0.6, 0, 6, '#6a4836', '#4a3226', '#5a3e30')
    parts.append(('ขาไม้ 4 ขา เสริมสลักใหม่', legs, (5, 3, 3)))
    apron = B(-5.6, 5.6, -3.6, -3.0, 6 + 2 * g, 7 + 2 * g, '#6a4836', '#4a3226', '#5a3e30') + B(-5.6, -5.0, -3.6, 3.6, 6 + 2 * g, 7 + 2 * g, '#6a4836', '#4a3226', '#5a3e30')
    parts.append(('กรอบใต้โต๊ะ', apron, (-5.6, 7 + 2 * g, -3.3)))
    top = B(-6.6, 6.6, -4.6, 4.6, 7 + 5 * g, 8 + 5 * g, '#8a5e44', '#5a3e30', '#6a4836')
    top += ''.join(ipoly([(x, 8 + 5 * g + 0.01, -4.4 + 14), (x + 0.2, 8 + 5 * g + 0.01, -4.4 + 14), (x + 0.2, 8 + 5 * g + 0.01, 4.4 + 14), (x, 8 + 5 * g + 0.01, 4.4 + 14)], '#7a5038', **k) for x in (-4, -1.5, 1, 3.5))
    parts.append(('หน้าโต๊ะ ขัดและลงน้ำมัน', top, (6.6, 8 + 5 * g, 0)))
    cush = B(-4, 4, -2.6, 2.6, 8.5 + 8 * g, 9.6 + 8 * g, '#cbe5d6', '#7fae96', '#a9cfba')
    parts.append(('เบาะผ้าลินินสีเขียวหยก', cush, (4, 9.6 + 8 * g, 0)))
    tea = ''
    for (x, z, h) in ((-1.5, 0, 1.6), (1.4, -0.8, 0.8), (2.4, 0.8, 0.8)):
        tea += B(x - 0.6, x + 0.6, z - 0.6, z + 0.6, 10 + 11 * g, 10 + 11 * g + h, '#e9f1ec', '#a9cfba', '#cfe3d8')
    parts.append(('ชุดน้ำชาเครื่องเคลือบ', tea, (2.4, 10.8 + 11 * g, 0.8)))
    for name, svg, anchor in parts:
        o += svg
    # guide lines between parts
    for (x, z) in ((-5, -3), (5, -3), (5, 3)):
        a = iso(x, 6, z + 14, **k); b = iso(x, 7 + 5 * g, z + 14, **k)
        o += f'<path d="M {a[0]:.0f},{a[1]:.0f} L {b[0]:.0f},{b[1]:.0f}" stroke="{INK2}" stroke-width="1" stroke-dasharray="4 4"/>'
    a = iso(0, 8 + 5 * g, 14, **k); b = iso(0, 8.5 + 8 * g, 14, **k)
    o += f'<path d="M {a[0]:.0f},{a[1]:.0f} L {b[0]:.0f},{b[1]:.0f}" stroke="{INK2}" stroke-width="1" stroke-dasharray="4 4"/>'
    ys = [760, 620, 520, 400, 280]
    for (name, svg, q), y in zip(parts, ys):
        p = iso(q[0], q[1], q[2] + 14, **k); w = 18 + len(name) * 9
        cx = 520 - w
        o += f'<path d="M {p[0]:.0f},{p[1]:.0f} L {cx:.0f},{y+14}" stroke="{INK}" stroke-width="1" stroke-dasharray="4 3"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="3" fill="{INK}"/>'
        o += f'<rect x="{cx:.0f}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="#fffaf2" stroke="{INK}" stroke-width="1.1"/>' + T(cx + w / 2, y + 19, 1, name, 12, INK, 600)
    return o

# ------------------------------------------------------------------ plan -> perspective (extrusion of the plan on the ground plane)
def plan_to_persp(t=0.5):
    """t=0 plan lines on the ground in perspective, t=1 walls fully raised."""
    e = t * t * (3 - 2 * t)
    pitch = math.radians(90 - 80 * e)
    cam = Cam(x=0.6 * e, y=46 - 43.3 * e, z=15 - 13.8 * e, f=640 - 120 * e, hy=480 - 160 * e, pitch=pitch)
    o = '<rect width="540" height="960" fill="#221d30"/>'
    o += poly(cam, [(-12, 0, 1), (12, 0, 1), (12, 0, 29), (-12, 0, 29)], PAPER)
    for x in range(-12, 13, 2):
        o += line(cam, (x, 0.01, 1), (x, 0.01, 29), '#d9d0c0', .6)
    for z in range(1, 30, 2):
        o += line(cam, (-12, 0.01, z), (12, 0.01, z), '#d9d0c0', .6)
    for name, (x0, z0, x1, z1), col, _ in ZONES:
        o += poly(cam, [(x0, 0.02, z0), (x1, 0.02, z0), (x1, 0.02, z1), (x0, 0.02, z1)], col)
    o += ellipse3(cam, 3.5, 0.03, 11.5, 2.3, 2.7, WATER)
    h = 3.2 * t
    def wall(a, b):
        return poly(cam, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], h, b[1]), (a[0], h, a[1])], '#ece6da', f'stroke="{INK}" stroke-width="1"') if h > 0.05 else line(cam, (a[0], 0.03, a[1]), (b[0], 0.03, b[1]), INK, 2.6)
    segs = [((-9, 25), (9, 25)), ((-12, 29), (12, 29)), ((-9, 21.2), (-9, 25)), ((9, 21.2), (9, 25)), ((-11, 6), (-11, 18.6)), ((11, 6), (11, 18.6)),
            ((-9, 21.2), (-1.4, 21.2)), ((1.4, 21.2), (9, 21.2)), ((-8.2, 6), (-8.2, 18.6)), ((8.2, 6), (8.2, 18.6)), ((-12, 1), (-2.4, 1)), ((2.4, 1), (12, 1))]
    segs.sort(key=lambda s: -(s[0][1] + s[1][1]))
    for a, b in segs:
        o += wall(a, b)
    o += T(270, 900, 1, 'แปลน 2 มิติ → มุมมองจริง', 18, '#f2eefa', 600)
    return o

def slider(before_svg, after_svg, pos=0.5, label=True):
    x = 540 * pos
    o = f'<clipPath id="slL"><rect width="{x:.0f}" height="960"/></clipPath><clipPath id="slR"><rect x="{x:.0f}" width="{540-x:.0f}" height="960"/></clipPath>'
    o += f'<g clip-path="url(#slL)">{before_svg}</g><g clip-path="url(#slR)">{after_svg}</g>'
    o += f'<g id="handle"><rect x="268.5" y="0" width="3" height="960" fill="#fff"/><circle cx="270" cy="480" r="22" fill="#fff"/>'
    o += f'<path d="M 258,480 l 7,-7 v 14 Z M 282,480 l -7,-7 v 14 Z" fill="{INK}"/></g>'.replace('<g id="handle">', f'<g id="handle" transform="translate({x-270:.0f},0)">')
    if label:
        o += f'<rect x="20" y="130" width="86" height="30" rx="15" fill="#120e1c" fill-opacity=".8" stroke="#9a86ff"/>' + T(63, 151, 1, 'ก่อน', 14, '#f2eefa', 600)
        o += f'<rect x="434" y="130" width="86" height="30" rx="15" fill="#120e1c" fill-opacity=".8" stroke="#9a86ff"/>' + T(477, 151, 1, 'หลัง', 14, '#f2eefa', 600)
    return o
