# Builds storyboard_part1.html: Phase 02, scenes 01-03 (shots 01-16)
import scene
from scene import DEFS
from gfx import PREVIEW_CSS, PREVIEW_JS
import shots_s01, shots_s02, shots_s03

TIME = {'01': '0:00–0:03.5', '02': '0:03.5–0:06.5', '03': '0:06.5–0:10.5', '04': '0:10.5–0:14',
        '05': '0:14–0:16', '06': '0:16–0:17.5', '07': '0:17.5–0:20.5', '08': '0:20.5–0:22.5', '09': '0:22.5–0:24',
        '10a': '0:24–0:25.2', '10b': '0:25.2–0:26.5', '11': '0:26.5–0:28',
        '12': '0:28–0:31', '13': '0:31–0:34', '14': '0:34–0:36.5', '15': '0:36.5–0:39', '16': '0:39–0:42'}
SOUND = {'01': 'ดนตรีสร้างแรงบันดาลใจ (เปียโน+สตริงเบา) · เสียงเมาส์คลิก', '02': 'ดนตรีลดลงเหลือเปียโนต่ำ · เสียงนาฬิกาเดิน',
         '03': 'ดนตรีขึ้นสุด · whoosh ฝัน', '04': 'ดนตรีหยุดกะทันหัน · เสียงไม้กระทบ · ฝุ่น',
         '05': 'เสียงนาฬิกาปลุก · ฮิตกราฟิกกฎข้อ 1', '06': 'เครื่องยนต์กระบะ · Workplace comedy เริ่ม',
         '07': 'ตัดตามบีต: เสียงสแกนบาร์โค้ด · กล่องลงกระบะ · ประตูเหล็กเลื่อน', '08': 'ติ๊กนาฬิกา + UI tick ทีละแถว',
         '09': 'เพลงเบาลง · นาฬิกาเดิน', '10a': 'เสียงรอสาย · ตะวันพูด', '10b': 'ช่างพูด · เสียงนกหน้าบ้าน',
         '11': 'เงียบ เหลือพัดลม + นก', '12': 'Comedic suspense เริ่ม · คีย์บอร์ด · ฮิตกราฟิกกฎข้อ 2',
         '13': 'เครื่องคิดเลขกดนับเลข', '14': 'แคชเชียร์ "ติ๊ง" ทุกป้ายแดง', '15': 'ตัวเลขหมุน · บัซเซอร์ทุ้มตอนติดลบ',
         '16': 'ซิปกระเป๋าตังค์ · ถอนหายใจ'}
GFX = {'08', '13', '14', '15'}

SCENES = [
    ('Scene 01', 'จุดเริ่มต้นของหายนะ', '0:00–0:14', shots_s01.SHOTS),
    ('Scene 02', 'กฎข้อที่ 1 ต้องตื่นก่อนทุกคน', '0:14–0:28', shots_s02.SHOTS),
    ('Scene 03', 'กฎข้อที่ 2 งบประมาณเป็นเพียงจินตนาการ', '0:28–0:42', shots_s03.SHOTS),
]

ENV = [('ห้องทำงานอินทีเรีย', 'หน้าต่างวิวเมืองยามเช้า บอร์ดตัวอย่างลามิเนต โมเดลบ้านสีขาว จอ CAD', '01'),
       ('บ้านพ่อแม่ตอนกลางคืน', 'ไฟนีออนติดผนัง นาฬิกา ปฏิทิน รูปครอบครัว โต๊ะไม้ ใบแจ้งหนี้', '02'),
       ('หน้างานรีโนเวท', 'ผนังปูนเปลือย ร่องท่อไฟ เส้นมาร์กตู้ 240×60 หน้าต่างแสงแรง แผ่น HMR ม้านั่งตัดไม้', '04 09 10a 11'),
       ('ห้องนอนตะวันตอนกลางคืน', 'ตู้เสื้อผ้า กรอบรูป หน้าต่างวิวตึก เตียงด้านหลัง (ไม่มีชั้นหนังสือ)', '05 12 13 15'),
       ('ถนนหน้าบ้านก่อนรุ่งสาง', 'ทาวน์เฮาส์ ไฟถนนมีลำแสงและฝุ่น กระบะบรรทุกของ', '06'),
       ('ร้านวัสดุและฮาร์ดแวร์', 'ชั้นกล่องบานพับ รางลิ้นชัก เคาน์เตอร์ พนักงานร้าน', '07 16'),
       ('หน้าบ้านช่าง', 'เก้าอี้พลาสติก มอเตอร์ไซค์ กระถางต้นไม้ ชาเย็น', '10b')]

