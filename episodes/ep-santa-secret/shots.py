"""14 shots for 'The Secret of Santa Claus' (540x960 design units, rendered x2 later).
Each shot = parallax layers (.L data-d) + tweens (data-tw) driven by anim.js.
Tween syntax: "prop:a>b@t0-t1[:ease]; ..."  props: o x y s sx sy r dash w(wipe)."""
import math, random
from kit import *

def L(d, inner, extra=''):
    return f'<g class="L" data-d="{d}"{extra}>{inner}</g>'

def tw(spec, inner, origin=None, cls=''):
    o = f' data-or="{origin[0]} {origin[1]}"' if origin else ''
    c = f' class="{cls}"' if cls else ''
    return f'<g data-tw="{spec}"{o}{c}>{inner}</g>'

def labelband(y):
    return f'<rect x="-80" y="{y-60}" width="700" height="90" fill="#0b0812" opacity=".55" filter="url(#b16)"/>'

def hand(text, x, y, size, col='#f4ead6', t0=0, t1=1, anchor='start', font=FONT_HAND_TH, weight=600, rot=0, extra=''):
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return (f'<g data-tw="w:0>1@{t0}-{t1}"><text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {font}{tr} style="paint-order:stroke" stroke="#140c18" stroke-opacity=".55" stroke-width="3" {extra}>{text}</text></g>')

def drawpath(d, col, w, t0, t1, dash=None, extra=''):
    if dash:  # dashed line revealed by a wipe
        return f'<g data-tw="w:0>1@{t0}-{t1}"><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round" {extra}/></g>'
    return f'<path d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" data-tw="dash:1>0@{t0}-{t1}" {extra}/>'

def card(x, y, w, h, title, body, t0, tx=None, ty=None):
    """House explanation card: off-white card, dashed leader to the point being explained."""
    lead = f'<path d="M {x + w/2},{y + h} L {tx},{ty}" stroke="#f4ead6" stroke-width="1.6" stroke-dasharray="4 4" fill="none"/><circle cx="{tx}" cy="{ty}" r="4" fill="#f4ead6"/>' if tx else ''
    return tw(f'o:0>1@{t0}-{t0+.4}; y:10>0@{t0}-{t0+.5}:out',
              f'{lead}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#f6efe2"/>'
              f'<text x="{x+14}" y="{y+26}" font-size="15" font-weight="500" fill="#2a2036" {FONT_TH}>{title}</text>'
              f'<text x="{x+14}" y="{y+48}" font-size="12.5" fill="#5a5068" {FONT_TH}>{body}</text>')

SHOTS = []
def shot(sid, scene, title, t0, t1, cam, body, tagtext='', key=None, trans='dis:.4', notes=None):
    SHOTS.append(dict(id=sid, scene=scene, title=title, t0=t0, t1=t1, dur=round(t1 - t0, 2), cam=cam,
                      body=body, tag=tagtext, key=key if key is not None else (t1 - t0) * .7, trans=trans, notes=notes or {}))

def frame_finish(tagtext, extra=''):
    t = tag(tagtext) if tagtext else ''
    return extra + finish() + t

# ==================================================================== S01a  book on the table
def s01a():
    planks = ''.join(f'<rect x="{x}" y="-60" width="3" height="1080" fill="#2a141e" opacity=".35"/>' for x in range(-40, 600, 62))
    table = (f'<rect x="-60" y="-60" width="660" height="1080" fill="url(#table)"/>'
             f'<rect x="-60" y="-60" width="660" height="1080" fill="#000" filter="url(#woodgrain)" opacity=".9"/>{planks}')
    moon_patch = (f'<g class="pass-key"><polygon points="300,-40 640,-40 640,520 430,620" fill="#bcd0ff" opacity=".16" filter="url(#b16)" style="mix-blend-mode:screen"/>'
                  f'<path d="M 470,-40 L 488,-40 L 560,600 L 542,600 Z M 330,250 L 640,170 L 640,190 L 336,272 Z" fill="#0c0612" opacity=".35" filter="url(#b4)"/></g>')
    candle_glow = f'<g class="pass-key">{glow(70, 190, 420, "fireGlow")}{glow(70, 190, 160, "lampGlow")}</g>'
    # book (closed cover hinges at spine x=165)
    pages_open = (f'<g><rect x="165" y="200" width="210" height="300" fill="#efe2c4"/><rect x="165" y="200" width="210" height="300" fill="#000" filter="url(#paper)" opacity=".35"/>'
                  f'<path d="M 165,200 L 180,200 L 180,500 L 165,500 Z" fill="#cbb48e"/>'
                  
                  + '</g>')
    page_l = f'<rect x="-45" y="200" width="210" height="300" fill="#e9dabb"/><rect x="-45" y="200" width="210" height="300" fill="#000" filter="url(#paper)" opacity=".35"/><path d="M 150,200 L 165,200 L 165,500 L 150,500 Z" fill="#c4ab84"/>'
    cover_front = ('<rect x="165" y="192" width="222" height="316" rx="6" fill="#5a2228"/><rect x="165" y="192" width="40" height="316" fill="#4a1a20"/>'
                   '<rect x="180" y="192" width="207" height="316" rx="6" fill="#000" filter="url(#woodgrain)" opacity=".5"/>'
                   '<rect x="206" y="222" width="160" height="256" rx="4" fill="none" stroke="#c9a35c" stroke-width="2"/>'
                   '<rect x="214" y="230" width="144" height="240" rx="3" fill="none" stroke="#c9a35c" stroke-width="1" opacity=".7"/>'
                   '<g transform="translate(286,330)" fill="none" stroke="#d6b06a" stroke-width="2"><circle r="34"/><circle r="26" opacity=".7"/>'
                   '<path d="M 0,-44 L 6,-6 L 0,44 L -6,-6 Z M -44,0 L -6,6 L 44,0 L -6,-6 Z" fill="#c9a35c" stroke="none"/></g>'
                   f'<text x="286" y="420" text-anchor="middle" font-size="15" letter-spacing="2" fill="#d6b06a" {FONT_HAND_EN}>Legends of the North</text>'
                   '<path d="M 166,196 L 386,196" stroke="#8a3a3e" stroke-width="2" opacity=".6"/>')
    cover_inside = '<rect x="165" y="192" width="222" height="316" rx="6" fill="#4a1a20"/><rect x="175" y="200" width="204" height="300" fill="#7a4a3a"/>'
    sheet = '<rect x="165" y="200" width="208" height="300" fill="#f2e6cc"/><path d="M 165,200 L 200,200 L 200,500 L 165,500 Z" fill="#d9c6a2"/>'
    book_sh = '<g class="pass-shadow"><rect x="185" y="218" width="230" height="320" rx="8" fill="#12060e" opacity=".55" filter="url(#sh)"/></g>'
    book = (book_sh + tw('o:0>1@1.6-1.8', page_l) + pages_open
            + tw('sx:1>-1@1.2-2.3:inout; o:1>0@1.74-1.76', cover_front, (165, 350))
            + tw('sx:1>-1@1.2-2.3:inout; o:0>1@1.74-1.76', cover_inside, (165, 350))
            + tw('sx:1>-1@1.9-2.7:inout; o:0>1@1.88-1.9; o:1>0@2.69-2.7', sheet, (165, 350))
            + tw('sx:1>-1@2.2-3.0:inout; o:0>1@2.18-2.2; o:1>0@2.99-3.0', sheet, (165, 350)))
    candle = (f'<g transform="translate(70,190)"><g class="pass-shadow"><ellipse cx="30" cy="30" rx="44" ry="40" fill="#12060e" opacity=".5" filter="url(#sh)"/></g>'
              f'<circle r="40" fill="#8a6a3a"/><circle r="34" fill="#a8844a"/><circle r="22" fill="#efe4d0"/><circle r="16" fill="#fff6e8"/>'
              f'<g class="flame"><path d="M 0,-2 C 8,-10 6,-30 0,-44 C -6,-30 -8,-10 0,-2 Z" fill="#ffd27a"/><path d="M 0,-4 C 4,-10 3,-22 0,-30 C -3,-22 -4,-10 0,-4 Z" fill="#fff4d8"/></g></g>')
    ink = ('<g transform="translate(450,640)"><g class="pass-shadow"><circle cx="14" cy="18" r="34" fill="#12060e" opacity=".5" filter="url(#sh)"/></g>'
           '<circle r="30" fill="#2a2a3e"/><circle r="22" fill="#3a3a56"/><circle r="12" fill="#0c0c18"/><path d="M -20,-12 A 24,24 0 0 1 2,-24" stroke="#7a7aa0" stroke-width="3" fill="none"/></g>'
           '<g transform="translate(450,640) rotate(-35)"><path d="M 0,0 L 6,-170 C 30,-150 40,-80 6,-30 Z" fill="#efe8dc"/><path d="M 6,-170 C 30,-150 40,-80 6,-30 L 4,-40 C 20,-80 18,-140 6,-170 Z" fill="#c9c2d0"/><path d="M 2,0 L 6,-170" stroke="#9a8a7a" stroke-width="1.5"/></g>')
    env = ('<g transform="translate(110,690) rotate(-12)"><g class="pass-shadow"><rect x="-66" y="-36" width="148" height="96" fill="#12060e" opacity=".5" filter="url(#sh)"/></g>'
           '<rect x="-80" y="-50" width="160" height="100" rx="3" fill="#efe3c8"/><path d="M -80,-50 L 0,10 L 80,-50" fill="none" stroke="#c9b48e" stroke-width="2"/>'
           '<circle cx="0" cy="8" r="13" fill="#a8282e"/><circle cx="0" cy="8" r="8" fill="#8a1c26"/><path d="M -3,5 L 3,11 M 3,5 L -3,11" stroke="#c84a4a" stroke-width="1.5"/></g>')
    sprig = ''.join(f'<path d="M {380+i*9},{80+i*14} l {-26+ (i%2)*52},{-8}" stroke="#2a4a3a" stroke-width="4" stroke-linecap="round"/>' for i in range(9))
    sprig = f'<g transform="rotate(10 420 140)"><path d="M 370,60 L 460,200" stroke="#4a3a2a" stroke-width="4"/>{sprig}<circle cx="440" cy="190" r="7" fill="#b8282e"/><circle cx="452" cy="182" r="6" fill="#9a1c26"/></g>'
    minimap = f'<g transform="translate(212,226) scale(.27)" opacity=".75">{drawpath(finpath(), "#6a4a3a", 5, 0, .01)}<circle cx="{KX:.0f}" cy="{KY:.0f}" r="16" fill="#b8282e"/></g>'
    book = book.replace(pages_open, pages_open.replace('<path d="M 205,370', '<path d="M 0,0')+minimap)
    body = (L(.3, table + moon_patch) + L(.55, candle_glow + g(book, 'translate(40,40)') + candle + ink + env + sprig
            + motes(11, (300, 0, 540, 520), 40, '#e6eeff') + motes(12, (20, 80, 220, 320), 18, '#ffe8c8'))
            + L(.3, grade('#2a2050', .25)) + frame_finish('ตำนาน · คริสต์มาส'))
    shot('s01a', 1, 'หนังสือตำนานบนโต๊ะไม้ เปิดออกเอง', 0, 3.4, '60 30 1.06>-40 40 1.18', body, key=2.9, trans='cut',
         notes=dict(cam='มุมบนลงโต๊ะ · Slow dolly in + เลื่อนขวาตามปกหนังสือ', light='Key: เทียนซ้ายบน (อุ่น) · Fill: แสงจันทร์จากหน้าต่างขวาบน (ฟ้าเย็น) · เงาตกขวาล่าง',
                    sfx='กล่องดนตรี (โน้ตแรก) + ลมหนาวเบา ๆ · ปกหนังสือเปิด “ตึบ” · กระดาษพลิก 2 ครั้ง', anim='ไฟเทียนไหว · ฝุ่นลอยในลำแสงจันทร์ · ปกพลิกเอง + หน้ากระดาษปลิว 2 แผ่น'))

