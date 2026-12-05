# Scene 02 · 05:40 — leaving home before dawn: Tawan by his loaded pickup in a Bangkok soi.
# Pre-dawn teal-blue shadows, peach streetlight and warm light from a shophouse opening early.
from env import *
from deco import *
from art_street import pickup_front

def shophouse(c, x0, z, w, H, seed, lit_shop=False, shutter=1.0, wall='#5f7f93'):
    """two-storey Thai shophouse facade (front plane at depth z), x0..x0+w cm"""
    r = random.Random(seed)
    x1 = x0 + w
    wc = shade(wall, r.uniform(-.08, .06))
    o = c.rect(x0, 0, x1, H, z, wc)
    o += c.rect(x0, H - 30, x1, H, z - 1, shade(wc, -.12))            # parapet
    o += c.rect(x0, 330, x1, 345, z - 2, shade(wc, .1))                # floor slab band
    for xx in (x0, x1 - 12):
        o += c.rect(xx, 0, xx + 12, H, z - 1.5, shade(wc, -.06))        # party-wall pilasters
    # ground floor: roller shutter (partly up when lit)
    sy = 300 * shutter
    if lit_shop:
        o += c.rect(x0 + 20, 0, x1 - 20, 300, z + 1, '#ffd9a6')
        sa, sb = c.p(x0 + 20, 300, z + 1), c.p(x1 - 20, 0, z + 1)
        inner = f'<rect x="{sa[0]:.1f}" y="{sa[1]:.1f}" width="{sb[0]-sa[0]:.1f}" height="{sb[1]-sa[1]:.1f}" fill="#ffd2a0"/>'
        for i in range(5):  # shelves of goods inside
            yy = sa[1] + (sb[1] - sa[1]) * (.25 + i * .14)
            inner += f'<rect x="{sa[0]+6:.1f}" y="{yy:.1f}" width="{sb[0]-sa[0]-12:.1f}" height="1.5" fill="#c48a5a"/>'
            for j in range(9):
                inner += f'<rect x="{sa[0]+8+j*(sb[0]-sa[0]-16)/9:.1f}" y="{yy-5:.1f}" width="{(sb[0]-sa[0])/14:.1f}" height="5" fill="{r.choice(["#e2604a", "#3f8f74", "#f4f3ef", "#7fb4e0", "#f5cd48"])}" opacity=".8"/>'
        o += clip(sa[0], sa[1], sb[0] - sa[0], sb[1] - sa[1], inner)
        o += c.rect(x0 + 20, 300 - sy * .35, x1 - 20, 300, z + .5, '#9aa9b3')
        for k in range(int(sy * .35 / 8)):
            o += c.rect(x0 + 20, 300 - k * 8 - 1, x1 - 20, 300 - k * 8, z + .4, '#7d8d98')
    else:
        o += c.rect(x0 + 20, 300 - sy, x1 - 20, 300, z + .5, '#8597a3')
        for k in range(int(sy / 8)):
            o += c.rect(x0 + 20, 300 - k * 8 - 1, x1 - 20, 300 - k * 8, z + .4, '#6f818d')
    # shop sign board
    sc = r.choice(['#e2604a', '#2a8fbd', '#3f8f74', '#f4f3ef'])
    o += c.rect(x0 + 30, 302, x1 - 30, 328, z - 3, sc)
    sa, sb = c.p(x0 + 30, 328, z - 3), c.p(x1 - 30, 302, z - 3)
    o += T((sa[0] + sb[0]) / 2, (sa[1] + sb[1]) / 2 + 3, r.choice(['ร้านข้าวต้ม', 'วัสดุก่อสร้าง', 'ซ่อมรถ', 'มินิมาร์ท']), (sb[1] - sa[1]) * .55, '#ffffff' if sc != '#f4f3ef' else '#2a3a46', 700, 'middle')
    # upper floor: windows with grilles, one or none lit
    for i in range(2):
        wx0 = x0 + 40 + i * (w - 80) / 2; wx1 = wx0 + (w - 80) / 2 - 20
        lit = r.random() < .35
        o += c.rect(wx0, 400, wx1, 560, z - .5, '#ffcf9a' if lit else '#2c4458')
        if lit:
            wa, wb = c.p(wx0, 560, z), c.p(wx1, 400, z)
            o += glow((wa[0] + wb[0]) / 2, (wa[1] + wb[1]) / 2, (wb[0] - wa[0]), '#ffc890', .35)
        for g_ in range(6):
            gx = wx0 + g_ * (wx1 - wx0) / 5
            o += c.rect(gx - 1.5, 400, gx + 1.5, 560, z - .8, '#3b4a55')
        o += c.rect(wx0, 478, wx1, 481, z - .8, '#3b4a55')
    # AC unit + potted plants on the ledge
    ax = x0 + r.uniform(40, w - 120)
    o += c.box(ax, ax + 70, 360, 410, z - 30, z - 2, '#d9dde0', top='#eef0f1') + c.rect(ax + 8, 368, ax + 46, 402, z - 30.1, '#bfc5ca')
    for j in range(3):
        px = x0 + 40 + j * 60
        pp = c.p(px, 345, z - 10)
        o += plant(pp[0], pp[1], c.k(z) * .6, pot='#c9875c', kind='olive' if j % 2 else 'monstera', seed=seed + j, leaf='#2f6b5a', leaf2='#3f8f74')
    return o

