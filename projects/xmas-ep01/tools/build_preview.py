"""Build the Phase 01 preview page: preview/phase01.html (self-contained, for the approval gate).
Needs: out/styleframe-s01-l01.png, out/styleframe-s01-l03.png (remotion still), data/*.json, assets/.
Run: python3 -I tools/build_preview.py
"""
import base64, io, json, pathlib, re
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent

def jpg(path, w=1920, q=80):
    im = Image.open(root/path).convert('RGB')
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

sf1 = jpg('out/styleframe-s01-l01.png')
sf3 = jpg('out/styleframe-s01-l03.png', 1600, 78)
script = json.loads((root/'data/script.json').read_text())
assets = json.loads((root/'data/assets.json').read_text())
tokens = (root/'src/style/tokens.ts').read_text()
def tok(block):
    body = re.search(block + r' = \{(.*?)\}', tokens, re.S).group(1)
    return re.findall(r"(\w+): '(#[0-9a-f]{6})',\s*(?://\s*(.*))?", body)
palette = tok('PALETTE'); semantic = tok('SEMANTIC')

# Xiaoyue model sheet anchor: approved front view + head-unit grid (head = hair top 106 → chin 264)
char_svg = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
HEAD_TOP, CHIN, FEET = 106, 264, 566
unit = CHIN - HEAD_TOP
grid = ''.join(
    f'<line x1="96" x2="344" y1="{HEAD_TOP + i*unit}" y2="{HEAD_TOP + i*unit}" stroke="#c99a4a" stroke-width="1.4" stroke-dasharray="5 5"/>'
    f'<text x="338" y="{HEAD_TOP + i*unit - 6}" fill="#f2c46d" font-size="15" text-anchor="end" font-family="sans-serif">{i}</text>'
    for i in range(4))
grid += f'<line x1="96" x2="344" y1="{FEET}" y2="{FEET}" stroke="#f6a9bf" stroke-width="1.6"/>' \
        f'<text x="102" y="{FEET - 6}" fill="#f6a9bf" font-size="15" font-family="sans-serif">เท้า ≈ {(FEET-HEAD_TOP)/unit:.1f} หัว</text>'
char_svg = char_svg.replace('viewBox="100 50 240 530" width="480" height="1060"',
                            'viewBox="90 50 260 530" class="model"').replace('</svg>', grid + '</svg>')

TREE = '''projects/xmas-ep01/
├─ README.md                 ภาพรวมโปรเจกต์ ขั้นตอน และสถานะการอนุมัติแต่ละ Phase
├─ package.json · tsconfig.json · remotion.config.ts
├─ assets/
│  ├─ reference/             ต้นฉบับที่ผ่านแล้ว (ห้ามแก้มือ)
│  │   ├─ scene01-approved-v5.svg
│  │   └─ scene01-draft-v1.dc.html
│  ├─ characters/xiaoyue/    xiaoyue-front.svg (+ 3/4, side, expressions, mouths ใน Phase 02)
│  ├─ environments/          carousel-park.svg (ห้องนั่งเล่น ร้านทั้ง 4 ใน Phase 03)
│  ├─ props/                 (Phase 04)
│  └─ fx/                    park-overlay.svg (หิมะหน้า แสง เกรน)
├─ data/
│  ├─ script.json            Script Database 85 ประโยค + คำศัพท์ + ควิซ
│  └─ assets.json            Asset Inventory 52 รายการ
├─ public/fonts/             Noto Sans SC · Noto Sans (พินอิน) · Noto Sans Thai
├─ src/
│  ├─ Root.tsx · index.ts    รวม Composition ทั้งหมด
│  ├─ style/tokens.ts        สี ฟอนต์ ขนาดซับ (แก้ที่นี่ที่เดียว)
│  ├─ components/            ParkScene · Subtitle4 · Fonts
│  ├─ compositions/          StyleFrame (Phase 01) → Scene01…Scene08 (Phase 05–07)
│  └─ generated/             ชิ้นส่วน SVG ที่สคริปต์แยกให้ (ห้ามแก้มือ)
├─ tools/                    extract_assets.py · script_db.py · asset_inventory.py · build_preview.py
├─ preview/                  หน้า Preview ของแต่ละ Phase
└─ out/                      ไฟล์เรนเดอร์ (PNG / MP4)'''

