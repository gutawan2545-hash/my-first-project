# Scene 02 | 14-28s : Rule 1, wake up before everyone (shots 05-11)
from scene import *
from gfx import *
from shots_s01 import site_room, tawan

def young(**kw):
    c = cast.young(); c.update(kw); return c

# ---------------------------------------------------------------- 05 · ECU alarm 05:00
def shot05():
    b = '<rect width="540" height="960" fill="#1b1d2b"/>'
    # bedroom in the dark behind: window with night-blue, wardrobe, bed edge (blurred)
    bg = ('<rect x="0" y="0" width="540" height="520" fill="#232536"/>'
          '<rect x="300" y="60" width="200" height="300" fill="#3a3f63"/><rect x="300" y="60" width="200" height="300" fill="url(#nightSky5)"/>'
          + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{360-y}" fill="#1d2040"/>' for x, y, w in [(306, 220, 40), (350, 190, 30), (384, 240, 50), (440, 200, 36)])
          + ''.join(f'<rect x="{x}" y="{y}" width="3" height="4" fill="#cdd6ff" opacity=".6"/>' for x, y in [(314, 236), (322, 250), (356, 206), (392, 258), (402, 270), (448, 214), (456, 230)]) +
          '<rect x="296" y="56" width="208" height="8" fill="#2c2e44"/><rect x="398" y="60" width="4" height="300" fill="#2c2e44"/>'
          '<rect x="20" y="40" width="200" height="460" fill="#2a2b3a"/><rect x="118" y="40" width="4" height="460" fill="#1e1f2b"/><rect x="104" y="250" width="4" height="30" fill="#5a5c70"/><rect x="132" y="250" width="4" height="30" fill="#5a5c70"/>'
          '<path d="M 0,420 L 540,400 L 540,520 L 0,520 Z" fill="#3b3e58"/>')
    bg += '<linearGradient id="nightSky5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a3a"/><stop offset="1" stop-color="#2c3060"/></linearGradient>'
    b += blur(bg, 'dof2')
    b += beam([(300, 70), (500, 70), (540, 700), (160, 760)], col='#b8c4ff', op=.16, fade_to=(360, 700))
    # nightstand top (seen from above at an angle)
    b += '<path d="M -20,250 L 560,226 L 560,960 L -20,960 Z" fill="#5a4b52"/><path d="M -20,250 L 560,226 L 560,240 L -20,264 Z" fill="#6e5d64"/>'
    b += ''.join(f'<path d="M -20,{300+i*60} C 200,{292+i*60} 360,{296+i*60} 560,{280+i*60}" stroke="#4f4248" stroke-width="1.4" fill="none"/>' for i in range(12))
    # phone with the alarm, glowing
    b += glow(250, 400, 260, '#8fa6ff', .45)
    b += ('<g transform="translate(0,-330) rotate(-8 250 770)">' + shadow(258, 900, 110, 14, .6) +
          '<rect x="150" y="610" width="200" height="320" rx="26" fill="#14151c"/><rect x="160" y="620" width="180" height="300" rx="18" fill="#1d2550"/>'
          '<rect x="160" y="620" width="180" height="300" rx="18" fill="url(#scr5)"/>'
          + T(250, 660, 'ปลุก', 13, '#c9d1ff', 500, 'middle') + T(250, 740, '05:00', 64, '#ffffff', 700, 'middle', EN)
          + T(250, 768, 'วันจันทร์ · หน้างานบ้านคุณนิด', 11, '#b7c0f2', 500, 'middle')
          + '<rect x="186" y="830" width="128" height="40" rx="20" fill="#e0404c"/>' + T(250, 856, 'หยุด', 15, '#fff', 700, 'middle')
          + '<rect x="186" y="878" width="128" height="30" rx="15" fill="#2f3768"/>' + T(250, 898, 'เลื่อน 5 นาที', 11, '#c9d1ff', 500, 'middle') + '</g>')
    b += '<linearGradient id="scr5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3370"/><stop offset="1" stop-color="#161b3e"/></linearGradient>'
    # vibration marks
    b += ''.join(f'<path d="M {x},{y-340} q 6,-6 0,-12" stroke="#c9d1ff" stroke-width="2" fill="none" opacity=".6"/>' for x, y in [(130, 700), (122, 716), (372, 690), (380, 706)])
    # props: tape measure, keys, water glass
    b += '<g transform="translate(0,-60)">' + (shadow(440, 640, 30, 5, .5) + '<rect x="412" y="600" width="50" height="50" rx="14" fill="#363944"/><rect x="412" y="600" width="50" height="16" rx="8" fill="#cf5a43"/><circle cx="437" cy="632" r="8" fill="#4a4e5c"/>'
          + '<g transform="rotate(20 90 600)"><circle cx="70" cy="600" r="12" fill="none" stroke="#9aa0aa" stroke-width="3"/><rect x="80" y="596" width="40" height="8" rx="2" fill="#b8bcc4"/><rect x="40" y="590" width="24" height="18" rx="4" fill="#2b2d36"/></g>'
          + shadow(470, 760, 30, 5, .4) + '<path d="M 450,690 L 494,690 L 490,760 L 454,760 Z" fill="#cfd8ff" opacity=".25"/><path d="M 452,720 L 492,720 L 490,760 L 454,760 Z" fill="#9fb0ff" opacity=".25"/>') + '</g>'
    # his hand reaching in from the right (sleeve of the black tee)
    sk = cast.TAWAN_SKIN
    b += '<g transform="translate(-10,-300)">' + ('<path d="M 560,610 C 500,640 440,660 392,680 L 404,716 C 452,700 510,690 560,676 Z" fill="' + sk['b'] + '"/>'
          '<path d="M 404,716 C 452,700 510,690 560,676 L 560,690 C 510,704 458,712 410,726 Z" fill="' + sk['s'] + '"/>'
          '<path d="M 392,680 C 372,686 356,694 350,704 C 356,712 372,712 380,708 L 404,716 Z" fill="' + sk['b'] + '"/>'
          '<path d="M 354,700 L 336,706 C 332,710 334,714 340,714 L 362,710 Z M 360,708 L 344,716 C 342,720 346,722 350,721 L 368,714 Z" fill="' + sk['l'] + '"/>') + '</g>'
    b += motes((300, 80, 540, 560), 50, 5, '#dfe4ff')
    ov = rule_card(1, 'ต้องตื่นก่อนทุกคน', 92)
    return frame(b, 'night', ('ถ้าช่างเข้างานแปดโมง', 'If the crew starts at eight...'), overlay=ov, label='ช็อต 05')

