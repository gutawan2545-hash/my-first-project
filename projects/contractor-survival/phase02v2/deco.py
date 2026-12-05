# Shared decor pieces for the v2 environments: signature palette, metals, concrete, posters, designer furniture,
# and classic mouldings. Screen-space pieces anchor bottom-centre at (x, y) with s = px per cm.
import random, math
from env import uid, grad, rgrad, shade, mix, T, EN, TH, P, clip, glow

VIOLET, LILAC, YELLOW, BUTTER, SILVER, OFF, CHAR = '#7755C7', '#B7A3E3', '#F5CD48', '#F1E8AE', '#C5C8CC', '#F4F3EF', '#292B30'

def chrome(vertical=True, base=SILVER):
    """chrome / stainless gradient (banded reflections)"""
    stops = [(0, shade(base, -.35), 1), (.18, '#ffffff', 1), (.32, shade(base, .1), 1), (.55, shade(base, -.25), 1), (.78, '#f4f6f8', 1), (1, shade(base, -.3), 1)]
    return grad(stops, 0, 0, 1, 0) if vertical else grad(stops, 0, 0, 0, 1)

def tube(x0, y0, x1, y1, w, gid):
    """metal tube between two screen points"""
    return f'<path d="M {x0:.1f},{y0:.1f} L {x1:.1f},{y1:.1f}" stroke="url(#{gid})" stroke-width="{w:.1f}" stroke-linecap="round"/>'

