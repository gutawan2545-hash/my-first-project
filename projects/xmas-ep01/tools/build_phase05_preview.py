"""preview/phase05/: Phase 05 storyboard page (index.html + sb/<shot>.jpg), all scenes.
Needs: python3 -I tools/storyboard.py && npm run render:storyboard"""
import json, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT/'preview/phase05'
(OUT/'sb').mkdir(parents=True, exist_ok=True)
shots = json.loads((ROOT/'data/storyboard.json').read_text())
frames = sorted((ROOT/'out/storyboard').glob('element-*.jpeg'))
assert len(frames) == len(shots), (len(frames), len(shots))

SCENE_INFO = {
    'S01': ('CHRISTMAS CAROUSEL', 'สวนสนุกคริสต์มาส', '00:00–01:10', 'ผ่าน · ตัดภาพฝัน รอตรวจ'),
    'S02': ('GIFT EXCHANGE RULES', 'กฎการแลกของขวัญ · ห้องนั่งเล่น', '01:10–02:30', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
    'S03': ('CHRISTMAS SHOPPING', 'ช็อปปิ้ง 4 ร้าน + แผนลับของพี่ชาย', '02:30–04:10', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
    'S04': ('THE GIFT DRAW', 'จับฉลาก + ตัวเลข 一–五', '04:10–05:20', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
    'S05': ('PHONE OR SOAP?', 'มือถือหรือสบู่ · เปิดกล่องเจอสบู่', '05:20–06:50', 'ผ่าน · ตัดภาพฝัน รอตรวจ'),
    'S06': ('OTHER CHRISTMAS GIFTS', 'ของขวัญของคนอื่น 06A–06D', '06:50–09:40', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
    'S07': ('THE BEST CHRISTMAS GIFT', 'เค้ก โกโก้ เดลต้า และรูปครอบครัว', '09:40–11:20', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
    'S08': ('CHINESE LEARNING REVIEW', 'ทบทวน 9 คำ 6 ประโยค 3 ควิซ', '11:20–13:40', 'ผ่าน · แก้สีบ้าน รอตรวจ'),
}

def esc(t):
    return (t or '–').replace('&', '&amp;').replace('<', '&lt;')

total = sum(s['duration'] for s in shots)
strip, nav, body, cur = '', '', '', None
for i, (s, f) in enumerate(zip(shots, frames)):
    im = Image.open(f).convert('RGB').resize((1280, 720), Image.LANCZOS)
    name = f'sb/{s["shot"]}.jpg'
    im.save(OUT/name, 'JPEG', quality=82)
    if s['scene'] != cur:
        cur = s['scene']; en, th, tc, st = SCENE_INFO[cur]
        n = sum(1 for x in shots if x['scene'] == cur)
        cls = 'ok' if st == 'อนุมัติแล้ว' else 'wait'
        body += f'<h2 id="{cur}">{cur} · {en} <span class="badge {cls}">{st}</span></h2><div class="sub">{th} · {tc} · {n} ช็อต</div>'
        nav += f'<a href="#{cur}">{cur}<small>{tc}</small></a>'
    strip += f'<a href="#{s["shot"]}" style="width:{s["duration"]/total*100:.3f}%" class="{"dlg" if s["dialogue"] else ""}" title="{s["shot"]} {s["start"]}–{s["end"]}"></a>'
    dl = ''
    if s['dialogue']:
        dl = (f'<div class="sub4"><div class="who">{esc(s["speaker"])}</div><div class="hz">{esc(s["dialogue"])}</div>'
              f'<div class="py">{esc(s["pinyin"])}</div><div class="tp">{esc(s["thai_phonetic"])}</div><div class="th">{esc(s["thai"])}</div></div>')
    rows = [('Camera Angle', s['camera_angle']), ('Shot Size', s['shot_size']), ('Camera Movement', s['camera_movement']),
            ('Character Position', s['character_position']), ('Character Action', s['character_action']),
            ('Facial Expression', s['facial_expression']), ('Sound Effects', s['sfx']), ('Background Music', s['bgm']),
            ('Transition', s['transition']), ('Asset Requirements', s['assets'])]
    tbl = ''.join(f'<tr><th>{a}</th><td>{esc(b)}</td></tr>' for a, b in rows)
    body += f'''<article class="shot" id="{s["shot"]}">
<div class="head"><span class="sid">{s["scene"]} · {s["shot"]}</span><span class="tc">{s["start"]} → {s["end"]} · {s["duration"]} วินาที</span></div>
<div class="grid"><figure><img loading="lazy" src="{name}" alt="{s["shot"]}" width="1280" height="720"></figure>
<div>{dl or '<div class="nodlg">ไม่มีบทพูด</div>'}<table>{tbl}</table></div></div></article>'''

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 05 — Storyboard</title>
<style>
:root{{--bg:#141a2e;--card:#1d2540;--ink:#eef1f6;--mute:#a9b1c9;--pink:#e8a7b4;--purple:#8a78b8;--gold:#c99a4a;--note:#ff6b7d}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 "Noto Sans Thai","IBM Plex Sans Thai",system-ui,sans-serif}}
main{{max-width:1320px;margin:0 auto;padding:30px 20px 60px}} h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:22px;margin:40px 0 2px;color:var(--pink);scroll-margin-top:70px}}
.sub{{color:var(--mute);font-size:14px}} .badge{{display:inline-block;color:#fff;border-radius:99px;padding:2px 12px;font-size:13px;margin-left:8px;vertical-align:middle}}
.badge.ok{{background:#2d6a52}} .badge.wait{{background:var(--purple)}}
nav{{position:sticky;top:0;z-index:5;background:#101528ee;display:flex;gap:6px;flex-wrap:wrap;padding:8px 0;margin:12px 0}}
nav a{{color:var(--ink);text-decoration:none;background:#27304f;border-radius:8px;padding:4px 10px;font-weight:700;font-size:14px}} nav small{{display:block;font-weight:400;color:var(--mute);font-size:11px}}
.legend{{display:flex;flex-wrap:wrap;gap:16px;margin:14px 0;font-size:13px;color:var(--mute)}} .legend b{{color:var(--note)}}
.strip{{display:flex;height:26px;border-radius:8px;overflow:hidden;margin:12px 0 4px;background:#0f1428}}
.strip a{{display:block;border-right:1px solid var(--bg);background:#3a4468}} .strip a.dlg{{background:#7b5d9a}}
.shot{{background:var(--card);border-radius:14px;margin:16px 0;padding:14px}}
.head{{display:flex;justify-content:space-between;gap:10px;margin-bottom:10px}} .sid{{font-weight:700;color:var(--gold);font-size:17px}} .tc{{color:var(--mute);font-variant-numeric:tabular-nums}}
.grid{{display:grid;grid-template-columns:1.25fr 1fr;gap:16px}} @media(max-width:900px){{.grid{{grid-template-columns:1fr}}}}
figure{{margin:0}} figure img{{width:100%;height:auto;border-radius:10px;display:block;background:#0f1428}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}} th{{text-align:left;color:var(--mute);font-weight:500;white-space:nowrap;padding:4px 10px 4px 0;vertical-align:top;width:150px}} td{{padding:4px 0;border-bottom:1px solid #2a3354}}
.sub4{{background:#121830;border-radius:10px;padding:10px 14px;margin-bottom:10px}} .who{{display:inline-block;background:#f4ece2;color:#1b1630;border-radius:99px;padding:0 12px;font-size:14px}}
.hz{{font-size:26px;font-weight:700;margin-top:4px}} .py{{color:#f6a9bf}} .tp{{color:#c9b6ff}} .th{{font-weight:700}}
.nodlg{{color:var(--mute);margin-bottom:10px}} .ask{{margin-top:30px;padding:16px 18px;border:1px solid var(--purple);border-radius:12px;background:#221b3a}}
ul{{padding-left:20px}} li{{margin:4px 0}}
</style></head><body><main>
<h1>EP.01 · Phase 05 Storyboard ครบทั้งตอน</h1>
<div class="sub">8 ฉาก · {len(shots)} ช็อต · รวม {total//60}:{total%60:02d} นาที · ภาพทุกช็อตเรนเดอร์จริงจาก Remotion (คอมโพสิชัน <code>Storyboard</code>) โดยประกอบจากฉาก ตัวละคร สีหน้า และพร็อพที่อนุมัติแล้ว · ทุกฉากผ่านแล้ว รอตรวจเฉพาะส่วนที่แก้รอบนี้</div>
<nav>{nav}</nav>
<div class="legend"><span><b>เส้นประสีแดงชมพู</b> = โน้ตของ Storyboard: ลูกศรการเคลื่อนกล้อง/ตัวละคร กรอบ "เฟรมจบ" ตอนซูม ป้ายบอกเอฟเฟกต์</span><span>แถบมืดด้านล่าง = เขตซับ 4 บรรทัด</span></div>
<div class="strip">{strip}</div><div class="sub">ไทม์ไลน์ทั้งตอน: สีม่วง = ช็อตที่มีบทพูด/เสียงอ่าน · สีน้ำเงิน = ช็อตภาพ · กดเพื่อไปที่ช็อต</div>
<h2 style="color:var(--ink)">แก้ตามรีวิวรอบนี้</h2>
<ul>
<li><b>สีในบ้านสดใสขึ้น (อนุมัติแล้ว)</b> (ห้องนั่งเล่น ENV-02 และห้องนอนพี่ชาย ENV-07): ผนังครีมอุ่น บัวและผนังล่างสีขาวนวล พื้นไม้สีน้ำผึ้ง เตาผิงสีขาว ม่านแดง โซฟาเขียวสดขึ้น แสงอุ่นจากหน้าต่าง · ลดสีม่วงลง เหลือแค่ลูกบอลบนต้นไม้และถุงเท้าบางอัน · ชมพูยังอยู่ที่พรม ม่านห้องนอน และของประดับ</li>
<li><b>ตัดภาพฝันออกทั้งหมด</b>: S01 ตัดช็อตเสี่ยวเยว่บนเวทีเมฆ และเอาฟองความคิดออกจากช็อตถัดมา (บทพูดครบเหมือนเดิม) · S05 ตัดช็อต EXPECTATION ที่สวนสนุก ช็อตเปิดกล่องเจอสบู่ตัดตรง ไม่มีป้าย REALITY · เวลาที่หายไปเกลี่ยให้ช็อตข้างเคียง เวลาแต่ละฉากและทั้งตอนเท่าเดิม · เลขช็อตเรียงใหม่ (S01 เหลือ 11 ช็อต S05 เหลือ 15 ช็อต)</li>
<li><b>เลิกใช้ฉากหน้าชัดหลังเบลอ</b>: ตัวละครทุกคนคมชัดทุกช็อต · ช็อตที่มีการ์ดกราฟิกใช้หรี่ฉากหลังลงเล็กน้อยแทนการเบลอ · ช็อตที่เคยเขียนว่า Rack focus เปลี่ยนเป็นแพนหรือดันกล้อง</li>
<li>ฉบับเดิมสำรองไว้ที่ assets/environments/_superseded/v1-before-bright/ และ tools/_superseded/</li>
</ul>
<h2 style="color:var(--ink)">หลักที่ใช้วางช็อต</h2>
<ul>
<li>บทพูด ลำดับเหตุการณ์ ตัวละคร และการจับฉลากตรงตามบทที่อนุมัติ ไม่ได้เปลี่ยน · เวลาเป็นค่าประมาณ จะปรับตามเสียงพากย์จริงใน Phase 06</li>
<li>กล้องอยู่ที่คนพูดทุกประโยค สลับ Wide / Medium / Close-up / ECU · คนฟังมีปฏิกิริยา · ทุกคนในเฟรมคมชัด ไม่ใช้ระยะชัดตื้น (บอกคนพูดด้วยการจัดเฟรมและกล้อง)</li>
<li>ตัดภาพแบบซูมเบลอ + เสียงวูบ เฉพาะตอนเปลี่ยนสถานที่หรือเข้าเหตุการณ์สำคัญ · ระหว่างร้านในฉาก S03 ใช้ Whip pan · มีป้ายชื่อสถานที่เลื่อนเข้าทุกที่ใหม่</li>
<li>เทคนิคตามบรีฟ: Comedy montage (S03D, S06B), Awkward silence (S01, S05, S07), Reaction shot ของเดลต้า (แมวไม่พูด), Freeze frame (S07)</li>
<li>กราฟิกทุกชิ้น (ราคา ตัวเลข 一–五 คำศัพท์ รูปประโยค ควิซ) เลื่อน/เด้งเข้า ไม่โผล่เฉย ๆ · ควิซนับถอยหลัง 5 วินาทีก่อนเฉลย</li>
<li>ในฉากห้องนั่งเล่น เสี่ยวเยว่ถือสบู่ต่อเนื่องตั้งแต่ S05 ถึงรูปครอบครัว (ความต่อเนื่อง)</li>
</ul>
<h2 style="color:var(--ink)">ข้อจำกัดของภาพ Storyboard (จะทำจริงใน Phase 07)</h2>
<ul>
<li>ตัวละครที่อนุมัติมีท่ายืนหน้าตรงท่าเดียว ท่าทางอย่างชูมือ โบกมือ ชี้ ประนมมือ เขียนไว้ในช่อง Character Action แต่ภาพนิ่งยังเป็นท่ายืน · ของที่ถืออยู่วางไว้ที่มือ</li>
<li>S07 "นั่งกินเค้ก" วาดเป็นนั่งบนเบาะหลังโต๊ะเตี้ย โต๊ะบังช่วงล่าง (ไม่ต้องวาดท่านั่งใหม่) · ถ้าต้องการท่านั่งจริงต้องเพิ่มชุดท่าตัวละคร</li>
<li>เดลต้ามีท่านั่งท่าเดียว ช็อต "นอนหลับ/นอนหงายในกล่อง" ใช้ท่านั่งหลับตาแทน</li>
<li>ม้าหมุนในภาพเป็นแบบนิ่ง ตอนทำจริงใช้ PR-CAROUSEL แบบหมุนได้</li>
</ul>
{body}
<div class="ask"><b>ขออนุมัติ:</b> การตัดภาพฝันใน S01 และ S05 และการเลิกเบลอ · ถ้าผ่าน Phase 05 จะครบ และเริ่ม Phase 06 Animatic ได้</div>
</main></body></html>"""
(OUT/'index.html').write_text(html)
print(OUT/'index.html', (OUT/'index.html').stat().st_size // 1024, 'KB ·', len(list((OUT/'sb').glob('*.jpg'))), 'images')
