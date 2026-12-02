"""Polish pass: replaces only the shots that failed the visual audit, keeping ids, order, durations and notes.
Everything else comes from shots.py unchanged. Import SHOTS from here (clip.py does).
Fixes: floating heads -> half/full bodies (s03c s05b s09b s09d s11b s12b), empty sets -> detailed environments
(s03b s03d s03e s04c s06b s06d s07c s08c), long blank fade (s06a), cropped figure (s12a)."""
import shots as S
from shots import L, tw, hand, drawpath, pop, dust, info_card, fin, DAY_GRADE, DUSK_GRADE, COOL_GRADE, temple_wall, palace_room, wall_painting, dusk_home, mouse
from core import contact, glow, grade, FONT_TH
from chars import cat_sit, cat_sleep, cat_pounce, cat_sit_side, cat_walk, dog_sit, dog_side, human, bastet, anubis
from script import build_timeline
DUR = {x['id']: x['dur'] for x in build_timeline()['shots']}
from env import sky, house, palm, icon, papyrus_card
from env2 import storeroom, temple_hall, desert_vista, scribe_desk, basket, sack

ORIG = {s['id']: s for s in S.SHOTS}
NEW = {}
def shot(sid, body, cam=None, key=None):
    o = ORIG[sid]; NEW[sid] = dict(o, body=body, cam=cam or o['cam'], key=key if key is not None else o['key'])

def room_at(floor_y, blur='b1', **kw):
    """Storeroom shifted so its floor line sits at floor_y; background softly blurred for depth of field."""
    r = storeroom(**kw); dy = floor_y - 700
    return (f'<g transform="translate(0,{dy})"><g filter="url(#{blur})">{r["back"]}</g>{r["light"]}</g>', f'<g transform="translate(0,{dy})">{r["props"]}</g>', r['tint'])

# ---- scene 3
def s03b():
    back, props, tint = room_at(700, 'b2')
    gx, gy, r_ = 270, 640, 170
    o = ORIG['s03b']['body']
    # keep the original cutaway, route, callout and cat; swap the flat backdrop for the storeroom
    body = o.replace('<rect x="-80" y="-80" width="700" height="1120" fill="#3a2c34"/>', back).replace('<rect x="-80" y="656" width="700" height="420" fill="#6a5040"/>', '')
    body = body.replace(fin('ภาพตัดขวางยุ้งฉาง'), tint + fin('ภาพตัดขวางยุ้งฉาง'))
    shot('s03b', body)

def s03c():
    back, props, tint = room_at(600, 'b4')
    a = tw('o:1>0@1.05-1.2', cat_sleep('translate(330,598) scale(2.25)', 'loaf', 'litWarmR', eye='closed'))
    b = tw('o:0>1@1.05-1.2; s:1>1.03@1.05-1.4:out', cat_sleep('translate(330,598) scale(2.25)', 'loaf', 'litWarmR', eye='wide'), (330, 560))
    body = L(.4, back) + L(.7, contact(320, 606, 230, 16) + a + b) + L(1.2, f'<g filter="url(#b8)">{basket(40, 1000, 2.4)}</g>') + tint + grade('#2a2a5a', .08) + fin('')
    shot('s03c', body, cam='0 0 1.0>10 -10 1.06')

def s03d():
    back, props, tint = room_at(700, 'b2')
    streak = tw('x:420>-30@0-.55:out; o:1>0@.5-.62', f'<g filter="url(#mblur)">{cat_pounce("translate(270,600) scale(1.3)")}</g>')
    # lands on the floor and trots after the mouse (legs keep walking, no mid-air freeze)
    land = tw('o:0>1@.48-.62; x:40>-90@.48-1.4:out', contact(250, 706, 70, 8) + cat_walk('translate(250,704) scale(-1.05,1.05)', 'litWarm'))
    mouse_run = tw('x:0>-420@0-.6', mouse('translate(170,700) scale(1.4)'))
    body = L(.4, back) + L(.6, props + mouse_run + streak + land) + L(1.4, f'<g filter="url(#b8)">{sack(470, 1010, 2.2)}</g>') + tint + grade('#2a2a5a', .08) + fin('')
    shot('s03d', body)

