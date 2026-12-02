# All 48 storyboard shots. python3 shots.py  -> frames/svg/NN.svg, then node render.js frames frames/svg/*.svg
import math, os, json, random
from world import *
from palace import courtyard, WIDE, rock, shrub, lantern, frame
import palace as PL
import rooms as R
import graphics as GR
import chars as C

INTER = 'font-family="Inter, sans-serif"'
THAI = 'font-family="IBM Plex Sans Thai, sans-serif"'

def subs(th, en):
    """Thai (yellow, bold) + English (white) centred around y 712; lines split with |."""
    if not th:
        return ''
    tl = th.split('|'); el = en.split('|') if en else []
    y0 = 700 - (len(tl) - 1) * 13
    o = ''
    for i, t in enumerate(tl):
        o += f'<text x="270" y="{y0 + i*27}" text-anchor="middle" font-size="20" font-weight="700" fill="#ffd84a" stroke="#1a1020" stroke-width="4" paint-order="stroke" {THAI}>{t}</text>'
    ye = y0 + len(tl) * 27 + 2
    for i, t in enumerate(el):
        o += f'<text x="270" y="{ye + i*17}" text-anchor="middle" font-size="13" font-weight="500" fill="#ffffff" stroke="#1a1020" stroke-width="3" paint-order="stroke" {INTER}>{t}</text>'
    return o

def chip(txt):
    w = 22 + len(txt) * 8.2
    return (f'<rect x="20" y="24" width="{w:.0f}" height="30" rx="15" fill="#120e1c" fill-opacity=".8" stroke="#9a86ff" stroke-opacity=".8"/>'
            f'<text x="{20 + w/2:.0f}" y="44" text-anchor="middle" font-size="13" font-weight="600" fill="#f2eefa" {THAI}>{txt}</text>')

EYE = ('<g transform="translate(506,40)" opacity=".9"><ellipse rx="15" ry="11" fill="#7a1fff"/><path d="M -11,0 C -6,-6.5 6,-6.5 11,0 C 6,6.5 -6,6.5 -11,0 Z" fill="#05040a"/>'
       '<circle r="3" fill="#d6b0ff"/></g>')

def mcu(bg, ch, look, expr, x=270, y=330, s=2.5, tilt=0, exo=None, prop='', seated=False):
    """medium close-up: waist up (house rule: never a floating head)."""
    svg = C.seated(ch, look, expr, tilt, exo, prop) if seated else C.fig(ch, look, expr, tilt, exo, prop)
    return f'<g filter="url(#dof2)">{bg}</g><g transform="translate({x},{y}) scale({s})">{svg}</g>'

def blur(svg, f='dof'):
    return f'<g filter="url(#{f})">{svg}</g>'

# ---------------------------------------------------------------- bespoke close-ups
def lying_cu():
    o = '<rect width="540" height="960" fill="#e8d6d2"/>'
    o += ''.join(f'<path d="M {x},0 L {x+40},960" stroke="#dcc4c2" stroke-width="10" opacity=".5"/>' for x in range(-60, 600, 70))
    o += '<ellipse cx="270" cy="250" rx="230" ry="120" fill="#f4e8e4"/><ellipse cx="290" cy="270" rx="200" ry="90" fill="#e8d4d4" opacity=".6"/>'
    o += f'<g transform="translate(270,300) scale(2.6)">{C.fig("lin","A","neutral",0,dict(eye=dict(o=0.55, lid=0.42), mo="lips"))}</g>'
    o += '<path d="M -20,560 C 120,520 420,520 560,560 L 560,960 L -20,960 Z" fill="#c9a3b6"/><path d="M -20,560 C 120,520 420,520 560,560 L 560,600 C 420,566 120,566 -20,600 Z" fill="#e2c3d0"/>'
    o += ''.join(f'<path d="M {x},620 C {x+30},700 {x-10},820 {x+20},960" stroke="#b58ea2" stroke-width="2" fill="none" opacity=".6"/>' for x in range(30, 540, 80))
    o += '<path d="M 0,0 L 260,0 L 540,700 L 300,960 L 0,960 Z" fill="url(#beamG)" opacity=".6" filter="url(#haze)" style="mix-blend-mode:screen"/>' + dust(5, (40, 80, 420, 600), 22)
    return o

