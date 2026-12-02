# The Cold Palace courtyard. courtyard(cam, stage, time) draws the whole compound.
# stage 0 before · 1 cleared · 2 roofs, walls, wood repaired · 3 garden and pond · 4 finished and dressed
# time: 'grey' (dim, cool) · 'day' (soft bright) · 'dusk' (lanterns lit)
import random, math
from world import *

def palette(stage, time):
    """v2: bright imperial palette. Red lacquer, painted teal beams with gold, green-glazed tiles, white marble."""
    new = stage >= 2
    if new:
        p = dict(wall='#f3e8d8', wall_s='#dccdb6', panel='#b23a30', col='#c0342c', col_l='#e05a46', beam='#2f7480', band='#e2b85a',
                 roof='#2f7a6c', roof_l='#4fa48e', roof_d='#1d544a', lattice='#b0302a', paper='#fdf8ef',
                 base='#f0ece4', base_s='#d3cdc2', step='#e6e1d6', lane='#c2463a')
    else:
        p = dict(wall='#cbbfb2', wall_s='#ad9f92', panel='#93594f', col='#94564c', col_l='#ad6c60', beam='#5c6c70', band='#9a8c72',
                 roof='#5b6a64', roof_l='#73847c', roof_d='#3e4a46', lattice='#83524a', paper='#d2c8ba',
                 base='#c2bdb2', base_s='#a39e94', step='#bab5ab', lane='#a8746a')
    p.update(ground='#ddd6c8' if stage >= 3 else ('#b9ae98' if stage >= 1 else '#ab9f86'),
             moss='#79b06c', grass='#82944f' if stage == 0 else '#8fa060')
    if time == 'dusk':
        p['paper'] = '#ffe0c2'
    return p

def sky(time):
    g = {'day': 'url(#skyDay)', 'grey': 'url(#skyGrey)', 'dusk': 'url(#skyDusk)'}[time]
    o = f'<rect width="540" height="960" fill="{g}"/>'
    if time == 'day':
        o += ('<g fill="#fff" opacity=".55" filter="url(#soft)"><ellipse cx="120" cy="120" rx="90" ry="18"/><ellipse cx="180" cy="104" rx="60" ry="16"/>'
              '<ellipse cx="420" cy="190" rx="80" ry="14"/></g>')
    if time == 'dusk':
        o += '<circle cx="420" cy="150" r="20" fill="#fbe9df" opacity=".85"/><circle cx="420" cy="150" r="60" fill="#fbe9df" opacity=".15" filter="url(#glow)"/>'
    return o

def far_bg(cam, time):
    """palace roofs and trees beyond the back wall, softly out of focus."""
    c = {'day': ('#5f8fb4', '#6f9e88'), 'grey': ('#8a8fa4', '#7f8a86'), 'dusk': ('#4a4a86', '#3c4a72')}[time]
    o = ''
    for x0, x1, z, h in ((-30, -12, 60, 9), (-8, 10, 70, 12), (12, 34, 58, 8)):
        o += poly(cam, [(x0, 0, z), (x1, 0, z), (x1, h, z), (x0, h, z)], c[1])
        o += poly(cam, [(x0 - 2, h, z), (x1 + 2, h, z), (x1, h + 3.5, z), (x0, h + 3.5, z)], c[0])
    r = random.Random(4)
    for i in range(16):
        x = -30 + i * 4 + r.uniform(-1, 1); z = 34 + r.uniform(0, 6)
        sx, sy = cam.p(x, 7 + r.uniform(0, 3), z); s = cam.scale(x, z, 3.2)
        o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{s:.0f}" ry="{s*0.9:.0f}" fill="{c[1]}"/>'
    # back compound wall
    o += poly(cam, [(-14, 0, 29), (14, 0, 29), (14, 3.2, 29), (-14, 3.2, 29)], mix(c[1], '#a49b96', .4))
    o += poly(cam, [(-14.4, 3.2, 28.8), (14.4, 3.2, 28.8), (14.4, 3.7, 29.2), (-14.4, 3.7, 29.2)], c[0])
    return f'<g filter="url(#dof2)">{o}</g>'

def tiles(cam, eave_l, eave_r, ridge_r, ridge_l, n, p, damaged=None, seed=1):
    c = (eave_l, eave_r, ridge_r, ridge_l)
    o = poly(cam, list(c), p['roof'])
    o += poly(cam, list(sub(c, 0, 0, 0.5, 1)), p['roof_l'], 'opacity=".5"')
    for i in range(1, n):
        u = i / n
        o += line(cam, quad_pt(c, u, 0), quad_pt(c, u, 1), p['roof_d'] if i % 2 else p['roof_l'], 1.1 if i % 2 else 0.7)
    for j in (0.33, 0.66):
        o += line(cam, quad_pt(c, 0, j), quad_pt(c, 1, j), p['roof_d'], 0.5, 'opacity=".5"')
    if damaged:
        r = random.Random(seed)
        for (u, v, du, dv) in damaged:
            o += poly(cam, list(sub(c, u, v, u + du, v + dv)), '#26222b')
            for k in range(3):
                uu = u + du * (k + 1) / 4
                o += line(cam, quad_pt(c, uu, v), quad_pt(c, uu, v + dv), '#6a4a3e', 1.2)
            # loose tiles scattered below the hole
            for k in range(3):
                a = quad_pt(c, u + r.uniform(0, du), max(0, v - r.uniform(0.02, 0.1)))
                sx, sy = cam.p(*a)
                o += f'<path d="M {sx:.0f},{sy:.0f} l 5,-2 l 3,3 l -5,2 Z" fill="#6c6872"/>'
    # eave tile ends
    for i in range(n * 2 + 1):
        a = quad_pt(c, i / (n * 2), 0)
        sx, sy = cam.p(*a); s = cam.scale(a[0], a[2], 0.09)
        o += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{max(.8,s):.1f}" fill="{p["roof_d"]}"/>'
    return o

def lattice_panel(cam, c, p, nu=4, nv=6, broken=False, seed=1):
    o = poly(cam, list(c), p['paper'])
    o += grid(cam, c, nu, nv, p['lattice'], 1.0)
    o += poly(cam, list(sub(c, 0, 0, 1, 0.04)), p['lattice']) + poly(cam, list(sub(c, 0, 0.96, 1, 1)), p['lattice'])
    if broken:
        r = random.Random(seed)
        for _ in range(3):
            u, v = r.uniform(0.1, 0.7), r.uniform(0.15, 0.8)
            o += poly(cam, list(sub(c, u, v, u + 0.22, v + 0.14)), '#2c2228')
    return o

