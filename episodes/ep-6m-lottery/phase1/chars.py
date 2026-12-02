"""Cast for "ภารกิจตามหาเจ้าของเงิน 6 ล้าน". James's head parts are copied from characters/james.html."""
from rig import *
from body import body_front, body_side, torso_d, _cols


class Char:
    w, chin, jaw = 32, 40, 0.0
    eye = {}
    bt, by, barch, barch_off = 3.0, -10.5, 0.0, 0.0
    browc = '#17151d'
    lip = '#a05a50'
    my = 23
    nw = 9
    ears = True
    base = dict(brow='neutral', eye='open', look=(0, 0), mouth='smile', ex=())
    nose = 1.0

    # ---- hooks each character overrides
    def hair_back(self, m): return ''
    def hair_front(self, m, e): return ''
    def face_extra(self, m, e): return ''
    def after_mouth(self, m, e): return ''
    def side_hair_back(self): return ''
    def side_hair_front(self): return ''
    def side_extra(self): return ''

    # ---- generic head
    def head(self, m=FRONT, e=None):
        e = {**Char.base, **self.base, **(e or {})}
        sk = self.sk
        o = self.hair_back(m)
        o += p(m, f'M {-self.nw},20 L {self.nw},20 L {self.nw},58 L {-self.nw},58 Z', sk.neck)
        o += p(m, f'M {-self.nw},26 L {self.nw},26 L {self.nw},46 Q 0,41 {-self.nw},49 Z', sk.neckSh)
        if self.ears:
            if not m.q:
                o += ear(m, self, -1)
            o += ear(m, self, 1)
        fd = face_d(self.w, self.chin, self.jaw)
        o += p(m, fd, sk.mid)
        o += clip(m, fd, face_shading(m, self))
        o += el(m, -18, 12, 6.2, 3.3, sk.blush, ' opacity=".42"') + el(m, 18, 12, 6.2, 3.3, sk.blush, ' opacity=".42"')
        o += self.face_extra(m, e)
        bl, br = e['brow'] if isinstance(e['brow'], tuple) else (e['brow'], e['brow'])
        o += self.brows(m, bl, br)
        ek = e['eye']
        ekl, ekr = ek if isinstance(ek, tuple) else (ek, ek)
        o += eye(m, self, -1, ekl, e['look']) + eye(m, self, 1, ekr, e['look'])
        o += self.glasses(m)
        o += self.mouth(m, e['mouth'])
        o += self.after_mouth(m, e)
        o += extras(m, self, e['ex'])
        o += self.hair_front(m, e)
        return o

    def brows(self, m, bl, br):
        return brow(m, self, -1, bl) + brow(m, self, 1, br)

    def glasses(self, m): return ''

    def mouth(self, m, k): return mouth(m, self, k)

    # ---- generic 90-degree side head, facing viewer-left
    def profile_d(self):
        n, ch = self.nose, self.chin
        return (f'M 22,-36 C 8,-48 -18,-46 -27,-30 C -31,-22 -31,-14 -30,-9 C -30,-6 -31,-4 -32,-2 '
                f'L {f(-35 - 3*n)},9 C {f(-35 - 3*n)},12 -33,13 -31,13 C -30,15 -30,17 -31,19 C -32,21 -31,23 -30,24 '
                f'C -31,26 -31,28 -29,29 C -28,31 -28,32 -28,33 C -29,{f(ch-3)} -26,{f(ch)} -21,{f(ch)} '
                f'C -12,{f(ch+1)} 2,{f(ch-2)} 10,28 L 16,16 C 28,12 33,-4 31,-16 C 30,-26 27,-32 22,-36 Z')

    def side_head(self):
        sk = self.sk
        m = FRONT
        o = self.side_hair_back()
        o += p(m, 'M -15,30 L -17,58 L 13,58 L 11,22 Z', sk.neck)
        o += p(m, 'M 2,26 L 11,22 L 13,58 L 5,58 Z', sk.neckSh)
        o += p(m, 'M -15,34 L 4,30 L 6,40 L -16,44 Z', sk.neckSh)
        pd = self.profile_d()
        o += p(m, pd, sk.mid)
        inner = p(m, f'M -4,{self.chin+2} C 4,36 8,32 10,28 L 16,16 C 24,13 30,4 31,-6 L 20,0 C 16,16 6,30 -4,{self.chin+2} Z', sk.sh)
        inner += p(m, 'M -27,-31 C -31,-22 -31,-14 -30,-9 L -26.5,-10 C -27.5,-16 -27.5,-24 -24.5,-32 Z', sk.hl)
        inner += p(m, f'M {f(-36 - 3*self.nose)},9 C -36,12.5 -33,13 -31,13 L -31,10.5 Z', sk.sh)
        inner += p(m, 'M -2,-28 C 8,-24 14,-14 14,-4 L 6,-8 C 6,-16 2,-22 -2,-28 Z', sk.sh)
        o += clip(m, pd, inner)
        o += el(m, -32, 10.8, 1.6, 0.9, sk.deep)
        o += el(m, -19, 12, 5, 3, sk.blush, ' opacity=".45"')
        o += p(m, 'M 2,-9 C 12,-13 15,6 6,11 C 3,6 3,-3 2,-9 Z', sk.sh) + p(m, 'M 5,-5 C 10,-6 11,3 7,5 Z', sk.deep)
        g = dict(iris='#2a1d1a', lid='#17151d', lash=False)
        g.update(self.eye)
        wh = 'M -27,-3 C -25,-6.2 -20,-6.2 -16.5,-3.4 C -20,-0.6 -25,-0.6 -27,-3 Z'
        o += p(m, wh, '#fbf6f0') + clip(m, wh, ci(m, -24.3, -2.8, 2.7, g['iris']) + ci(m, -25, -3.6, 0.8, '#fff'))
        o += p(m, 'M -27.8,-3.2 C -25,-7.2 -20,-7 -16,-3.6 L -16.6,-2.6 C -20,-5.4 -24.5,-5.6 -27,-2.4 Z', g['lid'])
        if g['lash']:
            o += p(m, 'M -27.2,-3 L -31,-6 L -29,-2.4 Z', g['lid'])
        o += st(m, 'M -25.5,0.2 C -22,1.4 -19,1 -17.5,-0.4', sk.sh, 0.8)
        t = self.bt
        o += p(m, f'M -30,{f(self.by - 1)} Q -23,{f(self.by - 3 - self.barch)} -15,{f(self.by - 1.5)} L -15.5,{f(self.by + t*0.5 - 1.5)} Q -23,{f(self.by - 2 - self.barch + t)} -29.5,{f(self.by + t - 1)} Z', self.browc)
        o += st(m, f'M -30.6,{f(self.my + 2.8)} L -26,{f(self.my + 2.4)}', self.lip, 1.7)
        o += self.side_extra()
        o += self.side_hair_front()
        return o


# ====================================================================== JAMES