def table_top(kind='plan'):
    """top-down onto the wooden table (channel camera: looking straight down at things on a table)."""
    o = '<rect width="540" height="960" fill="#6a4836"/>' + ''.join(
        f'<path d="M {x},0 C {x+10},300 {x-10},600 {x+6},960" stroke="{["#5a3e30","#7a5440"][i%2]}" stroke-width="{3+i%3}" fill="none" opacity=".6"/>' for i, x in enumerate(range(-20, 560, 34)))
    def shadow(shape):
        return f'<g transform="translate(14,18)" filter="url(#sh)" opacity=".45">{shape}</g>'
    if kind == 'plan':
        paper = '<rect x="-190" y="-240" width="380" height="470" fill="#2a0e1c"/>'
        o += f'<g transform="translate(260,420) rotate(-4)">{shadow(paper)}<rect x="-190" y="-240" width="380" height="470" fill="#f3e9d2"/>'
        o += '<g stroke="#2a2230" stroke-width="3" fill="none"><path d="M -150,-200 L 150,-200 L 150,190 L 10,190"/><path d="M -150,-200 L -150,190 L -40,190"/><path d="M -110,-180 L 110,-180 L 110,-110 L -110,-110 Z"/>'
        o += '<path d="M -140,-80 L -100,-80 L -100,110 L -140,110" opacity=".8"/></g>'
        o += '<ellipse cx="60" cy="10" rx="34" ry="42" fill="none" stroke="#2a2230" stroke-width="2.4" stroke-dasharray="7 5"/>'
        o += '<path d="M 20,-60 L 60,-60" stroke="#2a2230" stroke-width="2"/><text x="60" y="16" text-anchor="middle" font-size="14" fill="#5a4a5a" ' + THAI + '>บ่อปลา</text></g>'
        # brush, ink stone, cup, and Lin Yue's hand + rolled sleeve (look B)
        o += f'<g transform="translate(430,180) rotate(20)">{shadow("<rect x=-40 y=-60 width=80 height=120 rx=10/>")}<rect x="-40" y="-60" width="80" height="120" rx="10" fill="#2e2a30"/><ellipse cx="0" cy="-20" rx="26" ry="20" fill="#121014"/></g>'
        o += '<g transform="translate(110,780)"><circle r="40" fill="#e8f1ec"/><circle r="30" fill="#bcd3c8"/><circle r="26" fill="#9fbf8a" opacity=".8"/></g>'
        o += ('<g transform="translate(380,640) rotate(-35)"><path d="M -30,0 C -30,-40 30,-40 30,0 L 30,190 L -30,190 Z" fill="#f9dcc4"/>'
              '<path d="M 6,-30 C 20,-26 30,-12 30,0 L 30,190 L 12,190 Z" fill="#ebb898"/><rect x="-36" y="120" width="72" height="90" fill="#e2d7c2"/><rect x="-36" y="120" width="72" height="16" fill="#a39079"/></g>')
        o += '<g transform="translate(330,560) rotate(-35)"><rect x="-3" y="-160" width="6" height="160" fill="#5a3a2a"/><path d="M -4,-160 L 0,-182 L 4,-160 Z" fill="#1a1418"/></g>'
    else:   # jewellery box, abacus, budget list
        box = '<rect x="-120" y="-80" width="240" height="160" rx="10" fill="#2a0e1c"/>'
        o += f'<g transform="translate(250,330) rotate(-6)">{shadow(box)}<rect x="-120" y="-80" width="240" height="160" rx="10" fill="#4a2a34"/><rect x="-108" y="-68" width="216" height="136" rx="6" fill="#9a5a6a"/>'
        r = random.Random(4)
        for i in range(9):
            x, y = r.uniform(-90, 90), r.uniform(-50, 50)
            o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(5,9):.0f}" fill="{r.choice(["#f4f1ea","#cfe6d6","#e9c3c8","#dfe7ee"])}"/>'
        o += '<path d="M -90,30 C -40,0 20,40 80,10" stroke="#e8e0d6" stroke-width="3" fill="none"/><path d="M -30,-40 l 30,-12 l 6,16 l -30,12 Z" fill="#cfe6d6"/></g>'
        o += '<g transform="translate(270,640) rotate(4)">' + shadow('<rect x="-200" y="-70" width="400" height="140" rx="6"/>') + '<rect x="-200" y="-70" width="400" height="140" rx="6" fill="#5a3a2a"/>'
        for i in range(9):
            x = -170 + i * 42
            o += f'<path d="M {x},-60 L {x},60" stroke="#c9b08a" stroke-width="3"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="#2a1a16"/>' for y in (-40, 10, 26, 42))
        o += '<path d="M -200,-24 L 200,-24" stroke="#c9b08a" stroke-width="5"/></g>'
        o += f'<g transform="translate(120,860) rotate(-8)">{shadow("<rect x=-90 y=-70 width=180 height=140/>")}<rect x="-90" y="-70" width="180" height="140" fill="#f3e9d2"/>'
        for i, t in enumerate(['ไม้ 40 ท่อน', 'กระเบื้อง 600 แผ่น', 'ผ้าลินิน 20 พับ', 'หิน 3 เกวียน']):
            o += f'<text x="-76" y="{-40 + i*26}" font-size="14" fill="#3a2a30" {THAI}>{t}</text>'
        o += '</g>'
    o += '<path d="M 0,0 L 300,0 L 120,960 L 0,960 Z" fill="url(#beamG)" opacity=".5" filter="url(#haze)" style="mix-blend-mode:screen"/>' + dust(7, (20, 60, 300, 800), 18)
    return o

def hand_door():
    o = '<rect width="540" height="960" fill="#2a1e24"/>'
    o += '<rect x="40" y="0" width="460" height="960" fill="#4a3226"/>' + ''.join(f'<rect x="40" y="{y}" width="460" height="10" fill="#3a2620"/>' for y in range(60, 960, 150))
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#c9a86a"/><circle cx="{x-2}" cy="{y-2}" r="3" fill="#f0d690"/>' for x in range(110, 500, 90) for y in (150, 300, 450, 600, 750))
    o += '<rect x="262" y="0" width="16" height="960" fill="#2a1a16"/>'
    o += '<g transform="translate(360,470)"><circle r="48" fill="none" stroke="#c9a86a" stroke-width="12"/><circle cx="0" cy="-48" r="20" fill="#a9843a"/><circle cx="-4" cy="-52" r="6" fill="#f0d690"/></g>'
    # Lin Yue's hand in a jade sleeve pushing the leaf open
    o += ('<g transform="translate(180,560) rotate(-12)"><path d="M -260,-40 L -40,-60 C -20,-60 -10,-40 -12,-20 L -10,60 L -260,80 Z" fill="#a9cfba"/><path d="M -260,40 L -10,40 L -10,60 L -260,80 Z" fill="#82ae98"/>'
          '<path d="M -40,-56 L -22,-56 L -22,62 L -40,62 Z" fill="#4f8a72"/>'
          '<path d="M -20,-30 C 20,-44 60,-40 90,-30 C 104,-26 104,-12 90,-10 L 50,-8 C 70,-6 96,0 104,8 C 112,16 104,26 92,24 L 60,20 C 76,26 92,34 92,44 C 92,54 82,56 70,52 L 40,42 C 50,50 56,60 50,66 C 44,72 30,68 20,60 C 0,46 -16,36 -20,20 Z" fill="#f9dcc4"/>'
          '<path d="M -20,20 C -16,36 0,46 20,60 C 30,68 44,72 50,66 L 40,58 C 20,48 4,36 -8,16 Z" fill="#ebb898"/></g>')
    o += '<rect x="270" y="0" width="300" height="960" fill="#f8f2e8" opacity=".12"/><path d="M 278,0 L 540,0 L 540,960 L 278,960 Z" fill="url(#beamG)" opacity=".8" filter="url(#haze)" style="mix-blend-mode:screen"/>' + dust(9, (280, 100, 520, 800), 20)
    return o

