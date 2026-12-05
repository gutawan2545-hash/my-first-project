# Sample C: Bangkok street, morning rush-hour jam (Scene 02 shot 06 / Scene 07 boxed rice in the car)
from env import *
import props as pr

SKY = '#cfe8f2'

def haze(col, z, z0=900, z1=7000, to=SKY, amt=.75):
    t = max(0, min(1, (z - z0) / (z1 - z0))) * amt
    return mix(col, to, t)

# ---------------------------------------------------------------- vehicles (front views, screen space, 1 unit = 1 cm)
def car_front(col='#f3f2ef', w=176, h=146, plate='กข 2481', lights='#fffbe8', roof_rack=False):
    d, l = shade(col, -.22), shade(col, .18)
    hw = w / 2
    g = (f'<ellipse cx="0" cy="0" rx="{hw*1.05}" ry="10" fill="#2e2a2c" opacity=".35" filter="url(#soft2)"/>'
         f'<rect x="{-hw+8}" y="-22" width="20" height="22" rx="4" fill="#26272c"/><rect x="{hw-28}" y="-22" width="20" height="22" rx="4" fill="#26272c"/>'
         f'<path d="M {-hw},-24 L {-hw},-70 C {-hw},-78 {-hw+6},-82 {-hw+14},-84 L {hw-14},-84 C {hw-6},-82 {hw},-78 {hw},-70 L {hw},-24 C {hw},-18 {hw-6},-14 {hw-12},-14 L {-hw+12},-14 C {-hw+6},-14 {-hw},-18 {-hw},-24 Z" fill="{col}"/>'
         f'<path d="M {-hw+20},-84 L {-hw+34},-{h-8} C {-hw+38},-{h-2} {hw-38},-{h-2} {hw-34},-{h-8} L {hw-20},-84 Z" fill="{d}"/>'
         f'<path d="M {-hw+26},-86 L {-hw+38},-{h-12} L {hw-38},-{h-12} L {hw-26},-86 Z" fill="#2d3d52"/>'
         f'<path d="M {-hw+26},-86 L {-hw+38},-{h-12} L {-hw+70},-{h-12} L {-hw+50},-86 Z" fill="#4c6582" opacity=".7"/>'
         f'<rect x="{-hw+4}" y="-70" width="{w-8}" height="4" fill="{l}"/>'
         f'<rect x="{-hw+6}" y="-62" width="32" height="12" rx="4" fill="{lights}"/><rect x="{hw-38}" y="-62" width="32" height="12" rx="4" fill="{lights}"/>'
         f'<rect x="-34" y="-58" width="68" height="16" rx="4" fill="#3a3c44"/>' + ''.join(f'<rect x="-30" y="{-55+i*4}" width="60" height="1.4" fill="#5a5d66"/>' for i in range(3))
         + f'<rect x="-22" y="-36" width="44" height="14" rx="2" fill="#fbfaf6"/>' + T(0, -26, plate, 7.5, '#2b2a28', 700, 'middle')
         + f'<rect x="{-hw}" y="-24" width="{w}" height="6" fill="{d}"/>'
         + f'<rect x="{-hw-14}" y="-92" width="14" height="9" rx="3" fill="{d}"/><rect x="{hw}" y="-92" width="14" height="9" rx="3" fill="{d}"/>')
    if roof_rack:
        g += f'<rect x="{-hw+30}" y="-{h+6}" width="{w-60}" height="6" fill="#26272c"/>'
    return g

def taxi_front():
    g = car_front('#ef6f9a', 172, 148, 'ท 5821')
    return g + '<rect x="-24" y="-162" width="48" height="12" rx="3" fill="#fbfaf6"/>' + T(0, -153, 'TAXI-METER', 7.5, '#d0466f', 800, 'middle', EN)