# ---------------------------------------------------------------- 06 · leaving home before dawn
def pickup(x, y, s=1.0, cargo=True, driver=None):
    out = shadow(x + 10 * s, y + 4, 170 * s, 12, .55)
    out += (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M -170,-30 L -170,-78 L 10,-78 L 10,-30 Z" fill="#d9dce2"/><path d="M -170,-78 L 10,-78 L 10,-72 L -170,-72 Z" fill="#eef0f3"/>'
            '<path d="M 10,-30 L 10,-118 C 30,-120 62,-118 80,-110 L 112,-78 C 140,-76 160,-70 166,-56 L 168,-30 Z" fill="#e2e5ea"/>'
            '<path d="M 20,-110 C 40,-112 62,-110 76,-104 L 100,-80 L 20,-80 Z" fill="#2b3550"/>'
            '<path d="M -176,-30 L 172,-30 L 170,-14 L -176,-14 Z" fill="#a9adb6"/><path d="M -176,-26 L 172,-26" stroke="#c9ccd3" stroke-width="2"/>'
            '<circle cx="-110" cy="-14" r="24" fill="#18191e"/><circle cx="-110" cy="-14" r="11" fill="#8d929c"/><circle cx="110" cy="-14" r="24" fill="#18191e"/><circle cx="110" cy="-14" r="11" fill="#8d929c"/>'
            '<rect x="156" y="-60" width="12" height="10" rx="2" fill="#fff6e6"/><rect x="-174" y="-66" width="6" height="16" fill="#d0403c"/>'
            '<rect x="40" y="-68" width="14" height="4" rx="1" fill="#9aa0aa"/>')
    if driver:
        out += f'<clipPath id="cab6"><path d="M 20,-110 C 40,-112 62,-110 76,-104 L 100,-80 L 20,-80 Z"/></clipPath><g clip-path="url(#cab6)">{driver}</g>'
    if cargo:
        out += ('<rect x="-166" y="-96" width="150" height="18" fill="#d7b48d"/><rect x="-166" y="-96" width="150" height="5" fill="#e6c9a5"/>'
                '<rect x="-150" y="-112" width="60" height="16" fill="#c4433c"/><rect x="-80" y="-108" width="40" height="12" fill="#e8e4dc"/>')
    return out + '</g>'

