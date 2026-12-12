"""Option A, step-by-step edits: before/after page (front view only).
usage: python3 build_a_step.py <step>   (the "before" is the backup taken before that step)"""
import importlib.util, sys
import ruoxi_vector as new

STEPS = {
    1: ("backup/ruoxi_vector_before_A_slim.py", "หน้าเรียวลง",
        "แก้จุดเดียว: หน้าแคบลงเล็กน้อยและยาวขึ้นนิดหน่อย คางเรียวลงแต่ยังมน แก้มยังอิ่มและยังมีบลัชชมพู · ผม โบว์ และชุดยังเหมือนเดิม",
        "A simple flat cartoon girl's face is made slightly slimmer and longer while keeping round pink cheeks."),
    2: ("backup/ruoxi_vector_before_A_straight.py", "ทรงผมตรงยาว แสกกลาง",
        "แก้จุดเดียว: เปลี่ยนจากผมหน้าม้าเป็นผมยาวตรงแสกกลาง เปิดหน้าผาก ไรผมโค้งลงขมับ ปอยหน้าทิ้งตรงกรอบหน้าและยาวลงมาถึงเอวด้านหน้าไหล่ ตามทรงผมในภาพอ้างอิง · หน้า ตา ปาก แก้ม โบว์ และชุดยังเหมือนขั้นที่ 1",
        "A simple flat cartoon girl's straight bangs are replaced by long straight centre-parted hair with an open forehead and face-framing curtains to the waist."),
    3: ("backup/ruoxi_vector_before_A_nose_mouth.py", "เอาโบว์ออก · จมูกกลมสีแดงระเรื่อ · ปากหัวเราะอ้าปาก",
        "แก้ 3 จุด: เอาโบว์สีแดงออก · จมูกเปลี่ยนเป็นจมูกกลมสีชมพูอมแดง ครึ่งล่างเข้มกว่าเล็กน้อยและมีจุดแสงเล็ก ๆ · ปากขยับลงมาและเป็นปากหัวเราะอ้ากว้าง มีฟันบน ช่องปาก และลิ้น · หน้า ตา คิ้ว แก้ม ผม และชุดยังเหมือนขั้นที่ 2",
        "The red bow is removed, the nose becomes a round rosy button nose, and the mouth is moved lower into a wide open laugh with teeth and tongue."),
    4: ("backup/ruoxi_vector_before_A_eyes.py", "ตาแบบอัลมอนด์ · ไฝใต้ตา · แก้มชมพูจางแบบไล่เฉด",
        "แก้ 3 จุด: ดวงตาเปลี่ยนเป็นทรงอัลมอนด์ตามภาพอ้างอิงแต่เล็กกว่า มีตาขาว ม่านตาน้ำตาลเข้ม แสงหนึ่งจุด เส้นเปลือกตาบนมีหางตาเล็ก ๆ ขนตาสั้นสองเส้น เส้นตาล่างบาง และชั้นตาจาง ๆ · ไฝเล็กใต้ตาขวา · แก้มเป็นชมพูจางแบบไล่เฉดจางออกที่ขอบ ไม่มีขอบแข็ง · ส่วนอื่นยังเหมือนขั้นที่ 3",
        "The dot eyes become small almond eyes with dark brown irises, a thin winged lid and short lashes, a small beauty mark is added under one eye, and the cheeks become a pale pink blush that fades out at the edges."),
    5: ("backup/ruoxi_vector_before_A_dot_lashes.py", "กลับไปใช้ตาจุดแบบเดิม + เติมขนตา",
        "แก้จุดเดียว: เอาตาแบบอัลมอนด์ออก กลับไปใช้ตาจุดดำแบบเดิม แล้วเติมขนตาสั้นโค้ง 3 เส้นที่หางตาด้านบน · ยังคงไฝใต้ตาและแก้มชมพูจางจากขั้นที่ 4 · ส่วนอื่นยังเหมือนเดิม",
        "The almond eyes are replaced by the original black dot eyes with three short curved lashes at the outer corners; the beauty mark and soft blush are kept."),
    6: ("backup/ruoxi_vector_before_A_chibi.py", "สัดส่วนเตี้ยป้อม ประมาณ 3 หัว",
        "แก้จุดเดียว: สัดส่วนตัวจากราว 4 หัวเป็นราว 3 หัว ตามภาพอ้างอิง หัวขนาดเท่าเดิม ลำตัว แขน และขาสั้นลง ไหล่ เอว แขน และขาอวบขึ้นเล็กน้อย เท้าใหญ่ขึ้นนิดหน่อย · หน้า ผม ตา ขนตา จมูก ปาก แก้ม และชุดยังเหมือนขั้นที่ 5",
        "The body proportions change from about four heads tall to a short, chubby three heads tall; the head size, face, hair and outfit stay the same."),
    7: ("backup/ruoxi_vector_before_A_ears.py", "เห็นหู + ต่างหูมุกเม็ดเล็ก",
        "แก้จุดเดียว: เพิ่มหูทั้งสองข้างให้โผล่ออกมาเหนือผมด้านข้าง (เหมือนทัดผมไว้หลังหู) และใส่ต่างหูมุกเม็ดเล็กที่ติ่งหู · สัดส่วนเตี้ยป้อมจากขั้นที่ 6 ผ่านแล้ว ไม่ได้แก้ · ส่วนอื่นยังเหมือนเดิม",
        "Ears are added on both sides, peeking out over the hair, each with a small pearl stud earring."),
}
STEP = int(sys.argv[1]) if len(sys.argv) > 1 else max(STEPS)
BEFORE, TITLE, NOTE, SEARCH = STEPS[STEP]
spec = importlib.util.spec_from_file_location("old", BEFORE)
old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)

