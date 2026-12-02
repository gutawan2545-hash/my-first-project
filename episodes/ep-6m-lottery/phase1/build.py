"""python3 build.py -> character-sheet.html (Phase 01 of ภารกิจตามหาเจ้าของเงิน 6 ล้าน)"""
import os
from rig import FRONT, BODY_Q, HEAD_Q, f, ground
from body import body_front, body_side
from chars import MAIN, SUPPORT, James, PaJim, Win, Yai

HERE = os.path.dirname(os.path.abspath(__file__))
BG = '#1b1f2b'


def bparams(c):
    b = dict(c.b, sk=c.sk)
    if hasattr(c, 'pattern'):
        b['pattern'] = c.pattern
    if isinstance(c, PaJim):
        b['side_over'] = c.side_apron
    if isinstance(c, Win):
        b['side_over'] = c.side_vest
    return b


def pre(c, m, b):
    if isinstance(c, James):
        return c.chest_mark(m, b)
    if isinstance(c, PaJim):
        return c.apron(m, b)
    if isinstance(c, Win):
        return c.vest(m, b)
    return ''


def headwrap(c, svg):
    if isinstance(c, Yai):  # a slight stoop
        return f'<g transform="translate(-2,3) rotate(-4 0 40)">{svg}</g>'
    return svg


def figure(c, view, expr=None):
    b = bparams(c)
    if view == 'side':
        return body_side(b, head=headwrap(c, c.side_head()))
    m = FRONT if view == 'front' else BODY_Q
    hm = FRONT if view == 'front' else HEAD_Q
    head = c.head(hm, expr)
    if view == 'q':
        head = f'<g transform="translate({f(BODY_Q.cx - HEAD_Q.cx - 1)},0)">{head}</g>'
    out = body_front(m, b, head=headwrap(c, head), pre_head=pre(c, m, b))
    if hasattr(c, 'props'):
        out += c.props(m, b)
    return out


