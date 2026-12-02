# Hair and headwear for the emperor, the eunuch and Xiao Tao. Same head space as heads.py.
from parts import *

GOLD, GOLD_L, GOLD_S = '#d9b25e', '#f0d690', '#a9843a'

def _emp_crown(view):
    k, k2, khi = '#17161c', '#0e0d12', '#3a3844'
    if view == 'S':
        g = (P('M -30,-38 C -36,-66 -10,-80 10,-76 C 26,-72 30,-56 28,-40 C 10,-44 -14,-44 -30,-38 Z', k)
             + P('M -24,-54 C -20,-68 -4,-76 8,-74 C -6,-70 -16,-62 -18,-50 Z', khi)
             + P('M -31,-41 C -12,-46 12,-46 29,-43 L 29,-37 C 12,-40 -12,-40 -31,-35 Z', GOLD)
             # the upright 'wing' pair behind the cap, seen edge-on as one rounded fin
             + P('M -28,-60 C -38,-68 -40,-82 -34,-86 C -26,-84 -22,-72 -22,-60 Z', k)
             + S('M -28,-62 C -36,-69 -37,-80 -34,-84', GOLD, 1.3))
        g += f'<circle cx="16" cy="-58" r="4.2" fill="{GOLD}"/><circle cx="15" cy="-59.4" r="1.6" fill="{GOLD_L}"/>'
        return g
    dx = 5 if view == 'Q' else 0
    sx = 0.82 if view == 'Q' else 1
    def X(x): return dx + x * (sx if x > 0 else 1)
    g = ''
    for side in (-1, 1):
        cx = X(side * 27)
        rot = side * 38
        rx = 6.5 if side < 0 or view == 'F' else 5.4
        g += f'<g transform="translate({cx},-66) rotate({rot})"><ellipse cy="-4" rx="{rx}" ry="11" fill="{k}"/><ellipse cy="-4" rx="{rx}" ry="11" fill="none" stroke="{GOLD}" stroke-width="1.4"/></g>'
    g += P(f'M {X(-33)},-38 C {X(-35)},-74 {X(35)},-74 {X(33)},-38 C {X(20)},-42 {X(-20)},-42 {X(-33)},-38 Z', k)
    g += P(f'M {X(-28)},-50 C {X(-26)},-64 {X(-12)},-70 {X(0)},-70 C {X(-12)},-66 {X(-20)},-58 {X(-22)},-48 Z', khi)
    g += P(f'M {X(18)},-66 C {X(30)},-60 {X(34)},-50 {X(33)},-40 L {X(24)},-42 C {X(26)},-52 {X(24)},-60 {X(18)},-66 Z', k2)
    g += P(f'M {X(-34)},-41 C {X(-20)},-46 {X(20)},-46 {X(34)},-41 L {X(34)},-35 C {X(20)},-40 {X(-20)},-40 {X(-34)},-35 Z', GOLD)
    g += P(f'M {X(10)},-44.6 C {X(20)},-44.4 {X(28)},-42.6 {X(34)},-41 L {X(34)},-35 C {X(28)},-37 {X(20)},-38.8 {X(10)},-39.4 Z', GOLD_S)
    # gold dragon-pearl ornament on the front
    cx = X(0)
    g += P(f'M {cx-9},-50 C {cx-9},-60 {cx+9},-60 {cx+9},-50 C {cx+6},-46 {cx-6},-46 {cx-9},-50 Z', GOLD)
    g += f'<circle cx="{cx}" cy="-53" r="3.6" fill="#c9443a"/><circle cx="{cx-1.2}" cy="-54.4" r="1.2" fill="#f3b0a0"/>'
    g += S(f'M {cx-12},-48 C {cx-16},-54 {cx-14},-60 {cx-8},-62 M {cx+12},-48 C {cx+16},-54 {cx+14},-60 {cx+8},-62', GOLD_L, 1.2)
    return g

def hair_emp(pal, view, look=None):
    h, h2, hi = pal['hair'], pal['hair2'], pal['hairhi']
    if view == 'F':
        back = P('M -38,-6 C -40,-46 -22,-62 0,-62 C 22,-62 40,-46 38,-6 L 33,4 L -33,4 Z', h)
        front = P('M -36,-2 C -39,-44 -22,-58 0,-58 C 22,-58 39,-44 36,-2 L 31,-6 C 31,-24 24,-32 12,-34 '
                  'L 0,-30 L -12,-34 C -24,-32 -31,-24 -31,-6 Z', h)
        front += S('M -26,-30 C -20,-36 -12,-38 -4,-36', hi, 1.4)
        # sideburns
        front += P('M -36,-4 L -31,-6 L -31,8 L -34,10 Z', h) + P('M 36,-4 L 31,-6 L 31,8 L 34,10 Z', h)
    elif view == 'Q':
        back = P('M -42,-6 C -44,-48 -22,-64 2,-64 C 26,-64 40,-48 36,-6 L 30,4 L -37,4 Z', h)
        front = P('M -40,-2 C -43,-46 -22,-60 2,-60 C 26,-60 39,-46 35,-4 L 30,-8 C 30,-24 26,-32 18,-34 '
                  'L 6,-30 L -8,-34 C -22,-32 -32,-24 -33,-6 Z', h)
        front += S('M -24,-30 C -16,-36 -8,-38 2,-36', hi, 1.4)
        front += P('M -40,-4 L -33,-6 L -33,8 L -38,10 Z', h)
    else:
        back = P('M -32,-30 C -36,-58 0,-66 18,-56 L 0,-30 L -10,22 L -30,18 C -34,0 -34,-16 -32,-30 Z', h)
        front = P('M -32,-26 C -34,-56 4,-64 24,-50 C 29,-44 31,-36 31,-28 C 24,-30 16,-31 10,-28 C 4,-24 0,-16 -1,-6 '
                  'L -6,-6 C -14,-8 -22,-4 -26,4 C -30,-6 -32,-16 -32,-26 Z', h)
        front += S('M -20,-36 C -10,-44 4,-46 14,-44', hi, 1.4)
    return back, front + _emp_crown(view)

