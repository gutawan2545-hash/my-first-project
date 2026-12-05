# Builds character_sheet.html (Phase 01) from rig.py + cast.py + sup.py
import rig, cast, sup

PKM = ('<pattern id="pkm" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#7a4656"/>'
       '<rect width="4" height="8" fill="#4f6a8a" opacity=".55"/><rect width="8" height="4" fill="#e7dcc8" opacity=".35"/></pattern>')
CAT = open('cat_defs.svgfrag').read()
UNIT = 562 / 174  # rig units per cm (Tawan = 174 cm)
BG = '#1b1f2b'

def fig_at(c, view, x, ground, h_cm, s=1.0, ex=None):
    k = h_cm / 174 * s
    return (f'<ellipse cx="{x}" cy="{ground}" rx="{70*k:.1f}" ry="{9*k:.1f}" fill="#10131b"/>'
            f'<g transform="translate({x},{ground-497*k:.1f}) scale({k:.4f})">{rig.figure(c, view, ex)}</g>')

def panel(w, h, body, label=''):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><rect width="{w}" height="{h}" fill="{BG}"/>'
            f'<rect y="{h-110}" width="{w}" height="110" fill="#161a24"/>{body}</svg>')

def turnaround(c, h_cm, name):
    g = 770; out = ''
    for x, v in ((170, 'front'), (480, '34'), (800, 'side')):
        out += fig_at(c, v, x, g, h_cm, 1.34)
    lab = ''.join(f'<text x="{x}" y="836" fill="#80849a" font-size="17" text-anchor="middle">{t}</text>'
                  for x, t in ((170, 'หน้าตรง'), (480, '3/4'), (800, 'ข้าง 90°')))
    return panel(960, 860, out + lab, f'{name} มุมหน้าตรง 3/4 และด้านข้าง')

def face_close(c, ex=None, label=''):
    return (f'<svg viewBox="-75 -80 150 150" role="img" aria-label="{label}"><rect x="-75" y="-80" width="150" height="150" fill="{BG}"/>'
            f'{rig.figure(c, "front", ex)}</svg>')

def chips(pairs):
    return '<div class="chips">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for t, c in pairs) + '</div>'

DUST = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfc6b6" opacity=".55"/>' for x, y, r in
               [(-20, 120, 3), (10, 150, 2), (24, 190, 3.5), (-8, 210, 2), (-30, 300, 4), (22, 330, 3), (-14, 400, 3), (30, 420, 2.5), (-36, 170, 2), (4, 96, 2)])
DUST += '<path d="M -30,280 C -20,276 -10,284 -2,280 L -2,300 C -10,304 -22,298 -30,302 Z" fill="#cfc6b6" opacity=".35"/>'

EXPR = [
    ('มีความหวัง', 'hope', -3, {'look': (0, -1.6), 'brow': (-4, -2), 'mouth': 'smile'}),
    ('ดีใจ', 'joy', 0, {'eye': 'happy', 'brow': (-4, -3), 'mouth': 'grin', 'blush': True}),
    ('ตกใจ', 'shock', 0, {'eye': 'wide', 'brow': (-7, -6), 'mouth': 'o'}),
    ('ยิ้มแห้ง', 'dry', 2, {'lid': .5, 'brow': (-3, 1), 'mouth': 'dry'}),
    ('งง', 'confused', 7, {'look': (2.6, 0), 'brow': (2, 1), 'browR': (-6, -5), 'mouth': 'wavy'}),
    ('เหนื่อยใจ', 'weary', -4, {'lid': .62, 'bags': True, 'brow': (-3, 3), 'mouth': 'flat', 'messy': True}),
    ('เครียด', 'stress', 0, {'eye': 'squint', 'brow': (4, -2), 'mouth': 'grimace', 'bags': True,
                            'extra_front': '<path d="M 31,-24 C 35,-17 36,-12 32,-10 C 28,-10 28,-15 31,-24 Z" fill="#d9e6f2" opacity=".8"/>'}),
    ('กลั้นอารมณ์', 'hold', 0, {'eye': 'tight', 'brow': (4, 0), 'mouth': 'pressed'}),
    ('ภูมิใจ', 'proud', -5, {'lid': .38, 'brow': (-1, 0), 'mouth': 'proud'}),
]

