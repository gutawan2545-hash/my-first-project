# Lightweight still review page (inline SVG, no 4K render): python3 build_review.py -> review.html
from env import DEFS
import art_office

NOTES = {
    'O': 'ออฟฟิศกลางคืน: ลดสีเหลืองลง ใช้แสงขาวนวลแบบออฟฟิศ (โคมแขวนเส้นยาวเหนือโต๊ะ ไฟเพดานแบบเส้น) โคมโต๊ะแสงขาวอุ่นเบา ๆ ตึกนอกหน้าต่างเปิดไฟขาวแบบตึกสำนักงาน เพิ่มถาดเอกสารและป้ายชื่อบนโต๊ะ',
}
cards = ''
for code, title, shot, fn in art_office.SHOTS:
    cards += (f'<figure><div class="code">{code}</div>{fn()}<figcaption><b>{title}</b><span>{shot}</span>'
              f'<p>{NOTES.get(code, "")}</p></figcaption></figure>')
html = f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Contractor Survival · Still ออฟฟิศ (มุมโต๊ะคอม)</title>
<style>
body{{margin:0;background:#f4f3ef;color:#292b30;font-family:"IBM Plex Sans Thai","Inter",system-ui,sans-serif}}
header{{padding:28px 24px 8px;max-width:1160px;margin:auto}}
h1{{font-size:24px;margin:0 0 6px}} header p{{margin:4px 0;color:#55585f;line-height:1.6}}
.chips span{{display:inline-block;width:18px;height:18px;border-radius:4px;margin-right:4px;vertical-align:middle;border:1px solid #0001}}
main{{display:flex;flex-wrap:wrap;gap:24px;justify-content:center;padding:16px 16px 48px;max-width:1160px;margin:auto}}
figure{{margin:0;position:relative;width:min(540px,92vw)}}
figure svg{{width:100%;height:auto;aspect-ratio:9/16;display:block;border-radius:12px;box-shadow:0 10px 30px #0002}}
.code{{position:absolute;top:10px;left:10px;background:#7755C7;color:#fff;font-weight:700;padding:4px 10px;border-radius:8px;z-index:2}}
figcaption{{padding:10px 4px}} figcaption b{{display:block;font-size:17px}} figcaption span{{color:#7755C7;font-size:13px}}
figcaption p{{margin:6px 0 0;line-height:1.6;color:#45484f}}
</style></head><body>
<svg width="0" height="0" style="position:absolute;width:0;height:0"><defs>{DEFS}</defs></svg>
<header><h1>ฉากออฟฟิศ · มุมนั่งทำงานหน้าโต๊ะคอม</h1>
<p>รอบนี้: ลดสีเหลืองที่เยอะเกิน และเพิ่มองค์ประกอบให้อ่านออกว่าเป็นออฟฟิศ ยังคงโทนวิวเมืองกลางคืน</p>
<p>วัสดุ: ผนังคอนกรีต ชั้นโครเมียม โต๊ะท็อปไม้วอลนัทกับเหล็กสีชาร์โคล ไม่มีระแนงไม้ · สีเน้น
<span class="chips"><span style="background:#7755C7"></span><span style="background:#B7A3E3"></span><span style="background:#F5CD48"></span><span style="background:#F1E8AE"></span><span style="background:#C5C8CC"></span><span style="background:#292B30"></span></span></p>
<p>ภาพตัวอย่างความละเอียดหน้าจอ (ยังไม่ Full Render) · ฉากบ้านลูกค้าจะส่งรอบถัดไป</p></header>
<main>{cards}</main></body></html>'''
open('review.html', 'w').write(html)
print('review.html', len(html))