def lantern(cam, X, Y, Z, lit, size=0.34):
    sx, sy = cam.p(X, Y, Z); s = cam.scale(X, Z, size)
    if s < 1:
        return ''
    o = ''
    if lit:
        o += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{s*3.2:.1f}" fill="url(#lantG)" style="mix-blend-mode:screen"/>'
    body = '#ff6a50' if lit else '#d8463c'
    o += f'<path d="M {sx:.1f},{sy-s*1.3:.1f} L {sx:.1f},{sy-s*0.9:.1f}" stroke="#3a2a24" stroke-width="{max(.5,s*.08):.1f}"/>'
    o += f'<rect x="{sx-s*0.36:.1f}" y="{sy-s*0.98:.1f}" width="{s*0.72:.1f}" height="{s*0.16:.1f}" fill="#d9b25e"/>'
    o += f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{s*0.62:.1f}" ry="{s*0.82:.1f}" fill="{body}"/>'
    o += f'<ellipse cx="{sx+s*0.18:.1f}" cy="{sy:.1f}" rx="{s*0.36:.1f}" ry="{s*0.8:.1f}" fill="#000" opacity="{.06 if lit else .14}"/>'
    o += f'<path d="M {sx-s*0.6:.1f},{sy:.1f} L {sx+s*0.6:.1f},{sy:.1f}" stroke="#a8302a" stroke-width="{max(.4,s*.05):.1f}" opacity=".7"/>'
    o += f'<rect x="{sx-s*0.36:.1f}" y="{sy+s*0.78:.1f}" width="{s*0.72:.1f}" height="{s*0.16:.1f}" fill="#d9b25e"/>'
    o += f'<path d="M {sx:.1f},{sy+s*0.95:.1f} L {sx:.1f},{sy+s*1.7:.1f}" stroke="#e2b85a" stroke-width="{max(.6,s*.14):.1f}"/>'
    if lit:
        o += f'<ellipse cx="{sx-s*0.15:.1f}" cy="{sy-s*0.1:.1f}" rx="{s*0.25:.1f}" ry="{s*0.5:.1f}" fill="#ffd8b8" opacity=".55"/>'
    return o

def brackets(cam, x0, x1, y, z, p, n, size=0.32):
    """a row of dougong bracket sets under the eaves."""
    o = ''
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        o += poly(cam, [(x - size, y, z), (x + size, y, z), (x + size * 0.7, y + size * 1.2, z), (x - size * 0.7, y + size * 1.2, z)], p['beam'])
        o += poly(cam, [(x - size * 0.45, y + size * 0.2, z - 0.01), (x + size * 0.45, y + size * 0.2, z - 0.01), (x + size * 0.45, y + size * 0.55, z - 0.01), (x - size * 0.45, y + size * 0.55, z - 0.01)], p['roof_l'])
        o += poly(cam, [(x - size * 0.12, y + size * 0.62, z - 0.02), (x + size * 0.12, y + size * 0.62, z - 0.02), (x + size * 0.12, y + size * 0.9, z - 0.02), (x - size * 0.12, y + size * 0.9, z - 0.02)], p['band'])
    return o

def painted_beam(cam, x0, x1, y0, y1, z, p):
    """polychrome beam: teal ground, gold border, repeating blue/green cartouches."""
    o = poly(cam, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], p['beam'])
    h = y1 - y0
    o += poly(cam, [(x0, y1 - h * 0.12, z - 0.01), (x1, y1 - h * 0.12, z - 0.01), (x1, y1, z - 0.01), (x0, y1, z - 0.01)], p['band'])
    o += poly(cam, [(x0, y0, z - 0.01), (x1, y0, z - 0.01), (x1, y0 + h * 0.12, z - 0.01), (x0, y0 + h * 0.12, z - 0.01)], p['band'])
    n = max(2, int((x1 - x0) / 1.8))
    for i in range(n):
        xa = x0 + (x1 - x0) * (i + 0.2) / n; xb = x0 + (x1 - x0) * (i + 0.8) / n
        col = '#3f5fa0' if i % 2 else '#3f9a7a'
        if p['beam'] != '#2f7480':
            col = '#6a7480'
        o += poly(cam, [(xa, y0 + h * 0.25, z - 0.02), (xb, y0 + h * 0.25, z - 0.02), (xb, y1 - h * 0.25, z - 0.02), (xa, y1 - h * 0.25, z - 0.02)], col)
        o += line(cam, ((xa + xb) / 2, y0 + h * 0.3, z - 0.03), ((xa + xb) / 2, y1 - h * 0.3, z - 0.03), p['band'], 1)
    return o

def balustrade(cam, x0, x1, z, y, p, gap=None):
    """white marble railing: posts with round caps, a top rail and carved panels."""
    o = ''
    segs = [(x0, x1)] if not gap else [(x0, gap[0]), (gap[1], x1)]
    for a, b in segs:
        o += poly(cam, [(a, y, z), (b, y, z), (b, y + 0.55, z), (a, y + 0.55, z)], p['base'])
        o += poly(cam, [(a, y + 0.1, z - 0.01), (b, y + 0.1, z - 0.01), (b, y + 0.42, z - 0.01), (a, y + 0.42, z - 0.01)], p['base_s'])
        o += poly(cam, [(a, y + 0.55, z), (b, y + 0.55, z), (b, y + 0.65, z), (a, y + 0.65, z)], '#ffffff')
        n = max(1, int((b - a) / 0.95))
        for i in range(n + 1):
            x = a + (b - a) * i / n
            o += poly(cam, [(x - 0.09, y, z - 0.02), (x + 0.09, y, z - 0.02), (x + 0.09, y + 0.85, z - 0.02), (x - 0.09, y + 0.85, z - 0.02)], '#fbf9f4')
            sx, sy = cam.p(x, y + 0.92, z - 0.02); r = cam.scale(x, z, 0.1)
            o += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{max(.8,r):.1f}" fill="#fbf9f4"/>'
    return o