def concrete(x, y, w, h, base='#cdced0', seed=1, ties=True, seams=True, step=46):
    """board-formed / precast concrete: mottling, panel seams, tie holes (screen space)"""
    r = random.Random(seed)
    out = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{base}"/>'
    for i in range(int(w * h / 900)):
        cx, cy = x + r.uniform(0, w), y + r.uniform(0, h)
        out += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r.uniform(6,30):.1f}" ry="{r.uniform(4,16):.1f}" fill="{shade(base, r.uniform(-.12,.1))}" opacity=".45" filter="url(#soft)"/>'
    if seams:
        xs = x
        while xs < x + w:
            out += f'<path d="M {xs:.1f},{y:.1f} L {xs:.1f},{y+h:.1f}" stroke="{shade(base,-.14)}" stroke-width=".8"/>'
            xs += step * 2
        ys = y
        while ys < y + h:
            out += f'<path d="M {x:.1f},{ys:.1f} L {x+w:.1f},{ys:.1f}" stroke="{shade(base,-.14)}" stroke-width=".8"/>'
            ys += step
    if ties:
        for i in range(int(w / step * 2)):
            for j in range(int(h / step)):
                cx, cy = x + step * .5 + i * step, y + step * .5 + j * step
                if cx < x + w and cy < y + h:
                    out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.5" fill="{shade(base,-.28)}"/><circle cx="{cx-.4:.1f}" cy="{cy-.4:.1f}" r=".7" fill="{shade(base,.2)}"/>'
    return clip(x, y, w, h, out)

def poster(x, y, w, h, kind=0, frame=CHAR):
    """contemporary graphic posters in the signature colours (screen space, top-left)"""
    o = f'<rect x="{x+2:.1f}" y="{y+3:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#000" opacity=".18" filter="url(#soft2)"/>'
    o += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{frame}"/>'
    ix, iy, iw, ih = x + w * .05, y + w * .05, w * .9, h - w * .1
    if kind == 0:   # big violet circle + yellow bar + type
        inner = (f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{OFF}"/><circle cx="{ix+iw*.58}" cy="{iy+ih*.38}" r="{iw*.36}" fill="{VIOLET}"/>'
                 f'<rect x="{ix}" y="{iy+ih*.62}" width="{iw*.7}" height="{ih*.08}" fill="{YELLOW}"/>'
                 + T(ix + iw * .06, iy + ih * .86, 'FORM', iw * .2, CHAR, 800, 'start', EN) + T(ix + iw * .06, iy + ih * .96, 'FOLLOWS FUN', iw * .085, CHAR, 700, 'start', EN))
    elif kind == 1:  # yellow field, stacked arches
        inner = f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{YELLOW}"/>'
        for k in range(4):
            r_ = iw * (.42 - k * .09)
            inner += f'<path d="M {ix+iw/2-r_:.1f},{iy+ih*.8:.1f} L {ix+iw/2-r_:.1f},{iy+ih*.42:.1f} A {r_:.1f},{r_:.1f} 0 0 1 {ix+iw/2+r_:.1f},{iy+ih*.42:.1f} L {ix+iw/2+r_:.1f},{iy+ih*.8:.1f} Z" fill="{[VIOLET, LILAC, OFF, CHAR][k]}"/>'
        inner += T(ix + iw / 2, iy + ih * .93, 'ARCH · 2026', iw * .09, CHAR, 700, 'middle', EN)
    elif kind == 2:  # charcoal, lilac grid plan
        inner = f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{CHAR}"/>'
        for k in range(1, 6):
            inner += f'<path d="M {ix+iw*k/6:.1f},{iy:.1f} L {ix+iw*k/6:.1f},{iy+ih:.1f} M {ix:.1f},{iy+ih*k/6:.1f} L {ix+iw:.1f},{iy+ih*k/6:.1f}" stroke="{LILAC}" stroke-width=".5" opacity=".5"/>'
        inner += f'<rect x="{ix+iw*.2:.1f}" y="{iy+ih*.2:.1f}" width="{iw*.45:.1f}" height="{ih*.3:.1f}" fill="none" stroke="{YELLOW}" stroke-width="1.6"/><circle cx="{ix+iw*.65:.1f}" cy="{iy+ih*.66:.1f}" r="{iw*.16:.1f}" fill="{VIOLET}"/>'
    else:            # lilac, chair silhouette
        inner = (f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{LILAC}"/>'
                 f'<path d="M {ix+iw*.3:.1f},{iy+ih*.7:.1f} C {ix+iw*.3:.1f},{iy+ih*.3:.1f} {ix+iw*.7:.1f},{iy+ih*.3:.1f} {ix+iw*.7:.1f},{iy+ih*.55:.1f} L {ix+iw*.7:.1f},{iy+ih*.7:.1f} Z" fill="{VIOLET}"/>'
                 f'<path d="M {ix+iw*.34:.1f},{iy+ih*.7:.1f} L {ix+iw*.3:.1f},{iy+ih*.84:.1f} M {ix+iw*.66:.1f},{iy+ih*.7:.1f} L {ix+iw*.7:.1f},{iy+ih*.84:.1f}" stroke="{CHAR}" stroke-width="1.4"/>'
                 + T(ix + iw * .08, iy + ih * .14, 'CHAIR NO.7', iw * .1, CHAR, 800, 'start', EN))
    return o + clip(ix, iy, iw, ih, inner)

def shell_chair(x, y, s, col=VIOLET, seat_h=45):
    """moulded shell chair on a chrome sled base, front view"""
    gid, g = chrome(False)
    d, l = shade(col, -.22), shade(col, .2)
    out = g + f'<ellipse cx="{x+3*s:.1f}" cy="{y:.1f}" rx="{30*s:.1f}" ry="{4*s:.1f}" fill="#1e1c22" opacity=".3" filter="url(#soft2)"/>'
    out += tube(x - 22 * s, y, x - 16 * s, y - seat_h * s, 2.2 * s, gid) + tube(x + 22 * s, y, x + 16 * s, y - seat_h * s, 2.2 * s, gid) + tube(x - 24 * s, y, x + 24 * s, y, 2 * s, gid)
    out += (f'<path d="M {x-26*s:.1f},{y-(seat_h-2)*s:.1f} C {x-30*s:.1f},{y-(seat_h+40)*s:.1f} {x+30*s:.1f},{y-(seat_h+40)*s:.1f} {x+26*s:.1f},{y-(seat_h-2)*s:.1f} '
            f'C {x+14*s:.1f},{y-(seat_h-8)*s:.1f} {x-14*s:.1f},{y-(seat_h-8)*s:.1f} {x-26*s:.1f},{y-(seat_h-2)*s:.1f} Z" fill="{col}"/>'
            f'<path d="M {x-26*s:.1f},{y-(seat_h-2)*s:.1f} C {x-30*s:.1f},{y-(seat_h+40)*s:.1f} {x-4*s:.1f},{y-(seat_h+36)*s:.1f} {x:.1f},{y-(seat_h+33)*s:.1f} C {x-12*s:.1f},{y-(seat_h+20)*s:.1f} {x-16*s:.1f},{y-(seat_h+4)*s:.1f} {x-14*s:.1f},{y-(seat_h-6)*s:.1f} Z" fill="{l}"/>'
            f'<path d="M {x-22*s:.1f},{y-(seat_h+2)*s:.1f} C {x-12*s:.1f},{y-(seat_h+8)*s:.1f} {x+12*s:.1f},{y-(seat_h+8)*s:.1f} {x+22*s:.1f},{y-(seat_h+2)*s:.1f} C {x+12*s:.1f},{y-(seat_h-6)*s:.1f} {x-12*s:.1f},{y-(seat_h-6)*s:.1f} {x-22*s:.1f},{y-(seat_h+2)*s:.1f} Z" fill="{d}"/>')
    return out

def lounge_chair(x, y, s, col=YELLOW, leg=CHAR):
    """rounded upholstered lounge chair (bouclé), front view, 80 cm wide"""
    d, l = shade(col, -.2), shade(col, .22)
    o = f'<ellipse cx="{x+4*s:.1f}" cy="{y:.1f}" rx="{46*s:.1f}" ry="{6*s:.1f}" fill="#1e1c22" opacity=".3" filter="url(#soft)"/>'
    o += f'<rect x="{x-30*s:.1f}" y="{y-12*s:.1f}" width="{4*s:.1f}" height="{12*s:.1f}" fill="{leg}"/><rect x="{x+26*s:.1f}" y="{y-12*s:.1f}" width="{4*s:.1f}" height="{12*s:.1f}" fill="{leg}"/>'
    o += f'<path d="M {x-40*s:.1f},{y-12*s:.1f} L {x+40*s:.1f},{y-12*s:.1f} C {x+46*s:.1f},{y-12*s:.1f} {x+46*s:.1f},{y-70*s:.1f} {x+30*s:.1f},{y-76*s:.1f} C {x+10*s:.1f},{y-84*s:.1f} {x-10*s:.1f},{y-84*s:.1f} {x-30*s:.1f},{y-76*s:.1f} C {x-46*s:.1f},{y-70*s:.1f} {x-46*s:.1f},{y-12*s:.1f} {x-40*s:.1f},{y-12*s:.1f} Z" fill="{col}"/>'
    o += f'<path d="M {x-30*s:.1f},{y-76*s:.1f} C {x-46*s:.1f},{y-70*s:.1f} {x-46*s:.1f},{y-12*s:.1f} {x-40*s:.1f},{y-12*s:.1f} L {x-30*s:.1f},{y-12*s:.1f} C {x-34*s:.1f},{y-40*s:.1f} {x-32*s:.1f},{y-64*s:.1f} {x-20*s:.1f},{y-78*s:.1f} Z" fill="{l}"/>'
    o += f'<path d="M {x-28*s:.1f},{y-44*s:.1f} C {x-20*s:.1f},{y-50*s:.1f} {x+20*s:.1f},{y-50*s:.1f} {x+28*s:.1f},{y-44*s:.1f} L {x+30*s:.1f},{y-22*s:.1f} L {x-30*s:.1f},{y-22*s:.1f} Z" fill="{d}"/>'
    o += f'<path d="M {x-30*s:.1f},{y-24*s:.1f} L {x+30*s:.1f},{y-24*s:.1f} C {x+32*s:.1f},{y-34*s:.1f} {x+26*s:.1f},{y-40*s:.1f} {x:.1f},{y-40*s:.1f} C {x-26*s:.1f},{y-40*s:.1f} {x-32*s:.1f},{y-34*s:.1f} {x-30*s:.1f},{y-24*s:.1f} Z" fill="{l}"/>'
    # bouclé texture
    r = random.Random(int(x))
    for i in range(70):
        px, py = x + r.uniform(-38, 38) * s, y - r.uniform(14, 74) * s
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{.7*s:.1f}" fill="{d}" opacity=".35"/>'
    return o

def cone_pendant(x, y, s, col=YELLOW, drop=60):
    """spun-metal cone pendant; (x, y) = ceiling attachment"""
    d = shade(col, -.25)
    by = y + drop * s
    return (f'<path d="M {x:.1f},{y:.1f} L {x:.1f},{by:.1f}" stroke="{CHAR}" stroke-width="{.5*s:.2f}"/>'
            f'<path d="M {x-3*s:.1f},{by:.1f} L {x+3*s:.1f},{by:.1f} L {x+20*s:.1f},{by+24*s:.1f} L {x-20*s:.1f},{by+24*s:.1f} Z" fill="{col}"/>'
            f'<path d="M {x-3*s:.1f},{by:.1f} L {x:.1f},{by:.1f} L {x-6*s:.1f},{by+24*s:.1f} L {x-20*s:.1f},{by+24*s:.1f} Z" fill="{shade(col,.25)}"/>'
            f'<path d="M {x+8*s:.1f},{by+6*s:.1f} L {x+20*s:.1f},{by+24*s:.1f} L {x+12*s:.1f},{by+24*s:.1f} Z" fill="{d}"/>'
            f'<ellipse cx="{x:.1f}" cy="{by+24*s:.1f}" rx="{19*s:.1f}" ry="{3*s:.1f}" fill="#fff8dc"/>' + glow(x, by + 26 * s, 60 * s, '#fff4cc', .45)), (x, by + 26 * s)

def task_lamp(x, y, s, col=VIOLET):
    """articulated desk lamp, base at (x, y)"""
    d = shade(col, -.2)
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{9*s:.1f}" ry="{2.4*s:.1f}" fill="{d}"/>'
            f'<path d="M {x:.1f},{y:.1f} L {x+6*s:.1f},{y-30*s:.1f} L {x+26*s:.1f},{y-42*s:.1f}" stroke="{col}" stroke-width="{1.6*s:.1f}" fill="none" stroke-linejoin="round"/>'
            f'<circle cx="{x+6*s:.1f}" cy="{y-30*s:.1f}" r="{1.6*s:.1f}" fill="{CHAR}"/>'
            f'<path d="M {x+22*s:.1f},{y-46*s:.1f} L {x+34*s:.1f},{y-40*s:.1f} L {x+36*s:.1f},{y-28*s:.1f} L {x+18*s:.1f},{y-34*s:.1f} Z" fill="{col}"/>'
            f'<ellipse cx="{x+27*s:.1f}" cy="{y-31*s:.1f}" rx="{9*s:.1f}" ry="{2.4*s:.1f}" fill="#fff8dc" transform="rotate(18 {x+27*s:.1f} {y-31*s:.1f})"/>'
            + glow(x + 27 * s, y - 25 * s, 40 * s, '#fff4d6', .5))

