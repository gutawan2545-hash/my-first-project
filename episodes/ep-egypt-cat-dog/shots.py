"""Shots for 'Cats vs Dogs in Ancient Egypt' (540x960 design units, rendered x4 for 4K).
Parallax layers (.L data-d) + tweens (data-tw "prop:a>b@t0-t1[:ease]") driven by anim.js."""
import random, math
from core import *
from chars import *
from env import *

def L(d, inner): return f'<g class="L" data-d="{d}">{inner}</g>'
def tw(spec, inner, origin=None, cls=''):
    o = f' data-or="{origin[0]} {origin[1]}"' if origin else ''
    c = f' class="{cls}"' if cls else ''
    return f'<g data-tw="{spec}"{o}{c}>{inner}</g>'
def hand(text, x, y, size, col='#fff4dc', t0=0, t1=1, anchor='start', font=FONT_HAND_TH, weight=600, extra=''):
    return (f'<g data-tw="w:0>1@{t0}-{t1}"><text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{weight}" {font} '
            f'style="paint-order:stroke" stroke="#140c18" stroke-opacity=".6" stroke-width="3" {extra}>{text}</text></g>')
def drawpath(d, col, w, t0, t1, extra=''):
    return f'<path d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" data-tw="dash:1>0@{t0}-{t1}" {extra}/>'
def pop(t0, inner, x, y, dur=.35):
    return tw(f'o:0>1@{t0}-{t0+.15}; s:.3>1@{t0}-{t0+dur}:back', inner, (x, y))
def labelband(y): return f'<rect x="-80" y="{y-60}" width="700" height="90" fill="#0b0812" opacity=".5" filter="url(#b16)"/>'
def dust(seed, n=24, box=(0, 0, 540, 960), col='#f6e6c8'):
    return f'<g class="dustdrift" style="animation-duration:{18+seed%7}s">{motes(seed, box, n, col)}</g>'
def info_card(x, y, w, h, title, sub, t0, tx=None, ty=None):
    lead = drawpath(f'M {x+w/2},{y+h} L {tx},{ty}', '#e0b04a', 1.6, t0, t0 + .4) + tw(f'o:0>1@{t0+.35}-{t0+.45}', f'<circle cx="{tx}" cy="{ty}" r="4" fill="#e0b04a"/>') if tx else ''
    return lead + tw(f'o:0>1@{t0}-{t0+.35}; y:12>0@{t0}-{t0+.45}:out',
                     papyrus_card(x, y, w, h, f'<text x="{x+14}" y="{y+27}" font-size="15" font-weight="600" fill="#2a1e14" {FONT_TH}>{title}</text>'
                                  f'<text x="{x+14}" y="{y+48}" font-size="12" fill="#5a4630" {FONT_TH}>{sub}</text>'))

SHOTS = []
def shot(sid, scene, title, dur, cam, body, tagtext='', key=None, trans='dis:.35', notes=None):
    SHOTS.append(dict(id=sid, scene=scene, title=title, dur=dur, cam=cam, body=body, tag=tagtext,
                      key=key if key is not None else dur * .7, trans=trans, notes=notes or {}))
def fin(tagtext, extra=''):
    return extra + finish() + (tag(tagtext) if tagtext else '')

DAY_GRADE = grade('#3a5a8a', .12)     # keeps day exteriors from going yellow
DUSK_GRADE = grade('#4a3a7a', .18)
COOL_GRADE = grade('#2a3a6a', .22)

# ======================================================== SCENE 1 · opening
def nile_vista(dusk=False, boat=True):
    s = sky('dusk' if dusk else 'day') + (sun(420, 300, 30, True) if dusk else sun(410, 150, 26)) + clouds(220, 2, .35)
    far = pyramid(330, 470, 300, dusk, .25) + pyramid(150, 470, 200, dusk, .35) + pyramid(470, 470, 130, dusk, .4)
    far += f'<rect x="-120" y="466" width="780" height="40" fill="{"#d6bc8c" if not dusk else "#9a7a84"}"/>'
    mid = nile(500, 640, dusk) + (felucca(330, 560, .7, dusk) if boat else '')
    bank = (f'<path d="M -120,620 C 80,600 260,616 660,596 L 660,1080 L -120,1080 Z" fill="{"#c9a87a" if not dusk else "#7a6070"}"/>'
            + house(40, 640, 90, 70, 1, dusk) + house(150, 650, 70, 56, 2, dusk) + house(380, 636, 110, 80, 3, dusk, dusk)
            + palm(250, 640, 150, 8, dusk, 1) + palm(520, 640, 180, -10, dusk, 2))
    return s, far, mid, bank

def s01a():
    s, far, mid, bank = nile_vista()
    fg = f'<g filter="url(#b4)">{palm(-20, 1000, 520, 40, True, 3)}{palm(600, 1040, 560, -50, True, 4)}{reeds(80, 980, 12, 140, 5, dark=True)}{reeds(460, 990, 12, 150, 6, dark=True)}</g>'
    people = ''.join(f'<g transform="translate({x},{y}) scale(.16)"><g class="bob">{human("m" if i%2 else "f", "", "short" if i%2 else "wig")}</g></g>' for i, (x, y) in enumerate([(120, 610), (320, 616), (470, 604)]))
    body = (L(.05, s + birds(260, 5, 3, '#2a2a3a', 18)) + L(.18, far) + L(.35, mid) + L(.55, bank + people) + L(.6, dust(11, 30, (0, 400, 540, 900)))
            + L(1.5, fg) + DAY_GRADE + fin('อียิปต์โบราณ'))
    shot('s01a', 1, 'วิวริมแม่น้ำไนล์ กล้องผ่านต้นปาล์มไปยังพีระมิด', 4.5, '-120 40 1.18>60 0 1.04', body, key=3.2, trans='cut',
         notes=dict(cam='Wide · Tracking ซ้ายไปขวา ผ่านปาล์มฉากหน้า (เบลอ) · Multiplane 5 ชั้น', light='แดดบ่ายจากขวาบน ฟ้าน้ำเงิน แม่น้ำฟ้าอมเขียว หมอกบาง ๆ ที่พีระมิด',
                    anim='ใบปาล์มไหว · ผิวน้ำระยิบ · เรือใบโยก · นกบินผ่าน · คนเดินฉากหลัง · ฝุ่นทรายลอย', sfx='ลมทะเลทราย · น้ำไหล · นก · เครื่องสายเปิดเรื่อง'))

def s01b():
    left = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#2a4a7a"/>{glow(130, 380, 360, "sunGlow", cls="", op=.5)}'
            + tw('x:-260>0@.0-.9:out', contact(130, 556, 70, 8) + dog_sit('translate(130,348) scale(.98)', 'serious')))
    right = (f'<rect x="270" y="-80" width="350" height="1120" fill="#8a4a3a"/>{glow(410, 380, 360, "sunGlow", cls="", op=.5)}'
             + tw('x:260>0@.1-1.0:out', contact(410, 556, 80, 8) + cat_sit('translate(410,380) scale(1.0)', pose='lick')))
    split = '<path d="M 300,-80 L 240,1040" stroke="#f6e6c0" stroke-width="5"/>'
    vs = pop(1.0, '<circle cx="270" cy="250" r="48" fill="#120e1c" stroke="#e0b04a" stroke-width="4"/>'
                  f'<text x="270" y="268" text-anchor="middle" font-size="46" font-weight="700" fill="#e0b04a" {FONT_HAND_EN}>VS</text>', 270, 250, .5)
    names = hand('ฝ่ายหมา', 40, 130, 30, '#fff4dc', 1.3, 1.9) + hand('ฝ่ายแมว', 500, 130, 30, '#fff4dc', 1.5, 2.1, anchor='end')
    body = (L(.4, left + right + split) + L(.6, dust(12, 18)) + L(.9, vs + names) + grade('#3a3a7a', .12) + fin(''))
    shot('s01b', 1, 'Split screen เปิดตัว หมาเตรียมพร้อม · แมวเลียขา', 4.2, '0 0 1.0>0 0 1.04', body, key=3.0,
         notes=dict(cam='Split screen ทแยง · ตัวละครเลื่อนเข้าจากสองฝั่ง', light='สองฝั่งคนละสี: ฟ้าเข้ม (หมา) / ดินเผา (แมว) · Rim จากหลังตัวละคร',
                    anim='หมานั่งตัวตรง หูกระดิก · แมวเลียขาไม่สนใจ · ป้าย VS เด้งเข้า · ชื่อฝ่ายเขียนมือ', sfx='Whoosh x2 · ฉาบเบา ๆ ตอน VS · เสียงเลียแผล็บ ๆ'))

def s01c():
    body = (L(.3, '<rect x="-80" y="-80" width="700" height="1120" fill="#7a3e34"/>' + glow(270, 300, 420, 'sunGlow', cls='', op=.55))
            + L(.6, cat_sit('translate(270,420) scale(2.6)', pose='lick')) + grade('#3a3a7a', .1) + fin(''))
    shot('s01c', 1, 'Punch-in แมวยังเลียขา ไม่สนใจการแข่งขัน', 2.6, '0 -60 1.0>0 -80 1.18', body, key=1.6, trans='cut',
         notes=dict(cam='Punch-in zoom (มุก) · ใกล้หน้าแมว', light='Key อุ่นจากซ้ายบน Rim ฟ้าที่ขอบขวา', anim='เลียขาต่อเนื่อง หางปลายสะบัด', sfx='เพลงหยุดกึก · เสียงเลียชัด ๆ'))

# ======================================================== SCENE 2 · who kept them
def palace_room(window=True):
    wall = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#palaceWall)"/>'
    frieze = ''.join(f'<rect x="{x}" y="120" width="30" height="40" fill="{["#2f5fa8", "#e0b04a", "#3aa6a0", "#b8492e"][i%4]}"/>' for i, x in enumerate(range(-80, 640, 30)))
    frieze += '<rect x="-80" y="114" width="700" height="6" fill="#1c2a4a"/><rect x="-80" y="160" width="700" height="6" fill="#1c2a4a"/>'
    win = ''
    if window:
        win = (f'<g><rect x="300" y="210" width="180" height="250" fill="url(#skyDay)"/>{pyramid(390, 440, 150, False, .3)}{palm(330, 460, 120, 5, False, 7)}'
               f'<rect x="300" y="430" width="180" height="30" fill="#5f9ab0"/><rect x="292" y="202" width="196" height="266" fill="none" stroke="#c8b48a" stroke-width="12"/></g>')
    floor = '<rect x="-80" y="620" width="700" height="460" fill="#c8b490"/><rect x="-80" y="620" width="700" height="460" fill="#000" filter="url(#stone)" opacity=".4"/>'
    return wall + frieze + win + column(60, 180, 640, 56, False, 2) + floor

