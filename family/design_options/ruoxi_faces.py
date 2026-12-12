"""林若曦 Ruoxi: face design exploration, 5 options (A-E), front and 3/4 views.

Style: flat 2D vector illustration with graphic cel shading (base / shadow / highlight as hard-edged
shapes cut by clip paths). No blur, no glossy highlights, no full-face gradients.

Geometry
- Every shape is a list of points joined by Catmull-Rom -> cubic Bezier curves (custom paths, no
  circles or ellipses for the face).
- Units: head units, origin between the eyes at the ear plane, y down. Face ~150 wide, crown -140,
  chin ~+118.
- 3/4 view: the head is modelled as horizontal cross-sections (half-width w(y) from the front outline,
  a forward offset z0(y) and a depth dz(y) that dips at the eye socket and narrows at the chin). Each
  point is placed on that surface and turned by `yaw`. The silhouette, nose and chin therefore turn
  correctly instead of the picture being bent.
"""
import math, random

# ---------------------------------------------------------------- palette (shared by all options)
SKIN = dict(base="#f6d6c2", shadow="#e6b49d", deep="#cf8f78", hi="#fde9dc", line="#c98670")
HAIR = dict(base="#2f2226", shadow="#1d1316", deep="#140c0f", hi="#4d383c")
LIP = dict(upper="#b8616b", lower="#d27f84", inside="#6b2431", tongue="#d9747f", tongue_sh="#bd5b67",
           teeth="#fffaf6", teeth_sh="#eadbd5")
EYE = dict(white="#fffdfb", white_sh="#eadad6", iris="#6a3d27", iris_sh="#3b2216", iris_hi="#93603e",
           pupil="#1a0e0b", lid="#2a1b1d", crease="#d09a86", lower="#a7766a")
BROW = "#3a2629"
BLUSH = "#e0928f"
BOW = dict(base="#9b1d3c", shadow="#6e1229", hi="#bf3a59", knot="#84172f")
SWEATER = dict(base="#f3e7d7", shadow="#dfcdb6", line="#cdb79e")


def fmt(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


# ---------------------------------------------------------------- curves
def _ctrl(pts, i, closed):
    n = len(pts)
    if closed:
        return pts[(i - 1) % n], pts[i % n], pts[(i + 1) % n], pts[(i + 2) % n]
    g = lambda j: pts[max(0, min(n - 1, j))]
    return g(i - 1), g(i), g(i + 1), g(i + 2)


def smooth(pts, closed=True, k=1 / 6):
    """Catmull-Rom through pts -> cubic path. A point (x, y, 1) is a sharp corner."""
    if not pts:
        return ""
    n = len(pts)
    d = f"M {fmt(pts[0][0])},{fmt(pts[0][1])}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = _ctrl(pts, i, closed)
        s1 = 0 if len(p1) > 2 and p1[2] else k
        s2 = 0 if len(p2) > 2 and p2[2] else k
        c1 = (p1[0] + (p2[0] - p0[0]) * s1, p1[1] + (p2[1] - p0[1]) * s1)
        c2 = (p2[0] - (p3[0] - p1[0]) * s2, p2[1] - (p3[1] - p1[1]) * s2)
        d += f" C {fmt(c1[0])},{fmt(c1[1])} {fmt(c2[0])},{fmt(c2[1])} {fmt(p2[0])},{fmt(p2[1])}"
    return d + (" Z" if closed else "")


def sample(pts, closed=False, per=10):
    """Dense points along the Catmull-Rom curve (for widths, normals, lookups)."""
    out = []
    n = len(pts)
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = _ctrl(pts, i, closed)
        for j in range(per):
            t = j / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[a]) + (-p0[a] + p2[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t2
                                    + (-p0[a] + 3 * p1[a] - 3 * p2[a] + p3[a]) * t3) for a in (0, 1)))
    if not closed:
        out.append(tuple(pts[-1][:2]))
    return out