def arch_model(x, y, s, glass=True):
    """white architectural massing model on a plinth with an acrylic cover"""
    o = f'<ellipse cx="{x+3*s:.1f}" cy="{y:.1f}" rx="{34*s:.1f}" ry="{4*s:.1f}" fill="#1e1c22" opacity=".3" filter="url(#soft2)"/>'
    o += f'<rect x="{x-30*s:.1f}" y="{y-90*s:.1f}" width="{60*s:.1f}" height="{90*s:.1f}" fill="{CHAR}"/><rect x="{x-30*s:.1f}" y="{y-90*s:.1f}" width="{8*s:.1f}" height="{90*s:.1f}" fill="#3a3c42"/>'
    o += f'<rect x="{x-32*s:.1f}" y="{y-93*s:.1f}" width="{64*s:.1f}" height="{4*s:.1f}" fill="#3a3c42"/>'
    base = y - 93 * s
    blocks = [(-24, 18, 22, '#ffffff'), (-6, 14, 40, '#f4f3ef'), (8, 16, 28, '#ffffff'), (-14, 10, 12, LILAC), (14, 6, 10, YELLOW)]
    for bx, bw, bh, col in blocks:
        o += f'<rect x="{x+bx*s:.1f}" y="{base-bh*s:.1f}" width="{bw*s:.1f}" height="{bh*s:.1f}" fill="{col}"/><rect x="{x+(bx+bw-3)*s:.1f}" y="{base-bh*s:.1f}" width="{3*s:.1f}" height="{bh*s:.1f}" fill="#d9dbe0"/>'
        for k in range(int(bh / 4)):
            o += f'<rect x="{x+(bx+2)*s:.1f}" y="{base-bh*s+(2+k*4)*s:.1f}" width="{(bw-6)*s:.1f}" height="{.6*s:.1f}" fill="#c9ccd3"/>'
    if glass:
        o += f'<rect x="{x-30*s:.1f}" y="{base-48*s:.1f}" width="{60*s:.1f}" height="{48*s:.1f}" fill="#dfe9f2" opacity=".18" stroke="#ffffff" stroke-opacity=".7" stroke-width="{.5*s:.2f}"/>'
        o += f'<path d="M {x-24*s:.1f},{base-46*s:.1f} L {x-14*s:.1f},{base-4*s:.1f}" stroke="#fff" stroke-width="{1.4*s:.1f}" opacity=".5"/>'
    return o

