# Builds characters.html: Phase 01 character sheets for "The Cold Palace Makeover".
# python3 build.py
import heads, body, body2, cat
from body import shadow
from parts import EXPR, G

BG = '#1b1f2b'; FLOOR = '#161a24'

def svg(vb, inner, label, floor=None):
    x, y, w, h = vb
    fl = f'<rect x="{x}" y="{floor}" width="{w}" height="{y+h-floor}" fill="{FLOOR}"/>' if floor is not None else ''
    return f'<svg viewBox="{x} {y} {w} {h}" role="img" aria-label="{label}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BG}"/>{fl}{inner}</svg>'

def fig(s, cap, cls=''):
    return f'<figure class="{cls}">{s}<figcaption>{cap}</figcaption></figure>'

FEET = {'lin': 452, 'emp': 504, 'eun': 476, 'tao': 428}
EXO = {
    'emp': {'neutral': dict(br=(1.6, 0, 1.6, 0), mo='flat')},
    'eun': {'neutral': dict(br=(0, 1, 0, 1), mo='flat', eye=dict(o=1, lid=0.18))},
}

def person(ch, view='F', look='A', expr='neutral', tilt=0, exo=None):
    t = f'rotate({tilt} 0 46)'
    if ch == 'lin':
        back, fh = heads.head('lin', view, expr, look, exo=exo)
        b = body.lin_side(look) if view == 'S' else body.lin_front(look, view)
        return G(back, t) + b + G(fh, t)
    o = dict(EXO.get(ch, {}).get(expr) or {}); o.update(exo or {})
    back, fh = heads.head(ch, view, expr, exo=o)
    back, fh = G(back, t), G(fh, t)
    b = body2.SIDE[ch]() if view == 'S' else body2.FRONT[ch](view)
    if ch in ('emp', 'eun'):
        b = f'<g transform="translate(0,-5)">{b}</g>'
    return back + b + fh

def turnaround(ch, look='A'):
    ft = FEET[ch]
    inner = shadow(0, ft + 2, 62, 8) + person(ch, 'F', look)
    return fig(svg((-105, -112, 210, 640), inner, 'เต็มตัว หน้าตรง', floor=ft - 6), 'เต็มตัว หน้าตรง')

POSES = {
    'lin': [('idea', 'คิดไอเดียออก เอียงหัว', -7, 'B'), ('deadpan', 'หน้าตายตอนปล่อยมุก', 0, 'A'), ('proud', 'ภูมิใจ เชิดหน้านิด ๆ', 5, 'C'), ('tired', 'เหนื่อย คอตก', 9, 'B')],
    'emp': [('neutral', 'สุขุม จริงจัง', 0, None), ('confused', 'สงสัย เอียงหัว', -6, None), ('deadpan', 'อึ้ง พูดไม่ออก', 3, None)],
    'eun': [('neutral', 'เคร่งขรึม', 0, None), ('happy', 'กลั้นหัวเราะ', 6, None), ('deadpan', 'ยืนอึ้ง', -3, None)],
    'tao': [('confused', 'ไม่เข้าใจ เอียงหัว', -8, None), ('shock', 'ตกใจ', 0, None), ('idea', 'ตื่นเต้นอยากช่วย', 6, None)],
}

def poses(ch, exmap):
    ft = FEET[ch]; out = ''
    for e, lab, tilt, lk in POSES[ch]:
        inner = shadow(0, ft + 2, 62, 8) + person(ch, 'F', lk or 'A', e, tilt, exmap.get(e))
        out += fig(svg((-105, -112, 210, 640), inner, lab, floor=ft - 6), lab)
    return out

def face_close(ch, look='A', expr='neutral'):
    back, fh = heads.head(ch, 'F', expr, look, exo=EXO.get(ch, {}).get(expr))
    if ch == 'lin':
        b = body.lin_front(look, 'F')
    else:
        b = body2.FRONT[ch]('F')
        if ch in ('emp', 'eun'):
            b = f'<g transform="translate(0,-5)">{b}</g>'
    top = -104 if ch in ('emp', 'eun', 'lin') else -86
    return svg((-78, top, 156, 70 - top), back + b + fh, 'ใบหน้าระยะใกล้')

