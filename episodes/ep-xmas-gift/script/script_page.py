"""สร้างหน้าตรวจบท PHASE 01 (script_check.html): ทุกประโยคแสดงซับ 5 บรรทัดตามระบบสีจริง + ตารางของขวัญ + คำศัพท์ + ข้อแก้ไข"""
import html
from lines import LINES, GIFTS, COLORS, CAT_TH, SPK

SCENES = {1: 'วันนี้คือวันคริสต์มาส', 2: 'กินข้าวก่อน', 3: 'เริ่มจับฉลาก', 4: 'โทรศัพท์มือถือหรือสบู่?', 5: 'คุณพ่อกับลิปสติกสีแดง',
          6: 'กล่องใหญ่ที่สุด', 7: 'พี่ชายกับตุ๊กตาหมีสีชมพู', 8: 'ของขวัญที่คุณพ่ออยากได้', 9: 'ตลาดแลกของขวัญประจำบ้าน', 10: 'ผู้ชนะที่แท้จริง', 'F': 'ภาพครอบครัวตอนจบ'}
VOCAB = [('礼物', 'lǐwù', 'หลี่อู้', 'ของขวัญ', 'หลัก', 'HSK 3'), ('手机', 'shǒujī', 'โส่วจี', 'โทรศัพท์มือถือ', 'หลัก', 'HSK 2'),
         ('香皂', 'xiāngzào', 'เซียงเจ้า', 'สบู่', 'หลัก', 'Bonus'), ('口红', 'kǒuhóng', 'โข่วหง', 'ลิปสติก', 'หลัก', 'Bonus'),
         ('袜子', 'wàzi', 'ว่าจึ', 'ถุงเท้า', 'หลัก', 'Bonus'), ('泰迪熊', 'tàidíxióng', 'ไท่ตี๋สฺยง', 'ตุ๊กตาหมี', 'หลัก', 'Bonus'),
         ('电钻', 'diànzuàn', 'เตี้ยนจ้วน', 'สว่านไฟฟ้า', 'หลัก', 'Bonus'), ('盒子', 'hézi', 'เหอจึ', 'กล่อง', 'หลัก', 'Bonus'),
         ('圣诞树', 'shèngdànshù', 'เซิ่งต้านซู่', 'ต้นคริสต์มาส', 'โบนัส', 'Bonus'), ('蛋糕', 'dàngāo', 'ต้านเกา', 'เค้ก', 'โบนัส', 'HSK 3'),
         ('丝带', 'sīdài', 'ซือไต้', 'ริบบิ้น', 'โบนัส', 'Bonus'), ('巧克力', 'qiǎokèlì', 'เฉี่ยวเค่อลี่', 'ช็อกโกแลต', 'โบนัส', 'Bonus')]