def expr_cell(label, rot, ex):
    c = cast.tawan('chaos' if ex.get('messy') else 'early')
    c['default'] = {}
    e = {k: v for k, v in ex.items() if k != 'messy'}
    return (f'<figure><svg viewBox="-70 -84 140 140" role="img" aria-label="ตะวัน {label}"><rect x="-70" y="-84" width="140" height="140" fill="{BG}"/>'
            f'<g transform="rotate({rot} 0 40)">{rig.figure(c, "front", e)}</g></svg><figcaption>{label}</figcaption></figure>')

def bust(c, label, extra=''):
    return (f'<figure><svg viewBox="-110 -86 220 260" role="img" aria-label="{label}"><rect x="-110" y="-86" width="220" height="260" fill="{BG}"/>'
            f'{rig.figure(c, "front")}{extra}</svg><figcaption>{label}</figcaption></figure>')

def lineup():
    g = 780; out = ''
    door_h = 200 * UNIT * 1.0; s = 1.0
    # door + frame for scale
    dx = 60; dw = 80 * UNIT
    out += (f'<rect x="{dx-10}" y="{g-door_h-10:.0f}" width="{dw+20:.0f}" height="{door_h+10:.0f}" fill="#2a2f3e"/>'
            f'<rect x="{dx}" y="{g-door_h:.0f}" width="{dw:.0f}" height="{door_h:.0f}" fill="#3a3f50"/>'
            f'<rect x="{dx}" y="{g-door_h:.0f}" width="22" height="{door_h:.0f}" fill="#454b5e"/>'
            f'<circle cx="{dx+dw-26:.0f}" cy="{g-door_h*0.47:.0f}" r="6" fill="#9aa0b0"/>'
            f'<text x="{dx+dw/2:.0f}" y="{g-door_h-22:.0f}" fill="#80849a" font-size="34" text-anchor="middle">ประตู 200 ซม.</text>')
    for cm in (50, 100, 150, 200):
        y = g - cm * UNIT
        out += f'<path d="M 360,{y:.0f} L 3160,{y:.0f}" stroke="#2a2f3e" stroke-width="2" stroke-dasharray="6 10"/><text x="3170" y="{y+6:.0f}" fill="#555a6e" font-size="28">{cm}</text>'
    people = [(cast.tawan(), 174, 'ตะวัน 24'), (cast.somchai(), 165, 'สมชาย 58'), (cast.ek(), 168, 'เอก 35'),
              (cast.young(), 178, 'ช่างหนุ่ม 29'), (cast.client(), 162, 'ลูกค้า 40'), (cast.father(), 168, 'พ่อ 56'), (cast.mother(), 155, 'แม่ 53')]
    short = {'ช่างไม้โรงงาน': 'ช่างไม้', 'พนักงานร้านวัสดุ': 'ร้านวัสดุ'}
    people += [(f(), h, f'{short.get(n, n)} {a.split()[0]}') for n, a, h, f, _ in sup.SUP]
    x = 470
    for c, h, n in people:
        out += fig_at(c, 'front', x, g, h, 1.0)
        out += f'<text x="{x}" y="{g+50}" fill="#d4d6e0" font-size="36" text-anchor="middle">{n}</text><text x="{x}" y="{g+90}" fill="#80849a" font-size="30" text-anchor="middle">{h} ซม.</text>'
        x += 260
    # cat (seated ~28 cm) beside the hero
    k = 28 * UNIT / 248
    out += (f'<ellipse cx="{x-40}" cy="{g}" rx="{120*k:.0f}" ry="5" fill="#10131b"/>'
            f'<g transform="translate({x-40},{g-172*k:.1f}) scale({k:.3f})"><use href="#cat_sitBody"/><g transform="translate(0,-6)"><use href="#cat_headBase"/><use href="#cat_eyesSleepy"/></g></g>'
            f'<text x="{x-40}" y="{g+50}" fill="#d4d6e0" font-size="36" text-anchor="middle">แมวส้ม</text><text x="{x-40}" y="{g+90}" fill="#80849a" font-size="30" text-anchor="middle">~28 ซม.</text>')
    W = x + 60
    return (f'<svg viewBox="0 0 {W+40} 900" role="img" aria-label="เทียบความสูงตัวละครกับประตู"><rect width="{W+40}" height="900" fill="{BG}"/>'
            f'<rect y="{g}" width="{W}" height="100" fill="#161a24"/>{out}</svg>')

