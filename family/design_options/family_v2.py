"""Lin family — Phase 02 refinement (native SVG, graphic cel shading).

Visible shapes are custom Bezier paths: point rings smoothed with Catmull-Rom -> cubic Beziers.
Joint positions / capsules are kept only as the inner skeleton (rig pivots).
Cel shading = stacked flat colour plates inside each garment: light rim (upper-left),
base, shadow band (lower-right), plus fold plates. No gradients on clothing, no gloss.

Faces and approved choices are reused unchanged:
  Ruoxi face/eyes/nose/mouth/ears from ruoxi_vector (Option A), dad/mom/brother/kid faces from lin_family.
"""
import math
from ruoxi_vector import f, nid, capsule, head_shape, ell, Pen, piece, rig, CX, GROUND
import ruoxi_vector as RV
import lin_family as LF

BASE = dict(outline="self", sw=0, self_w=1.4, ink="#2b2027", shade=False, sd=(5, 4))


# ================================================================== curve toolkit

def sm(P, closed=True, t=1.0):
    """Catmull-Rom through points -> list of cubic segments. A point (x, y, 1) is a sharp corner."""
    n = len(P)
    segs = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[i - 1] if (closed or i > 0) else P[i]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else p2
        k1 = 0 if len(p1) > 2 else t / 6
        k2 = 0 if len(p2) > 2 else t / 6
        c1 = (p1[0] + (p2[0] - p0[0]) * k1, p1[1] + (p2[1] - p0[1]) * k1)
        c2 = (p2[0] - (p3[0] - p1[0]) * k2, p2[1] - (p3[1] - p1[1]) * k2)
        segs.append((p1, c1, c2, p2))
    return segs


def dpath(segs, closed=True):
    d = f"M {f(segs[0][0][0])},{f(segs[0][0][1])}"
    for _, c1, c2, p2 in segs:
        d += f" C {f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d + (" Z" if closed else "")


def opath(segs, skip=()):
    d, last = "", None
    for i, (p1, c1, c2, p2) in enumerate(segs):
        if i in skip:
            last = None
            continue
        if last is None:
            d += f" M {f(p1[0])},{f(p1[1])}"
        d += f" C {f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
        last = p2
    return d.strip()


def blob(P, t=1.0):
    return dpath(sm(P, True, t))


def line_c(P, t=1.0):
    return dpath(sm(P, False, t), closed=False)


def limb(pts, rads, cap0=True, cap1=True, k0=0.95, k1=0.95, hide0=False, hide1=False):
    """Organic tube along a bone polyline: returns (fill path, outline path without the open ends)."""
    n = len(pts)
    tans = []
    for i in range(n):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        tans.append((dx / L, dy / L))
    Lp = [(p[0] - t[1] * r, p[1] + t[0] * r) for p, t, r in zip(pts, tans, rads)]
    Rp = [(p[0] + t[1] * r, p[1] - t[0] * r) for p, t, r in zip(pts, tans, rads)]
    ring = []
    ring += [Lp[0] + ((1,) if not cap0 else ())] + Lp[1:-1] + [Lp[-1] + ((1,) if not cap1 else ())]
    if cap1:
        e, t, r = pts[-1], tans[-1], rads[-1]
        ring.append((e[0] + t[0] * r * k1, e[1] + t[1] * r * k1))
    ring += [Rp[-1] + ((1,) if not cap1 else ())] + list(reversed(Rp[1:-1])) + [Rp[0] + ((1,) if not cap0 else ())]
    if cap0:
        e, t, r = pts[0], tans[0], rads[0]
        ring.append((e[0] - t[0] * r * k0, e[1] - t[1] * r * k0))
    segs = sm(ring)
    skip = set()
    if not cap1:
        skip.add(n - 1)
    elif hide1:
        skip.update({n - 1, n})
    if not cap0:
        skip.add(len(ring) - 1)
    elif hide0:
        skip.update({len(ring) - 1, len(ring) - 2})
    return dpath(segs), opath(segs, skip)


