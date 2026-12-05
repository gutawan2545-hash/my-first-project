# Client house · Classic Luxury / Refined Neoclassical — two still options (the story's highlight reveal).
# Symmetric living room, people front-facing and large (close camera), mouldings, cornice, marble, chandelier, drapes.
from env import *
from deco import *

BRASS = '#c9a96a'

def chevron_floor(c, X0, X1, z0, z1, base, line, step=22):
    o = c.flat(0, X0, X1, z0, z1, base)
    r = random.Random(2)
    for i, z in enumerate(range(z0, z1, step)):
        o += c.flat(.05, X0, X1, z, z + step, shade(base, r.uniform(-.05, .04)), 'opacity=".7"')
        o += c.line((X0, .1, z), (X1, .1, z), line, .5, 'opacity=".5"')
    for x in range(int(X0), int(X1), 40):
        for z in range(z0, z1, step * 2):
            o += c.line((x, .1, z), (x + 20, .1, z + step), line, .5, 'opacity=".45"')
            o += c.line((x + 20, .1, z + step), (x + 40, .1, z), line, .5, 'opacity=".45"')
    return o

def checker_floor(c, X0, X1, z0, z1, a, b, step=45):
    """marble checkerboard with fine grout"""
    o = c.flat(0, X0, X1, z0, z1, a)
    xs = list(range(int(X0) - step * 2, int(X1) + step * 2, step))
    for i, x in enumerate(xs):
        for j, z in enumerate(range(z0, z1, step)):
            if (i + j) % 2:
                o += c.poly([(x, .05, z), (x + step, .05, z), (x + step, .05, min(z + step, z1)), (x, .05, min(z + step, z1))], b)
    for x in xs:
        o += c.line((x, .08, z0), (x, .08, z1), '#ffffff', .5, 'opacity=".5"')
    for z in range(z0, z1, step):
        o += c.line((X0, .08, z), (X1, .08, z), '#ffffff', .5, 'opacity=".5"')
    return o

def arched_cabinet(c, x0, x1, z, wall, body, inner, glass_tint, deco_cols, seed=1, lit='#fff3dc'):
    """built-in: raised-panel lower doors + arched glass upper display with lit shelves (front plane at depth z)"""
    o = c.contact(x0, x1, z - 40, z, .3)
    o += c.box(x0, x1, 0, 90, z - 40, z, body, top=shade(body, .2))
    # lower doors with raised panels + brass knobs
    w = (x1 - x0) / 2
    for i in range(2):
        a, b = c.p(x0 + i * w + 3, 84, z - 40.1), c.p(x0 + (i + 1) * w - 3, 6, z - 40.1)
        o += moulding_panel(a[0] + 3, a[1] + 3, b[0] - a[0] - 6, b[1] - a[1] - 6, body, depth=.8)
        kp = c.p(x0 + i * w + (w - 7 if i == 0 else 7), 50, z - 40.2)
        o += f'<circle cx="{kp[0]:.1f}" cy="{kp[1]:.1f}" r="{1.4*c.k(z-40):.1f}" fill="{BRASS}"/>'
    o += c.box(x0 - 2, x1 + 2, 90, 94, z - 43, z, shade(body, .1), top='#efe9e1')  # stone top
    # upper arched display (on the wall, z - 1)
    a, b = c.p(x0 + 6, 255, z - 1), c.p(x1 - 6, 98, z - 1)
    ww, hh = b[0] - a[0], b[1] - a[1]
    r_ = ww / 2
    arch = f'M {a[0]:.1f},{b[1]:.1f} L {a[0]:.1f},{a[1]+r_:.1f} A {r_:.1f},{r_:.1f} 0 0 1 {b[0]:.1f},{a[1]+r_:.1f} L {b[0]:.1f},{b[1]:.1f} Z'
    fr = 4 * c.k(z)
    o += f'<path d="{arch}" fill="{body}" stroke="{shade(body,-.12)}" stroke-width="{fr*1.6:.1f}"/>'
    cid = uid('ar')
    gid, g = grad([(0, shade(inner, .25), 1), (1, inner, 1)])
    o += g + f'<clipPath id="{cid}"><path d="{arch}" transform="translate({(a[0]+b[0])/2:.1f},{(a[1]+b[1])/2:.1f}) scale(.9) translate({-(a[0]+b[0])/2:.1f},{-(a[1]+b[1])/2:.1f})"/></clipPath>'
    inn = f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="url(#{gid})"/>'
    r = random.Random(seed)
    for k, yy in enumerate((130, 168, 206)):
        sp = c.p(0, yy, z - 1)[1]
        inn += f'<rect x="{a[0]:.1f}" y="{sp:.1f}" width="{ww:.1f}" height="{1.6*c.k(z):.1f}" fill="#f6f1ea"/>' + glow((a[0] + b[0]) / 2, sp - 14, ww * .6, lit, .35)
        # objects: vases, books, bowls
        xx = a[0] + ww * .15
        while xx < b[0] - ww * .15:
            kind = r.random(); s_ = c.k(z)
            col = r.choice(deco_cols)
            if kind < .4:
                inn += f'<path d="M {xx:.1f},{sp:.1f} C {xx-5*s_:.1f},{sp-8*s_:.1f} {xx-3*s_:.1f},{sp-16*s_:.1f} {xx:.1f},{sp-20*s_:.1f} C {xx+3*s_:.1f},{sp-16*s_:.1f} {xx+5*s_:.1f},{sp-8*s_:.1f} {xx:.1f},{sp:.1f} Z" fill="{col}"/>'
                xx += 12 * s_
            elif kind < .75:
                for q in range(r.randint(3, 5)):
                    inn += f'<rect x="{xx:.1f}" y="{sp-r.uniform(14,20)*s_:.1f}" width="{2.6*s_:.1f}" height="{20*s_:.1f}" fill="{r.choice(deco_cols+["#f4f3ef"])}"/>'
                    xx += 2.9 * s_
                xx += 6 * s_
            else:
                inn += f'<ellipse cx="{xx+5*s_:.1f}" cy="{sp-3*s_:.1f}" rx="{6*s_:.1f}" ry="{3*s_:.1f}" fill="{col}"/>'
                xx += 14 * s_
    o += f'<g clip-path="url(#{cid})">{inn}<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="{glass_tint}" opacity=".12"/>'
    o += f'<path d="M {a[0]+ww*.2:.1f},{b[1]:.1f} L {a[0]+ww*.5:.1f},{a[1]:.1f} L {a[0]+ww*.62:.1f},{a[1]:.1f} L {a[0]+ww*.32:.1f},{b[1]:.1f} Z" fill="#fff" opacity=".12"/></g>'
    # glazing bar
    o += f'<path d="M {(a[0]+b[0])/2:.1f},{a[1]+r_*.1:.1f} L {(a[0]+b[0])/2:.1f},{b[1]:.1f}" stroke="{body}" stroke-width="{fr*.6:.1f}"/>'
    return o

