# Scene 03 | 28-42s : Rule 2, the budget is fiction (shots 12-16)
from scene import *
from shots_s02 import pickup
from gfx import *
from shots_s01 import tawan

def home_desk_bg():
    """Tawan's room at night: wardrobe, framed picture, night window with city, bed behind (no bookshelf)."""
    b = room(vp=(270, 400), back=(20, 80, 520, 560), wall='#4a4458', wall_l='#544d62', wall_s='#3d384a', floor='#3a3340', floor_line='#30293a', ceil='#2b2733')
    b += ('<rect x="40" y="150" width="190" height="210" fill="#1a1d3a"/><rect x="40" y="150" width="190" height="210" fill="url(#nightCity)"/>'
          + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{360-y}" fill="#232650"/>' for x, y, w in [(46, 260, 34), (84, 230, 28), (116, 270, 40), (160, 240, 30), (194, 280, 30)])
          + ''.join(f'<rect x="{x}" y="{y}" width="3" height="4" fill="#d6dcff" opacity=".7"/>' for x, y in [(54, 276), (60, 290), (92, 246), (124, 290), (134, 300), (168, 256), (176, 270), (200, 296)])
          + '<rect x="34" y="144" width="202" height="8" fill="#5b556a"/><rect x="132" y="150" width="6" height="210" fill="#5b556a"/><rect x="28" y="360" width="214" height="10" fill="#5b556a"/>'
          '<linearGradient id="nightCity" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a3a"/><stop offset="1" stop-color="#2c2f5c"/></linearGradient>')
    b += ('<rect x="330" y="110" width="170" height="440" fill="#5a4d5c"/><rect x="414" y="110" width="3" height="440" fill="#463b48"/><rect x="404" y="300" width="4" height="34" fill="#a89aa8"/><rect x="424" y="300" width="4" height="34" fill="#a89aa8"/>'
          '<rect x="262" y="170" width="52" height="66" fill="#2d2836"/><rect x="267" y="175" width="42" height="56" fill="#8b8faa"/><path d="M 267,231 L 285,205 L 296,218 L 309,200 L 309,231 Z" fill="#5d6488"/>'
          '<path d="M 230,470 L 330,470 L 340,560 L 220,560 Z" fill="#6e6880"/><rect x="226" y="452" width="100" height="22" rx="8" fill="#e8e4ec"/>')
    return b

def reaction(ex, x=270, face_y=770, k=.85, state='early', light='#c9d6ff'):
    # half-body reaction under the graphic: rim-lit so the dark tee reads against the dark room
    t = tawan(state, bag=False, phone=False)
    return (glow(x, face_y + 80, 200, light, .32) + f'<path d="M 0,960 L 0,900 C 140,880 400,880 540,900 L 540,960 Z" fill="#2a2633"/>'
            + person(t, 'front', x, face_y + 497 * k, k, ex))

