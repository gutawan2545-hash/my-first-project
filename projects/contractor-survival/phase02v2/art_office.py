# Office · Scene 01 shot 01 — a work corner: Tawan seated at his computer desk (medium shot, front view).
# Contemporary creative studio materials (concrete, chrome, charcoal steel, walnut top) with violet/yellow accents.
# Night city mood (user's pick): interior lit by its lamps and monitor, lit city view through a big window.
# office(False) keeps the earlier daylight version for reference.
from env import *
from deco import *
import props as pr

def skyline(x, y, w, h, dusk, seed=4):
    """city view inside the window (screen-space rect)"""
    r = random.Random(seed)
    if dusk:
        gid, g = grad([(0, '#101638', 1), (.4, '#232a66', 1), (.72, '#4b3f8e', 1), (.9, '#a8628a', 1), (1, '#e9956e', 1)])
    else:
        gid, g = grad([(0, '#7fbde8', 1), (.7, '#cfe9f6', 1), (1, '#eef6f6', 1)])
    o = g + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/>'
    if dusk:
        o += ''.join(f'<circle cx="{x+r.uniform(0,w):.1f}" cy="{y+r.uniform(0,h*.45):.1f}" r="{r.uniform(.4,1):.1f}" fill="#fff" opacity="{r.uniform(.3,.8):.2f}"/>' for _ in range(40))
        o += glow(x + w * .78, y + h * .16, 40, '#fff1d0', .55) + f'<circle cx="{x+w*.78:.1f}" cy="{y+h*.16:.1f}" r="11" fill="#fbecc8"/><circle cx="{x+w*.78-3:.1f}" cy="{y+h*.16-2:.1f}" r="2" fill="#efdcae"/>'
        # landmark tower with a lit crown
        tx = x + w * .3
        o += f'<rect x="{tx-10:.1f}" y="{y+h*.12:.1f}" width="20" height="{h:.1f}" fill="#2c3470"/><rect x="{tx-6:.1f}" y="{y+h*.06:.1f}" width="12" height="{h*.06+1:.1f}" fill="#343d7c"/><rect x="{tx-.6:.1f}" y="{y:.1f}" width="1.2" height="{h*.06:.1f}" fill="#5a63a0"/>'
        o += ''.join(f'<rect x="{tx-5:.1f}" y="{y+h*.07+i*3.2:.1f}" width="10" height="1.4" fill="#ffd98a"/>' for i in range(5))
        o += ''.join(f'<rect x="{tx-8+j*4:.1f}" y="{y+h*.16+i*6:.1f}" width="1.8" height="2.4" fill="#e6eeff" opacity="{r.uniform(.3,1):.2f}"/>' for i in range(int(h*.8/6)) for j in range(5) if r.random() < .5)
    else:
        o += blur(f'<ellipse cx="{x+w*.3}" cy="{y+h*.18}" rx="40" ry="8" fill="#fff" opacity=".8"/><ellipse cx="{x+w*.75}" cy="{y+h*.1}" rx="28" ry="6" fill="#fff" opacity=".7"/>', 'haze')
    far, near = '', ''
    bx = x - 10
    while bx < x + w:   # far towers
        bw = r.uniform(16, 34); bh = r.uniform(.3, .8) * h
        col = r.choice(['#262d63', '#2b3369', '#30386f']) if dusk else '#c9d9e8'
        far += f'<rect x="{bx:.1f}" y="{y+h-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}"/>'
        if dusk:
            for i in range(int(bh / 7)):
                for j in range(int(bw / 6)):
                    if r.random() < .3:
                        far += f'<rect x="{bx+2+j*6:.1f}" y="{y+h-bh+3+i*7:.1f}" width="2.2" height="2.6" fill="{r.choice(['#dfe8ff', '#eef2ff', '#ffe2a8'])}" opacity="{r.uniform(.5,1):.2f}"/>'
        bx += bw + r.uniform(1, 6)
    bx = x - 20
    while bx < x + w:   # near blocks
        bw = r.uniform(26, 50); bh = r.uniform(.12, .38) * h
        col = r.choice(['#1c2250', '#20275a', '#252656']) if dusk else r.choice(['#e8eef2', '#dde5ec', '#f2f2ef'])
        near += f'<rect x="{bx:.1f}" y="{y+h-bh:.1f}" width="{bw:.1f}" height="{bh+2:.1f}" fill="{col}"/>'
        for i in range(int(bh / 9)):
            for j in range(int(bw / 8)):
                if dusk and r.random() < .45:
                    near += f'<rect x="{bx+3+j*8:.1f}" y="{y+h-bh+4+i*9:.1f}" width="3.4" height="4" fill="{r.choice(["#e9f0ff", "#dfe8ff", "#f4f6ff", "#ffe6b8"])}"/>'
                elif not dusk and r.random() < .8:
                    near += f'<rect x="{bx+3+j*8:.1f}" y="{y+h-bh+4+i*9:.1f}" width="4" height="4.5" fill="#a9c6de"/>'
        bx += bw + r.uniform(2, 8)
    o += blur(far, 'dofS') + (glow(x + w / 2, y + h, w * .7, '#ff9f73', .28) if dusk else '') + blur(near, 'dofS')
    if dusk:  # string of warm lights on the building opposite
        pts = ''.join(f'<circle cx="{x+i*9:.1f}" cy="{y+h-20+3*math.sin(i*.6):.1f}" r="1.3" fill="#ffe2a0"/>' for i in range(int(w / 9) + 1))
        o += blur(pts, 'dofS') + glow(x + w / 2, y + h - 18, w * .5, '#ffd9b0', .15)
    return clip(x, y, w, h, o)

