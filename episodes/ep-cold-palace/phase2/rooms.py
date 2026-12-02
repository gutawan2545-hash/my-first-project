# Interiors and the gate, drawn with the same camera as the courtyard.
import random, math
from world import *
from palace import lantern, lattice_panel, palette, shrub, sky

def _room_shell(cam, w, h, d, wall, wall_s, floor, floor_l, ceil='#7a3e36'):
    o = ''
    o += poly(cam, [(-w, h, 0), (w, h, 0), (w, h, d), (-w, h, d)], ceil)
    o += poly(cam, [(-w, 0, d), (w, 0, d), (w, h, d), (-w, h, d)], wall)
    o += poly(cam, [(-w, 0, 0), (-w, 0, d), (-w, h, d), (-w, h, 0)], wall_s)
    o += poly(cam, [(w, 0, 0), (w, 0, d), (w, h, d), (w, h, 0)], mix(wall_s, '#000000', .12))
    o += poly(cam, [(-w, 0, 0), (w, 0, 0), (w, 0, d), (-w, 0, d)], floor)
    for k in range(1, 14):   # floor planks
        x = -w + 2 * w * k / 14
        o += line(cam, (x, 0, 0.3), (x, 0, d), floor_l, 0.8, 'opacity=".6"')
    for z in [d * t for t in (0.3, 0.6)]:   # ceiling beams
        o += poly(cam, [(-w, h - 0.25, z), (w, h - 0.25, z), (w, h, z + 0.25), (-w, h, z + 0.25)], '#2f7480')
        o += poly(cam, [(-w, h - 0.25, z), (w, h - 0.25, z), (w, h - 0.2, z + 0.05), (-w, h - 0.2, z + 0.05)], '#e2b85a')
    return o

def bed(cam, x0, x1, z0, z1, st, cols):
    """canopy bed against the back wall."""
    o = ''
    wood, wood_l = cols['wood'], cols['wood_l']
    o += poly(cam, [(x0, 0, z0), (x1, 0, z0), (x1, 0.5, z0), (x0, 0.5, z0)], wood)
    o += poly(cam, [(x0, 0.5, z0), (x1, 0.5, z0), (x1, 0.5, z1), (x0, 0.5, z1)], cols['sheet'])
    o += poly(cam, [(x0, 0.5, z0), (x1, 0.5, z0), (x1, 0.62, z0 + 0.6), (x0, 0.62, z0 + 0.6)], cols['quilt'])
    o += poly(cam, [(x0 + 0.2, 0.55, z1 - 0.5), (x1 - 0.2, 0.55, z1 - 0.5), (x1 - 0.2, 0.75, z1 - 0.3), (x0 + 0.2, 0.75, z1 - 0.3)], cols['pillow'])
    for (x, z) in ((x0, z0), (x1, z0)):
        o += poly(cam, [(x - 0.06, 0, z), (x + 0.06, 0, z), (x + 0.06, 2.3, z), (x - 0.06, 2.3, z)], wood_l)
    o += poly(cam, [(x0 - 0.1, 2.2, z0), (x1 + 0.1, 2.2, z0), (x1 + 0.1, 2.45, z0), (x0 - 0.1, 2.45, z0)], wood)
    o += poly(cam, [(x0, 2.45, z0), (x1, 2.45, z0), (x1, 2.45, z1), (x0, 2.45, z1)], mix(wood, '#000000', .3))
    # curtains
    cur = cols['curtain']
    if st >= 4:
        for (xa, xb) in ((x0, x0 + 0.35), (x1 - 0.35, x1)):
            o += poly(cam, [(xa, 2.2, z0 - 0.02), (xb, 2.2, z0 - 0.02), (xb + (0.1 if xa == x0 else -0.1), 0.6, z0 - 0.02), (xa, 0.4, z0 - 0.02)], cur, 'opacity=".85"')
        o += poly(cam, [(x0, 2.2, z0 - 0.03), (x1, 2.2, z0 - 0.03), (x1, 1.95, z0 - 0.03), ((x0 + x1) / 2, 2.05, z0 - 0.03), (x0, 1.95, z0 - 0.03)], cur)
    else:   # torn, greyed curtains
        o += poly(cam, [(x0, 2.2, z0 - 0.02), (x0 + 0.5, 2.2, z0 - 0.02), (x0 + 0.3, 1.2, z0 - 0.02), (x0 + 0.45, 0.9, z0 - 0.02), (x0, 0.8, z0 - 0.02)], cur, 'opacity=".7"')
        o += poly(cam, [(x1 - 0.3, 2.2, z0 - 0.02), (x1, 2.2, z0 - 0.02), (x1, 1.6, z0 - 0.02), (x1 - 0.2, 1.8, z0 - 0.02)], cur, 'opacity=".7"')
    return o

