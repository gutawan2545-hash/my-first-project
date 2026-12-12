"""EP01 我的家 (My Family) — storyboard for Odd Learn Chinese.

Every frame is native SVG: one living-room "world" (1280 x 720) with the Phase 02 characters placed in it,
and each shot is a camera (a 16:9 viewBox) on that world. Poses are made by rotating the characters' own
rig groups (data-pivot), the same way the animation rig will move them. Subtitles and vocabulary cards
are an overlay in frame coordinates (640 x 360).
"""
import re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "design_options"))
import family_v2 as V
from family_v2 import blob, ln, P, cel, f

FLOOR = 652
S = 0.9
FW, FH = 640, 360

FN = {k: fn for k, *_, fn in V.CHARS}
_n = [0]


def uid(k):
    _n[0] += 1
    return f"{k}{_n[0]}"


def pose(svg, p, rot):
    for name, a in rot.items():
        pat = re.compile(rf'id="{re.escape(p)}-{re.escape(name)}" data-pivot="([-\d.]+),([-\d.]+)"')
        svg, k = pat.subn(lambda m: f'{m.group(0)} transform="rotate({a} {m.group(1)} {m.group(2)})"', svg, count=1)
        assert k, (p, name)
    return svg


def put(key, x, rot=None, s=S, floor=FLOOR, flip=False):
    p = uid(key)
    svg = FN[key](p)
    if rot:
        svg = pose(svg, p, rot)
    shadow = f'<ellipse cx="{x}" cy="{floor+2}" rx="{f(62*s)}" ry="{f(9*s)}" fill="#3a2428" opacity="0.14"/>'
    fl = f" translate(300 0) scale(-1 1)" if flip else ""
    return shadow + f'<g transform="translate({f(x-150*s)} {f(floor-580*s)}) scale({s}){fl}">{svg}</g>'


# ------------------------------------------------------------------ the living room (world 1280 x 720)

