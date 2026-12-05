# Storyboard v2 · Part 2–3 (Scenes 04–09, shots 17–48)
import copy, re, os
from env import *
from deco import *
import props as pr
from art_site import site
from art_office import office
from art_home import home
from art_street import pickup_front
from sb_part1 import rule_card, title_block, paper_bg, icon, worker_home, PAPER, INK, CORAL, GREEN

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
_cat_html = open(os.path.join(ROOT, 'characters', 'cat.html'), encoding='utf-8').read()
CAT_DEFS = _cat_html[_cat_html.index('<defs>') + 6:_cat_html.index('</defs>')]
CAT_DEFS = CAT_DEFS.replace('id="chead"', 'id="cs_chead"').replace('url(#chead)', 'url(#cs_chead)').replace('id="cside"', 'id="cs_cside"').replace('url(#cside)', 'url(#cs_cside)')
for _id in ('headBase', 'eyesSleepy', 'eyesAlert', 'headSide', 'sitBody'):
    CAT_DEFS = CAT_DEFS.replace(f'id="{_id}"', f'id="cs_{_id}"')
_s = _cat_html.index('aria-label="ท่าที่ 3')
_s = _cat_html.index('<g transform="translate(-30,40)">', _s)
CAT_LOAF = _cat_html[_s:_cat_html.index('</svg>', _s)].replace('href="#', 'href="#cs_')