def plant_pot(x, y, s, pot=YELLOW, kind='monstera', seed=1):
    from env import plant
    return plant(x, y, s, pot=pot, kind=kind, seed=seed, leaf='#3f8a5a', leaf2='#5aa86c')

# ---------------------------------------------------------------- classic interiors
def moulding_panel(x, y, w, h, wall, line=None, depth=1.0, inset=True):
    """picture-frame wall moulding (screen-space rect): highlight top/left, shadow bottom/right, inner bead"""
    hi, lo = shade(wall, .45), shade(wall, -.16)
    t = 2.2 * depth
    o = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{lo}" stroke-width="{t:.1f}"/>'
         f'<path d="M {x-t/2:.1f},{y+h:.1f} L {x-t/2:.1f},{y-t/2:.1f} L {x+w:.1f},{y-t/2:.1f}" stroke="{hi}" stroke-width="{t*.7:.1f}" fill="none"/>')
    if inset:
        o += f'<rect x="{x+t*2.4:.1f}" y="{y+t*2.4:.1f}" width="{w-t*4.8:.1f}" height="{h-t*4.8:.1f}" fill="none" stroke="{line or lo}" stroke-width="{t*.35:.1f}" opacity=".8"/>'
    return o

def cornice(x0, x1, y, s, wall, ceil, steps=5):
    """stepped crown moulding along a horizontal wall/ceiling junction (screen space)"""
    o = ''
    for i in range(steps):
        hgt = (2.5 + (i % 2) * 1.5) * s
        col = shade(wall, .35 - i * .09) if i % 2 == 0 else shade(wall, -.08 - i * .02)
        o += f'<rect x="{x0:.1f}" y="{y+i*3*s:.1f}" width="{x1-x0:.1f}" height="{hgt:.1f}" fill="{col}"/>'
    # dentil row
    n = int((x1 - x0) / (5 * s))
    for i in range(n):
        o += f'<rect x="{x0+i*5*s:.1f}" y="{y+steps*3*s:.1f}" width="{3*s:.1f}" height="{2.6*s:.1f}" fill="{shade(wall,.25)}"/>'
    return o

