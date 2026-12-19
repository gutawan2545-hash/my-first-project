"""preview/phase06/: Phase 06 animatic page (index.html + v/<scene>.mp4 cut from out/animatic.mp4).
Needs: python3 -I tools/vo_temp.py && python3 -I tools/animatic.py && SB_CLEAN=1 python3 -I tools/storyboard.py
       && npm run render:animatic-plates && python3 -I tools/animatic_plates.py && npm run render:animatic"""
import json, pathlib, subprocess, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT/'preview/phase06'
(OUT/'v').mkdir(parents=True, exist_ok=True)
shots = json.loads((ROOT/'data/animatic.json').read_text())
vo = json.loads((ROOT/'data/vo_temp.json').read_text())
SRC = ROOT/'out/animatic.mp4'

TITLE = {'S01': 'สวนสนุกคริสต์มาส', 'S02': 'กฎการแลกของขวัญ', 'S03': 'ช็อปปิ้ง 4 ร้าน + แผนลับของพี่ชาย',
         'S04': 'จับฉลาก + ตัวเลข 一–五', 'S05': 'มือถือหรือสบู่', 'S06': 'ของขวัญของคนอื่น 06A–06D',
         'S07': 'เค้ก โกโก้ เดลต้า และรูปครอบครัว', 'S08': 'ทบทวน 9 คำ 6 ประโยค 3 ควิซ'}
PLAN = {'S01': 70, 'S02': 80, 'S03': 100, 'S04': 70, 'S05': 90, 'S06': 170, 'S07': 100, 'S08': 140}
KIND = {'dialogue': 'บทพูด', 'reading': 'อ่านตาม', 'quiz': 'ควิซ', 'silent': 'ไม่มีเสียงพูด'}

def tc(t):
    return f'{int(t // 60):02d}:{t % 60:04.1f}'

def esc(t):
    return (t or '–').replace('&', '&amp;').replace('<', '&lt;')

scenes = collections.OrderedDict()
for s in shots:
    scenes.setdefault(s['shot'][:3], []).append(s)

total = sum(s['dur'] for s in shots)
nav, body, rows_all = '', '', ''
for sc, ss in scenes.items():
    a, b = ss[0]['start'], ss[-1]['start'] + ss[-1]['dur']
    dst = OUT/f'v/{sc}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', str(SRC), '-t', f'{b - a:.3f}',
                    '-c:v', 'libx264', '-crf', '27', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                    '-c:a', 'aac', '-b:a', '112k', str(dst)], check=True)
    mb = dst.stat().st_size / 1e6
    d = b - a
    diff = d - PLAN[sc]
    nav += f'<a href="#{sc}">{sc}<small>{tc(a)}</small></a>'
    rows = ''
    for s in ss:
        ch = s['dur'] - s['plan']
        cls = 'up' if ch > 0.05 else ('dn' if ch < -0.05 else '')
        rows += (f'<tr><td class="mono">{s["shot"]}</td><td class="mono">{tc(s["start"])}</td><td>{KIND[s["kind"]]}</td>'
                 f'<td>{esc(s["speaker"])}</td><td class="mono">{s["vo_sec"]:.1f}</td><td class="mono">{s["plan"]:.1f}</td>'
                 f'<td class="mono">{s["dur"]:.1f}</td><td class="mono {cls}">{ch:+.1f}</td></tr>')
    body += f'''<section id="{sc}"><h2>{sc} · {TITLE[sc]}</h2>
<div class="sub">{tc(a)} → {tc(b)} · {len(ss)} ช็อต · ยาว {d:.1f} วินาที (แผนเดิม {PLAN[sc]} วินาที, {diff:+.1f}) · ไฟล์ {mb:.1f} MB</div>
<video controls preload="metadata" src="v/{sc}.mp4" width="1280" height="720"></video>
<details><summary>ตารางเวลาแต่ละช็อต</summary><table><tr><th>ช็อต</th><th>เริ่ม</th><th>ประเภท</th><th>ผู้พูด</th><th>เสียง (วิ)</th><th>แผนเดิม</th><th>Animatic</th><th>ต่าง</th></tr>{rows}</table></details></section>'''

cast = [('小月 เสี่ยวเย่ว์ (พี่สาว)', 'Xiaoyu'), ('弟弟 ตี้ตี้ (น้องชาย)', 'Lily Xu (เสียงเด็ก ผู้หญิงพากย์)'),
        ('哥哥 เกอเกอ (พี่ชาย)', 'Muye'), ('妈妈 แม่', 'Mei'), ('爸爸 พ่อ', 'Ming'), ('พนักงานร้าน', 'Henry'),
        ('德尔塔 เดลต้า (แมว)', 'ไม่พูด')]