def s02a():
    room = palace_room()
    sunbeam = beam([(300, 210), (480, 210), (380, 760), (120, 760)], 'beamSun', .8, 'b8') + motes(21, (120, 220, 480, 760), 28, '#fff3dc')
    couch = '<path d="M 40,560 L 360,560 L 370,640 L 30,640 Z" fill="#2f5fa8"/><rect x="30" y="540" width="340" height="28" rx="10" fill="#f4efe4"/><rect x="40" y="636" width="14" height="40" fill="#8a6a3a"/><rect x="346" y="636" width="14" height="40" fill="#8a6a3a"/>'
    woman = human('f', 'translate(140,372) scale(.62)', hair='wig', look=3)
    cat = cat_sleep('translate(270,544) scale(.55)', 'loaf')
    body = (L(.3, room) + L(.55, couch + contact(270, 546, 50, 5) + woman + cat) + L(.6, sunbeam) + DAY_GRADE + fin('ภาพจำลองวิถีชีวิต'))
    shot('s02a', 2, 'พระราชวัง: แมวนอนข้างหญิงสาว แล้วกล้องถอยผ่านหน้าต่าง', 4.6, '-20 0 1.12>120 -40 1.6', body, key=1.8,
         notes=dict(cam='Medium → Dolly out แล้วดันเข้าหน้าต่าง (transition ผ่านหน้าต่าง)', light='แสงแดดลอดหน้าต่างเป็นลำ (volumetric) · ผนังขาวครีม ลายน้ำเงินทอง',
                    anim='แมวหายใจ หูกระดิก · หญิงสาวกะพริบตา ลูบแมว · ฝุ่นในลำแสง', sfx='ลมเบา ๆ ผ่านหน้าต่าง · แมวคราง'))

def s02b():
    s, far, mid, bank = nile_vista(boat=True)
    village = (house(20, 760, 120, 100, 4) + house(160, 770, 90, 80, 5) + house(300, 756, 140, 110, 6) + granary(480, 770, 34)
               + f'<rect x="-120" y="760" width="780" height="320" fill="#c9a87a"/>'
               + contact(150, 820, 40, 5) + dog_side('translate(150,820) scale(.45)', 'stand')
               + contact(380, 812, 26, 4) + cat_sleep('translate(380,812) scale(.32)', 'loaf')
               + human('m', 'translate(250,600) scale(.4)', look=-2))
    cmp_ = (info_card(40, 120, 200, 64, 'พระราชวัง', 'หลักฐานเยอะ: ภาพเขียน โลง จารึก', 1.0)
            + info_card(300, 120, 200, 64, 'ชุมชนชาวบ้าน', 'หลักฐานน้อยกว่ามาก', 2.2)
            + drawpath('M 140,184 L 140,240 L 400,240 L 400,184', '#e0b04a', 1.6, 2.8, 3.4))
    body = (L(.05, s + birds(220, 3, 9)) + L(.18, far) + L(.35, mid) + L(.55, bank) + L(.75, village) + L(.6, dust(22, 24, (0, 500, 540, 960)))
            + L(1.0, labelband(150) + cmp_) + DAY_GRADE + fin('หลักฐานยังไม่ครบ'))
    shot('s02b', 2, 'ชุมชนริมไนล์ + กราฟิกเทียบหลักฐานวังกับชาวบ้าน', 5.2, '60 20 1.08>-30 0 1.0', body, key=4.2,
         notes=dict(cam='Wide · Slow pan ขวาไปซ้าย', light='แดดบ่ายจากขวา เงาตกซ้ายล่าง · บ้านอิฐดินมีเงาตกนุ่ม',
                    anim='คนเดิน · หมายืนกระดิกหาง · แมวนอน · ฝุ่น · การ์ดเปรียบเทียบขึ้นทีละใบพร้อมเส้นชี้', sfx='บรรยากาศชุมชน เสียงคนไกล ๆ · ป๊อปตอนการ์ดขึ้น'))

# ======================================================== SCENE 3 · cat guards the grain
def s03a():
    s = sky('day') + sun(420, 140, 24)
    body = (L(.05, s) + L(.2, pyramid(420, 420, 160, False, .4) + f'<rect x="-120" y="418" width="780" height="30" fill="#d6bc8c"/>')
            + L(.35, nile(440, 520)) + L(.55, field(510, 760) + granary(110, 770, 50) + granary(220, 774, 40) + granary(310, 776, 34))
            + L(.8, f'<rect x="-120" y="760" width="780" height="320" fill="#c9a87a"/>' + human('m', 'translate(420,560) scale(.44)', look=-3,
                    prop='<g transform="translate(-40,80)"><path d="M -20,0 C -24,-24 24,-24 20,0 Z" fill="#c8a45a"/></g>'))
            + L(.6, dust(31, 20, (0, 500, 540, 900))))
    chain = ''
    items = [('nile', 'แม่น้ำไนล์'), ('field', 'การเกษตร'), ('grain', 'ธัญพืช'), ('mouse', 'หนู'), ('cat', 'แมว')]
    for i, (ic, txt) in enumerate(items):
        x = 60 + i * 105; t0 = .6 + i * .75
        chain += pop(t0, f'<circle cx="{x}" cy="160" r="30" fill="#14101c" fill-opacity=".85" stroke="#e0b04a" stroke-width="2"/>{icon(ic, x, 160, 1.5)}'
                         f'<text x="{x}" y="214" text-anchor="middle" font-size="14" font-weight="600" fill="#fff4dc" {FONT_TH} style="paint-order:stroke" stroke="#140c18" stroke-width="3">{txt}</text>', x, 160)
        if i < 4:
            chain += drawpath(f'M {x+34},160 L {x+70},160 M {x+62},154 L {x+70},160 L {x+62},166', '#e0b04a', 2.4, t0 + .3, t0 + .6)
    body += L(1.0, labelband(170) + chain) + DAY_GRADE + fin('เกษตรกับแมว')
    shot('s03a', 3, 'ไนล์ → ทุ่งนา → ยุ้งฉาง พร้อมเส้นเชื่อมไอคอน', 5.0, '0 -40 1.0>0 30 1.1', body, key=4.4,
         notes=dict(cam='Tilt ลงจากแม่น้ำไปยุ้งฉาง · Dolly in', light='แดดบ่าย ทุ่งเขียว ยุ้งฉางดินมีเงาตกนุ่ม',
                    anim='รวงข้าวไหว · น้ำระยิบ · ชาวนาเดิน · ไอคอนขึ้นทีละตัวพร้อมลูกศรวาดเส้น', sfx='ลมผ่านทุ่ง · ป๊อป 5 ครั้งตามไอคอน'))

def s03b():
    # cutaway of a granary (side cut), mouse route arrows, cat asleep at the foot
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#3a2c34"/>'
    gx, gy, r_ = 270, 640, 170
    cut = (f'<path d="M {gx-r_},{gy} C {gx-r_},{gy-r_*1.5} {gx-r_*.3},{gy-r_*2.1} {gx},{gy-r_*2.1} C {gx+r_*.3},{gy-r_*2.1} {gx+r_},{gy-r_*1.5} {gx+r_},{gy} Z" fill="#c9a070"/>'
           f'<path d="M {gx-r_+22},{gy} C {gx-r_+22},{gy-r_*1.4} {gx-r_*.3},{gy-r_*1.95} {gx},{gy-r_*1.95} C {gx+r_*.3},{gy-r_*1.95} {gx+r_-22},{gy-r_*1.4} {gx+r_-22},{gy} Z" fill="#5a4030"/>'
           f'<path d="M {gx-r_+22},{gy} C {gx-r_+30},{gy-140} {gx+r_-30},{gy-150} {gx+r_-22},{gy} Z" fill="#e6c26a"/>'
           + ''.join(f'<circle cx="{gx+random.Random(i).uniform(-120,120):.0f}" cy="{gy-random.Random(i+50).uniform(10,110):.0f}" r="2.4" fill="#c89a3a"/>' for i in range(60))
           + f'<rect x="{gx-r_-20}" y="{gy}" width="{2*r_+40}" height="16" fill="#8a6a4a"/>'
           + f'<path d="M {gx+r_-30},{gy-30} L {gx+r_+4},{gy-30} L {gx+r_+4},{gy-14} L {gx+r_-30},{gy-14} Z" fill="#1a1014"/>')
    floor = '<rect x="-80" y="656" width="700" height="420" fill="#6a5040"/>'
    route = (drawpath(f'M 560,{gy-22} C 470,{gy-22} 460,{gy-60} 400,{gy-70} C 340,{gy-80} 300,{gy-60} 280,{gy-90}', '#ff6a5a', 2.6, .6, 1.8, 'stroke-dasharray="6 6"')
             + tw(f'x:300>0@.6-2.0:inout; y:{40}>0@.6-2.0', mouse(f'translate(270,{gy-92}) scale(1.1)')))
    callout = info_card(40, 110, 220, 64, 'หนูมุดเข้าทางช่องกำแพง', 'แทะธัญพืชที่เก็บไว้', 1.4, 300, gy - 80)
    cat = cat_sleep(f'translate(160,{gy+70}) scale(.75)', 'loaf')
    body = (L(.3, bg + floor) + L(.55, cut + route) + L(.75, contact(160, gy + 72, 70, 8) + cat) + L(.9, callout) + grade('#2a2a5a', .14) + fin('ภาพตัดขวางยุ้งฉาง'))
    shot('s03b', 3, 'ภาพตัดขวางยุ้งฉาง หนูแอบเข้ามา แมวนอนอยู่ข้างล่าง', 4.2, '0 0 1.0>0 20 1.06', body, key=2.6,
         notes=dict(cam='Architectural cutaway มุมข้าง · ค่อย ๆ ดันเข้า', light='แสงลอดช่องกำแพงเป็นเส้นบาง · ภายในยุ้งอุ่น ภายนอกเย็น',
                    anim='หนูวิ่งตามเส้นประ · แมวหายใจ หูกระดิก', sfx='เสียงหนูกุกกัก · เสียงธัญพืชไหล'))

