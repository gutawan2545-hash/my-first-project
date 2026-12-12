"""Ruoxi — Option A revised: advanced stylised vector illustration.

Native SVG only: Bezier paths, gradients, clip paths and soft blur filters.
The head is designed in its own space (sphere radius R = 100, centre 0,0, light from the
upper left) and placed on Option A's body. The 3/4 view is not a second drawing: every
face/hair path is projected around a vertical axis on the head sphere (warp()).
"""
import math, re
from ruoxi_vector import capsule, capsule_outline, rtrap, f

R = 100
HEAD_C = (150, 152)    # Option A head centre in the 300x600 body box
HEAD_S = 0.62          # head units -> body units (A's head radius 62)

INK = "#2a181d"
SKIN = dict(hi="#fde7d8", mid="#f8d3bf", lo="#edbaa2", sh="#e3a58c", deep="#d08d76")
HAIR = dict(hi="#8a6b78", mid="#3b2a32", lo="#241820", deep="#150d11", streak="#a3828f")
CHERRY = dict(hi="#d2496a", mid="#9b1d3c", lo="#74132b", deep="#560c1f")
CREAM = dict(hi="#fdf6ec", mid="#f3e6d6", lo="#e3cfba", sh="#d4bca5")
SKIRT = dict(hi="#a8344f", mid="#8a2440", lo="#6c1a31", deep="#521226")
IRIS = ("#b58257", "#7d4a30", "#4a2618", "#2b140d")


# ------------------------------------------------------------------ helpers

def bell(cx, cy, rx, ry):
    """Ellipse as four cubics (so it can be warped for the 3/4 view)."""
    k = 0.5523
    return (f"M {f(cx-rx)},{f(cy)} C {f(cx-rx)},{f(cy-ry*k)} {f(cx-rx*k)},{f(cy-ry)} {f(cx)},{f(cy-ry)} "
            f"C {f(cx+rx*k)},{f(cy-ry)} {f(cx+rx)},{f(cy-ry*k)} {f(cx+rx)},{f(cy)} "
            f"C {f(cx+rx)},{f(cy+ry*k)} {f(cx+rx*k)},{f(cy+ry)} {f(cx)},{f(cy+ry)} "
            f"C {f(cx-rx*k)},{f(cy+ry)} {f(cx-rx)},{f(cy+ry*k)} {f(cx-rx)},{f(cy)} Z")


def face_outline():
    k = (0.56, 0.66, 0.5)
    top, bot, rx = 100, 98, 100
    return (f"M 0,{-top} C {rx*k[0]},{-top} {rx},{-top*k[0]} {rx},0 "
            f"C {rx},{bot*k[1]} {rx*k[2]},{bot} 0,{bot} C {-rx*k[2]},{bot} {-rx},{bot*k[1]} {-rx},0 "
            f"C {-rx},{-top*k[0]} {-rx*k[0]},{-top} 0,{-top} Z")


PAIR = re.compile(r"(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)")


def warp_pt(x, y, yaw, Rr=R, Ry=140):
    r = Rr * math.sqrt(max(0.03, 1 - (y / Ry) ** 2))
    t = max(-1.0, min(1.0, x / r))
    th = max(-math.pi / 2, min(math.pi / 2, math.asin(t) + yaw))
    return r * math.sin(th), y


def warp(d, yaw, Rr=R, Ry=140):
    if not yaw:
        return d
    return PAIR.sub(lambda m: "%.1f,%.1f" % warp_pt(float(m.group(1)), float(m.group(2)), yaw, Rr, Ry), d)


