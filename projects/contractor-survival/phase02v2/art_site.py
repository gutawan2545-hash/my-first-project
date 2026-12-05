# Sample B: built-in job site, a condo bedroom mid-install, late morning (Scene 02 / 04 / 05)
from env import *
import props as pr

PAL = dict(wall='#d6e2d4', wall_l='#e7e0d4', wall_r='#f8f3ea', ceil='#f6f3ee', film='#d3e1ea', film_d='#bccdd9', tape='#3d7fd0',
           floor='#d8b58a', mel='#f5f2ec', mel_s='#e4dccf', hmr='#8db596', oak='#d3aa7c', oak_d='#b98d5f', handle='#2d3034',
           tool='#e2604a', teal='#2a9d8f', card='#c9a274', card_l='#d9b88c')

SITE_SUB = ('ครับ… รายได้ดี\nแต่รายจ่ายแม่งดีกว่า', 'Yeah... the income is good.\nThe expenses are even better.')

def site(people=None, sub=SITE_SUB, tag=None, extra=None, cam=None):
    """approved scene; optional hooks only for storyboard variants (defaults = approved still)"""
    c = cam or Cam(hy=300, f=560, h=165)
    X0, X1, D, CH = -260, 260, 420, 270
    o = ''
    # ---------------- shell
    o += c.poly([(X0, CH, 1), (X1, CH, 1), (X1, CH, D), (X0, CH, D)], PAL['ceil'])
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], PAL['wall_l'])
    o += c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], PAL['wall_r'])
    o += c.rect(X0, 0, X1, CH, D, PAL['wall'])
    o += c.poly([(X0, 0, 60), (X1, 0, 60), (X1, 0, D), (X0, 0, D)], PAL['floor'])
    # skim-coat patches still drying on the left wall
    for z0, y0 in [(180, 120), (330, 60), (420, 170)]:
        o += c.side(X0 + .3, y0, y0 + 50, z0, z0 + 60, '#ddd3c4', 'opacity=".8" filter="url(#soft2)"')
    # ceiling: downlights (two not yet fitted: open hole with wires) + access hatch
    for i, (x, z) in enumerate([(-120, 220), (120, 220), (-120, 330), (120, 330), (0, 400)]):
        cx_, cy_ = c.p(x, CH - .3, z); kk = c.k(z)
        if i in (1, 3):
            o += f'<ellipse cx="{cx_:.1f}" cy="{cy_:.1f}" rx="{7*kk:.1f}" ry="{2.2*kk:.1f}" fill="#5b5450"/>'
            o += f'<path d="M {cx_-2:.1f},{cy_:.1f} q -4,{18*kk:.1f} 3,{26*kk:.1f} M {cx_+2:.1f},{cy_:.1f} q 6,{14*kk:.1f} 1,{22*kk:.1f}" stroke="#d0503c" stroke-width="{.8*kk:.1f}" fill="none"/><path d="M {cx_:.1f},{cy_:.1f} q 1,{20*kk:.1f} -4,{24*kk:.1f}" stroke="#3d7fd0" stroke-width="{.8*kk:.1f}" fill="none"/>'
        else:
            o += f'<ellipse cx="{cx_:.1f}" cy="{cy_:.1f}" rx="{7*kk:.1f}" ry="{2.2*kk:.1f}" fill="#fffdf6"/>'
    o += c.flat(CH - .2, -40, 20, 260, 300, '#ece7df') + c.line((-40, CH - .3, 260), (20, CH - .3, 260), '#cfc7bb', 1)
    # corners AO
    for a, b in [((X0, 0, 60), (X0, 0, D)), ((X1, 0, 60), (X1, 0, D)), ((X0, 0, D), (X1, 0, D)), ((X0, CH, D), (X1, CH, D)),
                 ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D)), ((X0, CH, 1), (X0, CH, D)), ((X1, CH, 1), (X1, CH, D))]:
        o += c.line(a, b, '#7a6a5c', 7, 'opacity=".2" filter="url(#ao)"')

    # ---------------- left wall: door opening to the hallway
    o += c.side(X0 + .3, 0, 205, 120, 210, '#7f7268')
    o += c.side(X0 + .4, 0, 205, 150, 210, '#a29386', 'opacity=".6"')
    o += c.poly([(X0, 205, 120), (X0 + 10, 205, 120), (X0 + 10, 205, 210), (X0, 205, 210)], '#e9e2d6')
    o += c.side(X0 + 10, 0, 205, 118, 122, '#e2dace') + c.side(X0 + 10, 0, 205, 208, 212, '#e2dace')
    # light switch with loose cover
    o += c.side(X0 + .5, 110, 122, 228, 236, '#fbf9f5')

    # ---------------- right wall: big aluminium window, city + sky, sun pouring in
    wz0, wz1, wy0, wy1 = 200, 400, 50, 245
    gl = [(X1 - .5, wy0, wz0), (X1 - .5, wy1, wz0), (X1 - .5, wy1, wz1), (X1 - .5, wy0, wz1)]
    sp = [c.p(*q) for q in gl]
    cid = uid('w')
    view = f'<clipPath id="{cid}"><path d="{P(sp)}"/></clipPath><g clip-path="url(#{cid})">'
    gid, g = grad([(0, '#8ccbec', 1), (.7, '#cfe9f4', 1), (1, '#eaf3f1', 1)])
    view += g + f'<rect x="380" y="0" width="200" height="600" fill="url(#{gid})"/>'
    bl = ''
    rr = random.Random(3)
    for i in range(8):
        bx = 400 + i * 22 + rr.uniform(-6, 6); bt = rr.uniform(180, 300)
        bl += f'<rect x="{bx:.0f}" y="{bt:.0f}" width="{rr.uniform(16,26):.0f}" height="400" fill="{rr.choice(["#e7eef2", "#d3dfe6", "#f2ede6", "#c7d6df"])}"/>'
        for wy in range(int(bt) + 8, 470, 12):
            bl += f'<rect x="{bx+3:.0f}" y="{wy}" width="10" height="4" fill="#9fb8c8" opacity=".6"/>'
    bl += '<circle cx="430" cy="430" r="40" fill="#7fb77a"/><circle cx="470" cy="440" r="30" fill="#6aa56a"/>'
    view += blur(bl, 'dof') + '</g>'
    o += view
    for z in (wz0, (wz0 + wz1) / 2, wz1):
        o += c.side(X1 - 1, wy0, wy1, z - 3, z + 3, '#c9cdd2')
    for y in (wy0, wy1):
        o += c.poly([(X1 - 1, y - 2, wz0), (X1 - 1, y + 2, wz0), (X1 - 1, y + 2, wz1), (X1 - 1, y - 2, wz1)], '#c9cdd2')
    # window sill
    o += c.box(X1 - 14, X1, wy0 - 4, wy0, wz0 - 10, wz1 + 10, '#efe9e0')
    win = [(X1, wy1, 180), (X1, wy1, 380), (X1, wy0, 380), (X1, wy0, 180)]
    patch, beam, fl = sun_through(c, win, (-1.0, -0.9, 0.15), col='#fff4e0', beam_op=.3, patch_op=.75)

    # ---------------- floor protection: corrugated PP sheets taped with blue tape, oak vinyl visible at the edges
    o += c.poly([(X0 + 22, .2, 100), (X1 - 22, .2, 100), (X1 - 22, .2, D - 26), (X0 + 22, .2, D - 26)], PAL['film'])
    for x in range(-238, 239, 9):
        o += c.line((x, .3, 100), (x, .3, D - 26), PAL['film_d'], .6, 'opacity=".8"')
    for x in (-80, 80):
        o += c.poly([(x - 2.5, .4, 100), (x + 2.5, .4, 100), (x + 2.5, .4, D - 26), (x - 2.5, .4, D - 26)], PAL['tape'])
    o += c.poly([(X0 + 22, .4, 250), (X1 - 22, .4, 250), (X1 - 22, .4, 255), (X0 + 22, .4, 255)], PAL['tape'])
    o += patch
    # sawdust drifts
    rr = random.Random(7)
    for i in range(14):
        x = rr.uniform(-180, 180); z = rr.uniform(150, 400); r_ = rr.uniform(6, 18)
        px_, py_ = c.p(x, .5, z); kk = c.k(z)
        o += f'<ellipse cx="{px_:.1f}" cy="{py_:.1f}" rx="{r_*kk:.1f}" ry="{r_*kk*.22:.1f}" fill="#ecd9b8" opacity=".7"/>'

    # ---------------- back wall: wardrobe under construction (240 x 240 x 60) + laser level lines
    wx0, wx1, wz, wd, wh = -175, 85, D - 60, 60, 240
    o += c.contact(wx0, wx1, wz, D, .3, 4)
    # back panel (white melamine) and carcass interior
    o += c.rect(wx0, 8, wx1, wh, D - 1, PAL['mel_s'])
    bays = [wx0, wx0 + 65, wx0 + 130, wx0 + 195, wx1]
    # plinth
    o += c.box(wx0, wx1, 0, 8, wz + 4, D, '#3a3d44')
    # inner shelves & hanging rail per bay (tops visible below eye level, bottoms above)
    for i in range(4):
        x0, x1 = bays[i] + 1.8, bays[i + 1] - 1.8
        if i == 0:
            ys = [8, 50, 92, 134, 176, 218]
        elif i == 1:
            ys = [8, 180, 218]
        elif i == 2:
            ys = [8, 218]
        else:
            ys = [8, 218]
        for y in ys:
            o += c.flat(y + 1.8, x0, x1, wz + 2, D - 1, PAL['mel'] if y + 1.8 < c.h else PAL['mel_s'])
            o += c.rect(x0, y, x1, y + 1.8, wz + 2, PAL['mel'])
            o += c.rect(x0, y, x1, y + .5, wz + 1.9, PAL['hmr'])
        if i == 1:   # hanging rail + a few hangers waiting
            o += c.line((x0, 170, wz + 30), (x1, 170, wz + 30), '#b9bec6', 2.2)
            for hx in (x0 + 10, x0 + 18):
                a_, b_ = c.p(hx, 170, wz + 30), c.p(hx, 162, wz + 30)
                o += f'<path d="M {a_[0]:.1f},{a_[1]:.1f} l -6,{b_[1]-a_[1]+6:.1f} l 12,0 Z" fill="none" stroke="#9aa0aa" stroke-width=".9"/>'
        if i == 2:   # empty bay: hinge-drilled sides + cam-lock holes, a pencil mark
            for y in (40, 200):
                for xx in (x0 + 2, x1 - 2):
                    p_ = c.p(xx, y, wz + 3)
                    o += f'<circle cx="{p_[0]:.1f}" cy="{p_[1]:.1f}" r="1.6" fill="#b9b2a6"/>'
    for i in range(4):
        ax_, ay_ = c.p(bays[i], wh, D - 1.5); bx_, by_ = c.p(bays[i + 1], 8, D - 1.5)
        gid, g = grad([(0, '#6b5a48', .28), (.25, '#6b5a48', .06), (1, '#6b5a48', .14)], 0, 0, 1, 0)
        o += g + f'<rect x="{ax_:.1f}" y="{ay_:.1f}" width="{bx_-ax_:.1f}" height="{by_-ay_:.1f}" fill="url(#{gid})"/>'
        gid, g = grad([(0, '#6b5a48', .25), (.15, '#6b5a48', 0)])
        o += g + f'<rect x="{ax_:.1f}" y="{ay_:.1f}" width="{bx_-ax_:.1f}" height="{by_-ay_:.1f}" fill="url(#{gid})"/>'
    # carcass side panels (front edges with HMR green core showing on the un-banded bay)
    for i, x in enumerate(bays):
        x0 = x - (0 if i == 0 else 1.8); x1 = x + (1.8 if i == 0 else 0)
        if i == len(bays) - 1: x0, x1 = x - 1.8, x
        o += c.box(x0, x1, 8, wh, wz, D - 1, PAL['mel'], sidec=PAL['mel_s'])
        if i in (2, 3):
            o += c.rect(x0, 8, x1, wh, wz - .1, PAL['hmr'])
    # top panel
    o += c.box(wx0, wx1, wh, wh + 1.8, wz, D - 1, PAL['mel'], bottom=PAL['mel_s'])
    # installed doors on bay 0: oak laminate, grooved, black edge pulls; one door open on its hinges
    o += c.rect(wx0, 8, wx0 + 32.3, wh + 1.8, wz - 2, PAL['oak'])
    ax, ay = c.p(wx0, wh + 1.8, wz - 2); bx, by = c.p(wx0 + 32.3, 8, wz - 2)
    o += clip(ax, ay, bx - ax, by - ay, wood_grain(ax, ay, bx - ax, by - ay, PAL['oak'], 11, 5))
    o += c.rect(wx0 + 29, 100, wx0 + 31, 150, wz - 2.1, PAL['handle'])
    # open door swung toward camera (seen nearly edge-on)
    o += c.poly([(wx0 + 64.5, 8, wz - 2), (wx0 + 64.5, wh + 1.8, wz - 2), (wx0 + 50, wh + 1.8, wz - 32), (wx0 + 50, 8, wz - 32)], shade(PAL['oak'], -.08))
    o += c.side(wx0 + 50, 8, wh + 1.8, wz - 33.5, wz - 32, PAL['oak_d'])
    # drawer box half pulled out of bay 0 (melamine, oak front leaning beside)
    o += c.box(wx0 + 34, wx0 + 63, 54, 70, wz - 24, wz + 20, PAL['mel'], top=PAL['mel_s'])
    o += c.rect(wx0 + 34, 54, wx0 + 63, 70, wz - 24.1, PAL['oak'])
    o += c.rect(wx0 + 42, 64, wx0 + 55, 66, wz - 24.2, PAL['handle'])
    # laser level crosshair on the empty bays
    lx, ly = c.p(10, 120, D - 1.2)
    lr = c.p(X1, 120, D - 1.2)
    o += c.line((wx0 + 130, 120, D - 1.2), (X1, 120, D - 1.2), '#ff3d55', 2.5, 'opacity=".35" filter="url(#soft2)"') + c.line((wx0 + 130, 120, D - 1.2), (X1, 120, D - 1.2), '#ff4b62', .8)
    o += c.line((140, 0, D - 1.2), (140, CH, D - 1.2), '#ff3d55', 2.5, 'opacity=".35" filter="url(#soft2)"') + c.line((140, 0, D - 1.2), (140, CH, D - 1.2), '#ff4b62', .8)
    o += c.line((140, 0, D - 1), (140, 0, 300), '#ff4b62', .8)
    # blue marker on the wall: next wardrobe section
    o += c.line((95, 216, D - 1), (250, 216, D - 1), '#2f5fa8', 1.2, 'stroke-dasharray="5 4"') + c.line((250, 0, D - 1), (250, 216, D - 1), '#2f5fa8', 1.2, 'stroke-dasharray="5 4"')
    tx_, ty_ = c.p(172, 222, D - 1)
    o += T(tx_, ty_, 'ตู้ช่วงที่ 2 · 160×60', 6.5, '#2f5fa8', 700, 'middle')
    # panels leaning against the back-right wall (white + oak, one with blue film peeling)
    for i, (x, col) in enumerate([(120, PAL['mel']), (136, PAL['oak']), (152, '#cfdbe4')]):
        o += c.poly([(x, 0, D - 26 + i * 2), (x + 60, 0, D - 26 + i * 2), (x + 60, 210, D - 4), (x, 210, D - 4)], col)
        o += c.poly([(x + 60, 0, D - 26 + i * 2), (x + 61.8, 0, D - 26 + i * 2), (x + 61.8, 210, D - 4), (x + 60, 210, D - 4)], PAL['hmr'])
    pk = [c.p(152, 150, D - 8), c.p(212, 150, D - 8), c.p(212, 120, D - 11), c.p(180, 100, D - 13)]
    o += f'<path d="{P(pk)}" fill="#a9c2d3" opacity=".9"/>'

    # ---------------- props (illustrated, placed by perspective)
    def at(x, z):
        px_, py_ = c.p(x, 0, z); return px_, py_, c.k(z)
    # LED work light aimed at the wardrobe (light source -> glow + cone)
    X, Y, K = at(205, 345)
    wl, (lx_, ly_) = pr.worklight(X, Y, K)
    o += wl + glow(lx_, ly_, 70, '#fff6dc', .65)
    gid, g = grad([(0, '#fff6dc', .32), (1, '#fff6dc', 0)], lx_, ly_, lx_ - 240, ly_ + 40, user=True)
    o += g + f'<path d="M {lx_-8:.1f},{ly_-8:.1f} L {lx_-260:.1f},{ly_-150:.1f} L {lx_-280:.1f},{ly_+170:.1f} L {lx_-8:.1f},{ly_+8:.1f} Z" fill="url(#{gid})" style="mix-blend-mode:screen" filter="url(#soft)"/>'
    # step ladder against the left of the wardrobe
    X, Y, K = at(150, 380); o += pr.ladder(X, Y, K, 150)
    # cartons of hardware, back-left corner, stacked
    for (x, z, w, h, lab, dy) in [(170, 300, 56, 38, 'บานพับถ้วย ×60', 0), (118, 306, 46, 30, 'มือจับ ×24', 0), (174, 300, 46, 28, 'รางลิ้นชัก 45', 38)]:
        X, Y, K = at(x, z)
        o += pr.carton(X, Y - dy * K, K, w, h, 10, lab, seed=x)
    X, Y, K = at(-205, 330); o += pr.bucket(X, Y, K) + pr.bucket(X + 26 * K, Y + 2, K, '#2a9d8f')
    # sawhorses + white panel with pencil line, track saw on its rail
    sx0, sx1, sz = -190, -20, 270
    for x in (sx0 + 30, sx1 - 30):
        X, Y, K = at(x, sz); o += pr.sawhorse(X, Y, K, 60)
    o += c.box(sx0, sx1, 76, 77.6, sz - 30, sz + 30, PAL['mel'], top='#fbf9f4')
    o += c.box(sx0, sx1, 76, 76.6, sz - 30.2, sz - 29.6, PAL['hmr'])
    o += c.line((sx0 + 10, 77.8, sz + 6), (sx1 - 10, 77.8, sz + 6), '#5b6f86', .9, 'stroke-dasharray="3 2"')
    o += c.box(sx0 + 4, sx1 - 4, 77.6, 78.6, sz - 6, sz + 2, '#9aa0aa', top='#c9cdd4')
    X, Y = c.p(-95, 78.6, sz - 6); K = c.k(sz)
    o += pr.G(X, Y, K, '<path d="M -18,0 L 18,0 L 16,-10 C 14,-16 -10,-16 -14,-10 Z" fill="#2a9d8f"/><path d="M -14,-10 C -10,-16 14,-16 16,-10 Z" fill="#45b3a5"/>'
              '<rect x="-6" y="-20" width="16" height="7" rx="3" fill="#2b2d33"/><circle cx="-12" cy="-5" r="5" fill="#c9cdd4"/><circle cx="-12" cy="-5" r="1.4" fill="#2b2d33"/>')
    for i in range(14):
        p_ = c.p(sx0 + rr.uniform(10, 170), 77.8, sz + rr.uniform(-20, 20))
        o += f'<circle cx="{p_[0]:.1f}" cy="{p_[1]:.1f}" r="{rr.uniform(.6,1.6):.1f}" fill="#e9d6b2"/>'
    X, Y, K = at(-100, 250); o += pr.level(X, Y, K, 80)
    # cable reel + cable snaking to the saw
    X, Y, K = at(40, 300); o += pr.reel(X, Y, K)
    pa, pb, pc_ = c.p(32, 1, 300), c.p(-40, 1, 240), c.p(-120, 60, 270)
    o += f'<path d="M {pa[0]:.1f},{pa[1]:.1f} C {pa[0]+50:.1f},{pa[1]+30:.1f} {pb[0]-30:.1f},{pb[1]+10:.1f} {pb[0]:.1f},{pb[1]:.1f} S {pc_[0]-10:.1f},{pc_[1]+90:.1f} {pc_[0]:.1f},{pc_[1]:.1f}" stroke="#2b2d33" stroke-width="1.8" fill="none"/>'
    # board stack with protective film near the right wall
    X, Y, K = at(-150, 330); o += pr.board_stack(X, Y, K, 110, 9, '#d3aa7c', PAL['hmr'], '#e9dcc6', 16, '#bcd3e2')
    # open toolbox + drill
    X, Y, K = at(-80, 195); o += pr.toolbox(X, Y, K)
    X, Y, K = at(-25, 205); o += pr.drill(X, Y, K, flip=True)
    # ---------------- characters: Somchai at the wardrobe, Tawan midground-left with the tape
    if people is not None:
        o += people(c)
    else:
      s_ = cast.somchai()
      o += c.feet(-10, 388)
      o += c.person(s_, -10, 388, {'mouth': 'neutral', 'look': (-1.6, .4), 'brow': (-1, 0)}, 165)
      t = cast.tawan('early', bag=False, phone=False)
      o += c.feet(50, 199)
      o += c.person(t, 50, 199, {'mouth': 'dry', 'lid': .3, 'look': (-1.8, .6), 'brow': (-3, 1)})
    o += beam
    if extra is not None:
        o += extra(c)
    # ---------------- foreground (blurred): laminated boards bottom-left, tape measure + screws bottom-right
    o += blur(pr.board_stack(150, 985, 4.6, 110, 14, '#d3aa7c', PAL['hmr'], '#ece6da', 14, '#bcd3e2'), 'dofL')
    o += blur(pr.bucket(470, 1000, 5.2, '#e2604a') + pr.tape_measure(300, 955, 6, 50) + ''.join(f'<rect x="{350+i*17}" y="{905+(i%3)*9}" width="9" height="2.6" rx="1" fill="#9aa0aa" transform="rotate({i*37} {354+i*17} {906+(i%3)*9})"/>' for i in range(6)), 'dofL')
    o += motes((180, 150, 540, 620), 110, 8, '#fff8ea', avoid=(330, 260, 480, 420))
    return frame(o, sub, tag=tag, label='ตัวอย่าง B · หน้างานบิลท์อิน')

SHOTS = [('B', 'Wide · หน้างานบิลท์อิน (สาย)', 'Scene 01 ช็อต 04 · Scene 02', site)]