DECISIONS = [
 ('สัดส่วนตัวละคร', 'เสี่ยวเยว่ฉบับที่ผ่านแล้วสูงราว 2.9 หัว (วัดจากยอดผมถึงคาง ดูภาพในส่วน Phase 02) ซึ่งใกล้กับสัดส่วนจิบิ แต่สเปกห้ามจิบิ',
  'A: คงไว้ประมาณ 3 หัวแบบนิทานภาพ ให้ทั้งครอบครัวใช้ระบบเดียวกัน · B: ยืดตัวเป็นราว 4–4.5 หัวโดยใช้หัวเดิม'),
 ('พื้นที่ซับ', 'ซับ 4 บรรทัดกินพื้นที่ล่างราว 30% ของจอ ในฉาก 01 ที่ผ่านแล้ว ซับทับช่วงขาของเสี่ยวเยว่ (ดูภาพตัวอย่างสไตล์)',
  'A: ทุกฉากจัดตัวละครให้อยู่เหนือเส้น 70% · B: ปล่อยให้ซับทับขาได้ แต่ห้ามทับหน้าและมือ'),
 ('พนักงานร้าน 店员', 'มีบทพูด 2 ประโยคในฉาก 03A แต่ไม่อยู่ในรายชื่อตัวละคร', 'ขออนุญาตออกแบบเพิ่มเป็นตัวละครรองใน Phase 02'),
 ('อายุของครอบครัว', 'บทระบุอายุเฉพาะเสี่ยวเยว่ (24)', 'ข้อเสนอ: พี่ชาย 27 · น้องชาย 12 · แม่ 50 · พ่อ 53'),
 ('ชุดในแต่ละฉาก', 'ฉาก 02 (วันก่อนคริสต์มาส) และฉาก 01/03 (ข้างนอก/ช็อปปิ้ง) ยังไม่มีชุดกำหนด',
  'A: ทุกคนใส่ชุดคริสต์มาสชุดเดียวทั้งเรื่อง · B: เพิ่มเสื้อโค้ตกับผ้าพันคอตอนอยู่ข้างนอก'),
 ('จุดที่พี่ชายสลับของ (03E) และกล้องถ่ายรูป (07)', 'บทไม่ได้ระบุ', 'ข้อเสนอ: 03E ในห้องนอนพี่ชาย · 07 ใช้มือถือตั้งเวลาบนขาตั้ง'),
]

REFS = [
 ('ตัวละครเสี่ยวเยว่ฉบับล่าสุด (v5)', 'ต้นแบบหลักของซีรีส์', 'ทรงหน้าไข่ ตาโตมีอายไลน์หางเชิด ม่านตาน้ำตาล คิ้วเส้นบาง แก้มแดงวงรี จมูกจุด ปากโค้งเล็ก หูกลมต่อกับหน้า ต่างหูมุก ผมดำยาวไม่มีหน้าม้า เส้นขอบเฉพาะรอบตัว', 'ห้ามเปลี่ยนเอกลักษณ์นี้'),
 ('ฉากสวนสนุก + ม้าหมุน (แบบร่าง)', 'แนวทางฉากเปิดเรื่อง', 'ท้องฟ้ากลางคืนน้ำเงินเข้ม หิมะ ต้นสนหิมะเกาะ หลอดไฟทอง โบแดง holly ชิงช้าสวรรค์ไกล ๆ พื้นผิว gouache กับเกรน', 'ยังไม่ผ่าน: สัดส่วนม้าหมุนเทียบคน มุมมองฐานกับหลังคาไม่ตรงกัน แสงเสาไฟไม่ตกบนตัวละคร (แก้ใน Phase 03)'),
 ('ภาพดวงตาจากช่องอื่น', 'อ้างอิงเทคนิคเท่านั้น', 'ทรงตาอัลมอนด์ อายไลน์บนหนาหางเชิด ม่านตาใหญ่มีประกาย', 'ไม่ลอกตัวละคร ฉาก หรือองค์ประกอบ'),
 ('ภาพสัดส่วนหน้าจากช่องอื่น', 'อ้างอิงเทคนิคเท่านั้น', 'หน้ายาวเรียว ตาอยู่ต่ำกว่ากึ่งกลาง ปากใกล้คาง หูอยู่ระดับตาถึงปาก คอสั้น', 'ไม่ลอกตัวละคร ฉาก หรือองค์ประกอบ'),
]