OFFICE_SUB = ('สวัสดีครับ ผมชื่อตะวัน\nเรียนจบอินทีเรียมา', "Hi, I'm Tawan.\nI studied interior design.")

def office(dusk=False, sub=OFFICE_SUB, overlay='', ex=None, tag=None):
    c = Cam(hy=312, f=560, h=145)
    X0, X1, Z, CH = -170, 170, 330, 270
    o = ''
    # ---------------- floor: polished concrete + graphic rug under the desk
    o += c.flat(0, X0 - 200, X1 + 200, 20, Z, '#bdb8b1' if not dusk else '#9f9aa0')
    for zz in range(60, Z, 45):
        o += c.line((X0 - 200, 0, zz), (X1 + 200, 0, zz), '#a9a49d' if not dusk else '#8d8890', .6, 'opacity=".6"')
    o += c.flat(.3, -200, 200, 60, 300, '#d9d6cf') + c.flat(.4, -190, 190, 68, 292, '#e6e3dc')
    o += c.poly([(-190, .5, 80), (190, .5, 80), (190, .5, 92), (-190, .5, 92)], VIOLET)
    o += c.poly([(-190, .5, 96), (190, .5, 96), (190, .5, 101), (-190, .5, 101)], LILAC)
    # ---------------- back wall: concrete panels + ceiling strip
    ax, ay = c.p(X0, CH, Z); bx, by = c.p(X1, 0, Z)
    o += concrete(ax, ay, bx - ax, by - ay, '#cfd0d1' if not dusk else '#b9b6bb', 7, step=30)
    o += c.poly([(X0, CH, 120), (X1, CH, 120), (X1, CH, Z), (X0, CH, Z)], '#e9e8e4' if not dusk else '#c8c2c6')
    o += c.line((X0, CH, Z), (X1, CH, Z), '#2a2630', 6, 'opacity=".25" filter="url(#ao)"')
    # black track light along the ceiling
    o += c.poly([(X0, CH - .5, 250), (X1, CH - .5, 250), (X1, CH - .5, 256), (X0, CH - .5, 256)], CHAR)
    for tx_ in (-120, 110):
        p0 = c.p(tx_, CH - 1, 253); kk = c.k(253)
        o += f'<rect x="{p0[0]-3*kk:.1f}" y="{p0[1]:.1f}" width="{6*kk:.1f}" height="{12*kk:.1f}" rx="{2*kk:.1f}" fill="{CHAR}"/>' + glow(p0[0], p0[1] + 14 * kk, 30 * kk, '#fff4dc', .5)
    i_w0 = len(o)
    # ---------------- window with city view (steel frame)
    wx0, wx1, wy0, wy1 = -78, 98, 84, 258
    a, b = c.p(wx0, wy1, Z - .3), c.p(wx1, wy0, Z - .3)
    o += c.rect(wx0 - 5, wy0 - 6, wx1 + 5, wy1 + 4, Z - .2, CHAR)
    o += skyline(a[0], a[1], b[0] - a[0], b[1] - a[1], dusk)
    for xm in (wx0 + (wx1 - wx0) / 3, wx0 + 2 * (wx1 - wx0) / 3):
        o += c.rect(xm - 1.2, wy0, xm + 1.2, wy1, Z - .4, CHAR)
    o += c.rect(wx0, 200, wx1, 202.5, Z - .4, CHAR)
    gl = f'<path d="M {a[0]+20:.1f},{a[1]:.1f} L {a[0]+50:.1f},{a[1]:.1f} L {a[0]+5:.1f},{b[1]:.1f} L {a[0]-25:.1f},{b[1]:.1f} Z" fill="#fff" opacity=".08"/>'
    o += clip(a[0], a[1], b[0] - a[0], b[1] - a[1], gl)
    o += c.box(wx0 - 8, wx1 + 8, wy0 - 9, wy0 - 6, Z - 14, Z, '#bfc2c6' if not dusk else '#3c3f5e', top='#e3e5e8' if not dusk else '#5a5d80')  # stone sill
    o += c.rect(wx0 - 4, wy1 + 4, wx1 + 4, wy1 + 12, Z - 3, '#e6e4de' if not dusk else '#34374f')  # rolled blind
    i_w1 = len(o)
    o_beam = ''
    if not dusk:
        bp = [c.p(wx0, wy1, Z), c.p(wx1, wy1, Z)]
        o_beam = blur(f'<path d="M {bp[0][0]:.1f},{bp[0][1]:.1f} L {bp[1][0]:.1f},{bp[1][1]:.1f} L {bp[1][0]+140:.1f},{bp[1][1]+420:.1f} L {bp[0][0]+40:.1f},{bp[0][1]+480:.1f} Z" fill="#fffaf0" opacity=".13"/>', 'soft')
    # ---------------- left: chrome modular shelf against the wall
    gidc, gc = chrome(True)
    o += gc
    sx0, sx1, sz = -165, -82, Z - 34
    o += c.contact(sx0, sx1, sz, Z, .3)
    for i, yy in enumerate((40, 92, 144, 196)):
        if i in (0, 2):
            o += c.rect(sx0 + 2.5, yy - 50, sx1 - 2.5, yy - 2, Z - 2, [VIOLET, None, '#8f949c'][i])
    for xx in (sx0, sx1 - 2.5):
        o += c.box(xx, xx + 2.5, 0, 230, sz, sz + 2.5, f'url(#{gidc})', top='#e3e5e8', sidec='#9da1a8')
    for yy in (40, 92, 144, 196):
        o += c.box(sx0, sx1, yy - 2, yy, sz, Z - 2, '#9da1a8', top='#c5c8cc')
    rr = random.Random(3)
    for yy in (0, 40, 92, 144, 196):
        x = sx0 + 5
        while x < sx1 - 10:
            k_ = rr.random()
            if k_ < .55:
                for j in range(rr.randint(3, 6)):
                    if x > sx1 - 8: break
                    w_ = rr.uniform(2.5, 5); h_ = rr.uniform(24, 34)
                    o += c.rect(x, yy, x + w_, yy + h_, sz + 10, rr.choice([VIOLET, CHAR, '#f4f3ef', LILAC, SILVER, '#f4f3ef', CHAR, YELLOW if rr.random() < .3 else SILVER]))
                    x += w_ + .4
                x += 4
            elif k_ < .8:
                w_ = rr.uniform(16, 24)
                o += c.box(x, x + w_, yy, yy + rr.uniform(12, 18), sz + 6, sz + 28, rr.choice(['#f4f3ef', '#e3e4e6', '#c9ccd1']))
                x += w_ + 3
            else:
                if yy > 0:
                    mp = c.p(x + 12, yy, sz + 16); o += arch_model(mp[0], mp[1], c.k(sz + 16) * .3, False)
                x += 26
    # ---------------- right: steel mood board + poster
    o += c.rect(102, 110, 168, 232, Z - .5, '#a7abb1') + c.rect(104, 112, 166, 230, Z - .6, '#dfe1e4')
    sw = [VIOLET, '#f4f3ef', YELLOW, '#6b4a35', LILAC, CHAR, '#c5c8cc', BUTTER, '#3f8a5a']
    for i, col in enumerate(sw):
        x = 108 + (i % 3) * 19; y = 222 - (i // 3) * 33
        o += c.rect(x + 1, y - 26, x + 16, y - 1, Z - .7, '#000', 'opacity=".15"') + c.rect(x, y - 25, x + 15, y, Z - .8, col)
        p_ = c.p(x + 7.5, y - 1, Z - .9); o += f'<circle cx="{p_[0]:.1f}" cy="{p_[1]+1.5:.1f}" r="1.2" fill="{YELLOW if i % 2 else VIOLET}"/>'
    pa, pb = c.p(118, 104, Z - .7), c.p(160, 40, Z - .7)
    o += poster(pa[0], pa[1], pb[0] - pa[0], pb[1] - pa[1], 1)
    # ---------------- pendant above the desk
    pa_ = c.p(-58, CH, 205)
    # office linear LED pendant over the desk (charcoal body, light strip underneath)
    ly0 = CH - 34
    for xx in (-70, 70):
        o += c.line((xx, CH, 205), (xx, ly0 + 3, 205), '#3a3c42', .5)
    o += c.box(-90, 90, ly0, ly0 + 3, 201, 209, CHAR, top='#3a3c42')
    o += c.flat(ly0 - .1, -87, 87, 202, 208, '#f7f8fb')
    pt = c.p(0, ly0, 205)
    # recessed linear ceiling lights further back (office grid)
    for zz in (270, 310):
        o += c.poly([(-120, CH - .3, zz), (120, CH - .3, zz), (120, CH - .3, zz + 6), (-120, CH - .3, zz + 6)], '#f2f5fb')
    i_c0 = len(o)
    # ---------------- chair back, Tawan seated, desk
    o += c.rect(-27, 50, 27, 116, 229, CHAR, rx=10)
    o += c.rect(-24, 54, 24, 112, 228.8, '#3b3e46', rx=9)
    for i in range(9):
        o += c.line((-22, 58 + i * 6.2, 228.7), (22, 58 + i * 6.2, 228.7), '#4a4d55', .6)
    o += c.rect(-27, 110, 27, 116, 228.6, VIOLET, rx=3)
    t = cast.tawan('early', bag=False, tape=False, phone=False)
    o += c.person(t, 0, 218, ex or {'mouth': 'smile', 'look': (0, .3), 'brow': (-1.5, -1.5), 'blush': True}, y=-40)
    i_c1 = len(o)
    # desk: walnut top on a charcoal steel body, front panel facing us
    tx0, tx1, tz0, tz1, th = -150, 150, 118, 192, 74
    o += c.contact(tx0, tx1, tz0, tz1, .35) + c.box(tx0 + 4, tx1 - 4, 0, th - 3, tz0 + 2, tz1, '#e9e8e4')
    o += c.rect(tx0 + 4, 4, -40, th - 5, tz0 + 1.9, '#34363c')
    for j in range(3):
        y0 = 6 + j * 21
        o += c.rect(tx0 + 7, y0, -43, y0 + 19, tz0 + 1.8, '#3a3c43') + c.rect(-120, y0 + 14, -76, y0 + 16, tz0 + 1.7, '#c5c8cc')
    o += c.rect(-38, 4, tx1 - 6, th - 5, tz0 + 1.9, '#6e4a33')
    fa, fb = c.p(-38, th - 5, tz0 + 1.8), c.p(tx1 - 6, 4, tz0 + 1.8)
    o += clip(fa[0], fa[1], fb[0] - fa[0], fb[1] - fa[1], wood_grain(fa[0], fa[1], fb[0] - fa[0], fb[1] - fa[1], '#6e4a33', 11, 14, True, .35))
    o += c.rect(-38, th - 9, tx1 - 6, th - 7.5, tz0 + 1.6, VIOLET) + c.rect(-38, 4, tx1 - 6, 7, tz0 + 1.6, '#c5c8cc')
    for xx in (36, 110):
        o += c.rect(xx, 7, xx + .8, th - 9, tz0 + 1.6, '#4a3122')
    for j in range(7):
        xx = -30 + j * 25
        pass_ = 0
    o += c.box(tx0, tx1, th - 3, th, tz0, tz1, '#5d3d2a', top='#7a5238')
    tp = [c.p(tx0, th, tz0), c.p(tx1, th, tz0), c.p(tx1, th, tz1), c.p(tx0, th, tz1)]
    cid = uid('tt')
    o += f'<clipPath id="{cid}"><path d="{P(tp)}"/></clipPath><g clip-path="url(#{cid})">' + wood_grain(-20, tp[3][1], 600, tp[0][1] - tp[3][1], '#7a5238', 3, 9, False, .4) + '</g>'
    o += c.rect(tx0, th - 3, tx1, th - 2.3, tz0 - .1, '#c5c8cc')  # chrome edge strip

    def lay(x0, x1, z0, z1, col, h=.6, top=None):
        return c.flat(th + .1, x0 - 1, x1 + 2, z0, z1 + 2, '#2a1a10', 'opacity=".3" filter="url(#soft2)"') + c.box(x0, x1, th, th + h, z0, z1, col, top=top)
    # monitor on a chrome stand (back facing us), right of Tawan
    o += lay(58, 72, 188, 198, '#c5c8cc', 1.5)
    o += c.box(63, 67, th, th + 26, 192, 195, f'url(#{gidc})', top='#e3e5e8', sidec='#9da1a8')
    o += c.box(40, 108, th + 20, th + 60, 184, 188, '#b4b8be', top='#d5d8dc')
    o += c.rect(68, th + 36, 80, th + 44, 183.9, '#d5d8dc', rx=2)
    gp = c.p(40, th + 40, 186)
    o += glow(gp[0], gp[1], 40, '#cfe4ff' if dusk else '#ffffff', .35)
    # keyboard, mouse, sketchbook, swatches, mug, phone, tape measure
    o += lay(-28, 28, 150, 166, '#e9eaec', 1.2, '#f4f5f6')
    for i in range(4):
        o += c.line((-25, th + 1.3, 153 + i * 3.4), (25, th + 1.3, 153 + i * 3.4), '#c9ccd1', .6)
    o += lay(38, 46, 152, 162, '#e9eaec', 2)
    o += lay(-120, -62, 140, 185, '#f6f5f1', .8)
    q = [c.p(-115, th + .9, 146), c.p(-68, th + .9, 146), c.p(-68, th + .9, 180), c.p(-115, th + .9, 180)]
    o += f'<path d="{P(q)}" fill="none" stroke="#4b5ea8" stroke-width=".8"/>'
    m1, m2 = c.p(-92, th + .9, 146), c.p(-92, th + .9, 180)
    o += f'<path d="M {m1[0]:.1f},{m1[1]:.1f} L {m2[0]:.1f},{m2[1]:.1f}" stroke="#4b5ea8" stroke-width=".7"/>'
    for i, col in enumerate([VIOLET, YELLOW, LILAC, CHAR, '#f4f3ef']):
        o += lay(-36 + i * 6, -29 + i * 6, 136 + (i % 2) * 3, 148 + (i % 2) * 3, col, .5)
    o += lay(18, 27, 128, 137, VIOLET, 10) + c.rect(18, th + 7, 27, th + 9, 127.9, '#f4f3ef')
    o += lay(110, 132, 140, 152, '#1f2126', .8)
    tm = c.p(-26, th, 128); o += pr.tape_measure(tm[0], tm[1], c.k(126) * .8, 0)
    lx, ly = c.p(-88, th, 182)
    o += task_lamp(lx, ly, c.k(182) * .8, VIOLET)
    pm = c.p(128, th, 190); o += arch_model(pm[0], pm[1] + 22 * c.k(190) * .4, c.k(190) * .4, True)
    # office cues: stacked document trays (left back) + desk name plate (front)
    for j in range(3):
        o += c.box(-104, -72, th + j * 6, th + j * 6 + 1.2, 172, 196, '#9da1a8', top='#c5c8cc') + c.box(-102, -74, th + j * 6 + 1.2, th + j * 6 + 2.4, 175, 193, '#f4f3ef')
    o += c.box(-2, 22, th, th + 5, 124, 126, CHAR, top='#3a3c42')
    np_a, np_b = c.p(-2, th + 5, 123.9), c.p(22, th, 123.9)
    o += T((np_a[0] + np_b[0]) / 2, np_a[1] + (np_b[1] - np_a[1]) * .62, 'TAWAN · INTERIOR DESIGNER', (np_b[1] - np_a[1]) * .34, '#e9e7e2', 600, 'middle', EN)
    # ---------------- foreground props on the near desk edge (sharp)
    pp = c.p(52, th, 132); o += c.flat(th + .1, 34, 60, 122, 138, '#2a1a10', 'opacity=".3" filter="url(#soft2)"') + plant_pot(pp[0], pp[1], c.k(128) * .28, '#e9e7e2', 'monstera', 8)
    for i, (col, hh) in enumerate([(CHAR, 4), (VIOLET, 3.5), ('#f4f3ef', 5), (LILAC, 3), ('#c5c8cc', 4)]):
        y0 = th + sum(h_ for _, h_ in [(CHAR, 4), (VIOLET, 3.5), ('#f4f3ef', 5), (LILAC, 3), ('#c5c8cc', 4)][:i])
        o += c.box(-64 + i * 1, -40 + i * 1, y0, y0 + hh, 120, 138, col, top=shade(col, .15))
    # ---------------- light
    o += o_beam
    if dusk:
        # night: interior lit only by its lamps -> tint the interior groups (never the window view), then add the light back
        fid, fidc = uid('nt'), uid('ntc')
        flt = (f'<filter id="{fid}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".38 0 0 0 0  0 .43 0 0 .01  0 0 .55 0 .03  0 0 0 1 0"/></filter>'
               f'<filter id="{fidc}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".66 0 0 0 0  0 .66 0 0 .01  0 0 .8 0 .035  0 0 0 1 0"/></filter>')
        g_ = lambda t, f=fid: f'<g filter="url(#{f})">{t}</g>'
        o = flt + g_(o[:i_w0]) + o[i_w0:i_w1] + g_(o[i_w1:i_c0]) + g_(o[i_c0:i_c1], fidc) + g_(o[i_c1:])
        # warm pools: pendant cone, desk lamp, warm LED strips under the shelves; cool monitor spill on Tawan
        a0, a1_ = c.p(-87, ly0, 205), c.p(87, ly0, 205)
        cone = f'<path d="M {a0[0]:.1f},{a0[1]:.1f} L {a1_[0]:.1f},{a1_[1]:.1f} L {a1_[0]+60:.1f},{a1_[1]+300:.1f} L {a0[0]-60:.1f},{a0[1]+300:.1f} Z" fill="#f4f1ea" opacity=".05"/>'
        o += blur(cone, 'soft') + blur(f'<path d="M {a0[0]:.1f},{a0[1]+1:.1f} L {a1_[0]:.1f},{a1_[1]+1:.1f}" stroke="#ffffff" stroke-width="3"/>', 'soft2')
        o += glow(pt[0], pt[1] + 330, 170, '#f6efe4', .16)
        for zz in (270, 310):
            q0 = c.p(0, CH, zz + 3); o += glow(q0[0], q0[1], 140, '#eef3ff', .18)
        lh = (lx + 27 * c.k(182) * .8, ly - 31 * c.k(182) * .8)
        o += glow(lh[0], lh[1], 40, '#fff4e4', .6) + glow(lh[0] + 30, ly + 30, 150, '#ffe0bc', .3)
        for yy in (40, 92, 144, 196):
            a1, b1 = c.p(-163, yy - 2.5, Z - 6), c.p(-84, yy - 2.5, Z - 6)
            o += f'<path d="M {a1[0]:.1f},{a1[1]:.1f} L {b1[0]:.1f},{b1[1]:.1f}" stroke="#f3f5ff" stroke-width="1.2"/>' + glow((a1[0] + b1[0]) / 2, a1[1] + 14, 60, '#e9eeff', .16)
        fp = c.p(0, 80, 218)
        o += glow(fp[0] + 30, fp[1] - 10, 80, '#a9c6ff', .12) + glow(gp[0] - 6, gp[1], 40, '#bcd6ff', .35)
        wa, wb = c.p(wx0, wy1, Z), c.p(wx1, wy0, Z)
        o += glow((wa[0] + wb[0]) / 2, wb[1], 200, '#9fb8ff', .10)
    o += motes((60, 120, 480, 560), 70, 5, '#fff8ea', avoid=(200, 260, 340, 440)) if not dusk else motes((40, 160, 320, 600), 50, 5, '#f4f2ee', avoid=(200, 260, 340, 440))
    return frame(o, sub, tag=tag, overlay=overlay, label='ออฟฟิศ · มุมโต๊ะทำงาน', vig=.2 if not dusk else .32)

def office_day(): return office(False)
def office_dusk(): return office(True)

SHOTS = [('O', 'ออฟฟิศ · มุมโต๊ะคอม กลางคืน ไฟเมือง', 'Scene 01 ช็อต 01', office_dusk)]