class James(Char):
    key, name = 'james', 'เจมส์'
    sk = Sk('#fff5ee', '#fbe7d8', '#f4d4c0', '#efc7b0', '#d29d86', '#f4d4c0', '#ddb19c', '#e6b29c', '#e99a86')
    ears = False
    lip = '#a05a50'
    base = dict(brow='james', eye='open', look=(0, 0), mouth='jsmirk', ex=())
    exprs = [
        ('ปกติ', {}),
        ('ตกใจ', dict(brow='up', eye='wide', mouth='O')),
        ('ดีใจ', dict(brow='raise', eye='happy', mouth='grin')),
        ('ลังเล', dict(brow=('worry', 'neutral'), look=(-3, 0.4), mouth='wavy')),
        ('สงสัย', dict(brow=('angry', 'raise'), eye=('squint', 'open'), look=(2.4, 0), mouth='hmm')),
        ('เหนื่อยใจ', dict(brow='flat', eye='half', mouth='flat', ex=('bags',))),
        ('ยิ้มแห้ง', dict(brow='worry', eye='open', mouth='dry', ex=('sweat',))),
        ('สิ้นหวัง', dict(brow='sad', eye='blank', mouth='frown', ex=('gloom', 'bags'))),
    ]
    b = dict(n=12, S=47, Ss=57, A=116, C=40, belly=0, hem=234, W=42, hip=44, crotch=292, ankle=462,
             sleeve='short', top=('#3e4d8e', '#2b3768', '#1c2448', '#1a2147'), collar='crew',
             bottom='pants', bottomc=('#7a7e8c', '#626673', '#4a4d58', '#3a3d48'),
             feet='sneakers', feetc=('#f2f2f4', '#dcdde3', '#b9bbc6', '#6b7086'), sole='#ffffff', soleSh='#cfd1da',
             pose=('down', 'down'))

    def brows(self, m, bl, br):
        if bl == 'james':
            return (p(m, 'M -22,-12.5 L -7,-12 L -7,-9.2 L -21,-9.4 Z', '#17151d') +
                    p(m, 'M 22,-14.6 C 17,-16 11,-14.6 7,-12.6 L 7,-9.8 C 11,-11.6 17,-12.6 21,-11.4 Z', '#17151d'))
        return brow(m, self, -1, bl) + brow(m, self, 1, br)

    def mouth(self, m, k):
        if k == 'jsmirk':
            return (st(m, 'M -6,24.4 Q 1,25.6 7.5,21.4', '#a05a50', 1.8) + st(m, 'M 7.5,21.4 L 9,20.4', '#d29d86', 1.2) +
                    st(m, 'M -3.5,27.4 Q 0,28.8 3.5,27.4', '#efc7b0', 1.4))
        return mouth(m, self, k)

    def glasses(self, m):
        o = ''
        for cx in (-13, 13):
            o += el(m, cx, -2, 9.2, 9.2, '#ffffff', ' fill-opacity=".06" stroke="#c4c8d4" stroke-width="1.1"')
        o += st(m, 'M -3.8,-3.6 Q 0,-6.2 3.8,-3.6', '#c4c8d4', 1.1)
        if not m.q:
            o += st(m, 'M -22.2,-3.2 L -31,-4.5', '#c4c8d4', 1.1)
        o += st(m, 'M 22.2,-3.2 L 31,-4.5', '#c4c8d4', 1.1)
        o += st(m, 'M -21.4,-6.4 Q -19,-10.4 -14,-11.1', '#eef0f6', 1.1)
        o += st(m, 'M -8,-8.5 L -6,-6.3', '#ffffff', 1.1, ' stroke-opacity=".55"')
        return o

    def hair_back(self, m):
        o = ''
        if m.q:
            o += p(FRONT, 'M 8,-60 C 30,-56 42,-34 38,-4 L 28,6 L 22,-30 Z', '#16151c')
        return o

    def hair_front(self, m, e):
        H = '#16151c'
        o = p(m, 'M -35,-6 C -40,-32 -34,-52 -22,-59 C -14,-64 -7,-66 -2,-65 L 3,-70 L 6,-64 L 12,-67 L 12,-62 C 26,-58 41,-44 35,-6 L 32,-17 L 27,-11 L 24,-24 L 17,-13 L 12,-26 L 5,-11 L -1,-25 L -7,-12 L -13,-24 L -19,-12 L -24,-22 L -30,-13 Z', H)
        o += p(m, 'M -28,-44 C -21,-54 -9,-59 2,-58 C -8,-53 -17,-46 -23,-36 Z', '#3b3a52')
        o += p(m, 'M -1,-25 L 3,-44 L 5,-11 Z', '#2b2a3c') + p(m, 'M -19,-12 L -15,-36 L -13,-24 Z', '#2b2a3c')
        o += p(m, 'M 26,-50 L 40,-58 L 34,-44 Z', H) + p(m, 'M -30,-46 L -42,-50 L -34,-38 Z', H) + p(m, 'M 4,-12 L 9,-4 L 8,-13 Z', H)
        # headphones
        if not m.q:
            o += st(m, 'M -38,-4 C -43,-64 43,-64 38,-4', '#1b1929', 7)
            o += st(m, 'M -40.5,-12 C -43,-40 -24,-52 -4,-52.6', '#4a4670', 2)
            o += p(m, 'M -45,-8 C -45,-12 -43,-14 -39,-14 L -34,-14 C -31,-14 -30,-12 -30,-8 L -30,14 C -30,18 -31,20 -34,20 L -39,20 C -43,20 -45,18 -45,14 Z', '#2e2c46')
            o += p(m, 'M -45,-8 C -45,-12 -43,-14 -40,-14 L -39,-14 L -39,20 C -43,20 -45,18 -45,14 Z', '#56527e')
        else:
            o += st(m, 'M -20,-50 C 0,-62 30,-56 38,-4', '#1b1929', 7)
            o += st(m, 'M -18,-52.6 C -4,-58 10,-58 20,-54', '#4a4670', 2)
        o += p(m, 'M 30,-8 C 30,-12 32,-14 36,-14 L 41,-14 C 44,-14 45,-12 45,-8 L 45,14 C 45,18 44,20 41,20 L 36,20 C 32,20 30,18 30,14 Z', '#1a1828')
        o += ci(m, 37.5, 12, 1.8, '#b18cff')
        return o

    # side
    def side_hair_back(self):
        return p(FRONT, 'M 4,-58 C 26,-56 36,-40 34,-16 C 34,-4 32,6 26,14 L 14,10 L 8,-20 Z', '#16151c')

    def side_hair_front(self):
        H = '#16151c'
        o = p(FRONT, 'M -32,-16 L -38,-29 L -30,-31 C -28,-48 -12,-60 6,-60 L 11,-67 L 13,-59 C 28,-55 36,-42 34,-20 C 34,-8 31,2 26,12 L 22,4 L 16,8 L 13,-12 L 2,-14 L -1,-26 L -8,-16 L -13,-27 L -20,-14 L -24,-25 Z', H)
        o += p(FRONT, 'M -24,-44 C -16,-54 -2,-58 8,-56 C -2,-52 -12,-46 -18,-38 Z', '#3b3a52')
        o += p(FRONT, 'M 24,-50 L 40,-56 L 33,-40 Z', H) + p(FRONT, 'M 6,-14 L 2,-34 L 12,-12 Z', '#2b2a3c')
        # glasses, side
        o += st(FRONT, 'M -30.5,-11 C -33,-6 -33,3 -30.5,7', '#c4c8d4', 1.2) + st(FRONT, 'M -30,-6 L 4,-5', '#c4c8d4', 1.1)
        o += p(FRONT, 'M -31.5,-10 C -34,-5 -34,2 -31.5,6 L -30,6 C -32,2 -32,-5 -30,-10 Z', '#ffffff', ' fill-opacity=".25"')
        # headphones
        o += st(FRONT, 'M 8,-12 C 6,-40 4,-58 0,-64', '#1b1929', 7)
        o += st(FRONT, 'M 5.5,-20 C 4,-42 2,-56 -1,-61', '#4a4670', 2)
        o += p(FRONT, 'M 0,-8 C 0,-13 2,-15 7,-15 L 10,-15 C 15,-15 17,-13 17,-8 L 17,14 C 17,19 15,21 10,21 L 7,21 C 2,21 0,19 0,14 Z', '#2e2c46')
        o += p(FRONT, 'M 0,-8 C 0,-13 2,-15 6,-15 L 6,21 C 2,21 0,19 0,14 Z', '#56527e')
        return o

    def props(self, m, b):
        # market bag in his left hand (viewer right)
        hx, wy = b['C'] + 8.5, b['hem'] + 2
        o = st(m, f'M {hx-14},{wy+46} C {hx-14},{wy+20} {hx-4},{wy+8} {hx},{wy+14} M {hx+12},{wy+46} C {hx+14},{wy+20} {hx+4},{wy+8} {hx},{wy+14}', '#e6e9ef', 2.6, ' opacity=".95"')
        o += p(m, f'M {hx-10},{wy+40} L {hx-4},{wy+30} L {hx-2},{wy+44} Z', '#5f9a52') + p(m, f'M {hx-6},{wy+42} L {hx+2},{wy+26} L {hx+4},{wy+44} Z', '#79b465') + p(m, f'M {hx+2},{wy+44} L {hx+10},{wy+32} L {hx+9},{wy+46} Z', '#4f8644')
        o += ci(m, hx + 8, wy + 50, 7, '#d8693d') + ci(m, hx + 6, wy + 48, 2.2, '#ef9467')
        bag = f'M {hx-20},{wy+44} L {hx+18},{wy+44} C {hx+22},{wy+64} {hx+22},{wy+84} {hx+16},{wy+100} L {hx-18},{wy+100} C {hx-24},{wy+84} {hx-24},{wy+64} {hx-20},{wy+44} Z'
        o += p(m, bag, '#eef1f6', ' opacity=".82"')
        o += clip(m, bag, ci(m, hx - 8, wy + 80, 11, '#c9cfd9', ' opacity=".6"') + ci(m, hx + 9, wy + 84, 9, '#b9c0cc', ' opacity=".55"') +
                  p(m, f'M {hx+8},{wy+44} L {hx+18},{wy+44} C {hx+22},{wy+64} {hx+22},{wy+84} {hx+16},{wy+100} L {hx+6},{wy+100} Z', '#c7cdd8', ' opacity=".7"'))
        o += st(m, f'M {hx-14},{wy+56} Q {hx-8},{wy+62} {hx-12},{wy+72} M {hx+4},{wy+58} Q {hx+10},{wy+66} {hx+6},{wy+80}', '#ffffff', 1, ' opacity=".8"')
        o += p(m, fist_d(hx, wy + 12), self.sk.sh) + p(m, f'M {hx-6},{wy+6} C {hx-2},{wy+4} {hx+3},{wy+5} {hx+5},{wy+8} L {hx-1},{wy+10} Z', self.sk.deep)
        return o

    def chest_mark(self, m, b):
        return (p(m, 'M -26,86 L -14,86 L -14,89 L -11,89 L -11,95 L -29,95 L -29,89 L -26,89 Z', '#7d74e6') +
                p(m, 'M -23,91 L -21,91 L -21,93 L -23,93 Z', '#2b3768') + p(m, 'M -16,91 L -14,91 L -14,93 L -16,93 Z', '#2b3768'))


# ====================================================================== PA JIM