# ==================================================================== S01b  hand-drawn map of Finland
FIN = [(28.0,70.09),(29.3,69.5),(28.9,69.05),(28.4,68.9),(28.7,68.2),(30.0,67.7),(29.1,66.9),(30.1,65.7),(29.7,65.0),(30.6,64.2),(29.9,63.8),
       (31.5,62.9),(31.2,62.4),(29.7,61.3),(28.0,60.5),(26.5,60.4),(25.0,60.2),(23.5,59.9),(22.9,59.85),(21.4,60.6),(21.5,61.5),(21.3,62.4),
       (22.3,63.3),(23.5,64.0),(24.6,64.8),(25.3,65.1),(24.6,65.7),(23.9,65.8),(23.6,66.4),(23.9,66.9),(23.4,67.5),(23.7,68.0),(22.0,68.5),
       (20.6,69.1),(21.3,69.3),(22.4,68.7),(23.3,68.6),(24.9,68.6),(25.8,69.0),(26.5,69.9),(27.5,70.0),(28.0,70.09)]
def proj(lon, lat): return (60 + (lon - 19) * 32.3, 120 + (70.3 - lat) * 74)
def finpath():
    pts = [proj(*p) for p in FIN]
    d = f'M {pts[0][0]:.0f},{pts[0][1]:.0f} '
    for i in range(1, len(pts)):
        x, y = pts[i]; px, py = pts[i - 1]
        d += f'Q {(px+x)/2 + (i%3-1)*3:.0f},{(py+y)/2 + (i%2)*3:.0f} {x:.0f},{y:.0f} '
    return d
KX, KY = proj(29.32, 68.07)   # Korvatunturi
RX, RY = proj(25.72, 66.5)    # Rovaniemi

def s01b():
    paper = ('<rect x="-60" y="-60" width="660" height="1080" fill="url(#paperG)"/><rect x="-60" y="-60" width="660" height="1080" fill="#000" filter="url(#paper)" opacity=".5"/>'
             '<rect x="-60" y="-60" width="70" height="1080" fill="#b89c74" opacity=".55" filter="url(#b8)"/>')
    ink = '#5a3a3a'
    lap_hatch = ''.join(f'<path d="M {x},{120} L {x-90},{300}" stroke="{ink}" stroke-width="1" opacity=".18"/>' for x in range(200, 560, 14))
    arctic_y = proj(0, 66.56)[1]
    mtn = lambda x, y: f'<path d="M {x-12},{y} L {x},{y-16} L {x+12},{y} M {x-4},{y-10} L {x},{y-6} L {x+4},{y-10}" fill="none" stroke="{ink}" stroke-width="1.6"/>'
    tree = lambda x, y: f'<path d="M {x},{y-14} L {x-6},{y} L {x+6},{y} Z M {x},{y} L {x},{y+4}" fill="none" stroke="#3a5a4a" stroke-width="1.5"/>'
    icons = ''.join(mtn(x, y) for x, y in [(KX - 30, KY + 10), (KX - 70, KY - 30), (KX - 110, KY + 30), (360, 200), (330, 250)])
    icons += ''.join(tree(x, y) for x, y in [(300, 360), (320, 380), (280, 420), (360, 420), (250, 470), (420, 330), (230, 520), (200, 580)])
    compass = (f'<g transform="translate(120,250)" opacity=".85"><circle r="34" fill="none" stroke="{ink}" stroke-width="1.4"/>'
               f'<path d="M 0,-46 L 6,-6 L 0,40 L -6,-6 Z" fill="{ink}" opacity=".8"/><path d="M -40,0 L -6,5 L 40,0 L -6,-5 Z" fill="{ink}" opacity=".45"/>'
               f'<text y="-52" text-anchor="middle" font-size="16" fill="{ink}" {FONT_HAND_EN}>N</text></g>')
    m = (f'<g class="mapink">{lap_hatch}'
         + drawpath(finpath(), ink, 2.4, .2, 2.4)
         + drawpath(f'M 40,{arctic_y} L 520,{arctic_y}', '#7a3a3a', 1.6, 1.2, 2.2, dash='6 6')
         + tw('o:0>1@1.4-2.2', icons + compass)
         + hand('Arctic Circle', 60, arctic_y - 8, 17, '#7a3a3a', 1.8, 2.5, font=FONT_HAND_EN, extra='stroke-width="0"')
         + hand('LAPLAND', 210, 205, 34, ink, 2.0, 2.9, font=FONT_HAND_EN, extra='stroke-width="0" letter-spacing="4"')
         + hand('แลปแลนด์', 230, 236, 18, ink, 2.4, 3.1, extra='stroke-width="0"')
         + hand('FINLAND · ฟินแลนด์', 150, 640, 18, ink, 1.6, 2.4, font=FONT_HAND_EN, extra='stroke-width="0"')
         + f'<circle cx="{RX:.0f}" cy="{RY:.0f}" r="3.5" fill="{ink}"/>' + hand('Rovaniemi', RX - 8, RY + 20, 14, ink, 2.2, 2.8, 'end', font=FONT_HAND_EN, extra='stroke-width="0"')
         + tw('o:0>1@2.8-3.2; s:.4>1@2.8-3.3:back', f'<circle cx="{KX:.0f}" cy="{KY:.0f}" r="7" fill="#b8282e"/><circle cx="{KX:.0f}" cy="{KY:.0f}" r="14" fill="none" stroke="#b8282e" stroke-width="2"/>', (KX, KY))
         + '</g>')
    light = f'<g class="pass-key">{glow(-20, 300, 520, "fireGlow", op=.8)}</g>' + f'<g class="pass-key"><polygon points="380,-60 620,-60 620,1020 200,1020" fill="#cfe0ff" opacity=".08" style="mix-blend-mode:screen"/></g>'
    body = L(.4, paper + m + light + motes(21, (300, 0, 540, 600), 26, '#eef2ff')) + L(.4, grade('#2a2050', .2)) + frame_finish('ตำนาน · คริสต์มาส')
    shot('s01b', 1, 'แผนที่วาดมือ เส้นค่อย ๆ ถูกวาด', 3.4, 7.0, f'-20 60 1.0>{KX-270:.0f} {KY-420:.0f} 1.55', body, key=3.3, trans='dis:.45',
         notes=dict(cam='Close-up หน้ากระดาษ · Dolly in ช้า ๆ เข้าหาจุดแดงบนแผนที่ (ภูเขา Korvatunturi)', light='อุ่นจากเทียนซ้าย + ลำแสงจันทร์จาง ๆ ด้านขวา',
                    sfx='เสียงปากกาขีดกระดาษ · กล่องดนตรีต่อ · กระดิ่งเล็กตอนจุดแดงขึ้น', anim='เส้นแผนที่ Stroke draw · ป้ายชื่อเขียนมือ Mask reveal · จุดแดงเด้งเข้าแบบ ease-back'))

# ==================================================================== landscape pieces
def fells(far=True):
    out = ''
    if far:
        out += '<path d="M -80,560 C 20,500 90,520 160,490 C 240,460 300,500 380,470 C 460,440 540,480 640,450 L 640,760 L -80,760 Z" fill="#3c4478"/>'
        out += '<path d="M -80,560 C 20,500 90,520 160,490 C 120,520 60,530 -80,580 Z M 380,470 C 460,440 540,480 640,450 L 640,470 C 560,480 480,460 380,470 Z" fill="#8c98cc" opacity=".55"/>'
    return out

