# Storyboard v2 · Part 1 (Scenes 01–03, shots 01–16) in the new art direction.
# Reuses the v2 stills (office night desk, approved site, dawn soi) and adds the missing locations
# and editorial graphics (off-white paper, charcoal ink, violet + yellow accents).
from env import *
from deco import *
import props as pr
from art_site import site
from art_dawn import dawn, shophouse
from art_office import office
from scene import person as _person

PAPER, INK, CORAL, GREEN = '#F4F3EF', '#292B30', '#E2604A', '#3FAE7A'

# ------------------------------------------------------------------ graphic primitives (editorial)
def paper_bg(grid=True):
    o = f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'
    if grid:
        o += ''.join(f'<path d="M {x},0 L {x},{H}" stroke="#e3e1da" stroke-width=".6"/>' for x in range(30, W, 30))
        o += ''.join(f'<path d="M 0,{y} L {W},{y}" stroke="#e3e1da" stroke-width=".6"/>' for y in range(30, H, 30))
    return o + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity=".5"/>'

def rule_card(n, text, y=96):
    """'กฎข้อที่ n' editorial card: off-white, violet number tile, yellow underline"""
    w = 400; x = (W - w) / 2
    return (f'<g><rect x="{x+4}" y="{y+6}" width="{w}" height="86" rx="12" fill="#000" opacity=".18" filter="url(#soft)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="86" rx="12" fill="{PAPER}"/>'
            f'<rect x="{x+14}" y="{y+14}" width="58" height="58" rx="10" fill="{VIOLET}"/>'
            + T(x + 43, y + 58, str(n), 38, '#fff', 800, 'middle', EN)
            + T(x + 88, y + 34, f'กฎข้อที่ {n}', 13, VIOLET, 700)
            + T(x + 88, y + 62, text, 21, INK, 800)
            + f'<rect x="{x+88}" y="{y+68}" width="{min(len(text)*11, 280)}" height="5" fill="{YELLOW}" opacity=".9"/></g>')

def title_block(kicker, title, y=70):
    return (T(40, y, kicker, 12, VIOLET, 700, 'start', EN, 'letter-spacing="2"') + T(40, y + 40, title, 30, INK, 800)
            + f'<rect x="40" y="{y+52}" width="56" height="5" fill="{YELLOW}"/>')

def icon(kind, x, y, s=1, col=INK):
    P_ = {
        'alarm': f'<circle cx="0" cy="2" r="10" fill="none" stroke="{col}" stroke-width="2.4"/><path d="M 0,-3 L 0,2 L 4,5 M -10,-9 L -5,-12 M 10,-9 L 5,-12" stroke="{col}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
        'cart': f'<path d="M -12,-8 L -7,-8 L -3,6 L 8,6 L 12,-4 L -5,-4" fill="none" stroke="{col}" stroke-width="2.4" stroke-linejoin="round"/><circle cx="-2" cy="11" r="2.2" fill="{col}"/><circle cx="7" cy="11" r="2.2" fill="{col}"/>',
        'truck': f'<path d="M -13,-6 L 3,-6 L 3,6 L -13,6 Z M 3,-2 L 9,-2 L 13,2 L 13,6 L 3,6" fill="none" stroke="{col}" stroke-width="2.2"/><circle cx="-8" cy="9" r="2.6" fill="{col}"/><circle cx="8" cy="9" r="2.6" fill="{col}"/>',
        'key': f'<circle cx="-5" cy="0" r="5.5" fill="none" stroke="{col}" stroke-width="2.4"/><path d="M 0,0 L 12,0 M 8,0 L 8,5 M 11,0 L 11,4" stroke="{col}" stroke-width="2.4" fill="none"/>',
        'box': f'<path d="M -11,-6 L 0,-11 L 11,-6 L 11,7 L 0,12 L -11,7 Z M -11,-6 L 0,-1 L 11,-6 M 0,-1 L 0,12" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>',
        'helmet': f'<path d="M -12,5 C -12,-9 12,-9 12,5 Z M -14,5 L 14,5" fill="none" stroke="{col}" stroke-width="2.4"/><path d="M 0,-8 L 0,-2" stroke="{col}" stroke-width="2.4"/>',
    }
    return f'<g transform="translate({x},{y}) scale({s})">{P_[kind]}</g>'

