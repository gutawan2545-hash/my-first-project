# Heads for every character in three views: 'F' front, 'Q' three-quarter (turned to viewer's right), 'S' side (facing right).
# head(ch, view, expr, look) returns (back, front): back hair goes behind the body, front over it.
from parts import *

PAL = {
    'lin': dict(skin='#f9dcc4', sh='#ebb898', deep='#d49a7a', lt='#fff1e4', neck='#efc8aa', neck2='#d9a688',
                hair='#16121b', hair2='#0d0b11', hairhi='#3d3245', hairhi2='#2a2231',
                lash='#1b1119', iris='#5b3324', iris2='#8b5a3a', white='#fdf7f1', white2='#ecdcd2', lower='#b97c6e', crease='#d5997c',
                brow='#16121b', lip='#c25c6a', lip2='#d97884', lipline='#9a4052', nose='#e0a283', blush='#f08f8a'),
    'tao': dict(skin='#fbdcc2', sh='#eeb795', deep='#d79c7a', lt='#fff2e5', neck='#f0c8a8', neck2='#daa686',
                hair='#2a1c1d', hair2='#1a1113', hairhi='#55393a', hairhi2='#3d292a',
                lash='#2a1617', iris='#6a3a22', iris2='#a06a3c', white='#fdf7f1', white2='#ecdcd2', lower='#c08470', crease='#d59a7c',
                brow='#2a1c1d', lip='#cc6470', lip2='#e2858e', lipline='#a24a58', nose='#e2a383', blush='#f3877f'),
    'emp': dict(skin='#f0cdaa', sh='#dba884', deep='#c08c68', lt='#fbe3c8', neck='#e2b791', neck2='#c69670',
                hair='#121016', hair2='#0a090c', hairhi='#34303c', hairhi2='#24212a',
                lash='#141014', iris='#2e1c16', iris2='#4d3122', white='#f8f1ea', white2='#e2d3c8', lower='#a8705e', crease='#c78f6e',
                brow='#17121a', lip='#b0685f', lip2='#cf8f84', nose='#d09a76', blush='#e48c7e'),
    'eun': dict(skin='#f2d6bd', sh='#ddb193', deep='#c49474', lt='#fdebd8', neck='#e6bf9f', neck2='#cb9c7c',
                hair='#3a3236', hair2='#28222a', hairhi='#5c5258', hairhi2='#463e44',
                lash='#2a2024', iris='#2e1f18', iris2='#4f3628', white='#f8f1ea', white2='#e4d6cc', lower='#b08070', crease='#c99a7e',
                brow='#5a4a48', lip='#b7756c', lip2='#d29a8f', nose='#d29e80', blush='#e8907e'),
}