class PaJim(Char):
    key, name = 'pajim', 'ป้าจิ๋ม'
    sk = Sk('#f7d3ae', '#eab98d', '#f0c69c', '#d79e70', '#bd8256', '#e2ad80', '#c48d62', '#cf9468', '#e2786e')
    w, chin, jaw = 35, 42, 0.85
    nw = 11
    eye = dict(ox=20, ix=6, oy=-1.5, iy=-1.2, top=-7.6, bot=2.6, ir=4.3, icy=-1.2, iris='#3a2418', lid='#1d1418',
               crease='#c48d62', lash=True, low='#d19a74')
    bt, by, barch = 2.0, -12, 2.0
    browc = '#3a2420'
    lip = '#b8454a'
    my = 24
    base = dict(brow='neutral', eye='open', look=(0, 0), mouth='smug', ex=())
    exprs = [
        ('มั่นใจ', {}),
        ('ตะโกนเรียก', dict(brow='up', eye='open', mouth='shout')),
        ('ยืนยันหนักแน่น', dict(brow='angry', eye='closed', mouth='flat')),
        ('หัวเราะ', dict(brow='raise', eye='happy', mouth='grin', ex=('blush',))),
        ('ตกใจ', dict(brow='up', eye='wide', mouth='O')),
    ]
    b = dict(n=13, S=54, Ss=63, A=118, C=47, belly=10, hem=222, W=55, hip=56, crotch=276, ankle=420, footx=26,
             sleeve='short', top=('#e98a9b', '#d8697e', '#b04d63', '#8e3a4f'), collar='crew',
             bottom='pants', bottomc=('#5e5670', '#4a4459', '#373244', '#2a2634'),
             feet='boots', feetc=('#f4f6f7', '#dfe5e8', '#b9c3c9', '#8f9aa3'),
             pose=('down', 'hip'), chest=34, back=27, butt=6)

    def hair_back(self, m):
        H, D = '#241a1e', '#1a1216'
        o = p(m, 'M -46,-8 C -52,-46 -26,-66 0,-66 C 26,-66 52,-46 46,-8 L 42,14 L -42,14 Z', D)
        for x, y, r in ((-44, 8, 9), (44, 8, 9), (-47, -8, 9), (47, -8, 9), (-46, -24, 10), (46, -24, 10)):
            o += ci(m, x, y, r, D)
        return o

    def hair_front(self, m, e):
        H, L, D = '#2a1f24', '#4c3a44', '#1a1216'
        o = ''
        curls = [(-38, -26, 10), (-34, -40, 11), (-22, -50, 11), (-8, -55, 11), (8, -55, 11), (22, -50, 11), (34, -40, 11), (38, -26, 10), (40, -12, 8), (-40, -12, 8)]
        for x, y, r in curls:
            o += ci(m, x, y, r, H)
        o += p(m, 'M -38,-16 C -40,-50 40,-50 38,-16 C 30,-28 16,-32 4,-28 C -8,-34 -26,-30 -38,-16 Z', H)
        o += p(m, 'M -30,-22 C -26,-30 -14,-34 -4,-30 C -14,-28 -22,-24 -26,-16 Z', D)
        o += ci(m, -24, -50, 4.5, L) + ci(m, -36, -38, 4, L) + ci(m, -10, -56, 4, L) + ci(m, -38, -24, 3.2, L)
        for x, y in ((10, -52), (24, -46), (34, -36)):
            o += ci(m, x + 2, y + 3, 6, D, ' opacity=".7"')
        # headband with a little knot over her right ear
        o += p(m, 'M -42,-30 C -26,-52 26,-52 42,-30 L 41,-23 C 26,-44 -26,-44 -41,-23 Z', '#c8394a')
        o += p(m, 'M -42,-30 C -38,-36 -32,-41 -26,-44 L -25,-38 C -31,-35 -37,-30 -41,-23 Z', '#e0566a')
        o += p(m, 'M 20,-45 C 30,-42 38,-36 42,-30 L 41,-23 C 36,-30 28,-36 20,-39 Z', '#9e2a3a')
        o += p(m, 'M 36,-34 L 50,-44 L 48,-30 Z', '#b3304a') + p(m, 'M 38,-30 L 50,-22 L 44,-20 Z', '#9e2a3a') + ci(m, 39, -31, 3.6, '#c8394a')
        # gold hoops
        if not m.q:
            o += ci(m, -37, 14, 3.2, 'none', ' stroke="#d9a441" stroke-width="1.6"')
        o += ci(m, 37, 14, 3.2, 'none', ' stroke="#b8862f" stroke-width="1.6"')
        return o

    def face_extra(self, m, e):
        sk = self.sk
        return (st(m, 'M -12,40 Q 0,46 12,40', sk.sh, 1.3) +
                st(m, 'M -10,13 Q -14,19 -12,25', sk.sh, 1.1, ' opacity=".8"') + st(m, 'M 10,13 Q 14,19 12,25', sk.deep, 1.1, ' opacity=".7"'))

    def side_hair_back(self):
        o = p(FRONT, 'M -6,-56 C 22,-62 44,-44 40,-14 C 40,0 36,12 28,16 L 14,10 L 8,-24 Z', '#1a1216')
        for x, y, r in ((36, 6, 9), (40, -10, 9), (38, -28, 10), (28, -46, 11)):
            o += ci(FRONT, x, y, r, '#1a1216')
        return o

    def side_hair_front(self):
        H, L = '#2a1f24', '#4c3a44'
        o = ''
        for x, y, r in ((-28, -30, 10), (-22, -44, 11), (-8, -54, 11), (8, -56, 11), (22, -50, 11), (32, -36, 10), (34, -20, 9), (30, -6, 8)):
            o += ci(FRONT, x, y, r, H)
        o += p(FRONT, 'M -32,-24 C -30,-46 -6,-58 14,-56 C 30,-52 38,-38 36,-16 C 32,-4 26,4 20,8 L 14,-8 C 8,-18 -10,-26 -32,-24 Z', H)
        o += ci(FRONT, -20, -46, 4.5, L) + ci(FRONT, -6, -56, 4, L) + ci(FRONT, -28, -32, 3.4, L)
        o += p(FRONT, 'M -32,-34 C -18,-52 10,-56 26,-48 L 24,-41 C 8,-49 -16,-46 -30,-28 Z', '#c8394a')
        o += p(FRONT, 'M -32,-34 C -26,-42 -18,-48 -10,-51 L -9,-45 C -18,-42 -25,-36 -30,-28 Z', '#e0566a')
        o += ci(FRONT, 7, 13, 3.2, 'none', ' stroke="#d9a441" stroke-width="1.6"')
        o += st(FRONT, 'M -27,38 Q -16,44 -4,42', self.sk.sh, 1.2)
        return o

    def pattern(self, m, b):
        def fl(x, y, r):
            if r < 0.22:
                return el(m, x, y, 3.2, 1.6, '#4f8a5a', ' opacity=".85"')
            return flower(m, x, y, 3.6 + r * 2.2, '#fbe7d4', '#e9a23b', r * 6)
        return scatter(m, 7, (-72, 48, 72, b['hem'] + 4), 46, fl)

    def apron(self, m, b):
        hem, W, crotch = b['hem'], b['W'], b['crotch']
        kn = crotch + 64
        d = poly([(-22, 84), (22, 84), (26, hem - 30), (W + 4, hem - 8), (W + 8, kn), (-(W + 8), kn), (-(W + 4), hem - 8), (-26, hem - 30)])
        o = st(m, 'M -20,86 L -12,52 M 20,86 L 12,52', '#22434e', 3)
        o += p(m, d, '#2f5d6b')
        o += clip(m, d, p(m, poly([(-30, 80), (-14, 80), (-(W - 10), kn), (-(W + 12), kn), (-(W + 8), hem - 8)]), '#3f7686') +
                  p(m, poly([(14, 80), (30, 80), (W + 12, hem - 8), (W + 12, kn), (W - 12, kn)]), '#22434e') +
                  p(m, poly([(-12, hem - 6), (-6, hem - 6), (-14, kn), (-20, kn)]), '#5a93a2', ' opacity=".55"'))
        o += p(m, poly([(-16, hem + 6), (16, hem + 6), (15, hem + 40), (-15, hem + 40)]), '#27505c')
        o += st(m, f'M -16,{hem+6} L 16,{hem+6}', '#3f7686', 1.4)
        o += st(m, f'M {-(W+4)},{hem-8} L {-(W+16)},{hem+10} M {W+4},{hem-8} L {W+14},{hem+12}', '#22434e', 2.4)
        return o

    def side_apron(self, b):
        hem, crotch, ch = b['hem'], b['crotch'], b['chest']
        kn = crotch + 64
        d = poly([(-ch + 2, 84), (-ch - 3, 92), (-ch - 3, b['A'] + 4)] + qpts((-ch - 3, b['A'] + 4), (-(ch + b['belly'] * 1.9 + 1), (b['A'] + hem) / 2 + 14), (-(ch + b['belly'] * 0.7 + 2), hem), 6) +
                 [(-ch - 8, kn), (-ch + 8, kn), (-ch + 4 + b['belly'] * 0.5, hem), (-ch + 6, 96)])
        return (st(FRONT, f'M {-ch+2},86 L -6,52', '#22434e', 3) + p(FRONT, d, '#2f5d6b') +
                p(FRONT, poly([(-ch - 3, 92), (-ch + 1, 92), (-ch - 4, kn), (-ch - 8, kn)]), '#3f7686'))


# ====================================================================== PHI WIN