def cat_svg(pose='loaf', sleep=True):
    """Dean, ground at y=0, units ≈ 0.13 cm"""
    if pose == 'loaf':
        inner = CAT_LOAF
        if sleep:   # eyes fully shut: swap the sleepy eyes for closed lids
            inner = inner.replace('<use href="#cs_eyesSleepy"/>', '<path d="M -38,-6 C -30,0 -18,0 -11,-6 M 38,-6 C 30,0 18,0 11,-6" stroke="#5a3420" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
        return f'<defs>{CAT_DEFS}</defs><g transform="translate(0,-96)">{inner}</g>'
    return f'<defs>{CAT_DEFS}</defs><g transform="translate(0,-170)"><use href="#cs_sitBody"/><g transform="translate(0,-6)"><use href="#cs_headBase"/><use href="#cs_eyesSleepy"/></g></g>'

def cat(c, x, y, z, pose='loaf', sleep=True):
    p = c.p(x, y, z); k = c.k(z) * .13
    return (f'<ellipse cx="{p[0]+4*c.k(z):.1f}" cy="{p[1]:.1f}" rx="{24*c.k(z):.1f}" ry="{3*c.k(z):.1f}" fill="#1d2a30" opacity=".35" filter="url(#soft)"/>'
            f'<g transform="translate({p[0]:.1f},{p[1]:.1f}) scale({k:.4f})">{cat_svg(pose, sleep)}</g>')

# ------------------------------------------------------------------ poses drawn on top of the rig (arms hidden)
OBJ = {
    'tablet': '<rect x="-40" y="128" width="80" height="58" rx="6" fill="#2a2b30"/><rect x="-35" y="133" width="70" height="48" rx="3" fill="#f4f3ef"/>'
              '<rect x="-24" y="138" width="48" height="38" fill="none" stroke="#7755C7" stroke-width="2"/><path d="M 0,138 L 0,176 M -24,157 L 24,157" stroke="#7755C7" stroke-width="1.4"/>',
    'clipboard': '<rect x="-36" y="108" width="72" height="98" rx="4" fill="#a8774e"/><rect x="-31" y="116" width="62" height="86" fill="#fbfaf6"/><rect x="-12" y="104" width="24" height="10" rx="3" fill="#c5c8cc"/>'
                 + ''.join(f'<path d="M -25,{132+i*16} l 4,5 l 8,-9" stroke="#3FAE7A" stroke-width="3" fill="none"/><rect x="-8" y="{131+i*16}" width="32" height="4" fill="#9aa0aa"/>' for i in range(4)),
    'rice': '<path d="M -34,150 L 34,150 L 30,176 L -30,176 Z" fill="#f7f5ef"/><path d="M -34,150 L 34,150 L 40,128 L -28,126 Z" fill="#ecebe5"/><ellipse cx="0" cy="152" rx="30" ry="5" fill="#fffef8"/>'
            '<circle cx="-12" cy="149" r="6" fill="#d9a04a"/><path d="M 4,146 l 14,-2 l -2,6 Z" fill="#6aa86a"/><path d="M 26,120 L 8,150" stroke="#c5c8cc" stroke-width="3" stroke-linecap="round"/>',
    'phone': '<rect x="-12" y="128" width="26" height="50" rx="5" fill="#2a2b30"/><rect x="-9" y="132" width="20" height="40" rx="2" fill="#bfe0f0"/>',
    'drill': '<path d="M -30,150 L 26,150 L 30,166 L -12,166 L -12,196 L -26,196 L -24,166 L -30,166 Z" fill="#2a9d8f"/><rect x="26" y="154" width="22" height="6" fill="#9aa3ad"/><rect x="-28" y="190" width="18" height="12" rx="2" fill="#292b30"/>',
    'level': '<rect x="-60" y="150" width="120" height="14" rx="3" fill="#F5CD48"/><rect x="-8" y="152" width="16" height="10" rx="2" fill="#9fe0c0"/>',
    'tape': '<rect x="-18" y="140" width="34" height="34" rx="8" fill="#cf5a43"/><circle cx="-1" cy="157" r="7" fill="#f4f3ef"/><rect x="16" y="160" width="30" height="5" fill="#F5CD48"/>',
}

def pose(t, kind='hold', obj=''):
    t = copy.deepcopy(t)
    sk = t['skin']; ax = t.get('cw', 42) + 6 + t.get('belly', 0) * .55
    t['hide_arm'] = 'LR'
    t['over'] = {}
    up = lambda s, col: f'<path d="M {s*(ax+7)},112 L {s*(ax-7)},116 L {s*(ax-4)},186 L {s*(ax+8)},184 Z" fill="{col}"/>'
    if kind == 'wai':
        fa = lambda s, col: f'<path d="M {s*(ax+8)},184 L {s*(ax-4)},188 L {s*4},128 L {s*12},118 Z" fill="{col}"/>'
        hands = (f'<path d="M 0,86 C -8,92 -12,112 -8,134 L 0,134 Z" fill="{sk["b"]}"/><path d="M 0,86 C 8,92 12,112 8,134 L 0,134 Z" fill="{sk["s"]}"/>'
                 f'<path d="M 0,88 L 0,134" stroke="{sk["ss"]}" stroke-width="1.2"/>')
        arms = up(-1, sk['b']) + up(1, sk['s']) + fa(-1, sk['b']) + fa(1, sk['s']) + hands
    else:
        fa = lambda s, col: f'<path d="M {s*(ax+8)},184 L {s*(ax-4)},188 L {s*14},176 L {s*18},160 Z" fill="{col}"/>'
        hand = lambda s, col: f'<ellipse cx="{s*20}" cy="{168}" rx="9" ry="10" fill="{col}"/>'
        arms = up(-1, sk['b']) + up(1, sk['s']) + fa(-1, sk['b']) + fa(1, sk['s']) + OBJ.get(obj, '') + hand(-1, sk['b']) + hand(1, sk['s'])
    t['torso_extra'] = t.get('torso_extra', '') + arms
    return t

def TW(state='early', **kw):
    d = dict(bag=False, tape=False, phone=False); d.update(kw)
    return cast.tawan(state, **d)

def place(c, ch, x, z, ex=None, h=174, y=0, feet=True):
    return (c.feet(x, z) if feet else '') + c.person(ch, x, z, ex, h, y)

def age_tag(c, x, z, h, label, hi=False):
    p = c.p(x, h + 26, z)
    w = 16 + len(label) * 7.5
    fill, col = (YELLOW, INK) if hi else (VIOLET, '#fff')
    return (f'<g><rect x="{p[0]-w/2:.1f}" y="{p[1]-14:.1f}" width="{w:.1f}" height="26" rx="13" fill="{fill}"/>'
            f'<path d="M {p[0]-5:.1f},{p[1]+12:.1f} L {p[0]:.1f},{p[1]+19:.1f} L {p[0]+5:.1f},{p[1]+12:.1f} Z" fill="{fill}"/>'
            + T(p[0], p[1] + 5, label, 13, col, 800, 'middle') + '</g>')

# ------------------------------------------------------------------ Scene 04 · site shots
def s17():
    def ppl(c):
        cl = pose(cast.client(), 'hold', 'tablet')
        return (place(c, TW(), 80, 262, {'mouth': 'smile', 'lid': .2, 'look': (-1.2, .2), 'brow': (-1, 0)})
                + place(c, cl, -10, 222, {'mouth': 'open', 'lid': .1, 'look': (.4, .6), 'brow': (-3, 2)}, 165))
    return site(people=ppl, sub=('ลูกค้า: ทำตู้แค่นี้เอง\nทำไมต้องใช้เวลาตั้งสามสิบวันคะ?', 'Client: It\'s just a cabinet.\nWhy does it take thirty days?'))

def s17_card():
    return s17().replace('</svg>', rule_card(3, 'ทำแค่นี้ทำไมนาน') + '</svg>')

def s18():
    return site(people=lambda c: place(c, TW(), 0, 200, {'mouth': 'dry', 'lid': .35, 'look': (0, 0), 'brow': (-3, 3)}),
                sub=None, tag='ยิ้มแห้ง', cam=Cam(hy=320, f=980, h=165))

def g_exploded():
    o = paper_bg() + title_block('RULE 03 · EXPLODED VIEW', 'ตู้หนึ่งใบ = ชิ้นส่วนหลายสิบชิ้น')
    s = 1.12; cs, sn = .866, .5
    def iso(x, y, z): return (270 + (x - z) * cs * s, 0 + (-y + (x + z) * sn) * s)
    pts = []
    def box(x0, x1, y0, y1, z0, z1, col, top=None, side=None):
        P_ = lambda *q: 'M ' + ' L '.join(f'{iso(*v)[0]:.1f},{iso(*v)[1]:.1f}' for v in q) + ' Z'
        pts.extend([iso(x0, y0, z0), iso(x1, y1, z1)])
        return (f'<path d="{P_((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1))}" fill="{top or shade(col,.12)}" stroke="#9aa0a8" stroke-width=".5"/>'
                f'<path d="{P_((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))}" fill="{col}" stroke="#9aa0a8" stroke-width=".5"/>'
                f'<path d="{P_((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0))}" fill="{side or shade(col,-.12)}" stroke="#9aa0a8" stroke-width=".5"/>')
    HMR, BACK, WOOD = '#f4f3ef', '#e6d9c2', '#c9a274'
    parts = [
        ('back', box(0, 120, 10, 210, -52, -50, BACK)),
        ('left', box(-46, -44, 0, 220, 0, 58, HMR)),
        ('top', box(2, 118, 262, 264, 0, 58, HMR)),
        ('sh1', box(2, 118, 150, 152, 26, 80, HMR)),
        ('sh2', box(2, 118, 90, 92, 26, 80, HMR)),
        ('bot', box(2, 118, -36, -34, 0, 58, HMR)),
        ('right', box(164, 166, 0, 220, 0, 58, HMR)),
        ('drawer', box(4, 116, 14, 40, 70, 126, HMR) + box(4, 116, 14, 42, 126, 128, WOOD)),
        ('doorL', box(1, 59, 48, 218, 170, 172, WOOD)),
        ('doorR', box(61, 119, 48, 218, 170, 172, WOOD)),
    ]
    body = ''.join(p for _, p in parts)
    # handles + hinges
    body += ''.join(f'<path d="M {iso(x,y0,173)[0]:.1f},{iso(x,y0,173)[1]:.1f} L {iso(x,y0+40,173)[0]:.1f},{iso(x,y0+40,173)[1]:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for x, y0 in ((54, 110), (66, 110)))
    body += f'<path d="M {iso(30,28,129)[0]:.1f},{iso(30,28,129)[1]:.1f} L {iso(90,28,129)[0]:.1f},{iso(90,28,129)[1]:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    hinges = [iso(2, 190, 168), iso(2, 70, 168), iso(118, 190, 168), iso(118, 70, 168)]
    body += ''.join(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5" fill="{YELLOW}" stroke="{INK}" stroke-width="1.2"/>' for hx, hy in hinges)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    dx = 285 - (min(xs) + max(xs)) / 2; dy = 410 - (min(ys) + max(ys)) / 2
    o += f'<g transform="translate({dx:.1f},{dy:.1f})">{body}</g>'
    def call(px, py, lx, ly, txt):
        px += dx; py += dy
        right = lx > 270
        ex_ = 520 if right else 20
        w = len(txt) * 7.2 + 16
        bx = ex_ - w if right else ex_
        return (f'<path d="M {px:.1f},{py:.1f} L {(bx if right else bx + w):.1f},{ly:.1f}" stroke="{VIOLET}" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{VIOLET}"/>'
                f'<rect x="{bx:.1f}" y="{ly-13:.1f}" width="{w:.1f}" height="26" rx="8" fill="#fff" stroke="{VIOLET}"/>' + T(bx + w / 2, ly + 5, txt, 12, INK, 700, 'middle'))
    o += call(*iso(60, 210, -51), 500, 175, 'แผ่นหลัง 6 มม.')
    o += call(*iso(-45, 120, 29), 40, 200, 'โครงตู้ HMR 18 มม.')
    o += call(*iso(60, 151, 53), 500, 290, 'ชั้นวางปรับระดับ')
    o += call(*iso(60, 27, 98), 40, 640, 'ลิ้นชัก + รางลูกปืน')
    o += call(*iso(90, 150, 172), 500, 620, 'หน้าบานลามิเนตลายไม้')
    o += call(*iso(2, 190, 168), 40, 330, 'บานพับถ้วย × 4')
    return frame(o, ('ลูกค้าเห็นตู้หนึ่งใบ', 'The client sees one cabinet.'), label='ช็อต 19', vig=.05)

def g_process():
    o = paper_bg() + title_block('RULE 03 · PRODUCTION', 'กว่าจะได้ตู้หนึ่งใบ ≈ 30 วัน')
    steps = [('สำรวจและวัดพื้นที่', 1), ('เขียนแบบ', 3), ('อนุมัติแบบ', 4), ('สั่งวัสดุ', 3), ('ผลิต', 10), ('ปิดผิว', 4), ('ติดตั้ง', 3), ('เก็บงาน', 2)]
    y0, step = 170, 50
    o += f'<path d="M 74,{y0} L 74,{y0+step*7}" stroke="{VIOLET}" stroke-width="3"/>'
    for i, (lab, d) in enumerate(steps):
        y = y0 + i * step
        o += f'<circle cx="74" cy="{y}" r="15" fill="{VIOLET}"/>' + T(74, y + 5, str(i + 1), 14, '#fff', 800, 'middle', EN)
        o += T(102, y + 6, lab, 17, INK, 700)
        o += f'<rect x="400" y="{y-12}" width="{30+d*6}" height="24" rx="12" fill="{YELLOW if lab == "ผลิต" else BUTTER}"/>' + T(415, y + 5, f'{d} วัน', 12, INK, 700)
    # total bar
    x = 40; by = 560
    for lab, d in steps:
        w = 460 * d / 30
        o += f'<rect x="{x:.1f}" y="{by}" width="{w-1.5:.1f}" height="20" fill="{VIOLET if lab != "ผลิต" else YELLOW}"/>'; x += w
    o += T(40, by + 42, 'รวม ≈ 30 วัน (ไม่รวมวันที่ช่างไม่รับสาย)', 12, '#6b6e75', 600)
    return frame(o, ('แต่ผมเห็นกระบวนการผลิต\nอีกแปดขั้นตอน', 'But I see eight more production steps,'), label='ช็อต 20', vig=.05)

def factory():
    """Shot 21 · built-in furniture workshop: panel saw, board stacks, clerestory light, ringing phone on the bench"""
    c = Cam(hy=310, f=720, h=150)
    X0, X1, D, CH = -320, 320, 620, 480
    o = c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], '#dfe3e2')
    for x in range(-300, 320, 80):
        o += c.line((x, CH, 60), (x, CH, D), '#b8c0c2', 2)
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], '#c3cfd1') + c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], '#c9d4d6')
    o += c.rect(X0, 0, X1, CH, D, '#d3dcdd')
    for x in range(-316, 320, 12):   # corrugated ribs
        o += c.line((x, 0, D - .5), (x, CH, D - .5), '#c2cccd', 1.2)
    o += c.rect(X0, 300, X1, 380, D - .6, '#eaf6f8')   # clerestory glazing
    for x in range(-320, 330, 64):
        o += c.rect(x - 2, 300, x + 2, 380, D - .7, '#9fb0b4')
    o += c.flat(0, X0, X1, 40, D, '#bdb7ab')
    for z in range(80, D, 90):
        o += c.line((X0, .1, z), (X1, .1, z), '#aaa498', .8)
    # light beams from the glazing down to the floor (soft, cool-white)
    for x in (-220, -60, 100, 250):
        a1, a2 = c.p(x - 25, 300, D - 1), c.p(x + 25, 300, D - 1)
        b1, b2 = c.p(x - 75, 0, D - 260), c.p(x - 15, 0, D - 260)
        o += f'<path d="M {a1[0]:.1f},{a1[1]:.1f} L {a2[0]:.1f},{a2[1]:.1f} L {b2[0]:.1f},{b2[1]:.1f} L {b1[0]:.1f},{b1[1]:.1f} Z" fill="#ffffff" opacity=".18" filter="url(#soft)"/>'
    # board stacks along the back wall
    for x, n, face in ((-190, 44, '#f3efe8'), (-60, 30, '#c9a274'), (110, 38, '#f3efe8'), (210, 26, '#3c3f46')):
        p_ = c.p(x, 0, D - 40); o += c.contact(x - 60, x + 60, D - 70, D - 20, .3) + pr.board_stack(p_[0], p_[1], c.k(D - 40), 120, n, face)
    # panel saw (sliding table saw): steel bed, yellow carriage, blade guard
    z0 = 410
    o += c.contact(-170, 70, z0 - 20, z0 + 70, .35)
    o += c.box(-170, 70, 0, 82, z0, z0 + 70, '#d7dadd', top='#eef0f1')
    o += c.box(-170, 70, 82, 86, z0 - 30, z0 + 70, '#9aa3ad', top='#c5c8cc')
    o += c.box(-60, -20, 86, 150, z0 + 20, z0 + 40, YELLOW, top='#f8dc78')
    o += c.box(-48, -32, 150, 170, z0 + 22, z0 + 38, '#e2604a')
    o += c.rect(-160, 10, -100, 60, z0 - .1, '#c2c7cc') + c.rect(30, 30, 46, 46, z0 - .2, '#e2604a', rx=8)
    o += c.box(-170, 70, 86, 88, z0 - 30, z0 + 70, '#f3efe8')   # board on the bed
    # factory carpenter behind the saw
    o += place(c, sup.factory(), 85, 430, {'mouth': 'neutral', 'look': (0, .8), 'brow': (-1, 0)}, 170)
    # carcass in progress on trestles (midground left)
    o += c.contact(-150, -50, 300, 360, .3)
    o += c.box(-150, -50, 60, 62, 300, 360, '#c9a274')
    for xx in (-145, -60):
        o += c.box(xx, xx + 6, 0, 60, 305, 311, '#7a5a43') + c.box(xx, xx + 6, 0, 60, 350, 356, '#7a5a43')
    o += c.box(-145, -55, 62, 140, 305, 355, '#f4f3ef')
    o += c.rect(-140, 70, -60, 135, 354.9, '#e6e3dc') + c.rect(-140, 100, -60, 102, 354.8, '#f4f3ef')
    # edge-bander (right midground)
    o += c.contact(40, 150, 290, 330, .3) + c.box(40, 150, 0, 95, 290, 330, '#3d7fd0', top='#5b95da')
    o += c.box(40, 150, 95, 98, 285, 335, '#c5c8cc') + c.rect(50, 30, 90, 70, 289.9, '#2a2b30') + c.rect(60, 40, 80, 50, 289.8, '#9fe0c0')
    for hx in (-120, 40, 200):
        a_, b_ = c.p(hx, CH, 420), c.p(hx, 330, 420)
        o += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}" stroke="#5b6066" stroke-width="1"/><path d="M {b_[0]-14:.1f},{b_[1]+10:.1f} L {b_[0]+14:.1f},{b_[1]+10:.1f} L {b_[0]+7:.1f},{b_[1]:.1f} L {b_[0]-7:.1f},{b_[1]:.1f} Z" fill="#3c3f46"/>' + glow(b_[0], b_[1] + 14, 70, '#fffaf0', .45)
    o += motes((30, 120, 520, 520), 90, 11, '#ffffff')
    # foreground workbench with the ringing phone, pencil, tape and offcuts
    fg = '<path d="M -20,800 L 560,780 L 560,960 L -20,960 Z" fill="#b98a5e"/><path d="M -20,800 L 560,780 L 560,792 L -20,812 Z" fill="#cfa274"/>'
    fg += ''.join(f'<path d="M -20,{820+i*22} L 560,{800+i*22}" stroke="#a87a50" stroke-width="1" opacity=".6"/>' for i in range(7))
    fg += '<g transform="translate(330,830) rotate(-8)"><rect x="-38" y="-70" width="76" height="140" rx="12" fill="#2a2b30"/><rect x="-33" y="-62" width="66" height="122" rx="6" fill="#f4f3ef"/>'
    fg += '<circle cx="0" cy="-30" r="14" fill="#7a9cc6"/>' + T(0, -2, 'ช่างหนุ่ม', 11, INK, 800, 'middle') + T(0, 14, 'ไม่ได้รับสาย (3)', 9, CORAL, 700, 'middle')
    fg += '<circle cx="-16" cy="40" r="9" fill="#e2604a"/><circle cx="16" cy="40" r="9" fill="#3FAE7A"/></g>'
    fg += ''.join(f'<path d="M {380+i*14},{748-i*6} q 12,-8 0,-18" stroke="{CORAL}" stroke-width="2.4" fill="none" opacity="{.9-i*.25}"/>' for i in range(3))
    fg += '<rect x="60" y="820" width="140" height="10" rx="2" fill="#e9b949" transform="rotate(-6 130 825)"/><rect x="190" y="805" width="16" height="16" rx="4" fill="#cf5a43"/>'
    fg += '<path d="M 20,880 L 120,870 L 122,900 L 22,910 Z" fill="#f3efe8"/><path d="M 20,880 L 120,870 L 120,874 L 20,884 Z" fill="#8db596"/>'
    o += fg
    return frame(o, ('และช่างที่ยังไม่รับโทรศัพท์\nอีกหนึ่งคนครับ', 'and one worker who still isn\'t picking up.'), tag='โรงงาน · 14:10', label='ช็อต 21', vig=.16)

