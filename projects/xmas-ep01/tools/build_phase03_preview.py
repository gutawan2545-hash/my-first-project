"""สร้าง preview/phase03.html: Phase 03 Environment Design (ทีละฉาก รออนุมัติทีละแผ่น)
ต้องเรนเดอร์ก่อน: npm run still:env-living"""
import base64, io, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent

def jpeg(path, w=2560):
    im = Image.open(path).convert("RGB"); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88); return base64.b64encode(b.getvalue()).decode()

living = jpeg(ROOT / "out/phase03-01-living.png")
living_cast = jpeg(ROOT / "out/phase03-01-living-cast.png")
bedroom = jpeg(ROOT / "out/phase03-02-bedroom.png")
bedroom_cast = jpeg(ROOT / "out/phase03-02-bedroom-cast.png")
extras = jpeg(ROOT / "out/phase03-03-extras.png")
shop = jpeg(ROOT / "out/phase03-03-toolshop.png")
shop_cast = jpeg(ROOT / "out/phase03-03-toolshop-cast.png")
cos = jpeg(ROOT / "out/phase03-04-cosmetics.png")
cos_cast = jpeg(ROOT / "out/phase03-04-cosmetics-cast.png")
doll = jpeg(ROOT / "out/phase03-05-dollshop.png")
doll_cast = jpeg(ROOT / "out/phase03-05-dollshop-cast.png")
clo = jpeg(ROOT / "out/phase03-06-clothes.png")
clo_cast = jpeg(ROOT / "out/phase03-06-clothes-cast.png")
drm = jpeg(ROOT / "out/phase03-07-dream.png")
drm_cast = jpeg(ROOT / "out/phase03-07-dream-cast.png")
drm_bub = jpeg(ROOT / "out/phase03-07-dream-bubble.png")
park = jpeg(ROOT / "out/phase03-08-park.png")
park_cast = jpeg(ROOT / "out/phase03-08-park-cast.png")

