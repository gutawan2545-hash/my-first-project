# Bodies for the emperor, the eunuch and Xiao Tao. Front drawings also serve the 3/4 view through Pen('Q').
from parts import *
from body import Pen, hands_clasped, shadow
from heads import PAL

GOLD, GOLD_L, GOLD_S, GOLD_D = '#d9b25e', '#f0d690', '#a9843a', '#86672c'

def cloud(x, y, s, c):
    return S(f'M {x-6*s},{y} C {x-6*s},{y-5*s} {x},{y-5*s} {x},{y-1*s} C {x},{y-6*s} {x+7*s},{y-6*s} {x+7*s},{y} M {x-9*s},{y+1*s} L {x+10*s},{y+1*s}', c, 1.1 * s)

# ---------------------------------------------------------------- emperor
E = dict(base='#d7a84a', l='#ebc677', s='#b3862f', d='#8d6824', trim='#232436', trim_l='#3a3c55',
         collar='#f3ede0', belt='#7b2c28', jade='#cfe6d6', jade_s='#9cc4ac', boot='#1d1b22')

def emp_front(view='F'):
    c = E; pen = Pen(view); sk = PAL['emp']; hem = 498
    # sleeves hanging behind (hands clasped behind the back)
    for m, col in ((1, c['s']), (-1, c['d'])):
        pen.p(f'M {-50*m},150 C {-62*m},200 {-66*m},250 {-62*m},300 C {-50*m},306 {-40*m},300 {-36*m},290 L {-40*m},170 Z', col)
    # boots
    for x in (-20, 20):
        pen.p(f'M {x-13},{hem-8} L {x+13},{hem-8} L {x+14},{hem+6} L {x-14},{hem+6} Z', c['boot'])
        pen.p(f'M {x-15},{hem+4} L {x+15},{hem+4} L {x+15},{hem+8} L {x-15},{hem+8} Z', '#e9e4da')
    robe = (f'M -14,50 L 14,50 C 30,52 44,58 48,70 L 52,200 C 58,300 66,420 72,{hem} C 40,{hem+8} -40,{hem+8} -72,{hem} '
            f'C -66,420 -58,300 -52,200 L -48,70 C -44,58 -30,52 -14,50 Z')
    # lishui hem: slanted waves of blue, cream and teal along the bottom
    stripes = ''
    for i in range(-14, 16):
        x = i * 10
        col = ['#3f6688', '#efe6d0', '#4f8b80', '#efe6d0'][i % 4]
        stripes += P(f'M {x},{hem-44} L {x+10},{hem-44} L {x+2},{hem+10} L {x-8},{hem+10} Z', col)
    stripes += P(f'M -80,{hem-50} C -60,{hem-60} -40,{hem-40} -20,{hem-50} C 0,{hem-60} 20,{hem-40} 40,{hem-50} C 60,{hem-60} 70,{hem-44} 80,{hem-50} L 80,{hem-44} L -80,{hem-44} Z', c['base'])
    pen.piece(robe, c['base'],
              light=[(f'M -48,70 C -44,58 -30,52 -18,51 C -28,120 -34,300 -40,{hem+8} L -74,{hem} C -66,420 -58,300 -52,200 Z', c['l'], 1)],
              shade=[(f'M 20,51 C 32,53 44,59 48,70 L 52,200 C 58,300 66,420 72,{hem} L 34,{hem+8} C 32,300 28,120 20,51 Z', c['s'], 1),
                     (f'M -90,{hem-50} L 90,{hem-50} L 90,{hem+12} L -90,{hem+12} Z', '#00000000', 1)])
    pen.raw(f'<g clip-path="url(#{_last_clip(pen)})">' + (stripes if view == 'F' else _warp_all(stripes)) + '</g>')
    pen.p(f'M 30,{hem-50} L 72,{hem-50} L 74,{hem+8} L 34,{hem+8} Z', '#00000026')
    # embroidered clouds across the robe
    for (x, y, s) in ((-30, 250, 1.2), (24, 300, 1.1), (-18, 360, 1.0), (34, 400, 1.2), (-40, 410, 1.1), (6, 220, 0.9)):
        pen.raw(cloud(x * (0.97 if x < 0 else 0.64) + 4 if view == 'Q' else x, y, s, c['l'] if x < 0 else '#c99a3c'))
    # side slit trim
    pen.s(f'M -52,210 C -58,300 -66,420 -72,{hem}', c['trim'], 2.4)
    # arms: upper arms down the sides, forearms go behind the back
    for m, col, cl in ((1, c['base'], c['l']), (-1, c['s'], c['d'])):
        pen.p(f'M {-46*m},66 C {-58*m},76 {-62*m},110 {-60*m},150 L {-58*m},190 C {-50*m},196 {-42*m},194 {-38*m},188 L {-40*m},110 Z', col)
        pen.p(f'M {-46*m},66 C {-58*m},76 {-62*m},110 {-60*m},150 L {-58*m},190 L {-52*m},190 C {-54*m},150 {-54*m},100 {-46*m},66 Z', cl)
    # round collar
    pen.p('M -18,50 C -18,66 18,66 18,50 L 14,50 C 14,60 -14,60 -14,50 Z', c['trim'])
    pen.p('M -14,50 C -14,60 14,60 14,50 C 8,52 -8,52 -14,50 Z', c['collar'])
    # dragon roundels: chest and shoulders
    pen.raw(_roundel(4 if view == 'Q' else 0, 104, 22 * (0.8 if view == 'Q' else 1)))
    for m in (1, -1):
        x = -38 * m
        if view == 'Q':
            x = x * (0.97 if x < 0 else 0.64) + 4
        pen.raw(_roundel(x, 74, 10 * (0.7 if (view == 'Q' and m == -1) else 1), small=True))
    # jade belt, sagging at the front
    pen.p('M -50,170 C -20,190 20,190 50,170 L 50,180 C 20,200 -20,200 -50,180 Z', c['belt'])
    for i in range(-4, 5):
        x = i * 10; y = 186 - abs(i) * 1.6 + (0 if abs(i) < 4 else -3)
        pen.p(f'M {x-3.6},{y-5} L {x+3.6},{y-5} L {x+3.6},{y+5} L {x-3.6},{y+5} Z', c['jade'] if i < 2 else c['jade_s'])
    # jade pendant
    pen.s('M 0,194 L 0,224', '#c84a3e', 1.2)
    pen.p('M 0,222 C -8,226 -8,238 0,242 C 8,238 8,226 0,222 Z', c['jade'])
    pen.s('M -2,242 L -3,262 M 2,242 L 3,262', '#c84a3e', 1.2)
    return pen.svg()