# ------------------------------------------------------------------ Scene 05 · age vs rank
CREW = [  # (fn, x, z, h, age)
    (lambda: sup.electrician(), -118, 372, 170, '45 ปี'),
    (lambda: cast.somchai(), -40, 400, 165, '58 ปี'),
    (lambda: sup.painter(), 100, 360, 166, '52 ปี'),
]
def _crew(c, ages=False, wai=False, ex_t=None):
    o = ''
    for fn, x, z, h, age in CREW:
        o += place(c, fn(), x, z, {'mouth': 'smile', 'lid': .25, 'look': (0, .2), 'brow': (0, 0)}, h)
    t = pose(TW(), 'wai') if wai else TW(tape=True)
    o += place(c, t, 10, 250, ex_t or {'mouth': 'smile', 'lid': .15, 'look': (0, 0), 'brow': (-1, -1)})
    if ages:
        for fn, x, z, h, age in CREW:
            o += age_tag(c, x, z, h, age)
        o += age_tag(c, 10, 250, 174, '24 ปี · ลูกพี่', True)
    return o

def s22():
    return site(people=lambda c: _crew(c), sub=None, tag='07:30 · ทีมช่าง').replace('</svg>', rule_card(4, 'อายุไม่เกี่ยว ตำแหน่งล้วน ๆ') + '</svg>')

def s23():
    return site(people=lambda c: _crew(c), extra=lambda c: ''.join(age_tag(c, x, z, h, a) for _, x, z, h, a in CREW) + age_tag(c, 10, 250, 174, '24 ปี · ลูกพี่', True),
                sub=None, tag='อายุ vs ตำแหน่ง')

def s24a():
    return site(people=lambda c: place(c, cast.somchai(), 0, 215, {'mouth': 'open', 'lid': .2, 'look': (.2, .2), 'brow': (-2, -1)}, 165),
                sub=('ช่างสมชาย: ลูกพี่ครับ\nวันนี้ให้ผมทำตรงไหน?', 'Somchai: Boss,\nwhere do you want me today?'), cam=Cam(hy=300, f=820, h=160))

def s24b():
    return site(people=lambda c: place(c, TW(tape=True), 0, 205, {'mouth': 'grimace', 'lid': .1, 'look': (-.6, .2), 'brow': (-3, 3)}),
                sub=('ตะวัน: ตรงนี้ครับลุง… เอ้ย พี่', 'Tawan: Right here, uncle... I mean, bro.'), cam=Cam(hy=310, f=860, h=165))

def s25():
    return site(people=lambda c: _crew(c, wai=True, ex_t={'mouth': 'smile', 'eye': 'happy', 'brow': (-2, -2)}),
                sub=('บางคนอายุเท่าพ่อผม แต่เรียกผมว่าลูกพี่\nส่วนผมยกมือไหว้ลูกน้องตัวเอง\nทุกเช้าครับ', "Some are my dad's age and call me boss,\nand I wai my own crew every morning."), tag='สวัสดีตอนเช้า')

# ------------------------------------------------------------------ Scene 06 · emergencies
DAYS = ['จ.', 'อ.', 'พ.', 'พฤ.', 'ศ.']
MSGS = [('ช่างหนุ่ม', '#7a9cc6', 'ลูกพี่ครับ ลูกผมป่วย ขอเบิกสองพัน', 'เบิก 2,000'),
        ('ช่างเอก', '#3FAE7A', 'หัวหน้าครับ แฟนผมเข้าโรงบาล', 'เบิก 3,000'),
        ('ช่างไฟ', '#e2604a', 'ลูกพี่ รถผมชนครับ', 'เบิก 5,000'),
        ('ช่างสี', '#c9a274', 'หัวหน้า ญาติผมเสียครับ', 'เบิก 2,000'),
        ('ช่างหนุ่ม', '#7a9cc6', 'ลูกพี่ครับ ไม่มีตังค์เติมน้ำมันไปทำงาน', 'เบิก 500')]