def shot06():
    b = ('<linearGradient id="dawn6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1330"/><stop offset=".6" stop-color="#29305e"/><stop offset="1" stop-color="#4a4a78"/></linearGradient>'
         '<rect width="540" height="960" fill="url(#dawn6)"/>')
    b += ''.join(f'<circle cx="{x}" cy="{y}" r=".9" fill="#dfe4ff" opacity=".5"/>' for x, y in [(40, 60), (120, 30), (230, 90), (330, 50), (470, 80), (510, 30), (400, 140)])
    # row of townhouses, one with lights on (his home), gate open
    th = ''
    for i, x in enumerate((-60, 120, 300, 480)):
        on = i == 1
        th += (f'<rect x="{x}" y="250" width="176" height="360" fill="#2c2f4a"/><rect x="{x}" y="240" width="176" height="14" fill="#3a3d5c"/>'
               f'<rect x="{x+20}" y="290" width="136" height="90" fill="{"#e9dfe0" if on else "#1d2038"}"/><rect x="{x+86}" y="290" width="4" height="90" fill="#2c2f4a"/>'
               f'<rect x="{x}" y="400" width="176" height="10" fill="#3a3d5c"/><rect x="{x+10}" y="430" width="156" height="180" fill="#23253c"/>'
               + ''.join(f'<rect x="{x+12+j*10}" y="430" width="3" height="180" fill="#4a4d6a"/>' for j in range(16) if not on or j > 11))
    b += blur(th)
    b += glow(195, 335, 140, '#fff0ea', .35)
    # street lamp with beam and dust
    b += '<rect x="470" y="200" width="6" height="440" fill="#1d1f30"/><path d="M 476,206 C 470,190 450,186 430,190 L 428,198 L 446,198 Z" fill="#1d1f30"/><rect x="418" y="196" width="30" height="6" rx="3" fill="#f3f1ff"/>'
    b += glow(433, 200, 110, '#e8ecff', .5) + beam([(420, 200), (446, 200), (530, 640), (330, 640)], col='#e6eaff', op=.22, fade_to=(430, 640))
    b += motes((340, 210, 530, 640), 50, 9, '#eef0ff')
    # road
    b += '<rect y="610" width="540" height="350" fill="#2a2b3d"/><rect y="610" width="540" height="10" fill="#3a3b52"/>' + ''.join(f'<rect x="{x}" y="780" width="60" height="6" fill="#7c7e94" opacity=".6"/>' for x in (-20, 120, 260, 400))
    # driver: Tawan side profile inside the cab
    t = tawan(bag=False, phone=False)
    drv = f'<g transform="translate(56,-104) scale(.3)">{rig.figure(t, "side", {"mouth": "neutral", "lid": .35})}</g>'
    b += pickup(250, 690, 1.25, driver=drv)
    # headlight beams to the right
    b += beam([(458, 615), (470, 615), (560, 560), (560, 700)], col='#fff4ea', op=.55, fade_to=(560, 640))
    b += glow(462, 620, 50, '#fffaf0', .9)
    b += '<rect x="420" y="660" width="140" height="40" fill="#fff4ea" opacity=".08" filter="url(#soft)"/>'
    return frame(b, 'dawn', ('คุณต้องถึงเจ็ดโมง', 'you need to be there by seven,'), tag='05:40', label='ช็อต 06')