def _last_clip(pen):
    import re
    for s in reversed(pen.out):
        m = re.search(r'<clipPath id="(\w+)">', s)
        if m:
            return m.group(1)

def _warp_all(svg):
    from body import warp
    import re
    return re.sub(r'd="([^"]+)"', lambda m: f'd="{warp(m.group(1))}"', svg)

def _roundel(x, y, r, small=False):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="{r*0.86}" fill="#c99a3c"/>'
    s = r / 22
    # coiled dragon: a body that loops round a flaming pearl
    g += S(f'M {x-14*s},{y+8*s} C {x-18*s},{y-6*s} {x-6*s},{y-16*s} {x+6*s},{y-12*s} C {x+16*s},{y-8*s} {x+14*s},{y+6*s} {x+4*s},{y+8*s} C {x-4*s},{y+10*s} {x-6*s},{y+2*s} {x},{y}',
           GOLD_L, 3.2 * s)
    g += S(f'M {x-14*s},{y+8*s} C {x-18*s},{y-6*s} {x-6*s},{y-16*s} {x+6*s},{y-12*s}', '#7a5a20', 0.9 * s, f'stroke-dasharray="{1.6*s} {1.8*s}"')
    g += f'<circle cx="{x-15*s}" cy="{y+9*s}" r="{3*s}" fill="{GOLD_L}"/><circle cx="{x-16*s}" cy="{y+8*s}" r="{0.9*s}" fill="#5a3a14"/>'
    if not small:
        g += f'<circle cx="{x+1*s}" cy="{y+1*s}" r="{3.4*s}" fill="#c9443a"/>'
        g += S(f'M {x-10*s},{y+16*s} C {x-6*s},{y+12*s} {x-2*s},{y+18*s} {x+2*s},{y+14*s} C {x+6*s},{y+12*s} {x+10*s},{y+16*s} {x+12*s},{y+14*s}', '#4f8b80', 1.6 * s)
    return g