def room():
    o = []
    o.append('<rect x="0" y="0" width="1280" height="720" fill="#f4e8da"/>')
    # soft wall lighting from the window: flat plates, no gradient
    o.append(P(blob([(0, 0, 1), (420, 0, 1), (560, 640, 1), (0, 640, 1)]), "#f8efe4"))
    # wainscot + baseboard
    o.append('<rect x="0" y="470" width="1280" height="180" fill="#ead9c6"/><rect x="0" y="466" width="1280" height="8" fill="#dcc6ae"/>')
    o.append("".join(f'<rect x="{x}" y="494" width="132" height="130" rx="6" fill="none" stroke="#dcc6ae" stroke-width="3"/>' for x in range(28, 1280, 160)))
    o.append('<rect x="0" y="636" width="1280" height="16" fill="#c9ad90"/>')
    # wooden floor
    o.append('<rect x="0" y="652" width="1280" height="68" fill="#c99f7a"/>')
    o.append("".join(ln(f"M 0,{y} L 1280,{y}", 1.6, "#b88c68") for y in (672, 696)))
    o.append("".join(ln(f"M {x},{652 if i % 2 else 672} l 0,20", 1.4, "#b88c68") for i, x in enumerate(range(40, 1280, 110))))
    # rug
    o.append(P(blob([(330, 668), (640, 656), (950, 668), (990, 694), (640, 712), (290, 694)]), "#a8324f"))
    o.append(ln(blob([(350, 671), (640, 661), (930, 671), (962, 692), (640, 706), (318, 692)]), 2, "#f1e4d2", 0.9, "6 5"))
    # window with curtains (left)
    o.append('<rect x="96" y="128" width="236" height="300" rx="8" fill="#fbf6ef"/>')
    o.append('<rect x="110" y="142" width="208" height="272" fill="#cfe3ea"/>')
    o.append(P(blob([(130, 220), (150, 204), (176, 210), (196, 198), (222, 212), (214, 228), (138, 230)]), "#f5fafb"))
    o.append(P(blob([(240, 300), (258, 290), (280, 296), (300, 290), (306, 306), (246, 310)]), "#f5fafb"))
    o.append('<rect x="210" y="142" width="8" height="272" fill="#fbf6ef"/><rect x="110" y="272" width="208" height="8" fill="#fbf6ef"/>')
    for s, x in ((-1, 96), (1, 332)):
        cur = blob([(x - s * 6, 110, 1), (x + s * 26, 110, 1), (x + s * 20, 260), (x + s * 34, 440), (x + s * 10, 452), (x - s * 14, 440), (x - s * 4, 260)])
        o.append(cel("rm", cur, dict(b="#8e1f3e", s="#6f1730", l="#a8324f"), extra=P(blob([(x + s * 8, 130, 1), (x + s * 12, 300), (x + s * 18, 440, 1), (x + s * 8, 440)]), "#6f1730", 0.7)))
    o.append('<rect x="70" y="104" width="290" height="10" rx="5" fill="#7a5a40"/>')
    # potted plant by the window
    o.append(cel("rm", blob([(352, 600, 1), (412, 600, 1), (406, 650), (358, 650)]), dict(b="#d98a5f", s="#b86f48", l="#e9a379")))
    for a, b_, c in ((382, 604, -40), (382, 604, 0), (382, 604, 40), (382, 604, -15), (382, 604, 20)):
        tip = (a + c * 1.4, 470 + abs(c) * 1.2)
        o.append(cel("rm", blob([(a, b_, 1), (a + c * 0.6 - 12, (b_ + tip[1]) / 2), tip + (1,), (a + c * 0.6 + 12, (b_ + tip[1]) / 2)]), dict(b="#6d8f5c", s="#56744a", l="#86a873")))
    # framed calligraphy 家
    o.append(cel("rm", blob([(560, 120, 1), (720, 120, 1), (720, 310, 1), (560, 310, 1)]), dict(b="#7a5a40", s="#5e4331", l="#93714f")))
    o.append('<rect x="574" y="134" width="132" height="162" fill="#fbf3e6"/>')
    o.append('<text x="640" y="248" text-anchor="middle" font-size="92" font-family="Noto Serif SC,Noto Sans SC,serif" font-weight="700" fill="#8e1f3e">家</text>')
    o.append('<rect x="618" y="268" width="14" height="14" fill="#c0392b" opacity="0.85"/>')
    # sofa (right)
    so = dict(b="#8e2440", s="#6e1a31", l="#a83752")
    o.append(cel("rm", blob([(860, 430), (1180, 430), (1196, 470), (1196, 600), (844, 600), (844, 470)]), so))
    o.append(cel("rm", blob([(836, 520), (1204, 520), (1210, 612, 1), (830, 612, 1)]), so, extra=ln("M 1020,524 L 1020,606", 2, "#6e1a31")))
    for x in (830, 1180):
        o.append(cel("rm", blob([(x, 470), (x + 34, 470), (x + 38, 620, 1), (x - 4, 620, 1)]), so))
    o.append(cel("rm", blob([(890, 462), (960, 456), (968, 516), (896, 520)]), dict(b="#f1e4d2", s="#dcc8b0", l="#faf2e6")))
    o.append('<rect x="850" y="612" width="12" height="20" fill="#5e4331"/><rect x="1178" y="612" width="12" height="20" fill="#5e4331"/>')
    # floor lamp
    o.append('<rect x="1226" y="300" width="6" height="340" fill="#5e4331"/><rect x="1206" y="636" width="46" height="8" rx="4" fill="#5e4331"/>')
    o.append(cel("rm", blob([(1196, 300, 1), (1262, 300, 1), (1250, 250), (1208, 250)]), dict(b="#f6ebdc", s="#ddc9b5", l="#fffaf2")))
    # wall clock
    o.append('<circle cx="470" cy="180" r="34" fill="#fbf6ef" stroke="#7a5a40" stroke-width="6"/>' + ln("M 470,180 L 470,160 M 470,180 L 484,186", 3, "#2b2027"))
    return "".join(o)


