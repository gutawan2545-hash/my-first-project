"""Generic cut-out bodies: front (and three-quarter through a Map) and full 90-degree side.
Light comes from the viewer's left, so x<0 gets the light strip and x>0 the shadow."""
from rig import *


def _cols(t):
    return dict(zip(('hl', 'mid', 'sh', 'dk'), t))


# ------------------------------------------------------------------ feet

def feet_front(m, b):
    kind, col = b['feet'], _cols(b['feetc'])
    sk = b['sk']
    ank = b['ankle']
    out = ''
    for s in (-1, 1):
        fx = s * b.get('footx', 23)
        if kind == 'sneakers':
            up = f'M {f(fx-14)},{f(ank+6)} L {f(fx+14)},{f(ank+6)} C {f(fx+18)},{f(ank+14)} {f(fx+19)},{f(ank+22)} {f(fx+18)},{f(ank+28)} L {f(fx-18)},{f(ank+28)} C {f(fx-19)},{f(ank+22)} {f(fx-18)},{f(ank+14)} {f(fx-14)},{f(ank+6)} Z'
            out += p(m, up, col['mid'] if s < 0 else col['sh'])
            out += p(m, f'M {f(fx-14)},{f(ank+6)} L {f(fx-6)},{f(ank+6)} L {f(fx-12)},{f(ank+28)} L {f(fx-18)},{f(ank+28)} C {f(fx-19)},{f(ank+22)} {f(fx-18)},{f(ank+14)} {f(fx-14)},{f(ank+6)} Z', col['hl'] if s < 0 else col['mid'])
            out += p(m, f'M {f(fx-7)},{f(ank+7)} L {f(fx+7)},{f(ank+7)} L {f(fx+6)},{f(ank+17)} L {f(fx-6)},{f(ank+17)} Z', col['dk'])
            out += st(m, f'M {f(fx-5)},{f(ank+10)} L {f(fx+5)},{f(ank+10)} M {f(fx-5)},{f(ank+14)} L {f(fx+5)},{f(ank+14)}', col['hl'], 1.2)
            out += p(m, f'M {f(fx-19)},{f(ank+27)} L {f(fx+19)},{f(ank+27)} L {f(fx+19)},{f(ank+33)} L {f(fx-19)},{f(ank+33)} Z', b.get('sole', '#e9e6ea') if s < 0 else b.get('soleSh', '#c9c5cf'))
        elif kind in ('sandals', 'flipflops'):
            out += p(m, f'M {f(fx-7)},{f(ank-2)} L {f(fx+7)},{f(ank-2)} L {f(fx+8)},{f(ank+10)} L {f(fx+14)},{f(ank+26)} L {f(fx-14)},{f(ank+26)} L {f(fx-8)},{f(ank+10)} Z', sk.mid if s < 0 else sk.sh)
            out += p(m, f'M {f(fx-8)},{f(ank+10)} L {f(fx-3)},{f(ank+10)} L {f(fx-8)},{f(ank+26)} L {f(fx-14)},{f(ank+26)} Z', sk.hl if s < 0 else sk.mid)
            for tx in (-8, -3, 2, 7):
                out += ci(m, fx + tx, ank + 25.5, 2.4, sk.sh if s > 0 else sk.t)
            out += p(m, f'M {f(fx-16)},{f(ank+26)} L {f(fx+16)},{f(ank+26)} L {f(fx+17)},{f(ank+32)} L {f(fx-17)},{f(ank+32)} Z', col['mid'] if s < 0 else col['sh'])
            if kind == 'sandals':
                out += p(m, f'M {f(fx-13)},{f(ank+13)} L {f(fx+13)},{f(ank+13)} L {f(fx+14)},{f(ank+21)} L {f(fx-14)},{f(ank+21)} Z', col['dk'] if s > 0 else col['hl'])
            else:
                out += st(m, f'M {f(fx-12)},{f(ank+24)} L {f(fx-1)},{f(ank+15)} L {f(fx+12)},{f(ank+24)}', col['dk'], 2.6)
        elif kind == 'shoes':
            up = f'M {f(fx-12)},{f(ank+8)} L {f(fx+12)},{f(ank+8)} C {f(fx+17)},{f(ank+16)} {f(fx+18)},{f(ank+24)} {f(fx+17)},{f(ank+30)} L {f(fx-17)},{f(ank+30)} C {f(fx-18)},{f(ank+24)} {f(fx-17)},{f(ank+16)} {f(fx-12)},{f(ank+8)} Z'
            out += p(m, up, col['mid'] if s < 0 else col['sh'])
            out += p(m, f'M {f(fx-9)},{f(ank+13)} C {f(fx-12)},{f(ank+18)} {f(fx-12)},{f(ank+24)} {f(fx-10)},{f(ank+26)} L {f(fx-6)},{f(ank+14)} Z', col['hl'])
            out += p(m, f'M {f(fx-18)},{f(ank+29)} L {f(fx+18)},{f(ank+29)} L {f(fx+18)},{f(ank+33)} L {f(fx-18)},{f(ank+33)} Z', col['dk'])
        elif kind == 'boots':
            shaft = f'M {f(fx-16)},{f(ank-78)} L {f(fx+16)},{f(ank-78)} L {f(fx+16)},{f(ank+12)} C {f(fx+19)},{f(ank+18)} {f(fx+20)},{f(ank+24)} {f(fx+19)},{f(ank+29)} L {f(fx-19)},{f(ank+29)} C {f(fx-20)},{f(ank+24)} {f(fx-19)},{f(ank+18)} {f(fx-16)},{f(ank+12)} Z'
            out += p(m, shaft, col['mid'] if s < 0 else col['sh'])
            out += p(m, f'M {f(fx-16)},{f(ank-78)} L {f(fx-9)},{f(ank-78)} L {f(fx-9)},{f(ank+14)} L {f(fx-17)},{f(ank+28)} L {f(fx-19)},{f(ank+28)} C {f(fx-20)},{f(ank+22)} {f(fx-18)},{f(ank+16)} {f(fx-16)},{f(ank+12)} Z', col['hl'] if s < 0 else col['mid'])
            out += p(m, f'M {f(fx+8)},{f(ank-78)} L {f(fx+16)},{f(ank-78)} L {f(fx+16)},{f(ank+12)} L {f(fx+10)},{f(ank+6)} Z', col['sh'] if s < 0 else col['dk'])
            out += p(m, f'M {f(fx-17)},{f(ank-80)} L {f(fx+17)},{f(ank-80)} L {f(fx+17)},{f(ank-72)} L {f(fx-17)},{f(ank-72)} Z', col['dk'])
            out += p(m, f'M {f(fx-20)},{f(ank+28)} L {f(fx+20)},{f(ank+28)} L {f(fx+20)},{f(ank+33)} L {f(fx-20)},{f(ank+33)} Z', col['dk'])
    return out


