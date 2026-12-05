# Builds artdirection.html: colour script for all 9 scenes + the 4 high-quality sample frames.
# Full-size PNG renders (2160x3840) are produced by render_samples.js into out/ and linked from the page.
import art_studio, art_site, art_street, art_home
from env import DEFS, esc

SAMPLES = [('A', 'ห้องทำงานอินทีเรีย', 'Modern Design Studio · เช้า', art_studio.studio,
            'ครีม ไม้โอ๊ก เขียวเซจ ฟ้า และเทอราคอตตา แสงเช้าจากหน้าต่างเหล็ก ฝ้าระแนงไม้ ผนัง Material Board ชั้นวางตัวอย่างวัสดุและหนังสือ โต๊ะไม้ขาเหล็กมีชิปลามิเนต แบบแปลน และโมเดล'),
           ('B', 'หน้างานบิลท์อิน', 'Condo bedroom mid-install · สาย', art_site.site,
            'ผนังสียูคาลิปตัส ผ้าคลุมพื้นสีฟ้าเทปน้ำเงิน ตู้เสื้อผ้า HMR ที่ประกอบครึ่งเดียว (ขอบเขียวของแกน HMR บานโอ๊ก ลิ้นชักที่ดึงออกมา) เลเซอร์วัดระดับสีแดง ไฟสนามบนขาตั้ง ม้ารองตัด เลื่อยราง สว่าน และกล่องบานพับ'),
           ('C', 'ถนนกรุงเทพฯ', 'Rama 4 rush hour · 07:12', art_street.street,
            'ตึกแถวสีพาสเทล ป้ายร้านภาษาไทย กันสาด สายไฟพันกันบนเสา ต้นจามจุรี ไฟแดงนับถอยหลัง แท็กซี่ชมพู ตุ๊กตุ๊ก รถเมล์ วินมอเตอร์ไซค์ และกระบะของตะวันที่บรรทุกแผ่นไม้ มองจากมอเตอร์ไซค์ที่จอดรอไฟแดง'),
           ('D', 'บ้านที่ตกแต่งเสร็จ', 'The After · บ่ายแก่', art_home.home,
            'ผนังทีวีบิลท์อินเต็มผนัง: แผงไม้วอลนัทร่อง ตู้ลอยสีขาวด้านท็อปหินทราเวอร์ทีน ตู้กระจกโครงโอ๊กมีไฟ LED ช่องโชว์ไฟหลัง มือจับทองเหลือง ไฟหลืบ ม่านโปร่ง โต๊ะกลางหินบนฐานไม้ร่อง เก้าอี้เทอราคอตตา และโซฟาเซจด้านหน้า')]

# colour script: (scene, time, title, mood, light, swatches[5], key gradient[3])
SCRIPT = [
    ('01', '0–14s', 'ออฟฟิศ → บ้านเป็นหนี้ → ฝัน → หน้างาน', 'หวังดี → กังวลแต่อบอุ่น → ฝันหวาน → ตบมุก',
     'แสงเช้าจากหน้าต่าง → โคมไฟอุ่นหนึ่งดวงกับแสงเขียวอมฟ้านอกหน้าต่าง → แสงจ้าโทนพาสเทล → แสงกลางวันจริง',
     ['#f2ebe0', '#cf9f6e', '#9db89a', '#a9d3ea', '#d9774f'], ['#f6efe3', '#e7d3bd', '#bfe3f3']),
    ('02', '14–28s', 'ตื่นตีห้า · ร้านวัสดุ · หน้างานว่างเปล่า', 'รีบเร่ง → รอเก้อ',
     'ฟ้าก่อนรุ่งโทนเขียวอมฟ้ากับไฟถนนพีช → ไฟร้านขาวสะอาด → แดดสายส่องหน้างาน',
     ['#3f6f8a', '#ffe2b8', '#8fc7b5', '#f4f3f0', '#e2604a'], ['#3f6f8a', '#9cc3cf', '#f3eee5']),
    ('03', '28–42s', 'ทำ BOQ ตอนดึก · งบบานปลาย · ร้านวัสดุ', 'มั่นใจ → จุก',
     'โคมไฟโต๊ะอุ่นกับเงาเขียวอมฟ้า (ไม่ดำ) · กราฟิกบนกระดาษครีม',
     ['#ffe7c4', '#3f6b6a', '#9fb5a8', '#b98d5f', '#7fb4e0'], ['#2f5a5c', '#9fb5a8', '#ffe7c4']),
    ('04', '42–56s', 'ลูกค้าถาม 30 วัน · ภาพแยกชิ้นตู้ · โรงงาน', 'งง → ทึ่งกับขั้นตอน',
     'บ้านลูกค้าแสงบ่ายนุ่ม · โรงงานแสงจากสกายไลต์ฟ้าขาว',
     ['#e9f2f6', '#d6b088', '#3f8f74', '#e2604a', '#9aa3ad'], ['#f4efe7', '#e9f2f6', '#d6b088']),
    ('05', '56–69s', 'ทีมช่างรุ่นพ่อ · ลุง…เอ้ย พี่', 'เขินแต่อบอุ่น',
     'แดดบ่ายพีชอ่อนเฉียงเข้าหน้างาน',
     ['#f6c7a6', '#d6e2d4', '#8db596', '#5b6f86', '#2a9d8f'], ['#d6e2d4', '#f6dcc6', '#f3eee5']),
    ('06', '69–85s', 'ขอเบิกล่วงหน้า จันทร์–ศุกร์ · ปฏิทิน · แอปธนาคาร', 'ตลกแบบถูกรุมทึ้ง',
     'กราฟิกเต็มเฟรมบนกระดาษครีม หมึกกรมท่า อุบัติเหตุสีปะการัง',
     ['#f6f1e8', '#23303d', '#e2604a', '#3fae7a', '#a9cbe0'], ['#f6f1e8', '#efe3d2', '#a9cbe0']),
    ('07', '85–97s', 'สายเข้าไม่หยุด · ข้าวกล่องในรถติด · ใบเสนอราคากับแมว', 'วุ่นวาย → เหนื่อยแต่ยังสู้',
     'ถนนพาสเทลยามเช้า → บ้านกลางคืน ไฟอุ่นสองดวงกับเงาฟ้าอมเขียว แมวส้มเป็นจุดสี',
     ['#8ccbef', '#ef6f9a', '#f1e6d0', '#2f5d6e', '#e79a4a'], ['#8ccbef', '#f1e6d0', '#2f5d6e']),
    ('08', '97–110s', 'หนึ่งปีผ่านไป · Before & After', 'ภูมิใจ อิ่มใจ',
     'แดดบ่ายแก่อุ่น ไฟหลืบ LED ไม้วอลนัท หินทราเวอร์ทีน',
     ['#f4eee6', '#8a5a3c', '#e8dccb', '#a9bfa0', '#d27a58'], ['#f4eee6', '#e8dccb', '#d9b88f']),
    ('09', '110–120s', 'เศรษฐีพอเพียง · "ลูกพี่โอนให้สักพัน"', 'มุกจบ แห้ง ๆ',
     'ห้องนอนกลางคืน แสงจอมือถือฟ้าใส โคมข้างเตียงพีช เงาฟ้าอมเขียว',
     ['#23424d', '#ffd8b0', '#8fd3e8', '#f2ebe0', '#e79a4a'], ['#23424d', '#3f6b6a', '#ffd8b0']),
]

