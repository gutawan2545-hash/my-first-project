# Bodies and costumes. Same space as the heads: head centre (0,0), feet near y 450 for Lin Yue.
# Three-quarter bodies are the front drawing pushed through warp(): the near (left) side keeps
# its width, the far side folds in, so collar, sash and seams slide toward the far edge.
import re
from parts import *

def warp(d, near=0.97, far=0.64, dx=4):
    def f(m):
        x, y = float(m.group(1)), float(m.group(2))
        x = x * (near if x < 0 else far) + dx
        return f'{x:.1f},{y:.1f}'
    return re.sub(r'(-?\d+\.?\d*),(-?\d+\.?\d*)', f, d)

class Pen:
    """collects pieces; in 'Q' mode every path is warped."""
    def __init__(self, view='F'):
        self.view = view; self.out = []
    def w(self, d):
        return warp(d) if self.view == 'Q' else d
    def p(self, d, fill, extra=''):
        self.out.append(P(self.w(d), fill, extra))
    def s(self, d, stroke, wd=1.0, extra=''):
        self.out.append(S(self.w(d), stroke, wd, extra))
    def piece(self, d, base, light=None, shade=None, deep=None):
        """a flat piece with its light edge and shadow plane clipped inside it."""
        d = self.w(d)
        cid, cdef = clip(d)
        self.out.append(cdef + P(d, base))
        inner = ''
        for dd, c in ((light, None), (shade, None), (deep, None)):
            pass
        for dd, c, op in light or []:
            inner += P(self.w(dd), c, f'opacity="{op}"' if op < 1 else '')
        for dd, c, op in shade or []:
            inner += P(self.w(dd), c, f'opacity="{op}"' if op < 1 else '')
        if inner:
            self.out.append(f'<g clip-path="url(#{cid})">{inner}</g>')
    def raw(self, s):
        self.out.append(s)
    def svg(self):
        return ''.join(self.out)

def shadow(x, y, rx, ry=9):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#10131b" opacity=".85"/>'

# ------------------------------------------------------------------ hands
def hands_clasped(pen, skin, sh, y=186, x=0):
    # right hand resting over left, fingers pointing to the viewer's left
    pen.p(f'M {x-12},{y-4} C {x-14},{y+4} {x-10},{y+12} {x-2},{y+12} L {x+8},{y+10} C {x+12},{y+6} {x+12},{y} {x+8},{y-4} Z', sh)
    pen.p(f'M {x+10},{y-8} C {x+2},{y-10} {x-10},{y-8} {x-15},{y-2} C {x-18},{y+2} {x-16},{y+7} {x-11},{y+7} L {x+8},{y+6} C {x+13},{y+4} {x+14},{y-4} {x+10},{y-8} Z', skin)
    pen.s(f'M {x-12},{y+1.5} L {x-2},{y+1.5} M {x-11},{y+4.6} L {x-1},{y+4.4}', sh, 0.9)

def hand_down(pen, skin, sh, x, y, mirror=False):
    m = -1 if mirror else 1
    pen.p(f'M {x-6*m},{y} C {x-8*m},{y+8} {x-7*m},{y+16} {x-2*m},{y+19} C {x+2*m},{y+21} {x+6*m},{y+18} {x+7*m},{y+12} L {x+6*m},{y} Z', skin)
    pen.p(f'M {x+2*m},{y+4} L {x+6*m},{y} L {x+7*m},{y+12} C {x+6*m},{y+16} {x+4*m},{y+18} {x+2*m},{y+19} Z', sh, 'opacity=".8"')