def s03c():
    eye = (f'<rect x="-80" y="-80" width="700" height="1120" fill="#5a3a30"/>'
           + tw('o:1>0@1.1-1.2', g(cat_side_head('closed'), 'translate(280,400) scale(3.4)'))
           + tw('o:0>1@1.1-1.2', g(cat_side_head('wide'), 'translate(280,400) scale(3.4)')))
    body = L(.5, eye) + grade('#2a2a5a', .1) + fin('')
    shot('s03c', 3, 'Close-up หูกระดิก ตาเปิดพรึ่บ', 1.8, '0 0 1.0>0 0 1.08', body, key=1.5, trans='cut',
         notes=dict(cam='Extreme close-up · Punch-in', light='Key อุ่นข้างเดียว เงาเข้มอีกด้าน', anim='หูกระดิก 2 ครั้ง แล้วตาเปิดโต รูม่านตาขยาย', sfx='ดนตรีเงียบ · เสียง "ติ๊ง" เล็ก ๆ ตอนตาเปิด'))

def s03d():
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#4a3630"/><rect x="-80" y="640" width="700" height="440" fill="#6a5040"/>'
    blur = tw('x:420>-260@0-.7:out', f'<g filter="url(#mblur)">{cat_pounce("translate(270,520) scale(1.3)")}</g>')
    mouse_run = tw('x:0>-400@0-.6', mouse('translate(170,646) scale(1.4)'))
    body = L(.5, bg + mouse_run + blur) + L(1.4, '<g filter="url(#b8)"><path d="M 400,1040 L 620,700 L 640,1040 Z" fill="#2a1c18"/></g>') + grade('#2a2a5a', .1) + fin('')
    shot('s03d', 3, 'Action: แมวกระโจนตามหนู (motion blur)', 1.2, '0 0 1.06>-30 0 1.0', body, key=.35, trans='cut',
         notes=dict(cam='Whip pan ตามแมว', light='เดียวกับยุ้ง', anim='แมวพุ่งผ่านเฟรมพร้อม motion blur · หนูหนีออกซ้าย', sfx='Whoosh แรง · ดนตรีจังหวะเร็ว 1 ห้อง'))

def s03e():
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#3a2c34"/><rect x="-80" y="656" width="700" height="420" fill="#6a5040"/>'
    body = L(.3, bg + granary(420, 660, 90)) + L(.6, contact(220, 732, 90, 9) + cat_sleep('translate(220,730) scale(1.15)', 'loaf')) + grade('#2a2a5a', .12) + fin('')
    shot('s03e', 3, 'แมวกลับมานอนที่เดิมอย่างสบายใจ', 2.6, '0 0 1.0>-40 -30 1.25', body, key=1.6, trans='dis:.25',
         notes=dict(cam='Static แล้ว Punch-in ช้า ๆ (มุก)', light='อุ่นนุ่ม', anim='หายใจช้า หางปลายสะบัด หูกระดิกครั้งเดียว', sfx='เงียบ 1 วิ · เสียงแมวครางพอใจ'))

# ======================================================== SCENE 4 · Bastet
def temple_wall(dark=True):
    w = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#templeDark)"/><rect x="-80" y="-80" width="700" height="1120" fill="#000" filter="url(#stone)" opacity=".5"/>'
    w += ''.join(f'<path d="M -80,{y} L 640,{y}" stroke="#14142a" stroke-width="2"/>' for y in range(40, 960, 70))
    w += glyph_band(40, 120, 460, 40, 3, '#8a8ab0', 'none', vertical=False) + glyph_band(40, 180, 460, 40, 4, '#8a8ab0', 'none', vertical=False)
    return w

def s04a():
    floor = '<rect x="-80" y="700" width="700" height="380" fill="#2a2a3c"/>'
    lamp = oil_lamp(470, 700, 1.4, 240)
    shadow = tw('x:-60>160@0-4:lin', f'<g opacity=".35" filter="url(#b2)" transform="translate(150,700) scale(1.3,-1.6)"><g transform="scale(1,-1)">{cat_walk("translate(0,0) scale(1)").replace("fill=", "data-f=").replace("<path ", "<path fill=\"#0a0814\" ").replace("<ellipse ", "<ellipse fill=\"#0a0814\" ").replace("<circle ", "<circle fill=\"#0a0814\" ")}</g></g>')
    walker = tw('x:-60>160@0-4:lin', contact(200, 702, 46, 5) + cat_walk('translate(200,700) scale(.62)', 'litWarmR'))
    body = (L(.3, temple_wall() + floor) + L(.45, shadow) + L(.6, walker + lamp) + L(.7, dust(41, 20, (300, 400, 540, 720), '#ffe2b8')) + COOL_GRADE + fin('วิหาร'))
    shot('s04a', 4, 'แมวเดินผ่านกำแพงวิหาร เงาทอดยาวจากตะเกียง', 4.0, '20 0 1.05>-40 -10 1.1', body, key=2.8,
         notes=dict(cam='Tracking ตามแมว · มุมต่ำเล็กน้อย', light='ตะเกียงน้ำมันมุมขวาล่าง (Dynamic light) ทำเงาแมวยาวขึ้นผนัง · ผนังหินเทาน้ำเงิน',
                    anim='แมวเดินขาสลับ หางตั้ง · เปลวไฟไหว เงาไหวตาม · ฝุ่น', sfx='บรรยากาศวิหาร ก้องเบา ๆ · ฝีเท้าแมวนุ่ม'))

def s04b():
    plinth = '<rect x="170" y="760" width="200" height="60" fill="#3a3a52"/><rect x="170" y="760" width="200" height="12" fill="#5a5a7a"/>'
    statue = bastet('translate(270,310) scale(1.0)')
    light = beam([(200, -80), (340, -80), (420, 820), (120, 820)], 'beamSun', .55, 'b16') + glow(270, 360, 300, 'lampGlow', cls='', op=.45)
    syms = ''
    for i, (ic, txt) in enumerate([('shield', 'ปกป้อง'), ('family', 'ครอบครัว'), ('lotus', 'ความอุดมสมบูรณ์')]):
        x = 90 + i * 180; t0 = 1.6 + i * .8
        syms += (drawpath(f'M {x-30},120 A 30,30 0 1 1 {x-29.9},120.5', '#e0b04a', 2, t0, t0 + .5)
                 + tw(f'o:0>1@{t0+.3}-{t0+.6}', icon(ic, x, 120, 1.6) + f'<text x="{x}" y="176" text-anchor="middle" font-size="15" font-weight="600" fill="#fff4dc" {FONT_TH} style="paint-order:stroke" stroke="#140c18" stroke-width="3">{txt}</text>'))
    name = hand('Bastet · เทพีบัสเตต', 270, 236, 26, '#f6d98a', .8, 1.6, anchor='middle', font=FONT_HAND_EN)
    body = (L(.25, temple_wall()) + L(.5, light + plinth + statue) + L(.6, dust(42, 30, (120, 0, 420, 800), '#ffe8c0')) + L(.9, labelband(150) + syms + name)
            + COOL_GRADE + fin('ความเชื่อทางศาสนา'))
    shot('s04b', 4, 'Match cut เงาแมว → รูปปั้นบัสเตต (มุมต่ำ) + สัญลักษณ์ทอง', 5.0, '0 120 1.15>0 30 1.0', body, key=4.0, trans='dis:.5',
         notes=dict(cam='Low angle · Tilt up + Dolly out เผยทั้งองค์', light='ลำแสงจากช่องหลังคา (volumetric) · Rim ทองที่ขอบรูปปั้นสำริด',
                    anim='ฝุ่นในลำแสง · เส้นวงกลมทองวาดขึ้นทีละวง ไอคอนตาม', sfx='ดนตรีสง่า ลึกลับ (ฮาร์ป + โดรน) · เสียงเขียนเส้นเบา ๆ'))

def s04c():
    plinth = '<rect x="250" y="760" width="200" height="60" fill="#3a3a52"/><rect x="250" y="760" width="200" height="12" fill="#5a5a7a"/>'
    cat_statue = f'<g filter="url(#bronze)">{cat_sit_side("translate(350,760) scale(1.25)", "half", chin=-10)}</g>'
    orange = contact(140, 822, 60, 7) + cat_sit_side('translate(140,820) scale(1.1)', 'half', 'litWarm', chin=-14)
    body = (L(.25, temple_wall() + '<rect x="-80" y="820" width="700" height="260" fill="#2a2a3c"/>') + L(.5, beam([(260, -80), (420, -80), (480, 820), (220, 820)], 'beamSun', .5, 'b16') + plinth + cat_statue)
            + L(.65, orange) + COOL_GRADE + fin(''))
    shot('s04c', 4, 'แมวส้มนั่งเลียนแบบท่ารูปปั้นอย่างภูมิใจ', 3.0, '0 0 1.0>-20 -20 1.12', body, key=2.0,
         notes=dict(cam='Two-shot ข้างกัน · Punch-in ช้า ๆ', light='รูปปั้นโดนลำแสง · แมวส้มได้ Rim อุ่น', anim='แมวเชิดคางช้า ๆ ตาปรือ หางม้วน', sfx='ดนตรีหยุด · เสียง "ปิ๊ง" ทองเหลืองเบา ๆ'))

# ======================================================== SCENE 5 · Ta-Miu
def s05a():
    room = palace_room(window=False)
    lamp = oil_lamp(470, 520, 1.2, 220)
    cushion = '<ellipse cx="320" cy="630" rx="110" ry="26" fill="#2f5fa8"/><ellipse cx="320" cy="622" rx="104" ry="20" fill="#3a70bc"/><path d="M 220,630 L 210,650 M 420,630 L 430,650" stroke="#e0b04a" stroke-width="4"/>'
    prince = human('p', 'translate(130,380) scale(.6)', hair='sidelock', look=4)
    cat = cat_sleep('translate(320,618) scale(.62)', 'loaf') + '<circle cx="276" cy="604" r="5" fill="#e0b04a"/>'
    body = (L(.3, room) + L(.55, prince + cushion + cat + lamp) + L(.65, dust(51, 18, (200, 300, 540, 700), '#ffe8c8')) + DAY_GRADE + fin('ภาพจำลอง'))
    shot('s05a', 5, 'ห้องในพระราชวัง แมวนอนบนเบาะใกล้เจ้าชายทุตโมส', 4.2, '0 0 1.0>40 30 1.12', body, key=2.6,
         notes=dict(cam='Royal establishing · Slow dolly in', light='ตะเกียงน้ำมันขวา + แสงผนังขาวสะท้อน · ทองบนเบาะเป็นไฮไลต์',
                    anim='แมวหายใจ · เจ้าชายกะพริบตา มองแมว · เปลวไฟไหว', sfx='บรรยากาศวังเงียบ · ดนตรีพิณเบา ๆ'))