def table(cam, x, z, w, d, h, wood, top, items=''):
    o = poly(cam, [(x - w, h, z - d), (x + w, h, z - d), (x + w, h, z + d), (x - w, h, z + d)], top)
    o += poly(cam, [(x - w, h - 0.08, z - d), (x + w, h - 0.08, z - d), (x + w, h, z - d), (x - w, h, z - d)], wood)
    for (a, b) in ((x - w + 0.06, z - d), (x + w - 0.06, z - d)):
        o += poly(cam, [(a - 0.04, 0, b), (a + 0.04, 0, b), (a + 0.04, h - 0.08, b), (a - 0.04, h - 0.08, b)], wood)
    return o + items

def vase(cam, X, Y, Z, size, col='#d7e8e0', branch=True):
    sx, sy = cam.p(X, Y, Z); s = cam.scale(X, Z, size)
    o = (f'<path d="M {sx-s*.15:.0f},{sy-s:.0f} L {sx+s*.15:.0f},{sy-s:.0f} C {sx+s*.15:.0f},{sy-s*.7:.0f} {sx+s*.4:.0f},{sy-s*.6:.0f} {sx+s*.4:.0f},{sy-s*.3:.0f} C {sx+s*.4:.0f},{sy:.0f} {sx-s*.4:.0f},{sy:.0f} {sx-s*.4:.0f},{sy-s*.3:.0f} C {sx-s*.4:.0f},{sy-s*.6:.0f} {sx-s*.15:.0f},{sy-s*.7:.0f} {sx-s*.15:.0f},{sy-s:.0f} Z" fill="{col}"/>'
         f'<path d="M {sx+s*.05:.0f},{sy-s*.7:.0f} C {sx+s*.3:.0f},{sy-s*.6:.0f} {sx+s*.38:.0f},{sy-s*.45:.0f} {sx+s*.38:.0f},{sy-s*.3:.0f} C {sx+s*.38:.0f},{sy-s*.1:.0f} {sx+s*.2:.0f},{sy-s*.04:.0f} {sx+s*.05:.0f},{sy-s*.02:.0f} Z" fill="#000" opacity=".12"/>'
         f'<path d="M {sx-s*.35:.0f},{sy-s*.32:.0f} L {sx+s*.35:.0f},{sy-s*.32:.0f}" stroke="#5f8f80" stroke-width="{max(.6,s*.04):.1f}"/>')
    if branch:
        r = random.Random(int(X * 10))
        o += f'<path d="M {sx:.0f},{sy-s:.0f} C {sx-s*.2:.0f},{sy-s*1.5:.0f} {sx-s*.6:.0f},{sy-s*1.8:.0f} {sx-s*.8:.0f},{sy-s*2.1:.0f} M {sx:.0f},{sy-s:.0f} C {sx+s*.3:.0f},{sy-s*1.4:.0f} {sx+s*.5:.0f},{sy-s*1.6:.0f} {sx+s*.7:.0f},{sy-s*1.9:.0f}" stroke="#4a3a36" stroke-width="{max(.6,s*.04):.1f}" fill="none"/>'
        for k in range(12):
            o += f'<circle cx="{sx + r.uniform(-.9,.8)*s:.0f}" cy="{sy - s*r.uniform(1.4,2.1):.0f}" r="{max(.8,s*.06):.1f}" fill="{r.choice(["#f6dbe0","#fbeef0","#eec2cc"])}"/>'
    return o