def feet_side(b):
    kind, col = b['feet'], _cols(b['feetc'])
    sk = b['sk']
    a = b['ankle']
    m = FRONT
    out = ''
    if kind in ('sneakers', 'shoes'):
        out += p(m, f'M 9,{f(a+4)} C 12,{f(a+14)} 13,{f(a+22)} 12,{f(a+29)} L -24,{f(a+29)} C -29,{f(a+28)} -29,{f(a+20)} -23,{f(a+17)} C -15,{f(a+13)} -10,{f(a+8)} -9,{f(a+4)} Z', col['mid'])
        out += p(m, f'M -23,{f(a+17)} C -15,{f(a+13)} -12,{f(a+10)} -10,{f(a+6)} L -4,{f(a+8)} C -8,{f(a+14)} -14,{f(a+19)} -24,{f(a+22)} Z', col['hl'])
        out += p(m, f'M 2,{f(a+6)} L 10,{f(a+6)} C 12,{f(a+14)} 13,{f(a+22)} 12,{f(a+28)} L 4,{f(a+28)} Z', col['sh'])
        if kind == 'sneakers':
            out += st(m, f'M -12,{f(a+9)} L -7,{f(a+13)} M -15,{f(a+12)} L -10,{f(a+16)}', col['dk'], 1.3)
        out += p(m, f'M 13,{f(a+27)} L -28,{f(a+27)} C -30,{f(a+29)} -29,{f(a+33)} -26,{f(a+33)} L 13,{f(a+33)} Z', b.get('sole', '#e9e6ea') if kind == 'sneakers' else col['dk'])
    elif kind in ('sandals', 'flipflops'):
        out += p(m, f'M 7,{f(a-2)} L -7,{f(a-2)} L -8,{f(a+10)} C -14,{f(a+16)} -24,{f(a+20)} -27,{f(a+24)} L -27,{f(a+27)} L 11,{f(a+27)} C 11,{f(a+18)} 9,{f(a+8)} 7,{f(a-2)} Z', sk.mid)
        out += p(m, f'M 2,{f(a)} L 7,{f(a-2)} C 9,{f(a+8)} 11,{f(a+18)} 11,{f(a+27)} L 4,{f(a+27)} Z', sk.sh)
        out += p(m, f'M 13,{f(a+26)} L -29,{f(a+26)} L -29,{f(a+32)} L 13,{f(a+32)} Z', col['mid'])
        if kind == 'sandals':
            out += p(m, f'M -8,{f(a+11)} L -2,{f(a+11)} L -14,{f(a+26)} L -21,{f(a+26)} Z', col['dk'])
        else:
            out += st(m, f'M -20,{f(a+24)} L -10,{f(a+16)} L 2,{f(a+22)}', col['dk'], 2.4)
    elif kind == 'boots':
        out += p(m, f'M -13,{f(a-78)} L 13,{f(a-78)} L 13,{f(a+28)} L -26,{f(a+28)} C -29,{f(a+24)} -26,{f(a+16)} -18,{f(a+14)} L -13,{f(a+8)} Z', col['mid'])
        out += p(m, f'M -13,{f(a-78)} L -7,{f(a-78)} L -7,{f(a+8)} L -18,{f(a+20)} L -24,{f(a+21)} C -24,{f(a+16)} -20,{f(a+14)} -13,{f(a+8)} Z', col['hl'])
        out += p(m, f'M 6,{f(a-78)} L 13,{f(a-78)} L 13,{f(a+28)} L 6,{f(a+28)} Z', col['sh'])
        out += p(m, f'M -14,{f(a-80)} L 14,{f(a-80)} L 14,{f(a-72)} L -14,{f(a-72)} Z', col['dk'])
        out += p(m, f'M 14,{f(a+27)} L -28,{f(a+27)} L -28,{f(a+33)} L 14,{f(a+33)} Z', col['dk'])
    return out