# ---------------------------------------------------------------- 07 · montage: store, loading, opening the site
def shot07():
    # band A: hardware store aisle
    A = ('<rect width="540" height="300" fill="#6f7480"/>'
         + ''.join(f'<rect x="0" y="{y}" width="540" height="6" fill="#4b4f59"/>' for y in (60, 130, 200, 270)))
    cols = ['#c4433c', '#2f6b67', '#d7b48d', '#5b6f86', '#e8e4dc', '#8a6a4b']
    for r_, y in enumerate((60, 130, 200, 270)):
        for i in range(14):
            x = 6 + i * 38 + (r_ % 2) * 10
            A += f'<rect x="{x}" y="{y-34}" width="32" height="34" fill="{cols[(i+r_)%6]}"/><rect x="{x}" y="{y-34}" width="32" height="7" fill="#fff" opacity=".25"/><rect x="{x+8}" y="{y-20}" width="16" height="8" fill="#f4f3f0" opacity=".85"/>'
    A = blur(A)
    A += '<rect x="0" y="0" width="540" height="310" fill="#e8eef8" opacity=".08"/>' + beam([(60, 0), (160, 0), (300, 310), (120, 310)], '#f1f5ff', .2)
    t = tawan(bag=False, phone=False)
    A += person(t, '34', 200, 520, .62, {'mouth': 'smile', 'look': (2, 0)})
    A += ('<g transform="translate(150,300)"><path d="M 0,0 L 70,0 L 64,40 L 6,40 Z" fill="#c4433c"/><path d="M 10,0 C 10,-26 60,-26 60,0" fill="none" stroke="#c4433c" stroke-width="4"/>'
          '<rect x="8" y="-10" width="22" height="14" fill="#9aa0aa"/><rect x="34" y="-14" width="26" height="18" fill="#e8e4dc"/></g>')
    c = sup.clerk()
    A += person(c, 'front', 440, 470, .62, {'mouth': 'talk', 'look': (-2.5, 0)}, 158)
    A += '<rect x="340" y="250" width="220" height="70" fill="#3b3f48"/><rect x="340" y="250" width="220" height="8" fill="#575c68"/>' + T(450, 292, 'เคาน์เตอร์', 11, '#c9ccd4', 500, 'middle')
    A += T(24, 286, 'ร้านวัสดุ · 06:10', 12, '#fff', 700, 'start', TH, 'stroke="#14121a" stroke-width="3" paint-order="stroke"')
    # band B: loading the pickup (side view)
    B = ('<rect y="300" width="540" height="280" fill="#8e96a6"/><rect y="310" width="540" height="200" fill="#b8c2d0"/>'
         + blur('<rect x="0" y="380" width="540" height="140" fill="#7d8494"/>' + ''.join(f'<rect x="{x}" y="400" width="80" height="110" fill="#6b7282"/>' for x in (20, 140, 260, 380))))
    B += beam([(400, 310), (540, 310), (540, 630), (300, 630)], '#fff6ee', .25)
    tt = tawan(bag=False, phone=False)
    B += person(tt, 'side', 120, 590, .4, {'mouth': 'grimace', 'eye': 'squint', 'brow': (3, -1)})
    B += pickup(230, 566, .8, cargo=True)
    B += ('<g transform="translate(124,470) scale(.85)"><rect x="-6" y="-2" width="62" height="40" fill="#b9946a"/><rect x="-6" y="-2" width="62" height="8" fill="#d0ad84"/>'
          '<path d="M 6,10 L 44,10" stroke="#8a6a46" stroke-width="2"/>' + T(25, 30, 'บานพับ ×40', 7, '#4a3a2a', 700, 'middle') + '</g>')
    B += T(24, 330, 'ขนของขึ้นรถ · 06:40', 12, '#fff', 700, 'start', TH, 'stroke="#14121a" stroke-width="3" paint-order="stroke"')
    # band C: opening the site gate
    C = '<rect y="584" width="540" height="376" fill="#56595f"/>'
    C += ''.join(f'<rect x="{x}" y="584" width="10" height="376" fill="#3c3e44"/><rect x="{x+10}" y="584" width="20" height="376" fill="#4a4d54"/>' for x in range(0, 540, 30))
    C += beam([(0, 584), (200, 584), (380, 960), (0, 960)], '#fff6ee', .22)
    tc = tawan(bag=True, phone=False); tc['hide_arm'] = 'L'
    k = .9; gy = 1240
    C += person(tc, 'front', 300, gy, k, {'mouth': 'neutral', 'look': (-3, 2), 'lid': .2})
    C += (f'<g transform="translate(300,{gy-497*k:.1f}) scale({k})">'
          f'<path d="M -48,70 C -60,90 -64,130 -58,170 L -44,172 C -42,140 -40,100 -36,78 Z" fill="{tc["skin"]["b"]}"/>'
          f'<path d="M -58,170 L -44,172 C -60,172 -90,168 -110,160 L -108,148 C -90,154 -70,158 -56,160 Z" fill="{tc["skin"]["b"]}"/>'
          f'<path d="M -52,64 C -60,72 -62,90 -60,110 L -42,116 C -40,96 -40,80 -38,70 Z" fill="{tc["shirt"]["l"]}"/>'
          '<rect x="-150" y="140" width="40" height="32" rx="4" fill="#c4a24a"/><path d="M -140,140 C -140,118 -120,118 -120,140" fill="none" stroke="#9aa0aa" stroke-width="5"/>'
          '<rect x="-112" y="150" width="20" height="5" fill="#b8bcc4"/></g>')
    C += T(24, 940, 'เปิดหน้างาน · 07:00', 12, '#fff', 700, 'start', TH, 'stroke="#14121a" stroke-width="3" paint-order="stroke"')
    b = (f'<clipPath id="bA"><rect width="540" height="306"/></clipPath><clipPath id="bB"><rect y="304" width="540" height="272"/></clipPath><clipPath id="bC"><rect y="584" width="540" height="376"/></clipPath>'
         f'<rect width="540" height="960" fill="#0d0f14"/><g clip-path="url(#bA)">{A}</g><g clip-path="url(#bB)">{B}</g><g clip-path="url(#bC)">{C}</g>')
    return frame(b, 'day', ('เพราะต้องเปิดบ้าน เตรียมของ\nและจัดการทุกอย่างให้พร้อม', 'because you have to open the house, prep materials\nand get everything ready.'), vig=.4, label='ช็อต 07')

