"""แผ่นตัวละครชุดใหม่ (Final Revision): A หน้าใกล้ทุกคน · B เต็มตัวทีละคน · C ภาพรวมครอบครัว 16:9 · E รายละเอียดลายถักเสื้อ
รัน: python3 sheet_v2.py -> family_v2.html"""
import re, os, sys
import family_v2 as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'pipeline'))
import cinelight as CL
LIGHT = CL.Light(dir=(-.6, -.7))   # แสงขอบส้มทองตามระบบแสงของช่อง เหมือนในคลิปงานแต่ง

def uniq(svg, suf):
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}{suf}"', svg)
    return re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{suf})' if not m.group(1).startswith(('knitV', 'ribs', 'fi', 'cable', 'clRim', 'rx2')) else m.group(0), svg)

def assemble(c):
    head, back = c['head'], c['back']
    k = (c.get('kidhead') or 1) * c.get('headk', 1)
    if k != 1:
        head = f'<g transform="translate(0,46) scale({k}) translate(0,-46)">{head}</g>'
        back = f'<g transform="translate(0,46) scale({k}) translate(0,-46)">{back}</g>' if back else ''
    return f'<g filter="url(#clRim_sheet)">{back}{c["body"]}{head}</g>'

CH = [f() for f in F.FAMILY]
BYKEY = {c['key']: c for c in CH}
LF = {'f': 470, 'm': 488}
BG, FLOOR = '#1b1f2b', '#161a24'
DEFS = CL.defs({'sheet': LIGHT}) + f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{F.KNIT_DEFS}</defs></svg>'

def face_panel(c, suf, big=False):
    vb = '-62 -88 124 150' if not c.get('kidhead') else '-66 -98 132 160'
    hk = 1 / c.get('headk', 1)   # หัวขนาดเท่าเดิมในกรอบหน้า
    return (f'<svg viewBox="{vb}" role="img" aria-label="หน้า{c["zh"]}"><rect x="-70" y="-110" width="140" height="190" fill="{BG}"/>'
            f'<g transform="translate(0,46) scale({hk:.3f}) translate(0,-46)">{uniq(assemble(c), suf)}</g></svg>')

def full_panel(c, suf):
    s = 1.42 * c['scale']; lf = c.get('lf', LF[c['kind']])
    return (f'<svg viewBox="0 0 360 820" role="img" aria-label="{c["zh"]} เต็มตัว"><rect width="360" height="820" fill="{BG}"/><rect y="745" width="360" height="75" fill="{FLOOR}"/>'
            f'<ellipse cx="180" cy="747" rx="{80 * c["scale"]:.0f}" ry="9" fill="#0e1118"/><g transform="translate(180,{745 - lf * s:.1f}) scale({s:.3f})">{uniq(assemble(c), suf)}</g></svg>')

def lineup():
    S, FEET = 1.4, 830
    xs = {'dad': 200, 'mom': 450, 'yuchen': 720, 'ruoxi': 990, 'xiaoyu': 1240}
    g = ''
    for c in CH:
        s = S * c['scale']; lf = c.get('lf', LF[c['kind']])
        g += f'<g transform="translate({xs[c["key"]]},{FEET - lf * s:.1f}) scale({s:.3f})">{uniq(assemble(c), "_L")}</g>'
        g += f'<text x="{xs[c["key"]]}" y="868" text-anchor="middle" class="lbl">{c["zh"]} · {c["th"]}</text>'
    g += f'<g transform="translate(1440,{FEET - 125 * .62:.0f}) scale(.62)">{F.delta_sit()}</g><text x="1440" y="868" text-anchor="middle" class="lbl">德尔塔 · เดลต้า</text>'
    guides = ''.join(f'<path d="M 40,{FEET - h} L 1560,{FEET - h}" stroke="#262c3a" stroke-dasharray="4 6"/>' for h in (170, 340, 510, 680))
    return (f'<svg viewBox="0 0 1600 900" role="img" aria-label="ภาพรวมครอบครัวเทียบความสูง"><rect width="1600" height="900" fill="{BG}"/><rect y="{FEET}" width="1600" height="70" fill="{FLOOR}"/>'
            f'{guides}{g}</svg>')