def cobweb(x, y, s, flip=1):
    return (f'<g transform="translate({x},{y}) scale({flip*s},{s})" opacity=".55"><path d="M 0,0 L 60,0 M 0,0 L 0,60 M 0,0 L 50,30 M 0,0 L 30,50" stroke="#eceaf0" stroke-width="1"/>'
            f'<path d="M 16,0 Q 12,8 0,16 M 32,0 Q 24,18 0,32 M 48,0 Q 36,28 0,48" stroke="#eceaf0" stroke-width=".8" fill="none"/></g>')

def bedroom(cam, st=0, time='day', style='cold', extras=''):
    """the main bedroom in the hall's west half. style='palace' is Lin Yue's original quarters (scene 1)."""
    w, h, d = 3.4, 3.3, 7.0
    if style == 'palace':
        cols = dict(wall='#fbe9ec', wall_s='#efd0d6', floor='#9a6050', floor_l='#7a4a3e', wood='#a8303e', wood_l='#cc4a52',
                    sheet='#fdf4f2', quilt='#ec8fae', pillow='#fbd6e2', curtain='#f8c6d8')
    elif st >= 2:
        cols = dict(wall='#f8eedf', wall_s='#ead9c2', floor='#a06a48', floor_l='#7e5034', wood='#b0302a', wood_l='#d24a3c',
                    sheet='#fdf8ef', quilt='#6cc0a0', pillow='#fbe0e6', curtain='#c4ecd8')
    else:
        cols = dict(wall='#bdb2a8', wall_s='#a49890', floor='#7a6658', floor_l='#5e4e44', wood='#7e4a42', wood_l='#965c52',
                    sheet='#c2b8ac', quilt='#a39a8c', pillow='#b4aa9e', curtain='#c2bab0')
    o = _room_shell(cam, w, h, d, cols['wall'], cols['wall_s'], cols['floor'], cols['floor_l'])
    # window in the back wall with the garden beyond
    win = ((0.4, 1.0, d), (2.6, 1.0, d), (2.6, 2.6, d), (0.4, 2.6, d))
    o += poly(cam, list(win), '#cfe0e8' if time == 'day' else '#9aa0b8')
    p = palette(st if style != 'palace' else 4, time)
    o += lattice_panel(cam, win, dict(p, paper='#f4efe6' if (st >= 2 or style == 'palace') else '#b8afa4'), 6, 5, broken=(st < 2 and style == 'cold'), seed=4)
    # side window on the right wall
    o += lattice_panel(cam, ((w, 1.0, 2.0), (w, 1.0, 4.0), (w, 2.6, 4.0), (w, 2.6, 2.0)), dict(p, paper='#efe9de' if st >= 2 or style == 'palace' else '#a9a096'), 5, 5)
    o += bed(cam, -w + 0.05, -w + 1.9, 4.6, d - 0.05, st if style != 'palace' else 4, cols)
    # wardrobe on the right against the back wall
    wx0, wx1 = 1.8, 3.3
    o += poly(cam, [(wx0, 0, d - 0.6), (wx1, 0, d - 0.6), (wx1, 2.2, d - 0.6), (wx0, 2.2, d - 0.6)], cols['wood'])
    o += line(cam, ((wx0 + wx1) / 2, 0.1, d - 0.61), ((wx0 + wx1) / 2, 2.1, d - 0.61), cols['wood_l'], 1.4)
    o += grid(cam, ((wx0 + 0.1, 0.2, d - 0.61), (wx1 - 0.1, 0.2, d - 0.61), (wx1 - 0.1, 2.0, d - 0.61), (wx0 + 0.1, 2.0, d - 0.61)), 2, 3, cols['wood_l'], 1)
    # round table + stools
    o += table(cam, 0.6, 3.6, 0.55, 0.45, 0.78, cols['wood'], cols['wood_l'])
    if style == 'cold' and st < 2:
        o += poly(cam, [(-0.6, 0, 2.8), (-0.1, 0, 2.6), (-0.15, 0.08, 2.75), (-0.62, 0.1, 2.95)], cols['wood_l'])   # broken stool on its side
        r = random.Random(3)
        for _ in range(40):   # dust on the floor
            x, z = r.uniform(-3, 3), r.uniform(0.8, 6.5)
            sx, sy = cam.p(x, 0, z); s = cam.scale(x, z, 0.05)
            o += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{max(.6,s):.1f}" fill="#b8ada0" opacity=".5"/>'
        o += cobweb(0, 0, 1.6) + cobweb(540, 0, 1.4, -1) + cobweb(70, 220, 0.8)
        o += poly(cam, [(-w, 1.8, 2.0), (-w, 2.6, 3.0), (-w, 2.2, 3.4), (-w, 1.4, 2.4)], '#6f6668', 'opacity=".45"')
    else:
        o += vase(cam, 0.6, 0.78, 3.6, 0.35)
        o += f'<g>{lantern(cam, -1.2, 2.5, 3.4, time == "dusk", 0.3)}</g>'
        if style == 'cold' and st >= 4:   # rug, folding screen, plants
            o += poly(cam, [(-1.6, 0.01, 2.2), (2.2, 0.01, 2.2), (2.2, 0.01, 5.0), (-1.6, 0.01, 5.0)], '#2f6a8a')
            o += poly(cam, [(-1.4, 0.015, 2.4), (2.0, 0.015, 2.4), (2.0, 0.015, 4.8), (-1.4, 0.015, 4.8)], '#e2b85a', 'opacity=".35"')
            o += poly(cam, [(2.4, 0, 2.4), (3.3, 0, 2.2), (3.3, 1.8, 2.2), (2.4, 1.8, 2.4)], '#e9e3d6')
            o += grid(cam, ((2.4, 0.1, 2.4), (3.3, 0.1, 2.2), (3.3, 1.7, 2.2), (2.4, 1.7, 2.4)), 3, 1, '#4a3226', 1.4)
            o += shrub(cam, -2.8, 2.2, 0.6, True, 8)
        o = o.replace(table(cam, 0.6, 3.6, 0.55, 0.45, 0.78, cols['wood'], cols['wood_l']), table(cam, 0.6, 3.6, 0.55, 0.45, 0.78, cols['wood'], cols['wood_l']))
    o += extras
    # light: window beam and grade
    if time == 'day':
        bx, by = cam.p(1.5, 2.6, d); bx2, by2 = cam.p(1.5, 1.0, d)
        o += f'<path d="M {bx-60:.0f},{by:.0f} L {bx+60:.0f},{by:.0f} L {bx2+260:.0f},960 L {bx2-160:.0f},960 Z" fill="url(#beamG)" opacity="{.7 if st>=2 or style=="palace" else .45}" filter="url(#haze)" style="mix-blend-mode:screen"/>'
        o += dust(51, (bx - 80, by, bx + 200, 800), 24)
    if style == 'cold' and st < 2:
        o += '<rect width="540" height="960" fill="#4a4e6a" opacity=".18" style="mix-blend-mode:multiply"/>'
    elif time == 'dusk':
        o += '<rect width="540" height="960" fill="#2e2a6a" opacity=".36" style="mix-blend-mode:multiply"/>'
    return o