def ribbon(center, widths, per=4, round_end=False):
    """Tapered brush shape along a centre line. widths: one per centre point."""
    S = sample(center, per=per)
    m = len(S)
    W = []
    for i in range(m):
        u = i / (m - 1) * (len(widths) - 1)
        a = int(min(len(widths) - 2, u))
        W.append(widths[a] + (widths[a + 1] - widths[a]) * (u - a))
    L, R = [], []
    for i in range(m):
        a, b = S[max(0, i - 1)], S[min(m - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        L.append((S[i][0] + nx * W[i] / 2, S[i][1] + ny * W[i] / 2))
        R.append((S[i][0] - nx * W[i] / 2, S[i][1] - ny * W[i] / 2))
    tip0 = (S[0][0], S[0][1], 0 if round_end else 1)
    tip1 = (S[-1][0], S[-1][1], 0 if round_end else 1)
    return [tip0] + L[1:-1] + [tip1] + R[-2:0:-1]


def lerp_table(T, y, idx):
    if y <= T[0][0]:
        return T[0][idx]
    for a, b in zip(T, T[1:]):
        if y <= b[0]:
            u = (y - a[0]) / (b[0] - a[0])
            u = u * u * (3 - 2 * u)
            return a[idx] + (b[idx] - a[idx]) * u
    return T[-1][idx]


def half_width_lookup(outline_pts, side):
    """w(y) from one side of a closed outline (side +1 right, -1 left)."""
    S = sample(outline_pts, closed=True, per=24)
    rows = {}
    for x, y in S:
        if x * side >= 0:
            k = round(y)
            rows[k] = max(rows.get(k, 0), abs(x))
    ys = sorted(rows)

    def w(y):
        if not ys or y < ys[0] or y > ys[-1]:
            return 0.0
        k = int(math.floor(y))
        a, b = rows.get(k), rows.get(k + 1)
        if a is None or b is None:
            near = min(ys, key=lambda q: abs(q - y))
            return rows[near]
        return a + (b - a) * (y - k)
    return w


# ---------------------------------------------------------------- head model and views
class Head:
    def __init__(self, o):
        self.o = o
        cy = o["chin_y"]
        R = [(0, -130), (o["crown_w"] * 0.72, -120), (o["crown_w"], -60), (o["temple_w"], -20),
             (o["cheek_w"], o["cheek_y"]), (o["cheek_w"] - o["hollow"], o["cheek_y"] + 32),
             (o["jaw_w"], o["jaw_y"]), (o["chin_w"], cy - 9), (0, cy)]
        self.outline = R + [(-x, y) for x, y in reversed(R[1:-1])]
        self.w = half_width_lookup(self.outline, 1)
        # (y, z0, dz): forward offset and depth of each cross-section
        self.depth = [(-150, 0, 92), (-40, 0, 92), (-14, 1, 90), (10, 2, 80), (30, 5, 84), (58, 12, 72),
                      (o["jaw_y"] + 6, 22, 56), (cy - 14, 36, 30), (cy, 42, 14)]
        self.hair_out = None

    def set_hair(self, back_pts, shell):
        self.hair_out = back_pts
        self.wh_r = half_width_lookup(back_pts, 1)
        self.wh_l = half_width_lookup(back_pts, -1)
        self.shell = shell   # (y, Zh front depth, Bh back depth)


class View:
    def __init__(self, head, yaw, prefix):
        self.h, self.yaw, self.p = head, yaw, prefix
        self.c, self.s = math.cos(yaw), math.sin(yaw)
        self.defs, self.n = [], 0

    # ---- projection
    def fx(self, x, y, p=0.0):
        """Point on the face surface (+ protrusion p toward the viewer) -> screen x."""
        if not self.yaw:
            return x
        h = self.h
        w = h.w(y)
        z0, dz = lerp_table(h.depth, y, 1), lerp_table(h.depth, y, 2)
        if w <= 0.5:
            return z0 * self.s + x * self.c + p * self.s
        if x >= w:
            return z0 * self.s + math.hypot(w * self.c, dz * self.s) + (x - w) * self.c + p * self.s
        if x <= -w:
            return z0 * self.s - w * self.c + (x + w) * self.c + p * self.s
        ph = math.asin(x / w)
        return w * math.sin(ph) * self.c + (z0 + dz * math.cos(ph)) * self.s + p * self.s

    def hx(self, x, y):
        """Point on the hair mass -> screen x (over the face it rides just above the skin)."""
        if not self.yaw:
            return x
        h = self.h
        w = h.w(y)
        if abs(x) <= w:
            return self.fx(x, y, 5)
        Zh, Bh = lerp_table(h.shell, y, 1), lerp_table(h.shell, y, 2)
        if y < -40:   # the skull narrows toward the crown in depth as well as width
            Wtop = max(h.wh_r(y), h.wh_l(y), 1)
            Zh, Bh = min(Zh, Wtop * 1.05), min(Bh, Wtop * 1.2)
        z0 = lerp_table(h.depth, y, 1) if w > 0.5 else 0
        if x > 0:
            Wh = max(h.wh_r(y), w + 1)
            edge = self.fx(w, y, 5) if w > 0.5 else 0
            sil = math.hypot(Wh * self.c, Zh * self.s)
            if w > 0.5:
                sil = max(sil, self.fx(w + 0.01, y) + 2)
        else:
            Wh = max(h.wh_l(y), w + 1)
            edge = (z0 * self.s - w * self.c) if w > 0.5 else 0
            sil = -math.hypot(Wh * self.c, Bh * self.s)
        t = (abs(x) - w) / max(1.0, Wh - w)
        return edge + t * (sil - edge)

    def lx(self, x, y):
        """Face-framing lock: hangs beside the cheek, so it stays close to the face edge when turned."""
        if not self.yaw:
            return x
        w = self.h.w(y)
        if abs(x) <= w:
            return self.fx(x, y, 6)
        if w <= 0.5:
            return self.fx(x, y, 0) * 0.9
        if x > 0:   # far side: hangs from the outer hair silhouette, so it follows the head, not the jaw
            Wh = max(self.h.wh_r(y), x)
            sil = math.hypot(Wh * self.c, lerp_table(self.h.shell, y, 1) * self.s)
            return sil - (Wh - x) * self.c
        return self.fx(-w, y, 0) + (x + w) * self.c * 0.9

    def m(self, pts, kind="face", p=0.0):
        if kind == "lock":
            f = self.lx
        elif kind == "face":
            f = lambda x, y: self.fx(x, y, p)
        elif kind == "hair":
            f = self.hx
        elif kind == "neck":
            f = lambda x, y: x * self.c - 3 * self.s
        else:
            f = lambda x, y: x
        return [(f(q[0], q[1]), q[1]) + tuple(q[2:]) for q in pts]

    # ---- svg helpers
    def _id(self, k):
        self.n += 1
        return f"{self.p}{k}{self.n}"

    def clip(self, d):
        i = self._id("c")
        self.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
        return i

    def lin(self, stops, x2=0, y2=1):
        i = self._id("g")
        st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        self.defs.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>')
        return f"url(#{i})"

    def shape(self, pts, fill, kind="face", p=0.0, op=1.0, closed=True):
        d = smooth(self.m(pts, kind, p), closed)
        o = f' opacity="{op}"' if op != 1 else ""
        return f'<path d="{d}" fill="{fill}"{o}/>'

    def line(self, pts, color, wdt, kind="face", p=0.0, op=1.0):
        d = smooth(self.m(pts, kind, p), False)
        o = f' opacity="{op}"' if op != 1 else ""
        return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{wdt}" stroke-linecap="round" '
                f'stroke-linejoin="round"{o}/>')

    def face_outline(self):
        h = self.h
        if not self.yaw:
            return smooth(h.outline)
        top, cy = -130, h.o["chin_y"]
        ys = [top + (cy - top) * (i / 40) for i in range(41)]
        ys = ys[:-1] + [cy - 4, cy - 1.5, cy]
        right, left = [], []
        for y in ys:
            w = h.w(y)
            z0, dz = lerp_table(h.depth, y, 1), lerp_table(h.depth, y, 2)
            right.append((z0 * self.s + math.hypot(w * self.c, dz * self.s), y))
            left.append((z0 * self.s - w * self.c, y))
        bottom = right[-1][0] * 0.55 + left[-1][0] * 0.45
        pts = right[1:-1] + [(bottom, cy + 0.5)] + list(reversed(left[1:-1]))
        pts = [(right[0][0] * 0.5 + left[0][0] * 0.5, top)] + pts
        return smooth(pts)


def piece(name, label, body):
    return f'<g class="piece" data-name="{label}" id="{name}">{body}</g>'


# ---------------------------------------------------------------- features
def eye_pts(o, s):
    ex, ey, ew, eh, tilt = s * o["ex"], o["ey"], o["ew"], o["eh"], o["tilt"]
    X = lambda u: ex + s * u
    inner = (X(-ew), ey + 1.5, 1)
    outer = (X(ew), ey - tilt, 1)
    a = o["arch"]
    upper = [inner, (X(-ew * 0.55), ey - eh * 0.82), (X(ew * (a - 0.15)), ey - eh * 1.02),
             (X(ew * 0.72), ey - eh * 0.62 - tilt * 0.5), outer]
    lower = [outer, (X(ew * 0.6), ey + eh * 0.55), (X(-ew * 0.1), ey + eh * 0.78), (X(-ew * 0.7), ey + eh * 0.55)]
    return upper, lower


def eyes(v, o):
    out = []
    for s in (-1, 1):
        upper, lower = eye_pts(o, s)
        white = upper + lower[1:]
        cid = v.clip(smooth(v.m(white)))
        ex, ey = s * o["ex"], o["ey"]
        ix, iy, r = ex + o["look"], ey + o["eh"] * 0.12, o["iris"]
        circ = lambda cx, cy, rr, n=10: [(cx + rr * math.cos(2 * math.pi * i / n), cy + rr * math.sin(2 * math.pi * i / n)) for i in range(n)]
        inner = [v.shape(white, EYE["white"]),
                 v.shape(circ(ix, iy, r), EYE["iris"]),
                 # lower-right crescent of lighter iris (light enters from the upper left)
                 v.shape([(ix - r * 0.75, iy + r * 0.25), (ix - r * 0.2, iy + r * 0.55), (ix + r * 0.5, iy + r * 0.35),
                          (ix + r * 0.85, iy - r * 0.15), (ix + r * 0.75, iy + r * 0.6), (ix + r * 0.1, iy + r * 0.98),
                          (ix - r * 0.6, iy + r * 0.8)], EYE["iris_hi"]),
                 v.shape(circ(ix, iy, r * 0.48), EYE["pupil"])]
        # shadow of the upper lid on the eyeball: one flat band, darker where it crosses the iris
        band = [(q[0], q[1] - 6) for q in upper] + [(q[0], q[1] + o["eh"] * 0.3) for q in reversed(upper)]
        inner.append(v.shape(band, EYE["white_sh"]))
        icl = v.clip(smooth(v.m(circ(ix, iy, r))))
        inner.append(f'<g clip-path="url(#{icl})">{v.shape(band, EYE["iris_sh"], op=0.7)}</g>')
        inner.append(v.shape(circ(ix - r * 0.36, iy - r * 0.34, r * 0.19, 8), "#ffffff"))
        out.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
        # upper lid: thicker toward the outer corner, small wing
        lt = o["lid"]
        top = [(q[0], q[1] - (0.4 + lt * (i / (len(upper) - 1)) ** 1.3)) for i, q in enumerate(upper)]
        wing = (s * (o["ex"] + o["ew"] + o["wing"]), o["ey"] - o["tilt"] - o["wing"] * 0.55, 1)
        lid = [(upper[0][0], upper[0][1] + 0.3, 1)] + upper[1:-1] + [(upper[-1][0], upper[-1][1] + 0.6), wing] + list(reversed(top[1:-1]))
        out.append(v.shape(lid, EYE["lid"]))
        TS = sample(top, per=12)
        for k in range(o["lashes"]):
            bx, by = TS[int(len(TS) * (0.8 - 0.13 * k))]
            ln = o.get("lash_len", 5.0) * (1 - 0.15 * k)
            out.append(v.shape(ribbon([(bx - s * 1.2, by + 1.2), (bx + s * ln * 0.45, by - ln * 0.55), (bx + s * ln, by - ln * 0.7)],
                                      [2.2, 1.2, 0]), EYE["lid"]))
        # crease and lower lid
        cr = [(q[0] + s * 1.5, q[1] - o["crease"] - 0.6 * i) for i, q in enumerate(upper[1:4])]
        out.append(v.line(cr, EYE["crease"], 1.3))
        out.append(v.line([lower[0][:2], lower[1], (lower[2][0] + s * 2, lower[2][1] - 0.4)], EYE["lower"], 1.1, op=0.85))
    return piece(f"{v.p}-eyes", "Eyes", "".join(out))


def brows(v, o):
    out = []
    for s in (-1, 1):
        ex, by, ew = s * o["ex"], o["ey"] + o["brow_y"], o["ew"]
        c = [(ex - s * ew * 0.95, by + 2), (ex - s * ew * 0.35, by - o["brow_arch"] * 0.75),
             (ex + s * ew * o["brow_peak"], by - o["brow_arch"]), (ex + s * ew * 1.25, by + o["brow_drop"])]
        out.append(v.shape(ribbon(c, [o["brow_t"] * 1.05, o["brow_t"], o["brow_t"] * 0.72, 0.6], round_end=True), BROW))
    return piece(f"{v.p}-brows", "Eyebrows", "".join(out))


def nose(v, o):
    ty, nw, ey = o["nose_y"], o["nose_w"], o["ey"]
    L = o["nose_len"]
    pr = lambda y: max(0, (y - ey) / (ty - ey)) ** 1.4 * o["nose_p"]
    pts = lambda P: [(x, y) + ((1,) if c else ()) for x, y, c in P]
    out = []
    # shadow plane on the right side of the bridge down to the tip
    plane = [(2, ey + 14, 0), (4.5, ey + L * 0.5, 0), (nw * 0.75, ty - 5, 0), (nw * 0.85, ty, 0),
             (nw * 0.25, ty + 3.2, 0), (2.5, ty - 2, 0), (2.2, ey + L * 0.6, 0), (1, ey + 17, 0)]
    out.append("".join(v.shape([(x, y)], "none") for x, y, _ in []))
    out.append(v_shape_p(v, pts(plane), SKIN["shadow"], pr))
    # underside of the tip
    under = [(-nw * 0.7, ty + 1.5), (-nw * 0.2, ty + 4.6), (nw * 0.55, ty + 4.2), (nw * 0.9, ty + 1.2),
             (nw * 0.3, ty + 2.8), (-nw * 0.3, ty + 3)]
    out.append(v_shape_p(v, under, SKIN["shadow"], lambda y: o["nose_p"] * 0.85))
    # nostril wings
    for s in (-1, 1):
        wing = [(s * nw * 0.95, ty - 4), (s * nw * 1.12, ty), (s * nw * 0.85, ty + 2.6), (s * nw * 0.45, ty + 3)]
        out.append(v_line_p(v, wing, SKIN["line"], 1.4, lambda y: o["nose_p"] * 0.6, op=0.85))
    if o.get("nose_bridge_line"):
        out.append(v_line_p(v, [(-1.5, ey + L * 0.35), (-1.8, ey + L * 0.62), (-1, ty - 6)], SKIN["line"], 1.1, pr, op=0.5))
    return piece(f"{v.p}-nose", "Nose", "".join(out))


def v_shape_p(v, pts, fill, pfun, op=1.0):
    M = [(v.fx(q[0], q[1], pfun(q[1])), q[1]) + tuple(q[2:]) for q in pts]
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{smooth(M)}" fill="{fill}"{o}/>'


def v_line_p(v, pts, color, wdt, pfun, op=1.0):
    M = [(v.fx(q[0], q[1], pfun(q[1])), q[1]) for q in pts]
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<path d="{smooth(M, False)}" fill="none" stroke="{color}" stroke-width="{wdt}" '
            f'stroke-linecap="round"{o}/>')