# ------------------------------------------------------------------ Lin Yue
LOOK = {
    'A': dict(top='#bccad8', top_l='#d9e3ec', top_s='#93a6ba', top_d='#7488a0', trim='#7d90a8', trim_s='#62748c',
              under='#f5f2ec', under_s='#d8d4cc', skirt='#a7b8ca', skirt_l='#c5d2df', skirt_s='#8597ad', hem='#7387a0',
              sash='#6f839b', ribbon='#e2e9f0', ribbon_s='#b9c6d3', shoe='#6c7d93', shoe_l='#93a3b6'),
    'B': dict(top='#e2d7c2', top_l='#f2eadb', top_s='#c2b296', top_d='#a8987c', trim='#a39079', trim_s='#857360',
              under='#f3eee4', under_s='#d6cfc1', skirt='#9a8e7e', skirt_l='#b3a897', skirt_s='#7d7263', hem='#6d6355',
              sash='#7d6a58', ribbon='#c9b89e', ribbon_s='#a89777', shoe='#5f5246', shoe_l='#7e6f60',
              apron='#d3c6ad', apron_s='#b5a68a', pant='#8b8172'),
    'C': dict(top='#a9cfba', top_l='#cbe5d6', top_s='#82ae98', top_d='#679581', trim='#4f8a72', trim_s='#3d705c',
              under='#f6f4ec', under_s='#d9d8cc', skirt='#b9dccb', skirt_l='#d6ede2', skirt_s='#8fbca6', hem='#5c9680',
              sash='#3f7a64', ribbon='#e6f3ec', ribbon_s='#bcd9ca', shoe='#4f8a72', shoe_l='#7fb39c',
              veil='#e4f4ec'),
}
SK = dict(skin='#f9dcc4', sh='#ebb898', deep='#d49a7a')

