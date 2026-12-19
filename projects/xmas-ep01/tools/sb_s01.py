"""Phase 05 storyboard, Scene 01 CHRISTMAS CAROUSEL (00:00-01:10). Shot data + frame builders."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import env_park as park  # noqa: E402
import env_dream as dr  # noqa: E402
import extras  # noqa: E402
import props as pr  # noqa: E402

ST, XS, DS = park.STAND, 1.1, 0.99      # park cast line and scales (same as the approved ENV-01 cast plate)

def far():
    ex_a, ga = extras.ex_a(); ex_b, gb = extras.ex_b(); ex_c, gc = extras.ex_c()
    f = (park.place(ex_b, gb, 420, 728, 0.52, '#2c3350') + park.place(ex_c, gc, 1250, 722, 0.5, '#2c3350')
         + park.place(ex_a, ga, 1385, 730, 0.53, '#2c3350'))
    return f'<g opacity="0.95" filter="url(#soft2)">{f}</g>'

def duo(xx=880, dx=1110, xy_kw=None, dd_kw=None, bub='', crowd=False):
    xy = E.put('xy', xx, ST, XS, hold=[(1, E.cup('xy'), -6, 40)], **(xy_kw or {}))
    dd = E.put('dd', dx, ST + 6, DS, hold=[(0, E.cup('dd'), 6, 46)], **(dd_kw or {}))
    return park.scene((far() if crowd else '') + xy + dd + bub)

XY_FACE, DD_FACE = (880, 513), (1110, 638)     # face centres of the park cast in world units

def cam(cx, fy, w, at=0.4):
    """Crop of width w centred on x=cx with the face line fy at `at` of the frame height."""
    return (round(cx - w / 2), round(fy - at * w * 9 / 16), w)

def dream_world():
    ph, _, _ = pr.phone_new(True)
    ph = f'<g transform="scale(1.5)">{ph}</g>'      # the dream phone reads bigger than life on purpose
    xy = E.put('xy', 760, 1065, 1.1, expr='happy', hold=[(1, ph, 10, 60)], shade='#5a3d6e')
    return dr.dream(xy)

_DW = []
def dream_once():
    if not _DW:
        _DW.append(dream_world())
    return _DW[0]

SHOTS = [
 dict(id='S01-SH01', start='00:00', end='00:09', angle='ระดับสายตา มองสูงเล็กน้อย', size='Wide Shot (Establishing)',
      move='แพนช้าจากชิงช้าสวรรค์ (ซ้าย) ไปหาม้าหมุน (ขวา) แล้วดันเข้าเล็กน้อย · Parallax หิมะชั้นหน้า',
      pos='ยังไม่มีตัวละครหลัก · คนเดินเล่นไกล ๆ 3 คน', action='ม้าหมุนหมุน ไฟวิ่ง หิมะตกเบา ๆ ชิงช้าสวรรค์หมุนช้า',
      face='–', line=None, sfx='ลมหนาวเบา ๆ · เสียงคนในสวนสนุกไกล ๆ · กระดิ่งเลื่อน · เสียงกล่องดนตรีจากม้าหมุน',
      bgm='เพลงบรรเลงคริสต์มาส: เซเลสตา + กระดิ่ง จังหวะสบาย ค่อย ๆ ดังขึ้นจากเงียบ',
      trans='Fade in จากดำ · ชื่อตอน 圣诞节，你收到了什么礼物？ ค่อย ๆ จางขึ้นแล้วจางออก (เสนอเพิ่ม)',
      assets='ENV-01 · PR-CAROUSEL (แบบหมุน) · CH-EX ×3 · หิมะ · ไฟประดับ',
      build=lambda: E.frame(park.scene(far()), (0, 0, 1920),
                            E.arrow(380, 70, 1380, 70, 'แพนไปขวา') + E.endbox(820, 120, 980))),
 dict(id='S01-SH02', start='00:09', end='00:16', angle='ระดับสายตา', size='Wide Shot',
      move='กล้องนิ่ง · ตัวละครเดินเข้าเฟรมจากซ้าย',
      pos='เสี่ยวเยว่ (ซ้าย) กับน้องชาย (ขวาของพี่) เดินจากขอบซ้ายมาหยุดหน้าม้าหมุน', action='ถือแก้วเครื่องดื่มร้อนคนละแก้ว เดินคุยกัน มองไปรอบ ๆ',
      face='เสี่ยวเยว่ยิ้ม ตื่นตา · น้องชายร่าเริง', line=None, sfx='เสียงเหยียบหิมะ 2 คน',
      bgm='เพลงเดิมต่อเนื่อง', trans='ตัดธรรมดา (Cut)', assets='ENV-01 · CH-XY ชุดนอกบ้าน · CH-DD ชุดนอกบ้าน · PR-DRINK ×2',
      build=lambda: E.frame(duo(560, 790, dict(look=0.6, gaze=0.6), dict(look=-0.5, gaze=-0.6, expr='happy'), crowd=True), (60, 40, 1760),
                            E.arrow(560, 960, 860, 960, 'เดินเข้า') + E.arrow(790, 1010, 1090, 1010))),
 dict(id='S01-SH03', start='00:16', end='00:22', angle='มุมต่ำเล็กน้อย', size='Medium Shot',
      move='ดันกล้องเข้าช้า ๆ (Slow push-in)', pos='เสี่ยวเยว่กลางเฟรม ม้าหมุนเบลอด้านหลัง',
      action='หยุดเดิน เงยหน้ามองม้าหมุน ยกแก้วขึ้นเล็กน้อย', face='ตกใจปนดีใจ (ตาโต ปากเปิด)', line='S01-L01',
      sfx='เสียงประกายเบา ๆ ตอนพูดว่า 哇', bgm='เพลงเดิม', trans='Cut',
      assets='ENV-01 (ชัดตื้น ฉากหลังเบลอ) · CH-XY สีหน้าตกใจ · PR-DRINK',
      build=lambda: E.frame(duo(880, 1110, dict(expr='surprise', look=0.3, gaze=0.8)), cam(900, 513, 760, 0.38),
                            E.endbox(330, 120, 1260), dialogue=True)),
 dict(id='S01-SH04', start='00:22', end='00:26', angle='ระดับสายตา', size='Close-up (Insert)',
      move='Rack focus จากหลอดไฟด้านหน้าไปที่ม้าที่หมุนผ่าน', pos='ไม่มีตัวละคร: ม้าหมุนเต็มเฟรม',
      action='ม้าครีม ชมพู ม่วงหมุนผ่าน ขึ้นลง ไฟวิ่ง', face='–', line=None,
      sfx='กล่องดนตรีของม้าหมุนดังขึ้นชัด · เสียงกลไกหมุนเบา ๆ', bgm='เพลงเดิม ลดลงให้เสียงกล่องดนตรีเด่น',
      trans='Cut', assets='PR-CAROUSEL (ชั้นม้าแถวหน้า + หลังคา + ไฟ)',
      build=lambda: E.frame(park.scene(), (1000, 300, 560), E.tag(960, 90, 'ภาพจริงใช้ม้าหมุนแบบหมุนได้'))),
 dict(id='S01-SH05', start='00:26', end='00:33', angle='ระดับสายตาน้องชาย', size='Medium Two-shot',
      move='กล้องนิ่ง ขยับตามน้องชายเล็กน้อย', pos='น้องชายขวา เสี่ยวเยว่ซ้าย',
      action='น้องชายหันไปเงยหน้ามองพี่ ดึงแขนเสื้อพี่เบา ๆ ตอนถาม · เสี่ยวเยว่หันมาฟัง', face='น้องชายร่าเริง อยากรู้ · เสี่ยวเยว่ยิ้มรับ',
      line='S01-L02', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='ENV-01 · CH-DD · CH-XY · PR-DRINK ×2',
      build=lambda: E.frame(duo(880, 1110, dict(look=0.5, gaze=0.8), dict(expr='happy', look=-0.7, gaze=-1)), (545, 334, 900), dialogue=True)),
 dict(id='S01-SH06', start='00:33', end='00:41', angle='ระดับสายตา', size='Close-up',
      move='กล้องนิ่ง · ผมและผ้าพันคอปลิวเบา ๆ', pos='เสี่ยวเยว่กลางเฟรม',
      action='ประคองแก้วไว้ที่อก หลับตายิ้ม โยกตัวเล็กน้อยตอนพูดว่า 最喜欢', face='ดีใจมาก หลับตายิ้ม',
      line='S01-L03', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-XY สีหน้าดีใจ · ENV-01 เบลอ',
      build=lambda: E.frame(duo(880, 1110, dict(expr='shy')), cam(880, 513, 560), dialogue=True)),
 dict(id='S01-SH07', start='00:41', end='00:46', angle='มุมสูงเล็กน้อย (มองลงตามสายตาพี่)', size='Medium Close-up',
      move='กล้องนิ่ง', pos='น้องชายกลางเฟรม', action='เอียงคอ ถามพี่', face='อยากรู้ (คิ้วยก)',
      line='S01-L04', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-DD สีหน้าสงสัย · ENV-01 เบลอ',
      build=lambda: E.frame(duo(880, 1110, None, dict(expr='confused', look=-0.6, gaze=-1)), cam(1110, 638, 540), dialogue=True)),
 dict(id='S01-SH08', start='00:46', end='00:52', angle='ระดับสายตา', size='Close-up → Extreme Close-up',
      move='ดันกล้องเข้าหาหน้าช้า ๆ แสงชมพูม่วงค่อย ๆ ฟุ้งเข้าขอบเฟรม', pos='เสี่ยวเยว่กลางเฟรม',
      action='เงยหน้ามองฟ้า เพ้อฝัน ยิ้มกว้าง', face='เพ้อฝัน ดีใจ', line='S01-L05',
      sfx='เสียงฮาร์ปไล่ขึ้น (gliss) ตอนจบประโยค', bgm='เพลงเปลี่ยนเป็นโทนฝัน ฮาร์ป + เสียงประสานเบา ๆ', trans='วงฟองความคิดขยายเต็มจอ (Bubble wipe) เข้าภาพจินตนาการ',
      assets='CH-XY สีหน้าดีใจ · แสงฟุ้ง ENV-08',
      build=lambda: E.frame(duo(880, 1110, dict(expr='happy', look=0.4, gaze=0.8)), cam(880, 513, 560),
                            E.endbox(580, 150, 760, 'ซูมเข้า'), dialogue=True)),
 dict(id='S01-SH09', start='00:52', end='01:00', angle='ระดับสายตา', size='Medium Shot',
      move='กล้องลอยช้า ๆ ขึ้นบน · ประกายลอยรอบตัว', pos='เสี่ยวเยว่บนเวทีเมฆ ถือมือถือเครื่องใหม่',
      action='ยกมือถือขึ้นมาดูอย่างดีใจ หมุนตัวเล็กน้อย กอดมือถือ', face='ดีใจสุด ๆ', line=None,
      sfx='เสียงประกาย · ติ๊ง! ตอนมือถือปรากฏ', bgm='เพลงโทนฝันดังขึ้น', trans='Imaginary cutaway (ภาพจินตนาการ)',
      assets='ENV-08 · CH-XY ชุดนอกบ้าน · PR-PHONE-NEW แบบมีแสงฟุ้ง',
      build=lambda: E.frame(dream_once(), cam(840, 673, 1100, 0.36), E.arrow(1720, 640, 1720, 260, 'กล้องลอยขึ้น'))),
 dict(id='S01-SH10', start='01:00', end='01:04', angle='ระดับสายตา', size='Wide Two-shot',
      move='ตัดกลับสวนสนุก กล้องนิ่ง', pos='เสี่ยวเยว่ซ้าย ฟองความคิดลอยเหนือหัว · น้องชายขวา',
      action='เสี่ยวเยว่ยังยิ้มเพ้อ · น้องชายจิบเครื่องดื่ม แล้วถามหน้าเรียบ', face='เสี่ยวเยว่เพ้อฝัน · น้องชายหน้าเฉย',
      line='S01-L06', sfx='–', bgm='เพลงโทนฝันเบาลง', trans='Bubble wipe ย้อนกลับ',
      assets='ENV-01 · CH-XY · CH-DD · ฟองความคิดจาก ENV-08 · PR-PHONE-NEW',
      build=lambda: E.frame(duo(880, 1110, dict(expr='shy'), dict(look=-0.6, gaze=-1),
                                bub=E.trail([(820, 330, 10), (780, 300, 15), (730, 275, 21)]) + E.bubble(540, 250, 0.42, content=dream_once()), crowd=True), (210, 120, 1500), dialogue=True)),
 dict(id='S01-SH11', start='01:04', end='01:07', angle='ระดับสายตา', size='Close-up',
      move='กล้องสั่นสั้น ๆ ตอนฟองแตก', pos='เสี่ยวเยว่กลางเฟรม ฟองแตกด้านบนซ้าย',
      action='ฟองความคิดแตกกระจาย · เสี่ยวเยว่ตอบเสียงเบา', face='ยิ้มค้าง แล้วผิดหวัง', line='S01-L07',
      sfx='เสียงแก้วแตก + ป๊อป · เสียงแผ่นเสียงสะดุด (record scratch)', bgm='ดนตรีหยุดทันที', trans='Cut',
      assets='CH-XY สีหน้าผิดหวัง · ฟองแตก (เอฟเฟกต์ใหม่)',
      build=lambda: E.frame(duo(880, 1110, dict(expr='sad'), bub=E.bubble(640, 400, 0.32, broken=True, content=dream_once())), (470, 306, 820), dialogue=True)),
 dict(id='S01-SH12', start='01:07', end='01:10', angle='ระดับสายตา', size='Wide Shot',
      move='กล้องนิ่ง (Awkward silence)', pos='สองพี่น้องยืนเคียงกันหน้าม้าหมุน',
      action='ยืนนิ่ง · ลมพัดหิมะผ่าน · น้องชายดูดเครื่องดื่มเสียงดัง', face='เสี่ยวเยว่เซ็ง · น้องชายหน้าเฉย',
      line=None, sfx='ลมหวีด · เสียงดูดหลอด · กล่องดนตรีม้าหมุนเบา ๆ', bgm='เงียบ (ไม่มีเพลง) 3 วินาที',
      trans='ภาพจางเป็นดำ แล้วเปิดเข้า S02 (Fade through black)', assets='ENV-01 · CH-XY · CH-DD · PR-DRINK ×2',
      build=lambda: E.frame(duo(880, 1110, dict(expr='sad'), dict(look=-0.3), crowd=True), (0, 0, 1920))),
]