ANALYSIS = [
 ('รูปทรง', 'เส้นโค้ง Bézier นุ่ม ไม่มีมุมแข็ง ชิ้นส่วนซ้อนกันแบบ cut-out (ผมหน้า → หน้า → ผมหลัง) แทนการต่อรูปเรขาคณิต'),
 ('เส้นขอบ', 'Selective outline: ตัวละครมีเส้นน้ำตาลเข้ม #4a3128 รอบเงาตัว และเส้นบาง 1.8 ที่ขอบหน้ากับหู ภายในตัวแบ่งด้วยสีล้วน (color boundary) ฉากหลังไม่มีเส้นขอบ'),
 ('สี', 'Flat color 2–3 ระดับต่อชิ้น เช่น เสื้อ #7a1e2b / เงา #651823 · ไม่ใช้ไล่เฉดบนตัวละคร ไล่เฉดใช้เฉพาะฟ้า พื้นหิมะ และแสง'),
 ('พื้นผิว', 'ฟิลเตอร์ 5 ชั้นจากไฟล์จริง: gouache (ขอบสั่นแบบสีฝุ่น) · gouacheFine (ของชิ้นเล็ก) · grain (เกรนละเอียดบนตัวละคร) · paper (กระดาษ คูณทั้งภาพ 35%) · blotch (รอยสีด่าง soft-light 50%)'),
 ('แสง', 'แหล่งแสงอุ่นจากหลอดไฟม้าหมุนกับเสาไฟ (radial glow) + vignette ขอบน้ำเงินเข้ม · ต้องคุมไม่ให้ภาพทั้งภาพเหลือง'),
 ('ระยะ', 'Atmospheric perspective: วิวไกลจางและเย็นกว่า (ชิงช้าสวรรค์ ภูเขา) ต้นสนหน้าเข้มกว่า · หิมะหน้ากล้องเบลอ (filter soft) ให้ความชัดตื้น'),
 ('ตัวละครกับฉาก', 'ตัวละครใช้เกรนชุดเดียวกับฉาก และวาดอยู่ใต้เลเยอร์แสง/กระดาษ จึงไม่ดูเป็นสติกเกอร์แปะ'),
]

BRIEFS = [
 ('小月','Xiǎoyuè','เสี่ยวเยว่ · 24 ปี','approved','นางเอก ร่าเริง อยากได้มือถือใหม่ ตลกแบบหน้าตาย ("没有。")',
  'เสื้อไหมพรมเบอร์กันดีลายขาว กระโปรงเอครีม ถุงเท้าขาว บูทน้ำตาล หมวกซานต้า', ['#7a1e2b','#f4ece2','#b8232f','#4a2f22']),
 ('妈妈','Māma','คุณแม่ · เสนอ 50 ปี','todo','อบอุ่น ชอบเครื่องสำอาง ทาลิปแดงเป็นจุดจำ ผมสั้นดัดลอนประบ่า',
  'คาร์ดิแกนไหมพรมชมพูฝุ่นติดกระดุมมุก เสื้อเบลาส์ครีม กระโปรงพลีทยาวสีม่วงหม่น', ['#e8a7b4','#f4ece2','#8a78b8','#b8232f']),
 ('爸爸','Bàba','คุณพ่อ · เสนอ 53 ปี','todo','สุขุม ชอบเครื่องมือช่าง ใส่แว่น หนวดสั้น ยิ้มกว้างแล้วค่อย ๆ หุบได้',
  'เสื้อกั๊กไหมพรมเขียวป่าทับเชิ้ตครีม กางเกงสแล็กน้ำตาล ปากกาเหน็บกระเป๋า', ['#1f4a3a','#f4ece2','#c99a4a','#5a3a2a']),
 ('哥哥','Gēge','พี่ชาย · เสนอ 27 ปี','todo','ขี้เล่น ชอบแกล้ง หน้าเจ้าเล่ห์ คิ้วยกข้างเดียว ปากแหลมยิ้มมุมเดียว',
  'ฮู้ดดี้ม่วงหม่นลายกวางเรนเดียร์เล็ก กางเกงยีนส์เข้ม สนีกเกอร์ขาว (ภายหลังกอดหมีชมพู)', ['#8a78b8','#26345a','#f4ece2','#e8a7b4']),
 ('弟弟','Dìdi','น้องชาย · เสนอ 12 ปี','todo','ร่าเริง ตื่นเต้นง่าย ตาเป็นประกาย ผมกระเซิงชี้',
  'เสื้อสเวตเตอร์แดงคริสต์มาสลายเกล็ดหิมะ ผ้าพันคอลายทางเขียวทอง หมวกไหมพรมมีปอมปอม', ['#b8232f','#1f4a3a','#c99a4a','#f4ece2']),
 ('德尔塔','Dé\'ěrtǎ','เดลต้า · แมว','todo','แมวส้มอ้วนลายทาง ไม่พูด ใช้หน้ากับท่าทาง ชอบนอนในกล่อง',
  'ปลอกคอริบบิ้นแดงกระดิ่งทองเล็ก', ['#e08a3c','#f7e3c4','#b8232f','#c99a4a']),
 ('店员','diànyuán','พนักงานร้านเครื่องมือช่าง','question','ตัวละครรอง พูด 2 ประโยค สุภาพ',
  'เสื้อยืดเทา ผ้ากันเปื้อนช่างสีกรมมีกระเป๋าเครื่องมือ', ['#26345a','#9aa3b5','#c99a4a','#f4ece2']),
]