def s05b():
    body = (L(.3, '<rect x="-80" y="-80" width="700" height="1120" fill="#2a3a6a"/>' + glow(270, 380, 380, 'lampGlow', cls='', op=.5))
            + L(.6, g(cat_head('half', 0, 'w'), 'translate(270,380) scale(3.2)') + '<g transform="translate(270,560)"><path d="M -90,-30 C -60,10 60,10 90,-30" fill="none" stroke="#2f5fa8" stroke-width="16"/>'
                + ''.join(f'<circle cx="{x}" cy="{-30+abs(x)*-.0+ (8100-x*x)/300:.0f}" r="7" fill="#e0b04a"/>' for x in range(-75, 80, 25)) + '</g>')
            + L(.9, info_card(300, 130, 200, 60, 'เครื่องประดับแมว', 'ภาพจำลองประกอบเรื่อง', .6, 330, 520)) + DAY_GRADE + fin(''))
    shot('s05b', 5, 'Close-up ปลอกคอทองของแมว', 2.2, '0 40 1.1>0 20 1.18', body, key=1.6,
         notes=dict(cam='Close-up · Dolly in ช้า', light='ไฮไลต์ทองจากตะเกียง', anim='แมวกะพริบตาช้า · หูกระดิก', sfx='กริ๊งเบา ๆ ของเครื่องประดับ'))

def s05c():
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#1c1e2e"/>' + glow(270, 470, 420, 'lampGlow', cls='', op=.35)
    # reconstruction of the Ta-Miu limestone sarcophagus: rectangular coffin with a vaulted lid, carved cat before an offering table
    x0, y0, w, h = 90, 380, 360, 260
    sarc = (f'<rect x="{x0+10}" y="{y0+h-2}" width="{w}" height="20" fill="#000" opacity=".45" filter="url(#sh)"/>'
            f'<path d="M {x0},{y0} C {x0},{y0-50} {x0+w},{y0-50} {x0+w},{y0} Z" fill="#d8ccb0"/>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#e2d6ba"/><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#000" filter="url(#stone)" opacity=".35"/>'
            f'<rect x="{x0+w-60}" y="{y0}" width="60" height="{h}" fill="#b8ab90" opacity=".7"/>'
            f'<rect x="{x0+20}" y="{y0+20}" width="{w-40}" height="{h-40}" fill="none" stroke="#a89878" stroke-width="2"/>'
            + glyph_band(x0 + 26, y0 + 30, 26, h - 60, 7, '#7a6a50', 'none') + glyph_band(x0 + w - 52, y0 + 30, 26, h - 60, 8, '#7a6a50', 'none')
            + f'<g transform="translate({x0+120},{y0+190}) scale(.62)" opacity=".85"><g filter="url(#b1)">{cat_sit_side("", "half").replace("#e8913f","#bfb090").replace("#f6ae62","#d0c2a0").replace("#c46f2c","#9a8a6a").replace("#a85a22","#8a7a5a").replace("#fbf3e6","#d8ccb0").replace("#e2d1ba","#c4b698")}</g></g>'
            f'<g transform="translate({x0+230},{y0+190})" stroke="#8a7a5a" stroke-width="2.4" fill="none"><path d="M -30,0 L 30,0 M 0,0 L 0,-50 M -26,-50 L 26,-50"/><path d="M -20,-50 C -20,-70 -6,-80 0,-80 C 6,-80 20,-70 20,-50"/><path d="M 10,-80 C 14,-96 24,-100 30,-96"/></g>')
    name = hand('Ta-Miu', 270, 200, 54, '#f6d98a', .6, 1.5, anchor='middle', font=FONT_HAND_EN) + hand('ทามิว · "แมวตัวเมีย"', 270, 232, 18, '#e6dcff', 1.2, 1.9, anchor='middle')
    calls = (info_card(30, 680, 210, 60, 'โลงหินปูนแกะสลัก', 'พิพิธภัณฑ์อียิปต์ ไคโร (JE 30172)', 2.0, 160, 560)
             + info_card(300, 260, 210, 60, 'ภาพแมวหน้าโต๊ะเครื่องเซ่น', 'สลักด้านข้างโลง', 2.8, 320, 520))
    note = tw('o:0>1@1.0-1.4', f'<text x="270" y="910" text-anchor="middle" font-size="12" fill="#b8b0d0" {FONT_TH}>ภาพวาดจำลองจากรูปทรงของโลงจริง · ราว 1,350 ปีก่อนคริสตกาล</text>')
    body = (L(.3, bg) + L(.55, sarc) + L(.8, calls + name + note) + COOL_GRADE + fin('หลักฐานจริง · ภาพจำลอง'))
    shot('s05c', 5, 'โลงหินของทามิว (ภาพจำลองอ้างอิงของจริง) + เส้นชี้รายละเอียด', 5.4, '-30 0 1.0>30 -10 1.08', body, key=4.4,
         notes=dict(cam='Museum artifact reveal · Parallax เลื่อนข้างโลง', light='สปอตไลต์พิพิธภัณฑ์จากบน เงานุ่มใต้โลง',
                    anim='ชื่อ Ta-Miu เขียนมือ · เส้นชี้ทองวาดไปยังภาพสลัก · การ์ดเลื่อนขึ้น', sfx='โทนพิพิธภัณฑ์ก้อง · เสียงเขียน'))

def s05d():
    left = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#3a4a7a"/>'
            '<g transform="translate(135,640)"><rect x="-60" y="-260" width="120" height="260" fill="#c8b8a0"/><rect x="-70" y="-270" width="140" height="18" fill="#a89880"/>'
            '<rect x="-70" y="-150" width="140" height="16" fill="#a89880"/><circle cx="-20" cy="-200" r="22" fill="#5a4a40"/><path d="M -6,-150 L -6,0 M 6,-150 L 6,0" stroke="#d8c8b0" stroke-width="10"/></g>'
            + hand('คอนโดแมว', 135, 150, 28, '#fff4dc', .3, .9, anchor='middle'))
    right = (f'<rect x="270" y="-80" width="350" height="1120" fill="#6a4a3a"/>'
             '<g transform="translate(405,640)"><path d="M -90,-150 C -90,-190 90,-190 90,-150 Z" fill="#d8ccb0"/><rect x="-90" y="-150" width="180" height="150" fill="#e2d6ba"/>'
             '<rect x="-80" y="-140" width="160" height="130" fill="none" stroke="#a89878" stroke-width="2"/></g>'
             + hand('โลงหินแกะสลัก', 405, 150, 28, '#fff4dc', .9, 1.5, anchor='middle'))
    split = '<path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>'
    cat = tw('o:0>1@1.6-1.8; s:.5>1@1.6-2.0:back', contact(405, 822, 70, 7) + cat_sit('translate(405,640) scale(.9)', 'open', 0, 'smug'), (405, 700))
    body = L(.5, left + right + split + cat) + grade('#3a3a7a', .1) + fin('')
    shot('s05d', 5, 'มุก: คอนโดแมว vs โลงหิน · Punch-in หน้าแมว', 3.4, '0 0 1.0>60 40 1.3', body, key=2.6,
         notes=dict(cam='Split screen แล้ว Punch-in ฝั่งแมว', light='สองฝั่งต่างโทน', anim='คำเขียนมือขึ้นทีละฝั่ง · แมวเด้งเข้ามานั่งหน้าภูมิใจ', sfx='เสียงแผ่นเสียงสะดุด (record scratch) · ป๊อป'))

# ======================================================== SCENE 6 · dogs at work
def wall_painting(dogs=True):
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#d9bf8a"/><rect x="-80" y="-80" width="700" height="1120" fill="#000" filter="url(#stone)" opacity=".35"/>'
    bands = '<rect x="-80" y="260" width="700" height="10" fill="#2f5fa8"/><rect x="-80" y="660" width="700" height="10" fill="#2f5fa8"/>'
    flatdog = lambda x, y, s=1: (f'<g transform="translate({x},{y}) scale({s})"><path d="M -40,-30 C -20,-38 20,-38 36,-32 L 52,-50 L 70,-46 L 58,-30 L 44,-22 L 40,0 L 32,0 L 28,-18 L -24,-18 L -32,0 L -40,0 L -38,-18 C -48,-22 -54,-34 -62,-44 C -60,-50 -50,-40 -40,-30 Z" fill="#7a3e1e"/>'
                                 f'<path d="M 52,-50 L 50,-66 L 58,-50 Z" fill="#7a3e1e"/></g>')
    gazelle = lambda x, y: f'<g transform="translate({x},{y})"><path d="M -30,-30 C -10,-36 20,-36 30,-30 L 38,-46 L 44,-44 L 38,-28 L 30,0 L 24,0 L 22,-18 L -18,-18 L -22,0 L -28,0 L -30,-20 Z" fill="#b8742e"/><path d="M 38,-46 C 40,-60 48,-66 52,-64" stroke="#3a2010" stroke-width="2" fill="none"/></g>'
    hunter = f'<g transform="translate(90,560)"><circle cx="0" cy="-120" r="16" fill="#8a4a2a"/><path d="M -14,-104 L 14,-104 L 12,-50 L -12,-50 Z" fill="#8a4a2a"/><path d="M -14,-50 L 14,-50 L 18,-20 L -18,-20 Z" fill="#f4efe4"/><path d="M -10,-20 L -20,0 M 10,-20 L 20,0" stroke="#8a4a2a" stroke-width="7"/><path d="M 14,-100 L 50,-80" stroke="#8a4a2a" stroke-width="6"/><path d="M 50,-110 C 70,-90 70,-60 50,-40" stroke="#5a3a1a" stroke-width="3" fill="none"/></g>'
    figs = hunter + (flatdog(230, 560, 1.1) + flatdog(330, 570, 1.0) if dogs else '') + gazelle(460, 560)
    return bg + bands + glyph_band(20, 290, 500, 34, 11, '#2f5fa8', 'none', vertical=False) + figs