# ------------------------------------------------------------ face shapes
FACE = {
    'lin': 'M -31,-14 C -31,-45 31,-45 31,-14 L 30,4 C 28,20 13,37 0,40.5 C -13,37 -28,20 -30,4 Z',
    'tao': 'M -31.5,-14 C -31.5,-45 31.5,-45 31.5,-14 L 30.5,5 C 28.5,21 14,36 0,39 C -14,36 -28.5,21 -30.5,5 Z',
    'emp': 'M -32,-16 C -32,-49 32,-49 32,-16 L 31,4 C 30,16 24,26 15,33 L 6,39 C 2,41 -2,41 -6,39 L -15,33 C -24,26 -30,16 -31,4 Z',
    'eun': 'M -34,-14 C -34,-47 34,-47 34,-14 L 34,6 C 33,22 18,36 0,38 C -18,36 -33,22 -34,6 Z',
}
FACEQ = {
    'lin': 'M -34,-14 C -34,-47 26,-50 31,-18 L 31,-4 C 31,4 30,9 28,13 C 24,26 13,35 5,38 C -10,35 -28,23 -31,4 Z',
    'tao': 'M -35,-13 C -35,-46 27,-49 32,-17 L 32,-3 C 32,5 31,10 29,14 C 25,26 14,34 5,37 C -11,35 -29,23 -32,5 Z',
    'emp': 'M -34,-16 C -34,-50 27,-52 31,-20 L 31,-2 C 31,8 29,14 25,22 C 21,30 15,36 9,40 C 4,42 -2,41 -7,38 L -17,31 C -26,24 -31,14 -32,4 Z',
    'eun': 'M -36,-14 C -36,-47 28,-50 33,-18 L 33,-2 C 33,8 32,13 30,17 C 26,28 14,36 4,38 C -13,36 -32,24 -34,6 Z',
}
FACES = {   # profile facing right; back of skull is hidden by hair or hat
    'lin': 'M -30,-20 C -30,-50 10,-54 24,-38 C 30,-30 31,-20 31,-10 L 31.5,-3 C 33,2 35.5,7 37.5,12.5 C 37,14.5 35.5,15.5 33.5,15.8 C 34.2,18 34.8,20 34,22.4 L 32.6,23.8 C 33.4,25.6 33.4,27.8 32,29.6 C 30.8,33 29,36 25.5,37.6 C 20,39.5 14,37 9,33 L -6,22 C -14,16 -20,6 -22,-4 Z',
    'tao': 'M -30,-20 C -30,-50 10,-54 24,-38 C 30,-30 32,-20 32,-10 L 32.4,-3 C 33.6,2 35.4,6.5 37,11.5 C 36.6,13.6 35,14.6 33.4,15 C 34,17.2 34.6,19.4 33.8,21.6 L 32.6,23 C 33.4,25 33.2,27 31.8,28.8 C 30.4,32.4 28,35.4 24,36.8 C 18.5,38.4 13,36 8,32 L -6,22 C -14,16 -20,6 -22,-4 Z',
    'emp': 'M -30,-22 C -30,-52 10,-56 24,-40 C 30,-32 31,-22 31,-12 L 31.4,-5 C 33.4,1 36.4,7 39,13 C 38.4,15 36.6,16 34.4,16.2 C 35,18.4 35.4,20.4 34.6,22.6 L 33.2,24 C 34,26 33.8,28.4 32.4,30 C 32,34 31.6,37 29.6,39.6 C 26,42 20,41.4 14,38 L -6,24 C -14,18 -20,8 -22,-4 Z',
    'eun': 'M -30,-20 C -30,-50 10,-54 25,-38 C 31,-30 33,-20 33,-10 L 33.4,-3 C 34.8,2 36.8,7 38.4,12 C 37.8,14 36,15 34,15.4 C 34.8,17.8 35.4,20 34.4,22.2 L 33,23.6 C 34,25.6 33.6,27.6 32,29.4 C 31,33.6 28,37.4 22,38.6 C 16,39.6 11,37 6,33 L -6,24 C -14,18 -20,8 -22,-4 Z',
}

