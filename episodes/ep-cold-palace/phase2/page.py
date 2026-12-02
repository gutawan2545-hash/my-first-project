# Builds storyboard.html (Phase 02 review page) + web-sized images in web/.
import json, os, glob, html
from PIL import Image

os.makedirs('web/frames', exist_ok=True); os.makedirs('web/env', exist_ok=True)
for f in glob.glob('frames/*.jpg'):
    Image.open(f).resize((540, 960), Image.LANCZOS).save('web/frames/' + os.path.basename(f), quality=82)
for f in glob.glob('env/*.jpg'):
    Image.open(f).resize((540, 960), Image.LANCZOS).save('web/env/' + os.path.basename(f), quality=84)

shots = json.load(open('frames/shots.json'))
E = lambda s: html.escape(s)

def img(src, alt, cls=''):
    return f'<img src="{src}" alt="{E(alt)}" loading="lazy" width="540" height="960" class="{cls}">'

def fig(src, cap, alt=None):
    return f'<figure>{img(src, alt or cap)}<figcaption>{cap}</figcaption></figure>'

SCENES = [('ฉาก 1 · ทะลุมิติ', 0, 12, 'ลึกลับ ตื่นเต้น แล้วหยุดดนตรีเน้นมุก', '#9a86ff'),
          ('ฉาก 2 · ตำหนักเย็น', 12, 25, 'เศร้าเล็กน้อย แล้วเปลี่ยนเป็นสนุกทันที', '#8a8ca8'),
          ('ฉาก 3 · วางแผน', 25, 40, 'สนุก มีพลัง เสียงพู่กันและกระดาษ', '#e9c3c8'),
          ('ฉาก 4 · รีโนเวท', 40, 65, 'จังหวะกระชับ ตัดตามบีต เสียงกวาด ขัด น้ำ', '#c9b27a'),
          ('ฉาก 5 · เปิดตัว', 65, 85, 'ยิ่งใหญ่ อบอุ่น ภูมิใจ', '#a9cfba'),
          ('ฉาก 6 · ข่าวลือ', 85, 100, 'คึกคักแบบประชัน แล้วเงียบลงตอนฮ่องเต้เงยหน้า', '#d8a54a'),
          ('ฉาก 7 · ไม่ย้ายออก', 100, 115, 'หยุดดนตรีเน้นมุก จบอบอุ่น', '#7fae96')]

def timeline():
    o = '<div class="tl">'
    for name, a, b, mood, col in SCENES:
        o += f'<a class="seg" href="#s{SCENES.index((name,a,b,mood,col))+1}" style="flex:{b-a};--c:{col}"><b>{E(name.split(" · ")[1])}</b><span>{a}–{b} วิ</span></a>'
    return o + '</div>'

def card(s):
    line = ''
    if s['th']:
        line = f'<p class="line"><b>{E(s["spk"])}</b> “{E(s["th"].replace("|", " "))}”</p><p class="en">{E(s["en"].replace("|", " "))}</p>'
    return (f'<article class="card"><a href="web/frames/{s["n"]:02d}.jpg">{img(f"web/frames/{s["n"]:02d}.jpg", "ช็อต " + str(s["n"]))}</a>'
            f'<div class="meta"><span class="no">{s["n"]:02d}</span><span class="t">{s["t0"]:g}–{s["t1"]:g} วิ</span><span class="k">{E(s["kind"])}</span></div>'
            f'<p>{E(s["desc"])}</p>{line}</article>')

def sb():
    o = ''
    for i, (name, a, b, mood, col) in enumerate(SCENES):
        sub = [s for s in shots if s['sc'] == name]
        o += (f'<section class="scene" id="s{i+1}"><header><h3 style="--c:{col}">{E(name)}</h3><span>{a}–{b} วินาที · {len(sub)} ช็อต · ดนตรี: {E(mood)}</span></header>'
              f'<div class="cards">{"".join(card(s) for s in sub)}</div></section>')
    return o