def s06a():
    paint = wall_painting()
    body = (L(.4, paint + glow(300, 500, 380, 'lampGlow', cls='', op=.35)) + L(.8, info_card(40, 110, 230, 60, 'ภาพเขียนในสุสาน', 'ภาพจำลองแบบศิลปะอียิปต์', .5))
            + tw('o:0>1@2.6-3.4', '<rect x="-80" y="-80" width="700" height="1120" fill="#f6e6c0"/>') + grade('#3a4a7a', .1) + fin('ภาพเขียนโบราณ'))
    shot('s06a', 6, 'ภาพเขียนหมาล่าสัตว์บนกำแพง แล้วกล้องเคลื่อนเข้า', 3.6, '-40 0 1.0>40 20 1.35', body, key=2.0, trans='dis:.35',
         notes=dict(cam='Dolly in เข้าหาหมาในภาพเขียน → Match cut เป็นฉากจริง', light='คบไฟส่องผนังเป็นวงอุ่น ขอบภาพมืด',
                    anim='แสงไฟไหวบนผนัง · ภาพเขียนจางเป็นแสงขาวต่อเข้าฉากถัดไป', sfx='บรรยากาศสุสาน · เสียงลม'))

def s06b():
    s = sky('day') + sun(110, 160, 26)
    dunes = ('<path d="M -120,560 C 60,520 200,560 360,530 C 480,510 560,540 660,520 L 660,1080 L -120,1080 Z" fill="#d8b47a"/>'
             '<path d="M -120,680 C 100,640 300,690 660,650 L 660,1080 L -120,1080 Z" fill="#e6c48a"/>')
    prints = ''.join(f'<g data-tw="o:0>.6@{.2+i*.18}-{.3+i*.18}"><ellipse cx="{540-i*48}" cy="{828+(i%2)*14}" rx="6" ry="3" fill="#a8824e"/></g>' for i, _ in enumerate(range(12)))
    runner = tw('x:420>-80@0-3.4:lin', contact(270, 820, 70, 6) + dog_side('translate(270,820) scale(-.95,.95)', 'run') + '<g class="dustdrift"><circle cx="360" cy="806" r="14" fill="#e6c48a" opacity=".6" filter="url(#b4)"/><circle cx="390" cy="800" r="18" fill="#e6c48a" opacity=".45" filter="url(#b4)"/></g>')
    gazelle = tw('x:420>-200@0-3.4:lin', '<g transform="translate(60,800) scale(-1.3,1.3)"><path d="M -30,-30 C -10,-36 20,-36 30,-30 L 38,-46 L 44,-44 L 38,-28 L 30,0 L 24,0 L 22,-18 L -18,-18 L -22,0 L -28,0 L -30,-20 Z" fill="#c08040"/></g>')
    body = (L(.05, s) + L(.2, pyramid(420, 520, 120, False, .5)) + L(.4, dunes) + L(.6, prints + gazelle + runner) + L(.8, dust(61, 30, (0, 600, 540, 900)))
            + L(1.6, '<g filter="url(#b8)"><path d="M -120,1000 C 100,940 300,980 660,930 L 660,1080 L -120,1080 Z" fill="#c49a5e"/></g>') + DAY_GRADE + fin('ภาพจำลองการล่า'))
    shot('s06b', 6, 'หมาวิ่งไล่ล่าผ่านทะเลทราย รอยเท้าปรากฏตามหลัง', 3.4, '60 0 1.0>-60 0 1.0', body, key=1.6, trans='dis:.4',
         notes=dict(cam='Tracking shot ตามหมา · ทรายฉากหน้าเบลอ', light='แดดจัดจากซ้าย เงาสั้นใต้ตัว · ทรายสะท้อนแสงอุ่นใต้ท้องหมา',
                    anim='หมาวิ่ง (gallop) · รอยเท้าขึ้นทีละรอย · ฝุ่นทรายฟุ้ง', sfx='ฝีเท้าบนทราย · ลมทะเลทราย · ดนตรีจังหวะเดิน'))

def s06c():
    s = sky('day') + sun(420, 150, 24)
    yard = ('<rect x="-120" y="640" width="780" height="440" fill="#c9a87a"/>' + house(-20, 660, 260, 240, 8) + palm(420, 660, 220, -6, False, 9))
    dog = contact(300, 760, 60, 6) + dog_side('translate(300,760) scale(.9)', 'proud', mouth='closed')
    owner = human('m', 'translate(430,470) scale(.62)', look=-4)
    cards = ''
    for i, (ic, txt) in enumerate([('hunt', 'ช่วยล่าสัตว์'), ('guard', 'เฝ้าบ้าน'), ('pet', 'เพื่อนมนุษย์')]):
        y = 110 + i * 70; t0 = .5 + i * .8
        cards += tw(f'o:0>1@{t0}-{t0+.3}; x:-40>0@{t0}-{t0+.45}:out', papyrus_card(30, y, 190, 54, icon(ic, 60, y + 27, 1.2, '#8a5a1a') + f'<text x="86" y="{y+33}" font-size="16" font-weight="600" fill="#2a1e14" {FONT_TH}>{txt}</text>'))
    body = (L(.05, s) + L(.4, yard) + L(.65, dog + owner) + L(.6, dust(62, 18, (0, 500, 540, 900))) + L(.9, cards) + DAY_GRADE + fin('บทบาทของหมา'))
    shot('s06c', 6, 'หมาเฝ้าหน้าบ้านและเดินตามเจ้าของ + การ์ดบทบาททีละใบ', 4.4, '0 0 1.04>30 0 1.0', body, key=3.6,
         notes=dict(cam='Medium · Pan ช้าตามเจ้าของ', light='แดดบ่าย เงาบ้านทอดเฉียง', anim='หมายืนอกผาย หางกระดิก หูหัน · การ์ด 3 ใบเลื่อนเข้าทีละใบ', sfx='เห่าสั้น 1 ครั้ง · ป๊อป x3'))

def s06d():
    s = sky('day')
    room = '<rect x="-80" y="-80" width="700" height="1120" fill="#d8c4a0"/><rect x="-80" y="640" width="700" height="440" fill="#b89a74"/>'
    a = tw('o:1>0@1.4-1.42', contact(270, 702, 90, 8) + cat_sleep('translate(270,700) scale(1.5)', 'loaf'))
    b = tw('o:0>1@1.4-1.42', contact(250, 702, 120, 8) + cat_sleep('translate(290,700) scale(1.3)', 'sprawl'))
    body = L(.4, s[:0] + room + beam([(380, -80), (520, -80), (420, 700), (200, 700)], 'beamSun', .5, 'b8') + a + b) + L(.6, dust(63, 16, (180, 200, 540, 700))) + DAY_GRADE + fin('')
    shot('s06d', 6, 'มุก: แมว "ทำงานหนัก" = เปลี่ยนท่านอน', 3.2, '0 0 1.0>0 0 1.0', body, key=2.2, trans='cut',
         notes=dict(cam='Static ล็อกกล้อง (comedic match cut) ให้เห็นแค่ท่าเปลี่ยน', light='ลำแดดตกบนตัวแมว', anim='นอนขด → ตัดเป็นนอนเหยียด แลบลิ้น', sfx='เพลงหยุด · เสียง "ฟึ่บ" เบา ๆ ตอนเปลี่ยนท่า'))

# ======================================================== SCENE 7 · Abuwtiyuw
def s07a():
    hall = palace_room(window=False)
    courtier = tw('x:-120>40@0-3:lin', human('m', 'translate(220,380) scale(.62)', look=3))
    dog = tw('x:-120>40@0-3:lin', contact(360, 664, 50, 5) + dog_side('translate(360,662) scale(.6)', 'stand'))
    body = L(.3, hall) + L(.6, courtier + dog) + L(.7, dust(71, 14)) + DAY_GRADE + fin('ภาพจำลองราชสำนัก')
    shot('s07a', 7, 'หมาเดินตามขุนนางในราชสำนัก', 3.0, '-30 0 1.0>30 0 1.04', body, key=1.6,
         notes=dict(cam='Tracking ด้านข้าง', light='แสงผนังขาว ทองเป็นไฮไลต์', anim='เดินพร้อมกัน หมาหางกระดิก', sfx='ฝีเท้าบนพื้นหิน · กริ๊งปลอกคอ'))

def s07b():
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#1c1e2c"/>'
    stone = ('<rect x="110" y="220" width="320" height="520" fill="#cfc3a8"/><rect x="110" y="220" width="320" height="520" fill="#000" filter="url(#stone)" opacity=".45"/>'
             + ''.join(glyph_band(126 + i * 30, 236, 24, 488, 30 + i, '#6a5a44', 'none') for i in range(10)))
    sweep = tw('x:-260>520@.3-2.6:inout', '<rect x="0" y="200" width="120" height="560" fill="#fff2d0" opacity=".35" filter="url(#b16)" style="mix-blend-mode:screen" transform="skewX(-12)"/>')
    name = (drawpath('M 160,300 L 160,660', '#e0b04a', 3, 1.8, 2.6) + hand('Abuwtiyuw', 270, 180, 50, '#f6d98a', 2.0, 3.0, anchor='middle', font=FONT_HAND_EN)
            + hand('อาบูติยู', 270, 206, 18, '#e6dcff', 2.6, 3.2, anchor='middle'))
    card_ = info_card(40, 770, 300, 64, 'จารึก 10 แถว พบที่กีซา ปี 1935', 'ไม่ทราบพระนามกษัตริย์ · ไม่พบหลุมศพหมา', 3.0, 200, 700)
    note = tw('o:0>1@.5-1', f'<text x="270" y="910" text-anchor="middle" font-size="12" fill="#b8b0d0" {FONT_TH}>ภาพจำลองแผ่นจารึก · ไม่ใช่ข้อความจริงทีละตัวอักษร</text>')
    body = L(.3, bg) + L(.55, stone + sweep) + L(.85, name + card_ + note) + COOL_GRADE + fin('หลักฐานจริง')
    shot('s07b', 7, 'แสงกวาดผ่านแผ่นจารึก เผยชื่อ Abuwtiyuw', 4.6, '0 30 1.15>0 0 1.0', body, key=3.8,
         notes=dict(cam='Close-up พื้นผิว → Dolly out', light='Light sweep ทแยงผ่านจารึก เงาร่องอักษรชัด', anim='แสงกวาด · เส้นทองไล่ตามคอลัมน์ · ชื่อเขียนมือ', sfx='เสียงหินครืด · โทนลึกลับ'))

