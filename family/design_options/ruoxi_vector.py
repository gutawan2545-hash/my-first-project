"""Ruoxi (林若曦) — five native-SVG design options built from the same rig skeleton.

Everything is generated from numbers in OPTIONS: geometric primitives (circles, capsules,
rounded trapezoids) shaped with Bezier curves. No raster images anywhere.

Each option differs in head construction, body proportion (heads tall), eye design,
outline weight and level of detail. All options share one joint hierarchy:

root(hip) ─ hair-back (follows head)
          ├ leg-L/R(hip) ─ shin(knee) ─ foot(ankle)
          ├ skirt
          └ torso(waist) ─ neck ─ head(neck base) ─ face, eyes(pupil, lid), brows, nose, mouth, hair-front, bow
                         └ arm-L/R(shoulder) ─ forearm(elbow) ─ hand(wrist)
"""
import math, itertools

_n = itertools.count()
CX = 150          # character centre line
GROUND = 580      # feet rest here; every option is drawn in a 300 x 600 box


def nid(p):
    return f"{p}{next(_n)}"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------ primitives

def capsule(x1, y1, x2, y2, r1, r2):
    """Tapered capsule between two joints: the basic limb primitive."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    a1 = (x1 + nx * r1, y1 + ny * r1); b1 = (x1 - nx * r1, y1 - ny * r1)
    a2 = (x2 + nx * r2, y2 + ny * r2); b2 = (x2 - nx * r2, y2 - ny * r2)
    return (f"M {f(a1[0])},{f(a1[1])} L {f(a2[0])},{f(a2[1])} A {f(r2)} {f(r2)} 0 0 0 {f(b2[0])},{f(b2[1])} "
            f"L {f(b1[0])},{f(b1[1])} A {f(r1)} {f(r1)} 0 0 0 {f(a1[0])},{f(a1[1])} Z")


def capsule_outline(x1, y1, x2, y2, r1, r2, cap1=True, cap2=True):
    """Stroke path for a capsule that leaves out the cap hidden inside the neighbouring
    segment, so a chained limb reads as one continuous outline at the joint."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    a1 = (x1 + nx * r1, y1 + ny * r1); b1 = (x1 - nx * r1, y1 - ny * r1)
    a2 = (x2 + nx * r2, y2 + ny * r2); b2 = (x2 - nx * r2, y2 - ny * r2)
    d = f"M {f(a1[0])},{f(a1[1])} L {f(a2[0])},{f(a2[1])}"
    d += f" A {f(r2)} {f(r2)} 0 0 0 {f(b2[0])},{f(b2[1])}" if cap2 else f" M {f(b2[0])},{f(b2[1])}"
    d += f" L {f(b1[0])},{f(b1[1])}"
    if cap1:
        d += f" A {f(r1)} {f(r1)} 0 0 0 {f(a1[0])},{f(a1[1])}"
    return d


def head_shape(cx, cy, rx, top, bot, kt=0.552, ks=0.552, kc=0.552):
    """Four-cubic head: kt = crown roundness, ks = cheek fullness, kc = chin width.
    0.552 everywhere is an exact ellipse; larger is squarer, smaller is pointier."""
    return (f"M {f(cx)},{f(cy-top)} "
            f"C {f(cx+rx*kt)},{f(cy-top)} {f(cx+rx)},{f(cy-top*kt)} {f(cx+rx)},{f(cy)} "
            f"C {f(cx+rx)},{f(cy+bot*ks)} {f(cx+rx*kc)},{f(cy+bot)} {f(cx)},{f(cy+bot)} "
            f"C {f(cx-rx*kc)},{f(cy+bot)} {f(cx-rx)},{f(cy+bot*ks)} {f(cx-rx)},{f(cy)} "
            f"C {f(cx-rx)},{f(cy-top*kt)} {f(cx-rx*kt)},{f(cy-top)} {f(cx)},{f(cy-top)} Z")


def rtrap(cx, y0, y1, w0, w1, r0, r1, bulge=0.0):
    """Rounded trapezoid (torso / skirt base). w = half widths, r = corner radii,
    bulge pushes the sides outward with a curve."""
    b = bulge
    return (f"M {f(cx-w0+r0)},{f(y0)} L {f(cx+w0-r0)},{f(y0)} Q {f(cx+w0)},{f(y0)} {f(cx+w0)},{f(y0+r0)} "
            f"C {f(cx+w0+b)},{f(y0+(y1-y0)*0.4)} {f(cx+w1+b)},{f(y0+(y1-y0)*0.7)} {f(cx+w1)},{f(y1-r1)} "
            f"Q {f(cx+w1)},{f(y1)} {f(cx+w1-r1)},{f(y1)} L {f(cx-w1+r1)},{f(y1)} Q {f(cx-w1)},{f(y1)} {f(cx-w1)},{f(y1-r1)} "
            f"C {f(cx-w1-b)},{f(y0+(y1-y0)*0.7)} {f(cx-w0-b)},{f(y0+(y1-y0)*0.4)} {f(cx-w0)},{f(y0+r0)} "
            f"Q {f(cx-w0)},{f(y0)} {f(cx-w0+r0)},{f(y0)} Z")


def ell(cx, cy, rx, ry):
    return (f"M {f(cx-rx)},{f(cy)} A {f(rx)} {f(ry)} 0 1 0 {f(cx+rx)},{f(cy)} "
            f"A {f(rx)} {f(ry)} 0 1 0 {f(cx-rx)},{f(cy)} Z")


# ------------------------------------------------------------------ drawing context