def korva(x=270, y=560, s=1.0, ear=False):
    """Korvatunturi: three rounded summits; the middle one curls like an ear."""
    d = 'M -320,120 C -250,60 -200,10 -150,-20 C -110,-44 -80,-40 -60,-60 C -40,-100 0,-130 40,-128 C 84,-126 110,-96 112,-60 C 114,-36 100,-24 106,-10 C 130,-30 170,-40 210,-20 C 250,0 290,60 340,120 Z'
    lit = 'M -320,120 C -250,60 -200,10 -150,-20 C -110,-44 -80,-40 -60,-60 C -40,-100 0,-130 40,-128 C 10,-110 -10,-80 -30,-50 C -70,-20 -120,-10 -170,20 C -220,50 -270,90 -300,120 Z'
    snow_ = 'M -60,-60 C -40,-100 0,-130 40,-128 C 84,-126 110,-96 112,-60 C 100,-80 80,-96 50,-100 C 20,-102 -10,-90 -30,-64 Z M -150,-20 C -110,-44 -80,-40 -60,-60 C -70,-40 -100,-30 -130,-14 Z M 106,-10 C 130,-30 170,-40 210,-20 C 190,-20 160,-18 120,0 Z'
    inner = 'M 60,-96 C 90,-92 100,-70 92,-50 C 84,-30 70,-36 72,-56 C 74,-74 66,-86 60,-96 Z'
    out = (f'<g transform="translate({x},{y}) scale({s})"><path d="{d}" fill="#4a5590"/><path d="{lit}" fill="#6a78b4"/>'
           f'<path d="{snow_}" fill="#dfe6fb"/><path d="{inner}" fill="#3a4478"/>'
           f'<path d="M 92,-50 C 84,-30 70,-36 72,-56" fill="none" stroke="#b9c6ef" stroke-width="3" opacity=".7"/></g>')
    return out

def forest_band(y, seed, n, hmin, hmax, cols, cap=True, x0=-80, x1=620):
    r = random.Random(seed); out = ''
    xs = sorted(r.uniform(x0, x1) for _ in range(n))
    for x in xs:
        out += pine(x, y + r.uniform(-8, 8), r.uniform(hmin, hmax), *cols, cap=cap)
    return out

def night_sky(moon=(110, 170, 46), aur=True, aury=120):
    mx, my, mr = moon
    s = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#skyNight)"/>' + stars(5, 140, (-60, -60, 600, 560))
    if aur:
        s += aurora(aury)
    s += f'<circle cx="{mx}" cy="{my}" r="{mr*4}" fill="url(#moonGlow)"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="#eef1fb"/><circle cx="{mx+mr*.25}" cy="{my-mr*.1}" r="{mr*.2}" fill="#d6dcef"/><circle cx="{mx-mr*.35}" cy="{my+mr*.3}" r="{mr*.13}" fill="#d6dcef"/>'
    return s

# ==================================================================== S02a  map becomes terrain
def s02a():
    sky = night_sky((96, 150, 40), aury=110)
    far = fells()
    mtn = korva(300, 560, 1.0)
    snowfield = '<path d="M -80,640 C 100,610 300,630 640,600 L 640,1040 L -80,1040 Z" fill="url(#snowGround)"/><path d="M -80,640 C 100,610 300,630 640,600 L 640,640 C 300,660 100,650 -80,680 Z" fill="#eef2ff" opacity=".5"/>'
    forest_mid = forest_band(650, 7, 26, 60, 110, ('#1a2644', '#2a3a66', '#0e1628', '#c9d6f2'))
    forest_fg = forest_band(1010, 8, 7, 260, 380, ('#0b1224', '#141f3a', '#05080f', '#9fb0dc'))
    mapover = tw('o:1>0@0.1-1.3', '<rect x="-80" y="-80" width="700" height="1120" fill="url(#paperG)" opacity=".92"/>'
                 + f'<g transform="translate({300-KX*1.6:.0f},{(560-130)-KY*1.6:.0f}) scale(1.6)">{drawpath(finpath(),"#5a3a3a",2,0,0.01)}</g>')
    body = (L(.1, sky) + L(.25, far) + L(.4, mtn) + L(.6, snowfield + forest_mid)
            + L(.5, snow(31, 70, .6, 1.1, .6, dur=14)) + L(.8, snow(32, 40, 1.2, 2.0, .8, dur=10))
            + L(1.6, f'<g filter="url(#b8)">{forest_fg}</g>') + L(1.6, snow(33, 12, 3, 5, .7, blur='b2', dur=6))
            + mapover + grade('#1a2560', .25) + frame_finish('ตำนานฟินแลนด์'))
    shot('s02a', 2, 'แผนที่กลายเป็นภูมิประเทศจริง', 7.0, 11.2, '0 30 1.25>0 0 1.0', body, key=3.4, trans='dis:.8',
         notes=dict(cam='Dolly out จากแผนที่ (match zoom) เปิดเป็น Wide shot ภูเขา', light='แสงจันทร์ซ้ายบน: ฟ้า เทา เงิน · แสงเหนือเขียวม่วงสะท้อนบนหิมะ',
                    sfx='Whoosh นุ่ม ๆ ตอนแผนที่ละลาย · ลมหนาว · ดนตรีแฟนตาซีเริ่มเข้า (เครื่องสาย+เซเลสตา)', anim='แผนที่จางเป็นฉาก · หิมะ 3 ระดับ · แสงเหนือไหว · ชื่อสถานที่เขียนมือพร้อมเส้นชี้'))

# ==================================================================== S02b  tracking over pine tops
def s02b():
    sky = night_sky((440, 140, 34), aury=90)
    mtn = korva(270, 520, .95)
    cabin = ('<g transform="translate(330,566)"><rect x="-14" y="-10" width="28" height="16" fill="#2a2030"/><path d="M -18,-10 L 0,-24 L 18,-10 Z" fill="#dfe6fb"/>'
             '<rect x="-6" y="-6" width="6" height="6" fill="#ffd08a" class="flick"/><circle cx="-3" cy="-3" r="22" fill="url(#lampGlow)" class="flick"/>'
             '<g transform="translate(8,-24)"><circle r="5" fill="#c9d0e6" class="smoke"/><circle r="6" fill="#c9d0e6" class="smoke" style="animation-delay:-2.5s"/></g></g>')
    snowfield = '<path d="M -80,600 C 140,580 300,596 640,570 L 640,1040 L -80,1040 Z" fill="url(#snowGround)"/>'
    mid = forest_band(640, 17, 30, 70, 130, ('#16223e', '#263862', '#0b1222', '#c9d6f2'), x0=-200, x1=760)
    near = forest_band(820, 18, 14, 200, 300, ('#0e172e', '#1a2848', '#060a14', '#b4c4ea'), x0=-300, x1=900)
    tops = forest_band(1080, 19, 8, 420, 560, ('#070c18', '#0e1628', '#03050a', '#8a9ac4'), x0=-400, x1=1000)
    label = (drawpath('M 308,404 C 290,370 270,340 250,318', '#f4ead6', 1.8, .2, .7)
             + f'<g data-tw="o:0>1@.1-.3"><circle cx="308" cy="406" r="5" fill="#ffd84a"/><circle cx="308" cy="406" r="11" fill="none" stroke="#ffd84a" stroke-width="1.6" class="flick"/></g>'
             + hand('Korvatunturi', 236, 300, 42, '#fff4dc', .4, 1.4, anchor='middle', font=FONT_HAND_EN)
             + hand('คอร์วาตุนตูริ · แลปแลนด์ ฟินแลนด์', 236, 326, 15, '#e6dcff', 1.0, 1.8, anchor='middle'))
    body = (L(.08, sky) + L(.2, fells()) + L(.35, mtn + cabin + label) + L(.6, snowfield + mid) + L(.55, snow(41, 60, .6, 1.1, .6, dur=13))
            + L(1.0, near) + L(1.0, snow(42, 30, 1.3, 2.2, .8, dur=9)) + L(2.0, f'<g filter="url(#b4)">{tops}</g>') + L(2.0, snow(43, 10, 3, 5, .6, blur='b2', dur=5))
            + grade('#1a2560', .25) + frame_finish('ตำนานฟินแลนด์'))
    shot('s02b', 2, 'กล้องเคลื่อนผ่านยอดสนไปยังภูเขา', 11.2, 15.6, '-150 60 1.0>110 -10 1.12', body, key=2.4, trans='dis:.35',
         notes=dict(cam='Tracking shot เลื่อนข้าง + ดันเข้า · Parallax 5 ชั้น (ยอดสนหน้าเบลอเคลื่อนเร็วสุด)', light='แสงจันทร์ขวาบน ขอบยอดสนติดแสงเงิน · ไฟอุ่นเล็ก ๆ ที่ตีนเขา',
                    sfx='เสียงลมผ่านต้นสน · กระดิ่งไกล ๆ หนึ่งครั้ง', anim='ควันจากปล่องไฟกระท่อม · หิมะตก 3 ระดับ · แสงเหนือไหว'))

# ==================================================================== S03a  the ear-shaped fell
def s03a():
    sky = night_sky((450, 120, 30), aury=80)
    mtn = korva(250, 600, 1.55)
    ear = drawpath('M 316,410 C 350,392 400,400 416,450 C 430,500 410,540 380,560 C 360,574 352,600 368,620', '#ffd84a', 3, .6, 1.8)
    ear += drawpath('M 360,452 C 380,446 392,470 384,494 C 378,512 364,510 366,494', '#ffd84a', 2.4, 1.2, 2.2)
    waves = ''.join(f'<g data-tw="o:0>1@{1.6+i*.15}-{2.0+i*.15}"><path class="flick" d="M {470+i*20},{430-i*22} A {40+i*26},{60+i*36} 0 0 1 {470+i*20},{530+i*22}" fill="none" stroke="#e6dcff" stroke-width="2" opacity="{.7-i*.15}"/></g>' for i in range(4))
    letters = ''.join(f'<g data-tw="x:{220}>0@{1.2+i*.35}-{3.6+i*.35}:out; o:0>1@{1.2+i*.35}-{1.6+i*.35}"><g class="bob">{letter_paper(f"translate({560+i*14},{220+i*70}) rotate({-10+i*7}) scale(.28)", drawing=False)}</g></g>' for i in range(4))
    c = card(46, 120, 250, 64, 'korva = หู · tunturi = ภูเขาโล่ง', 'ภาษาฟินแลนด์ · ข้อเท็จจริง', 2.2, 330, 410)
    body = (L(.1, sky) + L(.25, fells()) + L(.45, mtn + ear + waves) + L(.6, '<path d="M -80,700 C 140,680 300,700 640,670 L 640,1040 L -80,1040 Z" fill="url(#snowGround)"/>' + forest_band(720, 27, 24, 60, 110, ('#16223e', '#263862', '#0b1222', '#c9d6f2')))
            + L(.7, letters) + L(.5, snow(51, 60, .6, 1.1, .6, dur=13)) + L(1.2, snow(52, 24, 1.3, 2.2, .8, dur=9))
            + L(1.0, c) + grade('#1a2560', .25) + frame_finish('ข้อเท็จจริง · ชื่อภูเขา'))
    shot('s03a', 3, 'ภูเขารูปใบหู', 15.6, 20.6, '0 0 1.0>20 -30 1.1', body, key=3.6, trans='dis:.5',
         notes=dict(cam='Medium wide · Slow dolly in เข้าหายอดกลางที่โค้งเหมือนใบหู', light='จันทร์ขวาบน ขอบยอดเขาติดเงิน · คลื่นเสียงสีม่วงอ่อนเรืองนิด ๆ',
                    sfx='เสียงกระซิบไกล ๆ หลายภาษา (เบามาก) · โน้ตเซเลสตาตอนเส้นหูถูกวาด', anim='เส้นรูปใบหู Stroke draw · คลื่นเสียงกระเพื่อม · ซองจดหมายลอยเข้าหาภูเขา · การ์ดคำแปลเลื่อนขึ้น'))

