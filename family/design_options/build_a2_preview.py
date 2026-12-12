"""Preview page for Ruoxi Option A revised -> a2_preview.html (native SVG only)."""
from ruoxi_a2 import full_figure, head_only, face_outline
from ruoxi_vector import build, OPTIONS
from build_gallery import head_vb


def svg(inner, vb, cls=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" class="{cls}">{inner}</svg>'


HEAD_VB = "-150 -170 300 300"
GHOST = f'<path d="{face_outline()}" fill="none" stroke="#c9aeb6" stroke-width="1.4" stroke-dasharray="5 5"/>'

LAYERS = [
    ("eyes", "ดวงตา", "ตาขาวไล่เฉด · ม่านตาน้ำตาลเข้มไล่เฉดวงกลม · รูม่านตา · เงาเปลือกตาบน · ไฮไลต์ 2 จุด · ขนตาบนหนาและหางตาตวัด · เส้นชั้นตา · ขนตาล่าง", "-80 -50 160 90"),
    ("brows", "คิ้ว", "เส้นหนาบางไม่เท่ากัน หัวคิ้วหนา ปลายเรียว · ไล่สีเข้มไปอ่อน · ขยับขึ้นลงตามอารมณ์ได้", "-80 -60 160 70"),
    ("nose", "จมูก", "ไม่มีเส้นดำ · เงาสันจมูกด้านขวา · ปลายจมูกสีกลาง · ไฮไลต์ด้านซ้ายและจุดแสงที่ปลาย · รูจมูกเป็นเส้นสีผิวเข้มจาง ๆ", "-30 5 60 55"),
    ("mouth", "ปาก (ยิ้ม)", "ริมฝีปากบนและล่าง · ฟันบน · ลิ้น · เงาในปาก · เงาใต้ริมฝีปาก · มุมปากเป็นแอ่งเงานุ่ม", "-40 45 80 55"),
    ("cheeks", "แก้ม", "บลัชแบบไล่เฉดวงกลม จางออกที่ขอบ ไม่มีขอบแข็ง · ไฮไลต์เล็กบนโหนกแก้ม", "-95 10 190 60"),
    ("shading", "แสงเงาบนหน้า", "แสงจากซ้ายบน · เงาฝั่งขวาของหน้า · ขมับ · เบ้าตา · เงาผมตกบนหน้าผาก · ใต้ริมฝีปาก · ใต้คาง · ไฮไลต์หน้าผากและโหนกแก้ม", HEAD_VB),
]


def layer_cells():
    out = []
    for key, th, desc, vb in LAYERS:
        keep = {"skin", "shading"} if key == "shading" else {key}
        art = head_only(f"ly{key}", 0, "happy", keep, with_back=False, with_neck=False)
        out.append(f'<figure class="layer"><div class="art light">{svg(GHOST + art, vb)}</div>'
                   f'<figcaption><b>{th}</b><span>{desc}</span></figcaption></figure>')
    return "".join(out)


def build_up():
    steps = [("skin", "ผิวฐาน"), ("shading", "+ แสงเงา"), ("cheeks", "+ แก้ม"), ("nose", "+ จมูก"),
             ("mouth", "+ ปาก"), ("eyes", "+ ตา"), ("hair_front", "+ ผมหน้า"), ("brows", "+ คิ้ว"), ("locks", "+ ปอยข้าง + โบว์")]
    acc, out = set(), []
    for i, (k, th) in enumerate(steps):
        acc.add(k)
        if k == "locks":
            acc.add("bow")
        art = head_only(f"bu{i}", 0, "neutral", set(acc), with_back=(k == "locks"), with_neck=False)
        out.append(f'<figure class="step"><div class="art">{svg(art, HEAD_VB)}</div><figcaption>{i+1}. {th}</figcaption></figure>')
    return "".join(out)


def page():
    close = head_only("cu", 0, "happy")
    front = head_only("fr", 0, "neutral")
    tq = head_only("tq", 0.5, "happy")
    full = full_figure("fb", "neutral")
    old_full, _, _ = build("A", "oldf")
    old_face, _, _ = build("A", "oldc")
    new_face = head_only("nwc", 0, "neutral")
    exprs = "".join(f'<figure class="step"><div class="art">{svg(head_only(f"ex{i}", y, e), HEAD_VB)}</div><figcaption>{t}</figcaption></figure>'
                    for i, (e, y, t) in enumerate((("neutral", 0, "ปกติ"), ("happy", 0, "ยิ้มอ้าปาก"), ("surprised", 0, "ตกใจ"),
                                    ("neutral", 0.5, "3/4 ปกติ"), ("surprised", -0.5, "3/4 ตกใจ (หันอีกด้าน)"))))
    return f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruoxi Option A Revised</title>
<meta name="claude:search" content="Revised vector character design for one cartoon girl, Ruoxi, with long dark hair, a cherry red bow and a cream sweater. Shows a large face close-up, front and three-quarter faces, the full body, a before and after comparison with the earlier flat version, and a breakdown of the separate eye, brow, nose, mouth, cheek and shading layers.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6ebe5,#1f1519);--ink:light-dark(#2b1d24,#f2e6ea);--mut:light-dark(#7a6670,#bfa9b2);--card:light-dark(#fffaf7,#2b1e24);--line:light-dark(#ead7cf,#3d2a32);--ac:light-dark(#8e1b3a,#e2708c);--art:#f4e9e3}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Mali,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1200px;margin:0 auto;padding:24px 16px 64px}}
h1{{font-size:clamp(24px,4vw,34px);margin:0 0 4px;text-wrap:balance}} h2{{font-size:21px;margin:0 0 10px;color:var(--ac)}}
p.lead{{color:var(--mut);margin:0 0 24px;max-width:760px}}
section{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin:0 0 22px}}
.num{{display:inline-grid;place-items:center;min-width:28px;height:28px;padding:0 8px;border-radius:14px;background:var(--ac);color:#fff;font-size:15px;margin-right:8px}}
.art{{background:var(--art);border-radius:14px;overflow:hidden}} .art svg{{display:block;width:100%;height:auto}}
.art.light{{background:#fbf6f3}}
.hero svg{{max-height:82vh}}
.g2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}}
.g3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}}
.g5{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}}
figure{{margin:0}} figcaption{{font-size:14px;color:var(--mut);margin-top:6px;text-align:center}}
.layer .art{{height:230px}} .layer .art svg{{width:100%;height:100%}} .layer figcaption{{text-align:left}} .layer b{{display:block;color:var(--ink);font-size:16px}}
.full{{max-width:420px;margin:0 auto}}
.ba{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} .tag{{font-weight:700;color:var(--ink)}}
ul.notes{{margin:8px 0 0;padding-left:20px;color:var(--mut);font-size:15px}}
</style></head><body><main>
<h1>林若曦 รั่วซี · Option A Revised</h1>
<p class="lead">พัฒนาจาก Option A ที่เลือกไว้ วาดใหม่ทั้งหมดด้วย SVG แท้ (Bézier, gradient, clip-path, soft blur) ไม่มีภาพ raster หรือการตัดภาพต้นฉบับ แสงหลักมาจากซ้ายบน ภาพมุม 3/4 คำนวณจากชิ้นส่วนชุดเดียวกับหน้าตรง โดยหมุนทุกเส้นรอบทรงกลมของหัว ไม่ได้วาดหน้าใหม่</p>