def supporting():
    g = 700; out = ''; x = 130
    for n, a, h, f, note in sup.SUP:
        out += fig_at(f(), 'front', x, g, h, 1.18)
        out += f'<text x="{x}" y="{g+46}" fill="#d4d6e0" font-size="22" text-anchor="middle">{n} · {a}</text>'
        x += 240
    # orange cat, reused from characters/cat.html
    out += (f'<ellipse cx="{x}" cy="{g}" rx="80" ry="9" fill="#10131b"/>'
            f'<g transform="translate({x},{g-172*0.62:.0f}) scale(.62)"><use href="#cat_sitBody"/><g transform="translate(0,-6)"><use href="#cat_headBase"/><use href="#cat_eyesSleepy"/></g></g>'
            f'<text x="{x}" y="{g+46}" fill="#d4d6e0" font-size="22" text-anchor="middle">แมวส้มอ้วน</text>'
            f'<text x="{x}" y="{g+74}" fill="#80849a" font-size="16" text-anchor="middle">(ภาพแมวขยายเพื่อดูหน้า)</text>')
    return f'<svg viewBox="0 0 1480 800" role="img" aria-label="ตัวละครประกอบ"><rect width="1480" height="800" fill="{BG}"/><rect y="{g}" width="1400" height="100" fill="#161a24"/>{out}</svg>'

