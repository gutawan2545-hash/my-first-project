"""preview/phase05.html: Phase 05 storyboard, one scene per approval step.
Needs: python3 -I tools/storyboard.py && npm run render:storyboard"""
import base64, io, json, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
shots = json.loads((ROOT/'data/storyboard.json').read_text())
SCENE_INFO = {'S01': ('CHRISTMAS CAROUSEL', 'สวนสนุกคริสต์มาส', '00:00–01:10')}

def jpeg(path, w=1440):
    im = Image.open(path).convert('RGB'); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=85); return base64.b64encode(b.getvalue()).decode()

def esc(t):
    return (t or '–').replace('&', '&amp;').replace('<', '&lt;')

cards, strip = '', ''
total = sum(s['duration'] for s in shots)
for i, s in enumerate(shots):
    img = jpeg(ROOT/f'out/storyboard/element-{i:02d}.jpeg')
    pct = s['duration'] / total * 100
    strip += f'<a href="#{s["shot"]}" style="width:{pct:.2f}%" class="{"dlg" if s["dialogue"] else ""}" title="{s["shot"]} {s["start"]}–{s["end"]}">{s["shot"][-2:]}</a>'
    dl = ''
    if s['dialogue']:
        dl = (f'<div class="sub4"><div class="who">{esc(s["speaker"])}</div><div class="hz">{esc(s["dialogue"])}</div>'
              f'<div class="py">{esc(s["pinyin"])}</div><div class="tp">{esc(s["thai_phonetic"])}</div><div class="th">{esc(s["thai"])}</div></div>')
    rows = [('Camera Angle', s['camera_angle']), ('Shot Size', s['shot_size']), ('Camera Movement', s['camera_movement']),
            ('Character Position', s['character_position']), ('Character Action', s['character_action']),
            ('Facial Expression', s['facial_expression']), ('Sound Effects', s['sfx']), ('Background Music', s['bgm']),
            ('Transition', s['transition']), ('Asset Requirements', s['assets'])]
    tbl = ''.join(f'<tr><th>{a}</th><td>{esc(b)}</td></tr>' for a, b in rows)
    cards += f'''<article class="shot" id="{s["shot"]}">
<div class="head"><span class="sid">{s["scene"]} · {s["shot"]}</span><span class="tc">{s["start"]} → {s["end"]} · {s["duration"]} วินาที</span></div>
<div class="grid"><figure><img src="data:image/jpeg;base64,{img}" alt="{s["shot"]}"></figure>
<div>{dl or '<div class="nodlg">ไม่มีบทพูด</div>'}<table>{tbl}</table></div></div></article>'''