cast_html = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in cast)
vo_total = sum(v['seconds'] for v in vo)

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP.01 Phase 06 — Animatic</title>
<style>
:root{{--bg:#141a2e;--card:#1d2540;--ink:#eef1f6;--mute:#a9b1c9;--pink:#e8a7b4;--purple:#8a78b8;--gold:#c99a4a}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 "Noto Sans Thai","IBM Plex Sans Thai",system-ui,sans-serif}}
main{{max-width:1320px;margin:0 auto;padding:30px 20px 60px}} h1{{font-size:28px;margin:0 0 4px}}
h2{{font-size:22px;margin:44px 0 2px;color:var(--pink);scroll-margin-top:70px}} h3{{color:var(--gold);margin:26px 0 6px}}
.sub{{color:var(--mute);margin-bottom:10px}} nav{{position:sticky;top:0;background:#141a2ef2;padding:10px 0;display:flex;gap:8px;flex-wrap:wrap;z-index:2}}
nav a{{color:var(--ink);text-decoration:none;background:var(--card);padding:6px 12px;border-radius:10px;font-weight:600}} nav small{{display:block;color:var(--mute);font-weight:400;font-size:12px}}
video{{width:100%;height:auto;border-radius:12px;background:#000;display:block}}
.card{{background:var(--card);border-radius:14px;padding:16px 20px;margin:16px 0}} .ask{{border:2px solid var(--pink)}}
table{{border-collapse:collapse;width:100%;margin-top:8px;font-size:14px}} th,td{{text-align:left;padding:5px 10px;border-bottom:1px solid #2c365a;vertical-align:top}}
th{{color:var(--mute);font-weight:500}} .mono{{font-variant-numeric:tabular-nums}} .up{{color:#f2c46d}} .dn{{color:#9cc8ff}}
details summary{{cursor:pointer;color:var(--purple);margin-top:10px;font-weight:600}} .big{{font-size:34px;font-weight:700;color:var(--gold)}}
ul{{margin:6px 0;padding-left:22px}}
</style></head><body><main>
<h1>EP.01 圣诞节，你收到了什么礼物？ · Phase 06 Animatic</h1>
<div class="sub">วิดีโอร่างจาก Storyboard ที่อนุมัติแล้ว + ตัวละครเคลื่อนไหว + เพลงและเสียงเอฟเฟกต์ + เสียงพากย์ชั่วคราว + ซับ 4 บรรทัด · ไฟล์ดูตัวอย่าง 1920×1080 (งานจริง 3840×2160 · 30 fps)</div>
<div class="card"><span class="big">{tc(total)}</span> &nbsp;ความยาวรวม (แผนใน Storyboard 13:40) · {len(shots)} ช็อต · เสียงพูด {len(vo)} คลิป รวม {vo_total:.0f} วินาที</div>
<nav>{nav}</nav>
{body}
<h3>จังหวะเรื่อง (ปรับรอบ 2: กระชับขึ้น)</h3>
<div class="card"><ul>
<li>ช็อตบทพูด: เว้นแค่ 0.3 วินาทีก่อนพูด + ความยาวเสียง + 0.45 วินาทีท้าย (เดิม 0.45 / 0.6) และตัดเวลาค้างหลังพูดจบออก เหลือขั้นต่ำ 60% ของเวลาใน Storyboard (เดิม 70%) พอให้เห็นท่าทาง · ยังไม่สั้นกว่าเวลาอ่านซับไทย</li>
<li>ช็อตไม่มีเสียงพูด (ฉากเปิด เดินเข้า ปฏิกิริยา เปิดกล่อง): ตัดให้สั้นลงทีละช็อต เช่น ฉากเปิดสวนสนุก 9 → 5.7 วินาที กล่องซ้อนกล่อง 9 → 7.5 วินาที · จังหวะเงียบที่เป็นมุก (เดลต้ามองกล้อง ความเงียบหลังเปิดเจอสบู่) คงไว้เท่าเดิม</li>
<li>ช็อตอ่านตามและควิซ (S04, S05, S08): คงช่วงเว้นให้คนดูพูดตามและคิดคำตอบไว้เท่าเดิม</li>
<li>ความยาวรวม 11:36 → {tc(total)} ยังอยู่ในกรอบ 10–15 นาทีตาม brief · เสียงเอฟเฟกต์และการเดินเข้าฉากเลื่อนตามเวลาใหม่ทั้งหมด</li>
</ul></div>
<h3>ซับแยกสีตามกลุ่มคำ (ครบทุกบทแล้ว)</h3>
<div class="card"><ul>
<li>ทั้ง 85 บทพูดแยกสีแบบเดียวกับฉากที่ 1: คำเดียวกันใช้สีเดียวกันทั้งตัวจีน พินอิน และคำอ่านไทย</li>
<li><span style="color:#c9b6ff">ม่วง</span> คน (我 你 我们) · <span style="color:#f6a9bf">ชมพู</span> กริยา ความรู้สึก คำคุณศัพท์ (喜欢 想要 好看) · <span style="color:#9edcb0">เขียว</span> สิ่งของ เงิน (礼物 手机 钱) · <span style="color:#9cc8ff">ฟ้า</span> ที่นี่ อันนี้ เวลา (这里 这个 今天) · <span style="color:#f2c46d">ทอง</span> คำอุทาน ตัวเลข ลักษณนาม (哇 五百 一个) · <span style="color:#efe4cf">ขาวนวล</span> คำช่วย (吗 了 吧)</li>
</ul></div>
<h3>เสียงพากย์ชั่วคราว (ElevenLabs, ภาษาจีนกลาง)</h3>
<div class="card"><table><tr><th>ตัวละคร</th><th>เสียงชั่วคราว</th></tr>{cast_html}</table>
<p class="sub">เป็นเสียงชั่วคราวสำหรับตรวจจังหวะเท่านั้น ใช้แทนเสียงจริงไม่ได้ ถ้าได้เสียงพากย์จริงแล้วจะจับเวลาใหม่ด้วยสคริปต์เดิม</p></div>
<h3>การเคลื่อนไหว (ใส่ครบทุกช็อตแล้ว)</h3>
<div class="card"><ul>
<li>ตัวละครทุกตัว: กะพริบตาเป็นจังหวะสุ่ม ปากขยับตามเสียงพากย์ของคนที่พูดเท่านั้น หายใจ ตัวโยกเบา ๆ หัวขยับและพยักหน้าตอนพูด แขนแกว่งที่หัวไหล่ คนฟังเอียงหัวไปหาคนพูด</li>
<li>เดินเข้าฉาก (ขาก้าวสลับ แขนแกว่ง ตัวกระเพื่อม): S01-SH02 เสี่ยวเยว่กับน้องชาย · S02-SH01 คุณแม่ก้าวเข้ากลางวง · S03A-SH01 เสี่ยวเยว่ · S03B-SH01 น้องชาย · S03C-SH01 คุณแม่ · S08-SH01 เสี่ยวเยว่</li>
<li>สวนสนุก (S01, S08): ชิงช้าสวรรค์หมุน (กระเช้าตั้งตรง) ม้าหมุนหมุน ไฟประดับกะพริบ หิมะตก คนเดินเล่นด้านหลังเดินไปมา</li>
<li>ควันลอยจากแก้วเครื่องดื่มร้อนและแก้วโกโก้ (S01, S07)</li>
<li>แขนที่ถือของหรืออยู่หลังโต๊ะจะนิ่ง เพื่อไม่ให้ของหลุดมือ · ตัวละครที่ถูกขอบจอตัดจะไม่โยกหัว</li>
<li>มุมซ้ายบนยังมีรหัสช็อตและเวลาไว้สำหรับอ้างอิงตอนตรวจ</li>
</ul></div>
<h3>เพลงและเสียงเอฟเฟกต์ (ตามคอลัมน์ SFX/BGM ใน Storyboard)</h3>
<div class="card"><ul>
<li>เพลง 11 แบบเปลี่ยนตามฉาก: สวนสนุก · ในบ้าน · แผนร้าย (พิซซิคาโต) · ช็อปปิ้ง · ตลก (บาสซูน) · ปาร์ตี้ · ลุ้น · สนุก · เรียน (มาริมบา) · น่ารัก (ไซโลโฟน) · อบอุ่น (เปียโน + เชลโล)</li>
<li>เสียงเอฟเฟกต์ 70 แบบ เช่น ไฟเตาผิง กระดิ่งประตูร้าน เครื่องคิดเงิน ฉีกกระดาษห่อ กลองรัว แผ่นเสียงสะดุด ระฆังไล่โน้ต 一–五 เสียงแมว ชัตเตอร์ ป๊อปตอนการ์ดขึ้น ติ๊กต็อกและคลิกตอนควิซ</li>
<li>เพลงเบากว่าเสียงพูดราว 10 dB และหลบลงอีกตอนมีคนพูด · เปลี่ยนเพลงแบบเฟดไม่ตัดห้วน ยกเว้นจุดที่ Storyboard สั่งให้หยุด/เงียบ · ปรับความดังรวม −16 LUFS</li>
<li>เสียงพากย์ยังเป็นเสียงชั่วคราว (ตารางด้านบน)</li>
</ul></div>
<div class="card ask"><b>ขออนุมัติ Phase 06 Animatic</b><br>ช่วยตรวจการเคลื่อนไหว เพลง เสียงเอฟเฟกต์ จังหวะตลก และความเร็วซับค่ะ ถ้าช็อตไหนอยากแก้ บอกรหัสช็อตได้เลย</div>
</main></body></html>"""
(OUT/'index.html').write_text(html, encoding='utf-8')
print('wrote', OUT/'index.html', f'{total:.1f}s')
