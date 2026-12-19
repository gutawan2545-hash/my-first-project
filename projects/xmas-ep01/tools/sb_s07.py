"""Phase 05 storyboard, Scene 07 THE BEST CHRISTMAS GIFT (09:40-11:20). Cake and cocoa round the low table, Delta in the box, family photo."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402

# seated on floor cushions behind the low table: the table hides everyone below the waist
SX = {'bb': 470, 'mm': 715, 'xy': 960, 'gg': 1205, 'dd': 1450}
SF = {'bb': 1025, 'mm': 1025, 'xy': 1025, 'gg': 1025, 'dd': 985}
SS = {c: (0.99 if c == 'dd' else 1.1) for c in SX}
FY = {c: E.face(c, SF[c], SS[c]) for c in SX}
TOP = 800
MUG = {c: pr.mug(*m[:4])[0] for c, m in zip(('bb', 'mm', 'gg', 'xy', 'dd'), pr.MUGS)}
CAKE = pr.cake()[0]
SOAP, SOCKS, BEAR, DRILL, LIP = pr.soap(False)[0], pr.socks()[0], pr.bear()[0], pr.drill()[0], pr.lipstick(True)[0]
TRIPOD = pr.tripod_phone()[0]
GIFTS = {'xy': dict(hold=[(1, SOAP, -20, -120)]), 'dd': dict(chest=(SOCKS, -110, 0.5)), 'gg': dict(chest=(BEAR, -90, 0.5)),
         'bb': dict(hold=[(1, DRILL, 10, -85)]), 'mm': dict(hold=[(1, LIP, -16, -130)])}

def table_scene(kw=None, focus=None, mugs=True, cat_kw=None, front='', props_on=True):
    kw = kw or {}
    figs, held = '', ''
    for c in ('bb', 'mm', 'xy', 'gg', 'dd'):
        f, p = E.put(c, SX[c], SF[c], SS[c], out=False, shade='#1d1424', split=True, **kw.get(c, {}))
        if focus and c not in focus:
            f, p = E.blur(f), E.blur(p)
        figs += f; held += p
    on = ''
    if props_on:
        on += E.shadow(960, TOP + 30, 120) + E.item(CAKE, 960, TOP + 30, 1.15)
        if mugs:
            on += ''.join(E.item(MUG[c], SX[c] + (60 if c != 'xy' else 150), TOP + 26, 1.0) for c in SX)
    kitty = E.cat(1790, 1010, 1.2, **(cat_kw or dict(expr='happy')), box=True)
    return E.living(figs + E.low_table(top=TOP) + on + held + kitty + front)

def C(cid, w, at=0.4, dx=0):
    return E.cam(SX[cid] + dx, FY[cid], w, at)

def gaze_to(src, dst, k=0.7):
    v = k if SX[dst] > SX[src] else -k
    return dict(look=v, gaze=v * 1.2)

def photo_world():
    kw = {c: dict(GIFTS[c], expr='happy') for c in SX}
    return table_scene(kw, props_on=False, cat_kw=dict(expr='happy'))

SHOTS = E.timed('09:40', [
 dict(id='S07-SH01', dur=7, angle='ระดับสายตา มองสูงเล็กน้อย', size='Wide Shot (Establishing)', move='ดันกล้องเข้าช้า ๆ',
      pos='ทุกคนนั่งบนเบาะรอบโต๊ะเตี้ย (พ่อ แม่ เสี่ยวเยว่ พี่ชาย น้องชาย) · เค้กกลางโต๊ะ แก้วโกโก้หน้าแต่ละคน · เดลต้าในกล่องกระดาษมุมขวา',
      action='ทุกคนจิบโกโก้ ไอร้อนลอย คุณแม่ตัดเค้ก', face='ผ่อนคลาย อบอุ่น', line=None, sfx='เสียงช้อนกระทบจาน · ไฟเตาผิง',
      bgm='เพลงคริสต์มาสอบอุ่น (เปียโน + เชลโล)', trans='Dissolve จาก S06', assets='ENV-02 · CH ทั้ง 5 (ท่านั่งหลังโต๊ะ) · โต๊ะเตี้ย · PR-CAKE · PR-MUG ×5 · PR-CATBOX + CH-DT',
      build=lambda: E.frame(table_scene({c: dict(expr='happy') for c in SX}), (0, 0, 1920), E.endbox(200, 130, 1500))),
 dict(id='S07-SH02', dur=4, angle='มองจากบนลงโต๊ะ', size='Close-up (Insert)', move='แพนช้าจากเค้กไปตามแก้ว',
      pos='เค้กกับแก้วโกโก้บนโต๊ะ', action='ไอร้อนลอยจากแก้ว · ส้อมจิ้มเค้กชิ้นแรก', face='–', line=None,
      sfx='เสียงจิบโกโก้', bgm='เพลงอบอุ่น', trans='Cut', assets='PR-CAKE (ป้าย 圣诞快乐) · PR-MUG ×5',
      build=lambda: E.frame(table_scene(focus=('none',)), (640, 620, 640), E.arrow(700, 980, 1300, 980, 'แพน'))),
 dict(id='S07-SH03', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ถือแก้ว', action='คุณแม่ถามทุกคนพร้อมยิ้ม มองไปรอบวง', face='ยิ้มอบอุ่น', line='S07-L01',
      sfx='–', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-MM · PR-MUG',
      build=lambda: E.frame(table_scene({'mm': dict(expr='happy', gaze=1)}, focus=('mm',)), C('mm', 620), dialogue=True)),
 dict(id='S07-SH04', dur=7, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='พยักหน้ายิ้ม แล้วหน้าบึ้ง ยกถุงเท้าขึ้นมาดู', face='ดีใจ → เซ็ง', line='S07-L02',
      sfx='–', bgm='เพลงอบอุ่น', trans='Cut', assets='CH-DD (happy → sad) · PR-SOCKS',
      build=lambda: E.frame(table_scene({'dd': dict(expr='sad', chest=(SOCKS, -40, 0.5))}, focus=('dd',)), C('dd', 700), dialogue=True)),
 dict(id='S07-SH05', dur=3, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='ยกมือเห็นด้วยทันที', face='เซ็ง', line='S07-L03', sfx='–', bgm='เพลงอบอุ่น',
      trans='Cut', assets='CH-XY สีหน้าเศร้า',
      build=lambda: E.frame(table_scene({'xy': dict(expr='sad', gaze=1)}, focus=('xy',)), C('xy', 560), dialogue=True)),
 dict(id='S07-SH06', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม กอดหมี', action='พี่ชายทำหน้าไร้เดียงสา จิบโกโก้', face='smug', line='S07-L04', sfx='เสียงจิบ "ซู้ด"',
      bgm='เพลงอบอุ่น', trans='Cut', assets='CH-GG · PR-BEAR',
      build=lambda: E.frame(table_scene({'gg': dict(expr='smug', gaze=-0.6, chest=(BEAR, -10, 0.55))}, focus=('gg',)), C('gg', 620), dialogue=True)),
 dict(id='S07-SH07', dur=6, angle='ระดับสายตา', size='Medium Two-shot (Awkward silence)', move='กล้องนิ่งสนิท',
      pos='เสี่ยวเยว่กับน้องชายข้างพี่ชาย (พี่ชายเบลอกลาง)', action='เสี่ยวเยว่ชูสบู่ น้องชายชูถุงเท้า จ้องพี่ชายนิ่ง ๆ ไม่พูด',
      face='ทั้งสองหน้าตาย จ้องเขม็ง', line=None, sfx='เงียบ · นาฬิกาติ๊กต็อก', bgm='เงียบ 3 วินาที', trans='Cut',
      assets='CH-XY · CH-DD · PR-SOAP · PR-SOCKS',
      build=lambda: E.frame(table_scene({'xy': dict(hold=[(1, SOAP, -10, -110)], **gaze_to('xy', 'gg', 0.6)), 'dd': dict(chest=(SOCKS, -70, 0.5), **gaze_to('dd', 'gg', 0.6)),
                                         'gg': dict(expr='confused')}, focus=('xy', 'dd')), E.cam(1205, FY['xy'], 1000), E.tag(960, 90, 'เงียบ 3 วินาที'))),
 dict(id='S07-SH08', dur=4, angle='ระดับสายตา', size='Close-up', move='กล้องนิ่ง',
      pos='พี่ชายกลางเฟรม', action='ยกมือยอมแพ้ หัวเราะแห้ง ๆ', face='ยอมแพ้', line='S07-L05', sfx='–', bgm='เพลงกลับมาเบา ๆ',
      trans='Cut', assets='CH-GG สีหน้าเศร้า',
      build=lambda: E.frame(table_scene({'gg': dict(expr='sad', chest=(BEAR, -10, 0.55))}, focus=('gg',)), C('gg', 520), dialogue=True)),
 dict(id='S07-SH09', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณพ่อกลางเฟรม', action='คุณพ่อวางแก้ว พูดเรียบ ๆ อย่างใจดี', face='อบอุ่น', line='S07-L06', sfx='–',
      bgm='เพลงอบอุ่นช้าลง', trans='Cut', assets='CH-BB',
      build=lambda: E.frame(table_scene({'bb': dict(expr='happy', gaze=1)}, focus=('bb',)), C('bb', 760, dx=80), dialogue=True)),
 dict(id='S07-SH10', dur=8, angle='ระดับสายตา', size='Medium → Wide', move='ดึงกล้องออกช้า ๆ ให้เห็นทุกคน',
      pos='คุณแม่ซ้ายกลาง โอบไหล่คุณพ่อ · ทุกคนในวง', action='คุณแม่พูดแล้วมองทุกคน · ลูก ๆ ยิ้มตาม', face='ซึ้ง อบอุ่น',
      line='S07-L07', sfx='–', bgm='เพลงอบอุ่นถึงจุดซึ้ง', trans='Cut', assets='CH ทั้ง 5',
      build=lambda: E.frame(table_scene({c: dict(expr='happy') for c in SX}), E.cam(860, FY['mm'], 1000), E.arrow(1500, 110, 1820, 60, 'ดึงออก'), dialogue=True)),
 dict(id='S07-SH11', dur=4, angle='ระดับสายตา', size='Wide Shot', move='กล้องนิ่ง',
      pos='ทุกคนรอบโต๊ะ', action='เสียงกล่องกระดาษขยับ "กรอบแกรบ" ทุกคนหันขวาพร้อมกัน', face='สงสัย',
      line=None, sfx='เสียงกล่องกระดาษขยับ', bgm='เพลงหยุด', trans='Cut', assets='CH ทั้ง 5 · PR-CATBOX',
      build=lambda: E.frame(table_scene({c: dict(expr='confused', look=0.6, gaze=1) if c != 'xy' else dict(expr='confused', gaze=1) for c in SX}), (0, 60, 1920))),
 dict(id='S07-SH12', dur=4, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='ชี้ไปทางกล่องแมว', face='ตกใจดีใจ', line='S07-L08', sfx='–', bgm='เพลงน่ารัก (ไซโลโฟน)',
      trans='Cut', assets='CH-DD สีหน้าตกใจ',
      build=lambda: E.frame(table_scene({'dd': dict(expr='surprise', look=0.6, gaze=1)}, focus=('dd',)), C('dd', 560), dialogue=True)),
 dict(id='S07-SH13', dur=7, angle='มุมต่ำระดับแมว', size='Close-up (Reaction)', move='กล้องนิ่ง',
      pos='เดลต้าในกล่องกระดาษเต็มเฟรม', action='เดลต้านอนในกล่องอย่างสบาย ลืมตาข้างหนึ่ง ร้องเหมียวหนึ่งครั้ง แล้วหลับต่อ (แมวไม่พูด)',
      face='ง่วง พอใจ', line=None, sfx='เสียงแมวร้อง "เมี้ยว" 1 ครั้ง · เสียงกรน "ครืด" เบา ๆ', bgm='เพลงน่ารักเบา ๆ', trans='Cut',
      assets='CH-DT (ท่านั่งในกล่อง หลับตา) · PR-CATBOX · ตัวอักษร zZ',
      build=lambda: E.frame(table_scene(), (1480, 780, 440), E.zzz(1300, 330, 3))),
 dict(id='S07-SH14', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลางเฟรม', action='หัวเราะ มองเดลต้า', face='ดีใจ', line='S07-L09', sfx='–', bgm='เพลงน่ารัก',
      trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(table_scene({'xy': dict(expr='happy', gaze=1)}, focus=('xy',)), C('xy', 600), dialogue=True)),
 dict(id='S07-SH15', dur=6, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ถือมือถือ', action='คุณแม่ยกมือถือขึ้น เดินไปตั้งบนขาตั้งหน้าวง กดตั้งเวลา แล้วกลับมานั่ง', face='ดีใจ',
      line='S07-L10', sfx='เสียงกดปุ่ม "ติ๊ด"', bgm='เพลงสนุกขึ้น', trans='Cut', assets='CH-MM · PR-PHONE (ของคุณแม่)',
      build=lambda: E.frame(table_scene({'mm': dict(expr='happy', hold=[(1, pr.phone_new()[0], -6, -80)])}, focus=('mm',)), C('mm', 760), dialogue=True)),
 dict(id='S07-SH16', dur=6, angle='ระดับสายตา (หลังมือถือ)', size='Wide Shot (Over-the-phone)', move='Rack focus จากจอมือถือ (หน้า) ไปที่ครอบครัว (หลัง)',
      pos='มือถือบนขาตั้งเป็นฉากหน้าขนาดใหญ่ด้านขวา · ครอบครัวด้านหลังชูของขวัญ', action='ทุกคนขยับเข้าใกล้กัน ชูของขวัญของตัวเอง · จอมือถือนับถอยหลัง 3-2-1',
      face='ทุกคนยิ้ม', line=None, sfx='เสียงนับถอยหลังของมือถือ "ติ๊ด ติ๊ด ติ๊ด"', bgm='เพลงสนุก', trans='Cut',
      assets='PR-TRIPOD-PHONE (มุมหลัง + จอนับถอยหลัง) · CH ทั้ง 5 · ของขวัญทุกชิ้น',
      build=lambda: E.frame(photo_world() + E.item(TRIPOD, 1640, 1240, 3.2), (0, 0, 1920))),
 dict(id='S07-SH17', dur=5, angle='ระดับสายตา (มุมกล้องมือถือ)', size='Wide Group Shot', move='กล้องนิ่ง',
      pos='ทั้งครอบครัวเต็มเฟรม ชูของขวัญ · เดลต้าในกล่องหน้าขวา', action='ทุกคนนับพร้อมกันแล้วตะโกนอวยพร (ปากขยับทุกคน)',
      face='ทุกคนยิ้มกว้าง', line='S07-L11', sfx='–', bgm='เพลงเต็มวง', trans='Cut',
      assets='CH ทั้ง 5 + PR-SOAP · PR-LIPSTICK · PR-SOCKS · PR-BEAR · PR-DRILL · CH-DT',
      build=lambda: E.frame(photo_world(), (230, 230, 1460), dialogue=True)),
 dict(id='S07-SH18', dur=8, angle='ระดับสายตา', size='Freeze Frame', move='ภาพหยุดนิ่ง แล้วย่อเป็นรูปถ่ายขอบขาว เอียงเล็กน้อย',
      pos='รูปครอบครัวถือของขวัญ', action='แฟลชขาว → ภาพหยุด → กลายเป็นรูปถ่ายขอบขาว', face='ทุกคนยิ้ม',
      line=None, sfx='เสียงชัตเตอร์ "แชะ" + แฟลช', bgm='เพลงปิดท่อนอบอุ่น ค้างโน้ตสุดท้าย', trans='ซูมเบลอ + เสียงวูบ เข้า S08 (เปลี่ยนสถานที่)',
      assets='เฟรมจาก S07-SH17 · กรอบรูปถ่าย · แฟลช',
      build=lambda: E.frame(photo_world(), (0, 0, 1920), E.photo(E.frame(photo_world(), (230, 230, 1460))))),
])