ROOM = room()


# ------------------------------------------------------------------ overlays (frame coordinates 640 x 360)

def subtitle(zh, py, th):
    return (f'<rect x="70" y="282" width="500" height="68" rx="14" fill="#fffaf3" opacity="0.94"/>'
            f'<rect x="70" y="282" width="500" height="68" rx="14" fill="none" stroke="#8e1f3e" stroke-width="1.6"/>'
            f'<text x="320" y="306" text-anchor="middle" class="t-zh">{zh}</text>'
            f'<text x="320" y="324" text-anchor="middle" class="t-py">{py}</text>'
            f'<text x="320" y="341" text-anchor="middle" class="t-th">{th}</text>')


def vocab(zh, py, th, x=478, y=18):
    return (f'<g transform="translate({x} {y})"><rect width="146" height="76" rx="12" fill="#fffaf3"/>'
            f'<rect width="146" height="76" rx="12" fill="none" stroke="#8e1f3e" stroke-width="2"/>'
            f'<rect width="146" height="18" rx="9" fill="#8e1f3e"/><rect y="9" width="146" height="9" fill="#8e1f3e"/>'
            f'<text x="73" y="13" text-anchor="middle" class="t-tag">คำศัพท์ · 生词</text>'
            f'<text x="73" y="46" text-anchor="middle" class="t-vz">{zh}</text>'
            f'<text x="73" y="61" text-anchor="middle" class="t-vp">{py}</text>'
            f'<text x="73" y="72" text-anchor="middle" class="t-vt">{th}</text></g>')


def speaker(name, x=16, y=16):
    w = 12 + len(name) * 9
    return f'<g transform="translate({x} {y})"><rect width="{w}" height="22" rx="11" fill="#2b2027" opacity="0.82"/><text x="{w/2}" y="15" text-anchor="middle" class="t-sp">{name}</text></g>'


def frame(cam, world, overlay=""):
    x, y, w = cam
    h = w * 9 / 16
    return (f'<svg viewBox="0 0 {FW} {FH}" xmlns="http://www.w3.org/2000/svg" class="frame">'
            f'<svg x="0" y="0" width="{FW}" height="{FH}" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}" preserveAspectRatio="xMidYMid slice">{ROOM}{world}</svg>'
            f'{overlay}</svg>')


def motion_lines(x, y, n=4, dx=40):
    return "".join(ln(f"M {x+10},{y+i*22} l {dx},0", 4, "#ffffff", 0.9) for i in range(n))


# ------------------------------------------------------------------ poses

WAVE_R = {"arm-R": -122, "elbow-R": -42}
WAVE_L = {"arm-L": 122, "elbow-L": 42}
SHOW_L = {"arm-L": 58, "elbow-L": 12}
SHOW_R = {"arm-R": -58, "elbow-R": -12}
OPEN = {"arm-L": 28, "arm-R": -28}

SHOTS = []


def shot(num, kind, dur, cam, world, overlay, action, lines, sfx, extra=""):
    SHOTS.append(dict(num=num, kind=kind, dur=dur, svg=frame(cam, world, overlay), action=action, lines=lines, sfx=sfx, extra=extra))


# 1
shot(1, "Wide Shot · ห้องนั่งเล่น", "4.0s", (0, 0, 1280),
     put("ruoxi", 640, WAVE_R),
     subtitle("大家好！我是林若曦。", "Dàjiā hǎo! Wǒ shì Lín Ruòxī.", "สวัสดีทุกคน ฉันชื่อหลินรั่วซีค่ะ") + speaker("林若曦 รั่วซี"),
     "เปิดเรื่องที่ห้องนั่งเล่นตอนกลางวัน แสงจากหน้าต่างซ้าย รั่วซียืนกลางพรม โบกมือทักกล้อง กล้องค่อย ๆ ดันเข้าช้า ๆ",
     [("林若曦", "大家好！我是林若曦。", "Dàjiā hǎo! Wǒ shì Lín Ruòxī.", "สวัสดีทุกคน ฉันชื่อหลินรั่วซีค่ะ")],
     "เพลงเปิดเบา ๆ อบอุ่น (Ukulele/Guzheng) · เสียงนกนอกหน้าต่าง")