def expr_tile(ch, e, label, exo=None, look='A'):
    o = dict(EXO.get(ch, {}).get(e) or {}); o.update(exo or {})
    back, fh = heads.head(ch, 'F', e, look, exo=o)
    if ch == 'lin':
        b = body.lin_front(look, 'F')
    else:
        b = body2.FRONT[ch]('F')
        if ch in ('emp', 'eun'):
            b = f'<g transform="translate(0,-5)">{b}</g>'
    return fig(svg((-56, -60, 112, 112), back + b + fh, label), label, 'ex')

def chips(items):
    return '<div class="chips">' + ''.join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in items) + '</div>'

# ------------------------------------------------------------------ line-up at true relative scale
def lineup():
    inner = ''
    xs = {'emp': -330, 'eun': -180, 'lin': -20, 'tao': 130}
    for ch in ('emp', 'eun', 'lin', 'tao'):
        dy = 520 - FEET[ch]
        inner += f'<g transform="translate({xs[ch]},{dy})">{shadow(0, FEET[ch]+2, 64, 8)}{person(ch, "F")}</g>'
    # cat sitting at Lin Yue's feet, real size: sits well under knee height
    inner += f'<g transform="translate(250,{522-170*0.42}) scale(0.42)">{shadow(0,168,96,12)}{cat.sit_front("smug")}</g>'
    # height guides every head unit
    rules = ''.join(f'<line x1="-420" x2="330" y1="{520-i*84}" y2="{520-i*84}" stroke="#262b3a" stroke-width="1"/>' for i in range(0, 8))
    labels = ''.join(f'<text x="-414" y="{516-i*84}" class="rl">{i}</text>' for i in range(1, 8))
    return svg((-420, -90, 750, 640), rules + labels + inner, 'ตัวละครทั้งหมดยืนเรียงกันในสัดส่วนจริง', floor=516)

# ------------------------------------------------------------------ cat panels
def cat_panels():
    out = ''
    out += fig(svg((-200, -200, 400, 400), f'<g transform="translate(0,-45) scale(1.15)">{shadow(0,168,100,12)}{cat.sit_front("smug")}</g>', 'นั่งหน้าตรง', floor=150),
               '<b>นั่งหน้าตรง</b>สีหน้าประจำตัว: ตาปรือ เหล่มองข้าง ยิ้มมุมปากข้างเดียว')
    out += fig(svg((-200, -200, 400, 400), f'<g transform="translate(0,-45) scale(1.15)">{shadow(0,168,100,12)}<g transform="translate(0,0)">{cat.sit_front("sleepy")}</g></g>', 'นั่งง่วง', floor=150),
               '<b>นั่งง่วง</b>ตาปรือ จะหลับแล้ว')
    out += fig(svg((-200, -200, 400, 400), f'<g transform="translate(0,-45) scale(1.15)">{shadow(0,168,100,12)}{cat.sit_front("wide")}</g>', 'นั่งตกใจ', floor=150),
               '<b>นั่งตกใจ</b>ตาโต ปากอ้า')
    tiles = ''
    for k, lab in (('smug', 'กวน'), ('sleepy', 'ง่วง'), ('annoyed', 'รำคาญ'), ('wide', 'ตกใจ'), ('happy', 'พอใจ'), ('closed', 'หาว')):
        hd = cat.head(k, mood='back' if k == 'annoyed' else 'up')
        tiles += fig(svg((-82, -92, 164, 150), hd, lab), lab, 'ex')
    return out, tiles

# ------------------------------------------------------------------ page
LIN_EX = [('neutral', 'ปกติ'), ('shock', 'ตกใจ'), ('confused', 'งง'), ('sad', 'เศร้าเล็กน้อย'), ('idea', 'คิดไอเดียออก'),
          ('confident', 'มั่นใจ'), ('tired', 'เหนื่อย'), ('happy', 'ดีใจ'), ('proud', 'ภูมิใจ'), ('deadpan', 'หน้าตายตอนปล่อยมุก')]