def emp_side():
    c = E; pen = Pen('S'); hem = 498
    for x in (0, 18):
        pen.p(f'M {x-8},{hem-8} L {x+18},{hem-8} C {x+26},{hem-6} {x+28},{hem+2} {x+26},{hem+6} L {x-8},{hem+6} Z', c['boot'] if x else '#141318')
        pen.p(f'M {x-10},{hem+4} L {x+28},{hem+4} L {x+28},{hem+8} L {x-10},{hem+8} Z', '#e9e4da')
    robe = f'M -26,56 L 18,56 C 30,60 36,76 36,96 C 36,140 34,180 36,200 C 42,300 50,420 54,{hem} C 30,{hem+8} -20,{hem+8} -46,{hem} C -40,420 -34,300 -30,200 C -30,150 -34,100 -26,56 Z'
    pen.piece(robe, c['base'],
              light=[(f'M 14,56 C 30,60 36,76 36,96 C 36,140 34,180 36,200 C 42,300 50,420 54,{hem} L 40,{hem+8} C 36,300 26,160 14,56 Z', c['l'], 1)],
              shade=[(f'M -26,56 L -12,56 C -18,120 -20,300 -26,{hem+8} L -46,{hem} C -40,420 -34,300 -30,200 C -30,150 -34,100 -26,56 Z', c['s'], 1)])
    stripes = ''
    for i in range(-8, 10):
        x = i * 10
        col = ['#3f6688', '#efe6d0', '#4f8b80', '#efe6d0'][i % 4]
        stripes += P(f'M {x},{hem-44} L {x+10},{hem-44} L {x+2},{hem+10} L {x-8},{hem+10} Z', col)
    stripes += P(f'M -60,{hem-50} C -40,{hem-60} -20,{hem-40} 0,{hem-50} C 20,{hem-60} 40,{hem-40} 60,{hem-50} L 60,{hem-44} L -60,{hem-44} Z', c['base'])
    pen.raw(f'<g clip-path="url(#{_last_clip(pen)})">{stripes}</g>')
    pen.p('M 4,52 C 12,52 18,56 20,62 L 12,64 C 10,60 8,58 2,58 Z', c['trim'])
    pen.raw(_roundel(18, 104, 15))
    pen.p('M -32,172 C 0,178 30,178 40,170 L 40,180 C 30,190 0,190 -32,182 Z', c['belt'])
    for x in (-20, -6, 8, 22, 34):
        pen.p(f'M {x-3},{172+ (x+20)*0.1} L {x+3},{172+(x+20)*0.1} L {x+3},{182+(x+20)*0.1} L {x-3},{182+(x+20)*0.1} Z', c['jade'])
    # near arm: hangs, forearm bends back, sleeve trails behind
    pen.p('M -16,62 C 0,58 10,66 10,84 C 10,120 6,160 0,190 C -10,240 -30,270 -50,284 C -60,270 -56,240 -46,214 C -40,190 -34,170 -32,150 C -30,110 -30,74 -16,62 Z', c['base'])
    pen.p('M -16,62 C -30,74 -30,110 -32,150 C -34,170 -40,190 -46,214 C -56,240 -60,270 -50,284 L -40,278 C -46,250 -40,214 -32,190 C -24,150 -22,90 -16,62 Z', c['s'])
    pen.raw(_roundel(-8, 80, 9, small=True))
    return pen.svg()

# ---------------------------------------------------------------- eunuch
U = dict(base='#5d4262', l='#7a5c7f', s='#45304a', d='#342338', trim='#2a2030', patch='#e7d8b0', patch_s='#c9b88a',
         belt='#2a2030', boot='#1d1b22', collar='#efe9de', whisk='#f4f1ea', whisk_s='#d8d2c6', handle='#7a4f30')