# 2
shot(2, "Medium Shot · รั่วซี", "4.5s", (370, 215, 540),
     put("ruoxi", 640, {"arm-R": -24, "arm-L": 24, "head": -4}),
     subtitle("今天我介绍我的家人。", "Jīntiān wǒ jièshào wǒ de jiārén.", "วันนี้ฉันจะแนะนำครอบครัวของฉันนะ") + vocab("家人", "jiārén", "ครอบครัว / คนในบ้าน") + speaker("林若曦 รั่วซี"),
     "ตัดเข้า Medium Shot รั่วซีเอียงหัวนิดหนึ่ง กางมือเล็กน้อย การ์ดคำศัพท์ 家人 เด้งขึ้นมุมขวาบน",
     [("林若曦", "今天我介绍我的家人。", "Jīntiān wǒ jièshào wǒ de jiārén.", "วันนี้ฉันจะแนะนำครอบครัวของฉันนะ")],
     "เสียง pop เบา ๆ ตอนการ์ดคำศัพท์ขึ้น")
# 3
shot(3, "Two Shot · รั่วซี + คุณพ่อ (ริมหน้าต่าง)", "4.0s", (120, 200, 720),
     put("dad", 330) + put("ruoxi", 600, SHOW_L),
     subtitle("这是我爸爸。", "Zhè shì wǒ bàba.", "นี่คือพ่อของฉัน") + vocab("爸爸", "bàba", "พ่อ") + speaker("林若曦 รั่วซี"),
     "แพนตามรั่วซีเดินไปทางหน้าต่าง หยุดข้างคุณพ่อ รั่วซีผายมือไปทางพ่อ คุณพ่อหันมามองยิ้ม ๆ (คนฟังมีปฏิกิริยา)",
     [("林若曦", "这是我爸爸。", "Zhè shì wǒ bàba.", "นี่คือพ่อของฉัน")],
     "เสียงฝีเท้าเบา ๆ บนพื้นไม้")
# 4
shot(4, "Medium Shot · คุณพ่อ", "3.0s", (40, 150, 580),
     put("dad", 330, WAVE_R),
     subtitle("你们好！", "Nǐmen hǎo!", "สวัสดีทุกคน") + speaker("林志远 คุณพ่อ"),
     "ตัดไปที่คุณพ่อ (กล้องอยู่ที่คนพูด) พ่อยกมือโบกอย่างใจดี ยิ้มใต้หนวด",
     [("林志远", "你们好！", "Nǐmen hǎo!", "สวัสดีทุกคน")],
     "เสียงพากย์ผู้ชายวัยกลางคน น้ำเสียงอบอุ่น")
# 5
shot(5, "Two Shot · รั่วซี + คุณแม่", "4.0s", (280, 200, 720),
     put("mom", 470) + put("ruoxi", 760, SHOW_L),
     subtitle("这是我妈妈。", "Zhè shì wǒ māma.", "นี่คือแม่ของฉัน") + vocab("妈妈", "māma", "แม่") + speaker("林若曦 รั่วซี"),
     "รั่วซีเดินมาหาคุณแม่ที่ยืนกลางห้องใต้กรอบอักษร 家 ผายมือแนะนำ แม่ยิ้มรับ",
     [("林若曦", "这是我妈妈。", "Zhè shì wǒ māma.", "นี่คือแม่ของฉัน")],
     "เพลงพื้นหลังเดิมต่อเนื่อง")
