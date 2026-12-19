"""สร้าง preview/phase04.html: Phase 04 Prop Design (ทีละแผ่น รออนุมัติทีละแผ่น)
ต้องเรนเดอร์ก่อน: npm run still:props-gifts, still:props-boxes, still:props-food, still:props-set และ render:carousel-spin (คัดลอกไป preview/carousel-spin.mp4)"""
import base64, io, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent

def jpeg(path, w=2560):
    im = Image.open(path).convert("RGB"); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88); return base64.b64encode(b.getvalue()).decode()

gifts = jpeg(ROOT / "out/phase04-01-gifts.png")
gifts_scale = jpeg(ROOT / "out/phase04-01-gifts-scale.png")
boxes = jpeg(ROOT / "out/phase04-02-boxes.png")
boxes_scale = jpeg(ROOT / "out/phase04-02-boxes-scale.png")
food = jpeg(ROOT / "out/phase04-03-food.png")
food_scale = jpeg(ROOT / "out/phase04-03-food-scale.png")
car = jpeg(ROOT / "out/phase04-04-carousel.png")
car_layers = jpeg(ROOT / "out/phase04-04-carousel-layers.png")
decor = jpeg(ROOT / "out/phase04-04-decor.png")

SHEETS = [
    ("แผ่นที่ 1", "ของขวัญหลัก: PR-PHONE-NEW, PR-PHONE-BOX, PR-SOAP, PR-LIPSTICK, PR-BEAR, PR-DRILL, PR-SOCKS", "อนุมัติแล้ว"),
    ("แผ่นที่ 2", "กล่องและการจับฉลาก: PR-GIFT (กล่อง 1–5), PR-NESTBOX, PR-CATBOX, PR-LOTS, PR-BAGS", "อนุมัติแล้ว"),
    ("แผ่นที่ 3", "ของกินและของใช้: PR-DRINK, PR-CUP-S07 + เค้ก, PR-CAMERA, PR-MONEY", "อนุมัติแล้ว"),
    ("แผ่นที่ 4", "ของชิ้นใหญ่และของตกแต่ง: PR-CAROUSEL (แยกชิ้นหมุนได้), PR-TREE, PR-DECOR", "อนุมัติแล้ว"),
]
rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in SHEETS)

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 04 — Prop Design</title>
<style>
:root{{--bg:#141a2e;--card:#1d2540;--ink:#eef1f6;--mute:#a9b1c9;--pink:#e8a7b4;--purple:#8a78b8;--gold:#c99a4a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Noto Sans Thai","IBM Plex Sans Thai",system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:32px 20px 60px}}
h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:20px;margin:36px 0 12px;color:var(--pink)}}
.sub{{color:var(--mute);font-size:14px}}
.badge{{display:inline-block;background:var(--purple);color:#fff;border-radius:99px;padding:2px 12px;font-size:13px;margin-left:8px;vertical-align:middle}}
figure{{margin:20px 0;background:#000;border-radius:12px;overflow:hidden}} figure img{{display:block;width:100%;height:auto}}
figcaption{{padding:8px 14px;font-size:13px;color:var(--mute);background:var(--card)}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;background:var(--card);border-radius:12px;overflow:hidden}}
td{{padding:8px 12px;border-top:1px solid #2a3354;vertical-align:top}} td:first-child{{white-space:nowrap;color:var(--gold)}}
code{{background:#26304f;padding:1px 6px;border-radius:5px;font-size:13px}}
ul{{padding-left:20px}} li{{margin:4px 0}}
.badge.ok{{background:#3f8a5a}} h3{{font-size:17px;margin:20px 0 8px;color:var(--pink)}} .note{{color:var(--gold);font-size:14px}}
.mini{{margin:8px 0;font-size:14px}} .mini td:first-child{{white-space:normal}}
.ask{{margin-top:36px;padding:16px 18px;border:1px solid var(--purple);border-radius:12px;background:#221b3a}}
</style></head><body><main>
<h1>EP.01 · Phase 04 Prop Design <span class="badge ok">อนุมัติครบ 4 แผ่น</span></h1>
<div class="ask" style="border-color:#3f8a5a;background:#183526;margin:12px 0 24px"><b>Phase 04 อนุมัติครบทั้ง 4 แผ่นแล้ว</b> · ต่อไป Phase 05 Storyboard</div>
<h2>แผ่นที่ 4: ม้าหมุน ต้นคริสต์มาส และของตกแต่ง <span class="badge ok">อนุมัติแล้ว</span></h2>
<div class="sub">เรนเดอร์จริงจาก Remotion (<code>PropsCarousel</code>, <code>PropsCarouselLayers</code>, <code>PropsDecor</code> ที่ 3840×2160 และ <code>PropsCarouselSpin</code>) · แผ่นสุดท้ายของ Phase 04</div>
<figure><video src="carousel-spin.mp4" autoplay loop muted playsinline style="display:block;width:100%;height:auto"></video><figcaption>ทดสอบหมุนจริง 4.5 วินาที เล่นวนซ้ำ (วิดีโอย่อขนาดเพื่อให้โหลดเร็ว) · หมุนครบ 120° ภาพกลับมาตรงเดิมพอดี ต่อกันได้ไม่สะดุด</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{car}" alt="ม้าหมุนประกอบครบและ 4 จังหวะการหมุน"><figcaption>ประกอบครบ และ 4 จังหวะของการหมุน</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{car_layers}" alt="ม้าหมุนแยก 7 ชั้น"><figcaption>แยก 7 ชั้น บอกว่าชั้นไหนหมุน ชั้นไหนอยู่กับที่</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{decor}" alt="ต้นคริสต์มาสและของตกแต่ง"><figcaption>ต้นคริสต์มาส (สภาพ S04 มีกล่อง 1–5) และของตกแต่ง 9 แบบ</figcaption></figure>
<h2>ในแผ่นนี้มีอะไร</h2>
<ul>
<li><b>ม้าหมุน (PR-CAROUSEL, S01, S08):</b> หน้าตาเดียวกับม้าหมุนในฉากสวนสนุกที่ผ่านแล้ว แต่ทำใหม่ให้หมุนได้จริง
  <ul>
  <li>ม้า 9 ตัว สีครีม ชมพู ม่วงลาเวนเดอร์ วนรอบเสากลาง ขยับขึ้นลงสลับกัน</li>
  <li>ม้าแถวหลังเล็กลงและมืดลง และผ่านไปด้านหลังเสากลาง ม้าที่อยู่ข้าง ๆ จะแคบลงเหมือนกำลังเลี้ยวโค้ง</li>
  <li>หลังคาลายทาง ระบายใต้หลังคา และพื้นหมุนไปพร้อมกัน ไฟที่ขอบวิ่งเป็นจังหวะ ธงบนยอดสะบัด</li>
  <li>แยกเป็น 7 ชั้น ตอนทำ S01 จะใช้ตัวนี้แทนม้าหมุนที่วาดนิ่งอยู่ในฉาก ส่วนไฟล์ฉากสวนสนุกที่ผ่านแล้วไม่ได้แก้</li>
  </ul></li>
<li><b>ต้นคริสต์มาส (PR-TREE, S02, S04–S07):</b> ใช้ต้นเดียวกับในห้องนั่งเล่นที่ผ่านแล้ว ไม่ได้วาดใหม่ · ภาพนี้คือสภาพ S04 ที่มีกล่อง 1–5 วางอยู่ใต้ต้น หลังแกะของขวัญแล้วจะเอากล่องออกทีละใบตามฉาก</li>
<li><b>ของตกแต่ง (PR-DECOR):</b> พวงมาลัยสน ลูกบอล 4 สี (แดง ทอง ชมพู ม่วง) ดาวยอดต้น โบแดงกับโบชมพู ริบบิ้นม่วงกับสายลูกปัดทอง ใบฮอลลี่ สายไฟประดับ ถุงเท้าแขวน 5 ใบกับถุงเท้าเล็กของเดลต้า และพวงหรีด · แบบและสีตรงกับของในห้องนั่งเล่นที่ผ่านแล้ว มีชมพูกับม่วงทุกชิ้นตามกฎของงาน</li>
</ul>

<h2>แผ่นที่ 3: ของกินและของใช้ <span class="badge ok">อนุมัติแล้ว</span></h2>
<div class="sub">เรนเดอร์จริงจาก Remotion (<code>PropsFood</code>, <code>PropsFoodScale</code>, 3840×2160) · สเกลเดียวกับแผ่นที่ 1–2</div>
<figure><img src="data:image/jpeg;base64,{food}" alt="ของกินและของใช้ 8 ช่อง"><figcaption>ขยายให้เห็นรายละเอียด</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{food_scale}" alt="เทียบขนาดกับน้องชายและคุณแม่"><figcaption>เทียบขนาดกับน้องชายและคุณแม่ บนพื้นเดียวกัน</figcaption></figure>
<h3>ในแผ่นนี้มีอะไร</h3>
<ul>
<li><b>เครื่องดื่มร้อน 2 แก้ว (S01):</b> แก้วกระดาษจากซุ้ม 热饮 ในสวนสนุก ฝาสีม่วงเข้ม ปลอกชมพูของเสี่ยวเยว่ ปลอกเขียวของน้องชาย มีไอร้อนจาง ๆ</li>
<li><b>แก้วโกโก้ร้อน 5 ใบ (S07):</b> คนละสีคนละลาย ให้รู้ว่าใบไหนของใคร: คุณพ่อเขียวลายต้นสน · คุณแม่แดงเลือดหมูลายหัวใจ · พี่ชายกรมลายเกล็ดหิมะ · เสี่ยวเยว่ชมพูลายดาว · น้องชายม่วงลาเวนเดอร์ลายทาง · มีมาร์ชเมลโลว์ลอยข้างบน </li>
<li><b>เค้กคริสต์มาส (S07):</b> เค้กกลมครีมขาว ซอสชมพูไหลลงข้าง สตรอว์เบอร์รี ใบฮอลลี่ ริบบิ้นม่วงรอบฐาน ป้ายช็อกโกแลตเขียน <b>圣诞快乐</b></li>
<li><b>เค้กแบ่งชิ้น (เสริม):</b> ชิ้นเค้กบนจาน เห็นชั้นครีมกับสตรอว์เบอร์รี ใส่หรือไม่ใส่ในฉากก็ได้</li>
<li><b>มือถือบนขาตั้ง (S07):</b> มือถือของคุณแม่ เคสสีชมพูตุ่น วางแนวนอนบนขาตั้งสามขา สูงราวอกผู้ใหญ่ · ด้านหลังมีไฟกะพริบตอนตั้งเวลา · หน้าจอนับถอยหลัง 3 2 1 มีภาพห้องพรีวิว ต้นคริสต์มาส ไฟประดับ เส้นตาราง และปุ่มชัตเตอร์</li>
<li><b>ธนบัตร (S02, S03A, S08):</b> เป็นภาพประกอบเรียบ ๆ ไม่ลอกแบบธนบัตรจริง ไม่มีรูปบุคคลหรือตราใด ๆ · ใบ 500 สีม่วงตามสีจริงของแบงก์ 500 ให้คนดูจำได้ · มีใบ 100 สีแดง และ 1000 สีเทาน้ำตาล สำหรับตัวเลือกคำถามทบทวนใน S08 (一百 / 五百 / 一千泰铢)</li>
</ul>

<h2>แผ่นที่ 2: กล่องของขวัญ ฉลาก และถุง <span class="badge ok">อนุมัติแล้ว</span></h2>
<div class="sub">เรนเดอร์จริงจาก Remotion (<code>PropsBoxes</code>, <code>PropsBoxesScale</code>, 3840×2160) · สเกลเดียวกับแผ่นที่ 1 (K = 4.6 หน่วย/ซม.)</div>
<figure><img src="data:image/jpeg;base64,{boxes}" alt="กล่องของขวัญ ฉลาก และถุง 9 ช่อง"><figcaption>ขยายให้เห็นรายละเอียด</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{boxes_scale}" alt="เทียบขนาดกล่องกับเสี่ยวเยว่และคุณพ่อ"><figcaption>เทียบขนาดกับเสี่ยวเยว่และคุณพ่อ · เดลต้านั่งอยู่ในกล่องกระดาษ</figcaption></figure>
<h3>ในแผ่นนี้มีอะไร</h3>
<ul>
<li><b>กล่องของขวัญ 1–5 (PR-GIFT):</b> ห่อแต่ละใบให้บอกนิสัยคนห่อ มีป้ายเลขห้อยที่โบ · <span class="note">อนุมัติการจับคู่เลขแล้ว</span>
<table class="mini">
<tr><td>กล่อง</td><td>คนห่อ → ข้างใน</td><td>คนเปิด</td><td>ลายห่อ</td></tr>
<tr><td>1</td><td>พี่ชาย → กล่องมือถือใส่สบู่</td><td>เสี่ยวเยว่ S05</td><td>กระดาษฟ้าลายเกล็ดหิมะ ริบบิ้นเงิน เรียบร้อย</td></tr>
<tr><td>2</td><td>น้องชาย → ลิปสติก</td><td>คุณแม่ S06A</td><td>เขียวลายจุดแดง เทปเยอะ โบเบี้ยว (เด็กห่อเอง)</td></tr>
<tr><td>3</td><td>คุณพ่อ → กล่องซ้อน 6 ชั้น</td><td>น้องชาย S06B</td><td>กล่องกระดาษคราฟต์ใบใหญ่ ริบบิ้นแดง</td></tr>
<tr><td>4</td><td>คุณแม่ → ตุ๊กตาหมี</td><td>พี่ชาย S06C</td><td>ชมพูลายจุดขาว โบแดงใหญ่</td></tr>
<tr><td>5</td><td>เสี่ยวเยว่ → สว่าน</td><td>คุณพ่อ S06D</td><td>แดงลายดาวกับหัวใจ ริบบิ้นทอง</td></tr>
</table></li>
<li><b>กล่องซ้อน 6 ชั้น (PR-NESTBOX, S06B):</b> เล็กลงทีละขั้น สีสลับกัน ใบสุดท้ายเปิดฝาเห็นถุงเท้าโผล่ออกมา</li>
<li><b>กล่องแมว (PR-CATBOX, S06B, S07):</b> กล่องกระดาษเปิดฝา มีรอยบุบ กระดาษทิชชู แยกเป็นชั้นหลังกับชั้นหน้า ให้เดลต้านั่งอยู่ข้างในได้</li>
<li><b>ฉลากจับหมายเลข (PR-LOTS, S02):</b> โหลแก้วใส่กระดาษพับ กับกระดาษคลี่ออกที่เขียนเลข 1</li>
<li><b>ถุงช็อปปิ้ง 4 ใบ (PR-BAGS, S03):</b> 五金 ร้านเครื่องมือ · 美妆 ร้านเครื่องสำอาง · 玩具 ร้านตุ๊กตา · 冬装 ร้านเสื้อผ้า สีตามร้าน</li>
</ul>

<h2>แผ่นที่ 1: ของขวัญหลักของเรื่อง <span class="badge ok">อนุมัติแล้ว</span></h2>
<div class="sub">เรนเดอร์จริงจาก Remotion (<code>PropsGifts</code>, <code>PropsGiftsScale</code>, 3840×2160) · พร็อพทุกชิ้นอยู่ในไลบรารี <code>tools/props.py</code> ใช้ซ้ำในฉากได้</div>
<figure><img src="data:image/jpeg;base64,{gifts}" alt="ของขวัญหลัก 8 ช่อง"><figcaption>ขยายให้เห็นรายละเอียด</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{gifts_scale}" alt="เทียบขนาดพร็อพกับเสี่ยวเยว่และพี่ชาย"><figcaption>เทียบขนาดกับเสี่ยวเยว่และพี่ชาย บนพื้นเดียวกัน</figcaption></figure>
<h3>ในแผ่นนี้มีอะไร</h3>
<ul>
<li><b>มือถือเครื่องใหม่ (S01, S05):</b> กรอบสีม่วงลาเวนเดอร์ จอวอลเปเปอร์ม่วงชมพูโทนเดียวกับภาพจินตนาการ มีเวลา 12:25 · ตอนอยู่ในฝันมีแสงฟุ้งกับประกายสี่แฉกรอบ ๆ</li>
<li><b>กล่องมือถือเก่า (S03E, S05):</b> กล่องสีครีมมีรูปมือถือ ดูเก่า: มุมถลอก มีเทปแปะ รอยพับ ไม่มีโลโก้ยี่ห้อ · แบบเปิดฝาเห็นสบู่วางอยู่ข้างใน ใช้ตอนเฉลยใน S05</li>
<li><b>สบู่ก้อนสีขาว (S03E, S05, S07):</b> ก้อนมนสีขาว มีวงรีนูนตรงกลาง ฟองเล็ก ๆ ใส่หรือไม่ใส่ก็ได้</li>
<li><b>ชุดลิปสติกสีแดง (S03B, S06A):</b> กล่องชมพูขอบแดงเลือดหมู มีหน้าต่างเห็นลิปสติก โบสีทอง · ลิปสติกแท่งทองเปิดฝา สีแดง สำหรับช็อตใกล้ตอนคุณแม่ทาใน S06A</li>
<li><b>ตุ๊กตาหมีสีชมพู (S03C, S06C):</b> ตัวใหญ่ราวลำตัวพี่ชาย ให้กอดได้ทั้งฉาก 06C · โบแดงที่คอ หัวใจที่พุง ตาลูกปัดดำ แก้มแดง</li>
<li><b>สว่าน (S03A, S06D):</b> ตัวแรกสีแดงใหญ่ ป้าย <b>฿1,000</b> (แพงไป) · ตัวที่เสี่ยวเยว่ซื้อสีเขียวเทอร์ควอยซ์เล็กกว่า ป้าย <b>฿500</b> · ตอนให้คุณพ่อใน S06D ใช้ตัวสีเขียว</li>
<li><b>ถุงเท้าคริสต์มาส 1 คู่ (S03D, S06B, S07):</b> สีแดง ขอบขาว ส้นและปลายเท้าสีเขียว ลายต้นสนกับดาว มีป้ายห้อย</li>
<li><b>สเกล:</b> ของทุกชิ้นขยายราว 1.35 เท่าของขนาดจริง เพราะตัวละครหัวโตตัวสั้น ถ้าย่อตามจริงมือถือจะเล็กจนมองไม่เห็นในมือ</li>
</ul>
<h2>แผนของ Phase 04</h2>
<div class="wrap"><table>{rows}</table></div>
</main></body></html>"""
out = ROOT / "preview/phase04.html"
out.write_text(html)
print(out, f"{out.stat().st_size // 1024} KB")