def _lin_bun(pal, view, look='A'):
    """bun + ornaments sitting on the crown; drawn after the crown hair."""
    h, hi = pal['hair'], pal['hairhi']
    if view == 'S':
        g = P('M -26,-56 C -36,-66 -30,-82 -14,-82 C 0,-82 4,-70 -2,-60 Z', h) + S('M -24,-62 C -24,-74 -14,-78 -6,-76', hi, 2.2)
        cx, cy = -14, -70
    else:
        dx = 6 if view == 'Q' else 0
        g = (P(f'M {dx-21},-58 C {dx-24},-76 {dx-10},-82 {dx},-82 C {dx+10},-82 {dx+24},-76 {dx+21},-58 C {dx+12},-62 {dx-12},-62 {dx-21},-58 Z', h)
             + P(f'M {dx-18},-62 C {dx-18},-74 {dx-8},-79 {dx+2},-79 C {dx-6},-76 {dx-12},-70 {dx-13},-61 Z', hi)
             + S(f'M {dx+4},-79 C {dx+10},-74 {dx+12},-68 {dx+12},-61', pal['hair2'], 1.4))
        cx, cy = dx, -70
    if look == 'A':   # silver pin with pale blue beads and a short tassel
        g += S(f'M {cx-26},{cy+4} L {cx+24},{cy-6}', '#c9ced8', 2.2) + S(f'M {cx-26},{cy+4} L {cx+24},{cy-6}', '#eef1f6', 0.8)
        g += f'<circle cx="{cx+25}" cy="{cy-6.4}" r="3.4" fill="#9cc0d8"/><circle cx="{cx+24}" cy="{cy-7.4}" r="1.2" fill="#e8f3fa"/>'
        g += S(f'M {cx+25},{cy-3} L {cx+26},{cy+16} M {cx+27},{cy-3} L {cx+29.5},{cy+14}', '#b9cfe0', 1)
        g += f'<circle cx="{cx+26}" cy="{cy+17}" r="1.6" fill="#9cc0d8"/><circle cx="{cx+29.6}" cy="{cy+15}" r="1.4" fill="#c7dbe8"/>'
        g += P(f'M {cx-12},{cy+9} C {cx-17},{cy+4} {cx-15},{cy-2} {cx-9},{cy+1} C {cx-6},{cy-4} {cx},{cy-1} {cx-3},{cy+5} Z', '#dfe7ee') + f'<circle cx="{cx-8}" cy="{cy+4}" r="1.6" fill="#9cc0d8"/>'
    elif look == 'B':  # plain wooden pin and a cloth tie
        g += S(f'M {cx-24},{cy+8} L {cx+22},{cy-8}', '#8a6142', 3) + S(f'M {cx-24},{cy+8} L {cx+22},{cy-8}', '#b0825c', 1)
        g += P(f'M {cx-20},{cy+10} C {cx-8},{cy+6} {cx+8},{cy+6} {cx+20},{cy+10} L {cx+19},{cy+14} C {cx+8},{cy+11} {cx-8},{cy+11} {cx-19},{cy+14} Z', '#9b8670')
    else:  # C: jade comb, pearls and a jade flower
        g += P(f'M {cx-20},{cy+8} C {cx-12},{cy-6} {cx+12},{cy-6} {cx+20},{cy+8} L {cx+16},{cy+9} C {cx+8},{cy} {cx-8},{cy} {cx-16},{cy+9} Z', '#6fae92')
        g += P(f'M {cx-16},{cy+4} C {cx-8},{cy-4} {cx+2},{cy-5} {cx+8},{cy-3} C {cx},{cy-2} {cx-8},{cy+1} {cx-13},{cy+6} Z', '#a9d6bf')
        for i, (px, py) in enumerate([(-14, 4), (-7, -1), (0, -2.6), (7, -1), (14, 4)]):
            g += f'<circle cx="{cx+px}" cy="{cy+py}" r="1.5" fill="#f6f1e6"/>'
        fx, fy = cx + 18, cy + 8
        for a in range(5):
            g += f'<ellipse cx="{fx}" cy="{fy-4}" rx="2.6" ry="4.2" fill="{"#cfe9da" if a%2 else "#b2dac4"}" transform="rotate({a*72} {fx} {fy})"/>'
        g += f'<circle cx="{fx}" cy="{fy}" r="2" fill="#e9d9a8"/>'
        g += S(f'M {fx+2},{fy+3} L {fx+4},{fy+24} M {fx+4},{fy+2} L {fx+8},{fy+20}', '#9cc8b2', 1)
        g += f'<circle cx="{fx+4}" cy="{fy+25}" r="1.7" fill="#7dbb9e"/><circle cx="{fx+8}" cy="{fy+21}" r="1.5" fill="#f6f1e6"/>'
    return g

