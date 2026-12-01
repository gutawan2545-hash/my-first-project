"""Builds preprod.html for 'Cats vs Dogs in Ancient Egypt': silent animatic (estimated timing), script & fact check,
character sheet, storyboard grouped by scene, colour script and lighting preview."""
import json, html, re
from core import DEFS
from chars import EG_DEFS, EXTRA_CSS
from shots import SHOTS
from charsheet import sheet, PALETTE
from css import ANIM_CSS
from script import VO, SUBS as SUBCH, PLAN, EDITS, build_timeline
from page_parts import CSS, JS

e = html.escape
TL = build_timeline()
TOTAL = TL['total']
B = {s['id']: s for s in SHOTS}
T = {s['id']: s for s in TL['shots']}
def fmt(t): return f'{int(t//60)}:{t%60:04.1f}'

SCENES = [(1, 'เปิดเรื่องแมว VS หมา', ['v1']), (2, 'ใครเลี้ยงหมาและแมวได้บ้าง', ['v2']), (3, 'แมว ผู้พิทักษ์เสบียง', ['v3']),
          (4, 'จากสัตว์เลี้ยงสู่สัญลักษณ์ศักดิ์สิทธิ์', ['v4']), (5, 'แมวของเจ้าชายอียิปต์', ['v5a', 'v5b']), (6, 'สุนัข เพื่อนนักล่าและผู้พิทักษ์', ['v6a', 'v6b']),
          (7, 'สุนัขที่ได้รับเกียรติจากกษัตริย์', ['v7']), (8, 'อนูบิสและโลกหลังความตาย', ['v8']), (9, 'เมื่อสัตว์เลี้ยงจากไป', ['v9']),
          (10, 'ความจริงเบื้องหลังมัมมี่สัตว์', ['v10']), (11, 'สรุปแมว VS หมา', ['v11']), (12, 'บทสรุปและมุกปิดท้าย', ['v12a', 'v12b'])]

sb = ''
for n, name, keys in SCENES:
    ids = [s['id'] for s in SHOTS if s['scene'] == n]
    t0, t1 = T[ids[0]]['t0'], T[ids[-1]]['t1']
    narr = ' '.join(VO[k] for k in keys)
    cards = ''
    for i, sid in enumerate(ids):
        s = B[sid]; nt = s['notes']; tt = T[sid]
        tr = {'cut': 'ตัดชน', 'dis': 'ภาพจางซ้อน', 'whoosh': 'ซูมเบลอ + วูบ', 'push': 'ดันผ่าน'}[s['trans'].split(':')[0]]
        cards += (f'<article class="shot"><div class="frame"><svg class="sbsvg" data-sid="{sid}" viewBox="0 0 540 960" data-cam="{s["cam"]}" data-dur="{s["dur"]}" data-key="{s["key"]}" role="img" aria-label="{e(s["title"])}">'
                  f'<g clip-path="url(#frame)">{s["body"]}</g><g class="guide"><rect x="20" y="576" width="500" height="144" fill="none" stroke="#fff" stroke-opacity=".7" stroke-dasharray="6 5" stroke-width="2"/></g></svg>'
                  f'<button class="playshot" data-t="{tt["t0"]}" type="button">ดูในแอนิมาติก</button></div>'
                  f'<div class="meta"><p class="when">ช็อต {SHOTS.index(s)+1} · {fmt(tt["t0"])}–{fmt(tt["t1"])} ({tt["dur"]:.1f} วิ) · เข้าด้วย{tr}</p><h3>{e(s["title"])}</h3>'
                  f'<dl><dt>กล้อง</dt><dd>{e(nt.get("cam",""))}</dd><dt>แสง</dt><dd>{e(nt.get("light",""))}</dd><dt>เคลื่อนไหว</dt><dd>{e(nt.get("anim",""))}</dd><dt>เสียง</dt><dd>{e(nt.get("sfx",""))}</dd></dl></div></article>')
    edit = ''.join(f'<p class="edit">แก้บท: {e(EDITS[k])}</p>' for k in keys if k in EDITS)
    sb += (f'<section class="scene" id="scene-{n}"><header class="schead"><span class="scno">ฉาก {n:02d}</span><h3>{e(name)}</h3><span class="sctime">{fmt(t0)}–{fmt(t1)} · {len(ids)} ช็อต</span></header>'
           f'<blockquote class="narr">“{e(narr)}”</blockquote>{edit}<div class="sb-grid">{cards}</div></section>')