# ------------------------------------------------------------------ bottoms

def bottom_front(m, b):
    kind, c = b['bottom'], _cols(b['bottomc'])
    sk = b['sk']
    hem, hip, crotch, ank = b['hem'], b['hip'], b['crotch'], b['ankle']
    hy = hem + 66
    ao, ai = hip - 7, 9
    out = ''
    if kind in ('pants', 'shorts'):
        kY = crotch + 52 if kind == 'shorts' else ank
        if kind == 'shorts':  # bare calves
            for s in (-1, 1):
                cal = poly([(s*5, kY - 4), (s*(hip - 4), kY - 4), (s*(ao - 1), ank), (s*(ai + 1), ank)])
                out += p(m, cal, sk.mid if s < 0 else sk.sh)
                out += p(m, poly([(s*(hip - 4), kY - 4), (s*(hip - 10), kY - 4), (s*(ao - 5), ank), (s*(ao - 1), ank)]), sk.hl if s < 0 else sk.deep)
                out += st(m, f'M {f(s*(hip-14))},{f(kY+6)} Q {f(s*(hip-10))},{f(kY+8)} {f(s*(hip-7))},{f(kY+5)}', sk.sh, 1)
            d = poly([(-(hip - 3), hem - 6), (hip - 3, hem - 6), (hip + 1, hy), (hip + 3, kY), (4, kY), (1, crotch), (-1, crotch), (-4, kY), (-(hip + 3), kY), (-(hip + 1), hy)])
            light = poly([(-(hip - 3), hem - 6), (-(hip - 20), hem - 6), (-(hip - 16), hy), (-(hip - 14), kY), (-(hip + 3), kY), (-(hip + 1), hy)])
            dark = poly([(hip - 22, hem - 2), (hip - 3, hem - 6), (hip + 1, hy), (hip + 3, kY), (hip - 12, kY), (hip - 14, hy)])
        else:
            d = poly([(-(hip - 3), hem - 6), (hip - 3, hem - 6), (hip, hy), (ao, ank), (ai, ank), (2, crotch), (-2, crotch), (-ai, ank), (-ao, ank), (-hip, hy)])
            light = poly([(-(hip - 3), hem - 6), (-(hip - 20), hem - 6), (-(hip - 16), hy), (-(ao - 11), ank), (-ao, ank), (-hip, hy)])
            dark = poly([(hip - 22, hem + 2), (hip - 3, hem - 6), (hip, hy), (ao, ank), (ao - 11, ank), (hip - 14, hy)])
        out += p(m, d, c['mid']) + p(m, light, c['hl']) + p(m, dark, c['sh'])
        out += p(m, poly([(-2, crotch), (2, crotch), (6, crotch + 48), (-6, crotch + 48)]) if kind == 'pants' else poly([(-1, crotch), (1, crotch), (3, crotch + 30), (-3, crotch + 30)]), c['sh'])
        if b.get('jeans'):
            out += st(m, f'M {f(-hip+8)},{f(hem+4)} Q {f(-hip+18)},{f(hem+14)} -10,{f(hem+6)} M {f(hip-8)},{f(hem+4)} Q {f(hip-18)},{f(hem+14)} 10,{f(hem+6)}', c['dk'], 1.1)
            out += st(m, f'M {f(-ao+3)},{f(ank-60)} L {f(-ai-3)},{f(ank-62)}', c['hl'], 1.4, ' opacity=".6"')
        if kind == 'pants':
            for s in (-1, 1):
                out += p(m, poly([(s*ao, ank - 2), (s*ai, ank - 2), (s*ai, ank + 6), (s*ao, ank + 6)]), c['dk'] if s > 0 else c['sh'])
    elif kind == 'skirt':
        sy = crotch + 44
        for s in (-1, 1):
            out += p(m, poly([(s*4, sy - 6), (s*(hip - 6), sy - 6), (s*(ao - 2), ank), (s*(ai + 1), ank)]), sk.mid if s < 0 else sk.sh)
            out += p(m, poly([(s*(hip - 6), sy - 6), (s*(hip - 12), sy - 6), (s*(ao - 6), ank), (s*(ao - 2), ank)]), sk.hl if s < 0 else sk.deep)
            out += p(m, poly([(s*(ao - 1), ank - 18), (s*(ai), ank - 18), (s*ai, ank + 4), (s*(ao - 1), ank + 4)]), '#f3f1ec' if s < 0 else '#d6d3dc')
        d = poly([(-(hip - 4), hem - 6), (hip - 4, hem - 6), (hip + 8, sy), (-(hip + 8), sy)])
        out += p(m, d, c['mid'])
        for k in range(-3, 4):
            out += st(m, f'M {f(k*7)},{f(hem)} L {f(k*9.5)},{f(sy)}', c['sh'], 1.2)
        out += p(m, poly([(hip - 16, hem - 6), (hip - 4, hem - 6), (hip + 8, sy), (hip - 8, sy)]), c['sh'])
        out += p(m, poly([(-(hip - 4), hem - 6), (-(hip - 14), hem - 6), (-(hip - 6), sy), (-(hip + 8), sy)]), c['hl'])
    elif kind == 'sarong':
        lo = ank - 4
        d = poly([(-(hip - 4), hem - 8), (hip - 4, hem - 8), (hip + 2, hy), (hip + 1, lo), (-(hip + 1), lo), (-(hip + 2), hy)])
        out += p(m, d, c['mid'])
        if b.get('plain'):
            out += clip(m, d, p(m, poly([(-(hip + 4), hem - 10), (-(hip - 16), hem - 10), (-(hip - 12), lo + 2), (-(hip + 4), lo + 2)]), c['hl']) +
                        p(m, poly([(hip - 18, hem - 10), (hip + 4, hem - 10), (hip + 4, lo + 2), (hip - 13, lo + 2)]), c['sh']))
            return out
        inner = p(m, poly([(-(hip + 4), hem - 10), (-(hip - 16), hem - 10), (-(hip - 12), lo + 2), (-(hip + 4), lo + 2)]), c['hl'])
        inner += p(m, poly([(hip - 18, hem - 10), (hip + 4, hem - 10), (hip + 4, lo + 2), (hip - 13, lo + 2)]), c['sh'])
        for k in range(5):
            y = hy + 12 + k * 22
            inner += st(m, f'M {f(-hip-4)},{f(y)} L {f(hip+4)},{f(y)}', b.get('sarongline', '#c9a85c'), 1, ' opacity=".55"')
            inner += scatter(m, 40 + k, (-hip, y + 5, hip, y + 15), 6,
                             lambda x, y_, r: ci(m, x, y_, 1.8, b.get('sarongdot', '#9b88c2'), ' opacity=".8"'))
        band = f'M {f(-hip-4)},{f(lo-26)} L {f(hip+4)},{f(lo-26)} L {f(hip+4)},{f(lo-10)} L {f(-hip-4)},{f(lo-10)} Z'
        inner += p(m, band, c['dk'])
        inner += scatter(m, 9, (-hip, lo - 23, hip, lo - 13), 9,
                         lambda x, y_, r: p(m, f'M {f(x)},{f(y_-4)} L {f(x+4)},{f(y_)} L {f(x)},{f(y_+4)} L {f(x-4)},{f(y_)} Z', b.get('sarongline', '#c9a85c')))
        out += clip(m, d, inner)
        out += p(m, poly([(-(hip - 4), hem - 8), (hip - 4, hem - 8), (hip - 3, hem + 2), (-(hip - 3), hem + 2)]), c['dk'])
        out += p(m, poly([(-4, hem + 2), (6, hem + 2), (10, lo), (2, lo)]), c['sh'])
    return out


