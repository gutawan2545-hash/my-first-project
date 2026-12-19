"""Phase 05 storyboard, Scene 05 PHONE OR SOAP? (05:20-06:50). Expectation vs reality, awkward silence, vocab 手机 / 肥皂, pattern 这不是……，这是……"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402
import env_park as park  # noqa: E402
from sb_s02 import family, POS, FY, C, look_at  # noqa: E402
from sb_s04 import KITTY  # noqa: E402

V = {v['hanzi']: v for v in json.loads((E.root/'data/script.json').read_text())['vocab']}
PAT = json.loads((E.root/'data/script.json').read_text())['pattern']
G1, BOX, BOX_O, SOAP, PHONE = pr.gift(1)[0], pr.phone_box()[0], pr.phone_box(True)[0], pr.soap(True)[0], pr.phone_new()[0]

def fam(kw=None, focus=None, extra=''):
    return family(kw, extra=KITTY + extra, cat=False, focus=focus)

def xy(**k):
    return {'xy': k}

def expectation():
    ph = pr.phone_new(True)[0]
    w = park.scene(E.put('xy', 880, park.STAND, 1.1, expr='happy', hold=[(1, f'<g transform="scale(1.3)">{ph}</g>', -20, -150)]))
    haze = '<rect width="1920" height="1080" fill="#f6a9bf" opacity="0.18" style="mix-blend-mode:screen"></rect>'
    return w + haze

def reality():
    """Top-down-ish insert: the opened phone box in Xiaoyue's hands, a bar of white soap inside."""
    return E.frame('<g filter="url(#dof)">' + fam() + '</g>', (560, 200, 800),
                   E.shadow(960, 900, 260, 0.5) + E.icon(BOX_O, 960, 900, 26)
                   + E.label(960, 140, 'REALITY · ความจริง', '#2a1f3a', '#fbf2ea', 42))

def vocab_mg():
    pat = (E.card(500, 540, 920, 150, E.T(960, 610, 46, '这不是<tspan fill="#c9537a">手机</tspan>，这是<tspan fill="#c9537a">肥皂</tspan>', E.PURP, 'EP Hanzi')
                  + E.T(960, 660, 26, PAT['pinyin'] + ' · ' + PAT['thai'], '#7b6a9a')))
    return (E.vocab_tile(420, 60, 480, 440, V['手机'], pr.phone_new()) + E.vocab_tile(1020, 60, 480, 440, V['肥皂'], pr.soap(True)) + pat)