def cres(x1, y1, x2, y2, bend, th):
    """Crescent fold plate between two points, bulging to the left of the direction a->b."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = dy / L, -dx / L
    return blob([(x1, y1, 1), (mx + nx * (bend + th), my + ny * (bend + th)), (x2, y2, 1), (mx + nx * bend, my + ny * bend)])


def wedge(x1, y1, x2, y2, w):
    """Tapered fold plate: point at (x1, y1), width w at (x2, y2)."""
    mx, my = x1 + (x2 - x1) * 0.6, y1 + (y2 - y1) * 0.6
    return blob([(x1, y1, 1), (mx + w * 0.35, my), (x2 + w / 2, y2), (x2, y2 + w * 0.15), (x2 - w / 2, y2), (mx - w * 0.35, my)])


def P(d, fill, op=1):
    return f'<path d="{d}" fill="{fill}"' + (f' opacity="{op}"' if op != 1 else "") + "/>"


def cel(p, d, pal, outline=None, extra="", so=(5, 4), lo=(2.2, 1.6), ow=1.4):
    """Graphic cel shading: light rim upper-left, base, shadow band lower-right, then fold plates (extra)."""
    base, sh, lt = pal["b"], pal["s"], pal.get("l")
    c1 = nid(p + "k")
    s = f'<clipPath id="{c1}"><path d="{d}"/></clipPath><g clip-path="url(#{c1})">'
    if lt:
        c2 = nid(p + "k")
        s += (P(d, lt) + f'<clipPath id="{c2}"><path d="{d}" transform="translate({lo[0]} {lo[1]})"/></clipPath>'
              f'<path d="{d}" fill="{sh}" transform="translate({lo[0]} {lo[1]})"/>'
              f'<g clip-path="url(#{c2})"><path d="{d}" fill="{base}" transform="translate({f(lo[0]-so[0])} {f(lo[1]-so[1])})"/></g>')
    else:
        s += P(d, sh) + f'<path d="{d}" fill="{base}" transform="translate({-so[0]} {-so[1]})"/>'
    s += extra + "</g>"
    s += (f'<path d="{outline or d}" fill="none" stroke="{pal.get("o", sh)}" stroke-width="{ow}" '
          f'stroke-linejoin="round" stroke-linecap="round"/>')
    return s


def ln(d, w, col, op=1, dash=None):
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' opacity="{op}"' if op != 1 else "") + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def flat(d, fill, sh, outline=None):
    """Skin parts stay flat like the approved faces: base + self outline."""
    return P(d, fill) + f'<path d="{outline or d}" fill="none" stroke="{sh}" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/>'


# ================================================================== shoes (front view, toe turned out a little)

def shoe(p, side, ank, fl, fh, kind, pal, skin=None):
    fx = ank[0] + side * fl * 0.16
    X = lambda u: fx + side * u * fl
    Y = lambda v: GROUND + v * fh
    s = "L" if side < 0 else "R"
    full = blob([(X(-0.44), Y(-0.66)), (X(-0.1), Y(-1.0)), (X(0.3), Y(-0.96)), (X(0.56), Y(-0.64)), (X(0.66), Y(-0.24)),
                 (X(0.6), Y(0), 1), (X(-0.5), Y(0), 1), (X(-0.6), Y(-0.3))])
    sole_h = {"sneaker": 0.3, "loafer": 0.16, "flat": 0.1, "mary": 0.14}[kind]
    sole = f'<rect x="{f(fx-fl)}" y="{f(Y(-sole_h))}" width="{f(2*fl)}" height="{f(fh)}" fill="{pal.get("sole", pal["s"])}"/>'
    if kind == "flat":
        foot = flat(blob([(X(-0.42), Y(-0.62)), (X(-0.05), Y(-0.92)), (X(0.3), Y(-0.86)), (X(0.52), Y(-0.6)), (X(0.6), Y(-0.3)), (X(0.55), Y(0), 1), (X(-0.48), Y(0), 1), (X(-0.56), Y(-0.3))]),
                    skin[0], skin[1])
        d = blob([(X(-0.56), Y(-0.48)), (X(-0.2), Y(-0.4)), (X(0.12), Y(-0.36)), (X(0.42), Y(-0.44)), (X(0.62), Y(-0.48)),
                  (X(0.66), Y(-0.22)), (X(0.6), Y(0), 1), (X(-0.5), Y(0), 1), (X(-0.62), Y(-0.24))])
        bx, by = X(0.1), Y(-0.42)
        bow = (P(blob([(bx, by, 1), (bx - 4, by - 3), (bx - 5.5, by + 0.5), (bx - 3, by + 2.5)]), pal["d"])
               + P(blob([(bx, by, 1), (bx + 4, by - 3), (bx + 5.5, by + 0.5), (bx + 3, by + 2.5)]), pal["d"])
               + f'<circle cx="{f(bx)}" cy="{f(by)}" r="1.4" fill="{pal["d"]}"/>')
        topline = ln(line_c([(X(-0.56), Y(-0.48)), (X(-0.2), Y(-0.4)), (X(0.12), Y(-0.36)), (X(0.42), Y(-0.44)), (X(0.62), Y(-0.48))]), 1.3, pal["d"])
        return piece(f"{p}-foot-{s}", f"Ballet flat {s}", foot + cel(p, d, pal, extra=sole, so=(3, 2.5), lo=(1.5, 1)) + topline + bow)
    extra = sole
    top = ""
    if kind == "sneaker":
        toe = blob([(X(0.62), Y(-0.3)), (X(0.4), Y(-0.6)), (X(0.05), Y(-0.48)), (X(-0.1), Y(-0.3)), (X(0.66), Y(-0.24))])
        extra += P(toe, pal["s"]) + ln(f"M {f(fx-fl)},{f(Y(-sole_h))} L {f(fx+fl)},{f(Y(-sole_h))}", 1.2, pal["o2"])
        extra += ln(line_c([(X(-0.55), Y(-0.45)), (X(-0.1), Y(-0.55)), (X(0.35), Y(-0.48))]), 2.2, pal["acc"])
        top = "".join(ln(f"M {f(X(-0.18))},{f(Y(-0.86+i*0.14))} L {f(X(0.18))},{f(Y(-0.8+i*0.14))}", 1.6, pal["lace"]) for i in range(3))
        top += "".join(f'<circle cx="{f(X(u))}" cy="{f(Y(-0.6))}" r="0.9" fill="{pal["o2"]}"/>' for u in (-0.42, 0.5))
    elif kind == "loafer":
        extra += ln(line_c([(X(-0.3), Y(-0.86)), (X(-0.2), Y(-0.55)), (X(0.12), Y(-0.48)), (X(0.38), Y(-0.6)), (X(0.4), Y(-0.86))]), 1.3, pal["d"])
        extra += ln(f"M {f(X(-0.28))},{f(Y(-0.74))} L {f(X(0.4))},{f(Y(-0.74))}", 2.6, pal["d"])
        extra += f'<path d="{ell(X(0.05), Y(-0.74), 3, 1.4)}" fill="{pal["s"]}"/>'
    elif kind == "mary":
        extra += ln(f"M {f(X(-0.48))},{f(Y(-0.7))} Q {f(X(0.05))},{f(Y(-0.62))} {f(X(0.5))},{f(Y(-0.7))}", 2.4, pal["d"])
        extra += f'<circle cx="{f(X(0.38))}" cy="{f(Y(-0.68))}" r="1.8" fill="#d9b46c"/>'
    return piece(f"{p}-foot-{s}", f"Shoe {s}", cel(p, full, pal, extra=extra, so=(3.5, 3), lo=(1.6, 1.2)) + top)


# ================================================================== palettes

PAL = dict(
    r_sweater=dict(b="#f3e7d8", s="#e0cdb9", l="#fbf4ea", d="#cdb8a2"),
    r_skirt=dict(b="#8e1f3e", s="#6f1730", l="#a8324f", d="#5a1227"),
    r_shoe=dict(b="#2a2128", s="#171215", l="#43363f", d="#4c3c47", sole="#171215"),
    r_sock=dict(b="#f7efe6", s="#e2d4c6", l="#fffaf4", d="#d3c3b2"),
    d_cardi=dict(b="#6d8466", s="#566b50", l="#829b7a", d="#46593f"),
    d_shirt=dict(b="#f4efe6", s="#d9cfc2", l="#fffcf6", d="#c4b8a9"),
    d_pants=dict(b="#4a4248", s="#363036", l="#5b5259", d="#2a2429"),
    d_shoe=dict(b="#6b4532", s="#4f3224", l="#87593f", d="#3e271c", sole="#33221a"),
    m_cardi=dict(b="#8e2440", s="#6e1a31", l="#a83752", d="#561326"),
    m_top=dict(b="#f6ebdc", s="#ddc9b5", l="#fffaf2", d="#cbb49d"),
    m_skirt=dict(b="#f1e4d2", s="#dcc8b0", l="#faf2e6", d="#c9b195"),
    m_shoe=dict(b="#7a1f38", s="#5c1729", l="#93304c", d="#4a1121", sole="#4a1121"),
    b_hood=dict(b="#6c7f9c", s="#556682", l="#8194b0", d="#45546d"),
    b_jeans=dict(b="#3d4560", s="#2c3247", l="#4e5876", d="#21263a"),
    b_shoe=dict(b="#f2eee9", s="#d4cbc3", l="#ffffff", d="#b8ada3", sole="#e0d8cf", o2="#b8ada3", lace="#cfc6bd", acc="#6c7f9c"),
    k_tee=dict(b="#e9b347", s="#cc9531", l="#f5ca6a", d="#b07f24"),
    k_shorts=dict(b="#55688c", s="#435373", l="#6a7ca2", d="#35425c"),
    k_shoe=dict(b="#c23b40", s="#972a31", l="#d6545a", d="#7a1f25", sole="#f6f1ec", o2="#cfc4bd", lace="#f6f1ec", acc="#f6f1ec"),
    k_sock=dict(b="#f7efe6", s="#e2d4c6", l="#fffaf4", d="#d3c3b2"),
)


# ================================================================== shared body parts

def joints(B, h):
    J = {}
    J["hipY"] = B["hip"] + 6
    J["hip"] = [(CX - B["hipx"], J["hipY"]), (CX + B["hipx"], J["hipY"])]
    J["knee"] = [(CX - B["hipx"] - 1, B["knee"]), (CX + B["hipx"] + 1, B["knee"])]
    fl, fh = B["foot"]
    ankY = GROUND - fh * 0.95
    J["ankY"] = ankY
    J["ank"] = [(CX - B["hipx"] - 2, ankY), (CX + B["hipx"] + 2, ankY)]
    shY = B["sy"] + B["armr"] * 0.9
    J["sh"] = [(CX - B["sx"] + B["armr"] * 0.5, shY), (CX + B["sx"] - B["armr"] * 0.5, shY)]
    J["el"] = [(CX - B["elbow"][0], B["elbow"][1]), (CX + B["elbow"][0], B["elbow"][1])]
    J["wr"] = [(CX - B["wrist"][0], B["wrist"][1]), (CX + B["wrist"][0], B["wrist"][1])]
    J["neckTop"] = h["cy"] + h["bot"] * 0.8
    return J


def bare_leg(p, s, hip, knee, ank, B, skin, sock=None, sock_frac=0.45, band=None):
    sk, sksh = skin
    d1, o1 = limb([hip, ((hip[0] + knee[0]) / 2, (hip[1] + knee[1]) / 2), knee], [B["thr"], B["thr"] * 0.93, B["shr"] + 0.6], True, False)
    calf = (knee[0] + (ank[0] - knee[0]) * 0.35, knee[1] + (ank[1] - knee[1]) * 0.35)
    d2, o2 = limb([knee, calf, ank], [B["shr"] + 0.6, B["shr"] + 1.3, B["shr"] * 0.74], False, False)
    thigh = piece(f"{p}-thigh-{s}", f"Thigh {s}", flat(d1, sk, sksh, o1))
    shin = flat(d2, sk, sksh, o2)
    if sock:
        st = knee[1] + (ank[1] - knee[1]) * sock_frac
        top = (knee[0] + (ank[0] - knee[0]) * sock_frac, st)
        sd, so_ = limb([top, ank], [B["shr"] + 1.9, B["shr"] + 1.2], False, True, k1=0.6)
        ex = ""
        if band:
            ex = f'<rect x="{f(top[0]-B["shr"]-4)}" y="{f(st+1)}" width="{f(2*B["shr"]+8)}" height="3.2" fill="{band}"/>'
        ex += P(cres(top[0] - B["shr"], st + 2.5, top[0] + B["shr"], st + 2.5, -1.5, 1.6), sock["s"])
        shin += piece(f"{p}-sock-{s}", f"Sock {s}", cel(p, sd, sock, so_, extra=ex, so=(3, 2), lo=(1.4, 1)))
    return thigh, piece(f"{p}-shin-{s}", f"Lower leg {s}", shin)


def hand(p, side, wr, r, skin):
    sk, sksh = skin
    hx, hy = wr[0] + side * 1, wr[1] + r * 0.95
    hd = blob([(hx - r * 0.82, hy - r * 0.95), (hx + r * 0.82, hy - r * 0.95), (hx + r * 1.02, hy + r * 0.1),
               (hx + r * 0.7, hy + r * 1.0), (hx, hy + r * 1.22), (hx - r * 0.7, hy + r * 1.0), (hx - r * 1.02, hy + r * 0.1)])
    tx = hx - side * r * 0.82
    thumb = blob([(tx, hy - r * 0.5), (tx - side * r * 0.32, hy - r * 0.1), (tx - side * r * 0.3, hy + r * 0.45), (tx, hy + r * 0.55), (tx + side * r * 0.25, hy)])
    fing = ln(f"M {f(hx+side*r*0.1)},{f(hy+r*0.55)} l 0,{f(r*0.45)}", 1.1, sksh)
    s = "L" if side < 0 else "R"
    return piece(f"{p}-hand-{s}", f"Hand {s}", flat(hd, sk, sksh) + flat(thumb, sk, sksh) + fing)


def long_sleeve(p, s, side, sh_, el, wr, B, pal, relaxed=0.0, cuff=None, rib=False):
    ar, fr = B["armr"], B["foreR"]
    mid = ((sh_[0] + el[0]) / 2 + side * relaxed * 0.3, (sh_[1] + el[1]) / 2)
    r_el = fr + 1 + relaxed * 0.5
    d1, o1 = limb([sh_, mid, el], [ar + relaxed * 0.4, (ar + r_el) / 2 + relaxed * 0.4, r_el], True, True, k0=0.3, k1=0.5, hide1=True)
    dx, dy = wr[0] - el[0], wr[1] - el[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    cs = (wr[0] - ux * 7, wr[1] - uy * 7)
    fm = (el[0] + dx * 0.55 + side * relaxed * 0.5, el[1] + dy * 0.55)
    d2, o2 = limb([(el[0] - ux * 2, el[1] - uy * 2), fm, cs], [r_el, r_el - 0.2, fr + 0.8 + relaxed * 0.5], False, False)
    # folds: shoulder drape, inner elbow, bunching above the cuff
    inx = -side
    f1 = (P(cres(sh_[0] + inx * ar * 0.2, sh_[1] + 14, sh_[0] + inx * ar * 0.9, sh_[1] + 22, 1, 1.8), pal["s"])
          + P(wedge(sh_[0] + side * 2, sh_[1] + 10, mid[0] + side * (ar * 0.4), el[1] - 10, 4), pal["s"], 0.7))
    f1 += P(cres(el[0] + inx * (fr * 0.9), el[1] - 2, el[0] + side * fr * 0.1, el[1] + 3, -1.6, 2.2), pal["d"])
    f2 = (P(cres(cs[0] - fr * 0.9, cs[1] - 10, cs[0] + fr * 0.4, cs[1] - 7, -1.5, 2), pal["s"])
          + P(cres(cs[0] - fr * 0.3, cs[1] - 3, cs[0] + fr * 0.95, cs[1] - 5, 1.4, 1.8), pal["s"])
          + P(cres(el[0] + inx * fr * 0.6, el[1] + 8, el[0] + side * fr * 0.6, el[1] + 12, -1.2, 1.6), pal["s"], 0.8))
    up = piece(f"{p}-upperarm-{s}", f"Sleeve upper {s}", cel(p, d1, pal, o1, extra=f1, so=(3.5, 2)))
    fore = piece(f"{p}-forearm-{s}", f"Sleeve lower {s}", cel(p, d2, pal, o2, extra=f2))
    cpal = cuff or pal
    cd, co = limb([cs, (wr[0] + ux * 0.5, wr[1] + uy * 0.5)], [fr + 1.4, fr + 0.6], False, True, k1=0.3)
    ribs = "".join(ln(f"M {f(cs[0]+i)},{f(cs[1]-2)} L {f(wr[0]+i)},{f(wr[1]+3)}", 0.9, cpal["s"]) for i in range(-int(fr), int(fr) + 1, 3)) if rib else ""
    cuffp = piece(f"{p}-cuff-{s}", f"Cuff {s}", cel(p, cd, cpal, co, extra=ribs, so=(3, 2), lo=(1.2, 1)))
    return up, fore, cuffp


def neck(p, J, B, skin):
    nr = B["neck"][1] if isinstance(B["neck"], tuple) else B["neck"]
    return piece(f"{p}-neck", "Neck", flat(capsule(CX, J["neckTop"] - 6, CX, B["sy"] + 2, nr, nr + 0.5), skin[0], skin[1])
                 + P(ell(CX, J["neckTop"], nr * 1.6, 7), skin[1]))


def assemble(p, J, back_hair, lower, legs, torso_parts, arms, head):
    out = []
    if back_hair:
        out.append(rig(f"{p}-hair-back", (CX, J["sy"]), piece(f"{p}-hair-back-piece", "Back hair", back_hair), follow=f"{p}-head"))
    out += legs
    out += lower
    # set-in sleeves: arms sit just behind the torso, so the garment's own shoulder line covers the sleeve cap
    out.append(rig(f"{p}-torso", (CX, J["waist"]), "".join(arms) + "".join(torso_parts) + rig(f"{p}-head", (CX, J["neckTop"]), head)))
    return rig(f"{p}-root", (CX, J["hipY"]), "".join(out))


def arm_rig(p, s, sh_, el, wr, up, fore, cuff, hnd):
    # forearm sits under the upper sleeve: the upper sleeve's rounded end laps over it like real fabric at the elbow
    return rig(f"{p}-arm-{s}", sh_, rig(f"{p}-elbow-{s}", el, fore + cuff + rig(f"{p}-wrist-{s}", wr, hnd)) + up)


def trousers(p, J, B, pal, straight=True, seams=False, stack=False):
    legs = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        hip, knee, ank = J["hip"][i], J["knee"][i], J["ank"][i]
        hem = (ank[0] + side * 0.5, ank[1] - 1)
        d1, o1 = limb([hip, knee], [B["thr"], B["shr"] + 1.2], False, True, k1=0.55, hide1=True)
        d2, o2 = limb([(knee[0], knee[1] - 4), ((knee[0] + hem[0]) / 2, (knee[1] + hem[1]) / 2), hem],
                      [B["shr"] + 1.2, B["shr"] + (1.0 if straight else 0.2), B["shr"] + (1.4 if straight else 0.4)], False, True, k1=0.28)
        r = B["shr"]
        kf = (P(cres(knee[0] - r * 0.6, knee[1] - 4, knee[0] + r * 0.5, knee[1] - 1, -1.2, 1.6), pal["s"])
              + P(cres(knee[0] - r * 0.2, knee[1] + 5, knee[0] + r * 0.8, knee[1] + 3, 1, 1.4), pal["s"]))
        th_ex = P(wedge(hip[0] + side * 4, hip[1] + 18, knee[0] + side * r * 0.45, knee[1] - 8, 5), pal["s"], 0.6)
        if seams:
            th_ex += ln(f"M {f(hip[0]+side*(B['thr']-2.5))},{f(hip[1])} L {f(knee[0]+side*(r-1))},{f(knee[1])}", 1, pal["l"], 0.8, "2.2 2")
        th_ex += kf
        hem_ex = (P(cres(hem[0] - r, hem[1] - 9, hem[0] + r * 0.3, hem[1] - 6, -1.4, 1.8), pal["s"])
                  + P(cres(hem[0] - r * 0.1, hem[1] - 4, hem[0] + r, hem[1] - 7, 1.2, 1.6), pal["d"]))
        if stack:
            hem_ex += P(cres(hem[0] - r * 0.8, hem[1] - 18, hem[0] + r * 0.6, hem[1] - 15, -1, 1.4), pal["s"])
        if seams:
            hem_ex += ln(f"M {f(knee[0]+side*(r))},{f(knee[1])} L {f(hem[0]+side*(r+0.4))},{f(hem[1]-2)}", 1, pal["l"], 0.8, "2.2 2")
        thigh = piece(f"{p}-thigh-{s}", f"Trouser thigh {s}", cel(p, d1, pal, o1, extra=th_ex))
        shin = piece(f"{p}-shin-{s}", f"Trouser leg {s}", cel(p, d2, pal, o2, extra=hem_ex))
        legs.append((s, hip, knee, ank, thigh, shin))
    w = B["hipx"] + B["thr"]
    y0, y1 = B["hip"] - 8, J["hipY"]
    pel = blob([(CX - w + 1, y0, 1), (CX + w - 1, y0, 1), (CX + w + 1, y1 + 2), (CX + w - 3, y1 + 16), (CX + 6, y1 + 20),
                (CX, y1 + 13), (CX - 6, y1 + 20), (CX - w + 3, y1 + 16), (CX - w - 1, y1 + 2)])
    ex = ln(line_c([(CX + 1, y0 + 4), (CX + 1.5, y1 + 4), (CX - 3, y1 + 11)]), 1.2, pal["d"])
    ex += "".join(ln(line_c([(CX + s_ * (w - 16), y0 + 1), (CX + s_ * (w - 8), y0 + 9), (CX + s_ * (w - 1), y0 + 12)]), 1.1, pal["d"]) for s_ in (-1, 1))
    ex += P(cres(CX - 10, y1 + 9, CX + 10, y1 + 9, -2.5, 2.2), pal["s"])
    pelvis = piece(f"{p}-pelvis", "Trousers top", cel(p, pel, pal, extra=ex))
    return legs, pelvis


# ================================================================== RUOXI 林若曦 (face and parted hair as approved; clothes + hair ends refined)

RS = dict(RV.OPTIONS["A"])
RSKIN = (RS["skin"], RS["skin_sh"])


RUOXI_FLOW_ENDS = False   # user: keep the approved straight-cut ends (flowing ends kept in code, unused)


def ruoxi_hair(part):
    if not RUOXI_FLOW_ENDS:
        hb, hf, hdet, _ = RV.hair_paths(RS)
        if part == "back":
            return LF_shape(hb)
        h = RS["head"]; hr = h.get("hair_rx", h["rx"])
        shine = (f'<path d="M {f(CX-hr*0.55)},{f(h["cy"]-h["top"]*0.78)} Q {f(CX)},{f(h["cy"]-h["top"]*1.02)} {f(CX+hr*0.5)},{f(h["cy"]-h["top"]*0.8)}" '
                 f'fill="none" stroke="#4a3a43" stroke-width="4" stroke-linecap="round" opacity="0.9"/>')
        return LF_shape(hf, ln(hdet, 1.4, "#46363f") + shine)
    h = RS["head"]; B = RS["body"]
    cx, cy, top, bot = CX, h["cy"], h["top"], h["bot"]
    fr = h["rx"]
    R = fr + 10
    yb = B["hip"] + 2
    if part == "back":
        arc = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in [math.pi + i * math.pi / 8 for i in range(9)]]
        right = [(cx + R + 2, cy + 50), (cx + R + 5, yb - 36), (cx + R + 7, yb - 4), (cx + R + 2, yb + 8, 1), (cx + R - 5, yb - 6),
                 (cx + R - 10, yb + 4, 1), (cx + R - 16, yb - 10)]
        left = [(2 * cx - x, y) + tuple(rest) for (x, y, *rest) in reversed(right)]
        pts = arc[:-1] + [arc[-1]] + right + left
        d = blob(pts)
        strands = ln(line_c([(cx + R - 6, cy + 40), (cx + R - 4, yb - 40), (cx + R - 2, yb - 10)]), 1.3, "#3e3038") + \
                  ln(line_c([(cx - R + 6, cy + 30), (cx - R + 4, yb - 46), (cx - R + 3, yb - 14)]), 1.3, "#3e3038")
        return LF_shape(d, strands)
    top_y = cy - top - 7
    part_y = cy - top * 0.74
    temple = cy - top * 0.2
    jaw = cy + bot * 0.62
    end = B["hip"] - 10
    shapes = ""
    for s in (1, -1):
        o = R - 1
        i1, i2 = fr - 7, fr - 13
        arc = [(cx + s * o * math.sin(a), cy - o * math.cos(a)) for a in (0.08, 0.45, 0.85, 1.2)]
        pts = ([(cx + s * 1, top_y, 1)] + arc[1:] + [(cx + s * o, cy), (cx + s * (o + 1), cy + 60), (cx + s * (o + 2), end - 26),
               (cx + s * (o + 4), end + 8, 1), (cx + s * (o - 3), end - 6), (cx + s * (o - 7), end + 12, 1), (cx + s * (i2 + 4), end - 4),
               (cx + s * (i2 + 1), end + 3, 1), (cx + s * (i2 - 1), end - 22), (cx + s * i2, jaw + 18), (cx + s * (i2 + 2.5), jaw + 2),
               (cx + s * i1, jaw - 16), (cx + s * i1, temple + 4), (cx + s * (i1 - 3), temple - 10), (cx + s * fr * 0.55, part_y + 7),
               (cx + s * fr * 0.22, part_y + 1.5), (cx + s * 1, part_y, 1)])
        if s < 0:
            pts = list(reversed(pts))
        shapes += blob(pts) + " "
    det = (ln(line_c([(cx + R - 7, cy + 30), (cx + R - 5, end - 30), (cx + R - 1, end)]), 1.4, "#46363f")
           + ln(line_c([(cx - R + 8, cy + 20), (cx - R + 6, end - 36), (cx - R + 2, end - 6)]), 1.4, "#46363f")
           + ln(line_c([(cx + fr - 1, jaw + 30), (cx + fr, end - 18), (cx + fr - 3, end - 2)]), 1.3, "#46363f")
           + ln(line_c([(cx - fr + 2, jaw + 22), (cx - fr + 1, end - 24), (cx - fr + 4, end - 6)]), 1.3, "#46363f"))
    hr = h.get("hair_rx", h["rx"])
    shine = (f'<path d="M {f(CX-hr*0.55)},{f(cy-top*0.78)} Q {f(CX)},{f(cy-top*1.02)} {f(CX+hr*0.5)},{f(cy-top*0.8)}" '
             f'fill="none" stroke="#4a3a43" stroke-width="4" stroke-linecap="round" opacity="0.9"/>')
    return LF_shape(shapes.strip(), det + shine)


def LF_shape(d, extra=""):
    c = nid("hz")
    return (f'<path d="{d}" fill="{RS["hair"]}"/><clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">{extra}</g>'
            f'<path d="{d}" fill="none" stroke="{RS["hair_sh"]}" stroke-width="1.4" stroke-linejoin="round"/>')


def ruoxi(p="ruoxi"):
    S = dict(RS)
    pen = Pen(S, p)
    B, h = S["body"], S["head"]
    J = joints(B, h)
    J["sy"], J["waist"] = B["sy"], B["hip"]
    sw, sk = PAL["r_sweater"], PAL["r_skirt"]
    # legs
    legs = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        th, shn = bare_leg(p, s, J["hip"][i], J["knee"][i], J["ank"][i], B, RSKIN, PAL["r_sock"], 0.42)
        legs.append(rig(f"{p}-leg-{s}", J["hip"][i], th + rig(f"{p}-knee-{s}", J["knee"][i], shn + rig(f"{p}-ankle-{s}", J["ank"][i],
                    shoe(p, side, J["ank"][i], *B["foot"], "mary", PAL["r_shoe"])))))
    # high-waisted A-line skirt, fitted at the hip, small flare, above the knee
    wy, hy_, hem = 404, 434, 497
    sd = blob([(CX - 36, wy, 1), (CX + 36, wy, 1), (CX + 42, wy + 14), (CX + 47, hy_), (CX + 51, 462), (CX + 56, hem - 4),
               (CX + 54, hem + 1), (CX + 36, hem + 2), (CX + 14, hem + 4), (CX - 14, hem + 4), (CX - 36, hem + 2), (CX - 54, hem + 1),
               (CX - 56, hem - 4), (CX - 51, 462), (CX - 47, hy_), (CX - 42, wy + 14)])
    ex = (P(blob([(CX - 37, wy - 1, 1), (CX + 37, wy - 1, 1), (CX + 39, wy + 9, 1), (CX - 39, wy + 9, 1)]), sk["s"])
          + ln(f"M {f(CX-38)},{f(wy+9.5)} Q {f(CX)},{f(wy+10.5)} {f(CX+38)},{f(wy+9.5)}", 1.1, sk["d"])
          + f'<circle cx="{f(CX+24)}" cy="{f(wy+4.5)}" r="2" fill="#f3e7d8"/>'
          + P(wedge(CX + 14, hy_ + 4, CX + 22, hem + 4, 9), sk["s"])
          + P(wedge(CX + 33, hy_ + 16, CX + 41, hem + 3, 6), sk["d"], 0.75)
          + P(wedge(CX - 20, hy_ + 10, CX - 27, hem + 4, 6), sk["s"], 0.7)
          + P(wedge(CX - 34, hy_ + 6, CX - 41, hem + 2, 5), sk["l"])
          + P(cres(CX - 50, hem - 6, CX + 50, hem - 6, -2, 1.6), sk["s"], 0.5))
    skirt = piece(f"{p}-skirt", "Skirt (A-line)", cel(p, sd, sk, extra=ex))
    # soft sweater, hem resting over the skirt waistband
    sy = B["sy"]
    td = blob([(CX - 13, sy - 4), (CX - 32, sy), (CX - 43, sy + 10), (CX - 46, sy + 30), (CX - 45, sy + 52), (CX - 41, 396),
               (CX - 43, 408), (CX - 34, 414), (CX - 12, 415), (CX + 12, 415), (CX + 34, 414), (CX + 43, 408), (CX + 41, 396),
               (CX + 45, sy + 52), (CX + 46, sy + 30), (CX + 43, sy + 10), (CX + 32, sy), (CX + 13, sy - 4)])
    py = sy + 30
    band = blob([(CX - 50, py - 1), (CX, py + 3), (CX + 50, py - 1), (CX + 50, py + 5), (CX, py + 9), (CX - 50, py + 5)])
    dots = "".join(f'<circle cx="{f(CX+x)}" cy="{f(py+19+abs(x)*-0.04)}" r="2.2" fill="{RS["pattern"]}"/>' for x in range(-42, 43, 12))
    rib = (P(blob([(CX - 43, 404), (CX, 409), (CX + 43, 404), (CX + 43, 415, 1), (CX - 43, 415, 1)]), sw["s"])
           + "".join(ln(f"M {f(CX+x)},{f(406+abs(x)*-0.05+3)} L {f(CX+x)},{f(414)}", 0.9, sw["d"]) for x in range(-40, 41, 5)))
    folds = (P(cres(CX - 30, 392, CX - 12, 397, -1.4, 2), sw["s"]) + P(cres(CX + 8, 396, CX + 28, 392, -1.4, 2), sw["s"])
             + P(wedge(CX + 30, sy + 34, CX + 36, 400, 6), sw["s"], 0.7) + P(cres(CX - 26, sy + 6, CX - 36, sy + 18, 1.2, 1.6), sw["s"], 0.8))
    torso = piece(f"{p}-torso-piece", "Sweater", cel(p, td, sw, extra=P(band, RS["pattern"]) + dots + folds + rib))
    nk = neck(p, J, B, RSKIN)
    cy0 = sy
    collar = blob([(CX - 16, cy0 - 9), (CX, cy0 - 11), (CX + 16, cy0 - 9), (CX + 19, cy0 + 2), (CX + 14, cy0 + 8), (CX, cy0 + 9), (CX - 14, cy0 + 8), (CX - 19, cy0 + 2)])
    cex = "".join(ln(f"M {f(CX+i)},{f(cy0-9)} L {f(CX+i*1.1)},{f(cy0+8)}", 0.9, sw["s"]) for i in range(-14, 16, 4)) + P(cres(CX - 16, cy0 - 2, CX + 16, cy0 - 2, -2, 1.6), sw["s"])
    col = piece(f"{p}-collar", "Turtleneck", cel(p, collar, sw, extra=cex, so=(3, 2), lo=(1.4, 1)))
    arms = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        up, fore, cuff = long_sleeve(p, s, side, J["sh"][i], J["el"][i], J["wr"][i], B, sw, relaxed=1.2, rib=True)
        arms.append(arm_rig(p, s, J["sh"][i], J["el"][i], J["wr"][i], up, fore, cuff, hand(p, side, J["wr"][i], B["hand"], RSKIN)))
    # head (approved face)
    face = piece(f"{p}-face", "Head / face", pen.shape(head_shape(CX, h["cy"], h["rx"], h["top"], h["bot"], *h["k"]), S["skin"], S["skin_sh"], sd=(7, 2)))
    eyes = rig(f"{p}-eyes", (CX, h["cy"] + S["eye"]["ey"]), RV.eye(pen, S, -1, "neutral") + RV.eye(pen, S, 1, "neutral"))
    ears = ""
    ey_ = h["cy"] + S["eye"]["ey"] + 7
    for s_ in (-1, 1):
        ears += LF.ear(pen, p, s_, CX + s_ * (h["rx"] + 1.5), ey_, S["skin"], S["skin_sh"])
        px, py_ = CX + s_ * (h["rx"] + 2.7), ey_ + 9.5
        ears += piece(f"{p}-earring-{'L' if s_ < 0 else 'R'}", "Earring",
                      f'<circle cx="{f(px)}" cy="{f(py_)}" r="2.5" fill="#fbf5ec" stroke="#d8c6b2" stroke-width="0.9"/><circle cx="{f(px-0.8)}" cy="{f(py_-0.8)}" r="0.8" fill="#fff"/>')
    head = (face + RV.cheeks(pen, S) + RV.nose(pen, S) + eyes + RV.brows(pen, S, "neutral") + RV.mouth(pen, S, "neutral")
            + piece(f"{p}-hair-front", "Front hair", ruoxi_hair("front")) + ears)
    return assemble(p, J, ruoxi_hair("back"), [skirt], legs, [torso, nk, col], arms, head)


# ================================================================== DAD 林志远 — soft knit cardigan, straight trousers, loafers

def dad(p="dad"):
    C = LF.DAD
    B, h = C["body"], C["head"]
    J = joints(B, h); J["sy"], J["waist"] = B["sy"], B["hip"]
    skin = (C["skin"], C["skin_sh"])
    cd = PAL["d_cardi"]
    tl, pelvis = trousers(p, J, B, PAL["d_pants"], straight=True, stack=True)
    legs = [rig(f"{p}-leg-{s}", hip, rig(f"{p}-knee-{s}", knee, sh_ + rig(f"{p}-ankle-{s}", ank,
            shoe(p, -1 if s == "L" else 1, ank, *B["foot"], "loafer", PAL["d_shoe"]))) + th) for s, hip, knee, ank, th, sh_ in tl]
    sy, hp = B["sy"], B["hip"]
    td = blob([(CX - 15, sy - 4), (CX - 38, sy + 1), (CX - 52, sy + 12), (CX - 56, sy + 34), (CX - 58, sy + 64), (CX - 62, sy + 90),
               (CX - 61, hp - 2), (CX - 54, hp + 8), (CX - 26, hp + 10), (CX, hp + 11), (CX + 26, hp + 10), (CX + 54, hp + 8),
               (CX + 61, hp - 2), (CX + 62, sy + 90), (CX + 58, sy + 64), (CX + 56, sy + 34), (CX + 52, sy + 12), (CX + 38, sy + 1), (CX + 15, sy - 4)])
    vb = sy + 50
    shirt = blob([(CX - 16, sy - 4, 1), (CX + 16, sy - 4, 1), (CX + 3, vb), (CX, vb + 2, 1), (CX - 3, vb)])
    knit = "".join(ln(line_c([(CX + x, sy + 2), (CX + x * 1.04, sy + 60), (CX + x * 1.06, hp)]), 1, cd["s"], 0.45) for x in range(-54, 56, 7) if abs(x) > 18)
    placket = "".join(P(blob([(CX + s_ * 16, sy - 4, 1), (CX + s_ * 3, vb, 1), (CX + s_ * 3, hp + 10, 1), (CX + s_ * 9, hp + 10, 1), (CX + s_ * 9, vb + 4), (CX + s_ * 22, sy - 2, 1)]), cd["d"] if s_ > 0 else cd["s"]) for s_ in (-1, 1))
    btn = "".join(f'<circle cx="{f(CX-5)}" cy="{f(y)}" r="2.4" fill="#d8c8a6" stroke="#a89474" stroke-width="0.8"/>' for y in (vb + 8, vb + 26, vb + 44))
    pockets = "".join(cel(p, blob([(CX + s_ * 20, hp - 42), (CX + s_ * 44, hp - 43), (CX + s_ * 45, hp - 22), (CX + s_ * 40, hp - 17), (CX + s_ * 22, hp - 17), (CX + s_ * 19, hp - 22)]),
                          cd, extra=f'<rect x="{f(CX+min(s_*20,s_*45))}" y="{f(hp-45)}" width="25" height="6" fill="{cd["s"]}"/>', so=(2.5, 2), lo=(1, 1)) for s_ in (-1, 1))
    hem = P(blob([(CX - 62, hp - 8), (CX - 30, hp - 2), (CX, hp - 1), (CX + 30, hp - 2), (CX + 62, hp - 8), (CX + 58, hp + 9), (CX, hp + 12), (CX - 58, hp + 9)]), cd["s"])
    hem += "".join(ln(f"M {f(CX+x)},{f(hp-4+abs(x)*-0.06)} L {f(CX+x)},{f(hp+9-abs(x)*0.04)}", 0.9, cd["d"]) for x in range(-58, 60, 5))
    folds = (P(wedge(CX + 44, sy + 40, CX + 52, hp - 6, 8), cd["s"], 0.8) + P(cres(CX + 22, hp - 14, CX + 50, hp - 18, -2, 2.6), cd["s"])
             + P(cres(CX - 46, sy + 16, CX - 38, sy + 30, 1, 1.6), cd["s"], 0.7) + P(cres(CX - 50, hp - 18, CX - 30, hp - 12, -1.4, 2), cd["s"], 0.8))
    torso = piece(f"{p}-torso-piece", "Knit cardigan", cel(p, td, cd, extra=knit + folds + P(shirt, PAL["d_shirt"]["b"]) + P(cres(CX - 12, sy + 6, CX - 2, sy + 40, 1, 2), PAL["d_shirt"]["s"]) + placket + btn + pockets + hem))
    nk = neck(p, J, B, skin)
    sp = PAL["d_shirt"]
    collar = "".join(cel(p, blob([(CX + s_ * 1, sy + 6, 1), (CX + s_ * 14, sy - 8), (CX + s_ * 18, sy - 5), (CX + s_ * 22, sy + 9, 1), (CX + s_ * 8, sy + 12)]), sp, so=(2, 1.5), lo=(1, 1)) for s_ in (-1, 1))
    col = piece(f"{p}-collar", "Shirt collar", collar)
    arms = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        up, fore, cuff = long_sleeve(p, s, side, J["sh"][i], J["el"][i], J["wr"][i], B, cd, relaxed=1.5, cuff=dict(cd, b=cd["s"], s=cd["d"], l=cd["b"]), rib=True)
        arms.append(arm_rig(p, s, J["sh"][i], J["el"][i], J["wr"][i], up, fore, cuff, hand(p, side, J["wr"][i], B["hand"], skin)))
    head = LF.dad_face(Pen(dict(BASE), p), C, p)
    return assemble(p, J, "", [pelvis], legs, [torso, nk, col], arms, head)


# ================================================================== MOM 苏婉晴 — fitted cherry-wine cardigan, draped A-line maxi skirt, ballet flats

def mom(p="mom"):
    C = LF.MOM
    B, h = C["body"], C["head"]
    J = joints(B, h); J["sy"], J["waist"] = B["sy"], B["hip"]
    skin = (C["skin"], C["skin_sh"])
    ca, tp, sk = PAL["m_cardi"], PAL["m_top"], PAL["m_skirt"]
    legs = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        th, shn = bare_leg(p, s, J["hip"][i], J["knee"][i], J["ank"][i], B, skin)
        legs.append(rig(f"{p}-leg-{s}", J["hip"][i], th + rig(f"{p}-knee-{s}", J["knee"][i], shn + rig(f"{p}-ankle-{s}", J["ank"][i],
                    shoe(p, side, J["ank"][i], *B["foot"], "flat", PAL["m_shoe"], skin)))))
    # skirt: soft drape, gentle wave at the hem, folds as plates (no hard pleat lines)
    wy, y1 = 390, 530
    sd = blob([(CX - 33, wy, 1), (CX + 33, wy, 1), (CX + 40, wy + 18), (CX + 47, wy + 48), (CX + 58, wy + 92), (CX + 70, y1 - 10),
               (CX + 72, y1 - 2), (CX + 58, y1 + 2), (CX + 44, y1 - 2), (CX + 28, y1 + 3), (CX + 10, y1), (CX - 8, y1 + 4), (CX - 26, y1),
               (CX - 44, y1 + 3), (CX - 60, y1 - 1), (CX - 72, y1 - 3), (CX - 70, y1 - 12), (CX - 58, wy + 92), (CX - 47, wy + 48), (CX - 40, wy + 18)])
    ex = (P(wedge(CX + 10, wy + 26, CX + 18, y1 + 2, 12), sk["s"]) + P(wedge(CX + 38, wy + 36, CX + 52, y1, 10), sk["s"])
          + P(wedge(CX + 50, wy + 60, CX + 64, y1 - 2, 6), sk["d"], 0.8)
          + P(wedge(CX - 14, wy + 30, CX - 22, y1 + 2, 9), sk["s"], 0.75) + P(wedge(CX - 40, wy + 34, CX - 52, y1, 7), sk["l"])
          + P(wedge(CX - 2, wy + 40, CX - 2, y1 - 2, 4), sk["l"], 0.8))
    skirt = piece(f"{p}-skirt", "Skirt (A-line maxi)", cel(p, sd, sk, extra=ex))
    sy, hp = B["sy"], B["hip"]
    # fitted cardigan with a natural waist and a tiny flare at the hem
    td = blob([(CX - 13, sy - 4), (CX - 31, sy), (CX - 41, sy + 9), (CX - 44, sy + 28), (CX - 42, sy + 52), (CX - 35, hp - 10),
               (CX - 34, hp - 2), (CX - 39, hp + 8), (CX - 18, hp + 11), (CX, hp + 12), (CX + 18, hp + 11), (CX + 39, hp + 8),
               (CX + 34, hp - 2), (CX + 35, hp - 10), (CX + 42, sy + 52), (CX + 44, sy + 28), (CX + 41, sy + 9), (CX + 31, sy), (CX + 13, sy - 4)])
    vb = sy + 40
    top = blob([(CX - 14, sy - 4, 1), (CX + 14, sy - 4, 1), (CX + 3, vb), (CX, vb + 2, 1), (CX - 3, vb)])
    neckline = ln(f"M {f(CX-11)},{f(sy-1)} Q {f(CX)},{f(sy+10)} {f(CX+11)},{f(sy-1)}", 1.2, tp["s"])
    pend = (ln(f"M {f(CX-9)},{f(sy-1)} Q {f(CX)},{f(sy+16)} {f(CX+9)},{f(sy-1)}", 0.9, "#c99a3e")
            + f'<circle cx="{CX}" cy="{f(sy+11)}" r="2" fill="#e3b85a" stroke="#c99a3e" stroke-width="0.7"/>')
    edges = "".join(P(blob([(CX + s_ * 14, sy - 4, 1), (CX + s_ * 3, vb, 1), (CX + s_ * 3, hp + 12, 1), (CX + s_ * 8, hp + 12, 1), (CX + s_ * 8, vb + 3), (CX + s_ * 20, sy - 2, 1)]), ca["d"] if s_ > 0 else ca["s"]) for s_ in (-1, 1))
    btn = "".join(f'<circle cx="{f(CX-4.5)}" cy="{f(y)}" r="2" fill="#e3b85a" stroke="#b98a2e" stroke-width="0.7"/>' for y in (vb + 8, vb + 22, vb + 36))
    hem = P(blob([(CX - 39, hp), (CX, hp + 4), (CX + 39, hp), (CX + 39, hp + 9), (CX, hp + 13), (CX - 39, hp + 9)]), ca["s"])
    folds = (P(cres(CX - 34, hp - 16, CX - 20, hp - 10, -1.2, 1.8), ca["s"]) + P(cres(CX + 18, hp - 10, CX + 33, hp - 16, -1.2, 1.8), ca["s"])
             + P(wedge(CX + 30, sy + 22, CX + 34, hp - 14, 5), ca["s"], 0.8) + P(cres(CX - 30, sy + 4, CX - 38, sy + 18, 1, 1.4), ca["s"], 0.7))
    torso = piece(f"{p}-torso-piece", "Cardigan", cel(p, td, ca, extra=folds + P(top, tp["b"]) + neckline + pend + edges + btn + hem))
    nk = neck(p, J, B, skin)
    arms = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        up, fore, cuff = long_sleeve(p, s, side, J["sh"][i], J["el"][i], J["wr"][i], B, ca, relaxed=0.6, cuff=dict(ca, b=ca["s"], s=ca["d"], l=ca["b"]), rib=True)
        arms.append(arm_rig(p, s, J["sh"][i], J["el"][i], J["wr"][i], up, fore, cuff, hand(p, side, J["wr"][i], B["hand"], skin)))
    head = LF.mom_face(Pen(dict(BASE), p), C, p)
    return assemble(p, J, LF.mom_hair(C, "back"), [skirt], legs, [torso, nk], arms, head)


# ================================================================== BROTHER 林宇辰 — relaxed hoodie, straight jeans, sneakers

def bro(p="bro"):
    C = LF.BRO
    B, h = C["body"], C["head"]
    J = joints(B, h); J["sy"], J["waist"] = B["sy"], B["hip"]
    skin = (C["skin"], C["skin_sh"])
    hd = PAL["b_hood"]
    tl, pelvis = trousers(p, J, B, PAL["b_jeans"], straight=True, seams=True, stack=True)
    legs = [rig(f"{p}-leg-{s}", hip, rig(f"{p}-knee-{s}", knee, sh_ + rig(f"{p}-ankle-{s}", ank,
            shoe(p, -1 if s == "L" else 1, ank, *B["foot"], "sneaker", PAL["b_shoe"]))) + th) for s, hip, knee, ank, th, sh_ in tl]
    sy, hp = B["sy"], B["hip"]
    # hood mass lying on the back of the neck and shoulders
    hood_back = piece(f"{p}-hood", "Hood (back)", cel(p, blob([(CX - 34, sy + 10), (CX - 40, sy - 6), (CX - 24, sy - 20), (CX, sy - 23), (CX + 24, sy - 20), (CX + 40, sy - 6), (CX + 34, sy + 10)]),
                                                     dict(hd, b=hd["s"], s=hd["d"], l=hd["b"])))
    td = blob([(CX - 18, sy - 4), (CX - 38, sy + 2), (CX - 50, sy + 14), (CX - 54, sy + 40), (CX - 54, sy + 80), (CX - 53, hp - 8),
               (CX - 49, hp + 4), (CX - 24, hp + 6), (CX, hp + 7), (CX + 24, hp + 6), (CX + 49, hp + 4), (CX + 53, hp - 8),
               (CX + 54, sy + 80), (CX + 54, sy + 40), (CX + 50, sy + 14), (CX + 38, sy + 2), (CX + 18, sy - 4)])
    band = blob([(CX - 51, hp - 9), (CX, hp - 5), (CX + 51, hp - 9), (CX + 47, hp + 6), (CX, hp + 8), (CX - 47, hp + 6)])
    bandx = P(band, hd["s"]) + "".join(ln(f"M {f(CX+x)},{f(hp-6)} L {f(CX+x)},{f(hp+5)}", 0.9, hd["d"]) for x in range(-46, 48, 5))
    pk = blob([(CX - 30, hp - 12, 1), (CX - 22, hp - 44), (CX, hp - 46), (CX + 22, hp - 44), (CX + 30, hp - 12, 1)])
    pk_ex = (P(cres(CX - 29, hp - 14, CX - 21, hp - 42, -2.5, 2.6), hd["d"]) + P(cres(CX + 21, hp - 42, CX + 29, hp - 14, -2.5, 2.6), hd["d"])
             + ln(line_c([(CX - 24, hp - 40), (CX, hp - 42), (CX + 24, hp - 40)]), 0.9, hd["l"], 0.9, "2 2"))
    pocket = cel(p, pk, hd, extra=pk_ex, so=(3, 2.5), lo=(1.2, 1))
    folds = (P(wedge(CX + 40, sy + 30, CX + 46, hp - 12, 9), hd["s"], 0.8) + P(cres(CX - 44, hp - 22, CX - 30, hp - 14, -1.4, 2.2), hd["s"])
             + P(cres(CX + 30, hp - 14, CX + 46, hp - 22, -1.4, 2.2), hd["s"]) + P(cres(CX - 40, sy + 14, CX - 48, sy + 30, 1.2, 1.8), hd["s"], 0.7)
             + ln(line_c([(CX - 50, sy + 18), (CX - 38, sy + 6), (CX - 20, sy + 2)]), 0.9, hd["l"], 0.8, "2 2")
             + ln(line_c([(CX + 50, sy + 18), (CX + 38, sy + 6), (CX + 20, sy + 2)]), 0.9, hd["s"], 0.9, "2 2"))
    torso = piece(f"{p}-torso-piece", "Hoodie", cel(p, td, hd, extra=folds + bandx + pocket))
    nk = neck(p, J, B, skin)
    lip = blob([(CX - 32, sy + 4), (CX - 26, sy - 8), (CX - 12, sy - 4), (CX, sy + 8), (CX + 12, sy - 4), (CX + 26, sy - 8), (CX + 32, sy + 4),
                (CX + 20, sy + 18), (CX, sy + 22), (CX - 20, sy + 18)])
    lip_ex = P(cres(CX - 22, sy + 12, CX + 22, sy + 12, -3, 2.4), hd["s"]) + P(blob([(CX - 10, sy + 2), (CX, sy + 9), (CX + 10, sy + 2), (CX, sy + 13)]), hd["d"])
    strings = "".join(ln(line_c([(CX + s_ * 7, sy + 14), (CX + s_ * 9, sy + 30), (CX + s_ * 7, sy + 46)]), 1.8, "#f4efe6")
                      + f'<path d="{blob([(CX+s_*7-1.8, sy+45), (CX+s_*7+1.8, sy+45), (CX+s_*7+1.6, sy+52), (CX+s_*7-1.6, sy+52)])}" fill="#cfc4bd"/>' for s_ in (-1, 1))
    col = piece(f"{p}-collar", "Hood (front) + drawstrings", cel(p, lip, hd, extra=lip_ex, so=(3, 3), lo=(1.2, 1)) + strings)
    arms = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        sh_ = (J["sh"][i][0] + side * 3, J["sh"][i][1] + 6)     # dropped shoulder
        up, fore, cuff = long_sleeve(p, s, side, sh_, J["el"][i], J["wr"][i], B, hd, relaxed=3.2, cuff=dict(hd, b=hd["s"], s=hd["d"], l=hd["b"]), rib=True)
        arms.append(arm_rig(p, s, sh_, J["el"][i], J["wr"][i], up, fore, cuff, hand(p, side, J["wr"][i], B["hand"], skin)))
    head = LF.bro_face(Pen(dict(BASE), p), C, p)
    return assemble(p, J, "", [pelvis], legs, [hood_back, torso, nk, col], arms, head)


# ================================================================== LITTLE BROTHER 林小宇 — loose tee, casual shorts, chunky sneakers, softer hair

def kid_hair_soft(C, part):
    if part == "back":
        return ""
    h = C["head"]; cx, cy, rx, top = CX, h["cy"], h["rx"], h["top"]
    pen = Pen(dict(BASE), "kid")
    st, arc = LF.tuft_arc(cx, cy - 2, rx + 5, top + 6, 7, 8, False, math.pi + 0.28, 2 * math.pi - 0.28)
    hl = cy - top * 0.48
    d = (f"M {f(cx-rx-1)},{f(cy+2)} C {f(cx-rx-3)},{f(cy-10)} {f(st[0]-2)},{f(st[1]+8)} {f(st[0])},{f(st[1])}" + arc +
         f" C {f(cx+rx+5)},{f(cy-top*0.3)} {f(cx+rx+3)},{f(cy-10)} {f(cx+rx+1)},{f(cy+2)} L {f(cx+rx-3)},{f(cy+2)} "
         f"C {f(cx+rx-4)},{f(cy-top*0.25)} {f(cx+rx*0.7)},{f(hl-2)} {f(cx+rx*0.5)},{f(hl)} "
         f"Q {f(cx+rx*0.44)},{f(hl+6)} {f(cx+rx*0.34)},{f(hl+9)} Q {f(cx+rx*0.28)},{f(hl+1)} {f(cx+rx*0.18)},{f(hl)} "
         f"Q {f(cx+rx*0.1)},{f(hl+8)} {f(cx+rx*0.0)},{f(hl+11)} Q {f(cx-rx*0.06)},{f(hl+1)} {f(cx-rx*0.18)},{f(hl)} "
         f"Q {f(cx-rx*0.26)},{f(hl+6)} {f(cx-rx*0.36)},{f(hl+9)} Q {f(cx-rx*0.42)},{f(hl+1)} {f(cx-rx*0.5)},{f(hl)} "
         f"C {f(cx-rx*0.75)},{f(hl-2)} {f(cx-rx+3)},{f(cy-top*0.25)} {f(cx-rx+3)},{f(cy+2)} Z")
    cow = blob([(cx + 2, cy - top - 4, 1), (cx + 1, cy - top - 16), (cx + 10, cy - top - 24), (cx + 19, cy - top - 20), (cx + 16, cy - top - 14),
                (cx + 10, cy - top - 15), (cx + 8, cy - top - 4, 1)])
    shine = f'<path d="M {f(cx-rx*0.5)},{f(cy-top*0.82)} Q {f(cx)},{f(cy-top*1.02)} {f(cx+rx*0.45)},{f(cy-top*0.84)}" fill="none" stroke="#45363c" stroke-width="4" stroke-linecap="round"/>'
    return piece("kid-hair-front", "Hair", pen.shape(cow, C["hair"], C["hair_sh"]) + pen.shape(d, C["hair"], C["hair_sh"], extra=shine))


def kid(p="kid"):
    C = LF.KID
    B, h = C["body"], C["head"]
    J = joints(B, h); J["sy"], J["waist"] = B["sy"], B["hip"]
    skin = (C["skin"], C["skin_sh"])
    tee, sh = PAL["k_tee"], PAL["k_shorts"]
    legs = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        th, shn = bare_leg(p, s, J["hip"][i], J["knee"][i], J["ank"][i], B, skin, PAL["k_sock"], 0.5, band="#b02745")
        legs.append(rig(f"{p}-leg-{s}", J["hip"][i], th + rig(f"{p}-knee-{s}", J["knee"][i], shn + rig(f"{p}-ankle-{s}", J["ank"][i],
                    shoe(p, side, J["ank"][i], B["foot"][0] + 2, B["foot"][1] + 2, "sneaker", PAL["k_shoe"])))))
    # casual shorts with rolled cuffs
    hy = J["hipY"]
    shorts = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        hip, knee = J["hip"][i], J["knee"][i]
        e = (hip[0] + (knee[0] - hip[0]) * 0.5 + side * 2, hip[1] + (knee[1] - hip[1]) * 0.5)
        d, o = limb([hip, e], [B["thr"] + 3, B["thr"] + 4.5], False, True, k1=0.25)
        r = B["thr"] + 4.5
        cuff = blob([(e[0] - r - 0.5, e[1] - 6), (e[0], e[1] - 4.5), (e[0] + r + 0.5, e[1] - 6), (e[0] + r + 1, e[1] + 2), (e[0], e[1] + 3.5), (e[0] - r - 1, e[1] + 2)])
        ex = P(cuff, sh["s"]) + ln(f"M {f(e[0]-r)},{f(e[1]-1)} Q {f(e[0])},{f(e[1]+1)} {f(e[0]+r)},{f(e[1]-1)}", 1, sh["d"])
        ex += P(wedge(hip[0] + side * 2, hip[1] + 4, e[0] + side * 5, e[1] - 7, 5), sh["s"], 0.75)
        shorts.append(piece(f"{p}-shorts-{s}", f"Shorts leg {s}", cel(p, d, sh, o, extra=ex)))
    w = B["hipx"] + B["thr"] + 3
    pel = blob([(CX - w + 2, B["hip"] - 8, 1), (CX + w - 2, B["hip"] - 8, 1), (CX + w + 1, hy + 4), (CX + w - 2, hy + 16), (CX + 5, hy + 18),
                (CX, hy + 12), (CX - 5, hy + 18), (CX - w + 2, hy + 16), (CX - w - 1, hy + 4)])
    pex = (ln(line_c([(CX + 1, B["hip"] - 4), (CX + 1, hy + 8)]), 1.1, sh["d"])
           + "".join(ln(line_c([(CX + s_ * (w - 12), B["hip"] - 7), (CX + s_ * (w - 5), B["hip"] + 2), (CX + s_ * (w - 1), B["hip"] + 4)]), 1, sh["d"]) for s_ in (-1, 1)))
    pelvis = piece(f"{p}-pelvis", "Shorts top", cel(p, pel, sh, extra=pex))
    sy, hp = B["sy"], B["hip"]
    td = blob([(CX - 14, sy - 3), (CX - 28, sy + 1), (CX - 34, sy + 10), (CX - 37, sy + 30), (CX - 41, sy + 54), (CX - 45, hp - 2),
               (CX - 42, hp + 8), (CX - 20, hp + 10), (CX, hp + 12), (CX + 20, hp + 10), (CX + 42, hp + 8), (CX + 45, hp - 2),
               (CX + 41, sy + 54), (CX + 37, sy + 30), (CX + 34, sy + 10), (CX + 28, sy + 1), (CX + 14, sy - 3)])
    folds = (P(wedge(CX + 30, sy + 26, CX + 36, hp + 4, 7), tee["s"], 0.8) + P(cres(CX - 36, hp - 4, CX - 18, hp + 2, -1.4, 2), tee["s"])
             + P(cres(CX + 14, hp + 2, CX + 34, hp - 6, -1.4, 2), tee["s"]) + P(cres(CX - 6, hp - 10, CX + 8, hp - 12, -1, 1.6), tee["s"], 0.7)
             + ln(line_c([(CX - 42, hp + 4), (CX, hp + 7), (CX + 42, hp + 4)]), 0.9, tee["d"], 0.9, "2 2"))
    star = LF.kid_torso(None, C)
    torso = piece(f"{p}-torso-piece", "Tee", cel(p, td, tee, extra=folds + star))
    nk = neck(p, J, B, skin)
    col = piece(f"{p}-collar", "Neckline", P(blob([(CX - 15, sy - 3), (CX, sy + 10), (CX + 15, sy - 3), (CX + 11, sy - 3), (CX, sy + 5), (CX - 11, sy - 3)]), tee["s"]))
    arms = []
    for i, side in enumerate((-1, 1)):
        s = "L" if side < 0 else "R"
        sh_, el, wr = J["sh"][i], J["el"][i], J["wr"][i]
        da, oa = limb([sh_, el], [B["armr"] - 1.5, B["foreR"]], True, False)
        mid = (sh_[0] + (el[0] - sh_[0]) * 0.62 + side * 1.5, sh_[1] + (el[1] - sh_[1]) * 0.62)
        ds, os_ = limb([sh_, mid], [B["armr"] + 1, B["armr"] + 2.6], True, True, k0=0.55, k1=0.15)
        r = B["armr"] + 2.6
        sx = (P(cres(mid[0] - r, mid[1] - 2, mid[0] + r, mid[1] - 2, -1.6, 2), tee["s"])
              + P(cres(sh_[0] - side * 3, sh_[1] + 12, sh_[0] - side * r * 0.9, sh_[1] + 18, 1, 1.8), tee["s"], 0.8))
        up = piece(f"{p}-upperarm-{s}", f"Upper arm + sleeve {s}", flat(da, *skin, outline=oa) + cel(p, ds, tee, os_, extra=sx))
        df, of = limb([el, ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2), wr], [B["foreR"], B["foreR"] + 0.3, B["foreR"] - 1], False, False)
        fore = piece(f"{p}-forearm-{s}", f"Forearm {s}", flat(df, *skin, outline=of))
        arms.append(arm_rig(p, s, sh_, el, wr, up, fore, "", hand(p, side, wr, B["hand"], skin)))
    old = LF.kid_hair
    LF.kid_hair = kid_hair_soft
    try:
        head = LF.kid_face(Pen(dict(BASE), p), C, p)
    finally:
        LF.kid_hair = old
    return assemble(p, J, "", [pelvis] + shorts, legs, [torso, nk, col], arms, head)


# ================================================================== DELTA 德尔塔 — three options

CAT = dict(fur="#e8913f", fur_l="#f3ac5c", fur_s="#c8702c", stripe="#b85c22", cream="#f8ead3", cream_s="#e6cfae",
           pink="#f2a3a0", nose="#e07f86", ink="#2b2027", eye="#f2b441", line="#8a4a24")


def delta(opt="A", p=None):
    """opt A: lazy loaf-sitter · B: curious, head tilt, one paw up · C: playful, tail swish, tongue out."""
    p = p or f"delta{opt}"
    K = CAT
    fur = dict(b=K["fur"], s=K["fur_s"], l=K["fur_l"], o="#b9672a")
    crm = dict(b=K["cream"], s=K["cream_s"], l="#fff6e8", o="#dcc19c")
    gy = GROUND
    cx = CX
    V = dict(A=dict(bw=60, bh=96, hw=50, hy=gy - 118, tilt=0, lid=0.42, look=(0, 1.2), mouth="smug", paw=False, tail="wrap"),
             B=dict(bw=54, bh=100, hw=47, hy=gy - 124, tilt=-9, lid=0.0, look=(1.8, -2.2), mouth="o", paw=True, tail="hook"),
             C=dict(bw=58, bh=92, hw=49, hy=gy - 114, tilt=4, lid=0.0, look=(-0.8, 0.6), mouth="blep", paw=False, tail="swish"))[opt]
    out = []
    # ---- tail (behind body)
    if V["tail"] == "wrap":
        tp = [(cx + 44, gy - 26), (cx + 64, gy - 16), (cx + 58, gy - 3), (cx + 36, gy + 1), (cx + 14, gy - 1)]
    elif V["tail"] == "hook":
        tp = [(cx + 42, gy - 22), (cx + 70, gy - 36), (cx + 80, gy - 74), (cx + 70, gy - 100), (cx + 56, gy - 98)]
    else:
        tp = [(cx - 40, gy - 22), (cx - 70, gy - 30), (cx - 78, gy - 62), (cx - 94, gy - 82), (cx - 88, gy - 104)]
    td, to = limb(tp, [9, 10, 9.5, 8.5, 7], True, True)
    rings = ""
    for k in (1, 2, 3):
        a, b = tp[k], tp[k + 1] if k + 1 < len(tp) else tp[k]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * 12, dx / L * 12
        rings += P(cres(a[0] + nx, a[1] + ny, a[0] - nx, a[1] - ny, 2, 3.2), K["stripe"])
    tip = tp[-1]
    rings += f'<circle cx="{f(tip[0])}" cy="{f(tip[1])}" r="7" fill="{K["stripe"]}"/>'
    tail_piece = piece(f"{p}-tail-piece", "Tail", cel(p, td, fur, to, extra=rings))
    if V["tail"] != "wrap":
        out.append(rig(f"{p}-tail", tp[0], tail_piece))
    # ---- body: rounded pear with a belly
    bw, bh = V["bw"], V["bh"]
    top = gy - bh
    body = blob([(cx - 26, top), (cx - 40, top + 14), (cx - bw + 6, top + 44), (cx - bw - 2, gy - 30), (cx - bw + 4, gy - 6),
                 (cx - bw + 22, gy + 1), (cx, gy + 2), (cx + bw - 22, gy + 1), (cx + bw - 4, gy - 6), (cx + bw + 2, gy - 30),
                 (cx + bw - 6, top + 44), (cx + 40, top + 14), (cx + 26, top)])
    stripes = ""
    for s in (-1, 1):
        for k, yy in enumerate((top + 30, top + 50, top + 70)):
            x0 = cx + s * (bw + 4)
            stripes += P(blob([(x0, yy - 4), (x0 - s * 20, yy + 2 + k), (x0 - s * 26, yy + 7 + k, 1), (x0 - s * 18, yy + 8 + k), (x0, yy + 6)]), K["stripe"])
    belly = blob([(cx - 22, top + 8), (cx + 22, top + 8), (cx + 34, top + 46), (cx + 34, gy - 18), (cx + 18, gy - 2), (cx - 18, gy - 2), (cx - 34, gy - 18), (cx - 34, top + 46)])
    belly_ex = P(cres(cx - 26, gy - 16, cx + 26, gy - 16, -3, 3), crm["s"]) + "".join(
        ln(f"M {f(cx+x-3)},{f(y)} l 3,3 l 3,-3", 1.1, crm["s"]) for x, y in ((-10, top + 30), (6, top + 40), (-4, top + 56)))
    out.append(piece(f"{p}-body", "Body", cel(p, body, fur, extra=stripes)))
    out.append(piece(f"{p}-belly", "Chest + belly", cel(p, belly, crm, extra=belly_ex, so=(4, 3), lo=(1.4, 1))))
    # haunches + back paws
    for s in (-1, 1):
        hx = cx + s * (bw - 16)
        hd_ = blob([(hx - s * 14, gy - 44), (hx + s * 6, gy - 50), (hx + s * 20, gy - 30), (hx + s * 16, gy - 4), (hx - s * 4, gy + 1), (hx - s * 16, gy - 14)])
        hex_ = P(blob([(hx + s * 18, gy - 36), (hx + s * 4, gy - 34), (hx + s * 2, gy - 30, 1), (hx + s * 19, gy - 28)]), K["stripe"])
        out.append(piece(f"{p}-haunch-{'L' if s < 0 else 'R'}", "Haunch", cel(p, hd_, fur, extra=hex_, so=(4, 3))))
        bp = blob([(hx + s * 2, gy - 8), (hx + s * 18, gy - 9), (hx + s * 22, gy - 2), (hx + s * 14, gy + 2), (hx - s * 2, gy + 2)])
        out.append(piece(f"{p}-backpaw-{'L' if s < 0 else 'R'}", "Back paw", cel(p, bp, crm, so=(2, 1.5), lo=(1, 1))))
    # front legs: curved, chubby, round paws
    for s in (-1, 1):
        sid = "L" if s < 0 else "R"
        if V["paw"] and s > 0:   # curious: right paw lifted and curled
            lp = [(cx + 18, top + 24), (cx + 30, top + 40), (cx + 34, top + 54)]
            ld, lo_ = limb(lp, [10.5, 9.5, 9.5], True, False)
            px, py = cx + 34, top + 60
            paw = blob([(px - 9, py - 7), (px + 4, py - 9), (px + 11, py - 2), (px + 8, py + 7), (px - 4, py + 8), (px - 11, py + 1)])
            toes = ln(f"M {f(px-4)},{f(py+7)} l 0,-4 M {f(px+3)},{f(py+7)} l 0,-4", 1.2, crm["s"])
            out.append(rig(f"{p}-leg-{sid}", lp[0], piece(f"{p}-leg-{sid}-piece", "Front leg (raised)", cel(p, ld, fur, lo_)
                           + cel(p, paw, crm, so=(2.5, 2), lo=(1, 1)) + toes)))
            continue
        lp = [(cx + s * 19, top + 40), (cx + s * 25, top + 62), (cx + s * 21, gy - 12)]
        ld, lo_ = limb(lp, [11.5, 11.5, 10.5], True, False)
        sx = P(blob([(cx + s * 36, top + 60), (cx + s * 16, top + 62), (cx + s * 15, top + 66, 1), (cx + s * 37, top + 66)]), K["stripe"])
        px, py = cx + s * 21, gy - 6
        paw = blob([(px - 11, py - 4), (px, py - 8), (px + 11, py - 4), (px + 12, py + 4), (px, py + 8), (px - 12, py + 4)])
        toes = ln(f"M {f(px-4)},{f(py+8)} l 0,-4.5 M {f(px+4)},{f(py+8)} l 0,-4.5", 1.2, crm["s"])
        out.append(rig(f"{p}-leg-{sid}", lp[0], piece(f"{p}-leg-{sid}-piece", "Front leg", cel(p, ld, fur, lo_, extra=sx)
                       + cel(p, paw, crm, so=(2.5, 2), lo=(1, 1)) + toes)))
    if V["tail"] == "wrap":
        out.append(rig(f"{p}-tail", tp[0], tail_piece))
    # collar + bell (sits right under the head: hardly any neck)
    cy_ = top + 6
    collar = blob([(cx - 30, cy_ - 4), (cx, cy_ + 4), (cx + 30, cy_ - 4), (cx + 30, cy_ + 4), (cx, cy_ + 12), (cx - 30, cy_ + 4)])
    out.append(piece(f"{p}-collar", "Collar", cel(p, collar, dict(b="#9b1d3c", s="#76142d", l="#b8304f"), so=(2, 2), lo=(1, 1))))
    bell = (cel(p, ell(cx, cy_ + 19, 7, 7), dict(b="#e3b85a", s="#b98a2e", l="#f3d27e"), so=(2.5, 2), lo=(1, 1))
            + ln(f"M {f(cx-6.6)},{f(cy_+19)} L {f(cx+6.6)},{f(cy_+19)}", 1.2, "#9a7124") + f'<circle cx="{CX}" cy="{f(cy_+22.5)}" r="1.4" fill="#7a5718"/>')
    out.append(piece(f"{p}-bell", "Bell", bell))
    # ---- head
    hw, hy = V["hw"], V["hy"]
    H = []
    for s in (-1, 1):
        sid = "L" if s < 0 else "R"
        perk = -4 if opt == "B" else 0
        e = blob([(cx + s * 12, hy - 30), (cx + s * 22, hy - 48 + perk), (cx + s * 32, hy - 58 + perk), (cx + s * 37, hy - 56 + perk),
                  (cx + s * 41, hy - 42 + perk), (cx + s * 44, hy - 18)])
        inner = blob([(cx + s * 20, hy - 34), (cx + s * 29, hy - 50 + perk), (cx + s * 34, hy - 50 + perk), (cx + s * 37, hy - 36), (cx + s * 36, hy - 26)])
        tuft = ln(line_c([(cx + s * 30, hy - 30), (cx + s * 31, hy - 40 + perk), (cx + s * 33, hy - 46 + perk)]), 1.2, crm["b"])
        H.append(piece(f"{p}-ear-{sid}", f"Ear {sid}", cel(p, e, fur, extra=P(inner, K["pink"]) + tuft, so=(3, 2))))
    head = blob([(cx, hy - 40), (cx + hw * 0.55, hy - 37), (cx + hw * 0.9, hy - 20), (cx + hw, hy), (cx + hw + 7, hy + 12),
                 (cx + hw - 1, hy + 16), (cx + hw + 3, hy + 22), (cx + hw - 10, hy + 31), (cx + hw * 0.4, hy + 37), (cx, hy + 38),
                 (cx - hw * 0.4, hy + 37), (cx - hw + 10, hy + 31), (cx - hw - 3, hy + 22), (cx - hw + 1, hy + 16), (cx - hw - 7, hy + 12),
                 (cx - hw, hy), (cx - hw * 0.9, hy - 20), (cx - hw * 0.55, hy - 37)])
    marks = "".join(P(blob([(cx + x - 3, hy - 41), (cx + x + 3, hy - 41), (cx + x * 0.7 + 1.2, hy - 41 + L), (cx + x * 0.7, hy - 40 + L + 1.5, 1), (cx + x * 0.7 - 1.2, hy - 41 + L)]), K["stripe"])
                    for x, L in ((-11, 15), (0, 19), (11, 15)))
    for s in (-1, 1):
        for k in (0, 1):
            y0 = hy + 4 + k * 9
            marks += P(blob([(cx + s * (hw + 6), y0), (cx + s * (hw - 12), y0 + 2), (cx + s * (hw - 16), y0 + 4, 1), (cx + s * (hw - 10), y0 + 6), (cx + s * (hw + 4), y0 + 5)]), K["stripe"])
    H.append(piece(f"{p}-head-piece", "Head", cel(p, head, fur, extra=marks)))
    # muzzle: two whisker pads + chin
    muz = blob([(cx, hy + 9), (cx + 9, hy + 6), (cx + 19, hy + 11), (cx + 21, hy + 21), (cx + 12, hy + 28), (cx, hy + 31),
                (cx - 12, hy + 28), (cx - 21, hy + 21), (cx - 19, hy + 11), (cx - 9, hy + 6)])
    dots = "".join(f'<circle cx="{f(cx+s*x)}" cy="{f(hy+y)}" r="0.9" fill="{K["cream_s"]}"/>' for s in (-1, 1) for x, y in ((8, 16), (12, 19), (9, 21)))
    H.append(piece(f"{p}-muzzle", "Muzzle", cel(p, muz, crm, extra=dots, so=(2.5, 2), lo=(1, 1))))
    H.append(LF.soft_cheeks(p, hy, 30, 14, 9, 5.5, col="#f08a86", op=0.45))
    # eyes: round whites, amber iris, simple pupil; lids for the lazy option
    eyes = ""
    for s in (-1, 1):
        x, y = cx + s * 18, hy - 4
        rx_, ry_ = 9.6, 10.6
        ed = ell(x, y, rx_, ry_)
        c = nid(p + "e")
        ix, iy = x + V["look"][0], y + V["look"][1]
        inner = (f'<path d="{ell(ix, iy, 6.6, 7.2)}" fill="{K["eye"]}"/><path d="{ell(ix, iy, 6.6, 7.2)}" fill="none" stroke="#c98a22" stroke-width="1"/>'
                 f'<path d="{ell(ix, iy+0.4, 3.1, 4.6)}" fill="{K["ink"]}"/><circle cx="{f(ix-2.4)}" cy="{f(iy-2.8)}" r="1.7" fill="#fff"/>')
        lid = ""
        if V["lid"]:
            ly = y - ry_ + 2 * ry_ * V["lid"]
            lid = (f'<path d="M {f(x-rx_-2)},{f(y-ry_-2)} L {f(x+rx_+2)},{f(y-ry_-2)} L {f(x+rx_+2)},{f(ly-s*1.4)} Q {f(x)},{f(ly+2.5)} {f(x-rx_-2)},{f(ly+s*1.4)} Z" fill="{K["fur"]}"/>')
            lidline = ln(f"M {f(x-rx_)},{f(ly+s*1.2)} Q {f(x)},{f(ly+2.5)} {f(x+rx_)},{f(ly-s*1.2)}", 1.8, K["line"])
        else:
            lidline = ""
        eyes += (f'<clipPath id="{c}"><path d="{ed}"/></clipPath><path d="{ed}" fill="#fffdf8"/><g clip-path="url(#{c})">{inner}{lid}</g>'
                 f'<path d="{ed}" fill="none" stroke="{K["line"]}" stroke-width="1.6"/>' + lidline)
    H.append(rig(f"{p}-eyes", (cx, hy - 4), piece(f"{p}-eye-pair", "Eyes", eyes)))
    nz = blob([(cx - 5.5, hy + 9), (cx + 5.5, hy + 9), (cx + 4.5, hy + 12.5), (cx, hy + 16), (cx - 4.5, hy + 12.5)])
    H.append(piece(f"{p}-nose", "Nose", P(nz, K["nose"]) + f'<path d="{ell(cx-1.6, hy+10.6, 1.6, 0.9)}" fill="#f6b8b8"/>'))
    mx, my = cx, hy + 16
    if V["mouth"] == "smug":
        m = ln(f"M {f(mx)},{f(my)} L {f(mx)},{f(my+3)} M {f(mx-9)},{f(my+3)} Q {f(mx-4)},{f(my+8)} {f(mx)},{f(my+3)} Q {f(mx+4)},{f(my+8)} {f(mx+10)},{f(my+1)}", 1.7, K["line"])
    elif V["mouth"] == "o":
        m = (ln(f"M {f(mx)},{f(my)} L {f(mx)},{f(my+3)}", 1.7, K["line"])
             + f'<path d="{ell(mx, my+7.5, 3.4, 4)}" fill="#7a2a33" stroke="{K["line"]}" stroke-width="1.3"/>')
    else:
        tg = blob([(mx - 4, my + 5), (mx + 4, my + 5), (mx + 4.5, my + 11), (mx, my + 13.5), (mx - 4.5, my + 11)])
        m = (P(tg, "#e8737f") + ln(f"M {f(mx)},{f(my+6)} L {f(mx)},{f(my+10)}", 0.9, "#c4566a")
             + ln(f"M {f(mx)},{f(my)} L {f(mx)},{f(my+3)} M {f(mx-9)},{f(my+2)} Q {f(mx-4)},{f(my+8)} {f(mx)},{f(my+3)} Q {f(mx+4)},{f(my+8)} {f(mx+9)},{f(my+2)}", 1.7, K["line"]))
    H.append(piece(f"{p}-mouth", "Mouth", m))
    wh = "".join(ln(line_c([(cx + s * 22, hy + 16 + i * 5), (cx + s * 36, hy + 13 + i * 8), (cx + s * 48, hy + 12 + i * 11)]), 1, "#fff8ee", 0.95) for s in (-1, 1) for i in (0, 1))
    H.append(piece(f"{p}-whiskers", "Whiskers", wh))
    out.append(rig(f"{p}-head", (cx, hy + 34), f'<g transform="rotate({V["tilt"]} {cx} {hy+30})">' + "".join(H) + "</g>"))
    return rig(f"{p}-root", (cx, gy), "".join(out))


CHARS = [
    ("dad", "林志远", "Lín Zhìyuǎn", "คุณพ่อ", dad),
    ("mom", "苏婉晴", "Sū Wǎnqíng", "คุณแม่", mom),
    ("bro", "林宇辰", "Lín Yǔchén", "พี่ชาย", bro),
    ("ruoxi", "林若曦", "Lín Ruòxī", "รั่วซี (ตัวหลัก)", ruoxi),
    ("kid", "林小宇", "Lín Xiǎoyǔ", "น้องชาย", kid),
    ("delta", "德尔塔", "Délètǎ", "แมว (Opt. A)", lambda p="delta": delta("A", p)),
]