def hair_lin(pal, view, look='A'):
    h, h2, hi, hi2 = pal['hair'], pal['hair2'], pal['hairhi'], pal['hairhi2']
    long_ = 190 if look != 'B' else 0
    back = front = ''
    if view == 'F':
        if look != 'B':
            back = (P(f'M -41,-6 C -43,-48 -22,-66 0,-66 C 22,-66 43,-48 41,-6 L 46,{long_-20} C 44,{long_-6} 36,{long_+2} 26,{long_-2} L 14,{long_+4} L 2,{long_-2} L -12,{long_+4} L -26,{long_-2} C -36,{long_+2} -44,{long_-6} -46,{long_-20} Z', h)
                    + P(f'M 30,40 C 38,80 42,{long_-40} 40,{long_-6} L 46,{long_-20} L 41,-6 C 42,10 38,26 30,40 Z', h2))
        else:
            back = P('M -40,-6 C -42,-48 -22,-66 0,-66 C 22,-66 42,-48 40,-6 L 36,14 L -36,14 Z', h)
        front = P('M -41,-6 C -43,-49 -22,-67 0,-67 C 22,-67 43,-49 41,-6 L 33,-4 C 32,-20 26,-33 10,-39 '
                  'C 2,-31 -10,-24 -21,-20 C -27,-17 -31,-11 -33,-2 Z', h)
        front += P('M -35,-36 C -27,-54 -13,-61 -2,-62 C -13,-57 -23,-48 -29,-31 Z', hi)
        front += S('M -26,-22 C -18,-28 -6,-33 6,-38', hi2, 1.4) + S('M 14,-38 C 22,-34 28,-24 30,-12', h2, 1.4)
        # loose tendril on the right of the face
        front += P('M 10,-39 C 22,-31 29,-18 31,-3 C 32,8 30,17 26,24 C 27,12 25,-4 17,-26 C 15,-31 12,-35 10,-39 Z', h)
        if look != 'B':
            front += P('M -41,-8 L -31,-8 C -32,22 -31,54 -29,92 C -28,108 -31,120 -36,128 C -40,116 -44,102 -44,88 C -45,52 -43,22 -41,-8 Z', h)
            front += S('M -37,4 C -38,40 -38,72 -39,104', hi2, 1.3) + S('M -34,20 C -34,50 -33,80 -33,108', h2, 1)
            front += P('M 41,-8 L 31,-8 C 32,22 31,54 29,92 C 28,108 31,120 36,128 C 40,116 44,102 44,88 C 45,52 43,22 41,-8 Z', h)
            front += S('M 37,6 C 38,40 38,72 39,104', h2, 1.3)
        else:
            # short wisps by the ears, the rest swept up into the bun; one loose lock falls by the left cheek
            front += P('M -30,-10 C -36,4 -36,18 -32,30 C -30,20 -28,8 -26,-4 Z', h)
            front += P('M -40,-8 L -32,-8 C -33,6 -33,16 -31,26 C -35,22 -39,12 -40,-8 Z', h)
            front += P('M 40,-8 L 32,-8 C 33,6 33,16 31,26 C 35,22 39,12 40,-8 Z', h)
        front += _lin_bun(pal, 'F', look)
    elif view == 'Q':
        if look != 'B':
            back = (P(f'M -45,-6 C -47,-50 -22,-68 2,-68 C 26,-68 42,-50 38,-8 L 40,{long_-20} C 36,{long_-4} 26,{long_} 16,{long_-4} L 4,{long_+2} L -10,{long_-4} C -24,{long_+2} -42,{long_-4} -48,{long_-22} Z', h)
                    + P(f'M -36,30 C -44,80 -48,{long_-40} -46,{long_-10} L -48,{long_-22} L -45,-6 C -46,8 -42,20 -36,30 Z', h2))
        else:
            back = P('M -44,-6 C -46,-50 -22,-68 2,-68 C 26,-68 42,-50 38,-8 L 30,12 L -40,14 Z', h)
        front = P('M -45,-6 C -47,-50 -22,-69 2,-69 C 26,-69 41,-50 37,-8 L 31,-6 C 30,-20 26,-32 16,-39 '
                  'C 8,-31 -4,-24 -16,-20 C -24,-17 -30,-11 -33,-2 L -33,8 C -38,4 -42,0 -45,-6 Z', h)
        front += P('M -38,-36 C -29,-55 -13,-62 0,-63 C -12,-58 -24,-48 -31,-30 Z', hi)
        front += S('M -22,-22 C -12,-28 0,-33 12,-38', hi2, 1.4)
        front += P('M 16,-39 C 25,-31 30,-18 31,-4 C 31,6 30,14 27,20 C 27,10 26,-6 21,-24 C 19,-30 18,-35 16,-39 Z', h)
        # the ear on the near side, tucked under hair
        if look != 'B':
            front += P('M -45,-8 L -33,-6 C -34,24 -33,56 -31,94 C -30,110 -33,122 -38,130 C -42,118 -47,104 -47,90 C -48,54 -47,24 -45,-8 Z', h)
            front += S('M -40,4 C -41,40 -41,72 -42,104', hi2, 1.3)
        else:
            front += P('M -44,-8 L -34,-6 C -35,6 -35,16 -33,26 C -38,22 -43,12 -44,-8 Z', h)
        front += _lin_bun(pal, 'Q', look)
    else:  # side, facing right
        if look != 'B':
            back = (P(f'M -36,-30 C -38,-60 0,-70 18,-56 C 8,-40 -6,-20 -10,10 L -14,{long_-30} C -20,{long_-10} -30,{long_} -40,{long_-6} C -46,{long_-30} -46,80 -42,30 C -40,0 -40,-16 -36,-30 Z', h)
                    + P(f'M -30,40 C -36,90 -38,{long_-40} -34,{long_-4} L -40,{long_-6} C -46,{long_-30} -46,80 -42,30 Z', h2))
        front = P('M -34,-24 C -36,-60 4,-69 24,-51 C 31,-44 33,-35 32,-25 C 25,-29 17,-29 11,-25 '
                  'C 5,-21 1,-13 -1,-3 C -3,8 -6,18 -11,27 L -21,25 C -29,14 -34,-4 -34,-24 Z', h)
        front += P('M -26,-42 C -16,-57 4,-61 16,-57 C 2,-55 -10,-49 -18,-37 Z', hi)
        front += P('M 22,-52 C 31,-43 34,-30 31,-17 C 29,-25 25,-32 17,-37 Z', h)
        front += S('M 6,-24 C 0,-14 -3,-2 -6,12', hi2, 1.3) + S('M -14,-30 C -20,-14 -20,4 -16,20', h2, 1.2)
        if look == 'B':
            front += P('M -34,-24 C -38,-10 -34,2 -28,10 C -24,0 -24,-12 -26,-24 Z', h)
        front += _lin_bun(pal, 'S', look)
    return back, front