def s03e():
    back, props, tint = room_at(700, 'b1')
    body = (L(.3, back) + L(.5, props) + L(.65, contact(250, 742, 100, 10) + cat_sleep('translate(250,740) scale(1.2)', 'loaf', 'litWarmR'))
            + L(1.3, f'<g filter="url(#b8)">{basket(500, 1010, 2.0)}</g>') + tint + grade('#2a2a5a', .1) + fin(''))
    shot('s03e', body)

# ---- scene 4
def s04c():
    h = temple_hall()
    plinth = '<rect x="250" y="760" width="200" height="60" fill="#3a3a52"/><rect x="250" y="760" width="200" height="12" fill="#5a5a7a"/>'
    statue = f'<g filter="url(#bronze)">{cat_sit_side("translate(350,760) scale(1.25)", "half", chin=-10)}</g>'
    orange = contact(140, 822, 60, 7) + cat_sit_side('translate(140,820) scale(1.1)', 'half', 'litWarm', chin=-14)
    body = (L(.25, h['back']) + L(.5, S.beam([(260, -80), (420, -80), (480, 820), (220, 820)], 'beamSun', .5, 'b16') + plinth + statue)
            + L(.6, h['props']) + L(.65, orange) + L(.7, h['light']) + COOL_GRADE + fin(''))
    shot('s04c', body)

# ---- scene 5
def s05b():
    room = f'<g transform="translate(0,150)" filter="url(#b4)">{palace_room(window=False)}</g>'
    cushion = '<ellipse cx="270" cy="812" rx="200" ry="34" fill="#2f5fa8"/><ellipse cx="270" cy="802" rx="190" ry="26" fill="#3a70bc"/>'
    cat = cat_sit('translate(270,410) scale(2.3)', 'half', 0, 'w', 'litWarm')
    beads = ('<g transform="translate(270,486)"><path d="M -74,-14 C -44,26 44,26 74,-14" fill="none" stroke="#2f5fa8" stroke-width="13" stroke-linecap="round"/>'
             + ''.join(f'<circle cx="{x}" cy="{(5476 - x*x)/240 - 14:.1f}" r="6.5" fill="url(#goldG)"/>' for x in range(-60, 70, 20))
             + '<path d="M 0,18 L -10,34 L 0,48 L 10,34 Z" fill="url(#goldG)"/><circle cx="0" cy="34" r="4" fill="#3aa6a0"/></g>')
    body = (L(.3, room + glow(400, 300, 360, 'lampGlow', cls='', op=.45)) + L(.6, cushion + contact(270, 800, 170, 14) + cat + beads)
            + L(.9, info_card(300, 130, 200, 60, 'เครื่องประดับแมว', 'ภาพจำลองประกอบเรื่อง', .6, 330, 500)) + DAY_GRADE + fin(''))
    shot('s05b', body, cam='0 30 1.08>0 10 1.14')

# ---- scene 6
def s06a():
    d = DUR['s06a']   # brief match-cut flash in the last 0.45 s only, whatever the voice-timed length
    o = ORIG['s06a']['body'].replace('o:0>1@2.6-3.4', f'o:0>1@{d-.45:.2f}-{d-.02:.2f}')
    shot('s06a', o)

def s06b():
    d = desert_vista()
    runner = tw('x:70>-30@0-3.4:lin', contact(300, 822, 70, 6) + dog_side('translate(300,820) scale(-.95,.95)', 'run')
                + '<g class="dustdrift"><circle cx="390" cy="806" r="14" fill="#e6c48a" opacity=".6" filter="url(#b4)"/><circle cx="420" cy="800" r="18" fill="#e6c48a" opacity=".45" filter="url(#b4)"/></g>')
    gazelle = tw('x:0>-150@0-3.4:inout', '<g transform="translate(130,800) scale(-1.3,1.3)"><g class="gallop"><path d="M -30,-30 C -10,-36 20,-36 30,-30 L 38,-46 L 44,-44 L 38,-28 L 30,0 L 24,0 L 22,-18 L -18,-18 L -22,0 L -28,0 L -30,-20 Z" fill="#c08040"/>'
                 '<path d="M 38,-46 C 40,-60 48,-66 52,-64" stroke="#3a2010" stroke-width="2" fill="none"/></g></g>' + contact(130, 802, 40, 5))
    body = (L(.05, d['sky']) + L(.2, d['far']) + L(.4, d['mid']) + L(.6, d['near'] + gazelle + runner) + L(.8, dust(61, 30, (0, 600, 540, 900)))
            + L(1.6, d['fg']) + DAY_GRADE + fin('ภาพจำลองการล่า'))
    shot('s06b', body)