def eun_front(view='F'):
    c = U; pen = Pen(view); sk = PAL['eun']; hem = 470
    for x in (-18, 18):
        pen.p(f'M {x-12},{hem-8} L {x+12},{hem-8} L {x+13},{hem+6} L {x-13},{hem+6} Z', c['boot'])
        pen.p(f'M {x-14},{hem+4} L {x+14},{hem+4} L {x+14},{hem+8} L {x-14},{hem+8} Z', '#e9e4da')
    robe = (f'M -14,50 L 14,50 C 30,52 44,58 48,70 C 54,110 56,150 54,190 C 58,290 62,400 64,{hem} C 40,{hem+8} -40,{hem+8} -64,{hem} '
            f'C -62,400 -58,290 -54,190 C -56,150 -54,110 -48,70 C -44,58 -30,52 -14,50 Z')
    pen.piece(robe, c['base'],
              light=[(f'M -48,70 C -44,58 -30,52 -18,51 C -28,140 -32,300 -36,{hem+8} L -66,{hem} C -62,400 -58,290 -54,190 C -56,150 -54,110 -48,70 Z', c['l'], 1)],
              shade=[(f'M 20,51 C 32,53 44,59 48,70 C 54,110 56,150 54,190 C 58,290 62,400 64,{hem} L 32,{hem+8} C 30,300 28,140 20,51 Z', c['s'], 1),
                     (f'M -80,{hem-16} L 80,{hem-16} L 80,{hem+12} L -80,{hem+12} Z', c['trim'], 1)])
    pen.s(f'M -54,200 C -58,300 -62,400 -64,{hem}', c['d'], 1.6)
    pen.p('M -18,50 C -18,66 18,66 18,50 L 14,50 C 14,60 -14,60 -14,50 Z', c['trim'])
    pen.p('M -14,50 C -14,60 14,60 14,50 C 8,52 -8,52 -14,50 Z', c['collar'])
    # rank patch: crane over clouds
    pen.piece('M -22,84 L 22,84 L 22,126 L -22,126 Z', c['patch'], shade=[('M 10,84 L 22,84 L 22,126 L 10,126 Z', c['patch_s'], 1)])
    pen.s('M -20,86 L 20,86 L 20,124 L -20,124 Z', '#b08a3c', 1.2)
    pen.p('M -10,100 C -4,92 6,94 8,100 C 4,98 0,100 -2,104 Z', '#f8f5ee')
    pen.s('M 6,100 C 10,96 12,92 14,90 M -2,104 L -4,114 M 0,104 L 2,114', '#3a2c30', 1)
    pen.p('M 13,88 L 15,88 L 15,91 L 13,91 Z', '#c9443a')
    pen.raw(cloud(-8 if view == 'F' else -4, 120, 0.9, '#5d8fa0'))
    # belt
    pen.p('M -54,156 C -20,166 20,166 54,156 L 54,164 C 20,174 -20,174 -54,164 Z', c['belt'])
    pen.p('M -6,162 L 6,162 L 6,172 L -6,172 Z', '#b08a3c')
    # sleeves to clasped hands
    for m, col, cl in ((1, c['base'], c['l']), (-1, c['s'], c['d'])):
        pen.p(f'M {-48*m},66 C {-60*m},78 {-66*m},114 {-68*m},170 C {-70*m},210 {-70*m},236 {-64*m},256 '
              f'C {-46*m},262 {-22*m},256 {-8*m},244 C {-10*m},226 {-12*m},208 {-12*m},194 C {-22*m},176 {-32*m},150 {-38*m},116 Z', col)
        if m == 1:
            pen.p('M -48,66 C -60,78 -66,114 -68,170 C -70,210 -70,236 -64,256 L -56,258 C -58,220 -58,170 -54,120 C -52,96 -50,80 -48,66 Z', cl)
        pen.p(f'M {-8*m},244 C {-10*m},226 {-12*m},208 {-12*m},194 L {-18*m},192 C {-18*m},212 {-16*m},232 {-14*m},248 Z', c['trim'])
    pen.p('M -12,194 C -6,198 6,198 12,194 L 8,242 C 2,246 -2,246 -8,242 Z', c['d'])
    # whisk: handle across the hands, horsehair over the near forearm
    pen.s('M 10,190 L 34,120', c['handle'], 3.4)
    pen.s('M 10,190 L 34,120', '#a8774e', 1)
    pen.p('M 33,122 C 40,118 44,110 40,104 L 35,106 C 37,111 34,116 30,118 Z', '#c9a24a')
    hands_clasped(pen, sk['skin'], sk['sh'], 190)
    pen.p('M -2,186 C -10,200 -26,206 -40,210 C -54,214 -60,230 -58,260 C -56,290 -50,320 -46,346 L -40,344 C -44,316 -48,290 -50,262 C -50,236 -44,224 -32,218 C -20,212 -8,204 2,190 Z', c['whisk'])
    pen.p('M -50,262 C -50,236 -44,224 -32,218 L -28,224 C -38,232 -42,246 -42,264 C -42,290 -40,316 -38,342 L -40,344 C -44,316 -48,290 -50,262 Z', c['whisk_s'])
    pen.s('M -48,240 C -48,280 -44,310 -42,340 M -44,236 C -44,270 -41,300 -40,330', '#e4dfd4', 0.9)
    return pen.svg()