def details_grid():
    o = '<rect width="540" height="960" fill="#1b1a24"/>'
    cells = [(0, 0), (272, 0), (0, 482), (272, 482)]
    mb = GR.material_board()
    o += '<clipPath id="c0"><rect x="0" y="0" width="268" height="478"/></clipPath><clipPath id="c1"><rect x="272" y="0" width="268" height="478"/></clipPath>'
    o += '<clipPath id="c2"><rect x="0" y="482" width="268" height="478"/></clipPath><clipPath id="c3"><rect x="272" y="482" width="268" height="478"/></clipPath>'
    # linen with a tassel, wood joint, celadon cup, lantern
    o += '<g clip-path="url(#c0)"><rect width="268" height="478" fill="#efe9de"/>' + ''.join(f'<path d="M 0,{y} L 268,{y}" stroke="#e0d8ca"/>' for y in range(0, 478, 4)) + ''.join(f'<path d="M {x},0 L {x},478" stroke="#e6dfd2" stroke-width=".8"/>' for x in range(0, 268, 4))
    o += '<path d="M 60,0 C 40,160 120,300 90,478" stroke="#d6ccbb" stroke-width="22" fill="none" opacity=".6"/><path d="M 180,120 L 180,300" stroke="#5f8f80" stroke-width="4"/><path d="M 168,300 L 192,300 L 198,400 L 162,400 Z" fill="#7fae96"/><circle cx="180" cy="296" r="9" fill="#4f8a72"/></g>'
    o += '<g clip-path="url(#c1)"><rect x="272" width="268" height="478" fill="#5a3e30"/>' + ''.join(f'<path d="M 272,{y} C 340,{y-10} 420,{y+14} 540,{y}" stroke="{["#4a3226","#6a4836"][i%2]}" stroke-width="5" fill="none"/>' for i, y in enumerate(range(10, 478, 20)))
    o += '<path d="M 340,140 L 470,140 L 470,200 L 430,200 L 430,340 L 380,340 L 380,200 L 340,200 Z" fill="#7a5038"/><path d="M 380,200 L 430,200 L 430,340 L 380,340 Z" fill="#8a5e44"/><path d="M 340,140 L 470,140" stroke="#a87a5a" stroke-width="3"/></g>'
    o += '<g clip-path="url(#c2)"><rect y="482" width="268" height="478" fill="#cfd8d2"/><ellipse cx="134" cy="820" rx="110" ry="24" fill="#a9b8b0"/>'
    o += '<path d="M 60,640 C 60,800 208,800 208,640 Z" fill="#a9cfba"/><path d="M 140,646 C 150,760 190,780 208,640 Z" fill="#7fae96"/><ellipse cx="134" cy="640" rx="74" ry="16" fill="#7fae96"/><ellipse cx="134" cy="642" rx="64" ry="11" fill="#9fbf8a"/>'
    o += '<path d="M 100,600 C 96,580 110,570 106,550 M 140,600 C 136,580 150,570 146,550" stroke="#fff" stroke-width="3" fill="none" opacity=".5"/></g>'
    o += '<g clip-path="url(#c3)"><rect x="272" y="482" width="268" height="478" fill="#2a2440"/><circle cx="406" cy="720" r="150" fill="url(#lantG)"/>'
    o += '<rect x="372" y="600" width="68" height="14" fill="#4a3226"/><ellipse cx="406" cy="720" rx="70" ry="100" fill="#fff0e0"/><ellipse cx="426" cy="720" rx="40" ry="98" fill="#000" opacity=".06"/>'
    o += ''.join(f'<path d="M 340,{y} C 370,{y+4} 440,{y+4} 472,{y}" stroke="#d9b8aa" stroke-width="1.2" fill="none"/>' for y in range(650, 800, 22))
    o += '<rect x="372" y="814" width="68" height="14" fill="#4a3226"/><path d="M 406,828 L 406,900" stroke="#5f8f80" stroke-width="6"/></g>'
    return o

def cat_cushion_cu(bg):
    o = blur(bg, 'dof2')
    o += '<g transform="translate(270,640) scale(1.55)">' + PL.__dict__.get('_', '') + __import__('cat').loaf_q() + '</g>'
    return o

# ---------------------------------------------------------------- shot list
CAMS = dict(
    wide=WIDE,
    rev=dict(x=0, y=1.6, z=13.5, f=520, hy=430, yaw=math.pi),
    steps=dict(x=0.3, y=1.0, z=14.5, f=560, hy=470),
    pond=dict(x=2.6, y=0.55, z=6.4, f=520, hy=470),
    pav=dict(x=4.6, y=1.25, z=12.6, f=600, hy=470),
)
def cam(k, **over):
    d = dict(CAMS[k]); d.update(over); return Cam(**d)

def S(n, sc, t0, t1, kind, desc, spk='', th='', en='', build=None):
    return dict(n=n, sc=sc, t0=t0, t1=t1, kind=kind, desc=desc, spk=spk, th=th, en=en, build=build)