def swatch_card(sc):
    n, t, title, mood, light, sw, key = sc
    stops = ''.join(f'<stop offset="{i/2}" stop-color="{c}"/>' for i, c in enumerate(key))
    bars = ''.join(f'<rect x="{i*36}" y="0" width="36" height="22" fill="{c}"/>' for i, c in enumerate(sw))
    return (f'<div class="cs"><svg viewBox="0 0 180 110" class="key"><defs><linearGradient id="k{n}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>'
            f'<rect width="180" height="88" fill="url(#k{n})"/><g transform="translate(0,88)">{bars}</g></svg>'
            f'<div class="csn">SCENE {n} <span>{t}</span></div><div class="cst">{esc(title)}</div>'
            f'<div class="csm">อารมณ์: {esc(mood)}</div><div class="csl">แสง: {esc(light)}</div>'
            f'<div class="hex">{" ".join(sw)}</div></div>')

def build(out='artdirection.html'):
    cs = ''.join(swatch_card(s) for s in SCRIPT)
    samples = ''
    for code, th, en, fn, note in SAMPLES:
        samples += (f'<section class="sample"><div class="frame">{fn()}</div><div class="meta"><div class="code">{code}</div><h3>{esc(th)}</h3><div class="en">{esc(en)}</div>'
                    f'<p>{esc(note)}</p><a class="full" href="out/sample_{code}.jpg" target="_blank">เปิดภาพเต็มขนาด 2160×3840 ↗</a></div></section>')
    html = f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Contractor Survival Guide · Art Direction v2</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Inter:wght@500;600;700&display=swap">