SHEETS = [
 ('Character Lineup', 'ทุกคนยืนเรียงบนเส้นพื้นเดียวกัน มีเส้นหน่วยหัว แสดงความสูงเทียบกัน แมวสูงไม่เกินเข่า'),
 ('Front / Three-quarter / Side', 'ใช้หัวต้นแบบของเสี่ยวเยว่เป็นโครงหน้า ทุกมุมใช้ชิ้นส่วนชุดเดียวกัน ให้ rig ใน Phase 07 ได้'),
 ('Expression Sheet (8 แบบ)', 'ปกติ · ดีใจ · ตื่นเต้นตาเป็นประกาย · ตกใจ · งง "啊？" · หน้าตาย/อึ้ง · โกรธงอน · เจ้าเล่ห์ (พี่ชาย)'),
 ('Mouth Shape Sheet (8 รูป)', 'ปิด (m b p) · a · o/uo · e · i/ü (zh ch sh) · u · f · พัก — ตั้งตามเสียงจีนกลางสำหรับ Lip Sync'),
 ('Christmas Costume Sheet', 'ชุดคริสต์มาสของทุกคน + ตัวเลือกเสื้อโค้ตตอนอยู่ข้างนอก แสดงคู่สีให้เข้ากันทั้งครอบครัว'),
]

STLAB = dict(approved='ผ่านแล้ว', todo='ข้อเสนอ', question='ต้องตัดสินใจ')
def brief_card(h, p, n, s, per, cos, cols):
    dots = ''.join(f'<span style="background:{c}" title="{c}"></span>' for c in cols)
    return (f'<div class="card"><p class="lab"><span class="zh">{h}</span> · <span class="py">{p}</span> '
            f'<span class="st {s}">{STLAB[s]}</span></p><h3>{n}</h3><p>{per}</p><p><b>ชุด:</b> {cos}</p><p class="dots">{dots}</p></div>')
briefs_html = ''.join(brief_card(*b) for b in BRIEFS)