class Pen:
    """Holds the option's line style and writes shapes with optional cel shading."""

    def __init__(self, S, prefix):
        self.S, self.p = S, prefix

    def shape(self, d, fill, shade=None, sd=None, sw=None, stroke=None, extra="", outline=None):
        S = self.S
        sd = sd or S["sd"]
        out = []
        if shade and S["shade"]:
            c = nid(self.p + "c")
            out.append(f'<clipPath id="{c}"><path d="{d}"/></clipPath>'
                       f'<g clip-path="url(#{c})"><path d="{d}" fill="{shade}"/>'
                       f'<path d="{d}" fill="{fill}" transform="translate({-sd[0]} {-sd[1]})"/>{extra}</g>')
        elif extra:
            c = nid(self.p + "c")
            out.append(f'<path d="{d}" fill="{fill}"/><clipPath id="{c}"><path d="{d}"/></clipPath>'
                       f'<g clip-path="url(#{c})">{extra}</g>')
        else:
            out.append(f'<path d="{d}" fill="{fill}"/>')
        w = S["sw"] if sw is None else sw
        col = stroke or S["ink"]
        if S["outline"] == "self" and stroke is None:
            col = shade or fill
            w = S["self_w"]
        if w:
            out.append(f'<path d="{outline or d}" fill="none" stroke="{col}" stroke-width="{w}" '
                       f'stroke-linejoin="round" stroke-linecap="round"/>')
        return "".join(out)

    def line(self, d, w=None, color=None, op=1):
        w = w or max(self.S["sw"] * 0.7, 1.4)
        return (f'<path d="{d}" fill="none" stroke="{color or self.S["ink"]}" stroke-width="{w}" '
                f'stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def piece(name, label, body):
    return f'<g class="piece" data-name="{label}" id="{name}">{body}</g>'


def rig(name, pivot, body, follow=None):
    fo = f' data-follow="{follow}"' if follow else ""
    return f'<g class="rig" id="{name}" data-pivot="{f(pivot[0])},{f(pivot[1])}"{fo}>{body}</g>'


# ------------------------------------------------------------------ the five options

C_SKIN, C_SKIN_SH = "#f7d6c2", "#ebb9a3"
C_HAIR, C_HAIR_SH, C_HAIR_LT = "#2c2026", "#1d1519", "#4a3840"
CHERRY, CHERRY_SH, CHERRY_LT = "#9b1d3c", "#76142d", "#c23a58"
CREAM, CREAM_SH = "#f3e6d6", "#ddc9b5"
SKIRT, SKIRT_SH = "#842c43", "#651f33"
SOCK, SOCK_SH = "#f7efe6", "#e2d4c6"
SHOE, SHOE_SH = "#2a2128", "#171215"
BLUSH = "#f09aa6"

OPTIONS = {
    "A": dict(
        title="Minimal Geometric Cartoon",
        th="ทรงเรขาคณิตเรียบง่าย หัววงกลมแท้ ตาเป็นจุดดำ ไม่มีเส้นขอบ ใช้สีแบน ลดรายละเอียดมากที่สุด เหมาะกับคลิปที่ต้องผลิตเร็ว",
        outline="self", sw=0, self_w=1.4, ink="#2b2027", shade=False, sd=(5, 4),
        skin="#f8d5c0", skin_sh="#ecbca6", hair="#2b2128", hair_sh="#1e171b",
        sweater="#f3e7d8", sweater_sh="#e0cdb9", pattern="#b02745", skirt="#8e1f3e", skirt_sh="#6f1730",
        bow="#c02a48", bow_sh="#951f37",
        # short and chubby: about 3 heads tall (head kept the same size, body shortened and widened)
        head=dict(cy=262, rx=51, top=62, bot=68, k=(0.552, 0.6, 0.46), hair_rx=62),
        body=dict(sy=334, sx=44, hip=426, wx=46, sk0=416, sk1=476, skw0=45, skw1=68, hipx=18, knee=520, ankle=556,
                  thr=15.5, shr=12.5, armr=12.5, foreR=11, elbow=(60, 382), wrist=(63, 424), hand=11.5, neck=(322, 10),
                  torso_r=(20, 8), bulge=2, hem="flat", foot=(40, 21)),
        eye=dict(kind="dot", ex=21, ey=10, rx=5.4, ry=7.6, lashes=3, mole=1), mouth_y=45, mouth_w=14, mouth_kind="laugh", cheek=(31, 27, 9.5, 5.5), cheek_soft=True,
        brow=dict(dy=-16, w=10, t=3), nose="button", hstyle="geo", hcut="straight", bowk="geo", no_bow=True, ears=True,
    ),
    "B": dict(
        title="Soft Rounded Cartoon",
        th="ตัวกลมนุ่มแบบจิบิ หัวใหญ่ทรงหมอน ตัวสั้น ตาขาวกลมโต รูม่านตาใหญ่ เส้นขอบหนาเท่ากันสีม่วงเข้ม ผมพองเป็นลอนมน ดูน่ารักที่สุด",
        outline="ink", sw=3.4, ink="#3b2433", shade=True, sd=(7, 5),
        skin="#f9dac6", skin_sh="#efbfa9", hair="#33242b", hair_sh="#22181d",
        sweater="#f5e9dc", sweater_sh="#e3d0bd", pattern="#b5324d", skirt="#8a2944", skirt_sh="#6a1e34",
        bow="#c0304d", bow_sh="#922239",
        head=dict(cy=196, rx=80, top=74, bot=66, k=(0.66, 0.72, 0.62)),
        body=dict(sy=272, sx=44, hip=372, wx=50, sk0=360, sk1=430, skw0=48, skw1=78, hipx=19, knee=490, ankle=548,
                  thr=16, shr=13, armr=13, foreR=12, elbow=(64, 322), wrist=(68, 370), hand=13, neck=(258, 12),
                  torso_r=(22, 16), bulge=6, hem="round", foot=(42, 22)),
        eye=dict(kind="big", ex=31, ey=12, rx=15.5, ry=16.5), mouth_y=44, mouth_w=12, cheek=(52, 34, 13, 7),
        brow=dict(dy=-26, w=12, t=4), nose="dot", hstyle="puff", bowk="puff",
    ),
    "C": dict(
        title="Organic Western Vector Cartoon",
        th="ใกล้ภาพต้นฉบับที่สุด หน้ากลมคางมน ตาขาวรีตั้งชิดกัน รูม่านตาดำเล็ก เส้นขอบบางสีหมึก เงาสองระดับ ผมยาวตรงแสกกลาง มีม่านผมกรอบหน้า ",
        outline="ink", sw=2.2, ink="#2a2026", shade=True, sd=(6, 4),
        skin=C_SKIN, skin_sh=C_SKIN_SH, hair=C_HAIR, hair_sh=C_HAIR_SH,
        sweater=CREAM, sweater_sh=CREAM_SH, pattern="#b5525a", skirt=SKIRT, skirt_sh=SKIRT_SH,
        bow="#a3283d", bow_sh="#7a1d2e",
        head=dict(cy=150, rx=55, top=62, bot=54, k=(0.58, 0.64, 0.46)),
        body=dict(sy=224, sx=40, hip=330, wx=40, sk0=318, sk1=398, skw0=38, skw1=66, hipx=14, knee=478, ankle=552,
                  thr=11, shr=8.5, armr=9.5, foreR=8, elbow=(54, 290), wrist=(58, 350), hand=9, neck=(200, 8),
                  torso_r=(16, 8), bulge=3, hem="pleat", foot=(36, 17)),
        eye=dict(kind="western", ex=20, ey=0, rx=14, ry=17.5), mouth_y=31, mouth_w=11, cheek=(34, 20, 11, 6),
        brow=dict(dy=-26, w=12, t=2.6), nose="hook", hstyle="organic", bowk="organic",
    ),
    "D": dict(
        title="Modern Educational Cartoon",
        th="สะอาดแบบคลิปการศึกษาสมัยใหม่ หัวทรงไข่เล็ก แขนขาเพรียว ตาเป็นวงรีดำมีแสงสะท้อนและเส้นขนตา ไม่มีเส้นขอบ ใช้เงาเรียบ ผมปัดข้าง อ่านง่ายเวลาวางคู่กับตัวหนังสือจีน",
        outline="self", sw=0, self_w=1.2, ink="#2b2027", shade=True, sd=(5, 3),
        skin="#f6d2bd", skin_sh="#e8b7a0", hair="#2d2228", hair_sh="#1f171c",
        sweater="#f2e5d6", sweater_sh="#dfcab6", pattern="#a52a44", skirt="#83283f", skirt_sh="#621d2f",
        bow="#b3283f", bow_sh="#861d30",
        head=dict(cy=140, rx=46, top=54, bot=56, k=(0.6, 0.5, 0.34)),
        body=dict(sy=206, sx=36, hip=314, wx=33, sk0=304, sk1=386, skw0=32, skw1=58, hipx=12, knee=474, ankle=554,
                  thr=9.5, shr=7, armr=8, foreR=6.8, elbow=(48, 276), wrist=(52, 340), hand=7.5, neck=(190, 7),
                  torso_r=(14, 6), bulge=1, hem="flat", foot=(32, 14)),
        eye=dict(kind="clean", ex=17, ey=6, rx=5.6, ry=8.2), mouth_y=30, mouth_w=9, cheek=(28, 22, 9, 5),
        brow=dict(dy=-17, w=10, t=2.2), nose="line", hstyle="sweep", bowk="clean",
    ),
    "E": dict(
        title="Odd Learn Chinese Signature Cartoon",
        th="ลายเซ็นของช่อง หัวทรงสี่เหลี่ยมมุมมน หน้าผากกว้าง เส้นขอบสีไวน์เชอร์รีเข้มแทนสีดำ ตามีเปลือกตาบนหนาทำให้ดูกวนนิด ๆ ปลายผมตัดเป็นหยัก โบว์มีจี้เชอร์รี",
        outline="ink", sw=2.8, ink="#4a1628", shade=True, sd=(6, 4),
        skin="#f8d4bf", skin_sh="#ecb7a1", hair="#2e1f27", hair_sh="#1f141a",
        sweater="#f4e6d6", sweater_sh="#e0c9b4", pattern="#9b1d3c", skirt="#7c1f38", skirt_sh="#5c1529",
        bow=CHERRY, bow_sh=CHERRY_SH,
        head=dict(cy=158, rx=64, top=66, bot=60, k=(0.86, 0.8, 0.6)),
        body=dict(sy=236, sx=40, hip=334, wx=42, sk0=322, sk1=398, skw0=40, skw1=68, hipx=15, knee=480, ankle=550,
                  thr=12, shr=9.5, armr=10, foreR=9, elbow=(56, 298), wrist=(60, 354), hand=10, neck=(214, 9),
                  torso_r=(16, 10), bulge=2, hem="pleat", foot=(37, 18)),
        eye=dict(kind="lidded", ex=25, ey=6, rx=13, ry=15), mouth_y=36, mouth_w=11, cheek=(42, 28, 12, 6),
        brow=dict(dy=-24, w=12, t=4.2), nose="tick", hstyle="zigzag", bowk="cherry",
    ),
}

EXPRS = ["neutral", "happy", "surprised", "annoyed", "blink"]
EXPR_TH = {"neutral": "ปกติ", "happy": "ดีใจ", "surprised": "ตกใจ", "annoyed": "หงุดหงิด", "blink": "หลับตา"}


# ------------------------------------------------------------------ face

def eye(pen, S, side, expr, look=(0, 0)):
    E, h = S["eye"], S["head"]
    x, y = CX + side * E["ex"], h["cy"] + E["ey"]
    rx, ry = E["rx"], E["ry"]
    kind = E["kind"]
    ink = S["ink"] if S["outline"] == "ink" else "#2b2027"
    p = pen.p
    sid = "L" if side < 0 else "R"
    parts = []
    if expr == "surprised":
        rx, ry = rx * 1.1, ry * 1.12
    if kind == "almond":
        return almond_eye(pen, S, side, expr, x, y, rx, ry, look)
    closed = expr in ("blink",) or (expr == "happy" and kind in ("dot", "clean", "big"))
    if closed:
        if expr == "happy":   # ^ ^
            d = f"M {f(x-rx*1.3)},{f(y+ry*0.25)} Q {f(x)},{f(y-ry*1.0)} {f(x+rx*1.3)},{f(y+ry*0.25)}"
        else:                 # gentle closed lid
            d = f"M {f(x-rx*1.15)},{f(y)} Q {f(x)},{f(y+ry*0.7)} {f(x+rx*1.15)},{f(y)}"
        w = max(S["sw"] * 1.1, 2.6) if kind != "dot" else 3.2
        parts.append(piece(f"{p}-eye-{sid}-lid", f"Eyelid {sid}", pen.line(d, w, ink)))
        if kind in ("western", "lidded", "big", "clean") and expr == "blink":
            lx = x + side * rx * 1.05
            parts.append(pen.line(f"M {f(lx)},{f(y+0.5)} l {f(side*4)},{f(-3)}", 1.8, ink))
        return "".join(parts)
    if kind in ("dot", "clean"):
        ryy = ry * (0.55 if expr == "annoyed" else 1)
        yy = y + (ry - ryy) * 0.6
        body = f'<path d="{ell(x+look[0], yy+look[1], rx, ryy)}" fill="{ink}"/>'
        body += f'<circle cx="{f(x+look[0]-rx*0.3)}" cy="{f(yy+look[1]-ryy*0.4)}" r="{f(rx*0.32)}" fill="#fff"/>'
        if kind == "clean":   # lash line + flick
            body += pen.line(f"M {f(x-rx*1.25)},{f(yy-ryy*0.55)} Q {f(x)},{f(yy-ryy*1.45)} {f(x+rx*1.25)},{f(yy-ryy*0.55)}"
                             if side > 0 else
                             f"M {f(x+rx*1.25)},{f(yy-ryy*0.55)} Q {f(x)},{f(yy-ryy*1.45)} {f(x-rx*1.25)},{f(yy-ryy*0.55)}", 2.2, ink)
            body += pen.line(f"M {f(x+side*rx*1.2)},{f(yy-ryy*0.6)} l {f(side*3.5)},{f(-3)}", 2, ink)
        if expr == "annoyed":
            body += pen.line(f"M {f(x-rx*1.3)},{f(yy-ryy*1.05)} L {f(x+rx*1.3)},{f(yy-ryy*1.05)}", 2.4, ink)
        parts.append(piece(f"{p}-eye-{sid}-pupil", f"Eye {sid}", body))
        n = E.get("lashes", 0)
        if n and expr != "annoyed":
            # short curved lashes growing from the upper outer edge of the dot eye
            ls = ""
            for i in range(n):
                a = math.radians(-72 + i * 24)          # angle on the eye outline, outer-top quarter
                bx, by = x + side * rx * math.cos(a), yy + ryy * math.sin(a)
                ln = 3.4 - i * 0.4
                ls += pen.line(f"M {f(bx)},{f(by)} q {f(side*ln*0.35)},{f(-ln*0.75)} {f(side*ln)},{f(-ln*0.85)}", 1.3, ink)
            parts.append(piece(f"{p}-eye-{sid}-lashes", f"Lashes {sid}", ls))
        if E.get("mole") and side == E["mole"]:
            parts.append(piece(f"{p}-mole", "Beauty mark",
                               f'<circle cx="{f(x + side*rx*0.9)}" cy="{f(y + ry + 4.2)}" r="0.72" fill="#3e2a2e"/>'))
        return "".join(parts)
    # eyes with whites: western / big / lidded
    wd = ell(x, y, rx, ry)
    c = nid(p + "e")
    pr = {"western": 0.36, "big": 0.56, "lidded": 0.5}[kind] * rx
    if expr == "surprised":
        pr *= 0.72
    px, py = x + look[0], y + look[1] + (ry * 0.1 if kind == "western" else 0)
    white = f'<path d="{wd}" fill="#fffdfa"/>'
    pupil = (f'<g clip-path="url(#{c})"><path d="{ell(px, py, pr, pr*1.18)}" fill="{ink}"/>'
             + (f'<circle cx="{f(px-pr*0.35)}" cy="{f(py-pr*0.45)}" r="{f(pr*0.33)}" fill="#fff"/>' if kind != "western" else "")
             + "</g>")
    lid_y = {"neutral": None, "happy": None, "surprised": None, "annoyed": y - ry * 0.15}[expr]
    if kind == "lidded":
        lid_y = (y - ry * 0.55 if expr == "happy" else y - ry * 0.35) if lid_y is None else y - ry * 0.05
        if expr == "surprised":
            lid_y = y - ry * 0.8
    lid = ""
    if lid_y is not None:
        lid = (f'<g clip-path="url(#{c})"><path d="M {f(x-rx-2)},{f(y-ry-2)} L {f(x+rx+2)},{f(y-ry-2)} '
               f'L {f(x+rx+2)},{f(lid_y-side*1.5)} Q {f(x)},{f(lid_y+2)} {f(x-rx-2)},{f(lid_y+side*1.5)} Z" '
               f'fill="{S["skin"] if kind != "lidded" else S["skin_sh"]}"/></g>'
               + pen.line(f"M {f(x-rx)},{f(lid_y+side*1.5)} Q {f(x)},{f(lid_y+2)} {f(x+rx)},{f(lid_y-side*1.5)}",
                          max(S["sw"], 2.2) * (1.25 if kind == "lidded" else 1), ink))
    low = ""
    if False:   # (lower-lid squint disabled: read as odd at this size)
        low = (f'<g clip-path="url(#{c})"><path d="M {f(x-rx-2)},{f(y+ry+2)} L {f(x+rx+2)},{f(y+ry+2)} '
               f'L {f(x+rx+2)},{f(y+ry*0.25)} Q {f(x)},{f(y-ry*0.15)} {f(x-rx-2)},{f(y+ry*0.25)} Z" fill="{S["skin"]}"/></g>'
               + pen.line(f"M {f(x-rx*0.95)},{f(y+ry*0.3)} Q {f(x)},{f(y-ry*0.1)} {f(x+rx*0.95)},{f(y+ry*0.3)}", 2, ink))
    outline_w = {"western": 2.0, "big": S["sw"] * 0.9, "lidded": 2.2}[kind]
    top_lash = ""
    if kind == "western":   # heavier upper lid stroke + two lashes
        top_lash = pen.line(f"M {f(x-rx)},{f(y-ry*0.1)} C {f(x-rx)},{f(y-ry*1.33)} {f(x+rx)},{f(y-ry*1.33)} {f(x+rx)},{f(y-ry*0.1)}", 3.2, ink)
        ox = x + side * rx * 0.86
        top_lash += pen.line(f"M {f(ox)},{f(y-ry*0.55)} l {f(side*4.5)},{f(-3.5)} M {f(ox-side*2)},{f(y-ry*0.8)} l {f(side*3.5)},{f(-4.5)}", 2.2, ink)
    if kind == "lidded":
        top_lash = pen.line(f"M {f(x+side*rx*0.9)},{f((lid_y or y)-1)} l {f(side*5)},{f(-4)}", 2.4, ink)
    parts.append(f'<clipPath id="{c}"><path d="{wd}"/></clipPath>')
    parts.append(piece(f"{p}-eye-{sid}-white", f"Eye white {sid}", white))
    parts.append(piece(f"{p}-eye-{sid}-pupil", f"Pupil {sid}", pupil))
    parts.append(piece(f"{p}-eye-{sid}-lid", f"Eyelid {sid}",
                       lid + low + f'<path d="{wd}" fill="none" stroke="{ink}" stroke-width="{f(outline_w)}"/>' + top_lash))
    return "".join(parts)


def almond_eye(pen, S, side, expr, x, y, rx, ry, look):
    """Almond eye: white, dark brown iris, one highlight, upper lid line with a small wing,
    two short lashes, thin lower lid, soft crease. Optional beauty mark under the eye."""
    s, p = side, pen.p
    sid = "L" if s < 0 else "R"
    E = S["eye"]
    ink, lower_c, crease_c = "#2a1b1f", "#8a5a50", "#cf998a"
    inner, outer = (x - s * rx, y + 1), (x + s * rx, y - 0.6)
    P = lambda q: f"{f(q[0])},{f(q[1])}"
    up1, up2 = (x - s * rx * 0.55, y - ry * 1.15), (x + s * rx * 0.45, y - ry * 1.22)
    lo1, lo2 = (x + s * rx * 0.55, y + ry * 0.95), (x - s * rx * 0.5, y + ry * 0.95)
    wing = (x + s * (rx + 2.6), y - ry * 0.62)
    lid = (f"M {P(inner)} C {P(up1)} {P(up2)} {P(outer)} L {P(wing)} "
           f"C {P((up2[0], up2[1] - 2.0))} {P((up1[0], up1[1] - 1.2))} {P((inner[0] - s * 0.3, inner[1] - 0.6))} Z")
    lashes = "".join(pen.line(f"M {f(x + s*rx*k)},{f(y - ry*h)} l {f(s*dx)},{f(-dy)}", 1.1, ink)
                     for k, h, dx, dy in ((0.58, 1.0, 1.8, 2.4), (0.8, 0.82, 2.4, 1.9)))
    parts = []
    if expr == "blink":
        d = f"M {P(inner)} Q {f(x)},{f(y + ry*0.55)} {P(outer)}"
        parts.append(piece(f"{p}-eye-{sid}-lid", f"Eyelid {sid}",
                           pen.line(d, 1.8, ink) + pen.line(f"M {P(outer)} l {f(s*2.6)},{f(-1.6)}", 1.4, ink)))
    else:
        wd = f"M {P(inner)} C {P(up1)} {P(up2)} {P(outer)} C {P(lo1)} {P(lo2)} {P(inner)} Z"
        c = nid(p + "e")
        ir = ry * 0.98 * (0.85 if expr == "surprised" else 1)
        ix, iy = x + look[0] + s * 0.3, y + 0.7 + look[1]
        iris = (f'<path d="{ell(ix, iy, ir, ir)}" fill="#5a3829"/>'
                f'<path d="M {f(ix-ir*0.8)},{f(iy+ir*0.35)} Q {f(ix)},{f(iy+ir*0.9)} {f(ix+ir*0.8)},{f(iy+ir*0.35)} '
                f'Q {f(ix)},{f(iy+ir*1.3)} {f(ix-ir*0.8)},{f(iy+ir*0.35)} Z" fill="#7a5038"/>'
                f'<path d="{ell(ix, iy, ir*0.46, ir*0.46)}" fill="#1c110e"/>'
                f'<circle cx="{f(ix-ir*0.38)}" cy="{f(iy-ir*0.4)}" r="{f(ir*0.24)}" fill="#fff"/>')
        shut = ""
        if expr == "annoyed":   # heavy lid
            shut = (f'<path d="M {f(x-rx-2)},{f(y-ry-3)} L {f(x+rx+2)},{f(y-ry-3)} L {f(x+rx+2)},{f(y-ry*0.15)} '
                    f'L {f(x-rx-2)},{f(y-ry*0.15)} Z" fill="{S["skin"]}"/>')
        parts.append(f'<clipPath id="{c}"><path d="{wd}"/></clipPath>')
        parts.append(piece(f"{p}-eye-{sid}-white", f"Eye white {sid}", f'<path d="{wd}" fill="#fffdfa"/>'))
        parts.append(piece(f"{p}-eye-{sid}-pupil", f"Iris {sid}", f'<g clip-path="url(#{c})">{iris}{shut}</g>'))
        low = pen.line(f"M {f(x + s*rx*0.95)},{f(y + 0.3)} C {P((x + s*rx*0.5, y + ry*1.02))} "
                       f"{P((x - s*rx*0.3, y + ry*1.04))} {f(x - s*rx*0.62)},{f(y + ry*0.78)}", 0.9, lower_c)
        crease = pen.line(f"M {f(x - s*rx*0.5)},{f(y - ry*1.45)} Q {f(x)},{f(y - ry*1.85)} {f(x + s*rx*0.45)},{f(y - ry*1.6)}",
                          0.9, crease_c)
        top = (f'<path d="M {f(x-rx-2)},{f(y-ry*0.15)} L {f(x+rx+2)},{f(y-ry*0.15)}" stroke="{ink}" stroke-width="1.6"/>'
               if expr == "annoyed" else "")
        parts.append(piece(f"{p}-eye-{sid}-lid", f"Eyelid {sid}", f'<path d="{lid}" fill="{ink}"/>' + lashes + low + crease + top))
    if E.get("mole") and s == E["mole"]:
        parts.append(piece(f"{p}-mole", "Beauty mark",
                           f'<circle cx="{f(x + s*rx*0.42)}" cy="{f(y + ry + 3.6)}" r="0.72" fill="#3e2a2e"/>'))
    return "".join(parts)


def brows(pen, S, expr):
    E, h, B = S["eye"], S["head"], S["brow"]
    ink = S["hair_sh"]
    out = []
    for side in (-1, 1):
        x = CX + side * E["ex"]
        y = h["cy"] + E["ey"] + B["dy"]
        w, t = B["w"], B["t"]
        tilt, lift = 0, 0
        if expr == "surprised":
            lift = -5
        if expr == "annoyed":
            tilt = 4.5
        if expr == "happy":
            lift = -2
        y1 = y + lift + tilt          # inner end
        y2 = y + lift - tilt * 0.6    # outer end
        xi, xo = x - side * w, x + side * w
        d = f"M {f(xi)},{f(y1)} Q {f(x)},{f(min(y1, y2)-4)} {f(xo)},{f(y2)}"
        out.append(pen.line(d, t, ink))
    return piece(f"{pen.p}-brows", "Eyebrows", "".join(out))


def mouth(pen, S, expr):
    h = S["head"]
    x, y = CX + 1, h["cy"] + S["mouth_y"]
    w = S["mouth_w"]
    ink = S["ink"] if S["outline"] == "ink" else "#4a2730"
    if S.get("mouth_kind") == "laugh" and expr in ("neutral", "happy", "blink"):
        # wide open laugh: soft top edge, deep rounded bottom, upper teeth and tongue as flat shapes
        hh = w * 1.1
        d = (f"M {f(x-w)},{f(y-1.5)} Q {f(x)},{f(y+2.5)} {f(x+w)},{f(y-1.5)} "
             f"C {f(x+w*1.02)},{f(y+hh*0.72)} {f(x+w*0.55)},{f(y+hh)} {f(x)},{f(y+hh)} "
             f"C {f(x-w*0.55)},{f(y+hh)} {f(x-w*1.02)},{f(y+hh*0.72)} {f(x-w)},{f(y-1.5)} Z")
        teeth = (f"M {f(x-w-2)},{f(y-4)} L {f(x+w+2)},{f(y-4)} L {f(x+w+2)},{f(y+1.5)} "
                 f"Q {f(x)},{f(y+6.5)} {f(x-w-2)},{f(y+1.5)} Z")
        tongue = (f"M {f(x-w*0.72)},{f(y+hh+2)} C {f(x-w*0.6)},{f(y+hh*0.58)} {f(x-w*0.12)},{f(y+hh*0.52)} {f(x)},{f(y+hh*0.62)} "
                  f"C {f(x+w*0.12)},{f(y+hh*0.52)} {f(x+w*0.6)},{f(y+hh*0.58)} {f(x+w*0.72)},{f(y+hh+2)} Z")
        c = nid(pen.p + "m")
        body = (f'<path d="{d}" fill="#5c1a2b"/><clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'
                f'<path d="{tongue}" fill="#d9607c"/><path d="{teeth}" fill="#fffaf5"/></g>'
                f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="1.6" stroke-linejoin="round"/>')
        return piece(f"{pen.p}-mouth", "Mouth", body)
    if expr in ("neutral", "blink"):
        body = pen.line(f"M {f(x-w)},{f(y)} Q {f(x)},{f(y+w*0.55)} {f(x+w)},{f(y)}", max(S["sw"] * 0.8, 2), ink)
    elif expr == "happy":
        ww, hh = w * 1.35, w * 1.25
        d = f"M {f(x-ww)},{f(y-2)} Q {f(x)},{f(y+1)} {f(x+ww)},{f(y-2)} Q {f(x+ww*0.8)},{f(y+hh*1.3)} {f(x)},{f(y+hh*1.25)} Q {f(x-ww*0.8)},{f(y+hh*1.3)} {f(x-ww)},{f(y-2)} Z"
        c = nid(pen.p + "m")
        body = (f'<path d="{d}" fill="#6e2638"/><clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'
                f'<path d="{ell(x, y+hh*1.3, ww*0.62, hh*0.6)}" fill="#e57a88"/>'
                f'<rect x="{f(x-ww)}" y="{f(y-4)}" width="{f(ww*2)}" height="{f(hh*0.32+3)}" fill="#fffaf5"/></g>'
                + (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{f(max(S["sw"]*0.8, 1.8))}" stroke-linejoin="round"/>'
                   if S["sw"] else ""))
    elif expr == "surprised":
        d = ell(x, y + 4, w * 0.5, w * 0.62)
        c = nid(pen.p + "m")
        body = (f'<path d="{d}" fill="#6e2638"/><clipPath id="{c}"><path d="{d}"/></clipPath>'
                f'<g clip-path="url(#{c})"><path d="{ell(x, y+4+w*0.55, w*0.4, w*0.3)}" fill="#e57a88"/></g>'
                + (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{f(max(S["sw"]*0.8, 1.8))}"/>' if S["sw"] else ""))
    else:  # annoyed
        body = pen.line(f"M {f(x-w*0.9)},{f(y+3)} Q {f(x-w*0.3)},{f(y)} {f(x)},{f(y+2)} T {f(x+w*0.9)},{f(y+1)}",
                        max(S["sw"] * 0.8, 2), ink)
    return piece(f"{pen.p}-mouth", "Mouth", body)


def nose(pen, S):
    h = S["head"]
    x, y = CX + 1, h["cy"] + S["eye"]["ey"] + S["eye"]["ry"] * 0.95 + 3
    ink = S["ink"] if S["outline"] == "ink" else S["skin_sh"]
    k = S["nose"]
    if not k:
        return ""
    if k == "button":
        # round rosy button nose: flat base, darker lower half, tiny light spot (two tones + highlight, no gloss)
        y += 3
        d = (f"M {f(x)},{f(y-5.5)} C {f(x+4.5)},{f(y-5.5)} {f(x+7.5)},{f(y-1.5)} {f(x+7.5)},{f(y+1.5)} "
             f"C {f(x+7.5)},{f(y+5)} {f(x+4)},{f(y+6)} {f(x)},{f(y+6)} C {f(x-4)},{f(y+6)} {f(x-7.5)},{f(y+5)} {f(x-7.5)},{f(y+1.5)} "
             f"C {f(x-7.5)},{f(y-1.5)} {f(x-4.5)},{f(y-5.5)} {f(x)},{f(y-5.5)} Z")
        lower = (f"M {f(x-7.4)},{f(y+2)} C {f(x-4)},{f(y+3.6)} {f(x+4)},{f(y+3.6)} {f(x+7.4)},{f(y+2)} "
                 f"C {f(x+7)},{f(y+5.2)} {f(x+4)},{f(y+6)} {f(x)},{f(y+6)} C {f(x-4)},{f(y+6)} {f(x-7)},{f(y+5.2)} {f(x-7.4)},{f(y+2)} Z")
        b = (f'<path d="{d}" fill="#f0a191"/><path d="{lower}" fill="#df877a"/>'
             f'<path d="{ell(x-2.8, y-1.6, 1.8, 1.2)}" fill="#fbcabd"/>'
             f'<path d="{d}" fill="none" stroke="#d9786c" stroke-width="1.1"/>')
    elif k == "dot":
        b = f'<path d="{ell(x, y, 3.2, 2.2)}" fill="{S["skin_sh"]}"/>'
    elif k == "hook":
        b = pen.line(f"M {f(x-1)},{f(y-5)} C {f(x+5)},{f(y-1)} {f(x+5)},{f(y+4)} {f(x)},{f(y+4)}", 1.9, ink)
    elif k == "line":
        b = pen.line(f"M {f(x+1)},{f(y-4)} Q {f(x+3.5)},{f(y+1)} {f(x-1)},{f(y+3)}", 2, ink)
    else:  # tick
        b = pen.line(f"M {f(x-2.5)},{f(y+1)} Q {f(x)},{f(y+3.5)} {f(x+2.5)},{f(y+1)}", 2.2, ink)
    return piece(f"{pen.p}-nose", "Nose", b)


def cheeks(pen, S):
    dx, dy, rx, ry = S["cheek"]
    h = S["head"]
    if S.get("cheek_soft"):   # pale pink that fades out at the edge (radial gradient), no hard rim
        g = nid(pen.p + "ck")
        out = (f'<radialGradient id="{g}"><stop offset="0" stop-color="#f4a0ab" stop-opacity="0.55"/>'
               f'<stop offset="0.55" stop-color="#f4a0ab" stop-opacity="0.3"/><stop offset="1" stop-color="#f4a0ab" stop-opacity="0"/></radialGradient>'
               + "".join(f'<path d="{ell(CX+s*dx, h["cy"]+dy, rx*1.45, ry*1.45)}" fill="url(#{g})"/>' for s in (-1, 1)))
        return piece(f"{pen.p}-cheeks", "Cheeks", out)
    out = "".join(f'<path d="{ell(CX+s*dx, h["cy"]+dy, rx, ry)}" fill="{BLUSH}" opacity="0.55"/>' for s in (-1, 1))
    if S["title"].startswith("Organic"):
        for s in (-1, 1):
            for i in range(3):
                xx = CX + s * dx - rx * 0.4 + i * rx * 0.4
                out += pen.line(f"M {f(xx+1.5)},{f(h['cy']+dy-ry*0.4)} l -3,{f(ry*0.8)}", 1.1, "#d6707e", 0.8)
    return piece(f"{pen.p}-cheeks", "Cheeks", out)


# ------------------------------------------------------------------ hair & bow

def hair_paths(S):
    """Returns (back, front, details_front, details_back) path data for the option's hairstyle."""
    h = S["head"]; B = S["body"]
    cx, cy, rx, top, bot = CX, h["cy"], h.get("hair_rx", h["rx"]), h["top"], h["bot"]
    kind = S.get("hcut", S["hstyle"])
    hip = B["hip"]
    if kind == "straight":
        # Long straight hair, centre part, open forehead: curtains frame the face and fall over the shoulders.
        fr = h["rx"]
        R = fr + 10                     # crown radius (hugs the head)
        yb = hip + 2                    # length: about the waist
        back = (f"M {f(cx-R)},{f(cy)} A {f(R)} {f(R)} 0 0 1 {f(cx+R)},{f(cy)} "
                f"L {f(cx+R+4)},{f(yb-8)} L {f(cx+R+1)},{f(yb)} L {f(cx-R-1)},{f(yb)} L {f(cx-R-4)},{f(yb-8)} Z")
        top_y = cy - top - 7            # top of the hair at the parting
        part = cy - top * 0.74          # where the parting meets the forehead
        temple = cy - top * 0.2
        jaw = cy + bot * 0.62
        end = hip - 10
        front = ""
        for s in (1, -1):
            o = R - 1                   # outer edge
            i1 = fr - 7                 # inner edge over the cheek
            i2 = fr - 13                # inner edge below the chin (falls in front of the shoulder)
            front += (f"M {f(cx + s*1)},{f(top_y)} A {f(o)} {f(o)} 0 0 {1 if s > 0 else 0} {f(cx + s*o)},{f(cy)} "
                      f"L {f(cx + s*(o+3))},{f(end-6)} L {f(cx + s*(o+1))},{f(end+4)} L {f(cx + s*i2)},{f(end)} "
                      f"L {f(cx + s*i2)},{f(jaw+14)} C {f(cx + s*i2)},{f(jaw)} {f(cx + s*i1)},{f(jaw-6)} {f(cx + s*i1)},{f(jaw-18)} "
                      f"L {f(cx + s*i1)},{f(temple+6)} C {f(cx + s*i1)},{f(temple-16)} {f(cx + s*(fr*0.42))},{f(part+5)} {f(cx + s*1)},{f(part)} Z ")
        strands = (f"M {f(cx+R-6)},{f(cy+30)} L {f(cx+R-5)},{f(end-20)} M {f(cx-R+7)},{f(cy+20)} L {f(cx-R+6)},{f(end-30)} "
                   f"M {f(cx+fr-1)},{f(jaw+30)} L {f(cx+fr)},{f(end-10)} M {f(cx-fr+2)},{f(jaw+20)} L {f(cx-fr+1)},{f(end-16)}")
        return back, front, strands, ""
    if kind == "geo":
        R = rx + 10
        yb = hip + 6
        back = (f"M {f(cx-R)},{f(yb-10)} L {f(cx-R)},{f(cy)} A {f(R)} {f(R)} 0 0 1 {f(cx+R)},{f(cy)} "
                f"L {f(cx+R)},{f(yb-10)} Q {f(cx+R)},{f(yb)} {f(cx+R-10)},{f(yb)} L {f(cx-R+10)},{f(yb)} Q {f(cx-R)},{f(yb)} {f(cx-R)},{f(yb-10)} Z")
        r2 = rx + 5
        fr = h["rx"]          # side curtains follow the face width, so a slimmer face shows
        bl = cy - top * 0.3
        front = (f"M {f(cx-r2)},{f(cy+16)} L {f(cx-r2)},{f(cy)} A {f(r2)} {f(r2)} 0 0 1 {f(cx+r2)},{f(cy)} L {f(cx+r2)},{f(cy+16)} "
                 f"L {f(cx+fr-12)},{f(cy+16)} L {f(cx+fr-12)},{f(bl)} L {f(cx+5)},{f(bl)} L {f(cx)},{f(bl-10)} L {f(cx-5)},{f(bl)} "
                 f"L {f(cx-fr+12)},{f(bl)} L {f(cx-fr+12)},{f(cy+16)} Z")
        return back, front, "", ""
    if kind == "puff":
        R = rx + 12
        yb = hip - 6
        back = (f"M {f(cx)},{f(cy-top-12)} C {f(cx+R*0.9)},{f(cy-top-12)} {f(cx+R+6)},{f(cy-top*0.4)} {f(cx+R)},{f(cy+10)} "
                f"C {f(cx+R+12)},{f(cy+50)} {f(cx+R+8)},{f(yb-40)} {f(cx+R-6)},{f(yb-8)} "
                f"C {f(cx+R-14)},{f(yb+6)} {f(cx+R-34)},{f(yb+6)} {f(cx+R-40)},{f(yb-6)} "
                f"C {f(cx+R-48)},{f(yb+4)} {f(cx+R-66)},{f(yb)} {f(cx+R-68)},{f(yb-14)} L {f(cx-R+68)},{f(yb-14)} "
                f"C {f(cx-R+66)},{f(yb)} {f(cx-R+48)},{f(yb+4)} {f(cx-R+40)},{f(yb-6)} "
                f"C {f(cx-R+34)},{f(yb+6)} {f(cx-R+14)},{f(yb+6)} {f(cx-R+6)},{f(yb-8)} "
                f"C {f(cx-R-8)},{f(yb-40)} {f(cx-R-12)},{f(cy+50)} {f(cx-R)},{f(cy+10)} "
                f"C {f(cx-R-6)},{f(cy-top*0.4)} {f(cx-R*0.9)},{f(cy-top-12)} {f(cx)},{f(cy-top-12)} Z")
        bl = cy - 16
        s = rx * 2 / 4
        x0 = cx - rx
        sc = "".join(f" Q {f(x0+s*(i+0.5))},{f(bl+16)} {f(x0+s*(i+1))},{f(bl)}" for i in range(4))
        front = (f"M {f(cx-rx-8)},{f(cy+30)} C {f(cx-rx-14)},{f(cy-top*0.5)} {f(cx-rx*0.6)},{f(cy-top-8)} {f(cx)},{f(cy-top-8)} "
                 f"C {f(cx+rx*0.6)},{f(cy-top-8)} {f(cx+rx+14)},{f(cy-top*0.5)} {f(cx+rx+8)},{f(cy+30)} "
                 f"C {f(cx+rx)},{f(cy+24)} {f(cx+rx-4)},{f(cy+8)} {f(cx+rx)},{f(bl)}{''.join(reversed([]))} "
                 f"L {f(cx+rx)},{f(bl)}" + "".join(f" Q {f(x0+s*(3-i+0.5))},{f(bl+16)} {f(x0+s*(3-i))},{f(bl)}" for i in range(4))
                 + f" C {f(cx-rx+4)},{f(cy+8)} {f(cx-rx)},{f(cy+24)} {f(cx-rx-8)},{f(cy+30)} Z")
        det = (f"M {f(cx-rx*0.5)},{f(cy-top+4)} Q {f(cx-rx*0.2)},{f(cy-top*0.6)} {f(cx-rx*0.3)},{f(bl-6)} "
               f"M {f(cx+rx*0.4)},{f(cy-top+4)} Q {f(cx+rx*0.2)},{f(cy-top*0.6)} {f(cx+rx*0.3)},{f(bl-6)}")
        return back, front, det, ""
    if kind == "organic":
        yb = hip + 14
        back = (f"M {f(cx)},{f(cy-top-10)} C {f(cx+rx*1.15)},{f(cy-top-12)} {f(cx+rx+16)},{f(cy-top*0.2)} {f(cx+rx+14)},{f(cy+24)} "
                f"C {f(cx+rx+14)},{f(cy+70)} {f(cx+rx+24)},{f(yb-80)} {f(cx+rx+26)},{f(yb-22)} "
                f"C {f(cx+rx+27)},{f(yb-6)} {f(cx+rx+18)},{f(yb+4)} {f(cx+rx+8)},{f(yb-4)} "
                f"C {f(cx+rx+2)},{f(yb+6)} {f(cx+rx-10)},{f(yb+4)} {f(cx+rx-14)},{f(yb-6)} L {f(cx-rx+14)},{f(yb-6)} "
                f"C {f(cx-rx+10)},{f(yb+4)} {f(cx-rx-2)},{f(yb+6)} {f(cx-rx-8)},{f(yb-4)} "
                f"C {f(cx-rx-18)},{f(yb+4)} {f(cx-rx-27)},{f(yb-6)} {f(cx-rx-26)},{f(yb-22)} "
                f"C {f(cx-rx-24)},{f(yb-80)} {f(cx-rx-14)},{f(cy+70)} {f(cx-rx-14)},{f(cy+24)} "
                f"C {f(cx-rx-16)},{f(cy-top*0.2)} {f(cx-rx*1.15)},{f(cy-top-12)} {f(cx)},{f(cy-top-10)} Z")
        pt = cx - 3
        front = (f"M {f(pt)},{f(cy-top-9)} C {f(cx-rx*0.9)},{f(cy-top-10)} {f(cx-rx-12)},{f(cy-top*0.4)} {f(cx-rx-10)},{f(cy+20)} "
                 f"C {f(cx-rx-9)},{f(cy+40)} {f(cx-rx-6)},{f(cy+56)} {f(cx-rx-2)},{f(cy+64)} "
                 f"C {f(cx-rx+2)},{f(cy+40)} {f(cx-rx+4)},{f(cy+10)} {f(cx-rx*0.62)},{f(cy-top*0.35)} "
                 f"C {f(cx-rx*0.35)},{f(cy-top*0.65)} {f(pt-6)},{f(cy-top*0.75)} {f(pt)},{f(cy-top*0.92)} "
                 f"C {f(pt+6)},{f(cy-top*0.75)} {f(cx+rx*0.35)},{f(cy-top*0.65)} {f(cx+rx*0.62)},{f(cy-top*0.35)} "
                 f"C {f(cx+rx-4)},{f(cy+10)} {f(cx+rx-2)},{f(cy+40)} {f(cx+rx+2)},{f(cy+64)} "
                 f"C {f(cx+rx+6)},{f(cy+56)} {f(cx+rx+9)},{f(cy+40)} {f(cx+rx+10)},{f(cy+20)} "
                 f"C {f(cx+rx+12)},{f(cy-top*0.4)} {f(cx+rx*0.9)},{f(cy-top-10)} {f(pt)},{f(cy-top-9)} Z")
        det = (f"M {f(pt)},{f(cy-top*0.92)} C {f(cx-rx*0.4)},{f(cy-top*0.95)} {f(cx-rx*0.85)},{f(cy-top*0.6)} {f(cx-rx-2)},{f(cy)} "
               f"M {f(pt)},{f(cy-top*0.92)} C {f(cx+rx*0.4)},{f(cy-top*0.95)} {f(cx+rx*0.85)},{f(cy-top*0.6)} {f(cx+rx+2)},{f(cy)}")
        detb = (f"M {f(cx-rx-6)},{f(cy+60)} C {f(cx-rx-8)},{f(cy+120)} {f(cx-rx-12)},{f(yb-60)} {f(cx-rx-14)},{f(yb-14)} "
                f"M {f(cx+rx+6)},{f(cy+60)} C {f(cx+rx+8)},{f(cy+120)} {f(cx+rx+12)},{f(yb-60)} {f(cx+rx+14)},{f(yb-14)} "
                f"M {f(cx-rx-18)},{f(cy+90)} C {f(cx-rx-20)},{f(cy+140)} {f(cx-rx-22)},{f(yb-50)} {f(cx-rx-22)},{f(yb-24)} "
                f"M {f(cx+rx+18)},{f(cy+90)} C {f(cx+rx+20)},{f(cy+140)} {f(cx+rx+22)},{f(yb-50)} {f(cx+rx+22)},{f(yb-24)}")
        return back, front, det, detb
    if kind == "sweep":
        yb = hip + 4
        back = (f"M {f(cx)},{f(cy-top-8)} C {f(cx+rx*1.2)},{f(cy-top-8)} {f(cx+rx+12)},{f(cy-top*0.2)} {f(cx+rx+10)},{f(cy+30)} "
                f"C {f(cx+rx+12)},{f(cy+90)} {f(cx+rx+14)},{f(yb-40)} {f(cx+rx+24)},{f(yb)} "
                f"C {f(cx+rx+6)},{f(yb+4)} {f(cx+rx-10)},{f(yb-4)} {f(cx+rx-14)},{f(yb-10)} L {f(cx-rx+14)},{f(yb-10)} "
                f"C {f(cx-rx+10)},{f(yb-4)} {f(cx-rx-6)},{f(yb+4)} {f(cx-rx-24)},{f(yb)} "
                f"C {f(cx-rx-14)},{f(yb-40)} {f(cx-rx-12)},{f(cy+90)} {f(cx-rx-10)},{f(cy+30)} "
                f"C {f(cx-rx-12)},{f(cy-top*0.2)} {f(cx-rx*1.2)},{f(cy-top-8)} {f(cx)},{f(cy-top-8)} Z")
        pt = cx + rx * 0.45
        front = (f"M {f(pt)},{f(cy-top-7)} C {f(cx+rx*1.1)},{f(cy-top-4)} {f(cx+rx+8)},{f(cy-top*0.3)} {f(cx+rx+6)},{f(cy+30)} "
                 f"C {f(cx+rx+2)},{f(cy+20)} {f(cx+rx-1)},{f(cy-6)} {f(cx+rx-6)},{f(cy-top*0.5)} "
                 f"C {f(cx+rx*0.6)},{f(cy-top*0.75)} {f(pt+4)},{f(cy-top*0.82)} {f(pt)},{f(cy-top*0.86)} "
                 f"C {f(cx+rx*0.1)},{f(cy-top*0.55)} {f(cx-rx*0.4)},{f(cy-top*0.32)} {f(cx-rx-4)},{f(cy-12)} "
                 f"C {f(cx-rx-10)},{f(cy+10)} {f(cx-rx-6)},{f(cy+36)} {f(cx-rx-12)},{f(cy+44)} "
                 f"C {f(cx-rx-14)},{f(cy+20)} {f(cx-rx-14)},{f(cy-top*0.5)} {f(cx-rx*0.6)},{f(cy-top-2)} "
                 f"C {f(cx-rx*0.2)},{f(cy-top-9)} {f(pt-14)},{f(cy-top-8)} {f(pt)},{f(cy-top-7)} Z")
        det = ""
        return back, front, det, ""
    # zigzag (E)
    yb = hip + 10
    W = rx + 14
    back = (f"M {f(cx)},{f(cy-top-10)} C {f(cx+W*1.0)},{f(cy-top-10)} {f(cx+W+2)},{f(cy-top*0.3)} {f(cx+W)},{f(cy+20)} "
            f"L {f(cx+W+8)},{f(yb-14)} L {f(cx+W-6)},{f(yb-30)} L {f(cx+W-12)},{f(yb)} L {f(cx+W-24)},{f(yb-22)} L {f(cx+W-34)},{f(yb-6)} "
            f"L {f(cx+W-40)},{f(yb-22)} L {f(cx-W+40)},{f(yb-22)} L {f(cx-W+34)},{f(yb-6)} L {f(cx-W+24)},{f(yb-22)} "
            f"L {f(cx-W+12)},{f(yb)} L {f(cx-W+6)},{f(yb-30)} L {f(cx-W-8)},{f(yb-14)} L {f(cx-W)},{f(cy+20)} "
            f"C {f(cx-W-2)},{f(cy-top*0.3)} {f(cx-W*1.0)},{f(cy-top-10)} {f(cx)},{f(cy-top-10)} Z")
    bl = cy - top * 0.3
    front = (f"M {f(cx)},{f(cy-top-9)} C {f(cx+rx*0.95)},{f(cy-top-9)} {f(cx+rx+9)},{f(cy-top*0.5)} {f(cx+rx+8)},{f(cy+8)} "
             f"L {f(cx+rx+4)},{f(cy+46)} L {f(cx+rx-4)},{f(cy+16)} "
             f"C {f(cx+rx-6)},{f(cy-6)} {f(cx+rx-10)},{f(bl+2)} {f(cx+rx-18)},{f(bl-2)} "
             f"L {f(cx+rx*0.55)},{f(bl+8)} L {f(cx+rx*0.3)},{f(bl-4)} L {f(cx+rx*0.08)},{f(bl+6)} L {f(cx)},{f(bl-10)} "
             f"L {f(cx-rx*0.08)},{f(bl+6)} L {f(cx-rx*0.3)},{f(bl-4)} L {f(cx-rx*0.55)},{f(bl+8)} L {f(cx-rx+18)},{f(bl-2)} "
             f"C {f(cx-rx+10)},{f(bl+2)} {f(cx-rx+6)},{f(cy-6)} {f(cx-rx+4)},{f(cy+16)} L {f(cx-rx-4)},{f(cy+46)} L {f(cx-rx-8)},{f(cy+8)} "
             f"C {f(cx-rx-9)},{f(cy-top*0.5)} {f(cx-rx*0.95)},{f(cy-top-9)} {f(cx)},{f(cy-top-9)} Z")
    return back, front, "", ""


def bow(pen, S):
    if S.get("no_bow"):
        return ""
    h = S["head"]
    bx, by = CX - h.get("hair_rx", h["rx"]) * 0.62, h["cy"] - h["top"] * 0.92
    k = S["bowk"]
    c, sh = S["bow"], S["bow_sh"]
    s = {"geo": 1.0, "puff": 1.15, "organic": 1.0, "clean": 0.85, "cherry": 1.0}[k]
    t = f'transform="translate({f(bx)} {f(by)}) rotate(-14) scale({s})"'
    if k == "geo":
        loops = (pen.shape("M 0,0 L -30,-17 Q -34,-1 -30,15 Z", c, sh)
                 + pen.shape("M 0,0 L 30,-17 Q 34,-1 30,15 Z", c, sh)
                 + pen.shape("M -4,2 L -10,30 L -2,26 L 2,4 Z", c, sh) + pen.shape("M 4,2 L 12,28 L 4,26 L 0,4 Z", c, sh)
                 + pen.shape(ell(0, 0, 6, 6), sh))
    elif k == "puff":
        loops = (pen.shape("M -2,0 C -14,-26 -44,-24 -40,-2 C -38,16 -16,16 -2,4 Z", c, sh)
                 + pen.shape("M 2,0 C 14,-26 44,-24 40,-2 C 38,16 16,16 2,4 Z", c, sh)
                 + pen.shape(ell(0, 1, 8, 7.5), c, sh))
    elif k == "organic":
        loops = (pen.shape("M -4,4 C -8,14 -14,24 -20,32 L -11,35 C -6,26 -1,16 2,6 Z", c, sh)
                 + pen.shape("M 4,4 C 6,14 8,24 8,34 L 17,32 C 15,22 11,12 7,4 Z", c, sh)
                 + pen.shape("M -2,-1 C -22,-30 -52,-22 -46,2 C -42,18 -20,14 -2,6 Z", c, sh,
                             extra=pen.line("M -8,0 C -20,-12 -34,-14 -40,-6 M -8,4 C -20,6 -32,8 -40,6", 1.3, sh))
                 + pen.shape("M 4,-1 C 18,-30 46,-26 42,-2 C 40,16 18,14 4,6 Z", c, sh,
                             extra=pen.line("M 10,0 C 18,-12 30,-14 36,-6 M 10,4 C 20,6 30,6 36,4", 1.3, sh))
                 + pen.shape(ell(1, 2, 7.5, 8), c, sh))
    elif k == "clean":
        loops = (pen.shape("M 0,0 C -10,-20 -36,-20 -34,-2 C -33,12 -12,12 0,4 Z", c, sh)
                 + pen.shape("M 0,0 C 10,-20 36,-20 34,-2 C 33,12 12,12 0,4 Z", c, sh)
                 + pen.shape(ell(0, 1.5, 6, 6.5), sh))
    else:  # cherry
        loops = (pen.shape("M -4,4 L -14,30 L -5,28 L 2,6 Z", c, sh) + pen.shape("M 4,4 L 12,30 L 20,26 L 7,4 Z", c, sh)
                 + pen.shape("M -2,0 C -14,-28 -46,-26 -42,-2 C -40,16 -16,14 -2,6 Z", c, sh)
                 + pen.shape("M 4,0 C 16,-28 48,-26 44,-2 C 42,16 18,14 4,6 Z", c, sh)
                 + pen.shape(ell(1, 2, 8, 8), c, sh)
                 + pen.line("M 1,10 C 2,18 -2,24 -6,30 M 1,10 C 4,18 8,24 10,29", 1.6, "#4f6b3a")
                 + pen.shape(ell(-7, 34, 5.5, 5.5), "#c8243f", "#951a30") + pen.shape(ell(11, 33, 5.5, 5.5), "#c8243f", "#951a30")
                 + '<circle cx="-9" cy="32" r="1.5" fill="#fff" opacity="0.8"/><circle cx="9" cy="31" r="1.5" fill="#fff" opacity="0.8"/>')
    return rig(f"{pen.p}-bow", (bx, by), piece(f"{pen.p}-bow-piece", "Hair bow", f"<g {t}>{loops}</g>"))


# ------------------------------------------------------------------ body

def sweater_pattern(pen, S, x0, x1, y):
    P = S["pattern"]
    k = S["hstyle"]
    out = []
    if k == "geo":     # A: one bold stripe + dots
        out.append(f'<rect x="{f(x0)}" y="{f(y)}" width="{f(x1-x0)}" height="6" fill="{P}"/>')
        for i in range(int((x1 - x0) // 12) + 1):
            out.append(f'<circle cx="{f(x0+6+i*12)}" cy="{f(y+16)}" r="2.2" fill="{P}"/>')
    elif k == "puff":  # B: big snowflake on the chest
        cx, cy = CX, y + 14
        for a in range(3):
            ang = math.pi / 3 * a
            out.append(pen.line(f"M {f(cx-math.cos(ang)*11)},{f(cy-math.sin(ang)*11)} L {f(cx+math.cos(ang)*11)},{f(cy+math.sin(ang)*11)}", 2.6, P))
        out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="3" fill="{P}"/>')
        out.append(f'<rect x="{f(x0)}" y="{f(y-12)}" width="{f(x1-x0)}" height="4" rx="2" fill="{P}"/>')
    elif k == "organic":  # C: Nordic rows
        out.append(f'<rect x="{f(x0)}" y="{f(y-8)}" width="{f(x1-x0)}" height="2" fill="{P}"/>')
        for i in range(int((x1 - x0) // 9)):
            xx = x0 + 5 + i * 9
            out.append(f'<path d="M {f(xx-2.5)},{f(y-14)} l 2.5,-2.5 l 2.5,2.5 l -2.5,2.5 Z" fill="{P}"/>')
        cx, cy = CX, y + 8
        for a in range(4):
            ang = math.pi / 4 * a
            out.append(pen.line(f"M {f(cx-math.cos(ang)*8)},{f(cy-math.sin(ang)*8)} L {f(cx+math.cos(ang)*8)},{f(cy+math.sin(ang)*8)}", 1.8, P))
        for sx in (-22, 22):
            out.append(f'<path d="M {f(CX+sx-3)},{f(cy)} l 3,-3 l 3,3 l -3,3 Z" fill="{P}"/>')
        out.append(f'<rect x="{f(x0)}" y="{f(y+22)}" width="{f(x1-x0)}" height="2" fill="{P}"/>')
        pts = " ".join(f"{f(x0+i*6)},{f(y+28+(3 if i%2 else -3))}" for i in range(int((x1-x0)//6)+1))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{P}" stroke-width="1.8"/>')
    elif k == "sweep":   # D: clean double stripe + star
        out.append(f'<rect x="{f(x0)}" y="{f(y)}" width="{f(x1-x0)}" height="4" fill="{P}"/>')
        out.append(f'<rect x="{f(x0)}" y="{f(y+8)}" width="{f(x1-x0)}" height="2" fill="{P}"/>')
    else:  # E: cherry band
        out.append(f'<rect x="{f(x0)}" y="{f(y-6)}" width="{f(x1-x0)}" height="3" fill="{P}"/>')
        for i in range(-2, 3):
            xx = CX + i * 20
            out.append(pen.line(f"M {f(xx)},{f(y+2)} q 1,-6 5,-8 M {f(xx)},{f(y+2)} q 3,-5 9,-5", 1.3, "#4f6b3a"))
            out.append(f'<circle cx="{f(xx-1)}" cy="{f(y+6)}" r="3.4" fill="{P}"/><circle cx="{f(xx+7)}" cy="{f(y+5)}" r="3.4" fill="{P}"/>')
        out.append(f'<rect x="{f(x0)}" y="{f(y+16)}" width="{f(x1-x0)}" height="3" fill="{P}"/>')
    return "".join(out)


def build(key, prefix, expr="neutral", look=(0, 0)):
    """Return (svg_inner, geo_overlay, pivots) for one option in the 300x600 box."""
    S = dict(OPTIONS[key])
    pen = Pen(S, prefix)
    B, h = S["body"], S["head"]
    p = prefix
    sk, sksh, hr, hrsh = S["skin"], S["skin_sh"], S["hair"], S["hair_sh"]
    sw_c, sw_sh = S["sweater"], S["sweater_sh"]
    hp = head_shape(CX, h["cy"], h["rx"], h["top"], h["bot"], *h["k"])
    pivots = {}

    # joints
    hipY = B["sk0"] + 8
    hipL, hipR = (CX - B["hipx"], hipY), (CX + B["hipx"], hipY)
    kneeL, kneeR = (CX - B["hipx"] - 1, B["knee"]), (CX + B["hipx"] + 1, B["knee"])
    ankY = GROUND - B["foot"][1] * 0.95
    ankL, ankR = (CX - B["hipx"] - 2, ankY), (CX + B["hipx"] + 2, ankY)
    shY = B["sy"] + B["armr"] * 0.9
    shL, shR = (CX - B["sx"] + B["armr"] * 0.5, shY), (CX + B["sx"] - B["armr"] * 0.5, shY)
    elL, elR = (CX - B["elbow"][0], B["elbow"][1]), (CX + B["elbow"][0], B["elbow"][1])
    wrL, wrR = (CX - B["wrist"][0], B["wrist"][1]), (CX + B["wrist"][0], B["wrist"][1])
    neckTop = h["cy"] + h["bot"] * 0.8
    neckBase = (CX, B["sy"])
    waist = (CX, B["hip"])

    # ---- hair back
    hb, hf, hdet, hdetb = hair_paths(S)
    hair_back = piece(f"{p}-hair-back-piece", "Back hair",
                      pen.shape(hb, hr, hrsh, extra=pen.line(hdetb, 1.4, S["hair_sh"] if S["outline"] == "ink" else "#3e3038") if hdetb else ""))
    out = [rig(f"{p}-hair-back", neckBase, hair_back, follow=f"{p}-head")]

    # ---- legs
    for side, hip, knee, ank in ((-1, hipL, kneeL, ankL), (1, hipR, kneeR, ankR)):
        s = "L" if side < 0 else "R"
        thigh = piece(f"{p}-thigh-{s}", f"Thigh {s}", pen.shape(capsule(*hip, *knee, B["thr"], B["shr"] + 0.5), sk, sksh,
                                                                            outline=capsule_outline(*hip, *knee, B["thr"], B["shr"] + 0.5, True, False)))
        shin = piece(f"{p}-shin-{s}", f"Lower leg {s}", pen.shape(capsule(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8), sk, sksh,
                                                                                   outline=capsule_outline(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8, False, False)))
        st = B["knee"] + (ankY - B["knee"]) * 0.42
        sock = piece(f"{p}-sock-{s}", f"Sock {s}", pen.shape(capsule(knee[0] + side * 0.4, st, ank[0], ank[1] + 2, B["shr"] + 2.2, B["shr"] + 1.6),
                                                             SOCK, SOCK_SH,
                                                             extra="".join(pen.line(f"M {f(ank[0]-B['shr']-3)},{f(st+i*7)} q {f(B['shr']+3)},4 {f(2*B['shr']+6)},0", 1.1, SOCK_SH) for i in range(1, 4))
                                                             if S["outline"] == "ink" else ""))
        fl, fh = B["foot"]
        fx, fy = ank[0] + side * fl * 0.25, GROUND
        fd = (f"M {f(fx-side*fl*0.45)},{f(fy-fh)} C {f(fx+side*fl*0.2)},{f(fy-fh-2)} {f(fx+side*fl*0.62)},{f(fy-fh*0.7)} {f(fx+side*fl*0.62)},{f(fy-fh*0.25)} "
              f"Q {f(fx+side*fl*0.62)},{f(fy)} {f(fx+side*fl*0.3)},{f(fy)} L {f(fx-side*fl*0.42)},{f(fy)} "
              f"Q {f(fx-side*fl*0.62)},{f(fy)} {f(fx-side*fl*0.6)},{f(fy-fh*0.4)} Q {f(fx-side*fl*0.58)},{f(fy-fh)} {f(fx-side*fl*0.45)},{f(fy-fh)} Z")
        strap = pen.line(f"M {f(fx-side*fl*0.48)},{f(fy-fh*0.72)} L {f(fx+side*fl*0.42)},{f(fy-fh*0.72)}", 2.2, "#4c3c47")
        foot = piece(f"{p}-foot-{s}", f"Foot {s}", pen.shape(fd, SHOE, SHOE_SH) + strap
                     + f'<circle cx="{f(fx+side*fl*0.32)}" cy="{f(fy-fh*0.72)}" r="1.8" fill="#d9b46c"/>'
                     + f'<path d="{ell(fx-side*fl*0.1, fy-fh*0.4, fl*0.2, 1.6)}" fill="#fff" opacity="0.25"/>')
        out.append(rig(f"{p}-leg-{s}", hip, thigh + rig(f"{p}-knee-{s}", knee, shin + sock + rig(f"{p}-ankle-{s}", ank, foot))))
        pivots.update({f"hip {s}": hip, f"knee {s}": knee, f"ankle {s}": ank})

    # ---- skirt
    if B["hem"] == "pleat":
        n = 8
        w1, y1 = B["skw1"], B["sk1"]
        pts = [(CX - w1 + i * (2 * w1 / n), y1 + (4 if i % 2 else -2)) for i in range(n + 1)]
        sd = (f"M {f(CX-B['skw0'])},{f(B['sk0'])} L {f(CX+B['skw0'])},{f(B['sk0'])} L {f(CX+w1)},{f(y1-2)} "
              + " ".join(f"L {f(x)},{f(y)}" for x, y in reversed(pts)) + " Z")
        pl = "".join(pen.line(f"M {f(CX + (x-CX)*B['skw0']/w1)},{f(B['sk0']+4)} L {f(x)},{f(y)}", 1.2, S["skirt_sh"]) for x, y in pts[1:-1])
    elif B["hem"] == "round":
        sd = rtrap(CX, B["sk0"], B["sk1"], B["skw0"], B["skw1"], 6, 16, 4)
        pl = "".join(pen.line(f"M {f(CX+i*16*B['skw0']/B['skw1'])},{f(B['sk0']+6)} L {f(CX+i*16)},{f(B['sk1']-4)}", 1.4, S["skirt_sh"]) for i in (-3, -1, 1, 3))
    else:
        sd = rtrap(CX, B["sk0"], B["sk1"], B["skw0"], B["skw1"], 4, 4, 0)
        pl = "".join(f'<path d="M {f(CX+i*B["skw0"]/2.2)},{f(B["sk0"]+2)} L {f(CX+i*B["skw1"]/2.2-1.5)},{f(B["sk1"])} L {f(CX+i*B["skw1"]/2.2+1.5)},{f(B["sk1"])} Z" fill="{S["skirt_sh"]}" opacity="0.7"/>' for i in (-1, 1))
    out.append(piece(f"{p}-skirt", "Skirt", pen.shape(sd, S["skirt"], S["skirt_sh"], extra=pl)))

    # ---- torso, neck, arms, head (nested rig)
    torso_d = rtrap(CX, B["sy"], B["hip"], B["sx"], B["wx"], B["torso_r"][0], B["torso_r"][1], B["bulge"])
    pat = sweater_pattern(pen, S, CX - B["sx"] - 6, CX + B["sx"] + 6, B["sy"] + (B["hip"] - B["sy"]) * 0.36)
    hem = "".join(pen.line(f"M {f(CX+i)},{f(B['hip']-9)} L {f(CX+i)},{f(B['hip']-1)}", 1, sw_sh) for i in range(-B["wx"] + 4, B["wx"] - 2, 5))
    torso = piece(f"{p}-torso-piece", "Torso / sweater", pen.shape(torso_d, sw_c, sw_sh, extra=pat + hem))
    nr = B["neck"][1]
    neck = piece(f"{p}-neck", "Neck", pen.shape(capsule(CX, neckTop - 6, CX, B["sy"] + 2, nr, nr + 0.5), sk, sksh,
                                                 extra=f'<path d="{ell(CX, neckTop, nr*1.6, 7)}" fill="{sksh}"/>'))
    collar = piece(f"{p}-collar", "Turtleneck", pen.shape(rtrap(CX, B["sy"] - 10, B["sy"] + 6, nr + 4, nr + 8, 5, 4), sw_c, sw_sh,
                                                         extra="".join(pen.line(f"M {f(CX+i)},{f(B['sy']-8)} L {f(CX+i)},{f(B['sy']+4)}", 1, sw_sh) for i in range(-nr - 4, nr + 6, 4))))
    arms = []
    for side, sh_, el, wr in ((-1, shL, elL, wrL), (1, shR, elR, wrR)):
        s = "L" if side < 0 else "R"
        up = piece(f"{p}-upperarm-{s}", f"Upper arm {s}", pen.shape(capsule(*sh_, *el, B["armr"], B["foreR"] + 0.6), sw_c, sw_sh,
                                                                                   outline=capsule_outline(*sh_, *el, B["armr"], B["foreR"] + 0.6, True, False)))
        fore = piece(f"{p}-forearm-{s}", f"Forearm {s}", pen.shape(capsule(*el, *wr, B["foreR"] + 0.6, B["foreR"]), sw_c, sw_sh,
                                                                              outline=capsule_outline(*el, *wr, B["foreR"] + 0.6, B["foreR"], False, False)))
        cdx, cdy = wr[0] - el[0], wr[1] - el[1]
        L = math.hypot(cdx, cdy)
        cuff = piece(f"{p}-cuff-{s}", f"Cuff {s}", pen.shape(capsule(wr[0] - cdx / L * 7, wr[1] - cdy / L * 7, wr[0] - cdx / L * 1, wr[1] - cdy / L * 1, B["foreR"] + 1.2, B["foreR"] + 1.2), sw_c, sw_sh,
                                                         extra="".join(pen.line(f"M {f(wr[0]+i)},{f(wr[1]-9)} L {f(wr[0]+i)},{f(wr[1]+2)}", 1, sw_sh) for i in range(-10, 12, 3))))
        hr_ = B["hand"]
        hx, hy = wr[0] + side * 1, wr[1] + hr_ * 0.95
        if S["hstyle"] == "puff":
            hd = ell(hx, hy, hr_, hr_ * 1.05)
            thumb = pen.shape(ell(hx - side * hr_ * 0.75, hy - hr_ * 0.3, hr_ * 0.38, hr_ * 0.5), sk, sksh)
        else:
            hd = (f"M {f(hx-hr_*0.8)},{f(hy-hr_*0.9)} L {f(hx+hr_*0.8)},{f(hy-hr_*0.9)} C {f(hx+hr_*1.05)},{f(hy)} {f(hx+hr_*0.8)},{f(hy+hr_*1.15)} {f(hx)},{f(hy+hr_*1.2)} "
                  f"C {f(hx-hr_*0.8)},{f(hy+hr_*1.15)} {f(hx-hr_*1.05)},{f(hy)} {f(hx-hr_*0.8)},{f(hy-hr_*0.9)} Z")
            thumb = pen.shape(capsule(hx - side * hr_ * 0.75, hy - hr_ * 0.5, hx - side * hr_ * 0.95, hy + hr_ * 0.35, hr_ * 0.3, hr_ * 0.26), sk, sksh)
        hand = piece(f"{p}-hand-{s}", f"Hand {s}", pen.shape(hd, sk, sksh) + thumb)
        arms.append(rig(f"{p}-arm-{s}", sh_, up + rig(f"{p}-elbow-{s}", el, fore + cuff + rig(f"{p}-wrist-{s}", wr, hand))))
        pivots.update({f"shoulder {s}": sh_, f"elbow {s}": el, f"wrist {s}": wr})

    # head
    face = piece(f"{p}-face", "Head / face", pen.shape(hp, sk, sksh, sd=(S["sd"][0] + 2, 2)))
    ears = ""
    ears_front = ""
    if S.get("ears"):
        # ears peek out over the side hair (hair tucked behind them), each with a small pearl stud
        ey_ = h["cy"] + S["eye"]["ey"] + 7
        ear_svg = ""
        for s_ in (-1, 1):
            x0 = CX + s_ * (h["rx"] + 1.5)
            X = lambda u: f(x0 + s_ * u)
            d = (f"M {X(-4)},{f(ey_-8)} C {X(2)},{f(ey_-12)} {X(8)},{f(ey_-7)} {X(7.5)},{f(ey_-1)} "
                 f"C {X(7)},{f(ey_+5)} {X(4)},{f(ey_+9)} {X(0.5)},{f(ey_+9.5)} C {X(-2)},{f(ey_+9.5)} {X(-4)},{f(ey_+7)} {X(-4.5)},{f(ey_+4)} Z")
            inner = f"M {X(-0.5)},{f(ey_-5)} C {X(3.5)},{f(ey_-6.5)} {X(5)},{f(ey_-2)} {X(3.5)},{f(ey_+1.5)} C {X(2.5)},{f(ey_+3.5)} {X(0.5)},{f(ey_+3)} {X(0)},{f(ey_+5)}"
            px, py = x0 + s_ * 1.2, ey_ + 9.5
            pearl = (f'<circle cx="{f(px)}" cy="{f(py)}" r="2.5" fill="#fbf5ec" stroke="#d8c6b2" stroke-width="0.9"/>'
                     f'<circle cx="{f(px-0.8)}" cy="{f(py-0.8)}" r="0.8" fill="#ffffff"/>')
            ear_svg += (piece(f"{p}-ear-{'L' if s_ < 0 else 'R'}", f"Ear {'L' if s_ < 0 else 'R'}", pen.shape(d, sk, sksh))
                    + pen.line(inner, 1.2, sksh)
                    + piece(f"{p}-earring-{'L' if s_ < 0 else 'R'}", f"Earring {'L' if s_ < 0 else 'R'}", pearl))
        ears_front = ear_svg
    eyes = rig(f"{p}-eyes", (CX, h["cy"] + S["eye"]["ey"]),
               eye(pen, S, -1, expr, look) + eye(pen, S, 1, expr, look))
    det_f = pen.line(hdet, 1.4, S["hair_sh"] if S["outline"] == "ink" else "#46363f") if hdet else ""
    shine = ""
    if S["shade"] or S["hstyle"] in ("geo",):
        # a simple highlight band on the crown
        shine = (f'<path d="M {f(CX-h.get("hair_rx", h["rx"])*0.55)},{f(h["cy"]-h["top"]*0.78)} Q {f(CX)},{f(h["cy"]-h["top"]*1.02)} {f(CX+h.get("hair_rx", h["rx"])*0.5)},{f(h["cy"]-h["top"]*0.8)}" '
                 f'fill="none" stroke="{"#4d3b45" if S["hstyle"] != "geo" else "#4a3a43"}" stroke-width="{4 if S["hstyle"] != "puff" else 6}" stroke-linecap="round" opacity="0.9"/>')
    front_hair = piece(f"{p}-hair-front", "Front hair", pen.shape(hf, hr, hrsh, extra=det_f + shine))
    head = rig(f"{p}-head", (CX, neckTop),
               face + ears + cheeks(pen, S) + nose(pen, S) + eyes + brows(pen, S, expr) + mouth(pen, S, expr) + front_hair + ears_front + bow(pen, S))
    pivots.update({"neck": (CX, neckTop), "waist": waist})
    torso_rig = rig(f"{p}-torso", waist, torso + neck + collar + "".join(arms) + head)
    out.append(torso_rig)
    inner = rig(f"{p}-root", (CX, hipY), "".join(out))

    # ---- construction overlay: the primitives each shape is built from
    G = "#13a8c2"
    g = [f'<g class="geo" fill="none" stroke="{G}" stroke-width="1" stroke-dasharray="4 3">']
    g.append(f'<path d="{ell(CX, h["cy"], h["rx"], h["top"])}"/>')
    if h["bot"] != h["top"]:
        g.append(f'<path d="{ell(CX, h["cy"], h["rx"], h["bot"])}" stroke-dasharray="2 3"/>')
    g.append(f'<path d="M {CX},{f(h["cy"]-h["top"]-30)} L {CX},{GROUND}" stroke-dasharray="1 4"/>')
    ey = h["cy"] + S["eye"]["ey"]
    g.append(f'<path d="M {f(CX-h["rx"]-14)},{f(ey)} L {f(CX+h["rx"]+14)},{f(ey)}"/>')
    g.append(f'<path d="M {f(CX-h["rx"]*0.6)},{f(h["cy"]+S["mouth_y"])} L {f(CX+h["rx"]*0.6)},{f(h["cy"]+S["mouth_y"])}"/>')
    for s in (-1, 1):
        g.append(f'<path d="{ell(CX+s*S["eye"]["ex"], ey, S["eye"]["rx"], S["eye"]["ry"])}" stroke-dasharray="2 2"/>')
    g.append(f'<polygon points="{f(CX-B["sx"])},{B["sy"]} {f(CX+B["sx"])},{B["sy"]} {f(CX+B["wx"])},{B["hip"]} {f(CX-B["wx"])},{B["hip"]}"/>')
    g.append(f'<polygon points="{f(CX-B["skw0"])},{B["sk0"]} {f(CX+B["skw0"])},{B["sk0"]} {f(CX+B["skw1"])},{B["sk1"]} {f(CX-B["skw1"])},{B["sk1"]}"/>')
    bones = [(neckBase, (CX, neckTop)), (waist, neckBase), ((CX, hipY), waist), (shL, elL), (elL, wrL), (shR, elR), (elR, wrR),
             (hipL, kneeL), (kneeL, ankL), (hipR, kneeR), (kneeR, ankR), (neckBase, shL), (neckBase, shR), ((CX, hipY), hipL), ((CX, hipY), hipR)]
    for a, b in bones:
        g.append(f'<path d="M {f(a[0])},{f(a[1])} L {f(b[0])},{f(b[1])}" stroke="#e0457b" stroke-dasharray="none" stroke-width="1.4"/>')
    g.append(f'<path d="M 0,{GROUND} L 300,{GROUND}"/>')
    pivots["root"] = (CX, hipY)
    pivots["neck base"] = neckBase
    for name, (x, y) in pivots.items():
        g.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.4" fill="#fff" stroke="#e0457b" stroke-dasharray="none" stroke-width="1.4"/>')
    g.append("</g>")
    return inner, "".join(g), pivots