DAWN_SUB = ('ตีห้าสี่สิบ… ต้องไปรอร้านวัสดุเปิด', 'Five forty a.m.… off to wait for the hardware store to open.')

def dawn(sub=DAWN_SUB, overlay=''):
    c = Cam(hy=430, f=520, h=120)
    o = ''
    ZB = 1300
    # sky: deep teal-blue -> soft peach glow low behind the roofs
    gid, g = grad([(0, '#132a46', 1), (.5, '#28557a', 1), (.8, '#6c97ad', 1), (1, '#f4b98f', 1)])
    roof_y = c.p(0, 720, ZB)[1]
    o += g + f'<rect x="0" y="0" width="{W}" height="{roof_y+40:.0f}" fill="url(#{gid})"/>'
    r = random.Random(3)
    o += ''.join(f'<circle cx="{r.uniform(0,W):.1f}" cy="{r.uniform(0,roof_y*.6):.1f}" r="{r.uniform(.4,.9):.1f}" fill="#fff" opacity="{r.uniform(.2,.6):.2f}"/>' for _ in range(22))
    o += glow(W * .62, roof_y + 30, 260, '#ffc9a0', .35)
    # distant condo towers in haze
    far = ''
    for x, w, t in [(40, 50, roof_y - 120), (100, 34, roof_y - 70), (330, 44, roof_y - 150), (390, 30, roof_y - 90), (470, 60, roof_y - 60)]:
        far += f'<rect x="{x}" y="{t:.0f}" width="{w}" height="200" fill="#3b6278"/>'
        for i in range(int((roof_y - t) / 9)):
            for j in range(int(w / 8)):
                if r.random() < .25:
                    far += f'<rect x="{x+3+j*8}" y="{t+4+i*9:.0f}" width="3" height="4" fill="#ffd9a8"/>'
    o += blur(far, 'dofS')
    # shophouse row (Tawan's house = the one opening early, centre-left)
    houses = [(-860, 3, False, 1.0), (-430, 5, True, 1.0), (0, 7, False, .55), (430, 9, False, 1.0), (860, 11, False, 1.0)]
    for x0, sd, lit, sh in houses:
        o += shophouse(c, x0 - 215, ZB, 430, 720, sd, lit, sh, ['#7d9fa6', '#a08f9f', '#8aa3b8', '#93a68f', '#a3909a'][(x0 // 430 + 2) % 5])
    # tangled power lines + pole
    pa = c.p(-330, 0, 1200); pb = c.p(-330, 900, 1200)
    o += f'<rect x="{pa[0]-3:.1f}" y="{pb[1]:.1f}" width="6" height="{pa[1]-pb[1]:.1f}" fill="#41525e"/>'
    for i in range(7):
        y0 = pb[1] + 10 + i * 5
        o += f'<path d="M -10,{y0+r.uniform(-10,10):.1f} Q {pa[0]/2:.1f},{y0+18+i*2:.1f} {pa[0]:.1f},{y0:.1f} Q {(pa[0]+W)/2:.1f},{y0+22+i*3:.1f} {W+10},{y0-8+r.uniform(-6,6):.1f}" stroke="#2a3a46" stroke-width="{r.uniform(.6,1.4):.1f}" fill="none"/>'
    o += f'<rect x="{pa[0]-14:.1f}" y="{pb[1]+40:.1f}" width="28" height="18" rx="2" fill="#5a6a75"/>'
    # pavement + curb + road
    o += c.flat(0, -1100, 1100, 1110, ZB, '#7d8c93')
    for x in range(-1100, 1100, 60):
        o += c.line((x, .1, 1110), (x, .1, ZB), '#6d7c83', .6)
    o += c.box(-1100, 1100, 0, 15, 1095, 1110, '#9aa7ad', top='#b3bec2')
    o += c.flat(0, -1100, 1100, 130, 1095, '#3b4a54')
    rr = random.Random(8)
    for i in range(260):
        x_, z_ = rr.uniform(-600, 600), rr.uniform(135, 1090)
        o += c.flat(.05, x_, x_ + rr.uniform(6, 20), z_, z_ + rr.uniform(4, 10), rr.choice(['#34424b', '#45545e']), 'opacity=".7"')
    for x in range(-900, 900, 300):
        o += c.flat(.1, x, x + 150, 640, 652, '#d9dcc8')
    # our side: pavement + kerb in the foreground
    o += c.box(-900, 900, 0, 15, 115, 130, '#9aa7ad', top='#b3bec2') + c.flat(15, -900, 900, 20, 115, '#86959c')
    for x in range(-900, 900, 50):
        o += c.line((x, 15.1, 20), (x, 15.1, 115), '#76858c', .6)
    # puddles on the road reflecting the streetlight and the open shop
    for px_, pz_, pw_, col_ in ((150, 330, 150, '#ffd2a6'), (-260, 420, 120, '#ffc890'), (40, 560, 90, '#ffd2a6')):
        pts_ = [c.p(px_ - pw_ / 2, .2, pz_ - 25), c.p(px_ + pw_ / 2, .2, pz_ - 30), c.p(px_ + pw_ / 2 + 15, .2, pz_ + 20), c.p(px_ - pw_ / 2 - 10, .2, pz_ + 25)]
        o += f'<path d="{P(pts_)}" fill="#55707f" opacity=".8"/>'
        cx_ = sum(q[0] for q in pts_) / 4; cy_ = sum(q[1] for q in pts_) / 4
        o += clip(min(q[0] for q in pts_), min(q[1] for q in pts_), max(q[0] for q in pts_) - min(q[0] for q in pts_), max(q[1] for q in pts_) - min(q[1] for q in pts_), f'<ellipse cx="{cx_:.1f}" cy="{cy_:.1f}" rx="{pw_*c.k(pz_)*.18:.1f}" ry="14" fill="{col_}" opacity=".55" filter="url(#soft2)"/><rect x="{cx_-30:.1f}" y="{cy_-2:.1f}" width="60" height="1" fill="#fff" opacity=".3"/>')
    # warm spill from the open shop onto the pavement & road
    sp = [c.p(-625, .2, ZB), c.p(-235, .2, ZB), c.p(-180, .2, 900), c.p(-700, .2, 900)]
    o += blur(f'<path d="{P(sp)}" fill="#ffc890" opacity=".35"/>', 'soft')
    # parked scooter on the pavement, a sleeping soi dog
    sx_, sy_ = c.p(470, 0, 1180); k_ = c.k(1180)
    o += (f'<g transform="translate({sx_:.1f},{sy_:.1f}) scale({k_:.4f})"><ellipse cx="0" cy="0" rx="40" ry="6" fill="#1c2a33" opacity=".4"/>'
          '<circle cx="-50" cy="-28" r="28" fill="#1f262b"/><circle cx="50" cy="-28" r="28" fill="#1f262b"/>'
          '<path d="M -60,-50 L 40,-50 L 70,-100 L 84,-100 L 60,-40 Z" fill="#e2604a"/><rect x="-60" y="-68" width="70" height="18" rx="8" fill="#2a2b30"/>'
          '<path d="M 76,-100 L 70,-140 M 56,-140 L 90,-140" stroke="#c5c8cc" stroke-width="5"/></g>')
    dx_, dy_ = c.p(-60, 0, 1170); k_ = c.k(1170)
    o += (f'<g transform="translate({dx_:.1f},{dy_:.1f}) scale({k_:.4f})"><ellipse cx="0" cy="0" rx="50" ry="6" fill="#1c2a33" opacity=".35"/>'
          '<ellipse cx="0" cy="-16" rx="42" ry="18" fill="#c9915c"/><circle cx="-34" cy="-20" r="14" fill="#d6a06a"/><path d="M -44,-30 L -40,-42 L -32,-32 Z" fill="#b07a48"/>'
          '<path d="M -40,-20 q 4,3 8,0" stroke="#3a2a20" stroke-width="2" fill="none"/><path d="M 40,-12 q 14,-6 10,8" stroke="#c9915c" stroke-width="6" fill="none"/></g>')
    # streetlight (peach) with cone + motes
    lx, lz = 330, 900
    pb_ = c.p(lx, 0, lz); pt_ = c.p(lx, 780, lz); arm = c.p(lx - 120, 770, lz)
    o += f'<rect x="{pb_[0]-3:.1f}" y="{pt_[1]:.1f}" width="6" height="{pb_[1]-pt_[1]:.1f}" fill="#4b5a64"/>'
    o += f'<path d="M {pt_[0]:.1f},{pt_[1]:.1f} Q {(pt_[0]+arm[0])/2:.1f},{pt_[1]-14:.1f} {arm[0]:.1f},{arm[1]:.1f}" stroke="#4b5a64" stroke-width="4" fill="none"/>'
    o += f'<path d="M {arm[0]-16:.1f},{arm[1]:.1f} L {arm[0]+16:.1f},{arm[1]:.1f} L {arm[0]+10:.1f},{arm[1]+7:.1f} L {arm[0]-10:.1f},{arm[1]+7:.1f} Z" fill="#3c4a54"/>'
    o += f'<rect x="{arm[0]-10:.1f}" y="{arm[1]+6:.1f}" width="20" height="3" rx="1.5" fill="#fff1dc"/>'
    gp = c.p(lx - 120, 0, lz)
    cone = f'<path d="M {arm[0]-10:.1f},{arm[1]+8:.1f} L {arm[0]+10:.1f},{arm[1]+8:.1f} L {gp[0]+150:.1f},{gp[1]:.1f} L {gp[0]-150:.1f},{gp[1]:.1f} Z" fill="#ffd2a6" opacity=".12"/>'
    o += blur(cone, 'soft') + glow(arm[0], arm[1] + 8, 60, '#ffe2c0', .7) + glow(gp[0], gp[1] - 6, 130, '#ffc890', .28)
    # pickup truck (front view, headlights on) + Tawan beside it
    tk = c.k(370); tp = c.p(-118, 0, 370)
    o += f'<g transform="translate({tp[0]:.1f},{tp[1]:.1f}) scale({tk:.4f})">{pickup_front("", True)}</g>'
    for hx in (-118 - 70, -118 + 70):
        hp = c.p(hx, 62, 365)
        o += glow(hp[0], hp[1], 26, '#fffaf0', .8)
    t = cast.tawan('early', bag=True, tape=False, phone=True)
    o += c.feet(72, 280) + c.person(t, 72, 280, {'mouth': 'dry', 'lid': .5, 'look': (0, .3), 'brow': (-2, 2)})
    # phone screen light on his face
    fp = c.p(72, 120, 278); o += glow(fp[0] - 12, fp[1], 46, '#bfe3ff', .3)
    # foreground on our pavement (sharp): big glazed water jar + potted plants, drain grate
    jx, jy = c.p(-46, 15, 92); kj = c.k(92) * .45
    o += (f'<g transform="translate({jx:.1f},{jy:.1f}) scale({kj:.4f})"><ellipse cx="6" cy="0" rx="40" ry="6" fill="#1c2a33" opacity=".45" filter="url(#soft2)"/>'
          '<path d="M -26,0 C -46,-20 -44,-58 -20,-66 L 20,-66 C 44,-58 46,-20 26,0 Z" fill="#6b3f2a"/><path d="M -26,0 C -46,-20 -44,-58 -20,-66 L -6,-66 C -24,-52 -28,-20 -14,0 Z" fill="#8a5538"/>'
          '<ellipse cx="0" cy="-66" rx="21" ry="4" fill="#4a2b1d"/><path d="M -30,-40 Q 0,-34 30,-40" stroke="#d9a35a" stroke-width="2" fill="none"/>'
          '<path d="M -20,-48 c 6,-6 12,0 18,-6 c 6,-6 12,0 18,-6" stroke="#d9a35a" stroke-width="1.5" fill="none"/></g>')
    pp = c.p(-8, 15, 76); o += plant(pp[0], pp[1], c.k(80) * .3, pot='#c9875c', kind='monstera', seed=21, leaf='#2f6b5a', leaf2='#3f8f74')
    pp = c.p(42, 15, 84); o += plant(pp[0], pp[1], c.k(84) * .3, pot='#d9d4c8', kind='olive', seed=22, leaf='#2f6b5a', leaf2='#3f8f74')
    o += motes((380, 120, 540, 560), 50, 2, '#ffe9d0', avoid=(230, 330, 360, 620))
    return frame(o, sub, overlay=overlay,
                 tag='05:40', label='Scene 02 · ออกจากบ้านตอนฟ้ายังมืด', vig=.3)

SHOTS = [('S02', 'Scene 02 · ออกจากบ้านตอนฟ้ายังมืด', 'ช็อตเปิดฉาก 05:40', dawn)]