# 6
shot(6, "Medium Shot · คุณแม่", "3.0s", (180, 215, 580),
     put("mom", 470, OPEN),
     subtitle("欢迎你们！", "Huānyíng nǐmen!", "ยินดีต้อนรับนะจ๊ะ") + vocab("欢迎", "huānyíng", "ยินดีต้อนรับ") + speaker("苏婉晴 คุณแม่"),
     "ตัดไปที่คุณแม่ กางแขนเล็กน้อยต้อนรับคนดู",
     [("苏婉晴", "欢迎你们！", "Huānyíng nǐmen!", "ยินดีต้อนรับนะจ๊ะ")],
     "เสียงพากย์ผู้หญิง นุ่ม อบอุ่น")
# 7
shot(7, "Two Shot · รั่วซี + พี่ชาย (หน้าโซฟา)", "4.0s", (500, 196, 720),
     put("ruoxi", 700, SHOW_R) + put("bro", 960),
     subtitle("这是我哥哥。", "Zhè shì wǒ gēge.", "นี่คือพี่ชายของฉัน") + vocab("哥哥", "gēge", "พี่ชาย") + speaker("林若曦 รั่วซี"),
     "รั่วซีหันไปทางโซฟา พี่ชายยืนอยู่หน้าโซฟา รั่วซีผายมือขวาไปทางพี่",
     [("林若曦", "这是我哥哥。", "Zhè shì wǒ gēge.", "นี่คือพี่ชายของฉัน")],
     "—")
# 8
shot(8, "Close-up · พี่ชาย", "2.5s", (745, 245, 430),
     put("bro", 960, {"head": 6, "arm-R": -10}),
     subtitle("嗨。", "Hāi.", "หวัดดี") + speaker("林宇辰 พี่ชาย"),
     "ตัดเป็นภาพใกล้ พี่ชายเอียงหัวนิด ๆ ตาปรือ ยิ้มมุมปาก ทักสั้น ๆ แบบคูล ๆ",
     [("林宇辰", "嗨。", "Hāi.", "หวัดดี")],
     "เว้นจังหวะเงียบครึ่งวินาทีก่อนพูด (มุกบุคลิกนิ่ง)")
# 9
shot(9, "Wide Shot · น้องชายวิ่งเข้าฉาก", "3.0s", (300, 150, 980),
     put("ruoxi", 640, {"head": 5}) + put("kid", 1000, {"leg-L": 18, "leg-R": -14, "arm-L": -22, "arm-R": -30, "head": -6}) + motion_lines(1080, 470, 4, 60),
     subtitle("姐姐！", "Jiějie!", "พี่สาว!") + vocab("姐姐", "jiějie", "พี่สาว") + speaker("林小宇 น้องชาย"),
     "น้องชายวิ่งเข้าเฟรมจากขอบขวา (เข้าเฟรมแบบเดินหรือวิ่งเข้า ไม่โผล่ขึ้นมาเฉย ๆ) ตะโกนเรียกพี่สาว รั่วซีหันไปมอง",
     [("林小宇", "姐姐！", "Jiějie!", "พี่สาว!")],
     "เสียงฝีเท้าวิ่งเร็ว ๆ · เสียงวูบสั้น")
# 10
shot(10, "Two Shot · รั่วซี + น้องชาย", "4.0s", (440, 240, 600),
     put("ruoxi", 640, SHOW_R) + put("kid", 840, WAVE_R),
     subtitle("这是我弟弟。", "Zhè shì wǒ dìdi.", "นี่คือน้องชายของฉัน") + vocab("弟弟", "dìdi", "น้องชาย") + speaker("林若曦 รั่วซี"),
     "รั่วซีแนะนำน้องชาย น้องยกมือโบกอย่างซน ยิ้มฟันหลอ",
     [("林若曦", "这是我弟弟。", "Zhè shì wǒ dìdi.", "นี่คือน้องชายของฉัน")],
     "เสียงหัวเราะคิกคักของเด็ก")