def hall(cam, st, time):
    """main hall: raised white marble terrace, red columns, painted beams, brackets, double-eaved hip roof."""
    p = palette(st, time); o = ''
    T = 1.1                      # terrace height
    # terrace
    o += poly(cam, [(-11, 0, 17.6), (11, 0, 17.6), (11, T, 17.6), (-11, T, 17.6)], p['base_s'])
    o += poly(cam, [(-11, 0.15, 17.59), (11, 0.15, 17.59), (11, T - 0.15, 17.59), (-11, T - 0.15, 17.59)], p['base'])
    for x in range(-10, 11, 2):
        o += line(cam, (x, 0.15, 17.58), (x, T - 0.15, 17.58), p['base_s'], 1)
    o += poly(cam, [(-11, T, 17.6), (11, T, 17.6), (11, T, 21.2), (-11, T, 21.2)], p['base'])
    # walls: cream upper, red lower panels, lattice
    o += poly(cam, [(-9, T, 21.2), (9, T, 21.2), (9, 4.4, 21.2), (-9, 4.4, 21.2)], p['wall'])
    cols = [-9, -5.4, -1.8, 1.8, 5.4, 9]
    for i in range(5):
        x0, x1 = cols[i] + 0.25, cols[i + 1] - 0.25
        if i == 2:
            c = ((x0, T, 21.2), (x1, T, 21.2), (x1, 3.9, 21.2), (x0, 3.9, 21.2))
            o += lattice_panel(cam, c, p, 8, 10, broken=st < 2, seed=3)
            o += line(cam, ((x0 + x1) / 2, T, 21.2), ((x0 + x1) / 2, 3.9, 21.2), p['lattice'], 2.4)
            if st >= 4:
                for m in (-1, 1):
                    xa = x0 if m < 0 else x1
                    o += poly(cam, [(xa, 3.9, 21.1), (xa + m * -0.9, 3.9, 21.1), (xa + m * -0.2, 2.3, 21.1), (xa + m * -0.5, T + 0.05, 21.1), (xa, T + 0.05, 21.1)], '#bfe6d4', 'opacity=".85"')
        else:
            o += poly(cam, [(x0, T, 21.2), (x1, T, 21.2), (x1, 1.9, 21.2), (x0, 1.9, 21.2)], p['panel'])
            c = ((x0 + 0.15, 1.95, 21.2), (x1 - 0.15, 1.95, 21.2), (x1 - 0.15, 3.9, 21.2), (x0 + 0.15, 3.9, 21.2))
            o += lattice_panel(cam, c, p, 7, 6, broken=st < 2 and i in (0, 3), seed=i)
    if st < 2:
        for (x, y) in ((-7.6, 3.2), (3.2, 2.4), (6.6, 3.7)):
            a, b, c2 = cam.p(x, y, 21.2), cam.p(x + 0.4, y - 0.6, 21.2), cam.p(x + 0.2, y - 1.1, 21.2)
            o += f'<path d="M {a[0]:.0f},{a[1]:.0f} L {b[0]:.0f},{b[1]:.0f} L {c2[0]:.0f},{c2[1]:.0f}" stroke="#5a4e50" stroke-width="1.2" fill="none"/>'
        o += poly(cam, [(-9, 3.4, 21.19), (-6.5, 4.0, 21.19), (-6.0, 4.4, 21.19), (-9, 4.4, 21.19)], '#6f6668', 'opacity=".45"')
    o += poly(cam, [(-9, 3.1, 21.18), (9, 3.1, 21.18), (9, 4.4, 21.18), (-9, 4.4, 21.18)], '#2a1830', 'opacity=".22"')
    # columns, painted beam, brackets
    for x in cols:
        o += poly(cam, [(x - 0.2, T, 20), (x + 0.2, T, 20), (x + 0.2, 4.4, 20), (x - 0.2, 4.4, 20)], p['col'])
        o += poly(cam, [(x - 0.2, T, 19.99), (x - 0.06, T, 19.99), (x - 0.06, 4.4, 19.99), (x - 0.2, 4.4, 19.99)], p['col_l'])
        o += poly(cam, [(x - 0.32, T, 19.98), (x + 0.32, T, 19.98), (x + 0.32, T + 0.2, 19.98), (x - 0.32, T + 0.2, 19.98)], '#fbf9f4')
    o += painted_beam(cam, -9.8, 9.8, 4.4, 4.95, 19.95, p)
    o += brackets(cam, -9.6, 9.6, 4.95, 19.9, p, 16)
    # front balustrade and grand stairs with a carved central slab
    o += balustrade(cam, -11, 11, 17.62, T, p, gap=(-2.4, 2.4))
    for k in range(6):
        z = 17.6 - k * 0.32; y = T - k * T / 6
        o += poly(cam, [(-2.4, y - T / 6, z), (2.4, y - T / 6, z), (2.4, y, z), (-2.4, y, z)], p['base_s'])
        o += poly(cam, [(-2.4, y, z), (2.4, y, z), (2.4, y, z + 0.32), (-2.4, y, z + 0.32)], p['step'])
    o += poly(cam, [(-0.75, 0, 15.7), (0.75, 0, 15.7), (0.75, T, 17.6), (-0.75, T, 17.6)], '#ffffff')
    for k in range(4):   # cloud-and-dragon relief on the slab
        a = lerp3((-0.5, 0.05, 15.8), (-0.5, T - 0.05, 17.5), (k + 0.5) / 4); b = lerp3((0.5, 0.05, 15.8), (0.5, T - 0.05, 17.5), (k + 0.5) / 4)
        sa, sb = cam.p(*a), cam.p(*b)
        o += f'<path d="M {sa[0]:.1f},{sa[1]:.1f} Q {(sa[0]+sb[0])/2:.1f},{sa[1]-6:.1f} {sb[0]:.1f},{sb[1]:.1f}" stroke="#d6d0c4" stroke-width="1.6" fill="none"/>'
    # lower eave (skirt roof)
    o += poly(cam, [(-10.2, 4.95, 20), (10.2, 4.95, 20), (10.4, 5.15, 18.7), (-10.4, 5.15, 18.7)], '#2b2228')
    dmg = [(0.12, 0.25, 0.08, 0.4), (0.62, 0.3, 0.06, 0.45)] if st < 2 else None
    o += tiles(cam, (-10.4, 5.15, 18.7), (10.4, 5.15, 18.7), (9.6, 6.2, 20.2), (-9.6, 6.2, 20.2), 36, p, dmg, 2)
    for m in (-1, 1):
        o += poly(cam, [(m * 10.4, 5.15, 18.7), (m * 10.95, 5.55, 18.5), (m * 10.1, 5.35, 18.9)], p['roof_d'])
    # upper storey band with its own brackets and a plaque
    o += poly(cam, [(-8.2, 6.2, 20.4), (8.2, 6.2, 20.4), (8.2, 7.2, 20.4), (-8.2, 7.2, 20.4)], p['col'])
    o += painted_beam(cam, -8.4, 8.4, 6.75, 7.2, 20.35, p)
    o += brackets(cam, -8.2, 8.2, 7.2, 20.3, p, 14, 0.26)
    o += poly(cam, [(-1.3, 5.95, 20.2), (1.3, 5.95, 20.2), (1.3, 7.05, 20.2), (-1.3, 7.05, 20.2)], p['band'])
    o += poly(cam, [(-1.15, 6.05, 20.19), (1.15, 6.05, 20.19), (1.15, 6.95, 20.19), (-1.15, 6.95, 20.19)], '#1f3f7a' if st >= 2 else '#4a5060')
    for k in range(3):
        a = cam.p(-0.6 + k * 0.6, 6.5, 20.18); sz = cam.scale(0, 20.2, 0.18)
        o += f'<rect x="{a[0]-sz:.1f}" y="{a[1]-sz*1.4:.1f}" width="{sz*2:.1f}" height="{sz*2.8:.1f}" rx="{sz*.3:.1f}" fill="{p["band"]}" opacity=".9"/>'
    # upper hip roof
    o += poly(cam, [(-9.2, 7.55, 20.4), (9.2, 7.55, 20.4), (9.4, 7.75, 19.2), (-9.4, 7.75, 19.2)], '#2b2228')
    o += tiles(cam, (-9.4, 7.75, 19.2), (9.4, 7.75, 19.2), (5.6, 10.0, 22.6), (-5.6, 10.0, 22.6), 30, p, [(0.3, 0.2, 0.08, 0.3)] if st < 2 else None, 6)
    for m in (-1, 1):   # hip sides, corner flicks, ridge beasts
        o += poly(cam, [(m * 9.4, 7.75, 19.2), (m * 9.4, 7.75, 26), (m * 5.6, 10.0, 22.6)], p['roof'])
        o += poly(cam, [(m * 9.4, 7.75, 19.2), (m * 9.95, 8.15, 19.0), (m * 9.1, 7.95, 19.4)], p['roof_d'])
        o += line(cam, (m * 9.4, 7.8, 19.2), (m * 5.6, 10.05, 22.6), p['roof_d'], 3)
        for k in range(4):
            q = lerp3((m * 9.1, 7.9, 19.4), (m * 7.6, 8.9, 20.8), k / 4)
            sx, sy = cam.p(*q); r = cam.scale(q[0], q[2], 0.16)
            o += f'<path d="M {sx-r:.1f},{sy:.1f} L {sx:.1f},{sy-r*2:.1f} L {sx+r:.1f},{sy:.1f} Z" fill="{p["roof_d"]}"/>'
    o += poly(cam, [(-5.6, 10.0, 22.6), (5.6, 10.0, 22.6), (5.6, 10.4, 22.6), (-5.6, 10.4, 22.6)], p['roof_d'])
    o += poly(cam, [(-5.6, 10.25, 22.59), (5.6, 10.25, 22.59), (5.6, 10.32, 22.59), (-5.6, 10.32, 22.59)], p['band'])
    for m in (-1, 1):   # chiwen ridge ornaments
        o += poly(cam, [(m * 5.6, 10.0, 22.6), (m * 6.3, 10.2, 22.6), (m * 6.5, 11.2, 22.6), (m * 6.0, 11.7, 22.6), (m * 5.7, 11.2, 22.6), (m * 5.9, 10.7, 22.6), (m * 5.3, 10.4, 22.6)], p['roof_d'])
        o += poly(cam, [(m * 6.0, 11.0, 22.59), (m * 6.25, 11.0, 22.59), (m * 6.2, 11.35, 22.59)], p['band'])
    if st < 1:
        r = random.Random(9)
        for _ in range(9):
            x = r.uniform(-5, 5); sx, sy = cam.p(x, 10.4, 22.6)
            o += f'<path d="M {sx-4:.0f},{sy:.0f} L {sx-1:.0f},{sy-8:.0f} L {sx+1:.0f},{sy-2:.0f} L {sx+3:.0f},{sy-9:.0f} L {sx+5:.0f},{sy:.0f} Z" fill="#7c8758"/>'
    if st >= 4:
        for x in (-5.4, -1.8, 1.8, 5.4):
            o += lantern(cam, x, 3.95, 19.6, time == 'dusk', 0.42)
    return o