def s26():
    ov = rule_card(5, 'ทุกชีวิตฝากไว้ที่คุณ')
    ov += '<g transform="translate(410,520)"><rect x="-34" y="-62" width="68" height="124" rx="12" fill="#2a2b30"/><rect x="-29" y="-55" width="58" height="108" rx="6" fill="#bfe0f0"/>' + T(0, -10, 'กำลังโทร…', 10, INK, 700, 'middle') + T(0, 8, 'ช่างหนุ่ม', 12, INK, 800, 'middle') + '</g>'
    ov += ''.join(f'<path d="M {452+i*12},{470-i*8} q 12,-8 0,-18" stroke="{YELLOW}" stroke-width="2.6" fill="none" opacity="{.9-i*.25}"/>' for i in range(3))
    return office(True, sub=None, overlay=ov, ex={'mouth': 'o', 'lid': .1, 'look': (.8, .6), 'brow': (-2, -2)}, tag='21:30 · โทรศัพท์ดัง')

def g_msg(day):
    o = paper_bg()
    # week strip
    for i, d in enumerate(DAYS):
        x = 60 + i * 90; on = i == day
        o += f'<rect x="{x}" y="40" width="72" height="56" rx="10" fill="{VIOLET if on else "#fff"}" stroke="#e3e1da"/>' + T(x + 36, 76, d, 18, '#fff' if on else INK, 800, 'middle')
        if i < day: o += f'<circle cx="{x+62}" cy="48" r="9" fill="{CORAL}"/>' + T(x + 62, 52, '!', 11, '#fff', 800, 'middle', EN)
    # phone
    px, py, pw, ph = 120, 130, 300, 520
    o += f'<rect x="{px+6}" y="{py+10}" width="{pw}" height="{ph}" rx="34" fill="#000" opacity=".14" filter="url(#soft)"/><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="34" fill="{CHAR}"/>'
    o += f'<rect x="{px+12}" y="{py+14}" width="{pw-24}" height="{ph-28}" rx="24" fill="#eef1f4"/>'
    o += f'<rect x="{px+12}" y="{py+14}" width="{pw-24}" height="54" rx="24" fill="#fff"/>' + T(px + 40, py + 48, 'กลุ่มไลน์ · ทีมช่าง', 14, INK, 800)
    y = py + 96
    for i in range(day + 1):
        name, col, msg, chip = MSGS[i]
        last = i == day
        op = 1 if last else .55
        o += f'<g opacity="{op}"><circle cx="{px+38}" cy="{y+16}" r="14" fill="{col}"/>' + T(px + 38, y + 21, name[-3:-2] if len(name) > 3 else name[0], 12, '#fff', 800, 'middle')
        o += T(px + 60, y + 6, f'{name} · {DAYS[i]}', 10, '#6b6e75', 700)
        lines = ([msg] if len(msg) < 20 else [msg[:msg.rfind(' ', 0, 20)], msg[msg.rfind(' ', 0, 20) + 1:]]) if last else [msg if len(msg) < 22 else msg[:20] + '…']
        bh = 16 + 20 * len(lines)
        o += f'<rect x="{px+56}" y="{y+12}" width="{pw-90}" height="{bh}" rx="12" fill="#fff"/>'
        for j, ln in enumerate(lines):
            o += T(px + 68, y + 32 + j * 20, ln, 13, INK, 600)
        o += f'<rect x="{px+56}" y="{y+16+bh}" width="74" height="22" rx="11" fill="{CORAL}"/>' + T(px + 93, y + 31 + bh, chip, 10, '#fff', 800, 'middle') + '</g>'
        y += bh + (48 if last else 40)
    name, col, msg, chip = MSGS[day]
    return frame(o, (f'{name}:\n{msg}', ['Worker: Boss, my kid is sick. Can I get 2,000?', 'Worker: Boss, my wife is in the hospital.', 'Worker: Boss, I crashed my car.',
                                         'Worker: Boss, a relative passed away.', "Worker: Boss, I can't afford gas to get to work."][day]),
                 tag=f'วัน{["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์"][day]}', label=f'ช็อต {27+day}', vig=.05)

def g_calendar():
    o = paper_bg() + title_block('RULE 05 · EMERGENCY CALENDAR', 'สัปดาห์ก่อนวันเบิกเงิน')
    days = ['จ.', 'อ.', 'พ.', 'พฤ.', 'ศ.', 'ส.', 'อา.']
    ev = {0: [('ลูกป่วย', 2000)], 1: [('แฟนเข้าโรงบาล', 3000)], 2: [('รถชน', 5000)], 3: [('ญาติเสีย', 2000)], 4: [('ค่าน้ำมัน', 500), ('วันเบิก', 0)], 5: [('ค่าเทอมหลาน', 1500)], 6: [('งานบวช', 1000)]}
    cw, x0, y0 = 66, 39, 160
    tot = 0
    for i, d in enumerate(days):
        x = x0 + i * cw
        o += f'<rect x="{x}" y="{y0}" width="{cw-4}" height="380" rx="8" fill="#fff" stroke="#e3e1da"/>' + T(x + cw / 2 - 2, y0 + 24, d, 14, INK, 800, 'middle')
        for j, (lab, amt) in enumerate(ev.get(i, [])):
            yy = y0 + 40 + j * 96
            if amt == 0:
                o += f'<rect x="{x+4}" y="{yy}" width="{cw-12}" height="80" rx="6" fill="{YELLOW}"/>' + T(x + cw / 2 - 2, yy + 34, 'วันเบิก', 11, INK, 800, 'middle') + T(x + cw / 2 - 2, yy + 52, 'เงิน', 11, INK, 800, 'middle')
                continue
            tot += amt
            o += f'<rect x="{x+4}" y="{yy}" width="{cw-12}" height="80" rx="6" fill="{CORAL}"/>'
            words = lab if len(lab) <= 6 else lab[:5] + '…'
            o += T(x + cw / 2 - 2, yy + 30, words, 10, '#fff', 700, 'middle') + T(x + cw / 2 - 2, yy + 56, f'-{amt:,}', 12, '#fff', 800, 'middle', EN)
    o += f'<rect x="40" y="560" width="460" height="56" rx="12" fill="{CHAR}"/>' + T(60, 595, 'เบิกล่วงหน้ารวมสัปดาห์นี้', 15, '#fff', 700) + T(480, 597, f'฿{tot:,}', 22, YELLOW, 800, 'end', EN)
    return frame(o, ('ช่วงก่อนวันเบิกเงิน ชีวิตของช่างบางคน\nเข้มข้นยิ่งกว่าละครหลังข่าว', 'Right before payday, some workers\' lives\nget more dramatic than prime-time soaps.'), label='ช็อต 32', vig=.05)

def s33():
    ov = ('<g transform="translate(380,330) rotate(4)"><rect x="-96" y="-170" width="192" height="340" rx="22" fill="#2a2b30"/><rect x="-88" y="-160" width="176" height="320" rx="14" fill="#f4f3ef"/>'
          f'<rect x="-88" y="-160" width="176" height="96" rx="14" fill="{VIOLET}"/>' + T(0, -128, 'ยอดเงินคงเหลือ', 12, '#fff', 600, 'middle') + T(0, -92, '฿312.50', 28, '#fff', 800, 'middle', EN))
    for i, (n, a) in enumerate([('โอน ช่างหนุ่ม', '-2,000'), ('โอน ช่างเอก', '-3,000'), ('โอน ช่างไฟ', '-5,000'), ('โอน ช่างสี', '-2,000'), ('โอน ช่างหนุ่ม', '-500')]):
        y = -40 + i * 38
        ov += T(-76, y, n, 12, INK, 600) + T(76, y, a, 13, CORAL, 800, 'end', EN) + f'<path d="M -76,{y+12} L 76,{y+12}" stroke="#e3e1da"/>'
    ov += '</g>'
    return office(True, sub=('ผมเริ่มไม่แน่ใจว่าตัวเองเป็นผู้รับเหมา\nหรือกองทุนฉุกเฉินประจำหมู่บ้านครับ', "I'm no longer sure if I'm a contractor\nor the village emergency fund."),
                  overlay=ov, ex={'mouth': 'flat', 'lid': .55, 'look': (.9, .5), 'brow': (-1, 1)}, tag='วันศุกร์ · 23:10')

# ------------------------------------------------------------------ Scene 07 · everything breaks at once
CALLS = [('คุณนิด (ลูกค้า)', 'ตู้จะเสร็จวันไหนคะ?', '#B7A3E3'), ('ร้านวัสดุ', 'ยอดค้างชำระ ฿48,500', '#2a8fbd'), ('ช่างเอก', 'หัวหน้า ขอเบิกอีกพันครับ', '#3FAE7A')]