def s07c():
    bg = papyrus_card(-20, -20, 580, 1000)
    base = drawpath('M 60,470 L 480,470', '#5a3a1a', 3, .2, 1.2)
    pts = [(90, 'ราชอาณาจักรเก่า', 'อาบูติยู', 'ราว 4,300 ปีก่อน', 'dog'), (250, 'ราชอาณาจักรใหม่', 'ทามิว', 'ราว 3,350 ปีก่อน', 'cat'), (420, 'สมัยกรีก', 'เฮโรโดตุส', 'ราว 2,450 ปีก่อน', 'eye')]
    out = ''
    for i, (x, era, who, when, ic) in enumerate(pts):
        t0 = .8 + i * .8
        out += pop(t0, f'<circle cx="{x}" cy="470" r="12" fill="#b8862e"/>', x, 470)
        out += tw(f'o:0>1@{t0+.1}-{t0+.4}; y:10>0@{t0+.1}-{t0+.5}:out',
                  icon(ic, x, 400, 1.7, '#8a5a1a') + f'<text x="{x}" y="520" text-anchor="middle" font-size="16" font-weight="700" fill="#2a1e14" {FONT_TH}>{who}</text>'
                  f'<text x="{x}" y="542" text-anchor="middle" font-size="12" fill="#5a4630" {FONT_TH}>{era}</text><text x="{x}" y="560" text-anchor="middle" font-size="12" fill="#5a4630" {FONT_TH}>{when}</text>')
    link = drawpath('M 90,380 C 140,320 200,320 250,380', '#b8492e', 2, 2.6, 3.2, 'stroke-dasharray="5 5"')
    title = hand('ห่างกันราว 1,000 ปี', 170, 300, 20, '#5a2a1a', 3.0, 3.6, anchor='middle', extra='stroke-width="0"')
    body = L(.4, bg + base + out + link + title) + grade('#3a4a7a', .08) + fin('ไทม์ไลน์')
    shot('s07c', 7, 'Timeline: อาบูติยู ↔ ทามิว ↔ เฮโรโดตุส', 4.2, '0 0 1.0>0 -10 1.05', body, key=3.8,
         notes=dict(cam='Graphic plate บนกระดาษปาปิรัส · Push in เบา ๆ', light='กระดาษอุ่น กรอบทอง', anim='เส้นเวลาวาด · จุดเด้งทีละจุด · เส้นเชื่อมสองหลักฐาน', sfx='ปากกาขีด · ป๊อป x3'))

# ======================================================== SCENE 8 · Anubis
def s08a():
    s = sky('night') + stars(81, 90, (-60, -60, 600, 500)) + '<circle cx="110" cy="140" r="26" fill="#eef1fb"/><circle cx="110" cy="140" r="120" fill="url(#moonGlow)"/>'
    pylon = ('<path d="M 40,700 L 70,260 L 220,260 L 230,700 Z" fill="#3a3a56"/><path d="M 310,700 L 320,260 L 470,260 L 500,700 Z" fill="#2c2c46"/>'
             '<path d="M 220,700 L 220,330 L 320,330 L 320,700 Z" fill="#141428"/>' + glyph_band(90, 300, 110, 30, 81, '#7a7aa8', 'none', vertical=False)
             + glyph_band(340, 300, 110, 30, 82, '#7a7aa8', 'none', vertical=False))
    lamps = oil_lamp(200, 700, 1.1, 160) + oil_lamp(340, 700, 1.1, 160)
    dog = contact(270, 782, 50, 6) + dog_side('translate(270,780) scale(.7)', 'proud')
    body = (L(.05, s) + L(.35, pylon + '<rect x="-120" y="700" width="780" height="380" fill="#2a2a40"/>' + lamps) + L(.65, dog) + L(.6, dust(81, 18, (150, 500, 400, 780), '#ffe2b8'))
            + COOL_GRADE + fin('ยามค่ำคืน'))
    shot('s08a', 8, 'หมายืนหน้าวิหารยามค่ำ ตะเกียงสองข้าง', 3.6, '0 60 1.0>0 0 1.12', body, key=2.4,
         notes=dict(cam='Wide มุมต่ำ · Dolly in ไปที่ประตูวิหาร', light='จันทร์เย็นเป็น backlight · ตะเกียงสองข้างอุ่น (คู่สีเย็น/อุ่น)', anim='เปลวไฟไหว · หมาหูกระดิกมองเข้าประตู', sfx='จิ้งหรีดกลางคืน · โดรนลึกลับ'))

def s08b():
    hall = '<rect x="-80" y="-80" width="700" height="1120" fill="#141626"/>'
    cols = column(60, 60, 900, 70, True, 1) + column(480, 60, 900, 70, True, 2)
    beams = beam([(150, -80), (230, -80), (330, 900), (200, 900)], 'beamCool', .9, 'b8') + beam([(330, -80), (390, -80), (460, 900), (360, 900)], 'beamCool', .6, 'b8')
    god = tw('o:0>1@.2-1.6', anubis('translate(250,330) scale(1.05)', 'litMoon'))
    name = hand('Anubis · เทพอนูบิส', 270, 150, 28, '#f6d98a', 1.4, 2.4, anchor='middle', font=FONT_HAND_EN)
    roles = ''
    for i, (ic, txt) in enumerate([('ankh', 'การทำมัมมี่'), ('shield', 'ปกป้องผู้ตาย'), ('eye', 'พิธีกรรมหลังความตาย')]):
        y = 220 + i * 46; t0 = 2.2 + i * .6
        roles += tw(f'o:0>1@{t0}-{t0+.3}; x:20>0@{t0}-{t0+.4}:out', icon(ic, 380, y, 1.0) + f'<text x="400" y="{y+5}" font-size="14" font-weight="600" fill="#fff4dc" {FONT_TH} style="paint-order:stroke" stroke="#140c18" stroke-width="3">{txt}</text>')
    body = (L(.25, hall + beams) + L(.5, god) + L(.8, cols) + L(.6, dust(82, 30, (100, 0, 480, 900), '#dfe8ff')) + L(.95, labelband(150) + name + roles)
            + COOL_GRADE + fin('ความเชื่อทางศาสนา'))
    shot('s08b', 8, 'อนูบิสปรากฏในห้องโถงเสาหิน (มุมต่ำ)', 4.8, '0 80 1.2>0 0 1.0', body, key=4.2,
         notes=dict(cam='Low angle · Tilt up ช้า · เสาฉากหน้าเลื่อนผ่าน', light='ลำแสงจันทร์ผ่านเสา (volumetric) · Rim ฟ้าเงินที่ขอบอนูบิส', anim='ค่อย ๆ ปรากฏจากความมืด · หูกระดิก · ฝุ่น · รายการบทบาทเลื่อนเข้า', sfx='โดรนต่ำ + ฉาบยาว · เสียงลมในวิหาร'))

def s08c():
    bg = papyrus_card(-20, -20, 580, 1000)
    beam_ = drawpath('M 270,180 L 270,560', '#8a5a1a', 4, .2, .7) + drawpath('M 130,260 L 410,260', '#8a5a1a', 4, .5, 1.0)
    tilt = tw('r:0>-4@2.0-3.0:inout', drawpath('M 130,260 L 110,360 M 130,260 L 150,360 M 410,260 L 390,360 M 410,260 L 430,360', '#8a5a1a', 2, 1.0, 1.4)
              + pop(1.4, f'<path d="M 90,360 L 170,360 L 160,376 L 100,376 Z" fill="#b8862e"/>{icon("heart", 130, 340, 1.4, "#b8492e", 2.4)}', 130, 360)
              + pop(1.8, f'<path d="M 370,360 L 450,360 L 440,376 L 380,376 Z" fill="#b8862e"/>{icon("feather", 410, 336, 1.5, "#2f5fa8", 2.4)}', 410, 360), (270, 260))
    labels = (hand('หัวใจผู้ตาย', 130, 420, 18, '#5a2a1a', 1.6, 2.2, anchor='middle', extra='stroke-width="0"')
              + hand('ขนนกแห่งมาอัต', 410, 420, 18, '#2a3a6a', 2.0, 2.6, anchor='middle', extra='stroke-width="0"'))
    anub = g(anubis('', None), 'translate(230,640) scale(.42)')
    note = tw('o:0>1@2.4-2.8', f'<text x="270" y="560" text-anchor="middle" font-size="15" font-weight="600" fill="#5a2a1a" {FONT_TH}>ความเชื่อเรื่องการชั่งหัวใจ</text>'
              f'<text x="270" y="582" text-anchor="middle" font-size="12" fill="#5a4630" {FONT_TH}>ตามคัมภีร์ของผู้ตาย · เป็นความเชื่อทางศาสนา ไม่ใช่เหตุการณ์จริง</text>')
    body = L(.4, bg + beam_ + tilt + labels + anub + note) + grade('#3a4a7a', .08) + fin('ความเชื่อทางศาสนา')
    shot('s08c', 8, 'กราฟิกการชั่งหัวใจกับขนนกแห่งมาอัต', 4.4, '0 -20 1.05>0 10 1.0', body, key=3.6,
         notes=dict(cam='Graphic plate · Slow pan ลง', light='กระดาษปาปิรัสอุ่น', anim='ตาชั่งวาดเส้น · หัวใจกับขนนกเด้งขึ้น · คานเอียงช้า ๆ', sfx='เสียงตาชั่งไม้ก๊อก · โทนลึกลับ'))

# ======================================================== SCENE 9 · mourning (Herodotus)
def s09a():
    scroll = (papyrus_card(40, 140, 460, 620) + ''.join(f'<path d="M 80,{y} q 90,-3 180,0 t 180,0" stroke="#5a4630" stroke-width="1.4" fill="none" opacity=".5"/>' for y in range(220, 720, 26))
              + '<rect x="30" y="120" width="480" height="30" rx="14" fill="#b89a6a"/><rect x="30" y="750" width="480" height="30" rx="14" fill="#b89a6a"/>')
    title = hand('Herodotus', 270, 300, 50, '#5a2a1a', .4, 1.2, anchor='middle', font=FONT_HAND_EN, extra='stroke-width="0"') + hand('Histories · Book II · 66', 270, 340, 22, '#5a2a1a', 1.0, 1.8, anchor='middle', font=FONT_HAND_EN, extra='stroke-width="0"')
    note = info_card(130, 820, 280, 60, 'คำบอกเล่าของนักเขียนกรีก', 'ราว 430 ปีก่อนคริสตกาล', 1.8)
    body = L(.4, '<rect x="-80" y="-80" width="700" height="1120" fill="#2a2030"/>' + glow(270, 450, 420, 'lampGlow', cls='', op=.4) + scroll + title) + L(.8, note) + grade('#3a3a6a', .1) + fin('บันทึกโบราณ')
    shot('s09a', 9, 'ม้วนบันทึกของเฮโรโดตุส', 3.6, '0 0 1.0>0 -20 1.12', body, key=2.6, trans='dis:.4',
         notes=dict(cam='Insert · Dolly in เข้าหาข้อความ → เข้าภาพจำลอง', light='ตะเกียงอุ่นบนกระดาษ ขอบมืด', anim='ชื่อและเลขบทเขียนมือ', sfx='กระดาษม้วนคลี่'))

