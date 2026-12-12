"""D · Facial Expression Sheet: 5 คน x 6 สีหน้า ใช้หน้าที่อนุมัติแล้ว (family_v2) รัน: python3 expr_sheet.py -> expressions.html"""
import sheet_v2 as S
import expressions as X

ORDER = ['ruoxi', 'yuchen', 'mom', 'dad', 'xiaoyu']
USE = {'base': 'ทักทาย คุยทั่วไป', 'happy': 'ได้ของขวัญที่ชอบ เฉลยถูก', 'shock': 'แกะเจอของผิดคาด',
       'sad': 'ได้ของไม่ตรงใจ', 'awk': 'ยิ้มแห้ง ไม่รู้จะพูดอะไร', 'sly': 'แกล้ง ซ่อนของ จับผิด'}
rows = ''
for k in ORDER:
    c0 = S.BYKEY[k]; cells = ''
    for e, th in X.EXPRS:
        back, head = X.head_expr(k, e)
        c = dict(c0, back=back, head=head)
        cells += f'<figure>{S.face_panel(c, f"_D{k}{e}")}<figcaption><b>{th}</b>{USE[e]}</figcaption></figure>'
    rows += f'<section><h3>{c0["zh"]} · {c0["th"]} <span>{c0["role"]}</span></h3><div class="row">{cells}</div></section>'

page = f'''<title>สีหน้าครอบครัวหลิน</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600&family=Noto+Sans+SC:wght@500;700&display=swap">
<style>
/* One row per character, 6 expressions each; dark single theme to match the channel's character sheets. */
:root {{ --bg:#11141c; --fg:#eceaf2; --muted:#9a98ac; --brand:#9a86ff; color-scheme:dark; }}
body {{ background:var(--bg); color:var(--fg); font-family:"IBM Plex Sans Thai",sans-serif; }}
.wrap {{ max-width:1180px; margin:0 auto; padding:24px max(16px,env(safe-area-inset-right,0px)) 60px max(16px,env(safe-area-inset-left,0px)); display:grid; gap:26px; }}
h1 {{ margin:0; font-size:1.5rem; text-wrap:balance; }} h1 span {{ display:block; font-size:.9rem; color:var(--muted); font-weight:400; margin-top:4px; }}
h3 {{ margin:0 0 10px; font-size:1.05rem; }} h3 span {{ color:var(--muted); font-weight:400; font-size:.88rem; }}
.row {{ display:grid; grid-template-columns:repeat(6,1fr); gap:10px; }}
@media (max-width:760px) {{ .row {{ grid-template-columns:repeat(3,1fr); }} }}
svg {{ display:block; width:100%; height:auto; border-radius:8px; }}
figure {{ margin:0; display:grid; gap:6px; min-width:0; align-content:start; }}
figcaption {{ font-size:.8rem; line-height:1.5; color:var(--muted); }} figcaption b {{ display:block; color:var(--fg); font-weight:600; font-size:.92rem; }}
</style>
{S.DEFS}
<div class="wrap">
<h1>D · สีหน้าครอบครัวหลิน<span>ใช้หน้าที่ผ่านแล้วทุกคน ปรับแค่คิ้ว ตา ปาก (ไม่วาดหน้าใหม่) · 6 สีหน้าที่ใช้ในเรื่องจับของขวัญ: ยิ้มปกติ ดีใจ ตกใจ ผิดหวัง อึ้ง เจ้าเล่ห์</span></h1>
{rows}
</div>'''
open('expressions.html', 'w').write(page)
print('expressions.html', len(page))