def tearoom(cam, time='day', extras=''):
    """the living room / tea corner in the hall's east half, a moon window onto the garden."""
    w, h, d = 4.0, 3.3, 6.0
    o = _room_shell(cam, w, h, d, '#f8eedf', '#ead9c2', '#a06a48', '#7e5034')
    cx, cy, r = 0.0, 1.7, 1.15
    pts = [(cx + r * math.cos(a), cy + r * math.sin(a), d) for a in [i * math.pi / 20 for i in range(40)]]
    o += poly(cam, pts, '#9fc3a8' if time == 'day' else '#4a4a78')
    # garden seen through the window: shrubs and the pavilion roof
    sx, sy = cam.p(0, 1.7, d); s = cam.scale(0, d, 1.0)
    o += (f'<g clip-path="url(#moon)"><rect x="{sx-s*1.2:.0f}" y="{sy-s*1.2:.0f}" width="{s*2.4:.0f}" height="{s*1.4:.0f}" fill="#cfe0e8"/>'
          f'<path d="M {sx-s*.8:.0f},{sy-s*.1:.0f} L {sx+s*.1:.0f},{sy-s*.7:.0f} L {sx+s*1.0:.0f},{sy-s*.1:.0f} Z" fill="#3d3f4a"/>'
          f'<circle cx="{sx-s*.7:.0f}" cy="{sy+s*.5:.0f}" r="{s*.6:.0f}" fill="#6f9568"/><circle cx="{sx+s*.6:.0f}" cy="{sy+s*.6:.0f}" r="{s*.55:.0f}" fill="#5f845c"/></g>')
    o = o.replace('<g clip-path="url(#moon)">', f'<clipPath id="moon"><circle cx="{sx:.0f}" cy="{sy:.0f}" r="{s*1.12:.0f}"/></clipPath><g clip-path="url(#moon)">')
    o += line(cam, (cx - r, 1.7, d - 0.01), (cx + r, 1.7, d - 0.01), '#4a3226', 0)   # no-op spacer
    for i in range(40):
        a, b = pts[i], pts[(i + 1) % 40]
        o += line(cam, a, b, '#b0302a', 6)
    # shelves with porcelain on the left wall
    for y in (1.0, 1.6, 2.2):
        o += poly(cam, [(-w, y, 1.4), (-w, y, 3.6), (-w + 0.35, y, 3.6), (-w + 0.35, y, 1.4)], '#b0302a')
        for z in (1.8, 2.5, 3.2):
            o += vase(cam, -w + 0.18, y, z, 0.3, '#dfeee6' if z != 2.5 else '#cfe0f0', branch=False)
    # low tea table, cushions, tea set
    o += table(cam, 0.4, 3.0, 0.8, 0.5, 0.42, '#8e2420', '#b0302a')
    for (x, z) in ((-0.9, 3.0), (1.7, 3.0)):
        o += poly(cam, [(x - 0.35, 0.02, z - 0.35), (x + 0.35, 0.02, z - 0.35), (x + 0.35, 0.16, z - 0.35), (x - 0.35, 0.16, z - 0.35)], '#3f9a7a')
        o += poly(cam, [(x - 0.35, 0.16, z - 0.35), (x + 0.35, 0.16, z - 0.35), (x + 0.35, 0.16, z + 0.35), (x - 0.35, 0.16, z + 0.35)], '#6cc0a0')
    o += vase(cam, 0.2, 0.42, 3.0, 0.18, '#e8f1ec', False) + vase(cam, 0.7, 0.42, 3.1, 0.1, '#e8f1ec', False)
    o += f'<g>{lantern(cam, 2.6, 2.6, 3.2, time == "dusk", 0.32)}</g>' + vase(cam, 3.3, 0, 5.4, 0.8, '#d7e8e0')
    o += extras
    if time == 'day':
        o += f'<path d="M {sx-s*1.1:.0f},{sy-s*1.1:.0f} L {sx+s*1.1:.0f},{sy-s*1.1:.0f} L {sx+s*3:.0f},960 L {sx-s*1:.0f},960 Z" fill="url(#beamG)" opacity=".7" filter="url(#haze)" style="mix-blend-mode:screen"/>' + dust(61, (sx - 100, sy, sx + 200, 760), 22)
    return o