# ---------------------------------------------------------------- 08 · graphic: animated timeline
def shot08():
    b = blur(site_room() + beam([(330, 175), (480, 175), (420, 900), (60, 900)], '#fff6ee', .3), 'dof2')
    b += '<rect width="540" height="960" fill="#0f1116" opacity=".55"/>'
    g = card(60, 110, 420, 440, 'ตารางเช้าวันทำงาน')
    rows = [('05:00', 'ตื่นนอน', 'alarm'), ('06:00', 'ซื้ออุปกรณ์', 'cart'), ('07:00', 'เตรียมหน้างาน', 'key'), ('08:00', 'ช่างเริ่มงาน', 'helmet')]
    g += f'<path class="draw" style="--len:300;--d:.2s" d="M 160,196 L 160,492" stroke="{CG}" stroke-width="2" stroke-dasharray="300" fill="none"/>'
    for i, (tm, lab, ic) in enumerate(rows):
        y = 200 + i * 96; last = i == 3
        col = '#ffd84a' if last else WH
        g += a(.4 + i * .45, f'<circle cx="160" cy="{y}" r="13" fill="{CH2}" stroke="{col}" stroke-width="2.4"/>' + icon(ic, 160, y, col, .62)
               + T(92, y + 8, tm, 22, col, 700, 'middle', EN) + T(190, y + 2, lab, 19, col, 600)
               + (T(190, y + 26, 'ตามแผน…', 12, CG, 500) if last else T(190, y + 26, f'+{(i+1)} ชม. ก่อนช่าง' if i < 3 else '', 12, CG, 500)), 'left')
    b += g
    return frame(b, 'day', ('ถ้าช่างเข้าแปดโมง คุณต้องถึงเจ็ดโมง', 'Crew at eight means you at seven.'), vig=.5, label='ช็อต 08')