def bergere(x, y, s, velvet=VIOLET, frame='#efe6d6'):
    """classic bergère armchair, front view, base centre at (x, y), s px/cm (72 cm wide)"""
    d, l = shade(velvet, -.25), shade(velvet, .18)
    o = f'<ellipse cx="{x+5*s:.1f}" cy="{y:.1f}" rx="{42*s:.1f}" ry="{5*s:.1f}" fill="#2a2420" opacity=".3" filter="url(#soft)"/>'
    for sx in (-1, 1):  # turned legs
        o += f'<path d="M {x+sx*30*s:.1f},{y-22*s:.1f} L {x+sx*29*s:.1f},{y:.1f} L {x+sx*27*s:.1f},{y:.1f} L {x+sx*26*s:.1f},{y-22*s:.1f} Z" fill="{shade(frame,-.15)}"/><circle cx="{x+sx*28*s:.1f}" cy="{y-1*s:.1f}" r="{1.4*s:.1f}" fill="{BRASS}"/>'
    # oval back with carved frame
    o += f'<ellipse cx="{x:.1f}" cy="{y-70*s:.1f}" rx="{25*s:.1f}" ry="{32*s:.1f}" fill="{frame}"/>'
    o += f'<ellipse cx="{x:.1f}" cy="{y-70*s:.1f}" rx="{21*s:.1f}" ry="{28*s:.1f}" fill="{velvet}"/>'
    o += f'<ellipse cx="{x-7*s:.1f}" cy="{y-78*s:.1f}" rx="{9*s:.1f}" ry="{14*s:.1f}" fill="{l}" opacity=".6"/>'
    o += f'<path d="M {x-6*s:.1f},{y-104*s:.1f} q {6*s:.1f},{-6*s:.1f} {12*s:.1f},0" stroke="{BRASS}" stroke-width="{1.2*s:.1f}" fill="none"/>'
    # arms + seat
    for sx in (-1, 1):
        o += f'<path d="M {x+sx*36*s:.1f},{y-22*s:.1f} L {x+sx*36*s:.1f},{y-48*s:.1f} C {x+sx*36*s:.1f},{y-56*s:.1f} {x+sx*26*s:.1f},{y-56*s:.1f} {x+sx*26*s:.1f},{y-48*s:.1f} L {x+sx*26*s:.1f},{y-22*s:.1f} Z" fill="{frame}"/>'
        o += f'<rect x="{x+(sx*31-4)*s:.1f}" y="{y-50*s:.1f}" width="{8*s:.1f}" height="{6*s:.1f}" rx="{2*s:.1f}" fill="{velvet}"/>'
    o += f'<path d="M {x-30*s:.1f},{y-24*s:.1f} L {x+30*s:.1f},{y-24*s:.1f} L {x+28*s:.1f},{y-40*s:.1f} C {x+10*s:.1f},{y-44*s:.1f} {x-10*s:.1f},{y-44*s:.1f} {x-28*s:.1f},{y-40*s:.1f} Z" fill="{l}"/>'
    o += f'<rect x="{x-31*s:.1f}" y="{y-26*s:.1f}" width="{62*s:.1f}" height="{5*s:.1f}" fill="{frame}"/>'
    return o