def _eun_hat(view):
    k, k2, khi, band = '#1c1a22', '#121117', '#3e3a48', '#5a3a5e'
    if view == 'S':
        return (P('M -30,-34 C -34,-54 -28,-72 -20,-80 L 16,-80 C 26,-68 32,-52 30,-36 C 10,-40 -12,-40 -30,-34 Z', k)
                + P('M -22,-50 C -22,-62 -18,-72 -13,-78 L -5,-78 C -11,-70 -14,-60 -14,-48 Z', khi)
                + P('M -31,-38 C -12,-43 12,-43 30,-40 L 30,-33 C 12,-36 -12,-36 -31,-31 Z', band)
                + P('M -30,-36 C -42,-34 -48,-26 -46,-14 C -40,-20 -34,-24 -26,-26 Z', k))
    dx = 5 if view == 'Q' else 0
    sx = 0.82 if view == 'Q' else 1
    def X(x): return dx + x * (sx if x > 0 else 1)
    g = P(f'M {X(-35)},-34 C {X(-36)},-52 {X(-32)},-70 {X(-27)},-80 L {X(27)},-80 C {X(32)},-70 {X(36)},-52 {X(35)},-34 C {X(20)},-38 {X(-20)},-38 {X(-35)},-34 Z', k)
    g += P(f'M {X(-28)},-44 C {X(-28)},-58 {X(-25)},-70 {X(-21)},-78 L {X(-13)},-78 C {X(-18)},-68 {X(-20)},-58 {X(-20)},-44 Z', khi)
    g += P(f'M {X(18)},-78 L {X(27)},-80 C {X(32)},-70 {X(36)},-52 {X(35)},-34 L {X(25)},-36 C {X(27)},-54 {X(24)},-68 {X(18)},-78 Z', k2)
    g += P(f'M {X(-36)},-38 C {X(-20)},-43 {X(20)},-43 {X(36)},-38 L {X(36)},-31 C {X(20)},-36 {X(-20)},-36 {X(-36)},-31 Z', band)
    g += S(f'M {X(-27)},-80 L {X(27)},-80', '#2c2934', 2)
    # small jade badge on the band
    g += f'<rect x="{X(0)-4}" y="-39.5" width="8" height="6" rx="1.5" fill="#8fc0a8"/>'
    return g

def hair_eun(pal, view, look=None):
    h, hi = pal['hair'], pal['hairhi']
    if view == 'F':
        back = P('M -37,-6 C -39,-40 37,-40 37,-6 L 33,2 L -33,2 Z', h)
        front = P('M -36,-30 L -31,-30 C -32,-20 -32,-12 -32,-4 L -36,-6 Z', h) + P('M 36,-30 L 31,-30 C 32,-20 32,-12 32,-4 L 36,-6 Z', h)
        front += S('M -35,-24 L -33,-8 M 35,-24 L 33,-8', hi, 0.9)
    elif view == 'Q':
        back = P('M -40,-6 C -42,-40 35,-40 35,-6 L 30,2 L -36,2 Z', h)
        front = P('M -40,-30 L -34,-30 C -35,-20 -35,-12 -35,-4 L -40,-6 Z', h)
    else:
        back = P('M -30,-30 C -34,-50 0,-54 10,-46 L -4,-20 L -12,16 L -28,12 C -32,-4 -32,-18 -30,-30 Z', h)
        front = ''
    return back, front + _eun_hat(view)