def wing(cam, st, time, m):
    """m = -1 west wing (left), +1 east wing (right). Facades face the courtyard."""
    p = palette(st, time); o = ''
    xw, xc, xe, xr = 8.2 * m, 7 * m, 6.4 * m, 9.2 * m
    z0, z1 = 5.8, 18.6
    o += poly(cam, [(xw, 0.3, z0), (xw, 0.3, z1), (xw, 3.2, z1), (xw, 3.2, z0)], p['wall'])
    o += poly(cam, [(xw, 0.3, z0), (xw, 0.3, z1), (xw, 1.0, z1), (xw, 1.0, z0)], p['panel'])
    bays = [6.2, 9.4, 12.6, 15.8, 18.6]
    for i in range(4):
        za, zb = bays[i] + 0.3, bays[i + 1] - 0.3
        if i == 1:
            c = ((xw, 0.3, za), (xw, 0.3, zb), (xw, 2.8, zb), (xw, 2.8, za))
            o += lattice_panel(cam, c, p, 4, 7, broken=st < 2, seed=10 + m)
        else:
            c = ((xw, 1.0, za + 0.2), (xw, 1.0, zb - 0.2), (xw, 2.6, zb - 0.2), (xw, 2.6, za + 0.2))
            o += lattice_panel(cam, c, p, 4, 4, broken=st < 2 and i == 2, seed=20 + i + m)
    o += poly(cam, [(xw, 2.1, z0), (xw, 2.1, z1), (xw, 3.2, z1), (xw, 3.2, z0)], '#2a2030', 'opacity=".3"')
    if st < 2:
        o += poly(cam, [(xw, 0.3, 9.5), (xw, 0.3, 12.2), (xw, 1.3, 11.6), (xw, 1.0, 9.9)], '#6f6668', 'opacity=".55"')
    # veranda floor edge
    o += poly(cam, [(xc + 0.4 * m, 0, z0), (xc + 0.4 * m, 0, z1), (xc + 0.4 * m, 0.3, z1), (xc + 0.4 * m, 0.3, z0)], p['base_s'])
    o += poly(cam, [(xw, 0.3, z0), (xw, 0.3, z1), (xc + 0.4 * m, 0.3, z1), (xc + 0.4 * m, 0.3, z0)], p['base'])
    # beam + columns
    o += poly(cam, [(xc, 3.0, z0), (xc, 3.0, z1), (xc, 3.3, z1), (xc, 3.3, z0)], p['beam'])
    o += poly(cam, [(xc, 3.03, z0), (xc, 3.03, z1), (xc, 3.08, z1), (xc, 3.08, z0)], p['band'])
    o += poly(cam, [(xc, 3.22, z0), (xc, 3.22, z1), (xc, 3.27, z1), (xc, 3.27, z0)], p['band'])
    for k in range(12):
        za = z0 + (z1 - z0) * (k + 0.2) / 12; zb = z0 + (z1 - z0) * (k + 0.8) / 12
        o += poly(cam, [(xc, 3.1, za), (xc, 3.1, zb), (xc, 3.2, zb), (xc, 3.2, za)], ('#3f5fa0' if k % 2 else '#3f9a7a') if st >= 2 else '#6a7480')
    for z in [6.2, 9.4, 12.6, 15.8, 18.6]:
        o += poly(cam, [(xc, 0.3, z - 0.15), (xc, 0.3, z + 0.15), (xc, 3.0, z + 0.15), (xc, 3.0, z - 0.15)], p['col'])
        o += poly(cam, [(xc, 0.3, z - 0.15), (xc, 0.3, z - 0.03), (xc, 3.0, z - 0.03), (xc, 3.0, z - 0.15)], p['col_l'])
        if st < 1 and z in (9.4, 15.8):   # cobweb between column and beam
            a = cam.p(xc, 3.0, z); b = cam.p(xc, 2.2, z); c2 = cam.p(xc, 3.0, z + 0.9 if m < 0 else z - 0.9)
            o += (f'<path d="M {a[0]:.0f},{a[1]:.0f} L {b[0]:.0f},{b[1]:.0f} Q {(b[0]+c2[0])/2:.0f},{(a[1]+b[1])/2+2:.0f} {c2[0]:.0f},{c2[1]:.0f} Z" fill="#e8e4ea" opacity=".18"/>'
                  f'<path d="M {a[0]:.0f},{a[1]:.0f} L {(b[0]+c2[0])/2:.0f},{(b[1]+c2[1])/2:.0f} M {a[0]:.0f},{a[1]:.0f} L {b[0]*.3+c2[0]*.7:.0f},{b[1]*.3+c2[1]*.7:.0f}" stroke="#eeeaf0" stroke-width=".6" opacity=".5"/>')
        if st >= 4 and z in (9.4, 12.6, 15.8):
            o += lantern(cam, xc - 0.3 * m, 2.7, z + 1.6, time == 'dusk', 0.3)
    o += poly(cam, [(xc, 3.3, z0 - 0.3), (xc, 3.3, z1 + 0.3), (xe, 3.5, z1 + 0.3), (xe, 3.5, z0 - 0.3)], '#2b2228')
    dmg = [(0.3, 0.3, 0.12, 0.3), (0.7, 0.1, 0.08, 0.25)] if st < 2 else None
    o += tiles(cam, (xe, 3.5, z0 - 0.3), (xe, 3.5, z1 + 0.3), (xr, 5.5, z1 + 0.3), (xr, 5.5, z0 - 0.3), 22, p, dmg, 5 + m)
    o += poly(cam, [(xr, 5.5, z0 - 0.3), (xr, 5.5, z1 + 0.3), (xr, 5.75, z1 + 0.3), (xr, 5.75, z0 - 0.3)], p['roof_d'])
    return o

def pavilion(cam, st, time):
    p = palette(st, time); o = ''
    x0, x1, z0, z1 = 3.6, 6.4, 14.6, 17.4
    o += poly(cam, [(x0, 0, z0), (x1, 0, z0), (x1, 0.4, z0), (x0, 0.4, z0)], p['base_s'])
    o += poly(cam, [(x0, 0, z0), (x0, 0, z1), (x0, 0.4, z1), (x0, 0.4, z0)], p['base'])
    o += poly(cam, [(x0, 0.4, z0), (x1, 0.4, z0), (x1, 0.4, z1), (x0, 0.4, z1)], p['base'])
    corners = [(x0 + 0.2, z1 - 0.2), (x1 - 0.2, z1 - 0.2), (x0 + 0.2, z0 + 0.2), (x1 - 0.2, z0 + 0.2)]
    for (x, z) in corners:
        o += poly(cam, [(x - 0.12, 0.4, z), (x + 0.12, 0.4, z), (x + 0.12, 2.75, z), (x - 0.12, 2.75, z)], p['col'])
    if st >= 4:   # table, stools and cushions inside
        o += poly(cam, [(4.4, 0.95, 15.5), (5.6, 0.95, 15.5), (5.6, 0.95, 16.5), (4.4, 0.95, 16.5)], '#5a3e30')
        o += poly(cam, [(4.4, 0.4, 15.5), (5.6, 0.4, 15.5), (5.6, 0.95, 15.5), (4.4, 0.95, 15.5)], '#3f2c24')
        for x in (4.0, 6.0):
            o += poly(cam, [(x - 0.25, 0.4, 15.8), (x + 0.25, 0.4, 15.8), (x + 0.25, 0.75, 15.8), (x - 0.25, 0.75, 15.8)], '#7fae96')
        o += f'<circle cx="{cam.p(5,1.05,15.8)[0]:.0f}" cy="{cam.p(5,1.05,15.8)[1]:.0f}" r="{cam.scale(5,15.8,0.12):.1f}" fill="#d7e8e0"/>'
    # railings on front and left
    for (a, b) in (((x0 + 0.2, z0 + 0.2), (x1 - 0.2, z0 + 0.2)), ((x0 + 0.2, z0 + 0.2), (x0 + 0.2, z1 - 0.2))):
        if st < 1 and a[0] == b[0]:
            o += poly(cam, [(a[0], 0.4, a[1]), (a[0] - 0.6, 0.0, a[1] + 1.4), (a[0] - 0.55, 0.12, a[1] + 1.5), (a[0] + 0.05, 0.5, a[1])], p['col_l'])
            continue
        o += poly(cam, [(a[0], 0.85, a[1]), (b[0], 0.85, b[1]), (b[0], 0.95, b[1]), (a[0], 0.95, a[1])], p['col'])
        for k in range(1, 7):
            t = k / 7; q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            o += line(cam, (q[0], 0.4, q[1]), (q[0], 0.85, q[1]), p['col'], 1.2)
    # pyramid roof
    e0, e1, f0, f1 = x0 - 0.6, x1 + 0.6, z0 - 0.6, z1 + 0.6
    peak = ((x0 + x1) / 2, 4.5, (z0 + z1) / 2)
    o += poly(cam, [(e0, 2.8, f1), (e1, 2.8, f1), peak], p['roof_d'])
    o += poly(cam, [(e1, 2.8, f0), (e1, 2.8, f1), peak], p['roof_d'])
    o += poly(cam, [(e0, 2.8, f0), (e0, 2.8, f1), peak], p['roof_l'])
    o += poly(cam, [(e0, 2.8, f0), (e1, 2.8, f0), peak], p['roof'])
    for k in range(1, 10):
        t = k / 10
        o += line(cam, (e0 + (e1 - e0) * t, 2.8, f0), peak, p['roof_d'], 0.8)
        o += line(cam, (e0, 2.8, f0 + (f1 - f0) * t), peak, p['roof_d'], 0.7)
    if st < 2:
        o += poly(cam, [(4.4, 3.0, f0 + 0.2), (5.3, 3.0, f0 + 0.2), (5.0, 3.7, f0 + 0.9), (4.6, 3.7, f0 + 0.9)], '#26222b')
    for (x, z) in ((e0, f0), (e1, f0), (e0, f1)):
        o += poly(cam, [(x, 2.8, z), (x + (0.4 if x == e0 else -0.4), 2.95, z), (x - (0.25 if x == e0 else -0.25), 3.25, z - 0.25)], p['roof_d'])
    sx, sy = cam.p(*peak); s = cam.scale(peak[0], peak[2], 0.25)
    o += f'<path d="M {sx-s:.1f},{sy:.1f} L {sx:.1f},{sy-3*s:.1f} L {sx+s:.1f},{sy:.1f} Z" fill="{p["roof_d"]}"/>'
    if st >= 4:
        for (x, z) in ((e0 + 0.3, f0 + 0.2), (e1 - 0.3, f0 + 0.2)):
            o += lantern(cam, x, 2.45, z, time == 'dusk', 0.26)
    return o