# ------------------------------------------------------------------ new locations
def parents_home():
    """Shot 02 · night, parents at the dining table with bills, Tawan in the doorway behind"""
    c = Cam(hy=290, f=640, h=125)
    X0, X1, D, CH = -230, 230, 430, 260
    wall, wall_s = '#a9c0b4', '#94ab9f'
    o = c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], '#c9d3cb')
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], wall_s) + c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], wall_s)
    o += c.rect(X0, 0, X1, CH, D, wall)
    o += c.flat(0, X0, X1, 30, D, '#b9a58a')
    for i in range(-10, 11):  # terrazzo-ish tiles
        o += c.line((i * 40, .1, 30), (i * 40, .1, D), '#a8957a', .6)
    for z in range(60, D, 40):
        o += c.line((X0, .1, z), (X1, .1, z), '#a8957a', .6)
    for a, b in [((X0, 0, D), (X1, 0, D)), ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D)), ((X0, CH, D), (X1, CH, D))]:
        o += c.line(a, b, '#2f3e3a', 7, 'opacity=".25" filter="url(#ao)"')
    # window (night, teal) left, wall clock, Thai calendar, family photos, doorway right
    a, b = c.p(-200, 230, D - .5), c.p(-110, 110, D - .5)
    gid, g = grad([(0, '#1c3a4e', 1), (1, '#3f6b7a', 1)])
    o += c.rect(-205, 105, -105, 235, D - .3, '#e6e0d4') + g + f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0]-a[0]:.1f}" height="{b[1]-a[1]:.1f}" fill="url(#{gid})"/>'
    for i in range(6):
        xx = a[0] + 4 + i * (b[0] - a[0] - 8) / 5
        o += f'<rect x="{xx-.8:.1f}" y="{a[1]:.1f}" width="1.6" height="{b[1]-a[1]:.1f}" fill="#d9d2c4"/>'
    o += ''.join(f'<rect x="{a[0]+8+j*12:.1f}" y="{b[1]-14-(j%3)*10:.1f}" width="3" height="3" fill="#ffd9a8"/>' for j in range(5))
    ck = c.p(-40, 215, D - .5); k = c.k(D)
    o += f'<circle cx="{ck[0]:.1f}" cy="{ck[1]:.1f}" r="{14*k:.1f}" fill="#f4f1ea" stroke="#6b4a35" stroke-width="2"/><path d="M {ck[0]:.1f},{ck[1]:.1f} L {ck[0]:.1f},{ck[1]-10*k:.1f} M {ck[0]:.1f},{ck[1]:.1f} L {ck[0]+7*k:.1f},{ck[1]+3*k:.1f}" stroke="#292b30" stroke-width="1.4"/>'
    ca, cb = c.p(10, 200, D - .5), c.p(60, 130, D - .5)
    o += f'<rect x="{ca[0]:.1f}" y="{ca[1]:.1f}" width="{cb[0]-ca[0]:.1f}" height="{cb[1]-ca[1]:.1f}" fill="#f7f3ea"/><rect x="{ca[0]:.1f}" y="{ca[1]:.1f}" width="{cb[0]-ca[0]:.1f}" height="{(cb[1]-ca[1])*.4:.1f}" fill="#e2604a"/>'
    o += ''.join(f'<rect x="{ca[0]+3+(i%7)*((cb[0]-ca[0]-6)/7):.1f}" y="{ca[1]+(cb[1]-ca[1])*.48+(i//7)*6:.1f}" width="3" height="3" fill="#9aa0aa"/>' for i in range(28))
    for i, (x0_, col) in enumerate([(-30, '#c9a274'), (-5, '#8db596')]):
        fa, fb = c.p(x0_ - 12, 175, D - .5), c.p(x0_ + 8, 150, D - .5)
        o += f'<rect x="{fa[0]:.1f}" y="{fa[1]:.1f}" width="{fb[0]-fa[0]:.1f}" height="{fb[1]-fa[1]:.1f}" fill="#6b4a35"/><rect x="{fa[0]+2:.1f}" y="{fa[1]+2:.1f}" width="{fb[0]-fa[0]-4:.1f}" height="{fb[1]-fa[1]-4:.1f}" fill="{col}"/>'
    # doorway to the corridor (warm light) with Tawan standing in it
    da, db = c.p(95, 205, D - .4), c.p(175, 0, D - .4)
    o += f'<rect x="{da[0]-4:.1f}" y="{da[1]-4:.1f}" width="{db[0]-da[0]+8:.1f}" height="{db[1]-da[1]+4:.1f}" fill="#e9e2d4"/><rect x="{da[0]:.1f}" y="{da[1]:.1f}" width="{db[0]-da[0]:.1f}" height="{db[1]-da[1]:.1f}" fill="#f2c99a"/>'
    o += glow((da[0] + db[0]) / 2, (da[1] + db[1]) / 2, 60, '#ffd9a8', .5)
    t = cast.tawan('early', bag=True, tape=False, phone=False)
    o += blur(c.person(t, 135, D - 5, {'mouth': 'flat', 'lid': .3, 'look': (-1.4, .6), 'brow': (-2, 2)}), 'dofS')
    # shelf with a small altar & radio on the right wall area
    o += c.box(-225, -150, 0, 80, D - 40, D - 2, '#7a5a43', top='#8a6a50')
    for j in range(2):
        o += c.rect(-222 + j * 37, 6, -190 + j * 37, 74, D - 40.1, '#86664c') + c.rect(-208 + j * 37, 40, -204 + j * 37, 44, D - 40.2, '#d9b06a')
    tv = c.p(-188, 80, D - 20); k2 = c.k(D - 20)
    o += f'<rect x="{tv[0]-22*k2:.1f}" y="{tv[1]-24*k2:.1f}" width="{44*k2:.1f}" height="{24*k2:.1f}" fill="#3a3a40"/>'
    # pendant lamp over the table (warm) + fluorescent tube on the wall (cool)
    lp = c.p(0, CH, 260); lb = c.p(0, 170, 260); kk = c.k(260)
    o += f'<path d="M {lp[0]:.1f},{lp[1]:.1f} L {lb[0]:.1f},{lb[1]:.1f}" stroke="#2f3e3a" stroke-width="1"/>'
    o += f'<path d="M {lb[0]-18*kk:.1f},{lb[1]+14*kk:.1f} C {lb[0]-18*kk:.1f},{lb[1]-4*kk:.1f} {lb[0]+18*kk:.1f},{lb[1]-4*kk:.1f} {lb[0]+18*kk:.1f},{lb[1]+14*kk:.1f} Z" fill="#e7d3b0"/>'
    o += f'<ellipse cx="{lb[0]:.1f}" cy="{lb[1]+14*kk:.1f}" rx="{16*kk:.1f}" ry="{3*kk:.1f}" fill="#fff6e0"/>'
    tube = c.p(-60, 240, D - .5); tube2 = c.p(60, 240, D - .5)
    o += f'<path d="M {tube[0]:.1f},{tube[1]:.1f} L {tube2[0]:.1f},{tube2[1]:.1f}" stroke="#f4fbff" stroke-width="3"/>' + glow((tube[0] + tube2[0]) / 2, tube[1] + 6, 80, '#e6f6ff', .25)
    # parents seated behind the table, front-facing
    f_, m_ = cast.father(), cast.mother()
    o += c.rect(-95, 40, -15, 100, 300, '#6b4a35', rx=4) + c.rect(15, 40, 95, 100, 300, '#6b4a35', rx=4)  # chair backs
    o += c.person(f_, -55, 290, {'mouth': 'flat', 'lid': .3, 'look': (.6, 1), 'brow': (-3, 3)}, 168, y=-42)
    o += c.person(m_, 55, 290, {'mouth': 'wavy', 'lid': .2, 'look': (-.6, 1), 'brow': (-3, 4)}, 155, y=-38)
    # wooden table with bills, calculator, glasses of water
    th = 76
    o += c.contact(-140, 140, 200, 270, .35) + c.box(-140, 140, th - 4, th, 200, 270, '#7a5a43', top='#946e52')
    o += c.rect(-141, 0, 141, th - 2, 199.5, '#c7d9cf') + c.rect(-141, th - 14, 141, th - 2, 199.4, '#b3c8bc')
    o += ''.join(c.rect(x_, 0, x_ + 2, th - 14, 199.3, '#b8ccc0') for x_ in range(-130, 140, 20))
    for lx in (-132, 128):
        o += c.box(lx, lx + 5, 0, th - 4, 202, 207, '#6b4a35')
    tp = [c.p(-140, th, 200), c.p(140, th, 200), c.p(140, th, 270), c.p(-140, th, 270)]
    cid = uid('pt')
    o += f'<clipPath id="{cid}"><path d="{P(tp)}"/></clipPath><g clip-path="url(#{cid})">' + wood_grain(0, tp[3][1], W, tp[0][1] - tp[3][1], '#946e52', 5, 8, False, .35) + '</g>'
    r = random.Random(4)
    for i in range(7):
        x0_, z0_ = r.uniform(-110, 60), r.uniform(208, 245)
        o += c.box(x0_, x0_ + 21, th, th + .3, z0_, z0_ + 28, '#fbfaf6', top='#fbfaf6')
        q = c.p(x0_ + 3, th + .4, z0_ + 6)
        o += f'<rect x="{q[0]:.1f}" y="{q[1]-1:.1f}" width="{14*c.k(z0_):.1f}" height="1.4" fill="{["#e2604a", "#3d5d84"][i % 2]}"/>'
    o += c.box(70, 88, th, th + 2, 215, 240, '#3a3c42', top='#4a4d55')
    cq = c.p(72, th + 2.1, 222); o += f'<rect x="{cq[0]:.1f}" y="{cq[1]-3:.1f}" width="{12*c.k(222):.1f}" height="3" fill="#bfe0c8"/>'
    gq = c.p(105, th, 230); o += f'<rect x="{gq[0]-5:.1f}" y="{gq[1]-16:.1f}" width="10" height="16" fill="#dfeef4" opacity=".7"/>'
    o += glow(lb[0], lb[1] + 120, 200, '#ffe3b8', .35)
    o += motes((150, 180, 400, 560), 40, 3, '#fff2dc', avoid=(150, 300, 400, 560))
    return frame(o, ('วันหนึ่งที่บ้านผมเป็นหนี้', 'One day, my family fell into debt.'), label='ช็อต 02', vig=.32)

def dream():
    """Shot 03 · pastel daydream: house, car, money floating; same position/size as shot 04 (match cut)"""
    gid, g = grad([(0, '#cbbdf0', 1), (.5, '#f1e8ae', 1), (1, '#bfe3f3', 1)])
    o = g + f'<rect width="{W}" height="{H}" fill="url(#{gid})"/>'
    r = random.Random(5)
    for i in range(18):
        o += f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,H*.8):.0f}" r="{r.uniform(20,70):.0f}" fill="#fff" opacity="{r.uniform(.08,.25):.2f}" filter="url(#soft)"/>'
    # clouds floor
    o += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fffdf6"/>' for x, y, rx, ry in [(80, 720, 140, 60), (300, 750, 180, 70), (500, 715, 130, 55), (200, 830, 260, 90), (450, 860, 220, 80)])
    # dream house (left), car (right), coin stacks + banknotes floating
    hx, hy_ = 120, 360
    o += f'<path d="M {hx-70},{hy_} L {hx},{hy_-60} L {hx+70},{hy_} Z" fill="{VIOLET}"/><rect x="{hx-56}" y="{hy_}" width="112" height="80" fill="{PAPER}"/><rect x="{hx-12}" y="{hy_+34}" width="24" height="46" fill="{YELLOW}"/><rect x="{hx-46}" y="{hy_+14}" width="24" height="22" fill="#bfe3f3"/><rect x="{hx+22}" y="{hy_+14}" width="24" height="22" fill="#bfe3f3"/>'
    cx_, cy_ = 430, 300
    o += (f'<g transform="translate({cx_},{cy_}) rotate(-6)"><rect x="-62" y="-20" width="124" height="34" rx="12" fill="{YELLOW}"/><path d="M -40,-20 L -26,-44 L 26,-44 L 40,-20 Z" fill="{shade(YELLOW,.15)}"/>'
          '<path d="M -34,-22 L -22,-40 L -2,-40 L -2,-22 Z M 4,-22 L 4,-40 L 22,-40 L 34,-22 Z" fill="#cfe6f4"/><circle cx="-36" cy="16" r="12" fill="#292b30"/><circle cx="36" cy="16" r="12" fill="#292b30"/><circle cx="-36" cy="16" r="5" fill="#c5c8cc"/><circle cx="36" cy="16" r="5" fill="#c5c8cc"/></g>')
    for i, (x, y, rot) in enumerate([(70, 180, -14), (220, 120, 10), (390, 150, -8), (480, 450, 16), (40, 520, 8)]):
        o += f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-28" y="-14" width="56" height="28" rx="3" fill="#8fc7a0"/><rect x="-24" y="-10" width="48" height="20" rx="2" fill="none" stroke="#5f9a6a" stroke-width="1.4"/><circle cx="0" cy="0" r="6" fill="#5f9a6a"/></g>'
    for x, n in ((400, 5), (450, 7)):
        for j in range(n):
            o += f'<ellipse cx="{x}" cy="{560-j*7}" rx="18" ry="5" fill="#e9b949"/><ellipse cx="{x}" cy="{557-j*7}" rx="18" ry="5" fill="{YELLOW}"/>'
    t = cast.tawan('early', bag=False, tape=False, phone=False)
    o += f'<ellipse cx="270" cy="652" rx="70" ry="10" fill="#7755c7" opacity=".18" filter="url(#soft)"/>'
    o += _person(t, 'front', 270, 652, .62, {'mouth': 'grin', 'eye': 'happy', 'brow': (-4, -4), 'blush': True})
    o += f'<rect width="{W}" height="{H}" fill="#fff" opacity=".10" filter="url(#soft)"/>'
    return frame(o, ('ผมเลยหันมารับงานบิลท์อิน\nเพราะคิดว่ารายได้\nน่าจะดีกว่าเงินเดือน', 'So I started taking built-in jobs,\nfiguring it would pay better than a salary.'), label='ช็อต 03', vig=.12)