def chandelier(x, y, s, arms=8, metal='#d9c9a3', crystal='#ffffff'):
    """two-tier crystal chandelier, (x, y) = ceiling rose"""
    o = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{22*s:.1f}" ry="{4*s:.1f}" fill="{shade(metal,.3)}"/>'
    o += f'<path d="M {x:.1f},{y:.1f} L {x:.1f},{y+40*s:.1f}" stroke="{metal}" stroke-width="{1.2*s:.1f}"/>'
    cy = y + 70 * s
    o += glow(x, cy, 120 * s, '#fff3d8', .55)
    for tier, (r_, dy, n) in enumerate([(44, 0, arms), (26, -22, arms - 2)]):
        for i in range(n):
            a = math.pi * 2 * i / n
            ax, ay = x + math.cos(a) * r_ * s, cy + dy * s + math.sin(a) * r_ * .22 * s
            o += f'<path d="M {x:.1f},{cy+dy*s+8*s:.1f} Q {(x+ax)/2:.1f},{cy+dy*s+22*s:.1f} {ax:.1f},{ay:.1f}" stroke="{metal}" stroke-width="{.9*s:.1f}" fill="none"/>'
            o += f'<rect x="{ax-1.6*s:.1f}" y="{ay-10*s:.1f}" width="{3.2*s:.1f}" height="{10*s:.1f}" fill="#fffaf0"/><ellipse cx="{ax:.1f}" cy="{ay-12*s:.1f}" rx="{1.6*s:.1f}" ry="{2.6*s:.1f}" fill="#fff6d8"/>'
            o += glow(ax, ay - 12 * s, 8 * s, '#fff1c8', .8)
            for k in range(3):
                o += f'<path d="M {ax:.1f},{ay+2*s+k*5*s:.1f} l {-1.4*s:.1f},{2.4*s:.1f} l {1.4*s:.1f},{2.4*s:.1f} l {1.4*s:.1f},{-2.4*s:.1f} Z" fill="{crystal}" opacity="{.9-k*.2:.2f}"/>'
    # central column + crystal drops
    o += f'<path d="M {x-5*s:.1f},{cy-30*s:.1f} L {x+5*s:.1f},{cy-30*s:.1f} L {x+8*s:.1f},{cy+12*s:.1f} L {x-8*s:.1f},{cy+12*s:.1f} Z" fill="{metal}"/>'
    for i in range(9):
        dx = (i - 4) * 4 * s
        o += f'<path d="M {x+dx:.1f},{cy+12*s:.1f} l 0,{(10+abs(4-i)*-1.6+8)*s:.1f}" stroke="#ffffff" stroke-width="{.6*s:.2f}" opacity=".8"/><circle cx="{x+dx:.1f}" cy="{cy+(30-abs(4-i)*1.6)*s:.1f}" r="{1.3*s:.1f}" fill="#fff"/>'
    return o

def drape(x, ytop, ybot, w, col, folds=7, sheer=False):
    """full-height drape panel: vertical folds with light/shadow, puddling slightly on the floor (screen space)"""
    o = ''
    fw = w / folds
    for i in range(folds):
        c1 = shade(col, .18 if i % 2 == 0 else -.12)
        op = ' opacity=".55"' if sheer else ''
        o += f'<path d="M {x+i*fw:.1f},{ytop:.1f} C {x+i*fw+fw*.3:.1f},{ytop+(ybot-ytop)*.4:.1f} {x+i*fw-fw*.2:.1f},{ytop+(ybot-ytop)*.8:.1f} {x+i*fw+fw*.1:.1f},{ybot+4:.1f} L {x+(i+1)*fw+fw*.1:.1f},{ybot+4:.1f} C {x+(i+1)*fw-fw*.2:.1f},{ytop+(ybot-ytop)*.8:.1f} {x+(i+1)*fw+fw*.3:.1f},{ytop+(ybot-ytop)*.4:.1f} {x+(i+1)*fw:.1f},{ytop:.1f} Z" fill="{c1}"{op}/>'
    return o