# ---------------------------------------------------------------- 12 · BOQ with confidence
def shot12():
    b = blur(home_desk_bg(), 'dof')
    b += glow(130, 250, 140, '#9fb0ff', .25) + beam([(40, 160), (230, 160), (330, 600), (40, 600)], '#c9d2ff', .12)
    # desk lamp: warm white pool
    b += glow(440, 470, 170, '#fff1e6', .38) + beam([(420, 430), (470, 430), (540, 620), (330, 620)], '#fff3ea', .28, fade_to=(440, 600))
    t = tawan(bag=False, phone=False)
    b += person(t, 'front', 270, 905, 1.1, {'mouth': 'proud', 'lid': .3, 'look': (0, 2.2), 'brow': (-1, -1)})
    b += glow(270, 420, 150, '#c9d6ff', .25)  # laptop light on his face
    # desk top + laptop back (large foreground, from behind the screen)
    b += '<path d="M -20,600 L 560,600 L 560,960 L -20,960 Z" fill="#5c4a46"/><path d="M -20,600 L 560,600 L 560,612 L -20,612 Z" fill="#735d58"/>'
    b += ''.join(f'<path d="M -20,{640+i*50} C 200,{636+i*50} 360,{644+i*50} 560,{638+i*50}" stroke="#4e3e3b" stroke-width="1.2" fill="none"/>' for i in range(7))
    b += (shadow(270, 640, 150, 10, .6) + '<path d="M 120,470 L 420,470 L 430,612 L 110,612 Z" fill="#2c2e36"/><path d="M 120,470 L 420,470 L 421,478 L 119,478 Z" fill="#3c3f4a"/>'
          '<circle cx="270" cy="540" r="10" fill="#3a3d48"/><path d="M 110,612 L 430,612 L 440,626 L 100,626 Z" fill="#3a3d48"/>')
    # his hands on the keyboard either side
    sk = t['skin']
    b += f'<path d="M 92,604 C 88,618 98,628 112,626 L 120,604 Z" fill="{sk["b"]}"/><path d="M 448,604 C 452,618 442,628 428,626 L 420,604 Z" fill="{sk["s"]}"/>'
    # paper BOQ + calculator + lamp
    b += ('<g transform="rotate(-6 80 760)">' + shadow(80, 820, 70, 8, .5) + '<rect x="10" y="700" width="140" height="180" fill="#f3efe6"/>'
          + T(22, 722, 'BOQ · ตู้บิลท์อิน', 11, '#2a2730', 700) + ''.join(f'<rect x="22" y="{736+i*12}" width="{80-(i%3)*14}" height="3" fill="#aaa59c"/><rect x="118" y="{736+i*12}" width="20" height="3" fill="#7b7680"/>' for i in range(11)) + '</g>')
    b += ('<g transform="rotate(10 470 780)">' + shadow(470, 830, 34, 6, .5) + '<rect x="440" y="730" width="64" height="94" rx="7" fill="#3a3d46"/><rect x="448" y="740" width="48" height="18" rx="2" fill="#a9c4b2"/>'
          + T(492, 754, '300,000', 9, '#22302a', 700, 'end', EN) + ''.join(f'<rect x="{450+(i%4)*12}" y="{766+(i//4)*13}" width="8" height="8" rx="1.4" fill="#6c7280"/>' for i in range(16)) + '</g>')
    b += '<rect x="452" y="420" width="6" height="190" fill="#2b2d34"/><path d="M 420,430 L 470,410 L 480,436 L 432,452 Z" fill="#2b2d34"/><ellipse cx="456" cy="610" rx="30" ry="6" fill="#2b2d34"/>'
    return frame(b, 'night', ('ผมคำนวณต้นทุนไว้หมดแล้ว', 'I had all the costs worked out.'), overlay=rule_card(2, 'งบประมาณเป็นเพียงจินตนาการ', 92), label='ช็อต 12')

# ---------------------------------------------------------------- 13 · BOQ & Budget dashboard
def budget_rows(rows, x, y, gap=58, d0=.4):
    out = ''
    for i, (lab, val, col, note) in enumerate(rows):
        yy = y + i * gap
        out += a(d0 + i * .35, T(x, yy, lab, 15, CG, 500) + (T(x, yy + 18, note, 11, '#6f7584', 500) if note else ''), 'left')
        out += counter(x + 360, yy + 2, val, 24, col, 'end', '', ' ฿', 0, d0 + i * .35)
    return out

def shot13():
    b = blur(home_desk_bg(), 'dof2') + '<rect width="540" height="960" fill="#0e1015" opacity=".55"/>'
    g = card(40, 100, 460, 450, 'งบงานตู้บิลท์อิน · บ้านคุณนิด')
    rows = [('ยอดรับงาน', 300000, WH, ''), ('ต้นทุนหลัก', 210000, WH, 'ไม้ อุปกรณ์ ค่าแรง'), ('เงินสำรอง', 20000, '#9db8d8', 'เผื่อฉุกเฉิน'), ('กำไรที่คาดไว้', 70000, GRN, '')]
    g += budget_rows(rows, 66, 184)
    # stacked bar 300k = 210 + 20 + 70
    bx, by, bw = 66, 440, 408
    g += f'<rect x="{bx}" y="{by}" width="{bw}" height="26" rx="6" fill="#30343d"/>'
    segs = [(210, '#7e8494', 'ต้นทุน'), (20, '#9db8d8', 'สำรอง'), (70, GRN, 'กำไร')]
    x = bx
    for i, (v, col, lab) in enumerate(segs):
        w = bw * v / 300
        g += f'<rect class="grow" style="--d:{1.8+i*.3}s" x="{x:.1f}" y="{by}" width="{w:.1f}" height="26" fill="{col}"/>'
        g += a(2.2 + i * .3, T(x + w / 2, by + 48, f'{lab} {v}k', 11, col, 600, 'middle'))
        x += w
    g += a(2.8, f'<rect x="{bx}" y="{by+64}" width="190" height="26" rx="13" fill="#1f3b2e"/>' + T(bx + 95, by + 82, 'อัตรากำไร 23%', 12, GRN, 700, 'middle'))
    g += T(474, 532, 'ตัวเลขสมมติ', 10, '#6f7584', 500, 'end')
    b += reaction({'mouth': 'proud', 'lid': .3, 'look': (0, -2), 'brow': (-2, -1)}, 300)
    b += g
    return frame(b, 'night', ('แถมเผื่อเงินฉุกเฉินอีกสองหมื่น', 'plus a 20,000 baht emergency buffer.'), vig=.5, label='ช็อต 13')