def alarm():
    """Shot 05 · ECU alarm clock 05:00 on the bedside table, hand reaching in, rule card 1"""
    gid, g = grad([(0, '#1f3d4c', 1), (1, '#2c5560', 1)])
    o = g + f'<rect width="{W}" height="{H}" fill="url(#{gid})"/>'
    # blurred bedroom behind: window with city lights, wardrobe edge
    bg = '<rect x="300" y="60" width="200" height="300" fill="#284a5e"/>' + ''.join(f'<rect x="{310+(i%9)*20}" y="{120+(i//9)*26}" width="6" height="7" fill="#ffd9a8" opacity=".8"/>' for i in range(60) if i % 3)
    bg += '<rect x="20" y="40" width="160" height="520" fill="#3b5f66"/><rect x="96" y="40" width="4" height="520" fill="#2c4a50"/>'
    o += blur(bg, 'dofL')
    # bedside table top (perspective from above), lamp glow peach
    o += '<path d="M -20,600 L 560,560 L 560,960 L -20,960 Z" fill="#8a6a50"/><path d="M -20,600 L 560,560 L 560,574 L -20,614 Z" fill="#a1805f"/>'
    o += glow(110, 470, 230, '#ffd8b0', .5)
    o += '<path d="M 60,380 L 160,380 L 180,470 L 40,470 Z" fill="#f2e6d2"/>' + glow(110, 440, 90, '#fff0d8', .5)
    # alarm clock (front view) showing 05:00
    o += f'<ellipse cx="290" cy="640" rx="120" ry="16" fill="#1c2a30" opacity=".45" filter="url(#soft)"/>'
    o += f'<rect x="180" y="470" width="220" height="160" rx="30" fill="{LILAC}"/><rect x="180" y="470" width="220" height="40" rx="20" fill="{shade(LILAC,.18)}"/>'
    o += f'<rect x="200" y="500" width="180" height="96" rx="14" fill="#1d2228"/>' + T(290, 572, '05:00', 58, '#ffb27a', 700, 'middle', EN) + glow(290, 550, 90, '#ff9a6a', .3)
    o += f'<rect x="250" y="456" width="80" height="14" rx="6" fill="{VIOLET}"/>'
    for i in range(3):
        o += f'<path d="M {410+i*12},{500-i*10} q 10,-6 0,-14" stroke="#ffe2b8" stroke-width="2" fill="none" opacity="{.8-i*.2}"/>'
    # phone face-down + glass
    o += '<rect x="420" y="640" width="70" height="130" rx="10" fill="#2a2b30" transform="rotate(12 455 705)"/>'
    o += '<rect x="60" y="560" width="54" height="80" rx="6" fill="#dfeef4" opacity=".55"/>'
    # hand reaching in from the top-right (black sleeve)
    o += (f'<path d="M 600,300 L 470,430 L 440,410 L 560,270 Z" fill="#26282f"/>'
          f'<path d="M 470,430 C 450,450 430,470 410,472 C 396,474 392,462 404,454 L 420,444 C 404,446 392,440 398,430 C 404,420 430,414 446,410 Z" fill="#f2cda6"/>'
          f'<path d="M 404,454 L 420,444" stroke="#deaa83" stroke-width="2"/>')
    o += motes((40, 360, 240, 560), 30, 7, '#ffe9d0')
    return frame(o, ('ถ้าช่างเข้างานแปดโมง', 'If the crew starts at eight...'), overlay=rule_card(1, 'ต้องตื่นก่อนทุกคน'), label='ช็อต 05', vig=.3)

