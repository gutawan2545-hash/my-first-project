# Storyboard v2 Part 1 page (inline SVG):  python3 build_sb.py -> storyboard_v2_p1.html
from env import DEFS
import sb_part1 as sb
sec = ''
for code, name, rng, shots in sb.SCENES:
    cards = ''
    for n, fr, tm, act, snd, fn in shots:
        cards += (f'<figure><div class="code">{n}</div>{fn()}<figcaption><b>{fr}</b><span>{tm}</span>'
                  f'<p>{act}</p><p class="snd">♪ {snd}</p></figcaption></figure>')
    sec += f'<section><h2><em>{code}</em> {name} <small>{rng}</small></h2><div class="grid">{cards}</div></section>'
html = f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Contractor Survival · Storyboard v2 ตอนที่ 1</title>
<style>
body{{margin:0;background:#f4f3ef;color:#292b30;font-family:"IBM Plex Sans Thai","Inter",system-ui,sans-serif}}
header,section{{max-width:1240px;margin:auto;padding:24px 20px 4px}}
h1{{font-size:26px;margin:0 0 6px}} header p{{margin:4px 0;color:#55585f;line-height:1.6}}
h2{{font-size:20px;border-bottom:3px solid #F5CD48;padding-bottom:6px}} h2 em{{font-style:normal;background:#7755C7;color:#fff;padding:2px 10px;border-radius:6px;margin-right:6px;font-size:15px}}
h2 small{{color:#7755C7;font-weight:600;font-size:14px;margin-left:6px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;padding-bottom:20px}}
figure{{margin:0;position:relative}}
figure svg{{width:100%;height:auto;aspect-ratio:9/16;display:block;border-radius:10px;box-shadow:0 8px 24px #0002}}
.code{{position:absolute;top:8px;left:8px;background:#292b30;color:#F5CD48;font-weight:700;padding:3px 9px;border-radius:7px;z-index:2;font-family:Inter}}
figcaption{{padding:8px 2px}} figcaption b{{display:block;font-size:15px}} figcaption span{{color:#7755C7;font-size:12px;font-weight:600}}
figcaption p{{margin:4px 0 0;line-height:1.55;color:#45484f;font-size:13.5px}} .snd{{color:#8a6d00!important}}
</style></head><body>
<svg width="0" height="0" style="position:absolute;width:0;height:0"><defs>{DEFS}</defs></svg>
<header><h1>Storyboard v2 · ตอนที่ 1 (Scene 01–03 · 0:00–0:42)</h1>
<p>สตอรี่บอร์ดใหม่ตามลายเส้นและฉากชุดใหม่ 17 ช็อต ตัวละครหน้าตรงทุกช็อต กล้องตามคนพูด (10a ตะวันพูด → 10b ช่างพูด)</p>
<p>ใช้ฉากที่มีอยู่แล้ว: หน้างานบิลท์อิน (ผ่านแล้ว ไม่ได้แก้ แค่เปลี่ยนตัวละครและเลนส์ในช็อต 09–11) · ซอยตีห้า (ช็อต 06) · มุมโต๊ะคอมกลางคืน (ช็อต 01, 12 ยังพักไว้ รอตัดสินแบบสุดท้าย)</p>
<p>ฉากใหม่: บ้านพ่อแม่ตอนกลางคืน · ฝันพาสเทล · นาฬิกาปลุก 05:00 · ร้านวัสดุ · หน้าบ้านช่างหนุ่ม · กราฟิกแนว Editorial พื้นกระดาษ ม่วง+เหลือง (ไทม์ไลน์ BOQ ค่าใช้จ่าย P/L)</p>
<p>ภาพความละเอียดหน้าจอ (ยังไม่ Full Render) · ตอนที่ 2–3 (Scene 04–09) จะทำต่อหลังตรวจตอนนี้</p></header>
{sec}</body></html>'''
open('storyboard_v2_p1.html', 'w').write(html)
print(len(html))