def pickup_front(driver_svg='', cargo=True):
    """white single-cab pickup, plywood + laminate boards stacked high in the bed behind the cab"""
    col = '#f4f3f0'; d = shade(col, -.2)
    g = ''
    if cargo:   # boards sticking up behind the cab, strapped
        g += ('<rect x="-74" y="-206" width="148" height="34" fill="#d3aa7c"/><rect x="-74" y="-206" width="148" height="5" fill="#e2c098"/>'
              '<rect x="-70" y="-214" width="140" height="10" fill="#f3efe8"/><rect x="-70" y="-205" width="140" height="2" fill="#8db596"/>'
              '<path d="M -60,-214 L -60,-172 M 60,-214 L 60,-172" stroke="#e2604a" stroke-width="4"/>')
    g += car_front(col, 184, 176, 'ผผ 1947', roof_rack=False)
    # windshield with the driver inside (clipped)
    cid = uid('ws')
    ws = 'M -54,-90 L -46,-164 L 46,-164 L 54,-90 Z'
    g += f'<clipPath id="{cid}"><path d="{ws}"/></clipPath><path d="{ws}" fill="#40556e"/><g clip-path="url(#{cid})">{driver_svg}'
    g += '<path d="M -54,-90 L -46,-164 L -10,-164 L -36,-90 Z" fill="#dfeaf3" opacity=".25"/><path d="M -40,-92 C -30,-112 10,-112 20,-92" stroke="#26272c" stroke-width="6" fill="none"/></g>'
    g += '<rect x="-14" y="-170" width="28" height="6" rx="2" fill="#d6d3cc"/>'
    return g

def bus_front():
    col = '#f0e9dc'; band = '#e2604a'
    g = ('<ellipse cx="0" cy="0" rx="135" ry="12" fill="#2e2a2c" opacity=".3" filter="url(#soft2)"/>'
         f'<rect x="-125" y="-300" width="250" height="290" rx="16" fill="{col}"/><rect x="-125" y="-120" width="250" height="40" fill="{band}"/>'
         '<rect x="-112" y="-280" width="224" height="140" rx="10" fill="#38506a"/><rect x="-112" y="-280" width="80" height="140" rx="10" fill="#4c6a88" opacity=".6"/>'
         '<rect x="-100" y="-296" width="200" height="14" rx="3" fill="#26272c"/>' + T(0, -285, '8 · หมอชิต – สะพานพุทธ', 9, '#ffb35c', 700, 'middle')
         + '<rect x="-110" y="-70" width="30" height="16" rx="5" fill="#fffbe8"/><rect x="80" y="-70" width="30" height="16" rx="5" fill="#fffbe8"/>'
         '<rect x="-125" y="-30" width="250" height="20" fill="#cfc6b6"/><rect x="-100" y="-10" width="30" height="10" fill="#26272c"/><rect x="70" y="-10" width="30" height="10" fill="#26272c"/>')
    return g

def tuktuk_front(col='#2a8fbd'):
    d = shade(col, -.2)
    return ('<ellipse cx="0" cy="0" rx="70" ry="7" fill="#2e2a2c" opacity=".3" filter="url(#soft2)"/>'
            f'<path d="M -66,-150 L 66,-150 L 72,-136 L -72,-136 Z" fill="{col}"/><rect x="-62" y="-136" width="124" height="6" fill="#f2efe8"/>'
            '<path d="M -60,-130 L -60,-40 M 60,-130 L 60,-40" stroke="#c9cdd4" stroke-width="4"/>'
            '<path d="M -40,-120 L 40,-120 L 44,-70 L -44,-70 Z" fill="#9cc7dd" opacity=".55"/>'
            f'<path d="M -30,-70 L 30,-70 L 26,-20 L -26,-20 Z" fill="{col}"/><path d="M -30,-70 L 30,-70 L 30,-62 L -30,-62 Z" fill="{d}"/>'
            '<circle cx="0" cy="-50" r="9" fill="#fffbe8"/><rect x="-7" y="-20" width="14" height="20" rx="4" fill="#26272c"/>'
            '<rect x="-66" y="-46" width="14" height="46" rx="5" fill="#26272c"/><rect x="52" y="-46" width="14" height="46" rx="5" fill="#26272c"/>'
            '<path d="M -40,-80 L 40,-80" stroke="#26272c" stroke-width="3"/><circle cx="-22" cy="-96" r="10" fill="#7a4e3a"/><rect x="-32" y="-86" width="20" height="16" fill="#e2604a"/>')