def sofa_back(x, y, w, h, s, col, piping, cushions):
    """foreground: back of a floating tufted sofa seen from behind (screen space, bottom-centre anchor)"""
    d, l = shade(col, -.15), shade(col, .12)
    o = f'<path d="M {x-w/2:.1f},{y:.1f} L {x-w/2:.1f},{y-h+16*s:.1f} Q {x-w/2:.1f},{y-h:.1f} {x-w/2+16*s:.1f},{y-h:.1f} L {x+w/2-16*s:.1f},{y-h:.1f} Q {x+w/2:.1f},{y-h:.1f} {x+w/2:.1f},{y-h+16*s:.1f} L {x+w/2:.1f},{y:.1f} Z" fill="{col}"/>'
    o += f'<path d="M {x-w/2:.1f},{y-h+16*s:.1f} Q {x-w/2:.1f},{y-h:.1f} {x-w/2+16*s:.1f},{y-h:.1f} L {x+w/2-16*s:.1f},{y-h:.1f} Q {x+w/2:.1f},{y-h:.1f} {x+w/2:.1f},{y-h+16*s:.1f}" stroke="{piping}" stroke-width="{1.2*s:.1f}" fill="none"/>'
    o += f'<rect x="{x-w/2:.1f}" y="{y-h+10*s:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{l}" opacity=".25"/>'
    # cushions peeking above the back
    for i, cc in enumerate(cushions):
        cx = x + (i - (len(cushions) - 1) / 2) * w / (len(cushions) + .6)
        tilt = (-8, 6, -5, 9)[i % 4]
        o += (f'<g transform="rotate({tilt} {cx:.1f} {y-h:.1f})"><path d="M {cx-26*s:.1f},{y-h+4*s:.1f} L {cx-24*s:.1f},{y-h-14*s:.1f} Q {cx:.1f},{y-h-19*s:.1f} {cx+24*s:.1f},{y-h-14*s:.1f} L {cx+26*s:.1f},{y-h+4*s:.1f} Z" fill="{cc}"/>'
              f'<path d="M {cx-22*s:.1f},{y-h-12*s:.1f} Q {cx:.1f},{y-h-17*s:.1f} {cx+22*s:.1f},{y-h-12*s:.1f}" stroke="{shade(cc,.3)}" stroke-width="{1.4*s:.1f}" fill="none" opacity=".6"/></g>')
    # back tufting
    for i in range(1, 8):
        for j in range(2):
            o += f'<circle cx="{x-w/2+i*w/8:.1f}" cy="{y-h+30*s+j*26*s:.1f}" r="{1.4*s:.1f}" fill="{d}"/>'
    return o

def coffee_table(c, x, z, r, top='#f2ede6', vein='#bdb3a8'):
    o = c.feet(x, z, r * 2.2, .35)
    a = c.p(x, 42, z); k = c.k(z)
    o += f'<path d="M {a[0]-r*.3*k:.1f},{a[1]:.1f} L {a[0]-r*.15*k:.1f},{c.p(x,0,z)[1]:.1f} L {a[0]+r*.15*k:.1f},{c.p(x,0,z)[1]:.1f} L {a[0]+r*.3*k:.1f},{a[1]:.1f} Z" fill="{BRASS}"/>'
    ry = r * k * abs(c.p(x, 42, z + 1)[1] - a[1]) * 1.2 + 2
    ry = max(3, r * k * (c.h - 42) / z * .9)
    o += f'<ellipse cx="{a[0]:.1f}" cy="{a[1]+2:.1f}" rx="{r*k:.1f}" ry="{ry:.1f}" fill="{shade(top,-.15)}"/>'
    o += f'<ellipse cx="{a[0]:.1f}" cy="{a[1]:.1f}" rx="{r*k:.1f}" ry="{ry:.1f}" fill="{top}"/>'
    o += f'<path d="M {a[0]-r*k*.7:.1f},{a[1]-ry*.2:.1f} q {r*k*.4:.1f},{ry*.5:.1f} {r*k*1.1:.1f},{ry*.3:.1f}" stroke="{vein}" stroke-width=".8" fill="none" opacity=".7"/>'
    return o, a