CSS = '''
:root{--stage:#0d0f14;--panel:#1b1f2b;--ink:#d4d6e0;--muted:#80849a;--line:#2a2e3a;--accent:#c9a8ff;color-scheme:dark;
--font:"IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif}
*{box-sizing:border-box;min-width:0}
html,body{background:var(--stage);color:var(--ink);margin:0}
body{font-family:var(--font);padding:28px max(16px,env(safe-area-inset-left,0px)) 56px max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto;display:grid;gap:40px}
header h1{font-size:28px;font-weight:600;margin:0 0 6px;line-height:1.2}
header p{margin:0;color:var(--muted);font-size:14px;line-height:1.7;max-width:900px}
.phase{display:inline-block;font-size:12px;color:var(--accent);border:1px solid #4a3d6e;border-radius:99px;padding:2px 10px;margin-bottom:10px}
.bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
button{font:inherit;font-size:14px;color:var(--ink);background:#1b1f2b;border:1px solid #3a3f50;border-radius:8px;padding:9px 14px;min-height:40px;cursor:pointer}
button:hover{border-color:var(--accent)}button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
h2{font-size:21px;font-weight:600;margin:0}h2 span{color:var(--muted);font-weight:400;font-size:14px;margin-left:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
figure{margin:0;display:grid;gap:8px;align-content:start}
.still{position:relative;border-radius:8px;overflow:hidden;box-shadow:0 0 0 1px var(--line);background:#000;cursor:zoom-in}
.still svg{display:block;width:100%;height:auto}
.num{position:absolute;right:8px;top:8px;background:#0d0f14cc;color:#fff;font-size:12px;font-weight:600;border-radius:6px;padding:2px 8px}
figcaption{font-size:13px;line-height:1.6;color:#b9bccb}
figcaption b{color:var(--ink);font-weight:600;display:block;font-size:14px}
figcaption .t{color:var(--accent);font-size:12px}
figcaption .snd{color:var(--muted);font-size:12px;display:block;margin-top:2px}
.replay{font-size:12px;padding:6px 10px;min-height:34px;justify-self:start}
body.nosub .sub{display:none}
body.safe .still::after{content:"";position:absolute;left:0;right:0;top:60%;height:15%;background:#ffd84a22;border-block:1px dashed #ffd84a88;pointer-events:none}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid var(--line);padding:9px 8px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:500;font-size:13px}td:last-child{white-space:nowrap;color:var(--accent)}
.notes{background:#151925;border:1px solid var(--line);border-radius:8px;padding:14px 18px}
.notes h3{margin:0 0 6px;font-size:15px}.notes ul{margin:0;padding-left:18px;font-size:14px;line-height:1.75;color:#b9bccb}
dialog{border:0;padding:0;background:transparent;max-width:min(92vw,560px)}dialog::backdrop{background:#000c}
dialog svg{display:block;width:100%;height:auto;max-height:92vh;border-radius:8px}
@media(max-width:600px){.grid{grid-template-columns:1fr 1fr;gap:12px}figcaption{font-size:12px}}
'''