<section><h2><span class="num">1</span>Close-up ใบหน้าขนาดใหญ่</h2>
<div class="art hero">{svg(close, "-140 -150 280 260")}</div></section>

<section><h2><span class="num">2–3</span>ใบหน้ามุมตรง และมุม 3/4</h2>
<div class="g2"><figure><div class="art">{svg(front, HEAD_VB)}</div><figcaption>มุมตรง · สีหน้าปกติ</figcaption></figure>
<figure><div class="art">{svg(tq, HEAD_VB)}</div><figcaption>มุม 3/4 · ยิ้ม (ตา จมูก ปาก ผม ขยับตามการหมุนหัว)</figcaption></figure></div>
<h2 style="margin-top:18px;font-size:17px">สีหน้าที่ใช้ชิ้นส่วนชุดเดียวกัน</h2><div class="g5">{exprs}</div></section>

<section><h2><span class="num">4</span>ภาพเต็มตัว</h2>
<div class="art full">{svg(full, "0 0 300 600")}</div>
<ul class="notes"><li>สัดส่วนและโครงข้อต่อ (rig) ตาม Option A เดิม: สะโพก → ลำตัว → คอ/หัว, ไหล่ → ศอก → ข้อมือ, สะโพก → เข่า → ข้อเท้า</li>
<li>เสื้อสเวตเตอร์มีรอยพับใต้รักแร้ เงาข้างลำตัว ลายแถบเชอร์รีโค้งตามทรงอก ปลายเสื้อเป็นริบ · กระโปรงจีบแสงสลับเงา · ถุงเท้ามีรอยย่น · รองเท้ามีไฮไลต์มันวาว · เงาตกที่พื้น</li></ul></section>

<section><h2><span class="num">5</span>เปรียบเทียบ Option A ก่อน / หลังแก้ไข</h2>
<div class="ba"><figure><div class="art">{svg(old_face, head_vb(OPTIONS["A"]))}</div><figcaption><span class="tag">ก่อน</span> · สีแบน ตาเป็นจุด ปากเส้นเดียว</figcaption></figure>
<figure><div class="art">{svg(new_face, HEAD_VB)}</div><figcaption><span class="tag">หลัง</span> · ตา จมูก ปาก แก้ม ผม มีแสงเงาเป็นชั้น</figcaption></figure>
<figure><div class="art">{svg(old_full, "0 0 300 600")}</div><figcaption><span class="tag">ก่อน</span> · เต็มตัว</figcaption></figure>
<figure><div class="art">{svg(full_figure("baN"), "0 0 300 600")}</div><figcaption><span class="tag">หลัง</span> · เต็มตัว</figcaption></figure></div></section>

<section><h2><span class="num">6</span>แยก Layer: ตา จมูก ปาก คิ้ว แก้ม และแสงเงา</h2>
<p class="lead" style="margin-bottom:14px">แต่ละช่องคือกลุ่ม <code>&lt;g class="piece"&gt;</code> ของจริงที่ดึงออกมาแสดงเดี่ยว ๆ เส้นประคือขอบหน้าไว้ดูตำแหน่ง</p>
<div class="g3">{layer_cells()}</div>
<h2 style="margin-top:20px;font-size:17px">ลำดับการซ้อนชั้น</h2><div class="g5">{build_up()}</div></section>
</main></body></html>"""


if __name__ == "__main__":
    html = page()
    open("a2_preview.html", "w").write(html)
    print(len(html))