def costume(c, suf, y0, h):
    s = 1.42 * c['scale']; lf = c.get('lf', LF[c['kind']])
    return (f'<svg viewBox="80 {y0} 200 {h}" role="img" aria-label="ลายเสื้อ {c["zh"]}"><rect x="0" y="0" width="360" height="820" fill="{BG}"/>'
            f'<g transform="translate(180,{745 - lf * s:.1f}) scale({s:.3f})">{uniq(assemble(c), suf)}</g></svg>')

lead = ''.join(f'<figure class="lead"><div class="facebox">{face_panel(BYKEY[k], "_A" + k)}</div><figcaption><b>{BYKEY[k]["zh"]} {BYKEY[k]["py"]} · {BYKEY[k]["th"]}</b>'
               f'<span class="role">{BYKEY[k]["role"]}</span>{BYKEY[k]["note"]}</figcaption></figure>' for k in ('ruoxi', 'yuchen'))
others = ''.join(f'<figure><div class="facebox">{face_panel(BYKEY[k], "_A" + k)}</div><figcaption><b>{BYKEY[k]["zh"]} · {BYKEY[k]["th"]}</b><span class="role">{BYKEY[k]["role"]}</span></figcaption></figure>'
                 for k in ('mom', 'dad', 'xiaoyu'))
others += (f'<figure><div class="facebox"><svg viewBox="-58 -108 116 130" role="img" aria-label="หน้าเดลต้า"><rect x="-70" y="-120" width="140" height="160" fill="{BG}"/>{F.delta_sit()}</svg></div>'
           '<figcaption><b>德尔塔 Dé’ěrtǎ · เดลต้า</b><span class="role">แมวส้มลายสลิด</span></figcaption></figure>')
bodies = ''.join(f'<figure class="body">{full_panel(c, "_B" + c["key"])}<figcaption><b>{c["zh"]} · {c["th"]}</b>{c["role"]}</figcaption></figure>' for c in CH)
bodies += (f'<figure class="body"><svg viewBox="-150 -260 300 683" role="img" aria-label="เดลต้าเต็มตัว"><rect x="-150" y="-260" width="300" height="683" fill="{BG}"/>'
           f'<rect x="-150" y="350" width="300" height="73" fill="{FLOOR}"/><g transform="translate(0,152) scale(1.6)">{F.delta_sit()}</g></svg>'
           '<figcaption><b>德尔塔 · เดลต้า</b>แมวส้มลายสลิด หูตั้ง ลาย M ที่หน้าผาก ลายแก้ม ลำตัว ขา หางยาวลายปล้อง ครีมที่ปาก คาง อก ตาอำพัน ขี้สงสัยกวนนิด ๆ ไม่อ้วนกลม</figcaption></figure>')
costumes = ''.join(f'<figure>{costume(BYKEY[k], "_E" + k, y0, h)}<figcaption>{lbl}</figcaption></figure>' for k, y0, h, lbl in (
    ('dad', 210, 300, 'คุณพ่อ · เขียวเข้ม Nordic Fair Isle: แถบข้าวหลามตัด เกล็ดหิมะ ซิกแซก กวางเรนเดียร์ ครีมกับแดง ขอบยางคอ ปลายแขน ชายเสื้อ'),
    ('yuchen', 200, 320, 'พี่ชาย · โอเวอร์ไซซ์ Burgundy สลับครีม: กวางเรนเดียร์ เกล็ดหิมะ ตาราง Nordic แขนยาวคลุมข้อมือเล็กน้อย'),
    ('ruoxi', 210, 300, 'รั่วซี · ไหมพรมขาวครีมลายถักเกลียวกลางตัว คอกลมขอบยาง เหน็บกระโปรง A-line สีแดง Burgundy มีจีบ'),
    ('mom', 210, 300, 'คุณแม่ · ไหมพรมแดงไวน์เรียบหรู สร้อยจี้มุก กระโปรงยาวสีครีม'),
    ('xiaoyu', 290, 260, 'น้องชาย · แดงสด ลายต้นคริสต์มาสกับตุ๊กตาหิมะ แถบจุดเขียวขาว สนุกกว่าเสื้อผู้ใหญ่')))