def ground(cam, st, time):
    p = palette(st, time); o = ''
    g = [(-7, 0, 1.5), (7, 0, 1.5), (7, 0, 17.6), (-7, 0, 17.6)]
    o += poly(cam, g, p['ground'])
    r = random.Random(7)
    if st >= 3:
        o += grid(cam, g, 22, 30, '#c2baa9', 0.6)
        # path of large flagstones to the hall
        for k in range(13):
            z = 2 + k * 1.22
            o += poly(cam, [(-0.9, 0.01, z), (0.9, 0.01, z), (0.9, 0.01, z + 1.0), (-0.9, 0.01, z + 1.0)], '#f2eee6')
            o += poly(cam, [(-0.9, 0.01, z + 0.85), (0.9, 0.01, z + 0.85), (0.9, 0.01, z + 1.0), (-0.9, 0.01, z + 1.0)], '#d6cfc2')
        # planting beds along the verandas
        for m in (-1, 1):
            o += poly(cam, [(m * 6.6, 0.01, 6), (m * 5.6, 0.01, 6), (m * 5.6, 0.01, 17.4), (m * 6.6, 0.01, 17.4)], p['moss'])
            for z in (7, 8.6, 10.4, 13.8, 15.4, 16.8):
                sx, sy = cam.p(m * 6.1, 0.3, z); s = cam.scale(m * 6.1, z, 0.5)
                o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{s*1.1:.1f}" ry="{s*0.8:.1f}" fill="#3f8a52"/><ellipse cx="{sx-s*0.3:.0f}" cy="{sy-s*0.25:.0f}" rx="{s*0.6:.1f}" ry="{s*0.45:.1f}" fill="#6cb86a"/>'
                for k in range(6):   # peonies
                    o += f'<circle cx="{sx+r.uniform(-s,s):.0f}" cy="{sy+r.uniform(-s*.7,0):.0f}" r="{max(1,s*.2):.1f}" fill="{r.choice(["#f06a8a","#f7a8c0","#e8445e","#ffd0dc"])}"/>'
    else:
        # dirt with broken old pavers
        for _ in range(40):
            x, z = r.uniform(-6.5, 6.5), r.uniform(2, 19)
            o += poly(cam, [(x, 0.005, z), (x + 0.6, 0.005, z), (x + 0.55, 0.005, z + 0.5), (x - 0.05, 0.005, z + 0.45)], '#7d7364' if st == 0 else '#8b8170', 'opacity=".7"')
    if st == 0:
        # overgrown grass and weeds
        for _ in range(140):
            x, z = r.uniform(-6.8, 6.8), r.uniform(1.6, 19)
            if 1.0 < x < 6 and 8.6 < z < 14.4:
                continue
            sx, sy = cam.p(x, 0, z); s = min(46, cam.scale(x, z, 0.45 * r.uniform(0.7, 1.4)))
            col = r.choice(['#6f7a4e', '#7c8758', '#5d6844', '#8a9160'])
            o += (f'<path d="M {sx-s*.6:.1f},{sy:.1f} L {sx-s*.4:.1f},{sy-s:.1f} L {sx-s*.15:.1f},{sy-s*.3:.1f} L {sx:.1f},{sy-s*1.3:.1f} '
                  f'L {sx+s*.18:.1f},{sy-s*.35:.1f} L {sx+s*.45:.1f},{sy-s*.9:.1f} L {sx+s*.6:.1f},{sy:.1f} Z" fill="{col}"/>')
        # debris: broken tiles and a fallen plank
        for _ in range(16):
            x, z = r.uniform(-6, 6), r.uniform(3, 18)
            sx, sy = cam.p(x, 0, z); s = cam.scale(x, z, 0.3)
            o += f'<path d="M {sx:.0f},{sy:.0f} l {s:.1f},{-s*.3:.1f} l {s*.4:.1f},{s*.4:.1f} l {-s:.1f},{s*.3:.1f} Z" fill="#57545e"/>'
        o += poly(cam, [(-3.5, 0.02, 5.5), (-1.2, 0.02, 6.4), (-1.25, 0.12, 6.6), (-3.55, 0.12, 5.7)], '#6a4a40')
    elif st == 1:
        for _ in range(12):   # neat piles of materials
            pass
    return o