sid = 'S01'
en, th, tc = SCENE_INFO[sid]
html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 05 — Storyboard</title>
<style>
:root{{--bg:#141a2e;--card:#1d2540;--ink:#eef1f6;--mute:#a9b1c9;--pink:#e8a7b4;--purple:#8a78b8;--gold:#c99a4a;--note:#ff6b7d}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 "Noto Sans Thai","IBM Plex Sans Thai",system-ui,sans-serif}}
main{{max-width:1320px;margin:0 auto;padding:30px 20px 60px}} h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:20px;margin:30px 0 10px;color:var(--pink)}}
.sub{{color:var(--mute);font-size:14px}} .badge{{display:inline-block;background:var(--purple);color:#fff;border-radius:99px;padding:2px 12px;font-size:13px;margin-left:8px;vertical-align:middle}}
.legend{{display:flex;flex-wrap:wrap;gap:16px;margin:14px 0;font-size:13px;color:var(--mute)}} .legend b{{color:var(--note)}}
.strip{{display:flex;height:34px;border-radius:8px;overflow:hidden;margin:12px 0 4px;background:#0f1428}}
.strip a{{display:flex;align-items:center;justify-content:center;color:#fff;text-decoration:none;font-size:12px;border-right:2px solid var(--bg);background:#3a4468}}
.strip a.dlg{{background:#7b5d9a}} .shot{{background:var(--card);border-radius:14px;margin:18px 0;padding:14px}}
.head{{display:flex;justify-content:space-between;gap:10px;margin-bottom:10px}} .sid{{font-weight:700;color:var(--gold);font-size:17px}} .tc{{color:var(--mute);font-variant-numeric:tabular-nums}}
.grid{{display:grid;grid-template-columns:1.25fr 1fr;gap:16px}} @media(max-width:900px){{.grid{{grid-template-columns:1fr}}}}
figure{{margin:0}} figure img{{width:100%;border-radius:10px;display:block}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}} th{{text-align:left;color:var(--mute);font-weight:500;white-space:nowrap;padding:4px 10px 4px 0;vertical-align:top;width:150px}} td{{padding:4px 0;border-bottom:1px solid #2a3354}}
.sub4{{background:#121830;border-radius:10px;padding:10px 14px;margin-bottom:10px}} .who{{display:inline-block;background:#f4ece2;color:#1b1630;border-radius:99px;padding:0 12px;font-size:14px}}
.hz{{font-size:28px;font-weight:700;margin-top:4px}} .py{{color:#f6a9bf}} .tp{{color:#c9b6ff}} .th{{font-weight:700}}
.nodlg{{color:var(--mute);margin-bottom:10px}} .ask{{margin-top:30px;padding:16px 18px;border:1px solid var(--purple);border-radius:12px;background:#221b3a}}
ul{{padding-left:20px}} li{{margin:4px 0}}
</style></head><body><main>
<h1>EP.01 · Phase 05 Storyboard: {sid} {en} <span class="badge">รออนุมัติ</span></h1>
<div class="sub">{th} · {tc} · {len(shots)} ช็อต · รวม {total} วินาที · ภาพทุกช็อตเรนเดอร์จริงจาก Remotion (คอมโพสิชัน <code>Storyboard</code>) โดยประกอบจากฉาก ตัวละคร สีหน้า และพร็อพที่อนุมัติแล้ว</div>
<div class="legend"><span><b>เส้นประสีแดงชมพู</b> = โน้ตของ Storyboard: ลูกศรการเคลื่อนกล้อง/ตัวละคร กรอบ "เฟรมจบ" ตอนซูม</span><span>แถบมืดด้านล่าง = เขตซับ 4 บรรทัด (หน้าตัวละครที่พูดต้องอยู่เหนือเส้นนี้)</span></div>
<h2>ไทม์ไลน์ของฉาก</h2>
<div class="strip">{strip}</div><div class="sub">สีม่วง = ช็อตที่มีบทพูด · สีน้ำเงิน = ช็อตภาพ/บรรยากาศ · กดเพื่อไปที่ช็อต</div>
<h2>หลักที่ใช้วางช็อต</h2>
<ul>
<li>บทพูด ลำดับเหตุการณ์ และตัวละครตรงตามบทที่อนุมัติ ไม่ได้เปลี่ยน · เวลาเป็นค่าประมาณ จะปรับตามเสียงพากย์จริงใน Phase 06</li>
<li>กล้องอยู่ที่คนพูดเสมอ สลับ Wide / Medium / Close-up ไม่ใช้มุมเดิมซ้ำทั้งฉาก · คนฟังมีปฏิกิริยา (หันมอง ยิ้ม จิบเครื่องดื่ม)</li>
<li>ตัวละครหันหน้าตรงตามกฎ มองซ้ายขวาด้วยการเลื่อนหน้าและตาเล็กน้อย</li>
<li>Imaginary cutaway ใช้ฉากจินตนาการ ENV-08 เข้าออกด้วยฟองความคิด · มุกตลกตอนจบ: ฟองแตก ดนตรีหยุด เงียบ 3 วินาที</li>
<li>ภาพในช็อต S01-SH04 ใช้ม้าหมุนแบบนิ่งจากฉาก ตอนทำจริงจะใช้ PR-CAROUSEL แบบหมุนได้ (ทุกช็อตในสวนสนุกม้าหมุนจะหมุนตลอด)</li>
</ul>
{cards}
<div class="ask"><b>ขออนุมัติ:</b> Phase 05 Storyboard ฉาก S01 · ถ้าผ่านจะทำ S02 กฎการแลกของขวัญ (ห้องนั่งเล่น) ต่อ ด้วยรูปแบบเดียวกัน</div>
</main></body></html>"""
out = ROOT/'preview/phase05.html'
out.write_text(html)
print(out, out.stat().st_size // 1024, 'KB')