def throne(cam, extras=''):
    """the emperor's study hall: deep red columns, muted gold screen, desk piled with memorials."""
    w, h, d = 6.0, 5.0, 10.0
    o = _room_shell(cam, w, h, d, '#9a2e2e', '#7e2226', '#5a3e36', '#46302a', '#2f5f6a')
    # screen behind the throne
    o += poly(cam, [(-2.6, 0.5, d - 0.4), (2.6, 0.5, d - 0.4), (2.6, 3.4, d - 0.4), (-2.6, 3.4, d - 0.4)], '#e2b85a')
    o += grid(cam, ((-2.6, 0.5, d - 0.41), (2.6, 0.5, d - 0.41), (2.6, 3.4, d - 0.41), (-2.6, 3.4, d - 0.41)), 5, 1, '#6a4a2a', 3)
    sx, sy = cam.p(0, 2.0, d - 0.42); s = cam.scale(0, d - 0.4, 1)
    o += f'<path d="M {sx-s*.8:.0f},{sy+s*.3:.0f} C {sx-s:.0f},{sy-s*.4:.0f} {sx-s*.2:.0f},{sy-s*.8:.0f} {sx+s*.3:.0f},{sy-s*.5:.0f} C {sx+s*.8:.0f},{sy-s*.2:.0f} {sx+s*.6:.0f},{sy+s*.4:.0f} {sx:.0f},{sy+s*.3:.0f}" stroke="#e6cf94" stroke-width="{s*.12:.1f}" fill="none"/>'
    for x in (-4.5, -2.4, 2.4, 4.5):
        o += poly(cam, [(x - 0.3, 0, d - 1.4), (x + 0.3, 0, d - 1.4), (x + 0.3, h, d - 1.4), (x - 0.3, h, d - 1.4)], '#c0342c')
        o += poly(cam, [(x - 0.3, 0, d - 1.41), (x - 0.12, 0, d - 1.41), (x - 0.12, h, d - 1.41), (x - 0.3, h, d - 1.41)], '#e05a46')
    # dais and desk
    o += poly(cam, [(-3, 0, 5.2), (3, 0, 5.2), (3, 0.4, 5.2), (-3, 0.4, 5.2)], '#4a3030')
    o += poly(cam, [(-3, 0.4, 5.2), (3, 0.4, 5.2), (3, 0.4, 9), (-3, 0.4, 9)], '#5a3a36')
    o += extras
    o += poly(cam, [(-1.6, 0.4, 5.6), (1.6, 0.4, 5.6), (1.6, 1.25, 5.6), (-1.6, 1.25, 5.6)], '#4a2a26')
    o += poly(cam, [(-1.7, 1.25, 5.5), (1.7, 1.25, 5.5), (1.7, 1.25, 6.4), (-1.7, 1.25, 6.4)], '#6a3e36')
    for k, x in enumerate((-1.2, -0.8, 1.0)):
        for j in range(4 - k):
            o += poly(cam, [(x - 0.25, 1.25 + j * 0.05, 5.8), (x + 0.25, 1.25 + j * 0.05, 5.8), (x + 0.25, 1.3 + j * 0.05, 5.8), (x - 0.25, 1.3 + j * 0.05, 5.8)], '#efe2c4' if j % 2 else '#d9c9a4')
    o += '<rect width="540" height="960" fill="#3a2440" opacity=".1" style="mix-blend-mode:multiply"/>'
    bx, by = cam.p(-4, 4.6, d)
    o += f'<path d="M {bx:.0f},{by:.0f} L {bx+80:.0f},{by:.0f} L 400,960 L 120,960 Z" fill="url(#beamG)" opacity=".5" filter="url(#haze)" style="mix-blend-mode:screen"/>' + dust(71, (100, 200, 400, 700), 18)
    return o