def taper(pts, w0, w1, closed_tip=True):
    """Brush stroke along a cubic (4 points), width w0 at start to w1 at end."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    def norm(ax, ay, bx, by):
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy) or 1
        return -dy / L, dx / L
    n0 = norm(x0, y0, x1, y1); n3 = norm(x2, y2, x3, y3)
    nm = norm(x0, y0, x3, y3)
    wm = (w0 + w1) / 2
    a = [(x0 + n0[0]*w0/2, y0 + n0[1]*w0/2), (x1 + nm[0]*wm/2, y1 + nm[1]*wm/2), (x2 + nm[0]*wm/2, y2 + nm[1]*wm/2), (x3 + n3[0]*w1/2, y3 + n3[1]*w1/2)]
    b = [(x3 - n3[0]*w1/2, y3 - n3[1]*w1/2), (x2 - nm[0]*wm/2, y2 - nm[1]*wm/2), (x1 - nm[0]*wm/2, y1 - nm[1]*wm/2), (x0 - n0[0]*w0/2, y0 - n0[1]*w0/2)]
    P = lambda p: f"{f(p[0])},{f(p[1])}"
    return f"M {P(a[0])} C {P(a[1])} {P(a[2])} {P(a[3])} L {P(b[0])} C {P(b[1])} {P(b[2])} {P(b[3])} Z"


class Ctx:
    """Collects <defs> (gradients, clips, filters) with ids unique to one drawing."""

    def __init__(self, prefix):
        self.p, self.defs, self.n, self.blurs = prefix, [], 0, {}

    def _id(self, k):
        self.n += 1
        return f"{self.p}{k}{self.n}"

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1):
        i = self._id("l")
        st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>')
        return f"url(#{i})"

    def rad(self, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None):
        i = self._id("r")
        st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
        fxy = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{fxy}>{st}</radialGradient>')
        return f"url(#{i})"

    def clip(self, d, tr=""):
        i = self._id("c")
        t = f' transform="{tr}"' if tr else ""
        self.defs.append(f'<clipPath id="{i}"><path d="{d}"{t}/></clipPath>')
        return f"url(#{i})"

    def blur(self, sd):
        if sd not in self.blurs:
            i = self._id("b")
            self.defs.append(f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
            self.blurs[sd] = f"url(#{i})"
        return self.blurs[sd]

    def path(self, d, fill, op=1, blur=None, extra=""):
        b = f' filter="{self.blur(blur)}"' if blur else ""
        o = f' opacity="{op}"' if op != 1 else ""
        return f'<path d="{d}" fill="{fill}"{o}{b}{extra}/>'

    def stroke(self, d, color, w, op=1, cap="round"):
        o = f' opacity="{op}"' if op != 1 else ""
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"{o}/>'


def piece(pid, label, body, cls="piece"):
    return f'<g class="{cls}" id="{pid}" data-name="{label}">{body}</g>'


# ------------------------------------------------------------------ face layers (head units)

def skin_layers(c, yaw):
    F = warp(face_outline(), yaw)
    W = lambda d: warp(d, yaw)
    clip = c.clip(F)
    base = c.path(F, c.rad([(0, SKIN["hi"], 1), (0.55, SKIN["mid"], 1), (1, SKIN["lo"], 1)], cx=0.38, cy=0.34, r=0.78))
    sh = []
    # form shadow on the side away from the light (face minus itself shifted toward the light)
    big = "M -400,-400 L 400,-400 L 400,400 L -400,400 Z "
    shifted = PAIR.sub(lambda m: f"{float(m.group(1))-16:.1f},{float(m.group(2))-9:.1f}", F)
    sh.append(f'<path d="{big}{shifted}" fill="{SKIN["sh"]}" fill-rule="evenodd" opacity="0.55" filter="{c.blur(5)}"/>')
    sh.append(c.path(W(bell(-84, -28, 20, 34)), SKIN["sh"], 0.32, 7))                 # temple
    sh.append(c.path(W(bell(84, -28, 20, 34)), SKIN["sh"], 0.45, 7))
    for s in (-1, 1):
        sh.append(c.path(W(bell(s*38, -4, 30, 22)), SKIN["lo"], 0.45, 6))           # eye socket
    sh.append(c.path(W(bell(0, 92, 46, 12)), SKIN["sh"], 0.5, 5))                   # under chin plane
    sh.append(c.path(W(bell(4, 78, 13, 4)), SKIN["sh"], 0.45, 2.5))                  # under the lower lip
    hl = [c.path(W(bell(-28, -56, 34, 18)), "#fff4ec", 0.6, 7),                         # forehead
          c.path(W(bell(-58, 30, 12, 7)), "#fff4ec", 0.5, 3)]                           # cheek top
    return F, clip, base, "".join(sh), "".join(hl)


def bang_edge():
    """Lower edge of the fringe: rounded strands of different lengths, sweeping right."""
    tips = [(-83, -16), (-56, -46), (-30, -44), (-3, -32), (24, -44), (51, -47), (80, -14)]
    notch = [(-70, -60), (-43, -66), (-16, -64), (11, -66), (38, -66), (66, -60)]
    seq = []
    for i in range(len(tips) - 1, -1, -1):        # right -> left
        tx, ty = tips[i]
        seq.append(("tip", tx, ty))
        if i > 0:
            nx, ny = notch[i - 1]
            seq.append(("notch", nx, ny))
    d = ""
    px, py = 90, -10
    for kind, x, y in seq:
        if kind == "tip":    # strand swells down and ends in a soft rounded tip
            d += (f" C {f(px+2)},{f(py+14)} {f(x+10)},{f(y-6)} {f(x+3)},{f(y)}"
                   f" C {f(x+1)},{f(y+2)} {f(x-3)},{f(y+1)} {f(x-6)},{f(y-2)}")
            px, py = x - 6, y - 2
        else:                # tucks up into the gap between strands
            d += f" C {f(px-3)},{f(py-8)} {f(x+2)},{f(y+14)} {f(x)},{f(y)}"
            px, py = x, y
    d += f" C {f(px-6)},{f(py+8)} -90,-16 -92,-8"
    return d, tips, notch


def hair_front(c, yaw):
    W = lambda d: warp(d, yaw, 109, 150)
    edge, tips, notch = bang_edge()
    d = (f"M -108,14 C -114,-62 -70,-118 0,-118 C 70,-118 114,-62 108,14 "
         f"C 104,6 98,-2 90,-10{edge} C -96,-2 -100,6 -108,14 Z")
    D = W(d)
    clip = c.clip(D)
    fill = c.lin([(0, "#4a3540", 1), (0.45, HAIR["mid"], 1), (1, HAIR["lo"], 1)], 0.2, 0, 0.8, 1)
    out = [c.path(D, fill)]
    inner = []
    # depth between the strands: dark wedges reaching up from each notch
    for (nx, ny) in notch:
        inner.append(c.path(W(taper([(nx, ny+2), (nx-2, ny-12), (nx-8, ny-30), (nx-18, ny-52)], 7, 0.5)), HAIR["deep"], 0.7, 1.5))
    # strand lines following the skull, fanning from the crown
    for i, (tx, ty) in enumerate(tips):
        sx = tx * 0.25 - 6
        inner.append(c.path(W(taper([(sx, -112), (tx*0.55, -96), (tx*0.9 + 4, -60), (tx + 1, ty - 8)], 0.4, 1.8)), HAIR["deep"], 0.4, 1.0))
    # side shadow (away from the light) and rim
    inner.append(c.path(W(bell(96, -20, 30, 70)), HAIR["deep"], 0.5, 8))
    # glossy band following the curve of the skull (soft crescent + a few lit strand edges)
    gl = "M -86,-58 C -66,-96 -24,-108 18,-104 C 50,-100 72,-86 84,-66 C 66,-80 40,-90 14,-91 C -22,-92 -58,-82 -86,-58 Z"
    inner.append(c.path(W(gl), c.lin([(0, HAIR["streak"], 0.9), (0.6, HAIR["hi"], 0.55), (1, HAIR["hi"], 0)], 0, 0, 1, 0), 0.9, 2.2))
    for x0 in (-58, -30, -4, 24):
        inner.append(c.path(W(taper([(x0 - 6, -99), (x0, -98), (x0 + 6, -95), (x0 + 11, -90)], 2.4, 0.3)), "#d8b9c5", 0.7, 0.5))
    out.append(f'<g clip-path="{clip}">{"".join(inner)}</g>')
    out.append(c.stroke(D, HAIR["deep"], 1.2, 0.9))
    return piece(f"{c.p}-hair-front", "Front hair", "".join(out)), D


def side_locks(c, yaw, which="both"):
    out = []
    for s in (-1, 1):
        far = yaw and s * yaw > 0
        if which == "front" and far or which == "back" and not far:
            continue
        dx = warp_pt(s * 100, 0, yaw)[0] - s * 100   # follow the cheek edge, not the sphere surface
        if far:
            dx += s * 22 * math.sin(abs(yaw))            # the far lock slips behind the far cheek
        W = lambda d, dx=dx: PAIR.sub(lambda m: f"{float(m.group(1))+dx:.1f},{m.group(2)}", d)
        d = (f"M {s*92},-28 C {s*106},10 {s*108},80 {s*102},140 C {s*100},166 {s*96},186 {s*88},200 "
             f"C {s*86},176 {s*84},150 {s*82},120 C {s*80},70 {s*78},20 {s*76},-12 Z")
        D = W(d)
        g = c.lin([(0, HAIR["mid"], 1), (1, HAIR["lo"], 1)], 0 if s < 0 else 1, 0, 1 if s < 0 else 0, 0)
        cl = c.clip(D)
        body = (c.path(D, g) + f'<g clip-path="{cl}">'
                + c.path(W(taper([(s*86, -10), (s*92, 40), (s*94, 100), (s*92, 170)], 1.4, 0.4)), HAIR["hi"], 0.5, 0.5)
                + c.path(W(bell(s*104, 60, 8, 90)), HAIR["deep"], 0.6, 4) + "</g>"
                + c.stroke(D, HAIR["deep"], 1.1, 0.9))
        out.append(piece(f"{c.p}-lock-{'L' if s < 0 else 'R'}", f"Side lock {'L' if s < 0 else 'R'}", body))
    return "".join(out)


def hair_back(c, yaw):
    W = lambda d: warp(d, yaw, 122, 700)
    d = ("M 0,-120 C 78,-120 122,-72 122,0 C 122,60 126,140 134,210 C 138,246 142,270 150,292 "
         "C 134,284 126,276 118,266 C 116,282 110,294 100,300 C 94,286 88,276 82,268 C 78,284 72,292 62,298 "
         "C 58,282 54,270 48,260 L -48,260 C -54,270 -58,282 -62,298 C -72,292 -78,284 -82,268 "
         "C -88,276 -94,286 -100,300 C -110,294 -116,282 -118,266 C -126,276 -134,284 -150,292 "
         "C -142,270 -138,246 -134,210 C -126,140 -122,60 -122,0 C -122,-72 -78,-120 0,-120 Z")
    D = W(d)
    cl = c.clip(D)
    fill = c.lin([(0, "#3a2930", 1), (0.5, HAIR["lo"], 1), (1, "#1c1217", 1)], 0, 0, 1, 0.2)
    inner = [c.path(W(bell(0, 150, 80, 150)), HAIR["deep"], 0.7, 14)]   # occlusion behind the body
    for s in (-1, 1):
        for k, x in enumerate((96, 112, 126)):
            inner.append(c.path(W(taper([(s*x*0.85, 10), (s*x, 90), (s*(x+6), 180), (s*(x+14), 270 - k*8)], 2.2, 0.4)),
                                HAIR["deep"], 0.7, 0.8))
        inner.append(c.path(W(taper([(s*108, 20), (s*114, 90), (s*120, 160), (s*128, 220)], 4, 0.5)), HAIR["streak"], 0.35, 1.5))
    body = c.path(D, fill) + f'<g clip-path="{cl}">{"".join(inner)}</g>' + c.stroke(D, HAIR["deep"], 1.2, 0.9)
    return piece(f"{c.p}-hair-back", "Back hair", body)


EYE = dict(ex=38, ey=8)


def eye_paths(s, lift=0.0):
    """Right eye has s=+1 (outer corner to the viewer's right). lift>0 raises the lower lid (smile)."""
    ex, ey = EYE["ex"] * s, EYE["ey"]
    lv = lambda v: v if v <= 4 else 4 + (v - 4) * (1 - lift) - lift * 3 * (1 - abs(v - 14) / 14)
    P = lambda u, v: f"{f(ex + s*u)},{f(ey + lv(v))}"
    sclera = (f"M {P(-22,4)} C {P(-21,-17)} {P(-5,-26)} {P(6,-26)} C {P(17,-25)} {P(25,-14)} {P(25,-2)} "
              f"C {P(25,14)} {P(13,24)} {P(1,24)} C {P(-12,24)} {P(-22,16)} {P(-22,4)} Z")
    lash = (f"M {P(-24,6)} C {P(-23,-19)} {P(-5,-30)} {P(6,-30)} C {P(18,-29)} {P(27,-17)} {P(28,-4)} "
            f"C {P(31,-8)} {P(34,-12)} {P(37,-17)} C {P(36,-9)} {P(31,0)} {P(25,3)} "
            f"C {P(24,-12)} {P(16,-22)} {P(6,-23)} C {P(-5,-23)} {P(-19,-15)} {P(-21,5)} Z")
    flicks = [taper([(ex+s*17, ey-24), (ex+s*20, ey-27), (ex+s*23, ey-30), (ex+s*25, ey-33)], 2.2, 0.2),
              taper([(ex+s*23, ey-18), (ex+s*27, ey-20), (ex+s*30, ey-22), (ex+s*33, ey-24)], 2.0, 0.2)]
    crease = f"M {P(-14,-31)} C {P(-4,-38)} {P(12,-37)} {P(24,-27)}"
    lower = f"M {P(4,24)} C {P(13,23)} {P(20,17)} {P(23,9)}"
    brow = (f"M {P(-22,-34)} C {P(-14,-46)} {P(6,-52)} {P(28,-43)} C {P(10,-46)} {P(-8,-43)} {P(-19,-29)} Z")
    return sclera, lash, flicks, crease, lower, brow


def eyes_layer(c, yaw, expr, look=(1, 2)):
    W = lambda d: warp(d, yaw)
    out = []
    for s in (-1, 1):
        sclera, lash, flicks, crease, lower, _ = eye_paths(s, 0.55 if expr == "happy" else 0.0)
        S = W(sclera)
        cl = c.clip(S)
        ex, ey = EYE["ex"] * s, EYE["ey"]
        ix, iy = ex + look[0], ey + look[1]
        ir = 15.5 if expr != "surprised" else 12
        g = [c.path(S, c.lin([(0, "#e4d2d9", 1), (0.38, "#faf5f5", 1), (1, "#ffffff", 1)]))]
        inner = [c.path(W(bell(ix, iy, ir, ir)), c.rad([(0, IRIS[0], 1), (0.45, IRIS[1], 1), (0.85, IRIS[2], 1), (1, IRIS[3], 1)], cy=0.62, fy=0.72, fx=0.5)),
                 c.path(W(bell(ix, iy + ir * 0.45, ir * 0.62, ir * 0.35)), "#c99068", 0.45, 1.5),
                 c.stroke(W(bell(ix, iy, ir, ir)), IRIS[3], 1.3),
                 c.path(W(bell(ix, iy, ir * 0.46, ir * 0.48)), "#150a08"),
                 # shadow cast by the upper lid and lashes
                 c.path(W(f"M {f(ex-30)},{f(ey-30)} L {f(ex+30)},{f(ey-30)} L {f(ex+30)},{f(ey-8)} C {f(ex+10)},{f(ey-14)} {f(ex-10)},{f(ey-14)} {f(ex-30)},{f(ey-8)} Z"), "#3a2228", 0.28, 2.5),
                 c.path(W(bell(ix - 6, iy - 5, 5, 4.4)), "#ffffff", 0.95),
                 c.path(W(bell(ix + 6.5, iy + 7, 2.1, 2.1)), "#ffffff", 0.85)]
        g.append(f'<g clip-path="{cl}">{"".join(inner)}</g>')
        g.append(c.stroke(W(crease), SKIN["deep"], 1.6, 0.6))
        g.append(c.stroke(W(lower), "#9a6660", 1.3, 0.6))
        if expr == "happy":   # soft cheek fold under the lifted lid
            g.append(c.path(W(f"M {f(ex-20)},{f(ey+16)} C {f(ex-8)},{f(ey+10)} {f(ex+8)},{f(ey+10)} {f(ex+22)},{f(ey+15)} C {f(ex+8)},{f(ey+14)} {f(ex-8)},{f(ey+14)} {f(ex-20)},{f(ey+16)} Z"), SKIN["deep"], 0.6, 1))
        g.append(c.path(W(lash), INK))
        for fl in flicks:
            g.append(c.path(W(fl), INK))
        out.append(piece(f"{c.p}-eye-{'L' if s < 0 else 'R'}", f"Eye {'L' if s < 0 else 'R'}", "".join(g)))
    return "".join(out)


def brows_layer(c, yaw, expr):
    W = lambda d: warp(d, yaw)
    out = []
    for s in (-1, 1):
        b = eye_paths(s)[5]
        if expr == "surprised":
            b = PAIR.sub(lambda m: f"{m.group(1)},{float(m.group(2))-6:.1f}", b)
        out.append(c.path(W(b), c.lin([(0, "#4a2e35", 1), (1, "#2c1a1f", 1)], 0 if s < 0 else 1, 0, 1 if s < 0 else 0, 0)))
    return piece(f"{c.p}-brows", "Eyebrows", f'<g opacity="0.92">{"".join(out)}</g>')


def nose_layer(c, yaw):
    W = lambda d: warp(d, yaw, 108)
    body = (c.path(W("M 3,12 C 8,22 12,32 11,41 C 10,47 4,50 -2,49 C 4,46 7,42 6,35 C 5,27 2,19 3,12 Z"), SKIN["sh"], 0.85, 1.2)
            + c.path(W(bell(1, 44, 8, 5.5)), SKIN["lo"], 0.75, 1.6)
            + c.path(W(bell(-3, 29, 3, 10)), "#fff2e8", 0.45, 1.8)
            + c.path(W(bell(-2, 41, 3.2, 2.2)), "#ffffff", 0.75, 0.6)
            + c.stroke(W("M -7,48 C -5,50 -2,50 0,49"), "#c27b67", 1.5, 0.8)
            + c.stroke(W("M 5,49 C 7,50 9,49 10,47"), "#c27b67", 1.4, 0.7))
    return piece(f"{c.p}-nose", "Nose", body)


def mouth_layer(c, yaw, expr):
    W = lambda d: warp(d, yaw, 104)
    if expr in ("neutral",):
        body = (c.path(W("M -18,63 C -8,68 8,68 18,62 C 9,71 -9,71 -18,63 Z"), "#8f3d47")
                + c.path(W(bell(0, 71.5, 9, 3.6)), c.lin([(0, "#e8a0a5", 1), (1, "#d58591", 1)]), 0.75, 0.8)
                + c.path(W(bell(-2, 70.8, 3.5, 1.1)), "#ffffff", 0.4, 0.5)
                + c.stroke(W("M -21,60 C -20,62 -19,63 -17,63"), SKIN["deep"], 1.6, 0.7)
                + c.stroke(W("M 21,59 C 20,61 19,62 17,62"), SKIN["deep"], 1.6, 0.7))
        return piece(f"{c.p}-mouth", "Mouth", body)
    if expr == "surprised":
        m = W(bell(0, 70, 9, 11))
        cl = c.clip(m)
        body = (c.path(m, c.lin([(0, "#3a0d18", 1), (1, "#6b1f30", 1)]))
                + f'<g clip-path="{cl}">' + c.path(W(bell(0, 82, 8, 5)), "#d9667a") + "</g>"
                + c.stroke(m, "#8f3d47", 1.6))
        return piece(f"{c.p}-mouth", "Mouth", body)
    m = W("M -22,58 C -11,63 11,63 22,57 C 20,74 10,86 0,86 C -10,86 -20,74 -22,58 Z")
    cl = c.clip(m)
    body = (c.path(m, c.lin([(0, "#320a15", 1), (1, "#6e2033", 1)]))
            + f'<g clip-path="{cl}">'
            + c.path(W("M -28,54 L 28,54 L 28,63 C 12,69 -12,69 -28,64 Z"), c.lin([(0, "#ffffff", 1), (1, "#efe4e2", 1)]))
            + c.stroke(W("M -24,64 C -10,68.5 10,68.5 24,63"), "#d9c6c4", 1.1)
            + c.path(W("M -17,92 C -15,77 -4,73 1,77 C 7,73 17,77 17,92 Z"), c.rad([(0, "#ef8a98", 1), (1, "#c4566a", 1)], cy=0.3))
            + c.stroke(W("M 1,79 C 1,83 1,86 1,89"), "#b04d61", 1.2, 0.7)
            + "</g>"
            + c.stroke(W("M -22,58 C -11,63 11,63 22,57"), "#7d2f3b", 2)
            + c.stroke(W("M -18,70 C -12,81 -5,86 0,86 C 5,86 12,81 18,70"), "#c76776", 2, 0.55)
            + c.path(W(bell(0, 92, 11, 3)), SKIN["sh"], 0.5, 2)
            + c.path(W(bell(-29, 58, 4, 5)), SKIN["sh"], 0.5, 2) + c.path(W(bell(29, 57, 4, 5)), SKIN["sh"], 0.5, 2))
    return piece(f"{c.p}-mouth", "Mouth", body)


def cheeks_layer(c, yaw):
    W = lambda d: warp(d, yaw)
    g = c.rad([(0, "#f27f92", 0.6), (0.6, "#f491a0", 0.3), (1, "#f6a0ac", 0)])
    body = "".join(c.path(W(bell(s * 56, 40, 27, 17)), g) + c.path(W(bell(s * 50 - 4, 33, 6, 2.6)), "#ffffff", 0.5, 1.2) for s in (-1, 1))
    return piece(f"{c.p}-cheeks", "Cheeks", body)


def bow_layer(c, yaw):
    bx, by = warp_pt(-60, -104, yaw, 118, 200)
    sc = c.lin([(0, CHERRY["hi"], 1), (0.55, CHERRY["mid"], 1), (1, CHERRY["lo"], 1)], 0.1, 0, 0.9, 1)
    loopL = "M -4,-2 C -16,-30 -56,-34 -58,-6 C -60,16 -32,20 -4,8 Z"
    loopR = "M 4,-2 C 18,-32 58,-30 56,-4 C 54,18 28,18 4,8 Z"
    tails = ["M -6,6 C -14,18 -24,28 -36,36 L -26,44 C -16,34 -6,22 2,8 Z", "M 4,6 C 2,18 -2,30 -10,42 L 2,46 C 8,34 10,22 10,6 Z"]
    out = []
    for t in tails:
        out.append(c.path(t, c.lin([(0, CHERRY["mid"], 1), (1, CHERRY["deep"], 1)])) + c.stroke(t, CHERRY["deep"], 1, 0.8))
    for lp, s in ((loopL, -1), (loopR, 1)):
        cl = c.clip(lp)
        out.append(c.path(lp, sc) + f'<g clip-path="{cl}">'
                   + c.path(bell(s * 8, 4, 16, 18), CHERRY["deep"], 0.7, 4)                       # pinch near the knot
                   + c.path(taper([(s*14, -6), (s*26, -16), (s*40, -18), (s*50, -10)], 3, 0.6), CHERRY["deep"], 0.55, 1)
                   + c.path(taper([(s*18, -20), (s*30, -26), (s*42, -24), (s*50, -16)], 3.5, 0.5), "#f08aa0", 0.7, 1)
                   + "</g>" + c.stroke(lp, CHERRY["deep"], 1, 0.85))
    knot = bell(0, 2, 10, 11)
    out.append(c.path(knot, c.rad([(0, CHERRY["hi"], 1), (1, CHERRY["lo"], 1)], cx=0.4, cy=0.35)) + c.stroke(knot, CHERRY["deep"], 1, 0.85)
               + c.path(bell(-3, -3, 3, 2), "#ffffff", 0.45, 0.8))
    return piece(f"{c.p}-bow", "Hair bow",
                 f'<g transform="translate({f(bx)} {f(by)}) rotate({f(-16 + math.degrees(yaw)*0.3)})">' + "".join(out) + "</g>")


def head(c, yaw=0.0, expr="neutral", layers=None):
    """All head layers in head units. layers: optional set of layer names to keep."""
    F, fclip, base, shade, hilite = skin_layers(c, yaw)
    hf, HF = hair_front(c, yaw)
    hair_shadow = c.path(PAIR.sub(lambda m: f"{m.group(1)},{float(m.group(2))+9:.1f}", HF), SKIN["deep"], 0.45, 4)
    L = {
        "skin": piece(f"{c.p}-face", "Face base", base),
        "shading": piece(f"{c.p}-face-shading", "Face light and shadow",
                         f'<g clip-path="{fclip}">{shade}{hair_shadow}{hilite}</g>'),
        "cheeks": cheeks_layer(c, yaw),
        "nose": nose_layer(c, yaw),
        "mouth": mouth_layer(c, yaw, expr),
        "eyes": eyes_layer(c, yaw, expr),
        "brows": brows_layer(c, yaw, expr),
        "hair_front": hf,
        "locks": side_locks(c, yaw, "front"),
        "locks_back": side_locks(c, yaw, "back") if yaw else "",
        "bow": bow_layer(c, yaw),
    }
    order = ["locks_back", "skin", "shading", "cheeks", "nose", "mouth", "eyes", "hair_front", "brows", "locks", "bow"]
    keep = lambda k: layers is None or k in layers or (k == "locks_back" and "locks" in layers)
    return "".join(L[k] for k in order if keep(k)), L


# ------------------------------------------------------------------ body (300 x 600 box, Option A proportions)

B = dict(sy=226, sx=38, hip=326, wx=40, sk0=314, sk1=398, skw0=38, skw1=70, hipx=15, knee=476,
         thr=12, shr=9, armr=10, foreR=8.5, elbow=(56, 292), wrist=(60, 350), hand=9.5, foot=(36, 17))
CX, GROUND = 150, 580


def body(c, head_svg, hair_back_svg):
    out = []
    lin_h = lambda a, b: c.lin([(0, a, 1), (1, b, 1)], 0, 0, 1, 0)
    # ground contact shadow
    out.append(f'<ellipse cx="{CX}" cy="{GROUND+1}" rx="62" ry="9" fill="{c.rad([(0, "#8e6a7d", 0.55), (1, "#8e6a7d", 0)])}"/>')
    out.append(f'<g class="rig" id="{c.p}-hair-back-rig" data-pivot="{CX},{B["sy"]}" data-follow="{c.p}-head">'
               f'<g transform="translate({HEAD_C[0]} {HEAD_C[1]}) scale({HEAD_S})">{hair_back_svg}</g></g>')
    hipY = B["sk0"] + 8
    ankY = GROUND - B["foot"][1] * 0.95
    skin_g = lin_h(SKIN["hi"], SKIN["lo"])
    for s in (-1, 1):
        sd = "L" if s < 0 else "R"
        hip = (CX + s * B["hipx"], hipY); knee = (CX + s * (B["hipx"] + 1), B["knee"]); ank = (CX + s * (B["hipx"] + 2), ankY)
        th = capsule(*hip, *knee, B["thr"], B["shr"] + 0.5)
        sh = capsule(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8)
        thigh = piece(f"{c.p}-thigh-{sd}", f"Thigh {sd}", c.path(th, skin_g) + f'<g clip-path="{c.clip(th)}">'
                      + c.path(f"M {f(hip[0]+3)},{f(hip[1])} L {f(hip[0]+16)},{f(hip[1])} L {f(knee[0]+16)},{f(knee[1]+10)} L {f(knee[0]+4)},{f(knee[1]+10)} Z", SKIN["sh"], 0.55, 2.5)
                      + c.path(bell(hip[0], hip[1] + 4, 16, 8), SKIN["deep"], 0.6, 3) + "</g>")
        knee_sh = (c.path(sh, skin_g) + f'<g clip-path="{c.clip(sh)}">'
                   + c.path(f"M {f(knee[0]+4)},{f(knee[1]-10)} L {f(knee[0]+16)},{f(knee[1]-10)} L {f(ank[0]+16)},{f(ank[1])} L {f(ank[0]+3)},{f(ank[1])} Z", SKIN["sh"], 0.55, 2.5)
                   + c.path(f"M {f(knee[0]-4)},{f(knee[1]-2)} C {f(knee[0])},{f(knee[1]-6)} {f(knee[0]+5)},{f(knee[1]-4)} {f(knee[0]+6)},{f(knee[1]+2)}", "none")
                   + f'<ellipse cx="{f(knee[0]-s*1.5)}" cy="{f(knee[1]+3)}" rx="3.5" ry="5" fill="#fff3ea" opacity="0.5" filter="{c.blur(1.5)}"/>'
                   + "</g>" + c.stroke(capsule_outline(*knee, *ank, B["shr"] + 0.5, B["shr"] * 0.8, False, False), SKIN["sh"], 1, 0.8))
        shin = piece(f"{c.p}-shin-{sd}", f"Lower leg {sd}", knee_sh)
        # slouchy sock: wavy top, three soft folds
        st = B["knee"] + (ankY - B["knee"]) * 0.4
        w = B["shr"] + 2.6
        x0 = ank[0]
        sock_d = (f"M {f(x0-w)},{f(st+2)} C {f(x0-w*0.5)},{f(st-3)} {f(x0+w*0.4)},{f(st+4)} {f(x0+w)},{f(st)} "
                  f"C {f(x0+w+1.5)},{f(st+14)} {f(x0+w-0.5)},{f(st+26)} {f(x0+w+1)},{f(ankY+3)} L {f(x0-w-1)},{f(ankY+3)} "
                  f"C {f(x0-w+0.5)},{f(st+26)} {f(x0-w-1.5)},{f(st+14)} {f(x0-w)},{f(st+2)} Z")
        folds = "".join(c.path(f"M {f(x0-w)},{f(st+10+i*11)} C {f(x0-w*0.3)},{f(st+14+i*11)} {f(x0+w*0.4)},{f(st+12+i*11)} {f(x0+w)},{f(st+8+i*11)} "
                               f"L {f(x0+w)},{f(st+12+i*11)} C {f(x0+w*0.4)},{f(st+17+i*11)} {f(x0-w*0.3)},{f(st+18+i*11)} {f(x0-w)},{f(st+14+i*11)} Z",
                               CREAM["sh"], 0.6, 1.2) for i in range(3))
        sock = piece(f"{c.p}-sock-{sd}", f"Sock {sd}", c.path(sock_d, lin_h(CREAM["hi"], CREAM["lo"]))
                     + f'<g clip-path="{c.clip(sock_d)}">{folds}'
                     + "".join(c.stroke(f"M {f(x0+i)},{f(st+2)} L {f(x0+i)},{f(ankY)}", CREAM["sh"], 0.7, 0.5) for i in range(-8, 10, 3))
                     + c.path(f"M {f(x0+w*0.3)},{f(st-4)} L {f(x0+w+4)},{f(st-4)} L {f(x0+w+4)},{f(ankY+4)} L {f(x0+w*0.3)},{f(ankY+4)} Z", CREAM["sh"], 0.45, 3)
                     + "</g>" + c.stroke(sock_d, CREAM["sh"], 1, 0.9))
        fl, fh = B["foot"]
        fx, fy = ank[0] + s * fl * 0.25, GROUND
        fd = (f"M {f(fx-s*fl*0.45)},{f(fy-fh)} C {f(fx+s*fl*0.2)},{f(fy-fh-2)} {f(fx+s*fl*0.62)},{f(fy-fh*0.7)} {f(fx+s*fl*0.62)},{f(fy-fh*0.25)} "
              f"Q {f(fx+s*fl*0.62)},{f(fy)} {f(fx+s*fl*0.3)},{f(fy)} L {f(fx-s*fl*0.42)},{f(fy)} "
              f"Q {f(fx-s*fl*0.62)},{f(fy)} {f(fx-s*fl*0.6)},{f(fy-fh*0.4)} Q {f(fx-s*fl*0.58)},{f(fy-fh)} {f(fx-s*fl*0.45)},{f(fy-fh)} Z")
        shoe = (c.path(fd, c.lin([(0, "#4a3a44", 1), (0.5, "#2a2027", 1), (1, "#120d10", 1)]))
                + f'<g clip-path="{c.clip(fd)}">'
                + c.path(f"M {f(fx-s*fl*0.36)},{f(fy-fh*0.55)} C {f(fx)},{f(fy-fh*0.78)} {f(fx+s*fl*0.35)},{f(fy-fh*0.62)} {f(fx+s*fl*0.5)},{f(fy-fh*0.35)} "
                         f"C {f(fx+s*fl*0.3)},{f(fy-fh*0.5)} {f(fx)},{f(fy-fh*0.6)} {f(fx-s*fl*0.36)},{f(fy-fh*0.48)} Z", "#ffffff", 0.35, 0.8)
                + c.path(f"M {f(fx-s*fl)},{f(fy-3)} L {f(fx+s*fl)},{f(fy-3)} L {f(fx+s*fl)},{f(fy+2)} L {f(fx-s*fl)},{f(fy+2)} Z", "#0b0809", 0.9)
                + "</g>"
                + c.stroke(f"M {f(fx-s*fl*0.48)},{f(fy-fh*0.74)} L {f(fx+s*fl*0.42)},{f(fy-fh*0.74)}", "#5a4552", 2.4)
                + f'<circle cx="{f(fx+s*fl*0.32)}" cy="{f(fy-fh*0.74)}" r="2" fill="{c.rad([(0, "#f6dc9a", 1), (1, "#b88a3a", 1)], cx=0.35, cy=0.35)}"/>')
        foot = piece(f"{c.p}-foot-{sd}", f"Foot {sd}", shoe)
        out.append(f'<g class="rig" id="{c.p}-leg-{sd}" data-pivot="{f(hip[0])},{f(hip[1])}">{thigh}'
                   f'<g class="rig" id="{c.p}-knee-{sd}" data-pivot="{f(knee[0])},{f(knee[1])}">{shin}{sock}'
                   f'<g class="rig" id="{c.p}-ankle-{sd}" data-pivot="{f(ank[0])},{f(ank[1])}">{foot}</g></g></g>')
    # pleated skirt: alternating lit / shaded panels
    n = 8
    y0, y1, w0, w1 = B["sk0"], B["sk1"], B["skw0"], B["skw1"]
    sk_out = "M " + f"{CX-w0},{y0} L {CX+w0},{y0} L {CX+w1},{y1-2} " + " ".join(
        f"L {f(CX - w1 + i * 2 * w1 / n)},{f(y1 + (4 if i % 2 else -2))}" for i in range(n, -1, -1)) + " Z"
    panels = []
    for i in range(n):
        xa0, xa1 = CX - w0 + i * 2 * w0 / n, CX - w0 + (i + 1) * 2 * w0 / n
        xb0, xb1 = CX - w1 + i * 2 * w1 / n, CX - w1 + (i + 1) * 2 * w1 / n
        lit = c.lin([(0, SKIRT["hi"] if i % 2 == 0 else SKIRT["mid"], 1), (1, SKIRT["mid"] if i % 2 == 0 else SKIRT["lo"], 1)], 0, 0, 1, 0)
        panels.append(c.path(f"M {f(xa0)},{y0} L {f(xa1)},{y0} L {f(xb1)},{y1+4} L {f(xb0)},{y1+4} Z", lit))
    panels.append(c.path(f"M {CX+20},{y0} L {CX+w0+30},{y0} L {CX+w1+30},{y1+6} L {CX+w1*0.35},{y1+6} Z", SKIRT["deep"], 0.35, 6))
    panels.append(c.path(f"M {CX-w0},{y0-4} L {CX+w0},{y0-4} L {CX+w0+2},{y0+12} L {CX-w0-2},{y0+12} Z", SKIRT["deep"], 0.7, 4))   # under the sweater
    panels.append(c.path(f"M {CX-w1},{y1-10} L {CX+w1},{y1-10} L {CX+w1},{y1+8} L {CX-w1},{y1+8} Z", SKIRT["deep"], 0.35, 4))
    out.append(piece(f"{c.p}-skirt", "Skirt", f'<g clip-path="{c.clip(sk_out)}">{"".join(panels)}</g>' + c.stroke(sk_out, SKIRT["deep"], 1, 0.8)))
    # torso: sweater with folds, pattern, ribbed hem
    T = rtrap(CX, B["sy"], B["hip"], B["sx"], B["wx"], 14, 8, 2)
    big = "M -400,-400 L 800,-400 L 800,1000 L -400,1000 Z "
    tshift = PAIR.sub(lambda m: f"{float(m.group(1))-12:.1f},{float(m.group(2))-6:.1f}", T)
    pat = []
    yb = 262
    sag = lambda x: 0.0016 * (x - CX) ** 2
    band = " ".join(f"{f(x)},{f(yb + sag(x))}" for x in range(CX - 46, CX + 48, 4))
    band2 = " ".join(f"{f(x)},{f(yb + 5 + sag(x))}" for x in range(CX + 46, CX - 48, -4))
    pat.append(f'<path d="M {band} L {band2} Z" fill="{CHERRY["mid"]}"/>')
    for x in range(CX - 36, CX + 40, 10):
        pat.append(c.path(bell(x, yb + 15 + sag(x), 2.4, 2.4), CHERRY["mid"]))
    band3 = " ".join(f"{f(x)},{f(yb + 25 + sag(x))}" for x in range(CX - 46, CX + 48, 4))
    pat.append(c.stroke(f"M {band3}", CHERRY["mid"], 2))
    folds = (c.path(f"{big}{tshift}", CREAM["sh"], 0.75, 4, extra=' fill-rule="evenodd"')
             + c.path(bell(CX - 30, 244, 7, 16), CREAM["sh"], 0.6, 3) + c.path(bell(CX + 30, 244, 7, 16), CREAM["sh"], 0.8, 3)
             + c.path(taper([(CX - 24, 300), (CX - 12, 296), (CX + 4, 298), (CX + 16, 304)], 0.5, 3), CREAM["sh"], 0.7, 1.2)
             + c.path(taper([(CX + 6, 236), (CX + 10, 246), (CX + 16, 252), (CX + 24, 256)], 0.4, 2.2), CREAM["sh"], 0.6, 1)
             + c.path(bell(CX - 18, 248, 14, 10), "#ffffff", 0.45, 5))
    hem = (c.path(f"M {CX-B['wx']},{B['hip']-12} L {CX+B['wx']},{B['hip']-12} L {CX+B['wx']},{B['hip']} L {CX-B['wx']},{B['hip']} Z", CREAM["lo"], 0.55)
           + "".join(c.stroke(f"M {CX+i},{B['hip']-11} L {CX+i},{B['hip']-1}", CREAM["sh"], 0.9, 0.8) for i in range(-B["wx"] + 3, B["wx"] - 1, 4)))
    torso = piece(f"{c.p}-torso", "Torso / sweater",
                  c.path(T, lin_h(CREAM["hi"], CREAM["lo"])) + f'<g clip-path="{c.clip(T)}">{"".join(pat)}{folds}{hem}</g>' + c.stroke(T, CREAM["sh"], 1.1, 0.9))
    neckTop = HEAD_C[1] + 98 * HEAD_S * 0.82
    nd = capsule(CX, neckTop - 6, CX, B["sy"] - 8, 9, 9.5)
    neck = piece(f"{c.p}-neck", "Neck", c.path(nd, lin_h(SKIN["mid"], SKIN["lo"]))
                 + f'<g clip-path="{c.clip(nd)}">' + c.path(bell(CX, neckTop + 2, 14, 8), SKIN["deep"], 0.7, 2.5) + "</g>")
    cd = rtrap(CX, B["sy"] - 12, B["sy"] + 6, 13, 17, 6, 4)
    collar = piece(f"{c.p}-collar", "Turtleneck", c.path(cd, lin_h(CREAM["hi"], CREAM["lo"]))
                   + f'<g clip-path="{c.clip(cd)}">' + "".join(c.stroke(f"M {CX+i},{B['sy']-11} L {CX+i},{B['sy']+5}", CREAM["sh"], 0.9, 0.8) for i in range(-16, 18, 3))
                   + c.path(f"M {CX-20},{B['sy']+2} L {CX+20},{B['sy']+2} L {CX+20},{B['sy']+8} L {CX-20},{B['sy']+8} Z", CREAM["sh"], 0.8, 2) + "</g>"
                   + c.stroke(cd, CREAM["sh"], 1, 0.9))
    arms = []
    shY = B["sy"] + B["armr"] * 0.9
    for s in (-1, 1):
        sd = "L" if s < 0 else "R"
        sh_ = (CX + s * (B["sx"] - B["armr"] * 0.5), shY)
        el = (CX + s * B["elbow"][0], B["elbow"][1]); wr = (CX + s * B["wrist"][0], B["wrist"][1])
        ua, fa = capsule(*sh_, *el, B["armr"], B["foreR"] + 0.6), capsule(*el, *wr, B["foreR"] + 0.6, B["foreR"])
        sleeve_g = lin_h(CREAM["hi"], CREAM["lo"]) if s < 0 else lin_h(CREAM["mid"], CREAM["sh"])
        upper = piece(f"{c.p}-upperarm-{sd}", f"Upper arm {sd}", c.path(ua, sleeve_g)
                      + f'<g clip-path="{c.clip(ua)}">' + c.path(bell(el[0] + s * 4, el[1] - 4, 6, 12), CREAM["sh"], 0.6, 2) + "</g>"
                      + c.stroke(capsule_outline(*sh_, *el, B["armr"], B["foreR"] + 0.6, True, False), CREAM["sh"], 1.1, 0.9))
        fore = piece(f"{c.p}-forearm-{sd}", f"Forearm {sd}", c.path(fa, sleeve_g)
                     + f'<g clip-path="{c.clip(fa)}">' + c.path(taper([(el[0] - 6, el[1] + 2), (el[0] - 2, el[1] + 4), (el[0] + 2, el[1] + 4), (el[0] + 7, el[1] + 1)], 0.5, 1.8), CREAM["sh"], 0.8, 0.6) + "</g>"
                     + c.stroke(capsule_outline(*el, *wr, B["foreR"] + 0.6, B["foreR"], False, False), CREAM["sh"], 1.1, 0.9))
        dx, dy = wr[0] - el[0], wr[1] - el[1]
        L = math.hypot(dx, dy)
        cu = capsule(wr[0] - dx / L * 8, wr[1] - dy / L * 8, wr[0] - dx / L, wr[1] - dy / L, B["foreR"] + 1.4, B["foreR"] + 1.4)
        cuff = piece(f"{c.p}-cuff-{sd}", f"Cuff {sd}", c.path(cu, lin_h(CREAM["mid"], CREAM["lo"]))
                     + f'<g clip-path="{c.clip(cu)}">' + "".join(c.stroke(f"M {f(wr[0]+i)},{f(wr[1]-12)} L {f(wr[0]+i)},{f(wr[1]+2)}", CREAM["sh"], 0.8) for i in range(-10, 12, 3)) + "</g>"
                     + c.stroke(cu, CREAM["sh"], 1, 0.9))
        hr = B["hand"]
        hx, hy = wr[0] + s * 1, wr[1] + hr * 0.95
        hd = (f"M {f(hx-hr*0.8)},{f(hy-hr*0.9)} L {f(hx+hr*0.8)},{f(hy-hr*0.9)} C {f(hx+hr*1.05)},{f(hy)} {f(hx+hr*0.8)},{f(hy+hr*1.15)} {f(hx)},{f(hy+hr*1.2)} "
              f"C {f(hx-hr*0.8)},{f(hy+hr*1.15)} {f(hx-hr*1.05)},{f(hy)} {f(hx-hr*0.8)},{f(hy-hr*0.9)} Z")
        thumb = capsule(hx - s * hr * 0.75, hy - hr * 0.5, hx - s * hr * 0.95, hy + hr * 0.35, hr * 0.32, hr * 0.27)
        hand = piece(f"{c.p}-hand-{sd}", f"Hand {sd}", c.path(hd, lin_h(SKIN["hi"], SKIN["lo"]))
                     + f'<g clip-path="{c.clip(hd)}">' + c.path(bell(hx, hy - hr * 0.9, hr, 3), SKIN["deep"], 0.6, 1.5)
                     + "".join(c.stroke(f"M {f(hx+i*hr*0.38)},{f(hy+hr*0.15)} L {f(hx+i*hr*0.36)},{f(hy+hr*0.9)}", SKIN["sh"], 0.9, 0.8) for i in (-1, 0, 1)) + "</g>"
                     + c.stroke(hd, SKIN["sh"], 1, 0.9) + c.path(thumb, SKIN["mid"]) + c.stroke(thumb, SKIN["sh"], 0.9, 0.9))
        arms.append(f'<g class="rig" id="{c.p}-arm-{sd}" data-pivot="{f(sh_[0])},{f(sh_[1])}">{upper}'
                    f'<g class="rig" id="{c.p}-elbow-{sd}" data-pivot="{f(el[0])},{f(el[1])}">{fore}{cuff}'
                    f'<g class="rig" id="{c.p}-wrist-{sd}" data-pivot="{f(wr[0])},{f(wr[1])}">{hand}</g></g></g>')
    head_g = (f'<g class="rig" id="{c.p}-head" data-pivot="{CX},{f(neckTop)}">'
              f'<g transform="translate({HEAD_C[0]} {HEAD_C[1]}) scale({HEAD_S})">{head_svg}</g></g>')
    out.append(f'<g class="rig" id="{c.p}-torso-rig" data-pivot="{CX},{B["hip"]}">{torso}{neck}{collar}{"".join(arms)}{head_g}</g>')
    return f'<g class="rig" id="{c.p}-root" data-pivot="{CX},{hipY}">{"".join(out)}</g>'


def full_figure(prefix, expr="neutral"):
    c = Ctx(prefix)
    hsvg, _ = head(c, 0, expr)
    hb = hair_back(c, 0)
    b = body(c, hsvg, hb)
    return f"<defs>{''.join(c.defs)}</defs>{b}"


def head_only(prefix, yaw=0.0, expr="neutral", layers=None, with_back=True, with_neck=True):
    """Head (+ back hair + neck/collar) in head units, for close-ups and layer sheets."""
    c = Ctx(prefix)
    hsvg, _ = head(c, yaw, expr, layers)
    parts = []
    if with_back:
        parts.append(hair_back(c, yaw))
    if with_neck:
        nd = capsule(0, 70, 0, 150, 19, 21)
        parts.append(c.path(nd, c.lin([(0, SKIN["mid"], 1), (1, SKIN["lo"], 1)], 0, 0, 1, 0))
                     + f'<g clip-path="{c.clip(nd)}">' + c.path(bell(0, 90, 24, 13), SKIN["deep"], 0.7, 4) + "</g>")
        cd = rtrap(0, 124, 175, 27, 34, 10, 6)
        sw = rtrap(0, 150, 320, 70, 74, 26, 10)
        parts.append(c.path(sw, c.lin([(0, CREAM["hi"], 1), (1, CREAM["lo"], 1)], 0, 0, 1, 0))
                     + f'<g clip-path="{c.clip(sw)}">' + c.path(bell(0, 168, 46, 14), CREAM["sh"], 0.7, 5) + "</g>")
        parts.append(c.path(cd, c.lin([(0, CREAM["hi"], 1), (1, CREAM["lo"], 1)], 0, 0, 1, 0))
                     + f'<g clip-path="{c.clip(cd)}">' + "".join(c.stroke(f"M {i},{126} L {i},{176}", CREAM["sh"], 1.4, 0.8) for i in range(-30, 34, 5))
                     + c.path(bell(14, 150, 14, 30), CREAM["sh"], 0.6, 5) + "</g>" + c.stroke(cd, CREAM["sh"], 1.2, 0.9))
    return f"<defs>{''.join(c.defs)}</defs>{''.join(parts)}{hsvg}"