def motorbike_rider(vest='#e2604a', helmet='#f2efe8', shirt='#3d7fd0', skin='#c98f68', passenger=False):
    """scooter seen from the front with a helmeted rider (rider faces camera, visor down)"""
    g = ('<ellipse cx="0" cy="0" rx="34" ry="5" fill="#2e2a2c" opacity=".35" filter="url(#soft2)"/>'
         '<rect x="-6" y="-30" width="12" height="30" rx="5" fill="#24262c"/>'
         '<path d="M -18,-80 L 18,-80 L 14,-30 L -14,-30 Z" fill="#e9e6e0"/><path d="M -18,-80 L 18,-80 L 17,-72 L -17,-72 Z" fill="#cfcac0"/>'
         '<circle cx="0" cy="-64" r="6" fill="#fffbe8"/>'
         '<path d="M -40,-100 L 40,-100" stroke="#26272c" stroke-width="4" stroke-linecap="round"/><rect x="-46" y="-112" width="10" height="7" rx="2" fill="#c9cdd4"/><rect x="36" y="-112" width="10" height="7" rx="2" fill="#c9cdd4"/>'
         f'<path d="M -24,-170 C -28,-140 -26,-110 -22,-90 L 22,-90 C 26,-110 28,-140 24,-170 Z" fill="{shirt}"/>'
         f'<path d="M -22,-168 L 22,-168 L 20,-104 L -20,-104 Z" fill="{vest}"/>' + T(0, -136, '12', 13, '#fbfaf6', 800, 'middle', EN) +
         f'<path d="M -24,-160 C -40,-140 -44,-116 -40,-102 L -32,-100 C -34,-114 -30,-134 -20,-148 Z M 24,-160 C 40,-140 44,-116 40,-102 L 32,-100 C 34,-114 30,-134 20,-148 Z" fill="{shirt}"/>'
         f'<circle cx="-38" cy="-100" r="5" fill="{skin}"/><circle cx="38" cy="-100" r="5" fill="{skin}"/>'
         f'<rect x="-7" y="-178" width="14" height="10" fill="{skin}"/>'
         f'<path d="M -19,-186 C -19,-214 19,-214 19,-186 L 19,-176 L -19,-176 Z" fill="{helmet}"/><path d="M -15,-196 L 15,-196 L 13,-180 L -13,-180 Z" fill="#3a4a5e"/>'
         '<path d="M -13,-195 L -4,-195 L -8,-182 L -13,-182 Z" fill="#7d95ad" opacity=".6"/>'
         '<path d="M -20,-104 L -26,-40 L -16,-40 L -8,-96 Z M 20,-104 L 26,-40 L 16,-40 L 8,-96 Z" fill="#3a3d48"/><rect x="-30" y="-42" width="16" height="7" rx="2" fill="#26272c"/><rect x="14" y="-42" width="16" height="7" rx="2" fill="#26272c"/>')
    return g