ENVS = [
    ("ENV-02", "ห้องนั่งเล่น + ต้นคริสต์มาส", "S02, S04–S07", "อนุมัติแล้ว"),
    ("ENV-01", "สวนสนุกคริสต์มาส + ม้าหมุน", "S01, S05, S08", "อนุมัติแล้ว"),
    ("ENV-07", "ห้องนอนพี่ชาย", "S03E", "อนุมัติแล้ว"),
    ("ENV-03", "ร้านเครื่องมือช่าง", "S03A", "อนุมัติแล้ว"),
    ("ENV-04", "ร้านเครื่องสำอาง", "S03B", "อนุมัติแล้ว"),
    ("ENV-05", "ร้านตุ๊กตา", "S03C", "อนุมัติแล้ว"),
    ("ENV-06", "ร้านเสื้อผ้า", "S03D", "อนุมัติแล้ว"),
    ("ENV-08", "พื้นหลังภาพจินตนาการ", "S01, S05", "อนุมัติแล้ว"),
]
rows = "".join(f"<tr><td><code>{a}</code></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in ENVS)

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 03 — Environment Design</title>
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
.ask{{margin-top:36px;padding:16px 18px;border:1px solid var(--purple);border-radius:12px;background:#221b3a}}
</style></head><body><main>
<h1>EP.01 · Phase 03 แผ่นที่ 8: สวนสนุกคริสต์มาส (ENV-01) ออกแบบใหม่ <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h1>
<div class="ask" style="border-color:#2f6b4f;background:#16302a;margin:12px 0 0"><b>Phase 03 อนุมัติครบทั้ง 8 ฉากแล้ว</b> · ต่อด้วย Phase 04 พร็อพ</div>
<div class="sub">ใช้ในฉาก S01 และ S08 · ทำใหม่ทั้งฉากตามที่ขอ กลางคืนเหมือนเดิม · เรนเดอร์จริงจาก Remotion (<code>EnvPark</code>, <code>EnvParkCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{park}" alt="สวนสนุกคริสต์มาสแบบใหม่ ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{park_cast}" alt="สวนสนุกแบบใหม่พร้อมเสี่ยวเยว่ น้องชาย และตัวประกอบ"><figcaption>เทียบขนาด: เสี่ยวเยว่กับน้องชายในชุดนอกบ้านยืนบนทางเดิน · ตัวประกอบ 3 คนอยู่ไกลออกไป · ตำแหน่งจริงจะจัดใน Storyboard</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>ท้องฟ้า:</b> กลางคืนสีกรม ดาว พระจันทร์ หิมะตก · ไกล ๆ เป็นเนินกับตึกในเมืองที่เปิดไฟหน้าต่างสีพีช ชมพู ม่วง</li>
<li><b>ซ้าย:</b> ชิงช้าสวรรค์ใหญ่ ไฟรอบวง กระเช้าสีชมพู ม่วง ครีม แดง · ซุ้มขายตั๋วสีแดงหลังคาหิมะ</li>
<li><b>กลางซ้าย:</b> ต้นคริสต์มาสยักษ์ของสวนสนุก หิมะเกาะทุกชั้น ลูกบอลชมพู ม่วง แดง ทอง สายไฟทอง ดาวบนยอด</li>
<li><b>กลางขวา:</b> ม้าหมุนวินเทจวาดใหม่ หลังคาลายแดงเลือดหมูสลับครีม หลอดไฟสีทองรอบขอบ ม้าสีครีม ชมพู ลาเวนเดอร์ ผนังด้านในเป็นกระจกโค้งสีม่วง</li>
<li><b>ขวา:</b> ร้านไม้ 2 หลัง ป้าย <b>热饮</b> (เครื่องดื่มร้อน) กับ <b>糖果</b> (ขนม) กันสาดลายแดงและชมพู ไฟในร้านสีอุ่น</li>
<li><b>ด้านหน้า:</b> ทางเดินกวาดหิมะมีรอยเท้า รั้วไม้ติดพวงมาลัยไฟสองข้าง เสาไฟผูกโบแดง ป้ายบอกทาง <b>旋转木马</b> (ม้าหมุน) กับ <b>摩天轮</b> (ชิงช้าสวรรค์) ตุ๊กตาหิมะ และต้นสนเข้ม ๆ ที่มุมล่างให้ภาพมีระยะ</li>
<li><b>แสง:</b> มาจากไฟจริงในฉาก (ม้าหมุน เสาไฟ ร้าน ต้นคริสต์มาส สายไฟ) โทนขาวอุ่นกับพีช ไม่ติดเหลือง · ช่วงหน้าม้าหมุนเว้นโล่งไว้ให้ตัวละครยืน</li>
<li><b>ฉบับเดิม</b> (จาก Style Frame) เก็บสำรองไว้ใน <code>assets/environments/_superseded/</code></li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 7: พื้นหลังภาพจินตนาการ (ENV-08) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ใน S01 (我想要一部新手机。) และ S05 (天啊！是手机！) ตอนเสี่ยวเยว่นึกถึงมือถือเครื่องใหม่ · เรนเดอร์จริงจาก Remotion (<code>EnvDream</code>, <code>EnvDreamCast</code>, <code>EnvDreamBubble</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{drm}" alt="พื้นหลังภาพจินตนาการ"><figcaption>พื้นหลังเต็มจอ</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{drm_cast}" alt="เสี่ยวเยว่ในภาพจินตนาการ"><figcaption>เทียบขนาด: เสี่ยวเยว่ยืนอยู่ในก้อนเมฆ (ใช้ได้ถ้าอยากให้ตัวละครเข้าไปอยู่ในฝัน)</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{drm_bub}" alt="ฟองความคิดในห้องนั่งเล่น"><figcaption>ใช้เป็นฟองความคิดลอยเหนือหัว วางบนห้องนั่งเล่นที่อนุมัติแล้ว (แบบ S05)</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>โทน:</b> ท้องฟ้าไล่จากม่วงลาเวนเดอร์ลงไปชมพูกุหลาบ มีวงสีชมพูกับม่วงฟุ้ง ๆ เป็นพื้น เทคนิคเดียวกับฉากอื่น (สีกวอช เม็ดเกรน กระดาษ)</li>
<li><b>แสง:</b> ลำแสงจาง ๆ กระจายออกจากกลางภาพ · วงแสงเบลอ (โบเก้) สีครีม ชมพู ม่วง · ประกายสี่แฉกเล็ก ๆ แค่ไม่กี่จุด ไม่ให้รก</li>
<li><b>เมฆ:</b> ก้อนเมฆปุยสีครีม ชมพู ม่วง ลงเงา 3 ระดับ ซ้อนหน้าหลังให้มีระยะ</li>
<li><b>ตรงกลาง:</b> เมฆเรืองแสงเป็นเวที มีหัวใจกับจุดเล็ก ๆ ลอยวน · <b>เว้นว่างไว้วางมือถือเครื่องใหม่ (PR-PHONE-NEW)</b> ใน Phase 04</li>
<li><b>ฟองความคิด:</b> ขอบสีครีม มีวงกลมเล็ก 3 วงไล่จากหัวตัวละคร · แอนิเมชันฟองลอยขึ้นและแตก (MG-DREAM) จะทำใน Phase 07</li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 6: ร้านเสื้อผ้า (ENV-06) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S03D คุณพ่อเลือกถุงเท้า (冬天很冷，袜子很实用。) · เรนเดอร์จริงจาก Remotion (<code>EnvClothes</code>, <code>EnvClothesCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{clo}" alt="ร้านเสื้อผ้า ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{clo_cast}" alt="ร้านเสื้อผ้าพร้อมคุณพ่อและตัวประกอบ"><figcaption>เทียบขนาด: คุณพ่อ (โค้ตสีอูฐ ชุดนอกบ้าน) ด้านหน้า · ตัวประกอบผู้ชายหมวกไหมพรมอยู่ด้านหลัง · ตำแหน่งจริงจะจัดใน Storyboard</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>โทน:</b> ร้านเสื้อผ้าฤดูหนาว ผนังไม้ตีแนวตั้งสีเทาอมม่วง (ไม่ซ้ำกับร้านก่อน ๆ) เฟอร์นิเจอร์ไม้วอลนัทหม่น · โคมลูกกลมแสงขาวอุ่น 3 ดวง ไฟประดับห้อยโค้งเต็มผนัง พื้นไม้ พรมกลมสีแดงเลือดหมู</li>
<li><b>ซ้าย:</b> หน้าต่างเห็นหิมะตก มีพวงหรีด · ต้นคริสต์มาสเล็ก · ราวแขวนเสื้อสเวตเตอร์และโค้ตสีชมพู ม่วง แดง ครีม เขียว ป้าย <b>冬装</b> (ชุดฤดูหนาว) · ผ้าพันคอแขวนผนัง 3 ผืน</li>
<li><b>กลาง:</b> หุ่นโชว์ไม่มีหัว ใส่สเวตเตอร์คริสต์มาสสีเขียวลายแดงขาว กับผ้าพันคอสีม่วง</li>
<li><b>ขวา:</b> ตู้ช่องไม้ ช่องบนเป็นหมวกไหมพรมมีปอมปอม ช่องล่างเป็นเสื้อพับซ้อนหลายสี · ห้องลองเสื้อม่านสีม่วงพลัมกับกระจกบานยาว</li>
<li><b>โต๊ะไม้ด้านหน้าขวา:</b> ติดพวงมาลัยกับโบแดง ชั้นล่างมีผ้าห่มลายสก็อตพับไว้ · <b>ผิวโต๊ะเว้นว่าง</b>ไว้วางถุงเท้าคริสต์มาส (PR-SOCKS) และชุดกล่องซ้อน (PR-NESTBOX) ใน Phase 04</li>
<li><b>ตั้งใจไม่ใส่ถุงเท้าที่อื่นในร้านเลย</b> เพื่อให้ถุงเท้าของคุณพ่อเด่นตัวเดียว</li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 5: ร้านตุ๊กตา (ENV-05) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S03C คุณแม่เจอของขวัญน่ารัก · เรนเดอร์จริงจาก Remotion (<code>EnvDollshop</code>, <code>EnvDollshopCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{doll}" alt="ร้านตุ๊กตา ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{doll_cast}" alt="ร้านตุ๊กตาพร้อมคุณแม่และตัวประกอบ"><figcaption>เทียบขนาด: คุณแม่ (โค้ตดำ ชุดนอกบ้าน) ด้านหน้า · ตัวประกอบผู้หญิงผมบ๊อบเลือกของอยู่ด้านหลัง · ตำแหน่งจริงจะจัดใน Storyboard</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>โทน:</b> ร้านของเล่นอบอุ่น ผนังม่วงลาเวนเดอร์หม่นลายจุดดาวจาง ๆ ชั้นไม้สีน้ำตาลอมม่วง (ไม่ใช้ไม้สีเหลือง) · โคมแขวนสีชมพู แสงขาวอุ่น 3 ดวง พื้นไม้</li>
<li><b>ชั้นของเล่น 2 ตู้:</b> ตุ๊กตากระต่ายสีครีมและม่วง ช้างสีฟ้าเทา เป็ดสีครีม · แถวกลางเป็นตุ๊กตาเด็กผู้หญิงผมดำในกล่อง ชุดแดง ม่วง ชมพู เขียว · บนตู้ซ้ายมีรถไฟของเล่น บนตู้ขวาเป็นบล็อกตัวอักษร <b>圣诞快乐</b> · ไฟประดับกับพวงมาลัยบนตู้</li>
<li><b>กลางร้าน:</b> หน้าต่างกันสาดลายแดงขาว เห็นหิมะตกข้างนอก ลูกแก้วหิมะบนขอบหน้าต่าง · บ้านตุ๊กตาหลังคาชมพูเข้มใต้หน้าต่าง มีไฟในหน้าต่างเล็ก ๆ</li>
<li><b>ซ้าย/ขวา:</b> ประตูเขียวมีพวงหรีด · ต้นคริสต์มาสลูกบอลชมพู ม่วง แดง ทอง</li>
<li><b>แท่นโชว์ด้านขวา:</b> แท่นกลมสีชมพูบนพรมกลมสีม่วง ติดพวงมาลัยกับโบแดง มีป้ายเปล่าเล็ก ๆ · <b>เว้นว่างไว้วางตุ๊กตาหมีสีชมพู (PR-BEAR)</b> ใน Phase 04</li>
<li><b>ตั้งใจไม่ใส่ตุ๊กตาหมีตัวอื่นในร้านเลย</b> เพื่อให้หมีชมพูเด่นตัวเดียวตอนคุณแม่พูดว่า 哇，好可爱啊！</li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 4: ร้านเครื่องสำอาง (ENV-04) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S03B น้องชายเลือกลิปสติก · เรนเดอร์จริงจาก Remotion (<code>EnvCosmetics</code>, <code>EnvCosmeticsCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{cos}" alt="ร้านเครื่องสำอาง ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{cos_cast}" alt="ร้านเครื่องสำอางพร้อมน้องชายและตัวประกอบ"><figcaption>เทียบขนาด: น้องชาย (ชุดนอกบ้าน) ด้านหน้า · ตัวประกอบผู้หญิงผมหางม้าเลือกของอยู่ด้านหลัง</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>โทน:</b> บูติกสีม่วงชมพูหม่นกับครีม ตัดด้วยพวงมาลัยสีเขียว ไม่ให้ชมพูล้วน · ไฟดาวน์ไลต์สีขาวอุ่น 4 ดวง พื้นกระเบื้องมันวาวนิด ๆ</li>
<li><b>ซ้าย:</b> ประตูกระจกเห็นหิมะ · ต้นคริสต์มาสของร้าน ลูกบอลชมพู ม่วง ครีม ทอง</li>
<li><b>ผนัง:</b> ตู้โชว์สีครีม 2 ตู้ เรียงลิปสติกกับขวดเล็กหลายสี (แดง ชมพู ม่วง) · กลางร้านเป็นกระจกกลมขอบทองมีหลอดไฟรอบ โต๊ะเครื่องแป้ง และเก้าอี้สตูลชมพู · ป้ายรูปปากสีแดงด้านบน</li>
<li><b>โต๊ะโชว์ด้านขวา:</b> สีชมพูขอบทอง พวงมาลัยติดโบแดง · เว้นที่ว่างไว้วางชุดลิปสติกสีแดง (PR-LIPSTICK) ใน Phase 04</li>
</ul>

<h2 style="margin-top:56px">แผ่นที่ 3: ร้านเครื่องมือช่าง (ENV-03) + ตัวประกอบ <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S03A เสี่ยวเยว่ถามราคากับพนักงานร้าน · เรนเดอร์จริงจาก Remotion (<code>ExtrasSheet</code>, <code>EnvToolshop</code>, <code>EnvToolshopCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{extras}" alt="ตัวประกอบ 3 คน"><figcaption>ตัวประกอบ CH-EX แบบ B ชุดแรก 3 คน ใช้ซ้ำใน S01 และร้านอื่น ๆ ได้ (เปลี่ยนสีชุดได้)</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{shop}" alt="ร้านเครื่องมือช่าง ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{shop_cast}" alt="ร้านเครื่องมือช่างพร้อมตัวละคร"><figcaption>เทียบขนาด: เสี่ยวเยว่ (ชุดนอกบ้าน) ด้านหน้า · พนักงานยืนหลังเคาน์เตอร์ · ตัวประกอบ 2 คนเลือกของอยู่ด้านหลัง (ย่อเล็กลงนิดให้ดูอยู่ไกลกว่า)</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>แสง:</b> สว่างกว่าฉากในบ้าน ใช้โคมแขวนแสงขาวอุ่น 3 ดวง ไม่ติดเหลือง</li>
<li><b>ผนังซ้าย:</b> ประตูร้านสีเขียวมีกระดิ่งกับพวงหรีด กระจกเห็นถนนหิมะตก · แผงเครื่องมือ: ค้อน ประแจ ไขควงด้ามแดง ทอง ชมพู ม่วง เขียว เลื่อย คีม ตลับเมตร ระดับน้ำ แปรงทาสี</li>
<li><b>ชั้นกลาง:</b> กระป๋องสีชมพู ม่วง แดง เขียว ครีม กล่องของ กล่องเครื่องมือสีม่วง แดง ชมพู ม้วนเชือก</li>
<li><b>หลังเคาน์เตอร์:</b> ตู้ลิ้นชักอะไหล่ · บนเคาน์เตอร์มีเครื่องคิดเงิน กระดิ่งเรียก ต้นคริสต์มาสจิ๋ว</li>
<li><b>ตกแต่งคริสต์มาส:</b> ธงราวตัวอักษร <b>圣诞快乐</b> (สุขสันต์วันคริสต์มาส) · พวงมาลัยกับโบแดงบนแผงเครื่องมือ ชั้น และเคาน์เตอร์</li>
<li><b>ยังไม่ใส่:</b> สว่านไฟฟ้ากับป้ายราคา 1000/500 บาท เพราะเป็นพร็อพใน Phase 04</li>
</ul>


<h2 style="margin-top:56px">แผ่นที่ 2: ห้องนอนพี่ชาย (ENV-07) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S03E พี่ชายแอบสลับของขวัญ · เทคนิคเดียวกับห้องนั่งเล่นที่ผ่านแล้ว · เรนเดอร์จริงจาก Remotion (<code>EnvBedroom</code>, <code>EnvBedroomCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{bedroom}" alt="ห้องนอนพี่ชาย ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{bedroom_cast}" alt="ห้องนอนพี่ชายพร้อมพี่ชายยืนเทียบขนาด"><figcaption>พี่ชายยืนเทียบขนาด (ตำแหน่งเท้าเดียวกับห้องนั่งเล่น)</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>อารมณ์:</b> ดึกกว่าและแอบ ๆ กว่าห้องนั่งเล่น ห้องมืดลงนิด แสงหลักมาจากโคมไฟโต๊ะ ประตูแง้มไว้ให้แสงอุ่นจากทางเดินลอดเข้ามา หน้าต่างเป็นแสงเย็น</li>
<li><b>ผนังและหน้าต่าง:</b> ผนังสีน้ำเงินกรมหม่น · ม่านสีม่วงลาเวนเดอร์ · นอกหน้าต่างเป็นตึกในเมืองตอนกลางคืน หิมะตก</li>
<li><b>เตียง:</b> หัวเตียงสีม่วง ไฟประดับสีม่วงสลับขาวอุ่น ผ้าห่มสีน้ำเงินลายเกล็ดหิมะ (โทนเดียวกับเสื้อพี่ชาย)</li>
<li><b>โต๊ะทำงาน:</b> โคมไฟแดง แล็ปท็อป แก้วกาแฟ ต้นคริสต์มาสจิ๋ว ม้วนกระดาษห่อของขวัญพิงโต๊ะ · เหนือโต๊ะมีบอร์ดโน้ตกับชั้นหนังสือ</li>
<li><b>ตู้เสื้อผ้าและประตู:</b> ตู้ไม้มีพวงหรีดเล็ก ฮู้ดสีน้ำเงินแขวน · ประตูแง้มทางขวา</li>
<li><b>ยังไม่ใส่:</b> กล่องมือถือเก่า สบู่ และกล่องของขวัญ เพราะเป็นพร็อพใน Phase 04</li>
</ul>


<h2 style="margin-top:56px">แผ่นที่ 1: ห้องนั่งเล่น (ENV-02) <span class="badge" style="background:#2f6b4f">อนุมัติแล้ว</span></h2>
<div class="sub">ใช้ในฉาก S02 และ S04–S07 · มุมหน้าตรง · เทคนิคเดียวกับ Scene 01 ที่ผ่านแล้ว (พื้นผิวสีกวอช เม็ดเกรน กระดาษ) · เรนเดอร์จริงจาก Remotion (<code>EnvLiving</code>, <code>EnvLivingCast</code>, 3840×2160)</div>
<figure><img src="data:image/jpeg;base64,{living}" alt="ห้องนั่งเล่นคริสต์มาส ฉากเปล่า"><figcaption>ฉากเปล่า</figcaption></figure>
<figure><img src="data:image/jpeg;base64,{living_cast}" alt="ห้องนั่งเล่นพร้อมครอบครัวยืนเทียบขนาด"><figcaption>วางครอบครัวและเดลต้าเทียบขนาด (ตำแหน่งเท้าเดียวกับ Style Frame) · ตำแหน่งจริงจะจัดใน Storyboard</figcaption></figure>
<h2>ในฉากมีอะไร</h2>
<ul>
<li><b>ผนัง:</b> วอลเปเปอร์ม่วงหม่นลายทางจาง ๆ กับบัวผนังด้านล่าง · ไฟประดับสีขาวอุ่นห้อยยาวทั้งห้อง</li>
<li><b>หน้าต่าง:</b> ม่านชมพูหม่นผูกโบแดงเลือดหมู · นอกหน้าต่างเป็นหิมะตก หลังคาบ้านมีหิมะ พระจันทร์ (โทนฟ้ากลางคืนเดียวกับ Scene 01)</li>
<li><b>เตาผิง:</b> ไฟเล็ก ๆ สีพีช · พวงมาลัยใบไม้บนหิ้งมีลูกบอลแดง ทอง ชมพู ม่วง · ถุงเท้าแขวน 5 ข้างของ 5 คน และข้างเล็กสีส้มของเดลต้า · เทียนสองข้าง · พวงหรีดเหนือเตา</li>
<li><b>ต้นคริสต์มาส:</b> ลูกบอลแดง ทอง ชมพู ม่วง สายทองระย้า ไฟดวงเล็ก ดาวบนยอด ผ้ารองโคนต้นสีขาวขอบแดง</li>
<li><b>อื่น ๆ:</b> โซฟาเขียวป่ากับหมอนแดงและครีม ผ้าห่มลายสก็อต · โคมไฟตั้งพื้น · กรอบรูปลายเกล็ดหิมะ · พรมชมพูขอบแดงตรงกลางเป็นที่ยืนของตัวละคร</li>
<li><b>แสง:</b> มาจากแหล่งจริง ได้แก่ เตาผิง ต้นคริสต์มาส โคมไฟ และไฟประดับ ส่วนหน้าต่างให้แสงเย็น ภาพรวมไม่ติดเหลือง</li>
<li><b>ยังไม่ใส่:</b> กล่องของขวัญมีหมายเลข กล่องที่แมวนอน แก้วช็อกโกแลต ขาตั้งมือถือ เพราะเป็นพร็อพใน Phase 04 ส่วนกรอบรูปครอบครัวไม่ใส่ เพื่อไม่ให้เฉลยฉาก S07</li>
</ul>
<h2>ฉากทั้งหมดใน Phase 03</h2>
<div class="wrap"><table>{rows}</table></div>
<h2>การตัดสินใจ</h2>
<div class="wrap"><table><tr><td>ตัวประกอบ CH-EX</td><td>แบบ B: วาดเต็มตัวลายเส้นเดียวกับตัวหลัก หน้าเรียบ ไม่พูด (S01 สวนสนุก, S03 ร้านค้า)</td></tr></table></div>

</main></body></html>"""
out = ROOT / "preview/phase03.html"
out.write_text(html)
print(out, f"{out.stat().st_size // 1024} KB")