def eun_side():
    c = U; pen = Pen('S'); hem = 470
    for x in (0, 16):
        pen.p(f'M {x-8},{hem-8} L {x+16},{hem-8} C {x+24},{hem-6} {x+26},{hem+2} {x+24},{hem+6} L {x-8},{hem+6} Z', c['boot'] if x else '#141318')
        pen.p(f'M {x-10},{hem+4} L {x+26},{hem+4} L {x+26},{hem+8} L {x-10},{hem+8} Z', '#e9e4da')
    robe = f'M -24,56 L 18,56 C 32,62 40,80 42,110 C 46,140 48,170 44,196 C 46,300 50,400 52,{hem} C 30,{hem+8} -20,{hem+8} -42,{hem} C -38,400 -32,300 -30,200 C -32,150 -32,100 -24,56 Z'
    pen.piece(robe, c['base'],
              light=[(f'M 14,56 C 32,62 40,80 42,110 C 46,140 48,170 44,196 C 46,300 50,400 52,{hem} L 38,{hem+8} C 34,300 30,160 14,56 Z', c['l'], 1)],
              shade=[(f'M -24,56 L -12,56 C -18,120 -20,300 -24,{hem+8} L -42,{hem} C -38,400 -32,300 -30,200 C -32,150 -32,100 -24,56 Z', c['s'], 1),
                     (f'M -60,{hem-16} L 60,{hem-16} L 60,{hem+12} L -60,{hem+12} Z', c['trim'], 1)])
    pen.p('M 4,52 C 12,52 18,56 20,62 L 12,64 C 10,60 8,58 2,58 Z', c['trim'])
    pen.p('M 26,86 L 40,88 L 42,124 L 28,126 Z', c['patch'])
    pen.p('M -32,156 C 0,162 30,162 46,156 L 46,164 C 30,170 0,170 -32,164 Z', c['belt'])
    # near arm forward to clasped hands, whisk over the forearm
    pen.p('M -12,62 C 4,58 14,66 16,84 C 20,120 26,160 40,186 C 48,206 50,234 46,258 C 28,266 8,258 -4,246 C -8,206 -14,150 -16,110 C -18,86 -18,68 -12,62 Z', c['base'])
    pen.p('M -12,62 C -18,68 -18,86 -16,110 C -14,150 -8,206 -4,246 L 6,252 C 2,206 -4,150 -4,110 C -4,86 -4,70 -12,62 Z', c['s'])
    pen.p('M 34,180 L 44,178 L 48,198 L 38,202 Z', c['trim'])
    sk = PAL['eun']
    pen.p('M 44,180 C 52,178 58,184 58,190 C 58,196 52,200 46,198 Z', sk['skin'])
    pen.s('M 54,190 L 60,116', c['handle'], 3.4)
    pen.p('M 58,188 C 50,200 44,214 42,240 C 40,280 44,320 46,350 L 52,348 C 50,320 48,280 50,240 C 52,216 56,204 62,190 Z', c['whisk'])
    return pen.svg()