# ---------------------------------------------------------------- 14 · montage: extra costs
def tile(x, y, w, h, title, amount, body):
    cid = uid('tl')
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5c5e66"/>{body}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="#2a2d35" stroke-width="3"/>'
            f'<rect x="{x+10}" y="{y+10}" width="{len(title)*9+20}" height="24" rx="12" fill="{CH}" fill-opacity=".85"/>' + T(x + 20, y + 27, title, 12, WH, 600)
            + a(0, f'<g transform="rotate(-8 {x+w-70} {y+h-34})"><rect x="{x+w-130}" y="{y+h-54}" width="118" height="36" rx="6" fill="{RED}"/>'
                   + T(x + w - 71, y + h - 30, amount, 17, '#fff', 700, 'middle', EN) + '</g>', 'pop'))

def shot14():
    b = '<rect width="540" height="960" fill="#17181e"/>'
    # 1 material price up: receipt and a price tag
    m = ('<rect x="20" y="70" width="250" height="250" fill="#8d8f96"/>' + plywood_stack(50, 280, 150, 8)
         + '<g transform="rotate(8 200 160)"><rect x="160" y="100" width="90" height="56" rx="6" fill="#f4f3f0"/><circle cx="172" cy="128" r="5" fill="#5c5e66"/>'
         + T(232, 124, '1,450', 12, '#9aa0ad', 600, 'end', EN, 'text-decoration="line-through"') + T(232, 146, '1,690', 17, RED, 700, 'end', EN) + '</g>')
    b += tile(20, 70, 250, 250, 'ค่าวัสดุขึ้น', '+18,000', m)
    # 2 delivery: courier + truck
    cr = sup.courier()
    d = ('<rect x="270" y="70" width="250" height="250" fill="#a3aab6"/>' + pickup(410, 300, .7, cargo=True)
         + person(cr, 'front', 330, 318, .4, {'mouth': 'flat'}, 172))
    b += tile(270, 70, 250, 250, 'ค่าขนส่ง', '+6,500', d)
    # 3 extra labour: worker + clock (overtime)
    e = cast.ek()
    l = ('<rect x="20" y="330" width="250" height="240" fill="#7b7f88"/>' + wall_clock(210, 400, 30, 19, 30)
         + person(e, 'front', 110, 640, .42, {'mouth': 'grin'}, 168))
    b += tile(20, 330, 250, 240, 'ค่าแรงเพิ่ม (OT)', '+12,000', l)
    # 4 rework: crooked cabinet door
    r = ('<rect x="270" y="330" width="250" height="240" fill="#9a9ca3"/><rect x="320" y="370" width="150" height="190" fill="#e9e6e1"/><rect x="324" y="374" width="70" height="182" fill="#f4f2ee"/>'
         '<g transform="rotate(7 434 380)"><rect x="398" y="374" width="70" height="182" fill="#f1eee9"/><rect x="404" y="460" width="4" height="30" fill="#9aa0ad"/></g>'
         '<path d="M 470,380 L 486,372 M 474,400 L 490,396" stroke="#e0404c" stroke-width="3"/>' + T(395, 540, 'บานไม่ได้ฉาก', 11, '#5a2a2c', 700, 'middle'))
    b += tile(270, 330, 250, 240, 'แก้งาน', '+18,500', r)
    b += reaction({'mouth': 'dry', 'lid': .45, 'look': (0, -2.5), 'brow': (-3, 1)}, 270, state='chaos', light='#e6e9f0')
    return frame(b, 'day', ('สุดท้ายเงินสำรองหมด', 'In the end, the buffer was gone,'), vig=.4, label='ช็อต 14')