def build():
    h = ['<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>Contractor Survival Guide · Storyboard 1</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Inter:wght@500;700&display=swap">'
         f'<style>{CSS}{PREVIEW_CSS}</style></head><body>'
         f'<svg width="0" height="0" style="position:absolute;width:0;height:0" aria-hidden="true"><defs>{DEFS}</defs></svg><div class="wrap">']
    h.append('<header><div class="phase">PHASE 02 · ฉากและสตอรีบอร์ด · ช่วงที่ 1/3 · รอตรวจ</div>'
             '<h1>เมื่อชีวิตบังคับให้ผมเป็นผู้รับเหมา · Scene 01–03</h1>'
             '<p>ภาพนิ่ง 17 เฟรม (ช็อต 01–16 โดยช็อต 10 แยกเป็นสองมุมตามผู้พูด) เฟรม 9:16 ออกแบบที่ 540×960 แล้วเรนเดอร์จริง 2160×3840 · '
             'ช่วง 60–75% ของความสูงเว้นไว้ให้ซับ · กราฟิก (08, 13, 14, 15) กดเล่นดูจังหวะการเคลื่อนไหวได้ · ตัวเลขทั้งหมดเป็นตัวอย่างสมมติ</p></header>')
    h.append('<div class="bar"><button id="bSub" aria-pressed="true">ซ่อนซับ</button><button id="bSafe" aria-pressed="false">แสดงพื้นที่ซับ</button><button id="bAll">เล่นกราฟิกทั้งหมด</button></div>')
    for sc, title, tm, shots in SCENES:
        h.append(f'<section style="display:grid;gap:14px"><h2>{sc} · {title}<span>{tm}</span></h2><div class="grid">')
        for n, fr, note, fn in shots:
            svg = fn()
            rep = '<button class="replay" onclick="replay(this.parentNode.querySelector(\'.still\'))">▶ เล่นกราฟิก</button>' if n in GFX else ''
            h.append(f'<figure><div class="still" data-n="{n}">{svg}<span class="num">{n}</span></div>{rep}'
                     f'<figcaption><b>{fr}</b><span class="t">{TIME[n]}</span> · {note}<span class="snd">เสียง: {SOUND[n]}</span></figcaption></figure>')
        h.append('</div></section>')
    h.append('<section style="display:grid;gap:12px"><h2>ฉากที่ใช้ในช่วงนี้<span>Foreground · Midground · Background ครบทุกฉาก</span></h2><div style="overflow-x:auto"><table><thead><tr><th>ฉาก</th><th>รายละเอียด</th><th>ช็อต</th></tr></thead><tbody>'
             + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in ENV) + '</tbody></table></div></section>')
    h.append('<section class="notes"><h3>เรื่องที่อยากให้ตรวจ</h3><ul>'
             '<li>ช็อต 10 แยกเป็น 10a (ตะวันพูด) กับ 10b (ช่างพูด) ตามกฎ "กล้องอยู่ที่คนพูด" ช่างที่โทรมาลาคือช่างหนุ่ม</li>'
             '<li>ช็อต 03 → 04 เป็น Match Cut: ตะวันยืนตำแหน่งและขนาดเดิมเป๊ะ เปลี่ยนจากกองเงินเป็นแผ่นข้างตู้ 60×160 ซม.</li>'
             '<li>กราฟิกช็อต 13–15 มีตะวันครึ่งตัวอยู่ใต้ซับ เพื่อไม่ให้เป็นสไลด์ลอย ๆ และให้เห็นปฏิกิริยา</li>'
             '<li>ตัวเลขงบตามบท: รับงาน 300,000 · ต้นทุน 210,000 · สำรอง 20,000 · กำไร 70,000 → ต้นทุนจริง 315,000 ขาดทุน 15,000 (ส่วนเพิ่มแยกเป็นวัสดุ 18k ขนส่ง 6.5k ค่าแรง 12k แก้งาน 18.5k อื่น ๆ 30k)</li>'
             '<li>คำว่า "แม่ง" ในช็อต 04 ใส่ตามบท ถ้าจะลงแพลตฟอร์มที่เข้มเรื่องคำหยาบ เปลี่ยนเป็น "ดีกว่าเยอะ" ได้</li>'
             '<li>ถ้าช่วงนี้ผ่าน จะทำต่อ Scene 04–06 (ช็อต 17–33) แล้ว Scene 07–09 (ช็อต 34–48)</li></ul></section>')
    h.append('<dialog id="zoom" aria-label="ภาพขยาย"></dialog></div><script>{' + PREVIEW_JS + '''
const B=document.body,bs=document.getElementById('bSub'),bf=document.getElementById('bSafe');
bs.onclick=()=>{const on=B.classList.toggle('nosub');bs.textContent=on?'แสดงซับ':'ซ่อนซับ';bs.setAttribute('aria-pressed',String(!on))};
bf.onclick=()=>{const on=B.classList.toggle('safe');bf.setAttribute('aria-pressed',String(on))};
document.getElementById('bAll').onclick=()=>document.querySelectorAll('.replay').forEach(b=>b.click());
const dz=document.getElementById('zoom');
document.querySelectorAll('.still').forEach(s=>s.addEventListener('click',()=>{dz.innerHTML='';dz.appendChild(s.querySelector('svg').cloneNode(true));dz.showModal()}));
dz.addEventListener('click',()=>dz.close());
}</script></body></html>''')
    open('storyboard_part1.html', 'w').write(''.join(h))

if __name__ == '__main__':
    build()