def s09b():
    left = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#3a4a6a"/>' + g(human_head('m', 'short', False, 'sad', 1, 'sad'), 'translate(135,330) scale(2.4)')
            + drawpath('M 70,300 C 90,292 108,292 122,298 M 148,298 C 162,292 180,292 200,300', '#ffd84a', 2.4, 1.0, 1.8, 'stroke-dasharray="5 4"')
            + hand('แมวจากไป: โกนคิ้ว', 135, 150, 22, '#fff4dc', 1.2, 2.0, anchor='middle'))
    right = (f'<rect x="270" y="-80" width="350" height="1120" fill="#5a3a4a"/>' + g(human_head('m', 'shaved', False, 'sad', -1, 'sad'), 'translate(405,330) scale(2.4)')
             + drawpath('M 330,250 C 340,190 470,190 480,250', '#ffd84a', 2.4, 2.2, 3.0, 'stroke-dasharray="5 4"')
             + drawpath('M 340,300 C 360,292 378,292 392,298 M 418,298 C 432,292 450,292 470,300', '#ffd84a', 2.4, 2.6, 3.2, 'stroke-dasharray="5 4"')
             + hand('หมาจากไป: โกนผมและขนทั้งตัว', 405, 150, 18, '#fff4dc', 2.4, 3.2, anchor='middle'))
    split = '<path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>'
    body = L(.5, left + right + split) + grade('#3a3a6a', .1) + fin('Histories 2.66')
    shot('s09b', 9, 'Split screen: ไว้ทุกข์แมว (ไม่มีคิ้ว) vs ไว้ทุกข์หมา (โกนหัว)', 4.4, '0 0 1.0>0 0 1.04', body, key=3.6,
         notes=dict(cam='Split screen ใบหน้าใกล้', light='แสงนุ่มเศร้า เย็นเล็กน้อย', anim='เส้นประวาดรอบคิ้วและศีรษะ · ข้อความขึ้นตามบรรยาย', sfx='ดนตรีเบาลง · เสียงขีดเส้น'))

def s09c():
    street = (sky('day') + '<rect x="-120" y="620" width="780" height="460" fill="#c9a87a"/>' + house(-40, 640, 200, 220, 11) + house(360, 640, 220, 240, 12) + palm(250, 640, 200, 4, False, 12))
    a = tw('x:-160>0@0-1.2:out', human('m', 'translate(170,400) scale(.62)', hair='short', brows=False, mouth='flat', look=4, expr='sad'))
    b = tw('x:160>0@0-1.2:out', human('m', 'translate(370,400) scale(.62)', hair='shaved', brows=False, mouth='flat', look=-4, expr='sad'))
    body = L(.3, street) + L(.6, a + b) + L(.6, dust(91, 16, (0, 500, 540, 900))) + DAY_GRADE + fin('')
    shot('s09c', 9, 'สองคนเดินมาเจอกัน มองหน้ากันเงียบ ๆ', 3.4, '0 0 1.0>0 -30 1.1', body, key=2.4,
         notes=dict(cam='Two-shot → ตัด Close-up ทีละคน (ช็อตถัดไป)', light='แดดบ่ายนุ่ม', anim='เดินเข้าเฟรมจากสองข้าง หยุด มองกัน กะพริบตา', sfx='ดนตรีหยุด · ลมพัดเงียบ ๆ'))

def s09d():
    bg = sky('day') + '<rect x="-120" y="620" width="780" height="460" fill="#c9a87a"/>'
    a = tw('o:1>0@1.2-1.22', g(human_head('m', 'short', False, 'flat', 6, 'sad'), 'translate(270,380) scale(4.2)'))
    b = tw('o:0>1@1.2-1.22', g(human_head('m', 'shaved', False, 'flat', -6, 'sad'), 'translate(270,380) scale(4.2)'))
    body = L(.4, bg + a + b) + DAY_GRADE + fin('')
    shot('s09d', 9, 'Punch-in หน้าทีละคน (ความเงียบชวนขำ)', 2.6, '0 0 1.0>0 0 1.06', body, key=.8, trans='cut',
         notes=dict(cam='Close-up สลับ (punch-in)', light='ใบหน้าสว่างจากซ้าย', anim='กะพริบตาช้า ๆ ไม่มีบทพูด', sfx='เงียบ · ลมเบา (awkward silence 1.2 วิ)'))

# ======================================================== SCENE 10 · mummies
def s10a():
    corridor = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#tomb)"/>' + ''.join(f'<path d="M -80,{y} L 640,{y}" stroke="#0e0e18" stroke-width="2"/>' for y in range(60, 960, 64))
    niches = ''
    for row in range(3):
        for col_ in range(4):
            x = 20 + col_ * 140; y = 200 + row * 200
            niches += f'<rect x="{x}" y="{y}" width="110" height="150" fill="#0c0c16"/>'
            niches += mummy(x + 40, y + 148, .9, 'cat') if (row + col_) % 2 == 0 else mummy(x + 56, y + 148, .9, 'dog')
            niches += jar(x + 90, y + 148, .6, '#7a5a4a')
    torch = beam([(470, 300), (520, 300), (420, 960), (200, 960)], 'beamWarm', .5, 'b16') + glow(500, 300, 220, 'fireGlow')
    body = (L(.3, corridor + niches) + L(.5, torch) + L(.6, dust(101, 30, (100, 200, 540, 960), '#d8dcff')) + L(1.5, '<g filter="url(#b8)"><rect x="-80" y="-80" width="120" height="1120" fill="#0a0a12"/><rect x="500" y="-80" width="140" height="1120" fill="#0a0a12"/></g>')
            + grade('#1a2a5a', .3) + fin('หลักฐานทางโบราณคดี'))
    shot('s10a', 10, 'ทางเดินสุสานเต็มไปด้วยมัมมี่สัตว์และภาชนะ', 4.6, '0 -60 1.1>0 60 1.25', body, key=2.4, trans='whoosh:.45',
         notes=dict(cam='Dark tomb tracking shot · เดินลึกเข้าไป · เสาฉากหน้าเบลอ', light='คบเพลิงเดียวอุ่น ที่เหลือเย็นเทาน้ำเงิน (ไม่มืดจนมองไม่เห็น)',
                    anim='ฝุ่นลอย · แสงคบไหว · ไม่มีภาพรุนแรง', sfx='ดนตรีลดลงเป็นโดรนต่ำ · หยดน้ำ · ลมในอุโมงค์'))

def s10b():
    bg = '<rect x="-80" y="-80" width="700" height="1120" fill="#0e1420"/>' + ''.join(f'<path d="M -80,{y} L 640,{y}" stroke="#1a2a40" stroke-width="1"/>' for y in range(0, 960, 40))
    mum = g(mummy(0, 0, 3.6, 'cat'), 'translate(270,700)')
    skeleton = ('<g transform="translate(270,700) scale(3.6)" stroke="#bff0ff" stroke-width="1.2" fill="none">'
                '<ellipse cx="0" cy="-84" rx="7" ry="6"/><path d="M 0,-78 L 0,-10"/>' + ''.join(f'<path d="M -6,{-70+i*8} C -9,{-66+i*8} 9,{-66+i*8} 6,{-70+i*8}"/>' for i in range(7))
                + '<path d="M -8,-10 C -10,0 10,0 8,-10 M -6,-2 L -8,0 M 6,-2 L 8,0"/></g>')
    reveal = tw('o:0>1@.3-.5', f'<g class="xr">{skeleton}</g>')
    scan = tw('y:-420>40@.4-3.2:inout', '<rect x="80" y="660" width="380" height="6" fill="#8fe6ff"/><rect x="80" y="610" width="380" height="60" fill="url(#scanGlow)"/>')
    clip_reveal = tw('w:0>1@.4-3.2', '')
    card_ = info_card(30, 110, 300, 64, 'สแกน micro-CT มัมมี่ลูกแมว', 'Scientific Reports 2020 · ไม่ต้องแกะผ้า', 1.0)
    note = tw('o:0>1@2.6-3', f'<text x="270" y="910" text-anchor="middle" font-size="12" fill="#9ab0d0" {FONT_TH}>ภาพกราฟิกจำลองแนวคิดการสแกน ไม่ใช่ภาพสแกนจริง</text>')
    body = L(.4, bg + mum + reveal + scan) + L(.8, card_ + note) + grade('#1a2a5a', .25) + fin('ปัจจุบัน · ห้องแล็บ')
    shot('s10b', 10, 'Match cut สู่ปัจจุบัน: เส้นสแกนเผยโครงภายในมัมมี่', 4.4, '0 20 1.0>0 0 1.06', body, key=3.0, trans='whoosh:.4',
         notes=dict(cam='Match cut อดีต → ปัจจุบัน · ภาพนิ่งกึ่งกลาง ให้เส้นสแกนเคลื่อน', light='แสงฟ้าเย็นจากจอสแกน', anim='เส้นสแกนเลื่อนลง · โครงร่างโปร่งใสค่อย ๆ ปรากฏ (transparent layer)', sfx='เสียงเครื่องสแกนฮึ่ม · บี๊บเบา ๆ'))