def mouth(v, o):
    my, mw, op, lt = o["mouth_y"], o["mouth_w"], o["mouth_open"], o["lip_t"]
    up = o["corner_up"]
    P = o["nose_p"] * 0.45
    cl, cr = (-mw, my - up, 1), (mw, my - up, 1)
    top_edge = [cl, (-mw * 0.55, my + 0.6), (0, my + 1.2), (mw * 0.55, my + 0.6), cr]
    bot_edge = [cr, (mw * 0.62, my + op * 0.78), (mw * 0.1, my + op * 1.08), (-mw * 0.45, my + op * 0.95),
                (-mw * 0.8, my + op * 0.5)]
    opening = top_edge + bot_edge[1:]
    cid = v.clip(smooth(v.m(opening, p=P)))
    out = []
    # lower lip (drawn first, the opening overlaps its top)
    lower = [(-mw * 0.72, my + op * 0.6), (-mw * 0.35, my + op * 1.05), (mw * 0.35, my + op * 1.08), (mw * 0.72, my + op * 0.62),
             (mw * 0.4, my + op + lt + 1.2), (0, my + op + lt + 2.4), (-mw * 0.4, my + op + lt + 1.2)]
    out.append(v.shape(lower, LIP["lower"], p=P))
    out.append(v.shape(opening, LIP["inside"], p=P))
    teeth = [(-mw * 1.1, my - 4), (mw * 1.1, my - 4), (mw * 1.1, my + 1), (mw * 0.5, my + op * 0.36 + 1),
             (-mw * 0.5, my + op * 0.36 + 1), (-mw * 1.1, my + 1)]
    tongue = [(-mw * 0.62, my + op * 1.3), (-mw * 0.5, my + op * 0.66), (-mw * 0.12, my + op * 0.55), (0, my + op * 0.64),
              (mw * 0.14, my + op * 0.54), (mw * 0.52, my + op * 0.66), (mw * 0.64, my + op * 1.3)]
    tsh = [(-mw * 0.62, my + op * 1.3), (-mw * 0.5, my + op * 0.66), (-mw * 0.12, my + op * 0.55), (0, my + op * 0.64),
           (-mw * 0.05, my + op * 0.82), (-mw * 0.4, my + op * 0.86)]
    out.append(f'<g clip-path="url(#{cid})">{v.shape(tongue, LIP["tongue"], p=P)}{v.shape(tsh, LIP["tongue_sh"], p=P)}'
               f'{v.shape(teeth, LIP["teeth"], p=P)}'
               f'{v.shape([(-mw*1.1, my + op*0.36 - 0.6), (mw*1.1, my + op*0.36 - 0.6), (mw*0.5, my + op*0.36 + 1), (-mw*0.5, my + op*0.36 + 1)], LIP["teeth_sh"], p=P)}</g>')
    # upper lip with a soft cupid's bow
    ul = [cl, (-mw * 0.62, my - up * 0.4 - lt * 0.75), (-mw * 0.22, my - lt * 1.05), (-2.2, my - lt * 1.15), (0, my - lt * 0.8),
          (2.2, my - lt * 1.15), (mw * 0.22, my - lt * 1.05), (mw * 0.62, my - up * 0.4 - lt * 0.75), cr,
          (mw * 0.55, my + 0.6), (0, my + 1.2), (-mw * 0.55, my + 0.6)]
    out.append(v.shape(ul, LIP["upper"], p=P))
    # under-lip shadow and corner creases
    sh = [(-mw * 0.42, my + op + lt + 3.4), (0, my + op + lt + 4.6), (mw * 0.42, my + op + lt + 3.4),
          (mw * 0.2, my + op + lt + 7.2), (-mw * 0.25, my + op + lt + 7.4)]
    out.append(v.shape(sh, SKIN["shadow"], p=P * 0.6))
    for s in (-1, 1):
        out.append(v.line([(s * (mw + 0.2), my - up - 2.2), (s * (mw + 1.8), my - up - 0.2), (s * (mw + 1.4), my - up + 1.6)],
                          SKIN["line"], 1.2, p=P, op=0.6))
    return piece(f"{v.p}-mouth", "Mouth", "".join(out))