def shots():
    L = []
    pal_room = lambda **k: R.bedroom(Cam(x=-0.6, y=1.4, z=2.2, f=560, hy=470), 4, 'day', 'palace', **k)
    # ---------------- scene 1 · 0-12 s
    L.append(S(1, 'ฉาก 1 · ทะลุมิติ', 0, 3, 'CU · มุมบนลงเตียง', 'หลินเยว่นอนบนเตียงไม้ ค่อย ๆ ลืมตา แสงเช้าส่องเฉียง ฝุ่นลอย เสียงดนตรีลึกลับแว่วขึ้น',
               build=lambda: lying_cu()))
    def s2():
        c = Cam(x=-1.6, y=1.25, z=3.0, f=600, hy=470)
        return R.bedroom(c, 4, 'day', 'palace', extras=C.put_seated(c, 'lin', -2.4, 5.6, Y=0.5, look='A', expr='shock', drape='#c9a3b6'))
    L.append(S(2, 'ฉาก 1 · ทะลุมิติ', 3, 6, 'MS', 'ลุกนั่งบนเตียง มองชุดสนมและห้องแปลกตาด้วยความตกใจ ตามองซ้ายขวา', build=s2))
    def s3():
        c = Cam(x=0.4, y=1.5, z=2.2, f=520, hy=450)
        return R.bedroom(c, 4, 'day', 'palace', extras=C.put(c, 'eun', 0.9, 5.4, expr='shock', exo=dict(eye=dict(o=1, lid=0.2), br=(2, 1, 2, 1), mo='open', sweat=False), prop=C.prop_scroll(True)))
    L.append(S(3, 'ฉาก 1 · ทะลุมิติ', 6, 9, 'MS · ขันที', 'ขันทีเดินเข้ามาในห้อง คลี่ราชโองการ อ่านเสียงดังเป็นทางการ (กล้องอยู่ที่ขันทีขณะพูด)',
               'ขันที', 'ฝ่าบาทมีรับสั่ง|ให้เจ้าไปอยู่ตำหนักเย็น!', "His Majesty orders you|to the Cold Palace!", s3))
    L.append(S(4, 'ฉาก 1 · ทะลุมิติ', 9, 12, 'MCU · หลินเยว่', 'หน้างง คิ้วข้างหนึ่งยก ดนตรีหยุดกึกก่อนมุก แล้วเว้นจังหวะเงียบหลังพูด',
               'หลินเยว่', 'เดี๋ยวนะ…|ฉันเพิ่งมาถึงเอง!', 'Wait…|I just got here!',
               lambda: mcu(pal_room(), 'lin', 'A', 'confused', 270, 300, 2.5, -4, dict(mo='open'), seated=True)))
    # ---------------- scene 2 · 12-25 s
    def s5():
        inside = courtyard(Cam(x=0, y=1.6, z=-2.5, f=900, hy=310), 0, 'grey')
        return R.gate(Cam(x=0, y=1.6, z=-1.6, f=520, hy=470), 0, 'grey', 0.55, inside_view=inside)
    L.append(S(5, 'ฉาก 2 · ตำหนักเย็น', 12, 14.5, 'WS · ประตูทางเข้า', 'ประตูไม้เก่าลั่นเอี๊ยด ค่อย ๆ แง้มออก เห็นลานรกร้างข้างใน หญ้าขึ้นหน้าประตู', build=s5))
    L.append(S(6, 'ฉาก 2 · ตำหนักเย็น', 14.5, 17, 'Wide · ลานกลาง ก่อน', 'ลานกลางตำหนัก หญ้าขึ้นรก กระเบื้องหลังคาหลุด บ่อน้ำแห้ง ศาลาพัง แสงหม่นเย็น',
               build=lambda: courtyard(cam('wide'), 0, 'grey')))
    def s7():
        a = R.bedroom(Cam(x=0.2, y=1.55, z=0.5, f=470, hy=390), 0, 'day')
        b = courtyard(Cam(x=-3.8, y=2.2, z=11.6, f=520, hy=400, yaw=-1.25), 0, 'grey')
        c = courtyard(cam('pond', y=1.4, z=7.8, f=640, hy=380), 0, 'grey')
        o = '<clipPath id="m1"><rect y="0" width="540" height="316"/></clipPath><clipPath id="m2"><rect y="322" width="540" height="316"/></clipPath><clipPath id="m3"><rect y="644" width="540" height="316"/></clipPath>'
        o += f'<g clip-path="url(#m1)"><g transform="translate(0,-200)">{a}</g></g><g clip-path="url(#m2)"><g transform="translate(0,40)">{b}</g></g><g clip-path="url(#m3)"><g transform="translate(0,300)">{c}</g></g>'
        return '<rect width="540" height="960" fill="#0d0b12"/>' + o
    L.append(S(7, 'ฉาก 2 · ตำหนักเย็น', 17, 19.5, 'Montage 3 ภาพ', 'ห้องนอนฝุ่นเขรอะหยากไย่ · ผนังปีกตะวันตกร้าว หน้าต่างกระดาษขาด · บ่อแห้งดินแตก ตัดตามจังหวะดนตรีเศร้า', build=s7))
    def s8():
        c = Cam(x=1.2, y=1.3, z=13.2, f=560, hy=440)
        return courtyard(c, 0, 'grey', extras=C.put_seated(c, 'lin', 1.6, 16.7, Y=0.55, look='A', expr='sad', tilt=4))
    L.append(S(8, 'ฉาก 2 · ตำหนักเย็น', 19.5, 22.5, 'MS · บันได', 'นั่งบนบันไดหน้าตำหนัก หน้าเศร้า แล้วเริ่มเงยมองรอบ ๆ', 'ผู้บรรยาย',
               'ตำหนักเย็นคือที่ที่ไม่มีสนมคนไหน|อยากมาอยู่ แต่สำหรับนางแล้ว…', "The Cold Palace is where no consort|wants to live. But for her…", s8))
    L.append(S(9, 'ฉาก 2 · ตำหนักเย็น', 22.5, 25, 'MCU · ประกายตา', 'ตาเป็นประกาย ยิ้มกว้าง ดนตรีเปลี่ยนจากเศร้าเป็นสนุกทันที', 'หลินเยว่',
               'พื้นที่ตั้งเยอะขนาดนี้|อยู่คนเดียวเลยเหรอ?', 'All this space…|just for me?',
               lambda: mcu(courtyard(Cam(x=1.2, y=1.3, z=13.2, f=560, hy=440), 0, 'grey'), 'lin', 'A', 'idea', 270, 300, 2.5, -5, seated=True)))
    # ---------------- scene 3 · 25-40 s
    def s10():
        c = Cam(x=0.2, y=1.6, z=4.0, f=520, hy=430)
        ex = C.put(c, 'lin', -2.4, 9.5, look='B', expr='confident', prop=C.prop_rope_end()) + C.put(c, 'tao', 2.6, 11.5, expr='confused', prop=C.prop_rope_end())
        a = c.p(-2.4 + 0.12, 1.0, 9.5); b = c.p(2.6 + 0.1, 0.95, 11.5)
        ex += f'<path d="M {a[0]:.0f},{a[1]:.0f} Q {(a[0]+b[0])/2:.0f},{max(a[1],b[1])+18:.0f} {b[0]:.0f},{b[1]:.0f}" stroke="#d9b98a" stroke-width="2.2" fill="none"/>'
        return courtyard(c, 0, 'grey', extras=ex)
    L.append(S(10, 'ฉาก 3 · วางแผน', 25, 27, 'MS · วัดพื้นที่', 'หลินเยว่ (ชุดทำงาน) ขึงเชือกวัดความกว้างลาน เสี่ยวเถาถือปลายเชือกอีกด้าน งง ๆ', build=s10))
    L.append(S(11, 'ฉาก 3 · วางแผน', 27, 29, 'Top view · โต๊ะ', 'มุมบนลงโต๊ะไม้ กางกระดาษ ใช้พู่กันร่างแปลน แท่นหมึก ถ้วยชา', build=lambda: table_top('plan')))
    L.append(S(12, 'ฉาก 3 · วางแผน', 29, 32, 'กราฟิก · แปลนเดิม', 'เส้นผนังค่อย ๆ ถูกลากขึ้นทีละส่วน (Stroke Reveal) แสดงสภาพเดิมพร้อมจุดชำรุด 6 จุด', build=lambda: GR.plan_existing()))
    L.append(S(13, 'ฉาก 3 · วางแผน', 32, 35, 'กราฟิก · แบ่งโซน', 'สีโซนไหลเข้าแต่ละห้อง เส้นประ Callout ชี้ ห้องนอน ห้องนั่งเล่น มุมจิบชา สวน บ่อปลา ศาลา', 'หลินเยว่',
               'ตรงนี้ทำห้องนอน|ตรงนั้นทำสวน…', 'Bedroom here,|garden there…', lambda: GR.plan_proposed()))
    L.append(S(14, 'ฉาก 3 · วางแผน', 35, 38, 'กราฟิก · ไอโซเมตริก', 'แปลน 2 มิติยกตัวขึ้นเป็นภาพไอโซเมตริก หลังคาผ่าให้เห็นห้อง', 'หลินเยว่',
               'ส่วนตรงนี้…|ทำบ่อปลา!', 'and here…|a fish pond!', lambda: GR.iso_page()))
    def s15():
        c = Cam(x=0, y=1.4, z=7.4, f=600, hy=440)
        return courtyard(c, 0, 'grey', extras=C.put(c, 'tao', -0.75, 10.0, expr='shock', tilt=3) + C.put(c, 'lin', 0.75, 10.1, look='B', expr='confident', prop=C.prop_scroll(True)))
    L.append(S(15, 'ฉาก 3 · วางแผน', 38, 40, 'MS · สองคน', 'เสี่ยวเถาเห็นแปลนแล้วตกใจ หลินเยว่ยิ้มมั่นใจ ถือแผ่นแปลน', build=s15))
    # ---------------- scene 4 · 40-65 s
    L.append(S(16, 'ฉาก 4 · รีโนเวท', 40, 42.5, 'Top view · กล่องเครื่องประดับ', 'เปิดกล่องเครื่องประดับ ดีดลูกคิด จดรายการวัสดุ', 'ผู้บรรยาย',
               'เมื่อมีแผนแล้ว นางนำเครื่องประดับ|บางส่วนไปแลกวัสดุ…', 'With a plan, she traded|some jewelry for materials…', lambda: table_top('jewel')))
    L.append(S(17, 'ฉาก 4 · รีโนเวท', 42.5, 45, 'กราฟิก · บอร์ดวัสดุ', 'การ์ดวัสดุทยอยเลื่อนเข้าทีละใบ ไม้ กระเบื้อง ผ้าทอ หิน เครื่องเคลือบ แล้วแถบสีเรียงตาม', 'ผู้บรรยาย',
               '…และขอความช่วยเหลือ|จากคนดูแลตำหนัก', '…and asked the caretakers|for help.', lambda: GR.material_board()))
    def s18():
        c = cam('rev', z=12.0)
        plank = '<path d="M -90,40 L 110,60 L 110,74 L -90,54 Z" fill="#a8825a"/><path d="M -90,54 L 110,74 L 110,80 L -90,60 Z" fill="#7a5a3e"/>'
        ex = C.put_svg(c, C.worker(0) + plank, 'eun', 0.6, 4.2) + C.put_svg(c, C.worker(1) + plank, 'eun', -0.5, 2.6)
        return courtyard(c, 0, 'grey', extras=ex)
    L.append(S(18, 'ฉาก 4 · รีโนเวท', 45, 47, 'WS · ขนวัสดุ', 'คนดูแลตำหนักแบกไม้และกระเบื้องเดินเข้าประตู มุ่งมาหากล้อง เสียงฝีเท้า ไม้กระทบกัน', build=s18))
    def s19():
        c = Cam(x=-0.6, y=1.5, z=6.4, f=560, hy=440)
        ex = C.put(c, 'tao', 1.0, 10.2, expr='happy', prop=C.prop_broom()) + C.put(c, 'lin', -1.5, 10.8, look='B', expr='tired', tilt=6)
        return courtyard(c, 1, 'grey', extras=ex)
    L.append(S(19, 'ฉาก 4 · รีโนเวท', 47, 49, 'MS · ทำความสะอาด', 'กวาดฝุ่น ถอนหญ้า ปัดหยากไย่ ลานเริ่มโล่ง (ขั้นที่ 1) เสียงไม้กวาดเข้าจังหวะเพลง', build=s19))
    def s20():
        c = Cam(x=-3, y=3.2, z=13.5, f=520, hy=520)
        ex = C.put_svg(c, C.worker(0, 'happy'), 'eun', -4.4, 19.6, Y=1.5)
        a = c.p(-4.9, 0.45, 19.5); b = c.p(-4.1, 3.8, 19.5); a2 = c.p(-3.9, 0.45, 19.5); b2 = c.p(-3.3, 3.8, 19.5)
        lad = f'<path d="M {a[0]:.0f},{a[1]:.0f} L {b[0]:.0f},{b[1]:.0f} M {a2[0]:.0f},{a2[1]:.0f} L {b2[0]:.0f},{b2[1]:.0f}" stroke="#8a6a4a" stroke-width="4"/>'
        for k in range(1, 8):
            t = k / 8
            lad += f'<path d="M {a[0]+(b[0]-a[0])*t:.0f},{a[1]+(b[1]-a[1])*t:.0f} L {a2[0]+(b2[0]-a2[0])*t:.0f},{a2[1]+(b2[1]-a2[1])*t:.0f}" stroke="#8a6a4a" stroke-width="3"/>'
        return courtyard(c, 1, 'grey', extras=lad + ex)
    L.append(S(20, 'ฉาก 4 · รีโนเวท', 49, 51, 'MS · ซ่อมหลังคา', 'ช่างปีนบันไดเปลี่ยนกระเบื้องแผ่นที่แตกทีละแผ่น รูโหว่บนหลังคาค่อย ๆ หายไป', build=s20))
    def s21():
        c = Cam(x=-3.6, y=1.5, z=8.0, f=520, hy=450, yaw=-1.1)
        ex = C.put(c, 'lin', -6.0, 9.6, look='B', expr='confident', prop=C.prop_brush())
        newp = courtyard(c, 2, 'day')
        return (f'<clipPath id="paint"><rect x="0" y="0" width="300" height="960"/></clipPath>' + courtyard(c, 1, 'grey')
                + f'<g clip-path="url(#paint)">{newp}</g>' + '<rect x="296" y="0" width="8" height="960" fill="#ece6da" opacity=".9"/>' + ex)
    L.append(S(21, 'ฉาก 4 · รีโนเวท', 51, 53, 'MS · ทาสีผนัง', 'ทาสีผนังขาวนวลทับรอยร้าว ซีกซ้ายเสร็จแล้ว ซีกขวายังเก่า เห็นความต่างชัด', build=s21))
    def s22():
        c = Cam(x=0, y=1.3, z=12.6, f=640, hy=460)
        tbl = R.table(c, 0.0, 15.2, 0.8, 0.5, 0.75, '#5a3e30', '#8a5e44')
        ex = C.put(c, 'tao', -1.2, 16.2, expr='idea') + C.put(c, 'lin', 1.1, 16.2, look='B', expr='happy') + tbl
        ex += ''.join(f'<circle cx="{270+random.Random(i).uniform(-90,90):.0f}" cy="{560+random.Random(i+9).uniform(-20,30):.0f}" r="2" fill="#e8d6b8" opacity=".8"/>' for i in range(30))
        return courtyard(c, 2, 'day', extras=ex)
    L.append(S(22, 'ฉาก 4 · รีโนเวท', 53, 55, 'MS · ขัดเฟอร์นิเจอร์', 'ขัดโต๊ะไม้เก่า ขี้เลื่อยฟุ้งในแสง เสียงกระดาษทรายสั้น ๆ ตามจังหวะ', build=s22))
    L.append(S(23, 'ฉาก 4 · รีโนเวท', 55, 57.5, 'กราฟิก · แยกชิ้นส่วน', 'ชิ้นส่วนโต๊ะลอยแยกออก แล้วประกอบกลับทีละชั้น ขา กรอบ หน้าโต๊ะ เบาะ ชุดน้ำชา', build=lambda: GR.exploded(1.0)))
    def s24():
        c = Cam(x=-2.4, y=1.0, z=5.6, f=560, hy=470)
        ex = C.put(c, 'lin', -4.6, 9.8, look='B', expr='happy', tilt=-4) + C.put_svg(c, C.worker(1, 'neutral'), 'eun', -1.6, 11.6) + rock(c, -2.6, 9.6, 0.5, 3)
        return courtyard(c, 3, 'day', extras=ex)
    L.append(S(24, 'ฉาก 4 · รีโนเวท', 57.5, 59.5, 'Low · จัดสวน', 'วางแผ่นหินทางเดิน ปลูกต้นไม้ริมระเบียง ต้นไม้เก่าเริ่มผลิใบ (ขั้นที่ 3)', build=s24))
    def s25():
        c = cam('pond', x=2.0, z=6.8)
        bucket = '<path d="M -22,170 L 22,170 L 18,206 L -18,206 Z" fill="#8a6a4a"/><path d="M -22,170 C -10,150 10,150 22,170" stroke="#5a3e2a" stroke-width="3" fill="none"/>'
        ex = C.put(c, 'tao', 1.4, 9.0, expr='idea', prop=bucket)
        return courtyard(c, 3, 'day', extras=ex)
    L.append(S(25, 'ฉาก 4 · รีโนเวท', 59.5, 61.5, 'Low · เติมน้ำบ่อ', 'เทน้ำลงบ่อ ปล่อยปลาคาร์ป ใบบัวลอย เสียงน้ำ แล้วแขวนโคมไฟใต้ชายคา', build=s25))
    def s26():
        c = Cam(x=0.2, y=1.45, z=1.8, f=560, hy=470)
        ex = C.put(c, 'lin', 1.0, 4.6, look='B', expr='proud') + C.put(c, 'tao', -0.6, 5.0, expr='happy')
        return R.bedroom(c, 4, 'day', extras=ex)
    L.append(S(26, 'ฉาก 4 · รีโนเวท', 61.5, 63, 'MS · ตกแต่งภายใน', 'แขวนม่านผ้าโปร่ง ปูผ้าปูเตียง วางแจกันและเบาะ ห้องสว่างขึ้นทันตา', build=s26))
    def s27():
        c = Cam(x=-6.4, y=0.6, z=8.4, f=520, hy=520)
        bg = courtyard(c, 3, 'day', extras=C.put(c, 'lin', -3.0, 13.5, look='B', expr='tired') + C.put_svg(c, C.worker(0), 'eun', -1.0, 15.5))
        import cat as CAT
        return blur(bg, 'dof2') + f'<g transform="translate(250,700) scale(1.45)">{CAT.loaf_q()}</g>'
    L.append(S(27, 'ฉาก 4 · รีโนเวท', 63, 65, 'Low · ระดับแมว', 'แมวส้มเดินมานอนบนเบาะใหม่ หลับตาข้างหนึ่งแอบมอง ทั้งที่ทุกคนยังทำงานอยู่ด้านหลัง', build=s27))
    # ---------------- scene 5 · 65-85 s (Grand Reveal)
    L.append(S(28, 'ฉาก 5 · เปิดตัว', 65, 67, 'CU · มือเปิดประตู', 'มือหลินเยว่ในแขนเสื้อเขียวหยกค่อย ๆ ผลักบานประตู แสงลอดช่อง ดนตรีเริ่มก่อตัว', build=hand_door))
    L.append(S(29, 'ฉาก 5 · เปิดตัว', 67, 70, 'Wide · ลานกลาง หลัง', 'เผยลานกลางโฉมใหม่ มุมกล้องเดียวกับช็อต 6 ทางเดินหิน สวน บ่อปลา ศาลา ต้นไม้ผลิดอก',
               build=lambda: courtyard(cam('wide'), 4, 'day', extras=C.put(cam('wide'), 'lin', -0.3, 6.0, look='C', expr='proud'))))
    L.append(S(30, 'ฉาก 5 · เปิดตัว', 70, 73, 'กราฟิก · Before / After', 'เส้นแบ่งเลื่อนจากซ้ายไปขวา เทียบลานเดียวกันมุมเดียวกัน',
               build=lambda: GR.slider(courtyard(cam('wide'), 0, 'grey'), courtyard(cam('wide'), 4, 'day'), 0.5)))
    L.append(S(31, 'ฉาก 5 · เปิดตัว', 73, 75.5, 'Tracking · ห้องนั่งเล่น', 'กล้องเคลื่อนผ่านห้องนั่งเล่น ชั้นเครื่องเคลือบ หน้าต่างวงกลมมองเห็นสวน โต๊ะน้ำชากับเบาะ',
               build=lambda: R.tearoom(Cam(x=0.4, y=1.25, z=1.2, f=560, hy=480))))
    L.append(S(32, 'ฉาก 5 · เปิดตัว', 75.5, 77.5, 'WS · ห้องนอนใหม่', 'ห้องนอนใหม่ เตียงไม้ ม่านผ้าโปร่งพลิ้ว ลำแสงธรรมชาติจากหน้าต่าง (มุมเดียวกับช็อต 7 บน)',
               build=lambda: R.bedroom(Cam(x=0.2, y=1.55, z=0.5, f=470, hy=390), 4, 'day')))
    L.append(S(33, 'ฉาก 5 · เปิดตัว', 77.5, 79.5, 'CU · รายละเอียด', 'สี่ภาพตัดเร็ว ผ้าทอกับพู่ งานไม้เข้าลิ่ม ถ้วยเครื่องเคลือบ โคมไฟ', build=details_grid))
    L.append(S(34, 'ฉาก 5 · เปิดตัว', 79.5, 81.5, 'Low · ผ่านบ่อปลา', 'กล้องเลื่อนต่ำเหนือผิวน้ำ ปลาว่ายผ่าน เห็นเงาศาลาสะท้อนบนน้ำ',
               build=lambda: courtyard(cam('pond'), 4, 'day')))
    L.append(S(35, 'ฉาก 5 · เปิดตัว', 81.5, 83, 'กราฟิก · แปลน → ภาพจริง', 'แปลนบนพื้นค่อย ๆ เอียงขึ้น ผนังยกตัว แล้วละลายเป็นภาพลานจริงในช็อตถัดไป', build=lambda: GR.plan_to_persp(0.35)))
    L.append(S(36, 'ฉาก 5 · เปิดตัว', 83, 85, 'Wide · ยามเย็น', 'ตำหนักโฉมใหม่ยามเย็น โคมไฟทยอยสว่างทีละดวง ดนตรีขึ้นสุด', 'ผู้บรรยาย',
               'จากตำหนักที่ไม่มีใครอยากมาอยู่|กลายเป็นที่ที่นางไม่อยากไปไหนอีกเลย', "The palace no one wanted|became the place she never wants to leave.",
               lambda: courtyard(cam('wide'), 4, 'dusk')))
    # ---------------- scene 6 · 85-100 s
    def s37():
        c = Cam(x=0, y=1.6, z=1.0, f=560, hy=440)
        fan = '<path d="M 10,190 L -30,130 C -10,110 30,110 50,130 Z" fill="#f4e6ee"/><path d="M 10,190 L -30,130 M 10,190 L 50,130 M 10,190 L 10,118" stroke="#c98a9e" stroke-width="2"/>'
        ex = C.put_svg(c, C.concubine(0, 'happy', -6) + fan, 'lin', -1.4, 7.4) + C.put_svg(c, C.concubine(1, 'idea', 5), 'lin', 0.4, 8.6) + C.put_svg(c, C.concubine(2, 'confident'), 'lin', 1.9, 7.0)
        return R.peony_hall(c, extras=ex)
    L.append(S(37, 'ฉาก 6 · ข่าวลือ', 85, 87.5, 'MS · สนมคนอื่น', 'ในวังหลวง สนมสามคนแต่งองค์จัดเต็ม โพสท่าแย่งความสนใจ เพลงคึกคักแบบประชัน', build=s37))
    def s38():
        c = cam('pav')
        ex = C.put_seated(c, 'lin', 5.0, 16.0, Y=0.4, look='C', expr='happy', prop=C.prop_teacup()) + C.put_cat(c, 5.9, 15.4, 'happy', Y=0.4)
        return courtyard(c, 4, 'day', extras=ex)
    L.append(S(38, 'ฉาก 6 · ข่าวลือ', 87.5, 90, 'Match cut · ศาลา', 'ตัดจากท่าโพสของสนมมาที่หลินเยว่ในท่าเดียวกัน แต่กำลังจิบชา กินขนม เล่นกับแมว', build=s38))
    def s39():
        c = cam('pond', x=4.4, z=6.4, y=0.7)
        return courtyard(c, 4, 'day', extras=C.put(c, 'lin', 6.0, 11.0, look='C', expr='happy', tilt=-5, prop=C.prop_fishfood()))
    L.append(S(39, 'ฉาก 6 · ข่าวลือ', 90, 92, 'Low · ให้อาหารปลา', 'โปรยอาหารปลาริมบ่อ ปลาคาร์ปว่ายมารวมกัน ยิ้มอย่างมีความสุข', build=s39))
    def s40():
        c = cam('rev', z=9.4, f=600)
        return courtyard(c, 4, 'day', extras=C.put(c, 'eun', 0.3, 4.2, expr='deadpan', exo=dict(eye=dict(o=1.2, ir=0.72), br=(-4, -3, -4, -3), mo='gasp')))
    L.append(S(40, 'ฉาก 6 · ข่าวลือ', 92, 94, 'MS · ขันทีอึ้ง', 'ขันทีก้าวเข้าประตูมา หยุดชะงัก ตาโต ปากอ้า แส้ปัดค้างกลางอากาศ', build=s40))
    def s41():
        c = Cam(x=-1.6, y=1.5, z=0.6, f=560, hy=440)
        ex = C.put(c, 'emp', 0.2, 7.0, expr='neutral', Y=0.4) + C.put(c, 'eun', -2.2, 4.0, expr='neutral', exo=dict(mo='open', eye=dict(o=1, lid=0.1)))
        return R.throne(c, extras=ex)
    L.append(S(41, 'ฉาก 6 · ข่าวลือ', 94, 97.5, 'MS · ขันทีรายงาน', 'ขันทีรีบกลับมารายงานในท้องพระโรง กล้องอยู่ที่ขันทีขณะพูด ฮ่องเต้เบลออยู่หลังโต๊ะ', 'ขันที',
               'ฝ่าบาทพ่ะย่ะค่ะ… กระหม่อมว่าตำหนักเย็นตอนนี้|น่าอยู่กว่าตำหนักของพระองค์อีกพ่ะย่ะค่ะ', "Your Majesty… the Cold Palace is now|nicer than your own.", s41))
    L.append(S(42, 'ฉาก 6 · ข่าวลือ', 97.5, 100, 'MCU · ฮ่องเต้', 'ฮ่องเต้ค่อย ๆ เงยหน้าจากฎีกา คิ้วขมวด สงสัย ดนตรีเงียบลง',
               build=lambda: mcu(R.throne(Cam(x=0, y=1.6, z=1.0, f=560, hy=440)), 'emp', 'A', 'confused', 270, 300, 2.4, -3)))
    # ---------------- scene 7 · 100-115 s
    def s43():
        c = cam('rev', z=10.6)
        return courtyard(c, 4, 'day', extras=C.put(c, 'emp', 0.0, 3.4, expr='neutral') + C.put(c, 'eun', -1.5, 2.6, expr='neutral'))
    L.append(S(43, 'ฉาก 7 · ไม่ย้ายออก', 100, 102, 'WS · ฮ่องเต้เสด็จ', 'ฮ่องเต้กับขันทีก้าวผ่านประตูตำหนักเข้ามา เดินมุ่งหากล้อง', build=s43))
    L.append(S(44, 'ฉาก 7 · ไม่ย้ายออก', 102, 104, 'POV · ฮ่องเต้', 'มุมสายตาฮ่องเต้ กวาดมองลาน สวน บ่อปลา และศาลาที่หลินเยว่นั่งอยู่ไกล ๆ',
               build=lambda: courtyard(Cam(x=0, y=1.75, z=1.8, f=470, hy=440), 4, 'day', extras=C.put_seated(Cam(x=0, y=1.75, z=1.8, f=470, hy=440), 'lin', 5.0, 16.0, Y=0.4, look='C', expr='neutral'))))
    def s45():
        c = cam('rev', z=8.6, f=640)
        return courtyard(c, 4, 'day', extras=C.put(c, 'emp', 0.1, 4.9, expr='shock', exo=dict(mo='open')) + C.put(c, 'eun', -1.6, 3.6, expr='neutral'))
    L.append(S(45, 'ฉาก 7 · ไม่ย้ายออก', 104, 107.5, 'MS · ฮ่องเต้พูด', 'ฮ่องเต้ตะลึงกับความสวย แล้วหันมาพูดกับหลินเยว่ (กล้องอยู่ที่ฮ่องเต้)', 'ฮ่องเต้',
               'ข้าจะคืนตำแหน่งให้เจ้า|กลับเข้าวังเสียเถอะ', 'I will restore your rank.|Come back to the palace.', s45))
    L.append(S(46, 'ฉาก 7 · ไม่ย้ายออก', 107.5, 110.5, 'MCU · หลินเยว่', 'วางถ้วยชาลงช้า ๆ อย่างใจเย็น เว้นจังหวะ แล้วตอบหน้าตาย ดนตรีหยุดเน้นมุก', 'หลินเยว่',
               'ไม่เพคะ|ที่นี่ไม่มีใครแย่งห้องน้ำกับหม่อมฉัน', 'No, Your Majesty.|Here, no one fights me for the bathroom.',
               lambda: mcu(courtyard(cam('pav'), 4, 'day'), 'lin', 'C', 'deadpan', 270, 300, 2.5, 0, dict(mo='lips'), C.prop_teacup(), seated=True)))
    def s47():
        c = cam('rev', z=7.0, f=760, hy=420)
        return blur(courtyard(c, 4, 'day'), 'dof') + C.at(C.fig('eun', 'A', 'happy', 6, dict(mo='line', blush=0.9, sweat=True)), 120, 380, 1.75) + C.at(C.fig('emp', 'A', 'deadpan', -2, dict(eye=dict(o=1.15, ir=0.7), br=(-3, -2, -3, -2), mo='gasp', sweat=True)), 330, 330, 1.95)
    L.append(S(47, 'ฉาก 7 · ไม่ย้ายออก', 110.5, 112.5, 'MCU · สองคน', 'ฮ่องเต้ยืนอึ้ง เหงื่อตก ขันทีด้านหลังกลั้นหัวเราะจนแก้มแดง เงียบหนึ่งจังหวะ', build=s47))
    def s48():
        c = cam('wide')
        ex = C.put_seated(c, 'lin', 0.9, 8.3, Y=0.12, look='C', expr='proud') + C.put_cat(c, 1.6, 8.1, 'closed') + C.put(c, 'emp', -0.2, 10.6, expr='deadpan') + C.put(c, 'eun', -1.6, 11.6, expr='happy', exo=dict(mo='line'))
        return courtyard(c, 4, 'dusk', extras=ex)
    L.append(S(48, 'ฉาก 7 · ไม่ย้ายออก', 112.5, 115, 'Wide · ปิดเรื่อง', 'หลินเยว่เอนพักริมบ่อ แมวนอนข้าง ๆ ฮ่องเต้ยังยืนเคว้งกลางลาน โคมไฟอุ่น ๆ จบแบบอบอุ่นและขำ', build=s48))
    return L

def render_svg(s):
    inner = s['build']()
    is_graphic = s['kind'].startswith('กราฟิก')
    o = inner
    if not is_graphic:
        o += chip(s['sc'])
    o += subs(s['th'], s['en']) + EYE
    return frame(o)

if __name__ == '__main__':
    import sys
    os.makedirs('frames/svg', exist_ok=True)
    only = set(int(a) for a in sys.argv[1:]) if len(sys.argv) > 1 else None
    meta = []
    for s in shots():
        if not only or s['n'] in only:
            open(f'frames/svg/{s["n"]:02d}.svg', 'w').write(render_svg(s))
        meta.append({k: v for k, v in s.items() if k != 'build'})
    json.dump(meta, open('frames/shots.json', 'w'), ensure_ascii=False, indent=1)
    print(len(meta), 'shots')
