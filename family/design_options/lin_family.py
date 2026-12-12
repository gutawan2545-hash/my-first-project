"""The Lin family (minus Ruoxi): native-SVG characters in Ruoxi's Option A style
(flat colour, self outline in each shape's shade colour, front view only, chubby proportions).

Ruoxi is the style reference, not a face template: every member here has their own head
construction, eyes, brows, nose, mouth, hair, body shape and proportion.
Each character is drawn in the same 300 x 600 box (feet on GROUND), on one shared scale, so the
lineup shows true relative heights. No raster images anywhere.
"""
import math
from ruoxi_vector import (f, nid, capsule, capsule_outline, head_shape, rtrap, ell, Pen, piece, rig, CX, GROUND)

BASE = dict(outline="self", sw=0, self_w=1.4, ink="#2b2027", shade=False, sd=(5, 4))
INK = "#2b2027"


# ------------------------------------------------------------------ shared helpers

def soft_cheeks(p, cy, dx, dy, rx, ry, col="#f4a0ab", op=0.5):
    g = nid(p + "ck")
    return piece(f"{p}-cheeks", "Cheeks",
                 f'<radialGradient id="{g}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
                 f'<stop offset="0.55" stop-color="{col}" stop-opacity="{op*0.55}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
                 + "".join(f'<path d="{ell(CX+s*dx, cy+dy, rx, ry)}" fill="url(#{g})"/>' for s in (-1, 1)))


def ear(pen, p, side, x0, y, sk, sksh, k=1.0):
    X = lambda u: f(x0 + side * u * k)
    Y = lambda v: f(y + v * k)
    d = (f"M {X(-4)},{Y(-8)} C {X(2)},{Y(-12)} {X(8)},{Y(-7)} {X(7.5)},{Y(-1)} "
         f"C {X(7)},{Y(5)} {X(4)},{Y(9)} {X(0.5)},{Y(9.5)} C {X(-2)},{Y(9.5)} {X(-4)},{Y(7)} {X(-4.5)},{Y(4)} Z")
    inner = f"M {X(-0.5)},{Y(-5)} C {X(3.5)},{Y(-6.5)} {X(5)},{Y(-2)} {X(3.5)},{Y(1.5)} C {X(2.5)},{Y(3.5)} {X(0.5)},{Y(3)} {X(0)},{Y(5)}"
    s = "L" if side < 0 else "R"
    return piece(f"{p}-ear-{s}", f"Ear {s}", pen.shape(d, sk, sksh) + pen.line(inner, 1.2, sksh))


def foot(pen, p, side, ank, fl, fh, c, csh, kind):
    fx, fy = ank[0] + side * fl * 0.25, GROUND
    fd = (f"M {f(fx-side*fl*0.45)},{f(fy-fh)} C {f(fx+side*fl*0.2)},{f(fy-fh-2)} {f(fx+side*fl*0.62)},{f(fy-fh*0.7)} {f(fx+side*fl*0.62)},{f(fy-fh*0.25)} "
          f"Q {f(fx+side*fl*0.62)},{f(fy)} {f(fx+side*fl*0.3)},{f(fy)} L {f(fx-side*fl*0.42)},{f(fy)} "
          f"Q {f(fx-side*fl*0.62)},{f(fy)} {f(fx-side*fl*0.6)},{f(fy-fh*0.4)} Q {f(fx-side*fl*0.58)},{f(fy-fh)} {f(fx-side*fl*0.45)},{f(fy-fh)} Z")
    x0, x1 = fx - fl * 0.7, fx + fl * 0.7
    if kind == "sneaker":
        extra = (f'<rect x="{f(x0)}" y="{f(fy-fh*0.32)}" width="{f(x1-x0)}" height="{f(fh)}" fill="#f6f1ec"/>'
                 f'<rect x="{f(x0)}" y="{f(fy-fh*0.32)}" width="{f(x1-x0)}" height="1.4" fill="#cfc4bd"/>'
                 + pen.line(f"M {f(fx-side*fl*0.05)},{f(fy-fh*0.82)} l {f(side*7)},0 M {f(fx-side*fl*0.02)},{f(fy-fh*0.62)} l {f(side*7)},0", 1.4, "#f6f1ec"))
    elif kind == "loafer":
        extra = (pen.line(f"M {f(fx-side*fl*0.3)},{f(fy-fh*0.78)} Q {f(fx+side*fl*0.1)},{f(fy-fh*0.6)} {f(fx+side*fl*0.42)},{f(fy-fh*0.72)}", 1.8, csh)
                 + f'<rect x="{f(x0)}" y="{f(fy-3)}" width="{f(x1-x0)}" height="4" fill="{csh}"/>')
    else:  # flat with a tiny bow
        bx, by = fx + side * fl * 0.22, fy - fh * 0.78
        extra = f'<path d="{ell(bx-2.4, by, 2.6, 1.8)} {ell(bx+2.4, by, 2.6, 1.8)}" fill="{csh}"/>'
    s = "L" if side < 0 else "R"
    return piece(f"{p}-foot-{s}", f"Foot {s}", pen.shape(fd, c, csh, extra=extra))


def hand(pen, p, side, wr, r, sk, sksh):
    hx, hy = wr[0] + side * 1, wr[1] + r * 0.95
    hd = (f"M {f(hx-r*0.8)},{f(hy-r*0.9)} L {f(hx+r*0.8)},{f(hy-r*0.9)} C {f(hx+r*1.05)},{f(hy)} {f(hx+r*0.8)},{f(hy+r*1.15)} {f(hx)},{f(hy+r*1.2)} "
          f"C {f(hx-r*0.8)},{f(hy+r*1.15)} {f(hx-r*1.05)},{f(hy)} {f(hx-r*0.8)},{f(hy-r*0.9)} Z")
    thumb = pen.shape(capsule(hx - side * r * 0.75, hy - r * 0.5, hx - side * r * 0.95, hy + r * 0.35, r * 0.3, r * 0.26), sk, sksh)
    s = "L" if side < 0 else "R"
    return piece(f"{p}-hand-{s}", f"Hand {s}", pen.shape(hd, sk, sksh) + thumb)