FACTS = [
    ('ข้อเท็จจริง', 'Herodotus, Histories 2.66: ถ้าแมวตายตามธรรมชาติ คนในบ้านโกนคิ้ว ถ้าสุนัขตาย โกนทั้งตัวรวมศีรษะ', 'ใช้ได้ บนจอระบุว่าเป็นคำบอกเล่าของนักเขียนกรีก (ราว 430 ปีก่อน ค.ศ.) ไม่ใช่หลักฐานว่าทำกันทั่วอียิปต์'),
    ('ข้อเท็จจริง', 'โลงหินปูนของแมวทามิว (Ta-Miu) ของเจ้าชายทุตโมส พระโอรสฟาโรห์อเมนโฮเทปที่ 3 อยู่ที่พิพิธภัณฑ์อียิปต์ ไคโร (JE 30172) ด้านข้างสลักภาพแมวหน้าโต๊ะเครื่องเซ่น', 'ใช้ได้ ภาพในคลิปเป็นภาพวาดจำลองและติดป้ายไว้'),
    ('ข้อเท็จจริง', 'Reisner (1936): แผ่นหินจารึก 10 แถว พบที่กีซา ต.ค. 1935 เล่าว่ากษัตริย์พระราชทานผ้า เครื่องหอม และน้ำมันหอมสำหรับฝังสุนัขชื่ออาบูติยู ซึ่งเป็นสุนัขเฝ้าองค์', 'ใช้ได้ ไม่ทราบพระนามกษัตริย์ และไม่พบหลุมศพหรือมัมมี่ของสุนัข จึงขึ้นไว้บนจอด้วย'),
    ('ความเชื่อ', 'บัสเตต: เทพีผู้ปกป้องบ้าน ครอบครัว ความอุดมสมบูรณ์ ปรากฏเป็นแมวหรือหญิงศีรษะแมว (ยุคแรกเป็นสิงโตตัวเมีย)', 'ใช้ได้ ป้ายบนจอเขียนว่า "ความเชื่อทางศาสนา"'),
    ('ความเชื่อ', 'อนูบิส: ศีรษะสัตว์ตระกูลสุนัข (หมาจิ้งจอก/หมาป่าแอฟริกัน) เกี่ยวกับการทำมัมมี่และการปกป้องผู้ตาย · การชั่งหัวใจกับขนนกแห่งมาอัตมาจากคัมภีร์ของผู้ตาย', 'ใช้ได้ บทใช้คำว่า "สัตว์ตระกูลสุนัข" ตามโจทย์ ส่วนกราฟิกตาชั่งเขียนกำกับว่าเป็นความเชื่อ'),
    ('ข้อเท็จจริง', 'Johnston et al., Scientific Reports 10:14113 (2020): สแกน micro-CT มัมมี่แมว นก และงู ที่ Egypt Centre (Swansea) พบว่ามัมมี่แมวเป็นลูกแมวอายุไม่ถึง 5 เดือน คอน่าจะถูกหักโดยเจตนา', 'รองรับฉาก 10 กราฟิกสแกนเป็นภาพจำลองแนวคิด ไม่ใช่ภาพสแกนจริง'),
    ('ข้อเท็จจริง', 'Nicholson, Ikram & Mills, Antiquity 89 (2015): สุสานอนูบิสที่ซักคาราเหนือมีมัมมี่สัตว์ราว 7.8–8 ล้านตัว ส่วนใหญ่เป็นสุนัข นักวิจัยเห็นว่าน่าจะมีการเพาะเลี้ยง', 'ตัวเลขเป็นค่าประมาณ บทจึงแก้เป็น "หลักฐานบ่งชี้ว่า"'),
    ('ระวัง', 'บทเดิมฉาก 10 พูดตรง ๆ ว่าสัตว์ "ถูกเพาะเลี้ยงและฆ่า" แต่เรื่องนี้อนุมานจากหลักฐาน ไม่มีบันทึกตรง', 'เพิ่มคำว่า "หลักฐานบ่งชี้ว่า" รอคุณอนุมัติ'),
    ('ภาพจำลอง', 'ฉากพระราชวัง ชุมชน การล่า และการไว้ทุกข์ เป็นภาพจำลองเพื่อเล่าเรื่อง แยกจากหลักฐานจริงด้วยป้ายมุมบน', 'ไม่มีข้อมูลแต่งเพิ่มเรื่องอาหาร เครื่องประดับ หรือสิทธิการเลี้ยงตามชนชั้น'),
]
pill = {'ข้อเท็จจริง': 0, 'ระวัง': 1, 'ความเชื่อ': 2, 'ภาพจำลอง': 2}
fact_rows = ''.join(f'<tr><td data-l="ประเภท"><span class="pill p{pill[k]}">{e(k)}</span></td><td data-l="ข้อมูล">{e(t)}</td><td data-l="ผลต่อบท">{e(r)}</td></tr>' for k, t, r in FACTS)