<style>
:root{{--ink:#23303d;--paper:#f6f1e8;--mute:#6b6f76;--line:#e3d9ca;--coral:#e2604a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font-family:'IBM Plex Sans Thai',sans-serif}}
header{{padding:56px 6vw 28px;max-width:1280px;margin:auto}}h1{{font-size:clamp(28px,4vw,46px);margin:0 0 8px;letter-spacing:-.01em}}
.kicker{{font:600 13px Inter,sans-serif;letter-spacing:.14em;color:var(--coral);text-transform:uppercase}}
.lead{{font-size:17px;line-height:1.7;max-width:780px;color:#3b4652}}
.principles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin-top:22px}}
.principles div{{background:#fffdf8;border:1px solid var(--line);border-radius:14px;padding:14px 16px;font-size:14px;line-height:1.6}}
.principles b{{display:block;font-size:15px;margin-bottom:2px}}
h2{{max-width:1280px;margin:40px auto 14px;padding:0 6vw;font-size:24px}}
.script{{max-width:1280px;margin:auto;padding:0 6vw;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}}
.cs{{background:#fffdf8;border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:13px;line-height:1.55}}
.cs .key{{display:block;width:100%}}.cs>div{{padding:0 14px}}.csn{{font:700 12px Inter,sans-serif;letter-spacing:.1em;margin-top:10px}}.csn span{{color:var(--mute);font-weight:500}}
.cst{{font-weight:700;font-size:14px;margin:2px 0 6px}}.csm,.csl{{color:#4a5560}}.hex{{font:500 10.5px Inter,sans-serif;color:var(--mute);padding-bottom:12px!important;margin-top:6px;word-spacing:4px}}
.sample{{max-width:1280px;margin:0 auto 46px;padding:0 6vw;display:grid;grid-template-columns:minmax(300px,600px) 1fr;gap:34px;align-items:start}}
.frame svg{{width:100%;height:auto;display:block;border-radius:10px;box-shadow:0 18px 50px rgba(60,40,30,.18)}}
.meta .code{{font:700 64px Inter,sans-serif;color:var(--line);line-height:1}}.meta h3{{font-size:26px;margin:6px 0 2px}}.meta .en{{font:500 14px Inter,sans-serif;color:var(--mute)}}
.meta p{{font-size:15.5px;line-height:1.75;color:#3b4652}}.full{{display:inline-block;margin-top:6px;padding:10px 16px;border-radius:999px;background:var(--ink);color:#fff;text-decoration:none;font-size:14px}}
.notes{{max-width:1280px;margin:0 auto 70px;padding:0 6vw;font-size:15px;line-height:1.8;color:#3b4652}}
@media (max-width:820px){{.sample{{grid-template-columns:1fr}}}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
<header><div class="kicker">Phase 02 · Art Direction v2 · รออนุมัติ</div><h1>เมื่อชีวิตบังคับให้ผมเป็นผู้รับเหมา</h1>
<p class="lead">ออกแบบฉากใหม่หมดตั้งแต่ระบบ perspective ไม่ได้เอาฉากเดิมมาเปลี่ยนสี ชุดสีเปลี่ยนเป็นครีม ไม้ ฟ้า เขียวธรรมชาติ แล้วใช้สี accent ต่างกันในแต่ละฉาก ตัวละครยังเป็นชุดที่ผ่านแล้ว หน้าตรงอย่างเดียว ด้านล่างคือ Color Script ทั้งเรื่อง ตามด้วยตัวอย่าง 4 ฉากขนาดเต็ม</p>
<div class="principles">
<div><b>สีสดแบบเลือกคู่สี</b>ไม่ได้เร่ง saturation ใช้ครีมกับไม้เป็นฐาน ฟ้าและเขียวให้อากาศ แต่ละฉากมี accent ของตัวเองหนึ่งถึงสองสี</div>
<div><b>กลางคืนต้องมีมิติ</b>ใช้ไฟอุ่นจากแหล่งจริงตัดกับเงาเขียวอมฟ้า ไม่ใช้ดำหรือน้ำเงินทาทั้งภาพ</div>
<div><b>Perspective จริง</b>ทุกชิ้นวางด้วยกล้อง pinhole หน่วยซม. คนสูง 174 ซม. ประตู 205 ซม. ตู้ 240 ซม. สัดส่วนตรงกันทั้งฉาก</div>
<div><b>3 ชั้นภาพ</b>ฉากหน้าเบลอ ฉากกลางคม ฉากหลังมีรายละเอียด มี contact shadow, AO, ลำแสงพร้อมฝุ่น และเกรนฟิล์มบาง ๆ</div>
<div><b>กราฟิกรอบใหม่</b>เป็นแนว editorial บนกระดาษครีม ใช้หมึกกรมท่า เส้นแบบ architectural drawing ทำเป็นภาพแยกชิ้น แผนที่ หรือภาพเปรียบเทียบ ไม่ใช้ dashboard สีมืด</div>
</div></header>
<h2>Color Script · 9 ฉาก</h2><div class="script">{cs}</div>
<h2>ตัวอย่างงานภาพ 4 ฉาก</h2>{samples}
<div class="notes"><b>หมายเหตุสำหรับการตรวจ</b><br>
• ภาพทั้งหมดเป็น SVG เวกเตอร์ เปิดลิงก์ "ภาพเต็มขนาด" เพื่อดู PNG 2160×3840 ตามสเปกคลิป<br>
• ซับในภาพตัวอย่างใช้ทดสอบตำแหน่ง (ราว 74% ของความสูง) และดูว่าอ่านออกบนฉากสีสว่าง บทพากย์และเนื้อเรื่องยังเหมือนเดิม<br>
• ตัวอย่าง D คือฝั่ง After ของ Scene 08 ส่วนฝั่ง Before จะใช้ห้องเดิมในมุมกล้องเดียวกัน<br>
• หลังอนุมัติชุดสีและระดับรายละเอียดนี้แล้ว จะสร้างฉากที่เหลือทั้งหมดและกราฟิกใหม่ด้วยมาตรฐานเดียวกัน</div>
</body></html>'''
    open(out, 'w').write(html)
    return out

if __name__ == '__main__':
    print(build())