def bottom_side(b, far=False):
    kind, c = b['bottom'], _cols(b['bottomc'])
    sk = b['sk']
    m = FRONT
    hem, crotch, a = b['hem'], b['crotch'], b['ankle']
    ch, bk = b.get('chest', 27), b.get('back', 23)
    off = 4 if far else 0
    out = ''
    if kind == 'skirt':
        sy = crotch + 44
        out += p(m, poly([(-8 + off, sy - 6), (8 + off, sy - 6), (7 + off, a), (-7 + off, a)]), sk.sh if far else sk.mid)
        out += p(m, poly([(-8 + off, a - 18), (8 + off, a - 18), (8 + off, a + 4), (-8 + off, a + 4)]), '#d6d3dc' if far else '#f3f1ec')
        if far:
            return out
        d = poly([(-(ch - 3), hem - 6), (bk - 1, hem - 6), (bk + 8, sy), (-(ch + 6), sy)])
        out += p(m, d, c['mid']) + p(m, poly([(-(ch - 3), hem - 6), (-(ch - 10), hem - 6), (-ch + 2, sy), (-(ch + 6), sy)]), c['hl'])
        out += p(m, poly([(bk - 10, hem - 6), (bk - 1, hem - 6), (bk + 8, sy), (bk - 6, sy)]), c['sh'])
        return out
    if kind == 'sarong':
        lo = a - 4
        d = poly([(-(ch - 2), hem - 8), (bk + 2, hem - 8), (bk + 6, hem + 60), (bk + 2, lo), (-(ch + 2), lo), (-(ch + 2), hem + 60)])
        inner = p(m, poly([(-ch - 4, hem - 10), (-ch + 10, hem - 10), (-ch + 8, lo), (-ch - 4, lo)]), c['hl'])
        inner += p(m, poly([(bk - 10, hem - 10), (bk + 8, hem - 10), (bk + 8, lo), (bk - 6, lo)]), c['sh'])
        for k in range(5):
            y = hem + 78 + k * 22
            inner += st(m, f'M {-ch-4},{f(y)} L {bk+8},{f(y)}', b.get('sarongline', '#c9a85c'), 1, ' opacity=".55"')
        inner += p(m, f'M {-ch-4},{f(lo-26)} L {bk+8},{f(lo-26)} L {bk+8},{f(lo-10)} L {-ch-4},{f(lo-10)} Z', c['dk'])
        return p(m, d, c['mid']) + clip(m, d, inner) + st(m, f'M -6,{f(hem+10)} L -10,{f(lo)}', c['sh'], 1.4)
    kY = crotch + 52 if kind == 'shorts' else a
    if kind == 'shorts':
        cal = poly([(-9 + off, kY - 6), (9 + off, kY - 6), (7 + off, a), (-7 + off, a)])
        out += p(m, cal, sk.sh if far else sk.mid)
        if not far:
            out += p(m, poly([(-9, kY - 6), (-4, kY - 6), (-3, a), (-7, a)]), sk.hl)
            out += p(m, f'M 3,{f(kY+14)} C 12,{f(kY+24)} 10,{f(kY+50)} 6,{f(kY+70)} L 3,{f(kY+70)} Z', sk.sh)
    leg = poly([(-(ch - 4) + off, hem - 6), (bk - 1 + off, hem - 6), (bk - 2 + off, crotch + 4),
                (11 + off, kY), (-10 + off, kY), (-15 + off, crotch + 24)])
    col = c['sh'] if far else c['mid']
    out += p(m, leg, col)
    if not far:
        out += p(m, poly([(-(ch - 4), hem - 6), (-(ch - 14), hem - 6), (-6, crotch + 26), (-2, kY), (-10, kY), (-15, crotch + 24)]), c['hl'])
        out += p(m, poly([(bk - 12, hem - 6), (bk - 1, hem - 6), (bk - 2, crotch + 4), (11, kY), (5, kY), (bk - 12, crotch)]), c['sh'])
        if kind == 'pants':
            out += p(m, poly([(-11, a - 2), (12, a - 2), (12, a + 6), (-11, a + 6)]), c['dk'])
    return out