MAINS = [
    ('somchai', 'ช่างสมชาย', '58 ปี · ช่างไม้รุ่นเก๋า · สูง 165 ซม.', 165, cast.somchai,
     ['ผมสั้นเกรียนดำแซมเทา ผิวแทน หน้าเหลี่ยม มีริ้วรอยที่หน้าผาก ร่องแก้ม และหางตา หนวดบางสีดอกเลา',
      'เสื้อเชิ้ตงานผ้ายีนส์ซีด พับแขน กางเกงช่างสีน้ำตาลมีกระเป๋าข้าง รองเท้าหุ้มข้อ',
      'ผ้าขาวม้าพาดคอ ดินสอเหน็บหู ตาใจดีเปลือกตาตกนิด ๆ',
      'เรียกตะวันว่า "ลูกพี่" ด้วยน้ำเสียงจริงจัง'],
     [('ผิว', '#cf9667'), ('ผิวเงา', '#b07a50'), ('ผม', '#3a393f'), ('ผมหงอก', '#b9b8bf'), ('เสื้อ', '#5b6f86'), ('กางเกง', '#55493f'), ('ผ้าขาวม้า', '#7a4656')]),
    ('ek', 'ช่างเอก', '35 ปี · พูดเก่ง เป็นกันเอง · สูง 168 ซม.', 168, cast.ek,
     ['หน้ากลม แก้มเต็ม ยิ้มกว้างเห็นฟัน คิ้วหนา เคราจุดเล็กที่คาง',
      'หมวกแก๊ปใส่กลับหลัง เสื้อโปโลเขียวหัวเป็ด กางเกงคาร์โก้ขาสั้น รองเท้าแตะยาง',
      'ถือมือถือตลอดเวลา เพราะเป็นคนโทรขอเบิกเงินบ่อยที่สุด',
      'เรียกตะวันว่า "หัวหน้า"'],
     [('ผิว', '#dba278'), ('ผิวเงา', '#c0855f'), ('หมวก', '#2c2f36'), ('เสื้อ', '#2f6b67'), ('กางเกง', '#6e6b62')]),
    ('young', 'ช่างหนุ่ม', '29 ปี · ช่างหน้างาน · สูง 178 ซม.', 178, cast.young,
     ['ตัวสูงโปร่ง หน้ายาว ผิวคล้ำแดด ผมยาวระต้นคอโผล่ใต้หมวก',
      'หมวกแก๊ปสีเขียวขี้ม้า ผ้าบัฟกันแดดดึงลงมาไว้ที่คอ เสื้อแขนยาวกันแดดสีเทาอ่อน',
      'ยีนส์มีรอยสีขาวเปื้อน รองเท้าหุ้มข้อหนังกลับ หูฟังไร้สายข้างเดียว',
      'ท่าทางสบาย ๆ ยิ้มมุมปาก เรียกสลับ "ลูกพี่" กับ "หัวหน้า"'],
     [('ผิว', '#b98056'), ('ผิวเงา', '#9c6643'), ('หมวก', '#4b5442'), ('เสื้อ', '#b4b8c0'), ('ยีนส์', '#56698a')]),
    ('client', 'ลูกค้า', 'ราว 40 ปี · มั่นใจ เรียบร้อย · สูง 160 ซม. (+ส้น 2 ซม.)', 162, cast.client,
     ['ผมบ็อบประบ่า แสกข้าง ทัดหู ต่างหูทองเม็ดเล็ก ตาสองชั้น คิ้วเข้มเป็นทรง',
      'เสื้อเบลาส์ผ้าเงาสีขาวนวลแขนสามส่วน กางเกงขากว้างสีเทาเข้ม รองเท้าโลฟเฟอร์สีนู้ด',
      'ถือแท็บเล็ตดูแบบตู้ นาฬิกาข้อมือเงิน',
      'ไม่ใช่ตัวร้าย ยิ้มสุภาพ แต่ถามตรง ๆ ว่า "ทำไมนาน"'],
     [('ผิว', '#f4d6be'), ('ผิวเงา', '#e2b597'), ('ผม', '#2a1d1e'), ('เสื้อ', '#ece7de'), ('กางเกง', '#4a4d57'), ('ปาก', '#a8565c')]),
    ('father', 'พ่อของตะวัน', 'ราว 56 ปี · เจ้าของหนี้ก้อนเดิมของบ้าน · สูง 168 ซม.', 168, cast.father,
     ['หน้ายาว ผอม ผมเถิกขึ้นไปบนหน้าผาก ขมับหงอก ริ้วรอยหน้าผากชัด แว่นอ่านหนังสือกรอบโลหะบาง',
      'เสื้อเชิ้ตแขนสั้นสีเขียวเทาซีด ๆ มีปากกาในกระเป๋า กางเกงสแล็กสีกรม รองเท้าแตะ',
      'ถือจดหมายจากธนาคาร คิ้วตกแบบคนกังวลแต่ไม่อยากให้ลูกเห็น',
      'ใช้ในช็อต 02 (เอกสารหนี้) และเป็นเหตุผลทั้งหมดของเรื่อง'],
     [('ผิว', '#d7a27a'), ('ผิวเงา', '#ba8558'), ('ผม', '#2a292f'), ('ขมับหงอก', '#a9a8b0'), ('เสื้อ', '#8a978c'), ('กางเกง', '#3b4052')]),
    ('mother', 'แม่ของตะวัน', 'ราว 53 ปี · คุมเงินในบ้าน · สูง 155 ซม.', 155, cast.mother,
     ['หน้านุ่ม ตาสองชั้น ผมดำแสกกลางเก็บเป็นมวยต่ำ มีผมขาวแซมด้านบน ต่างหูทองเม็ดเล็ก',
      'เสื้อแขนสั้นสีชมพูตุ่นลายจุด ผ้าถุงลายบาติกสีน้ำตาลแดง รองเท้าแตะ',
      'ถือเครื่องคิดเลข นั่งรวมยอดหนี้ คิ้วขมวดนิด ๆ แต่ยังอบอุ่น',
      'ตัวตลกไม่ได้อยู่ที่พ่อแม่ ฉากนี้ให้เครียดจริง เพื่อให้มุกหลังจากนั้นทำงาน'],
     [('ผิว', '#ecc49e'), ('ผิวเงา', '#d8a47c'), ('ผม', '#1c1619'), ('เสื้อ', '#b9858a'), ('ผ้าถุง', '#6e4a4a')]),
]

