"""แผ่นตัวละคร 16:9 (PHASE 02): ภาพรวมความสูงทั้งครอบครัว + หน้าใกล้ทุกคน · รัน python3 sheet.py -> family.html"""
import re
import family as F

def kid_head(head):   # เด็ก: หัวใหญ่ขึ้นเทียบตัว หมุนรอบคอ
    return f'<g transform="translate(0,40) scale(1.28) translate(0,-40)">{head}</g>'

def figure(fn, x, feet, s):
    name, note, kind, back, head, body, ks = fn()
    lf = 470 if kind == 'f' else 488
    if ks < 1: head, back = kid_head(head), kid_head(back)
    sc = s * ks
    return f'<g transform="translate({x},{feet - lf * sc:.1f}) scale({sc:.3f})">{back}{body}{head}</g>', name

def uniq(svg, suf):
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}{suf}"', svg)
    return re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{suf})', svg)

S = 1.42; FEET = 830
xs = [190, 470, 760, 1040, 1300]
figs, labels = '', ''
for fn, x in zip(F.FAMILY, xs):
    g, name = figure(fn, x, FEET, S)
    figs += g
    labels += f'<text x="{x}" y="872" text-anchor="middle" class="lbl">{name}</text>'
cat_body = re.sub(r'<rect x="-200"[^>]*/>\s*<ellipse[^>]*/>', '', F.CAT_POSE1, count=1)
cat = f'<g transform="translate(1470,{FEET - 160 * .5:.1f}) scale(.5)">{cat_body}</g>'
labels += '<text x="1470" y="872" text-anchor="middle" class="lbl">แมวส้ม 猫咪 (ดีน)</text>'
lineup = (f'<svg viewBox="0 0 1600 900" role="img" aria-label="ความสูงเทียบกันทั้งครอบครัว"><rect width="1600" height="900" fill="#1b1f2b"/>'
          f'<rect y="{FEET}" width="1600" height="{900 - FEET}" fill="#161a24"/>'
          + ''.join(f'<path d="M 40,{FEET - h} L 1560,{FEET - h}" stroke="#2a3040" stroke-width="1" stroke-dasharray="4 6"/>' for h in (170, 340, 510, 680))
          + figs + cat + labels + '</svg>')

faces = ''
for i, fn in enumerate(F.FAMILY):
    name, note, kind, back, head, body, ks = fn()
    faces += (f'<figure class="face"><svg viewBox="-80 -92 160 150" role="img" aria-label="หน้า{name}"><rect x="-80" y="-92" width="160" height="150" fill="#1b1f2b"/>'
              f'{uniq(back + body + head, "_f")}</svg><figcaption><b>{name}</b>{note}</figcaption></figure>')
faces += (f'<figure class="face"><svg viewBox="-150 -170 300 280" role="img" aria-label="หน้าแมวส้ม"><rect x="-150" y="-170" width="300" height="280" fill="#1b1f2b"/>{uniq(cat_body, "_f")}</svg>'
          '<figcaption><b>แมวส้ม 猫咪</b>ใช้ดีน แมวส้มหูพับตัวเดิมของช่องทั้งหน้าตา สี และท่าทาง ไม่มีบทพูด ร้องเหมียวกับครางตามธรรมชาติ ชอบกล่องกับริบบิ้น</figcaption></figure>')

page = f'''<title>ครอบครัวคริสต์มาส</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&family=Noto+Sans+SC:wght@500&display=swap">
<style>
/* Layout: one 16:9 height lineup, then a grid of face close-ups with notes. Dark single-theme by choice, matching the channel's character sheets. */
:root {{ --bg:#11141c; --panel:#1b1f2b; --fg:#eceaf2; --muted:#9a98ac; --brand:#9a86ff; color-scheme:dark; --th:"IBM Plex Sans Thai","Noto Sans Thai",sans-serif; }}
body {{ background:var(--bg); color:var(--fg); font-family:var(--th); }}
.wrap {{ max-width:1200px; margin:0 auto; padding-block:24px 56px; padding-left:max(16px,env(safe-area-inset-left,0px)); padding-right:max(16px,env(safe-area-inset-right,0px)); display:grid; gap:20px; }}
h1 {{ margin:0; font-size:1.45rem; text-wrap:balance; }} h1 span {{ display:block; font-size:.9rem; color:var(--muted); font-weight:400; margin-top:4px; }}
svg {{ display:block; width:100%; height:auto; border-radius:8px; max-width:100%; }}
.lbl {{ font-family:var(--th); font-size:22px; fill:#e6e4ee; }}
.faces {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(250px,1fr)); gap:16px; }}
figure {{ margin:0; display:grid; gap:8px; min-width:0; }} figcaption {{ font-size:.88rem; line-height:1.6; color:var(--muted); }} figcaption b {{ display:block; color:var(--fg); font-weight:600; font-size:.98rem; }}
.note {{ color:var(--muted); line-height:1.65; max-width:70ch; margin:0; }}
</style>
<div class="wrap">
<h1>EP.01 คริสต์มาส · ครอบครัวและแมวส้ม<span>PHASE 02 ร่างแรก · ระบบตัวละครเดิมของช่อง (หน้าเรียว ลายเส้น cut-out ไม่มีเส้นขอบ เงาบล็อกสี แสงจากซ้าย) · แผ่น 16:9</span></h1>
<p class="note">เส้นประแนวนอนช่วยเทียบความสูง: คุณพ่อสูงสุด พี่ชายใกล้เคียงคุณพ่อ คุณแม่กับเสี่ยวเยว่สูงพอ ๆ กัน น้องชายวัย 10 ขวบตัวเล็กหัวโตกว่าผู้ใหญ่ แมวนั่งสูงไม่เกินเข่าตามกฎของช่อง</p>
{lineup}
<div class="faces">{faces}</div>
</div>'''
# ภาพรวมกับหน้าใกล้ใช้ชิ้นส่วนชุดเดียวกัน ทำ id ของภาพรวมให้ไม่ชนกับหน้าใกล้ (หน้าใกล้เติม _f แล้ว)
page = page.replace(F.CAT_DEFS, '')
open('family.html', 'w').write(F.CAT_DEFS + page)
print('family.html', len(page))