def g_calls(n):
    o = paper_bg(False)
    o += f'<rect width="{W}" height="{H}" fill="{BUTTER}" opacity=".35"/>'
    for i in range(n):
        name, msg, col = CALLS[i]
        top = i == n - 1
        y = 150 + i * 120 if not top else 150 + i * 120
        s = 1 if top else .94
        o += (f'<g transform="translate(270,{y+60}) scale({s})" opacity="{1 if top else .7}"><rect x="-206" y="-56" width="412" height="112" rx="22" fill="#000" opacity=".12" transform="translate(4,6)"/>'
              f'<rect x="-206" y="-56" width="412" height="112" rx="22" fill="#fff"/><circle cx="-160" cy="0" r="30" fill="{col}"/>'
              + icon('key' if i == 1 else 'helmet' if i == 2 else 'box', -160, 0, 1.2, '#fff')
              + T(-116, -14, name, 17, INK, 800) + T(-116, 14, msg, 13, '#55585f', 600)
              + f'<circle cx="120" cy="0" r="20" fill="{CORAL}"/><circle cx="170" cy="0" r="20" fill="{GREEN}"/>'
              + '<path d="M 112,-4 q 8,-6 16,0" stroke="#fff" stroke-width="3" fill="none"/><path d="M 163,6 q 7,-14 14,0" stroke="#fff" stroke-width="3" fill="none"/></g>')
        if top:
            o += ''.join(f'<circle cx="{270}" cy="{y+60}" r="{230+k*26}" fill="none" stroke="{VIOLET}" stroke-width="2" opacity="{.25-k*.07}"/>' for k in range(3))
    o += f'<rect x="380" y="560" width="120" height="44" rx="22" fill="{CORAL}"/>' + T(440, 588, f'สายที่ไม่ได้รับ {n * 7}', 12, '#fff', 800, 'middle')
    labels = ['ช็อต 34 · ลูกค้าโทรตามงาน', 'ช็อต 35 · ร้านวัสดุทวงยอด', 'ช็อต 36 · ช่างขอเบิก']
    return frame(o, None, tag=['10:15', '13:40', '18:05'][n - 1], label=labels[n - 1], vig=.05)

def s37():
    """Tawan eating a lunch box in the pickup at night, parked by a 24h shop"""
    o = rgrad([(0, '#2f5a66', 1), (1, '#132b38', 1)], 270, 300, 700)[1]
    gid = re.search(r'id="([^"]+)"', o).group(1)
    o += f'<rect width="{W}" height="{H}" fill="url(#{gid})"/>'
    # background: shop front with warm interior, distant condo lights
    bg = '<rect x="-20" y="230" width="580" height="260" fill="#3d6670"/><rect x="40" y="300" width="460" height="170" fill="#f4ecd8"/>'
    bg += '<rect x="40" y="260" width="460" height="34" fill="#3FAE7A"/>' + T(270, 284, 'ร้านสะดวกซื้อ 24 ชม.', 16, '#fff', 800, 'middle')
    bg += ''.join(f'<rect x="{60+i*44}" y="{330+(i%2)*40}" width="30" height="80" fill="{["#e2604a", "#3d7fd0", "#F5CD48", "#8db596"][i%4]}" opacity=".6"/>' for i in range(10))
    bg += ''.join(f'<rect x="{10+(i*37)%520}" y="{60+(i*53)%150}" width="7" height="7" fill="#ffd9a8" opacity=".8"/>' for i in range(30))
    o += blur(bg, 'dofL') + glow(270, 390, 260, '#fff1d8', .35)
    o += '<path d="M 0,560 L 540,560 L 540,960 L 0,960 Z" fill="#2f4a52"/>' + ''.join(f'<path d="M {x},560 L {x*1.6-160},960" stroke="#f4f3ef" stroke-width="3" opacity=".25"/>' for x in (60, 270, 480))
    o += glow(270, 520, 300, '#ffe9c8', .18)
    # pickup (front), Tawan in the driver's seat (Thai RHD = viewer's left) eating rice
    t = pose(TW(), 'hold', 'rice')
    drv = f'<g transform="translate(-22,-150) scale(.25)">{rig.figure(t, "front", {"mouth": "o", "lid": .5, "look": (0, .8), "brow": (-1, 2)})}</g>'
    drv = f'<rect x="-60" y="-170" width="120" height="90" fill="#e8c9a0" opacity=".55"/>' + drv
    k = 2.05
    o += f'<ellipse cx="270" cy="700" rx="{100*k:.0f}" ry="16" fill="#0c1a20" opacity=".5" filter="url(#soft)"/>'
    o += f'<g transform="translate(270,700) scale({k})">{pickup_front(drv, True)}</g>'
    o += glow(270 - 70 * k, 700 - 62 * k, 30, '#fffaf0', .3) + glow(270 + 70 * k, 700 - 62 * k, 30, '#fffaf0', .3)
    o += glow(270 - 22 * k, 700 - 130 * k, 50, '#ffd9a8', .35)
    o += motes((0, 200, 540, 520), 30, 9, '#fff1d8')
    return frame(o, None, tag='21:50 · ข้าวมื้อแรกของวัน', label='ช็อต 37', vig=.3)

def s38():
    ov = f'<g transform="translate(445,612) scale(.36)">{cat_svg("loaf")}</g>'
    ov += ''.join(f'<g transform="translate({70+i*30},{150+i*34})"><rect x="0" y="0" width="150" height="30" rx="15" fill="#fff" opacity=".92"/><circle cx="16" cy="15" r="8" fill="{CORAL}"/>' + T(32, 20, ['ไลน์ใหม่ 24', 'ธนาคาร: ยอดเงินต่ำ', 'ลูกค้า: ทักมา'][i], 11, INK, 700) + '</g>' for i in range(3))
    return office(True, sub=('ผมเพิ่งรู้ว่าการเป็นผู้รับเหมา', 'I only just realised being a contractor'), overlay=ov,
                  ex={'mouth': 'flat', 'lid': .5, 'look': (0, .6), 'brow': (-1, 1), 'bags': True}, tag='00:40 · ใบเสนอราคา')

def g_status():
    o = paper_bg()
    o += f'<rect x="40" y="110" width="460" height="490" rx="20" fill="{CHAR}"/>' + T(70, 158, 'CONTRACTOR SURVIVAL STATUS', 14, YELLOW, 800, 'start', EN, 'letter-spacing="1.5"')
    o += T(70, 186, 'ตะวัน · LV.1 ผู้รับเหมามือใหม่', 13, '#c5c8cc', 600)
    bars = [('พลังงาน', 12), ('เงินสด', 5), ('เวลานอน', 8), ('ความอดทน', 2)]
    for i, (lab, v) in enumerate(bars):
        y = 236 + i * 74
        o += T(70, y, lab, 16, '#fff', 700) + T(470, y, f'{v}%', 18, CORAL, 800, 'end', EN)
        o += f'<rect x="70" y="{y+12}" width="400" height="18" rx="9" fill="#3c3f46"/><rect x="70" y="{y+12}" width="{max(400*v/100, 10):.0f}" height="18" rx="9" fill="{CORAL}"/>'
        o += ''.join(f'<rect x="{70+j*40}" y="{y+12}" width="1.5" height="18" fill="{CHAR}"/>' for j in range(1, 10))
    o += T(70, 548, 'ข้อความที่ยังไม่ได้ตอบ', 16, '#fff', 700) + f'<rect x="380" y="522" width="90" height="38" rx="19" fill="{CORAL}"/>' + T(425, 548, '99+', 20, '#fff', 800, 'middle', EN)
    o += f'<rect x="300" y="88" width="190" height="40" rx="10" fill="{VIOLET}" transform="rotate(4 395 108)"/>' + f'<g transform="rotate(4 395 108)">{T(395, 114, "⚠ LOW BATTERY", 14, "#fff", 800, "middle", EN)}</g>'
    return frame(o, ('คือการบริหารคน เงิน เวลา\nและสติของตัวเองพร้อมกันครับ', 'means managing people, money, time\nand your own sanity, all at once.'), label='ช็อต 39', vig=.05)