SHOTS = E.timed('05:20', [
 dict(id='S05-SH01', dur=5, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม ถือกล่องเลข 1 · ครอบครัวเบลอรอบ ๆ', action='เขย่ากล่องข้างหู ทำหน้าลุ้น · พี่ชายด้านหลังกลั้นหัวเราะ',
      face='ลุ้น ดีใจ', line=None, sfx='เสียงของในกล่องกระทบ "ตุ้บ ๆ"', bgm='เพลงลุ้นเบา ๆ', trans='Cut',
      assets='ENV-02 · CH-XY · PR-GIFT-1 · CH-GG (เบลอ)',
      build=lambda: E.frame(fam({'xy': dict(expr='happy', chest=(G1, 40, 0.8)), 'gg': dict(expr='smug', gaze=-1)}, focus=('xy',)), C('xy', 900))),
 dict(id='S05-SH02', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='ฉีกกระดาษห่อ กระดาษปลิว เห็นกล่องโทรศัพท์', face='สงสัย',
      line='S05-L01', sfx='เสียงฉีกกระดาษ', bgm='เพลงลุ้น', trans='Cut', assets='CH-XY สีหน้าสงสัย · PR-PHONEBOX (ปิด)',
      build=lambda: E.frame(fam({'xy': dict(expr='confused', chest=(BOX, -40, 1.1))}, focus=('xy',)), C('xy', 640), dialogue=True)),
 dict(id='S05-SH03', dur=6, angle='มุมต่ำเล็กน้อย', size='Close-up', move='Snap zoom เข้าหน้า',
      pos='เสี่ยวเยว่กลางเฟรม ชูกล่องโทรศัพท์', action='ชูกล่องขึ้นเหนือหัว ตาโต ประกายรอบตัว', face='ตกใจดีใจ',
      line='S05-L02', sfx='"ว้าว" ประสานเสียง (คอรัส) · ประกาย', bgm='เพลงดีใจพุ่งขึ้น', trans='Snap zoom', assets='CH-XY สีหน้าตกใจ · PR-PHONEBOX',
      build=lambda: E.frame(fam({'xy': dict(expr='surprise', chest=(BOX, -40, 1.0))}, focus=('xy',)), C('xy', 560), dialogue=True)),
 dict(id='S05-SH04', dur=5, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม กอดกล่อง', action='กอดกล่องแนบอก หมุนตัวดีใจ', face='ดีใจมาก หลับตายิ้ม',
      line='S05-L03', sfx='–', bgm='เพลงดีใจ', trans='Cut', assets='CH-XY สีหน้าเขิน/ดีใจ · PR-PHONEBOX',
      build=lambda: E.frame(fam({'xy': dict(expr='shy', chest=(BOX, -30, 1.1))}, focus=('xy',)), C('xy', 820), dialogue=True)),
 dict(id='S05-SH05', dur=4, angle='ระดับสายตา', size='Medium Close-up (Reaction)', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='พี่ชายปิดปากกลั้นหัวเราะ ไหล่สั่น', face='smug กลั้นหัวเราะ',
      line=None, sfx='เสียงกลั้นหัวเราะ "ฮึ ๆ"', bgm='เพลงดีใจเบาลง', trans='Cut', assets='CH-GG สีหน้า smug',
      build=lambda: E.frame(fam({'gg': dict(expr='smug', gaze=-1)}, focus=('gg',)), C('gg', 600))),
 dict(id='S05-SH06', dur=10, angle='ระดับสายตา', size='Medium Shot (Imaginary cutaway)', move='ฟองความคิดขยายเต็มจอ แล้วกล้องลอยช้า ๆ',
      pos='EXPECTATION: เสี่ยวเยว่ที่สวนสนุกคริสต์มาส ถือมือถือเครื่องใหม่', action='เซลฟี่หน้าม้าหมุน ชูมือถือ โพสท่า แสงแฟลชเบา ๆ',
      face='ดีใจสุด ๆ', line=None, sfx='เสียงชัตเตอร์มือถือ 2 ครั้ง · ประกาย', bgm='เพลงโทนฝันจาก S01 กลับมา',
      trans='Bubble wipe เข้า (Imaginary cutaway)', assets='ENV-01 + แสงฝันชมพู · CH-XY ชุดนอกบ้าน · PR-PHONE-NEW · ป้าย EXPECTATION',
      build=lambda: E.frame(expectation(), (420, 160, 1100), E.label(960, 110, 'EXPECTATION · ความคาดหวัง', '#f2c46d', '#2a1f3a', 42))),
 dict(id='S05-SH07', dur=4, angle='มองจากบนลงกล่อง', size='Close-up (Insert)', move='กล้องนิ่ง · ภาพฝันแตกออก',
      pos='REALITY: กล่องเปิด สบู่ขาวก้อนเดียว', action='ฝากล่องเปิด เผยสบู่ ฟองสบู่ลอย 2 ลูก', face='–',
      line=None, sfx='เสียงแผ่นเสียงสะดุด (Record scratch) · ฟองป๊อป', bgm='ดนตรีหยุดทันที', trans='ฟองแตก (Bubble pop) กลับมาความจริง',
      assets='PR-PHONEBOX (เปิด) · PR-SOAP · ป้าย REALITY', build=reality),
 dict(id='S05-SH08', dur=3, angle='ระดับสายตา', size='Extreme Close-up', move='กล้องนิ่ง',
      pos='หน้าเสี่ยวเยว่เต็มเฟรม', action='ตาค้าง ปากเปิดเล็กน้อย', face='อึ้ง', line='S05-L04', sfx='–', bgm='เงียบ',
      trans='Cut', assets='CH-XY สีหน้าตกใจ',
      build=lambda: E.frame(fam({'xy': dict(expr='surprise')}, focus=('xy',)), C('xy', 400), dialogue=True)),
 dict(id='S05-SH09', dur=3, angle='ระดับสายตา', size='Wide Shot (Awkward silence)', move='กล้องนิ่งสนิท 3 วินาที',
      pos='ทั้งครอบครัวยืนนิ่ง', action='ไม่มีใครขยับ · มีแค่เดลต้ากะพริบตาและไฟต้นไม้กะพริบ', face='ทุกคนหน้าเหวอ · พี่ชายกลั้นยิ้ม',
      line=None, sfx='เสียงจิ้งหรีด · นาฬิกาติ๊กต็อก', bgm='เงียบ 3 วินาที', trans='Cut',
      assets='CH ทั้ง 5 · CH-DT',
      build=lambda: E.frame(fam({'xy': dict(expr='surprise', chest=(BOX_O, 40, 1.0)), 'mm': dict(gaze=1), 'bb': dict(gaze=1), 'dd': dict(gaze=-1), 'gg': dict(expr='smug', gaze=-1)}), (80, 90, 1760))),
 dict(id='S05-SH10', dur=7, angle='ระดับสายตา', size='Medium Shot + Motion Graphic', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม ชูสบู่', action='ชูสบู่ขึ้นมาโชว์ทุกคน · คำว่า 手机 ขึ้นแล้วถูกขีดฆ่า แล้ว 肥皂 เด้งขึ้นแทน', face='ผิดหวังปนโกรธ',
      line='S05-L05', sfx='"ปิ้ง" ตอนคำขึ้น · "บึ้ม" เบา ๆ ตอนขีดฆ่า', bgm='เพลงตลกเบา ๆ เข้ามา', trans='Cut',
      assets='CH-XY สีหน้าผิดหวัง · PR-SOAP · MG คำศัพท์',
      build=lambda: E.frame(fam({'xy': dict(expr='sad', hold=[(1, SOAP, -10, -120)])}, focus=('xy',)), E.cam(POS['xy'] + 200, FY['xy'], 820),
                            E.card(1360, 120, 470, 300, E.T(1595, 220, 64, '手机', '#a89cb0', 'EP Hanzi')
                                   + '<path d="M1500 200 L1690 200" stroke="#b8232f" stroke-width="10" stroke-linecap="round"></path>'
                                   + E.T(1595, 350, 80, '肥皂', E.PURP, 'EP Hanzi')), dialogue=True)),
 dict(id='S05-SH11', dur=12, angle='–', size='Motion Graphic (Learning insert)', move='การ์ดเลื่อนเข้าทีละใบ แล้วรูปประโยคเลื่อนขึ้นจากล่าง',
      pos='การ์ดเต็มจอ ฉากห้องเบลอด้านหลัง', action='การ์ด 手机 → การ์ด 肥皂 → รูปประโยค 这不是手机，这是肥皂 (คำที่เปลี่ยนได้เป็นสีชมพู) · เสียงเสี่ยวเยว่อ่านตาม',
      face='–', line=None, sfx='"ป๊อป" ทุกการ์ด', bgm='เพลงเรียนเบา ๆ (มาริมบา)', trans='Cut',
      assets='MG การ์ดคำศัพท์ · PR-PHONE-NEW · PR-SOAP (เป็นภาพประกอบ)',
      build=lambda: E.frame('<g filter="url(#dof)">' + fam() + '</g><rect width="1920" height="1080" fill="#1d1630" opacity="0.35"></rect>', (0, 0, 1920), vocab_mg())),
 dict(id='S05-SH12', dur=5, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='หัวเราะท้องแข็ง ชี้ไปที่สบู่', face='หัวเราะ', line='S05-L06',
      sfx='–', bgm='เพลงตลก', trans='Cut', assets='CH-GG สีหน้าดีใจ',
      build=lambda: E.frame(fam({'gg': dict(expr='happy', **look_at('gg', 'xy', 0.6))}, focus=('gg',)), C('gg', 760), dialogue=True)),
 dict(id='S05-SH13', dur=4, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='กอดอก หันหน้าหนี แก้มป่อง', face='งอน', line='S05-L07', sfx='"ฮึ่ม"', bgm='เพลงตลก',
      trans='Cut', assets='CH-XY สีหน้าเศร้า/งอน',
      build=lambda: E.frame(fam({'xy': dict(expr='sad', gaze=1)}, focus=('xy',)), C('xy', 560), dialogue=True)),
 dict(id='S05-SH14', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='ยักไหล่ กางมือ ทำหน้ากวน', face='smug', line='S05-L08', sfx='–', bgm='เพลงตลก',
      trans='Cut', assets='CH-GG สีหน้า smug',
      build=lambda: E.frame(fam({'gg': dict(expr='smug', **look_at('gg', 'xy', 0.5))}, focus=('gg',)), C('gg', 760), dialogue=True)),
 dict(id='S05-SH15', dur=6, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่ซ้าย (โฟกัส) · พี่ชายขวา', action='เสี่ยวเยว่ยัดสบู่ใส่มือพี่ชาย', face='เสี่ยวเยว่หน้างอ · พี่ชายอึ้ง',
      line='S05-L09', sfx='"ปึก" ตอนยัดสบู่', bgm='เพลงตลก', trans='Cut', assets='CH-XY · CH-GG · PR-SOAP',
      build=lambda: E.frame(fam({'xy': dict(expr='sad', gaze=1), 'gg': dict(expr='surprise', gaze=-1, hold=[(0, SOAP, 10, -30)])}, focus=('xy', 'gg')),
                            E.cam(1060, FY['xy'], 860), dialogue=True)),
 dict(id='S05-SH16', dur=5, angle='ระดับสายตา', size='Wide Shot', move='ดึงกล้องออกช้า ๆ',
      pos='ทั้งครอบครัว', action='พี่ชายถือสบู่ยืนงง · ทุกคนหัวเราะ · เดลต้าหาวยาว', face='ทุกคนหัวเราะ · พี่ชายเหวอ',
      line=None, sfx='เสียงหัวเราะทั้งบ้าน', bgm='เพลงตลกจบท่อน', trans='Cut', assets='CH ทั้ง 5 · CH-DT · PR-SOAP',
      build=lambda: E.frame(fam({'mm': dict(expr='happy'), 'bb': dict(expr='happy'), 'dd': dict(expr='happy'), 'xy': dict(expr='happy'),
                                 'gg': dict(expr='surprise', hold=[(0, SOAP, 10, -30)])}), (60, 80, 1800))),
])