# ---------------------------------------------------------------- 09 · everything ready, waiting
def shot09():
    b = site_room()
    b += window(330, 170, 150, 170, sky='#e9eef4', frame='#b4b3b0', bars=1, view='<rect x="330" y="290" width="150" height="50" fill="#a8b6a2"/>')
    b += beam([(330, 175), (480, 175), (430, 860), (90, 860)], '#fff6ee', .3, fade_to=(280, 800))
    b += wall_clock(200, 200, 22, 8, 20)
    # neat set-up: tools lined on a mat, boards stacked, 4 iced coffees on a work table
    b += '<path d="M 40,700 L 250,700 L 270,760 L 20,760 Z" fill="#3c4250"/>'
    for i, (fn, x) in enumerate([(drill, 70), (toolbox, 140), (drill, 200)]):
        b += fn(x, 748, .7)
    b += plywood_stack(320, 560, 170, 9)
    b += sawhorse(120, 600, .9) + sawhorse(200, 600, .9) + '<rect x="70" y="548" width="180" height="10" fill="#d7b48d"/>'
    for i in range(4):
        x = 90 + i * 40
        b += f'<path d="M {x},548 L {x+20},548 L {x+18},516 L {x+2},516 Z" fill="#d8c8b4" opacity=".85"/><path d="M {x+2},528 L {x+18},528 L {x+17},516 L {x+3},516 Z" fill="#7a5040" opacity=".8"/><rect x="{x+12}" y="500" width="2.4" height="20" fill="#3fae7a"/>'
    b += text(170, 572, 'กาแฟเย็น ×4', 9, '#3a3d46', 700, 'middle')
    t = tawan(phone=False); t['hide_arm'] = 'L'
    k = .95
    b += person(t, 'front', 300, 880, k, {'mouth': 'neutral', 'look': (-3, 0), 'lid': .15})
    # raised arm checking the watch / phone
    b += f'<g transform="translate(300,{880-497*k:.1f}) scale({k})">' + \
         f'<path d="M -48,70 C -60,90 -64,130 -58,170 L -44,172 C -42,140 -40,100 -36,78 Z" fill="{t["skin"]["b"]}"/>' + \
         f'<path d="M -58,170 L -44,172 C -30,170 -6,166 8,162 L 6,150 C -12,154 -36,158 -56,160 Z" fill="{t["skin"]["b"]}"/>' + \
         '<rect x="-6" y="142" width="16" height="26" rx="3" fill="#1b1d25"/><rect x="-4" y="144" width="12" height="22" rx="2" fill="#33405e"/>' + \
         f'<path d="M -52,64 C -60,72 -62,90 -60,110 L -42,116 C -40,96 -40,80 -38,70 Z" fill="{t["shirt"]["l"]}"/></g>'
    b += motes((90, 180, 480, 860), 80, 13)
    return frame(b, 'day', None, tag='08:20 · ยังไม่มีใครมา', label='ช็อต 09')