# ------------------------------------------------------------------ Scene 08 · one year later
def g_year():
    o = paper_bg() + title_block('ONE YEAR LATER', 'เดือนที่ 1 → เดือนที่ 12')
    x0, x1, yb = 60, 490, 560
    o += f'<path d="M {x0},{yb} L {x1},{yb}" stroke="{INK}" stroke-width="2"/>'
    vals = [-15, -6, 2, 5, 4, 9, 12, 11, 16, 19, 22, 26]
    pts = [(x0 + i * (x1 - x0) / 11, yb - 140 - v * 9) for i, v in enumerate(vals)]
    zero = yb - 140
    o += f'<path d="M {x0},{zero} L {x1},{zero}" stroke="#c5c8cc" stroke-dasharray="5 4"/>' + T(x0, zero - 6, 'จุดคุ้มทุน', 10, '#8a8d93', 600)
    o += f'<path d="M {" L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{GREEN}" stroke-width="4" fill="none" stroke-linejoin="round"/>'
    for i, (x, y) in enumerate(pts):
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GREEN if vals[i] >= 0 else CORAL}"/>' + T(x, yb + 22, str(i + 1), 12, INK, 700, 'middle', EN)
    for i, lab in ((0, 'งานแรก ขาดทุน'), (3, 'เริ่มทำตารางงาน'), (6, 'BOQ แม่นขึ้น'), (9, 'ทีมช่างประจำ'), (11, 'ครบ 1 ปี')):
        x, y = pts[i]; up = i % 2 == 0
        ly = y - 46 if up else y + 40
        w = 14 + len(lab) * 9
        lx = min(max(x - w / 2, 30), 510 - w)
        o += f'<path d="M {x:.1f},{y:.1f} L {x:.1f},{ly+(14 if up else -14):.1f}" stroke="{VIOLET}" stroke-width="1.2" stroke-dasharray="3 3"/>'
        o += f'<rect x="{lx:.1f}" y="{ly-14:.1f}" width="{w}" height="28" rx="8" fill="{YELLOW if i == 11 else "#fff"}" stroke="{VIOLET}"/>' + T(lx + w / 2, ly + 5, lab, 12, INK, 700, 'middle')
    o += T(x1, yb + 44, 'เดือน', 11, '#8a8d93', 600, 'end')
    return frame(o, ('ตอนนี้ผมทำมาได้หนึ่งปีแล้วครับ', "It's been a year now."), label='ช็อต 40', vig=.05)

def s41():
    cam = Cam(hy=300, f=560, h=165)
    t = pose(TW(state='pro'), 'hold', 'clipboard')
    def ppl(c):
        return place(c, cast.ek(), -100, 370, {'mouth': 'smile', 'look': (.6, .2)}, 168) + place(c, t, 30, 235, {'mouth': 'proud', 'lid': .2, 'look': (0, .6), 'brow': (-1, -1)})
    hx, hy = cam.p(30, 105, 235)
    ov = (f'<path d="M {hx+20:.1f},{hy:.1f} L 360,215" stroke="{VIOLET}" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="{hx+20:.1f}" cy="{hy:.1f}" r="4" fill="{VIOLET}"/>'
          f'<g transform="translate(300,90)"><rect x="0" y="0" width="210" height="150" rx="14" fill="{PAPER}"/><rect x="0" y="0" width="210" height="34" rx="14" fill="{VIOLET}"/>'
          + T(14, 23, 'CHECKLIST · ห้องนอนใหญ่', 12, '#fff', 800))
    for i, it in enumerate(['วัดพื้นที่ซ้ำ', 'ของเข้าครบ', 'ช่างยืนยันคิว', 'ลูกค้าเซ็นแบบ']):
        ov += f'<path d="M 16,{56+i*24} l 5,6 l 9,-11" stroke="{GREEN}" stroke-width="3" fill="none"/>' + T(38, 62 + i * 24, it, 12, INK, 600)
    ov += '</g>'
    return site(people=ppl, sub=('เริ่มบริหารคนดีขึ้น คุมงบดีขึ้น', 'Better at managing people, better at budgets,'), tag='เดือนที่ 12').replace('</svg>', ov + '</svg>')

def s42():
    def ppl(c):
        o = place(c, cast.somchai(), -125, 380, {'mouth': 'smile', 'look': (.5, .3)}, 165)
        o += place(c, pose(cast.young(), 'hold', 'level'), 110, 360, {'mouth': 'smile', 'look': (-.4, .3)}, 178)
        o += place(c, pose(cast.ek(), 'hold', 'drill'), -40, 300, {'mouth': 'grin', 'look': (0, .4)}, 168)
        o += place(c, pose(TW(state='pro'), 'hold', 'tape'), 55, 245, {'mouth': 'smile', 'lid': .2, 'look': (-.6, .2)})
        return o
    return site(people=ppl, sub=('และวางแผนงานเป็นระบบมากขึ้น', 'and planning work more systematically.'), tag='ทีมเดิม · ทุกคนมาตรงเวลา')

def _nest(svg, clip_x0, clip_x1):
    cid = uid('ba')
    inner = svg.replace('<svg viewBox="0 0 540 960"', '<svg x="0" y="0" width="540" height="960" viewBox="0 0 540.0 960"', 1)
    return f'<clipPath id="{cid}"><rect x="{clip_x0}" y="0" width="{clip_x1-clip_x0}" height="960"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'

def g_before_after():
    before = site(people=lambda c: '', sub=None)
    after = home(people=lambda c: '', sub=None, tag=None)
    o = _nest(before, 0, 250) + _nest(after, 250, 540)
    o += f'<rect x="248" y="0" width="4" height="960" fill="#fff"/><circle cx="250" cy="420" r="24" fill="#fff"/><path d="M 238,420 l 8,-8 v 16 Z M 262,420 l -8,-8 v 16 Z" fill="{VIOLET}"/>'
    o += f'<rect x="20" y="100" width="92" height="30" rx="15" fill="{CHAR}"/>' + T(66, 120, 'BEFORE', 13, '#fff', 800, 'middle', EN)
    o += f'<rect x="428" y="100" width="92" height="30" rx="15" fill="{YELLOW}"/>' + T(474, 120, 'AFTER', 13, INK, 800, 'middle', EN)
    return frame(o, None, label='ช็อต 43', vig=.05)

def s44():
    def ppl(c):
        cl = cast.client()
        o = c.feet(-95, 330) + c.person(cl, -95, 330, {'mouth': 'grin', 'eye': 'happy', 'brow': (-4, -3), 'blush': True}, 165)
        t = cast.tawan('pro', bag=False, phone=False, tape=True)
        o += c.feet(85, 352) + c.person(t, 85, 352, {'mouth': 'proud', 'lid': .25, 'look': (-1.2, 0), 'brow': (-2, -1.5)})
        return o
    return home(people=ppl, sub=('แต่ก็ยังมีอะไรให้เรียนรู้อีกเยอะครับ', "But there's still a lot to learn."), tag='ส่งมอบงาน')