def table_lamp(x, y, s, base='#f4f3ef', shade_col='#f6efe2'):
    o = f'<path d="M {x-6*s:.1f},{y:.1f} C {x-12*s:.1f},{y-14*s:.1f} {x-8*s:.1f},{y-26*s:.1f} {x:.1f},{y-30*s:.1f} C {x+8*s:.1f},{y-26*s:.1f} {x+12*s:.1f},{y-14*s:.1f} {x+6*s:.1f},{y:.1f} Z" fill="{base}"/>'
    o += f'<rect x="{x-.8*s:.1f}" y="{y-40*s:.1f}" width="{1.6*s:.1f}" height="{10*s:.1f}" fill="{BRASS}"/>'
    o += f'<path d="M {x-10*s:.1f},{y-58*s:.1f} L {x+10*s:.1f},{y-58*s:.1f} L {x+16*s:.1f},{y-38*s:.1f} L {x-16*s:.1f},{y-38*s:.1f} Z" fill="{shade_col}"/>'
    o += glow(x, y - 46 * s, 50 * s, '#fff1d6', .55)
    return o

def side_window(c, X, z0, z1, y0, y1, sky, drape_col, sheer='#fbf8f2'):
    """tall French window on a side wall with full-height drapes either side (in perspective)"""
    o = c.side(X, y0, y1, z0, z1, sky)
    for z in (z0 + (z1 - z0) / 2,):
        o += c.side(X + (1 if X < 0 else -1), y0, y1, z - 1.5, z + 1.5, '#f4f1ea')
    for y in (y0 + (y1 - y0) * .62,):
        o += c.poly([(X, y - 1.5, z0), (X, y + 1.5, z0), (X, y + 1.5, z1), (X, y - 1.5, z1)], '#f4f1ea')
    o += c.side(X + (2 if X < 0 else -2), y0 - 4, y1 + 4, z0 - 4, z0, '#efe9df') + c.side(X + (2 if X < 0 else -2), y0 - 4, y1 + 4, z1, z1 + 4, '#efe9df')
    # sheer + drapes (folds as thin side strips)
    d = 1 if X < 0 else -1
    for zz, zw in ((z0 - 34, 34), (z1, 34)):
        for i in range(8):
            col = shade(drape_col, .14 if i % 2 else -.1)
            o += c.side(X + d * (6 + (i % 2) * 2), 0, y1 + 30, zz + i * zw / 8, zz + (i + 1) * zw / 8, col)
    for i in range(10):
        o += c.side(X + d * 4, 2, y1 + 30, z0 + i * (z1 - z0) / 10, z0 + (i + 1) * (z1 - z0) / 10, sheer, 'opacity=".28"')
    o += c.poly([(X + d * 8, y1 + 30, z0 - 40), (X + d * 8, y1 + 33, z0 - 40), (X + d * 8, y1 + 33, z1 + 40), (X + d * 8, y1 + 30, z1 + 40)], BRASS)
    return o

def ceiling_coffer(c, X0, X1, z0, z1, CH, ceil, cove='#fff4e0'):
    o = c.poly([(X0, CH, z0), (X1, CH, z0), (X1, CH, z1), (X0, CH, z1)], ceil)
    ix0, ix1, iz0, iz1 = X0 + 50, X1 - 50, z0 + 60, z1 - 40
    o += c.poly([(ix0, CH - 14, iz0), (ix1, CH - 14, iz0), (ix1, CH, iz0), (ix0, CH, iz0)], shade(ceil, -.08))
    o += c.poly([(ix0, CH - 14, iz0), (ix0, CH - 14, iz1), (ix0, CH, iz1), (ix0, CH, iz0)], shade(ceil, -.12))
    o += c.poly([(ix1, CH - 14, iz0), (ix1, CH - 14, iz1), (ix1, CH, iz1), (ix1, CH, iz0)], shade(ceil, -.12))
    # cove light lines
    o += c.line((ix0, CH - 14, iz0), (ix1, CH - 14, iz0), cove, 2) + c.line((ix0, CH - 14, iz0), (ix0, CH - 14, iz1), cove, 2) + c.line((ix1, CH - 14, iz0), (ix1, CH - 14, iz1), cove, 2)
    o += blur(c.line((ix0, CH - 10, iz0), (ix1, CH - 10, iz0), cove, 10, 'opacity=".5"'), 'soft')
    # inner panels with bead mouldings
    for i in range(3):
        px0 = ix0 + 10 + i * (ix1 - ix0 - 20) / 3
        px1 = px0 + (ix1 - ix0 - 20) / 3 - 8
        q = [c.p(px0, CH, iz0 + 15), c.p(px1, CH, iz0 + 15), c.p(px1, CH, iz1 - 15), c.p(px0, CH, iz1 - 15)]
        o += f'<path d="{P(q)}" fill="none" stroke="{shade(ceil,-.1)}" stroke-width="1.1"/>'
    return o

