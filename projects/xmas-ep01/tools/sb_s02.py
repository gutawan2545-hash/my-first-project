"""Phase 05 storyboard, Scene 02 GIFT EXCHANGE RULES (01:10-02:30). Living room, home outfits, Delta asleep under the tree."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402

ST = 905
POS = {'bb': 560, 'mm': 760, 'xy': 960, 'gg': 1160, 'dd': 1340}      # same line-up as the approved ENV-02 cast plate
SC = {'bb': 1.1, 'mm': 1.1, 'xy': 1.1, 'gg': 1.1, 'dd': 0.99}
FEET = {c: ST + (6 if c == 'dd' else 0) for c in POS}
FY = {c: E.face(c, FEET[c], SC[c]) for c in POS}

def family(kw=None, pos=None, extra='', cat=True, under=False, split_front='', focus=None):
    """All five in the living room. kw = {cid: put kwargs}. Delta asleep under the tree."""
    kw, P = kw or {}, dict(POS, **(pos or {}))
    people = ''
    for c in ('bb', 'mm', 'xy', 'gg', 'dd'):
        m = E.put(c, P[c], FEET[c], SC[c], out=False, shade='#1d1424', **kw.get(c, {}))
        people += m if not focus or c in focus else E.blur(m)
    kitty = (E.cat(1712, 806, 0.9, 'happy') + E.zzz(1745, 700, 0.9)) if cat else ''
    return E.living(kitty + people + extra, under=under, front=split_front)

def C(cid, w, at=0.4, dx=0):
    return E.cam(POS[cid] + dx, FY[cid], w, at)

def look_at(src, dst, k=0.7):
    """look/gaze toward another cast member (front view: face + eyes shift only)."""
    v = k if POS[dst] > POS[src] else -k
    return dict(look=v, gaze=v * 1.2)

NOTE500 = pr.banknote(500)[0]

SHOTS = E.timed('01:10', [
 dict(id='S02-SH01', dur=6, angle='ระดับสายตา', size='Wide Shot (Establishing)',
      move='เปิดจากดำ แล้วดันกล้องเข้าช้า ๆ จากหน้าต่าง/ต้นไม้ ไปหาครอบครัว · Parallax ไฟประดับชั้นหน้า',
      pos='ทั้งห้าคนยืนกลางห้อง (พ่อ แม่ เสี่ยวเยว่ พี่ชาย น้องชาย) · เดลต้านอนขดใต้ต้นคริสต์มาส',
      action='คุณแม่เดินเข้ากลางวงพร้อมตบมือเรียกทุกคน · เดลต้านอนหลับ หูกระดิก', face='ทุกคนอารมณ์ดี',
      line=None, sfx='ไฟเตาผิงปะทุ · นาฬิกาเดินเบา ๆ · ตบมือ 2 ครั้ง', bgm='เพลงคริสต์มาสบรรเลงในบ้าน (เปียโน + กระดิ่ง) ค่อย ๆ ดังขึ้น',
      trans='Fade in จากดำ (ต่อจาก S01)', assets='ENV-02 · CH ทั้ง 5 ชุดอยู่บ้าน · CH-DT ท่านั่งหลับตา + Zzz',
      build=lambda: E.frame(family({'mm': dict(expr='happy')}), (0, 0, 1920), E.arrow(300, 80, 700, 200, 'ดันเข้า') + E.endbox(330, 120, 1300))),
 dict(id='S02-SH02', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม คุณพ่อเบลอซ้าย เสี่ยวเยว่เบลอขวา', action='คุณแม่ประกบมือที่อก ประกาศอย่างตื่นเต้น', face='ดีใจ ตาเป็นประกาย',
      line='S02-L01', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='ENV-02 (ชัดตื้น) · CH-MM สีหน้าดีใจ',
      build=lambda: E.frame(family({'mm': dict(expr='happy')}, focus=('mm',)), C('mm', 820), dialogue=True)),
 dict(id='S02-SH03', dur=6, angle='ระดับสายตา', size='Medium Three-shot', move='แพนช้าจากคุณแม่ไปทางลูก ๆ',
      pos='คุณแม่ซ้าย เสี่ยวเยว่กลาง พี่ชายขวา', action='คุณแม่หันไปหาลูก ๆ ชวนแลกของขวัญ · เสี่ยวเยว่กับพี่ชายหันมามองแม่ ยิ้มรับ',
      face='คุณแม่ยิ้ม · ลูก ๆ ตื่นเต้น', line='S02-L02', sfx='–', bgm='เพลงเดิม', trans='Cut',
      assets='ENV-02 · CH-MM · CH-XY · CH-GG',
      build=lambda: E.frame(family({'mm': dict(expr='happy', **look_at('mm', 'xy', 0.5)), 'xy': dict(expr='happy', gaze=-1), 'gg': dict(**look_at('gg', 'mm', 0.6))}),
                            E.cam(960, FY['mm'], 1080, 0.38), E.arrow(700, 640, 1100, 640, 'แพน'), dialogue=True)),
 dict(id='S02-SH04', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='ยกมือขึ้น ตอบรับทันที แล้วถามราคา', face='ยิ้มกว้าง กระตือรือร้น',
      line='S02-L03', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-GG สีหน้าดีใจ · ENV-02 เบลอ',
      build=lambda: E.frame(family({'gg': dict(expr='happy', **look_at('gg', 'mm', 0.4))}, focus=('gg',)), C('gg', 600), dialogue=True)),
 dict(id='S02-SH05', dur=7, angle='ระดับสายตา', size='Medium Shot', move='ดันกล้องเข้าเล็กน้อย',
      pos='คุณแม่ซ้ายของเฟรม ชูธนบัตร 500 บาท · กราฟิกขวาบน', action='คุณแม่ชูแบงก์ 500 ขึ้นมาโชว์ · กราฟิกธนบัตร 500 บาท + 五百泰铢 เด้งเข้าข้างหัว',
      face='ยิ้มมั่นใจ', line='S02-L04', sfx='เสียง "ติ๊ง" ตอนกราฟิกขึ้น · เสียงแบงก์สะบัด', bgm='เพลงเดิม',
      trans='Cut', assets='CH-MM · PR-NOTE-500 · MG ป้ายราคา (เลื่อนเข้า ไม่โผล่เฉย ๆ)',
      build=lambda: E.frame(family({'mm': dict(expr='happy', hold=[(1, NOTE500, -14, -110)])}, focus=('mm',)), E.cam(POS['mm'] + 260, FY['mm'], 860),
                            E.card(1290, 110, 540, 290, E.icon(NOTE500, 1560, 290, 22) + E.T(1560, 365, 52, '五百泰铢', E.PURP, 'EP Hanzi'))
                            + E.tag(1560, 92, 'MG เลื่อนเข้า'), dialogue=True)),
 dict(id='S02-SH06', dur=6, angle='มุมต่ำเล็กน้อย (ระดับน้องชาย)', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='ทำหน้าตกใจ แล้วประนมมือขอเพิ่ม เอียงตัวอ้อน', face='ตกใจ → อ้อน',
      line='S02-L05', sfx='เสียงตลก "ฮึบ" สั้น ๆ', bgm='เพลงเดิม', trans='Cut', assets='CH-DD สีหน้าตกใจ',
      build=lambda: E.frame(family({'dd': dict(expr='surprise', **look_at('dd', 'mm', 0.5))}, focus=('dd',)), C('dd', 560), dialogue=True)),
 dict(id='S02-SH07', dur=4, angle='ระดับสายตา', size='Close-up', move='ตัดเข้าเร็ว (Snap zoom) แล้วนิ่ง',
      pos='คุณพ่อกลางเฟรม', action='คุณพ่อตอบสั้น ๆ เสียงเรียบ ส่ายหน้าช้า ๆ', face='หน้าเรียบ เด็ดขาด',
      line='S02-L06', sfx='เสียงกลองตลก "ตึ่ง" หลังคำพูด', bgm='เพลงหยุดครึ่งจังหวะ', trans='Snap zoom',
      assets='CH-BB สีหน้าปกติ',
      build=lambda: E.frame(family({'bb': dict(**look_at('bb', 'dd', 0.4))}, focus=('bb',)), C('bb', 560), dialogue=True)),
 dict(id='S02-SH08', dur=4, angle='ระดับสายตา', size='Medium Shot (Reaction)', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม พี่ชายด้านซ้าย', action='น้องชายไหล่ตก ทำหน้ามุ่ย · พี่ชายกลั้นหัวเราะ', face='น้องชายผิดหวัง · พี่ชายขำ',
      line=None, sfx='เสียงลมพ่นออกจมูก (ฮึ)', bgm='เพลงกลับมาต่อ', trans='Cut', assets='CH-DD สีหน้าเศร้า · CH-GG',
      build=lambda: E.frame(family({'dd': dict(expr='sad'), 'gg': dict(expr='happy', gaze=1)}), E.cam(1270, FY['gg'], 760, 0.36))),
 dict(id='S02-SH09', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม คุณแม่ขอบซ้าย', action='เอียงคอ ยกนิ้วแตะคาง ถามวิธีแลก', face='สงสัย',
      line='S02-L07', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-XY สีหน้าสงสัย',
      build=lambda: E.frame(family({'xy': dict(expr='confused', gaze=-1), 'mm': dict(gaze=1)}, focus=('xy',)), C('xy', 760), dialogue=True)),
 dict(id='S02-SH10', dur=9, angle='ระดับสายตา', size='Medium Shot + Motion Graphic', move='กล้องนิ่ง กราฟิกเลื่อนเข้าด้านขวาทีละขั้น',
      pos='คุณแม่ซ้ายเฟรม · กราฟิกขวา', action='คุณแม่อธิบายพร้อมนับนิ้ว · กราฟิก 2 ขั้น: ① กล่องของขวัญ ② โหลจับฉลากหมายเลข',
      face='ยิ้ม อธิบายใจเย็น', line='S02-L08', sfx='เสียงป๊อปเบา ๆ ตอนกราฟิกแต่ละขั้นขึ้น', bgm='เพลงเดิม',
      trans='Cut', assets='CH-MM · MG ขั้นตอน (PR-GIFT-5 + PR-LOTS)',
      build=lambda: E.frame(family({'mm': dict(expr='happy', gaze=1)}, focus=('mm',)), E.cam(1000, FY['mm'], 980, 0.4),
                            E.card(1040, 130, 780, 420,
                                   E.icon(pr.gift(5)[0], 1230, 380, 5.2) + E.T(1230, 470, 30, '准备一份礼物', E.PURP, 'EP Hanzi')
                                   + E.T(1430, 330, 60, '→', E.PINKT, 'EP Pinyin')
                                   + E.icon(pr.lots()[0], 1660, 380, 6.2) + E.T(1630, 470, 30, '抽号码', E.PURP, 'EP Hanzi'))
                            + E.tag(1430, 110, 'MG ขึ้นทีละขั้น'), dialogue=True)),
 dict(id='S02-SH11', dur=6, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='พี่ชายเอามือแตะคาง ตาเหลือบขึ้นคิด แล้วถามด้วยน้ำเสียงไม่น่าไว้ใจ', face='สงสัย ตาเหลือบ',
      line='S02-L09', sfx='–', bgm='เพลงเบาลง', trans='Cut', assets='CH-GG สีหน้าสงสัย',
      build=lambda: E.frame(family({'gg': dict(expr='confused', gaze=-0.8)}, focus=('gg',)), C('gg', 600), dialogue=True)),
 dict(id='S02-SH12', dur=4, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม', action='คุณแม่พยักหน้า กางมือ', face='ยิ้มใจดี', line='S02-L10', sfx='–', bgm='เพลงเดิม',
      trans='Cut', assets='CH-MM สีหน้าดีใจ',
      build=lambda: E.frame(family({'mm': dict(expr='happy', **look_at('mm', 'gg', 0.5))}, focus=('mm',)), C('mm', 600), dialogue=True)),
 dict(id='S02-SH13', dur=11, angle='ระดับสายตา', size='Medium → Extreme Close-up', move='ซูมเข้าช้า ๆ หาหน้าพี่ชาย คนอื่นเบลอและมืดลง (Vignette)',
      pos='พี่ชายกลางเฟรม ครอบครัวด้านหลังเบลอ', action='พี่ชายยิ้มเลศนัย ตาเหลือบมองกล้อง เตรียมแผนแกล้ง · เดลต้าใต้ต้นไม้ลืมตาข้างเดียว',
      face='ยิ้มเลศนัย (smug)', line=None, sfx='เสียงพิซซิคาโตไต่ขึ้นแบบวางแผนร้าย · "ติ๊ง" ตอนยิ้ม',
      bgm='เพลงเปลี่ยนเป็นโทน "แผนร้าย" (พิซซิคาโต + บาสซูน) เบา ๆ', trans='ซูมเบลอพร้อมเสียงวูบ เข้า S03 (เปลี่ยนสถานที่)',
      assets='CH-GG สีหน้า smug · Vignette',
      build=lambda: E.frame(family({'gg': dict(expr='smug', gaze=-0.4)}, focus=('gg',)), C('gg', 1000, 0.36),
                            E.endbox(760, 260, 500, 'ซูมถึง ECU') + '<rect width="1920" height="1080" fill="url(#vignette)"></rect>')),
])