# ------------------------------------------------------------------ Scene 09 · Tawan's room at night
def room(ex, sub=None, tag=None, cam=None, t=None, overlay=''):
    c = cam or Cam(hy=280, f=760, h=115)
    X0, X1, D, CH = -240, 240, 400, 260
    wall, wall_s = '#a6bcb6', '#8fa8a3'
    o = c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], '#b9cbc6')
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], wall_s) + c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], wall_s)
    o += c.rect(X0, 0, X1, CH, D, wall)
    o += c.flat(0, X0, X1, 20, D, '#a07d5c')
    for i in range(-14, 15):
        o += c.line((i * 18, .1, 20), (i * 18, .1, D), '#8d6c4e', .6)
    # big window with the night city (left)
    a, b = c.p(-225, 235, D - .5), c.p(-40, 60, D - .5)
    gid, g = grad([(0, '#20405a', 1), (1, '#4f7d8a', 1)])
    o += c.rect(-232, 52, -33, 242, D - .3, '#e9e4da') + g + f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0]-a[0]:.1f}" height="{b[1]-a[1]:.1f}" fill="url(#{gid})"/>'
    r = random.Random(12)
    for i in range(9):
        bw = r.uniform(18, 34); bx = a[0] + i * (b[0] - a[0]) / 8 - 10; bh = r.uniform(40, (b[1] - a[1]) * .85)
        o += f'<rect x="{bx:.1f}" y="{b[1]-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#284a5e"/>'
        o += ''.join(f'<rect x="{bx+3+(j%3)*(bw/3):.1f}" y="{b[1]-bh+6+(j//3)*10:.1f}" width="3" height="4" fill="#ffd9a8" opacity="{r.uniform(.4,1):.2f}"/>' for j in range(int(bh / 10) * 3) if r.random() < .5)
    mx = (a[0] + b[0]) / 2
    o += f'<rect x="{mx-1:.1f}" y="{a[1]:.1f}" width="2.5" height="{b[1]-a[1]:.1f}" fill="#e9e4da"/>'
    o += drape(a[0] - 16, a[1] - 8, b[1] + 30, 26 * c.k(D) / c.k(D), '#d9d0be', 5)
    # wall: framed poster + shelf + wardrobe edge right
    pa, pb = c.p(30, 210, D - .5), c.p(110, 120, D - .5)
    o += f'<rect x="{pa[0]-3:.1f}" y="{pa[1]-3:.1f}" width="{pb[0]-pa[0]+6:.1f}" height="{pb[1]-pa[1]+6:.1f}" fill="{CHAR}"/>' + poster(pa[0], pa[1], pb[0] - pa[0], pb[1] - pa[1], 2)
    o += c.box(150, 240, 0, 230, D - 60, D - 1, '#e9e4da', top='#f4f1ea')
    o += c.rect(152, 4, 194, 226, D - 60.1, '#e2ddd2') + c.rect(196, 4, 238, 226, D - 60.1, '#e2ddd2') + c.rect(188, 100, 191, 140, D - 60.2, CHAR) + c.rect(199, 100, 202, 140, D - 60.2, CHAR)
    # floor lamp (warm source) right of the sofa
    lp = c.p(125, 0, 330); kk = c.k(330); ly = c.p(125, 150, 330)[1]
    o += f'<rect x="{lp[0]-1.2*kk:.1f}" y="{ly:.1f}" width="{2.4*kk:.1f}" height="{lp[1]-ly:.1f}" fill="{CHAR}"/><ellipse cx="{lp[0]:.1f}" cy="{lp[1]:.1f}" rx="{14*kk:.1f}" ry="{3*kk:.1f}" fill="{CHAR}"/>'
    o += f'<path d="M {lp[0]-18*kk:.1f},{ly+10*kk:.1f} L {lp[0]+18*kk:.1f},{ly+10*kk:.1f} L {lp[0]+11*kk:.1f},{ly-16*kk:.1f} L {lp[0]-11*kk:.1f},{ly-16*kk:.1f} Z" fill="{BUTTER}"/>'
    o += glow(lp[0], ly + 10 * kk, 190, '#ffe6bf', .5)
    # sofa (front view): back, Tawan seated, cat on the seat, seat front + arms
    o += c.contact(-150, 110, 300, 360, .4)
    o += c.box(-150, 110, 40, 92, 340, 362, VIOLET, top=shade(VIOLET, .15))
    o += ''.join(c.box(x0_, x0_ + 56, 46, 88, 334, 340, shade(LILAC, -.05), top=LILAC) for x0_ in (-140, -78, -16, 46))
    t = t or TW()
    sy = c.p(0, 44, 300)[1]
    cid = uid('st')
    o += f'<clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{sy:.1f}"/></clipPath><g clip-path="url(#{cid})">{c.person(t, -40, 322, ex, 174, -42)}</g>'
    o += cat(c, 55, 44, 318)
    o += c.box(-150, 110, 0, 44, 300, 340, shade(VIOLET, -.08), top=shade(VIOLET, .1))
    pc = '#857c6c'
    for lx in (-52, -30):   # thighs on the seat, shins down the front, white sneakers
        o += c.poly([(lx - 1, 50, 322), (lx + 11, 50, 322), (lx + 11, 46, 294), (lx - 1, 46, 294)], pc)
        o += c.box(lx, lx + 10, 4, 46, 288, 296, shade(pc, -.05), top=pc)
        o += c.box(lx - 1, lx + 11, 0, 6, 280, 298, '#eeebe4', top='#ffffff')
    o += c.box(-168, -150, 0, 66, 300, 362, VIOLET, top=shade(VIOLET, .18)) + c.box(110, 128, 0, 66, 300, 362, VIOLET, top=shade(VIOLET, .18))
    o += c.rect(-150, 0, 110, 6, 299.8, CHAR)
    o += plant(*c.p(-205, 0, 330), c.k(330) * .9, pot='#e9e4da', kind='monstera', seed=5)
    # coffee table foreground: oak top, laptop with the quote, mug, phone
    o += c.contact(-110, 90, 205, 250, .35)
    o += c.box(-110, 90, 36, 40, 205, 250, '#c9a274', top='#d9b48a')
    for lx in (-104, 82):
        o += c.box(lx, lx + 4, 0, 36, 210, 214, CHAR) + c.box(lx, lx + 4, 0, 36, 242, 246, CHAR)
    o += c.box(-70, -20, 40, 41.5, 215, 245, SILVER, top='#d9dbde')
    q = c.p(30, 40, 225); kq = c.k(225)
    o += f'<rect x="{q[0]-5*kq:.1f}" y="{q[1]-10*kq:.1f}" width="{10*kq:.1f}" height="{10*kq:.1f}" rx="2" fill="{YELLOW}"/>'
    o += motes((330, 250, 520, 560), 30, 8, '#ffefd6')
    return frame(o, sub, tag=tag, overlay=overlay, label='ห้องตะวัน', vig=.28)

CU = Cam(hy=250, f=980, h=105)

def s45():
    return room({'mouth': 'smile', 'lid': .35, 'look': (0, .2), 'brow': (-1, -1)},
                ('เป้าหมายชีวิตผมก็ไม่ได้เยอะครับ\nแค่อยากปลดหนี้ให้ที่บ้าน\nแล้วมีเงินเก็บสัก…', "My life goals aren't big.\nJust clear my family's debt\nand save up maybe..."), '23:30')

def g_wealth():
    o = f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + paper_bg()
    o += T(270, 120, 'เงินเก็บที่ตั้งเป้าไว้', 16, '#6b6e75', 700, 'middle')
    rows = [('1,000,000', 26), ('10,000,000', 30), ('100,000,000', 36), ('900,000,000,000', 46)]
    for i, (n, sz) in enumerate(rows):
        y = 200 + i * 92
        last = i == 3
        o += T(270, y, f'฿{n}', sz, VIOLET if last else '#9aa0aa', 800, 'middle', EN)
        if not last:
            w = len(n) * sz * .62
            o += f'<path d="M {270-w/2:.1f},{y-sz*.32:.1f} L {270+w/2:.1f},{y-sz*.32:.1f}" stroke="{CORAL}" stroke-width="3"/>'
    o += f'<rect x="70" y="{200+3*92+22}" width="400" height="10" rx="5" fill="{YELLOW}"/>'
    o += f'<g transform="translate(270,600) rotate(-4)"><rect x="-110" y="-24" width="220" height="48" rx="12" fill="{CHAR}"/>' + T(0, 8, 'ระดับ: พอเพียง ✓', 18, YELLOW, 800, 'middle') + '</g>'
    return frame(o, None, tag='COUNTING…', label='ช็อต 46', vig=.05)

def s46b():
    return room({'mouth': 'smile', 'eye': 'happy', 'brow': (-3, -3), 'blush': True}, ('ตะวัน: ผมเป็นคนพอเพียงครับ', "Tawan: I'm a man of modest needs."), cam=CU)

def s47():
    ov = (f'<g transform="translate(270,150)"><rect x="-150" y="-36" width="300" height="72" rx="20" fill="#fff"/><circle cx="-112" cy="0" r="22" fill="#7a9cc6"/>'
          + T(-80, -6, 'ช่างหนุ่ม', 16, INK, 800) + T(-80, 16, 'กำลังโทร… 23:48', 12, '#6b6e75', 600) + f'<circle cx="80" cy="0" r="18" fill="{CORAL}"/><circle cx="122" cy="0" r="18" fill="{GREEN}"/></g>')
    return room({'mouth': 'flat', 'lid': .2, 'look': (.2, .9), 'brow': (-2, 2)}, None, '23:48', t=pose(TW(), 'hold', 'phone'), overlay=ov)

def s47a():
    return worker_home(('ช่าง: หัวหน้าครับ นอนยัง?', 'Worker: Boss, you asleep yet?'), '23:48', True, {'mouth': 'open', 'lid': .3, 'look': (.4, .2), 'brow': (-1, -2)})

def s47b():
    return room({'mouth': 'open', 'lid': .3, 'look': (.2, .9), 'brow': (-2, 1)}, ('ตะวัน: ยังครับพี่', 'Tawan: Not yet.'), cam=CU, t=pose(TW(), 'hold', 'phone'))

def s47c():
    return worker_home(('ช่าง: ลูกพี่โอนให้ผม\nสักพันได้ไหมครับ?', 'Worker: Boss, could you\ntransfer me a thousand?'), '23:49', True, {'mouth': 'grin', 'lid': .2, 'look': (.4, .2), 'brow': (-3, -3)})

def s48():
    return room({'mouth': 'flat', 'lid': .25, 'look': (0, 0), 'brow': (0, 0)}, None, '♪ Record scratch', cam=CU, t=pose(TW(), 'hold', 'phone'))

# ------------------------------------------------------------------ shot list
SCENES = [
    ('Scene 04', 'กฎข้อที่ 3 ทำแค่นี้ทำไมนาน', '0:42–0:56', [
        ('17', 'MS · ลูกค้าถือแท็บเล็ต', '0:42–0:45', 'กล้องอยู่ที่ลูกค้าตอนพูด ตะวันฟังอยู่ขอบขวา การ์ด "กฎข้อที่ 3" สไลด์เข้า', 'ฮิตกราฟิก · ลูกค้าพูด', s17_card),
        ('18', 'CU · ตะวันยิ้มแห้ง', '0:45–0:46.5', 'ค้างหน้าสั้น ๆ ให้เป็นจังหวะตลก', 'เงียบ · ติ๊กนาฬิกาเบา ๆ', s18),
        ('19', 'Graphic · Exploded View', '0:46.5–0:50', 'ตู้แยกชิ้นทีละส่วน เส้นประชี้วัสดุ', 'เสียงชิ้นไม้แยก "ป๊อก" ตามจังหวะ', g_exploded),
        ('20', 'Graphic · Production Timeline', '0:50–0:53', '8 ขั้นตอนขึ้นทีละแถว แถบรวม 30 วัน', 'UI tick ทุกขั้น', g_process),
        ('21', 'MS · มอนทาจโรงงาน', '0:53–0:56', 'เครื่องตัดไม้ เครื่องปิดขอบ ฉากหน้าเป็นมือถือโทรหาช่างหนุ่มไม่ติด', 'เครื่องตัดไม้ · สายไม่ว่าง', factory),
    ]),
    ('Scene 05', 'กฎข้อที่ 4 อายุไม่เกี่ยว ตำแหน่งล้วน ๆ', '0:56–1:09', [
        ('22', 'Wide · ตะวันกลางทีมช่างรุ่นใหญ่', '0:56–0:58', 'การ์ด "กฎข้อที่ 4"', 'Workplace comedy · ฮิตกราฟิก', s22),
        ('23', 'Graphic in scene · อายุเหนือหัว', '0:58–1:01', 'ป้ายอายุเด้งทีละคน 45 → 58 → 52 แล้วตะวัน 24 สีเหลือง', 'ป๊อปทีละป้าย', s23),
        ('24a', 'MS · ช่างสมชายถามงาน', '1:01–1:03', 'กล้องอยู่ที่ช่างสมชายตอนพูด', 'ช่างสมชายพูด', s24a),
        ('24b', 'MCU · ตะวันตอบ', '1:03–1:05', 'ตัดมาที่ตะวันตอนพูด หลุดคำว่าลุง', 'ตะวันพูด · ดนตรีหยุดครึ่งจังหวะ', s24b),
        ('25', 'Wide · ไหว้ทุกคนตอนเช้า', '1:05–1:09', 'ตะวันยกมือไหว้ ทีมช่างยิ้มรับ (ล้อตำแหน่ง ไม่ล้อรูปลักษณ์)', 'ดนตรีคอมเมดี้กลับมา', s25),
    ]),
    ('Scene 06', 'กฎข้อที่ 5 ทุกชีวิตฝากไว้ที่คุณ', '1:09–1:25', [
        ('26', 'MS · โทรศัพท์เริ่มดัง', '1:09–1:11', 'โต๊ะทำงานกลางคืน การ์ด "กฎข้อที่ 5"', 'เสียงเรียกเข้า · ดนตรีวุ่นวายเริ่ม', s26),
        ('27', 'Graphic · ข้อความวันจันทร์', '1:11–1:12.6', 'แถบสัปดาห์ด้านบนเลื่อนทีละวัน ข้อความเก่าซ้อนจางขึ้นไป', 'ไลน์เด้ง · เสียงช่างหนุ่ม', lambda: g_msg(0)),
        ('28', 'Graphic · วันอังคาร', '1:12.6–1:14.2', '', 'ไลน์เด้ง · เสียงช่างเอก', lambda: g_msg(1)),
        ('29', 'Graphic · วันพุธ', '1:14.2–1:15.8', '', 'ไลน์เด้ง · เสียงช่างไฟ', lambda: g_msg(2)),
        ('30', 'Graphic · วันพฤหัสบดี', '1:15.8–1:17.4', '', 'ไลน์เด้ง · เสียงช่างสี', lambda: g_msg(3)),
        ('31', 'Graphic · วันศุกร์', '1:17.4–1:19', '', 'ไลน์เด้ง · เสียงช่างหนุ่ม', lambda: g_msg(4)),
        ('32', 'Graphic · Emergency Calendar', '1:19–1:22', 'การ์ดเหตุฉุกเฉินเต็มสัปดาห์ ยอดเบิกรวมนับขึ้น', 'เครื่องคิดเลข · แคชเชียร์', g_calendar),
        ('33', 'MCU · เปิดแอปธนาคาร', '1:22–1:25', 'หน้านิ่ง ไร้อารมณ์ ยอดเหลือ ฿312.50', 'เสียงแจ้งเตือนธนาคาร', s33),
    ]),
    ('Scene 07', 'ชีวิตพังพร้อมกันทุกระบบ', '1:25–1:37', [
        ('34', 'Graphic · ลูกค้าโทรตาม', '1:25–1:26.5', 'สายเข้าซ้อนกันทีละใบ', 'ริงโทน 1', lambda: g_calls(1)),
        ('35', 'Graphic · ร้านวัสดุทวงยอด', '1:26.5–1:28', '', 'ริงโทน 2 ซ้อน', lambda: g_calls(2)),
        ('36', 'Graphic · ช่างขอเบิก', '1:28–1:29.5', '', 'ริงโทน 3 ซ้อน · ดนตรีพีค', lambda: g_calls(3)),
        ('37', 'MS · ข้าวกล่องในรถตอนกลางคืน', '1:29.5–1:32', 'ตะวันนั่งฝั่งคนขับ กินข้าวกล่อง จอดหน้าร้าน 24 ชม.', 'ดนตรีเงียบลง · เสียงช้อน', s37),
        ('38', 'MS · ทำใบเสนอราคาต่อ แมวนอนข้างโต๊ะ', '1:32–1:34.5', 'แจ้งเตือนเด้งขึ้นข้างตัว ดีนนอนหลับบนโต๊ะ', 'คีย์บอร์ด · แจ้งเตือนรัว', s38),
        ('39', 'Graphic · Survival Status', '1:34.5–1:37', 'หลอดลดลงทีละแถบแบบเกม 99+ เด้ง', 'เสียงเตือนแบตต่ำแบบเกม', g_status),
    ]),
    ('Scene 08', 'หนึ่งปีผ่านไป', '1:37–1:50', [
        ('40', 'Graphic · หนึ่งปี', '1:37–1:40', 'เส้นกราฟลากจากเดือน 1 ถึง 12 ป้ายเหตุการณ์ขึ้นตาม', 'ดนตรีอบอุ่นเข้า', g_year),
        ('41', 'MS · ตรวจงานด้วย checklist', '1:40–1:43', 'callout รายการตรวจชี้ไปที่คลิปบอร์ด', 'ปากกาติ๊ก', s41),
        ('42', 'Wide · ทีมช่างทำงานร่วมกัน', '1:43–1:45.5', 'ทุกคนมีหน้าที่ชัด', 'สว่าน · เครื่องมือเบา ๆ', s42),
        ('43', 'Graphic · Before & After', '1:45.5–1:48', 'เส้นแบ่งเลื่อนจากซ้ายไปขวา (ภาพจริงจะใช้กล้องเดียวกันทั้งสองฝั่ง)', 'Whoosh นุ่ม', g_before_after),
        ('44', 'MS · ภูมิใจในผลงาน', '1:48–1:50', 'ลูกค้ายิ้ม ตะวันภูมิใจ (ฉากบ้านเสร็จเป็นตัวแทน รอออกแบบบ้านลูกค้าใหม่)', 'ดนตรีอบอุ่นพีค', s44),
    ]),
    ('Scene 09', 'ผมเป็นคนพอเพียง', '1:50–2:00', [
        ('45', 'MS · พักที่ห้อง ดีนนอนข้าง ๆ', '1:50–1:53', 'ห้องกลางคืน แสงโคมอุ่น วิวเมือง', 'ดนตรีเบา', s45),
        ('46', 'Graphic · Wealth Counter', '1:53–1:55', 'ตัวเลขนับขึ้นและถูกขีดทิ้งทีละขั้น', 'ตัวเลขหมุน', g_wealth),
        ('46b', 'CU · ตะวัน', '1:55–1:56', 'กล้องอยู่ที่ตะวันตอนพูด ยิ้มพอใจ', 'ตะวันพูด', s46b),
        ('47', 'MS · โทรศัพท์ดัง', '1:56–1:56.8', 'ตะวันหยิบมือถือ', 'ริงโทน', s47),
        ('47a', 'MS · ช่างหนุ่ม (กลางคืน)', '1:56.8–1:57.8', 'กล้องอยู่ที่ช่างตอนพูด', 'ช่างพูด', s47a),
        ('47b', 'CU · ตะวัน', '1:57.8–1:58.4', 'กล้องอยู่ที่ตะวันตอนพูด', 'ตะวันพูด', s47b),
        ('47c', 'MS · ช่างหนุ่ม', '1:58.4–1:59.4', 'กล้องอยู่ที่ช่างตอนพูด ยิ้มกว้าง', 'ช่างพูด', s47c),
        ('48', 'CU · มองกล้องหน้าว่างเปล่า', '1:59.4–2:00', 'ดีนยังนอนสบาย ตัดจบทันที ไม่มีบทสรุป', 'Record scratch → ตัดจบ', s48),
    ]),
]
SHOTS = [(n, fr, tm, fn) for _, _, _, shots in SCENES for n, fr, tm, _, _, fn in shots]
