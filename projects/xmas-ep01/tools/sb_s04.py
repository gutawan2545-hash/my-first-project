"""Phase 05 storyboard, Scene 04 THE GIFT DRAW (04:10-05:20). Living room, Christmas night, five gifts under the tree."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import props as pr  # noqa: E402
from sb_s02 import family, POS, FY, C, look_at  # noqa: E402

LOTS = pr.lots()[0]
SLIP1 = pr.slip(1, folded=False)
KITTY = E.cat(1712, 806, 0.9, 'base', gaze=-0.6)
NUMS = [('一', 'yī'), ('二', 'èr'), ('三', 'sān'), ('四', 'sì'), ('五', 'wǔ')]
WHO = {1: ('xy', 'เสี่ยวเยว่', '小月'), 2: ('mm', 'คุณแม่', '妈妈'), 3: ('dd', 'น้องชาย', '弟弟'), 4: ('gg', 'พี่ชาย', '哥哥'), 5: ('bb', 'คุณพ่อ', '爸爸')}
GIFT_OF = {c: n for n, (c, _, _) in WHO.items()}

def fam(kw=None, focus=None, extra=''):
    return family(kw, extra=KITTY + extra, cat=False, under=True, focus=focus)

def holding(kw=None, **k):
    """Everyone holds the gift they drew (S04 end state)."""
    kw = kw or {}
    full = {}
    for c, n in GIFT_OF.items():
        m = pr.gift(n)[0]
        d = dict(chest=(m, 40 if n != 3 else 70, 0.55 if n == 3 else 0.8))
        d.update(kw.get(c, {}))
        full[c] = d
    return family(full, extra=KITTY, cat=False, under=False, **k)

def numbers_mg(hi=None):
    out = ''
    for i, (hz, py) in enumerate(NUMS):
        out += E.num_tile(250 + i * 300, 120, 220, hz, py, i + 1, hi == i + 1)
    return out

def results_mg():
    out = E.card(330, 70, 1260, 600, E.T(960, 140, 44, 'ผลการจับฉลาก', E.BURG, 'EP Thai Bold'))
    for i, (n, (c, th, hz)) in enumerate(WHO.items()):
        x = 400 + i * 230
        g, w, h = pr.gift(n)
        s = min(150 / w, 150 / h) * 0.9
        out += E.icon(g, x + 100, 360, s)
        out += E.num_tile(x + 40, 390, 120, NUMS[n - 1][0], NUMS[n - 1][1])
        out += E.T(x + 100, 560, 40, hz, E.PURP, 'EP Hanzi') + E.T(x + 100, 604, 28, th, E.INK, 'EP Thai Bold')
    out += E.T(960, 652, 24, 'กติกา: ถ้าจับได้ของขวัญของตัวเอง ให้จับใหม่', '#7b6a9a')
    return out

SHOTS = E.timed('04:10', [
 dict(id='S04-SH01', dur=6, angle='ระดับสายตา มองสูงเล็กน้อย', size='Wide Shot (Establishing)', move='ดันกล้องเข้าช้า ๆ จากต้นไม้',
      pos='ครอบครัวยืนเรียงกลางห้อง · กล่องของขวัญ 5 กล่องใต้ต้นไม้ · เดลต้านั่งข้างกล่อง', action='ทุกคนยืนล้อมต้นไม้ ไฟต้นไม้กะพริบ หิมะตกนอกหน้าต่าง · เดลต้าเงยมองกล่อง',
      face='ทุกคนตื่นเต้น', line=None, sfx='ไฟเตาผิง · กระดิ่งเบา ๆ', bgm='เพลงคริสต์มาสคืนวันจริง สดใสกว่า S02',
      trans='ซูมเบลอ + เสียงวูบ จาก S03 (เข้าเหตุการณ์สำคัญ)', assets='ENV-02 · CH ทั้ง 5 · CH-DT · PR-GIFT 1–5 ใต้ต้นไม้',
      build=lambda: E.frame(fam({c: dict(expr='happy', gaze=0.8) for c in POS}), (0, 0, 1920), E.endbox(200, 140, 1500))),
 dict(id='S04-SH02', dur=5, angle='ระดับสายตา', size='Wide Group Shot', move='กล้องนิ่ง · กระเด้งเล็กน้อยตอนตะโกน',
      pos='ทั้ง 5 คนเต็มเฟรม', action='ทุกคนชูมือพร้อมกัน ตะโกนอวยพร (ปากขยับทุกคน)', face='ทุกคนดีใจ',
      line='S04-L01', sfx='เสียงป๊อปพลุกระดาษ · ปาร์ตี้ฮอร์น', bgm='เพลงเต็มวง', trans='Cut', assets='CH ทั้ง 5 สีหน้าดีใจ · เศษกระดาษสี',
      build=lambda: E.frame(fam({c: dict(expr='happy') for c in POS}), E.cam(950, FY['mm'], 1500, 0.34), dialogue=True)),
 dict(id='S04-SH03', dur=6, angle='ระดับพื้น (มุมต่ำ)', size='Close-up (Insert) + Motion Graphic', move='แพนช้าไปตามกล่อง 5 กล่อง',
      pos='กล่องของขวัญใต้ต้นไม้', action='ตัวเลข 一 二 三 四 五 + พินอินเด้งขึ้นทีละตัวตามกล่อง (ไฮไลต์ทีละตัว)',
      face='–', line=None, sfx='เสียงระฆังเล็กทีละตัว 5 ครั้ง (ไล่โน้ตขึ้น)', bgm='เพลงเบาลงให้เสียงตัวเลข',
      trans='Cut', assets='PR-GIFT 1–5 · MG ตัวเลข 一–五',
      build=lambda: E.frame(fam(focus=('none',)), (1300, 560, 520), numbers_mg(1) + E.tag(960, 380, 'MG ขึ้นทีละตัว + เสียงอ่าน'))),
 dict(id='S04-SH04', dur=5, angle='ระดับสายตา', size='Medium Close-up', move='กล้องนิ่ง',
      pos='คุณแม่กลางเฟรม ถือโหลจับฉลาก', action='คุณแม่ชูโหลเขย่า กระดาษในโหลกระทบกัน', face='ยิ้มชวนลุ้น',
      line='S04-L02', sfx='เสียงเขย่ากระดาษในโหล', bgm='เพลงลุ้นเบา ๆ', trans='Cut', assets='CH-MM · PR-LOTS',
      build=lambda: E.frame(fam({'mm': dict(expr='happy', chest=(LOTS, -5, 1.15))}, focus=('mm',)), C('mm', 640), dialogue=True)),
 dict(id='S04-SH05', dur=4, angle='มุมต่ำเล็กน้อย', size='Medium Close-up', move='กล้องนิ่ง',
      pos='น้องชายกลางเฟรม', action='กระโดดชูกำปั้น', face='ดีใจสุด ๆ', line='S04-L03', sfx='"ฮึบ!"', bgm='เพลงลุ้น',
      trans='Cut', assets='CH-DD สีหน้าดีใจ',
      build=lambda: E.frame(fam({'dd': dict(expr='happy', **look_at('dd', 'mm', 0.4))}, focus=('dd',)), C('dd', 560), dialogue=True)),
 dict(id='S04-SH06', dur=4, angle='ระดับสายตา', size='Medium Shot', move='กล้องนิ่ง',
      pos='คุณแม่ซ้าย ถือโหล · คุณพ่อเบลอซ้ายสุด', action='คุณแม่ยื่นโหลออกมากลางวง มองหน้าทุกคน', face='ยิ้ม',
      line='S04-L04', sfx='–', bgm='เพลงลุ้น', trans='Cut', assets='CH-MM · PR-LOTS',
      build=lambda: E.frame(fam({'mm': dict(expr='happy', gaze=1, chest=(LOTS, -5, 1.15))}, focus=('mm',)), E.cam(860, FY['mm'], 840), dialogue=True)),
 dict(id='S04-SH07', dur=6, angle='ระดับสายตา', size='Medium Two-shot', move='กล้องนิ่ง',
      pos='เสี่ยวเยว่กลาง ยกมือสูง · พี่ชายเบลอขวา', action='เสี่ยวเยว่ยกมือแข่งกับน้องชาย กระโดดเบา ๆ', face='ดีใจ รีบร้อน',
      line='S04-L05', sfx='–', bgm='เพลงลุ้น', trans='Cut', assets='CH-XY สีหน้าดีใจ',
      build=lambda: E.frame(fam({'xy': dict(expr='happy', gaze=-1), 'dd': dict(expr='happy', gaze=-1)}, focus=('xy',)), C('xy', 760), dialogue=True)),
 dict(id='S04-SH08', dur=4, angle='มองลงในโหล', size='Extreme Close-up (Insert มือ)', move='กล้องนิ่ง',
      pos='มือเสี่ยวเยว่ในโหล', action='มือล้วงลงไปคลำ หยิบกระดาษพับขึ้นมาหนึ่งใบ', face='–', line=None,
      sfx='กลองรัว (Drumroll)', bgm='เพลงหยุด ใช้กลองรัวแทน', trans='Cut', assets='PR-LOTS · PR-SLIP',
      build=lambda: E.frame(fam({'mm': dict(chest=(LOTS, -5, 1.15))}), E.cam(POS['mm'], FY['mm'] + 190, 300, 0.5))),
 dict(id='S04-SH09', dur=6, angle='ระดับสายตา', size='Medium Close-up + Motion Graphic', move='ดันกล้องเข้าเล็กน้อย',
      pos='เสี่ยวเยว่กลางเฟรม ชูกระดาษเลข 1', action='คลี่กระดาษ ชูเลข 1 ให้ทุกคนดู · การ์ด 一 · yī เด้งเข้าข้างตัว', face='ดีใจมาก',
      line='S04-L06', sfx='"ปิ๊ง!" ตอนเปิดกระดาษ · เสียงเชียร์', bgm='เพลงกลับมา', trans='Cut', assets='CH-XY · PR-SLIP 1 · MG 一',
      build=lambda: E.frame(fam({'xy': dict(expr='happy', hold=[(1, SLIP1, -10, -110)])}, focus=('xy',)), E.cam(POS['xy'] + 160, FY['xy'], 760),
                            E.num_tile(1470, 140, 300, '一', 'yī', 1, True), dialogue=True)),
 dict(id='S04-SH10', dur=16, angle='–', size='Montage + Motion Graphic', move='ตัดสลับเร็ว: แต่ละคนจับฉลาก (คนละ 2 วินาที) แล้วกราฟิกสรุปผลเลื่อนเข้า',
      pos='กราฟิกเต็มจอ ฉากห้องนั่งเล่นเบลอด้านหลัง', action='คุณแม่ได้ 2 · น้องชายได้ 3 · พี่ชายได้ 4 · คุณพ่อได้ 5 (ไม่มีใครได้ของตัวเอง) · กราฟิกสรุปพร้อมตัวเลขจีน',
      face='แต่ละคนดีใจตอนได้เลข · พี่ชายแอบยิ้มตอนเสี่ยวเยว่ได้เลข 1', line=None,
      sfx='เสียงเปิดกระดาษ + "ปิ๊ง" คนละครั้ง', bgm='เพลงสนุกจังหวะเร็ว', trans='Cut ต่อเนื่อง (Montage)',
      assets='CH ทั้ง 5 · PR-LOTS · PR-SLIP · PR-GIFT 1–5 · MG ตารางผล',
      build=lambda: E.frame('<g filter="url(#dof)">' + fam() + '</g>', (0, 0, 1920), results_mg())),
 dict(id='S04-SH11', dur=8, angle='ระดับสายตา', size='Wide Shot', move='ดึงกล้องออกช้า ๆ',
      pos='ทุกคนถือกล่องของขวัญของตัวเอง', action='ทุกคนเขย่ากล่องฟังเสียง · พี่ชายเหลือบมองกล่องเลข 1 ของเสี่ยวเยว่ ยิ้มมุมปาก', face='ทุกคนตื่นเต้น · พี่ชาย smug',
      line=None, sfx='เสียงเขย่ากล่องหลายแบบ', bgm='เพลงจบท่อน ค้างโน้ตลุ้น', trans='Cut', assets='CH ทั้ง 5 · PR-GIFT 1–5 · CH-DT',
      build=lambda: E.frame(holding({'gg': dict(expr='smug', gaze=-1), 'xy': dict(expr='happy'), 'mm': dict(expr='happy'), 'dd': dict(expr='happy')}),
                            (130, 120, 1660), E.arrow(1000, 130, 1300, 130, 'ดึงออก'))),
])