CSS = '''
:root{--stage:#0d0f14;--panel:#1b1f2b;--ink:#d4d6e0;--muted:#80849a;--line:#2a2e3a;--accent:#c9a8ff;
--font:"IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif;color-scheme:dark}
html,body{background:var(--stage);color:var(--ink);margin:0}
body{font-family:var(--font);padding:28px max(16px,env(safe-area-inset-left,0px)) 48px max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1180px;margin:0 auto;display:grid;gap:44px}
header h1{font-size:26px;font-weight:600;margin:0 0 4px}
header p{margin:0;color:var(--muted);font-size:14px;line-height:1.7}
.phase{display:inline-block;font-size:12px;letter-spacing:.06em;color:var(--accent);border:1px solid #4a3d6e;border-radius:99px;padding:2px 10px;margin-bottom:10px}
section{display:grid;gap:14px}
h2{font-size:20px;font-weight:600;margin:0}
h2 span{color:var(--muted);font-weight:400;font-size:14px;margin-left:8px}
.row{display:grid;grid-template-columns:5fr 3fr;gap:16px;align-items:start}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media (max-width:760px){.row{grid-template-columns:1fr}.grid3{grid-template-columns:repeat(2,1fr)}}
figure{margin:0;min-width:0;display:grid;gap:6px}
svg{display:block;width:100%;height:auto;border-radius:6px;box-shadow:0 0 0 1px var(--line)}
figcaption{font-size:13px;color:var(--muted)}
.side{display:grid;gap:14px}
ul{margin:0;padding-left:18px;font-size:14px;line-height:1.75;color:#b9bccb}
.chips{display:flex;flex-wrap:wrap;gap:8px 14px;font-size:12px;color:var(--muted)}
.chips span{display:inline-flex;align-items:center;gap:6px}
.chips i{width:14px;height:14px;border-radius:3px;display:inline-block;box-shadow:0 0 0 1px var(--line)}
.scroll{overflow-x:auto}.scroll svg{min-width:900px}
.notes{background:#151925;border:1px solid var(--line);border-radius:8px;padding:14px 18px}
.notes h3{margin:0 0 6px;font-size:15px;font-weight:600}
'''