def s06d():
    back, props, tint = room_at(700, 'b1')
    a = tw('o:1>0@1.4-1.52', contact(270, 742, 100, 9) + cat_sleep('translate(270,740) scale(1.4)', 'loaf', 'litWarmR'))
    b = tw('o:0>1@1.4-1.52; sy:.9>1@1.4-1.75:back', contact(250, 742, 130, 9) + cat_sleep('translate(290,740) scale(1.25)', 'sprawl', 'litWarmR'), (270, 742))
    body = L(.3, back) + L(.5, props) + L(.65, a + b) + L(1.3, f'<g filter="url(#b8)">{sack(40, 1010, 2.0)}</g>') + tint + DAY_GRADE + fin('')
    shot('s06d', body)

# ---- scene 7 / 8: graphics on a scribe's desk instead of a flat page
def on_desk(sid):
    under, over = scribe_desk()
    page = papyrus_card(-20, -20, 580, 1000)
    o = ORIG[sid]['body']; assert page in o, sid
    return o.replace(page, under, 1), over

def s07c():
    body, over = on_desk('s07c')
    shot('s07c', body.replace(fin('ไทม์ไลน์'), L(1.1, over) + fin('ไทม์ไลน์')))

def s08c():
    body, over = on_desk('s08c')
    body = body.replace(S.g(anubis('', None), 'translate(230,640) scale(.42)'), S.g(anubis('', None), 'translate(330,470) scale(.26)'))
    body = body.replace('y="560" text-anchor="middle" font-size="15"', 'y="150" text-anchor="middle" font-size="15"').replace('y="582" text-anchor="middle" font-size="12"', 'y="170" text-anchor="middle" font-size="12"')
    shot('s08c', body.replace(fin('ความเชื่อทางศาสนา'), L(1.1, over) + fin('ความเชื่อทางศาสนา')))

# ---- scene 9: mourners as half figures, not floating heads
def s09b():
    lh = human('m', 'translate(135,330) scale(2.0)', hair='short', brows=False, mouth='sad', look=1, expr='sad', pose='mourn')
    rh = human('m', 'translate(405,330) scale(2.0)', hair='shaved', brows=False, mouth='sad', look=-1, expr='sad', pose='mourn')
    left = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#3a4a6a"/>' + glow(135, 360, 260, 'coolGlow', cls='', op=.35) + lh
            + drawpath('M 89,306 C 99,300 113,300 123,305 M 147,305 C 157,300 171,300 181,306', '#ffd84a', 2.4, 1.0, 1.8, 'stroke-dasharray="5 4"')
            + hand('แมวจากไป: โกนคิ้ว', 135, 150, 22, '#fff4dc', 1.2, 2.0, anchor='middle'))
    right = (f'<rect x="270" y="-80" width="350" height="1120" fill="#5a3a4a"/>' + glow(405, 360, 260, 'lampGlow', cls='', op=.25) + rh
             + drawpath('M 337,262 C 345,200 465,200 473,262', '#ffd84a', 2.4, 2.2, 3.0, 'stroke-dasharray="5 4"')
             + drawpath('M 359,306 C 369,300 383,300 393,305 M 417,305 C 427,300 441,300 451,306', '#ffd84a', 2.4, 2.6, 3.2, 'stroke-dasharray="5 4"')
             + hand('หมาจากไป: โกนผมและขนทั้งตัว', 405, 150, 18, '#fff4dc', 2.4, 3.2, anchor='middle'))
    split = '<path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>'
    shot('s09b', L(.5, left + right + split) + grade('#3a3a6a', .1) + fin('Histories 2.66'))