def peony_hall(cam, extras=''):
    """garden terrace of the main palace where the other concubines compete."""
    o = sky('day')
    o += poly(cam, [(-12, 0, 18), (12, 0, 18), (12, 4, 18), (-12, 4, 18)], '#e7d9d6')
    for x in range(-10, 12, 4):
        o += poly(cam, [(x - 0.25, 0, 17), (x + 0.25, 0, 17), (x + 0.25, 4, 17), (x - 0.25, 4, 17)], '#8e2a2e')
    o += poly(cam, [(-12.5, 4, 17), (12.5, 4, 17), (12, 6.5, 20), (-12, 6.5, 20)], '#5a3a44')
    o += poly(cam, [(-12, 0, 0), (12, 0, 0), (12, 0, 18), (-12, 0, 18)], '#cdbfb8')
    o += grid(cam, ((-12, 0, 0), (12, 0, 0), (12, 0, 18), (-12, 0, 18)), 24, 18, '#b5a69e', 0.6)
    r = random.Random(5)
    for k in range(10):   # peony bushes
        x = r.choice([-1, 1]) * r.uniform(3, 8); z = r.uniform(5, 16)
        o += shrub(cam, x, z, 0.8, False, k)
        sx, sy = cam.p(x, 0.6, z); s = cam.scale(x, z, 0.25)
        for j in range(4):
            o += f'<circle cx="{sx + r.uniform(-2,2)*s:.0f}" cy="{sy - r.uniform(0,2)*s:.0f}" r="{s*.6:.0f}" fill="{r.choice(["#e9a0b6","#f4c6d2","#d97a9a"])}"/>'
    o += extras
    o += '<rect width="540" height="960" fill="#fff0f2" opacity=".06"/>' + dust(81, (60, 200, 480, 700), 18)
    return o