timing_rows = ''
for n, name, keys in SCENES:
    ids = [s['id'] for s in SHOTS if s['scene'] == n]
    t0, t1 = T[ids[0]]['t0'], T[ids[-1]]['t1']
    v = sum(TL['vo'][k][1] for k in keys); slot = t1 - t0
    timing_rows += (f'<div class="trow"><div class="tname"><b>ฉาก {n}</b> {e(name)}<small>{fmt(t0)}–{fmt(t1)} · ยาว {slot:.1f} วิ</small></div>'
                    f'<div class="tbar"><i style="width:{min(100, v/slot*100):.0f}%" class="ok"></i></div><div class="tval">{v:.1f} วิ<small>เสียงพูด</small></div></div>')

CS = [(1, 's01a', 'สดใส เปิดโลก', ['#3f74b8', '#e6c992', '#2f7484', '#4f8a4a'], 'ฟ้าน้ำเงิน ทราย แม่น้ำฟ้าอมเขียว ปาล์มเขียว'),
      (3, 's03a', 'ชีวิตประจำวัน', ['#8db8de', '#8aa04a', '#c9a070', '#e8913f'], 'ทุ่งเขียวกับยุ้งดิน แมวส้มเป็นจุดเด่น'),
      (4, 's04b', 'ศักดิ์สิทธิ์ ลึกลับ', ['#262840', '#3a3a52', '#e0b04a', '#fff2d8'], 'หินเทาน้ำเงิน ลำแสงจากหลังคา ทองที่รูปปั้น'),
      (5, 's05a', 'หรูหรา', ['#f2ead8', '#2f5fa8', '#e0b04a', '#3aa6a0'], 'ขาวครีม น้ำเงินเข้ม ทอง สมดุลตามโจทย์'),
      (8, 's08b', 'น่าเกรงขาม', ['#141626', '#cfe0ff', '#1a1820', '#e0b04a'], 'กลางคืน แสงจันทร์ผ่านเสา Rim ฟ้าเงิน'),
      (10, 's10a', 'จริงจัง', ['#2a2c3e', '#14141f', '#ffd28a', '#8fe6ff'], 'สุสานเย็นเทา คบเพลิงดวงเดียว แสงสแกนสีฟ้า'),
      (12, 's12a', 'อบอุ่น ปิดเรื่อง', ['#1c2a5c', '#5a5a96', '#f2c79a', '#8a6870'], 'ฟ้าน้ำเงินม่วง ย้อนแสงพีช ไม่ติดส้มทั้งภาพ')]
cs = ''.join(f'<figure class="cs-cell"><div class="cs-thumb" data-from="{sid}"></div><figcaption><b>ฉาก {n} · {e(m)}</b>'
             f'<span class="sw">{"".join(f"<i style=background:{c}></i>" for c in cols)}</span><small>{e(l)}</small></figcaption></figure>' for n, sid, m, cols, l in CS)
pal = ''.join(f'<span><i style="background:{c}"></i>{e(n)}</span>' for n, c in PALETTE)