def s09d():
    street = f'<g filter="url(#b4)">{sky("day")}<rect x="-120" y="620" width="780" height="460" fill="#c9a87a"/>{house(-40, 640, 200, 220, 11)}{house(360, 640, 220, 240, 12)}{palm(250, 640, 200, 4, False, 12)}</g>'
    a = tw('o:1>0@1.2-1.26', human('m', 'translate(270,330) scale(2.6)', hair='short', brows=False, mouth='flat', look=6, expr='sad', pose='mourn'))
    b = tw('o:0>1@1.2-1.26', human('m', 'translate(270,330) scale(2.6)', hair='shaved', brows=False, mouth='flat', look=-6, expr='sad', pose='mourn'))
    shot('s09d', L(.3, street) + L(.6, a + b) + DAY_GRADE + fin(''))

# ---- scene 11
def s11b():
    bg = (f'<rect x="-80" y="-80" width="350" height="1120" fill="#7a3e34"/><rect x="270" y="-80" width="350" height="1120" fill="#2a4a7a"/>'
          + glow(135, 420, 300, 'lampGlow', cls='', op=.3) + glow(405, 420, 300, 'coolGlow', cls='', op=.35)
          + '<rect x="-80" y="700" width="700" height="380" fill="#000" opacity=".22"/><path d="M 270,-80 L 270,1040" stroke="#f6e6c0" stroke-width="5"/>')
    pets = (contact(135, 712, 100, 10) + cat_sit('translate(135,440) scale(1.55)', 'half', 4, 'flat', 'litWarmR')
            + contact(405, 684, 90, 9) + dog_sit('translate(405,412) scale(1.36)', 'eager', -3, 'litWarm'))
    shot('s11b', L(.4, bg) + L(.6, pets) + grade('#3a3a7a', .1) + fin(''))

# ---- scene 12
def s12a():
    s, far, river, bank = dusk_home()
    ground = '<rect x="-120" y="700" width="780" height="380" fill="#7a5a64"/>'
    owner = tw('x:-260>0@0-2.0:out', contact(150, 922, 46, 6) + human('m', 'translate(150,540) scale(.82)', look=4, filt='litWarmR'))
    dog = tw('x:300>0@.6-1.6:out', contact(310, 922, 70, 7) + dog_side('translate(310,920) scale(-1.0,1.0)', 'stand', mouth='pant'))
    cat = (contact(455, 852, 50, 6) + tw('o:1>0@2.6-2.7', cat_sleep('translate(455,850) scale(.6)', 'loaf', eye='closed'))
           + tw('o:0>1@2.6-2.7; o:1>0@3.6-3.7', cat_sleep('translate(455,850) scale(.6)', 'loaf', eye='half')) + tw('o:0>1@3.6-3.7', cat_sleep('translate(455,850) scale(.6)', 'loaf', eye='closed')))
    body = (L(.05, s) + L(.2, far) + L(.35, river) + L(.55, bank + ground) + L(.75, owner + dog + cat) + L(.6, dust(121, 20, (0, 500, 540, 900), '#ffe2c8'))
            + DUSK_GRADE + fin('ยามเย็นริมไนล์'))
    shot('s12a', body)

def s12b():
    s, far, river, bank = dusk_home()
    close = tw('o:1>0@2.6-3.2', f'<g filter="url(#b4)">{s}{far}{river}{bank}</g><rect x="-80" y="-80" width="700" height="1120" fill="#2a1a2a" opacity=".25"/>'
               + contact(270, 870, 220, 18) + cat_sit('translate(270,440) scale(2.5)', 'half', 0, 'flat', 'litWarmR'))
    wide = (L(.05, s) + L(.2, far) + L(.35, river) + L(.55, bank + '<rect x="-120" y="700" width="780" height="380" fill="#7a5a64"/>'
            + contact(300, 842, 50, 6) + cat_sleep('translate(300,840) scale(.6)', 'loaf')))
    shot('s12b', wide + L(.5, close) + DUSK_GRADE + fin(''))

for fn in (s03b, s03c, s03d, s03e, s04c, s05b, s06a, s06b, s06d, s07c, s08c, s09b, s09d, s11b, s12a, s12b):
    fn()
SHOTS = [NEW.get(s['id'], s) for s in S.SHOTS]
CHANGED = list(NEW)