def tuft_arc(cx, cy, ax, ay, n, bump, pointy=False, a0=math.pi, a1=2 * math.pi):
    """Outer hair edge from angle a0 to a1 on an ellipse, made of n rounded (or pointed) tufts."""
    pts = [(cx + ax * math.cos(a0 + (a1 - a0) * i / n), cy + ay * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    d = ""
    for i in range(n):
        am = a0 + (a1 - a0) * (i + 0.5) / n
        cxp, cyp = cx + (ax + bump) * math.cos(am), cy + (ay + bump) * math.sin(am)
        if pointy:
            d += f" L {f(cxp)},{f(cyp)} L {f(pts[i+1][0])},{f(pts[i+1][1])}"
        else:
            d += f" Q {f(cxp)},{f(cyp)} {f(pts[i+1][0])},{f(pts[i+1][1])}"
    return pts[0], d


def glasses(p, cx, y, ex, kind, col, w=1.8):
    out = []
    lens = []
    for s in (-1, 1):
        x = cx + s * ex
        if kind == "round":
            lens.append(ell(x, y, 11.5, 10.5))
        else:  # soft rectangle
            a, b, r = 13.5, 10, 4.5
            lens.append(f"M {f(x-a+r)},{f(y-b)} L {f(x+a-r)},{f(y-b)} Q {f(x+a)},{f(y-b)} {f(x+a)},{f(y-b+r)} L {f(x+a)},{f(y+b-r-1)} "
                        f"Q {f(x+a)},{f(y+b)} {f(x+a-r-1)},{f(y+b)} L {f(x-a+r+1)},{f(y+b)} Q {f(x-a)},{f(y+b)} {f(x-a)},{f(y+b-r-1)} "
                        f"L {f(x-a)},{f(y-b+r)} Q {f(x-a)},{f(y-b)} {f(x-a+r)},{f(y-b)} Z")
    for d in lens:
        out.append(f'<path d="{d}" fill="#ffffff" fill-opacity="0.16" stroke="{col}" stroke-width="{w}"/>')
    hx = 11.5 if kind == "round" else 13.5
    bx0, bx1 = cx - ex + hx, cx + ex - hx
    out.append(f'<path d="M {f(bx0)},{f(y-2)} Q {f(cx)},{f(y-6)} {f(bx1)},{f(y-2)}" fill="none" stroke="{col}" stroke-width="{w}"/>')
    # small lens glint, one per lens
    for s in (-1, 1):
        x = cx + s * ex
        out.append(f'<path d="M {f(x+4)},{f(y-6)} l 3.5,3.5" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/>')
    return piece(f"{p}-glasses", "Glasses", "".join(out))


def temples(p, cx, y, ex, kind, col, ear_x):
    hx = 11.5 if kind == "round" else 13.5
    d = " ".join(f"M {f(cx+s*(ex+hx))},{f(y-3)} L {f(cx+s*ear_x)},{f(y-1)}" for s in (-1, 1))
    return piece(f"{p}-glasses-arms", "Glasses arms", f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>')


# ------------------------------------------------------------------ the body builder

def person(C, p):
    """Build a standing character from its spec C. Returns svg inner (300 x 600 box)."""
    S = dict(BASE, **C.get("style", {}))
    pen = Pen(S, p)
    B, h = C["body"], C["head"]
    sk, sksh = C["skin"], C["skin_sh"]
    top_c, top_sh = C["top"], C["top_sh"]
    low_c, low_sh = C["lower"], C["lower_sh"]
    out = []

    hipY = B["hip"] + 6
    hipL, hipR = (CX - B["hipx"], hipY), (CX + B["hipx"], hipY)
    kneeL, kneeR = (CX - B["hipx"] - 1, B["knee"]), (CX + B["hipx"] + 1, B["knee"])
    fl, fh = B["foot"]
    ankY = GROUND - fh * 0.95
    ankL, ankR = (CX - B["hipx"] - 2, ankY), (CX + B["hipx"] + 2, ankY)
    shY = B["sy"] + B["armr"] * 0.9
    shL, shR = (CX - B["sx"] + B["armr"] * 0.5, shY), (CX + B["sx"] - B["armr"] * 0.5, shY)
    elL, elR = (CX - B["elbow"][0], B["elbow"][1]), (CX + B["elbow"][0], B["elbow"][1])
    wrL, wrR = (CX - B["wrist"][0], B["wrist"][1]), (CX + B["wrist"][0], B["wrist"][1])
    neckTop = h["cy"] + h["bot"] * 0.8
    neckBase = (CX, B["sy"])
    waist = (CX, B["hip"])

    # ---- back hair (behind everything)
    hb = C["hair_fn"](C, "back")
    if hb:
        out.append(rig(f"{p}-hair-back", neckBase, piece(f"{p}-hair-back-piece", "Back hair", hb), follow=f"{p}-head"))

    # ---- legs + lower garment
    lk = C["lower_kind"]
    legs = []
    for side, hip, knee, ank in ((-1, hipL, kneeL, ankL), (1, hipR, kneeR, ankR)):
        s = "L" if side < 0 else "R"
        if lk == "pants":
            th = piece(f"{p}-thigh-{s}", f"Trouser thigh {s}", pen.shape(capsule(*hip, *knee, B["thr"], B["shr"] + 0.5), low_c, low_sh,
                                                                             outline=capsule_outline(*hip, *knee, B["thr"], B["shr"] + 0.5, True, False)))
            sh_ = piece(f"{p}-shin-{s}", f"Trouser leg {s}", pen.shape(capsule(*knee, ank[0], ank[1] - 2, B["shr"] + 0.5, B["shr"] + 1.2), low_c, low_sh,
                                                                          outline=capsule_outline(*knee, ank[0], ank[1] - 2, B["shr"] + 0.5, B["shr"] + 1.2, False, True),
                                                                          extra=pen.line(f"M {f(ank[0]-B['shr'])},{f(ank[1]-9)} L {f(ank[0]+B['shr'])},{f(ank[1]-9)}", 1.3, low_sh)
                                                                          if C.get("cuffs") else ""))
            legs.append(rig(f"{p}-leg-{s}", hip, th + rig(f"{p}-knee-{s}", knee, sh_ + rig(f"{p}-ankle-{s}", ank,
                        foot(pen, p, side, ank, fl, fh, *C["shoe"])))))
        else:   # bare legs (skirt or shorts), optional socks
            th = piece(f"{p}-thigh-{s}", f"Thigh {s}", pen.shape(capsule(*hip, *knee, B["thr"], B["shr"] + 0.5), sk, sksh,
                                                                     outline=capsule_outline(*hip, *knee, B["thr"], B["shr"] + 0.5, True, False)))
            shin = piece(f"{p}-shin-{s}", f"Lower leg {s}", pen.shape(capsule(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8), sk, sksh,
                                                                          outline=capsule_outline(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8, False, False)))
            sock = ""
            if C.get("sock"):
                sc, ssh, frac = C["sock"]
                st = B["knee"] + (ankY - B["knee"]) * frac
                sock = piece(f"{p}-sock-{s}", f"Sock {s}", pen.shape(capsule(knee[0], st, ank[0], ank[1] + 2, B["shr"] + 1.6, B["shr"] + 1.2), sc, ssh,
                                                                     extra=(f'<rect x="{f(ank[0]-B["shr"]-3)}" y="{f(st-1)}" width="{f(2*B["shr"]+6)}" height="3" fill="{C["sock_band"]}"/>'
                                                                            if C.get("sock_band") else "")))
            legs.append(rig(f"{p}-leg-{s}", hip, th + rig(f"{p}-knee-{s}", knee, shin + sock + rig(f"{p}-ankle-{s}", ank,
                        foot(pen, p, side, ank, fl, fh, *C["shoe"])))))
    out += legs

    if lk == "pants":
        pel = rtrap(CX, B["hip"] - 8, hipY + 16, B["hipx"] + B["thr"] + 1, B["hipx"] + B["thr"] + 2, 4, 12, 0)
        fly = pen.line(f"M {f(CX)},{f(B['hip'])} L {f(CX)},{f(hipY+12)}", 1.3, low_sh)
        out.append(piece(f"{p}-pelvis", "Trousers top", pen.shape(pel, low_c, low_sh, extra=fly)))
    elif lk == "shorts":
        L = B["shorts"]
        for side, hip, knee in ((-1, hipL, kneeL), (1, hipR, kneeR)):
            s = "L" if side < 0 else "R"
            ex_ = hip[0] + (knee[0] - hip[0]) * L, hip[1] + (knee[1] - hip[1]) * L
            out.append(piece(f"{p}-shorts-{s}", f"Shorts leg {s}", pen.shape(capsule(*hip, *ex_, B["thr"] + 2.5, B["thr"] + 2), low_c, low_sh,
                                                                              extra=pen.line(f"M {f(ex_[0]-B['thr']-3)},{f(ex_[1]+B['thr']-6)} L {f(ex_[0]+B['thr']+3)},{f(ex_[1]+B['thr']-6)}", 1.3, low_sh))))
        pel = rtrap(CX, B["hip"] - 8, hipY + 14, B["hipx"] + B["thr"] + 2, B["hipx"] + B["thr"] + 3, 4, 10, 0)
        out.append(piece(f"{p}-pelvis", "Shorts top", pen.shape(pel, low_c, low_sh, extra=pen.line(f"M {f(CX)},{f(B['hip'])} L {f(CX)},{f(hipY+10)}", 1.3, low_sh))))
    else:  # long soft A-line skirt with a curved hem and fold lines
        y0, y1, w0, w1 = B["sk0"], B["sk1"], B["skw0"], B["skw1"]
        sd = (f"M {f(CX-w0)},{f(y0)} L {f(CX+w0)},{f(y0)} C {f(CX+w0+6)},{f(y0+40)} {f(CX+w1)},{f(y1-30)} {f(CX+w1+2)},{f(y1-4)} "
              f"Q {f(CX+w1*0.75)},{f(y1+3)} {f(CX+w1*0.5)},{f(y1)} Q {f(CX+w1*0.25)},{f(y1+5)} {f(CX)},{f(y1+1)} "
              f"Q {f(CX-w1*0.25)},{f(y1+5)} {f(CX-w1*0.5)},{f(y1)} Q {f(CX-w1*0.75)},{f(y1+3)} {f(CX-w1-2)},{f(y1-4)} "
              f"C {f(CX-w1)},{f(y1-30)} {f(CX-w0-6)},{f(y0+40)} {f(CX-w0)},{f(y0)} Z")
        folds = "".join(pen.line(f"M {f(CX+i*w0*0.5)},{f(y0+14)} Q {f(CX+i*w1*0.45)},{f((y0+y1)/2)} {f(CX+i*w1*0.5)},{f(y1-2)}", 1.3, low_sh) for i in (-1, 1))
        folds += pen.line(f"M {f(CX)},{f(y0+30)} L {f(CX)},{f(y1-2)}", 1.2, low_sh)
        out.append(piece(f"{p}-skirt", "Skirt", pen.shape(sd, low_c, low_sh, extra=folds)))

    # ---- torso
    tk = C["top_kind"]
    torso_d = rtrap(CX, B["sy"], B["hip"], B["sx"], B["wx"], B["torso_r"][0], B["torso_r"][1], B["bulge"])
    torso_extra = C.get("torso_extra", lambda pen, C: "")(pen, C)
    behind = ""
    if tk == "hoodie":   # hood lying behind the neck
        behind = piece(f"{p}-hood", "Hood", pen.shape(
            f"M {f(CX-34)},{f(B['sy']+8)} C {f(CX-40)},{f(B['sy']-18)} {f(CX+40)},{f(B['sy']-18)} {f(CX+34)},{f(B['sy']+8)} Z", top_sh, top_sh))
    torso = piece(f"{p}-torso-piece", "Torso / top", pen.shape(torso_d, top_c, top_sh, extra=torso_extra))
    nr = B["neck"]
    neck = piece(f"{p}-neck", "Neck", pen.shape(capsule(CX, neckTop - 6, CX, B["sy"] + 2, nr, nr + 0.5), sk, sksh,
                                                 extra=f'<path d="{ell(CX, neckTop, nr*1.6, 7)}" fill="{sksh}"/>'))
    collar = C.get("collar_fn", lambda pen, C, p: "")(pen, C, p)

    arms = []
    for side, sh_, el, wr in ((-1, shL, elL, wrL), (1, shR, elR, wrR)):
        s = "L" if side < 0 else "R"
        if C.get("short_sleeve"):
            skin_up = pen.shape(capsule(*sh_, *el, B["armr"] - 1.5, B["foreR"]), sk, sksh,
                                outline=capsule_outline(*sh_, *el, B["armr"] - 1.5, B["foreR"], True, False))
            mid = (sh_[0] + (el[0] - sh_[0]) * 0.6, sh_[1] + (el[1] - sh_[1]) * 0.6)
            sleeve = pen.shape(capsule(*sh_, *mid, B["armr"] + 0.5, B["armr"] + 1.5), top_c, top_sh,
                               extra=pen.line(f"M {f(mid[0]-B['armr']-3)},{f(mid[1]+B['armr']-3)} L {f(mid[0]+B['armr']+3)},{f(mid[1]+B['armr']-3)}", 1.2, top_sh))
            up = piece(f"{p}-upperarm-{s}", f"Upper arm {s}", skin_up + sleeve)
            fore = piece(f"{p}-forearm-{s}", f"Forearm {s}", pen.shape(capsule(*el, *wr, B["foreR"], B["foreR"] - 0.8), sk, sksh,
                                                                          outline=capsule_outline(*el, *wr, B["foreR"], B["foreR"] - 0.8, False, False)))
            cuff = ""
        else:
            up = piece(f"{p}-upperarm-{s}", f"Upper arm {s}", pen.shape(capsule(*sh_, *el, B["armr"], B["foreR"] + 0.6), top_c, top_sh,
                                                                           outline=capsule_outline(*sh_, *el, B["armr"], B["foreR"] + 0.6, True, False)))
            fore = piece(f"{p}-forearm-{s}", f"Forearm {s}", pen.shape(capsule(*el, *wr, B["foreR"] + 0.6, B["foreR"]), top_c, top_sh,
                                                                          outline=capsule_outline(*el, *wr, B["foreR"] + 0.6, B["foreR"], False, False)))
            cdx, cdy = wr[0] - el[0], wr[1] - el[1]
            L = math.hypot(cdx, cdy)
            cc, csh = C.get("cuff", (top_c, top_sh))
            cuff = piece(f"{p}-cuff-{s}", f"Cuff {s}", pen.shape(capsule(wr[0] - cdx / L * 7, wr[1] - cdy / L * 7, wr[0] - cdx / L, wr[1] - cdy / L,
                                                                         B["foreR"] + 1.2, B["foreR"] + 1.2), cc, csh))
        arms.append(rig(f"{p}-arm-{s}", sh_, up + rig(f"{p}-elbow-{s}", el, fore + cuff + rig(f"{p}-wrist-{s}", wr,
                    hand(pen, p, side, wr, B["hand"], sk, sksh)))))

    head = rig(f"{p}-head", (CX, neckTop), C["face_fn"](pen, C, p))
    out.append(rig(f"{p}-torso", waist, behind + torso + neck + collar + "".join(arms) + head))
    return rig(f"{p}-root", (CX, hipY), "".join(out))


def face_base(pen, C, p):
    h = C["head"]
    hp = head_shape(CX, h["cy"], h["rx"], h["top"], h["bot"], *h["k"])
    return piece(f"{p}-face", "Head / face", pen.shape(hp, C["skin"], C["skin_sh"], sd=(7, 2)))


# Dad, Mom and the older brother share Ruoxi's face shape (head rx/top/bot/k) by the user's request;
# their eyes, brows, nose, mouth, hair and accessories stay their own.

# ================================================================== DAD 林志远
# Broad, squarer face with a full jaw; small kind eyes behind soft-rectangle glasses, thick level
# brows, a broad rounded nose, neat moustache over a warm closed smile. Short side-parted hair
# with grey temples. Tallest, broad shoulders, soft round belly.

def dad_hair(C, part):
    if part == "back":
        return ""
    h = C["head"]; cx, cy, rx, top = CX, h["cy"], h["rx"], h["top"]
    pen = Pen(dict(BASE), "dad")
    px = cx - rx * 0.36
    d = (f"M {f(cx-rx-1)},{f(cy+6)} C {f(cx-rx-7)},{f(cy-top*0.55)} {f(cx-rx*0.75)},{f(cy-top-11)} {f(cx-6)},{f(cy-top-12)} "
         f"C {f(cx+rx*0.55)},{f(cy-top-17)} {f(cx+rx+10)},{f(cy-top*0.75)} {f(cx+rx+2)},{f(cy+6)} "
         f"L {f(cx+rx-3)},{f(cy+6)} C {f(cx+rx-4)},{f(cy-top*0.28)} {f(cx+rx*0.72)},{f(cy-top*0.55)} {f(cx+rx*0.3)},{f(cy-top*0.6)} "
         f"C {f(cx+4)},{f(cy-top*0.64)} {f(px+10)},{f(cy-top*0.66)} {f(px)},{f(cy-top*0.76)} "
         f"C {f(px-10)},{f(cy-top*0.6)} {f(cx-rx*0.78)},{f(cy-top*0.52)} {f(cx-rx+3)},{f(cy-top*0.22)} L {f(cx-rx+3)},{f(cy+6)} Z")
    grey = "".join(pen.line(f"M {f(cx+s*(rx-1))},{f(cy+2)} Q {f(cx+s*(rx+2))},{f(cy-top*0.3)} {f(cx+s*(rx-4))},{f(cy-top*0.55)}", 2.2, "#9a9096") for s in (-1, 1))
    det = pen.line(f"M {f(px)},{f(cy-top*0.76)} Q {f(px+6)},{f(cy-top-4)} {f(px+22)},{f(cy-top-11)} "
                   f"M {f(cx+6)},{f(cy-top*0.68)} Q {f(cx+rx*0.5)},{f(cy-top*0.95)} {f(cx+rx*0.85)},{f(cy-top*0.6)}", 1.5, "#463c42")
    return piece("dad-hair-front", "Hair", pen.shape(d, C["hair"], C["hair_sh"], extra=grey + det))


def dad_face(pen, C, p):
    h = C["head"]; cy = h["cy"]; ink = INK
    ex, ey = 23, 8
    eyes = ""
    for s in (-1, 1):
        x, y = CX + s * ex, cy + ey
        eyes += piece(f"{p}-eye-{'L' if s<0 else 'R'}", "Eye",
                      f'<path d="{ell(x, y, 4.3, 5.4)}" fill="{ink}"/><circle cx="{f(x-1.3)}" cy="{f(y-2)}" r="1.4" fill="#fff"/>'
                      + pen.line(f"M {f(x+s*8.5)},{f(y+1)} l {f(s*3.5)},1.6 M {f(x+s*8)},{f(y+5)} l {f(s*3.2)},-0.4", 1.2, C["skin_sh"]))
    brows = ""
    for s in (-1, 1):
        x, y = CX + s * ex, cy + ey - 17
        brows += pen.shape(capsule(x - s * 10, y - 1, x + s * 11, y + 2, 3, 2.4), C["hair"], C["hair_sh"])
    nx, ny = CX + 1, cy + 24
    nose = (f"M {f(nx)},{f(ny-9)} C {f(nx+5)},{f(ny-9)} {f(nx+9)},{f(ny-2)} {f(nx+9)},{f(ny+2)} C {f(nx+9)},{f(ny+6)} {f(nx+5)},{f(ny+7)} {f(nx)},{f(ny+7)} "
            f"C {f(nx-5)},{f(ny+7)} {f(nx-9)},{f(ny+6)} {f(nx-9)},{f(ny+2)} C {f(nx-9)},{f(ny-2)} {f(nx-5)},{f(ny-9)} {f(nx)},{f(ny-9)} Z")
    my = cy + 44
    mx = CX + 1
    must = (f"M {f(mx-15)},{f(my-6)} C {f(mx-12)},{f(my-13)} {f(mx-4)},{f(my-13)} {f(mx)},{f(my-10)} C {f(mx+4)},{f(my-13)} {f(mx+12)},{f(my-13)} {f(mx+15)},{f(my-6)} "
            f"C {f(mx+10)},{f(my-3)} {f(mx+4)},{f(my-4)} {f(mx)},{f(my-6)} C {f(mx-4)},{f(my-4)} {f(mx-10)},{f(my-3)} {f(mx-15)},{f(my-6)} Z")
    mouth = pen.line(f"M {f(mx-10)},{f(my)} Q {f(mx)},{f(my+7)} {f(mx+10)},{f(my)}", 2.3, "#5a2b30")
    er = []
    for s in (-1, 1):
        er.append(ear(pen, p, s, CX + s * (h["rx"] - 1), cy + 8, C["skin"], C["skin_sh"], 1.15))
    return (er[0] + er[1] + face_base(pen, C, p)
            + soft_cheeks(p, cy, 33, 30, 11, 6, op=0.35)
            + piece(f"{p}-nose", "Nose", pen.shape(nose, "#efc0a8", C["skin_sh"]) + f'<path d="{ell(nx-3, ny-2, 2, 1.4)}" fill="#fbd9c6"/>')
            + rig(f"{p}-eyes", (CX, cy + ey), eyes) + piece(f"{p}-brows", "Eyebrows", brows)
            + piece(f"{p}-moustache", "Moustache", pen.shape(must, C["hair"], C["hair_sh"]))
            + piece(f"{p}-mouth", "Mouth", mouth)
            + temples(p, CX, cy + ey, ex, "rect", "#5a463e", h["rx"] + 2)
            + dad_hair(C, "front")
            + glasses(p, CX, cy + ey, ex, "rect", "#5a463e"))


def dad_collar(pen, C, p):
    B = C["body"]; y = B["sy"]
    crew = pen.shape(rtrap(CX, y - 6, y + 7, 16, 20, 6, 5), C["top_sh"], C["top_sh"])
    pts = "".join(pen.shape(f"M {f(CX+s*2)},{f(y+4)} L {f(CX+s*16)},{f(y-6)} L {f(CX+s*20)},{f(y+10)} L {f(CX+s*6)},{f(y+14)} Z", "#f4efe6", "#d9cfc2") for s in (-1, 1))
    return piece(f"{p}-collar", "Shirt collar", crew + pts)


def dad_torso(pen, C):
    B = C["body"]
    rib = f'<rect x="{f(CX-B["wx"]-4)}" y="{f(B["hip"]-11)}" width="{f(2*B["wx"]+8)}" height="11" fill="{C["top_sh"]}"/>'
    rib += "".join(pen.line(f"M {f(CX+i)},{f(B['hip']-10)} L {f(CX+i)},{f(B['hip']-1)}", 1, "#46593f") for i in range(-B["wx"] + 3, B["wx"] - 1, 5))
    # cable knit panel down the front
    cable = "".join(pen.line(f"M {f(CX+s*9)},{f(B['sy']+16)} L {f(CX+s*9)},{f(B['hip']-14)}", 1.3, C["top_sh"]) for s in (-1, 1))
    cable += "".join(f'<path d="M {f(CX-5)},{f(y)} Q {f(CX)},{f(y-5)} {f(CX+5)},{f(y)} Q {f(CX)},{f(y+5)} {f(CX-5)},{f(y)} Z" fill="none" stroke="{C["top_sh"]}" stroke-width="1.3"/>'
                     for y in range(int(B["sy"]) + 22, int(B["hip"]) - 16, 12))
    return cable + rib


DAD = dict(
    skin="#f3cdb3", skin_sh="#e2ad93", hair="#2a2326", hair_sh="#1b1618",
    top="#6d8466", top_sh="#566b50", lower="#4a4248", lower_sh="#363036", top_kind="sweater", lower_kind="pants", cuffs=True,
    cuff=("#566b50", "#46593f"), shoe=("#6b4532", "#4f3224", "loafer"),
    head=dict(cy=222, rx=51, top=62, bot=68, k=(0.552, 0.6, 0.46)),
    body=dict(sy=296, sx=56, hip=408, wx=60, torso_r=(22, 10), bulge=9, armr=14.5, foreR=13, elbow=(70, 352), wrist=(74, 400),
              hand=12.5, neck=12, hipx=23, knee=492, thr=20, shr=17.5, foot=(48, 21)),
    hair_fn=dad_hair, face_fn=dad_face, collar_fn=dad_collar, torso_extra=dad_torso,
)


# ================================================================== MOM 苏婉晴
# Heart-shaped face (full cheekbones, narrow chin), gentle eyes with an upper lid line, thin arched
# brows, small tick nose, soft open smile in rose lips. Shoulder bob with a side part, one side tucked
# behind the ear to show a gold drop earring. Slim, graceful, wine blouse with a cream collar.

def mom_hair(C, part):
    """Neat updo: soft side-swept wave over the forehead, hair smoothed back behind both ears into a bun."""
    h = C["head"]; cx, cy, rx, top = CX, h["cy"], h["rx"], h["top"]
    pen = Pen(dict(BASE), "mom")
    if part == "back":
        R = rx + 7
        cap = (f"M {f(cx-R)},{f(cy+18)} L {f(cx-R)},{f(cy)} A {f(R)} {f(top+8)} 0 0 1 {f(cx+R)},{f(cy)} L {f(cx+R)},{f(cy+18)} "
               f"Q {f(cx)},{f(cy+30)} {f(cx-R)},{f(cy+18)} Z")
        bx, by = cx + 8, cy - top - 16
        bun = ell(bx, by, 24, 20)
        swirl = pen.line(f"M {f(bx-14)},{f(by+4)} C {f(bx-12)},{f(by-14)} {f(bx+16)},{f(by-14)} {f(bx+14)},{f(by+2)} "
                         f"M {f(bx-6)},{f(by+8)} C {f(bx-4)},{f(by-4)} {f(bx+8)},{f(by-4)} {f(bx+8)},{f(by+6)}", 1.5, "#46363f")
        pin = pen.shape(capsule(bx - 26, by + 10, bx - 14, by + 2, 2.6, 2.6), "#e3b85a", "#b98a2e")
        return pen.shape(bun, C["hair"], C["hair_sh"], extra=swirl) + pin + pen.shape(cap, C["hair"], C["hair_sh"])
    px = cx + 16
    ty = cy - top - 8
    o = rx + 7
    left = (f"M {f(px)},{f(ty)} C {f(cx-rx*0.5)},{f(ty-1)} {f(cx-o)},{f(cy-top*0.6)} {f(cx-o)},{f(cy)} "
            f"C {f(cx-o)},{f(cy+8)} {f(cx-o+1)},{f(cy+14)} {f(cx-o+4)},{f(cy+18)} "
            f"C {f(cx-rx)},{f(cy+12)} {f(cx-rx+1)},{f(cy+2)} {f(cx-rx+3)},{f(cy-top*0.2)} "
            f"C {f(cx-rx+6)},{f(cy-top*0.5)} {f(cx-rx*0.62)},{f(cy-top*0.48)} {f(cx-rx*0.38)},{f(cy-top*0.56)} "
            f"C {f(cx-rx*0.1)},{f(cy-top*0.68)} {f(px-14)},{f(cy-top*0.6)} {f(px)},{f(cy-top*0.76)} Z")
    right = (f"M {f(px)},{f(ty)} C {f(cx+rx*0.7)},{f(ty+2)} {f(cx+o)},{f(cy-top*0.6)} {f(cx+o)},{f(cy)} "
             f"C {f(cx+o)},{f(cy+8)} {f(cx+o-1)},{f(cy+14)} {f(cx+o-4)},{f(cy+18)} "
             f"C {f(cx+rx)},{f(cy+12)} {f(cx+rx-1)},{f(cy+2)} {f(cx+rx-3)},{f(cy-top*0.2)} "
             f"C {f(cx+rx-5)},{f(cy-top*0.45)} {f(cx+rx*0.55)},{f(cy-top*0.66)} {f(px)},{f(cy-top*0.76)} Z")
    det = pen.line(f"M {f(px)},{f(cy-top*0.76)} C {f(cx-rx*0.2)},{f(cy-top*0.92)} {f(cx-rx*0.75)},{f(cy-top*0.62)} {f(cx-rx-2)},{f(cy-6)} "
                   f"M {f(px+6)},{f(cy-top*0.8)} C {f(cx+rx*0.5)},{f(cy-top*0.9)} {f(cx+rx*0.85)},{f(cy-top*0.5)} {f(cx+rx+3)},{f(cy-4)}", 1.4, "#46363f")
    shine = f'<path d="M {f(cx-rx*0.6)},{f(cy-top*0.86)} Q {f(cx-rx*0.1)},{f(cy-top-5)} {f(cx+rx*0.2)},{f(cy-top*0.99)}" fill="none" stroke="#4a3a43" stroke-width="4" stroke-linecap="round"/>'
    return piece("mom-hair-front", "Hair", pen.shape(left, C["hair"], C["hair_sh"], extra=det + shine) + pen.shape(right, C["hair"], C["hair_sh"]))


def mom_face(pen, C, p):
    h = C["head"]; cy = h["cy"]; ink = INK
    ex, ey = 20, 9
    eyes = ""
    for s in (-1, 1):
        x, y = CX + s * ex, cy + ey
        rx, ry = 4.6, 6.0
        lid = pen.line(f"M {f(x-s*rx*1.3)},{f(y-ry*0.35)} Q {f(x)},{f(y-ry*1.6)} {f(x+s*rx*1.5)},{f(y-ry*0.55)}", 1.9, ink)
        lash = "".join(pen.line(f"M {f(x+s*rx*(1.2+0.25*i))},{f(y-ry*(0.75-0.18*i))} l {f(s*3)},{f(-2.4+0.5*i)}", 1.3, ink) for i in range(2))
        eyes += piece(f"{p}-eye-{'L' if s<0 else 'R'}", "Eye",
                      f'<path d="{ell(x, y, rx, ry)}" fill="{ink}"/><circle cx="{f(x-1.4)}" cy="{f(y-2.2)}" r="1.5" fill="#fff"/>' + lid + lash)
    brows = "".join(pen.line(f"M {f(CX+s*(ex-9))},{f(cy+ey-14)} Q {f(CX+s*(ex+1))},{f(cy+ey-21)} {f(CX+s*(ex+11))},{f(cy+ey-15)}", 2.1, "#3e2c33") for s in (-1, 1))
    nx, ny = CX + 1, cy + 27
    nose = pen.line(f"M {f(nx-3)},{f(ny)} Q {f(nx)},{f(ny+3)} {f(nx+3.5)},{f(ny-0.5)}", 2, C["skin_sh"])
    mx, my, w = CX + 1, cy + 42, 10
    d = (f"M {f(mx-w)},{f(my)} Q {f(mx)},{f(my+2.5)} {f(mx+w)},{f(my)} C {f(mx+w*0.85)},{f(my+w*0.8)} {f(mx-w*0.85)},{f(my+w*0.8)} {f(mx-w)},{f(my)} Z")
    c = nid(p + "m")
    mouth = (f'<path d="{d}" fill="#6b1f33"/><clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'
             f'<rect x="{f(mx-w)}" y="{f(my-2)}" width="{f(2*w)}" height="4.2" fill="#fffaf5"/></g>'
             f'<path d="{d}" fill="none" stroke="#b84a62" stroke-width="2" stroke-linejoin="round"/>')
    def drop(exx, eyy):
        return (f'<path d="M {f(exx)},{f(eyy-4)} L {f(exx)},{f(eyy+3)}" stroke="#c99a3e" stroke-width="1.4"/>'
                f'<path d="M {f(exx)},{f(eyy+2)} C {f(exx+4)},{f(eyy+6)} {f(exx+3.5)},{f(eyy+11)} {f(exx)},{f(eyy+11)} C {f(exx-3.5)},{f(eyy+11)} {f(exx-4)},{f(eyy+6)} {f(exx)},{f(eyy+2)} Z" fill="#e3b85a" stroke="#c99a3e" stroke-width="1"/>'
                f'<circle cx="{f(exx-1)}" cy="{f(eyy+6.5)}" r="1" fill="#fff4d0"/>')
    return (face_base(pen, C, p) + soft_cheeks(p, cy, 30, 26, 10, 6, op=0.45)
            + piece(f"{p}-nose", "Nose", nose) + rig(f"{p}-eyes", (CX, cy + ey), eyes) + piece(f"{p}-brows", "Eyebrows", brows)
            + piece(f"{p}-mouth", "Mouth", mouth) + mom_hair(C, "front")
            + "".join(ear(pen, p, s_, CX + s_ * (h["rx"] + 0.5), cy + 12, C["skin"], C["skin_sh"], 1.0)
                      + piece(f"{p}-earring-{'L' if s_<0 else 'R'}", "Earring", drop(CX + s_ * (h["rx"] + 3), cy + 26)) for s_ in (-1, 1)))


def mom_collar(pen, C, p):
    B = C["body"]; y = B["sy"]
    lobes = "".join(pen.shape(f"M {f(CX)},{f(y+2)} C {f(CX+s*6)},{f(y-4)} {f(CX+s*20)},{f(y-6)} {f(CX+s*23)},{f(y+2)} "
                              f"C {f(CX+s*25)},{f(y+12)} {f(CX+s*12)},{f(y+18)} {f(CX)},{f(y+8)} Z", "#f6ebdc", "#ddc9b5") for s in (-1, 1))
    return piece(f"{p}-collar", "Blouse collar", lobes)


def mom_torso(pen, C):
    B = C["body"]
    btn = "".join(f'<circle cx="{CX}" cy="{f(y)}" r="2" fill="#f6ebdc"/>' for y in (B["sy"] + 28, B["sy"] + 46, B["sy"] + 64))
    belt = f'<rect x="{f(CX-B["wx"]-4)}" y="{f(B["hip"]-7)}" width="{f(2*B["wx"]+8)}" height="7" fill="#f6ebdc"/>'
    fold = pen.line(f"M {f(CX-B['wx']+8)},{f(B['hip']-18)} q 6,-4 10,-2 M {f(CX+B['wx']-8)},{f(B['hip']-18)} q -6,-4 -10,-2", 1.2, C["top_sh"])
    return btn + belt + fold


MOM = dict(
    skin="#f9d9c6", skin_sh="#ecbda8", hair="#2e2228", hair_sh="#1f171b",
    top="#8e2440", top_sh="#6e1a31", lower="#f1e4d2", lower_sh="#d9c5ae", top_kind="blouse", lower_kind="skirt",
    cuff=("#f6ebdc", "#ddc9b5"), shoe=("#7a1f38", "#5c1729", "flat"),
    head=dict(cy=238, rx=51, top=62, bot=68, k=(0.552, 0.6, 0.46)),
    body=dict(sy=310, sx=44, hip=396, wx=37, torso_r=(18, 6), bulge=1, armr=11.5, foreR=10, elbow=(58, 360), wrist=(60, 404),
              hand=10.5, neck=10, hipx=14, knee=500, thr=13.5, shr=11, foot=(36, 18), sk0=390, sk1=528, skw0=40, skw1=72),
    hair_fn=mom_hair, face_fn=mom_face, collar_fn=mom_collar, torso_extra=mom_torso,
)


# ================================================================== OLDER BROTHER 林宇辰
# Longest face with a defined chin, calm half-lidded eyes behind round glasses, straight thick brows,
# angled line nose, small sideways smirk. Messy fluffy hair with a few flicks at the hairline.
# Tall and lean, muted-blue hoodie, dark jeans, white sneakers.

def bro_hair(C, part):
    if part == "back":
        return ""
    h = C["head"]; cx, cy, rx, top = CX, h["cy"], h["rx"], h["top"]
    pen = Pen(dict(BASE), "bro")
    st, arc = tuft_arc(cx, cy - 4, rx + 6, top + 8, 7, 9, False, math.pi + 0.3, 2 * math.pi - 0.3)
    hl = cy - top * 0.5
    d = (f"M {f(cx-rx-1)},{f(cy+4)} C {f(cx-rx-3)},{f(cy-12)} {f(st[0]-2)},{f(st[1]+10)} {f(st[0])},{f(st[1])}" + arc +
         f" C {f(cx+rx+5)},{f(cy-top*0.3)} {f(cx+rx+3)},{f(cy-12)} {f(cx+rx+1)},{f(cy+4)} L {f(cx+rx-2)},{f(cy+4)} C {f(cx+rx-3)},{f(cy-top*0.3)} {f(cx+rx*0.7)},{f(hl-2)} {f(cx+rx*0.45)},{f(hl)} "
         f"Q {f(cx+rx*0.36)},{f(hl+4)} {f(cx+rx*0.28)},{f(hl+12)} Q {f(cx+rx*0.22)},{f(hl+2)} {f(cx+rx*0.1)},{f(hl-1)} "
         f"Q {f(cx-rx*0.02)},{f(hl+6)} {f(cx-rx*0.1)},{f(hl+16)} Q {f(cx-rx*0.16)},{f(hl+2)} {f(cx-rx*0.3)},{f(hl-2)} "
         f"Q {f(cx-rx*0.42)},{f(hl+3)} {f(cx-rx*0.5)},{f(hl+9)} Q {f(cx-rx*0.52)},{f(hl)} {f(cx-rx*0.6)},{f(hl-3)} C {f(cx-rx*0.85)},{f(hl+2)} {f(cx-rx+2)},{f(cy-top*0.25)} {f(cx-rx+2)},{f(cy+4)} Z")
    det = pen.line(f"M {f(cx-rx*0.3)},{f(cy-top-4)} Q {f(cx-rx*0.1)},{f(cy-top*0.75)} {f(cx-rx*0.05)},{f(hl+8)} "
                   f"M {f(cx+rx*0.35)},{f(cy-top-2)} Q {f(cx+rx*0.3)},{f(cy-top*0.75)} {f(cx+rx*0.2)},{f(hl+2)}", 1.5, "#46363f")
    return piece("bro-hair-front", "Hair", pen.shape(d, C["hair"], C["hair_sh"], extra=det))


def bro_face(pen, C, p):
    h = C["head"]; cy = h["cy"]; ink = INK
    ex, ey = 20, 9
    eyes = ""
    for s in (-1, 1):
        x, y = CX + s * ex, cy + ey
        rx, ry = 4.8, 6.2
        ed = ell(x, y, rx, ry)
        c = nid(p + "e")
        ly = y - ry * 0.2
        eyes += piece(f"{p}-eye-{'L' if s<0 else 'R'}", "Eye",
                      f'<clipPath id="{c}"><path d="{ed}"/></clipPath><path d="{ed}" fill="{ink}"/>'
                      f'<circle cx="{f(x-1.4)}" cy="{f(ly+2.4)}" r="1.3" fill="#fff"/>'
                      f'<g clip-path="url(#{c})"><rect x="{f(x-rx-1)}" y="{f(y-ry-1)}" width="{f(2*rx+2)}" height="{f(ly-(y-ry-1))}" fill="{C["skin"]}"/></g>'
                      + pen.line(f"M {f(x-rx-1.5)},{f(ly+s*0.6)} L {f(x+rx+1.5)},{f(ly-s*0.6)}", 2.4, ink))
    brows = "".join(pen.shape(capsule(CX + s * (ex - 10), cy + ey - 13, CX + s * (ex + 10), cy + ey - 14, 2.3, 2.1), C["hair"], C["hair_sh"]) for s in (-1, 1))
    nx, ny = CX + 2, cy + 26
    nose = pen.line(f"M {f(nx)},{f(ny-9)} L {f(nx+3.5)},{f(ny)} L {f(nx-1.5)},{f(ny+1)}", 1.9, C["skin_sh"])
    mx, my = CX + 1, cy + 45
    mouth = pen.line(f"M {f(mx-8)},{f(my)} Q {f(mx-1)},{f(my+4)} {f(mx+7)},{f(my-2)} M {f(mx+7)},{f(my-2)} l 2,-1", 2.2, "#4a2a2e")
    er = [ear(pen, p, s, CX + s * (h["rx"] - 1), cy + 9, C["skin"], C["skin_sh"], 1.05) for s in (-1, 1)]
    return (er[0] + er[1] + face_base(pen, C, p) + soft_cheeks(p, cy, 29, 30, 9, 5, op=0.25)
            + piece(f"{p}-nose", "Nose", nose) + rig(f"{p}-eyes", (CX, cy + ey), eyes) + piece(f"{p}-brows", "Eyebrows", brows)
            + piece(f"{p}-mouth", "Mouth", mouth)
            + temples(p, CX, cy + ey, ex, "round", "#2f2a2e", h["rx"] + 2)
            + bro_hair(C, "front") + glasses(p, CX, cy + ey, ex, "round", "#2f2a2e", 1.7))


def bro_collar(pen, C, p):
    B = C["body"]; y = B["sy"]
    lip = pen.shape(f"M {f(CX-30)},{f(y+6)} C {f(CX-26)},{f(y-8)} {f(CX+26)},{f(y-8)} {f(CX+30)},{f(y+6)} "
                    f"C {f(CX+18)},{f(y+20)} {f(CX-18)},{f(y+20)} {f(CX-30)},{f(y+6)} Z "
                    f"M {f(CX-13)},{f(y+4)} C {f(CX-6)},{f(y+12)} {f(CX+6)},{f(y+12)} {f(CX+13)},{f(y+4)} C {f(CX+6)},{f(y-1)} {f(CX-6)},{f(y-1)} {f(CX-13)},{f(y+4)} Z",
                    C["top"], C["top_sh"])
    strings = "".join(pen.line(f"M {f(CX+s*7)},{f(y+12)} L {f(CX+s*8)},{f(y+44)}", 1.8, "#f4efe6")
                      + f'<rect x="{f(CX+s*8-1.8)}" y="{f(y+43)}" width="3.6" height="6" rx="1.4" fill="#cfc4bd"/>' for s in (-1, 1))
    return piece(f"{p}-collar", "Hood", lip + strings)


def bro_torso(pen, C):
    B = C["body"]
    pk = (f"M {f(CX-26)},{f(B['hip']-12)} L {f(CX-20)},{f(B['hip']-40)} L {f(CX+20)},{f(B['hip']-40)} L {f(CX+26)},{f(B['hip']-12)} Z")
    rib = f'<rect x="{f(CX-B["wx"]-4)}" y="{f(B["hip"]-10)}" width="{f(2*B["wx"]+8)}" height="10" fill="{C["top_sh"]}"/>'
    return pen.shape(pk, C["top"], C["top_sh"]) + rib


BRO = dict(
    skin="#f6d2bb", skin_sh="#e6b59c", hair="#231c20", hair_sh="#161114",
    top="#6c7f9c", top_sh="#556682", lower="#363c4f", lower_sh="#262b3a", top_kind="hoodie", lower_kind="pants",
    cuff=("#556682", "#46556e"), shoe=("#ece6df", "#c9bfb6", "sneaker"),
    head=dict(cy=216, rx=51, top=62, bot=68, k=(0.552, 0.6, 0.46)),
    body=dict(sy=294, sx=48, hip=414, wx=48, torso_r=(18, 8), bulge=1, armr=12.5, foreR=11, elbow=(62, 356), wrist=(64, 408),
              hand=11.5, neck=11, hipx=19, knee=496, thr=16.5, shr=14, foot=(44, 20)),
    hair_fn=bro_hair, face_fn=bro_face, collar_fn=bro_collar, torso_extra=bro_torso,
)


# ================================================================== LITTLE BROTHER 林小宇
# Round, wide child face with full cheeks, big round eyes, short thick brows (one cocked up),
# tiny dot nose, big grin with a missing tooth, plaster on one cheek. Spiky hair with a cowlick.
# Smallest of the humans, round tummy, mustard tee with a cherry star, denim shorts, red sneakers.

def kid_hair(C, part):
    if part == "back":
        return ""
    h = C["head"]; cx, cy, rx, top = CX, h["cy"], h["rx"], h["top"]
    pen = Pen(dict(BASE), "kid")
    st, arc = tuft_arc(cx, cy - 2, rx + 5, top + 7, 8, 9, True, math.pi + 0.28, 2 * math.pi - 0.28)
    hl = cy - top * 0.48
    d = (f"M {f(cx-rx-1)},{f(cy+2)} C {f(cx-rx-3)},{f(cy-10)} {f(st[0]-2)},{f(st[1]+8)} {f(st[0])},{f(st[1])}" + arc +
         f" C {f(cx+rx+5)},{f(cy-top*0.3)} {f(cx+rx+3)},{f(cy-10)} {f(cx+rx+1)},{f(cy+2)} L {f(cx+rx-3)},{f(cy+2)} C {f(cx+rx-4)},{f(cy-top*0.25)} {f(cx+rx*0.7)},{f(hl-2)} {f(cx+rx*0.5)},{f(hl)} "
         f"L {f(cx+rx*0.36)},{f(hl+10)} L {f(cx+rx*0.2)},{f(hl)} L {f(cx+rx*0.02)},{f(hl+12)} L {f(cx-rx*0.16)},{f(hl)} "
         f"L {f(cx-rx*0.34)},{f(hl+10)} L {f(cx-rx*0.5)},{f(hl)} C {f(cx-rx*0.75)},{f(hl-2)} {f(cx-rx+3)},{f(cy-top*0.25)} {f(cx-rx+3)},{f(cy+2)} Z")
    cow = f"M {f(cx+2)},{f(cy-top-6)} C {f(cx+4)},{f(cy-top-26)} {f(cx+22)},{f(cy-top-30)} {f(cx+24)},{f(cy-top-18)} C {f(cx+16)},{f(cy-top-24)} {f(cx+9)},{f(cy-top-16)} {f(cx+9)},{f(cy-top-5)} Z"
    return piece("kid-hair-front", "Hair", pen.shape(cow, C["hair"], C["hair_sh"]) + pen.shape(d, C["hair"], C["hair_sh"]))


def kid_face(pen, C, p):
    h = C["head"]; cy = h["cy"]; ink = INK
    ex, ey = 20, 8
    eyes = ""
    for s in (-1, 1):
        x, y = CX + s * ex, cy + ey
        eyes += piece(f"{p}-eye-{'L' if s<0 else 'R'}", "Eye",
                      f'<path d="{ell(x, y, 6.2, 7.8)}" fill="{ink}"/><circle cx="{f(x-2)}" cy="{f(y-2.8)}" r="2.3" fill="#fff"/>')
    brows = (pen.shape(capsule(CX - ex - 7, cy + ey - 14, CX - ex + 6, cy + ey - 15, 2.6, 2.4), C["hair"], C["hair_sh"])
             + pen.shape(capsule(CX + ex - 6, cy + ey - 17, CX + ex + 7, cy + ey - 21, 2.4, 2.6), C["hair"], C["hair_sh"]))
    nose = f'<path d="{ell(CX+1, cy+23, 3.2, 2.4)}" fill="#e7a08c"/>'
    mx, my, w = CX + 1, cy + 34, 15
    hh = 12
    d = (f"M {f(mx-w)},{f(my-2)} Q {f(mx)},{f(my+2)} {f(mx+w)},{f(my-2)} C {f(mx+w)},{f(my+hh*0.8)} {f(mx+w*0.5)},{f(my+hh)} {f(mx)},{f(my+hh)} "
         f"C {f(mx-w*0.5)},{f(my+hh)} {f(mx-w)},{f(my+hh*0.8)} {f(mx-w)},{f(my-2)} Z")
    c = nid(p + "m")
    mouth = (f'<path d="{d}" fill="#5c1a2b"/><clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'
             f'<path d="{ell(mx, my+hh+1, w*0.6, hh*0.45)}" fill="#d9607c"/>'
             f'<rect x="{f(mx-w)}" y="{f(my-4)}" width="{f(2*w)}" height="8" fill="#fffaf5"/>'
             f'<rect x="{f(mx+3)}" y="{f(my-4)}" width="4" height="8" fill="#5c1a2b"/></g>'
             f'<path d="{d}" fill="none" stroke="#4a2730" stroke-width="1.6" stroke-linejoin="round"/>')
    px, py = CX - 31, cy + 24
    plaster = (f'<g transform="rotate(-18 {f(px)} {f(py)})"><rect x="{f(px-9)}" y="{f(py-3.6)}" width="18" height="7.2" rx="3.4" fill="#f3dcc0" stroke="#d9bc99" stroke-width="1"/>'
               f'<rect x="{f(px-3.5)}" y="{f(py-3.6)}" width="7" height="7.2" fill="#e8c9a6"/></g>')
    er = [ear(pen, p, s, CX + s * (h["rx"] - 1.5), cy + 8, C["skin"], C["skin_sh"], 1.1) for s in (-1, 1)]
    return (er[0] + er[1] + face_base(pen, C, p) + soft_cheeks(p, cy, 31, 22, 11, 7, op=0.6)
            + piece(f"{p}-nose", "Nose", nose) + rig(f"{p}-eyes", (CX, cy + ey), eyes) + piece(f"{p}-brows", "Eyebrows", brows)
            + piece(f"{p}-mouth", "Mouth", mouth) + piece(f"{p}-plaster", "Plaster", plaster) + kid_hair(C, "front"))


def kid_collar(pen, C, p):
    B = C["body"]; y = B["sy"]
    return piece(f"{p}-collar", "Tee neckline", pen.shape(
        f"M {f(CX-15)},{f(y-2)} C {f(CX-12)},{f(y+11)} {f(CX+12)},{f(y+11)} {f(CX+15)},{f(y-2)} L {f(CX+11)},{f(y-2)} C {f(CX+8)},{f(y+6)} {f(CX-8)},{f(y+6)} {f(CX-11)},{f(y-2)} Z",
        C["top_sh"], C["top_sh"]))


def kid_torso(pen, C):
    B = C["body"]
    cx, cy, R, r = CX, B["sy"] + 38, 13, 5.5
    pts = " ".join(f"{f(cx + (R if i % 2 == 0 else r) * math.cos(-math.pi/2 + i*math.pi/5))},{f(cy + (R if i % 2 == 0 else r) * math.sin(-math.pi/2 + i*math.pi/5))}" for i in range(10))
    return f'<polygon points="{pts}" fill="#b02745" stroke="#8e1f3e" stroke-width="1.4" stroke-linejoin="round"/>'


KID = dict(
    skin="#fadccb", skin_sh="#efbea8", hair="#2b2125", hair_sh="#1c1518",
    top="#e9b347", top_sh="#cc9531", lower="#55688c", lower_sh="#435373", top_kind="tee", lower_kind="shorts", short_sleeve=True,
    sock=("#f7efe6", "#e2d4c6", 0.55), sock_band="#b02745", shoe=("#c23b40", "#972a31", "sneaker"),
    head=dict(cy=322, rx=49, top=56, bot=52, k=(0.6, 0.74, 0.62)),
    body=dict(sy=370, sx=36, hip=448, wx=40, torso_r=(16, 10), bulge=5, armr=10.5, foreR=9.5, elbow=(48, 408), wrist=(51, 442),
              hand=10, neck=9, hipx=14, knee=512, thr=13, shr=11, foot=(36, 19), shorts=0.55),
    hair_fn=kid_hair, face_fn=kid_face, collar_fn=kid_collar, torso_extra=kid_torso,
)


# ================================================================== DELTA 德尔塔 (cat)
# Chunky orange tabby sitting upright: wide round-cheeked head, upright ears, half-lidded smug amber
# eyes, white muzzle and chest, cherry collar with a gold bell, tail curled round the front paws.

def delta(p="delta"):
    pen = Pen(dict(BASE), p)
    OR, OR_SH, ST = "#e79a4a", "#c27434", "#c9702f"
    CR, CR_SH = "#f7e8d2", "#e3ccae"
    out = []
    cx, gy = CX, GROUND
    # tail curling round the front on the viewer's right
    tail = (f"M {f(cx+40)},{f(gy-8)} C {f(cx+70)},{f(gy-10)} {f(cx+78)},{f(gy-34)} {f(cx+70)},{f(gy-50)} "
            f"C {f(cx+66)},{f(gy-58)} {f(cx+58)},{f(gy-56)} {f(cx+60)},{f(gy-48)} C {f(cx+66)},{f(gy-32)} {f(cx+58)},{f(gy-20)} {f(cx+40)},{f(gy-22)} Z")
    out.append(rig(f"{p}-tail", (cx + 40, gy - 14), piece(f"{p}-tail-piece", "Tail", pen.shape(tail, OR, OR_SH,
               extra=f'<path d="M {f(cx+70)},{f(gy-40)} l -10,2 l 0,5 l 11,-2 Z M {f(cx+66)},{f(gy-22)} l -9,-4 l -2,5 l 9,4 Z" fill="{ST}"/>'))))
    body = (f"M {f(cx-30)},{f(gy-92)} C {f(cx-54)},{f(gy-80)} {f(cx-60)},{f(gy-40)} {f(cx-54)},{f(gy-14)} C {f(cx-50)},{f(gy)} {f(cx-40)},{f(gy)} {f(cx-30)},{f(gy)} "
            f"L {f(cx+30)},{f(gy)} C {f(cx+40)},{f(gy)} {f(cx+50)},{f(gy)} {f(cx+54)},{f(gy-14)} C {f(cx+60)},{f(gy-40)} {f(cx+54)},{f(gy-80)} {f(cx+30)},{f(gy-92)} Z")
    stripes = "".join(f'<path d="M {f(cx+s*58)},{f(gy-y)} L {f(cx+s*44)},{f(gy-y-2)} L {f(cx+s*45)},{f(gy-y+4)} L {f(cx+s*58)},{f(gy-y+7)} Z" fill="{ST}"/>' for s in (-1, 1) for y in (58, 40))
    out.append(piece(f"{p}-body", "Body", pen.shape(body, OR, OR_SH, extra=stripes)))
    out.append(piece(f"{p}-chest", "Chest", pen.shape(
        f"M {f(cx-22)},{f(gy-90)} C {f(cx-28)},{f(gy-64)} {f(cx-24)},{f(gy-40)} {f(cx-14)},{f(gy-26)} C {f(cx-6)},{f(gy-20)} {f(cx+6)},{f(gy-20)} {f(cx+14)},{f(gy-26)} "
        f"C {f(cx+24)},{f(gy-40)} {f(cx+28)},{f(gy-64)} {f(cx+22)},{f(gy-90)} Z", CR, CR_SH)))
    for s in (-1, 1):
        lg = (f"M {f(cx+s*26)},{f(gy-60)} C {f(cx+s*28)},{f(gy-36)} {f(cx+s*28)},{f(gy-16)} {f(cx+s*27)},{f(gy-6)} "
              f"C {f(cx+s*26)},{f(gy+1)} {f(cx+s*8)},{f(gy+1)} {f(cx+s*7)},{f(gy-6)} C {f(cx+s*6)},{f(gy-18)} {f(cx+s*7)},{f(gy-38)} {f(cx+s*9)},{f(gy-60)} Z")
        paw = f'<path d="M {f(cx+s*28)},{f(gy-12)} C {f(cx+s*28)},{f(gy+2)} {f(cx+s*6)},{f(gy+2)} {f(cx+s*6)},{f(gy-12)} Z" fill="{CR}"/>'
        toes = pen.line(f"M {f(cx+s*13)},{f(gy-1)} l 0,-5 M {f(cx+s*20)},{f(gy-1)} l 0,-5", 1.2, CR_SH)
        out.append(piece(f"{p}-leg-{'L' if s<0 else 'R'}", "Front leg",
                         pen.shape(lg, OR, OR_SH, extra=f'<path d="M {f(cx+s*27)},{f(gy-40)} L {f(cx+s*8)},{f(gy-38)} L {f(cx+s*8)},{f(gy-34)} L {f(cx+s*27)},{f(gy-36)} Z" fill="{ST}"/>' + paw) + toes))
    # collar + bell
    out.append(piece(f"{p}-collar", "Collar", pen.shape(f"M {f(cx-30)},{f(gy-96)} C {f(cx-12)},{f(gy-86)} {f(cx+12)},{f(gy-86)} {f(cx+30)},{f(gy-96)} "
                                                        f"L {f(cx+30)},{f(gy-88)} C {f(cx+12)},{f(gy-78)} {f(cx-12)},{f(gy-78)} {f(cx-30)},{f(gy-88)} Z", "#9b1d3c", "#76142d")))
    out.append(piece(f"{p}-bell", "Bell", pen.shape(ell(cx, gy - 74, 6.5, 6.5), "#e3b85a", "#b98a2e",
                     extra=f'<path d="M {f(cx-6)},{f(gy-75)} L {f(cx+6)},{f(gy-75)}" stroke="#b98a2e" stroke-width="1.2"/>')
                     + f'<circle cx="{f(cx-2)}" cy="{f(gy-77)}" r="1.4" fill="#fff4d0"/>'))
    # head
    hcx, hcy = cx, gy - 124
    hd = []
    for s in (-1, 1):
        e = f"M {f(hcx+s*44)},{f(hcy-12)} C {f(hcx+s*48)},{f(hcy-36)} {f(hcx+s*44)},{f(hcy-50)} {f(hcx+s*38)},{f(hcy-54)} C {f(hcx+s*28)},{f(hcy-48)} {f(hcx+s*20)},{f(hcy-40)} {f(hcx+s*14)},{f(hcy-30)} Z"
        inner = f"M {f(hcx+s*38)},{f(hcy-22)} C {f(hcx+s*40)},{f(hcy-34)} {f(hcx+s*39)},{f(hcy-42)} {f(hcx+s*36)},{f(hcy-46)} C {f(hcx+s*30)},{f(hcy-42)} {f(hcx+s*26)},{f(hcy-36)} {f(hcx+s*22)},{f(hcy-30)} Z"
        hd.append(piece(f"{p}-ear-{'L' if s<0 else 'R'}", "Ear", pen.shape(e, OR, OR_SH, extra=f'<path d="{inner}" fill="#f0a8a2"/>')))
    head = (f"M {f(hcx)},{f(hcy-40)} C {f(hcx+30)},{f(hcy-40)} {f(hcx+48)},{f(hcy-24)} {f(hcx+50)},{f(hcy)} "
            f"C {f(hcx+56)},{f(hcy+8)} {f(hcx+54)},{f(hcy+16)} {f(hcx+46)},{f(hcy+20)} C {f(hcx+36)},{f(hcy+34)} {f(hcx+18)},{f(hcy+38)} {f(hcx)},{f(hcy+38)} "
            f"C {f(hcx-18)},{f(hcy+38)} {f(hcx-36)},{f(hcy+34)} {f(hcx-46)},{f(hcy+20)} C {f(hcx-54)},{f(hcy+16)} {f(hcx-56)},{f(hcy+8)} {f(hcx-50)},{f(hcy)} "
            f"C {f(hcx-48)},{f(hcy-24)} {f(hcx-30)},{f(hcy-40)} {f(hcx)},{f(hcy-40)} Z")
    marks = "".join(f'<path d="M {f(hcx+x-2.6)},{f(hcy-40)} L {f(hcx+x+2.6)},{f(hcy-40)} L {f(hcx+x*0.8+1.4)},{f(hcy-40+L)} L {f(hcx+x*0.8-1.4)},{f(hcy-40+L)} Z" fill="{ST}"/>'
                    for x, L in ((-10, 15), (0, 19), (10, 15)))
    marks += "".join(f'<path d="M {f(hcx+s*54)},{f(hcy+6)} L {f(hcx+s*42)},{f(hcy+4)} L {f(hcx+s*42)},{f(hcy+9)} L {f(hcx+s*52)},{f(hcy+12)} Z" fill="{ST}"/>' for s in (-1, 1))
    hd.append(piece(f"{p}-head-piece", "Head", pen.shape(head, OR, OR_SH, extra=marks)))
    muzzle = (f"M {f(hcx)},{f(hcy+8)} C {f(hcx+8)},{f(hcy+2)} {f(hcx+24)},{f(hcy+4)} {f(hcx+24)},{f(hcy+18)} C {f(hcx+24)},{f(hcy+30)} {f(hcx+10)},{f(hcy+34)} {f(hcx)},{f(hcy+34)} "
              f"C {f(hcx-10)},{f(hcy+34)} {f(hcx-24)},{f(hcy+30)} {f(hcx-24)},{f(hcy+18)} C {f(hcx-24)},{f(hcy+4)} {f(hcx-8)},{f(hcy+2)} {f(hcx)},{f(hcy+8)} Z")
    hd.append(piece(f"{p}-muzzle", "Muzzle", pen.shape(muzzle, CR, CR_SH)))
    hd.append(soft_cheeks(p, hcy, 30, 14, 9, 5.5, op=0.45))
    eyes = ""
    for s in (-1, 1):
        x, y = hcx + s * 21, hcy - 4
        ed = ell(x, y, 8, 7.5)
        c = nid(p + "e")
        eyes += (f'<clipPath id="{c}"><path d="{ed}"/></clipPath><path d="{ed}" fill="#dba23c"/>'
                 f'<g clip-path="url(#{c})"><path d="{ell(x+s*0.5, y+1.5, 2.8, 6)}" fill="{INK}"/>'
                 f'<circle cx="{f(x-2.6)}" cy="{f(y+0.5)}" r="1.5" fill="#fff"/>'
                 f'<rect x="{f(x-9)}" y="{f(y-9)}" width="18" height="{f(7.5)}" fill="{OR}"/></g>'
                 + pen.line(f"M {f(x-8.5)},{f(y-1.6+s*0.5)} L {f(x+8.5)},{f(y-1.6-s*0.5)}", 2.2, "#5a3a2a")
                 + f'<path d="{ed}" fill="none" stroke="#5a3a2a" stroke-width="1.5"/>')
    hd.append(rig(f"{p}-eyes", (hcx, hcy - 4), piece(f"{p}-eye-pair", "Eyes", eyes)))
    nz = f"M {f(hcx-5)},{f(hcy+11)} L {f(hcx+5)},{f(hcy+11)} Q {f(hcx+4)},{f(hcy+16)} {f(hcx)},{f(hcy+17)} Q {f(hcx-4)},{f(hcy+16)} {f(hcx-5)},{f(hcy+11)} Z"
    mouth = pen.line(f"M {f(hcx-8)},{f(hcy+21)} Q {f(hcx-4)},{f(hcy+26)} {f(hcx)},{f(hcy+20)} Q {f(hcx+4)},{f(hcy+26)} {f(hcx+8)},{f(hcy+21)}", 1.8, "#7a4a3e")
    hd.append(piece(f"{p}-nose", "Nose", f'<path d="{nz}" fill="#c98377"/>') + piece(f"{p}-mouth", "Mouth", mouth))
    wh = "".join(pen.line(f"M {f(hcx+s*26)},{f(hcy+16+i*5)} L {f(hcx+s*44)},{f(hcy+12+i*8)}", 1.1, "#ffffff", 0.9) for s in (-1, 1) for i in (0, 1))
    hd.append(piece(f"{p}-whiskers", "Whiskers", wh))
    out.append(rig(f"{p}-head", (hcx, hcy + 34), "".join(hd)))
    return rig(f"{p}-root", (cx, gy), "".join(out))


CHARS = [
    ("dad", "林志远", "Lín Zhìyuǎn", "คุณพ่อ", DAD),
    ("mom", "苏婉晴", "Sū Wǎnqíng", "คุณแม่", MOM),
    ("bro", "林宇辰", "Lín Yǔchén", "พี่ชาย", BRO),
    ("ruoxi", "林若曦", "Lín Ruòxī", "รั่วซี (ตัวหลัก)", None),
    ("kid", "林小宇", "Lín Xiǎoyǔ", "น้องชาย", KID),
    ("delta", "德尔塔", "Délètǎ", "แมวเดลต้า", "cat"),
]


def render(key, C):
    if C is None:
        import ruoxi_vector as R
        inner, _, _ = R.build("A", "ruoxi")
        return inner
    if C == "cat":
        return delta()
    return person(C, key)