# ==================================================================== S03b  kids writing letters (3 columns)
def kid_col(x, w, kid_k, place, bg, light, t0):
    cx = x + w / 2
    if kid_k == 'th':
        back = (f'<rect x="{x}" y="0" width="{w}" height="960" fill="#2a2034"/><rect x="{x+20}" y="120" width="{w-40}" height="190" fill="#1c2048"/>'
                + ''.join(f'<rect x="{x+28+i*22}" y="{220-(i%3)*30}" width="14" height="{90+(i%3)*30}" fill="#2a2e5e"/>' for i in range(6))
                + ''.join(f'<rect x="{x+31+i*22}" y="{232-(i%3)*30+j*16}" width="3" height="4" fill="#ffd9a0" opacity=".8"/>' for i in range(6) for j in range(4))
                + f'<rect x="{x+18}" y="118" width="{w-36}" height="194" fill="none" stroke="#4a3a4a" stroke-width="6"/>'
                + f'{glow(x+w-30, 380, 220, "lampGlow")}<g transform="translate({x+w-30},380)"><path d="M -24,0 L 24,0 L 12,-26 L -12,-26 Z" fill="#e8c47a"/><path d="M 0,0 L 0,120" stroke="#4a4050" stroke-width="5"/></g>')
        filt = 'litLamp'
    elif kid_k == 'fi':
        back = (f'<rect x="{x}" y="0" width="{w}" height="960" fill="#2a2a44"/><rect x="{x+16}" y="100" width="{w-32}" height="230" fill="#2a3266"/>'
                + f'<g clip-path="none">{snow(61, 20, .8, 1.6, .9, dur=8, box=(x+16, 100, x+w-16, 330))}</g>'
                + f'<path d="M {x+16},300 C {x+60},280 {x+120},296 {x+w-16},284 L {x+w-16},330 L {x+16},330 Z" fill="#dfe6fb"/>'
                + f'<rect x="{x+14}" y="98" width="{w-28}" height="234" fill="none" stroke="#5a4038" stroke-width="7"/><path d="M {cx},100 L {cx},330 M {x+16},215 L {x+w-16},215" stroke="#5a4038" stroke-width="5"/>'
                + f'{glow(x+38, 400, 160, "fireGlow")}<g transform="translate({x+38},400)"><rect x="-6" y="-26" width="12" height="26" fill="#efe4d0"/><g class="flame"><path d="M 0,-26 C 6,-32 4,-42 0,-50 C -4,-42 -6,-32 0,-26 Z" fill="#ffd27a"/></g></g>')
        filt = 'litWarm'
    else:
        back = (f'<rect x="{x}" y="0" width="{w}" height="960" fill="#1e2440"/><rect x="{x+20}" y="110" width="{w-40}" height="200" fill="url(#skyDeep)"/>'
                + stars(71, 30, (x+20, 110, x+w-20, 310)) + f'<circle cx="{x+w-50}" cy="160" r="16" fill="#eef1fb"/>'
                + f'<path d="M {x+20},280 L {x+50},250 L {x+80},270 L {x+120},240 L {x+w-20},275 L {x+w-20},310 L {x+20},310 Z" fill="#141a34"/>'
                + f'<rect x="{x+18}" y="108" width="{w-36}" height="204" fill="none" stroke="#3a3042" stroke-width="6"/>'
                + f'{glow(x+30, 395, 170, "fireGlow")}<g transform="translate({x+30},395)"><rect x="-10" y="-30" width="20" height="30" rx="4" fill="#5a4a3a"/><rect x="-7" y="-26" width="14" height="20" rx="3" fill="#ffd08a" class="flick"/></g>'
                + beam([(x+20, 110), (x+w-20, 110), (x+w+40, 560), (x+40, 560)], 'beamMoon', .7))
        filt = 'litMoonL'
    desk = (f'<rect x="{x}" y="520" width="{w}" height="440" fill="#4a3036"/><rect x="{x}" y="520" width="{w}" height="10" fill="#6a4a48"/>'
            f'<rect x="{x}" y="520" width="{w}" height="440" fill="#000" filter="url(#woodgrain)" opacity=".7"/><rect x="{x}" y="760" width="{w}" height="200" fill="#2a1a20" opacity=".7"/>')
    paper = letter_paper(f'translate({cx+2},566) rotate(-4) scale(.7)')
    props = (f'<g transform="translate({x+26},620) rotate(-8)"><rect x="-22" y="-14" width="44" height="28" fill="#efe3c8"/><path d="M -22,-14 L 0,2 L 22,-14" fill="none" stroke="#b8a482" stroke-width="1.2"/><rect x="10" y="-11" width="9" height="11" fill="#c43b42"/></g>'
             + ''.join(f'<rect x="{x+w-56+i*9}" y="604" width="6" height="40" rx="2" fill="{c}" transform="rotate({i*6-6} {x+w-53+i*9} 644)"/>' for i, c in enumerate(['#c43b42', '#3a7a5a', '#2f5f8f', '#d6a64a'])))
    k = kid(kid_k, f'translate({cx},436) scale(1.0)', filt=filt)
    lab = hand(place, x + 14, 98, 22, '#fff4dc', t0, t0 + .6)
    inner = back + motes(80 + int(x), (x, 100, x + w, 500), 10, '#fff3e2') + desk + contact(cx, 528, 64, 8, .6) + k + paper + props + lab
    return tw(f'o:0>1@{t0-.2}-{t0+.2}; y:30>0@{t0-.2}-{t0+.5}:out', f'<svg x="{x}" y="0" width="{w}" height="960" viewBox="{x} 0 {w} 960" overflow="hidden">{inner}</svg>')

def s03b():
    cols = kid_col(0, 176, 'th', 'กรุงเทพฯ', '', '', 0.1) + kid_col(182, 176, 'fi', 'ฟินแลนด์', '', '', 0.5) + kid_col(364, 176, 'ke', 'เคนยา', '', '', 0.9)
    body = L(.4, '<rect x="-80" y="-80" width="700" height="1120" fill="#0c0a12"/>' + cols) + L(.4, grade('#2a1f50', .18)) + frame_finish('เด็ก ๆ ทั่วโลก')
    shot('s03b', 3, 'เด็กจากหลายประเทศเขียนจดหมาย', 20.6, 25.6, '0 0 1.0>0 -12 1.05', body, key=3.6, trans='whoosh:.4',
         notes=dict(cam='Split screen 3 ช่อง เลื่อนขึ้นมาทีละช่อง · Slow push-in', light='แต่ละบ้านมีแหล่งแสงของตัวเอง: โคมไฟอ่านหนังสือ · เทียน+หิมะนอกหน้าต่าง · ตะเกียง+แสงจันทร์',
                    sfx='เสียงดินสอขีดกระดาษ 3 จังหวะ · เสียงเมืองไกล ๆ / ลมหิมะ / จิ้งหรีด ตามช่อง', anim='มือขยับเขียน · หายใจ · กะพริบตา · หิมะนอกหน้าต่าง · ไฟเทียนไหว'))