# ---------------------------------------------------------------- Xiao Tao
T = dict(top='#f3bfb2', top_l='#fbd8ce', top_s='#d99a8e', top_d='#bf8076', trim='#b9706c', under='#fbf5ec',
         skirt='#b8c4a8', skirt_l='#d0dabf', skirt_s='#93a283', hem='#7f8f70', sash='#f2e6cf', apron='#fbf3e6', apron_s='#e0d4bf', shoe='#9a6a5e')

def tao_front(view='F'):
    c = T; pen = Pen(view); sk = PAL['tao']; hem = 424
    for x in (-15, 15):
        pen.p(f'M {x-11},{hem-6} C {x-11},{hem+6} {x+11},{hem+6} {x+11},{hem-6} Z', c['shoe'])
    pen.piece(f'M -34,150 L 34,150 C 42,220 52,320 60,{hem} C 36,{hem+8} -36,{hem+8} -60,{hem} C -52,320 -42,220 -34,150 Z', c['skirt'],
              light=[(f'M -34,150 L -20,150 C -24,240 -32,330 -38,{hem+8} L -62,{hem+4} C -52,320 -42,220 -34,150 Z', c['skirt_l'], 1)],
              shade=[(f'M 18,150 L 34,150 C 42,220 52,320 60,{hem} L 28,{hem+8} C 30,330 24,240 18,150 Z', c['skirt_s'], 1),
                     (f'M -70,{hem-14} L 70,{hem-14} L 70,{hem+12} L -70,{hem+12} Z', c['hem'], 1)])
    for x0, x1 in ((-14, -26), (0, 0), (14, 26)):
        pen.s(f'M {x0},176 C {x0},300 {x1},360 {x1*1.1},{hem-14}', c['skirt_s'], 1.1, 'opacity=".7"')
    # apron
    pen.piece('M -24,170 L 24,170 L 30,320 C 10,328 -10,328 -30,320 Z', c['apron'], shade=[('M 10,170 L 24,170 L 30,320 L 16,324 Z', c['apron_s'], 1)])
    pen.p('M -10,300 C -14,292 -6,286 0,294 C 6,286 14,292 10,300 C 6,306 0,310 0,310 C 0,310 -6,306 -10,300 Z', '#f3bfb2')
    # short jacket
    jb = 190
    pen.piece(f'M -12,52 L 12,52 C 24,54 34,58 38,68 L 42,{jb} C 20,{jb+6} -20,{jb+6} -42,{jb} L -38,68 C -34,58 -24,54 -12,52 Z', c['top'],
              light=[(f'M -38,68 C -34,58 -24,54 -16,53 C -24,80 -28,120 -28,{jb+6} L -42,{jb} Z', c['top_l'], 1)],
              shade=[(f'M 18,53 C 26,55 34,59 38,68 L 42,{jb} L 28,{jb+6} C 28,130 24,80 18,53 Z', c['top_s'], 1)])
    pen.p(f'M -42,{jb-8} C -20,{jb-2} 20,{jb-2} 42,{jb-8} L 42,{jb} C 20,{jb+6} -20,{jb+6} -42,{jb} Z', c['trim'])
    pen.p('M -13,52 L 13,52 L -6,110 Z', c['under'])
    pen.p(f'M 6,51 L 15,53 L -14,{jb-8} L -25,{jb-8} Z', c['trim'])
    pen.p('M -15,53 L -9,51 L 3,80 L -1,86 Z', c['trim'])
    # sash bow
    pen.p('M -40,140 C -20,143 20,143 40,140 L 41,152 C 20,155 -20,155 -41,152 Z', c['sash'])
    pen.p('M -24,146 C -34,138 -40,148 -32,154 Z', c['sash'])
    pen.p('M -26,152 L -32,190 L -26,190 L -22,152 Z', c['sash'])
    # narrow sleeves, hands clasped
    for m, col, cl in ((1, c['top'], c['top_l']), (-1, c['top_s'], c['top_d'])):
        pen.p(f'M {-38*m},66 C {-48*m},74 {-52*m},100 {-52*m},130 C {-52*m},160 {-46*m},186 {-34*m},196 L {-12*m},200 L {-12*m},184 L {-30*m},174 C {-36*m},150 {-38*m},120 {-36*m},96 Z', col)
        pen.p(f'M {-38*m},66 C {-48*m},74 {-52*m},100 {-52*m},130 L {-46*m},130 C {-46*m},104 {-44*m},84 {-38*m},66 Z', cl)
        pen.p(f'M {-14*m},182 L {-20*m},182 L {-22*m},202 L {-14*m},202 Z', c['trim'])
    hands_clasped(pen, sk['skin'], sk['sh'], 192)
    return pen.svg()

