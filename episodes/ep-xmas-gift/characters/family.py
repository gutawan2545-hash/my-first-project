"""EP.01 คริสต์มาส · ครอบครัว 5 คน + แมวส้ม (PHASE 02 ร่างแรก)
ใช้ระบบตัวละครเดิมของช่อง: ชิ้นส่วนหน้าแบบพารามิเตอร์จาก supporting.py (หน้าเรียว บีบ .87/.88) ลายเส้น cut-out ไม่มีเส้นขอบ
เงาบล็อกสี 2-3 ระดับ แสงกลางจากซ้าย พื้นหลังแผ่นตัวละคร #1b1f2b · แมวใช้ดีน (characters/cat.html) ตัวเดิมของช่อง
รัน: python3 family.py -> family.html (แผ่นตัวละคร 16:9)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'ep-wedding-ring', 'characters'))
import supporting as SP
from supporting import fhead, mhead, fbody, mbody, ear_stud, necklace, bracelet, watch_m
# ผู้ใช้สั่ง: ทุกคนผิวขาวขึ้น หน้าสวยหล่อขึ้น (ฉบับก่อน family_r1.py)
SK_F = ('#fdeadf', '#f3d0bd', '#e0ad98', '#fff6f0')      # หญิง ขาวอมชมพู
SK_M = ('#fae4d4', '#edcab4', '#d6a891', '#fff3ea')      # ชาย ขาวอมพีช
SK_W = SK_F; SK_FAIR = SK_F; SK_WARM = SK_F; SK_MALE = SK_M; SK_MALE_T = SK_M

# ---------------------------------------------------------------- ทรงผมใหม่ของครอบครัวนี้
def hair_ponytail_bangs(c, cl, cd, tie='#c8323f'):
    """เสี่ยวเยว่: หางม้าสูงเหวี่ยงไปทางขวา หน้าม้าซีทรูปอยบาง ๆ ยางรัดผมสีแดง"""
    back = (f'<path d="M -36,-6 C -38,-44 -20,-62 0,-62 C 20,-62 38,-44 36,-6 L 34,10 L -34,10 Z" fill="{c}"/>'
            f'<path d="M 14,-60 C 52,-64 62,-22 54,18 C 50,42 58,60 48,74 C 42,52 36,34 36,8 C 36,-18 30,-40 14,-52 Z" fill="{cd}"/>'
            f'<path d="M 30,-56 C 50,-50 56,-20 50,14 C 48,-14 44,-36 30,-48 Z" fill="{cl}" opacity=".7"/>')
    front = (f'<path d="M -36,-6 C -38,-44 -20,-62 0,-62 C 20,-62 38,-44 36,-6 L 31,-10 C 29,-20 24,-27 18,-29 L 15,-15 L 9,-28 L 3,-13 L -3,-28 L -9,-14 L -15,-28 C -23,-27 -29,-20 -31,-10 Z" fill="{c}"/>'
             f'<path d="M -27,-46 C -18,-56 -6,-60 4,-59 C -6,-55 -16,-49 -22,-40 Z" fill="{cl}"/>'
             f'<path d="M 3,-13 L 9,-28 L 15,-15 L 12,-24 Z" fill="{cd}"/>'
             f'<path d="M -33,-8 C -36,10 -34,24 -29,33 L -27,31 C -30,18 -30,6 -29,-8 Z M 33,-8 C 36,10 34,24 29,33 L 27,31 C 30,18 30,6 29,-8 Z" fill="{c}"/>'
             f'<path d="M 22,-62 C 28,-66 34,-62 32,-56 C 28,-54 24,-56 22,-62 Z" fill="{tie}"/>')
    return back, front

def hair_short_bob(c, cl, cd):
    """คุณแม่: บ็อบสั้นแสกข้าง ปลายงุ้มเข้าใต้คาง"""
    back = f'<path d="M -38,-6 C -40,-44 -22,-63 0,-63 C 22,-63 40,-44 38,-6 L 40,26 C 30,32 -30,32 -40,26 Z" fill="{c}"/>'
    front = (f'<path d="M -37,-6 C -39,-44 -21,-62 0,-62 C 21,-62 39,-44 37,-6 L 32,-6 C 30,-22 20,-34 6,-38 C -12,-34 -26,-26 -31,-10 Z" fill="{c}"/>'
             f'<path d="M 6,-38 C 18,-36 28,-26 32,-10 C 26,-22 16,-32 6,-38 Z" fill="{cd}"/>'
             f'<path d="M -26,-46 C -16,-56 -4,-59 8,-58 C -4,-54 -14,-48 -21,-40 Z" fill="{cl}"/>'
             f'<path d="M -38,-8 L -30,-8 C -30,8 -28,18 -22,28 L -38,28 Z" fill="{c}"/><path d="M 38,-8 L 30,-8 C 30,8 28,18 22,28 L 38,28 Z" fill="{cd}"/>')
    return back, front

def mhair_dad(c, gray):
    """คุณพ่อ: ผมสั้นหวีข้าง หน้าผากกว้าง จอนเทา"""
    return (f'<path d="M -34,-10 C -36,-42 -20,-60 2,-60 C 22,-60 37,-44 34,-10 L 31,-20 C 28,-34 18,-42 4,-43 C -6,-43 -14,-40 -20,-34 L -31,-20 Z" fill="{c}"/>'
            f'<path d="M -20,-48 C -10,-55 4,-56 14,-53" fill="none" stroke="{gray}" stroke-width="1.6"/>'
            f'<path d="M -34,-10 L -31,-20 L -30,-4 Z M 34,-10 L 31,-20 L 30,-4 Z" fill="{gray}"/>')

def mhair_messy(c, cl, cd):
    """พี่ชาย: ผมยุ่งปอยใหญ่ ชี้ออกข้าง หน้าม้าเฉียง"""
    return (f'<path d="M -36,-6 C -42,-40 -28,-64 2,-64 C 30,-64 42,-40 36,-6 L 32,-14 C 30,-24 24,-30 16,-32 L 10,-20 L 4,-31 L -6,-18 L -10,-31 C -22,-30 -30,-22 -32,-14 Z" fill="{c}"/>'
            f'<path d="M -36,-24 L -46,-30 L -36,-36 Z M 36,-26 L 47,-34 L 38,-38 Z M 4,-64 L 10,-74 L 14,-62 Z" fill="{c}"/>'
            f'<path d="M -26,-48 C -16,-58 -2,-61 10,-59 C -2,-55 -12,-50 -20,-42 Z" fill="{cl}"/>'
            f'<path d="M 4,-31 L 10,-20 L 16,-32 L 12,-26 Z" fill="{cd}"/>')

def mhair_kid(c, cl):
    """น้องชาย: ผมทรงกะลาสั้น มีปอยชี้ขึ้นกลางหัว"""
    return (f'<path d="M -35,-8 C -38,-44 -20,-62 0,-62 C 20,-62 38,-44 35,-8 L 32,-14 C 26,-22 16,-24 6,-24 L -6,-24 C -16,-24 -26,-22 -32,-14 Z" fill="{c}"/>'
            f'<path d="M -2,-62 C -6,-74 4,-78 6,-70 C 8,-76 16,-72 10,-62 Z" fill="{c}"/>'
            f'<path d="M -24,-48 C -14,-56 -2,-58 8,-57 C -2,-53 -12,-48 -18,-40 Z" fill="{cl}"/>')

GLASSES_DAD = ('<g fill="none" stroke="#a8aeb8" stroke-width="1.4"><rect x="-23" y="-8" width="17" height="11" rx="2.5"/><rect x="6" y="-8" width="17" height="11" rx="2.5"/>'
               '<path d="M -6,-4 L 6,-4 M -23,-4 L -31,-6 M 23,-4 L 31,-6"/></g><path d="M -21,-6 L -14,-6 L -19,1 Z M 8,-6 L 15,-6 L 10,1 Z" fill="#ffffff" opacity=".25"/>')
MUSTACHE = '<path d="M -10,17 C -6,14 -2,15 0,17 C 2,15 6,14 10,17 C 7,19 3,19 0,18 C -3,19 -7,19 -10,17 Z" fill="#2a2228"/>'
SMIRK = '<path d="M -6,23.6 Q 0,25 6,22.4 L 8.4,20.2" fill="none" stroke="#a05a50" stroke-width="1.7" stroke-linecap="round"/>'
ANTLERS = ('<g fill="#7a4a30"><path d="M -18,-58 L -22,-80 L -18,-80 L -16,-66 L -10,-74 L -8,-70 L -15,-60 Z"/><path d="M 18,-58 L 22,-80 L 18,-80 L 16,-66 L 10,-74 L 8,-70 L 15,-60 Z"/></g>'
           '<path d="M -30,-50 C -20,-66 20,-66 30,-50" fill="none" stroke="#c8323f" stroke-width="3"/>')

def snowflakes(y0, y1, col='#f4efe6'):
    return ''.join(f'<path d="M {x},{y} l 2,-2 l 2,2 l -2,2 Z" fill="{col}"/>' for x in range(-30, 32, 12) for y in range(y0, y1, 14))

# ---------------------------------------------------------------- ตัวละคร
def c_xiaoyue():
    hb, hf = hair_ponytail_bangs('#22161a', '#5a3e3a', '#120a0e')
    back, head = fhead('xyf', SK_WARM, 'oval', dict(iris='#3e2218', wing=3.4, lashes=3, smoky='#e0a8b0', lift=.4, r=4.9), dict(inner=-12.6, outer=-13.6, arch=1.9, t=1.9),
                       'small', '#e0707e', (hb, hf), blush_op=.5, extra=ear_stud('#ffd7de'))
    knit = snowflakes(76, 150) + '<path d="M -48,150 L 48,150 L 48,158 L -48,158 Z" fill="#c8323f"/><path d="M -48,64 L 48,64" stroke="#c8323f" stroke-width="3"/>'
    body = fbody(SK_WARM, ('#efe4d4', '#fbf4ea', '#d8c8b2'), ('#a8323e', '#c44a56', '#7e2230'), hem=330, flare=40, neckline='high', sleeves='long',
                 sleeve_col=('#efe4d4', '#fbf4ea', '#d8c8b2'), shoes='#3a2a2c', extra=knit + necklace(pendant=True))
    return 'เสี่ยวเยว่ 小月', 'ลูกสาว 24 ปี ชอบของสวยงาม เครื่องสำอาง และอุปกรณ์อิเล็กทรอนิกส์ หางม้าสูงยางรัดแดง หน้าม้าซีทรู ผิวขาวอมชมพู ตาหวานคมมีอายแชโดว์ชมพูบาง ๆ ขนตางอน ปากเล็กฉ่ำ สีหน้าชัด เสื้อไหมพรมสีครีมลายเกล็ดหิมะขอบแดง กระโปรงแดงเข้มยาวเหนือเข่า สร้อยจี้เล็ก', 'f', back, head, body, 1.0

def c_mom():
    hb, hf = hair_short_bob('#2a2024', '#4e4048', '#1a1216')
    back, head = fhead('maf', SK_WARM, 'mature', dict(iris='#3e2418', wing=2.6, lashes=2, smoky='#d8a8a8', r=4.7), dict(inner=-12, outer=-12.8, arch=1.7, t=1.8),
                       'small', '#d06c7c', (hb, hf), blush_op=.35, extra=ear_stud())
    apron = ('<path d="M -30,150 L 30,150 L 38,330 L -38,330 Z" fill="#f2e8da"/><path d="M -30,150 L -20,150 L -28,330 L -38,330 Z" fill="#fffaf2"/>'
             '<rect x="-14" y="214" width="28" height="22" rx="3" fill="#e2d4c0"/><path d="M -30,150 L 30,150" stroke="#c8323f" stroke-width="4"/>'
             '<path d="M -22,80 L -30,150 M 22,80 L 30,150" stroke="#f2e8da" stroke-width="4"/>')
    body = fbody(SK_WARM, ('#7a2e3c', '#94404e', '#5a2030'), ('#3a3f5a', '#4e546e', '#2a2e44'), hem=440, flare=36, neckline='high', sleeves='three',
                 sleeve_col=('#7a2e3c', '#94404e', '#5a2030'), extra=apron + bracelet(-45.5, 172))
    return 'คุณแม่ 妈妈', 'ราว 50 ใจดี ดูแลบ้าน ชอบของใช้ได้จริง เป็นคนจัดกิจกรรมจับฉลาก หน้าสวยอ่อนกว่าวัย ผิวขาว ผมบ็อบสั้นแสกข้าง ยิ้มอบอุ่น ปากเล็ก เสื้อแขนสามส่วนสีแดงไวน์ กระโปรงยาวสีกรมเทา ผ้ากันเปื้อนสีครีมขอบแดง', 'f', back, head, body, 1.0

def c_dad():
    hf = mhair_dad('#24202a', '#9a94a0')
    back, head = mhead('bam', SK_MALE_T, 'normal', dict(iris='#2a1a16', wing=0, lashes=0, crease=True, r=4.4), dict(inner=-11.6, outer=-13.2, t=2.6),
                       'm_smile', hf, extra=GLASSES_DAD)
    sweater = snowflakes(80, 200, '#e8e2d2') + '<path d="M -50,210 L 50,210 L 50,222 L -50,222 Z" fill="#c8323f"/>'
    body = mbody(SK_MALE_T, ('#4a4238', '#5e5446', '#352f28'), ('#2e5a48', '#3e7058', '#204236'), shirt='#efe8dc', lapels=False, shoes='#2a2420',
                 extra=sweater + watch_m())
    return 'คุณพ่อ 爸爸', 'ราว 52 ชอบเครื่องมือช่างและซ่อมบ้าน จริงจังแต่ตลกโดยธรรมชาติ หน้าหล่อแบบผู้ใหญ่ ผิวขาว ผมสั้นหวีข้างจอนเทา แว่นกรอบเหลี่ยมบางสีเงิน เสื้อไหมพรมสีเขียวสนลายเกล็ดหิมะ กางเกงสีน้ำตาลกากี นาฬิกา อยากได้สว่านไฟฟ้า', 'm', back, head, body, 1.0

def c_gege():
    hf = mhair_messy('#1a161e', '#3e3846', '#0e0c12')
    back, head = mhead('gem', SK_MALE, 'normal', dict(iris='#2a1814', wing=.8, lashes=0, crease=True, r=4.5, lift=.6), dict(inner=-12.4, outer=-12.8, t=2.6),
                       'none', hf, extra=SMIRK + ANTLERS)
    hood = ('<path d="M -30,48 C -40,40 -40,60 -24,66 L 24,66 C 40,60 40,40 30,48 C 20,56 -20,56 -30,48 Z" fill="#1e3a5a"/>'
            '<path d="M -6,60 L -8,110 M 6,60 L 8,110" stroke="#e8e2d2" stroke-width="2"/><circle cx="-8" cy="112" r="2.4" fill="#e8e2d2"/><circle cx="8" cy="112" r="2.4" fill="#e8e2d2"/>'
            '<rect x="-30" y="160" width="60" height="34" rx="6" fill="#244668"/>')
    body = mbody(SK_MALE, ('#2e3240', '#3e4456', '#20232e'), ('#2a4d72', '#3a6290', '#1c3654'), shirt='#2a4d72', lapels=False, shoes='#e8e6e2', extra=hood)
    return 'พี่ชาย 哥哥', 'ราว 27 ชอบแกล้งคนในบ้าน หน้าหล่อ ผิวขาว ตาสองชั้น ยิ้มมุมปากข้างเดียว ผมยุ่งปอยชี้ออกข้าง ใส่ที่คาดผมเขากวางเรนเดียร์ ฮู้ดดี้สีน้ำเงิน กางเกงยีนส์สีเข้ม รองเท้าผ้าใบขาว เป็นคนเอาสบู่ใส่กล่องมือถือ', 'm', back, head, body, 1.0

def c_didi():
    hf = mhair_kid('#1c1820', '#403a48')
    back, head = mhead('dim', SK_MALE, 'normal', dict(iris='#3a2418', wing=0, lashes=0, crease=False, r=5.3), dict(inner=-12.4, outer=-13.4, t=2.2),
                       'grin' if False else 'm_smile', hf, extra=SP.blush(op=.5, rx=5.6) + '<path d="M -8,21.4 Q 0,23 8,21.4 Q 6,29 0,29 Q -6,29 -8,21.4 Z" fill="#7a2c34"/><path d="M -6.6,22.2 Q 0,23.6 6.6,22.2 L 6,24 Q 0,25 -6,24 Z" fill="#ffffff"/>')
    stripes = ''.join(f'<path d="M -50,{y} L 50,{y} L 50,{y + 8} L -50,{y + 8} Z" fill="#f4efe6"/>' for y in range(78, 226, 22))
    body = mbody(SK_MALE, ('#3a3f5a', '#4e546e', '#2a2e44'), ('#c8323f', '#dc4a56', '#9a2430'), shirt='#c8323f', lapels=False, shoes='#c8323f', extra=stripes)
    return 'น้องชาย 弟弟', 'ราว 10 ขวบ ตื่นเต้นกับคริสต์มาสที่สุด อยากได้ของเล่นกับขนม เชื่อว่ากล่องใหญ่ที่สุดต้องดีที่สุด ผมทรงกะลามีปอยชี้ ตาโต ยิ้มกว้าง ชุดนอนคริสต์มาสลายทางแดงขาว', 'm', back, head, body, .70

FAMILY = [c_dad, c_mom, c_gege, c_xiaoyue, c_didi]

# ---------------------------------------------------------------- ดีน แมวส้มตัวเดิมของช่อง
CAT_HTML = open(os.path.join(HERE, '..', '..', '..', 'characters', 'cat.html')).read()
CAT_DEFS = re.search(r'<svg width="0" height="0"[^>]*>.*?</svg>', CAT_HTML, re.S).group(0)
CAT_POSE1 = re.search(r'<svg viewBox="-200 -200 400 400" role="img" aria-label="ท่าที่ 1[^"]*">(.*?)</svg>', CAT_HTML, re.S).group(1)