def svg(m, p, vb):
    inner, _, _ = m.build("A", p)
    if vb == FACE:   # crop follows wherever the head sits in that version
        cy = m.OPTIONS["A"]["head"]["cy"]
        vb = f"60 {cy - 82} 180 180"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>'

FACE, FULL = "60 70 180 180", "0 0 300 600"
html = f"""<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruoxi Option A step {STEP}</title>
<meta name="claude:search" content="Before and after comparison, front view only, face close-up and full body. {SEARCH}">
<link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6ebe5,#1f1519);--ink:light-dark(#2b1d24,#f2e6ea);--mut:light-dark(#7a6670,#bfa9b2);--card:light-dark(#fffaf7,#2b1e24);--line:light-dark(#ead7cf,#3d2a32);--ac:light-dark(#8e1b3a,#e2708c)}}
*{{box-sizing:border-box;min-width:0}} body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Mali,system-ui,sans-serif}}
main{{max-width:960px;margin:0 auto;padding:22px 16px 56px}} h1{{font-size:clamp(22px,4vw,30px);margin:0 0 6px}}
p{{color:var(--mut);margin:0 0 18px}} section{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;margin-bottom:18px}}
h2{{font-size:19px;color:var(--ac);margin:0 0 10px}} .g{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
figure{{margin:0}} .art{{background:#fff;border-radius:14px;overflow:hidden}} svg{{display:block;width:100%;height:auto}}
figcaption{{text-align:center;color:var(--mut);font-size:15px;margin-top:6px}} b{{color:var(--ink)}}
.full .art{{max-width:300px;margin:0 auto}}
</style></head><body><main>
<h1>รั่วซี · Option A · ขั้นที่ {STEP}: {TITLE}</h1>
<p>มุมหน้าตรงอย่างเดียว · {NOTE}</p>
<section><h2>ใบหน้า</h2><div class="g">
<figure><div class="art">{svg(old, "of", FACE)}</div><figcaption><b>ก่อน</b></figcaption></figure>
<figure><div class="art">{svg(new, "nf", FACE)}</div><figcaption><b>หลัง</b> · {TITLE}</figcaption></figure></div></section>
<section class="full"><h2>เต็มตัว</h2><div class="g">
<figure><div class="art">{svg(old, "ob", FULL)}</div><figcaption><b>ก่อน</b></figcaption></figure>
<figure><div class="art">{svg(new, "nb", FULL)}</div><figcaption><b>หลัง</b></figcaption></figure></div></section>
</main></body></html>"""
open(f"a_step{STEP}.html", "w").write(html)
print(len(html))