def pond(cam, st, time):
    o = ''
    cx, cz, rx, rz = 3.5, 11.5, 2.3, 2.7
    rim = '#9a958c' if st >= 3 else '#7e766c'
    o += ellipse3(cam, cx, 0.02, cz, rx + 0.35, rz + 0.35, rim, 30, wobble=0.05, seed=3)
    if st >= 3:
        wf = 'url(#waterDusk)' if time == 'dusk' else 'url(#water)'
        o += ellipse3(cam, cx, 0.03, cz, rx, rz, wf, 30, wobble=0.05, seed=3)
        # reflection of the pavilion roof and sky
        o += ellipse3(cam, cx + 0.6, 0.035, cz + 1.6, 1.2, 0.6, '#bcd2dc' if time != 'dusk' else '#8a7fae', 20, 'opacity=".35"')
        r = random.Random(12)
        for k in range(5):   # ripples
            x, z = cx + r.uniform(-1.4, 1.4), cz + r.uniform(-1.8, 1.8)
            sx, sy = cam.p(x, 0.04, z); s = cam.scale(x, z, 0.35)
            o += f'<ellipse class="ripple" cx="{sx:.0f}" cy="{sy:.0f}" rx="{s*1.4:.1f}" ry="{s*0.4:.1f}" fill="none" stroke="#e6f0f2" stroke-width=".8" opacity=".5"/>'
        for (x, z, col) in ((cx - 0.8, cz - 0.6, '#f08a4a'), (cx + 0.5, cz + 0.4, '#f4f0ea'), (cx + 0.1, cz - 1.4, '#e8743c'), (cx - 0.2, cz + 1.2, '#f4b070')):
            sx, sy = cam.p(x, 0.04, z); s = cam.scale(x, z, 0.32)
            o += (f'<g class="koi" data-s="{s:.1f}"><g transform="translate({sx:.1f},{sy:.1f}) rotate({r.uniform(-40,40):.0f})"><ellipse rx="{s:.1f}" ry="{s*0.32:.1f}" fill="{col}"/>'
                  f'<path d="M {-s:.1f},0 l {-s*0.5:.1f},{-s*0.35:.1f} l 0,{s*0.7:.1f} Z" fill="{col}"/><circle cx="{s*0.3:.1f}" cy="{-s*0.12:.1f}" r="{max(.4,s*.12):.1f}" fill="#f9e9e0"/></g></g>')
        for (x, z) in ((cx + 1.2, cz - 1.0), (cx - 1.4, cz + 0.8), (cx + 0.9, cz + 1.7)):
            sx, sy = cam.p(x, 0.04, z); s = cam.scale(x, z, 0.4)
            o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{s:.1f}" ry="{s*0.35:.1f}" fill="#6f9a66"/><path d="M {sx:.0f},{sy:.0f} l {s:.1f},{-s*0.2:.1f} l 0,{s*0.3:.1f} Z" fill="#4f7a4e"/>'
        # rim stones
        for k in range(16):
            a = 2 * math.pi * k / 16
            x, z = cx + (rx + 0.3) * math.cos(a), cz + (rz + 0.3) * math.sin(a)
            if math.sin(a) > 0.5:
                continue
            sx, sy = cam.p(x, 0.12, z); s = cam.scale(x, z, 0.32)
            o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{s*1.1:.1f}" ry="{s*0.55:.1f}" fill="#b4afa5"/><ellipse cx="{sx-s*.3:.0f}" cy="{sy-s*.2:.0f}" rx="{s*.5:.1f}" ry="{s*.22:.1f}" fill="#cdc8be"/>'
    else:
        o += ellipse3(cam, cx, 0.03, cz, rx, rz, '#6e6254', 30, wobble=0.05, seed=3)
        r = random.Random(13)
        for _ in range(14):   # cracks in the dry mud
            x, z = cx + r.uniform(-1.6, 1.6), cz + r.uniform(-2, 2)
            a = cam.p(x, 0.04, z); b = cam.p(x + r.uniform(-.5, .5), 0.04, z + r.uniform(-.5, .5)); c = cam.p(x + r.uniform(-.6, .6), 0.04, z + r.uniform(-.6, .6))
            o += f'<path d="M {b[0]:.0f},{b[1]:.0f} L {a[0]:.0f},{a[1]:.0f} L {c[0]:.0f},{c[1]:.0f}" stroke="#4d4238" stroke-width=".9" fill="none"/>'
        for _ in range(10):
            x, z = cx + r.uniform(-1.8, 1.8), cz + r.uniform(-2, 2)
            sx, sy = cam.p(x, 0.04, z); s = cam.scale(x, z, 0.12)
            o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{s*1.4:.1f}" ry="{s*.6:.1f}" fill="#8a6a4a"/>'
    if st >= 3:   # stone lantern beside the pond
        x, z = 6.1, 9.4
        sx, sy = cam.p(x, 0, z); s = cam.scale(x, z, 1.0)
        o += (f'<g transform="translate({sx:.1f},{sy:.1f}) scale({s/100:.4f})"><rect x="-14" y="-40" width="28" height="40" fill="#9a958c"/><rect x="-26" y="-56" width="52" height="16" fill="#aaa59b"/>'
              f'<rect x="-20" y="-86" width="40" height="30" fill="#9a958c"/><rect x="-10" y="-80" width="20" height="18" fill="{"#ffe3c6" if time=="dusk" else "#5a5650"}"/>'
              f'<path d="M -34,-86 L 34,-86 L 14,-104 L -14,-104 Z" fill="#8a857c"/><circle cx="0" cy="-110" r="7" fill="#8a857c"/></g>')
        if time == 'dusk':
            o += f'<circle cx="{sx:.0f}" cy="{sy - s*0.71:.0f}" r="{s*0.6:.0f}" fill="url(#lantG)" style="mix-blend-mode:screen"/>'
    return o

def tree(cam, st, time):
    X, Z = -4.2, 10.0
    bx, by = cam.p(X, 0, Z); s = cam.scale(X, Z, 1.0)
    o = (f'<path d="M {bx-s*.22:.1f},{by:.1f} C {bx-s*.18:.1f},{by-s*1.2:.1f} {bx-s*.4:.1f},{by-s*1.8:.1f} {bx-s*.2:.1f},{by-s*2.6:.1f} '
         f'L {bx+s*.1:.1f},{by-s*2.6:.1f} C {bx+s*.05:.1f},{by-s*1.8:.1f} {bx+s*.25:.1f},{by-s*1.1:.1f} {bx+s*.24:.1f},{by:.1f} Z" fill="#4a3a36"/>')
    o += f'<path d="M {bx-s*.1:.1f},{by-s*2.4:.1f} C {bx-s*.8:.1f},{by-s*2.8:.1f} {bx-s*1.3:.1f},{by-s*3.1:.1f} {bx-s*1.7:.1f},{by-s*3.6:.1f}" stroke="#4a3a36" stroke-width="{s*.12:.1f}" fill="none"/>'
    o += f'<path d="M {bx:.1f},{by-s*2.5:.1f} C {bx+s*.6:.1f},{by-s*3.0:.1f} {bx+s*1.0:.1f},{by-s*3.4:.1f} {bx+s*1.5:.1f},{by-s*3.5:.1f}" stroke="#4a3a36" stroke-width="{s*.1:.1f}" fill="none"/>'
    r = random.Random(21)
    if st >= 3:
        for k in range(16):
            cx = bx + r.uniform(-1.9, 1.7) * s; cy = by - s * (3.2 + r.uniform(-0.7, 0.9)); rr = s * r.uniform(0.5, 0.85)
            o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr:.0f}" fill="{r.choice(["#4f9a5c", "#6cb86a", "#3f8a52"])}"/>'
        for k in range(40):
            cx = bx + r.uniform(-1.9, 1.7) * s; cy = by - s * (3.2 + r.uniform(-0.9, 1.0))
            o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{max(1,s*.1):.1f}" fill="{r.choice(["#f7a8c0", "#ffd0dc", "#f06a8a"])}"/>'
    else:
        for k in range(14):   # bare twigs and a few dry leaves
            a = r.uniform(-2.6, -0.5); L = s * r.uniform(0.7, 1.4)
            x0, y0 = bx + r.uniform(-1.4, 1.2) * s, by - s * r.uniform(3.0, 3.6)
            o += f'<path d="M {x0:.0f},{y0:.0f} l {L*math.cos(a):.0f},{L*math.sin(a):.0f}" stroke="#4a3a36" stroke-width="{max(.6,s*.04):.1f}"/>'
        for k in range(10):
            o += f'<circle cx="{bx + r.uniform(-1.6,1.4)*s:.0f}" cy="{by - s*r.uniform(2.8,3.9):.0f}" r="{max(.8,s*.08):.1f}" fill="#8a7a52"/>'
    o += f'<ellipse cx="{bx+s*.5:.0f}" cy="{by+s*.05:.0f}" rx="{s*1.6:.0f}" ry="{s*.25:.0f}" fill="#2a1e28" opacity=".25" filter="url(#soft)"/>'
    return o

def rock(cam, X, Z, size, seed=1):
    sx, sy = cam.p(X, 0, Z); s = cam.scale(X, Z, size)
    return (f'<ellipse cx="{sx+s*.3:.0f}" cy="{sy:.0f}" rx="{s*1.1:.0f}" ry="{s*.22:.0f}" fill="#2a1e28" opacity=".3" filter="url(#soft)"/>'
            f'<path d="M {sx-s:.0f},{sy:.0f} C {sx-s*1.05:.0f},{sy-s*.5:.0f} {sx-s*.4:.0f},{sy-s*1.1:.0f} {sx+s*.1:.0f},{sy-s*1.0:.0f} C {sx+s*.7:.0f},{sy-s*.9:.0f} {sx+s:.0f},{sy-s*.4:.0f} {sx+s*.9:.0f},{sy:.0f} Z" fill="#8f8a84"/>'
            f'<path d="M {sx-s*.9:.0f},{sy-s*.2:.0f} C {sx-s*.9:.0f},{sy-s*.6:.0f} {sx-s*.4:.0f},{sy-s*1.0:.0f} {sx:.0f},{sy-s*.95:.0f} C {sx-s*.4:.0f},{sy-s*.7:.0f} {sx-s*.6:.0f},{sy-s*.4:.0f} {sx-s*.5:.0f},{sy-s*.1:.0f} Z" fill="#aaa59e"/>'
            f'<path d="M {sx+s*.4:.0f},{sy-s*.9:.0f} C {sx+s*.8:.0f},{sy-s*.7:.0f} {sx+s:.0f},{sy-s*.4:.0f} {sx+s*.9:.0f},{sy:.0f} L {sx+s*.4:.0f},{sy:.0f} Z" fill="#6f6a66"/>')