def lin_front(look='A', view='F'):
    c = LOOK[look]; pen = Pen(view)
    hem = 446
    if look == 'B':
        # trousers + ankle boots under a shorter wrap skirt
        pen.piece('M -30,300 L 30,300 L 28,432 L 6,432 L 2,330 L -2,330 L -6,432 L -28,432 Z', c['pant'],
                  shade=[('M 14,300 L 30,300 L 28,432 L 18,432 Z', '#6f665a', 1)])
        for x, col in ((-17, c['shoe']), (17, '#4e4339')):
            pen.p(f'M {x-12},428 L {x+12},428 L {x+13},446 C {x+8},452 {x-8},452 {x-14},446 Z', col)
            pen.p(f'M {x-14},444 C {x-8},450 {x+8},450 {x+13},444 L {x+13},448 C {x+8},453 {x-8},453 {x-14},448 Z', '#3b322b')
        hem = 330
    else:
        for x, col in ((-17, c['shoe']), (17, c['shoe'])):
            pen.p(f'M {x-12},{hem-6} C {x-12},{hem+6} {x+12},{hem+6} {x+12},{hem-6} Z', col)
            pen.p(f'M {x-9},{hem-2} C {x-6},{hem+2} {x+6},{hem+2} {x+9},{hem-2}', c['shoe_l'])
    # skirt
    hw = 66 if look != 'B' else 50
    pen.piece(f'M -36,146 L 36,146 C 44,220 {hw-10},330 {hw},{hem} C 40,{hem+8} -40,{hem+8} -{hw},{hem} C -{hw-10},330 -44,220 -36,146 Z',
              c['skirt'],
              light=[(f'M -36,146 L -22,146 C -26,240 -34,340 -40,{hem+8} L -{hw+2},{hem+4} C -{hw-10},330 -44,220 -36,146 Z', c['skirt_l'], 1)],
              shade=[(f'M 18,146 L 36,146 C 44,220 {hw-10},330 {hw},{hem} L 30,{hem+8} C 32,340 26,240 18,146 Z', c['skirt_s'], 1),
                     (f'M -{hw+4},{hem-16} C -40,{hem-6} 40,{hem-6} {hw+4},{hem-16} L {hw+4},{hem+12} L -{hw+4},{hem+12} Z', c['hem'], 1)])
    for x0, x1 in ((-16, -28), (-4, -8), (8, 14), (22, 36)):
        pen.s(f'M {x0},160 C {x0+(x1-x0)*0.3},{hem*0.55} {x1},{hem*0.8} {x1*1.08},{hem-14}', c['skirt_s'], 1.1, 'opacity=".7"')
    if look == 'C':
        # sheer outer robe, open at the front, falling behind the arms
        pen.p(f'M -40,70 C -54,160 -66,300 -76,{hem-4} C -64,{hem+2} -50,{hem+4} -42,{hem} C -36,330 -30,220 -26,150 Z', c['veil'], 'opacity=".8"')
        pen.p(f'M 40,70 C 54,160 66,300 76,{hem-4} C 64,{hem+2} 50,{hem+4} 42,{hem} C 36,330 30,220 26,150 Z', '#a6c9b6', 'opacity=".8"')
    if look == 'B':
        # apron over the skirt
        pen.piece('M -26,150 L 26,150 L 32,288 C 10,296 -10,296 -32,288 Z', c['apron'],
                  shade=[('M 12,150 L 26,150 L 32,288 L 18,292 Z', c['apron_s'], 1)])
        pen.s('M -20,276 C -6,282 6,282 20,276', c['apron_s'], 1.2)
        # coiled measuring cord tied at the hip
        pen.raw(f'<g transform="{"translate(3,0) scale(0.8,1)" if view=="Q" else ""}"><circle cx="34" cy="176" r="9" fill="none" stroke="#b08a5c" stroke-width="3"/><circle cx="34" cy="176" r="4.6" fill="none" stroke="#c9a476" stroke-width="2"/>'
                f'<path d="M 34,185 C 36,196 32,206 36,214" fill="none" stroke="#b08a5c" stroke-width="2" stroke-linecap="round"/></g>')
    # jacket body
    jb = 160 if look != 'B' else 196
    pen.piece(f'M -12,52 L 12,52 C 26,54 36,58 40,68 L 43,{jb} C 20,{jb+6} -20,{jb+6} -43,{jb} L -40,68 C -36,58 -26,54 -12,52 Z', c['top'],
              light=[(f'M -40,68 C -36,58 -26,54 -16,53 C -24,80 -28,120 -28,{jb+6} L -43,{jb} Z', c['top_l'], 1)],
              shade=[(f'M 18,53 C 28,55 36,59 40,68 L 43,{jb} L 28,{jb+6} C 28,130 24,80 18,53 Z', c['top_s'], 1)])
    # crossed collar: white under-collar, then the wearer's left lapel over the right
    pen.p('M -13,52 L 13,52 L -6,112 Z', c['under'])
    pen.p('M -13,52 L -8,52 L 1,78 L -2,84 Z', c['under_s'])
    pen.piece(f'M 6,51 L 16,53 L -16,{jb-10} L -28,{jb-10} Z', c['trim'], shade=[(f'M 12,52 L 16,53 L -16,{jb-10} L -20,{jb-10} Z', c['trim_s'], 1)])
    pen.p('M -16,53 L -9,51 L 3,80 L -1,86 Z', c['trim'])
    # sash and knot
    sy = 140 if look != 'B' else 150
    pen.piece(f'M -41,{sy} C -20,{sy+3} 20,{sy+3} 41,{sy} L 42,{sy+16} C 20,{sy+19} -20,{sy+19} -42,{sy+16} Z', c['sash'],
              shade=[(f'M 24,{sy} L 42,{sy} L 42,{sy+18} L 24,{sy+18} Z', '#00000022', 1)])
    if look != 'B':
        pen.p(f'M 4,{sy+8} C -8,{sy-2} -16,{sy+4} -12,{sy+12} C -8,{sy+18} 0,{sy+14} 4,{sy+8} Z', c['ribbon'])
        pen.p(f'M 4,{sy+8} C 14,{sy-2} 22,{sy+4} 18,{sy+12} C 14,{sy+18} 6,{sy+14} 4,{sy+8} Z', c['ribbon_s'])
        pen.p(f'M 0,{sy+10} C -4,{sy+60} -10,{sy+120} -8,{sy+170} L -2,{sy+168} C -2,{sy+120} 2,{sy+60} 6,{sy+10} Z', c['ribbon'])
        pen.p(f'M 4,{sy+10} C 8,{sy+50} 12,{sy+100} 16,{sy+140} L 21,{sy+136} C 16,{sy+96} 12,{sy+50} 9,{sy+10} Z', c['ribbon_s'])
        # small jade pendant on a cord
        pen.s(f'M -14,{sy+16} L -16,{sy+56}', '#8e9aa8', 1)
        pen.p(f'M -16,{sy+56} C -22,{sy+60} -22,{sy+70} -16,{sy+72} C -10,{sy+70} -10,{sy+60} -16,{sy+56} Z', '#9fd0b6' if look != 'A' else '#cfe3ee')
        pen.s(f'M -17,{sy+72} L -18,{sy+92} M -15,{sy+72} L -14,{sy+90}', '#c9a3a8' if look == 'A' else '#e6d9a6', 1)
    else:
        pen.p(f'M -4,{sy+6} C -14,{sy+2} -18,{sy+12} -10,{sy+16} Z', c['ribbon'])
        pen.p(f'M -8,{sy+14} L -14,{sy+52} L -8,{sy+52} L -3,{sy+14} Z', c['ribbon'])
    # arms
    if look in ('A', 'C'):
        for m, col, cl in ((1, c['top'], c['top_l']), (-1, c['top_s'], c['top_s'])):
            pen.p(f'M {-40*m},66 C {-52*m},76 {-58*m},112 {-60*m},170 C {-63*m},210 {-66*m},236 {-62*m},266 '
                  f'C {-46*m},274 {-20*m},268 {-6*m},254 C {-8*m},232 {-10*m},212 {-10*m},196 C {-20*m},178 {-30*m},150 {-34*m},116 Z', col)
            if m == 1:
                pen.p('M -40,66 C -52,76 -58,112 -60,170 C -63,210 -66,236 -62,266 L -54,268 C -56,230 -54,180 -50,120 C -48,96 -44,78 -40,66 Z', cl)
                pen.s('M -36,120 C -38,170 -40,220 -40,262', c['top_s'], 1.1, 'opacity=".7"')
            else:
                pen.p('M 40,66 C 52,76 58,112 60,170 C 63,210 66,236 62,266 L 52,270 C 54,230 54,180 50,120 C 48,96 44,78 40,66 Z', c['top_d'])
            # cuff band and dark opening
            pen.p(f'M {-6*m},254 C {-8*m},232 {-10*m},212 {-10*m},196 L {-16*m},194 C {-16*m},214 {-14*m},236 {-12*m},258 Z', c['trim'] if m == 1 else c['trim_s'])
        pen.p('M -10,196 C -6,200 6,200 10,196 L 6,252 C 2,256 -2,256 -6,252 Z', c['top_d'])
        hands_clasped(pen, SK['skin'], SK['sh'], 192)
        if look == 'C':
            # silk shawl draped over both forearms
            pen.p('M -46,96 C -70,150 -72,220 -58,300 C -54,340 -60,380 -66,410 L -58,412 C -50,380 -46,340 -50,300 C -60,230 -58,160 -40,110 Z', c['ribbon'], 'opacity=".9"')
            pen.p('M 46,96 C 70,150 72,220 58,300 C 54,340 60,380 66,410 L 58,412 C 50,380 46,340 50,300 C 60,230 58,160 40,110 Z', c['ribbon_s'], 'opacity=".9"')
            pen.p('M -46,96 C -30,84 30,84 46,96 L 40,110 C 24,100 -24,100 -40,110 Z', c['ribbon'], 'opacity=".9"')
    else:
        # rolled sleeves, forearms bare, arms relaxed at the sides
        for m, col in ((1, c['top']), (-1, c['top_s'])):
            pen.p(f'M {-40*m},66 C {-50*m},74 {-54*m},100 {-54*m},128 L {-55*m},150 L {-38*m},152 L {-37*m},110 Z', col)
            pen.p(f'M {-56*m},146 L {-37*m},148 L {-37*m},160 L {-56*m},158 Z', c['trim'] if m == 1 else c['trim_s'])
            pen.p(f'M {-54*m},158 L {-39*m},160 L {-41*m},224 L {-51*m},224 Z', SK['skin'] if m == 1 else SK['sh'])
            hand_down(pen, SK['skin'] if m == 1 else SK['sh'], SK['deep'], -46 * m, 220, m == -1)
        pen.p('M -54,160 L -50,160 L -48,224 L -51,224 Z', '#fff1e4', 'opacity=".7"')
    return pen.svg()