# 11
shot(11, "Low Angle (ระดับแมว) · เดลต้า", "3.5s", (500, 500, 290),
     put("delta", 640, {"tail": -6, "head": 4}, floor=FLOOR + 30) + put("ruoxi", 790, s=0.9),
     subtitle("还有它——德尔塔！ 喵～", "Hái yǒu tā — Délètǎ!  Miāo~", "แล้วก็เจ้านี่ เดลต้า!  เมี้ยว~") + vocab("猫", "māo", "แมว") + speaker("林若曦 + 德尔塔"),
     "กล้องลดลงระดับแมว เห็นขารั่วซีเป็นฉากหน้าด้านขวา เดลต้านั่งบนพรม เงยหน้า ตาปรือ ร้องเมี้ยวตอบ (แมวไม่พูดภาษาคน)",
     [("林若曦", "还有它——德尔塔！", "Hái yǒu tā — Délètǎ!", "แล้วก็เจ้านี่ เดลต้า!"), ("德尔塔", "喵～", "miāo~", "(เสียงแมวร้อง)")],
     "เสียงแมวร้องเมี้ยวจริง · กระดิ่งกรุ๊งกริ๊ง")
# 12
fam = (put("dad", 250, WAVE_R) + put("mom", 420, OPEN) + put("bro", 860, {"head": 4}) + put("kid", 1030, WAVE_L)
       + put("ruoxi", 640, WAVE_R) + put("delta", 745, floor=FLOOR + 40, s=0.95))
shot(12, "Wide Shot · ทั้งครอบครัว", "4.5s", (90, 110, 1100),
     fam,
     subtitle("我们是一家人！", "Wǒmen shì yì jiā rén!", "พวกเราคือครอบครัวเดียวกัน!") + vocab("一家人", "yì jiā rén", "ครอบครัวเดียวกัน") + speaker("ทุกคน"),
     "ทุกคนมายืนรวมกันหน้ากรอบอักษร 家 โบกมือพร้อมกัน เดลต้านั่งด้านหน้า กล้องถอยออกช้า ๆ",
     [("全家", "我们是一家人！", "Wǒmen shì yì jiā rén!", "พวกเราคือครอบครัวเดียวกัน!")],
     "เพลงขึ้นเต็ม จบวลี · เสียงกระดิ่งแมว")