def cheeks(v, o):
    out = []
    for s in (-1, 1):
        cx, cy = s * o["blush_x"], o["blush_y"]
        lens = lambda k: [(cx - s * 15 * k, cy + 4 * k), (cx - s * 4 * k, cy - 4.5 * k), (cx + s * 11 * k, cy - 7 * k),
                          (cx + s * 16 * k, cy - 3 * k), (cx + s * 6 * k, cy + 5 * k), (cx - s * 8 * k, cy + 7.5 * k)]
        out.append(v.shape(lens(1.0), BLUSH, op=0.2))
        out.append(v.shape(lens(0.62), BLUSH, op=0.2))
    return piece(f"{v.p}-cheeks", "Cheeks", "".join(out))


def face_shading(v, o, face_d, cap_pts):
    h = v.h
    w = h.w
    cy = o["chin_y"]
    # cel shadow on the right side: temple, outer eye socket, under the cheekbone, jaw, under the chin
    inner = [(w(-70) - 18, -70), (w(-30) - 16, -30), (w(-4) - 12, -4), (w(14) - 6, 14), (w(30) - 5, 30),
             (w(50) - 13, 50), (w(72) - 14, 72), (w(94) - 10, 94), (o["chin_w"] * 0.6, cy - 5),
             (-o["chin_w"] * 0.4, cy - 3.2), (-o["chin_w"] * 1.1, cy - 9)]
    shade = inner + [(-o["chin_w"] * 1.4, cy + 20, 1), (220, cy + 30, 1), (220, -80, 1)]
    cid = v.clip(face_d)
    body = [v.shape(shade, SKIN["shadow"])]
    # cast shadow of the hair along the hairline (hair shape moved down-right, same projection)
    body.append(f'<path d="{smooth([(q[0] + 3, q[1] + 7) + tuple(q[2:]) for q in v.m(cap_pts, "hair")])}" fill="{SKIN["shadow"]}"/>')
    # highlights: forehead and left cheekbone (flat, lighter base)
    body.append(v.shape(ribbon([(-5, o["mouth_y"] + o["mouth_open"] + o["lip_t"] + 12), (2, o["mouth_y"] + o["mouth_open"] + o["lip_t"] + 13),
                                (8, o["mouth_y"] + o["mouth_open"] + o["lip_t"] + 12)], [1, 3, 1], round_end=True), SKIN["hi"], p=8))
    return piece(f"{v.p}-face-shading", "Face cel shading", f'<g clip-path="url(#{cid})">{"".join(body)}</g>')