def people(c, xl, zl, xr, zr):
    cl = cast.client()
    t = cast.tawan('pro', bag=False, phone=False, tape=True)
    o = c.feet(xl, zl) + c.person(cl, xl, zl, {'mouth': 'grin', 'eye': 'happy', 'brow': (-4, -3), 'blush': True}, 160)
    o += c.feet(xr, zr) + c.person(t, xr, zr, {'mouth': 'proud', 'lid': .25, 'look': (-1.2, 0), 'brow': (-2, -1.5)})
    return o

# ============================================================ OPTION H1 · Ivory, marble & violet velvet (TV wall)
def house1():
    c = Cam(hy=290, f=520, h=160)
    X0, X1, D, CH = -250, 250, 480, 310
    wall, wall_s, ceil = '#e9e1d5', '#d8cebf', '#f3eee6'
    o = ceiling_coffer(c, X0, X1, 1, D, CH, ceil)
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], wall_s)
    o += c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], wall_s)
    o += c.rect(X0, 0, X1, CH, D, wall)
    o += chevron_floor(c, X0, X1, 30, D, '#a87a4e', '#7d5636')
    # AO + skirting + cornice
    for a, b in [((X0, 0, 30), (X0, 0, D)), ((X1, 0, 30), (X1, 0, D)), ((X0, 0, D), (X1, 0, D)), ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D))]:
        o += c.line(a, b, '#6a5a4a', 7, 'opacity=".22" filter="url(#ao)"')
    o += c.rect(X0, 0, X1, 12, D - .3, '#f6f2ec') + c.rect(X0, 11, X1, 13, D - .35, '#d9d0c3')
    ca, cb = c.p(X0, CH, D - .3), c.p(X1, CH, D - .3)
    o += cornice(ca[0], cb[0], ca[1], c.k(D) * 2.2, wall, ceil)
    for X in (X0, X1):
        o += c.poly([(X, CH - 22, 1), (X, CH, 1), (X, CH, D), (X, CH - 22, D)], '#f3eee6')
        o += c.poly([(X, CH - 24, 1), (X, CH - 22, 1), (X, CH - 22, D), (X, CH - 24, D)], '#d6cdbf')
    # side walls: tall French windows + lilac-greige drapes
    for X in (X0, X1):
        o += side_window(c, X + (.5 if X < 0 else -.5), 190, 360, 10, 250, '#dcebf3', '#c9bcd6')
    # back wall mouldings outside the joinery
    for x0_, x1_ in ((-245, -215), (215, 245)):
        a, b = c.p(x0_, 270, D - .5), c.p(x1_, 30, D - .5)
        o += moulding_panel(a[0], a[1], b[0] - a[0], b[1] - a[1], wall)
    # central TV wall: book-matched marble slab framed by mouldings
    a, b = c.p(-95, 275, D - 1), c.p(95, 0, D - 1)
    o += c.rect(-104, 0, 104, 284, D - .8, '#f6f2ec')
    o += marble(a[0], a[1], b[0] - a[0], b[1] - a[1], '#f1ece6', '#b9aea3', 5)
    o += f'<path d="M {(a[0]+b[0])/2:.1f},{a[1]:.1f} L {(a[0]+b[0])/2:.1f},{b[1]:.1f}" stroke="#d8cfc5" stroke-width=".8"/>'
    o += moulding_panel(a[0], a[1], b[0] - a[0], b[1] - a[1], '#f6f2ec', inset=False, depth=1.3)
    # TV (black glass, thin brass frame) + floating marble console
    o += c.rect(-72, 108, 72, 190, D - 2, '#1d1e22') + c.rect(-72, 108, 72, 109.5, D - 2.1, BRASS)
    ta, tb = c.p(-72, 190, D - 2), c.p(72, 108, D - 2)
    o += f'<path d="M {ta[0]+20:.1f},{ta[1]:.1f} L {ta[0]+50:.1f},{ta[1]:.1f} L {ta[0]+20:.1f},{tb[1]:.1f} L {ta[0]-10:.1f},{tb[1]:.1f} Z" fill="#fff" opacity=".06"/>'
    o += c.contact(-85, 85, D - 46, D - 2, .25)
    o += c.box(-85, 85, 32, 52, D - 42, D - 2, '#e9e2d8', top='#f4efe8')
    for i in range(3):
        o += c.rect(-83 + i * 56, 35, -31 + i * 56, 49, D - 42.1, '#efe8de') + c.rect(-60 + i * 56, 41, -54 + i * 56, 42.5, D - 42.2, BRASS)
    vp = c.p(-60, 52, D - 22); o += f'<path d="M {vp[0]-5:.1f},{vp[1]:.1f} C {vp[0]-9:.1f},{vp[1]-14:.1f} {vp[0]+9:.1f},{vp[1]-14:.1f} {vp[0]+5:.1f},{vp[1]:.1f} Z" fill="{VIOLET}"/>'
    bp_ = c.p(60, 52, D - 22); o += ''.join(f'<rect x="{bp_[0]-8+i*3:.1f}" y="{bp_[1]-12:.1f}" width="2.6" height="12" fill="{col}"/>' for i, col in enumerate([LILAC, '#f4f3ef', VIOLET, '#e8dcc6', LILAC]))
    # flanking arched display cabinets
    for x0_, x1_, sd in ((-205, -112, 3), (112, 205, 4)):
        o += arched_cabinet(c, x0_, x1_, D - .5, wall, '#f3eee6', '#e9dccb', '#cfe0ea', [LILAC, VIOLET, '#f4f3ef', '#d9c7a8', '#c5c8cc'], sd)
    # chandelier + table lamps
    ch = c.p(0, CH - 14, 300)
    o += chandelier(ch[0], ch[1], c.k(300) * 1.05, 10, '#d6c08f')
    # rug (ivory, lilac border)
    o += c.flat(.3, -175, 175, 290, 420, '#efe8dc') + c.flat(.35, -165, 165, 298, 412, '#f5f0e7')
    for zz in (298, 406):
        o += c.poly([(-165, .4, zz), (165, .4, zz), (165, .4, zz + 6), (-165, .4, zz + 6)], VIOLET)
    for xx in (-165, 159):
        o += c.flat(.4, xx, xx + 6, 298, 412, VIOLET)
    # mid-ground: violet bergères + marble coffee table, people
    bl = c.p(-150, 0, 360); o += bergere(bl[0], bl[1], c.k(360), VIOLET)
    br = c.p(150, 0, 360); o += bergere(br[0], br[1], c.k(360), VIOLET)
    t_, ta_ = coffee_table(c, 0, 345, 46)
    o += t_
    o += f'<rect x="{ta_[0]-14:.1f}" y="{ta_[1]-6:.1f}" width="16" height="5" fill="{VIOLET}"/><rect x="{ta_[0]-12:.1f}" y="{ta_[1]-9:.1f}" width="14" height="3" fill="#f4f3ef"/>'
    o += f'<path d="M {ta_[0]+12:.1f},{ta_[1]-2:.1f} q 6,-10 12,0 Z" fill="#c5c8cc"/>' + ''.join(f'<circle cx="{ta_[0]+15+i*3:.1f}" cy="{ta_[1]-6:.1f}" r="2.2" fill="{["#f5cd48", "#b7a3e3", "#f4f3ef"][i]}"/>' for i in range(3))
    o += people(c, -62, 250, 66, 262)
    # light: window daylight beams + chandelier warmth
    win = [(X0, 250, 200), (X0, 250, 350), (X0, 40, 350), (X0, 40, 200)]
    patch, beam, _ = sun_through(c, win, (1.0, -.7, .3), col='#fff6e6', beam_op=.12, patch_op=.4)
    o += patch + beam + glow(ch[0], ch[1] + 80, 160, '#fff2d8', .18)
    # foreground: back of an ivory tufted floating sofa (sharp) with lilac/violet cushions
    s_ = c.k(140)
    o += sofa_back(270, 990, 500, 58 * s_ * .8, s_ * .55, '#e6dccd', BRASS, [VIOLET, LILAC])
    o += motes((30, 200, 260, 600), 70, 4, '#fff8ea', avoid=(170, 280, 380, 470))
    return frame(o, ('ว้าย… สวยกว่าที่คิดไว้อีกค่ะ!', "Wow… it's even better than I imagined!"), label='บ้านลูกค้า H1', vig=.26)