# 13 vocabulary recap card
def recap():
    words = [("爸爸", "bàba", "พ่อ"), ("妈妈", "māma", "แม่"), ("哥哥", "gēge", "พี่ชาย"), ("姐姐", "jiějie", "พี่สาว"), ("弟弟", "dìdi", "น้องชาย"), ("猫", "māo", "แมว")]
    o = '<rect width="640" height="360" fill="#f6ecdf"/><rect x="0" y="0" width="640" height="54" fill="#8e1f3e"/>'
    o += '<text x="320" y="36" text-anchor="middle" class="t-title">ทบทวนคำศัพท์ · 复习生词</text>'
    for i, (zh, py, th) in enumerate(words):
        x, y = 40 + (i % 3) * 192, 76 + (i // 3) * 132
        o += (f'<rect x="{x}" y="{y}" width="176" height="116" rx="14" fill="#fffaf3" stroke="#8e1f3e" stroke-width="2"/>'
              f'<text x="{x+88}" y="{y+56}" text-anchor="middle" class="t-big">{zh}</text>'
              f'<text x="{x+88}" y="{y+82}" text-anchor="middle" class="t-bpy">{py}</text>'
              f'<text x="{x+88}" y="{y+102}" text-anchor="middle" class="t-bth">{th}</text>')
    return f'<svg viewBox="0 0 640 360" xmlns="http://www.w3.org/2000/svg" class="frame">{o}</svg>'


def quiz():
    o = '<rect width="640" height="360" fill="#f6ecdf"/><rect x="0" y="0" width="640" height="54" fill="#8e1f3e"/>'
    o += '<text x="320" y="36" text-anchor="middle" class="t-title">ทายหน่อย! · 小测验</text>'
    o += '<text x="300" y="112" text-anchor="middle" class="t-q">「弟弟 dìdi」 แปลว่าอะไร?</text>'
    for i, (lab, txt) in enumerate((("A", "พี่ชาย"), ("B", "น้องชาย"))):
        x = 70 + i * 250
        hi = i == 0
        o += (f'<rect x="{x}" y="150" width="210" height="76" rx="16" fill="{"#fff3df" if hi else "#fffaf3"}" stroke="#8e1f3e" stroke-width="{4 if hi else 2}"/>'
              f'<circle cx="{x+40}" cy="188" r="22" fill="#8e1f3e"/><text x="{x+40}" y="196" text-anchor="middle" class="t-ab">{lab}</text>'
              f'<text x="{x+128}" y="197" text-anchor="middle" class="t-opt">{txt}</text>')
    o += '<text x="300" y="270" text-anchor="middle" class="t-bth">ตอบในคอมเมนต์ได้เลย!</text>'
    kid = put("kid", 0, WAVE_R, s=0.5, floor=0)
    o += f'<g transform="translate(570 352)">{kid}</g>'
    return f'<svg viewBox="0 0 640 360" xmlns="http://www.w3.org/2000/svg" class="frame">{o}</svg>'


SHOTS.append(dict(num=13, kind="การ์ดทบทวนคำศัพท์", dur="5.0s", svg=recap(),
                  action="การ์ดรวม 6 คำ แต่ละช่องเด้งขึ้นทีละใบตามจังหวะเสียงอ่าน", sfx="เสียงอ่านคำศัพท์ช้า ๆ คำละครั้ง (เสียงรั่วซี) · เสียง pop ทุกใบ",
                  lines=[("林若曦", "爸爸、妈妈、哥哥、姐姐、弟弟、猫！", "bàba, māma, gēge, jiějie, dìdi, māo!", "อ่านทวนทีละคำ")], extra=""))
SHOTS.append(dict(num=14, kind="การ์ดคำถาม A/B", dur="5.0s", svg=quiz(),
                  action="ไฮไลต์เลื่อนสลับ A ↔ B ช้า ๆ เหมือนเลือกคำตอบในเกม ไม่เฉลย น้องชายโผล่มุมขวาล่างโบกมือ",
                  sfx="เสียงคลิก UI สั้น ๆ ทุกครั้งที่สลับ",
                  lines=[("林若曦", "弟弟是什么意思？", "Dìdi shì shénme yìsi?", "คำว่า dìdi แปลว่าอะไรนะ?")], extra=""))

CSS = """
body{margin:0;background:#fff;color:#2b2027;font-family:"IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif}
main{max-width:1240px;margin:0 auto;padding:28px 20px 56px}
h1{font-size:22px;margin:0 0 4px;color:#8e1f3e} .sub{margin:0 0 6px;color:#6b5b62;font-size:14px;line-height:1.6}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:26px;margin-top:22px}
.card{border:1px solid #eee2da;border-radius:14px;overflow:hidden;background:#fffdfb}
svg.frame{display:block;width:100%;height:auto}
.meta{padding:12px 14px 14px;font-size:13px;line-height:1.6}
.hd{display:flex;gap:8px;align-items:center;margin-bottom:6px}
.no{background:#8e1f3e;color:#fff;border-radius:8px;padding:1px 9px;font-weight:700}
.kind{font-weight:700} .dur{margin-left:auto;color:#8a7a80}
.lab{color:#8e1f3e;font-weight:700}
.line{margin:2px 0} .zh{font-family:"Noto Sans SC",sans-serif;font-weight:700} .py{color:#8e1f3e} .th{color:#5a4a50}
.t-zh{font:700 19px "Noto Sans SC",sans-serif;fill:#2b2027} .t-py{font:500 11.5px system-ui,sans-serif;fill:#8e1f3e}
.t-th{font:12px "IBM Plex Sans Thai","Noto Sans Thai",sans-serif;fill:#5a4a50}
.t-tag{font:700 10px "IBM Plex Sans Thai",sans-serif;fill:#fff} .t-vz{font:700 22px "Noto Sans SC",sans-serif;fill:#8e1f3e}
.t-vp{font:600 11px system-ui,sans-serif;fill:#2b2027} .t-vt{font:9.5px "IBM Plex Sans Thai",sans-serif;fill:#5a4a50}
.t-sp{font:600 11px "IBM Plex Sans Thai","Noto Sans SC",sans-serif;fill:#fff}
.t-title{font:700 20px "IBM Plex Sans Thai","Noto Sans SC",sans-serif;fill:#fff}
.t-big{font:700 40px "Noto Sans SC",sans-serif;fill:#8e1f3e} .t-bpy{font:600 15px system-ui,sans-serif;fill:#2b2027} .t-bth{font:14px "IBM Plex Sans Thai",sans-serif;fill:#5a4a50}
.t-q{font:700 22px "IBM Plex Sans Thai","Noto Sans SC",sans-serif;fill:#2b2027} .t-ab{font:700 22px system-ui,sans-serif;fill:#fff} .t-opt{font:700 22px "IBM Plex Sans Thai",sans-serif;fill:#2b2027}
table{border-collapse:collapse;font-size:13px;margin-top:8px} td,th{border:1px solid #eee2da;padding:5px 10px;text-align:left}
"""


def page():
    total = sum(float(s["dur"][:-1]) for s in SHOTS)
    cards = ""
    for s in SHOTS:
        lines = "".join(f'<div class="line"><b>{sp}</b>：<span class="zh">{zh}</span> · <span class="py">{py}</span> · <span class="th">{th}</span></div>' for sp, zh, py, th in s["lines"])
        cards += (f'<div class="card">{s["svg"]}<div class="meta"><div class="hd"><span class="no">{s["num"]:02d}</span><span class="kind">{s["kind"]}</span><span class="dur">{s["dur"]}</span></div>'
                  f'<div><span class="lab">ภาพ/การกระทำ:</span> {s["action"]}</div><div class="lab" style="margin-top:4px">บทพูด:</div>{lines}'
                  f'<div style="margin-top:4px"><span class="lab">เสียง/ดนตรี:</span> {s["sfx"]}</div></div></div>')
    return f"""<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="claude:search" content="Odd Learn Chinese EP01 我的家 My Family storyboard with the Lin family, 14 shots, vocabulary bàba māma gēge jiějie dìdi māo">
<title>EP01 我的家 · Storyboard</title><style>{CSS}</style></head><body><main>
<h1>Odd Learn Chinese · EP01 我的家 (บ้านของฉัน) — Storyboard</h1>
<p class="sub">14 ช็อต · ยาวรวมราว {total:.0f} วินาที · เฟรม 16:9 · Native SVG ทั้งหมด ตัวละครชุด Phase 02 ท่าทางทำจากการหมุนข้อต่อ rig จริงของตัวละคร ·
แมวเดลต้าใช้ Option A ชั่วคราว (ยังรอเลือก) · เป้าหมายการเรียน: คำเรียกคนในครอบครัวระดับ HSK1 และประโยค 这是我… (นี่คือ…ของฉัน)</p>
<table><tr><th>คำศัพท์</th><td>家人 jiārén · 爸爸 bàba · 妈妈 māma · 哥哥 gēge · 姐姐 jiějie · 弟弟 dìdi · 猫 māo · 欢迎 huānyíng · 一家人 yì jiā rén</td></tr>
<tr><th>รูปประโยค</th><td>这是我 + คน (Zhè shì wǒ …) · 我是 + ชื่อ (Wǒ shì …) · 我们是一家人</td></tr>
<tr><th>กติกากล้อง</th><td>กล้องอยู่ที่คนพูดเสมอ · สลับ Medium / Close-up · คนฟังมีปฏิกิริยา · ตัวละครเดินหรือวิ่งเข้าเฟรม ไม่โผล่เฉย ๆ · แมวไม่พูดภาษาคน</td></tr></table>
<div class="grid">{cards}</div></main></body></html>"""


if __name__ == "__main__":
    html = page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep01_storyboard.html")
    open(out, "w").write(html)
    print("ok", len(html))