class Win(Char):
    key, name = 'win', 'พี่วิน'
    sk = Sk('#e2a978', '#cf9163', '#d89c6c', '#b57749', '#985e34', '#c4885a', '#a46c42', '#b27548', '#d0705e')
    w, chin, jaw = 31, 42, 1.0
    nw = 10
    eye = dict(ox=20, ix=6, oy=-2.4, iy=-1.6, top=-6.4, bot=1.4, ir=3.9, icy=-1.6, iris='#24170f', lid='#141015', low='#a96d45')
    bt, by, barch = 3.6, -11, 0.4
    browc = '#141015'
    lip = '#8a4a40'
    base = dict(brow='angry', eye='open', look=(0, 0), mouth='flat', ex=())
    exprs = [
        ('จริงจัง', {}),
        ('เล่าความฝัน', dict(brow='up', eye='open', look=(-1.5, -2.2), mouth='smallO')),
        ('มั่นใจสุด ๆ', dict(brow='raise', eye='squint', mouth='grin')),
        ('ร้อนรน', dict(brow='worry', eye='wide', mouth='talk', ex=('sweat',))),
    ]
    b = dict(n=12, S=50, Ss=58, A=116, C=42, belly=0, hem=230, W=43, hip=45, crotch=288, ankle=454,
             sleeve='long', top=('#596072', '#464c5c', '#343947', '#262a35'), collar='crew',
             bottom='pants', bottomc=('#56658a', '#435273', '#323e5a', '#253047'), jeans=True,
             feet='sneakers', feetc=('#4a4f5e', '#3a3f4c', '#2a2e38', '#e6e3ea'), sole='#e3e0e6', soleSh='#b9b6c2',
             pose=('down', 'down'), chest=28, back=24)

    def face_extra(self, m, e):
        return (p(m, 'M -10,16.4 C -5,14 5,14 10,16.4 L 9,19 C 4,17.4 -4,17.4 -9,19 Z', '#2a1d1a', ' opacity=".75"') +
                p(m, 'M -4.5,31 C -2,33.4 2,33.4 4.5,31 L 3.2,35.6 C 1,37 -1,37 -3.2,35.6 Z', '#2a1d1a', ' opacity=".6"') +
                clip(m, face_d(self.w, self.chin, self.jaw), p(m, 'M -26,14 C -20,30 -8,40 0,42 C 8,40 20,30 26,14 L 30,14 L 30,46 L -30,46 Z', '#5a3a28', ' opacity=".14"')))

    def hair_front(self, m, e):
        o = p(m, 'M -33,-16 L -31,4 L -28,-14 Z', '#141015') + p(m, 'M 33,-16 L 31,4 L 28,-14 Z', '#141015')
        o += p(m, 'M -31,-18 L -22,-22 L -12,-19 L 0,-22 L 12,-19 L 22,-22 L 31,-18 L 31,-15 L -31,-15 Z', '#141015')
        cap = 'M -35,-17 C -37,-53 -20,-63 0,-63 C 20,-63 37,-53 35,-17 C 28,-23 14,-26 0,-26 C -14,-26 -28,-23 -35,-17 Z'
        o += p(m, cap, '#2c3140')
        o += clip(m, cap, p(m, 'M -40,-70 L -18,-70 L -26,-10 L -40,-10 Z', '#40475c') + p(m, 'M 20,-70 L 40,-70 L 40,-10 L 26,-10 Z', '#1e222d') +
                  st(m, 'M 0,-63 L 0,-38 M -18,-59 C -14,-48 -12,-36 -12,-28 M 18,-59 C 14,-48 12,-36 12,-28', '#1c1f29', 1))
        o += ci(m, 0, -62, 2.6, '#40475c')
        o += p(m, 'M -11,-26 C -10,-38 10,-38 11,-26 Z', '#141015')
        o += p(m, 'M -13,-31 L 13,-31 L 13,-27.5 L -13,-27.5 Z', '#8a8f9c') + p(m, 'M 4,-32 L 9,-32 L 9,-26.5 L 4,-26.5 Z', '#b5b9c4')
        o += p(m, 'M -30,-30 L -24,-30 L -24,-25 L -30,-25 Z', '#e8672a')
        if m.q:
            o += p(FRONT, 'M 18,-36 L 46,-32 C 47,-28 45,-25 42,-25 L 20,-28 Z', '#232733') + p(FRONT, 'M 20,-28 L 42,-25 L 44,-27 L 22,-31 Z', '#141720')
        return o

    def side_hair_back(self):
        return p(FRONT, 'M 10,-24 L 32,-24 C 33,-10 30,2 25,10 L 14,8 Z', '#141015')

    def side_hair_front(self):
        o = p(FRONT, 'M 13,-25 L 33,-25 C 34,-10 31,2 26,10 L 17,10 C 15,0 14,-12 13,-25 Z', '#141015') + p(FRONT, 'M -1,-25 L 5,-25 L 3,-13 L 0,-11 Z', '#241a1c')
        cap = 'M -29,-26 C -27,-50 -2,-62 16,-58 C 32,-54 38,-40 35,-24 C 16,-28 -8,-30 -29,-26 Z'
        o += p(FRONT, cap, '#2c3140') + clip(FRONT, cap, p(FRONT, 'M -32,-64 L -12,-64 L -20,-20 L -32,-20 Z', '#40475c') + p(FRONT, 'M 20,-64 L 40,-64 L 40,-20 L 26,-20 Z', '#1e222d'))
        o += p(FRONT, 'M 31,-27 L 54,-23 C 55,-19 53,-17 49,-17 L 31,-21 Z', '#232733') + p(FRONT, 'M 31,-21 L 49,-17 L 50,-19.5 L 32,-24 Z', '#141720')
        o += ci(FRONT, 6, -59, 2.4, '#40475c')
        o += p(FRONT, 'M -33,14 C -30,13 -25,14 -22,16 L -23,18 C -26,16.6 -30,16.4 -33,17 Z', '#2a1d1a', ' opacity=".75"')
        return o

    def vest(self, m, b):
        b2 = dict(b, n=b['n'] + 2, W=b['W'] + 2, C=b['C'] + 1)
        vd = torso_d(b2, 'none')
        o = p(m, vd, '#e8672a')
        o += clip(m, vd, p(m, poly([(-70, 40), (-28, 40), (-30, 300), (-70, 300)]), '#f4874a') + p(m, poly([(24, 40), (70, 40), (70, 300), (28, 300)]), '#c04e1c') +
                  p(m, poly([(-80, b['hem'] - 38), (80, b['hem'] - 38), (80, b['hem'] - 30), (-80, b['hem'] - 30)]), '#d9dce3') +
                  p(m, poly([(-80, b['hem'] - 30), (80, b['hem'] - 30), (80, b['hem'] - 28), (-80, b['hem'] - 28)]), '#9ea3ad'))
        o += p(m, f'M {-b["n"]-2},49 L {b["n"]+2},49 L 0,98 Z', '#464c5c') + st(m, f'M {-b["n"]-2},49 L 0,98 L {b["n"]+2},49', '#c04e1c', 2.4)
        o += p(m, 'M -34,94 L -12,94 L -12,114 L -34,114 Z', '#f1e3b0') + st(m, 'M -34,94 L -12,94 L -12,114 L -34,114 Z', '#b98f4a', 1)
        o += f'<text x="{f(m.x(-23))}" y="110" font-family="Inter, Arial, sans-serif" font-weight="800" font-size="14" text-anchor="middle" fill="#2a2620" textLength="{f(16*m.k(-23))}" lengthAdjust="spacingAndGlyphs">17</text>'
        o += p(m, 'M 14,96 L 30,96 L 30,99 L 14,99 Z', '#f6d0b0') + p(m, 'M 14,102 L 26,102 L 26,104.6 L 14,104.6 Z', '#f6d0b0')
        return o

    def side_vest(self, b):
        from body import torso_side_d
        pts = torso_side_d(b)
        d = poly([(x - (1 if x < 0 else -1), y) for x, y in pts])
        o = p(FRONT, d, '#e8672a') + clip(FRONT, d, p(FRONT, poly([(-40, 40), (-14, 40), (-12, 300), (-40, 300)]), '#f4874a') + p(FRONT, poly([(12, 40), (40, 40), (40, 300), (14, 300)]), '#c04e1c') +
                                         p(FRONT, poly([(-60, b['hem'] - 38), (60, b['hem'] - 38), (60, b['hem'] - 30), (-60, b['hem'] - 30)]), '#d9dce3'))
        return o

    def props(self, m, b):
        # half-face helmet hanging from his right hand (viewer left)
        hx, wy = -(b['C'] + 8.5), b['hem'] + 2
        cy = wy + 50
        o = st(m, f'M {hx-3},{wy+14} L {hx-10},{cy-14} M {hx+3},{wy+14} L {hx+12},{cy-14}', '#2b2f3a', 1.8)
        dome = f'M {hx-24},{cy+4} C {hx-26},{cy-26} {hx+26},{cy-26} {hx+24},{cy+4} L {hx+22},{cy+10} L {hx-22},{cy+10} Z'
        o += p(m, dome, '#e9edf2') + clip(m, dome, p(m, poly([(hx - 30, cy - 30), (hx - 12, cy - 30), (hx - 18, cy + 12), (hx - 30, cy + 12)]), '#ffffff') +
                                           p(m, poly([(hx + 10, cy - 30), (hx + 30, cy - 30), (hx + 30, cy + 12), (hx + 16, cy + 12)]), '#c3cbd6') +
                                           p(m, poly([(hx - 4, cy - 30), (hx + 4, cy - 30), (hx + 4, cy + 12), (hx - 4, cy + 12)]), '#2f5fb0'))
        o += p(m, f'M {hx-23},{cy+6} L {hx+23},{cy+6} L {hx+22},{cy+12} L {hx-22},{cy+12} Z', '#2b2f3a')
        o += p(m, fist_d(hx, wy + 12), self.sk.mid)
        return o


