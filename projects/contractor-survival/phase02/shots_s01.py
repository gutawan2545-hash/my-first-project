# Scene 01 | 00-14s : the start of the disaster (shots 01-04)
from scene import *

def tawan(state='early', **kw):
    c = cast.tawan(state); c.update(kw); return c

# ---------------------------------------------------------------- shot 01 · interior studio, morning
def shot01():
    b = room(vp=(300, 380), back=(40, 90, 500, 548), wall='#a9a3ad', wall_l='#bdb7c0', wall_s='#8e8894',
             floor='#7d6f69', floor_line='#6d605b', ceil='#d4d0d6')
    # window, morning city
    view = ('<rect x="70" y="150" width="170" height="190" fill="url(#skyAM)"/>'
            + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{340-y}" fill="{c}"/>' for x, y, w, c in
                      [(74, 250, 30, '#9fb1c6'), (108, 222, 26, '#b2c1d2'), (138, 262, 36, '#9aabc0'), (178, 236, 24, '#a9b9cb'), (206, 270, 34, '#93a5bb')]))
    b += '<linearGradient id="skyAM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9e4f0"/><stop offset="1" stop-color="#f2ecee"/></linearGradient>'
    b += blur(window(70, 150, 170, 190, sky='#dfe8f1', frame='#f1eeec', bars=2, view=view))
    # pin board of material samples (back wall right)
    pb = '<rect x="300" y="160" width="170" height="130" fill="#d9d2c8"/><rect x="300" y="160" width="170" height="6" fill="#bfb6aa"/>'
    sw = [('#c49a6b', 0), ('#ecebe8', 1), ('#8b8d92', 2), ('#2e2f35', 3), ('#a57e5f', 4), ('#d6c3a6', 5), ('#5d5f66', 6), ('#efe6d8', 7)]
    for col, i in sw:
        x = 312 + (i % 4) * 38; y = 176 + (i // 4) * 50
        pb += f'<rect x="{x+2}" y="{y+3}" width="30" height="40" fill="#000" opacity=".18"/><rect x="{x}" y="{y}" width="30" height="40" fill="{col}"/><circle cx="{x+15}" cy="{y+4}" r="2" fill="#c33c3c"/>'
    pb += '<path d="M 312,282 L 462,282" stroke="#bfb6aa"/>'
    b += blur(pb)
    # shelf with a white massing model + plant
    b += blur('<rect x="290" y="330" width="190" height="7" fill="#e7e3de"/><rect x="290" y="337" width="190" height="3" fill="#b9b3ad"/>'
              '<rect x="300" y="300" width="40" height="30" fill="#f4f2ee"/><rect x="330" y="285" width="26" height="45" fill="#e9e6e1"/><rect x="300" y="300" width="12" height="30" fill="#d9d5cf"/>'
              '<rect x="400" y="306" width="18" height="24" rx="3" fill="#b6987c"/><path d="M 409,306 C 398,290 392,284 384,282 M 409,306 C 412,288 420,280 430,276 M 409,306 C 406,292 410,282 412,272" stroke="#5f8064" stroke-width="5" stroke-linecap="round" fill="none"/>'
              '<rect x="440" y="304" width="26" height="26" fill="#2e2f35"/><rect x="444" y="308" width="18" height="18" fill="#c9cdd4"/>')
    # beam from window across the room
    b += beam([(80, 160), (240, 160), (520, 640), (300, 700)], col='#fff3ea', op=.30, fade_to=(380, 640))
    # Tawan seated behind the desk
    t = tawan(bag=False, phone=False)
    b += shadow(300, 470, 90, 40, .35)
    b += '<path d="M 228,420 C 228,380 372,380 372,420 L 376,560 L 224,560 Z" fill="#2c2b33"/><path d="M 228,420 C 228,394 260,386 280,386 L 270,560 L 224,560 Z" fill="#3a3942"/>'
    b += person(t, 'front', 300, 849, 0.95, {'mouth': 'smile', 'look': (-2.2, 1.2), 'brow': (-2, -1)})
    # desk (oak top in perspective) + front
    b += ('<path d="M -20,548 L 560,548 L 560,604 L -20,604 Z" fill="#b38d6b"/><path d="M -20,548 L 560,548 L 560,556 L -20,556 Z" fill="#c9a682"/>'
          '<rect x="-20" y="604" width="580" height="12" fill="#7d5f46"/><rect x="-20" y="616" width="580" height="344" fill="#3b3440"/>'
          '<rect x="-20" y="616" width="580" height="40" fill="#2a2530" opacity=".6"/>')
    # monitor (angled to him, CAD plan visible), keyboard, hands
    cad = ''.join(f'<path d="{d}" stroke="#d7e6ff" stroke-width="1" fill="none" opacity=".85"/>' for d in
                  ['M 52,402 L 168,394 L 172,470 L 56,478 Z', 'M 52,432 L 110,428 L 112,476', 'M 110,428 L 170,424', 'M 132,396 L 134,426',
                   'M 64,410 L 92,408 L 93,424 L 65,426 Z', 'M 140,440 L 160,439 L 161,460 L 141,461 Z'])
    b += (shadow(115, 548, 70, 6, .5) + '<path d="M 40,388 L 184,378 L 188,486 L 44,496 Z" fill="#17181e"/>'
          '<path d="M 46,394 L 180,384 L 183,480 L 49,489 Z" fill="#1f3354"/>' + cad +
          '<path d="M 100,494 L 130,492 L 134,540 L 96,542 Z" fill="#26272e"/><path d="M 80,540 L 150,536 L 152,548 L 78,550 Z" fill="#2e2f36"/>'
          + glow(115, 440, 120, '#a9c8ff', .28))
    b += ('<path d="M 230,566 L 372,566 L 378,584 L 224,584 Z" fill="#2c2d34"/><path d="M 232,568 L 370,568 L 372,572 L 230,572 Z" fill="#43454e"/>'
          + ''.join(f'<rect x="{236+i*11}" y="575" width="8" height="5" rx="1" fill="#3b3d46"/>' for i in range(12)))
    sk = t['skin']
    for hx in (252, 348):
        b += f'<path d="M {hx-14},560 C {hx-16},572 {hx-6},580 {hx+4},578 C {hx+14},576 {hx+14},566 {hx+10},560 Z" fill="{sk["b"] if hx<300 else sk["s"]}"/>'
    # mug, sketch roll, scale ruler on desk
    b += (shadow(470, 566, 22, 4, .5) + '<rect x="452" y="532" width="34" height="36" rx="4" fill="#ecebe8"/><rect x="474" y="532" width="12" height="36" fill="#c9c6c0"/>'
          '<path d="M 486,540 C 498,540 498,558 486,558" stroke="#ecebe8" stroke-width="5" fill="none"/>'
          '<path d="M 400,570 L 520,560 L 522,568 L 402,578 Z" fill="#f4f1ea"/><path d="M 404,574 L 516,565" stroke="#7d8aa6" stroke-dasharray="3 4"/>')
    # foreground plant, blurred
    b += blur('<path d="M 560,420 C 500,440 470,500 480,580 C 510,520 530,480 560,470 Z" fill="#3f5f48"/>'
              '<path d="M 560,520 C 520,520 488,560 486,640 C 520,600 540,580 560,576 Z" fill="#4d7357"/>', 'dof2')
    b += motes((90, 170, 520, 640), 70, 11, avoid=(240, 260, 360, 420))
    return frame(b, 'day', ('สวัสดีครับ ผมชื่อตะวัน\nเรียนจบอินทีเรียมา', "Hi, I'm Tawan.\nI studied interior design."), label='ช็อต 01')

# ---------------------------------------------------------------- shot 02 · family, debt, night
def shot02():
    b = room(vp=(270, 420), back=(20, 110, 520, 642), wall='#6a6170', wall_l='#766c7b', wall_s='#594f5f',
             floor='#4b4247', floor_line='#3e3639', ceil='#3a343c', planks=False, floor_tiles=True)
    # fluorescent tube on wall, cool white
    b += '<rect x="200" y="140" width="140" height="10" rx="4" fill="#f4f6fb"/><rect x="196" y="148" width="148" height="5" fill="#8a8590"/>'
    b += glow(270, 150, 230, '#e4ecff', .35)
    b += beam([(200, 152), (340, 152), (470, 560), (70, 560)], col='#eef2ff', op=.18, fade_to=(270, 560))
    # wall: family photo, calendar, clock, doorway with Tawan
    bg = ('<rect x="56" y="186" width="74" height="56" fill="#3b3138"/><rect x="61" y="191" width="64" height="46" fill="#a99a94"/>'
          '<circle cx="80" cy="208" r="7" fill="#7a6058"/><circle cx="96" cy="206" r="7" fill="#6a5048"/><circle cx="110" cy="212" r="5" fill="#8a6a5a"/>'
          '<rect x="72" y="214" width="46" height="23" fill="#7f8a96"/>'
          '<rect x="420" y="180" width="56" height="74" fill="#ece8e0"/><rect x="420" y="180" width="56" height="16" fill="#b5463f"/>'
          + ''.join(f'<rect x="{424+(i%7)*7.4:.1f}" y="{202+(i//7)*9}" width="5" height="5" fill="#c9c3b8"/>' for i in range(35)) +
          '<circle cx="434" cy="211" r="5" fill="none" stroke="#b5463f" stroke-width="1.4"/>'
          + wall_clock(380, 200, 20, 23, 40))
    # doorway, Tawan half-visible, worried
    bg += '<rect x="206" y="270" width="128" height="372" fill="#221e27"/><rect x="200" y="264" width="140" height="8" fill="#4a404c"/><rect x="200" y="264" width="6" height="378" fill="#4a404c"/><rect x="334" y="264" width="6" height="378" fill="#4a404c"/>'
    bg += '<path d="M 206,642 L 334,642 L 334,600 L 206,620 Z" fill="#2e2832"/>'
    t = tawan(bag=False, phone=False)
    bg += f'<g clip-path="url(#door02)">{person(t, "front", 270, 640, 0.6, {"mouth": "flat", "brow": (-4, 1), "lid": .2})}</g>'
    bg += '<clipPath id="door02"><rect x="206" y="270" width="128" height="372"/></clipPath><rect x="206" y="270" width="40" height="372" fill="#0f0d12" opacity=".5"/>'
    b += blur(bg)
    # parents at the table
    f = cast.father(); m = cast.mother()
    b += person(f, '34', 118, 860, 0.98, {'mouth': 'flat', 'look': (2, 2.4), 'lid': .4, 'brow': (-4, 2)}, 168)
    b += person_flip(m, '34', 428, 880, 0.98, {'mouth': 'flat', 'look': (2.4, 2.4), 'brow': (-4, 2)}, 155)
    # table (dark wood) with bills, calculator
    b += ('<path d="M -40,650 L 580,650 L 620,960 L -80,960 Z" fill="#5a3f36"/><path d="M -40,650 L 580,650 L 584,662 L -42,662 Z" fill="#6e5046"/>'
          '<path d="M -80,960 L -40,650 L 60,650 L 0,960 Z" fill="#664a40" opacity=".6"/>')
    b += glow(270, 640, 300, '#dfe6ff', .12)
    papers = [(-8, 20, 690, 150, 110), (6, 360, 700, 150, 110)]
    for rot, x, y, w, h in papers:
        b += f'<g transform="rotate({rot} {x+w/2} {y+h/2})">{shadow(x+w/2, y+h, w*0.5, 8, .5)}<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f1ede4"/>'
        b += f'<rect x="{x}" y="{y}" width="{w}" height="18" fill="#dcd6ca"/>' + ''.join(f'<rect x="{x+10}" y="{y+28+i*11}" width="{w*0.6 + (i%3)*10:.0f}" height="3" fill="#a8a39a"/>' for i in range(int(h/14)-2))
        b += '</g>'
    # big bill in foreground: OVERDUE stamp
    b += ('<g transform="rotate(-3 300 830)"><rect x="210" y="760" width="190" height="140" fill="#f6f2e9"/><rect x="210" y="760" width="190" height="22" fill="#d9d2c4"/>'
          + text(222, 776, 'ใบแจ้งยอดหนี้', 11, '#4a4550', 700)
          + text(222, 806, 'ยอดค้างชำระ', 10, '#6b6670', 500) + text(390, 806, '1,280,000 ฿', 13, '#2a2730', 700, 'end')
          + text(222, 826, 'ดอกเบี้ยค้าง', 10, '#6b6670', 500) + text(390, 826, '86,400 ฿', 12, '#2a2730', 700, 'end')
          + '<g transform="rotate(-12 330 862)"><rect x="276" y="846" width="112" height="30" rx="4" fill="none" stroke="#c0313c" stroke-width="3"/>'
          + text(332, 867, 'ค้างชำระ', 16, '#c0313c', 700, 'middle') + '</g></g>')
    b += ('<g transform="rotate(8 470 840) translate(0,120)">' + shadow(470, 760, 26, 5, .5) + '<rect x="446" y="690" width="50" height="70" rx="6" fill="#3a3d46"/><rect x="452" y="697" width="38" height="14" rx="2" fill="#a9c4b2"/>'
          + text(486, 708, '1,366,400', 7.5, '#22302a', 700, 'end', 'Inter') + ''.join(f'<rect x="{454+(i%4)*9}" y="{717+(i//4)*10}" width="6" height="6" rx="1" fill="#6c7280"/>' for i in range(16)) + '</g>')
    b += '<g transform="translate(60,860) rotate(-20)"><rect x="0" y="0" width="70" height="5" rx="2" fill="#2d4f8a"/><rect x="70" y="1" width="8" height="3" fill="#c9cdd4"/></g>'
    return frame(b, 'tense', ('วันหนึ่งที่บ้านผมเป็นหนี้', 'One day, my family fell into debt.'), label='ช็อต 02')

# ---------------------------------------------------------------- shot 03 · the dream
def shot03():
    b = ('<linearGradient id="dreamSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9b6e6"/><stop offset=".55" stop-color="#e6d6e8"/><stop offset="1" stop-color="#f6e4dc"/></linearGradient>'
         '<rect width="540" height="960" fill="url(#dreamSky)"/>')
    b += blur('<ellipse cx="110" cy="150" rx="90" ry="24" fill="#fff" opacity=".7"/><ellipse cx="420" cy="110" rx="110" ry="26" fill="#fff" opacity=".6"/><ellipse cx="300" cy="200" rx="70" ry="16" fill="#fff" opacity=".5"/>', 'haze')
    # modern house: white volumes, wood slats, glass glowing
    hs = ('<rect x="40" y="300" width="300" height="250" fill="#eceae6"/><rect x="40" y="300" width="300" height="10" fill="#d4d1cc"/>'
          '<rect x="200" y="230" width="230" height="140" fill="#f4f3f0"/><rect x="200" y="230" width="230" height="10" fill="#dcd9d4"/>'
          '<rect x="420" y="230" width="10" height="320" fill="#cfccc6"/>'
          '<rect x="60" y="340" width="120" height="190" fill="#3e4256"/><rect x="64" y="344" width="112" height="182" fill="#c8b8c8"/>'
          + glow(120, 440, 90, '#fff2e6', .55) +
          ''.join(f'<rect x="{220+i*9}" y="252" width="5" height="100" fill="#9c7656"/>' for i in range(10)) +
          '<rect x="320" y="252" width="96" height="100" fill="#3e4256"/><rect x="324" y="256" width="88" height="92" fill="#cdbfd0"/>'
          '<rect x="200" y="380" width="230" height="170" fill="#e2dfda"/><rect x="250" y="410" width="60" height="140" fill="#6e5848"/>'
          '<rect x="330" y="400" width="80" height="150" fill="#3e4256"/><rect x="334" y="404" width="72" height="142" fill="#d2c5d4"/>')
    b += blur(hs)
    b += '<rect y="550" width="540" height="410" fill="#b9c2b4"/><rect y="550" width="540" height="12" fill="#a2ac9e"/><path d="M 180,560 L 120,960 L 380,960 L 300,560 Z" fill="#dcd7d2"/>'
    # car, side view, right
    car = ('<path d="M 330,600 C 340,572 372,560 410,558 L 470,558 C 498,560 520,576 532,598 L 548,606 L 550,640 L 320,640 L 318,612 Z" fill="#3d414c"/>'
           '<path d="M 350,596 C 360,578 380,570 410,568 L 440,568 L 440,598 Z" fill="#b8c2d6"/><path d="M 448,568 L 470,568 C 488,570 502,580 512,598 L 448,598 Z" fill="#a9b4ca"/>'
           '<path d="M 330,600 L 548,606 L 548,612 L 326,606 Z" fill="#5a5f6c"/>'
           '<circle cx="372" cy="640" r="20" fill="#1c1d22"/><circle cx="372" cy="640" r="9" fill="#9aa0aa"/><circle cx="500" cy="640" r="20" fill="#1c1d22"/><circle cx="500" cy="640" r="9" fill="#9aa0aa"/>')
    b += shadow(440, 660, 130, 12, .4) + car
    # money: neat stacks of 1,000 baht notes on a low plinth (viewer-left of Tawan, same place the panel sits in shot 04)
    mon = shadow(110, 820, 70, 10, .4) + '<rect x="40" y="740" width="140" height="80" fill="#e9e5df"/><rect x="40" y="740" width="140" height="8" fill="#f6f3ee"/>'
    for i in range(4):
        for j in range(3):
            x = 48 + j * 44; y = 716 - i * 12
            mon += f'<rect x="{x}" y="{y}" width="40" height="12" fill="#a89a8c"/><rect x="{x}" y="{y}" width="40" height="3" fill="#c8bcae"/><rect x="{x+16}" y="{y}" width="8" height="12" fill="#e9e1d4"/>'
    b += mon
    t = tawan()
    b += person(t, 'front', 270, 860, 1.12, {'mouth': 'grin', 'eye': 'happy', 'brow': (-4, -3), 'blush': True})
    b += glow(270, 380, 280, '#fff4f0', .25)
    # dream haze edges
    b += ('<radialGradient id="dreamEdge" cx=".5" cy=".42" r=".72"><stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#f3eaf5" stop-opacity=".9"/></radialGradient>'
          '<rect width="540" height="960" fill="url(#dreamEdge)"/>')
    return frame(b, 'dream', ('ผมเลยหันมารับงานบิลท์อิน\nเพราะคิดว่ารายได้\nน่าจะดีกว่าเงินเดือน', 'So I started taking built-in jobs,\nfiguring it would pay better than a salary.'),
                 tag='ในจินตนาการ', vig=.25, label='ช็อต 03')

# ---------------------------------------------------------------- shot 04 · match cut to the dusty site
def site_room(vp=(270, 400), back=(30, 120, 510, 540)):
    b = room(vp=vp, back=back, wall='#8c8b8f', wall_l='#9d9ca0', wall_s='#757479', floor='#6d6a68', floor_line='#5d5a58', ceil='#5f5e63', planks=False)
    bx0, by0, bx1, by1 = back
    b += f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" fill="url(#concrete)" opacity=".55"/>'
    # rough plaster patches, conduit chases, marker lines
    b += (f'<path d="M {bx0+40},{by0+60} L {bx0+40},{by1-40}" stroke="#6f6e72" stroke-width="6"/><path d="M {bx0+40},{by0+60} L {bx0+120},{by0+60}" stroke="#6f6e72" stroke-width="6"/>'
          f'<rect x="{bx0+112}" y="{by0+54}" width="18" height="14" fill="#5d5c60"/>'
          f'<path d="M {bx1-180},{by1-160} L {bx1-20},{by1-160} M {bx1-180},{by1-160} L {bx1-180},{by1-8}" stroke="#2f5fa8" stroke-width="1.4" stroke-dasharray="6 4"/>'
          + text(bx1 - 176, by1 - 166, 'ตู้ 240×60', 9, '#2f5fa8', 600))
    return b

def shot04():
    b = site_room()
    # window opening, harsh daylight
    b += window(330, 170, 150, 170, sky='#e9eef4', frame='#b4b3b0', bars=1, view='<rect x="330" y="290" width="150" height="50" fill="#a8b6a2"/><rect x="380" y="250" width="50" height="40" fill="#c9c6c0"/>')
    b += beam([(330, 175), (480, 175), (420, 900), (60, 900)], col='#fff6ee', op=.34, fade_to=(260, 820))
    b += f'<path d="M 120,700 L 380,700 L 440,900 L 40,900 Z" fill="#fff7ee" opacity=".08"/>'
    # props: leaning boards, stack, sawhorse w/ board, cables, bucket, drill
    b += blur(board_leaning(60, 300, 70, 240, face='#d7b48d') + board_leaning(90, 320, 60, 220, face='#e9e6e1', lam='#ecebe8')
              + sawhorse(420, 560, 0.9) + '<rect x="370" y="512" width="110" height="8" fill="#d7b48d"/>' + bucket(470, 560, .9) + toolbox(220, 548, .8))
    b += plywood_stack(380, 760, 150, 7)
    b += cable(-10, 840, 200, 900, '#2b2b30', 30) + drill(470, 900, 1.2)
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*0.25:.1f}" fill="#d8cbb2" opacity=".45"/>' for x, y, rx in [(80, 880, 50), (330, 930, 70), (190, 780, 30), (500, 820, 26)])
    b += '<g transform="rotate(14 120 930)"><rect x="70" y="920" width="110" height="12" fill="#c49f75"/><rect x="70" y="920" width="110" height="3" fill="#d7b48d"/></g>'
    b += '<rect x="250" y="890" width="22" height="22" rx="6" fill="#363944"/><rect x="250" y="890" width="22" height="7" rx="3" fill="#cf5a43"/><path d="M 272,906 L 330,912" stroke="#e9e4d8" stroke-width="3"/>'
    # Tawan, same framing as shot 03, now carrying a cabinet side panel (60 x 220 cm)
    t = tawan('early', phone=False); t['default'] = {}
    k = 1.12; gx, gy = 270, 860
    panel = (f'<g transform="translate({gx},{gy-497*k:.1f}) scale({k})">'
             '<g transform="rotate(-4 -120 200)"><rect x="-210" y="-40" width="170" height="500" fill="#c9a47c"/>' + ''.join(f'<path d="M {x},-40 C {x+6},100 {x-4},300 {x+3},460" stroke="#b18b64" stroke-width="1.4" fill="none" opacity=".7"/>' for x in range(-196, -50, 14)) + ''
             '<rect x="-210" y="-40" width="12" height="500" fill="#f6f4f0"/><rect x="-52" y="-40" width="12" height="500" fill="#ebe7df"/><rect x="-210" y="-40" width="170" height="8" fill="#f8f7f3"/>'
             + ''.join(f'<circle cx="-66" cy="{y}" r="3" fill="#8c6a48"/>' for y in range(-10, 450, 32)) + '</g></g>')
    b += shadow(gx - 120 * k, gy - 10, 80, 8, .4)
    b += panel
    b += person(t, 'front', gx, gy, k, {'mouth': 'dry', 'lid': .35, 'brow': (-3, 1)})
    # dust on clothes + floating dust
    b += f'<g transform="translate({gx},{gy-497*k:.1f}) scale({k})">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d8d0c2" opacity=".6"/>' for x, y, r in [(-20, 120, 3), (18, 160, 2.5), (-6, 300, 4), (24, 380, 3)]) + '</g>'
    b += motes((60, 180, 480, 900), 110, 4)
    return frame(b, 'day', ('ครับ… รายได้ดี\nแต่รายจ่ายแม่งดีกว่า', 'Yeah... the income is good.\nThe expenses are even better.'), label='ช็อต 04')

SHOTS = [
    ('01', 'Wide · ห้องทำงานอินทีเรีย', 'ตะวันนั่งเขียนแบบ แสงเช้าจากหน้าต่าง ดนตรีสร้างแรงบันดาลใจเริ่ม', shot01),
    ('02', 'Medium · บ้านตอนกลางคืน', 'พ่อแม่นั่งดูใบแจ้งหนี้ ตะวันยืนอยู่ที่ประตูด้านหลัง (โฟกัสตื้น)', shot02),
    ('03', 'Medium-wide · จินตนาการ', 'บ้าน รถ เงิน แสงฝัน ขอบภาพฟุ้ง ดนตรีขึ้นสุด', shot03),
    ('04', 'Match cut · หน้างานจริง', 'ตำแหน่งและขนาดตัวเดิมเป๊ะ เปลี่ยนเป็นแบกแผ่นข้างตู้ในห้องฝุ่น ดนตรีหยุดกะทันหัน', shot04),
]
