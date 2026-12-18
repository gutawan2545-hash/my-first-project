"""สร้าง preview/phase02.html: Phase 02 แผ่นที่ 1 (Character Lineup) + บันทึกการตัดสินใจ
ต้องเรนเดอร์ out/phase02-01-lineup.png ก่อน (npm run still:lineup)"""
import base64, io, json, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = ROOT / "out/phase02-01-lineup.png"
im = Image.open(src).convert("RGB").resize((2560, 1440), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, "JPEG", quality=88)
lineup = base64.b64encode(buf.getvalue()).decode()

def jpeg(path, w=2560):
    im = Image.open(path).convert("RGB"); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88); return base64.b64encode(b.getvalue()).decode()
looks_xy = jpeg(ROOT / "out/phase02-02-looks-xy.png")
looks_cast = jpeg(ROOT / "out/phase02-02-looks-cast.png")
expr = {n: jpeg(ROOT / f"out/phase02-03-expr-{n}.png") for n in ("xy", "family", "others")}
costume = jpeg(ROOT / "out/phase02-05-costume-out.png")
mouths = {n: jpeg(ROOT / f"out/phase02-04-mouths-{n}.png") for n in ("xy", "cast")}
skirt_fix = jpeg(ROOT / "assets/reference/fix-skirt-clip-before-after.png", 1220)
VIS = json.loads((ROOT / "data/visemes.json").read_text())
vrows = "".join(f"<tr><td>{v['label']}</td><td>{v['pinyin']}</td></tr>" for v in VIS.values())

assets = json.loads((ROOT / "data/assets.json").read_text())
items = assets["items"] if isinstance(assets, dict) else assets
chars = [a for a in items if a["id"].startswith("CH-") or a["id"].startswith("CO-")]

DECISIONS = [
    ("สัดส่วนตัวละคร", "คงไว้ราว 2.9 หัว ตามเสี่ยวเยว่ที่ผ่านแล้ว"),
    ("พื้นที่ซับ", "แบบ A: ตัวละครอยู่เหนือเส้น 70% ของความสูงจอ ซับ 4 บรรทัดอยู่ใต้เส้นนั้น"),
    ("พนักงานร้าน 店员", "เพิ่มเป็นตัวละคร (ฉาก 03A)"),
    ("อายุครอบครัว", "พี่ชาย 27 · น้องชาย 12 · แม่ 50 · พ่อ 53"),
    ("ชุด", "แบบ B: เพิ่มเสื้อโค้ทและผ้าพันคอเมื่ออยู่นอกบ้าน"),
    ("ฉาก 03E", "พี่ชายสลับของขวัญในห้องนอนของตัวเอง"),
    ("ฉาก 07", "ถ่ายรูปครอบครัวด้วยมือถือตั้งเวลาบนขาตั้ง"),
    ("ส่วนสูง", "ผู้ใหญ่ทุกคนสูงเท่าเสี่ยวเยว่ (2.9 หัว) ยกเว้นน้องชาย (2.3 หัว) และแมว (ไม่เกินเข่า)"),
    ("สีผม", "ทุกคนผมสีดำ รวมถึงคุณแม่ (เอาผมขาวที่ขมับของคุณพ่อออกแล้ว)"),
]

NEXT = [
    ("2", "Turnaround: หน้าตรง / 3/4 / ด้านข้าง ของทุกตัว"),
    ("3", "Expression: ดีใจ ตกใจ สงสัย ผิดหวัง เขิน ยิ้มเยาะ ฯลฯ"),
    ("4", "Mouth Shape: ปากสำหรับลิปซิงก์ภาษาจีน"),
    ("5", "Christmas Costume: ชุดในบ้าน + โค้ท/ผ้าพันคอ (แบบ B)"),
]

rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in DECISIONS)
nxt = "".join(f"<li><b>แผ่น {n}</b> {t}</li>" for n, t in NEXT)
arows = "".join(
    f"<tr><td><code>{a['id']}</code></td><td>{a.get('name','')}</td>"
    f"<td><span class='st {a.get('status','')}'>{a.get('status','')}</span></td></tr>"
    for a in chars)

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 02 — Character Design</title>
<style>
:root{{--bg:#141a2e;--card:#1d2540;--ink:#eef1f6;--mute:#a9b1c9;--pink:#e8a7b4;--purple:#8a78b8;--gold:#c99a4a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Noto Sans Thai","IBM Plex Sans Thai",system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:32px 20px 60px}}
h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:20px;margin:36px 0 12px;color:var(--pink)}}
.sub{{color:var(--mute)}}
.badge{{display:inline-block;background:var(--purple);color:#fff;border-radius:99px;padding:2px 12px;font-size:13px;margin-left:8px;vertical-align:middle}}
figure{{margin:20px 0 0;background:#000;border-radius:12px;overflow:hidden}}
figure img{{display:block;width:100%;height:auto}}
figcaption{{padding:10px 14px;background:var(--card);color:var(--mute);font-size:14px}}
table{{width:100%;border-collapse:collapse;background:var(--card);border-radius:10px;overflow:hidden}}
td,th{{padding:9px 12px;border-bottom:1px solid #2a3355;text-align:left;vertical-align:top}}
td:first-child{{white-space:nowrap;color:var(--gold);width:1%}}
.wrap{{overflow-x:auto}}
.st{{font-size:12px;padding:1px 8px;border-radius:99px;background:#33405f}}
.st.approved{{background:#2f6b4f}} .st.draft{{background:#6b4a8a}} .st.question{{background:#8e1b24}}
ul{{padding-left:20px}} li{{margin:4px 0}}
.ask{{margin-top:36px;padding:16px 18px;border:1px solid var(--purple);border-radius:12px;background:#221b3a}}
@media (max-width:600px){{td:first-child{{white-space:normal}}}}
</style></head><body><main>
<h1>EP.01 · Phase 02 แผ่นที่ 5: Christmas Costume <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h1>
<div class="sub">ชุดนอกบ้านแบบ B: ใส่โค้ตกับผ้าพันคอทับชุดคริสต์มาสในบ้านที่ผ่านแล้ว (ชุดในบ้านดูแผ่นที่ 1) · เรนเดอร์จริงจาก Remotion (<code>CostumeOut</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{costume}" alt="ชุดนอกบ้านของเสี่ยวเยว่ น้องชาย คุณแม่ คุณพ่อ และพี่ชาย"></figure>
<h2>ใครใส่ชุดไหน ฉากไหน</h2>
<div class="wrap"><table>
<tr><td>ชุดนอกบ้าน (โค้ต + ผ้าพันคอ)</td><td>S01 เสี่ยวเยว่กับน้องชาย · S03A เสี่ยวเยว่ที่ร้าน · S03B น้องชาย · S03C คุณแม่ · S03D คุณพ่อ</td></tr>
<tr><td>ชุดคริสต์มาสในบ้าน (แผ่นที่ 1)</td><td>S02 และ S04–S07 · S03E พี่ชายในห้องนอน · S08 เสี่ยวเยว่</td></tr>
<tr><td>พนักงานร้าน</td><td>ชุดผ้ากันเปื้อนเดิม เพราะอยู่ในร้าน</td></tr>
<tr><td>พี่ชาย</td><td>ในบทไม่ได้ออกนอกบ้าน ทำโค้ตไว้สำรอง</td></tr>
</table></div>
<p class="sub">เปิดหน้าโค้ตให้เห็นลายเสื้อไหมพรมคริสต์มาสตรงกลาง · หมวกและที่คาดผมคริสต์มาสยังอยู่ · เสื้อผ้าทุกชิ้นเป็นบล็อกสี 2–3 ระดับ มีเม็ดเกรน ไม่มีเส้นรอบทุกชิ้น · แก้ตามที่ขอ (รอบ 2): โค้ตเสี่ยวเยว่เป็นสีขาว (ผ้าพันคอเปลี่ยนเป็นแดงแถบขาวเพื่อไม่ให้กลืนกับโค้ต) · โค้ตคุณแม่เป็นสีดำ · คุณพ่อถอดที่คาดเขากวางเมื่ออยู่นอกบ้าน (ในบ้านยังใส่เหมือนเดิม)</p>
<div class="ask"><b>Phase 02 อนุมัติครบทั้ง 5 แผ่นแล้ว</b> · ขั้นต่อไป Phase 03 Environment Design</div>

<h2 style="margin-top:56px">แผ่นที่ 4: Mouth Shapes <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">รูปปากสำหรับลิปซิงก์ภาษาจีน 9 แบบ · หน้าตรง เปลี่ยนแค่ปาก · เรนเดอร์จริงจาก Remotion (<code>MouthsXY</code>, <code>MouthsCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{mouths['xy']}" alt="รูปปาก 9 แบบของเสี่ยวเยว่"></figure>
<figure><img src="data:image/jpeg;base64,{mouths['cast']}" alt="รูปปาก 9 แบบของทุกตัวที่พูด"><figcaption>แมวไม่พูด จึงไม่มีรูปปากชุดนี้</figcaption></figure>
<h2>เสียงพินอินที่ใช้แต่ละรูปปาก</h2>
<div class="wrap"><table>{vrows}</table></div>
<p class="sub">ช่องปาก ฟัน และลิ้นถูกตัดให้อยู่ในรูปปากเสมอ · สีปากตามแต่ละคน (คุณแม่ใช้สีลิปเดิม คุณพ่อมีหนวดทับ) · ใช้ร่วมกับสีหน้าแผ่นที่ 3 และการหันนิดแผ่นที่ 2 ได้ · ตอนทำแอนิเมชันจะสลับรูปปากตามเสียงพากย์ทีละพยางค์</p>
<h2>แก้บั๊กเล็กที่เจอระหว่างทำ (กระทบงานที่ผ่านแล้ว 1 จุด)</h2>
<p class="sub">ตัวช่วยยืดตัวละครอ่านชื่อชิ้นส่วนผิด ทำให้การตัดขอบบางชิ้นไม่ทำงาน แก้แล้ว ผลที่เห็นคือกระโปรงลายสก็อตของคุณแม่บานเต็มทรงตามเส้นขอบแล้ว (ซ้าย: เดิม · ขวา: ใหม่) ส่วนตาของคุณพ่อและพนักงานต่างกันไม่กี่พิกเซล มองไม่เห็น · ถ้าอยากได้แบบเดิมบอกได้เลย</p>
<figure style="max-width:610px"><img src="data:image/jpeg;base64,{skirt_fix}" alt="กระโปรงคุณแม่ก่อนและหลังแก้"></figure>


<h2 style="margin-top:56px">แผ่นที่ 3: Expressions <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">หน้าตรงอย่างเดียว · เปลี่ยนแค่ตา คิ้ว ปาก และแก้ม · เรนเดอร์จริงจาก Remotion (<code>ExprXY</code>, <code>ExprFamily</code>, <code>ExprOthers</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{expr['xy']}" alt="สีหน้า 7 แบบของเสี่ยวเยว่"><figcaption>ช่องแรก "ปกติ" คือฉบับที่ผ่านแล้ว ไม่แก้</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{expr['family']}" alt="สีหน้าของคุณพ่อ คุณแม่ พี่ชาย"></figure>
<figure><img src="data:image/jpeg;base64,{expr['others']}" alt="สีหน้าของน้องชาย พนักงานร้าน และแมว"><figcaption>แมวไม่พูด แสดงอารมณ์ด้วยตา เปลือกตา และปากเท่านั้น</figcaption></figure>
<h2>7 สีหน้าที่ใช้ในเรื่อง</h2>
<div class="wrap"><table>
<tr><td>ปกติ</td><td>ฉบับที่ผ่านแล้วของแต่ละตัว</td></tr>
<tr><td>ดีใจ</td><td>ตาเปิด คิ้วยกนิด ปากอ้ายิ้มเห็นลิ้น · ตอนได้ของขวัญ</td></tr>
<tr><td>ตกใจ</td><td>ตาโตขึ้น ตาดำเล็กลง คิ้วยกสูง ปากรูปตัว O · ตอนแกะกล่องเจอของผิดคาด</td></tr>
<tr><td>สงสัย</td><td>คิ้วข้างหนึ่งต่ำ อีกข้างยก ตาเหลือบ ปากเบี้ยว · ตอนถามว่าใครให้อะไร</td></tr>
<tr><td>ผิดหวัง</td><td>เปลือกตาตก คิ้วหัวตั้ง ปากคว่ำ · ตอนของขวัญถูกสลับ</td></tr>
<tr><td>เขิน / ซึ้ง</td><td>ตาหลับยิ้ม แก้มแดงขึ้นมีขีดเขิน ปากยิ้มเล็ก · ตอนได้ของที่ชอบหรือขอบคุณ</td></tr>
<tr><td>เจ้าเล่ห์</td><td>เปลือกตาครึ่ง คิ้วยกข้างเดียว ยิ้มมุมปาก · ตอนพี่ชายแกล้งสลับของขวัญ</td></tr>
</table></div>
<p class="sub">คุณพ่อมีหนวดและแว่นทุกสีหน้า คุณแม่ใช้สีลิปเดิม · ทุกสีหน้าใช้ร่วมกับการหันนิดหรือกรอกตาจากแผ่นที่ 2 ได้</p>


<h2 style="margin-top:56px">แผ่นที่ 2: Look Poses (หน้าตรงอย่างเดียว) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">แทน Turnaround ตามคำสั่ง: ไม่ทำมุม 3/4 และด้านข้าง · เรนเดอร์จริงจาก Remotion (<code>LooksXY</code>, <code>LooksCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{looks_xy}" alt="เสี่ยวเยว่ 5 ท่ามอง">
<figcaption>เส้นประชมพู = กึ่งกลางหน้าเดิม ใช้ดูว่าหน้าขยับไปเท่าไร · ตัว ผม หมวก และรูปหน้าอยู่กับที่ทุกช่อง</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{looks_cast}" alt="ตัวละครทั้งหมด หันซ้ายนิด หน้าตรง หันขวานิด">
<figcaption>ใช้ค่าขยับชุดเดียวกันทุกตัว (แมวใช้ค่าที่ย่อตามขนาดหน้า) · ทุกตัวกรอกตาอย่างเดียวได้ด้วย</figcaption></figure>
<h2>ขยับเท่าไร (หน่วยเดียวกับตัวละคร หัวสูง 158)</h2>
<ul>
<li><b>หันนิด:</b> ตาและคิ้ว 5 · จมูก 6.5 · ปาก 5.5 · แก้ม 4 ไปทางที่มอง · หูขยับสวนทาง 3 (ทำให้ดูเหมือนหัวหมุนนิดเดียว) · ตาดำมองไปทางเดียวกัน</li>
<li><b>กรอกตา:</b> ขยับแค่ตาดำกับจุดประกายในตา 2.8 ทุกอย่างอยู่ที่เดิม</li>
<li>ค่าเป็นตัวเลขต่อเนื่อง ตอนทำแอนิเมชันเลื่อนจาก 0 ไปซ้ายหรือขวาได้นุ่ม ๆ และใช้ครึ่งค่าได้ถ้าอยากให้ขยับน้อยกว่านี้</li>
<li>ที่ค่า 0 ภาพตรงกับฉบับที่ผ่านแล้วทุกจุด (สคริปต์ตรวจให้ทุกครั้ง)</li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 1: Character Lineup</h2>
<h1 style="display:none">EP.01 · Phase 02 แผ่นที่ 1: Character Lineup <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h1>
<div class="sub">圣诞节，你收到了什么礼物？ · เรนเดอร์จริงจาก Remotion (<code>CharacterLineup</code>, 3840×2160) ย่อแสดงผลที่ 2560 px</div>

<figure><img src="data:image/jpeg;base64,{lineup}" alt="Character lineup ของ EP.01 ทั้ง 7 ตัว">
<figcaption>เส้นประแนวนอน = หน่วยหัวของเสี่ยวเยว่ · เส้นประชมพู = ระดับเข่าเสี่ยวเยว่ (แมวต้องไม่สูงเกิน) · เสี่ยวเยว่คือตัวที่ผ่านแล้ว ตัวอื่นใช้หน้า ตา และลายเส้นชุดเดียวกัน</figcaption></figure>

<h2>รอบ 2: ชุดธีมคริสต์มาส (แก้ตามที่ไม่อนุมัติชุดรอบแรก)</h2>
<div class="wrap"><table>
<tr><td>คุณพ่อ</td><td>เสื้อไหมพรมคริสต์มาสสีเขียว แถบลายต้นสนและฟันปลาแดง เกล็ดหิมะ คอและปลายแขนแดง · ที่คาดผมเขากวางเรนเดียร์</td></tr>
<tr><td>คุณแม่</td><td>เสื้อไหมพรมสีชมพู แถบลายนอร์ดิกแดงเขียว เข็มกลัดใบฮอลลี่ · กระโปรงจีบลายสก็อตแดงเขียว · กิ๊บฮอลลี่ที่ผม</td></tr>
<tr><td>พี่ชาย</td><td>เสื้อไหมพรมสีน้ำเงินลายหน้ากวางเรนเดียร์จมูกแดงตัวใหญ่กลางอก (สไตล์ ugly Christmas sweater) แถบต้นสนด้านล่าง</td></tr>
<tr><td>เสี่ยวเยว่</td><td>คงเดิม (ผ่านแล้ว)</td></tr>
<tr><td>น้องชาย</td><td>เสื้อไหมพรมแดงลายเกล็ดหิมะกับผ้าพันคอเดิม · เพิ่มหมวกเอลฟ์สีเขียวขอบแดง มีกระดิ่งทองที่ปลาย</td></tr>
<tr><td>พนักงานร้าน</td><td>เสื้อยืดเขียว ผ้ากันเปื้อนสีแดงขอบครีม ป้ายชื่อทองกับใบฮอลลี่ · หมวกซานต้า</td></tr>
<tr><td>แมวเดลต้า</td><td>ปลอกคอแดงกระดิ่งทองเดิม · เพิ่มหมวกซานต้าจิ๋ว (ตัวแมวยังต่ำกว่าเส้นเข่า มีแค่ปลายหมวกที่เลยขึ้นไป)</td></tr>
</table></div>
<p class="sub">โทนสีใช้แดงคริสต์มาส เขียวป่าสน ทอง ครีม มีชมพูที่คุณแม่ ส่วนม่วงจะใส่ในฉากและกราฟิกแทน เพราะเปลี่ยนเสื้อพี่ชายเป็นสีน้ำเงินตามคำสั่ง ฉบับรอบแรกสำรองไว้แล้ว</p>

<h2>คงไว้จากรอบก่อน</h2>
<ul>
<li>คุณพ่อ คุณแม่ พี่ชาย และพนักงานร้าน สูง 2.9 หัว เท่าเสี่ยวเยว่ เท้าอยู่บนเส้นพื้นเดียวกัน</li>
<li>น้องชาย 2.3 หัว · แมวเดลต้าสูงต่ำกว่าเส้นเข่า</li>
<li>ผมทุกคนเป็นสีดำโทนเดียวกับเสี่ยวเยว่ คุณแม่ผมดำ คุณพ่อไม่มีผมขาวที่ขมับ หนวดสีดำ</li>
</ul>

<h2>บันทึกการตัดสินใจจาก Phase 01</h2>
<div class="wrap"><table>{rows}</table></div>
<p class="sub">คำถามที่ยังเปิดอยู่ 1 ข้อ: <b>CH-EX ตัวประกอบฉากหลัง</b> (คนเดินในสวนสนุก ลูกค้าในร้าน) จะถามตอนทำ Phase 03 ฉาก</p>

<h2>รายการตัวละครและชุดใน Asset Inventory</h2>
<div class="wrap"><table><tr><th>ID</th><th>รายการ</th><th>สถานะ</th></tr>{arows}</table></div>

<h2>แผ่นถัดไปของ Phase 02 (ยังไม่เริ่ม)</h2>
<ul>{nxt}</ul>

<div class="ask"><b>อนุมัติแล้ว</b> (เปลี่ยนเสื้อพี่ชายเป็นสีน้ำเงิน) · กำลังทำแผ่นที่ 2 Turnaround</div>
</main></body></html>"""

out = ROOT / "preview/phase02.html"
out.write_text(html, encoding="utf-8")
print(out, len(html) // 1024, "KB", len(chars), "asset rows")