FIXES = [
    ('ประโยค 39', '你想要什么？ แปลว่า "เธออยากได้อะไร?" เปลี่ยนเป็น "พี่อยากได้อะไร?" เพราะเสี่ยวเยว่ถามพี่ชาย และประโยค 40 แปลเป็น "ฉันขอแลกกับพี่ได้ไหม?"'),
    ('ประโยค 17', '好香啊 คำอ่านไทยของ 啊 เปลี่ยนจาก "อา" เป็น "งา" เพราะต่อท้ายเสียง -ng จะออกเสียง nga'),
    ('ประโยค 21', '漂亮 piàoliang พยางค์หลังเป็นเสียงเบา คำอ่านไทยเปลี่ยนจาก "เพี่ยวเลี่ยง" เป็น "เพี่ยวเลียง"'),
    ('ประโยค 43', '谢谢 xièxie พยางค์หลังเป็นเสียงเบา คำอ่านไทยเปลี่ยนเป็น "เซี่ยเซียะ"'),
    ('ประโยค 8', '了 อ่าน "เลอะ" (เสียงเบา) แทน "เลอ"'),
    ('ประโยค 30', '熊 xióng อ่าน "สฺยง" ใกล้เสียงจริงกว่า "สง"'),
    ('ช็อตสุดท้าย', 'คำศัพท์โบนัส 巧克力 ช็อกโกแลต ไม่มีในเรื่อง จึงเพิ่มเป็นพร็อพบนโต๊ะอาหารฉาก 2 ให้มีภาพจริงไว้ทบทวน (ต้นคริสต์มาส เค้ก ริบบิ้น มีในเรื่องอยู่แล้ว)'),
]
SANDHI = ['一 เขียนตามเสียงจริงแล้ว: 一份 yí fèn, 一个 yí ge, 一下 yíxià (ก่อนเสียง 4 เป็น yí) · 一双 yì shuāng (ก่อนเสียง 1 เป็น yì) · 一号 yī hào (ตัวเลขลำดับไม่เปลี่ยน)',
          '不 เขียนตามเสียงจริงแล้ว: 不是 bú shì, 不要 bú yào (ก่อนเสียง 4 เป็น bú) · 不行 bù xíng, 不可以 bù kěyǐ, 不喜欢 bù xǐhuan คงเสียง 4',
          'เสียง 3 ติดกัน พินอินคงตามพจนานุกรมตามมาตรฐานตำรา แต่เสียงพากย์ต้องเปลี่ยนเป็นเสียง 2: 五百 wú bǎi · 很好看 hén hǎokàn · 好可爱 háo kě’ài · 很可爱 hén kě’ài · 给我 géi wǒ · 我也 wó yě · 可以 ké yǐ · 只有 zhí yǒu · 我想要/你想要 wó xiǎng / ní xiǎng',
          'เสียงเบา (ไม่มีเครื่องหมาย): 妈妈 māma · 盒子 hézi · 袜子 wàzi · 喜欢 xǐhuan · 漂亮 piàoliang · 谢谢 xièxie · 这个/那个 zhège/nàge · 每个 měi ge · 吧 吗 呢 了 的 得']
GRAMMAR = [('这是什么？', 'ประโยค 19 · 20 · 35'), ('不是……是……', 'ประโยค 15 · 16'), ('我想要……', 'ประโยค 6 · 11 · 18 · 39'), ('ลักษณนาม 个 份 双 支 部', 'ประโยค 9 · 26 · 28 + กราฟิก'), ('太……了', 'ประโยค 8 + กราฟิก')]

def sub(L):
    cells = ''.join(f'<div class="u" style="--c:{COLORS[s["c"]]}"><span class="py">{html.escape(s["py"])}</span><span class="zh">{html.escape(s["zh"])}</span>'
                    f'<span class="th">{html.escape(s["th"])}</span><span class="gl">{html.escape(s["gl"])}</span></div>' for s in L['segs'])
    return f'<div class="sub"><div class="row">{cells}<div class="u p"><span class="py">&nbsp;</span><span class="zh">{L["punct"]}</span></div></div><p class="nat">{html.escape(L["th"])}</p></div>'

rows, cur = [], None
for L in LINES:
    if L['scene'] != cur:
        cur = L['scene']; rows.append(f'<h3>{"ฉาก " + str(cur) if cur != "F" else "ฉากจบ"} · {SCENES[cur]}</h3>')
    tag = '<span class="key">ประโยคสำคัญ · พูดช้าซ้ำ</span>' if L['key'] else ''
    note = f'<p class="note">{html.escape(L["note"])}</p>' if L['note'] else ''
    rows.append(f'<article><header><b>#{L["n"]}</b><span>ช็อต {L["shot"]}</span><span class="who">{SPK[L["spk"]]}</span>{tag}</header>{sub(L)}{note}</article>')