css = open('page.css').read()
page = f'''<title>Cold Palace Storyboard</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&display=swap">
<style>{css}</style>
<div class="wrap">
<header class="mast">
  <h1>ทะลุมิติมาอยู่ตำหนักเย็น<span>Phase 02 · ฉาก กราฟิก และ Storyboard · ฉบับ 2 · รอตรวจ</span></h1>
  <p><b>ฉบับ 2:</b> โทนสีสดใสขึ้น และปรับสถาปัตยกรรมเป็นพระราชวังจีนเต็มรูปแบบ เสาแดงลงรัก คานเขียนลายสีเขียวฟ้าขอบทอง กระเบื้องเคลือบสีเขียว ชานหินอ่อนสีขาวมีราวลูกกรง ตำหนักหลักหลังคาสองชั้นมีชุดรับชายคาและรูปสัตว์บนสัน ในฉากหลังรีโนเวทเพิ่มกระถางกระเบื้องคราม กระถางธูปสำริด และโคมผ้าไหมสีแดง ฉบับแรกสำรองไว้ใน storyboard_v1.html</p><p>ตำหนักทั้งหลังสร้างเป็นแบบ 3 มิติขนาดจริงเป็นเมตรชุดเดียว ทุกภาพก่อนและหลังรีโนเวทจึงเป็นอาคาร ประตู หน้าต่าง และมุมกล้องเดียวกัน คนสูงพอดีกับประตู แปลนและไอโซเมตริกก็ดึงจากตัวเลขชุดเดียวกัน · รวม 48 ช็อต 115 วินาที</p>
  <nav><a href="#env">ฉากหลัก</a><a href="#gfx">กราฟิก</a><a href="#sb">Storyboard</a><a href="#next">ขั้นต่อไป</a></nav>
</header>

<section id="env">
  <h2>ตำหนักเย็น ก่อนและหลัง</h2>
  <p class="lead">มุมกล้องเดียวกันทุกภาพ โครงสร้างไม่เปลี่ยน เปลี่ยนแค่สภาพและแสง</p>
  <div class="ba">
    {fig('web/env/court_0.jpg', '<b>ก่อน</b>หญ้ารก หลังคาโหว่ หน้าต่างกระดาษขาด บ่อแห้ง ศาลาพัง แสงหม่นเย็น')}
    {fig('web/env/court_4.jpg', '<b>หลัง</b>ทางเดินหิน สวนริมระเบียง บ่อปลาคาร์ป ศาลามีโต๊ะชา โคมไฟ ต้นไม้ผลิดอก')}
    {fig('web/env/court_dusk.jpg', '<b>หลัง · ยามเย็น</b>โคมไฟสว่าง แสงอุ่นตกบนพื้น ฟ้าม่วงคราม')}
  </div>
  <h3 class="sub">ความคืบหน้าการรีโนเวท 5 ขั้น (ใช้ในฉาก 4 ไม่ใช้แสงวาบเปลี่ยนทันที)</h3>
  <div class="steps">
    {fig('web/env/court_0.jpg', '<b>0</b>สภาพเดิม')}{fig('web/env/court_1.jpg', '<b>1</b>เก็บกวาด ถอนหญ้า')}{fig('web/env/court_2.jpg', '<b>2</b>ซ่อมหลังคา ทาสี ซ่อมไม้')}
    {fig('web/env/court_3.jpg', '<b>3</b>ทางเดิน สวน เติมน้ำบ่อ')}{fig('web/env/court_4.jpg', '<b>4</b>ตกแต่ง แขวนโคม')}
  </div>
  <h3 class="sub">ห้องนอนและประตูทางเข้า</h3>
  <div class="ba four">
    {fig('web/env/bed_0.jpg', '<b>ห้องนอน ก่อน</b>ฝุ่น หยากไย่ ม่านขาด เก้าอี้ล้ม')}
    {fig('web/env/bed_4.jpg', '<b>ห้องนอน หลัง</b>ม่านโปร่งเขียวหยก พรม ฉากกั้น แจกัน')}
    {fig('web/env/gate_0.jpg', '<b>ประตู ก่อน</b>สีลอก หญ้าขึ้น หยากไย่')}
    {fig('web/env/gate_4.jpg', '<b>ประตู หลัง</b>ทาสีใหม่ โคมคู่ ต้นไม้ข้างประตู')}
  </div>
  <h3 class="sub">สถานที่อื่น</h3>
  <div class="ba four">
    {fig('web/env/bed_pal.jpg', '<b>ห้องเดิมของหลินเยว่</b>ฉาก 1 โทนชมพูกุหลาบ')}
    {fig('web/env/tea.jpg', '<b>ห้องนั่งเล่น มุมจิบชา</b>หน้าต่างวงกลมมองเห็นสวน')}
    {fig('web/env/throne.jpg', '<b>ท้องพระโรง</b>เสาแดงเข้ม ฉากทองหม่น โต๊ะฎีกา')}
    {fig('web/env/peony.jpg', '<b>ลานโบตั๋นในวังหลวง</b>ที่สนมคนอื่นประชันกัน')}
  </div>
</section>

<section id="gfx">
  <h2>กราฟิกสถาปัตยกรรม</h2>
  <p class="lead">ทุกชิ้นจะเคลื่อนไหวใน Phase 03 ด้วยการลากเส้น เผยทีละส่วน เส้นประชี้ และชิ้นส่วนเลื่อนเข้าที่</p>
  <div class="gfx">
    {fig('web/frames/12.jpg', '<b>แปลนเดิม</b>จุดชำรุด 6 จุด')}{fig('web/frames/13.jpg', '<b>แปลนใหม่ + แบ่งโซน</b>การ์ดชี้ 6 พื้นที่')}
    {fig('web/frames/14.jpg', '<b>ไอโซเมตริก</b>ผ่าหลังคาให้เห็นห้อง')}{fig('web/frames/17.jpg', '<b>บอร์ดวัสดุและสี</b>')}
    {fig('web/frames/23.jpg', '<b>แยกชิ้นส่วนโต๊ะน้ำชา</b>')}{fig('web/frames/30.jpg', '<b>Before / After Slider</b>')}
    {fig('web/frames/35.jpg', '<b>แปลน → ภาพจริง</b>แปลนเอียงขึ้นแล้วผนังยกตัว')}
  </div>
</section>

<section id="sb">
  <h2>Storyboard 48 ช็อต</h2>
  {timeline()}
  {sb()}
</section>

<section id="next">
  <h2>ขั้นต่อไป · Phase 03</h2>
  <ul>
    <li>ตัวละครและตัวประกอบใหม่ในฉากนี้: สนม 3 คน (ฉาก 6) กับคนดูแลตำหนัก 2 คน (ฉาก 4) ใช้ร่างตัวละครที่ผ่านแล้วเปลี่ยนสีชุด ถ้าต้องการออกแบบใหม่ให้บอกได้</li>
    <li>ช่วงต้นคลิปจะใส่ลายน้ำดวงตาตามแบบเดิมของช่อง และท้ายคลิปต่อการ์ดคำถาม A/B กับโลโก้ปิดท้าย (ไม่แสดงใน Storyboard ตามที่สั่ง)</li>
    <li>เสียงพากย์ 4 เสียง: ผู้บรรยายหญิง หลินเยว่ ขันที ฮ่องเต้ ใช้ ElevenLabs ต้องใช้เครดิต จะแจ้งจำนวนก่อนพากย์ทุกครั้ง</li>
    <li>ส่ง Video Preview ก่อน แล้วค่อย Render 4K (2160×3840, 30 fps)</li>
  </ul>
</section>
</div>'''
open('storyboard.html', 'w').write(page)
print('ok', len(page))