# ==================================================================== S04a  the big wooden door
def s04a():
    sky = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#skyDeep)"/>' + stars(81, 60, (-60, -60, 600, 300))
    rock = ('<path d="M -80,140 C 60,100 160,120 270,90 C 380,60 480,110 640,90 L 640,860 L -80,860 Z" fill="#2a2f52"/>'
            '<path d="M -80,140 C 60,100 160,120 270,90 C 380,60 480,110 640,90 L 640,130 C 480,150 380,110 270,140 C 160,160 60,150 -80,190 Z" fill="#dfe6fb"/>'
            + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="10" fill="#3a3256"/><rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="#d6def6" opacity=".8"/>' for x, y, w in [(-60, 240, 220), (360, 250, 300), (-60, 300, 200), (380, 310, 280), (-60, 360, 190), (390, 370, 270), (-60, 420, 190), (390, 430, 270), (-60, 480, 190), (390, 490, 270), (-60, 540, 190), (390, 550, 270), (-60, 600, 190), (390, 610, 270)]))
    frame = '<path d="M 110,700 L 110,330 C 110,200 430,200 430,330 L 430,700 Z" fill="#3a2a2a"/><path d="M 128,700 L 128,334 C 128,224 412,224 412,334 L 412,700 Z" fill="#1a0e12"/>'
    interior = (f'<path d="M 128,700 L 128,334 C 128,224 412,224 412,334 L 412,700 Z" fill="#ffcf96"/>'
                f'<path d="M 128,700 L 128,334 C 128,224 412,224 412,334 L 412,700 Z" fill="url(#fireGlow)"/>'
                f'<g opacity=".28">{gear(220, 380, 60, 12, dur=10)}{gear(330, 450, 44, 10, dur=7, rev=True)}</g>'
                f'<rect x="128" y="560" width="284" height="140" fill="#c78a5a" opacity=".6"/>')
    leaf = lambda side: (f'<path d="M 0,0 L 142,0 L 142,-366 C 80,-370 20,-350 0,-320 Z" fill="#6a4030"/>' if side == 'L' else '')
    plankL = ''.join(f'<rect x="{128+i*24}" y="250" width="3" height="450" fill="#3e2418" opacity=".6"/>' for i in range(6))
    doorL = (f'<path d="M 128,700 L 128,334 C 128,262 190,232 270,226 L 270,700 Z" fill="#6a4030"/>'
             f'<path d="M 128,700 L 128,334 C 128,262 190,232 270,226 L 270,240 C 200,250 150,280 146,340 L 146,700 Z" fill="#8a5a40"/>{plankL}'
             f'<rect x="128" y="330" width="142" height="18" fill="#2a2228"/><rect x="128" y="580" width="142" height="18" fill="#2a2228"/><circle cx="250" cy="470" r="8" fill="#c9a35c"/>')
    plankR = ''.join(f'<rect x="{290+i*24}" y="250" width="3" height="450" fill="#2e1a12" opacity=".6"/>' for i in range(6))
    doorR = (f'<path d="M 412,700 L 412,334 C 412,262 350,232 270,226 L 270,700 Z" fill="#553424"/>{plankR}'
             f'<rect x="270" y="330" width="142" height="18" fill="#1e1a20"/><rect x="270" y="580" width="142" height="18" fill="#1e1a20"/><circle cx="290" cy="470" r="8" fill="#a8823e"/>')
    lantern = lambda x: (f'<g transform="translate({x},330)">{glow(0, 20, 150, "lampGlow")}<path d="M 0,-30 L 0,-10" stroke="#2a2228" stroke-width="3"/>'
                         f'<rect x="-14" y="-10" width="28" height="40" rx="4" fill="#2a2228"/><rect x="-10" y="-6" width="20" height="32" rx="3" fill="#ffd08a" class="flick"/><path d="M -16,-10 L 0,-22 L 16,-10 Z" fill="#2a2228"/></g>')
    ground = ('<path d="M -80,700 L 640,700 L 640,1040 L -80,1040 Z" fill="url(#snowGround)"/>'
              + ''.join(f'<ellipse cx="{270+(-1)**i*14 + i*2}" cy="{1000-i*42}" rx="{9-i*.5}" ry="{5-i*.25}" fill="#6a76a8" opacity=".7"/>' for i in range(7)))
    spill = tw('o:0>1@1.4-2.6', beam([(128, 700), (412, 700), (560, 1040), (-20, 1040)], 'beamWarm', 1, 'b8') + glow(270, 700, 300, 'fireGlow')
               + f'<path d="M 128,700 L 412,700 L 560,1040 L -20,1040 Z" fill="#ffcf96" opacity=".22" style="mix-blend-mode:screen"/>' + motes(91, (120, 260, 420, 1000), 40, '#fff0d8'))
    doors = (tw('sx:1>.12@1.3-3.0:inout', doorL, (128, 460)) + tw('sx:1>.12@1.3-3.0:inout', doorR, (412, 460)))
    body = (L(.1, sky) + L(.4, rock + frame + interior + doors + lantern(80) + lantern(460)) + L(.6, ground + spill)
            + L(.5, snow(101, 70, .6, 1.2, .6, dur=12)) + L(1.0, snow(102, 30, 1.4, 2.4, .85, dur=8)) + L(1.6, snow(103, 10, 3, 5, .6, blur='b2', dur=5))
            + grade('#1a2050', .22) + frame_finish('ในโลกแห่งตำนาน'))
    shot('s04a', 4, 'ประตูไม้บานใหญ่เปิดออก', 25.6, 29.6, '0 0 1.0>0 -40 1.45', body, key=2.6, trans='whoosh:.45',
         notes=dict(cam='Wide → Slow dolly in แล้วดันผ่านประตู (push-through) เข้าฉากถัดไป', light='ภายนอก: จันทร์ฟ้าเย็น · ประตูเปิดแล้วแสงอุ่นทะลักออกเป็นลำ (Volumetric) ตัดกับหิมะ',
                    sfx='เสียงเดินบนหิมะ 4 ก้าว · บานพับไม้เอี๊ยด · เสียงเฟืองและดนตรีข้างในดังขึ้นทันทีที่ประตูแง้ม', anim='ประตูสองบานเปิด · ลำแสงขยาย · ฝุ่นและหิมะติดแสง · โคมไฟไหว'))

# ==================================================================== workshop pieces
def wall(col='#3c2530'):
    planks = ''.join(f'<rect x="{x}" y="-80" width="4" height="1120" fill="#1a0e16" opacity=".45"/>' for x in range(-80, 640, 54))
    return (f'<rect x="-80" y="-80" width="700" height="1120" fill="url(#woodWall)"/><rect x="-80" y="-80" width="700" height="1120" fill="#000" filter="url(#woodgrain)" opacity=".8"/>{planks}'
            '<rect x="-80" y="120" width="700" height="26" fill="#2a1820"/><rect x="-80" y="120" width="700" height="6" fill="#6a4a46"/>')

def toy(kind, x, y, s=1):
    if kind == 'horse':
        t = '<path d="M -18,0 L 18,0 L 14,-16 L 22,-30 L 12,-34 L 6,-20 L -14,-20 Z" fill="#c9693a"/><rect x="-16" y="0" width="5" height="10" fill="#8a4a2a"/><rect x="10" y="0" width="5" height="10" fill="#8a4a2a"/><path d="M -22,12 Q 0,18 22,12" stroke="#5a3a2a" stroke-width="3" fill="none"/>'
    elif kind == 'train':
        t = '<rect x="-20" y="-18" width="40" height="18" fill="#2f6f8f"/><rect x="2" y="-30" width="16" height="14" fill="#2f6f8f"/><rect x="-14" y="-26" width="6" height="10" fill="#d6b06a"/><circle cx="-12" cy="2" r="5" fill="#222"/><circle cx="12" cy="2" r="5" fill="#222"/>'
    elif kind == 'ball':
        t = '<circle cy="-14" r="14" fill="#c43b42"/><path d="M -14,-14 L 14,-14" stroke="#f4ecdc" stroke-width="4"/><circle cx="-5" cy="-20" r="4" fill="#fff" opacity=".4"/>'
    elif kind == 'gift':
        t = '<rect x="-15" y="-28" width="30" height="28" fill="#3a7a5a"/><rect x="-3" y="-28" width="6" height="28" fill="#f4d36a"/><path d="M -10,-34 C -10,-26 0,-28 0,-28 C 0,-28 10,-26 10,-34" fill="none" stroke="#f4d36a" stroke-width="3"/>'
    else:  # bear
        t = '<circle cy="-14" r="12" fill="#a8743e"/><circle cx="-9" cy="-24" r="5" fill="#a8743e"/><circle cx="9" cy="-24" r="5" fill="#a8743e"/><circle cy="-10" r="5" fill="#e0b88a"/><circle cx="-4" cy="-17" r="1.5" fill="#222"/><circle cx="4" cy="-17" r="1.5" fill="#222"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'

def lantern_hang(x, y, ln=120):
    return (f'<g transform="translate({x},{y})"><g class="flutter" style="animation-duration:3.2s"><path d="M 0,-{ln} L 0,0" stroke="#2a2228" stroke-width="2"/>'
            f'{glow(0, 18, 190, "lampGlow")}<rect x="-13" y="0" width="26" height="36" rx="4" fill="#2a2228"/><rect x="-9" y="4" width="18" height="28" rx="3" fill="#ffd9a0" class="flick"/>'
            f'<path d="M -15,0 L 0,-12 L 15,0 Z" fill="#2a2228"/></g></g>')

def fireplace(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-90" y="-170" width="180" height="170" fill="#4a3a44"/>'
            + ''.join(f'<rect x="{-90+(i%4)*45+(j%2)*22}" y="{-170+j*24}" width="42" height="21" fill="#5a4652" opacity=".8"/>' for i in range(4) for j in range(7))
            + f'<path d="M -60,0 L -60,-100 C -60,-130 60,-130 60,-100 L 60,0 Z" fill="#140a0e"/>'
            + f'{glow(0, -40, 320, "fireGlow")}'
            + '<g class="flame"><path d="M -40,0 C -46,-30 -20,-40 -24,-80 C -6,-60 0,-40 4,-70 C 20,-50 30,-30 40,0 Z" fill="#ff9a4a"/></g>'
            + '<g class="flame" style="animation-duration:.7s"><path d="M -24,0 C -26,-24 -10,-30 -8,-56 C 4,-40 10,-30 14,-50 C 22,-30 26,-14 26,0 Z" fill="#ffd27a"/></g>'
            + '<rect x="-50" y="-8" width="100" height="10" rx="4" fill="#3a2418"/><rect x="-104" y="-186" width="208" height="20" fill="#5a3a30"/></g>')

def window_moon(x, y, w, h):
    return (f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" fill="url(#skyDeep)"/>{stars(121, 14, (0, 0, w, h*.6))}'
            f'<g>{snow(122, 14, .8, 1.6, .9, dur=8, box=(0, 0, w, h))}</g>'
            f'<rect width="{w}" height="{h}" fill="none" stroke="#2a1820" stroke-width="10"/><path d="M {w/2},0 L {w/2},{h} M 0,{h/2} L {w},{h/2}" stroke="#2a1820" stroke-width="6"/></g>')

def s04b():
    gears = (gear(90, 270, 90, 16, '#9a6a3e', '#c48a52', '#5e3a26', dur=14) + gear(220, 220, 56, 11, '#8a5e38', '#b07a46', '#5e3a26', dur=8.6, rev=True)
             + gear(470, 250, 76, 14, '#9a6a3e', '#c48a52', '#5e3a26', dur=12, rev=True) + gear(370, 190, 40, 9, '#7a5232', '#a8744a', '#4e3020', dur=6.2))
    shelves = ''.join(f'<rect x="250" y="{300+i*60}" width="150" height="8" fill="#5a3a30"/>' + ''.join(toy(['bear', 'gift', 'train', 'ball'][(i + j) % 4], 270 + j * 38, 298 + i * 60, .7) for j in range(4)) for i in range(2))
    win = window_moon(420, 330, 90, 120)
    mbeam = beam([(420, 330), (510, 330), (390, 620), (240, 620)], 'beamMoon', .9, 'b8') + motes(131, (240, 330, 510, 620), 26, '#e6eeff')
    back = wall() + gears + shelves + win + fireplace(70, 520) + lantern_hang(170, 40) + lantern_hang(380, 60, 140)
    # conveyor
    belt_y = 540
    belt = (f'<rect x="-80" y="{belt_y}" width="700" height="24" fill="#3a2a24"/><rect x="-80" y="{belt_y}" width="700" height="6" fill="#6a4a3e"/>'
            + ''.join(f'<g transform="translate({x},{belt_y+12})"><g class="spin" style="animation-duration:2s"><circle r="10" fill="#7a5232"/><rect x="-1.5" y="-10" width="3" height="20" fill="#4e3020"/></g></g>' for x in range(-60, 640, 60))
            + f'<g class="belt" style="--bw:240px;animation-duration:7s"><g transform="translate(-240,0)">'
            + ''.join(toy(['horse', 'train', 'gift', 'ball', 'bear'][i % 5], -80 + i * 80, belt_y, 1.0) for i in range(12)) + '</g></g>'
            + f'<rect x="-80" y="{belt_y+24}" width="700" height="40" fill="#24161c"/>')
    bench = '<rect x="20" y="560" width="150" height="14" fill="#6a4a3e"/><rect x="30" y="574" width="12" height="80" fill="#4a3028"/><rect x="150" y="574" width="12" height="80" fill="#4a3028"/>'
    floor = '<rect x="-80" y="600" width="700" height="440" fill="#2a1a20"/><rect x="-80" y="600" width="700" height="440" fill="#000" filter="url(#woodgrain)" opacity=".6"/>'
    t_boy = contact(95, 652, 46, 7) + tonttu('boy', 'translate(95,516) scale(1.0)', pose='hammer', filt='litWarm', look=-1)
    t_girl = contact(440, 680, 46, 7) + tonttu('girl', 'translate(440,544) scale(1.0)', pose='hold', filt='litWarmR', look=-2,
                                             prop=letter_paper('translate(0,88) scale(.5)', drawing=False))
    t_old = contact(300, 478, 30, 5, .6) + tonttu('old', 'translate(300,390) scale(.66)', pose='point', filt='litWarm', look=2)
    fg = (f'<g filter="url(#b8)" opacity=".95"><rect x="-80" y="-80" width="700" height="60" fill="#140a10"/>'
          + ''.join(f'<path d="M {x},-20 Q {x+30},{20} {x+60},-20" stroke="#2a5a3a" stroke-width="10" fill="none"/><circle cx="{x+30}" cy="8" r="6" fill="#c43b42"/>' for x in range(-80, 640, 60))
          + f'<g transform="translate(-20,960)">{gear(0, 0, 150, 18, "#2a1a14", "#3a2418", "#140a08", dur=20)}</g></g>')
    body = (L(.25, back + mbeam) + L(.55, t_old + floor[:0]) + L(.7, floor + belt + bench + t_boy + t_girl
            + motes(132, (0, 300, 540, 640), 30, '#ffe8c8')) + L(1.7, fg) + grade('#3a2040', .14) + frame_finish('ในโลกแห่งตำนาน · Tonttu'))
    shot('s04b', 4, 'โรงงานลับของซานต้า · Tonttu ทำงาน', 29.6, 37.0, '-50 0 1.08>50 -10 1.12', body, key=4.4, trans='push:.45',
         notes=dict(cam='Wide establishing · Slow pan ซ้าย→ขวา · ฉากหน้า (พวงมาลัย/เฟืองใหญ่) เบลอระยะชัดตื้น', light='Key อุ่นจากเตาผิงซ้าย + โคมแขวน · แสงจันทร์จากหน้าต่างขวาเป็นลำเย็นตัดกลางห้อง · Rim อุ่นตาม Tonttu',
                    sfx='เฟืองไม้ทิก ๆ · ค้อนเคาะ · สายพานหมุน · ไฟปะทุในเตา · เสียงหัวเราะเบา ๆ ของ Tonttu', anim='เฟือง 4 ตัวหมุนสวนกัน · สายพานลำเลียงของเล่น · ค้อนเคาะ · เปลวไฟ · โคมแกว่ง · ฝุ่นในลำแสง'))

# ==================================================================== S05 montage
def s05a():
    cub = ''.join(f'<rect x="{30+i*96}" y="{150+j*80}" width="88" height="72" fill="#2a1820"/><rect x="{30+i*96}" y="{150+j*80}" width="88" height="10" fill="#4a3038"/>'
                  + ''.join(f'<rect x="{36+i*96+k*14}" y="{170+j*80}" width="12" height="44" fill="#efe3c8" transform="rotate({(k%3-1)*4} {42+i*96+k*14} {214+j*80})"/>' for k in range(5)) for i in range(5) for j in range(3))
    labels = ['ไทย', 'Suomi', 'Kenya', '日本', 'Brasil']
    labs = ''.join(f'<rect x="{44+i*96}" y="{378}" width="60" height="18" rx="3" fill="#efe3c8"/><text x="{74+i*96}" y="{391}" text-anchor="middle" font-size="11" fill="#4a3a3a" {FONT_TH}>{t}</text>' for i, t in enumerate(labels))
    back = wall() + cub + labs + lantern_hang(270, 30, 100)
    pile = ''
    r = random.Random(5)
    for i in range(70):
        x = r.uniform(-40, 580); y = r.uniform(560, 820) + abs(x - 270) * .25
        pile += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r.uniform(-30,30):.0f})"><rect x="-22" y="-14" width="44" height="28" fill="{r.choice(["#efe3c8","#e6d6b6","#f4ecdc","#dcc8a8","#cfe0f0"])}"/><path d="M -22,-14 L 0,2 L 22,-14" fill="none" stroke="#b8a482" stroke-width="1.2"/></g>'
    falling = ''.join(f'<g class="fall" style="--h:700px;animation-duration:{4+i%3}s;animation-delay:-{i*.7}s"><g transform="translate({40+i*62},-120)"><g class="flutter" style="animation-duration:{1.2+i%3*.3}s">'
                      f'<rect x="-18" y="-12" width="36" height="24" fill="#f4ecdc"/><path d="M -18,-12 L 0,2 L 18,-12" fill="none" stroke="#b8a482" stroke-width="1"/></g></g></g>' for i in range(9))
    girl = tonttu('girl', 'translate(270,440) scale(1.75)', pose='hold', filt='litLamp', look=-1, mouth='o', prop=letter_paper('translate(0,88) scale(.5)', drawing=True))
    body = (L(.3, back + glow(270, 160, 380, 'lampGlow')) + L(.6, falling) + L(.75, contact(270, 682, 80, 10) + girl) + L(1.0, pile)
            + L(.9, labelband(110) + hand('แผนกจัดการจดหมาย', 40, 110, 30, '#fff4dc', .3, 1.2)) + grade('#3a2040', .14) + frame_finish('จินตนาการ'))
    shot('s05a', 5, 'แผนกจัดการจดหมาย', 37.0, 41.0, '0 20 1.12>0 -10 1.0', body, key=2.4, trans='dis:.35',
         notes=dict(cam='Close-up Tonttu อ่านจดหมาย · Dolly out เผยกองจดหมาย', light='โคมแขวนเหนือหัว (Top key อุ่น) · Rim ครีมตามขอบหมวก',
                    sfx='กระดาษซองพลิกพรึ่บ · จดหมายร่วงลงกอง · Tonttu “โอ้” เบา ๆ', anim='จดหมายปลิวตกจากช่องส่ง (ขยับตามลม) · หายใจ/กะพริบตา · ป้ายแผนกเขียนมือ'))

