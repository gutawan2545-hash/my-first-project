# Lightweight still review pages (inline SVG, no 4K render):
#   python3 build_review.py office  -> review.html
#   python3 build_review.py house   -> review_house.html
import sys, importlib
from env import DEFS

CHIPS = ''.join(f'<span style="background:{c}"></span>' for c in ('#7755C7', '#B7A3E3', '#F5CD48', '#F1E8AE', '#C5C8CC', '#292B30'))
PAGES = {
    'office': dict(mod='art_office', out='review.html', title='Contractor Survival · Still ออฟฟิศ (มุมโต๊ะคอม)',
                   h1='ฉากออฟฟิศ · มุมนั่งทำงานหน้าโต๊ะคอม',
                   intro=['รอบนี้: ลดสีเหลืองที่เยอะเกิน และเพิ่มองค์ประกอบให้อ่านออกว่าเป็นออฟฟิศ ยังคงโทนวิวเมืองกลางคืน',
                          f'วัสดุ: ผนังคอนกรีต ชั้นโครเมียม โต๊ะท็อปไม้วอลนัทกับเหล็กสีชาร์โคล ไม่มีระแนงไม้ · สีเน้น <span class="chips">{CHIPS}</span>',
                          'ภาพตัวอย่างความละเอียดหน้าจอ (ยังไม่ Full Render)'],
                   notes={'O': 'ออฟฟิศกลางคืน: ลดสีเหลืองลง ใช้แสงขาวนวลแบบออฟฟิศ (โคมแขวนเส้นยาวเหนือโต๊ะ ไฟเพดานแบบเส้น) โคมโต๊ะแสงขาวอุ่นเบา ๆ ตึกนอกหน้าต่างเปิดไฟขาวแบบตึกสำนักงาน เพิ่มถาดเอกสารและป้ายชื่อบนโต๊ะ'}),
    'house': dict(mod='art_house', out='review_house.html', title='Contractor Survival · Still บ้านลูกค้า (Classic Luxury)',
                  h1='ฉากบ้านลูกค้า · Classic Luxury / Refined Neoclassical',
                  intro=['ฉากเฉลยบ้านที่ทำเสร็จ (ไฮไลต์ของเรื่อง) ห้องนั่งเล่นจัดสมมาตร ลูกค้าดีใจ ตะวันภูมิใจ ทั้งคู่หน้าตรง กล้องระยะใกล้ให้เห็นคนชัด',
                         'องค์ประกอบ: บัวฝ้าหลายชั้นกับฝ้าหลุมมีไฟซ่อน · กรอบคิ้วบัวบนผนัง · ตู้บิลท์อินโค้งกระจกสองข้างที่ออกแบบเข้ากับคิ้วบัว · แชนเดอเลียร์คริสตัล · หน้าต่างสูงกับม่านเต็มผนัง · ฉากหน้าเป็นพนักโซฟาลอยตัวพร้อมหมอน · ทองเหลืองใช้แต่พอดี',
                         f'สีเน้นของเรื่องใส่ผ่านเฟอร์นิเจอร์และของตกแต่ง ไม่ใช่ฟิลเตอร์ <span class="chips">{CHIPS}</span> · ภาพความละเอียดหน้าจอ (ยังไม่ Full Render)'],
                  notes={'H1': 'โทนงาช้างกับหินอ่อน: ผนังทีวีหินอ่อนลายประกบกรอบด้วยคิ้วบัว ทีวีขอบทองเหลือง ตู้คอนโซลลอย ตู้โค้งกระจกมีไฟส่องชั้น เก้าอี้เบอร์แชร์กำมะหยี่ม่วง โต๊ะกลางหินอ่อนขาทองเหลือง พื้นไม้ลายก้างปลา พรมขอบม่วง โซฟาฉากหน้าสีงาช้าง',
                         'H2': 'ห้องรับแขกโทนม่วงเทาอ่อน: ผนังมีราวกลางผนังกับกรอบคิ้วบัวสีขาว เตาผิงหินอ่อนมีไฟ กระจกกรอบทองเส้นบางเหนือเตาผิง ตู้หนังสือโค้งพื้นหลังเหลืองบัตเตอร์ โคมตั้งพื้นทองเหลือง เก้าอี้กำมะหยี่ชาร์โคลขอบงาช้าง พื้นหินอ่อนลายหมากรุก โซฟากำมะหยี่เหลืองบัตเตอร์'}),
}
cfg = PAGES[sys.argv[1] if len(sys.argv) > 1 else 'office']
mod = importlib.import_module(cfg['mod'])
cards = ''
for code, title, shot, fn in mod.SHOTS:
    cards += (f'<figure><div class="code">{code}</div>{fn()}<figcaption><b>{title}</b><span>{shot}</span>'
              f'<p>{cfg["notes"].get(code, "")}</p></figcaption></figure>')
intro = ''.join(f'<p>{p}</p>' for p in cfg['intro'])
html = f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{cfg["title"]}</title>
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
<header><h1>{cfg["h1"]}</h1>{intro}</header>
<main>{cards}</main></body></html>'''
open(cfg['out'], 'w').write(html)
print(cfg['out'], len(html))