# ---------------------------------------------------------------- the street
def street():
    c = Cam(hy=455, f=520, h=118)
    o = ''
    gid, g = grad([(0, '#8ccbef', 1), (.55, '#bfe3f3', 1), (1, SKY, 1)])
    o += g + f'<rect width="540" height="{c.hy+40}" fill="url(#{gid})"/>'
    o += blur('<ellipse cx="420" cy="150" rx="120" ry="20" fill="#fff" opacity=".85"/><ellipse cx="90" cy="90" rx="90" ry="14" fill="#fff" opacity=".7"/><ellipse cx="300" cy="260" rx="150" ry="18" fill="#fff" opacity=".5"/>', 'haze')
    # morning sun glow behind the left buildings
    o += glow(40, 160, 260, '#fff4dc', .7)
    # distant skyline (atmospheric)
    rr = random.Random(12)
    sky_ = ''
    for i in range(16):
        x = rr.uniform(150, 420); w = rr.uniform(14, 34); top = c.hy - rr.uniform(30, 150)
        sky_ += f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{c.hy-top+20:.0f}" fill="{mix("#a9c3d3", SKY, rr.uniform(.2, .6))}"/>'
    o += blur(sky_, 'dofS')
    # BTS skytrain viaduct crossing far away
    vz = 4200
    o += c.poly([(-3000, 760, vz), (3000, 760, vz), (3000, 820, vz), (-3000, 820, vz)], haze('#d9d4cb', vz))
    for x in (-900, -300, 300, 900):
        o += c.rect(x - 40, 0, x + 40, 760, vz + 5, haze('#cfc9be', vz))
    o += c.rect(-1500, 820, 1500, 900, vz, haze('#f1eee8', vz)) + c.rect(-1500, 840, 1500, 870, vz - 1, haze('#4f9a6a', vz))
    # road + sidewalks
    o += c.poly([(-3000, 0, 40), (3000, 0, 40), (3000, 0, 9000), (-3000, 0, 9000)], '#7d7a7e')
    o += c.poly([(-340, 0, 40), (340, 0, 40), (340, 0, 9000), (-340, 0, 9000)], '#6d6b70')
    for side in (-1, 1):
        o += c.poly([(side * 340, 0, 40), (side * 360, 0, 40), (side * 360, 0, 9000), (side * 340, 0, 9000)], '#dcd8cf')
        o += c.poly([(side * 360, 15, 40), (side * 620, 15, 40), (side * 620, 15, 9000), (side * 360, 15, 9000)], '#cfc8bb')
        o += c.poly([(side * 360, 0, 40), (side * 360, 15, 40), (side * 360, 15, 9000), (side * 360, 0, 9000)], '#b9b2a6')
        for z in range(400, 9000, 160):  # curb paint red/white
            o += c.poly([(side * 360, 0, z), (side * 360, 15, z), (side * 360, 15, z + 80), (side * 360, 0, z + 80)], '#d8453c' if (z // 160) % 2 else '#f4f1ea')
    # lane markings + zebra crossing
    for x in (-170, 0, 170):
        for z in range(300, 9000, 600):
            o += c.flat(.2, x - 6, x + 6, z, z + 300, '#eeeae2' if x else '#e8c35a' if False else '#f0ece4')
    for i in range(10):
        x = -330 + i * 68
        o += c.flat(.3, x, x + 40, 150, 290, '#f2efe8')
    o += c.flat(.3, -340, 340, 300, 320, '#f2efe8')
    # asphalt texture: patches, manhole, oil stains
    for i in range(30):
        x = rr.uniform(-330, 330); z = rr.uniform(200, 3000)
        o += c.flat(.1, x, x + rr.uniform(20, 80), z, z + rr.uniform(20, 80), rr.choice(['#76737a', '#66646a', '#827f84']), 'opacity=".6"')
    mx, my = c.p(140, 0, 330)
    o += f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{30*c.k(330):.1f}" ry="{6*c.k(330):.1f}" fill="#55535a"/><ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{25*c.k(330):.1f}" ry="{4.6*c.k(330):.1f}" fill="none" stroke="#6d6b70" stroke-width="1"/>'

    # ---------------- shophouses on both sides (facades on planes x = +-620), far to near
    pal = ['#a8d8c8', '#f2b8a8', '#f1e6d0', '#a9cbe0', '#f6f1e8', '#e8c9d8', '#bcd8b0']
    signs = [('ร้านวัสดุ ช.ชัยพัฒน์', '#d8453c'), ('ข้าวมันไก่ เจ๊หมวย', '#2f7d5b'), ('ซ่อมรถ อู่ช่างแดง', '#2f5fa8'), ('ร้านขายยา', '#2f7d5b'),
             ('กาแฟสด', '#7a4e3a'), ('ร้านทอง', '#d8453c'), ('มินิมาร์ท', '#2f5fa8'), ('ก๋วยเตี๋ยวเรือ', '#d8453c')]
    units = []
    for side in (-1, 1):
        for i in range(14):
            z0 = 500 + i * 420; z1 = z0 + 400
            units.append((z0, side, i))
    units.sort(key=lambda u: -u[0])
    for z0, side, i in units:
        z1 = z0 + 400; X = side * 620
        col = haze(pal[(i * 3 + (side > 0)) % len(pal)], z0)
        floors = 4 if (i + (side > 0)) % 3 else 3
        H_ = floors * 340
        # facade
        o += c.side(X, 15, H_, z0, z1, col)
        o += c.side(X - side * 1, H_ - 30, H_, z0, z1, haze(shade(pal[i % len(pal)], .25), z0))
        # ground floor: shop opening, roller shutter half up, goods
        o += c.side(X - side * .5, 15, 300, z0 + 30, z1 - 30, haze('#4a4044', z0, amt=.6))
        o += c.side(X - side * 1, 230, 300, z0 + 30, z1 - 30, haze('#bfc3c9', z0))
        for y in range(236, 300, 8):
            o += c.poly([(X - side * 1.2, y, z0 + 30), (X - side * 1.2, y + 1.5, z0 + 30), (X - side * 1.2, y + 1.5, z1 - 30), (X - side * 1.2, y, z1 - 30)], haze('#9aa0aa', z0))
        sname, scol = signs[(i + (side > 0) * 3) % len(signs)]
        o += c.side(X - side * 2, 300, 360, z0 + 10, z1 - 10, haze(scol, z0))
        if z0 < 2400:
            a_, b_ = c.p(X - side * 2, 330, z0 + 30), c.p(X - side * 2, 330, z1 - 30)
            ang = math.degrees(math.atan2(b_[1] - a_[1], b_[0] - a_[0]))
            ln = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
            fs = max(3, 40 * c.k(z0 + 200) * .9)
            o += f'<text transform="translate({a_[0]:.1f},{a_[1]:.1f}) rotate({ang:.2f}) scale(1,{.8 if side<0 else .8})" x="{ln/2:.1f}" y="{fs*.35:.1f}" font-family="{TH}" font-size="{fs:.1f}" font-weight="700" fill="#fbfaf6" text-anchor="middle" textLength="{ln*.85:.1f}" lengthAdjust="spacingAndGlyphs">{esc(sname)}</text>'
        # awning (striped) sticking out over the sidewalk
        if i % 2 == 0:
            ax = X - side * 140
            o += c.poly([(X, 300, z0 + 20), (ax, 250, z0 + 20), (ax, 250, z1 - 20), (X, 300, z1 - 20)], haze('#e2604a' if i % 4 else '#2a9d8f', z0))
            for k_ in range(6):
                zz = z0 + 20 + k_ * 60
                o += c.poly([(X, 300, zz), (ax, 250, zz), (ax, 250, zz + 30), (X, 300, zz + 30)], haze('#f6f1e8', z0), 'opacity=".9"')
        # upper floors: windows w/ grilles, AC units, plants on balconies
        for f in range(1, floors):
            yb = f * 340 + 60
            for wz in (z0 + 60, z0 + 230):
                o += c.side(X - side * .5, yb, yb + 170, wz, wz + 110, haze('#5c7690', z0))
                o += c.side(X - side * .8, yb, yb + 170, wz, wz + 30, haze('#86a2bb', z0), 'opacity=".7"')
                for gz in range(wz, wz + 111, 22):
                    o += c.side(X - side * 1.2, yb, yb + 170, gz, gz + 3, haze('#e9e6e0', z0))
            if (f + i) % 2:
                o += c.poly([(X, yb - 20, z0 + 190), (X - side * 60, yb - 20, z0 + 190), (X - side * 60, yb + 30, z0 + 190), (X, yb + 30, z0 + 190)], haze('#e9e7e2', z0))
                o += c.side(X - side * 60, yb - 20, yb + 30, z0 + 150, z0 + 210, haze('#dedbd5', z0))
            if (f + i) % 3 == 0:
                o += c.side(X - side * 50, yb - 40, yb + 20, z0 + 40, z0 + 360, haze('#7fb47f', z0))
        # pillars between units
        o += c.side(X - side * 3, 15, H_, z0, z0 + 25, haze(shade(col, -.05), z0))

    # ---------------- power poles with Bangkok cable spaghetti (left) + street trees (right)
    poles = [(-430, z) for z in range(700, 8000, 1100)]
    tops = []
    for (x, z) in sorted(poles, key=lambda p: -p[1]):
        o += c.rect(x - 14, 15, x + 14, 1000, z, haze('#d6d1c8', z))
        o += c.rect(x - 90, 900, x + 90, 912, z - 1, haze('#cfc9bf', z))
        o += c.rect(x - 70, 820, x + 70, 830, z - 1, haze('#cfc9bf', z))
        o += c.rect(x - 22, 600, x + 22, 650, z - 2, haze('#8a8d93', z))  # transformer-ish box
        tops.append((x, z))
    cab = ''
    rr2 = random.Random(5)
    for j in range(len(tops) - 1):
        (x0, z0), (x1, z1) = tops[j], tops[j + 1]
        for n in range(9):
            y0 = rr2.choice([905, 825, 880, 860, 840]) + rr2.uniform(-10, 10)
            dx0, dx1 = rr2.uniform(-80, 80), rr2.uniform(-80, 80)
            a_ = c.p(x0 + dx0, y0, z0); b_ = c.p(x1 + dx1, y0, z1)
            mx_, my_ = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + rr2.uniform(10, 40) * c.k((z0 + z1) / 2)
            cab += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} Q {mx_:.1f},{my_:.1f} {b_[0]:.1f},{b_[1]:.1f}" stroke="{haze("#3a3d45", (z0+z1)/2)}" stroke-width="{max(.5, 1.6*c.k(min(z0,z1))):.2f}" fill="none"/>'
    # cables from the nearest pole running out of frame toward camera
    for n in range(7):
        a_ = c.p(-430 + rr2.uniform(-80, 80), 880 + rr2.uniform(-40, 30), 700)
        cab += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} Q {a_[0]-60:.1f},{a_[1]+90+n*8:.1f} {-40:.1f},{-20+n*30:.1f}" stroke="#3a3d45" stroke-width="{1.4+n*.15:.2f}" fill="none"/>'
    o += cab
    for z in range(900, 8000, 900):
        x = 470
        tx, ty = c.p(x, 15, z); kk = c.k(z)
        o += f'<rect x="{tx-8*kk:.1f}" y="{ty-300*kk:.1f}" width="{16*kk:.1f}" height="{300*kk:.1f}" fill="{haze("#7a5a44", z)}"/>'
        rr3 = random.Random(z)
        for q in range(14):
            cx_ = tx + rr3.uniform(-160, 160) * kk; cy_ = ty - rr3.uniform(300, 520) * kk; r_ = rr3.uniform(70, 130) * kk
            o += f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="{r_:.1f}" fill="{haze(rr3.choice(["#5f9a5f", "#78b06c", "#4f8a56", "#8cc07a"]), z)}"/>'
    cx_, cy_ = c.p(-470, 15, 1050); kk = c.k(1050)
    o += pr.G(cx_, cy_, kk, '<path d="M -70,-200 C -40,-250 40,-250 70,-200 Z" fill="#e2604a"/><path d="M -70,-200 C -50,-230 -20,-246 0,-248 L 0,-200 Z" fill="#f6f1e8" opacity=".9"/><rect x="-2" y="-200" width="4" height="120" fill="#5b5f67"/>'
                 '<rect x="-60" y="-90" width="120" height="70" rx="4" fill="#cfd8de"/><rect x="-60" y="-90" width="120" height="12" fill="#2a9d8f"/><rect x="-50" y="-74" width="100" height="40" fill="#f4efe6"/>'
                 '<circle cx="-30" cy="-12" r="10" fill="#2b2d33"/><circle cx="30" cy="-12" r="10" fill="#2b2d33"/><circle cx="-20" cy="-100" r="12" fill="#f2efe8"/><circle cx="10" cy="-102" r="10" fill="#e2c098"/>')
    # traffic light gantry (right) with red light, pedestrian signal
    tz = 1250
    o += c.rect(395, 15, 410, 560, tz, '#5b5f67') + c.poly([(402, 540, tz), (60, 540, tz), (60, 552, tz), (402, 552, tz)], '#5b5f67')
    for lx in (150, 290):
        o += c.rect(lx - 26, 470, lx + 26, 540, tz - 1, '#2b2d33')
        for k_, col in enumerate(['#ff4b4b', '#5a4a3a', '#3a4a3a']):
            cx_, cy_ = c.p(lx - 13 + k_ * 13, 505, tz - 2)
            o += f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="{5*c.k(tz):.1f}" fill="{col}"/>'
        cx_, cy_ = c.p(lx - 13, 505, tz - 2)
        o += glow(cx_, cy_, 16, '#ff6b6b', .8)
    cx_, cy_ = c.p(260, 556, tz - 2)
    o += f'<rect x="{cx_-12:.1f}" y="{cy_-16:.1f}" width="24" height="10" rx="2" fill="#2b2d33"/>' + T(cx_, cy_ - 8.5, '87', 7, '#ff6b6b', 800, 'middle', EN)

    # ---------------- traffic jam (far to near), everything faces camera
    def veh(svg, x, z, y=0):
        sx, sy = c.p(x, y, z)
        return f'<g transform="translate({sx:.1f},{sy:.1f}) scale({c.k(z):.4f})">{svg}</g>'
    jam = [(-255, 4200, car_front('#d6d8dc')), (-85, 4300, bus_front()), (85, 4000, car_front('#ef6f9a')), (255, 4100, car_front('#f3f2ef')),
           (-255, 3000, car_front('#3d7fd0')), (85, 3100, taxi_front()), (255, 2900, car_front('#c9cdd4')), (-90, 2600, tuktuk_front()),
           (-255, 2100, car_front('#f3f2ef')), (90, 2000, car_front('#e2604a')), (255, 1900, taxi_front()), (-90, 1800, car_front('#a9cbe0')),
           (-90, 1250, bus_front()), (255, 1300, car_front('#f3f2ef')), (-255, 1350, car_front('#c9cdd4')),
           (100, 820, car_front('#3d7fd0')), (-265, 760, tuktuk_front('#2f9a6e')), (270, 720, taxi_front())]
    for x, z, svg in sorted(jam, key=lambda v: -v[1]):
        o += f'<g opacity="{1 - max(0, (z-1500)/6000):.2f}">' + veh(svg, x, z) + '</g>'
    # motorbikes filtering between lanes, piling up at the stop line
    for x, z, v, h in [(-170, 1500, '#2f7d5b', '#f2efe8'), (0, 1100, '#e2604a', '#d8453c'), (170, 950, '#3d7fd0', '#26272c'), (20, 700, '#2f7d5b', '#f2efe8')]:
        o += veh(motorbike_rider(v, h, '#f2efe8' if v != '#e2604a' else '#3d7fd0'), x, z)
    # Tawan's pickup (hero), boards in the bed, Tawan bored behind the wheel with boxed rice on the dash
    t = cast.tawan('early', bag=False, phone=False, tape=False)
    drv = (f'<g transform="translate(-16,-140) scale(.3)">{rig.figure(t, "front", {"mouth": "flat", "lid": .55, "look": (0, .4), "brow": (-3, 2)})}</g>'
           '<rect x="-8" y="-104" width="34" height="14" rx="2" fill="#f2efe8"/><rect x="-8" y="-104" width="34" height="4" fill="#2a9d8f"/><path d="M 0,-104 L 4,-114 M 6,-104 L 9,-114" stroke="#c49a6b" stroke-width="1.2"/>')
    o += veh(pickup_front(drv), -115, 540)
    o += veh(taxi_front(), 175, 600)
    # foreground: motorbike taxi rider right, blurred, very close
    o += veh(motorbike_rider('#e2604a', '#26272c', '#3d7fd0'), 245, 420)
    # pedestrian signal pole foreground-left (blurred), food cart edge
    o += blur('<rect x="-10" y="380" width="26" height="600" fill="#5b5f67"/><rect x="-20" y="430" width="50" height="70" rx="6" fill="#2b2d33"/><rect x="-10" y="442" width="30" height="20" rx="3" fill="#ff6b6b"/>', 'dofL')
    # foreground POV: our own scooter's handlebar, mirror and phone mount (blurred) frame the bottom
    fg = ('<path d="M -40,930 C 100,880 200,872 270,872 C 340,872 440,880 580,930 L 580,1000 L -40,1000 Z" fill="#2b2d33"/>'
          '<path d="M -40,930 C 100,880 200,872 270,872 C 340,872 440,880 580,930 L 580,944 C 440,896 340,888 270,888 C 200,888 100,896 -40,944 Z" fill="#45484f"/>'
          '<rect x="200" y="842" width="140" height="56" rx="20" fill="#e9e6e0"/><rect x="200" y="842" width="140" height="18" rx="9" fill="#fbfaf6"/>'
          '<rect x="246" y="800" width="48" height="60" rx="6" fill="#26272c"/><rect x="251" y="806" width="38" height="46" rx="4" fill="#5fb3a0"/>'
          '<path d="M 40,900 L 10,780" stroke="#2b2d33" stroke-width="8"/><ellipse cx="6" cy="756" rx="34" ry="24" fill="#2b2d33"/><ellipse cx="6" cy="756" rx="28" ry="19" fill="#a9c7dd"/>'
          '<path d="M 500,900 L 530,780" stroke="#2b2d33" stroke-width="8"/><ellipse cx="534" cy="756" rx="34" ry="24" fill="#2b2d33"/><ellipse cx="534" cy="756" rx="28" ry="19" fill="#a9c7dd"/>')
    o += blur(fg, 'dofL')
    o += motes((0, 120, 260, 520), 60, 4, '#fff6e6')
    return frame(o, ('ทุกเช้าคือการแข่งกับรถติด', 'Every morning is a race against traffic.'), tag='07:12 · ถนนพระราม 4', label='ตัวอย่าง C · ถนนกรุงเทพฯ')

SHOTS = [('C', 'Wide · ถนนกรุงเทพฯ รถติดตอนเช้า', 'Scene 02 / Scene 07', street)]