# ------------------------------------------------------------------ front body

def body_front(m, b, head='', pre_head=''):
    sk = b['sk']
    t = _cols(b['top'])
    sleeve = b['sleeve']
    out = ''
    out += bottom_front(m, b)
    out += feet_front(m, b)
    late = ''
    for s, pose in ((-1, b['pose'][0]), (1, b['pose'][1])):
        arm, hand, anchor, eo, ei, extra = arm_geo(b, s, pose)
        out += p(m, arm, sk.mid if s < 0 else sk.sh)
        if pose == 'down':
            out += p(m, extra, sk.hl if s < 0 else sk.deep)
        if pose == 'front':
            fc = sk.mid if s < 0 else sk.sh
            if sleeve == 'long':
                late += p(m, extra, t['mid'] if s < 0 else t['sh'])
                hxx, hyy = anchor
                late += p(m, poly([(hxx + s*5, hyy + 9), (hxx + s*1, hyy - 8), (hxx + s*6, hyy - 9), (hxx + s*10, hyy + 8)]), t['dk'])
            else:
                late += p(m, extra, fc)
            late += p(m, hand, fc)
        if sleeve in ('long', 'elbow'):
            cuff_y = (b['hem'] - 2 + b.get('armdrop', 0)) if sleeve == 'long' else b['A'] + 46
            if pose == 'down':
                o_top, i_top = b['S'] + 7, b['C'] + 0
                ow = b['C'] + b['belly'] * (0.8 if sleeve == 'long' else 1) + 16
                iw = b['C'] + b['belly'] * (0.8 if sleeve == 'long' else 1) + 1
                sl = poly([(s*o_top, 66), (s*ow, cuff_y), (s*iw, cuff_y), (s*i_top, b['A'] + 4)])
            else:
                sl = poly([(s*(b['S'] + 7), 66), eo, ei, (s*b['C'], b['A'] + 6)]) if sleeve == 'elbow' else arm
            out += p(m, sl, t['mid'] if s < 0 else t['sh'])
            if s < 0 and pose == 'down':
                out += p(m, poly([(s*(b['S'] + 7), 66), (s*(ow), cuff_y), (s*(ow - 5), cuff_y), (s*(b['S'] + 1), 70)]), t['hl'])
            if sleeve == 'long' and pose == 'down':
                out += p(m, poly([(s*(ow + 0.5), cuff_y - 6), (s*(iw - 0.5), cuff_y - 6), (s*(iw - 0.5), cuff_y + 1), (s*(ow + 0.5), cuff_y + 1)]), t['dk'])
        if pose != 'front':
            out += p(m, hand, sk.mid if s < 0 else sk.sh)
    # torso
    td = torso_d(b, 'short' if sleeve == 'short' else ('none' if sleeve == 'none' else 'long'))
    sl_kind = 'short' if sleeve == 'short' else ('none' if sleeve == 'none' else 'long')
    out += p(m, td, t['mid'])
    lt = strip_d(b, sl_kind, -1, 14)
    dk = strip_d(b, sl_kind, 1, 16)
    out += p(m, lt, t['hl']) + p(m, dk, t['sh'])
    if b.get('pattern'):
        out += clip(m, td, b['pattern'](m, b) + p(m, dk, t['sh'], ' opacity=".55"'))
    out += p(m, f'M {f(b["C"])},{b["A"]+6} L {f(b["C"]-4)},{b["A"]+8} L {f(b["C"]-4)},{b["A"]+40} Z', t['dk'])
    out += pre_head
    out += late
    out += head
    out += collar(m, b)
    return out


