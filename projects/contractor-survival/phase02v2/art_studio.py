# Sample A: modern interior design studio, morning (Scene 01 · shot 01)
from env import *

PAL = dict(wall='#efe6d8', wall_l='#e2d8c9', wall_r='#f6efe3', ceil='#f4efe7', floor='#d6ad80', floor_ln='#c39a6c',
           oak='#cf9f6e', oak_d='#b5844f', sage='#9db89a', terra='#d9774f', blue='#8fb3cf', navy='#2f4a6b', steel='#2d3034',
           linen='#e8dcc8', sky='#bfe1f3')

def studio():
    c = Cam(hy=318, f=480, h=160)
    X0, X1, D, CH = -270, 270, 560, 285
    o = ''
    # ---------------- shell
    o += c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], PAL['ceil'])
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], PAL['wall_l'])
    o += c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], PAL['wall_r'])
    o += c.rect(X0, 0, X1, CH, D, PAL['wall'])
    o += c.poly([(X0, 0, 60), (X1, 0, 60), (X1, 0, D), (X0, 0, D)], PAL['floor'])
    # oak planks running into the room + staggered butt joints
    for i in range(-14, 15):
        x = i * 19
        o += c.line((x, 0, 60), (x, 0, D), PAL['floor_ln'], .9, 'opacity=".8"')
    r = random.Random(4)
    for i in range(-14, 14):
        for z in range(70, D, 120):
            zz = z + r.randint(0, 110)
            o += c.line((i * 19, 0, zz), (i * 19 + 19, 0, zz), PAL['floor_ln'], .7, 'opacity=".7"')
    # ceiling: oak slat raft over the table + linear lights
    for i in range(16):
        x = -200 + i * 14
        o += c.poly([(x, CH - 18, 240), (x + 8, CH - 18, 240), (x + 8, CH - 18, 470), (x, CH - 18, 470)], PAL['oak'])
        o += c.poly([(x, CH - 18, 240), (x + 8, CH - 18, 240), (x + 8, CH, 240), (x, CH, 240)], PAL['oak_d'])
    for x in (-230, 230):
        o += c.poly([(x - 4, CH - .5, 80), (x + 4, CH - .5, 80), (x + 4, CH - .5, D - 20), (x - 4, CH - .5, D - 20)], '#fffdf8')
    # AO in the room corners
    for a, b in [((X0, 0, 60), (X0, 0, D)), ((X1, 0, 60), (X1, 0, D)), ((X0, 0, D), (X1, 0, D)), ((X0, CH, D), (X1, CH, D)),
                 ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D)), ((X0, CH, 1), (X0, CH, D)), ((X1, CH, 1), (X1, CH, D))]:
        o += c.line(a, b, '#7a6455', 7, 'opacity=".22" filter="url(#ao)"')
    # skirting
    o += c.rect(X0, 0, X1, 8, D - .5, '#e6dccd')
    o += c.side(X1 - .5, 0, 8, 60, D, '#ebe2d4')

    # ---------------- left wall: floor-to-ceiling steel window, garden outside
    wz0, wz1, wy0, wy1 = 120, 520, 15, 262
    gl = [(X0 + .5, wy0, wz0), (X0 + .5, wy1, wz0), (X0 + .5, wy1, wz1), (X0 + .5, wy0, wz1)]
    sp = [c.p(*q) for q in gl]
    cid = uid('win')
    view = (f'<clipPath id="{cid}"><path d="{P(sp)}"/></clipPath><g clip-path="url(#{cid})">')
    gid, g = grad([(0, '#9fd3ef', 1), (.6, '#d7eef6', 1), (1, '#eef6f0', 1)])
    view += g + f'<rect x="-10" y="0" width="200" height="620" fill="url(#{gid})"/>'
    view += blur('<ellipse cx="40" cy="120" rx="60" ry="14" fill="#fff" opacity=".8"/><ellipse cx="120" cy="60" rx="40" ry="9" fill="#fff" opacity=".7"/>', 'haze')
    trees = ''
    rr = random.Random(9)
    for i in range(26):
        tx = rr.uniform(-10, 170); ty = rr.uniform(220, 470); tr = rr.uniform(26, 54)
        trees += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="{tr:.0f}" fill="{rr.choice(["#6fa86c", "#86ba78", "#5b9460", "#9cc884"])}"/>'
    trees += '<rect x="0" y="460" width="200" height="200" fill="#7cae6e"/><path d="M 0,470 L 200,452 L 200,476 L 0,500 Z" fill="#e9e1d2"/>'
    view += blur(trees, 'dof') + '</g>'
    o += view
    # mullions & transom
    for z in range(wz0, wz1 + 1, 80):
        o += c.side(X0 + 1, wy0, wy1, z - 2, z + 2, PAL['steel'])
    for y in (wy0, 200, wy1):
        o += c.poly([(X0 + 1, y - 1.5, wz0), (X0 + 1, y + 1.5, wz0), (X0 + 1, y + 1.5, wz1), (X0 + 1, y - 1.5, wz1)], PAL['steel'])
    # sheer curtain bunched at the front of the window
    for i, z in enumerate(range(100, 138, 6)):
        o += c.side(X0 + 6 + i, 10, 268, z, z + 5, '#fbf8f2' if i % 2 else '#efe9df', 'opacity=".92"')
    o += c.line((X0 + 4, 272, 90), (X0 + 4, 272, wz1), '#b8a99a', 2)

    # ---------------- sunlight: patch on the floor + beam
    win = [(X0, wy1, 200), (X0, wy1, 440), (X0, wy0 + 30, 440), (X0, wy0 + 30, 200)]
    patch, beam, fl = sun_through(c, win, (1.0, -0.75, 0.35), col='#fff2dc', beam_op=.34, patch_op=.75)
    o += patch

    # ---------------- back wall: material wall + slatted panel + drawing
    bw = D - .5
    o += c.rect(-235, 95, 15, 225, bw, '#d9c7aa')  # cork/linen board
    o += c.rect(-232, 98, 12, 222, bw - .2, PAL['linen'])
    sw = [('#cf9f6e', 'wood'), ('#f3efe8', 'lam'), ('#9db89a', 'paint'), ('#d9774f', 'tile'), ('#8fb3cf', 'fabric'), ('#e9e2d6', 'stone'),
          ('#7a5a43', 'wood'), ('#2f4a6b', 'fabric'), ('#c9b79c', 'lam'), ('#e7c7b4', 'paint'), ('#b9c8b0', 'tile'), ('#efe6d8', 'stone')]
    for i, (col, kind) in enumerate(sw):
        x = -222 + (i % 6) * 38; y = 205 - (i // 6) * 55
        h_ = 40 if kind != 'tile' else 32
        o += c.rect(x + 1.5, y - h_ - 1.5, x + 29, y - 1.5, bw - .5, '#5a4636', 'opacity=".18"')
        o += c.rect(x, y - h_, x + 28, y, bw - .6, col)
        ax, ay = c.p(x, y, bw); bx, by = c.p(x + 28, y - h_, bw)
        if kind == 'wood': o += clip(ax, ay, bx - ax, by - ay, wood_grain(ax, ay, bx - ax, by - ay, col, i, 4))
        if kind == 'stone': o += marble(ax, ay, bx - ax, by - ay, col, '#b8aa9c', i)
        if kind == 'fabric': o += fabric(ax, ay, bx - ax, by - ay, col, .35)
        if kind == 'tile':
            o += f'<path d="M {(ax+bx)/2:.1f},{ay:.1f} L {(ax+bx)/2:.1f},{by:.1f} M {ax:.1f},{(ay+by)/2:.1f} L {bx:.1f},{(ay+by)/2:.1f}" stroke="#fff" stroke-width=".8"/>'
        o += f'<circle cx="{(ax+bx)/2:.1f}" cy="{ay+2:.1f}" r="1.3" fill="#c0443c"/>'
    # mood photos + sketch on the board
    o += c.rect(-60, 160, -10, 200, bw - .6, '#f8f5ef') + c.rect(-57, 168, -13, 197, bw - .7, '#a9c9d6') + c.rect(-57, 168, -13, 180, bw - .8, '#cfb08c')
    o += c.rect(-60, 110, -10, 150, bw - .6, '#fbfaf6')
    ax, ay = c.p(-57, 147, bw); bx, by = c.p(-13, 113, bw)
    o += f'<path d="M {ax+3:.1f},{by-4:.1f} L {ax+3:.1f},{ay+6:.1f} L {bx-6:.1f},{ay+6:.1f} M {ax+3:.1f},{(ay+by)/2:.1f} L {bx-14:.1f},{(ay+by)/2:.1f}" stroke="#4c6a8c" stroke-width=".8" fill="none"/>'
    # vertical oak slat panel with framed elevation drawing
    for i in range(16):
        x = 40 + i * 13
        o += c.rect(x, 0, x + 9, CH - 25, bw - 1, PAL['oak'] if i % 2 else shade(PAL['oak'], -.06))
        o += c.rect(x + 9, 0, x + 13, CH - 25, bw - .5, '#8b6544')
    o += c.rect(95, 120, 215, 205, bw - 2, PAL['steel']) + c.rect(99, 124, 211, 201, bw - 2.1, '#fbfaf6')
    ax, ay = c.p(105, 195, bw - 2); bx, by = c.p(205, 130, bw - 2)
    el = f'<g stroke="#3d5d84" stroke-width=".7" fill="none"><rect x="{ax:.1f}" y="{ay+10:.1f}" width="{bx-ax:.1f}" height="{by-ay-10:.1f}"/>'
    for j in range(1, 5):
        xx = ax + (bx - ax) * j / 5; el += f'<path d="M {xx:.1f},{ay+10:.1f} L {xx:.1f},{by:.1f}"/>'
    el += f'<path d="M {ax:.1f},{ay+(by-ay)*.55:.1f} L {bx:.1f},{ay+(by-ay)*.55:.1f}"/></g>'
    o += el + T((ax + bx) / 2, ay + 7, 'ELEVATION A · 1:20', 3.2, '#3d5d84', 600, 'middle', EN)
    # low credenza along the back wall: oak + white flat-file drawers, stone top
    cz0, cz1 = D - 45, D - 2
    o += c.contact(-235, 20, cz0, cz1, .3)
    o += c.box(-235, 20, 8, 72, cz0, cz1, '#f1ece3')
    for j in range(4):
        o += c.rect(-235 + j * 63.75 + 1, 12, -235 + (j + 1) * 63.75 - 1, 68, cz0 - .1, '#f5f1ea' if j % 2 else '#efe9df')
        o += c.rect(-235 + j * 63.75 + 20, 60, -235 + j * 63.75 + 44, 62, cz0 - .2, '#b48a5e')
    o += c.box(-238, 23, 72, 76, cz0 - 3, cz1, '#e8dfd2', top='#f3ede4')
    # objects on the credenza: binders, white massing model, vase with branches
    for j, col in enumerate(['#2f4a6b', '#d9774f', '#9db89a', '#efe6d8', '#cf9f6e']):
        o += c.box(-225 + j * 9, -218 + j * 9, 76, 108 - (j % 2) * 4, cz0 + 10, cz1 - 8, col)
    o += c.box(-150, -110, 76, 96, cz0 + 8, cz1 - 10, '#fbfbf8') + c.box(-140, -122, 96, 120, cz0 + 12, cz1 - 14, '#f4f3ef')
    vx, vy = c.p(-40, 76, cz0 + 20)
    o += f'<path d="M {vx-6:.1f},{vy:.1f} C {vx-10:.1f},{vy-18:.1f} {vx+10:.1f},{vy-18:.1f} {vx+6:.1f},{vy:.1f} Z" fill="#d9774f"/>'
    o += ''.join(f'<path d="M {vx:.1f},{vy-14:.1f} Q {vx+dx*.6:.1f},{vy-40:.1f} {vx+dx:.1f},{vy-60+abs(dx)*.4:.1f}" stroke="#6b5040" stroke-width=".8" fill="none"/><circle cx="{vx+dx:.1f}" cy="{vy-60+abs(dx)*.4:.1f}" r="2" fill="#9db89a"/>' for dx in (-14, -6, 4, 12))

    # ---------------- right wall: full-height oak shelving with samples & books (seen on its room-facing side)
    sx = X1 - 42
    o += c.side(X1 - .5, 0, CH, 150, 540, '#e8dccb')  # wall behind shelves (slightly shaded)
    for y in range(0, CH - 10, 46):
        o += c.flat(y + 3, sx, X1, 150, 540, shade(PAL['oak'], .12) if y + 3 < c.h else shade(PAL['oak'], -.25))
        o += c.poly([(sx, y, 150), (sx, y + 3, 150), (sx, y + 3, 540), (sx, y, 540)], PAL['oak_d'])
    for z in range(150, 541, 78):
        o += c.side(sx, 0, CH - 10, z, z + 3, PAL['oak_d'])
        o += c.poly([(sx, 0, z), (sx, CH - 10, z), (X1, CH - 10, z), (X1, 0, z)], shade(PAL['oak'], -.05)) if z == 150 else ''
    rr = random.Random(5)
    cols = ['#2f4a6b', '#d9774f', '#9db89a', '#efe6d8', '#cf9f6e', '#8fb3cf', '#f6f1e8', '#b85d45', '#5f7f63']
    for y in range(3, CH - 50, 46):
        z = 156
        while z < 532:
            kind = rr.random()
            if kind < .55:   # row of books / binders
                for b_ in range(rr.randint(4, 9)):
                    if z > 530: break
                    th = rr.uniform(3, 6); hh = rr.uniform(26, 38)
                    o += c.side(sx + 2, y, y + hh, z, z + th, rr.choice(cols))
                    z += th + .4
                z += rr.uniform(6, 14)
            elif kind < .75:  # sample box
                hh = rr.uniform(14, 22); dz = rr.uniform(22, 34)
                o += c.side(sx + 3, y, y + hh, z, z + dz, rr.choice(['#f3efe8', '#e9dcc6', '#d8c4a6']))
                o += c.side(sx + 2.9, y + hh * .35, y + hh * .65, z + 4, z + dz * .5, rr.choice(cols))
                z += dz + 4
            elif kind < .87:  # small plant / vase
                px_, py_ = c.p(sx + 20, y, z + 12)
                o += plant(px_, py_, c.k(z + 12) * .5, kind='olive' if rr.random() < .5 else 'monstera', seed=int(z), pot='#e9e2d6')
                z += 30
            else:
                z += rr.uniform(14, 30)

    # ---------------- rug + work table + chairs
    o += c.flat(.3, -240, 160, 120, 470, '#e9dfcf')
    o += c.flat(.4, -232, 152, 126, 462, '#efe6d6')
    o += c.poly([(-232, .5, 150), (152, .5, 150), (152, .5, 156), (-232, .5, 156)], PAL['terra'], 'opacity=".55"')
    o += c.poly([(-232, .5, 440), (152, .5, 440), (152, .5, 446), (-232, .5, 446)], PAL['terra'], 'opacity=".55"')
    tz0, tz1, tx0, tx1, th = 150, 240, -200, 70, 75
    # Tawan standing behind the work table, then the table
    t = cast.tawan('early', bag=False, tape=False, phone=False)
    o += c.feet(-55, 258)
    o += c.person(t, -55, 258, {'mouth': 'smile', 'look': (.4, .8), 'brow': (-2, -1.5), 'blush': True})
    o += c.contact(tx0, tx1, tz0, tz1, .12, 14, blur='soft')
    # under the table: rolling drawer pedestal (white + oak pull) and a woven basket of rolled plans
    o += c.contact(5, 55, 175, 228, .3) + c.box(5, 55, 2, 58, 175, 228, '#f4f0e8')
    for j in range(3):
        o += c.rect(8, 4 + j * 18, 52, 19 + j * 18, 174.9, '#f8f5ef') + c.rect(22, 15 + j * 18, 38, 16.5 + j * 18, 174.8, '#b48a5e')
    o += c.contact(-170, -130, 170, 205, .3) + c.box(-170, -130, 0, 36, 172, 205, '#c9a36f')
    for j in range(6):
        o += c.rect(-170, 3 + j * 6, -130, 5 + j * 6, 171.9, '#b38b58')
    for i, col in enumerate(['#f4f1ea', '#e6eef6', '#efe6d8', '#f4f1ea']):
        o += c.rect(-166 + i * 9, 30, -160 + i * 9, 70 + (i % 2) * 8, 180 + i, col, rx=2)
    for lx in (tx0 + 6, tx1 - 9):
        for lz in (tz0 + 6, tz1 - 9):
            o += c.box(lx, lx + 3, 0, th - 14, lz, lz + 3, PAL['steel'])
    # oak top with a slim drawer apron (white) under it
    o += c.box(tx0 + 4, tx1 - 4, th - 14, th - 4, tz0 + 3, tz1 - 3, '#f1ece3')
    for j in range(3):
        x0 = tx0 + 8 + j * 87
        o += c.rect(x0, th - 12, x0 + 83, th - 5, tz0 + 2.9, '#f6f2ea') + c.rect(x0 + 34, th - 9, x0 + 50, th - 7.6, tz0 + 2.8, '#b48a5e')
    o += c.box(tx0, tx1, th - 4, th, tz0, tz1, PAL['oak_d'], top=shade(PAL['oak'], .12))
    tp = [c.p(tx0, th, tz0), c.p(tx1, th, tz0), c.p(tx1, th, tz1), c.p(tx0, th, tz1)]
    cid = uid('tt')
    o += f'<clipPath id="{cid}"><path d="{P(tp)}"/></clipPath><g clip-path="url(#{cid})">' + wood_grain(-20, tp[3][1], 600, tp[0][1] - tp[3][1], PAL['oak'], 7, 10, False, .5) + '</g>'
    # objects on the table top (world coords on y = th)
    def lay(x0, x1, z0, z1, col, h=.6):
        return c.flat(th + .1, x0 - 1, x1 + 2, z0, z1 + 2, '#6b4a30', 'opacity=".25" filter="url(#soft2)"') + c.box(x0, x1, th, th + h, z0, z1, col)
    # A3 drawing sheet with a plan on it
    o += lay(-185, -105, tz0 + 12, tz0 + 70, '#fbfaf6', .3)
    q = [c.p(-178, th + .4, tz0 + 18), c.p(-112, th + .4, tz0 + 18), c.p(-112, th + .4, tz0 + 64), c.p(-178, th + .4, tz0 + 64)]
    o += f'<path d="{P(q)}" fill="none" stroke="#3d5d84" stroke-width=".9"/>'
    m1, m2 = c.p(-150, th + .4, tz0 + 18), c.p(-150, th + .4, tz0 + 64); m3, m4 = c.p(-178, th + .4, tz0 + 40), c.p(-150, th + .4, tz0 + 40)
    o += f'<path d="M {m1[0]:.1f},{m1[1]:.1f} L {m2[0]:.1f},{m2[1]:.1f} M {m3[0]:.1f},{m3[1]:.1f} L {m4[0]:.1f},{m4[1]:.1f}" stroke="#3d5d84" stroke-width=".7"/>'
    # laminate / stone / fabric chips fanned out
    for i, col in enumerate(['#f3efe8', '#cf9f6e', '#9db89a', '#d9774f', '#e9e2d6', '#8fb3cf', '#7a5a43']):
        o += lay(-95 + i * 13, -82 + i * 13, tz0 + 14 + (i % 2) * 8, tz0 + 34 + (i % 2) * 8, col, .5)
    # laptop (screen facing Tawan, we see its back) + mug + pencil cup + scale ruler
    o += lay(-10, 34, tz1 - 40, tz1 - 14, '#c9cdd4', 1.2)
    o += c.rect(-10, th + 1, 34, th + 26, tz1 - 40, '#b9bec6') + c.rect(8, th + 12, 16, th + 16, tz1 - 40.1, '#e6e9ee')
    o += lay(40, 49, tz0 + 18, tz0 + 26, '#f6f1e8', 9) + c.rect(40, th + 3, 49, th + 6, tz0 + 17.9, PAL['terra'])
    o += lay(-30, -22, tz1 - 30, tz1 - 22, '#2f4a6b', 10)
    for i, col in enumerate(['#d9774f', '#3d5d84', '#5f7f63']):
        a_, b_ = c.p(-27 + i * 2.5, th + 10, tz1 - 26), c.p(-29 + i * 3, th + 17, tz1 - 26)
        o += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}" stroke="{col}" stroke-width="1.4"/>'
    o += lay(-60, 10, tz0 + 6, tz0 + 9, '#e8e4dc', .6)
    # rolled drawings
    for i in range(3):
        o += c.box(48 + i * 5, 52 + i * 5, th, th + 4, tz1 - 70, tz1 - 8, ['#f4f1ea', '#e6eef6', '#efe6d8'][i])
    # pendant lamps over the table (light sources -> glow, warm pool)
    for px in (-165, 35):
        tx, ty = c.p(px, CH - 18, 205); bx_, by_ = c.p(px, 178, 205)
        o += f'<path d="M {tx:.1f},{ty:.1f} L {bx_:.1f},{by_:.1f}" stroke="#3a3a3a" stroke-width=".8"/>'
        kk = c.k(205)
        o += f'<path d="M {bx_-16*kk:.1f},{by_+12*kk:.1f} C {bx_-16*kk:.1f},{by_-4*kk:.1f} {bx_+16*kk:.1f},{by_-4*kk:.1f} {bx_+16*kk:.1f},{by_+12*kk:.1f} Z" fill="{PAL["sage"]}"/>'
        o += f'<path d="M {bx_-16*kk:.1f},{by_+12*kk:.1f} C {bx_-12*kk:.1f},{by_+2*kk:.1f} {bx_-4*kk:.1f},{by_-2*kk:.1f} {bx_:.1f},{by_-2*kk:.1f} L {bx_:.1f},{by_+12*kk:.1f} Z" fill="{shade(PAL["sage"], .2)}"/>'
        o += f'<ellipse cx="{bx_:.1f}" cy="{by_+12*kk:.1f}" rx="{14*kk:.1f}" ry="{2.6*kk:.1f}" fill="#fff8ea"/>' + glow(bx_, by_ + 14 * kk, 70, '#fff3dc', .45)
    o += beam
    # foreground: designer chair seen from behind (blurred) + side desk corner with swatch fan
    fg = ''
    cx_, k_ = 450, c.k(105)
    top = 800
    fg += f'<path d="M {cx_-110:.0f},{top+30:.0f} C {cx_-110:.0f},{top-6:.0f} {cx_+110:.0f},{top-6:.0f} {cx_+110:.0f},{top+30:.0f} L {cx_+100:.0f},1000 L {cx_-100:.0f},1000 Z" fill="#6f9273"/>'
    fg += f'<path d="M {cx_-110:.0f},{top+30:.0f} C {cx_-110:.0f},{top+4:.0f} {cx_-60:.0f},{top-4:.0f} {cx_:.0f},{top-4:.0f} L {cx_-10:.0f},1000 L {cx_-100:.0f},1000 Z" fill="#83a886"/>'
    fg += f'<path d="M {cx_-100:.0f},{top+60:.0f} L {cx_+100:.0f},{top+60:.0f}" stroke="#5c7c60" stroke-width="3"/>'
    o += blur(fg, 'dofL')
    fg = '<path d="M -20,780 L 200,800 L 220,960 L -20,960 Z" fill="#c9965f"/><path d="M -20,780 L 200,800 L 200,814 L -20,794 Z" fill="#e0b47f"/>'
    for i, col in enumerate(['#d9774f', '#efe6d8', '#9db89a', '#8fb3cf', '#cf9f6e']):
        fg += f'<rect x="90" y="700" width="16" height="96" rx="5" fill="{col}" transform="rotate({-40+i*16} 98 790)"/>'
    fg += '<circle cx="98" cy="790" r="5" fill="#6b5040"/>'
    o += blur(fg, 'dofL')
    o += motes((40, 180, 330, 640), 90, 3, '#fff8ea', avoid=(150, 280, 260, 380))
    return frame(o, ('สวัสดีครับ ผมชื่อตะวัน\nเรียนจบอินทีเรียมา', "Hi, I'm Tawan.\nI studied interior design."), label='ตัวอย่าง A · ห้องทำงานอินทีเรีย')

SHOTS = [('A', 'Wide · Modern Design Studio (เช้า)', 'Scene 01 ช็อต 01', studio)]