# ====================================================================== LUNG SOMCHAI

class Somchai(Char):
    key, name = 'somchai', 'ลุงสมชาย'
    sk = Sk('#f3cfab', '#e4b38b', '#ecc29b', '#c9926a', '#a9724e', '#d8a47c', '#b9845e', '#c48a62', '#dd7c6c')
    w, chin, jaw = 33, 42, 0.7
    nw = 10
    eye = dict(ox=19, ix=7, oy=-0.6, iy=-1.4, top=-5.2, bot=1.4, ir=3.5, icy=-1.4, iris='#2e2018', lid='#2a1f22', low='#b98460')
    bt, by, barch = 4.0, -11.5, 0.6
    browc = '#a8a3ae'
    lip = '#a4605a'
    my = 26
    base = dict(brow='neutral', eye='open', look=(0, 0), mouth='smile', ex=('bags',))
    exprs = [
        ('ยิ้มเนียน', dict(eye='happy')),
        ('เลิ่กลั่ก', dict(brow='worry', eye='open', look=(3, 0), mouth='wavy', ex=('bags', 'sweat'))),
        ('ถูกถามเลข', dict(brow='up', eye='wide', mouth='O', ex=('sweat',))),
        ('แก้ตัว', dict(brow=('worry', 'raise'), eye=('open', 'squint'), look=(-2, 0), mouth='dry', ex=('bags',))),
    ]
    b = dict(n=12, S=48, Ss=58, A=116, C=42, belly=10, hem=228, W=48, hip=48, crotch=284, ankle=442,
             sleeve='short', top=('#b6dacb', '#9cc7b4', '#79a593', '#5f8a78'), collar='polo',
             bottom='shorts', bottomc=('#c9b18b', '#b49a73', '#937a56', '#7a6446'),
             feet='flipflops', feetc=('#f0f2f6', '#dfe3ea', '#b8bfcc', '#2f5fb0'),
             pose=('down', 'down'), chest=30, back=24, butt=4)

    def hair_back(self, m):
        return p(m, 'M -35,-22 C -38,-8 -37,6 -32,14 L 32,14 C 37,6 38,-8 35,-22 Z', '#8f8a96')

    def hair_front(self, m, e):
        G, GS = '#bdb8c2', '#918c9a'
        o = ''
        if not m.q:
            o += p(m, 'M -33,-32 C -39,-26 -41,-18 -39,-11 L -33,-12 L -31,-26 Z', G) + p(m, 'M -34,-27 C -38,-22 -39,-17 -38,-13 L -35,-14 Z', '#d6d2da')
        o += p(m, 'M 33,-32 C 39,-26 41,-18 39,-11 L 33,-12 L 31,-26 Z', GS)
        return o

    def head(self, m=FRONT, e=None):
        # bald crown sits on the face shape
        sk = self.sk
        crown = p(m, 'M -33,-14 C -34,-58 34,-58 33,-14 Z', sk.mid) + \
            clip(m, 'M -33,-14 C -34,-58 34,-58 33,-14 Z', p(m, 'M 16,-50 C 30,-44 35,-30 33,-14 L 24,-14 C 26,-28 24,-40 16,-50 Z', sk.sh) +
                 el(m, -13, -40, 9, 4.5, sk.hl, ' transform="rotate(-18 -13 -40)"') + p(m, 'M -33,-14 C -33,-34 -26,-46 -18,-50 C -26,-40 -29,-28 -29,-14 Z', sk.hl))
        o = Char.head(self, m, e)
        i = o.index('<path d="' + md(face_d(self.w, self.chin, self.jaw), m))
        return o[:i] + crown + o[i:]

    def face_extra(self, m, e):
        sk = self.sk
        return (st(m, 'M -13,-24 Q 0,-27 13,-24', sk.sh, 1.1) + st(m, 'M -10,-19.5 Q 0,-21.5 10,-19.5', sk.sh, 1) +
                st(m, 'M -11,13 Q -15,20 -12,28', sk.sh, 1.2) + st(m, 'M 11,13 Q 15,20 12,28', sk.deep, 1.2) +
                st(m, 'M -25,24 Q -22,34 -14,38', sk.sh, 1, ' opacity=".7"') + st(m, 'M 25,24 Q 22,34 14,38', sk.deep, 1, ' opacity=".7"'))

    def after_mouth(self, m, e):
        return (p(m, 'M -14,19 C -8,14.5 8,14.5 14,19 C 12,23.4 6,22 0,20.6 C -6,22 -12,23.4 -14,19 Z', '#b3aeb9') +
                p(m, 'M 2,17 C 8,16 12,17 14,19 C 12,23.4 6,22 2,21 Z', '#8d8895') + st(m, 'M -10,18 L -6,20 M -4,17.6 L -2,20', '#d7d3dc', 0.9))

    def side_hair_back(self):
        return p(FRONT, 'M 4,-18 C 18,-24 32,-16 33,-2 C 32,8 26,14 18,16 L 10,8 Z', '#8f8a96')

    def side_head(self):
        sk = self.sk
        o = Char.side_head(self)
        return o

    def side_hair_front(self):
        sk = self.sk
        o = p(FRONT, 'M -4,-28 C 8,-26 20,-18 24,-8 L 14,-6 C 10,-14 4,-22 -4,-28 Z', sk.sh, ' opacity=".5"')
        o += el(FRONT, -12, -38, 8, 4, sk.hl, ' transform="rotate(-24 -12 -38)"')
        o += p(FRONT, 'M 0,-14 C 4,-18 10,-18 14,-16 L 12,-8 L 2,-8 Z', '#bdb8c2') + p(FRONT, 'M 0,-10 L 2,4 L 4,-8 Z', '#bdb8c2')
        o += p(FRONT, 'M -36,16.5 C -32,14 -26,15 -22,18 C -25,21.5 -31,21.5 -35,19.5 Z', '#b3aeb9')
        o += st(FRONT, 'M -28,-23 L -18,-24 M -29,-18 L -20,-18.6', sk.sh, 1)
        o += st(FRONT, 'M -24,22 Q -20,32 -12,38', sk.sh, 1, ' opacity=".7"')
        return o

    def props(self, m, b):
        hx, wy = -(b['C'] + b['belly'] * 0.8 + 8.5), b['hem'] + 2
        d = f'M {hx-6},{wy+4} L {hx+8},{wy+2} L {hx+16},{wy+58} L {hx+2},{wy+60} Z'
        o = p(m, d, '#ecebe4') + p(m, f'M {hx+8},{wy+2} L {hx+16},{wy+58} L {hx+11},{wy+59} L {hx+4},{wy+3} Z', '#c9c7be')
        o += st(m, f'M {hx-2},{wy+14} L {hx+8},{wy+13} M {hx-1},{wy+20} L {hx+9},{wy+19} M {hx},{wy+26} L {hx+8},{wy+25}', '#7c7a74', 1.1)
        o += p(m, f'M {hx+1},{wy+32} L {hx+11},{wy+31} L {hx+12},{wy+40} L {hx+2},{wy+41} Z', '#c84a4a', ' opacity=".8"')
        o += p(m, fist_d(hx, wy + 12), self.sk.mid)
        return o


# ====================================================================== GRANDMA

