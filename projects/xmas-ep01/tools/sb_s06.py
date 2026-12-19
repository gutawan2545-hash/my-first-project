"""Phase 05 storyboard, Scene 06 OTHER CHRISTMAS GIFTS (06:50-09:40): 06A Mom's lipstick · 06B Didi's nested boxes ·
06C Gege's pink bear · 06D Dad's drill. Living room, home outfits."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402
from sb_s02 import family, POS, FY, C, look_at  # noqa: E402

LIPSET, LIP, SOAP = pr.lipstick_set()[0], pr.lipstick(True)[0], pr.soap(False)[0]
G2, G3, G4, G5 = (pr.gift(n)[0] for n in (2, 3, 4, 5))
BEAR, DRILL, SOCKS = pr.bear()[0], pr.drill()[0], pr.socks()[0]
NB = [pr.lidded(*n[:6], open_lid=True) for n in pr.NEST]

KITTY = E.cat(1712, 806, 0.9, 'base', gaze=-0.6)
CATBOX = E.cat(1420, 880, 1.15, 'happy', box=True)

def fam(kw=None, focus=None, extra='', cat=None, pos=None):
    return family(kw, pos=pos, extra=(KITTY if cat is None else cat) + extra, cat=False, focus=focus)

def soap_xy(**k):
    """Xiaoyue still holds her soap through S06 (continuity)."""
    return dict(hold=[(1, SOAP, -6, -40)], **k)

def pile():
    """Discarded nested boxes on the floor around Didi (06B montage)."""
    out = ''
    for i, (x, y, s) in enumerate([(1180, 990, 1.0), (1520, 1000, 1.0), (1250, 1060, 1.1), (1600, 1070, 1.1), (1440, 1040, 1.0)]):
        out += E.shadow(x, y, 80) + E.item(NB[i % 5], x, y, s)
    return out

SHOTS = E.timed('06:50', [
 # ---------------- 06A Mom
 dict(id='S06A-SH01', dur=4, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ถือกล่องเลข 2 · ทุกคนรอบ ๆ เบลอ', action='คุณแม่แกะโบว์ที่ติดเทปเยอะเกิน ดึงเทปยาว ๆ', face='ลุ้น ยิ้ม',
      line=None, sfx='เสียงดึงเทปกาว "แคว่ก" ยาว', bgm='เพลงคริสต์มาสสบาย ๆ กลับมา', trans='Cut',
      assets='ENV-02 · CH-MM · PR-GIFT-2', build=lambda: E.frame(fam({'mm': dict(expr='happy', chest=(G2, -10, 0.9)), 'xy': soap_xy()}, focus=('mm',)), C('mm', 820))),
 dict(id='S06A-SH02', dur=5, angle='ระดับสายตา', size='Close-up', move='Snap zoom เข้า',
      pos='คุณแม่กลางเฟรม ชูชุดลิปสติก', action='เปิดกล่อง ยกชุดลิปสติกแดงขึ้นมา', face='ตกใจดีใจ',
      line='S06A-L01', sfx='ประกาย "ปิ๊ง"', bgm='เพลงเดิม', trans='Snap zoom', assets='CH-MM สีหน้าตกใจ · PR-LIPSTICK-SET',
      build=lambda: E.frame(fam({'mm': dict(expr='surprise', chest=(LIPSET, -40, 0.9))}, focus=('mm',)), C('mm', 560), dialogue=True)),
 dict(id='S06A-SH03', dur=6, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ชูลิปสติก 1 แท่ง', action='เปิดฝาลิปสติก หมุนขึ้นดูสี', face='ดีใจ',
      line='S06A-L02', sfx='เสียงเปิดฝา "ป๊อก"', bgm='เพลงเดิม', trans='Cut', assets='CH-MM สีหน้าดีใจ · PR-LIPSTICK',
      build=lambda: E.frame(fam({'mm': dict(expr='happy', hold=[(1, LIP, -6, -90)])}, focus=('mm',)), C('mm', 640), dialogue=True)),
 dict(id='S06A-SH04', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='โผล่หน้าเข้าไปถาม ตาเป็นประกาย', face='ลุ้น ยิ้ม',
      line='S06A-L03', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-DD สีหน้าดีใจ',
      build=lambda: E.frame(fam({'dd': dict(expr='happy', **look_at('dd', 'mm', 0.6))}, focus=('dd',)), C('dd', 560), dialogue=True)),
 dict(id='S06A-SH05', dur=6, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='คุณแม่ซ้าย (โฟกัส) · น้องชายขวา', action='คุณแม่ยิ้มขอบคุณ ลูบหัวน้องชาย (เอื้อมมือ)', face='คุณแม่ซึ้ง · น้องชายเขิน',
      line='S06A-L04', sfx='–', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-MM · CH-DD',
      build=lambda: E.frame(fam({'mm': dict(expr='happy', gaze=1, hold=[(1, LIP, -6, -60)]), 'dd': dict(expr='shy', gaze=-1)}, pos={'dd': 980, 'xy': 1340}, focus=('mm', 'dd')),
                            E.cam(870, FY['mm'], 820), dialogue=True)),
 dict(id='S06A-SH06', dur=3, angle='มุมต่ำเล็กน้อย', size='Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='ยืดอก ยิ้มภูมิใจ', face='เขิน ภูมิใจ', line='S06A-L05', sfx='–', bgm='เพลงอบอุ่น',
      trans='Cut', assets='CH-DD สีหน้าเขิน',
      build=lambda: E.frame(fam({'dd': dict(expr='shy')}, focus=('dd',)), C('dd', 460), dialogue=True)),
 dict(id='S06A-SH07', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ทาลิปแล้ว', action='คุณแม่ทาลิปสติก แล้วโพสท่าเอามือแตะคาง หันไปถามคุณพ่อ', face='เขิน',
      line='S06A-L06', sfx='"ปิ๊ง" ประกายที่ปาก', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-MM สีหน้าเขิน (ปากสีแดงขึ้น)',
      build=lambda: E.frame(fam({'mm': dict(expr='shy', **look_at('mm', 'bb', 0.6))}, focus=('mm',)), C('mm', 600), dialogue=True)),
 dict(id='S06A-SH08', dur=3, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='คุณพ่อกลางเฟรม', action='คุณพ่อยกนิ้วโป้ง ตอบทันที', face='ดีใจ', line='S06A-L07', sfx='–', bgm='เพลงอบอุ่น',
      trans='Cut', assets='CH-BB สีหน้าดีใจ',
      build=lambda: E.frame(fam({'bb': dict(expr='happy', **look_at('bb', 'mm', 0.6))}, focus=('bb',)), C('bb', 520), dialogue=True)),
 dict(id='S06A-SH09', dur=3, angle='ระดับสายตา', size='Medium Close-up (Reaction)', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม ถือสบู่', action='เหลือบมองสบู่ในมือตัวเอง ถอนหายใจ', face='เซ็ง',
      line=None, sfx='เสียงถอนหายใจ', bgm='เพลงหยุดครึ่งจังหวะ', trans='Cut', assets='CH-XY สีหน้าเศร้า · PR-SOAP',
      build=lambda: E.frame(fam({'xy': soap_xy(expr='sad', gaze=0.6)}, focus=('xy',)), C('xy', 600))),
 # ---------------- 06B Didi
 dict(id='S06B-SH01', dur=5, angle='มุมต่ำ', size='Medium Shot', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม อุ้มกล่องยักษ์เลข 3 จนบังตัว', action='อุ้มกล่องยักษ์ เซไปมา', face='ตกใจดีใจ',
      line='S06B-L01', sfx='"ตึ้ง" ตอนวางกล่อง', bgm='เพลงตลกเบา ๆ', trans='Cut', assets='CH-DD สีหน้าตกใจ · PR-GIFT-3',
      build=lambda: E.frame(fam({'dd': dict(expr='surprise', chest=(G3, 60, 0.55))}, focus=('dd',)), C('dd', 760), dialogue=True)),
 dict(id='S06B-SH02', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='ฉีกกระดาษห่อ เปิดฝากล่อง ชะโงกมองข้างใน', face='ลุ้น',
      line='S06B-L02', sfx='เสียงฉีกกระดาษ', bgm='เพลงตลก', trans='Cut', assets='CH-DD · PR-NESTBOX-1',
      build=lambda: E.frame(fam({'dd': dict(expr='happy', chest=(NB[0], 40, 0.7))}, focus=('dd',)), C('dd', 560), dialogue=True)),
 dict(id='S06B-SH03', dur=5, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม ถือกล่องใบที่ 2', action='ยกกล่องเขียวออกมาจากกล่องใหญ่ เอียงคอ', face='งง',
      line='S06B-L03', sfx='"ปุ"', bgm='เพลงตลก', trans='Jump cut', assets='CH-DD สีหน้าสงสัย · PR-NESTBOX-2',
      build=lambda: E.frame(fam({'dd': dict(expr='confused', chest=(NB[1], 30, 0.8))}, focus=('dd',)), C('dd', 700), dialogue=True)),
 dict(id='S06B-SH04', dur=5, angle='ระดับสายตา', size='Close-up', move='Snap zoom เข้า',
      pos='น้องชายกลางเฟรม ถือกล่องใบที่ 3', action='เปิดอีกกล่อง เจอกล่องม่วง ทำหน้าเหลือเชื่อ', face='งงหนัก',
      line='S06B-L04', sfx='"ปุ" + กลองตลก', bgm='เพลงตลก', trans='Jump cut', assets='CH-DD สีหน้าสงสัย · PR-NESTBOX-3',
      build=lambda: E.frame(fam({'dd': dict(expr='confused', gaze=0.5, chest=(NB[2], 10, 1.0))}, focus=('dd',)), C('dd', 480), dialogue=True)),
 dict(id='S06B-SH05', dur=9, angle='มุมต่ำระดับแมว', size='Wide (Comedy montage)', move='Jump cut 4 จังหวะ กองกล่องสูงขึ้นทุกจังหวะ',
      pos='น้องชายกลางกองกล่อง · เดลต้าแอบเข้าไปนั่งในกล่องที่ถูกทิ้งด้านหน้าขวา', action='กล่องเล็กลงเรื่อย ๆ (ชมพู → ครีม → แดง) โยนกล่องเปล่าทิ้งรอบตัว · เดลต้าเดินมาปีนเข้ากล่องเปล่า นั่งพอดีตัว',
      face='น้องชายหงุดหงิดขึ้นเรื่อย ๆ · เดลต้าพอใจ หลับตา', line=None, sfx='"ปุ" ทุกจังหวะ เสียงสูงขึ้นเรื่อย ๆ · กล่องตกพื้น',
      bgm='เพลงตลกเร่งจังหวะ', trans='Jump cut', assets='CH-DD · PR-NESTBOX 1–6 · PR-CATBOX · CH-DT',
      build=lambda: E.frame(fam({'dd': dict(expr='sad', chest=(NB[4], 20, 1.0))}, cat=CATBOX, extra=pile(), focus=('dd',)), (860, 360, 1060), E.tag(1390, 90, 'Jump cut ×4'))),
 dict(id='S06B-SH06', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม ล้อมด้วยกล่อง', action='ชูมือทั้งสองขึ้นฟ้า ตะโกนถาม', face='หมดความอดทน',
      line='S06B-L05', sfx='–', bgm='เพลงตลกค้างโน้ต', trans='Cut', assets='CH-DD · PR-NESTBOX (กอง)',
      build=lambda: E.frame(fam({'dd': dict(expr='surprise')}, cat=CATBOX, extra=pile(), focus=('dd',)), C('dd', 760, 0.36), dialogue=True)),
 dict(id='S06B-SH07', dur=4, angle='มองจากบนลงกล่อง', size='Extreme Close-up (Insert)', move='กล้องนิ่ง',
      pos='กล่องแดงใบสุดท้ายเปิดฝา', action='ฝาเปิด เผยถุงเท้าคริสต์มาส 1 คู่ แสงสปอตส่องลงมา', face='–', line=None,
      sfx='เสียงคอรัส "อา~" แบบผิดหวัง', bgm='เพลงหยุด', trans='Cut', assets='PR-NESTBOX-6 · PR-SOCKS',
      build=lambda: E.frame('<g filter="url(#dof)">' + fam() + '</g>', (560, 200, 800),
                            E.shadow(960, 930, 220, 0.5) + E.icon(NB[5], 960, 930, 30) + E.icon(SOCKS, 960, 760, 12)
                            + '<ellipse cx="960" cy="560" rx="380" ry="460" fill="#fff6e8" opacity="0.12"></ellipse>')),
 dict(id='S06B-SH08', dur=5, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม ถือถุงเท้า', action='ชูถุงเท้าข้างหนึ่งห้อยต่องแต่ง', face='ผิดหวัง',
      line='S06B-L06', sfx='–', bgm='เงียบ', trans='Cut', assets='CH-DD สีหน้าเศร้า · PR-SOCKS',
      build=lambda: E.frame(fam({'dd': dict(expr='sad', chest=(SOCKS, -30, 0.7))}, focus=('dd',)), C('dd', 500), dialogue=True)),
 dict(id='S06B-SH09', dur=6, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='คุณพ่อซ้าย (โฟกัส) · น้องชายขวาหน้าเรียบ', action='คุณพ่อยิ้มภูมิใจ ชี้ถุงเท้า · น้องชายจ้องตาปรือ', face='คุณพ่อยิ้ม · น้องชายหน้าตาย',
      line='S06B-L07', sfx='"ตึ่ง" กลองตลกหลังประโยค', bgm='เพลงตลกปิดท่อน', trans='Cut', assets='CH-BB · CH-DD · PR-SOCKS',
      build=lambda: E.frame(fam({'bb': dict(expr='happy', gaze=1), 'dd': dict(gaze=-1, chest=(SOCKS, -30, 0.6))}, pos={'dd': 790, 'mm': 1340}, focus=('bb', 'dd')),
                            E.cam(680, FY['bb'], 760), dialogue=True)),
 # ---------------- 06C Gege
 dict(id='S06C-SH01', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม ถือกล่องชมพูเลข 4', action='เขย่ากล่องข้างหู มั่นใจ', face='มั่นใจ ยิ้มกว้าง',
      line='S06C-L01', sfx='เสียงของนุ่ม ๆ ในกล่อง', bgm='เพลงคริสต์มาสสบาย ๆ', trans='Cut', assets='CH-GG สีหน้าดีใจ · PR-GIFT-4',
      build=lambda: E.frame(fam({'gg': dict(expr='happy', chest=(G4, 10, 0.7))}, focus=('gg',)), C('gg', 820), dialogue=True)),
 dict(id='S06C-SH02', dur=4, angle='ระดับสายตา', size='Close-up (Insert)', move='กล้องนิ่ง',
      pos='กล่องเปิด หมีชมพูเด้งขึ้น', action='ฝากล่องเด้ง หมีชมพูตัวใหญ่โผล่ขึ้นมา', face='–', line=None,
      sfx='"บิ๊ง!" สปริงเด้ง', bgm='เพลงหยุดหนึ่งจังหวะ', trans='Cut', assets='PR-GIFT-4 (เปิด) · PR-BEAR',
      build=lambda: E.frame('<g filter="url(#dof)">' + fam() + '</g>', (560, 200, 800), E.shadow(960, 1000, 260, 0.5) + E.icon(BEAR, 960, 1000, 17))),
 dict(id='S06C-SH03', dur=6, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม ถือหมี', action='ถือหมีห่างตัว มองหน้าหมี', face='งง',
      line='S06C-L02', sfx='–', bgm='เงียบ', trans='Cut', assets='CH-GG สีหน้าสงสัย · PR-BEAR',
      build=lambda: E.frame(fam({'gg': dict(expr='confused', chest=(BEAR, -20, 0.6))}, focus=('gg',)), C('gg', 620), dialogue=True)),
 dict(id='S06C-SH04', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม ถือสบู่', action='ปรบมือ หัวเราะแก้แค้น', face='ดีใจสะใจ',
      line='S06C-L03', sfx='เสียงปรบมือ', bgm='เพลงตลก', trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(fam({'xy': soap_xy(expr='happy', gaze=1)}, focus=('xy',)), C('xy', 600), dialogue=True)),
 dict(id='S06C-SH05', dur=5, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม', action='คุณแม่ประกบมือ ถามอย่างภูมิใจ (เป็นคนซื้อหมี)', face='ดีใจ',
      line='S06C-L04', sfx='–', bgm='เพลงตลก', trans='Cut', assets='CH-MM สีหน้าดีใจ',
      build=lambda: E.frame(fam({'mm': dict(expr='happy', **look_at('mm', 'gg', 0.7))}, focus=('mm',)), C('mm', 760), dialogue=True)),
 dict(id='S06C-SH06', dur=6, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม กอดหมี', action='ทำเป็นเมินหน้า ตอบเสียงเรียบ แต่แขนกอดหมีแน่น', face='ทำเป็นไม่ชอบ ตาเหลือบหนี',
      line='S06C-L05', sfx='–', bgm='เพลงตลก', trans='Cut', assets='CH-GG สีหน้าสงสัย · PR-BEAR',
      build=lambda: E.frame(fam({'gg': dict(expr='confused', gaze=0.9, chest=(BEAR, 30, 0.65))}, focus=('gg',)), C('gg', 640), dialogue=True)),
 dict(id='S06C-SH07', dur=8, angle='ระดับสายตา', size='Wide → Medium', move='ดันกล้องเข้าช้า ๆ หาพี่ชาย',
      pos='ทุกคนคุยกันต่อ · พี่ชายกลางกอดหมี', action='คนอื่นหันไปคุยกัน · พี่ชายแอบกอดหมีแนบแก้ม ยิ้มนิด ๆ (มุกตลก)', face='พี่ชายเขิน แอบยิ้ม',
      line=None, sfx='เสียงคุยกันเบา ๆ', bgm='เพลงน่ารัก (ไซโลโฟน)', trans='Cut', assets='CH ทั้ง 5 · PR-BEAR',
      build=lambda: E.frame(fam({'gg': dict(expr='shy', chest=(BEAR, 30, 0.65)), 'mm': dict(expr='happy', gaze=-1), 'bb': dict(expr='happy', gaze=1),
                                 'xy': soap_xy(expr='happy', gaze=-1), 'dd': dict(gaze=-1, chest=(SOCKS, 10, 0.5))}),
                            (240, 150, 1500), E.endbox(820, 230, 680))),
 # ---------------- 06D Dad
 dict(id='S06D-SH01', dur=5, angle='ระดับสายตา', size='Close-up', move='Snap zoom เข้า',
      pos='คุณพ่อกลางเฟรม ชูสว่าน', action='แกะกล่องเลข 5 ยกสว่านขึ้น ตาโต', face='ตกใจดีใจ',
      line='S06D-L01', sfx='ประกาย "ปิ๊ง"', bgm='เพลงสนุก', trans='Cut', assets='CH-BB สีหน้าตกใจ · PR-DRILL · PR-GIFT-5',
      build=lambda: E.frame(fam({'bb': dict(expr='surprise', chest=(DRILL, -40, 0.7))}, focus=('bb',)), C('bb', 560), dialogue=True)),
 dict(id='S06D-SH02', dur=6, angle='มุมต่ำ (ฮีโร่)', size='Medium Shot', move='ดันขึ้นเล็กน้อย',
      pos='คุณพ่อกลางเฟรม ชูสว่านเหมือนถ้วยรางวัล', action='กดสว่านหมุน "วี้ด" สองครั้ง', face='ดีใจสุด ๆ',
      line='S06D-L02', sfx='เสียงสว่าน "วี้ด ๆ"', bgm='เพลงสนุกแบบฮีโร่สั้น ๆ', trans='Cut', assets='CH-BB · PR-DRILL',
      build=lambda: E.frame(fam({'bb': dict(expr='happy', hold=[(1, DRILL, -30, -45)])}, focus=('bb',)), C('bb', 800), dialogue=True)),
 dict(id='S06D-SH03', dur=4, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='ชี้ตัวเองอย่างภูมิใจ', face='ดีใจ', line='S06D-L03', sfx='–', bgm='เพลงสนุก',
      trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(fam({'xy': soap_xy(expr='happy', **look_at('xy', 'bb', 0.6))}, focus=('xy',)), C('xy', 600), dialogue=True)),
 dict(id='S06D-SH04', dur=6, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='คุณพ่อซ้าย (โฟกัส) · เสี่ยวเยว่ขวา', action='คุณพ่อลูบหัวเสี่ยวเยว่ ขอบคุณ', face='คุณพ่อซึ้ง · เสี่ยวเยว่ยิ้ม',
      line='S06D-L04', sfx='–', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-BB · CH-XY · PR-DRILL',
      build=lambda: E.frame(fam({'bb': dict(expr='happy', gaze=1, hold=[(1, DRILL, -10, -40)]), 'xy': soap_xy(expr='happy', gaze=-1)},
                                pos={'xy': 780, 'mm': 960}, focus=('bb', 'xy')), E.cam(670, FY['bb'], 780), dialogue=True)),
 dict(id='S06D-SH05', dur=7, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='ประสานมือ ทำตาวิงวอน อ้อนคุณพ่อ', face='อ้อน (เขิน)',
      line='S06D-L05', sfx='ประกายตา "วิ้ง"', bgm='เพลงหวาน ๆ แบบล้อเลียน', trans='Cut', assets='CH-XY สีหน้าเขิน',
      build=lambda: E.frame(fam({'xy': dict(expr='shy', **look_at('xy', 'bb', 0.6))}, focus=('xy',)), C('xy', 520), dialogue=True)),
 dict(id='S06D-SH06', dur=5, angle='ระดับสายตา', size='Medium Close-up (Reaction)', move='ดันกล้องเข้าช้ามาก',
      pos='คุณพ่อกลางเฟรม', action='รอยยิ้มค่อย ๆ หุบลง ตากระพริบช้า ๆ (ดีใจ → เฉย)', face='ยิ้มค้าง → หน้าเรียบ',
      line=None, sfx='เสียงลมพัด · ดนตรีหวานค่อย ๆ เพี้ยนลง', bgm='เพลงช้าลงจนหยุด', trans='Cut', assets='CH-BB (happy → base)',
      build=lambda: E.frame(fam({'bb': dict(gaze=0.4, hold=[(1, DRILL, -10, -40)])}, focus=('bb',)), C('bb', 640), E.endbox(560, 170, 800))),
 dict(id='S06D-SH07', dur=4, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='คุณพ่อกลางเฟรม', action='พยักหน้าช้า ๆ ถอนหายใจ', face='ผิดหวังขำ ๆ', line='S06D-L06', sfx='–', bgm='เงียบ',
      trans='Cut', assets='CH-BB สีหน้าเศร้า',
      build=lambda: E.frame(fam({'bb': dict(expr='sad', gaze=0.6)}, focus=('bb',)), C('bb', 520), dialogue=True)),
 dict(id='S06D-SH08', dur=3, angle='ระดับสายตา', size='Wide Shot', move='กล้องนิ่ง',
      pos='ทั้งครอบครัว', action='ทุกคนหัวเราะลั่น คุณพ่อหัวเราะตาม', face='ทุกคนหัวเราะ',
      line=None, sfx='เสียงหัวเราะทั้งบ้าน', bgm='เพลงคริสต์มาสกลับมาเต็มวง', trans='Dissolve (เวลาผ่านไปเล็กน้อย) เข้า S07',
      assets='CH ทั้ง 5 + ของขวัญของแต่ละคน',
      build=lambda: E.frame(fam({'bb': dict(expr='happy', hold=[(1, DRILL, -10, -40)]), 'mm': dict(expr='happy'), 'xy': soap_xy(expr='happy'),
                                 'gg': dict(expr='happy', chest=(BEAR, 30, 0.6)), 'dd': dict(expr='happy', chest=(SOCKS, 10, 0.5))}), (60, 80, 1800))),
])
