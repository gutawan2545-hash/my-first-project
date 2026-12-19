"""Phase 05 storyboard, Scene 03 CHRISTMAS SHOPPING (02:30-04:10): 03A tool shop · 03B cosmetics · 03C toy shop ·
03D clothes shop (+ Dad's nested boxes at home) · 03E Gege's secret plan (bedroom). Outdoor coats in the shops."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402
import extras  # noqa: E402
import env_toolshop as tsh  # noqa: E402
import env_cosmetics as csm  # noqa: E402
import env_dollshop as dsh  # noqa: E402
import env_clothes as cls  # noqa: E402

ST = 905
place = tsh.place

# ------------------------------------------------------------------ 03A tool shop
XA, CLX, CLF, CLS = 1170, 1590, 860, 1.06
XA_FY, CL_FY = E.face('xy', ST, 1.1), E.face('cl', CLF, CLS)
DRILL, DRILL_C = pr.drill(False)[0], pr.drill(True)[0]

def tool(xy=None, cl=None, focus=None, on_counter=True):
    ex_a, ga = extras.ex_a(); ex_b, gb = extras.ex_b()
    back = E.blur(place(ex_a, ga, 560, 790, 0.92) + place(ex_b, gb, 900, 800, 0.92), strong=False)
    c = E.put('cl', CLX, CLF, CLS, shade='#141019', **(cl or {}))
    x = E.put('xy', XA, ST, 1.1, shade='#141019', **(xy or {}))
    if focus == 'xy':
        c = E.blur(c)
    if focus == 'cl':
        x = E.blur(x)
    top = tsh.COUNTER_TOP - 14
    goods = E.item(pr.drills()[0], 1500, top, 1.0) if on_counter else ''
    return tsh.scene(back + c + x) + goods

# ------------------------------------------------------------------ 03B cosmetics
DB_FY = E.face('dd', ST, 0.99)
LIP = pr.lipstick(True)[0]

def cosm(dd=None, focus=False):
    ex_c, gc = extras.ex_c()
    sh = place(ex_c, gc, 640, 790, 0.92)
    d = E.put('dd', 960, ST, 0.99, shade='#1b1220', **(dd or {}))
    return csm.scene((E.blur(sh) if focus else sh) + d)

# ------------------------------------------------------------------ 03C toy shop
MC_FY = E.face('mm', ST, 1.1)
BEAR = pr.bear()[0]

def dolls(mm=None, bear_on=True, focus=False):
    ex_b, gb = extras.ex_b()
    sh = place(ex_b, gb, 520, 795, 0.92)
    m = E.put('mm', 960, ST, 1.1, shade='#1b1220', **(mm or {}))
    b = (E.shadow(1420, 716, 70) + E.item(BEAR, 1420, 716, 1.1)) if bear_on else ''
    return dsh.scene((E.blur(sh) if focus else sh) + m) + b

# ------------------------------------------------------------------ 03D clothes shop + home
BD_FY = E.face('bb', ST, 1.1)
SOCKS = pr.socks()[0]

def clothes(bb=None):
    ex_a, ga = extras.ex_a()
    return cls.scene(E.blur(place(ex_a, ga, 1460, 790, 0.92)) + E.put('bb', 1010, ST, 1.1, shade='#1b1220', **(bb or {}))) + E.item(SOCKS, 1470, 690, 0.9)

def packing(bb=None, boxes=True, big=False):
    b = E.put('bb', 760, ST, 1.1, out=False, shade='#1d1424', **(bb or {}))
    row = (E.shadow(1180, 980, 330) + E.item(pr.nest_row()[0], 1180, 980, 1.05)) if boxes else ''
    return E.living(b + row)

# ------------------------------------------------------------------ 03E bedroom
GE_FY = E.face('gg', ST, 1.1)
BOX_O, SOAP = pr.phone_box(True)[0], pr.soap(False)[0]

def room(gg=None, cat_kw=None, focus=None, desk_items=False):
    g = '' if desk_items else E.put('gg', 1010, ST, 1.1, out=False, shade='#120e18', **(gg or {}))
    c = E.cat(640, 860, 1.25, **(cat_kw or {}))
    if focus == 'cat':
        g = E.blur(g)
    items = (E.item(BOX_O, 1000, 568, 1.0) + E.item(SOAP, 1000, 470, 1.0)) if desk_items else ''
    return E.bedroom(items + g + c)

LOC = {'A': E.loc('03A · ร้านเครื่องมือช่าง'), 'B': E.loc('03B · ร้านเครื่องสำอาง'), 'C': E.loc('03C · ร้านของเล่น'),
       'D': E.loc('03D · ร้านเสื้อผ้า'), 'E': E.loc('03E · ห้องพี่ชาย')}

SHOTS = E.timed('02:30', [
 # ---------------- 03A
 dict(id='S03A-SH01', dur=4, angle='ระดับสายตา', size='Wide Shot (Establishing)', move='กล้องนิ่ง · ป้ายชื่อสถานที่เลื่อนเข้ามุมซ้ายบน',
      pos='เสี่ยวเยว่เดินจากประตูซ้ายมาที่เคาน์เตอร์ · พนักงานหลังเคาน์เตอร์ขวา · ลูกค้า 2 คนด้านหลัง',
      action='เสี่ยวเยว่เปิดประตูเข้าร้าน กระดิ่งประตูดัง เดินมาหยุดหน้าเคาน์เตอร์', face='อารมณ์ดี มองหาของ',
      line=None, sfx='กระดิ่งประตูร้าน · เสียงเครื่องมือกระทบกันเบา ๆ', bgm='เพลงช็อปปิ้งจังหวะเดิน (พิซซิคาโต + กระดิ่ง)',
      trans='ซูมเบลอ + เสียงวูบ จาก S02 (เปลี่ยนสถานที่)', assets='ENV-03 ร้านเครื่องมือ · CH-XY ชุดนอกบ้าน · CH-CL · CH-EX ×2 · PR-DRILL ×2',
      build=lambda: E.frame(tool(dict(gaze=1)), (0, 0, 1920), LOC['A'] + E.arrow(420, 960, 1000, 960, 'เดินเข้า'))),
 dict(id='S03A-SH02', dur=5, angle='มองลงบนเคาน์เตอร์เล็กน้อย', size='Close-up (Insert)', move='Rack focus จากป้ายราคาไปที่สว่าน 2 อัน',
      pos='สว่านไฟฟ้า 2 รุ่นบนเคาน์เตอร์ มีป้ายราคา', action='มือเสี่ยวเยว่เอื้อมเข้ามาชี้สว่านรุ่นใหญ่', face='–',
      line=None, sfx='เสียงหยิบของ', bgm='เพลงเดิม', trans='Cut', assets='PR-DRILL (รุ่นใหญ่ + รุ่นเล็ก) + ป้ายราคา',
      build=lambda: E.frame(tool(dict(gaze=1)), (1300, 470, 420))),
 dict(id='S03A-SH03', dur=5, angle='ระดับสายตา', size='Medium Shot (Over-the-counter)', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม · พนักงานเบลอขอบขวา', action='โบกมือทักทาย แล้วชี้สว่านรุ่นใหญ่ ถามราคา', face='ยิ้ม สุภาพ',
      line='S03A-L01', sfx='–', bgm='เพลงเดิม', trans='Cut', assets='CH-XY · CH-CL (เบลอ)',
      build=lambda: E.frame(tool(dict(expr='happy', gaze=1), dict(gaze=-1), focus='xy'), E.cam(XA + 140, XA_FY, 820), dialogue=True)),
 dict(id='S03A-SH04', dur=4, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='พนักงานกลางเฟรม หลังเคาน์เตอร์', action='พนักงานยิ้ม ตบสว่านเบา ๆ บอกราคา · กราฟิกธนบัตร 1000 + 一千泰铢 เลื่อนเข้า', face='ยิ้มแบบมืออาชีพ',
      line='S03A-L02', sfx='"ติ๊ง" ตอนกราฟิกขึ้น', bgm='เพลงเดิม', trans='Cut', assets='CH-CL · PR-NOTE-1000 · MG ราคา',
      build=lambda: E.frame(tool(dict(gaze=1), dict(expr='happy', gaze=-1), focus='cl'), E.cam(CLX - 180, CL_FY, 760),
                            E.card(70, 110, 520, 280, E.icon(pr.banknote(1000)[0], 330, 280, 21) + E.T(330, 352, 50, '一千泰铢', E.PURP, 'EP Hanzi')), dialogue=True)),
 dict(id='S03A-SH05', dur=6, angle='ระดับสายตา', size='Close-up', move='ดันกล้องเข้าเร็วแบบตลก (Comic push-in) ตอน 太贵了',
      pos='เสี่ยวเยว่กลางเฟรม', action='ตาโต ถอยหลังครึ่งก้าว ส่ายมือ แล้วถามหาของถูกกว่า', face='ตกใจ → อ้อนวอน',
      line='S03A-L03', sfx='เสียงเครื่องคิดเลข "ติ๊ง ๆ" · เสียงตกใจตลก', bgm='เพลงหยุดหนึ่งจังหวะตอน 太贵了', trans='Cut', assets='CH-XY สีหน้าตกใจ',
      build=lambda: E.frame(tool(dict(expr='surprise', gaze=1), focus='xy'), E.cam(XA, XA_FY, 560), E.endbox(560, 170, 800), dialogue=True)),
 dict(id='S03A-SH06', dur=5, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='พนักงานขวาชูสว่านรุ่นเล็ก · เสี่ยวเยว่ซ้าย', action='พนักงานหยิบสว่านรุ่นเล็กขึ้นมาโชว์ · กราฟิกธนบัตร 500 + 这个五百泰铢 เลื่อนเข้า', face='พนักงานยิ้ม · เสี่ยวเยว่ตาเป็นประกาย',
      line='S03A-L04', sfx='"ติ๊ง"', bgm='เพลงเดิม', trans='Cut', assets='CH-CL · CH-XY · PR-DRILL (รุ่นเล็ก) · PR-NOTE-500 · MG ราคา',
      build=lambda: E.frame(tool(dict(expr='happy', gaze=1), dict(expr='happy', gaze=-1, hold=[(0, DRILL_C, -10, -20)]), on_counter=False),
                            E.cam(1380, CL_FY, 1000), E.card(1290, 90, 560, 250, E.icon(pr.banknote(500)[0], 1570, 240, 20) + E.T(1570, 308, 44, '五百泰铢', E.PURP, 'EP Hanzi')), dialogue=True)),
 dict(id='S03A-SH07', dur=4, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='พยักหน้า ยื่นธนบัตร 500 ให้พนักงาน', face='ยิ้มพอใจ', line='S03A-L05',
      sfx='เสียงแบงก์ · เสียงเครื่องคิดเงิน "กริ๊ง"', bgm='เพลงเดิมจบท่อน', trans='Whip pan (ปัดภาพ) ไปร้านถัดไป',
      assets='CH-XY · PR-NOTE-500',
      build=lambda: E.frame(tool(dict(expr='happy', gaze=1, hold=[(1, pr.banknote(500)[0], 8, -30)]), focus='xy'), E.cam(XA + 100, XA_FY, 760), dialogue=True)),
 # ---------------- 03B
 dict(id='S03B-SH01', dur=4, angle='ระดับสายตา', size='Wide Shot', move='Whip pan เข้ามาแล้วนิ่ง · ป้ายสถานที่เลื่อนเข้า',
      pos='น้องชายกลางร้าน หน้าตู้ลิปสติก · ลูกค้าผู้หญิงซ้าย', action='น้องชายเดินดูชั้นลิปสติก หยุดที่แท่งสีแดง', face='ตื่นตา',
      line=None, sfx='เสียงเพลงร้านเบา ๆ', bgm='เพลงช็อปปิ้งต่อเนื่อง', trans='Whip pan', assets='ENV-04 ร้านเครื่องสำอาง · CH-DD ชุดนอกบ้าน · CH-EX',
      build=lambda: E.frame(cosm(dict(gaze=0.6)), (0, 0, 1920), LOC['B'])),
 dict(id='S03B-SH02', dur=6, angle='มุมต่ำเล็กน้อย', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม ชูลิปสติกแดง', action='ชูลิปสติกขึ้นส่องแสง หมุนดู', face='ดีใจ ตาวาว',
      line='S03B-L01', sfx='เสียงประกายเบา ๆ', bgm='เพลงเดิม', trans='Cut', assets='CH-DD สีหน้าดีใจ · PR-LIPSTICK',
      build=lambda: E.frame(cosm(dict(expr='happy', hold=[(1, LIP, -4, -70)]), True), E.cam(980, DB_FY, 560), dialogue=True)),
 dict(id='S03B-SH03', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม ลูกค้าผู้หญิงเบลอซ้าย', action='กอดลิปสติกไว้ที่อก ตัดสินใจซื้อ · ลูกค้าผู้หญิงหันมามองยิ้ม ๆ', face='มุ่งมั่น ยิ้ม',
      line='S03B-L02', sfx='–', bgm='เพลงเดิมจบท่อน', trans='Whip pan', assets='CH-DD · PR-LIPSTICK · CH-EX (เบลอ)',
      build=lambda: E.frame(cosm(dict(expr='happy', gaze=-0.6, hold=[(1, LIP, -40, -40)]), True), E.cam(860, DB_FY, 880), dialogue=True)),
 # ---------------- 03C
 dict(id='S03C-SH01', dur=5, angle='ระดับสายตา', size='Medium Wide', move='Whip pan เข้ามาแล้วนิ่ง · ป้ายสถานที่เลื่อนเข้า',
      pos='คุณแม่ซ้ายกลาง · ตุ๊กตาหมีชมพูบนแท่นโชว์ขวา', action='คุณแม่เดินผ่าน เห็นหมีแล้วหยุด เอามือทาบแก้ม', face='ตกใจปนดีใจ',
      line='S03C-L01', sfx='–', bgm='เพลงช็อปปิ้งต่อเนื่อง', trans='Whip pan', assets='ENV-05 ร้านของเล่น · CH-MM ชุดนอกบ้าน · PR-BEAR · CH-EX',
      build=lambda: E.frame(dolls(dict(expr='surprise', look=0.4, gaze=1), focus=True), E.cam(1180, MC_FY, 1240, 0.36), LOC['C'], dialogue=True)),
 dict(id='S03C-SH02', dur=4, angle='ระดับหมี', size='Close-up (Insert)', move='Rack focus จากคุณแม่ (เบลอ) ไปที่หมี',
      pos='ตุ๊กตาหมีชมพูบนแท่น', action='ไฟสปอตส่องหมี ประกายเบา ๆ', face='–', line=None, sfx='เสียงกล่องดนตรีเบา ๆ',
      bgm='เพลงเดิม', trans='Cut', assets='PR-BEAR · แท่นโชว์',
      build=lambda: E.frame(dolls(dict(gaze=1), focus=True), (1220, 440, 420))),
 dict(id='S03C-SH03', dur=7, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม กอดหมี', action='อุ้มหมีขึ้นมากอด พยักหน้าพอใจ', face='ดีใจ',
      line='S03C-L02', sfx='–', bgm='เพลงเดิมจบท่อน', trans='Whip pan', assets='CH-MM สีหน้าดีใจ · PR-BEAR',
      build=lambda: E.frame(dolls(dict(expr='happy', chest=(BEAR, 30, 0.75)), bear_on=False, focus=True), E.cam(960, MC_FY, 640), dialogue=True)),
 # ---------------- 03D
 dict(id='S03D-SH01', dur=6, angle='ระดับสายตา', size='Medium Shot', move='Whip pan เข้ามาแล้วนิ่ง · ป้ายสถานที่เลื่อนเข้า',
      pos='คุณพ่อกลางเฟรม ชูถุงเท้าคริสต์มาส · โต๊ะถุงเท้าขวา', action='คุณพ่อหยิบถุงเท้าขึ้นมาบีบดูความหนา พยักหน้าจริงจัง', face='จริงจัง พอใจ',
      line='S03D-L01', sfx='–', bgm='เพลงช็อปปิ้งต่อเนื่อง', trans='Whip pan', assets='ENV-06 ร้านเสื้อผ้า · CH-BB ชุดนอกบ้าน · PR-SOCKS · CH-EX',
      build=lambda: E.frame(clothes(dict(chest=(SOCKS, 10, 0.7), gaze=0.4)), E.cam(1120, BD_FY, 960), LOC['D'], dialogue=True)),
 dict(id='S03D-SH02', dur=8, angle='มุมสูง มองลงพื้น', size='Wide Shot (Comedy montage)', move='Jump cut 4 จังหวะ กล้องนิ่ง',
      pos='ที่บ้านตอนกลางคืน คุณพ่อซ้าย กล่องเรียงบนพื้น', action='คุณพ่อใส่ถุงเท้าในกล่องเล็ก → ใส่กล่องใหญ่ขึ้น → ใหญ่ขึ้นอีก → จนเป็นกล่องยักษ์ (ตัดทีละจังหวะ)',
      face='ตั้งใจ ยิ้มขำตัวเอง', line=None, sfx='เสียงเทปกาว "แคว่ก" · ปิดฝากล่อง "ปุ" ทุกจังหวะ', bgm='เพลงตลกสั้น ๆ (บาสซูน)',
      trans='Jump cut', assets='ENV-02 · CH-BB ชุดอยู่บ้าน · PR-NESTBOX ×5',
      build=lambda: E.frame(packing(dict(expr='happy', gaze=1)), (120, 180, 1700), E.arrow(1560, 870, 820, 870, 'ซ้อนกล่อง') + E.tag(960, 140, 'Jump cut ×4'))),
 dict(id='S03D-SH03', dur=3, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณพ่อกลางเฟรม อุ้มกล่องยักษ์', action='อุ้มกล่องยักษ์ที่ห่อเสร็จแล้ว ยิ้มภูมิใจ', face='ภูมิใจ',
      line=None, sfx='"ตึ้ง" ตอนยกกล่อง', bgm='เพลงตลกจบ', trans='ซูมเบลอ + เสียงวูบ (เปลี่ยนสถานที่)', assets='CH-BB · PR-GIFT-3 (กล่องยักษ์)',
      build=lambda: E.frame(packing(dict(expr='happy', chest=(pr.gift(3)[0], 70, 0.7)), boxes=False), E.cam(760, BD_FY, 900))),
 # ---------------- 03E
 dict(id='S03E-SH01', dur=3, angle='ระดับสายตา', size='Wide Shot', move='กล้องนิ่ง · ป้ายสถานที่เลื่อนเข้า',
      pos='พี่ชายกลางห้อง หน้าโต๊ะ · เดลต้านั่งบนพื้นหน้าเตียง', action='พี่ชายย่องปิดประตู มองซ้ายขวา', face='ลับ ๆ ล่อ ๆ',
      line=None, sfx='ประตูปิด "แกร๊ก" เบา ๆ', bgm='เพลงแผนร้าย (พิซซิคาโต) กลับมา', trans='ซูมเบลอ (ต่อจากช็อตก่อน)',
      assets='ENV-07 ห้องพี่ชาย · CH-GG ชุดอยู่บ้าน · CH-DT',
      build=lambda: E.frame(room(dict(gaze=-1)), (0, 0, 1920), LOC['E'])),
 dict(id='S03E-SH02', dur=5, angle='ระดับสายตา', size='Medium Shot', move='ดันกล้องเข้าช้า ๆ',
      pos='พี่ชายกลางเฟรม ถือกล่องโทรศัพท์เก่ากับสบู่', action='เปิดกล่องโทรศัพท์เก่า ยกสบู่ขึ้นเทียบ แล้วค่อย ๆ หย่อนลง', face='ยิ้มเลศนัย',
      line='S03E-L01', sfx='เสียงกล่องกระดาษ', bgm='เพลงแผนร้าย', trans='Cut', assets='CH-GG สีหน้า smug · PR-PHONEBOX (เปิด) · PR-SOAP',
      build=lambda: E.frame(room(dict(expr='smug', hold=[(0, BOX_O, 20, -10), (1, SOAP, -20, -90)])), E.cam(1010, GE_FY, 760), E.endbox(420, 160, 1100), dialogue=True)),
 dict(id='S03E-SH03', dur=3, angle='มองจากบนลงโต๊ะ (Top-down)', size='Close-up (Insert มือ)', move='กล้องนิ่ง',
      pos='กล่องโทรศัพท์บนโต๊ะ สบู่ลอยเหนือกล่อง', action='มือพี่ชายหย่อนสบู่ลงกล่อง กดลงพอดี แล้วปิดฝา', face='–',
      line=None, sfx='"ปุ๊" สบู่ลงกล่อง · ปิดฝา "ตับ"', bgm='เพลงแผนร้าย', trans='Cut', assets='PR-PHONEBOX (เปิด) · PR-SOAP',
      build=lambda: E.frame(room(desk_items=True), (790, 360, 420), E.arrow(1130, 160, 1130, 420, 'หย่อนลง'))),
 dict(id='S03E-SH04', dur=3, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='ยิ้มกว้าง ขยิบตา ทำมือโอเค', face='smug มาก',
      line='S03E-L02', sfx='"ติ๊ง!" ประกายฟัน', bgm='เพลงแผนร้ายถึงจุดสูงสุด', trans='Cut', assets='CH-GG สีหน้า smug',
      build=lambda: E.frame(room(dict(expr='smug', gaze=0.2)), E.cam(1010, GE_FY, 520), dialogue=True)),
 dict(id='S03E-SH05', dur=2, angle='มุมต่ำระดับแมว', size='Medium Close-up (Reaction)', move='กล้องนิ่ง',
      pos='เดลต้ากลางเฟรม พี่ชายเบลอด้านหลังขวา', action='เดลต้าหันมองพี่ชายนิ่ง ๆ (แมวไม่พูด)', face='เดลต้าหน้าเรียบ มองตำหนิ',
      line=None, sfx='เพลงหยุด เงียบ', bgm='เงียบ', trans='Cut', assets='CH-DT',
      build=lambda: E.frame(room(dict(expr='smug'), dict(expr='sad', look=0.9, gaze=1), focus='cat'), (380, 600, 640))),
 dict(id='S03E-SH06', dur=2, angle='มุมต่ำระดับแมว', size='Close-up (Reaction)', move='Snap zoom เข้าหน้าแมวเล็กน้อย',
      pos='เดลต้ากลางเฟรม', action='เดลต้าหันมามองกล้องตรง ๆ (ทำลายกำแพงที่สี่)', face='หน้าเรียบ ตาปรือ',
      line=None, sfx='"ตึ่ง" กลองตลกเบา ๆ', bgm='เงียบ', trans='ซูมเบลอ + เสียงวูบ เข้า S04 (เข้าเหตุการณ์สำคัญ)', assets='CH-DT',
      build=lambda: E.frame(room(dict(expr='smug'), dict(expr='sad'), focus='cat'), (470, 680, 340))),
])