def collar(m, b):
    t = _cols(b['top'])
    sk = b['sk']
    k = b['collar']
    n = b['n']
    if k == 'crew':
        return p(m, f'M -9,56 L 9,56 L 9,60 L -9,60 Z', t['mid']) + st(m, f'M {-n},49 C -8,61 8,61 {n},49', t['dk'], 4)
    if k == 'polo':
        return (p(m, 'M -9,55 L 9,55 L 9,60 L -9,60 Z', t['mid']) +
                p(m, 'M -3,58 L 3,58 L 3,92 L -3,92 Z', t['sh']) +
                ci(m, 0, 70, 1.6, t['hl']) + ci(m, 0, 82, 1.6, t['hl']) +
                p(m, f'M {-n-2},47 L -1,60 L -8,70 L {-n-9},58 Z', t['hl']) +
                p(m, f'M {n+2},47 L 1,60 L 8,70 L {n+9},58 Z', t['sh']) +
                st(m, f'M {-n-2},47 L -1,60 L 1,60 L {n+2},47', t['dk'], 1.4))
    if k == 'kra':
        return (p(m, 'M -19,48 C -15,76 15,76 19,48 Z', sk.neck) +
                p(m, 'M 4,48 L 19,48 C 18,60 14,68 8,72 C 10,62 8,54 4,48 Z', sk.neckSh) +
                st(m, 'M -19,49 C -15,76 15,76 19,49', '#fbf5ee', 3.2) +
                st(m, 'M -20,51 C -16,80 16,80 20,51', '#fbf5ee', 1.4, ' stroke-dasharray="1.6 2.4"') +
                ''.join(ci(m, 0, y, 1.7, '#f6efe6') for y in (88, 108, 128, 148, 168, 188)))
    if k == 'tank':
        A, C, S = b['A'], b['C'], b['S']
        holes = ''
        for s in (-1, 1):
            holes += p(m, poly([(s*(n + 9), 50), (s*(S - 7), 55), (s*(S - 2), 64), (s*(C + 1), A + 4), (s*(C - 5), A - 4), (s*(n + 13), 62)]), sk.mid if s < 0 else sk.sh)
        return holes + (p(m, f'M {-n-9},49 C -16,86 16,86 {n+9},49 Z', sk.neck) +
                p(m, f'M 6,49 L {n+9},49 C 18,66 14,78 6,82 C 10,70 9,58 6,49 Z', sk.neckSh) +
                st(m, f'M {-n-9},49 C -16,86 16,86 {n+9},49', t['sh'], 2.2))
    if k == 'shirt':  # button shirt + tie
        return (p(m, 'M -9,55 L 9,55 L 9,60 L -9,60 Z', t['mid']) +
                p(m, 'M -4,56 L 4,56 L 6,62 L 3,64 L -3,64 L -6,62 Z', b.get('tie', '#2a3358')) +
                p(m, f'M -3,64 L 3,64 L 7,{b["hem"]-60} L 0,{b["hem"]-52} L -7,{b["hem"]-60} Z', b.get('tie', '#2a3358')) +
                p(m, f'M 1,64 L 3,64 L 7,{b["hem"]-60} L 3,{b["hem"]-56} Z', b.get('tieSh', '#1b2240')) +
                p(m, f'M {-n-2},46 L -4,58 L -9,66 L {-n-8},54 Z', t['hl']) +
                p(m, f'M {n+2},46 L 4,58 L 9,66 L {n+8},54 Z', t['sh']))
    return ''


