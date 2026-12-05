# Sample D: the finished home (Before & After "After"), late afternoon living room with the new built-in wall
from env import *
import props as pr

PAL = dict(wall='#f4eee6', wall_l='#ece4d8', wall_r='#f7f1e8', ceil='#f7f3ed', floor='#d9b88f', floor_ln='#c8a57b',
           walnut='#8a5a3c', walnut_d='#6e4630', oak='#d7b087', white='#f6f3ee', white_s='#e9e3d9', trav='#e8dccb', trav_v='#cbb9a4',
           brass='#c9a25a', sage='#a9bfa0', sage_d='#8fa886', terra='#d27a58', glass='#cfe0e4', led='#fff1d6')

def home(people=None, sub=('จากห้องเปล่า กลายเป็นบ้านที่ลูกค้ายิ้มได้', 'From an empty room to a home the client loves.'), tag='AFTER'):
    c = Cam(hy=262, f=500, h=150)
    X0, X1, D, CH = -255, 255, 560, 280
    o = ''
    # ---------------- shell
    o += c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], PAL['ceil'])
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], PAL['wall_l'])
    o += c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], PAL['wall_r'])
    o += c.rect(X0, 0, X1, CH, D, PAL['wall'])
    o += c.poly([(X0, 0, 60), (X1, 0, 60), (X1, 0, D), (X0, 0, D)], PAL['floor'])
    for i in range(-18, 19):
        o += c.line((i * 17, 0, 60), (i * 17, 0, D), PAL['floor_ln'], .8, 'opacity=".75"')
    rr = random.Random(2)
    for i in range(-18, 18):
        for z in range(70, D, 140):
            zz = z + rr.randint(0, 130)
            o += c.line((i * 17, 0, zz), (i * 17 + 17, 0, zz), PAL['floor_ln'], .6, 'opacity=".7"')
    # dropped ceiling edge with a warm LED cove all round
    o += c.poly([(X0, CH - 22, D - 40), (X1, CH - 22, D - 40), (X1, CH - 22, 1), (X0, CH - 22, 1)], '#fbf8f3')
    o += c.poly([(X0, CH - 22, D - 40), (X1, CH - 22, D - 40), (X1, CH - 30, D - 40), (X0, CH - 30, D - 40)], '#efe8de')
    o += c.poly([(X0, CH - .5, D - 40), (X1, CH - .5, D - 40), (X1, CH - .5, D), (X0, CH - .5, D)], '#fff6e4')
    ax, ay = c.p(X0, CH, D); bx, by = c.p(X1, CH, D)
    o += f'<rect x="{ax:.1f}" y="{ay-2:.1f}" width="{bx-ax:.1f}" height="26" fill="{PAL["led"]}" opacity=".7" filter="url(#soft)"/>'
    # downlights
    for x, z in [(-200, 150), (200, 150), (-200, 360), (200, 360)]:
        p_ = c.p(x, CH - 22.2, z); kk = c.k(z)
        o += f'<ellipse cx="{p_[0]:.1f}" cy="{p_[1]:.1f}" rx="{5*kk:.1f}" ry="{1.4*kk:.1f}" fill="#fffdf4"/>'
    for a, b in [((X0, 0, 60), (X0, 0, D)), ((X1, 0, 60), (X1, 0, D)), ((X0, 0, D), (X1, 0, D)), ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D))]:
        o += c.line(a, b, '#7a6455', 7, 'opacity=".2" filter="url(#ao)"')

    # ---------------- left wall: tall window, sheer + linen drapes, garden outside
    wz0, wz1, wy0, wy1 = 300, 530, 10, 250
    sp = [c.p(X0 + .5, wy0, wz0), c.p(X0 + .5, wy1, wz0), c.p(X0 + .5, wy1, wz1), c.p(X0 + .5, wy0, wz1)]
    cid = uid('w')
    gid, g = grad([(0, '#a6d6ef', 1), (.6, '#dcf0f5', 1), (1, '#f1f4ea', 1)])
    tr = ''.join(f'<circle cx="{rr.uniform(-20,170):.0f}" cy="{rr.uniform(220,520):.0f}" r="{rr.uniform(26,56):.0f}" fill="{rr.choice(["#7fb77a", "#94c482", "#6aa56a", "#a9cf8f"])}"/>' for _ in range(24))
    o += f'<clipPath id="{cid}"><path d="{P(sp)}"/></clipPath><g clip-path="url(#{cid})">{g}<rect x="-20" y="0" width="220" height="700" fill="url(#{gid})"/>{blur(tr + "<rect x=\'-20\' y=\'520\' width=\'220\' height=\'200\' fill=\'#8cc07a\'/>", "dof")}</g>'
    for z in (wz0, 415, wz1):
        o += c.side(X0 + 1, wy0, wy1, z - 2.5, z + 2.5, '#efe9df')
    # sheer curtain over half the window (translucent pleats)
    for i, z in enumerate(range(wz0, 400, 9)):
        o += c.side(X0 + 8, 5, 262, z, z + 7, '#fffdf8', f'opacity="{.55 if i%2 else .38}"')
    # linen drapes bunched at the front
    for i, z in enumerate(range(250, 300, 7)):
        o += c.side(X0 + 10 + i * .8, 3, 266, z, z + 6, '#e7dccb' if i % 2 else '#d9ccb8')
    o += c.line((X0 + 6, 268, 100), (X0 + 6, 268, wz1 + 20), PAL['brass'], 2.2)
    win = [(X0, wy1, 400), (X0, wy1, 525), (X0, wy0 + 40, 525), (X0, wy0 + 40, 400)]
    patch, beam, fl = sun_through(c, win, (1.0, -0.62, 0.3), col='#fff0d8', beam_op=.3, patch_op=.75)
    o += patch

    # ---------------- back wall: the new built-in media wall (full width, floor to ceiling)
    bw = D - .5
    # centre: vertical fluted walnut panel
    fx0, fx1 = -115, 115
    o += c.rect(fx0, 0, fx1, CH - 30, bw - 4, PAL['walnut'])
    for i in range(int((fx1 - fx0) / 5)):
        x = fx0 + i * 5
        o += c.rect(x, 0, x + 2.2, CH - 30, bw - 4.2, shade(PAL['walnut'], .12)) + c.rect(x + 3.6, 0, x + 5, CH - 30, bw - 4.2, PAL['walnut_d'])
    # TV with a calm picture
    o += c.rect(-78, 112, 78, 200, bw - 6, '#1d1e22', rx=1) + c.rect(-76, 114, 76, 198, bw - 6.1, '#2a3a4c')
    ax, ay = c.p(-76, 198, bw - 6.1); bx, by = c.p(76, 114, bw - 6.1)
    gid, g = grad([(0, '#f3c7a8', 1), (.5, '#c9d8e6', 1), (1, '#7ea4bf', 1)])
    o += g + f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx-ax:.1f}" height="{by-ay:.1f}" fill="url(#{gid})" opacity=".9"/>'
    o += f'<path d="M {ax:.1f},{by-8:.1f} L {ax+(bx-ax)*.3:.1f},{ay+(by-ay)*.55:.1f} L {ax+(bx-ax)*.5:.1f},{ay+(by-ay)*.75:.1f} L {ax+(bx-ax)*.75:.1f},{ay+(by-ay)*.45:.1f} L {bx:.1f},{by-8:.1f} Z" fill="#4f7a94" opacity=".7"/>'
    o += glow((ax + bx) / 2, (ay + by) / 2, 90, '#cfe2f0', .25)
    # hidden LED strip glowing behind the fluted panel edges
    for x in (fx0, fx1):
        a_ = c.p(x, 0, bw - 4); b_ = c.p(x, CH - 30, bw - 4)
        o += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}" stroke="{PAL["led"]}" stroke-width="7" opacity=".55" filter="url(#soft)"/>'
    # floating console: white matte, handleless grooves, travertine top, LED underglow
    cz0 = bw - 48
    o += c.box(-150, 150, 22, 64, cz0, bw - 4, PAL['white'], sidec=PAL['white_s'])
    for j in range(4):
        x0 = -150 + j * 75
        o += c.rect(x0 + 1, 24, x0 + 74, 60, cz0 - .1, '#f9f7f3') + c.rect(x0 + 1, 58, x0 + 74, 59.6, cz0 - .2, '#d8d0c4')
    o += c.box(-153, 153, 64, 68, cz0 - 3, bw - 4, PAL['trav'], top=shade(PAL['trav'], .1))
    ax, ay = c.p(-153, 68, cz0 - 3); bx, by = c.p(153, 64, cz0 - 3)
    o += marble(ax, ay, bx - ax, by - ay, PAL['trav'], PAL['trav_v'], 4)
    ax, ay = c.p(-150, 22, cz0); bx, _ = c.p(150, 22, cz0)
    o += f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx-ax:.1f}" height="16" fill="{PAL["led"]}" opacity=".75" filter="url(#soft)"/>'
    # decor on the console: ceramic vases, stacked books, sculptural bowl
    def vase(x, z, h, w, col):
        p_ = c.p(x, 68, z); kk = c.k(z)
        return (f'<path d="M {p_[0]-w*.3*kk:.1f},{p_[1]:.1f} C {p_[0]-w*.7*kk:.1f},{p_[1]-h*.4*kk:.1f} {p_[0]-w*.2*kk:.1f},{p_[1]-h*.8*kk:.1f} {p_[0]-w*.15*kk:.1f},{p_[1]-h*kk:.1f} '
                f'L {p_[0]+w*.15*kk:.1f},{p_[1]-h*kk:.1f} C {p_[0]+w*.2*kk:.1f},{p_[1]-h*.8*kk:.1f} {p_[0]+w*.7*kk:.1f},{p_[1]-h*.4*kk:.1f} {p_[0]+w*.3*kk:.1f},{p_[1]:.1f} Z" fill="{col}"/>'
                f'<path d="M {p_[0]+w*.05*kk:.1f},{p_[1]-h*kk:.1f} C {p_[0]+w*.2*kk:.1f},{p_[1]-h*.7*kk:.1f} {p_[0]+w*.6*kk:.1f},{p_[1]-h*.4*kk:.1f} {p_[0]+w*.3*kk:.1f},{p_[1]:.1f} L {p_[0]+w*.1*kk:.1f},{p_[1]:.1f} Z" fill="{shade(col,-.15)}"/>')
    o += vase(-120, cz0 + 20, 30, 16, PAL['terra']) + vase(-102, cz0 + 22, 20, 14, '#efe8dc')
    for j, col in enumerate(['#2f4a6b', '#e7dccb', PAL['sage']]):
        o += c.box(95, 135, 68 + j * 4, 72 + j * 4, cz0 + 12, cz0 + 34, col)
    o += vase(118, cz0 + 22, 14, 18, '#3a3d44')

    # left tall unit: oak frame, lit glass cabinet above, closed doors with brass pulls below
    lx0, lx1, uz0 = -250, -122, bw - 50
    o += c.box(lx0, lx1, 0, CH - 30, uz0, bw - 1, PAL['oak'], sidec=shade(PAL['oak'], -.1))
    for j in range(2):
        x0 = lx0 + 5 + j * 84
        # glass door bays with shelves and objects, LED lit
        o += c.rect(x0, 110, x0 + 80, CH - 36, uz0 - .1, '#f3e7d6')
        o += c.rect(x0, 110, x0 + 80, CH - 36, uz0 - .2, PAL['led'], 'opacity=".35"')
        for y in (150, 195):
            o += c.rect(x0, y, x0 + 80, y + 2, uz0 - .3, shade(PAL['oak'], -.05))
            ax, ay = c.p(x0, y + 2, uz0 - .3); bx, _ = c.p(x0 + 80, y + 2, uz0 - .3)
            o += f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx-ax:.1f}" height="6" fill="{PAL["led"]}" opacity=".8" filter="url(#soft2)"/>'
        for k_, (dx, w_, h_, col) in enumerate([(8, 10, 22, '#e7dccb'), (24, 14, 14, PAL['terra']), (44, 26, 30, '#2f4a6b'), (62, 10, 18, PAL['sage'])]):
            for y in (112, 152, 197):
                if (k_ + y) % 3 == 0 and y != 197:
                    continue
                o += c.rect(x0 + dx, y, x0 + dx + w_, y + h_ * (.8 if y == 197 else 1), uz0 - .4, col if not (y == 152 and k_ == 2) else '#efe8dc', rx=1.2)
        o += c.rect(x0, 110, x0 + 80, CH - 36, uz0 - .6, PAL['glass'], 'opacity=".22"')
        o += c.rect(x0, 106, x0 + 80, 110, uz0 - .6, shade(PAL['oak'], -.1))
        # lower door + brass pull
        o += c.rect(x0, 6, x0 + 80, 104, uz0 - .6, PAL['oak'])
        ax, ay = c.p(x0, 104, uz0 - .6); bx, by = c.p(x0 + 80, 6, uz0 - .6)
        o += clip(ax, ay, bx - ax, by - ay, wood_grain(ax, ay, bx - ax, by - ay, PAL['oak'], 21 + j, 5))
        o += c.rect(x0 + (72 if j == 0 else 4), 70, x0 + (76 if j == 0 else 8), 100, uz0 - .7, PAL['brass'])
    # right tall unit: backlit open niches (white) + oak drawers below
    rx0, rx1 = 122, 250
    o += c.box(rx0, rx1, 0, CH - 30, uz0, bw - 1, PAL['white'], sidec=PAL['white_s'])
    for j in range(2):
        x0 = rx0 + 5 + j * 84
        for k_, (y0, y1) in enumerate([(110, 150), (155, 200), (205, 245)]):
            o += c.rect(x0, y0, x0 + 80, y1, uz0 - .1, '#efe3d0')
            o += c.rect(x0, y0, x0 + 80, y1, uz0 - .2, PAL['led'], 'opacity=".45"')
            ob = [(10, 10, 26, '#3a3d44'), (30, 18, 12, PAL['trav']), (56, 14, 30, PAL['terra'])][(k_ + j) % 3]
            o += c.rect(x0 + ob[0], y0, x0 + ob[0] + ob[1], y0 + min(ob[2], y1 - y0 - 6), uz0 - .3, ob[3], rx=2)
            if (k_ + j) % 2 == 0:
                for b_ in range(5):
                    o += c.rect(x0 + 44 + b_ * 5, y0, x0 + 48 + b_ * 5, y0 + 26 - (b_ % 2) * 4, uz0 - .3, ['#e7dccb', '#2f4a6b', PAL['sage'], '#d9774f', '#f6f1e8'][b_])
        for k_ in range(3):
            y0 = 8 + k_ * 33
            o += c.rect(x0, y0, x0 + 80, y0 + 31, uz0 - .3, PAL['oak'])
            ax, ay = c.p(x0, y0 + 31, uz0 - .3); bx, by = c.p(x0 + 80, y0, uz0 - .3)
            o += clip(ax, ay, bx - ax, by - ay, wood_grain(ax, ay, bx - ax, by - ay, PAL['oak'], 40 + j * 3 + k_, 6, False))
            o += c.rect(x0 + 30, y0 + 25, x0 + 50, y0 + 27, uz0 - .4, PAL['brass'])
    # plinth shadow line + AO under the units
    o += c.rect(X0, 0, X1, 6, uz0 - .8, '#3a3230', 'opacity=".35"')
    o += c.contact(X0, X1, uz0 - 10, uz0, .25, 4)

    # ---------------- rug, coffee table, armchair, plants, floor lamp
    o += c.flat(.3, -200, 200, 170, 470, '#ede3d3')
    o += c.flat(.35, -194, 194, 176, 464, '#f3ebdf')
    for z in (192, 448):
        o += c.poly([(-184, .4, z), (184, .4, z), (184, .4, z + 4), (-184, .4, z + 4)], PAL['terra'], 'opacity=".55"')
    o += beam.replace('mix-blend-mode:screen', 'mix-blend-mode:screen') if False else ''
    # olive tree in the window corner, fiddle-leaf by the right wall
    p_ = c.p(-215, 0, 470); o += plant(p_[0], p_[1], c.k(480) * 1.1, kind='olive', seed=3, pot='#e9e2d6')
    p_ = c.p(220, 0, 430); o += plant(p_[0], p_[1], c.k(440) * 1.15, kind='fiddle', seed=6, pot=PAL['terra'])
    # arc floor lamp (light source -> glow)
    ax, ay = c.p(200, 0, 330); kk = c.k(330)
    lamp_x, lamp_y = ax - 120 * kk, ay - 200 * kk
    o += f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="{18*kk:.1f}" ry="{4*kk:.1f}" fill="#3a3d44"/><path d="M {ax:.1f},{ay:.1f} L {ax:.1f},{ay-150*kk:.1f} Q {ax:.1f},{ay-235*kk:.1f} {lamp_x:.1f},{lamp_y-10*kk:.1f}" stroke="{PAL["brass"]}" stroke-width="{1.4*kk:.1f}" fill="none"/>'
    o += f'<path d="M {lamp_x-16*kk:.1f},{lamp_y+10*kk:.1f} C {lamp_x-16*kk:.1f},{lamp_y-8*kk:.1f} {lamp_x+16*kk:.1f},{lamp_y-8*kk:.1f} {lamp_x+16*kk:.1f},{lamp_y+10*kk:.1f} Z" fill="#f2ece2"/>' + glow(lamp_x, lamp_y + 12 * kk, 90, '#fff0d6', .5)
    # client (delighted) and Tawan (proud) by the coffee table
    if people is not None:
        o += people(c)
    else:
      cl = cast.client()
      o += c.feet(-95, 330)
      o += c.person(cl, -95, 330, {'mouth': 'grin', 'eye': 'happy', 'brow': (-4, -3), 'blush': True}, 160)
      t = cast.tawan('pro', bag=False, phone=False, tape=True)
      o += c.feet(85, 352)
      o += c.person(t, 85, 352, {'mouth': 'proud', 'lid': .25, 'look': (-1.2, 0), 'brow': (-2, -1.5)})
    # coffee table: round travertine top on a fluted walnut drum
    tx_, ty_ = c.p(0, 0, 285); kk = c.k(285)
    o += f'<ellipse cx="{tx_:.1f}" cy="{ty_:.1f}" rx="{58*kk:.1f}" ry="{9*kk:.1f}" fill="#4a3a30" opacity=".3" filter="url(#soft)"/>'
    top_y = c.p(0, 40, 285)[1]
    o += f'<rect x="{tx_-30*kk:.1f}" y="{top_y:.1f}" width="{60*kk:.1f}" height="{ty_-top_y:.1f}" fill="{PAL["walnut"]}"/>'
    o += ''.join(f'<rect x="{tx_-30*kk+i*5*kk:.1f}" y="{top_y:.1f}" width="{2*kk:.1f}" height="{ty_-top_y:.1f}" fill="{PAL["walnut_d"]}"/>' for i in range(12))
    o += f'<ellipse cx="{tx_:.1f}" cy="{top_y:.1f}" rx="{50*kk:.1f}" ry="{12*kk:.1f}" fill="{PAL["trav"]}"/><ellipse cx="{tx_:.1f}" cy="{top_y-2*kk:.1f}" rx="{50*kk:.1f}" ry="{12*kk:.1f}" fill="#f3ebdf"/>'
    o += f'<path d="M {tx_-30*kk:.1f},{top_y-4*kk:.1f} C {tx_-10*kk:.1f},{top_y-8*kk:.1f} {tx_+12*kk:.1f},{top_y:.1f} {tx_+34*kk:.1f},{top_y-6*kk:.1f}" stroke="{PAL["trav_v"]}" stroke-width=".7" fill="none"/>'
    o += f'<rect x="{tx_+6*kk:.1f}" y="{top_y-10*kk:.1f}" width="{22*kk:.1f}" height="{4*kk:.1f}" fill="#2f4a6b"/><rect x="{tx_+8*kk:.1f}" y="{top_y-13*kk:.1f}" width="{18*kk:.1f}" height="{3*kk:.1f}" fill="#efe6d8"/>'
    o += f'<path d="M {tx_-28*kk:.1f},{top_y-4*kk:.1f} C {tx_-28*kk:.1f},{top_y-14*kk:.1f} {tx_-8*kk:.1f},{top_y-14*kk:.1f} {tx_-8*kk:.1f},{top_y-4*kk:.1f} Z" fill="{PAL["sage_d"]}"/>'
    # cluster of glass globe pendants over the coffee table
    for (px, py, pz) in [(-14, 196, 285), (10, 186, 292), (-2, 206, 300)]:
        a_ = c.p(px, CH - 22, pz); b_ = c.p(px, py, pz); kk = c.k(pz)
        o += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}" stroke="{PAL["brass"]}" stroke-width=".8"/>'
        o += f'<circle cx="{b_[0]:.1f}" cy="{b_[1]+9*kk:.1f}" r="{9*kk:.1f}" fill="#fff7e8"/><circle cx="{b_[0]-3*kk:.1f}" cy="{b_[1]+6*kk:.1f}" r="{3*kk:.1f}" fill="#fff"/>' + glow(b_[0], b_[1] + 9 * kk, 40, '#fff0d4', .5)
    o += beam
    # lounge chair (back to us, facing the TV) + side table with a lamp, left midground
    ax, ay = c.p(-62, 0, 192); kk = c.k(192)
    o += f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="{48*kk:.1f}" ry="{8*kk:.1f}" fill="#4a3a30" opacity=".3" filter="url(#soft)"/>'
    o += pr.G(ax, ay, kk, f'<rect x="-34" y="-12" width="4" height="12" fill="{PAL["walnut_d"]}"/><rect x="30" y="-12" width="4" height="12" fill="{PAL["walnut_d"]}"/>'
              f'<path d="M -40,-12 L 40,-12 L 42,-40 C 42,-80 -42,-80 -42,-40 Z" fill="{PAL["terra"]}"/><path d="M -42,-40 C -42,-80 0,-82 0,-78 L 0,-12 L -40,-12 Z" fill="{shade(PAL["terra"], .12)}"/>'
              f'<path d="M -46,-44 C -50,-26 -46,-14 -40,-12 L -34,-12 L -36,-44 Z M 46,-44 C 50,-26 46,-14 40,-12 L 34,-12 L 36,-44 Z" fill="{shade(PAL["terra"], -.12)}"/>'
              f'<path d="M -30,-74 C -20,-78 20,-78 30,-74" stroke="{shade(PAL["terra"], -.15)}" stroke-width="1.2" fill="none"/>')
    ax, ay = c.p(92, 0, 205); kk = c.k(205)
    o += pr.G(ax, ay, kk, f'<rect x="-2" y="-50" width="4" height="50" fill="{PAL["brass"]}"/><ellipse cx="0" cy="-50" rx="20" ry="4" fill="{PAL["trav"]}"/><ellipse cx="0" cy="0" rx="12" ry="3" fill="{PAL["brass"]}"/>'
              '<path d="M -4,-54 L 4,-54 L 6,-80 L -6,-80 Z" fill="#3a3d44"/><path d="M -12,-80 L 12,-80 L 8,-96 L -8,-96 Z" fill="#f2ece2"/>') + glow(ax, ay - 88 * kk, 40, '#fff0d6', .5)
    # ---------------- foreground: back of the sofa (sage boucle) with cushions, blurred; throw blanket
    fg = ''
    fg += '<path d="M -40,860 C -40,820 -10,804 40,802 L 500,802 C 550,804 580,820 580,860 L 580,1000 L -40,1000 Z" fill="#9db694"/>'
    fg += '<path d="M -40,860 C -40,830 -10,814 40,812 L 500,812 C 550,814 580,830 580,860 L 580,872 L -40,872 Z" fill="#b2c8a8"/>'
    fg += '<path d="M 60,802 C 60,750 170,744 180,802 Z" fill="#e7dccb"/><path d="M 360,802 C 362,760 450,750 470,802 Z" fill="#d27a58"/>'
    fg += '<path d="M 200,802 C 230,820 260,880 250,1000 L 330,1000 C 330,920 300,830 280,802 Z" fill="#efe6d8"/>'
    o += blur(fg, 'dofL')
    o += motes((10, 220, 260, 640), 80, 6, '#fff6e6', avoid=(150, 380, 340, 520))
    return frame(o, sub, tag=tag, label='ตัวอย่าง D · บ้านที่ตกแต่งเสร็จ')

SHOTS = [('D', 'Medium-wide · บ้านที่ตกแต่งเสร็จ (After)', 'Scene 08 Before & After', home)]