def shrub(cam, X, Z, size, flowers=False, seed=1):
    sx, sy = cam.p(X, 0, Z); s = cam.scale(X, Z, size); r = random.Random(seed); o = ''
    for k in range(7):
        o += f'<circle cx="{sx + r.uniform(-1,1)*s:.0f}" cy="{sy - s*r.uniform(.3,.9):.0f}" r="{s*r.uniform(.35,.55):.0f}" fill="{r.choice(["#3f8a52","#4f9a5c","#2f7a48"])}"/>'
    for k in range(4):
        o += f'<circle cx="{sx + r.uniform(-.8,.6)*s:.0f}" cy="{sy - s*r.uniform(.6,1.1):.0f}" r="{s*r.uniform(.2,.3):.0f}" fill="#6cb86a"/>'
    if flowers:
        for k in range(10):
            o += f'<circle cx="{sx + r.uniform(-1,1)*s:.0f}" cy="{sy - s*r.uniform(.4,1.1):.0f}" r="{max(.8,s*.07):.1f}" fill="{r.choice(["#f7a8c0","#ffd0dc","#f06a8a"])}"/>'
    return o

def pot(cam, X, Z, size, seed=1):
    sx, sy = cam.p(X, 0, Z); s = cam.scale(X, Z, size)
    return (f'<path d="M {sx-s*.45:.0f},{sy-s*.8:.0f} L {sx+s*.45:.0f},{sy-s*.8:.0f} L {sx+s*.32:.0f},{sy:.0f} L {sx-s*.32:.0f},{sy:.0f} Z" fill="#d7e5df"/>'
            f'<path d="M {sx+s*.1:.0f},{sy-s*.8:.0f} L {sx+s*.45:.0f},{sy-s*.8:.0f} L {sx+s*.32:.0f},{sy:.0f} L {sx+s*.05:.0f},{sy:.0f} Z" fill="#a9c2b8"/>'
            f'<path d="M {sx-s*.4:.0f},{sy-s*.55:.0f} L {sx+s*.4:.0f},{sy-s*.55:.0f}" stroke="#5f8f80" stroke-width="{max(.6,s*.05):.1f}"/>'
            + shrub(cam, X, Z, size * 0.7, False, seed).replace(f'cy="', 'data-x="0" cy="', 0)
            ).replace('', '') + ''.join(
            f'<circle cx="{sx + dx*s:.0f}" cy="{sy - s*(.95+dy):.0f}" r="{s*rr:.0f}" fill="{c}"/>'
            for dx, dy, rr, c in ((-.25, .1, .3, '#5f845c'), (.2, .05, .32, '#6f9568'), (0, .35, .3, '#7fa774'), (-.05, .15, .2, '#88a676')))

def planter(cam, X, Z, size, seed=1):
    """large blue-and-white porcelain planter with a flowering shrub."""
    sx, sy = cam.p(X, 0, Z); s = cam.scale(X, Z, size); r = random.Random(seed)
    o = (f'<ellipse cx="{sx+s*.3:.0f}" cy="{sy:.0f}" rx="{s*.8:.0f}" ry="{s*.14:.0f}" fill="#2a1e28" opacity=".3" filter="url(#soft)"/>'
         f'<path d="M {sx-s*.55:.0f},{sy-s*.75:.0f} C {sx-s*.62:.0f},{sy-s*.3:.0f} {sx-s*.4:.0f},{sy:.0f} {sx-s*.3:.0f},{sy:.0f} L {sx+s*.3:.0f},{sy:.0f} C {sx+s*.4:.0f},{sy:.0f} {sx+s*.62:.0f},{sy-s*.3:.0f} {sx+s*.55:.0f},{sy-s*.75:.0f} Z" fill="#f4f6fa"/>'
         f'<path d="M {sx+s*.1:.0f},{sy-s*.75:.0f} L {sx+s*.55:.0f},{sy-s*.75:.0f} C {sx+s*.62:.0f},{sy-s*.3:.0f} {sx+s*.4:.0f},{sy:.0f} {sx+s*.3:.0f},{sy:.0f} L {sx+s*.05:.0f},{sy:.0f} Z" fill="#c9d2e2"/>'
         f'<path d="M {sx-s*.5:.0f},{sy-s*.6:.0f} L {sx+s*.5:.0f},{sy-s*.6:.0f} M {sx-s*.45:.0f},{sy-s*.18:.0f} L {sx+s*.45:.0f},{sy-s*.18:.0f}" stroke="#2f5aa8" stroke-width="{max(.8,s*.05):.1f}"/>'
         f'<path d="M {sx-s*.3:.0f},{sy-s*.42:.0f} q {s*.15:.0f},{-s*.12:.0f} {s*.3:.0f},0 q {s*.15:.0f},{s*.12:.0f} {s*.3:.0f},0" stroke="#2f5aa8" stroke-width="{max(.8,s*.04):.1f}" fill="none"/>'
         f'<ellipse cx="{sx:.0f}" cy="{sy-s*.75:.0f}" rx="{s*.55:.0f}" ry="{s*.1:.0f}" fill="#2f5aa8"/>')
    for k in range(9):
        o += f'<circle cx="{sx + r.uniform(-.7,.7)*s:.0f}" cy="{sy - s*r.uniform(1.0,1.7):.0f}" r="{s*r.uniform(.22,.34):.0f}" fill="{r.choice(["#3f8a52","#4f9a5c","#6cb86a"])}"/>'
    for k in range(16):
        o += f'<circle cx="{sx + r.uniform(-.8,.8)*s:.0f}" cy="{sy - s*r.uniform(1.0,1.9):.0f}" r="{max(1,s*.07):.1f}" fill="{r.choice(["#f06a8a","#f7a8c0","#ffd0dc"])}"/>'
    return o

def censer(cam, X, Z, size=1.2):
    """bronze tripod incense burner on a marble base."""
    sx, sy = cam.p(X, 0, Z); s = cam.scale(X, Z, size)
    return (f'<ellipse cx="{sx+s*.25:.0f}" cy="{sy:.0f}" rx="{s*.6:.0f}" ry="{s*.1:.0f}" fill="#2a1e28" opacity=".3" filter="url(#soft)"/>'
            f'<rect x="{sx-s*.42:.0f}" y="{sy-s*.18:.0f}" width="{s*.84:.0f}" height="{s*.18:.0f}" fill="#f0ece4"/><rect x="{sx+s*.1:.0f}" y="{sy-s*.18:.0f}" width="{s*.32:.0f}" height="{s*.18:.0f}" fill="#d3cdc2"/>'
            f'<path d="M {sx-s*.28:.0f},{sy-s*.18:.0f} L {sx-s*.22:.0f},{sy-s*.4:.0f} M {sx+s*.28:.0f},{sy-s*.18:.0f} L {sx+s*.22:.0f},{sy-s*.4:.0f}" stroke="#5a4a2a" stroke-width="{max(1,s*.06):.1f}"/>'
            f'<path d="M {sx-s*.34:.0f},{sy-s*.72:.0f} C {sx-s*.36:.0f},{sy-s*.4:.0f} {sx+s*.36:.0f},{sy-s*.4:.0f} {sx+s*.34:.0f},{sy-s*.72:.0f} Z" fill="#8a6a34"/>'
            f'<path d="M {sx+s*.05:.0f},{sy-s*.72:.0f} L {sx+s*.34:.0f},{sy-s*.72:.0f} C {sx+s*.35:.0f},{sy-s*.52:.0f} {sx+s*.2:.0f},{sy-s*.44:.0f} {sx+s*.05:.0f},{sy-s*.43:.0f} Z" fill="#6a4f24"/>'
            f'<path d="M {sx-s*.4:.0f},{sy-s*.74:.0f} L {sx+s*.4:.0f},{sy-s*.74:.0f} L {sx+s*.36:.0f},{sy-s*.8:.0f} L {sx-s*.36:.0f},{sy-s*.8:.0f} Z" fill="#c9a24a"/>'
            f'<path d="M {sx-s*.2:.0f},{sy-s*.8:.0f} L {sx-s*.2:.0f},{sy-s*.95:.0f} L {sx-s*.12:.0f},{sy-s*.95:.0f} M {sx+s*.2:.0f},{sy-s*.8:.0f} L {sx+s*.2:.0f},{sy-s*.95:.0f} L {sx+s*.12:.0f},{sy-s*.95:.0f}" stroke="#c9a24a" stroke-width="{max(1,s*.05):.1f}" fill="none"/>'
            f'<path d="M {sx:.0f},{sy-s*.85:.0f} C {sx-s*.1:.0f},{sy-s*1.2:.0f} {sx+s*.12:.0f},{sy-s*1.4:.0f} {sx:.0f},{sy-s*1.8:.0f}" stroke="#ffffff" stroke-width="{max(1,s*.05):.1f}" fill="none" opacity=".45"/>')