# ------------------------------------------------------------------ side body (facing viewer-left)

def torso_side_d(b):
    A, hem, belly = b['A'], b['hem'], b['belly']
    ch, bk = b.get('chest', 27), b.get('back', 23)
    pts = [(-8, 49), (-16, 52), (-22, 58), (-ch, 72), (-(ch + 1), 92), (-ch, A + 4)]
    pts += qpts(pts[-1], (-(ch + belly * 1.9 - 2), (A + hem) / 2 + 14), (-(ch - 3 + belly * 0.7), hem), 7)
    pts += [(bk - 1 + b.get('butt', 0) * 0.3, hem), (bk + 1, hem - 50), (bk + 1, 100), (bk - 1, 74), (16, 56), (9, 48)]
    return pts


def body_side(b, head=''):
    sk = b['sk']
    t = _cols(b['top'])
    m = FRONT
    out = ''
    if b['bottom'] != 'sarong':
        out += bottom_side(b, far=True)
    out += bottom_side(b)
    out += feet_side(b)
    pts = torso_side_d(b)
    td = poly(pts)
    out += p(m, td, t['mid'])
    A, hem = b['A'], b['hem']
    ch = b.get('chest', 27)
    front = [pt for pt in pts if pt[0] < -10]
    light = front + [(x + 11, y) for x, y in reversed(front)]
    out += p(m, poly(light), t['hl'])
    out += p(m, poly([(9, 48), (16, 56), (b.get('back', 23) - 1, 74), (b.get('back', 23) + 1, 100), (b.get('back', 23) + 1, hem - 50), (b.get('back', 23) - 1, hem), (b.get('back', 23) - 12, hem), (b.get('back', 23) - 10, 100), (6, 60)]), t['sh'])
    if b.get('pattern'):
        out += clip(m, td, b['pattern'](m, b))
    if b.get('side_over'):
        out += b['side_over'](b)
    # neck + head
    out += head
    if b['collar'] in ('crew', 'shirt', 'polo'):
        out += p(m, 'M -10,50 C -6,58 6,58 10,50 L 12,54 C 4,62 -6,62 -12,54 Z', t['dk'])
    if b['collar'] == 'polo':
        out += p(m, 'M -12,48 L -2,48 L -8,62 L -16,56 Z', t['hl'])
    if b['collar'] == 'shirt':
        out += p(m, 'M -12,48 L -2,48 L -8,62 L -16,56 Z', t['hl'])
        out += p(m, f'M -22,60 L -17,58 L -21,{hem-56} L -25,{hem-60} Z', b.get('tie', '#2a3358'))
    if b['collar'] == 'kra':
        out += p(m, 'M -14,48 C -18,58 -22,64 -24,66 L -10,64 C -4,58 2,52 4,48 Z', sk.neck)
        out += st(m, 'M -24,66 C -12,64 -2,56 4,48', '#fbf5ee', 2.6)
    if b['collar'] == 'tank':
        out += p(m, 'M -14,48 C -20,62 -24,72 -25,80 L -12,78 C -4,66 2,54 4,48 Z', sk.neck)
    # near arm
    sleeve = b['sleeve']
    wy = hem + 2 + b.get('armdrop', 0)
    pose = b.get('side_pose', 'down')
    if pose == 'down':
        arm = poly([(-8, 62), (9, 62), (7, wy), (-6, wy)])
        out += p(m, arm, sk.mid) + p(m, poly([(-8, 62), (-3, 62), (-2, wy), (-6, wy)]), sk.hl) + p(m, poly([(4, 62), (9, 62), (7, wy), (3, wy)]), sk.sh)
        out += p(m, f'M -6,{wy} C -9,{wy+12} -7,{wy+26} -1,{wy+29} C 5,{wy+27} 8,{wy+12} 6,{wy} Z', sk.mid)
        out += p(m, f'M 2,{wy} L 6,{wy} C 8,{wy+12} 5,{wy+27} -1,{wy+29} C 3,{wy+22} 4,{wy+10} 2,{wy} Z', sk.sh)
        if sleeve == 'short':
            sl = f'M -13,60 C -10,50 8,48 14,58 L 13,{A+2} L -12,{A+4} Z'
            out += p(m, sl, t['mid']) + p(m, f'M -13,60 C -11,54 -6,52 -2,52 L -4,{A+4} L -12,{A+4} Z', t['hl']) + p(m, f'M 8,54 C 12,56 14,58 14,58 L 13,{A+2} L 7,{A+2} Z', t['sh'])
        elif sleeve in ('long', 'elbow'):
            ey = wy - 2 if sleeve == 'long' else A + 46
            sl = f'M -13,60 C -10,50 8,48 14,58 L 9,{ey} L -8,{ey} Z'
            out += p(m, sl, t['mid']) + p(m, f'M -13,60 C -11,54 -6,52 -2,52 L -3,{ey} L -8,{ey} Z', t['hl']) + p(m, f'M 6,54 C 12,56 14,58 14,58 L 9,{ey} L 4,{ey} Z', t['sh'])
            if sleeve == 'long':
                out += p(m, poly([(-9, ey - 6), (10, ey - 6), (10, ey + 1), (-9, ey + 1)]), t['dk'])
    if b.get('side_top'):
        out += b['side_top'](b)
    return out
