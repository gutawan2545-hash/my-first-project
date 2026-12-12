"""Builds family_lineup.html: the whole Lin family, front view, one shared scale, white background."""
import lin_family as L
import ruoxi_vector as R

SP = 185
items = []
faces = []
for i, (key, zh, py, th, C) in enumerate(L.CHARS):
    inner = L.render(key, C)
    x = i * SP - 60
    items.append(f'<ellipse cx="{x+150}" cy="582" rx="{48 if key=="delta" else 60}" ry="7" fill="#000" opacity="0.07"/>'
                 f'<g transform="translate({x} 0)">{inner}</g>'
                 f'<text x="{x+150}" y="618" text-anchor="middle" class="zh">{zh}</text>'
                 f'<text x="{x+150}" y="638" text-anchor="middle" class="py">{py} · {th}</text>')
    if C is None:
        cy = R.OPTIONS["A"]["head"]["cy"]
    elif C == "cat":
        cy = L.GROUND - 124
    else:
        cy = C["head"]["cy"]
    vb = f"50 {cy-108} 200 200"
    faces.append(f'<figure><svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{L.render(key + "f", C) if C not in (None, "cat") else (R.build("A", "ruoxif")[0] if C is None else L.delta("deltaf"))}</svg>'
                 f'<figcaption><b>{zh}</b><br>{th}</figcaption></figure>')

W = SP * 5 + 180
lineup = (f'<svg viewBox="0 110 {W} 545" xmlns="http://www.w3.org/2000/svg" class="lineup">'
          f'<line x1="0" y1="580" x2="{W}" y2="580" stroke="#e8e1db" stroke-width="1.5"/>' + "".join(items) + "</svg>")

notes = [
    ("林志远 คุณพ่อ", "โครงหน้าเดียวกับรั่วซี ตาเล็กใจดีมีรอยยิ้มที่หางตา แว่นกรอบเหลี่ยมมน คิ้วหนาเรียบ จมูกกลมใหญ่ หนวดเรียบร้อย ยิ้มปิดปากอบอุ่น ผมสั้นแสกข้าง ขมับสีเทา · สูงที่สุด ไหล่กว้าง พุงกลม · สเวตเตอร์เขียวเซจลายถักกับคอเชิ้ตครีม กางเกงเทาเข้ม รองเท้าโลฟเฟอร์"),
    ("苏婉晴 คุณแม่", "โครงหน้าเดียวกับรั่วซี ตามีเส้นเปลือกตาบนกับขนตาสองเส้น คิ้วบางโค้ง จมูกเส้นเล็ก ยิ้มเปิดปากเบา ๆ ริมฝีปากสีกุหลาบ · ผมเกล้ามวยเรียบร้อย ปอยข้างหน้าปัดเป็นลอนเฉียง เปิดหน้าผาก ทัดหลังหูทั้งสองข้าง ปิ่นทองที่มวย ต่างหูหยดทอง · รูปร่างบาง เอวคอด · เบลาส์สีไวน์ปกบัวครีม กระโปรงยาวครีม รองเท้าแฟลตไวน์"),
    ("林宇辰 พี่ชาย", "โครงหน้าเดียวกับรั่วซี ตาปรือครึ่งดูนิ่ง ๆ ใส่แว่นกลม คิ้วตรงหนา จมูกเส้นหักมุม ยิ้มมุมปาก · ผมฟูยุ่งมีปอยสั้นที่ไรผม · สูงโปร่ง ผอม · ฮู้ดดี้ฟ้าหม่น ยีนส์เข้ม สนีกเกอร์ขาว"),
    ("林小宇 น้องชาย", "หน้ากลมกว้าง แก้มเต็ม ตากลมโต คิ้วสั้นหนายกข้างหนึ่ง (ซน) จมูกจุด ยิ้มกว้างฟันหลอ พลาสเตอร์ที่แก้ม · ผมชี้มีปอยชี้ขึ้นบนหัว · ตัวเล็กที่สุดในบ้าน พุงกลม · เสื้อยืดเหลืองมัสตาร์ดลายดาวเชอร์รี กางเกงขาสั้นยีนส์ ถุงเท้าขอบแดง สนีกเกอร์แดง"),
    ("德尔塔 แมวเดลต้า", "แมวส้มลายเสือ อ้วนแน่น นั่งตัวตรง หัวกว้างแก้มป่อง หูตั้ง ตาอำพันปรือครึ่งท่าทางกวน ๆ ปากและอกสีครีม ลายหน้าผาก 3 ขีด ปลอกคอสีเชอร์รีกับกระดิ่งทอง หางม้วนมาด้านหน้า · ไม่พูดภาษาคน"),
]
note_html = "".join(f"<li><b>{a}</b> — {b}</li>" for a, b in notes)

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="claude:search" content="Lin family character lineup: dad, mom, older brother, Ruoxi, little brother and Delta the cat, front view vector designs">
<title>Lin Family Character Lineup</title>
<style>
body{{margin:0;background:#fff;color:#2b2027;font-family:"IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 20px 48px}}
h1{{font-size:22px;margin:0 0 4px;color:#8e1f3e}} p.sub{{margin:0 0 18px;color:#6b5b62;font-size:14px}}
svg.lineup{{width:100%;height:auto;display:block}}
.zh{{font:700 17px "Noto Sans SC",system-ui,sans-serif;fill:#2b2027}} .py{{font:12px system-ui,sans-serif;fill:#8a7a80}}
h2{{font-size:16px;margin:30px 0 10px;color:#8e1f3e}}
.faces{{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}}
figure{{margin:0;text-align:center;font-size:12px;color:#6b5b62}} figure svg{{width:100%;height:auto;background:#fbf8f5;border-radius:12px}}
ul{{padding-left:18px;font-size:14px;line-height:1.65}} li{{margin-bottom:6px}}
</style></head><body><main>
<h1>ครอบครัวหลิน · Family Character Lineup</h1>
<p class="sub">มุมหน้าตรง สเกลเดียวกันทุกตัว (ความสูงเทียบกันได้จริง) · Native SVG ล้วน สไตล์เดียวกับรั่วซี (Master Style Reference) · รั่วซียังเป็นเวอร์ชันอนุมัติเบื้องต้น ไม่ได้แก้</p>
{lineup}
<h2>เทียบหน้า — พ่อ แม่ พี่ชาย ใช้โครงหน้าเดียวกับรั่วซี น้องชายและเดลต้าใช้โครงหน้าของตัวเอง</h2>
<div class="faces">{"".join(faces)}</div>
<h2>บุคลิกและรายละเอียดของแต่ละคน</h2>
<ul>{note_html}</ul>
</main></body></html>"""
open("family_lineup.html", "w").write(html)
print("ok", len(html))