legend = ''.join(f'<li><i style="background:{COLORS[k]}"></i>{CAT_TH[k]}</li>' for k in COLORS)
gifts = ''.join(f'<tr><td>{g["no"]}</td><td>{g["item"]} <span class="zhs">{g["zh"]}</span></td><td>{g["box"]}</td><td>{SPK[g["giver"]]}</td><td>{SPK[g["taker"]]}</td><td>{g["why"]}</td></tr>' for g in GIFTS)
vocab = ''.join(f'<tr><td class="zhs">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in VOCAB)
fixes = ''.join(f'<li><b>{a}</b> {html.escape(b)}</li>' for a, b in FIXES)
sandhi = ''.join(f'<li>{html.escape(s)}</li>' for s in SANDHI)
gram = ''.join(f'<li><span class="zhs">{a}</span> {b}</li>' for a, b in GRAMMAR)
nkey = sum(L['key'] for L in LINES)

page = f'''<title>EP.01 ตรวจบทจีน</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Noto+Sans+SC:wght@500;700&family=Inter:wght@500;600&display=swap">
<style>
/* Layout: one column; each line is a dark "screen strip" showing the real 5-row subtitle, so the page reads like the subtitles will look. Dark single-theme by choice, like the channel. */
:root {{ --bg:#14111c; --panel:#1d1828; --strip:#0d0b13; --fg:#f2eefa; --muted:#a79fc0; --brand:#9a86ff; --red:#e05a5a; color-scheme:dark;
  --th:"IBM Plex Sans Thai","Noto Sans Thai",sans-serif; --zh:"Noto Sans SC","PingFang SC",sans-serif; --lat:Inter,system-ui,sans-serif; }}
body {{ background:var(--bg); color:var(--fg); font-family:var(--th); }}
.wrap {{ max-width:980px; margin:0 auto; padding-block:28px 64px; padding-left:max(16px,env(safe-area-inset-left,0px)); padding-right:max(16px,env(safe-area-inset-right,0px)); display:grid; gap:22px; }}
h1 {{ margin:0; font-size:1.55rem; text-wrap:balance; }} h1 small {{ display:block; font-family:var(--zh); color:var(--muted); font-size:1rem; margin-top:4px; }}
h2 {{ margin:18px 0 4px; font-size:1.15rem; color:var(--brand); }} h3 {{ margin:16px 0 0; font-size:1rem; color:var(--fg); }}
p, li {{ line-height:1.65; }} .muted {{ color:var(--muted); }}
section.box {{ background:var(--panel); border-radius:14px; padding:16px; display:grid; gap:8px; }}
ul.legend {{ list-style:none; padding:0; margin:0; display:flex; flex-wrap:wrap; gap:8px 16px; }} ul.legend li {{ display:flex; gap:6px; align-items:center; font-size:.9rem; }} ul.legend i {{ width:14px; height:14px; border-radius:3px; }}
article {{ background:var(--panel); border-radius:12px; padding:12px; display:grid; gap:8px; }}
article header {{ display:flex; flex-wrap:wrap; gap:6px 12px; align-items:baseline; font-size:.88rem; color:var(--muted); }} article header b {{ color:var(--fg); }}
.who {{ color:var(--fg); }} .key {{ background:#3a2c62; color:#dccdff; border-radius:999px; padding:1px 10px; font-size:.8rem; }}
.sub {{ background:var(--strip); border-radius:10px; padding:12px 10px; text-align:center; overflow-x:auto; }}
.row {{ display:inline-flex; gap:10px; align-items:flex-start; }}
.u {{ display:grid; justify-items:center; color:var(--c); gap:1px; }} .u.p {{ color:#fff; }}
.py {{ font-family:var(--lat); font-size:.95rem; font-weight:500; }} .zh {{ font-family:var(--zh); font-size:2rem; font-weight:700; line-height:1.15; }}
.th {{ font-size:.92rem; font-weight:600; }} .gl {{ font-size:.82rem; color:#e9e5f2; opacity:.85; }}
.nat {{ margin:8px 0 0; font-size:1rem; font-weight:600; color:#fff; }}
.note {{ margin:0; font-size:.85rem; color:#ffcf9a; }}
.zhs {{ font-family:var(--zh); }}
.tbl {{ overflow-x:auto; }} table {{ border-collapse:collapse; width:100%; font-size:.88rem; min-width:620px; }} th, td {{ text-align:left; padding:7px 8px; border-bottom:1px solid #2e2840; vertical-align:top; }} th {{ color:var(--muted); font-weight:500; }}
.stats {{ display:flex; flex-wrap:wrap; gap:10px; }} .stats div {{ background:var(--strip); border-radius:10px; padding:8px 14px; }} .stats b {{ font-size:1.3rem; display:block; font-variant-numeric:tabular-nums; }}
</style>
<div class="wrap">
<header><h1>EP.01 คริสต์มาสนี้ ใครได้ของขวัญอะไร?<small>圣诞节，你收到了什么礼物？ · PHASE 01 ตรวจบทภาษาจีน</small></h1>
<p class="muted">บทพูดทั้งหมดตาม brief พร้อมซับ 5 บรรทัดในสีจริงของระบบซับ (พินอิน · จีนตัวย่อ · คำอ่านไทย · แปลรายคำ · แปลทั้งประโยค) แถบสีเข้มแต่ละอันคือหน้าตาซับที่จะขึ้นในคลิป</p>
<div class="stats"><div><b>{len(LINES)}</b>ประโยค</div><div><b>{nkey}</b>ประโยคสำคัญ (พูดช้าซ้ำ)</div><div><b>5</b>ของขวัญ</div><div><b>12</b>คำศัพท์ทบทวน</div></div></header>

<section class="box"><h2>สิ่งที่ตรวจแล้วและแก้ไข</h2>
<p>พินอินทุกคำตรวจเทียบพจนานุกรมพินอินแล้ว ตรงทุกคำ ส่วนที่ต่างจากพจนานุกรมมีแค่เสียงเบากับ 一/不 ที่ตั้งใจเขียนตามเสียงจริง ไวยากรณ์และความเป็นธรรมชาติของประโยคผ่านทุกประโยค ประโยคจีนไม่ต้องแก้ แก้เฉพาะคำแปลกับคำอ่านไทยต่อไปนี้</p><ul>{fixes}</ul>
<h3>การเปลี่ยนเสียง (Tone Sandhi)</h3><ul>{sandhi}</ul>
<p class="muted">คำอ่านไทยเป็นคำอ่านเบื้องต้น ใช้วรรณยุกต์ไทยประมาณเสียงจีน ควรให้คนที่ฟังจีนได้ฟังเสียงพากย์จริงอีกรอบตอน PHASE 05</p></section>

<section class="box"><h2>ระบบสีซับ</h2><ul class="legend">{legend}</ul>
<p class="muted">กติกาที่ใช้ตัดสินคำกำกวม: 这/那/这个/那个 และ 什么 นับเป็นสรรพนาม (ชมพู) · 几号 一份 一双 一个 一下 นับเป็นจำนวน (ม่วง) · 先/再 บอกลำดับเวลา (ม่วง) · 很 太 真 好 最 这么 เป็นคำบอกระดับ (ส้ม) · 不 不行 只 还 也 跟 怎么 และคำลงท้ายเป็นเทา · 哇 เป็นคำอุทาน (เทา) · คำเดียวกันใช้สีเดียวกันทั้งเรื่อง</p></section>

<section class="box"><h2>ของขวัญ: ใครเตรียม ใครจับได้</h2><p class="muted">ทุกคนจับได้ของที่ไม่ใช่ของตัวเอง หมายเลขกล่องล็อกตามนี้ตลอดเรื่อง</p>
<div class="tbl"><table><tr><th>เลข</th><th>ของข้างใน</th><th>หน้าตากล่อง</th><th>คนเตรียม</th><th>คนจับได้</th><th>เหตุผลในเรื่อง</th></tr>{gifts}</table></div></section>

<section class="box"><h2>คำศัพท์ทบทวน</h2><p class="muted">8 คำหลักทบทวนด้วยเสียง อีก 4 คำเป็นโบนัสขึ้นเป็นภาพกับตัวอักษร · ระดับ HSK อ้างอิงรายการ HSK 2.0 (ระดับ 1–3 รวม 600 คำ) เป็นค่าประมาณจากความรู้ของผม ควรเช็กกับรายการทางการอีกครั้งก่อนใส่บนจอ</p>
<div class="tbl"><table><tr><th>จีน</th><th>พินอิน</th><th>คำอ่าน</th><th>แปล</th><th>ใช้ทบทวน</th><th>ระดับ</th></tr>{vocab}</table></div>
<h3>จุดอธิบายไวยากรณ์ผูกกับประโยค</h3><ul>{gram}</ul></section>

<h2>บทพูดทั้งเรื่อง</h2>
{''.join(rows)}
</div>'''
open('script_check.html', 'w').write(page)
print('script_check.html', len(LINES), 'lines')