# ---------------------------------------------------------------- 10a / 10b · the call
def shot10a():
    b = blur(site_room() + beam([(330, 175), (480, 175), (420, 900), (60, 900)], '#fff6ee', .3) + plywood_stack(320, 560, 170, 9), 'dof2')
    t = tawan(phone=False); t['hide_arm'] = 'L'
    k = 1.7; gy = 1100
    b += person(t, 'front', 290, gy, k, {'mouth': 'talk', 'look': (-2, 0), 'brow': (-2, 0)})
    b += f'<g transform="translate(290,{gy-497*k:.1f}) scale({k})">{arm_to_ear(t)}</g>'
    b += motes((300, 120, 540, 700), 40, 21)
    return frame(b, 'day', ('ตะวัน: พี่ถึงไหนแล้วครับ?', 'Tawan: Where are you now?'), label='ช็อต 10a')

def shot10b():
    # worker at home: front porch, motorbike, potted plants, relaxed morning
    b = ('<rect width="540" height="960" fill="#9aa4ae"/>'
         + blur('<rect x="0" y="0" width="540" height="560" fill="#b9b4ae"/>' + ''.join(f'<rect x="{x}" y="0" width="8" height="560" fill="#8f8a84"/>' for x in range(30, 540, 60))
                + '<rect x="320" y="120" width="180" height="200" fill="#d9e2ea"/><rect x="320" y="120" width="180" height="200" fill="#c9d6c9" opacity=".5"/>'
                + '<path d="M 40,560 C 40,500 120,470 160,470 L 220,470 L 230,560 Z" fill="#2c2f36"/><circle cx="70" cy="560" r="36" fill="#18191e"/><circle cx="210" cy="560" r="36" fill="#18191e"/>'
                + '<ellipse cx="460" cy="520" rx="50" ry="40" fill="#4d7357"/><rect x="440" y="540" width="40" height="40" fill="#a0583e"/>', 'dof2'))
    b += beam([(300, 0), (460, 0), (540, 600), (260, 600)], '#fff6ee', .3)
    b += '<rect y="560" width="540" height="400" fill="#8c8681"/><rect y="560" width="540" height="10" fill="#76706b"/>'
    # plastic chair
    b += ('<path d="M 186,380 C 186,340 354,340 354,380 L 350,560 L 190,560 Z" fill="#3a7cc0"/><path d="M 186,380 C 186,352 220,344 250,344 L 230,560 L 190,560 Z" fill="#4a8cd0"/>'
          + ''.join(f'<rect x="210" y="{y}" width="120" height="7" rx="3" fill="#2a5f98"/>' for y in (380, 400, 420))
          + '<path d="M 160,560 L 380,560 L 372,600 L 168,600 Z" fill="#2f6aa8"/>')
    y = young(); y['hide_arm'] = 'L'
    k = 1.25; gy = 1060
    b += person(y, 'front', 270, gy, k, {'mouth': 'talk', 'lid': .45, 'brow': (-2, 0)}, 178)
    b += f'<g transform="translate(270,{gy-497*k*178/174:.1f}) scale({k*178/174:.4f})">{arm_to_ear(y)}</g>'
    # his left hand holds a bag of iced tea, very relaxed
    b += '<path d="M 350,520 L 380,520 L 376,570 L 354,570 Z" fill="#d88a4a" opacity=".85"/><rect x="366" y="496" width="2.4" height="28" fill="#e0404c"/>'
    b += motes((260, 20, 540, 560), 40, 31)
    return frame(b, 'day', ('ช่าง: ลูกพี่ครับ\nวันนี้ผมขอหยุดนะ', 'Worker: Boss,\nI\'m taking today off.'), label='ช็อต 10b')