def s05b():
    shelves = ''
    r = random.Random(9)
    for j in range(9):
        y = 980 - j * 120
        shelves += f'<rect x="-40" y="{y}" width="620" height="12" fill="#5a3a30"/><rect x="-40" y="{y}" width="620" height="4" fill="#8a5a46"/>'
        x = -30
        while x < 560:
            w = r.uniform(56, 96); h = r.uniform(40, 74); col = r.choice(['#3a7a5a', '#c43b42', '#2f5f8f', '#d6a64a', '#7a4a8a', '#e8dcc0'])
            rib = r.choice(['#f4d36a', '#f4ecdc', '#c43b42'])
            shelves += (f'<rect x="{x:.0f}" y="{y-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="2" fill="{col}"/><rect x="{x+w/2-3:.0f}" y="{y-h:.0f}" width="6" height="{h:.0f}" fill="{rib}"/>'
                        f'<rect x="{x:.0f}" y="{y-h*.55:.0f}" width="{w:.0f}" height="5" fill="{rib}"/>'
                        f'<path d="M {x+w/2:.0f},{y-h:.0f} c -12,-12 -18,0 0,0 c 12,-12 18,0 0,0" fill="none" stroke="{rib}" stroke-width="4"/>'
                        f'<rect x="{x+w*.72:.0f}" y="{y-h:.0f}" width="{w*.28:.0f}" height="{h:.0f}" fill="#000" opacity=".25"/>')
            x += w + r.uniform(4, 14)
    ladder = '<g transform="translate(360,0)"><rect x="-40" y="-200" width="10" height="1300" fill="#7a5232"/><rect x="40" y="-200" width="10" height="1300" fill="#5e3a26"/>' + ''.join(f'<rect x="-40" y="{y}" width="90" height="8" fill="#8a6040"/>' for y in range(-180, 1100, 60)) + '</g>'
    boy = tonttu('boy', 'translate(370,330) scale(1.3)', pose='hold', filt='litWarm', look=-3, prop='<g transform="translate(0,84)">' + toy('gift', 0, 14, 1.4) + '</g>')
    body = (L(.4, wall() + shelves + glow(270, 300, 420, 'lampGlow', op=.8) + beam([(80, -80), (220, -80), (420, 1040), (120, 1040)], 'beamWarm', .6))
            + L(.7, ladder + boy) + L(.6, motes(141, (60, 0, 480, 900), 30, '#ffe8c8'))
            + L(.9, labelband(110) + hand('ห้องเก็บของขวัญ', 300, 110, 30, '#fff4dc', .3, 1.1, anchor='middle')) + grade('#3a2040', .14) + frame_finish('จินตนาการ'))
    shot('s05b', 5, 'ห้องเก็บของขวัญ', 41.0, 42.9, '0 260 1.05>0 -140 1.05', body, key=1.6, trans='dis:.3',
         notes=dict(cam='Tilt up ตามชั้นวางสูง · Tonttu ปีนบันไดถือกล่อง', light='ลำแสงอุ่นทแยงจากช่องหลังคา · ฝุ่นลอย',
                    sfx='บันไดไม้เอี๊ยด · กล่องกระดาษถูกวาง “ตุ้บ”', anim='Tilt ตามชั้น · Tonttu หายใจ'))