# ---------------------------------------------------------------- 15 · animated cost breakdown & P/L counter
def shot15():
    b = '<rect width="540" height="960" fill="#121318"/>' + blur(home_desk_bg(), 'dof2') + '<rect width="540" height="960" fill="#0e1015" opacity=".7"/>'
    g = card(30, 80, 480, 480, 'ต้นทุนจริง')
    bx, by, bh = 60, 170, 300   # vertical scale: 0 at by+bh, 330k at by
    def Y(v): return by + bh - bh * (v - 150) / 180   # broken axis from 150k
    g += f'<path d="M {bx},{Y(300):.1f} L 480,{Y(300):.1f}" stroke="{WH}" stroke-width="1.4" stroke-dasharray="5 5"/>' + T(480, Y(300) - 6, 'ยอดรับงาน 300,000', 11, WH, 600, 'end')
    stack = [(210, '#7e8494', 'ต้นทุนหลัก', 210), (20, '#9db8d8', 'เงินสำรอง', 20), (18, '#c0565c', 'วัสดุขึ้น', 18), (6.5, '#c0565c', 'ขนส่ง', 6.5),
             (12, '#c0565c', 'ค่าแรงเพิ่ม', 12), (18.5, '#c0565c', 'แก้งาน', 18.5), (30, RED, 'อื่น ๆ', 30)]
    g += f'<path d="M {bx-8},{by+bh-6} l 8,-6 l 8,6 M {bx-8},{by+bh} l 8,-6 l 8,6" stroke="{CG}" stroke-width="1.4" fill="none"/>' + T(bx - 6, by + bh + 18, '150k', 10, CG, 500, 'start', EN)
    acc = 150
    stack[0] = (60, '#7e8494', 'ต้นทุนหลัก (210k)', 60)
    for i, (v, col, lab, _) in enumerate(stack):
        y1 = Y(acc + v); y0 = Y(acc)
        g += a(.3 + i * .25, f'<rect x="{bx}" y="{y1:.1f}" width="120" height="{y0-y1:.1f}" fill="{col}" stroke="{CH}" stroke-width="1"/>', 'up')
        if v >= 6:
            g += a(.4 + i * .25, f'<path d="M {bx+124},{(y0+y1)/2:.1f} L {bx+150},{(y0+y1)/2:.1f}" stroke="{col}" stroke-width="1.2" stroke-dasharray="3 3"/>'
                   + T(bx + 156, (y0 + y1) / 2 + 4, lab if i == 0 else f'{lab} {v:g}k', 11, col if col != '#7e8494' else CG, 600), 'left')
        acc += v
    g += a(2.2, f'<path d="M {bx-6},{Y(315):.1f} L {bx+126},{Y(315):.1f}" stroke="{RED}" stroke-width="3"/>' + T(bx + 60, Y(315) - 8, '315,000', 14, RED, 700, 'middle', EN))
    # P/L counter
    g += f'<rect x="300" y="390" width="190" height="150" rx="12" fill="#25171b" stroke="#5a2a30"/>'
    g += T(395, 420, 'กำไร / ขาดทุน', 13, '#e9c2c6', 600, 'middle')
    g += T(395, 448, 'คาดไว้ +70,000', 11, GRN, 600, 'middle', TH, 'text-decoration="line-through"')
    g += counter(395, 500, -15000, 34, RED, 'middle', '', '', 70000, 2.4)
    g += a(3.2, T(395, 526, 'ขาดทุน', 13, RED, 700, 'middle'), 'pop')
    b += reaction({'eye': 'wide', 'mouth': 'o', 'brow': (-6, -5)}, 270, light='#ffd0d4')
    b += g
    return frame(b, 'tense', ('กำไรหมด', 'the profit was gone,'), vig=.5, label='ช็อต 15')

