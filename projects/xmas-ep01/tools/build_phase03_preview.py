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

ENVS = [
    ("ENV-02", "ห้องนั่งเล่น + ต้นคริสต์มาส", "S02, S04–S07", "รออนุมัติ"),
    ("ENV-01", "สวนสนุกคริสต์มาส + ม้าหมุน", "S01, S05, S08", "มีจาก Style Frame ที่ผ่านแล้ว · จะเติมตัวประกอบ"),
    ("ENV-07", "ห้องนอนพี่ชาย", "S03E", "ถัดไป"),
    ("ENV-03", "ร้านเครื่องมือช่าง", "S03A", "–"),
    ("ENV-04", "ร้านเครื่องสำอาง", "S03B", "–"),
    ("ENV-05", "ร้านตุ๊กตา", "S03C", "–"),
    ("ENV-06", "ร้านเสื้อผ้า", "S03D", "–"),
    ("ENV-08", "พื้นหลังภาพจินตนาการ", "S01, S05", "–"),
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
<h1>EP.01 · Phase 03 แผ่นที่ 1: ห้องนั่งเล่น (ENV-02) <span class="badge">รออนุมัติ</span></h1>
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
<div class="ask"><b>ขออนุมัติ:</b> ห้องนั่งเล่น ENV-02 · ถ้าผ่านจะทำแผ่นที่ 2 ห้องนอนพี่ชาย (ENV-07) ต่อ</div>
</main></body></html>"""
out = ROOT / "preview/phase03.html"
out.write_text(html)
print(out, f"{out.stat().st_size // 1024} KB")