def fg_props(cam, st, time):
    o = ''
    if st == 0:
        o += rock(cam, -3.4, 4.6, 0.6, 2)
        sx, sy = cam.p(2.6, 0, 4.2); s = cam.scale(2.6, 4.2, 0.6)   # cracked urn lying on its side
        o += (f'<ellipse cx="{sx:.0f}" cy="{sy-s*.4:.0f}" rx="{s*.8:.0f}" ry="{s*.45:.0f}" fill="#7a6a5e"/><ellipse cx="{sx-s*.7:.0f}" cy="{sy-s*.4:.0f}" rx="{s*.18:.0f}" ry="{s*.32:.0f}" fill="#3a2e2c"/>'
              f'<path d="M {sx:.0f},{sy-s*.8:.0f} l {s*.1:.0f},{s*.3:.0f} l {-s*.15:.0f},{s*.2:.0f}" stroke="#3a2e2c" stroke-width="1.2" fill="none"/>')
    elif st >= 3:
        o += rock(cam, -3.4, 4.6, 0.6, 2) + shrub(cam, -4.4, 5.0, 0.7, True, 3) + shrub(cam, -2.6, 5.4, 0.45, False, 4)
        if st >= 4:
            o += planter(cam, -3.4, 16.4, 0.9, 11) + planter(cam, 3.4, 16.4, 0.9, 12) + censer(cam, 0, 14.6, 1.25)
            o += planter(cam, -5.0, 7.5, 0.8, 13)
            o += pot(cam, 1.5, 3.6, 0.6, 5) + pot(cam, -1.5, 3.6, 0.6, 6) + shrub(cam, 4.2, 4.6, 0.6, True, 7)
    return o

def grade(time, st, chars=False):
    if time == 'grey':
        return '<rect width="540" height="960" fill="#5a5f7a" opacity=".16" style="mix-blend-mode:multiply"/>'
    if time == 'dusk':
        return '<rect width="540" height="960" fill="#2e2a6a" opacity=".36" style="mix-blend-mode:multiply"/>'
    return '<rect width="540" height="960" fill="#fff6ee" opacity=".04"/>'

def beams(time, st, box=(0, 0, 360, 960)):
    if time == 'dusk':
        return ''
    op = .55 if time == 'day' else .25
    return (f'<path d="M -40,0 L 200,0 L 520,960 L 140,960 Z" fill="url(#beamG)" opacity="{op}" filter="url(#haze)" style="mix-blend-mode:screen"/>'
            + dust(31 + st, (40, 260, 400, 760), 26 if time == 'day' else 18))

def relight_lanterns(cam):
    o = ''
    for x in (-5.4, -1.8, 1.8, 5.4):
        o += lantern(cam, x, 2.85, 19.7, True)
    for m in (-1, 1):
        for z in (9.4, 12.6, 15.8):
            o += lantern(cam, 7 * m - 0.3 * m, 2.7, z + 1.6, True, 0.3)
    for (x, z) in ((3.0 + 0.3, 14.0 + 0.2), (7.0 - 0.3, 14.0 + 0.2)):
        o += lantern(cam, x, 2.45, z, True, 0.26)
    return o

WIDE = dict(x=0.6, y=2.7, z=1.2, f=520, hy=320)

def south(cam, st, time):
    """inner face of the south wall and gate, seen when the camera turns round (yaw = pi)."""
    p = palette(st, time); o = ''
    o += poly(cam, [(-12, 0, 1.0), (12, 0, 1.0), (12, 3.0, 1.0), (-12, 3.0, 1.0)], p['lane'])
    o += poly(cam, [(-12, 0, 1.01), (12, 0, 1.01), (12, 0.5, 1.01), (-12, 0.5, 1.01)], p['base_s'])
    o += poly(cam, [(-12.3, 3.0, 1.2), (12.3, 3.0, 1.2), (12.3, 3.4, 0.8), (-12.3, 3.4, 0.8)], p['roof'])
    o += poly(cam, [(-2.4, 0, 1.2), (2.4, 0, 1.2), (2.4, 3.5, 1.2), (-2.4, 3.5, 1.2)], p['col'])
    o += painted_beam(cam, -2.4, 2.4, 2.95, 3.5, 1.21, p)
    o += poly(cam, [(-1.3, 0.1, 1.21), (1.3, 0.1, 1.21), (1.3, 2.8, 1.21), (-1.3, 2.8, 1.21)], '#a9d0ee' if time != 'dusk' else '#5a5a96')
    o += poly(cam, [(-1.3, 0.1, 1.205), (1.3, 0.1, 1.205), (1.3, 1.6, 1.205), (-1.3, 1.6, 1.205)], p['lane'])
    o += poly(cam, [(-1.3, 1.6, 1.204), (1.3, 1.6, 1.204), (1.3, 1.9, 1.204), (-1.3, 1.9, 1.204)], p['roof'])
    for m in (-1, 1):   # gate leaves swung open toward the courtyard
        o += poly(cam, [(1.3 * m, 0.1, 1.22), (1.6 * m, 0.1, 2.4), (1.6 * m, 2.8, 2.4), (1.3 * m, 2.8, 1.22)], p['col'])
    o += poly(cam, [(-2.8, 3.5, 1.5), (2.8, 3.5, 1.5), (2.3, 4.8, 0.5), (-2.3, 4.8, 0.5)], p['roof'])
    for k in range(1, 14):
        t = k / 14
        o += line(cam, (-2.8 + 5.6 * t, 3.5, 1.5), (-2.3 + 4.6 * t, 4.8, 0.5), p['roof_d'], .8)
    if st >= 4:
        o += lantern(cam, -1.9, 2.9, 1.5, time == 'dusk', 0.36) + lantern(cam, 1.9, 2.9, 1.5, time == 'dusk', 0.36)
    return o

def courtyard(cam, stage=0, time='grey', extras='', fg=''):
    """extras: characters / props placed in the scene (drawn after the ground, before the foreground)."""
    if cam.ca < 0:   # looking south toward the gate
        o = sky(time) + south(cam, stage, time) + wing(cam, stage, time, -1) + wing(cam, stage, time, 1)
        o += ground(cam, stage, time) + tree(cam, stage, time) + pond(cam, stage, time) + pavilion(cam, stage, time)
    else:
        o = sky(time) + far_bg(cam, time) + hall(cam, stage, time) + wing(cam, stage, time, -1) + wing(cam, stage, time, 1)
        o += ground(cam, stage, time) + pavilion(cam, stage, time) + pond(cam, stage, time) + tree(cam, stage, time)
    o += extras + grade(time, stage, True)
    if time == 'dusk' and stage >= 4:
        for (x, z) in ((-5.4, 19.4), (-1.8, 19.4), (1.8, 19.4), (5.4, 19.4), (-6.4, 11), (6.4, 11), (-6.4, 14.2), (6.4, 14.2), (3.5, 14.2), (6.1, 9.4)):
            sx, sy = cam.p(x, 0, z); rr = cam.scale(x, z, 2.4)
            o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{rr:.0f}" ry="{rr*0.35:.0f}" fill="#ffcfa8" opacity=".22" filter="url(#haze)" style="mix-blend-mode:screen"/>'
        o += relight_lanterns(cam)
    o += fg_props(cam, stage, time) + fg + beams(time, stage)
    if time == 'dusk':
        o += dust(41, (60, 300, 480, 700), 16, '#ffe8d4')
    return o

def frame(inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 960" width="540" height="960">{DEFS}{inner}{TEX}</svg>'