data = dict(script=script, assets=assets)
H = f'''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>EP.01 Phase 01 — Pre-production</title>
<meta name="claude:search" content="หน้าสรุปงาน Pre-production ของการ์ตูน 2D สอนภาษาจีนตอนคริสต์มาส มีภาพตัวอย่างสไตล์ 4K ที่มีซับสี่บรรทัด คู่มือสีและฟอนต์ ฐานข้อมูลบทพร้อมพินอินและคำอ่านไทย รายการ Asset และแผนออกแบบตัวละคร พื้นหลังน้ำเงินกลางคืนตัวอักษรสีงาช้าง">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@400;600;800&family=Noto+Sans+SC:wght@500;700&family=Noto+Sans:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--bg:#121a33;--bg2:#1a2444;--card:#202b52;--ink:#f4ece2;--mute:#b9b3c9;--gold:#f2c46d;--red:#b8232f;--pink:#f6a9bf;--line:#33406c}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Noto Sans Thai","Noto Sans SC",sans-serif;overflow-x:clip}}
.zh{{font-family:"Noto Sans SC",sans-serif}} .py{{font-family:"Noto Sans",sans-serif}}
header{{padding:28px 20px 8px;max-width:1240px;margin:auto}}
h1{{font-size:clamp(30px,4.4vw,48px);line-height:1.08;margin:6px 0 8px;font-weight:800}}
h2{{font-size:clamp(24px,3vw,34px);line-height:1.15;margin:0 0 14px}}
h3{{font-size:19px;margin:0 0 6px}}
.sub{{color:var(--mute);margin:0}}
.status{{display:inline-block;background:var(--red);color:#fff;border-radius:30px;padding:4px 14px;font-weight:600;font-size:14px}}
.hero{{max-width:1240px;margin:16px auto 0;padding:0 20px}}
.hero img{{width:100%;display:block;border-radius:14px;box-shadow:0 18px 50px rgba(0,0,0,.5)}}
.cap{{color:var(--mute);font-size:14px;margin:8px 2px 0}}
nav{{position:sticky;top:0;z-index:5;background:rgba(18,26,51,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
nav .scroll{{display:flex;gap:6px;max-width:1240px;margin:auto;padding:10px 20px;overflow-x:auto;white-space:nowrap}}
nav a{{flex:none;color:var(--ink);text-decoration:none;padding:6px 12px;border-radius:20px;background:var(--bg2);font-size:14px}}
nav a:hover,nav a:focus-visible{{background:var(--gold);color:#1b1630;outline:none}}
section{{max-width:1240px;margin:auto;padding:44px 20px 8px}}
html{{scroll-padding-top:64px}}
.grid{{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}}
.card{{background:var(--card);border-radius:14px;padding:16px 18px}}
.card p{{margin:4px 0}}
.lab{{color:var(--gold);font-size:13px;font-weight:600}}
.q{{border-left:4px solid var(--gold)}}
.sw{{display:flex;flex-wrap:wrap;gap:10px}}
.sw div{{width:128px}}
.chip{{height:62px;border-radius:10px;border:1px solid rgba(255,255,255,.15)}}
.sw small{{display:block;color:var(--mute);font-size:13px}}
.dots span{{display:inline-block;width:22px;height:22px;border-radius:50%;margin-right:4px;border:1px solid rgba(255,255,255,.2)}}
pre{{background:#0d1328;border-radius:12px;padding:16px;font-size:13px;line-height:1.5;overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--gold);font-weight:600;font-size:13px}}
td.zh{{font-size:19px;white-space:nowrap}}
#st td:nth-child(-n+2),#at td:first-child{{white-space:nowrap}}
.tablewrap{{overflow-x:auto;background:var(--card);border-radius:14px;padding:6px 8px}}
.tools{{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 12px}}
select,input{{font:16px "Noto Sans Thai",sans-serif;background:var(--bg2);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:9px 12px;min-height:44px}}
select:focus-visible,input:focus-visible{{outline:2px solid var(--gold)}}
.st{{display:inline-block;border-radius:20px;padding:1px 10px;font-size:13px;font-weight:600;white-space:nowrap}}
.st.approved{{background:#2f6a46}} .st.draft{{background:#8a6a2a}} .st.todo{{background:#3a4874}} .st.question{{background:var(--red)}}
.bars div{{display:flex;align-items:center;gap:10px;margin:4px 0}}
.bars b{{width:110px;font-weight:600;font-size:14px}}
.bars i{{display:block;height:14px;border-radius:7px;background:var(--gold)}}
.model{{width:100%;max-width:330px;display:block;margin:auto;background:#1b1f2b;border-radius:14px}}
.two{{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));align-items:start}}
.semex{{font-size:26px}}
.big{{font-size:44px;font-weight:800;color:var(--gold);line-height:1}}
footer{{max-width:1240px;margin:auto;padding:40px 20px 60px;color:var(--mute)}}
@media(max-width:600px){{.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.2em}}.stack td::before{{content:attr(data-l);float:inline-start;width:6.8em;margin-inline-start:-7.2em;color:var(--gold);font-size:13px}}td.zh{{white-space:normal}}}}
</style></head><body>
<header>
 <span class="status">Phase 01 · รออนุมัติ</span>
 <h1><span class="zh">圣诞节，你收到了什么礼物？</span><br>Pre-production พร้อมแล้ว รอคุณตัดสินใจ 6 เรื่องก่อนเริ่มวาดตัวละคร</h1>
 <p class="sub">EP.01 คริสต์มาสนี้ ใครได้ของขวัญอะไร? · 3840×2160 · 30 fps · Remotion + React + TypeScript · ความยาวเป้าหมาย 13:40</p>
</header>
<div class="hero"><img src="{sf1}" alt="ภาพตัวอย่างสไตล์ ฉากสวนสนุกคริสต์มาส เสี่ยวเยว่ยืนข้างม้าหมุน มีซับสี่บรรทัดจีน พินอิน คำอ่านไทย และคำแปล">
<p class="cap">ภาพตัวอย่างสไตล์ (Style Frame) เรนเดอร์ด้วย Remotion ที่ 3840×2160 จริง ประกอบจากฉาก ตัวละคร และเลเยอร์แสงที่แยกเป็นชิ้นแล้ว + ระบบซับ 4 บรรทัดกับประโยค S01-L01 ภาพนี้ย่อเหลือ 1920 เพื่อให้หน้าโหลดเร็ว</p></div>
<nav><div class="scroll">
 <a href="#decide">ต้องตัดสินใจ</a><a href="#refs">Reference</a><a href="#style">Art Style</a><a href="#guide">Style Guide</a>
 <a href="#structure">โครงสร้างโปรเจกต์</a><a href="#script">Script Database</a><a href="#assets">Asset Inventory</a><a href="#p2">เตรียม Phase 02</a>
</div></nav>

<section id="decide"><h2>6 เรื่องที่ต้องตัดสินใจก่อนเริ่ม Phase 02</h2>
<div class="grid">{''.join(f'<div class="card q"><h3>{i+1}. {t}</h3><p>{d}</p><p class="lab">{o}</p></div>' for i,(t,d,o) in enumerate(DECISIONS))}</div></section>

<section id="refs"><h2>ศึกษาภาพ Reference: ตัวละครเป็นต้นแบบ ฉากเป็นแนวทาง ภาพช่องอื่นใช้แค่เทคนิค</h2>
<div class="grid">{''.join(f'<div class="card"><p class="lab">{r}</p><h3>{n}</h3><p>{t}</p><p style="color:var(--pink)">{x}</p></div>' for n,r,t,x in REFS)}</div></section>

<section id="style"><h2>วิเคราะห์ Art Style: ความกลมกลืนมาจากเกรนชุดเดียวกันทั้งตัวละครและฉาก</h2>
<div class="tablewrap"><table class="stack"><thead><tr><th>หัวข้อ</th><th>สิ่งที่พบในไฟล์ที่ผ่านแล้ว</th></tr></thead><tbody>
{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a,b in ANALYSIS)}</tbody></table></div></section>

<section id="guide"><h2>Style Guide</h2>
<h3>สีหลักของซีรีส์</h3><p class="sub" style="margin-bottom:12px">7 สีดึงมาจากงานที่ผ่านแล้ว ส่วนชมพูฝุ่นกับม่วงหม่นเป็นสีใหม่ที่เสนอสำหรับของตกแต่งในบ้าน</p>
<div class="sw">{''.join(f'<div><div class="chip" style="background:{h}"></div><b style="font-size:14px">{n}</b><small>{h}</small></div>' for n,h,_ in palette)}</div>

<div class="two" style="margin-top:30px">
<div><h3>ระบบซับ 4 บรรทัด + Semantic Color</h3>
<p>บรรทัด 1 อักษรจีน 112 px (ใหญ่สุด) · บรรทัด 2 พินอิน 60 px มีเครื่องหมายวรรณยุกต์ · บรรทัด 3 คำอ่านไทย 58 px · บรรทัด 4 คำแปลไทยสีขาว 64 px · ทุกภาษาเป็นประโยคเต็มบรรทัดเดียว ขนาดที่ 3840×2160</p>
<p>กลุ่มคำเดียวกันได้สีเดียวกันทั้ง 3 บรรทัดบน และใช้สีเดิมทุกครั้งที่คำนั้นกลับมาในเรื่อง เช่น <span class="zh" style="color:#f6a9bf">喜欢</span> ชมพูเสมอ <span class="zh" style="color:#9edcb0">礼物</span> เขียวเสมอ</p>
<div class="sw">{''.join(f'<div><div class="chip" style="background:{h}"></div><b style="font-size:14px">{n}</b><small>{c}</small></div>' for n,h,c in semantic)}</div>
<p class="cap">ฟอนต์: Noto Sans SC (จีน) · Noto Sans (พินอิน อ่านวรรณยุกต์ชัด) · Noto Sans Thai เก็บไฟล์ไว้ในโปรเจกต์ เรนเดอร์ได้เหมือนเดิมทุกเครื่อง</p></div>
<div><img src="{sf3}" alt="ภาพตัวอย่างซับประโยค S01-L03" style="width:100%;border-radius:12px"><p class="cap">S01-L03: คำว่า 喜欢 กลับมาสองครั้งและได้สีชมพูทั้งสองครั้ง</p></div>
</div>

<div class="grid" style="margin-top:26px">
<div class="card"><h3>ตัวละคร</h3><p>เส้นขอบเฉพาะรอบตัว (#4a3128) · เงา 2–3 ระดับต่อชิ้น · ใช้หัวต้นแบบของเสี่ยวเยว่เป็นโครงหน้าให้ทั้งครอบครัว · แต่ละคนต่างกันที่ทรงผม รูปหน้า และสีชุด</p></div>
<div class="card"><h3>ฉาก</h3><p>ใส่ฟิลเตอร์ gouache กับ paper ทุกฉาก · แสงมาจากแหล่งในฉากเท่านั้น · ฉากหลังจางและเย็นตามระยะ · ฉากในบ้านต้องมีชมพูและม่วง</p></div>
<div class="card"><h3>ห้าม</h3><p>3D · อนิเมะ/มังงะ · ไอคอนเวกเตอร์ · stroke รอบทุกชิ้น · ข้อต่อรูปเรขาคณิตแข็ง ๆ · ลบเกรน · ให้ภาพทั้งภาพออกเหลือง · ซับหรือกราฟิกโผล่มาเฉย ๆ โดยไม่มี transition</p></div>
<div class="card"><h3>คำอ่านไทย</h3><p>วรรณยุกต์ 1 = สามัญ (มา) · 2 = จัตวา (หมา) · 3 = เอก (หม่า) · 4 = โท (ม่า) · พินอินเขียนเสียงที่เปลี่ยนของ 一/不 แบบตำรา HSK แต่ไม่เขียนเสียงที่เปลี่ยนของวรรณยุกต์ 3</p></div>
</div></section>

<section id="structure"><h2>โครงสร้างโปรเจกต์: ทุกชิ้นใช้ซ้ำได้ และแก้ค่าที่ไฟล์เดียว</h2>
<pre>{TREE}</pre>
<p class="cap">ตรวจแล้ว: ติดตั้ง Remotion 4 ได้ ผ่าน typecheck และเรนเดอร์ภาพนิ่ง 4K ได้สองภาพ (ภาพบนสุดกับภาพในส่วน Style Guide) ส่วนวิดีโอยังไม่ได้เรนเดอร์ เพราะยังไม่ถึง Phase นั้น</p></section>

<section id="script"><h2>Script Database: 85 ประโยคตามบทที่อนุมัติ ครบทุกฉาก</h2>
<div class="two" style="margin-bottom:16px"><div class="card"><div class="big" id="cnt"></div><p class="sub">ประโยคพูด + คำศัพท์ 9 คำ รูปประโยค 1 แบบ ประโยคทบทวน 6 ประโยค ควิซ 3 ข้อ</p></div>
<div class="card bars" id="bars"></div></div>
<div class="tools"><select id="fs" aria-label="เลือกฉาก"></select><input id="fq" placeholder="ค้นหา จีน พินอิน หรือไทย" aria-label="ค้นหาประโยค"></div>
<div class="tablewrap"><table class="stack" id="st"><thead><tr><th>ID</th><th>ผู้พูด</th><th>อักษรจีน</th><th>Pinyin</th><th>คำอ่านไทย</th><th>คำแปล</th></tr></thead><tbody></tbody></table></div>
<p class="cap">ฉาก 01 แบ่งกลุ่มคำเพื่อใส่สีไว้ครบแล้ว ฉากอื่นจะแบ่งใน Phase 05 · คำอ่านไทยควรให้ครูภาษาจีนตรวจอีกรอบก่อนพากย์</p></section>

<section id="assets"><h2>Asset Inventory: 52 รายการ ผ่านแล้ว 2 อีก 6 รายการต้องตัดสินใจ</h2>
<div class="tools"><select id="ac" aria-label="เลือกหมวด"></select><select id="as" aria-label="เลือกสถานะ">
<option value="">ทุกสถานะ</option><option value="approved">ผ่านแล้ว</option><option value="draft">มีร่างแล้ว</option><option value="todo">ต้องทำ</option><option value="question">ต้องตัดสินใจ</option></select></div>
<div class="tablewrap"><table class="stack" id="at"><thead><tr><th>ID</th><th>หมวด</th><th>รายการ</th><th>ใช้ในฉาก</th><th>สถานะ</th><th>Phase</th><th>หมายเหตุ</th></tr></thead><tbody></tbody></table></div></section>

<section id="p2"><h2>เตรียม Phase 02: ใช้เสี่ยวเยว่เป็นแกนของทั้งครอบครัว</h2>
<div class="two"><div>{char_svg}<p class="cap">เสี่ยวเยว่มุมหน้าตรงที่ผ่านแล้ว พร้อมเส้นหน่วยหัว (ยอดผมถึงคาง) ตัวสูงราว 2.9 หัว ตัวเลขนี้เป็นที่มาของคำถามข้อ 1</p></div>
<div><h3>แผ่นงานที่จะทำใน Phase 02</h3>
{''.join(f'<div class="card" style="margin-bottom:10px"><b>{a}</b><p>{b}</p></div>' for a,b in SHEETS)}</div></div>
<h3 style="margin-top:26px">ข้อเสนอตัวละคร (รออนุมัติ ยังไม่ได้วาด)</h3>
<div class="grid">{briefs_html}</div>
</section>
<footer>ขั้นต่อไป: เมื่อคุณอนุมัติ Phase 01 และตอบ 6 ข้อด้านบนแล้ว จะเริ่ม Phase 02 โดยทำ Character Lineup ก่อน แล้วรอตรวจทีละแผ่น</footer>

<script>
{{
const D={json.dumps(data, ensure_ascii=False)};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const L=D.script.lines, SP=D.script.speakers;
document.getElementById('cnt').textContent=L.length+' ประโยค';
const by={{}};L.forEach(l=>by[l.speaker]=(by[l.speaker]||0)+1);
const mx=Math.max(...Object.values(by));
document.getElementById('bars').innerHTML='<p class="lab" style="margin:0 0 6px">จำนวนประโยคต่อผู้พูด</p>'+Object.entries(by).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`<div><b><span class="zh">${{esc(SP[k].hanzi)}}</span> ${{esc(SP[k].thai)}}</b><i style="width:${{v/mx*60}}%"></i><span>${{v}}</span></div>`).join('');
const fs=document.getElementById('fs'),fq=document.getElementById('fq');
const scenes=[...new Set(L.map(l=>l.scene))];
fs.innerHTML='<option value="">ทุกฉาก</option>'+scenes.map(s=>`<option>${{esc(s)}}</option>`).join('');
const SEM={{{','.join(f'{n}:"{h}"' for n,h,_ in semantic)}}};
const col=(l,f,sep)=>l.segments?l.segments.map(s=>`<span style="color:${{SEM[s.color]}}">${{esc(s[f])}}</span>`).join(sep):esc(l[f]);
const drawS=()=>{{const s=fs.value,q=fq.value.trim().toLowerCase();
 document.querySelector('#st tbody').innerHTML=L.filter(l=>(!s||l.scene===s)&&(!q||[l.hanzi,l.pinyin,l.thai_phonetic,l.thai].join(' ').toLowerCase().includes(q))).map(l=>
 `<tr><td>${{esc(l.id)}}</td><td><span class="zh">${{esc(l.speaker_hanzi)}}</span></td><td class="zh">${{col(l,'hanzi','')}}</td><td class="py">${{col(l,'pinyin',' ')}}</td><td>${{col(l,'thai_phonetic',' ')}}</td><td>${{esc(l.thai)}}</td></tr>`).join('');}};
fs.addEventListener('change',drawS);fq.addEventListener('input',drawS);drawS();
const A=D.assets,ac=document.getElementById('ac'),as=document.getElementById('as');
ac.innerHTML='<option value="">ทุกหมวด</option>'+[...new Set(A.map(a=>a.category))].map(c=>`<option>${{esc(c)}}</option>`).join('');
const SL={{approved:'ผ่านแล้ว',draft:'มีร่างแล้ว',todo:'ต้องทำ',question:'ต้องตัดสินใจ'}};
const drawA=()=>{{document.querySelector('#at tbody').innerHTML=A.filter(a=>(!ac.value||a.category===ac.value)&&(!as.value||a.status===as.value)).map(a=>
 `<tr><td>${{esc(a.id)}}</td><td>${{esc(a.category)}}</td><td>${{esc(a.name)}}</td><td>${{esc(a.scenes)}}</td><td><span class="st ${{esc(a.status)}}">${{SL[a.status]}}</span></td><td>${{esc(a.phase)}}</td><td>${{esc(a.note)}}</td></tr>`).join('');}};
ac.addEventListener('change',drawA);as.addEventListener('change',drawA);drawA();
const lab=()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i++;c.dataset.l=c.closest('table').querySelector('thead tr').cells[i]?.textContent||''}}}};lab();
const mo=new MutationObserver(lab);mo.observe(document.body,{{childList:true,subtree:true}});
}}
</script></body></html>'''
out = root/'preview/phase01.html'; out.parent.mkdir(exist_ok=True); out.write_text(H)
print(out, len(H)//1024, 'KB')