def s05c():
    # simplified world map blobs on a big parchment
    conts = ['M 70,250 C 90,200 170,190 210,230 C 230,260 200,300 170,320 C 150,350 120,330 100,300 C 80,290 66,270 70,250 Z',
             'M 150,340 C 170,330 200,360 196,400 C 190,440 170,480 160,470 C 150,440 140,390 150,340 Z',
             'M 250,230 C 280,200 330,200 340,230 C 330,250 300,256 280,260 C 270,280 250,260 250,230 Z',
             'M 270,280 C 300,270 330,290 330,330 C 326,380 300,420 290,400 C 276,370 262,320 270,280 Z',
             'M 340,220 C 380,190 470,200 480,250 C 470,290 420,300 390,290 C 360,300 340,260 340,220 Z',
             'M 420,370 C 450,360 480,380 470,400 C 450,410 420,400 420,370 Z']
    mp = (f'<g transform="translate(0,30)"><rect x="30" y="150" width="480" height="360" rx="6" fill="url(#paperG)"/><rect x="30" y="150" width="480" height="360" fill="#000" filter="url(#paper)" opacity=".4"/>'
          + ''.join(f'<path d="{d}" fill="#c9b48e" stroke="#7a5a4a" stroke-width="1.4"/>' for d in conts))
    pts = [(290, 205), (430, 300), (470, 245), (440, 385), (190, 250), (170, 420), (305, 355), (260, 245)]
    routes = ''
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        routes += drawpath(f'M {x1},{y1} Q {(x1+x2)/2},{min(y1,y2)-50} {x2},{y2}', '#b8282e', 2.2, .3 + i * .3, .6 + i * .3)
        routes += f'<g data-tw="o:0>1@{.55+i*.3}-{.7+i*.3}"><circle cx="{x2}" cy="{y2}" r="4.5" fill="#b8282e"/><circle cx="{x2}" cy="{y2}" r="9" fill="none" stroke="#b8282e" stroke-width="1.2" class="flick"/></g>'
    mp += routes + f'<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="6" fill="#ffd84a"/><circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="40" fill="url(#lampGlow)" class="flick"/></g>'
    old = tonttu('old', 'translate(110,560) scale(1.5)', pose='point', filt='litLamp', look=3, mouth='talk',
                 prop='<g transform="translate(31,44) rotate(-118)"><rect x="-2" y="40" width="4" height="120" fill="#6a4430"/></g>')
    desk = '<rect x="-80" y="700" width="700" height="340" fill="#3a2428"/><rect x="-80" y="700" width="700" height="10" fill="#6a4a48"/>' + letter_paper('translate(380,760) rotate(8) scale(.9)')
    body = (L(.35, wall() + mp + glow(300, 380, 330, 'lampGlow', op=.7)) + L(.7, contact(110, 768, 60, 8) + old + desk)
            + L(.9, labelband(110) + hand('ห้องวางแผนเส้นทาง', 270, 110, 30, '#fff4dc', .2, 1.0, anchor='middle')) + grade('#3a2040', .14) + frame_finish('จินตนาการ'))
    shot('s05c', 5, 'ห้องวางแผนเส้นทาง', 42.9, 44.7, '30 0 1.1>-10 0 1.02', body, key=2.2, trans='dis:.3',
         notes=dict(cam='Medium · Slow dolly out · Tonttu ผู้เฒ่าชี้แผนที่', light='โคมตั้งโต๊ะอุ่น สะท้อนบนกระดาษแผนที่ · ขั้วโลกเหนือเรืองนิด ๆ',
                    sfx='เสียงปากกาลากเส้น · หมุดปักเบา ๆ', anim='เส้นทาง Stroke draw ต่อกันทีละจุด · หมุดเต้นเบา ๆ'))

def s05d():
    stall = (wall() + '<rect x="-80" y="560" width="700" height="480" fill="#3a2a24"/>'
             + ''.join(f'<path d="M {x},{560+((x*7)%30)} l 30,-14" stroke="#c9a85a" stroke-width="2" opacity=".7"/>' for x in range(-60, 600, 9))
             + '<rect x="-80" y="530" width="700" height="16" fill="#5a3a30"/><rect x="-80" y="600" width="700" height="16" fill="#5a3a30"/>' + ''.join(f'<rect x="{x}" y="520" width="14" height="120" fill="#4a3028"/>' for x in (20, 520)))
    win = window_moon(70, 200, 130, 160)
    mb = beam([(70, 200), (200, 200), (360, 620), (140, 620)], 'beamMoon', .8, 'b8') + motes(151, (90, 200, 360, 620), 22, '#e6eeff')
    rd = reindeer('translate(240,560) scale(1.55)', filt='litWarmR')
    steam = ''.join(f'<g transform="translate(450,436)"><ellipse class="steam" style="animation-delay:-{i*1.1}s" rx="10" ry="6" fill="#e6ecff" opacity=".6"/></g>' for i in range(3))
    lan = lantern_hang(470, 60, 140)
    body = (L(.3, stall + win + mb + lan) + L(.7, contact(250, 712, 150, 12) + rd + steam) + L(1.6, '<g filter="url(#b8)"><rect x="-80" y="840" width="700" height="200" fill="#2a1c18"/>' + ''.join(f'<path d="M {x},850 l 26,-20" stroke="#8a6a3a" stroke-width="4"/>' for x in range(-80, 640, 14)) + '</g>')
            + L(.9, labelband(110) + hand('คอกกวางเรนเดียร์', 270, 110, 30, '#fff4dc', .2, 1.0, anchor='middle')) + grade('#2a2048', .16) + frame_finish('จินตนาการ'))
    shot('s05d', 5, 'คอกกวางเรนเดียร์', 44.7, 48.5, '-30 0 1.0>20 -10 1.08', body, key=1.9, trans='dis:.3',
         notes=dict(cam='มุมข้างเต็ม 90° · Slow track ขวา · ฟางฉากหน้าเบลอ', light='จันทร์จากหน้าต่างซ้าย (เย็น) + โคมขวา (อุ่น) → กวางมี Rim สองสี',
                    sfx='กวางพ่นลมหายใจ · กระดิ่งที่สายรัดกรุ๊งกริ๊ง · ฟางเสียดสี', anim='ไอน้ำจากจมูก · หายใจ · หิมะนอกหน้าต่าง · โคมแกว่ง'))

# ==================================================================== S06a  Santa reading by the window
def s06a():
    room = wall()
    win = (f'<g transform="translate(-10,120)"><rect width="240" height="400" fill="url(#skyNight)"/>{stars(161, 30, (0, 0, 240, 220))}'
           f'<circle cx="170" cy="90" r="28" fill="#eef1fb"/><circle cx="170" cy="90" r="110" fill="url(#moonGlow)"/>'
           f'<path d="M 0,330 C 60,300 140,320 240,296 L 240,400 L 0,400 Z" fill="#c9d4f0"/>{forest_band(330, 162, 8, 30, 60, ("#16223e", "#263862", "#0b1222", "#c9d6f2"), x0=0, x1=240)}'
           f'<g>{snow(163, 26, .8, 1.8, .9, dur=9, box=(0, 0, 240, 400))}</g>'
           f'<rect width="240" height="400" fill="none" stroke="#2a1820" stroke-width="14"/><path d="M 120,0 L 120,400 M 0,200 L 240,200" stroke="#2a1820" stroke-width="8"/>'
           f'<rect x="-10" y="396" width="260" height="20" fill="#4a3030"/></g>')
    candle = (f'<g transform="translate(200,512)"><rect x="-7" y="-34" width="14" height="34" fill="#efe4d0"/><g class="flame"><path d="M 0,-34 C 7,-40 5,-52 0,-62 C -5,-52 -7,-40 0,-34 Z" fill="#ffd27a"/></g></g>'
              + glow(200, 470, 200, 'fireGlow'))
    mbeam = f'<g class="pass-vol">{beam([(0, 120), (230, 120), (520, 760), (160, 760)], "beamMoon", 1, "b8")}</g>' + motes(164, (60, 160, 500, 740), 46, '#e6eeff')
    fire_bounce = f'<g class="pass-key">{glow(620, 700, 460, "fireGlow", op=.9)}</g>'
    chair = '<path d="M 200,300 C 200,240 420,240 420,300 L 430,760 L 190,760 Z" fill="#5a2a30"/><path d="M 200,300 C 200,240 300,236 310,240 L 300,760 L 190,760 Z" fill="#6e3438"/>'
    santa = santa_reading('translate(310,330) scale(1.22)', filt='litSanta', look=2)
    table = ('<rect x="-80" y="720" width="700" height="320" fill="#3a2226"/><rect x="-80" y="720" width="700" height="10" fill="#6a4a48"/>'
             '<rect x="-80" y="720" width="700" height="320" fill="#000" filter="url(#woodgrain)" opacity=".6"/>')
    pile = ''.join(f'<g transform="translate({60+i*22},{790-i*7}) rotate({(i%3-1)*9})"><rect x="-40" y="-24" width="80" height="48" fill="{["#efe3c8","#e6d6b6","#f4ecdc","#cfe0f0"][i%4]}"/><path d="M -40,-24 L 0,2 L 40,-24" fill="none" stroke="#b8a482" stroke-width="1.2"/></g>' for i in range(8))
    mug = '<g transform="translate(450,800)"><rect x="-26" y="-40" width="52" height="56" rx="6" fill="#b8282e"/><path d="M 26,-28 C 46,-28 46,4 26,4" fill="none" stroke="#b8282e" stroke-width="8"/>' + ''.join(f'<ellipse class="steam" style="animation-delay:-{i}s" cx="0" cy="-52" rx="8" ry="5" fill="#e6ecff" opacity=".5"/>' for i in range(3)) + '</g>'
    body = (L(.25, room + win + candle) + L(.45, chair) + L(.55, contact(310, 700, 130, 14) + santa) + L(.5, mbeam + fire_bounce)
            + L(1.4, '<g filter="url(#b4)">' + table + pile + mug + '</g>') + grade('#24204a', .2) + frame_finish('ตำนานที่เล่าต่อกันมา'))
    shot('s06a', 6, 'ซานต้าอ่านจดหมายริมหน้าต่าง', 48.5, 54.6, '30 10 1.0>40 -30 1.16', body, key=4.2, trans='dis:.6',
         notes=dict(cam='Medium → Slow dolly in หาใบหน้า · ระยะชัดตื้น ฉากหน้า (กองจดหมาย แก้ว) เบลอ', light='Key: แสงจันทร์จากหน้าต่างซ้าย (ฟ้าเงิน) · Fill/Bounce: เตาผิงนอกเฟรมขวา (อุ่น) · Rim ฟ้าที่ขอบขวาของซานต้า',
                    sfx='ไฟปะทุเบา ๆ · กระดาษจดหมายกรอบแกรบ · ดนตรีเริ่มยิ่งใหญ่ขึ้น (เครื่องเป่าทองเหลืองเบา ๆ)', anim='หายใจ · กะพริบตา · ยิ้มบาง ๆ · หิมะนอกหน้าต่าง · ไอจากแก้ว · ฝุ่นในลำแสง'))