class Yai(Char):
    key, name = 'yai', 'คุณยาย'
    sk = Sk('#fbe5d2', '#f1cfb4', '#f6dbc3', '#dcb295', '#c2967a', '#e8c2a5', '#cfa286', '#d4a487', '#e88d84')
    w, chin, jaw = 31, 39, 0.55
    nw = 8.5
    eye = dict(ox=18, ix=7, oy=-0.8, iy=-1.4, top=-5, bot=1.6, ir=3.4, icy=-1.2, iris='#3a2a22', lid='#3a2c30', crease='#d0a68a', low='#cfa286')
    bt, by, barch = 2.2, -12, 1.4
    browc = '#8d8794'
    lip = '#b0706a'
    my = 23
    base = dict(brow='neutral', eye='happy', look=(0, 0), mouth='smile', ex=())
    exprs = [
        ('ใจดี', {}),
        ('ยิ้มกว้าง', dict(brow='raise', eye='happy', mouth='grin', ex=('blush',))),
        ('พูดสุภาพ', dict(eye='open', mouth='talk')),
        ('แปลกใจนิด ๆ', dict(brow='up', eye='open', mouth='smallO')),
    ]
    b = dict(n=11, S=42, Ss=50, A=114, C=38, belly=4, hem=214, W=42, hip=45, crotch=264, ankle=406, footx=20,
             sleeve='elbow', top=('#ebe4f3', '#d9cfe6', '#b6a9c9', '#9a8cb0'), collar='kra',
             bottom='sarong', bottomc=('#655481', '#4d3f63', '#3a2f4c', '#2c2339'), sarongline='#c9a85c', sarongdot='#8f7cb8',
             feet='sandals', feetc=('#a7795a', '#8b6146', '#6d4a35', '#5a3a28'),
             pose=('front', 'down'), chest=26, back=25, armdrop=-4)

    def hair_back(self, m):
        o = ci(m, 0, -57, 14, '#a9a5b4') + ci(m, -4, -60, 6, '#c8c4d0')
        o += st(m, 'M -8,-62 Q 0,-70 8,-62 M -10,-54 Q 0,-48 10,-54', '#8f8a9c', 1.2)
        o += st(m, 'M 6,-70 L 22,-56', '#6fae8f', 2.6) + ci(m, 22, -56, 2.2, '#8ccaa8')
        o += p(m, 'M -33,-10 C -36,-30 -30,-46 -20,-52 L 20,-52 C 30,-46 36,-30 33,-10 L 30,6 L -30,6 Z', '#9d99a8')
        return o

    def hair_front(self, m, e):
        G, L, S = '#bdb9c6', '#dedbe6', '#8f8a9c'
        d = 'M -34,-8 C -38,-42 -20,-56 0,-56 C 20,-56 38,-42 34,-8 L 31,-9 C 30,-26 16,-37 1,-39 L -1,-39 C -16,-37 -30,-26 -31,-9 Z'
        o = p(m, d, G)
        o += clip(m, d, p(m, 'M -40,-60 L -14,-60 L -24,0 L -40,0 Z', L) + p(m, 'M 16,-60 L 40,-60 L 40,0 L 24,0 Z', S) +
                  st(m, 'M -2,-39 C -12,-44 -24,-40 -30,-26 M -1,-46 C -14,-50 -26,-44 -32,-32 M 2,-39 C 12,-44 24,-40 30,-26 M 1,-46 C 14,-50 26,-44 32,-32', '#a6a2b2', 1))
        o += st(m, 'M 0,-56 L 0,-40', '#8f8a9c', 1.3)
        if not m.q:
            o += ci(m, -33.5, 12, 1.8, '#d9a441')
        o += ci(m, 33.5, 12, 1.8, '#b8862f')
        return o

    def face_extra(self, m, e):
        sk = self.sk
        o = st(m, 'M -12,-24 Q 0,-26 12,-24', sk.sh, 0.9, ' opacity=".8"') + st(m, 'M -8,-20 Q 0,-21.5 8,-20', sk.sh, 0.8, ' opacity=".6"')
        o += st(m, 'M -10,12 Q -14,18 -11,25', sk.sh, 1.1) + st(m, 'M 10,12 Q 14,18 11,25', sk.deep, 1.1)
        for s in (-1, 1):
            o += st(m, f'M {s*22},-3 L {s*26},-5 M {s*22},0 L {s*26.5},0.4 M {s*21.5},3 L {s*25},5', sk.sh if s < 0 else sk.deep, 0.8)
        o += st(m, 'M -6,33 Q 0,35.5 6,33', sk.sh, 0.9)
        return o

    def side_hair_back(self):
        return ci(FRONT, 28, -48, 14, '#a9a5b4') + ci(FRONT, 25, -52, 6, '#c8c4d0') + st(FRONT, 'M 20,-60 L 36,-40', '#6fae8f', 2.6)

    def side_hair_front(self):
        G, L, S = '#bdb9c6', '#dedbe6', '#8f8a9c'
        d = 'M -28,-28 C -26,-50 0,-58 18,-54 C 34,-48 38,-28 33,-12 C 30,-2 24,4 16,6 L 13,-8 C 6,-20 -10,-28 -28,-28 Z'
        o = p(FRONT, d, G) + clip(FRONT, d, p(FRONT, 'M -32,-62 L -6,-62 L -14,-20 L -32,-20 Z', L) + p(FRONT, 'M 20,-62 L 40,-62 L 40,10 L 22,10 Z', S) +
                                    st(FRONT, 'M -22,-34 C -8,-44 10,-46 26,-40 M -16,-28 C -2,-36 14,-36 28,-28 M -6,-22 C 6,-26 18,-24 30,-16', '#a6a2b2', 1))
        o += ci(FRONT, 6, 12, 1.8, '#d9a441')
        o += st(FRONT, 'M -24,-3 L -28,-5 M -24,0 L -28.5,0.4', self.sk.sh, 0.8) + st(FRONT, 'M -23,20 Q -20,28 -14,32', self.sk.sh, 1)
        return o

    def pattern(self, m, b):
        return scatter(m, 3, (-70, 48, 70, b['hem'] + 4), 60, lambda x, y, r: flower(m, x, y, 1.7 + r, '#a58bc4', '#f3e9f8', r * 5))

    def props(self, m, b):
        o = ''
        # cloth tote over her left forearm (viewer right)
        hx, wy = b['C'] + b['belly'] * 0.8 + 8.5, b['hem'] + 2 + b['armdrop']
        o += st(m, f'M {hx-12},{wy+30} C {hx-12},{wy-8} {hx+12},{wy-8} {hx+12},{wy+30}', '#c9b48e', 3)
        bag = f'M {hx-24},{wy+26} L {hx+24},{wy+26} L {hx+22},{wy+84} L {hx-22},{wy+84} Z'
        o += p(m, bag, '#efe3c9') + clip(m, bag, p(m, poly([(hx + 8, wy + 20), (hx + 30, wy + 20), (hx + 30, wy + 90), (hx + 6, wy + 90)]), '#d6c7a6') +
                                         flower(m, hx - 8, wy + 50, 7, '#c86f7e', '#f2c86a', 0.3) + flower(m, hx + 6, wy + 66, 5, '#7da98a', '#f2e6c4', 1) +
                                         el(m, hx - 1, wy + 60, 4, 2, '#6c9a72'))
        o += st(m, f'M {hx-24},{wy+31} L {hx+24},{wy+31}', '#c9b48e', 1.2)
        o += p(m, hand_d(hx, wy), self.sk.sh)
        # phone in her right hand (viewer left), held up in front
        px, py = -(b['C'] - 12), b['A'] + 66
        o += p(m, f'M {px-7},{py-22} L {px+7},{py-22} C {px+9},{py-22} {px+9},{py-20} {px+9},{py-18} L {px+9},{py+6} L {px-9},{py+6} L {px-9},{py-18} C {px-9},{py-20} {px-9},{py-22} {px-7},{py-22} Z', '#d88a96')
        o += p(m, f'M {px-6.5},{py-19} L {px+6.5},{py-19} L {px+6.5},{py+2} L {px-6.5},{py+2} Z', '#2a2d3a')
        o += p(m, fist_d(px, py + 4), self.sk.mid)
        return o


# ====================================================================== SUPPORTING (front only)

class Support(Char):
    exprs = []
    tag = ''


class Nid(Support):
    key, name, tag = 'nid', 'พี่นิด', 'แม่ค้าขายผัก · 32 ปี · ขยัน พูดน้อย'
    sk = Sk('#f2c9a1', '#e3b087', '#ebbd93', '#c99266', '#ad774c', '#d6a077', '#ba855c', '#c58c62', '#de7a6c')
    w, chin, jaw = 31, 39, 0.5
    eye = dict(ox=20, ix=6, oy=-2, iy=-1.4, top=-7, bot=1.6, ir=4.2, iris='#3a2418', lid='#1d1418', crease='#c48d62', lash=True, low='#c99266')
    bt, by, barch = 2.1, -12, 1.2
    browc = '#2e1e1c'
    lip = '#b45a58'
    base = dict(brow='neutral', eye='open', mouth='smile', ex=())
    b = dict(n=11, S=44, Ss=53, A=114, C=38, belly=0, hem=226, W=40, hip=43, crotch=282, ankle=440,
             sleeve='short', top=('#9ab695', '#7e9b7a', '#62805f', '#4d664b'), collar='crew',
             bottom='pants', bottomc=('#4e4b5a', '#3b3946', '#2a2833', '#201f27'),
             feet='sandals', feetc=('#6f7c8f', '#566275', '#434d5e', '#2f3646'), pose=('down', 'front'))

    def hair_back(self, m):
        return p(m, 'M -34,-14 C -36,-40 36,-40 34,-14 L 34,16 L 26,10 L -26,10 L -34,16 Z', '#1d1418')

    def hair_front(self, m, e):
        o = p(m, 'M -32,-18 L -31,14 L -27,-8 Z', '#1d1418') + p(m, 'M 32,-18 L 31,14 L 27,-8 Z', '#1d1418')
        crown = 'M -30,-24 C -30,-58 30,-58 30,-24 Z'
        o += p(m, crown, '#c9a46a') + clip(m, crown, p(m, 'M -34,-60 L -14,-60 L -22,-20 L -34,-20 Z', '#dcbb85') + p(m, 'M 14,-60 L 34,-60 L 34,-20 L 22,-20 Z', '#a8844e'))
        o += p(m, 'M -31,-34 C -20,-40 20,-40 31,-34 L 31,-27 C 20,-33 -20,-33 -31,-27 Z', '#4f6b4a')
        o += p(m, 'M -48,-22 C -30,-33 30,-33 48,-22 L 45,-15 C 27,-25 -27,-25 -45,-15 Z', '#c09a5e') + p(m, 'M -48,-22 C -40,-27 -30,-30 -20,-31 L -20,-25 C -30,-24 -38,-20 -45,-15 Z', '#dcbb85')
        return o

    def props(self, m, b):
        hx, hy = b['C'] - 12, b['A'] + 66
        o = ''
        for i, (dx, col) in enumerate(((-6, '#4f8644'), (0, '#6aa457'), (6, '#5a9a4c'))):
            o += p(m, f'M {hx+dx},{hy} C {hx+dx-10},{hy-30} {hx+dx-4},{hy-52} {hx+dx+2},{hy-58} C {hx+dx+6},{hy-40} {hx+dx+6},{hy-20} {hx+dx+2},{hy} Z', col)
        o += st(m, f'M {hx-4},{hy+2} L {hx-2},{hy+30} M {hx+2},{hy+2} L {hx+4},{hy+30}', '#8fbf72', 2)
        o += p(m, poly([(hx - 6, hy - 4), (hx + 6, hy - 4), (hx + 6, hy + 2), (hx - 6, hy + 2)]), '#d14b4b')
        o += p(m, fist_d(hx, hy + 4), self.sk.sh)
        # half apron
        hem, W = b['hem'], b['W']
        ap = poly([(-(W + 2), hem - 14), (W + 2, hem - 14), (W + 8, b['crotch'] + 40), (-(W + 8), b['crotch'] + 40)])
        return p(m, ap, '#4f6a8f') + p(m, poly([(14, hem - 14), (W + 2, hem - 14), (W + 8, b['crotch'] + 40), (18, b['crotch'] + 40)]), '#3c5374') + p(m, poly([(-18, hem + 10), (0, hem + 10), (0, hem + 30), (-18, hem + 30)]), '#43597a') + o