def gate(cam, st=0, time='grey', open_=0.0, extras='', inside_view=None):
    """the outer gate seen from the lane. open_ 0..1 swings both leaves inward."""
    p = palette(st, time)
    o = sky(time)
    # lane walls either side
    o += poly(cam, [(-14, 0, 6), (-2.2, 0, 6), (-2.2, 3.0, 6), (-14, 3.0, 6)], p['lane'])
    o += poly(cam, [(2.2, 0, 6), (14, 0, 6), (14, 3.0, 6), (2.2, 3.0, 6)], p['lane'])
    o += poly(cam, [(-14, 0, 5.99), (14, 0, 5.99), (14, 0.5, 5.99), (-14, 0.5, 5.99)], p['base_s'])
    for (a, b) in ((-14, -2.2), (2.2, 14)):
        o += poly(cam, [(a, 3.0, 5.8), (b, 3.0, 5.8), (b, 3.4, 6.2), (a, 3.4, 6.2)], p['roof'])
    if st < 2:
        o += poly(cam, [(-6, 0.4, 5.99), (-3.4, 0.2, 5.99), (-3.0, 1.6, 5.99), (-5.6, 1.9, 5.99)], '#6f6668', 'opacity=".55"')
        o += poly(cam, [(4, 1.2, 5.99), (6.5, 1.0, 5.99), (6.2, 2.4, 5.99), (4.4, 2.2, 5.99)], '#6f6668', 'opacity=".45"')
    # gate house
    o += poly(cam, [(-2.4, 0, 5.9), (2.4, 0, 5.9), (2.4, 3.6, 5.9), (-2.4, 3.6, 5.9)], p['panel'])
    o += poly(cam, [(-2.4, 3.2, 5.89), (2.4, 3.2, 5.89), (2.4, 3.6, 5.89), (-2.4, 3.6, 5.89)], p['beam'])
    # doorway: courtyard visible when open
    dw = [(-1.3, 0.2, 6.0), (1.3, 0.2, 6.0), (1.3, 2.8, 6.0), (-1.3, 2.8, 6.0)]
    o += poly(cam, dw, '#1e1820')
    if inside_view and open_ > 0:
        x0, y0 = cam.p(-1.3, 2.8, 6.0); x1, y1 = cam.p(1.3, 0.2, 6.0)
        o += f'<clipPath id="door"><rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}"/></clipPath><g clip-path="url(#door)">{inside_view}</g>'
    for m in (-1, 1):
        hx = 1.3 * m; a = open_ * 1.35
        tip = (hx - m * 1.3 * math.cos(a), hx and 0, 6.0 + 1.3 * math.sin(a))
        leaf = [(hx, 0.2, 6.0), (tip[0], 0.2, tip[2]), (tip[0], 2.8, tip[2]), (hx, 2.8, 6.0)]
        o += poly(cam, leaf, p['col'] if st >= 2 else '#6e4a42')
        o += grid(cam, tuple(leaf), 1, 5, p['col_l'], 1.4)
        # studs and a ring knocker
        rp = quad_pt(tuple(leaf), 0.82, 0.55); sx, sy = cam.p(*rp); s = cam.scale(rp[0], rp[2], 0.12)
        o += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{s:.1f}" fill="none" stroke="{"#c9a86a" if st>=2 else "#7a6a52"}" stroke-width="{max(1,s*.3):.1f}"/>'
    o += poly(cam, [(-2.7, 3.6, 5.6), (2.7, 3.6, 5.6), (2.2, 5.0, 6.6), (-2.2, 5.0, 6.6)], p['roof'])
    for k in range(1, 16):
        t = k / 16
        o += line(cam, (-2.7 + 5.4 * t, 3.6, 5.6), (-2.2 + 4.4 * t, 5.0, 6.6), p['roof_d'], 0.9)
    for m in (-1, 1):
        o += poly(cam, [(m * 2.7, 3.6, 5.6), (m * 3.2, 4.1, 5.4), (m * 2.5, 3.8, 5.7)], p['roof_d'])
    # plaque
    o += poly(cam, [(-0.8, 3.0, 5.88), (0.8, 3.0, 5.88), (0.8, 3.45, 5.88), (-0.8, 3.45, 5.88)], '#2e2420')
    o += poly(cam, [(-0.7, 3.05, 5.87), (0.7, 3.05, 5.87), (0.7, 3.4, 5.87), (-0.7, 3.4, 5.87)], '#5f8f80' if st >= 2 else '#5a5450')
    # steps and lane
    o += poly(cam, [(-20, 0, 0), (20, 0, 0), (20, 0, 6), (-20, 0, 6)], '#8e8780' if st < 2 else '#a7a39c')
    o += poly(cam, [(-1.8, 0, 5.4), (1.8, 0, 5.4), (1.8, 0.2, 5.4), (-1.8, 0.2, 5.4)], p['base_s'])
    if st == 0:
        r = random.Random(17)
        for _ in range(40):
            x, z = r.uniform(-10, 10), r.uniform(1, 5.9)
            sx, sy = cam.p(x, 0, z); s = min(40, cam.scale(x, z, 0.4 * r.uniform(.7, 1.4)))
            o += f'<path d="M {sx-s*.6:.1f},{sy:.1f} L {sx-s*.3:.1f},{sy-s:.1f} L {sx:.1f},{sy-s*.3:.1f} L {sx+s*.3:.1f},{sy-s*1.1:.1f} L {sx+s*.6:.1f},{sy:.1f} Z" fill="{r.choice(["#6f7a4e","#7c8758","#5d6844"])}"/>'
        o += cobweb(cam.p(-2.4, 3.6, 5.9)[0], cam.p(-2.4, 3.6, 5.9)[1], 0.7)
    if st >= 4:
        for x in (-1.9, 1.9):
            o += lantern(cam, x, 3.0, 5.7, time == 'dusk', 0.4)
            o += shrub(cam, x * 1.25, 5.2, 0.7, True, int(x * 10))
    o += extras
    o += {'grey': '<rect width="540" height="960" fill="#3c3f5a" opacity=".26" style="mix-blend-mode:multiply"/>',
          'dusk': '<rect width="540" height="960" fill="#2a2658" opacity=".45" style="mix-blend-mode:multiply"/>',
          'day': ''}[time]
    if time != 'dusk':
        o += dust(91, (60, 300, 480, 800), 16)
    return o