# ---------------------------------------------------------------- 16 · paying with his own money
def shot16():
    # hardware store counter, medium shot
    bg = '<rect width="540" height="600" fill="#6f7480"/>'
    cols = ['#c4433c', '#2f6b67', '#d7b48d', '#5b6f86', '#e8e4dc', '#8a6a4b']
    for r_, y in enumerate((90, 180, 270, 360, 450)):
        bg += f'<rect x="0" y="{y}" width="540" height="7" fill="#4b4f59"/>'
        for i in range(12):
            x = 8 + i * 46 + (r_ % 2) * 14
            bg += f'<rect x="{x}" y="{y-44}" width="38" height="44" fill="{cols[(i+r_)%6]}"/><rect x="{x}" y="{y-44}" width="38" height="8" fill="#fff" opacity=".25"/>'
    b = blur(bg, 'dof2') + beam([(80, 0), (200, 0), (360, 620), (160, 620)], '#f1f5ff', .2)
    c = sup.clerk()
    b += person(c, 'front', 440, 1010, 1.0, {'mouth': 'smile', 'look': (-3, 1)}, 158)
    t = tawan(bag=True, phone=False, tape=False); t['hide_arm'] = 'R'
    k = 1.15; gy = 1060
    b += person(t, 'front', 210, gy, k, {'mouth': 'dry', 'lid': .45, 'look': (0, 2.5), 'brow': (-3, 2)})
    # counter in front of both
    b += '<path d="M -20,600 L 560,600 L 560,960 L -20,960 Z" fill="#3b3f48"/><path d="M -20,600 L 560,600 L 560,616 L -20,616 Z" fill="#575c68"/>'
    # wallet in his hands over the counter: few notes left
    sk = t['skin']
    b += (shadow(250, 600, 60, 6, .5) + '<g transform="rotate(-6 260 560)"><rect x="210" y="530" width="100" height="62" rx="6" fill="#4a3a30"/><rect x="214" y="534" width="92" height="20" rx="3" fill="#5e4b3f"/>'
          '<rect x="226" y="508" width="62" height="34" fill="#a89a8c"/><rect x="226" y="508" width="62" height="5" fill="#c8bcae"/><rect x="250" y="508" width="10" height="34" fill="#e9e1d4"/></g>'
          f'<path d="M 300,520 C 316,514 330,520 332,534 C 330,546 316,550 300,546 Z" fill="{sk["s"]}"/><path d="M 196,546 C 186,556 190,572 206,574 L 214,548 Z" fill="{sk["b"]}"/>')
    # receipt on the counter, the clerk's scanner
    b += ('<g transform="rotate(4 420 680)">' + shadow(420, 760, 50, 6, .5) + '<rect x="370" y="640" width="100" height="130" fill="#f4f2ec"/>' + T(420, 660, 'ใบเสร็จ', 11, '#3a3d46', 700, 'middle')
          + ''.join(f'<rect x="380" y="{672+i*10}" width="50" height="3" fill="#aaa59c"/><rect x="440" y="{672+i*10}" width="20" height="3" fill="#7b7680"/>' for i in range(6))
          + T(460, 750, '4,820', 13, RED, 700, 'end', EN) + '</g>')
    # counter clutter: screw bins, card terminal, hinge boxes, display of drawer slides
    for i, (x, col) in enumerate([(30, '#5b6f86'), (96, '#2f6b67'), (162, '#8a6a4b')]):
        b += shadow(x + 28, 870, 32, 5, .5) + f'<path d="M {x},820 L {x+56},820 L {x+52},870 L {x+4},870 Z" fill="{col}"/><rect x="{x}" y="820" width="56" height="8" fill="#fff" opacity=".2"/>'
        b += ''.join(f'<circle cx="{x+10+j*9}" cy="{826 + (j%2)*2}" r="2.4" fill="#c9cdd4"/>' for j in range(5))
    b += shadow(300, 900, 30, 5, .5) + '<rect x="276" y="840" width="48" height="62" rx="6" fill="#26282f"/><rect x="282" y="848" width="36" height="20" rx="2" fill="#7fc4a0"/>' + T(300, 862, '4,820', 9, '#1e3a2c', 700, 'middle', EN)
    b += ''.join(f'<rect x="{284+(j%3)*11}" y="{874+(j//3)*9}" width="8" height="6" rx="1" fill="#555a66"/>' for j in range(6))
    b += shadow(480, 930, 40, 5, .5) + '<rect x="430" y="880" width="110" height="50" fill="#b9946a"/><rect x="430" y="880" width="110" height="9" fill="#d0ad84"/>' + T(485, 912, 'รางลิ้นชัก 45cm', 10, '#4a3a2a', 700, 'middle')
    return frame(b, 'day', ('และเงินส่วนตัวก็เข้ามาร่วมลงทุน\nโดยไม่ได้รับเชิญครับ', 'and my own money joined the investment.\nUninvited.'), label='ช็อต 16')

SHOTS = [
    ('12', 'MS · ทำ BOQ อย่างมั่นใจ', 'มุมหลังจอแล็ปท็อป แสงจอส่องหน้า โคมไฟโต๊ะ กราฟิก "กฎข้อที่ 2"', shot12),
    ('13', 'Graphic · BOQ & Budget Dashboard', 'ตัวเลขนับขึ้นทีละแถว แถบสัดส่วนงอกจากซ้าย กำไรสีเขียว', shot13),
    ('14', 'Montage · ค่าใช้จ่ายงอก', '4 ช่อง ป้ายราคาแดงเด้งตามจังหวะเสียงเครื่องคิดเลข', shot14),
    ('15', 'Graphic · Cost Breakdown + P/L', 'แท่งต้นทุนสูงทะลุเส้น 300k ตัวนับ +70,000 → −15,000 สีแดง', shot15),
    ('16', 'MS · จ่ายเงินส่วนตัว', 'ตะวันควักกระเป๋าตังค์ที่เคาน์เตอร์ร้านวัสดุ ยิ้มแห้ง', shot16),
]