meta = json.dumps([dict(id=s['id'], t0=s['t0'], t1=s['t1'], dur=s['dur'], trans=B[s['id']]['trans'], title=B[s['id']]['title'], scene=B[s['id']]['scene']) for s in TL['shots']], ensure_ascii=False)
subs = json.dumps(TL['subs'], ensure_ascii=False)
chips = ''.join(f'<button type="button" class="chip" data-t="{T[s["id"]]["t0"]}" data-i="{i}">{i+1}</button>' for i, s in enumerate(SHOTS))
total_s = fmt(TOTAL)

js = (JS.replace('{meta}', meta).replace('{subs}', subs).replace('TOTAL=60', f'TOTAL={TOTAL}')
      .replace("' / 1:00'", f"' / {int(TOTAL//60)}:{int(TOTAL%60):02d}'")
      .replace("src('s06a')", "src('s08b')").replace('OH.set(L,4.2,', f"OH.set(L,{B['s08b']['key']},")
      .replace("c.removeAttribute('data-sid');c.querySelector('.guide')?.remove();d.appendChild(c);stage", "c.removeAttribute('data-sid');c.setAttribute('data-dur',s.dur);c.querySelector('.guide')?.remove();d.appendChild(c);stage"))
js = js.replace('{{', '{').replace('}}', '}')
css = CSS.replace('{ANIM_CSS}', ANIM_CSS + EXTRA_CSS).replace('{{', '{').replace('}}', '}')
css = css.replace('IDEA the animatic reel and production bible of a small 2D film', 'IDEA the animatic reel and production bible of a short 2D film about ancient Egypt')
css += '''
.scene{margin-bottom:40px}
.schead{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:12px}
.schead h3{font-size:20px;margin:0}.scno{color:var(--acc);font-weight:700}.sctime{color:var(--muted);font-size:14px;margin-left:auto;white-space:nowrap}
.narr{margin:0 0 14px;padding:12px 16px;background:var(--panel);border-left:3px solid var(--yel);border-radius:8px;font-size:15px}
.edit{margin:-6px 0 14px;color:var(--warn);font-size:14px}
.strip{grid-template-columns:repeat(7,minmax(0,1fr))}
@media(max-width:900px){.strip{grid-template-columns:repeat(4,minmax(0,1fr))}}
'''