# ============================================================ OPTION H2 · Lilac salon, marble fireplace & butter velvet
def house2():
    c = Cam(hy=290, f=520, h=160)
    X0, X1, D, CH = -250, 250, 480, 320
    wall, wall_s, ceil = '#d9d3df', '#cfc8d6', '#f5f2f0'
    trim = '#f7f4ef'
    o = ceiling_coffer(c, X0, X1, 1, D, CH, ceil)
    o += c.poly([(X0, 0, 1), (X0, CH, 1), (X0, CH, D), (X0, 0, D)], wall_s)
    o += c.poly([(X1, 0, 1), (X1, CH, 1), (X1, CH, D), (X1, 0, D)], wall_s)
    o += c.rect(X0, 0, X1, CH, D, wall)
    o += checker_floor(c, X0, X1, 30, D, '#f2efe9', '#8d8a93', 45)
    for a, b in [((X0, 0, 30), (X0, 0, D)), ((X1, 0, 30), (X1, 0, D)), ((X0, 0, D), (X1, 0, D)), ((X0, 0, D), (X0, CH, D)), ((X1, 0, D), (X1, CH, D))]:
        o += c.line(a, b, '#4a4458', 7, 'opacity=".22" filter="url(#ao)"')
    o += c.rect(X0, 0, X1, 14, D - .3, trim) + c.rect(X0, 13, X1, 15, D - .35, '#c9c2cf')
    # dado rail + wall panels (white mouldings on lilac-grey)
    o += c.rect(X0, 92, X1, 96, D - .4, trim)
    for x0_, x1_ in ((-245, -218), (218, 245)):
        for y0_, y1_ in ((20, 86), (104, 280)):
            a, b = c.p(x0_, y1_, D - .5), c.p(x1_, y0_, D - .5)
            o += moulding_panel(a[0], a[1], b[0] - a[0], b[1] - a[1], wall, line=trim)
    ca, cb = c.p(X0, CH, D - .3), c.p(X1, CH, D - .3)
    o += cornice(ca[0], cb[0], ca[1], c.k(D) * 2.4, trim, ceil, 6)
    for X in (X0, X1):
        o += c.poly([(X, CH - 24, 1), (X, CH, 1), (X, CH, D), (X, CH - 24, D)], trim)
        o += side_window(c, X + (.5 if X < 0 else -.5), 190, 360, 10, 262, '#dcebf3', '#f1ece2')
        o += c.poly([(X, 92, 1), (X, 96, 1), (X, 96, 190), (X, 92, 190)], trim)
    # marble fireplace with overmantel mirror (gilt hairline frame)
    o += c.contact(-80, 80, D - 30, D, .3)
    a, b = c.p(-80, 118, D - 18), c.p(80, 0, D - 18)
    o += c.box(-80, 80, 0, 118, D - 18, D - 1, '#efebe6', top='#f7f4f0')
    o += marble(a[0], a[1], b[0] - a[0], b[1] - a[1], '#f0ece7', '#a9a3a8', 9)
    o += c.box(-88, 88, 118, 126, D - 24, D - 1, '#f3efea', top='#faf8f5')
    fa, fb = c.p(-44, 86, D - 18.2), c.p(44, 8, D - 18.2)
    o += f'<path d="M {fa[0]:.1f},{fb[1]:.1f} L {fa[0]:.1f},{fa[1]+12:.1f} Q {fa[0]:.1f},{fa[1]:.1f} {fa[0]+12:.1f},{fa[1]:.1f} L {fb[0]-12:.1f},{fa[1]:.1f} Q {fb[0]:.1f},{fa[1]:.1f} {fb[0]:.1f},{fa[1]+12:.1f} L {fb[0]:.1f},{fb[1]:.1f} Z" fill="#2c2a30"/>'
    o += glow((fa[0] + fb[0]) / 2, fb[1] - 14, 50, '#ffc98a', .45)
    for i in range(5):
        fx = fa[0] + 18 + i * (fb[0] - fa[0] - 36) / 4
        o += f'<path d="M {fx:.1f},{fb[1]-6:.1f} q {-6:.1f},{-14:.1f} 0,{-26-(i%2)*8:.1f} q {7:.1f},{14:.1f} 0,{26+(i%2)*8:.1f} Z" fill="#ffcf7a" opacity=".85"/>'
    ma, mb = c.p(-62, 262, D - 1.2), c.p(62, 136, D - 1.2)
    o += f'<rect x="{ma[0]:.1f}" y="{ma[1]:.1f}" width="{mb[0]-ma[0]:.1f}" height="{mb[1]-ma[1]:.1f}" fill="#cfd8de" stroke="{BRASS}" stroke-width="2"/>'
    o += clip(ma[0], ma[1], mb[0] - ma[0], mb[1] - ma[1], f'<rect x="{ma[0]:.1f}" y="{ma[1]:.1f}" width="{mb[0]-ma[0]:.1f}" height="{mb[1]-ma[1]:.1f}" fill="#e7ecef"/><path d="M {ma[0]+20:.1f},{mb[1]:.1f} L {ma[0]+60:.1f},{ma[1]:.1f} L {ma[0]+80:.1f},{ma[1]:.1f} L {ma[0]+40:.1f},{mb[1]:.1f} Z" fill="#fff" opacity=".45"/>' + blur(chandelier((ma[0] + mb[0]) / 2, ma[1] - 20, .55, 8, '#d6c08f'), 'dofS'))
    # mantel objects: candlesticks, lilac vase, small books
    for xx in (-70, 70):
        cp = c.p(xx, 126, D - 12)
        o += f'<rect x="{cp[0]-1.2:.1f}" y="{cp[1]-22:.1f}" width="2.4" height="22" fill="{BRASS}"/><rect x="{cp[0]-1:.1f}" y="{cp[1]-34:.1f}" width="2" height="12" fill="#fbf7ee"/>'
    vp = c.p(-30, 126, D - 12); o += f'<path d="M {vp[0]-5:.1f},{vp[1]:.1f} C {vp[0]-10:.1f},{vp[1]-16:.1f} {vp[0]+10:.1f},{vp[1]-16:.1f} {vp[0]+5:.1f},{vp[1]:.1f} Z" fill="{LILAC}"/>'
    o += ''.join(f'<circle cx="{vp[0]+dx:.1f}" cy="{vp[1]-20-abs(dx)*.4:.1f}" r="3" fill="#f4f3ef"/>' for dx in (-6, -2, 3, 7))
    bp_ = c.p(32, 126, D - 12); o += ''.join(f'<rect x="{bp_[0]-6+i*3:.1f}" y="{bp_[1]-10:.1f}" width="2.6" height="10" fill="{col}"/>' for i, col in enumerate([VIOLET, '#f4f3ef', BUTTER, LILAC]))
    # flanking arched bookcases (white, butter-yellow backs)
    for x0_, x1_, sd in ((-205, -105, 6), (105, 205, 7)):
        o += arched_cabinet(c, x0_, x1_, D - .5, wall, trim, BUTTER, '#ffffff', [VIOLET, LILAC, '#f4f3ef', '#c5c8cc', '#292b30'], sd, '#fff6e0')
    # chandelier
    ch = c.p(0, CH - 14, 300)
    o += chandelier(ch[0], ch[1], c.k(300) * 1.05, 10, '#d6c08f')
    # rug: lilac with ivory border
    o += c.flat(.3, -175, 175, 290, 420, '#f2efe9') + c.flat(.35, -165, 165, 298, 412, '#cbbfe0')
    o += c.flat(.4, -150, 150, 308, 402, '#f2efe9')
    # bergères in ivory with violet cushions, marble table
    bl = c.p(-150, 0, 360); o += bergere(bl[0], bl[1], c.k(360), '#3a3a42', '#f7f2ea')
    br = c.p(150, 0, 360); o += bergere(br[0], br[1], c.k(360), '#3a3a42', '#f7f2ea')
    for b_ in (bl, br):
        k_ = c.k(360); o += f'<ellipse cx="{b_[0]:.1f}" cy="{b_[1]-40*k_:.1f}" rx="{12*k_:.1f}" ry="{8*k_:.1f}" fill="{BUTTER}"/>'
    t_, ta_ = coffee_table(c, 0, 345, 46, '#f1eeea', '#8f8a90')
    o += t_ + f'<path d="M {ta_[0]-14:.1f},{ta_[1]-2:.1f} q 10,-14 22,0 Z" fill="{BRASS}"/>' + ''.join(f'<circle cx="{ta_[0]-10+i*5:.1f}" cy="{ta_[1]-6:.1f}" r="2.6" fill="{["#b7a3e3", "#f4f3ef", "#7755c7"][i]}"/>' for i in range(3))
    # floor lamps flanking the fireplace (soft)
    for xx in (-98, 98):
        lp = c.p(xx, 0, D - 30); kk = c.k(D - 30)
        o += f'<rect x="{lp[0]-.8*kk:.1f}" y="{lp[1]-150*kk:.1f}" width="{1.6*kk:.1f}" height="{150*kk:.1f}" fill="{BRASS}"/>' + table_lamp(lp[0], lp[1] - 140 * kk, kk, BRASS, '#f7f1e6')
    o += people(c, -62, 250, 66, 262)
    win = [(X1, 262, 200), (X1, 262, 350), (X1, 40, 350), (X1, 40, 200)]
    patch, beam, _ = sun_through(c, win, (-1.0, -.7, .3), col='#fff6e6', beam_op=.12, patch_op=.4)
    o += patch + beam + glow(ch[0], ch[1] + 80, 160, '#fff2d8', .18)
    # foreground: back of a butter-yellow velvet floating sofa, lilac/ivory cushions
    s_ = c.k(140)
    o += sofa_back(270, 990, 500, 58 * s_ * .8, s_ * .55, '#e8d27e', '#f7f4ef', [LILAC, '#3a3a42'])
    o += motes((280, 200, 520, 600), 70, 6, '#fff8ea', avoid=(170, 280, 380, 470))
    return frame(o, ('ว้าย… สวยกว่าที่คิดไว้อีกค่ะ!', "Wow… it's even better than I imagined!"), label='บ้านลูกค้า H2', vig=.26)

SHOTS = [('H1', 'บ้านลูกค้า · Ivory & Marble (ผนังทีวีหินอ่อน)', 'ฉากเฉลยบ้านเสร็จ', house1),
         ('H2', 'บ้านลูกค้า · Lilac Salon (เตาผิงหินอ่อน)', 'ฉากเฉลยบ้านเสร็จ', house2)]
