"""Phase 05 storyboard, Scene 08 CHINESE LEARNING REVIEW (11:20-13:40). Park; Xiaoyue on the left, learning panel on the right.
9 words, 6 sentences, 3 quizzes (5-second countdown each, then the answer), ending lines, pull back to the carousel, fade out."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402
import env_park as park  # noqa: E402
import env_living as lv  # noqa: E402

S = json.loads((E.root/'data/script.json').read_text())
VOC, SEN, QZ = S['vocab'], S['review_sentences'], S['quiz']
XX, ST = 580, park.STAND
XF = E.face('xy', ST, 1.1)

def tree_pic():
    return f'<g transform="scale(0.075) translate(-1560 -782)">{lv.tree()}</g>', 40 * 0.075 * 4.6 * 2.6, 700 * 0.075

PICS = {'礼物': pr.gift(4), '手机': pr.phone_new(), '肥皂': pr.soap(True), '口红': pr.lipstick(True), '袜子': pr.socks(),
        '小熊': pr.bear(), '电钻': pr.drill(), '盒子': (pr.lidded(*pr.NEST[2][:6]), 25, 22), '圣诞节': None}

def pic(hz):
    if hz == '圣诞节':
        return (f'<g transform="scale(0.075) translate(-1560 -782)">{lv.tree()}</g>', 30, 52)
    return PICS[hz]

def park_xy(expr='happy', gaze=0.8, dim=False, extra=''):
    w = park.scene(E.put('xy', XX, ST, 1.1, expr=expr, gaze=gaze, hold=[(1, E.cup('xy'), -6, 40)]) + extra)
    return w + ('<rect x="860" y="0" width="1060" height="1080" fill="#1d1630" opacity="0.26"></rect>' if dim else '')

def vocab3(i0, hi):
    out = ''
    for k in range(3):
        v = VOC[i0 + k]
        out += E.vocab_tile(920 + k * 320, 120, 290, 470, v, pic(v['hanzi']), hi=(i0 + k == hi), dim=(i0 + k > hi))
    return out + E.T(1395, 650, 26, f'คำศัพท์ {i0+1}–{i0+3} จาก 9 · ไฮไลต์เลื่อนทีละคำพร้อมเสียงอ่าน', '#fbf2ea', 'EP Thai')

def vocab_grid():
    out = E.card(900, 80, 960, 600, E.T(1380, 140, 36, 'ทวนคำศัพท์ทั้ง 9 คำ', E.BURG, 'EP Thai Bold'))
    for i, v in enumerate(VOC):
        x, y = 940 + (i % 3) * 300, 175 + (i // 3) * 165
        out += f'<rect x="{x}" y="{y}" width="280" height="150" rx="18" fill="#efe2f2"></rect>'
        out += E.T(x + 140, y + 62, 46, v['hanzi'], E.PURP, 'EP Hanzi') + E.T(x + 140, y + 100, 24, v['pinyin'], E.PINKT, 'EP Pinyin') + E.T(x + 140, y + 134, 24, v['thai'], E.INK, 'EP Thai Bold')
    return out

def sentences(i0, hi):
    out = E.card(900, 90, 960, 580, E.T(1380, 150, 34, f'ทวนประโยค {i0+1}–{i0+3} จาก 6', E.BURG, 'EP Thai Bold'))
    for k in range(3):
        s, y = SEN[i0 + k], 190 + k * 158
        on = i0 + k == hi
        out += f'<rect x="940" y="{y}" width="880" height="140" rx="22" fill="{"#f2c46d" if on else "#efe2f2"}" opacity="{1 if i0 + k <= hi else 0.45}"></rect>'
        out += E.T(1380, y + 58, 46, s['hanzi'], E.PURP, 'EP Hanzi') + E.T(1380, y + 96, 24, s['pinyin'] + ' · ' + s['thai_phonetic'], E.PINKT, 'EP Pinyin')
        out += E.T(1380, y + 128, 24, s['thai'], E.INK, 'EP Thai Bold')
    return out

def comment_mg():
    bub = ('<path d="M1060 200 L1780 200 Q1820 200 1820 240 L1820 440 Q1820 480 1780 480 L1220 480 L1140 560 L1150 480 L1060 480 Q1020 480 1020 440 L1020 240 Q1020 200 1060 200 Z" fill="#fbf2ea"></path>')
    return (bub + E.T(1420, 290, 40, '明年圣诞节，我想要……', E.PURP, 'EP Hanzi') + E.T(1420, 350, 30, 'พิมพ์คำตอบในคอมเมนต์', E.INK, 'EP Thai Bold')
            + E.T(1420, 420, 28, 'A / B / … หรือพิมพ์เป็นภาษาจีนก็ได้', '#7b6a9a', 'EP Thai'))

def quiz_shot(n, reveal):
    q = QZ[n - 1]
    return E.frame(park_xy('confused' if not reveal else 'happy', dim=True), (0, 0, 1920),
                   E.quiz(n, q['question'], q['choices'], q['answer'] if reveal else None, None if reveal else 5), dialogue=True)

def Q(n):
    q = QZ[n - 1]
    return dict(hanzi=q['question']['hanzi'], pinyin=q['question']['pinyin'], thai_phonetic=q['question']['thai_phonetic'], thai=q['question']['thai'], speaker='小月')

def V3(i0):
    return dict(hanzi=' · '.join(v['hanzi'] for v in VOC[i0:i0+3]), pinyin=' · '.join(v['pinyin'] for v in VOC[i0:i0+3]),
                thai_phonetic=' · '.join(v['thai_phonetic'] for v in VOC[i0:i0+3]), thai=' · '.join(v['thai'] for v in VOC[i0:i0+3]), speaker='小月 (อ่านคำศัพท์)')

def S3(i0):
    return dict(hanzi=' / '.join(s['hanzi'] for s in SEN[i0:i0+3]), pinyin=' / '.join(s['pinyin'] for s in SEN[i0:i0+3]),
                thai_phonetic=' / '.join(s['thai_phonetic'] for s in SEN[i0:i0+3]), thai=' / '.join(s['thai'] for s in SEN[i0:i0+3]), speaker='小月 (อ่านประโยค)')

def ANS(n):
    q = QZ[n - 1]; a = q['choices'][q['answer']]
    return dict(hanzi=f"{q['answer']}. {a}", pinyin='—', thai_phonetic='—', thai=f"คำตอบคือ {q['answer']}", speaker='小月 (เฉลย)')

QUIZ_SFX = 'เสียงนาฬิกาติ๊กต็อก 5 วินาที · ไฮไลต์เลื่อนสลับ A/B/C พร้อมเสียงคลิก UI เบา ๆ'
SHOTS = E.timed('11:20', [
 dict(id='S08-SH01', dur=6, angle='ระดับสายตา', size='Wide Shot', move='ซูมเบลอเข้ามาจากรูปถ่าย แล้วกล้องนิ่ง · ม้าหมุนหมุนด้านหลัง',
      pos='เสี่ยวเยว่เดินเข้าเฟรมจากซ้าย หยุดที่ซ้ายของเฟรม · พื้นที่ขวาว่างไว้สำหรับสื่อการเรียน', action='เดินเข้าเฟรม ถือแก้วเครื่องดื่ม หันมาหากล้อง โบกมือ',
      face='ยิ้ม', line=None, sfx='เสียงหิมะ · กล่องดนตรีม้าหมุน', bgm='เพลงเรียนสบาย ๆ (มาริมบา + กระดิ่ง)',
      trans='ซูมเบลอ + เสียงวูบ จาก S07 (เปลี่ยนสถานที่)', assets='ENV-01 · PR-CAROUSEL (หมุน) · CH-XY ชุดนอกบ้าน · PR-DRINK',
      build=lambda: E.frame(park_xy(gaze=0), (0, 0, 1920), E.arrow(120, 960, 500, 960, 'เดินเข้า'))),
 dict(id='S08-SH02', dur=5, angle='ระดับสายตา', size='Medium Shot', move='ดันกล้องเข้าเล็กน้อย',
      pos='เสี่ยวเยว่ซ้ายของเฟรม', action='พูดกับคนดู (มองกล้อง) เอียงหัว', face='ดีใจ', line='S08-L01', sfx='–', bgm='เพลงเรียน',
      trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(park_xy(gaze=0), E.cam(XX + 300, XF, 1100), dialogue=True)),
 dict(id='S08-SH03', dur=4, angle='ระดับสายตา', size='Wide Shot + Panel', move='กล้องนิ่ง · แผงการเรียนเลื่อนเข้าจากขวา',
      pos='เสี่ยวเยว่ซ้าย · แผงการ์ดด้านขวา', action='ผายมือไปทางขวา แผงการเรียนเลื่อนเข้ามา', face='ดีใจ', line='S08-L02',
      sfx='เสียงวูบเบา ๆ ตอนแผงเลื่อนเข้า', bgm='เพลงเรียน', trans='Cut', assets='CH-XY · MG แผงการเรียน',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), E.card(900, 90, 960, 580, E.T(1380, 380, 60, '一起来复习吧！', E.PURP, 'EP Hanzi')) + E.arrow(1880, 720, 1500, 720, 'เลื่อนเข้า'), dialogue=True)),
 dict(id='S08-SH04', dur=10, angle='ระดับสายตา', size='Wide Shot + Vocabulary', move='กล้องนิ่ง · การ์ดเลื่อนเข้าทีละใบ',
      pos='เสี่ยวเยว่ซ้าย · การ์ดคำศัพท์ 3 ใบขวา', action='การ์ด 礼物 → 手机 → 肥皂 ขึ้นทีละใบ ไฮไลต์คำที่กำลังอ่าน · เสี่ยวเยว่อ่านแล้วเว้นให้คนดูพูดตาม',
      face='ยิ้ม', line=V3(0), sfx='"ป๊อป" ทุกการ์ด', bgm='เพลงเรียน', trans='Cut', assets='MG การ์ดคำศัพท์ + PR-GIFT · PR-PHONE-NEW · PR-SOAP',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), vocab3(0, 0), dialogue=True)),
 dict(id='S08-SH05', dur=10, angle='ระดับสายตา', size='Wide Shot + Vocabulary', move='กล้องนิ่ง · การ์ดเลื่อนเข้าทีละใบ',
      pos='เสี่ยวเยว่ซ้าย · การ์ด 3 ใบขวา', action='การ์ด 口红 → 袜子 → 小熊 ทีละใบ', face='ยิ้ม', line=V3(3), sfx='"ป๊อป"', bgm='เพลงเรียน',
      trans='Slide (การ์ดชุดเก่าเลื่อนออกซ้าย ชุดใหม่เลื่อนเข้าขวา)', assets='MG การ์ดคำศัพท์ + PR-LIPSTICK · PR-SOCKS · PR-BEAR',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), vocab3(3, 4), dialogue=True)),
 dict(id='S08-SH06', dur=10, angle='ระดับสายตา', size='Wide Shot + Vocabulary', move='กล้องนิ่ง · การ์ดเลื่อนเข้าทีละใบ',
      pos='เสี่ยวเยว่ซ้าย · การ์ด 3 ใบขวา', action='การ์ด 电钻 → 盒子 → 圣诞节 ทีละใบ', face='ยิ้ม', line=V3(6), sfx='"ป๊อป"', bgm='เพลงเรียน',
      trans='Slide', assets='MG การ์ดคำศัพท์ + PR-DRILL · PR-NESTBOX · PR-TREE',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), vocab3(6, 8), dialogue=True)),
 dict(id='S08-SH07', dur=4, angle='ระดับสายตา', size='Wide Shot + Recap', move='กล้องนิ่ง · ตาราง 9 คำย่อรวมกัน',
      pos='เสี่ยวเยว่ซ้าย · ตาราง 9 คำขวา', action='การ์ดทั้ง 9 ย่อมาเรียงเป็นตาราง 3×3 กะพริบทีละแถว', face='ยิ้ม', line=None,
      sfx='เสียงระฆังสั้น', bgm='เพลงเรียน', trans='Cut', assets='MG ตาราง 9 คำ',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), vocab_grid())),
 dict(id='S08-SH08', dur=12, angle='ระดับสายตา', size='Wide Shot + Sentences', move='กล้องนิ่ง · ประโยคเลื่อนขึ้นทีละบรรทัด',
      pos='เสี่ยวเยว่ซ้าย · แผงประโยคขวา', action='ประโยค 1–3 ขึ้นทีละประโยค ไฮไลต์ประโยคที่กำลังอ่าน เว้นให้คนดูพูดตาม', face='ยิ้ม',
      line=S3(0), sfx='"ป๊อป" ทุกประโยค', bgm='เพลงเรียน', trans='Cut', assets='MG แผงประโยค',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), sentences(0, 1), dialogue=True)),
 dict(id='S08-SH09', dur=12, angle='ระดับสายตา', size='Wide Shot + Sentences', move='กล้องนิ่ง · ประโยคเลื่อนขึ้นทีละบรรทัด',
      pos='เสี่ยวเยว่ซ้าย · แผงประโยคขวา', action='ประโยค 4–6 ขึ้นทีละประโยค', face='ยิ้ม · ตอน 我不喜欢 ทำหน้างอนขำ ๆ',
      line=S3(3), sfx='"ป๊อป"', bgm='เพลงเรียน', trans='Slide', assets='MG แผงประโยค',
      build=lambda: E.frame(park_xy(gaze=1, dim=True), (0, 0, 1920), sentences(3, 3), dialogue=True)),
 dict(id='S08-SH10', dur=10, angle='ระดับสายตา', size='Wide Shot + Quiz', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้ายทำท่าคิด · การ์ดควิซขวา', action='อ่านคำถาม แล้วนับถอยหลัง 5 วินาทีให้คนดูตอบ (แถบเวลาลดลง) · ไม่เฉลยก่อนหมดเวลา',
      face='สงสัย ทำท่าคิด', line=Q(1), sfx=QUIZ_SFX, bgm='เพลงลุ้นเบา ๆ', trans='Cut', assets='MG Quiz 01',
      build=lambda: quiz_shot(1, False)),
 dict(id='S08-SH11', dur=4, angle='ระดับสายตา', size='Wide Shot + Quiz (เฉลย)', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · การ์ดควิซขวา', action='ข้อ B สว่างขึ้นเป็นสีเขียว ข้ออื่นจางลง · เสี่ยวเยว่ชูสบู่ขึ้นมาขำ ๆ', face='ดีใจ',
      line=ANS(1), sfx='เสียง "ติ๊งต่อง" ตอบถูก', bgm='เพลงเรียน', trans='Cut', assets='MG Quiz 01 (เฉลย)',
      build=lambda: quiz_shot(1, True)),
 dict(id='S08-SH12', dur=10, angle='ระดับสายตา', size='Wide Shot + Quiz', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · การ์ดควิซขวา', action='อ่านคำถาม นับถอยหลัง 5 วินาที', face='สงสัย', line=Q(2), sfx=QUIZ_SFX,
      bgm='เพลงลุ้นเบา ๆ', trans='Slide', assets='MG Quiz 02', build=lambda: quiz_shot(2, False)),
 dict(id='S08-SH13', dur=4, angle='ระดับสายตา', size='Wide Shot + Quiz (เฉลย)', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · การ์ดควิซขวา', action='ข้อ B สว่างขึ้น · ธนบัตร 500 เด้งข้างคำตอบ', face='ดีใจ', line=ANS(2),
      sfx='"ติ๊งต่อง"', bgm='เพลงเรียน', trans='Cut', assets='MG Quiz 02 (เฉลย) · PR-NOTE-500', build=lambda: quiz_shot(2, True)),
 dict(id='S08-SH14', dur=10, angle='ระดับสายตา', size='Wide Shot + Quiz', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · การ์ดควิซขวา', action='อ่านคำถาม นับถอยหลัง 5 วินาที', face='สงสัย', line=Q(3), sfx=QUIZ_SFX,
      bgm='เพลงลุ้นเบา ๆ', trans='Slide', assets='MG Quiz 03', build=lambda: quiz_shot(3, False)),
 dict(id='S08-SH15', dur=4, angle='ระดับสายตา', size='Wide Shot + Quiz (เฉลย)', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · การ์ดควิซขวา', action='ข้อ A สว่างขึ้น · เสี่ยวเยว่หัวเราะ (นึกถึงคุณพ่อ)', face='ดีใจ', line=ANS(3),
      sfx='"ติ๊งต่อง"', bgm='เพลงเรียนจบท่อน', trans='แผงการเรียนเลื่อนออกขวา', assets='MG Quiz 03 (เฉลย)', build=lambda: quiz_shot(3, True)),
 dict(id='S08-SH16', dur=7, angle='ระดับสายตา', size='Medium Close-up', move='ดันกล้องเข้าช้า ๆ',
      pos='เสี่ยวเยว่กลางเฟรม (แผงหายไปแล้ว)', action='มองกล้อง ถามคนดู เอียงหัว', face='ยิ้มอบอุ่น', line='S08-L03',
      sfx='–', bgm='เพลงคริสต์มาสบรรเลงอบอุ่น (กลับไปธีม S01)', trans='Cut', assets='CH-XY',
      build=lambda: E.frame(park_xy(gaze=0), E.cam(XX, XF, 640), dialogue=True)),
 dict(id='S08-SH17', dur=5, angle='ระดับสายตา', size='Medium Shot + Motion Graphic', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย · กล่องคอมเมนต์ขวา', action='ชี้ลงด้านล่าง (ช่องคอมเมนต์) · กล่องข้อความลอยขึ้น', face='เขิน ยิ้ม',
      line='S08-L04', sfx='"ป๊อป" กล่องข้อความ', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-XY สีหน้าเขิน · MG กล่องคอมเมนต์',
      build=lambda: E.frame(park_xy('shy', gaze=0, dim=True), (0, 0, 1920), comment_mg(), dialogue=True)),
 dict(id='S08-SH18', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='โบกมือลาคนดู ยิ้มกว้าง', face='ดีใจ', line='S08-L05', sfx='กระดิ่งเลื่อน',
      bgm='เพลงอบอุ่นขึ้นท่อนจบ', trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(park_xy(gaze=0), E.cam(XX + 120, XF, 1000), dialogue=True)),
 dict(id='S08-SH19', dur=7, angle='ระดับสายตา มองสูงขึ้นเล็กน้อย', size='Extreme Wide (Pull back)', move='ดึงกล้องออกช้า ๆ เผยม้าหมุนทั้งตัว หิมะตกหนาขึ้นเล็กน้อย',
      pos='เสี่ยวเยว่เล็กลงด้านซ้าย · ม้าหมุนขวา', action='เสี่ยวเยว่โบกมือต่อ แล้วหันไปมองม้าหมุน · ม้าหมุนหมุน ไฟวิ่ง',
      face='ยิ้ม', line=None, sfx='กล่องดนตรีม้าหมุนดังขึ้นแล้วจางไป', bgm='เพลงจบ ค่อย ๆ จาง', trans='Fade out เป็นดำ (จบตอน) → ต่อ Outro ของช่อง',
      assets='ENV-01 · PR-CAROUSEL (หมุน) · CH-XY · หิมะชั้นหน้า',
      build=lambda: E.frame(park_xy(gaze=0.8), (0, 0, 1920), E.endbox(260, 220, 900, 'เฟรมเริ่ม') + E.tag(1500, 90, 'ดึงกล้องออก → Fade out'))),
])