class Tom(Support):
    key, name, tag = 'tom', 'พี่ต้อม', 'พ่อค้าหมูปิ้ง · 41 ปี · ผอมสูง คุยเก่ง'
    sk = Sk('#d9a274', '#c48a5c', '#cf9566', '#a96f43', '#8b5730', '#b77f52', '#9a653c', '#a66d42', '#c96a58')
    w, chin, jaw = 29, 44, 0.4
    eye = dict(ox=19, ix=6, oy=-2, iy=-1.6, top=-6, bot=1, ir=3.6, iris='#22150e', lid='#120d0e', low='#9a653c')
    bt, by = 2.8, -11
    browc = '#120d0e'
    lip = '#8a4a40'
    nw = 8
    base = dict(brow='raise', eye='open', mouth='grin', ex=())
    b = dict(n=10, S=44, Ss=50, A=118, C=36, belly=0, hem=240, W=36, hip=40, crotch=300, ankle=476,
             sleeve='none', top=('#f6f5f1', '#e8e6df', '#c9c6bd', '#a9a69c'), collar='tank',
             bottom='shorts', bottomc=('#3e4a66', '#2e3852', '#222a3f', '#1a2032'),
             feet='flipflops', feetc=('#3d3d46', '#2a2a31', '#1e1e24', '#c84a4a'), pose=('down', 'down'))

    def hair_front(self, m, e):
        o = p(m, 'M -30,-14 C -34,-40 -20,-54 0,-54 C 20,-54 34,-40 30,-14 L 26,-24 L 20,-20 L 14,-28 L 6,-22 L 0,-30 L -6,-22 L -14,-28 L -20,-20 L -26,-24 Z', '#141015')
        band = 'M -31,-24 C -20,-30 20,-30 31,-24 L 31,-16 C 20,-22 -20,-22 -31,-16 Z'
        o += p(m, band, '#c0464a') + clip(m, band, ''.join(st(m, f'M {x},-32 L {x},-14', '#2f4f8f', 2) for x in range(-30, 32, 8)) + st(m, 'M -32,-20 L 32,-20', '#f2ece0', 1.4))
        o += p(m, 'M 30,-22 L 40,-30 L 38,-16 Z', '#c0464a') + p(m, 'M 30,-20 L 40,-10 L 34,-12 Z', '#9b3438')
        return o

    def props(self, m, b):
        hem = b['hem']
        o = p(m, poly([(-(b['W'] + 1), hem - 12), (b['W'] + 1, hem - 12), (b['W'] + 2, hem + 2), (-(b['W'] + 2), hem + 2)]), '#2f4f8f')
        o += clip(m, poly([(-(b['W'] + 1), hem - 12), (b['W'] + 1, hem - 12), (b['W'] + 2, hem + 2), (-(b['W'] + 2), hem + 2)]),
                  ''.join(st(m, f'M {x},{hem-14} L {x},{hem+4}', '#c0464a', 2) for x in range(-40, 42, 7)) + st(m, f'M -40,{hem-5} L 40,{hem-5}', '#f2ece0', 1.2))
        o += p(m, poly([(8, hem - 4), (16, hem - 4), (20, hem + 26), (10, hem + 24)]), '#2f4f8f')
        hx, wy = -(b['C'] + 8.5), hem + 2
        o += p(m, f'M {hx-2},{wy+16} L {hx+2},{wy+16} L {hx+3},{wy+40} L {hx-1},{wy+40} Z', '#a8844e')
        fan = f'M {hx-20},{wy+40} L {hx+20},{wy+40} C {hx+22},{wy+62} {hx+12},{wy+76} {hx},{wy+78} C {hx-12},{wy+76} {hx-22},{wy+62} {hx-20},{wy+40} Z'
        o += p(m, fan, '#d8bd86') + clip(m, fan, ''.join(st(m, f'M {hx+k},{wy+40} L {hx+k*0.6},{wy+80}', '#b89a62', 1) for k in range(-18, 20, 5)))
        o += p(m, fist_d(hx, wy + 12), self.sk.mid)
        return o


class Mind(Support):
    key, name, tag = 'mind', 'น้องมายด์', 'นักเรียน ม.5 · 16 ปี · ไลฟ์ทุกเหตุการณ์'
    sk = Sk('#fde6d2', '#f6d4b6', '#f9dcc2', '#e4b593', '#cc9775', '#ebc3a2', '#d3a483', '#dba584', '#f08c86')
    w, chin, jaw = 29, 37, 0.3
    eye = dict(ox=20, ix=5.5, oy=-1.4, iy=-1, top=-8, bot=2.6, ir=4.8, iris='#3e2418', lid='#1a1118', crease='#d6a684', lash=True, low='#d8a684')
    bt, by, barch = 1.9, -12.5, 1.6
    browc = '#2a1a1a'
    lip = '#c9666e'
    my = 22
    base = dict(brow='neutral', eye='open', mouth='talk', ex=('blush',))
    b = dict(n=10, S=40, Ss=48, A=110, C=34, belly=0, hem=212, W=35, hip=37, crotch=262, ankle=414, footx=19,
             sleeve='short', top=('#ffffff', '#efeeea', '#cfcdd6', '#a9a7b3'), collar='crew',
             bottom='skirt', bottomc=('#3b4370', '#2b3158', '#1f2443', '#171b33'),
             feet='shoes', feetc=('#3a3a44', '#26262e', '#1a1a20', '#111115'), pose=('front', 'down'))

    def hair_back(self, m):
        return p(m, 'M -37,-10 C -40,-50 40,-50 37,-10 L 37,22 L 26,24 L -26,24 L -37,22 Z', '#17121a')

    def hair_front(self, m, e):
        o = p(m, 'M -36,-12 L -36,22 L -28,23 L -30,-4 Z', '#17121a') + p(m, 'M 36,-12 L 36,22 L 28,23 L 30,-4 Z', '#17121a')
        o += p(m, 'M -32,-12 C -34,-46 34,-46 32,-12 L 23,-14 L 13,-11 L 3,-14 L -7,-11 L -17,-14 L -26,-11 Z', '#17121a')
        o += p(m, 'M -24,-36 C -16,-42 -6,-44 4,-43 C -6,-40 -14,-36 -18,-30 Z', '#3a2f44')
        o += p(m, 'M 26,-26 L 36,-30 L 34,-22 Z', '#7d74e6')
        return o

    def props(self, m, b):
        px, py = -(b['C'] - 12), b['A'] + 66
        o = p(m, poly([(-6, 58), (6, 58), (4, 74), (0, 78), (-4, 74)]), '#2b3158')
        o += p(m, f'M {px-9},{py-24} L {px+9},{py-24} L {px+9},{py+8} L {px-9},{py+8} Z', '#1f2230') + p(m, f'M {px-7.5},{py-21} L {px+7.5},{py-21} L {px+7.5},{py+5} L {px-7.5},{py+5} Z', '#8fb6e8')
        o += ci(m, px + 5, py - 18, 1.4, '#e04848')
        o += p(m, fist_d(px, py + 4), self.sk.mid)
        return o