def store(pay=False):
    """Shots 07 / 16 · hardware & fittings store: bright clean light, hinge-box shelves, counter"""
    c = Cam(hy=330, f=560, h=150)
    X0, X1, D, CH = -240, 240, 420, 300
    o = c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], '#eef1f3')
    for x in (-120, 0, 120):
        o += c.poly([(x - 8, CH - .5, 80), (x + 8, CH - .5, 80), (x + 8, CH - .5, D - 10), (x - 8, CH - .5, D - 10)], '#ffffff')
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], '#dfe6ea') + c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], '#dfe6ea')
    o += c.rect(X0, 0, X1, CH, D, '#e8eef1')
    o += c.flat(0, X0, X1, 30, D, '#cfd4d6')
    for z in range(60, D, 45):
        o += c.line((X0, .1, z), (X1, .1, z), '#bfc4c6', .6)
    # shop sign band on the back wall
    o += c.rect(X0, 240, X1, 275, D - .5, '#2a8fbd')
    sa, sb = c.p(X0, 275, D - .6), c.p(X1, 240, D - .6)
    o += T((sa[0] + sb[0]) / 2, (sa[1] + sb[1]) / 2 + 6, 'อุปกรณ์เฟอร์นิเจอร์ · บานพับ · รางลิ้นชัก', 13, '#fff', 700, 'middle')
    # back wall: steel shelving packed with hinge/slide boxes, side walls pegboard with hanging items
    r = random.Random(6)
    for sx0 in (-230, -80, 70):
        sx1 = sx0 + 145
        o += c.contact(sx0, sx1, D - 40, D, .25)
        for xx in (sx0, sx1 - 3):
            o += c.box(xx, xx + 3, 0, 230, D - 40, D - 37, '#9aa3ad')
        for yy in (10, 60, 110, 160, 210):
            o += c.box(sx0, sx1, yy - 2, yy, D - 40, D - 2, '#aab2ba', top='#c9ced3')
            x = sx0 + 4
            while x < sx1 - 14:
                w_ = r.uniform(12, 22); h_ = r.uniform(18, 34)
                col = r.choice(['#f4f3ef', '#e2604a', '#3d7fd0', '#f5cd48', '#3f8f74', '#e9dcc6'])
                o += c.box(x, x + w_, yy, yy + min(h_, 46), D - 34, D - 8, col)
                o += c.rect(x + 2, yy + 4, x + w_ - 2, yy + 9, D - 34.1, '#ffffff')
                x += w_ + 1.5
    for X in (X0, X1):
        o += c.side(X + (1 if X < 0 else -1), 40, 220, 180, 380, '#c9b18f')
        for i in range(40):
            yy = 50 + (i % 8) * 22; zz = 190 + (i // 8) * 38
            o += c.side(X + (3 if X < 0 else -3), yy - 12, yy, zz, zz + 10, r.choice(['#3d7fd0', '#e2604a', '#f4f3ef', '#9aa3ad', '#f5cd48']))
    # counter (front view) with clerk behind, POS, bags of hinges
    cl = sup.clerk()
    o += c.person(cl, 55, 300, {'mouth': 'smile', 'look': (-1, .4), 'brow': (0, 0)}, 165)
    o += c.contact(-40, 200, 230, 270, .3) + c.box(-40, 200, 0, 100, 230, 268, '#f4f3ef', top='#d9dee2')
    o += c.rect(-36, 8, 196, 92, 229.9, '#e9edf0') + c.rect(-40, 88, 200, 100, 229.8, '#2a8fbd')
    pos = c.p(140, 100, 245); kk = c.k(245)
    o += f'<rect x="{pos[0]-14*kk:.1f}" y="{pos[1]-26*kk:.1f}" width="{28*kk:.1f}" height="20" fill="#2a2b30" transform="rotate(-8 {pos[0]:.1f} {pos[1]:.1f})"/>'
    for i in range(5):
        bp = c.p(-20 + i * 16, 100, 248)
        o += f'<rect x="{bp[0]:.1f}" y="{bp[1]-14*kk:.1f}" width="{12*kk:.1f}" height="{14*kk:.1f}" fill="{["#f4f3ef", "#e2604a", "#3d7fd0", "#f5cd48", "#f4f3ef"][i]}"/>'
    # Tawan in front of the counter (front-facing), carrying boxes or paying
    t = cast.tawan('early', bag=True, tape=True, phone=False)
    if not pay:
        o += c.feet(-48, 205) + c.person(t, -48, 205, {'mouth': 'smile', 'lid': .3, 'look': (0, .2), 'brow': (-1, 0)})
        bx = c.p(-48, 95, 201); kk2 = c.k(196)
        for j, col in enumerate(['#e9dcc6', '#f4f3ef', '#e2604a']):
            o += f'<rect x="{bx[0]-26*kk2:.1f}" y="{bx[1]-(j+1)*14*kk2:.1f}" width="{52*kk2:.1f}" height="{14*kk2:.1f}" fill="{col}" stroke="#c9b18f" stroke-width=".8"/>'
        sub = ('เพราะต้องเปิดบ้าน เตรียมของ\nและจัดการทุกอย่างให้พร้อม', 'because you have to open the house, prep materials\nand get everything ready.')
        tag = '06:30'
    else:
        o += c.feet(-48, 205) + c.person(t, -48, 205, {'mouth': 'dry', 'lid': .4, 'look': (0, .3), 'brow': (-3, 2)})
        wp = c.p(-24, 84, 200); kk2 = c.k(202)
        o += f'<rect x="{wp[0]-8*kk2:.1f}" y="{wp[1]-10*kk2:.1f}" width="{16*kk2:.1f}" height="{11*kk2:.1f}" rx="2" fill="#5a3d2a"/><rect x="{wp[0]-6*kk2:.1f}" y="{wp[1]-14*kk2:.1f}" width="{14*kk2:.1f}" height="{6*kk2:.1f}" fill="#9fd3b0"/>'
        sub = ('และเงินส่วนตัวก็เข้ามาร่วมลงทุน\nโดยไม่ได้รับเชิญครับ', 'and my own money joined the investment.\nUninvited.')
        tag = None
    # foreground: wire basket of drawer slides (sharp, bottom-left)
    fb = '<path d="M -10,860 L 180,850 L 200,960 L -10,960 Z" fill="#9aa3ad" opacity=".9"/>' + ''.join(f'<path d="M {x},852 L {x+10},960" stroke="#7d8790" stroke-width="2"/>' for x in range(0, 190, 18))
    fb += ''.join(f'<rect x="{10+i*30}" y="{800+(i%2)*10}" width="14" height="70" rx="2" fill="#c5c8cc" transform="rotate({-12+i*5} {17+i*30} 840)"/>' for i in range(6))
    o += fb
    o += motes((200, 150, 520, 520), 30, 4, '#ffffff', avoid=(150, 250, 400, 520))
    return frame(o, sub, tag=tag, label='ช็อต 16' if pay else 'ช็อต 07', vig=.16)

def worker_home(sub=('ช่าง: ลูกพี่ครับ\nวันนี้ผมขอหยุดนะ', "Worker: Boss,\nI'm taking today off."), tag='08:24', night=False, ex=None):
    """Shot 10b · the young worker answers at home: plastic chair, motorbike, iced tea (daylight)"""
    c = Cam(hy=360, f=560, h=110)
    o = f'<rect width="{W}" height="400" fill="#a9d3ea"/>'
    o += shophouse(c, -230, 700, 460, 640, 14, False, .2, '#e9d7b8')
    o += c.flat(0, -400, 400, 60, 520, '#c9c2b4')
    for x in range(-400, 400, 50):
        o += c.line((x, .1, 60), (x, .1, 520), '#b8b1a3', .6)
    # motorbike behind
    mp = c.p(150, 0, 430); k_ = c.k(430)
    o += (f'<g transform="translate({mp[0]:.1f},{mp[1]:.1f}) scale({k_:.4f})"><circle cx="-50" cy="-28" r="28" fill="#1f262b"/><circle cx="50" cy="-28" r="28" fill="#1f262b"/>'
          '<path d="M -60,-50 L 40,-50 L 70,-100 L 84,-100 L 60,-40 Z" fill="#3d7fd0"/><rect x="-60" y="-68" width="70" height="18" rx="8" fill="#2a2b30"/></g>')
    # young worker seated on a red plastic chair, phone to ear, iced tea
    y_ = cast.young()
    o += c.rect(-30, 45, 30, 105, 335, '#d9473a', rx=6)
    o += c.person(y_, 0, 325, ex or {'mouth': 'o', 'lid': .2, 'look': (.5, .2), 'brow': (-1, -2)}, 178, y=-38)
    o += c.box(-44, 44, 50, 56, 296, 326, '#e2604a', top='#ef6f5a') + c.rect(-44, 0, 44, 52, 295.8, '#d9473a') + c.contact(-46, 46, 294, 328, .3)
    for lx in (-30, 26):
        o += c.box(lx, lx + 4, 0, 42, 300, 304, '#c43c30')
    tp = c.p(30, 56, 310); kk = c.k(310)
    o += f'<path d="M {tp[0]-6*kk:.1f},{tp[1]-20*kk:.1f} L {tp[0]+6*kk:.1f},{tp[1]-20*kk:.1f} L {tp[0]+4*kk:.1f},{tp[1]:.1f} L {tp[0]-4*kk:.1f},{tp[1]:.1f} Z" fill="#e8964a" opacity=".9"/><rect x="{tp[0]-.6*kk:.1f}" y="{tp[1]-28*kk:.1f}" width="{1.2*kk:.1f}" height="{10*kk:.1f}" fill="#f4f3ef"/>'
    pp = c.p(-120, 0, 300); o += plant(pp[0], pp[1], c.k(300) * .6, pot='#c9875c', kind='monstera', seed=31)
    pp = c.p(110, 0, 290); o += plant(pp[0], pp[1], c.k(290) * .5, pot='#3f8f74', kind='olive', seed=32)
    if night:   # same porch at night: cool teal shade, one warm fluorescent porch light over the worker
        o = (f'<g style="mix-blend-mode:normal">{o}</g><rect width="{W}" height="{H}" fill="#3f7280" opacity=".38" style="mix-blend-mode:multiply"/>'
             f'<rect width="{W}" height="300" fill="#10283a" opacity=".55"/>')
        lp = c.p(0, 230, 360)
        o += f'<rect x="{lp[0]-40:.1f}" y="{lp[1]:.1f}" width="80" height="5" rx="2" fill="#f4fbff"/>' + glow(lp[0], lp[1] + 150, 230, '#fff3dc', .6) + glow(lp[0], lp[1] + 4, 40, '#ffffff', .6)
        o += ''.join(f'<rect x="{30+i*55}" y="{60+(i%3)*30}" width="6" height="6" fill="#ffd9a8" opacity=".8"/>' for i in range(9))
    return frame(o, sub, tag=tag, label='ช่างหนุ่ม', vig=.3 if night else .14)

# ------------------------------------------------------------------ editorial graphics
def g_timeline():
    o = paper_bg() + title_block('RULE 01 · TIMELINE', 'ช่างเข้า 8 โมง = คุณถึง 7 โมง')
    rows = [('05:00', 'alarm', 'ตื่น'), ('05:40', 'truck', 'ออกจากบ้าน'), ('06:30', 'cart', 'รอร้านวัสดุเปิด'), ('07:00', 'key', 'เปิดบ้าน เตรียมของ'), ('08:00', 'helmet', 'ช่างเข้างาน')]
    x0, y0, step = 120, 200, 82
    o += f'<path d="M {x0},{y0} L {x0},{y0+step*4}" stroke="{VIOLET}" stroke-width="4" stroke-linecap="round"/>'
    for i, (t_, ic, lab) in enumerate(rows):
        y = y0 + i * step
        hi = t_ == '08:00'
        if hi:
            o += f'<rect x="{x0+26}" y="{y-30}" width="360" height="60" rx="12" fill="{YELLOW}"/>'
        o += f'<circle cx="{x0}" cy="{y}" r="16" fill="{VIOLET if not hi else INK}"/><circle cx="{x0}" cy="{y}" r="6" fill="{PAPER}"/>'
        o += T(x0 - 30, y + 6, t_, 17, INK, 800, 'end', EN) + icon(ic, x0 + 62, y, 1, INK) + T(x0 + 92, y + 7, lab, 19, INK, 700)
    o += T(40, 640, '* เวลาตัวอย่างตามบท', 11, '#8a8d93', 500)
    return frame(o, ('ถ้าช่างเข้าแปดโมง คุณต้องถึงเจ็ดโมง', 'Crew at eight means you at seven.'), label='ช็อต 08', vig=.06)

def g_boq():
    o = paper_bg() + title_block('RULE 02 · BOQ', 'งบที่คำนวณไว้ (ตู้บิลท์อินทั้งหลัง)')
    rows = [('ค่างานที่รับ', 300000, INK), ('ต้นทุนวัสดุ + ค่าแรง', 210000, INK), ('เงินสำรองฉุกเฉิน', 20000, VIOLET), ('กำไรที่คาดไว้', 70000, GREEN)]
    y = 200
    o += f'<rect x="40" y="{y-34}" width="460" height="{len(rows)*70+20}" rx="14" fill="#fff" stroke="#e3e1da"/>'
    for i, (lab, v, col) in enumerate(rows):
        yy = y + i * 70
        if i == 3:
            o += f'<rect x="52" y="{yy-30}" width="436" height="52" rx="10" fill="{BUTTER}"/>'
        o += T(66, yy + 4, lab, 18, INK, 600) + T(474, yy + 6, f'{v:,} ฿', 22, col, 800, 'end', EN)
        if i < 3:
            o += f'<path d="M 60,{yy+28} L 480,{yy+28}" stroke="#ecebe6" stroke-width="1"/>'
    # proportion bar
    o += T(40, 520, 'สัดส่วนงบ', 13, '#6b6e75', 600)
    tot = 300000; x = 40
    for v, col in ((210000, INK), (20000, VIOLET), (70000, YELLOW)):
        w = 460 * v / tot
        o += f'<rect x="{x:.1f}" y="532" width="{w:.1f}" height="22" fill="{col}"/>'; x += w
    return frame(o, ('แถมเผื่อเงินฉุกเฉินอีกสองหมื่น', 'plus a 20,000 baht emergency buffer.'), label='ช็อต 13', vig=.06)

def g_costs():
    o = paper_bg() + title_block('RULE 02 · REALITY', 'ค่าใช้จ่ายที่งอกออกมา')
    items = [('วัสดุขาด ซื้อเพิ่ม', 18000, 'box'), ('ค่าขนส่งรอบสอง', 6500, 'truck'), ('ค่าแรงวันเพิ่ม', 12000, 'helmet'), ('แก้งานหน้างาน', 18500, 'key')]
    for i, (lab, v, ic) in enumerate(items):
        x = 40 + (i % 2) * 240; y = 180 + (i // 2) * 200
        o += f'<rect x="{x+3}" y="{y+5}" width="220" height="170" rx="14" fill="#000" opacity=".08"/><rect x="{x}" y="{y}" width="220" height="170" rx="14" fill="#fff" stroke="#e3e1da"/>'
        o += f'<circle cx="{x+40}" cy="{y+44}" r="22" fill="{LILAC}"/>' + icon(ic, x + 40, y + 44, 1, INK)
        o += T(x + 20, y + 100, lab, 16, INK, 700)
        o += f'<g transform="rotate(-6 {x+150} {y+136})"><rect x="{x+86}" y="{y+116}" width="124" height="38" rx="8" fill="{CORAL}"/>' + T(x + 148, y + 142, f'+{v:,}', 20, '#fff', 800, 'middle', EN) + '</g>'
    return frame(o, ('สุดท้ายเงินสำรองหมด', 'In the end, the buffer was gone,'), label='ช็อต 14', vig=.06)

def g_pl():
    o = paper_bg() + title_block('RULE 02 · P/L', 'ต้นทุนจริงทะลุค่างาน')
    base = 560; sc = 340 / 320000
    o += f'<path d="M 60,{base} L 480,{base}" stroke="{INK}" stroke-width="2"/>'
    ly = base - 300000 * sc
    o += f'<path d="M 50,{ly:.1f} L 490,{ly:.1f}" stroke="{VIOLET}" stroke-width="2" stroke-dasharray="6 5"/>' + T(490, ly - 8, 'ค่างาน 300,000', 13, VIOLET, 700, 'end')
    bars = [('วางแผน', [(210000, INK), (20000, VIOLET), (70000, YELLOW)]), ('จริง', [(210000, INK), (18000, CORAL), (6500, CORAL), (12000, CORAL), (18500, CORAL), (30000, shade(CORAL, -.15)), (20000, VIOLET)])]
    for i, (lab, segs) in enumerate(bars):
        x = 130 + i * 190; y = base
        for v, col in segs:
            h = v * sc; y -= h
            o += f'<rect x="{x}" y="{y:.1f}" width="110" height="{h:.1f}" fill="{col}" stroke="{PAPER}" stroke-width="1"/>'
        o += T(x + 55, base + 26, lab, 16, INK, 700, 'middle')
    o += f'<rect x="300" y="160" width="200" height="56" rx="12" fill="{CORAL}"/>' + T(400, 197, '−15,000 ฿', 26, '#fff', 800, 'middle', EN)
    o += T(400, 236, 'กำไร 70,000 → ขาดทุน', 12, CORAL, 700, 'middle')
    return frame(o, ('กำไรหมด', 'the profit was gone,'), label='ช็อต 15', vig=.06)

# ------------------------------------------------------------------ site variants (approved scene, characters swapped)
def _tawan_at(x, z, ex, phone=True):
    def f(c):
        t = cast.tawan('early', bag=True, phone=phone, tape=True)
        return c.feet(x, z) + c.person(t, x, z, ex)
    return f

def _coffees(c):
    o = ''
    for i in range(4):
        p_ = c.p(-140 + i * 9, 0, 250); k = c.k(250)
        o += f'<path d="M {p_[0]-4*k:.1f},{p_[1]-16*k:.1f} L {p_[0]+4*k:.1f},{p_[1]-16*k:.1f} L {p_[0]+3*k:.1f},{p_[1]:.1f} L {p_[0]-3*k:.1f},{p_[1]:.1f} Z" fill="#c98a52" opacity=".9"/><rect x="{p_[0]-.5*k:.1f}" y="{p_[1]-22*k:.1f}" width="{1*k:.1f}" height="{7*k:.1f}" fill="#f4f3ef"/>'
    return o

def site_match():   # 04
    return site()

def site_wait():    # 09
    return site(people=_tawan_at(50, 230, {'mouth': 'flat', 'lid': .2, 'look': (0, .8), 'brow': (-1, 0)}), sub=None, tag='08:20 · ยังไม่มีใครมา', extra=_coffees)

def site_call():    # 10a — closer lens on the same set
    return site(people=_tawan_at(20, 205, {'mouth': 'o', 'lid': .1, 'look': (0, .2), 'brow': (-2, -1)}),
                sub=('ตะวัน: พี่ถึงไหนแล้วครับ?', 'Tawan: Where are you now?'), tag='08:24', cam=Cam(hy=330, f=820, h=165))

def site_alone():   # 11
    return site(people=_tawan_at(0, 300, {'mouth': 'flat', 'lid': .45, 'look': (0, 0), 'brow': (-4, 4)}, False), sub=None, tag='เสียงพัดลม · เสียงนก', extra=_coffees)

# ------------------------------------------------------------------ the shot list
SCENES = [
    ('Scene 01', 'จุดเริ่มต้นของหายนะ', '0:00–0:14', [
        ('01', 'MS · มุมโต๊ะทำงาน', '0:00–0:03.5', 'ตะวันแนะนำตัวที่โต๊ะคอม (ใช้ภาพออฟฟิศล่าสุด รอตัดสินแบบสุดท้าย)', 'เปียโน+สตริงเบา · เสียงเมาส์คลิก', lambda: office(True)),
        ('02', 'Medium · บ้านพ่อแม่ตอนกลางคืน', '0:03.5–0:06.5', 'พ่อแม่นั่งดูใบแจ้งหนี้ ตะวันยืนที่ประตูด้านหลัง (โฟกัสตื้น)', 'ดนตรีลดเหลือเปียโนต่ำ · นาฬิกาเดิน', parents_home),
        ('03', 'Medium · ฝันหวาน', '0:06.5–0:10.5', 'บ้าน รถ เงินลอยรอบตัว โทนพาสเทล ตะวันยืนตำแหน่งเดียวกับช็อต 04', 'ดนตรีขึ้นสุด · whoosh', dream),
        ('04', 'Match cut · หน้างานจริง', '0:10.5–0:14', 'ตัดจากฝันมาหน้างาน (ฉากที่ผ่านแล้ว) ดนตรีหยุดกะทันหัน', 'ดนตรีหยุด · ไม้กระทบ', site_match),
    ]),
    ('Scene 02', 'กฎข้อที่ 1 ต้องตื่นก่อนทุกคน', '0:14–0:28', [
        ('05', 'ECU · นาฬิกาปลุก 05:00', '0:14–0:16', 'การ์ด "กฎข้อที่ 1" สไลด์เข้า มือเอื้อมมาปิดนาฬิกา', 'เสียงปลุก · ฮิตกราฟิก', alarm),
        ('06', 'Wide · ออกจากบ้านตอนฟ้ายังมืด', '0:16–0:17.5', 'ซอยตึกแถว ไฟถนนพีช รถกระบะ', 'เครื่องยนต์กระบะ · เพลงคอมเมดี้เริ่ม', lambda: dawn(('คุณต้องถึงเจ็ดโมง', 'you need to be there by seven,'))),
        ('07', 'MS · ร้านวัสดุตอนเช้า', '0:17.5–0:20.5', 'ตะวันหอบกล่องบานพับที่เคาน์เตอร์ (มอนทาจตัดเร็ว: ร้าน → ขนขึ้นรถ → เปิดบ้าน)', 'สแกนบาร์โค้ด · กล่องลงกระบะ · ประตูเหล็ก', store),
        ('08', 'Graphic · Timeline', '0:20.5–0:22.5', 'เส้นเวลา 05:00 → 08:00 ไฮไลต์เหลืองที่ 08:00', 'ติ๊กนาฬิกา · UI tick', g_timeline),
        ('09', 'Wide · เตรียมพร้อมแล้ว', '0:22.5–0:24', 'ของจัดเรียบ กาแฟเย็นสี่แก้ว 08:20 ตะวันดูมือถือ', 'เพลงเบาลง · นาฬิกาเดิน', site_wait),
        ('10a', 'MCU · ตะวันโทรหาช่าง', '0:24–0:25.2', 'กล้องอยู่ที่ตะวันตอนเขาพูด', 'เสียงรอสาย · ตะวันพูด', site_call),
        ('10b', 'MCU · ช่างหนุ่มรับสาย', '0:25.2–0:26.5', 'ตัดไปที่ช่างตอนเขาพูด นั่งเก้าอี้พลาสติกหน้าบ้าน ถือชาเย็น', 'ช่างพูด · นกหน้าบ้าน', worker_home),
        ('11', 'Wide · ยืนนิ่งคนเดียว', '0:26.5–0:28', 'ดนตรีหยุด ค้างภาพ 2 วินาที', 'เงียบ เหลือพัดลม + นก', site_alone),
    ]),
    ('Scene 03', 'กฎข้อที่ 2 งบประมาณเป็นเพียงจินตนาการ', '0:28–0:42', [
        ('12', 'MS · ทำ BOQ ตอนดึก', '0:28–0:31', 'โต๊ะทำงานตอนกลางคืน การ์ด "กฎข้อที่ 2"', 'คีย์บอร์ด · ฮิตกราฟิก', lambda: office(True, ('ผมคำนวณต้นทุนไว้หมดแล้ว', 'I had all the costs worked out.'), rule_card(2, 'งบประมาณเป็นเพียงจินตนาการ'))),
        ('13', 'Graphic · BOQ', '0:31–0:34', 'ตัวเลขนับขึ้นทีละแถว แถบสัดส่วนงบ กำไรไฮไลต์บัตเตอร์', 'เครื่องคิดเลขกดนับเลข', g_boq),
        ('14', 'Graphic · ค่าใช้จ่ายงอก', '0:34–0:36.5', 'การ์ด 4 ใบ ป้ายราคาสีปะการังเด้งตามจังหวะ', 'แคชเชียร์ "ติ๊ง" ทุกป้าย', g_costs),
        ('15', 'Graphic · P/L', '0:36.5–0:39', 'แท่งต้นทุนจริงทะลุเส้น 300k ป้าย −15,000', 'ตัวเลขหมุน · บัซเซอร์ทุ้ม', g_pl),
        ('16', 'MS · จ่ายเงินส่วนตัว', '0:39–0:42', 'ตะวันควักกระเป๋าตังค์ที่เคาน์เตอร์ ยิ้มแห้ง', 'ซิปกระเป๋าตังค์ · ถอนหายใจ', lambda: store(True)),
    ]),
]

SHOTS = [(n, fr, tm, fn) for _, _, _, shots in SCENES for n, fr, tm, _, _, fn in shots]