# ------------------------------------------------------------ face assembly
def face(ch, view, ex, pal, kind):
    sk, sh, deep, lt = pal['skin'], pal['sh'], pal['deep'], pal['lt']
    o = []
    if view == 'F':
        fp = FACE[ch]
        cid, cdef = clip(fp); o.append(cdef)
        if ch in ('emp', 'eun'):
            o.append(P('M -30,-8 C -38,-11 -40,2 -37,9 C -35,14 -31,14 -29,10 Z', sk) + S('M -33,-3 C -35,1 -35,5 -33,8', deep, 1))
            o.append(P('M 30,-8 C 38,-11 40,2 37,9 C 35,14 31,14 29,10 Z', sh) + S('M 33,-3 C 35,1 35,5 33,8', deep, 1))
        o.append(P(fp, sk))
        sh_ = (P('M 16,-34 C 30,-28 34,-14 32,4 C 30,22 15,36 0,39 C 11,31 19,20 20,4 C 21,-10 19,-22 16,-34 Z', sh)
               + P('M 25,-24 L 34,-24 L 34,10 C 32,6 30,0 27,-8 Z', deep)
               + P('M -34,-24 L -23,-24 L -26,-8 L -34,-6 Z', '#f3cdb0' if ch != 'emp' else '#e8c0a0', 'opacity=".7"')
               + P('M -33,-12 C -33,-30 -28,-38 -22,-41 C -28,-32 -29,-20 -29,-10 L -28,6 C -27,18 -21,28 -15,34 C -23,30 -29,20 -31,6 Z', lt)
               + P('M 2,4 L 6,15 L 1,16.5 Z', pal['nose']))
        if ch == 'emp':
            sh_ += P('M 10,22 C 14,26 16,30 15,33 L 6,39 C 9,34 10,28 10,22 Z', deep, 'opacity=".55"')
        o.append(f'<g clip-path="url(#{cid})">{sh_}</g>')
        if ch == 'eun':   # soft jowls and smile lines
            o.append(S('M -24,18 C -23,25 -19,30 -13,33', pal['sh'], 1.2, 'opacity=".7"') + S('M 24,18 C 23,25 19,30 13,33', pal['deep'], 1.2, 'opacity=".7"'))
            o.append(S('M -9,14 C -11,18 -11,21 -9,24', pal['sh'], 1.1) + S('M 9,14 C 11,18 11,21 9,24', pal['deep'], 1.1))
        bl = ex.get('blush', 0.5)
        o.append(blush(-19, 12, 7, 3.6, bl, pal['blush']) + blush(19, 12, 7, 3.6, bl * 0.9, pal['blush']))
        ex1 = ex['eye']; ex2 = ex.get('eyeR', ex1)
        ex_ = 13.2 if kind in ('lin', 'tao') else 13.5
        o.append(G(eye(kind, pal, mirror=False, **ex1), f'translate({-ex_},0)'))
        o.append(G(eye(kind, pal, mirror=True, **ex2), f'translate({ex_},0)'))
        b = ex['br']
        o.append(G(brow(kind, pal, b[0], b[1], mirror=False), 'translate(-10,0)'))
        o.append(G(brow(kind, pal, b[2], b[3], mirror=True), 'translate(10,0)'))
        o.append(mouth(kind, pal, ex['mo'], 0, 23 if ch != 'emp' else 25, 0.86 if kind in ('lin', 'tao') and ex['mo'] not in ('lips', 'lipsmile') else 1))
    elif view == 'Q':
        fp = FACEQ[ch]
        cid, cdef = clip(fp); o.append(cdef)
        if ch in ('emp', 'eun'):
            o.append(P('M -32,-8 C -40,-11 -42,2 -39,9 C -37,14 -33,14 -31,10 Z', sk) + S('M -35,-3 C -37,1 -37,5 -35,8', deep, 1))
        o.append(P(fp, sk))
        sh_ = (P('M 22,-36 C 32,-26 33,-12 31,2 C 29,20 16,34 5,39 C 14,30 20,18 22,4 C 23,-10 24,-24 22,-36 Z', sh)
               + P('M 27,-22 L 34,-22 L 34,8 C 32,4 30,-2 28,-10 Z', deep)
               + P('M -35,-12 C -35,-30 -30,-38 -24,-41 C -30,-32 -31,-20 -31,-10 L -30,6 C -29,18 -23,28 -17,34 C -25,30 -31,20 -33,6 Z', lt)
               + P('M 10,2 L 16.5,14 L 10.5,15.8 Z', pal['nose']))
        o.append(f'<g clip-path="url(#{cid})">{sh_}</g>')
        # nose tip pokes past the far cheek a touch
        o.append(P('M 13,6 L 17,14.4 L 13.6,15.6 Z', sk))
        if ch == 'eun':
            o.append(S('M -24,16 C -24,24 -20,30 -14,33', pal['sh'], 1.4))
        bl = ex.get('blush', 0.5)
        o.append(blush(-17, 12, 7.4, 3.6, bl, pal['blush']) + blush(22, 12, 4.2, 3.2, bl * 0.9, pal['blush']))
        ex1 = ex['eye']; ex2 = ex.get('eyeR', ex1)
        o.append(G(eye(kind, pal, mirror=False, **ex1), 'translate(-9,0)'))
        o.append(G(eye(kind, pal, mirror=True, **ex2), 'translate(19.5,0) scale(0.72,1)'))
        b = ex['br']
        o.append(G(brow(kind, pal, b[0], b[1], mirror=False), 'translate(-6,0)'))
        o.append(G(brow(kind, pal, b[2], b[3], mirror=True), 'translate(17,0) scale(0.7,1)'))
        o.append(mouth(kind, pal, ex['mo'], 8, 23 if ch != 'emp' else 25, 0.88))
    else:
        fp = FACES[ch]
        cid, cdef = clip(fp); o.append(cdef)
        o.append(P(fp, sk))
        sh_ = (P('M -26,-10 C -22,8 -12,20 4,30 L 12,36 L -30,40 Z', sh)
               + P('M 30,-12 C 34,-2 36,6 37.5,12.5 L 33,15 C 32,6 31,-2 28,-10 Z', lt, 'opacity=".55"')
               + P('M 6,32 C 14,37 22,39 28,37 L 22,42 L 4,40 Z', deep, 'opacity=".6"'))
        o.append(f'<g clip-path="url(#{cid})">{sh_}</g>')
        bl = ex.get('blush', 0.5)
        o.append(blush(18, 13, 6.5, 3.4, bl, pal['blush']))
        # ear (covered by hair for the women)
        o.append(P('M -4,-4 C -10,-6 -12,4 -9,10 C -7,14 -3,14 -2,10 Z', sh) + S('M -6,0 C -8,4 -7,8 -5,9', deep, 1))
        ex1 = ex['eye']
        e1 = dict(ex1); e1['look'] = (2.6, ex1.get('look', (0, 0))[1])
        o.append(G(eye(kind, pal, mirror=True, **e1), 'translate(25.5,-0.5) scale(0.5,1)'))
        b = ex['br']
        o.append(G(brow(kind, pal, b[2], b[3], mirror=True), 'translate(20,0) scale(0.55,1)'))
        o.append(G(mouth(kind, pal, ex['mo'], 0, 0, 0.62), f'translate(30.5,{23 if ch != "emp" else 25}) scale(0.55,1)'))
    if ex.get('sweat'):
        o.append(sweat(34 if view != 'S' else -24, -24, 1.0))
    return ''.join(o)