def lin_side(look='A'):
    """full 90 degree profile facing right, hands clasped in front."""
    c = LOOK[look]; pen = Pen('S'); hem = 446
    for x in (6, 22):
        pen.p(f'M {x-6},{hem-6} C {x-6},{hem+5} {x+16},{hem+6} {x+20},{hem} L {x+14},{hem-6} Z', c['shoe'] if x == 22 else '#55657a')
    pen.piece(f'M -22,146 L 24,146 C 30,240 40,340 48,{hem} C 30,{hem+8} -10,{hem+8} -34,{hem} C -32,340 -28,240 -22,146 Z', c['skirt'],
              light=[(f'M 10,146 L 24,146 C 30,240 40,340 48,{hem} L 34,{hem+6} C 28,340 20,240 10,146 Z', c['skirt_l'], 1)],
              shade=[(f'M -22,146 L -8,146 C -12,240 -18,340 -20,{hem+6} L -34,{hem} C -32,340 -28,240 -22,146 Z', c['skirt_s'], 1),
                     (f'M -40,{hem-16} C -10,{hem-6} 30,{hem-6} 52,{hem-16} L 52,{hem+12} L -40,{hem+12} Z', c['hem'], 1)])
    for x0, x1 in ((-6, -14), (6, 8), (16, 28)):
        pen.s(f'M {x0},160 C {x0},300 {x1},380 {x1},{hem-14}', c['skirt_s'], 1.1, 'opacity=".7"')
    if look == 'C':
        pen.p(f'M -16,70 C -36,160 -48,300 -60,{hem-4} C -48,{hem+2} -36,{hem+4} -28,{hem} C -24,330 -20,220 -14,150 Z', c['veil'], 'opacity=".8"')
    pen.piece('M -4,54 L 16,58 C 26,62 30,74 30,90 C 30,110 28,130 26,160 C 6,166 -14,166 -24,160 C -24,120 -22,80 -16,62 Z', c['top'],
              light=[('M 16,58 C 26,62 30,74 30,90 C 30,110 28,130 26,160 L 18,162 C 20,120 20,80 16,58 Z', c['top_l'], 1)],
              shade=[('M -16,62 C -22,80 -24,120 -24,160 L -12,162 C -14,120 -12,80 -6,58 Z', c['top_s'], 1)])
    pen.p('M 8,56 L 16,58 L 24,100 L 18,104 Z', c['trim'])
    pen.p('M 4,55 L 9,56 L 18,98 L 15,100 Z', c['under'])
    pen.piece('M -24,140 C 0,142 20,142 28,140 L 28,156 C 0,158 -20,158 -24,156 Z', c['sash'])
    if look != 'B':
        pen.p('M 26,146 C 32,190 30,240 34,300 L 28,302 C 24,240 24,190 22,148 Z', c['ribbon'])
    # near arm: sleeve hangs from the shoulder, forearm comes forward to the clasped hands
    pen.p('M -10,62 C 4,58 14,64 16,80 C 20,110 24,150 34,184 C 40,206 44,236 40,262 C 22,270 4,262 -6,250 C -10,210 -16,150 -18,110 C -20,86 -18,68 -10,62 Z', c['top'])
    pen.p('M -10,62 C -18,68 -20,86 -18,110 C -16,150 -10,210 -6,250 L 4,256 C 0,210 -6,150 -6,110 C -6,86 -4,70 -10,62 Z', c['top_s'])
    pen.p('M 34,184 C 40,206 44,236 40,262 L 32,262 C 34,236 32,206 26,190 Z', c['top_l'])
    pen.p('M 26,182 L 36,180 L 40,200 L 30,204 Z', c['trim'])
    pen.p('M 36,182 C 44,180 50,186 50,192 C 50,198 44,202 38,200 Z', SK['skin'])
    pen.p('M 38,196 C 44,198 48,196 50,192 L 50,195 C 47,200 42,202 38,200 Z', SK['sh'])
    if look == 'C':
        pen.p('M -10,62 C -30,140 -24,240 -40,330 L -32,332 C -18,240 -22,140 -2,66 Z', c['ribbon'], 'opacity=".9"')
    return pen.svg()

def lin_full(look='A', view='F'):
    import heads
    back, fh = heads.head('lin', view, 'neutral', look)
    body = lin_side(look) if view == 'S' else lin_front(look, view)
    return back + body + fh
