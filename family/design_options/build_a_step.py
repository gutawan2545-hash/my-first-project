"""Option A, step-by-step edits: before/after page (front view only)."""
import importlib.util, sys
import ruoxi_vector as new

spec = importlib.util.spec_from_file_location("old", "backup/ruoxi_vector_before_A_slim.py")
old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)

def svg(m, p, vb):
    inner, _, _ = m.build("A", p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>'

FACE, FULL = "60 70 180 180", "0 0 300 600"
html = f"""<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruoxi Option A step 1</title>
<meta name="claude:search" content="Before and after comparison of a simple flat cartoon girl with long black hair, straight bangs and a red bow: the face is made slightly slimmer and longer while keeping round pink cheeks. Front view only, face close-up and full body.">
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
<h1>รั่วซี · Option A · ขั้นที่ 1: หน้าเรียวลง</h1>
<p>กลับมาใช้ Option A แบบแรก มุมหน้าตรงอย่างเดียว · แก้จุดเดียว: หน้าแคบลงเล็กน้อยและยาวขึ้นนิดหน่อย คางเรียวลงแต่ยังมน แก้มยังอิ่มและยังมีบลัชชมพู · ผม โบว์ และชุดยังเหมือนเดิม</p>
<section><h2>ใบหน้า</h2><div class="g">
<figure><div class="art">{svg(old, "of", FACE)}</div><figcaption><b>ก่อน</b></figcaption></figure>
<figure><div class="art">{svg(new, "nf", FACE)}</div><figcaption><b>หลัง</b> · หน้าเรียวลง</figcaption></figure></div></section>
<section class="full"><h2>เต็มตัว</h2><div class="g">
<figure><div class="art">{svg(old, "ob", FULL)}</div><figcaption><b>ก่อน</b></figcaption></figure>
<figure><div class="art">{svg(new, "nb", FULL)}</div><figcaption><b>หลัง</b></figcaption></figure></div></section>
</main></body></html>"""
open("a_step1.html", "w").write(html)
print(len(html))