def svg(vb, inner, label, floor=None, cls=''):
    x, y, w, h = vb
    fl = f'<rect x="{f(x)}" y="{f(floor)}" width="{f(w)}" height="{f(y + h - floor)}" fill="#161a24"/>' if floor is not None else ''
    return (f'<svg viewBox="{f(x)} {f(y)} {f(w)} {f(h)}" role="img" aria-label="{label}" class="{cls}">'
            f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{BG}"/>{fl}{inner}</svg>')


def views(c):
    gy = c.b['ankle'] + 33
    vb = (-92, -88, 184, 612)
    out = []
    for v, cap in (('front', 'หน้าตรง'), ('q', 'มุม 3/4'), ('side', 'ด้านข้าง 90°')):
        inner = ground(gy, 64) + figure(c, v)
        out.append(f'<figure>{svg(vb, inner, c.name + " " + cap, floor=gy - 6)}<figcaption>{cap}</figcaption></figure>')
    return ''.join(out)


def closeup(c):
    return svg((-66, -84, 132, 138), figure(c, 'front'), c.name + ' ใบหน้าระยะใกล้', cls='face')


def side_closeup(c):
    return svg((-60, -84, 120, 138), figure(c, 'side'), c.name + ' ใบหน้าด้านข้าง', cls='face')


def q_closeup(c):
    return svg((-66, -84, 132, 138), figure(c, 'q'), c.name + ' ใบหน้ามุม 3/4', cls='face')


def expressions(c):
    cells = []
    for name, e in c.exprs:
        cells.append(f'<figure class="ex">{svg((-58, -80, 116, 124), figure(c, "front", e), c.name + " " + name)}<figcaption>{name}</figcaption></figure>')
    return ''.join(cells)


def lineup():
    cast = MAIN
    gap = 165
    W = gap * len(cast)
    x0 = -W / 2 + gap / 2
    gy = 500
    unit = 101
    inner = ''
    for k in range(1, 6):
        y = gy - k * unit
        inner += f'<line x1="{f(-W/2)}" y1="{f(y)}" x2="{f(W/2)}" y2="{f(y)}" stroke="#2a3042" stroke-width="1" stroke-dasharray="3 5"/>'
        inner += f'<text x="{f(-W/2 + 6)}" y="{f(y - 4)}" fill="#5c6178" font-size="11" font-family="Inter, sans-serif">{k} หัว</text>'
    for i, c in enumerate(cast):
        x = x0 + i * gap
        dy = gy - (c.b['ankle'] + 33)
        inner += f'<g transform="translate({f(x)},{f(dy)})">{ground(c.b["ankle"] + 33, 58)}{figure(c, "front")}</g>'
        inner += f'<text x="{f(x)}" y="{gy + 30}" fill="#d4d6e0" font-size="15" text-anchor="middle" font-family="IBM Plex Sans Thai, sans-serif">{c.name}</text>'
    return svg((-W / 2, -110, W, 660), inner, 'ตัวละครหลักเทียบความสูง', floor=gy - 6, cls='wide')


def support_row():
    cells = []
    for c in SUPPORT:
        gy = c.b['ankle'] + 33
        inner = ground(gy, 58) + figure(c, 'front')
        cells.append(f'<figure class="sup">{svg((-80, -96, 160, 616), inner, c.name, floor=gy - 6)}'
                     f'{svg((-62, -84, 124, 128), figure(c, "front"), c.name + " ใบหน้า", cls="face")}'
                     f'<figcaption><b>{c.name}</b><br>{c.tag}</figcaption></figure>')
    return ''.join(cells)


INFO = {
    'james': ('เจมส์ · พระเอก · 28 ปี',
              'คนธรรมดาที่ใจดีเกินไปนิด หน้าตาย กวนเบา ๆ ยิ่งเรื่องวุ่นยิ่งหมดแรง หน้า ผม แว่น และหูฟังไฟม่วงคงเดิมตามแผ่นที่ผ่านแล้ว',
              ['ชุดตอนนี้: เสื้อยืดกรมลายจอยเกมพิกเซล กางเกงเทา สนีกเกอร์ขาว',
               'ถือถุงกับข้าวจากตลาด มีผักบุ้งกับส้มโผล่ออกมา', 'สูงราว 5.6 หัว ผอม'],
              [('#fbe7d8', 'ผิว'), ('#16151c', 'ผม'), ('#2b3768', 'เสื้อ'), ('#626673', 'กางเกง'), ('#b18cff', 'ไฟหูฟัง')]),
    'pajim': ('ป้าจิ๋ม · แม่ค้าขายปลา · 50 ปี',
              'เสียงดัง มั่นใจเต็มร้อย พูดเรื่องไม่มีเหตุผลด้วยหน้าตาจริงจังที่สุด ยืนเท้าสะเอวเป็นท่าประจำ',
              ['ผมดัดหยิกสั้น คาดผ้าสีแดง ต่างหูห่วงทอง', 'เสื้อลายดอกสีชมพูกุหลาบ ผ้ากันเปื้อนยางสีเขียวหัวเป็ด',
               'รองเท้าบูทยางสีขาวแบบคนขายปลาจริง', 'ตัวอวบ เตี้ยกว่าเจมส์ราวครึ่งหัว'],
              [('#eab98d', 'ผิว'), ('#2a1f24', 'ผม'), ('#d8697e', 'เสื้อ'), ('#2f5d6b', 'ผ้ากันเปื้อน'), ('#c8394a', 'ผ้าคาดผม')]),
    'win': ('พี่วิน · วินมอเตอร์ไซค์ · 35 ปี',
            'พูดเร็ว จริงจังเกินเหตุ เชื่อความฝันและลางสังหรณ์ คิ้วหนาขมวดเป็นปกติ',
            ['เสื้อกั๊กวินสีส้ม ป้ายเบอร์ 17 แถบสะท้อนแสง', 'เสื้อแขนยาวกันแดดสีเทาเข้ม ยีนส์ สนีกเกอร์',
             'หมวกแก๊ปกลับหลัง หนวดบาง ผิวคล้ำแดด', 'ถือหมวกกันน็อกครึ่งใบ'],
            [('#cf9163', 'ผิว'), ('#2c3140', 'หมวก'), ('#e8672a', 'เสื้อกั๊ก'), ('#464c5c', 'เสื้อใน'), ('#435273', 'ยีนส์')]),
    'somchai': ('ลุงสมชาย · ข้างบ้าน · 60 ปี',
                'เนียน ๆ ยิ้มไว้ก่อน พยายามโยงทุกอย่างให้เป็นของตัวเอง พอโดนถามเลขจะเลิ่กลั่กทันที',
                ['หัวล้านกลางหัว ผมข้างสีเทา หนวดเทาหนา', 'เสื้อโปโลสีเขียวมิ้นต์ กางเกงขาสั้นสีกากี รองเท้าแตะ',
                 'ถือหนังสือพิมพ์พับครึ่ง', 'พุงนิด ๆ ไหล่ตก'],
                [('#e4b38b', 'ผิว'), ('#bdb8c2', 'ผมเทา'), ('#9cc7b4', 'โปโล'), ('#b49a73', 'กางเกง')]),
    'yai': ('คุณยาย · เจ้าของลอตเตอรี่ตัวจริง · 70 ปี',
            'ใจดี สุภาพ อบอุ่น ยิ้มตาหยีเป็นปกติ หลังค่อมนิด ๆ',
            ['ผมเทาเกล้ามวย ปักปิ่นหยก ต่างหูทองเม็ดเล็ก', 'เสื้อคอกระเช้าสีม่วงอ่อนลายดอกเล็ก ขอบลูกไม้',
             'ผ้าถุงสีม่วงเข้มลายเชิง รองเท้าแตะหนัง', 'ถือมือถือ (ใช้ตอนโชว์รูปลอตเตอรี่) และกระเป๋าผ้า'],
            [('#f1cfb4', 'ผิว'), ('#bdb9c6', 'ผมเทา'), ('#d9cfe6', 'เสื้อ'), ('#4d3f63', 'ผ้าถุง')]),
}


def section(c):
    title, desc, bullets, chips = INFO[c.key]
    chips_h = ''.join(f'<span><i style="background:{col}"></i>{n}</span>' for col, n in chips)
    bl = ''.join(f'<li>{x}</li>' for x in bullets)
    return f'''
<section class="char" id="{c.key}">
  <header><h2>{title}</h2><p>{desc}</p></header>
  <div class="sheet">
    <div class="views">{views(c)}</div>
    <div class="side">
      <div class="faces">
        <figure>{closeup(c)}<figcaption>ใบหน้าหน้าตรง</figcaption></figure>
        <figure>{q_closeup(c)}<figcaption>ใบหน้า 3/4</figcaption></figure>
        <figure>{side_closeup(c)}<figcaption>ใบหน้าด้านข้าง</figcaption></figure>
      </div>
      <ul>{bl}</ul>
      <div class="chips">{chips_h}</div>
    </div>
  </div>
  <h3>ตารางสีหน้า</h3>
  <div class="exs">{expressions(c)}</div>
</section>'''


CSS = '''
/* VOICE work: a production model sheet for the owner to approve
   IDEA studio character model sheets pinned on a dark board, matching the existing Odd Hours sheets
   PICTURE the cast lined up to scale against head-height guides
   COLOUR stage #0d0f14, panels #1b1f2b, ink #d4d6e0, lavender #c9a8ff for the channel accent
   TYPE IBM Plex Sans Thai throughout
   LAYOUT lineup full width, then one band per character: three body views left, faces and notes right; stacks on phones */
:root{--stage:#0d0f14;--panel:#1b1f2b;--ink:#d4d6e0;--muted:#8a8ea4;--line:#2a2e3a;--accent:#c9a8ff;color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{background:var(--stage);color:var(--ink)}
body{font:15px/1.6 "IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif;margin:0;padding-block:28px 48px;padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px));overflow-x:clip}
.wrap{max-width:1240px;margin:0 auto;display:grid;gap:40px}
h1{font-size:clamp(26px,3.4vw,38px);line-height:1.15;margin:0;font-weight:600;letter-spacing:-.01em}
.lead{color:var(--muted);margin:6px 0 0;max-width:70ch}
h2{font-size:22px;margin:0;font-weight:600}
h3{font-size:16px;margin:22px 0 10px;font-weight:500;color:var(--accent)}
header p{margin:4px 0 0;color:var(--muted);max-width:75ch}
svg{display:block;width:100%;height:auto;border-radius:6px;box-shadow:0 0 0 1px var(--line)}
figure{margin:0;display:grid;gap:6px}
figcaption{font-size:13px;color:var(--muted)}
.char{border-top:1px solid var(--line);padding-top:28px}
.sheet{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:20px;margin-top:16px}
.views{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;align-items:start}
.side{display:grid;gap:14px;align-content:start}
.faces{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.faces figure:first-child{grid-column:1/-1}
.side ul{margin:0;padding-left:18px;display:grid;gap:4px}
.exs{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:10px}
.ex figcaption{text-align:center}
.chips{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13px;color:var(--muted)}
.chips span{display:inline-flex;align-items:center;gap:6px}
.chips i{width:14px;height:14px;border-radius:3px;display:inline-block;box-shadow:0 0 0 1px var(--line)}
.sups{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px;margin-top:16px}
.sup figcaption{line-height:1.45}
.sup figcaption b{color:var(--ink);font-weight:500}
.check{background:var(--panel);border-radius:8px;padding:18px 20px;box-shadow:0 0 0 1px var(--line)}
.check ol{margin:8px 0 0;padding-left:20px;display:grid;gap:6px}
@media(max-width:860px){.sheet{grid-template-columns:1fr}}
@media(max-width:520px){.views{gap:6px}.faces{grid-template-columns:repeat(2,minmax(0,1fr))}.faces figure:first-child{grid-column:1/-1}}
'''


def page():
    secs = ''.join(section(c) for c in MAIN)
    return f'''<title>หกล้าน ตัวละคร</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&family=Inter:wght@800&display=swap">
<style>{CSS}</style>
<div class="wrap">
  <section>
    <h1>ภารกิจตามหาเจ้าของเงิน 6 ล้าน · ตัวละคร</h1>
    <p class="lead">Phase 01 ส่งตรวจ: ตัวหลัก 5 ตัว (เต็มตัว 3 มุม ใบหน้า 3 มุม ตารางสีหน้า) และชาวตลาด 6 คน ลายเส้น Odd Hours แบบชิ้นส่วนกราฟิก ไม่มีเส้นขอบ เงาบล็อก 2–3 ระดับ แสงกลางจากซ้าย</p>
  </section>
  <section><h3>เทียบความสูง (เส้นประทุก 1 หัว)</h3>{lineup()}</section>
  {secs}
  <section class="char">
    <header><h2>ชาวตลาด</h2><p>คนละหน้า คนละทรงผม คนละรูปร่าง ใช้เป็นผู้มาอ้างสิทธิ์ แม่ค้า และพยานในฉากฝูงชน</p></header>
    <div class="sups">{support_row()}</div>
  </section>
  <section class="check">
    <h2>ขอให้ตรวจ</h2>
    <ol>
      <li>หน้าตาและสัดส่วนของตัวหลักทั้ง 5 ตัว ถ้าตัวไหนต้องแก้ บอกเป็นจุด ๆ ได้เลย เช่น ผม ชุด หรือสีหน้า</li>
      <li>เจมส์ยังใส่แว่นและหูฟังตามแผ่นเดิม ถ้าตอนนี้อยากให้ถอดหูฟังตอนเดินตลาด บอกได้</li>
      <li>ชาวตลาด 6 คนพอสำหรับช็อตฝูงชนไหม จะทำเพิ่มโดยสลับทรงผม เสื้อ และรูปร่างจากชุดนี้</li>
    </ol>
  </section>
</div>
'''


if __name__ == '__main__':
    html = page()
    path = os.path.join(HERE, 'character-sheet.html')
    open(path, 'w').write(html)
    print(path, len(html) // 1024, 'KB')