def section(ch, title, sub, traits, colors, exprs, extra=''):
    h = f'<section id="{ch}"><header><h2>{title}<span>{sub}</span></h2><p>{traits}</p></header>'
    h += '<div class="top">'
    h += turnaround(ch)
    h += fig(face_close(ch), 'ใบหน้าระยะใกล้ · แสงกลางจากซ้าย', 'face')
    h += '</div>'
    h += extra
    h += f'<h3>สีหน้ากับท่าทางเต็มตัว</h3><div class="poses">{poses(ch, {e: o for e, l, o in exprs if o})}</div>'
    h += '<h3>สีหน้า</h3><div class="exgrid">' + ''.join(expr_tile(ch, e, l, o) for e, l, o in exprs) + '</div>'
    h += chips(colors) + '</section>'
    return h

def page():
    lin_looks = ''.join(fig(svg((-105, -112, 210, 640), shadow(0, 454, 62, 8) + person('lin', 'F', lk), f'ลุค {lk}', floor=446), cap)
                        for lk, cap in (('A', '<b>ลุค A</b>ชุดสนมสีฟ้าเทาอ่อน ปิ่นเงินพู่ฟ้า · ฉากเปิดเรื่อง'),
                                        ('B', '<b>ลุค B</b>ชุดทำงานสีครีมหม่น รวบผมขึ้น พับแขนเสื้อ ผ้ากันเปื้อน เชือกวัดที่เอว · ฉากรีโนเวท'),
                                        ('C', '<b>ลุค C</b>ชุดเขียวหยกอ่อน เสื้อคลุมโปร่ง ผ้าคล้องแขน หวีหยกกับไข่มุก · ตำหนักโฉมใหม่')))
    lin_extra = f'<h3>ชุด 3 แบบ</h3><div class="looks">{lin_looks}</div>'
    lin = section('lin', 'หลินเยว่', 'นางเอก · ราว 24 ปี',
                  'หน้าหวาน ตากลมโตขนตางอน มีประกายในตา ผมดำยาวมีปอยหลุดข้างหน้า มุมปากพร้อมจะยิ้มกวน ๆ เสมอ · ท่าทางสบาย ๆ ไม่เกร็งแบบสนมคนอื่น',
                  [('#f9dcc4', 'ผิว'), ('#ebb898', 'ผิวเงา'), ('#16121b', 'ผม'), ('#5b3324', 'ตา'), ('#c06a72', 'ปาก'),
                   ('#bccad8', 'ลุค A'), ('#e2d7c2', 'ลุค B'), ('#a9cfba', 'ลุค C')],
                  [(e, l, None) for e, l in LIN_EX], lin_extra)
    emp = section('emp', 'ฮ่องเต้', 'ราว 30 ปี',
                  'หน้าคม กรามชัด ตาเรียวหางตาเชิด คิ้วหนาตรง ยืนเอามือไพล่หลัง · ชุดมังกรสีเหลืองจักรพรรดิ วงกลมมังกรที่อกและไหล่ เข็มขัดหยก ชายเสื้อลายคลื่นน้ำ หมวกปีกสองข้างสีดำขอบทอง',
                  [('#f0cdaa', 'ผิว'), ('#121016', 'ผม'), ('#d7a84a', 'ชุดมังกร'), ('#b3862f', 'ชุดเงา'), ('#7b2c28', 'เข็มขัด'), ('#cfe6d6', 'หยก'), ('#3f6688', 'ลายคลื่น')],
                  [('neutral', 'สุขุม จริงจัง', None), ('shock', 'ตกใจ', dict(mo='open')), ('confused', 'สับสน', None),
                   ('deadpan', 'อึ้ง พูดไม่ออก', dict(eye=dict(o=1.15, ir=0.7), br=(-3, -2, -3, -2), mo='gasp', sweat=True))])
    eun = section('eun', 'ขันที', 'ราว 40 ปี',
                  'หน้ากลม แก้มย้อยนิด ๆ ตาเล็กหางตาตก คิ้วบางโค้งสูง พูดจาเป็นทางการ · ชุดสีม่วงพลัม แผ่นปักรูปนกกระเรียนที่อก หมวกดำแถบม่วง ถือแส้ปัดขนม้าพาดแขน',
                  [('#f2d6bd', 'ผิว'), ('#5d4262', 'ชุด'), ('#45304a', 'ชุดเงา'), ('#e7d8b0', 'แผ่นปัก'), ('#1c1a22', 'หมวก'), ('#f4f1ea', 'แส้')],
                  [('neutral', 'เคร่งขรึม', None), ('shock', 'ประหลาดใจ', dict(mo='o')),
                   ('happy', 'กลั้นหัวเราะ', dict(mo='line', blush=0.9, sweat=True)),
                   ('deadpan', 'ยืนอึ้ง', dict(eye=dict(o=1.2, ir=0.72), br=(-4, -3, -4, -3), mo='gasp'))])
    tao = section('tao', 'เสี่ยวเถา', 'สาวใช้ · ราว 20 ปี',
                  'หน้ากลมน่ารัก หน้าม้าตรง มวยผมสองข้างผูกโบสีพีช ตาโตเป็นมิตร ตัวเล็กกว่าหลินเยว่ · เสื้อสั้นสีพีช กระโปรงเขียวเซจ ผ้ากันเปื้อนปักหัวใจ',
                  [('#fbdcc2', 'ผิว'), ('#2a1c1d', 'ผม'), ('#f3bfb2', 'เสื้อ'), ('#b8c4a8', 'กระโปรง'), ('#fbf3e6', 'ผ้ากันเปื้อน'), ('#f2a7a0', 'โบ')],
                  [('neutral', 'ยิ้มเป็นมิตร', dict(mo='lipsmile')), ('confused', 'ไม่เข้าใจ', None), ('shock', 'ตกใจ', None),
                   ('idea', 'ตื่นเต้นอยากช่วย', None)])
    cp, ct = cat_panels()
    catsec = (f'<section id="cat"><header><h2>แมวส้ม<span>ไม่มีบทพูด · เล่นมุกด้วยท่าทาง</span></h2>'
              f'<p>ตัวอวบ ขนฟูที่แก้มและอก หูตั้ง ลายส้มเข้มที่หน้าผาก 3 ขีด สร้อยเชือกแดงห้อยกระดิ่งทองเหลือง · ชอบนอนตามมุมบ้าน หน้ากวนตลอดเวลา · '
              f'สร้างจากรูปทรงแมวของช่องเพื่อให้ลายเส้นต่อเนื่อง</p></header>'
              f'<div class="cat3">{cp}</div><h3>สีหน้า</h3><div class="exgrid cat">{ct}</div>'
              + chips([('#e79a4a', 'ขน'), ('#f4b46a', 'ขนด้านแสง'), ('#c27434', 'ขนด้านเงา'), ('#f7e3c4', 'ครีม'), ('#dba23c', 'ตา'), ('#b8403a', 'สร้อยแดง')]) + '</section>')

    css = open('sheet.css').read()
    return f'''<title>Cold Palace Characters</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&display=swap">
<style>{css}</style>
<div class="wrap">
<header class="mast">
  <h1>ทะลุมิติมาอยู่ตำหนักเย็น<span>Phase 01 · Character Design · รอตรวจ</span></h1>
  <p>ตัวละครหลัก 5 ตัว ลายเส้นการ์ตูนตัดชิ้นของ Odd Hours ไม่มีเส้นขอบ ลงเงาเป็นบล็อกสี แสงกลางจากซ้าย ยืนบนพื้นเดียวกันในสัดส่วนจริง เส้นพื้นหลังคือระยะทีละหนึ่งหัว</p>
  <nav><a href="#lin">หลินเยว่</a><a href="#emp">ฮ่องเต้</a><a href="#eun">ขันที</a><a href="#tao">เสี่ยวเถา</a><a href="#cat">แมวส้ม</a></nav>
</header>
<figure class="lineup">{lineup()}<figcaption>ฮ่องเต้สูงสุด · ขันที · หลินเยว่ · เสี่ยวเถาเตี้ยสุด · แมวนั่งสูงไม่ถึงเข่า</figcaption></figure>
{lin}{emp}{eun}{tao}{catsec}
</div>'''

if __name__ == '__main__':
    open('characters.html', 'w').write(page())
    print('ok')