PAGE = f'''<title>แมว VS หมา อียิปต์โบราณ</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Inter:wght@500;600&family=Caveat:wght@500;600&display=swap" rel="stylesheet">
<style>{css}</style>
{DEFS}{EG_DEFS}
<section class="band"><div class="wrap top">
 <div class="mhead"><h1>แมว VS หมา ของอียิปต์โบราณ</h1><p class="lede">ชุดตรวจก่อนเรนเดอร์จริง · แอนิมาติก {total_s} นาที ยังไม่มีเสียง</p></div>
 <div class="player" id="player">
  <div class="stage" id="stage" aria-label="แอนิมาติก">
   <svg class="overlay" viewBox="0 0 540 960" aria-hidden="true">
    <rect id="grainR" x="-80" y="-80" width="700" height="1120" filter="url(#grain)" opacity=".07" style="mix-blend-mode:screen"/>
    <g id="wm" transform="translate(504,40) scale(.62)" opacity=".85"><ellipse rx="20" ry="15" fill="#7a1fff"/><path d="M -15,0 C -8,-8.5 8,-8.5 15,0 C 8,8.5 -8,8.5 -15,0 Z" fill="#05040a"/><circle r="4.2" fill="#d6b0ff"/></g>
    <g id="subs"></g>
    <g id="safe" display="none"><rect x="20" y="576" width="500" height="144" fill="none" stroke="#fff" stroke-opacity=".7" stroke-dasharray="6 5" stroke-width="2"/></g>
   </svg>
  </div>
  <input type="range" id="scrub" min="0" max="{TOTAL}" step="0.02" value="0" aria-label="ตำแหน่งเวลา">
  <div class="controls">
   <button class="btn main" id="play" type="button">เล่น</button>
   <button class="btn" id="restart" type="button">เริ่มใหม่</button>
   <button class="btn" id="subsBtn" type="button" aria-pressed="true">ซับ</button>
   <button class="btn" id="safeBtn" type="button" aria-pressed="false">พื้นที่ซับ</button>
   <span class="time" id="time">0:00.0 / {total_s}</span>
  </div>
  <div class="chips" aria-label="กระโดดไปช็อต">{chips}</div>
  <p class="nowline" id="now"></p>
 </div>
 <div>
  <h1 class="dh">แมว VS หมา ของอียิปต์โบราณ</h1>
  <p class="lede">ชุดตรวจก่อนเรนเดอร์จริงของช่อง Odd Hours ภาพ 2D แบบชิ้นส่วนกราฟิกลายเส้นเดิมของช่อง เพิ่มแสงเงาแบบภาพยนตร์และกราฟิกความรู้สไตล์ปาปิรัส ทางซ้ายเป็นแอนิมาติกที่จับเวลาจากความยาวบทโดยประมาณ ยังไม่มีเสียง</p>
  <div class="status">
   <div class="st"><b>38 ช็อต</b><small>12 ฉาก · ยาวราว {total_s} นาที (รวมจังหวะมุก)</small></div>
   <div class="st"><b>~2,050 ตัวอักษร</b><small>บทพากย์ ใช้เครดิต ElevenLabs ราว 2,100–2,500</small></div>
   <div class="st"><b>9 ตัวละคร</b><small>แมว · หมา · หญิง · ชาย · เจ้าชาย · ผู้ไว้ทุกข์ · หนู · บัสเตต · อนูบิส</small></div>
  </div>
  <div class="ask"><h3>รอคุณตัดสินใจ 5 ข้อก่อนเรนเดอร์จริง</h3><ol>
   <li>อนุมัติหน้าตาตัวละครและแนวภาพชุดนี้ไหม<small>แมวส้มขาวตัวใหม่ (ไม่ใช่ดีน) หมา tesem หูตั้งหางม้วนแบบในศิลปะอียิปต์ คนใช้หน้าแบบช่อง ตาขอบอายไลเนอร์</small></li>
   <li>ใช้เสียงตะวันบรรยายไหม<small>บทลงท้ายด้วย "ค่ะ/คะ" จึงเหมาะกับผู้บรรยายหญิง ช่องมีเสียงตะวันอยู่แล้ว</small></li>
   <li>รับคำแก้ฉาก 10 ไหม<small>เพิ่ม "หลักฐานบ่งชี้ว่า" หน้าประโยคเรื่องการเพาะเลี้ยงและฆ่าสัตว์ เพราะเป็นข้อสรุปจากหลักฐาน ไม่ใช่บันทึกตรง</small></li>
   <li>ความยาวราว {total_s} นาทีโอเคไหม<small>ยาวกว่าเป้า 2:45 อยู่ 15 วินาที เพราะเว้นจังหวะมุก 0.5–1.5 วินาทีตามโจทย์ ตัดได้ถ้าต้องการ</small></li>
   <li>เครดิตพากย์<small>บัญชีเหลือราว 1,050 เครดิต ไม่พอทั้งเรื่อง (ต้องใช้ราว 2,100–2,500) รีเซ็ต 22 ธ.ค. หรือเติมก่อนได้</small></li>
  </ol><p class="note">ยังไม่ได้พากย์และยังไม่ได้เรนเดอร์ 4K เวลาทุกช็อตจะคำนวณใหม่จากเสียงจริงอัตโนมัติ ไฟล์ทั้งหมดอยู่ใน episodes/ep-egypt-cat-dog</p></div>
 </div>
</div></section>

<section class="band alt"><div class="wrap">
 <div class="sec-head"><div><h2>ข้อมูลผ่านการตรวจ แก้บท 1 จุด</h2></div>
 <p>แยกข้อเท็จจริง ความเชื่อทางศาสนา และภาพจำลองออกจากกัน ทั้งในบทและในป้ายมุมบนของทุกช็อต</p></div>
 <div class="scroll"><table class="stack"><thead><tr><th>ประเภท</th><th>ข้อมูล</th><th>ผลต่อบท</th></tr></thead><tbody>{fact_rows}</tbody></table></div>
 <h3 style="margin-top:28px">ความยาวเสียงพูดต่อฉาก (ประมาณ)</h3>
 <div class="timing">{timing_rows}</div>
 <p class="note">แหล่งที่มา: Herodotus Histories 2.66 (Perseus) · Egyptian Museum Cairo JE 30172 · Reisner, BMFA 34 (1936) · Johnston et al., Sci Rep 10:14113 (2020) · Nicholson, Ikram & Mills, Antiquity 89 (2015) · World History Encyclopedia (Bastet)</p>
</div></section>

<section class="band"><div class="wrap">
 <div class="sec-head"><div><h2>ตัวละครใช้หน้าตาและการลงเงาแบบเดียวกับช่อง</h2></div>
 <p>รูปทรงแบน ขอบคม ไม่มีเส้นขอบ เงา 3 ระดับและแสงจากซ้าย แมวกับหมาไม่พูดภาษาคน สื่อสารด้วยตา หู หาง และท่าทาง</p></div>
 <div class="cs-grid">{sheet()}</div>
 <div class="palette">{pal}</div>
</div></section>

<section class="band alt" id="storyboard"><div class="wrap">
 <div class="sec-head"><div><h2>สตอรีบอร์ด 12 ฉาก 38 ช็อต</h2></div>
 <p>ภาพทุกช่องคือเฟรมจริงจากแอนิมาติก ณ จังหวะสำคัญของช็อต <button class="btn" id="sbGuide" type="button" aria-pressed="false">แสดงพื้นที่ซับ</button></p></div>
 <div id="sbgrid">{sb}</div>
</div></section>

<section class="band"><div class="wrap">
 <div class="sec-head"><div><h2>Color script: ฟ้าน้ำเงินกับทราย ไม่ปล่อยให้ติดเหลือง</h2></div>
 <p>ภายนอกใช้ฟ้าน้ำเงิน ทรายธรรมชาติ แม่น้ำฟ้าอมเขียว และปาล์มเขียว วังใช้ขาวครีม น้ำเงินเข้ม และทอง ส่วนวิหารกับสุสานใช้เงาเทาน้ำเงินตัดกับแสงตะเกียง</p></div>
 <div class="strip">{cs}</div>
</div></section>

<section class="band alt"><div class="wrap light">
 <div class="lframe" id="lframe"></div>
 <div>
  <h2>Lighting preview: อนูบิสในห้องโถงเสาหิน</h2>
  <p class="lede">เปิดปิดแสงทีละชั้นเพื่อดูว่าแต่ละชั้นช่วยภาพอย่างไร แสงจันทร์ลอดช่องหลังคาเป็นลำผ่านเสา ทำให้ขอบอนูบิสสว่างเป็นสีฟ้าเงิน</p>
  <div class="passes" id="passes"></div>
  <button class="btn" id="allOff" type="button">ปิดทุกชั้น (ภาพแบนก่อนลงแสง)</button>
 </div>
</div></section>

<section class="band"><div class="wrap">
 <div class="sec-head"><div><h2>ขั้นต่อไป ทำหลังคุณอนุมัติ</h2></div></div>
 <div class="next">
  <div class="done"><b>เสร็จแล้ว · รอตรวจ</b>ตรวจข้อมูล, character sheet, สตอรีบอร์ด 38 ช็อต, color script, lighting preview, แอนิมาติกไม่มีเสียง</div>
  <div class="wait"><b>1 · พากย์</b>แจ้งเครดิตก่อน แล้วพากย์เป็นช่วงตามฉาก เวลาภาพและซับจะคำนวณใหม่จากเสียงจริง</div>
  <div class="later"><b>2 · ดนตรีและเสียงประกอบ</b>เครื่องสายและเครื่องเคาะกลิ่นอียิปต์ เปลี่ยนตามฉาก ลม แม่น้ำ แมวร้อง หมาเห่า ป๊อป เบากว่าเสียงพูด 8–10 dB</div>
  <div class="later"><b>3 · เรนเดอร์ 4K</b>2160×3840 ที่ 30fps · ปก PNG · ซับ SRT · สตอรีบอร์ดฉบับสุดท้าย · รายการอ้างอิง</div>
 </div>
 <footer><p>Odd Hours · ep-egypt-cat-dog · ภาพทุกช็อตสร้างจาก chars.py, env.py และ shots.py</p></footer>
</div></section>

<script>{open('anim.js').read()}</script>
{js}</script>
'''
open('preprod.html', 'w').write(PAGE)
print('ok', len(PAGE) // 1024, 'KB', 'total', TOTAL)