page = f'''<title>ครอบครัวหลิน คริสต์มาส</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&family=Noto+Sans+SC:wght@500;700&display=swap">
<style>
/* Layout: lead faces large first (Ruoxi, Yuchen), then other faces, full bodies, 16:9 lineup, costume details. Dark single-theme by choice, matching channel sheets. */
:root {{ --bg:#11141c; --panel:#1b1f2b; --fg:#eceaf2; --muted:#9a98ac; --brand:#9a86ff; color-scheme:dark; --th:"IBM Plex Sans Thai","Noto Sans Thai",sans-serif; --zh:"Noto Sans SC",sans-serif; }}
body {{ background:var(--bg); color:var(--fg); font-family:var(--th); }}
.wrap {{ max-width:1180px; margin:0 auto; padding-block:24px 60px; padding-left:max(16px,env(safe-area-inset-left,0px)); padding-right:max(16px,env(safe-area-inset-right,0px)); display:grid; gap:22px; }}
h1 {{ margin:0; font-size:1.5rem; text-wrap:balance; }} h1 span {{ display:block; font-size:.9rem; color:var(--muted); font-weight:400; margin-top:4px; }}
h2 {{ margin:10px 0 0; font-size:1.1rem; color:var(--brand); }}
svg {{ display:block; width:100%; height:auto; max-width:100%; border-radius:8px; }}
.leads {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:18px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:14px; }}
.bodies {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(160px,1fr)); gap:12px; }}
.costumes {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:14px; }}
figure {{ margin:0; display:grid; gap:8px; min-width:0; align-content:start; }}
figcaption {{ font-size:.86rem; line-height:1.6; color:var(--muted); }} figcaption b {{ display:block; color:var(--fg); font-weight:600; font-size:1rem; }}
.role {{ display:block; color:#cfc6ef; margin-bottom:4px; }}
.lbl {{ font-family:var(--th); font-size:20px; fill:#e6e4ee; }}
.note {{ color:var(--muted); line-height:1.65; max-width:75ch; margin:0; }}
</style>
{DEFS}
<div class="wrap">
<h1>ครอบครัวหลิน · EP.01 คริสต์มาส<span>Character Redesign · ระบบลายเส้นเดิมของช่อง (cut-out ไม่มีเส้นขอบ เงาบล็อกสี แสงจากซ้าย) ยกระดับรายละเอียดหน้าและเสื้อผ้า · ชื่อจีนใหม่ทั้งหมด</span></h1>
<h2>A · หน้าใกล้ ตัวละครหลัก</h2><div class="leads">{lead}</div>
<h2>A · หน้าใกล้ สมาชิกที่เหลือ</h2><div class="grid">{others}</div>
<h2>B · เต็มตัวทีละคน</h2><div class="bodies">{bodies}</div>
<h2>C · ภาพรวมครอบครัว 16:9</h2>
<p class="note">ครอบครัวมีหน้าคล้ายกัน: รั่วซีได้ทรงตา ปาก และผิวจากคุณแม่ อวี่เฉินกับเสี่ยวอวี่ได้คิ้วตรงเข้มกับสันจมูกจากคุณพ่อ · พี่ชายสูงสุดเล็กน้อย คุณพ่อสูงใกล้กัน คุณแม่กับรั่วซีสูงพอ ๆ กัน น้องชาย 9 ขวบสูงราวอกผู้ใหญ่ แมวนั่งสูงไม่เกินเข่า</p>
{lineup()}
<h2>E · รายละเอียดเสื้อไหมพรม</h2><div class="costumes">{costumes}</div>
</div>'''
open('family_v2.html', 'w').write(page)
print('family_v2.html', len(page))