def tao_side():
    c = T; pen = Pen('S'); hem = 424
    for x in (4, 18):
        pen.p(f'M {x-6},{hem-6} C {x-6},{hem+5} {x+16},{hem+6} {x+20},{hem} L {x+14},{hem-6} Z', c['shoe'] if x == 18 else '#7d5348')
    pen.piece(f'M -22,150 L 24,150 C 30,240 38,330 46,{hem} C 28,{hem+8} -10,{hem+8} -32,{hem} C -30,330 -26,240 -22,150 Z', c['skirt'],
              light=[(f'M 10,150 L 24,150 C 30,240 38,330 46,{hem} L 32,{hem+6} C 28,330 20,240 10,150 Z', c['skirt_l'], 1)],
              shade=[(f'M -22,150 L -8,150 C -12,240 -18,330 -20,{hem+6} L -32,{hem} C -30,330 -26,240 -22,150 Z', c['skirt_s'], 1),
                     (f'M -40,{hem-14} L 52,{hem-14} L 52,{hem+12} L -40,{hem+12} Z', c['hem'], 1)])
    pen.p('M 22,170 L 32,170 C 36,240 38,290 40,320 L 30,322 C 28,280 26,230 22,170 Z', c['apron'])
    pen.piece('M -4,54 L 16,58 C 26,62 30,74 30,90 C 30,120 30,160 32,190 C 10,196 -14,196 -24,190 C -24,140 -22,80 -16,62 Z', c['top'],
              light=[('M 16,58 C 26,62 30,74 30,90 C 30,120 30,160 32,190 L 22,192 C 22,140 20,80 16,58 Z', c['top_l'], 1)],
              shade=[('M -16,62 C -22,80 -24,140 -24,190 L -12,192 C -14,140 -12,80 -6,58 Z', c['top_s'], 1)])
    pen.p('M -24,182 C 0,186 20,186 32,182 L 32,190 C 10,196 -14,196 -24,190 Z', c['trim'])
    pen.p('M 8,56 L 16,58 L 24,100 L 18,104 Z', c['trim'])
    pen.p('M -24,140 C 0,142 20,142 30,140 L 30,152 C 0,154 -20,154 -24,152 Z', c['sash'])
    pen.p('M -12,62 C 2,58 12,64 14,80 C 16,110 18,150 28,176 L 40,186 L 36,198 L 20,194 C 6,170 -6,140 -10,110 C -14,86 -16,68 -12,62 Z', c['top'])
    pen.p('M -12,62 C -16,68 -14,86 -10,110 C -6,140 6,170 20,194 L 26,196 C 14,170 4,140 0,110 C -2,86 -4,70 -12,62 Z', c['top_s'])
    pen.p('M 34,184 L 40,184 L 38,198 L 32,198 Z', c['trim'])
    sk = PAL['tao']
    pen.p('M 38,184 C 46,182 52,188 52,194 C 52,200 46,202 40,200 Z', sk['skin'])
    return pen.svg()

FRONT = {'emp': emp_front, 'eun': eun_front, 'tao': tao_front}
SIDE = {'emp': emp_side, 'eun': eun_side, 'tao': tao_side}

def full(ch, view='F', expr='neutral'):
    import heads
    back, fh = heads.head(ch, view, expr)
    body = SIDE[ch]() if view == 'S' else FRONT[ch](view)
    if ch in ('emp', 'eun'):
        body = f'<g transform="translate(0,-5)">{body}</g>'
    return back + body + fh