def neck(pal, view, w=8, top=20, bot=58):
    if view == 'S':
        return P(f'M -4,{top} L 14,{top+6} L 16,{bot} L -6,{bot} Z', pal['neck']) + P(f'M 8,{top+8} L 16,{top+10} L 16,{bot} L 9,{bot} Z', pal['neck2'], 'opacity=".7"')
    dx = 3 if view == 'Q' else 0
    return (P(f'M {dx-w},{top} L {dx+w},{top} L {dx+w},{bot} L {dx-w},{bot} Z', pal['neck'])
            + P(f'M {dx-w},{top+6} L {dx+w},{top+6} L {dx+w},{top+25} Q {dx},{top+20} {dx-w},{top+28} Z', pal['neck2']))

def head(ch, view='F', expr='neutral', look='A', exo=None):
    pal = PAL[ch]
    ex = dict(EXPR[expr]); ex.update(exo or {})
    if ch == 'lin':
        back, fh = hair_lin(pal, view, look)
        kind = 'lin'
    else:
        import heads2
        back, fh = heads2.HAIR[ch](pal, view, look)
        kind = ch
    nk = neck(pal, view, 8 if ch in ('lin', 'tao') else 10)
    fc = face(ch, view, ex, pal, kind)
    return back, nk + fc + fh