class Ek(Support):
    key, name, tag = 'ek', 'คุณเอก', 'พนักงานออฟฟิศ · 30 ปี · พกทะเบียนบ้านมาด้วย'
    sk = Sk('#f6d3b2', '#ebbf98', '#f0c9a4', '#d29d74', '#b8835a', '#dfae86', '#c49268', '#cd9670', '#e08576')
    w, chin, jaw = 31, 41, 0.8
    eye = dict(ox=20, ix=6, oy=-2.2, iy=-1.4, top=-6.6, bot=1.2, ir=3.8, iris='#2a1d1a', lid='#17151d', crease='#cf9d78', low='#d29d74')
    bt, by = 2.6, -11.5
    browc = '#1b171d'
    lip = '#a75e58'
    base = dict(brow='up', eye='open', mouth='smile', ex=())
    b = dict(n=11, S=46, Ss=55, A=116, C=40, belly=2, hem=232, W=41, hip=43, crotch=290, ankle=460,
             sleeve='long', top=('#c3d6ec', '#a9c4e0', '#86a3c4', '#6f8bad'), collar='shirt', tie='#2a3358', tieSh='#1b2240',
             bottom='pants', bottomc=('#555a68', '#454a56', '#353943', '#2a2d35'),
             feet='shoes', feetc=('#3a3330', '#2a2422', '#1c1817', '#121010'), pose=('down', 'front'))

    def hair_front(self, m, e):
        d = 'M -34,-8 C -38,-46 -14,-62 6,-60 C 28,-58 38,-42 34,-8 L 31,-22 C 24,-36 8,-40 -6,-36 L -11,-40 C -22,-34 -30,-24 -32,-10 Z'
        o = p(m, d, '#16141a') + p(m, 'M -11,-40 C -8,-48 0,-54 10,-54 C 2,-50 -4,-46 -6,-36 Z', '#2c2934') + p(m, 'M 14,-54 C 24,-50 30,-42 32,-30 L 26,-34 C 24,-42 20,-48 14,-54 Z', '#26232c')
        return o

    def props(self, m, b):
        hx, hy = b['C'] - 12, b['A'] + 66
        o = p(m, f'M {hx-12},{hy-24} L {hx+10},{hy-26} L {hx+12},{hy+6} L {hx-10},{hy+8} Z', '#2f5aa3') + p(m, f'M {hx-12},{hy-24} L {hx-8},{hy-24} L {hx-6},{hy+8} L {hx-10},{hy+8} Z', '#1f3f78')
        o += ci(m, hx + 1, hy - 12, 4, '#d9b85a', ' opacity=".9"')
        o += p(m, fist_d(hx, hy + 4), self.sk.sh)
        return o


class Monk(Support):
    key, name, tag = 'monk', 'หลวงพี่', 'พระในชุมชน · ถูกชวนมาช่วยยืนยัน · สงบนิ่ง'
    sk = Sk('#f0c7a0', '#e0b086', '#e8bb93', '#c48e64', '#a77249', '#d29e74', '#b6835a', '#bd8960', '#dc7e6c')
    w, chin, jaw = 32, 41, 0.7
    eye = dict(ox=19, ix=6, oy=-1.6, iy=-1.4, top=-6, bot=1.4, ir=3.7, iris='#2a1d1a', lid='#1d1418', low='#c48e64')
    bt, by = 2.2, -11.5
    browc = '#2a2024'
    lip = '#a3625a'
    base = dict(brow='neutral', eye='closed', mouth='smile', ex=())
    b = dict(n=12, S=47, Ss=55, A=116, C=40, belly=3, hem=232, W=42, hip=46, crotch=290, ankle=458,
             sleeve='none', top=('#e8bb93', '#e0b086', '#c48e64', '#a77249'), collar='none',
             bottom='sarong', bottomc=('#e99a45', '#d9822b', '#b5651d', '#9a5418'), plain=True,
             feet='sandals', feetc=('#7d5a42', '#654532', '#4e3526', '#3a281c'), pose=('down', 'down'))

    def hair_front(self, m, e):
        return clip(m, 'M -33,-14 C -34,-50 34,-50 33,-14 Z', p(m, 'M -40,-60 L 40,-60 L 40,-18 C 20,-24 -20,-24 -40,-18 Z', '#5a4a46', ' opacity=".22"'))

    def props(self, m, b):
        hem, W, C, S = b['hem'], b['W'], b['C'], b['S']
        lo = b['crotch'] + 120
        robe = poly([(10, 50), (S + 9, 60), (C + 19, 120), (C + 17, hem + 4), (W + 12, lo), (-(W + 10), lo), (-(W + 6), hem), (-(C + 2), b['A'] + 10), (-6, 96)])
        o = p(m, robe, '#d9822b')
        o += clip(m, robe, p(m, poly([(-(C + 4), b['A'] + 6), (-24, b['A'] + 20), (-30, lo + 4), (-(W + 14), lo + 4)]), '#e99a45') +
                  p(m, poly([(22, 46), (S + 14, 56), (W + 18, lo + 4), (24, lo + 4)]), '#b5651d') +
                  st(m, f'M -6,96 L {S+6},62 M -2,110 L {S+2},70 M -20,{b["A"]+30} L 30,{b["A"]+4}', '#c26f22', 1.6) +
                  st(m, f'M -20,{hem} L -24,{lo} M 6,{hem+10} L 8,{lo} M 26,{hem} L 30,{lo}', '#c26f22', 1.4))
        o += st(m, f'M 10,50 L -6,96 L {-(C+2)},{b["A"]+10}', '#f0a24f', 2)
        hx, wy = C + b['belly'] * 0.8 + 8.5, hem + 2
        o += p(m, hand_d(hx, wy), self.sk.sh)
        return o


class Praew(Support):
    key, name, tag = 'praew', 'พี่แพรว', 'สายมู · 34 ปี · พยานจำเป็น มีกำไลเต็มแขน'
    sk = Sk('#fbdcbf', '#f2c7a2', '#f6d2b0', '#dba57d', '#c18a62', '#e6b690', '#cc9a72', '#d49c76', '#ec8a80')
    w, chin, jaw = 31, 39, 0.5
    eye = dict(ox=21, ix=6, oy=-3.2, iy=-1.2, top=-7.4, bot=1.8, ir=4.2, iris='#3a2418', lid='#120d10', crease='#d39d78', lash=True, low='#d39d78')
    bt, by, barch = 2.2, -12.5, 2.4
    browc = '#2a1a1a'
    lip = '#b8505a'
    base = dict(brow='raise', eye='open', mouth='smug', ex=())
    b = dict(n=12, S=46, Ss=58, A=120, C=42, belly=0, hem=238, W=46, hip=46, crotch=292, ankle=448,
             sleeve='short', top=('#cdbde6', '#b9a6d6', '#9682b8', '#7a689c'), collar='crew',
             bottom='pants', bottomc=('#e8e0d2', '#d9cfbf', '#b9ae9c', '#9d927f'),
             feet='sneakers', feetc=('#ffffff', '#ecebef', '#c8c6d0', '#b9a6d6'), pose=('front', 'down'))

    def hair_back(self, m):
        return ci(m, 0, -50, 14, '#1a1216') + p(m, 'M -33,-12 C -36,-44 36,-44 33,-12 L 30,6 L -30,6 Z', '#1a1216')

    def hair_front(self, m, e):
        o = p(m, 'M -33,-10 C -36,-46 36,-46 33,-10 L 30,-12 C 26,-30 10,-38 0,-38 C -10,-38 -26,-30 -30,-12 Z', '#241a1e')
        o += p(m, 'M -30,-12 C -32,0 -30,14 -26,24 L -24,22 C -28,10 -28,0 -27,-10 Z', '#241a1e') + p(m, 'M 30,-12 C 32,0 30,14 26,24 L 24,22 C 28,10 28,0 27,-10 Z', '#241a1e')
        o += p(m, 'M -11,-58 L 11,-58 L 13,-50 L -13,-50 Z', '#7a5fb0') + p(m, 'M -13,-50 L 13,-50 L 10,-46 L -10,-46 Z', '#5d4690')
        o += ci(m, -32, 16, 4, 'none', ' stroke="#d9a441" stroke-width="1.6"') if not m.q else ''
        o += ci(m, 32, 16, 4, 'none', ' stroke="#b8862f" stroke-width="1.6"')
        return o

    def props(self, m, b):
        px, py = -(b['C'] - 12), b['A'] + 66
        o = p(m, f'M {px-9},{py-24} L {px+9},{py-24} L {px+9},{py+8} L {px-9},{py+8} Z', '#2a2d3a') + p(m, f'M {px-7.5},{py-21} L {px+7.5},{py-21} L {px+7.5},{py+5} L {px-7.5},{py+5} Z', '#f1e3b0')
        o += st(m, f'M {px-5},{py-14} L {px+5},{py-14} M {px-5},{py-8} L {px+3},{py-8}', '#8e1b24', 1.4)
        o += p(m, fist_d(px, py + 4), self.sk.mid)
        for i, col in enumerate(('#c94f5c', '#e2b04a', '#6fae8f', '#7a5fb0')):
            o += ci(m, px - 7 + i * 4.5, py - 4, 2.2, col)
        hx, wy = b['C'] + 8.5, b['hem'] + 2
        for i, col in enumerate(('#e2b04a', '#c94f5c', '#5d8fd0')):
            o += ci(m, hx - 6 + i * 6, wy + 2, 2.2, col)
        return o


MAIN = [James(), PaJim(), Win(), Somchai(), Yai()]
SUPPORT = [Nid(), Tom(), Mind(), Ek(), Monk(), Praew()]