# ---------------------------------------------------------------- hair
def ends(xr, yr, xl, yl, n, depth, seed, curl=0.0, ragged=1.0):
    """Bottom edge of long hair: rounded clumps of uneven length, tips curving slightly."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n + 1):
        u = i / n
        x = xr + (xl - xr) * u
        yb = yr + (yl - yr) * u
        if 0 < i < n:
            pts.append((x - (xl - xr) / n * 0.5, yb - depth * (0.6 + 0.4 * rnd.random()), 1))
        tip = yb + depth * ragged * (0.15 + 0.85 * rnd.random())
        cx = x + curl * (1 if x > 0 else -1) * (0.4 + 0.6 * rnd.random())
        pts.append((cx, tip))
    return pts


def wave(pts, amp, period, phase=0.0, y0=0):
    return [(q[0] + (amp * math.sin((q[1] - y0) / period * 2 * math.pi + phase) * min(1, max(0, (q[1] - y0) / 60))
                     if q[1] > y0 else 0), q[1]) + tuple(q[2:]) for q in pts]


def bow(v, o):
    ax, ay, rot, sc = o["bow"]
    X = v.hx(ax, ay)
    k = sc * (1 if not v.yaw else (0.82 if ax < 0 else 0.92))
    pts = lambda P: smooth(P)
    loopL = [(-3, -1, 1), (-14, -12), (-30, -16), (-40, -8), (-38, 6), (-24, 10), (-4, 5, 1)]
    loopR = [(3, -1, 1), (16, -14), (32, -15), (40, -5), (36, 8), (22, 10), (4, 5, 1)]
    foldL = [(-4, 4, 1), (-16, 2), (-30, 4), (-37, 2), (-30, 10), (-18, 10)]
    foldR = [(4, 4, 1), (16, 1), (30, 3), (38, -1), (34, 8), (20, 10)]
    hiL = ribbon([(-34, -9), (-26, -13), (-15, -11)], [1, 3.5, 1], round_end=True)
    hiR = ribbon([(16, -12), (26, -13), (34, -8)], [1, 3.2, 1], round_end=True)
    tails = [[(-4, 4, 1), (-12, 18), (-20, 32), (-15, 36, 1), (-11, 33, 1), (-6, 36, 1), (-3, 18), (2, 6, 1)],
             [(4, 4, 1), (9, 17), (17, 30), (13, 35, 1), (9, 31, 1), (4, 34, 1), (3, 18), (-1, 6, 1)]]
    g = "".join(f'<path d="{pts(t)}" fill="{BOW["shadow"]}"/>' for t in tails)
    g += f'<path d="{pts(tails[0][:3] + [(-11, 33, 1), (-7, 20)])}" fill="{BOW["base"]}"/>'
    for L, F, H in ((loopL, foldL, hiL), (loopR, foldR, hiR)):
        g += f'<path d="{pts(L)}" fill="{BOW["base"]}"/><path d="{pts(F)}" fill="{BOW["shadow"]}"/><path d="{pts(H)}" fill="{BOW["hi"]}"/>'
    g += f'<path d="{pts([(-6, -5), (6, -6), (7, 6), (-5, 7)])}" fill="{BOW["knot"]}"/>'
    g += f'<path d="{pts(ribbon([(-4, -3), (0, -4.5), (4, -4)], [0.6, 2, 0.6], round_end=True))}" fill="{BOW["hi"]}"/>'
    return piece(f"{v.p}-bow", "Hair bow", f'<g transform="translate({fmt(X)} {fmt(ay)}) rotate({rot}) scale({k} {sc})">{g}</g>')


def hair_layers(v, o):
    """Returns (back, locks_back, front) svg strings and the cap points (for the cast shadow)."""
    H = o["hair"]
    back = H["back"]
    out_back = [v.shape(back, HAIR["base"], "hair")]
    cidb = v.clip(smooth(v.m(back, "hair")))
    bb = [v.shape(H["inner"], HAIR["deep"], "neck")]
    for c, wds in H["back_strands"]:
        bb.append(v.shape(ribbon(c, wds), HAIR["shadow"], "hair"))
    bb.append(v.shape(H["back_shade"], HAIR["shadow"], "hair"))
    out_back.append(f'<g clip-path="url(#{cidb})">{"".join(bb)}</g>')

    def lock(L):
        c, wds = L["c"], L["w"]
        P = ribbon(c, wds, per=5)
        d = smooth(v.m(P, "lock"))
        cid = v.clip(d)
        sh_c = [(q[0] + L.get("sh_dx", 4), q[1]) for q in c]
        inner = v.shape(ribbon(sh_c, [x * 0.55 for x in wds], per=5), HAIR["shadow"], "lock")
        hi = ""
        if L.get("hi"):
            hc = [(q[0] - wds[i] * 0.18, q[1]) for i, q in enumerate(c[:3])]
            hi = v.shape(ribbon(hc, [0, 2.6, 0.5]), HAIR["hi"], "lock")
        return f'<path d="{d}" fill="{HAIR["base"]}"/><g clip-path="url(#{cid})">{inner}{hi}</g>'

    far_side = 1 if v.yaw > 0 else -1
    lb, lf = [], []
    for L in H["locks"]:
        side = 1 if L["c"][0][0] > 0 else -1
        (lb if v.yaw and side == far_side and L.get("behind_in_34", True) else lf).append(lock(L))

    cap = H["cap"]
    capd = smooth(v.m(cap, "hair"))
    cidc = v.clip(capd)
    cc = [v.shape(H["cap_shade"], HAIR["shadow"], "hair")]
    for c, wds in H["cap_strands"]:
        cc.append(v.shape(ribbon(c, wds), HAIR["shadow"], "hair"))
    for c, wds in H["cap_hi"]:
        cc.append(v.shape(ribbon(c, wds, round_end=True), HAIR["hi"], "hair"))
    front = [f'<path d="{capd}" fill="{HAIR["base"]}"/><g clip-path="url(#{cidc})">{"".join(cc)}</g>']
    for c, wds in H.get("wisps", []):
        front.append(v.shape(ribbon(c, wds), HAIR["base"], "lock" if min(q[1] for q in c) > -40 else "hair"))
    front += lf
    return "".join(out_back), "".join(lb), "".join(front), cap


def neck_and_sweater(v, o, face_d):
    nw = o["neck_w"]
    neck = [(-nw, 40), (nw, 40), (nw + 1, 150), (nw + 4, 196, 1), (-nw - 4, 196, 1), (-nw - 1, 150)]
    nd = smooth(v.m(neck, "neck"))
    cid = v.clip(nd)
    # jaw casts a shadow on the neck: the face outline shifted down
    jaw = f'<path d="{face_d}" fill="{SKIN["shadow"]}" transform="translate({fmt(2 + 4 * v.s)} 11)" opacity="0.85"/>'
    side = v.shape([(nw * 0.45, 40), (nw + 2, 40), (nw + 3, 200), (nw * 0.55, 200)], SKIN["shadow"], "neck")
    neck_svg = f'<path d="{nd}" fill="{SKIN["base"]}"/><g clip-path="url(#{cid})">{side}{jaw}</g>'
    body = [(-160, 245, 1), (-158, 222), (-130, 200), (-70, 186), (0, 183), (70, 186), (130, 200), (158, 222), (160, 245, 1)]
    bd = smooth(body)
    cidb = v.clip(bd)
    bsh = smooth([(150, 245, 1), (60, 245), (92, 214), (128, 202), (160, 220)])
    col = [(-nw - 10, 162), (nw + 10, 162), (nw + 13, 200, 1), (0, 204), (-nw - 13, 200, 1)]
    cold = smooth(v.m(col, "neck"))
    cidc = v.clip(cold)
    ribs = "".join(f'<path d="M {fmt(v.m([(x, 160)], "neck")[0][0])},158 L {fmt(v.m([(x, 160)], "neck")[0][0])},206" stroke="{SWEATER["line"]}" stroke-width="1.2"/>'
                   for x in range(-int(nw) - 12, int(nw) + 14, 5))
    colsh = v.shape([(nw * 0.3, 160), (nw + 14, 160), (nw + 14, 206), (nw * 0.4, 206)], SWEATER["shadow"], "neck")
    sweater = (f'<path d="{bd}" fill="{SWEATER["base"]}"/><g clip-path="url(#{cidb})"><path d="{bsh}" fill="{SWEATER["shadow"]}"/></g>'
               f'<path d="{cold}" fill="{SWEATER["base"]}"/><g clip-path="url(#{cidc})">{colsh}{ribs}</g>')
    return piece(f"{v.p}-neck", "Neck", neck_svg), piece(f"{v.p}-sweater", "Sweater (placeholder)", sweater)


def draw(o, yaw, prefix):
    head = Head(o)
    head.set_hair(o["hair"]["back"], o["hair"]["shell"])
    v = View(head, yaw, prefix)
    face_d = v.face_outline()
    back, locks_back, front, cap = hair_layers(v, o)
    neck, sweater = neck_and_sweater(v, o, face_d)
    face = piece(f"{prefix}-face", "Face", f'<path d="{face_d}" fill="{SKIN["base"]}"/>')
    parts = [piece(f"{prefix}-hair-back", "Back hair", back), neck, sweater, locks_back, face,
             face_shading(v, o, face_d, cap), cheeks(v, o), eyes(v, o), nose(v, o), mouth(v, o),
             piece(f"{prefix}-hair-front", "Front hair and face-framing locks", front), brows(v, o), bow(v, o)]
    return f"<defs>{''.join(v.defs)}</defs>" + "".join(parts)


VIEWBOX = "-165 -175 330 420"