# ==================================================================== S06b  sleigh across the moon
def s06b():
    sky = '<rect x="-80" y="-80" width="700" height="1120" fill="url(#skyDeep)"/>' + stars(171, 220, (-60, -60, 600, 700)) + aurora(60, .9)
    moon = '<circle cx="290" cy="330" r="560" fill="url(#moonGlow)"/><circle cx="290" cy="330" r="150" fill="#eef1fb"/><circle cx="330" cy="300" r="26" fill="#dde3f3"/><circle cx="240" cy="380" r="18" fill="#dde3f3"/><circle cx="310" cy="410" r="12" fill="#dde3f3"/>'
    sil = '#0e1226'
    team = ''.join(reindeer(f'translate({i*-110},{(i%2)*8}) scale(.5)', silhouette=sil, gallop=True) for i in range(4))
    sleigh = (f'<g transform="translate(-520,10)"><path d="M -60,-10 L 60,-10 C 80,-10 90,-30 84,-50 L 70,-46 C 72,-34 66,-26 56,-26 L -40,-26 C -50,-50 -60,-60 -70,-60 Z" fill="{sil}"/>'
              f'<path d="M -80,6 L 90,6 C 100,6 104,-2 100,-8" fill="none" stroke="{sil}" stroke-width="4"/><path d="M -20,-26 C -16,-60 20,-60 24,-26 Z" fill="{sil}"/>'
              f'<circle cx="-4" cy="-58" r="12" fill="{sil}"/><path d="M -10,-66 L 8,-80 L 14,-64 Z" fill="{sil}"/></g>'
              f'<path d="M -460,-20 L -40,-20" stroke="{sil}" stroke-width="1.4"/>')
    trail = '<path d="M -700,40 C -500,10 -400,30 -560,20" stroke="#ffe8c8" stroke-width="0" fill="none"/>'
    flying = tw('x:-120>980@0.2-5.4:inout; y:120>-40@0.2-5.4', f'<g transform="translate(0,330)">{team}{sleigh}</g>')
    roofs = ''
    r = random.Random(17)
    for i in range(9):
        x = -60 + i * 76; h = r.uniform(70, 140); y = 960 - h
        roofs += (f'<rect x="{x}" y="{y}" width="70" height="{h}" fill="#141a34"/><path d="M {x-8},{y} L {x+35},{y-40} L {x+78},{y} Z" fill="#dfe6fb"/><path d="M {x+35},{y-40} L {x+78},{y} L {x+60},{y} Z" fill="#9aa6d0"/>'
                  f'<rect x="{x+22}" y="{y+30}" width="14" height="16" fill="#ffd08a" class="flick"/>{glow(x+29, y+38, 40, "lampGlow")}'
                  f'<rect x="{x+50}" y="{y-36}" width="10" height="26" fill="#1c2240"/><g transform="translate({x+55},{y-40})"><circle r="6" fill="#aab4d6" class="smoke" style="animation-delay:-{i*.6}s"/><circle r="7" fill="#aab4d6" class="smoke" style="animation-delay:-{i*.6+2.5}s"/></g>')
    q = (hand('ปีนี้คุณจะขออะไร?', 270, 150, 38, '#fff4dc', 4.4, 5.4, anchor='middle')
         + hand('เขียนจดหมายถึงซานต้าไว้ในคอมเมนต์', 270, 186, 16, '#e6dcff', 4.9, 5.6, anchor='middle'))
    body = (L(.08, sky) + L(.15, moon) + L(.3, flying) + L(.6, snow(181, 50, .6, 1.2, .55, dur=14)) + L(.8, roofs) + L(1.2, snow(182, 20, 1.6, 2.6, .8, dur=8))
            + L(.2, q) + grade('#1a1e50', .2) + frame_finish('คืนคริสต์มาส'))
    shot('s06b', 6, 'รถเลื่อนบินผ่านดวงจันทร์', 54.6, 60.0, '0 40 1.0>0 -20 1.1', body, key=3.2, trans='whoosh:.5',
         notes=dict(cam='Wide · Slow tilt up + dolly out เล็กน้อย ให้รถเลื่อนตัดผ่านกลางดวงจันทร์', light='จันทร์เต็มดวงเป็น Backlight → รถเลื่อนกับกวางเป็นเงาดำตัดขอบเงิน · หน้าต่างบ้านอุ่น',
                    sfx='กระดิ่งรถเลื่อนผ่านจากซ้ายไปขวา (pan) · ดนตรีขึ้นถึงจุดสูงสุดแล้วคลายตัว · ต่อด้วย outro โลโก้ 2.6 วิ', anim='รถเลื่อนบิน · ควันปล่องไฟ · แสงเหนือ · ดาวระยิบช้า ๆ (ไม่มีประกายแฉก) · คำถามเขียนมือ'))

for fn in (s01a, s01b, s02a, s02b, s03a, s03b, s04a, s04b, s05a, s05b, s05c, s05d, s06a, s06b):
    fn()

SUBS = [
    (0.3, 3.3, 'คุณเคยสงสัยไหมว่า|ถ้าซานตาคลอสมีอยู่จริง', 'Have you ever wondered — if Santa Claus were real,'),
    (3.3, 6.8, 'บ้านและโรงงานผลิตของขวัญของเขา|จะซ่อนอยู่ที่ไหน?', 'where would his home and gift workshop be hidden?'),
    (7.3, 12.3, 'ตามตำนานของชาวฟินแลนด์|ซานตาคลอสอาศัยอยู่บนภูเขา|แห่งหนึ่งในแลปแลนด์', 'Finnish legend says Santa lives on a mountain in Lapland'),
    (12.3, 14.9, 'ที่มีชื่อว่า|Korvatunturi', 'called Korvatunturi.'),
    (15.7, 19.2, 'ชื่อของภูเขาแห่งนี้|มีความหมายเกี่ยวกับใบหู', 'Its name has to do with an ear,'),
    (19.2, 25.4, 'และมีเรื่องเล่าว่า ซานต้าสามารถรับฟัง|ความปรารถนาของเด็ก ๆ จากทั่วโลก|ได้จากที่นี่', 'and the story goes that from here, Santa can hear|the wishes of children all over the world.'),
    (25.8, 29.5, 'ในโลกแห่งตำนาน|ภายในที่พักของซานต้า', 'In the world of legend, inside Santa\'s home,'),
    (29.5, 32.5, 'มีเหล่าเอลฟ์ที่เรียกว่า Tonttu', 'helpers called tonttu'),
    (32.5, 36.8, 'คอยผลิตของเล่น อ่านจดหมาย|และจัดเตรียมของขวัญตลอดทั้งปี', 'make toys, read letters and prepare gifts all year round.'),
    (37.1, 39.9, 'ลองจินตนาการดูว่า|โรงงานแห่งนี้อาจมีทั้ง', 'Imagine this workshop might have'),
    (39.9, 41.1, 'แผนกจัดการจดหมาย', 'a letter department,'),
    (41.1, 42.8, 'ห้องเก็บของขวัญ', 'a gift store room,'),
    (42.9, 44.6, 'ห้องวางแผนเส้นทาง', 'a route-planning room,'),
    (44.7, 48.4, 'และคอกกวางเรนเดียร์|สำหรับการเดินทางในคืนคริสต์มาส', 'and a reindeer stable for the Christmas Eve journey.'),
    (48.7, 51.5, 'แม้ทั้งหมดจะเป็นเพียงตำนาน|ที่เล่าต่อกันมา', 'Even if it\'s all just a legend passed down,'),
    (51.5, 54.6, 'แต่ทุกปี เด็ก ๆ ทั่วโลก|ก็ยังคงส่งจดหมายถึงซานต้า', 'every year children everywhere still write to Santa.'),
    (54.8, 57.4, 'แล้วถ้าจดหมายของคุณ|ส่งไปถึงเขาได้จริง ๆ', 'So if your letter could truly reach him,'),
    (57.4, 59.8, 'ปีนี้คุณจะขออะไร?', 'what would you ask for this year?'),
]