def _tao_buns(view, pal):
    h, hi, rib, rib_s = pal['hair'], pal['hairhi'], '#f2a7a0', '#d9837f'
    out = ''
    if view == 'S':
        spots = [(-6, -62, 1)]
    elif view == 'Q':
        spots = [(-32, -56, 1), (30, -58, 0.8)]
    else:
        spots = [(-35, -54, 1), (35, -54, 1)]
    for (x, y, s) in spots:
        out += f'<ellipse cx="{x}" cy="{y}" rx="{15*s}" ry="15" fill="{h}"/>'
        out += P(f'M {x-12*s},{y-4} C {x-10*s},{y-14} {x-2*s},{y-16} {x+4*s},{y-14} C {x-4*s},{y-12} {x-8*s},{y-8} {x-9*s},{y-2} Z', hi)
        out += S(f'M {x-6*s},{y+6} C {x},{y+10} {x+8*s},{y+6} {x+12*s},{y}', pal['hair2'], 1.2)
        # ribbon bow at the base of each bun with two tails
        bx, by = x + (6 if x > 0 else -6) * s, y + 12
        out += P(f'M {bx},{by} C {bx-9*s},{by-7} {bx-12*s},{by+3} {bx-4*s},{by+4} Z', rib)
        out += P(f'M {bx},{by} C {bx+9*s},{by-7} {bx+12*s},{by+3} {bx+4*s},{by+4} Z', rib_s)
        out += P(f'M {bx-1},{by+2} C {bx-4*s},{by+14} {bx-6*s},{by+24} {bx-4*s},{by+34} L {bx},{by+33} C {bx-1},{by+24} {bx},{by+14} {bx+2},{by+2} Z', rib)
        out += P(f'M {bx+1},{by+2} C {bx+4*s},{by+12} {bx+7*s},{by+20} {bx+8*s},{by+28} L {bx+11*s},{by+26} C {bx+8*s},{by+18} {bx+5*s},{by+10} {bx+3},{by+1} Z', rib_s)
        out += f'<circle cx="{bx}" cy="{by+1}" r="2.4" fill="#f7d2c8"/>'
    return out

def hair_tao(pal, view, look=None):
    h, h2, hi, hi2 = pal['hair'], pal['hair2'], pal['hairhi'], pal['hairhi2']
    if view == 'F':
        back = P('M -41,-6 C -43,-48 -22,-66 0,-66 C 22,-66 43,-48 41,-6 L 42,40 C 36,48 28,46 24,40 L -24,40 C -28,46 -36,48 -42,40 Z', h)
        front = (P('M -41,-6 C -43,-49 -22,-67 0,-67 C 22,-67 43,-49 41,-6 L 36,-6 C 35,-12 33,-16 31,-18 '
                   'L 26,-14 L 22,-20 L 14,-15 L 8,-21 L 0,-16 L -8,-21 L -14,-15 L -22,-20 L -26,-14 L -31,-18 C -33,-16 -35,-12 -36,-6 Z', h)
                 + P('M -34,-36 C -26,-54 -12,-61 0,-62 C -12,-57 -22,-48 -28,-32 Z', hi)
                 + S('M -16,-40 L -14,-18 M 0,-42 L 0,-19 M 14,-40 L 13,-18', hi2, 1.1)
                 + P('M -41,-8 L -33,-8 C -34,6 -34,18 -32,30 C -36,30 -40,28 -42,22 Z', h)
                 + P('M 41,-8 L 33,-8 C 34,6 34,18 32,30 C 36,30 40,28 42,22 Z', h))
    elif view == 'Q':
        back = P('M -45,-6 C -47,-50 -22,-68 2,-68 C 26,-68 42,-50 38,-8 L 38,38 C 32,46 24,44 20,38 L -28,40 C -32,46 -40,48 -46,40 Z', h)
        front = (P('M -45,-6 C -47,-50 -22,-69 2,-69 C 26,-69 41,-50 37,-8 L 33,-8 C 32,-13 31,-17 29,-19 '
                   'L 25,-15 L 21,-21 L 14,-16 L 9,-22 L 2,-17 L -5,-22 L -11,-16 L -19,-21 L -24,-15 L -30,-19 C -33,-16 -35,-12 -36,-4 L -38,8 C -42,4 -44,0 -45,-6 Z', h)
                 + P('M -38,-36 C -29,-55 -13,-62 0,-63 C -12,-58 -24,-48 -31,-30 Z', hi)
                 + S('M -12,-40 L -10,-19 M 4,-42 L 4,-20', hi2, 1.1)
                 + P('M -45,-8 L -36,-8 C -37,6 -37,18 -35,30 C -40,30 -44,28 -46,22 Z', h))
    else:
        back = P('M -34,-28 C -38,-58 0,-68 18,-56 C 8,-40 -6,-20 -10,10 L -12,40 C -20,46 -30,44 -36,36 C -40,10 -38,-10 -34,-28 Z', h)
        front = (P('M -34,-24 C -36,-60 4,-69 24,-51 C 31,-44 33,-35 33,-22 L 29,-16 L 26,-22 L 21,-16 L 18,-26 C 10,-26 4,-20 0,-12 '
                   'C -3,-2 -6,10 -10,22 L -22,22 C -30,10 -34,-6 -34,-24 Z', h)
                 + P('M -26,-42 C -16,-57 4,-61 16,-57 C 2,-55 -10,-49 -18,-37 Z', hi))
    return back, front + _tao_buns(view, pal)

HAIR = {'emp': hair_emp, 'eun': hair_eun, 'tao': hair_tao}