# ---------------------------------------------------------------- 11 · alone on the site
def shot11():
    b = site_room(vp=(270, 420), back=(60, 160, 480, 600))
    b += window(300, 220, 150, 170, sky='#e9eef4', frame='#b4b3b0', bars=1, view='<rect x="300" y="340" width="150" height="50" fill="#a8b6a2"/>'
                + '<path d="M 330,260 q 6,-6 12,0 q 6,-6 12,0" stroke="#3a3d46" stroke-width="2" fill="none"/><path d="M 380,240 q 5,-5 10,0 q 5,-5 10,0" stroke="#3a3d46" stroke-width="2" fill="none"/>')
    b += beam([(300, 225), (450, 225), (420, 920), (80, 920)], '#fff6ee', .32, fade_to=(260, 860))
    b += plywood_stack(320, 600, 140, 9) + sawhorse(140, 620, .8) + '<rect x="96" y="574" width="90" height="8" fill="#d7b48d"/>'
    for i in range(4):
        x = 104 + i * 18
        b += f'<path d="M {x},574 L {x+12},574 L {x+11},556 L {x+1},556 Z" fill="#d8c8b4" opacity=".85"/>'
    # stand fan, spinning (motion blur)
    b += ('<rect x="447" y="520" width="6" height="110" fill="#d9dce2"/><ellipse cx="450" cy="632" rx="26" ry="6" fill="#c9ccd3"/>'
          '<circle cx="450" cy="500" r="40" fill="#e9ecf0" opacity=".5"/><circle cx="450" cy="500" r="40" fill="none" stroke="#c9ccd3" stroke-width="2"/>'
          '<g filter="url(#soft2)" opacity=".7"><ellipse cx="450" cy="500" rx="34" ry="34" fill="#b8c2d0" opacity=".5"/></g><circle cx="450" cy="500" r="7" fill="#5b6f86"/>')
    t = tawan(phone=True)
    b += person(t, 'front', 250, 760, .55, {'mouth': 'flat', 'eye': 'open', 'lid': .3})
    b += motes((80, 230, 450, 920), 90, 17)
    return frame(b, 'day', None, tag='เสียงพัดลม · เสียงนก', label='ช็อต 11')

SHOTS = [
    ('05', 'ECU · นาฬิกาปลุก 05:00', 'กราฟิก "กฎข้อที่ 1" สไลด์เข้าพร้อมเสียงปลุก มือเอื้อมเข้ามาปิด', shot05),
    ('06', 'Wide · ออกจากบ้านตอนฟ้ายังมืด', 'กระบะขนของ ไฟหน้ารถส่อง ฝุ่นในแสงไฟถนน', shot06),
    ('07', 'Montage 3 จังหวะ', 'ร้านวัสดุ → ขนของขึ้นรถ → เปิดประตูหน้างาน ตัดตามจังหวะดนตรี', shot07),
    ('08', 'Graphic · Animated Timeline', 'เส้นเวลาวาดลง ไอคอนทยอยขึ้นทีละแถว 08:00 เน้นสีเหลือง', shot08),
    ('09', 'Wide · เตรียมพร้อมทุกอย่าง', 'ของจัดเรียบ กาแฟเย็นสี่แก้ว นาฬิกา 08:20 ตะวันดูมือถือ', shot09),
    ('10a', 'MCU · ตะวันโทร', 'กล้องอยู่ที่ตะวันตอนเขาพูด', shot10a),
    ('10b', 'MCU · ช่างหนุ่มรับสาย', 'ตัดไปที่ช่างตอนเขาพูด นั่งเก้าอี้พลาสติกหน้าบ้าน ถือชาเย็น', shot10b),
    ('11', 'Wide · ยืนนิ่งคนเดียว', 'ดนตรีหยุด เหลือเสียงพัดลมกับนก ค้างภาพ 2 วินาที', shot11),
]