def build():
    defs = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{PKM}{CAT}</defs></svg>'
    t = cast.tawan()
    h = [f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         f'<title>Contractor Survival Guide · Character Sheet</title>'
         f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&display=swap">'
         f'<style>{CSS}</style></head><body>{defs}<div class="wrap">']
    h.append('<header><div class="phase">PHASE 01 · CHARACTER DESIGN · รอตรวจ</div>'
             '<h1>เมื่อชีวิตบังคับให้ผมเป็นผู้รับเหมา</h1>'
             '<p>The Contractor Survival Guide · Odd Hours · ลายเส้น cut-out เดิมของช่อง ไม่มีเส้นขอบ เงาบล็อก 2–3 ระดับ แสงกลางจากซ้าย '
             '· ทุกตัวสร้างจากริกชุดเดียวกัน (หัว ตัว เสื้อผ้า แยกชิ้น) เพื่อใช้ต่อในเฟสฉากและแอนิเมชัน</p></header>')
    # Tawan
    h.append('<section><h2>ตะวัน<span>24 ปี · จบอินทีเรีย · หัวหน้าที่อายุน้อยที่สุดในทีม · สูง 174 ซม. · 5.4 หัว</span></h2>'
             f'<div class="row"><figure>{turnaround(t, 174, "ตะวัน")}</figure><div class="side">'
             f'<figure>{face_close(t, label="หน้าตะวันระยะใกล้")}<figcaption>หน้าตรงระยะใกล้ · ตาสองชั้นชั้นบาง คิ้วตรงหนา ผมปัดเฉียงเป็นปอยใหญ่</figcaption></figure>'
             '<ul><li>ผมดำสั้นจัดทรงธรรมชาติ แสกขวา ปอยหน้าปัดลงซ้าย หน้าตาดีแบบเด็กอินทีเรีย</li>'
             '<li>เสื้อยืดดำมีโลโก้ไม้ฉากเล็ก ๆ ที่อก กางเกงชิโน่สีกากีเทา สนีกเกอร์ขาว</li>'
             '<li>พร็อพประจำตัว: ตลับเมตรเหน็บกระเป๋า มือถือ กระเป๋าเอกสารสะพายข้างมีม้วนแบบโผล่</li>'
             '<li>สุภาพ ขี้เกรงใจ แต่หน้าตายแบบกวน ๆ</li></ul>'
             + chips([('ผิว', '#f2cda6'), ('ผิวเงา', '#deaa83'), ('ผม', '#15141a'), ('เสื้อ', '#26282f'), ('กางเกง', '#857c6c'), ('ตลับเมตร', '#cf5a43'), ('กระเป๋า', '#4a5164')])
             + '</div></div></section>')
    # Arc
    ch = cast.tawan('chaos'); pro = cast.tawan('pro')
    pro['over'] = dict(pro['over'])
    pro['over']['front'] = pro['over']['front'].replace('<rect x="-60" y="248"', '<rect x="-60" y="248" opacity="0"').replace('<rect x="-58.5" y="250"', '<rect x="-58.5" y="250" opacity="0"')
    pro['over']['front'] += ('<rect x="-74" y="200" width="34" height="44" rx="3" fill="#4a3c30"/><rect x="-70" y="206" width="26" height="34" fill="#f1ede4"/>'
                             '<path d="M -67,213 l2,2 l4,-4 M -67,222 l2,2 l4,-4 M -67,231 l2,2 l4,-4" stroke="#3f9a6a" stroke-width="1.6" fill="none"/>'
                             '<path d="M -58,214 L -48,214 M -58,223 L -48,223 M -58,232 L -50,232" stroke="#9aa0aa" stroke-width="1.2"/>')
    h.append('<section><h2>พัฒนาการของตะวัน<span>ใช้ตัวเดิม เปลี่ยนแค่สีหน้า ผม และรายละเอียด</span></h2><div class="grid3">'
             + bust(t, 'เดือนแรก · สดใส มีความหวัง ผมเรียบ')
             + bust(ch, 'ช่วงวุ่นวาย · ใต้ตาคล้ำ ผมยุ่ง เสื้อเปื้อนฝุ่นไม้', DUST)
             + bust(pro, 'หนึ่งปีผ่านไป · สุขุม มั่นใจ ถือเช็กลิสต์')
             + '</div></section>')
    # Expressions
    h.append('<section><h2>Expression Sheet · ตะวัน<span>9 สีหน้า · เอียงหัวเล็กน้อยตามอารมณ์</span></h2><div class="grid3">'
             + ''.join(expr_cell(l, r, e) for l, _, r, e in EXPR) + '</div></section>')
    # Other mains
    for key, name, sub, hcm, f, notes, cols in MAINS:
        c = f()
        h.append(f'<section><h2>{name}<span>{sub}</span></h2><div class="row"><figure>{turnaround(c, hcm, name)}</figure><div class="side">'
                 f'<figure>{face_close(c, label=name)}<figcaption>หน้าตรงระยะใกล้</figcaption></figure>'
                 '<ul>' + ''.join(f'<li>{n}</li>' for n in notes) + '</ul>' + chips(cols) + '</div></div></section>')
    # Supporting
    h.append('<section><h2>ตัวละครประกอบ<span>หน้า รูปร่าง อายุ ไม่ซ้ำกัน · Phase 01 ทำเฉพาะมุมหน้าตรง</span></h2>'
             f'<div class="scroll"><figure>{supporting()}</figure></div><ul>'
             + ''.join(f'<li><b>{n}</b> ({a}, {hc} ซม.): {note}</li>' for n, a, hc, f, note in sup.SUP)
             + '<li><b>แมวส้มอ้วน</b>: ใช้แบบเดียวกับ characters/cat.html (หูพับ ตาปรือ ปาก ω) ไม่วาดใหม่</li></ul></section>')
    # Lineup
    h.append('<section><h2>เทียบสัดส่วนกับสถาปัตยกรรม<span>ประตูมาตรฐาน 80×200 ซม. · ใช้เช็กขนาดคนในทุกฉาก</span></h2>'
             f'<div class="scroll"><figure>{lineup()}</figure></div></section>')
    h.append('<section class="notes"><h3>ขอให้ตรวจ</h3><ul>'
             '<li>ระบุ Skill cartoon-2d-story มา แต่ใน session นี้ไม่มี skill นี้ จึงใช้ริกและไฟล์อ้างอิงของ Odd Hours ในโปรเจกต์แทน</li>'
             '<li>ชื่อ "ตะวัน" ในเรื่องนี้เป็นผู้ชาย คนละคนกับตะวัน (แฟนเจม) ในตอนเดิม แยกไฟล์ไว้ที่ projects/contractor-survival/</li>'
             '<li>ช่างหนุ่มยังไม่มีชื่อ ถ้าอยากให้มีชื่อเล่นบอกได้เลย</li>'
             '<li>ช็อต 23 ใช้อายุ 45/52/58 จึงให้ช่างไฟ 45 และช่างสี 52 ยืนข้างช่างสมชาย 58</li>'
             '<li>มุม 3/4 และด้านข้างทำครบเฉพาะตัวหลัก 5 ตัว ตัวประกอบจะเพิ่มมุมในเฟสฉากเท่าที่ช็อตต้องใช้</li></ul></section>')
    h.append('</div></body></html>')
    open('character_sheet.html', 'w').write(''.join(h))

if __name__ == '__main__':
    build()