def s10c():
    left = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#2a3a5a"/>' + papyrus_card(20, 250, 230, 380) + mummy(135, 560, 2.0, 'cat')
            + f'<text x="135" y="600" text-anchor="middle" font-size="15" font-weight="700" fill="#2a1e14" {FONT_TH}>สัตว์เลี้ยงที่ถูกฝัง</text>'
            + f'<text x="135" y="618" text-anchor="middle" font-size="11" fill="#5a4630" {FONT_TH}>เช่น ทามิว · มีหลักฐานน้อยกว่า</text>')
    right = (f'<rect x="270" y="-80" width="350" height="1120" fill="#1e2840"/>' + papyrus_card(290, 250, 230, 380)
             + ''.join(mummy(345 + i * 30, 560, .9, 'cat') for i in range(4))
             + f'<text x="405" y="600" text-anchor="middle" font-size="15" font-weight="700" fill="#2a1e14" {FONT_TH}>มัมมี่เครื่องถวาย</text>'
             + f'<text x="405" y="618" text-anchor="middle" font-size="11" fill="#5a4630" {FONT_TH}>จำนวนมหาศาล · สุสานอนูบิส ซักคารา</text>')
    stat = info_card(110, 110, 320, 64, 'สุสานอนูบิส ซักคารา: ราว 8 ล้านตัว', 'ส่วนใหญ่เป็นสุนัข (ประมาณการ · Antiquity 2015)', 1.4)
    body = L(.5, tw('o:0>1@0-.4', left) + tw('o:0>1@.6-1.0', right) + '<path d="M 270,-80 L 270,1040" stroke="#c8d0e6" stroke-width="3"/>') + L(.85, stat) + grade('#1a2a5a', .22) + fin('หลักฐานทางโบราณคดี')
    shot('s10c', 10, 'กราฟิกแยก: สัตว์เลี้ยงที่ถูกฝัง vs มัมมี่เครื่องถวาย', 4.6, '0 0 1.0>0 -10 1.04', body, key=3.8,
         notes=dict(cam='Split graphic · Push in ช้า', light='โทนเย็นจริงจัง', anim='สองฝั่งขึ้นทีละฝั่ง · ตัวเลขประมาณการเลื่อนขึ้น', sfx='ดนตรีจริงจัง ไม่เร่ง · ป๊อปเบา'))

# ======================================================== SCENE 11 · comparison board
def s11a():
    bg = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#7a3e34"/><rect x="270" y="-80" width="350" height="1120" fill="#2a4a7a"/>'
          '<path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>')
    cat = contact(135, 470, 70, 7) + cat_sit('translate(135,310) scale(.85)', 'half')
    dog = contact(405, 470, 60, 7) + dog_sit('translate(405,280) scale(.8)', 'eager')
    items_c = [('mouse', 'ควบคุมสัตว์รบกวน'), ('grain', 'ปกป้องเสบียง'), ('pet', 'เป็นสัตว์เลี้ยง'), ('lotus', 'เชื่อมโยงเทพีบัสเตต')]
    items_d = [('hunt', 'ช่วยล่าสัตว์'), ('guard', 'เฝ้าระวัง'), ('family', 'เป็นเพื่อนมนุษย์'), ('ankh', 'เชื่อมโยงโลกหลังความตาย')]
    rows = ''
    for i in range(4):
        tc, td = 1.0 + i * 1.5, 1.7 + i * 1.5
        y = 520 + i * 0
    # lists placed in the upper zone so they never sit under the subtitles
    rows = ''
    for i, ((ic, txt), (ic2, txt2)) in enumerate(zip(items_c, items_d)):
        y = 90 + i * 44; tc = .8 + i * 1.4; td = 1.5 + i * 1.4
        rows += tw(f'o:0>1@{tc}-{tc+.25}; x:-30>0@{tc}-{tc+.4}:out', icon(ic, 34, y, .9) + f'<text x="52" y="{y+5}" font-size="14" font-weight="600" fill="#fff4dc" {FONT_TH} style="paint-order:stroke" stroke="#140c18" stroke-width="3">{txt}</text>')
        rows += tw(f'o:0>1@{td}-{td+.25}; x:30>0@{td}-{td+.4}:out', icon(ic2, 296, y, .9) + f'<text x="314" y="{y+5}" font-size="14" font-weight="600" fill="#fff4dc" {FONT_TH} style="paint-order:stroke" stroke="#140c18" stroke-width="3">{txt2}</text>')
    head = hand('ฝั่งแมว', 135, 60, 22, '#ffd8a8', .2, .7, anchor='middle') + hand('ฝั่งหมา', 405, 60, 22, '#cfe0ff', .4, .9, anchor='middle')
    tie = pop(6.6, f'<rect x="170" y="500" width="200" height="44" rx="22" fill="#120e1c" stroke="#e0b04a" stroke-width="2"/><text x="270" y="528" text-anchor="middle" font-size="16" font-weight="700" fill="#e0b04a" {FONT_TH}>บทบาทต่างกัน</text>', 270, 522)
    body = L(.4, bg) + L(.6, cat + dog) + L(.9, labelband(120) + head + rows + tie) + grade('#3a3a7a', .1) + fin('สรุป')
    shot('s11a', 11, 'กระดานเปรียบเทียบ: หัวข้อขึ้นทีละรายการ ไม่ประกาศผู้ชนะ', 7.8, '0 0 1.0>0 -10 1.04', body, key=7.4,
         notes=dict(cam='Split screen comparison · Push in เบา ๆ', light='สองฝั่งสองโทน Rim ตามตัวละคร', anim='ไอคอนและข้อความขึ้นสลับฝั่งตามบรรยาย · แมวหาว หมาหางกระดิก · ป้าย "บทบาทต่างกัน" เด้ง (ไม่มีคะแนน)', sfx='ป๊อป/คลิกนุ่มทุกหัวข้อ · ดนตรีกลับมาสนุก'))

def s11b():
    bg = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#7a3e34"/><rect x="270" y="-80" width="350" height="1120" fill="#2a4a7a"/>'
          '<path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>')
    body = L(.4, bg) + L(.6, g(cat_head('half', 4, 'flat'), 'translate(135,380) scale(2.2)') + g(dog_head_front('eager', -3), 'translate(405,390) scale(2.1)')) + grade('#3a3a7a', .1) + fin('')
    shot('s11b', 11, 'Reaction: หมาตื่นเต้น แมวเหลือบมองด้วยหน้าตาย', 2.6, '0 0 1.0>0 0 1.08', body, key=1.6, trans='cut',
         notes=dict(cam='Close-up คู่ (reaction)', light='เดียวกับช็อตก่อน', anim='หมาหอบหางกระดิก · แมวเหลือบมอง กะพริบช้า', sfx='หมาเห่าสั้น · เงียบ'))

# ======================================================== SCENE 12 · ending
def dusk_home():
    s = sky('dusk') + sun(420, 380, 30, True) + birds(300, 4, 21, '#2a2040', 20)
    far = pyramid(380, 520, 260, True, .2) + pyramid(200, 520, 160, True, .3)
    river = nile(520, 620, True, '#ffd8b8')
    bank = ('<path d="M -120,600 C 80,590 260,602 660,586 L 660,1080 L -120,1080 Z" fill="#8a6870"/>'
            + house(250, 700, 230, 200, 20, True, True) + palm(80, 700, 260, 10, True, 20) + reeds(500, 720, 10, 90, 21, dark=True))
    return s, far, river, bank

def s12a():
    s, far, river, bank = dusk_home()
    ground = '<rect x="-120" y="700" width="780" height="380" fill="#7a5a64"/>'
    owner = tw('x:-260>0@0-2.0:out', contact(140, 922, 50, 6) + human('m', 'translate(140,460) scale(1.0)', look=4))
    dog = tw('x:300>0@.6-1.6:out', contact(300, 922, 70, 7) + dog_side('translate(300,920) scale(-1.05,1.05)', 'stand', mouth='pant'))
    cat = contact(450, 832, 50, 6) + tw('o:1>0@2.6-2.62', cat_sleep('translate(450,830) scale(.55)', 'loaf', eye='closed')) + tw('o:0>1@2.6-2.62; o:1>0@3.6-3.62', cat_sleep('translate(450,830) scale(.55)', 'loaf', eye='half')) + tw('o:0>1@3.6-3.62', cat_sleep('translate(450,830) scale(.55)', 'loaf', eye='closed'))
    body = (L(.05, s) + L(.2, far) + L(.35, river) + L(.55, bank + ground) + L(.75, owner + dog + cat) + L(.6, dust(121, 20, (0, 500, 540, 900), '#ffe2c8'))
            + DUSK_GRADE + fin('ยามเย็นริมไนล์'))
    shot('s12a', 12, 'เจ้าของกลับบ้าน หมาวิ่งต้อนรับ แมวเหลือบมองแล้วนอนต่อ', 5.4, '0 0 1.0>20 10 1.05', body, key=3.0,
         notes=dict(cam='Wide two-shot · Pan ตามเจ้าของเดินเข้าเฟรม', light='พระอาทิตย์ตกด้านหลัง (backlight พีช) · ฟ้าน้ำเงินม่วง ไม่ติดส้มทั้งภาพ · หน้าต่างบ้านอุ่น',
                    anim='เจ้าของเดินเข้ามา · หมาวิ่งหางกระดิกหอบ · แมวลืมตาครึ่งหนึ่ง แล้วหลับต่อ', sfx='หมาเห่าดีใจ · ฝีเท้า · นกกลับรัง'))

def s12b():
    s, far, river, bank = dusk_home()
    face = tw('o:1>0@2.6-3.0', '<rect x="-80" y="-80" width="700" height="1120" fill="#6a4a5a"/>' + g(cat_head('half', 0, 'flat'), 'translate(270,380) scale(4.4)'))
    wide = L(.05, s) + L(.2, far) + L(.35, river) + L(.55, bank + '<rect x="-120" y="700" width="780" height="380" fill="#7a5a64"/>' + contact(300, 812, 30, 4) + cat_sleep('translate(300,810) scale(.35)', 'loaf'))
    body = wide + L(.5, face) + DUSK_GRADE + fin('')
    shot('s12b', 12, 'ซูมหน้าแมวมองกล้องอย่างไม่รู้สึกผิด → Dolly out ภาพไนล์ยามเย็น', 5.2, '0 0 1.0>0 0 1.0', body, key=1.6,
         notes=dict(cam='Close-up นิ่ง (เงียบ) → Dolly out เผยบ้าน พีระมิด ฟ้ายามเย็น', light='พีชย้อนแสง ฟ้าน้ำเงินม่วง', anim='แมวกะพริบช้าหนึ่งครั้งมองกล้อง · ภาพถอยกว้าง', sfx='เงียบ 1.2 วิ · ดนตรีปิดท้ายอบอุ่น → โลโก้ Odd Hours'))

for fn in (s01a, s01b, s01c, s02a, s02b, s03a, s03b, s03c, s03d, s03e, s04a, s04b, s04c, s05a, s05b, s05c, s05d,
           s06a, s06b, s06c, s06d, s07a, s07b, s07c, s08a, s08b, s08c, s09a, s09b, s09c, s09d, s10a, s10b, s10c, s11a, s11b, s12a, s12b):
    fn()
