"""Drawing helpers for the Lin family character set.

Every visible piece is a hand-authored Bezier path. part() gives each piece:
  - a heavier ink edge on the lower-right (offset ink copy)  -> variable line weight
  - its base fill
  - an automatic cel-shade crescent (shape minus itself shifted toward the light)
  - optional extra shade / fold / pattern layers, clipped to the piece
  - a thin ink stroke on top
Light comes from the upper left.
"""
import itertools, math

INK = "#29232E"
_uid = itertools.count()


def uid(prefix="u"):
    return f"{prefix}{next(_uid)}"


def part(d, fill, shade=None, sd=(7, 5), sw=2.4, inner="", hatch=False,
         pid=None, off=(1.3, 1.7), stroke=True, light=None, ld=(-6, -5)):
    n = uid()
    g = [f'<g id="{pid}">' if pid else "<g>"]
    if stroke:
        g.append(f'<path d="{d}" fill="{INK}" transform="translate({off[0]} {off[1]})"/>')
    g.append(f'<path d="{d}" fill="{fill}"/>')
    if shade or inner or light:
        g.append(f'<clipPath id="c{n}"><path d="{d}"/></clipPath><g clip-path="url(#c{n})">')
        if light:
            g.append(f'<mask id="l{n}" maskUnits="userSpaceOnUse" x="-3000" y="-3000" width="6000" height="6000">'
                     f'<rect x="-3000" y="-3000" width="6000" height="6000" fill="#fff"/>'
                     f'<path d="{d}" fill="#000" transform="translate({-ld[0]} {-ld[1]})"/></mask>'
                     f'<rect x="-3000" y="-3000" width="6000" height="6000" fill="{light}" mask="url(#l{n})"/>')
        if shade:
            g.append(f'<mask id="m{n}" maskUnits="userSpaceOnUse" x="-3000" y="-3000" width="6000" height="6000">'
                     f'<rect x="-3000" y="-3000" width="6000" height="6000" fill="#fff"/>'
                     f'<path d="{d}" fill="#000" transform="translate({-sd[0]} {-sd[1]})"/></mask>'
                     f'<g mask="url(#m{n})"><rect x="-3000" y="-3000" width="6000" height="6000" fill="{shade}"/>'
                     + ('<rect x="-3000" y="-3000" width="6000" height="6000" fill="url(#hatch)"/>' if hatch else "")
                     + "</g>")
        g.append(inner)
        g.append("</g>")
    if stroke:
        g.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" '
                 f'stroke-linejoin="round" stroke-linecap="round"/>')
    g.append("</g>")
    return "".join(g)


def fill(d, color, op=1.0):
    return f'<path d="{d}" fill="{color}" opacity="{op}"/>'


def line(d, w=1.6, color=INK, op=1.0, cap="round"):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round" opacity="{op}"/>')


def taper(x1, y1, cx, cy, x2, y2, w, color=INK):
    """A brush stroke that is thick in the middle and pointed at both ends."""
    # normal at control point
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w, dx / L * w
    return (f'<path d="M {x1},{y1} Q {cx + nx},{cy + ny} {x2},{y2} '
            f'Q {cx - nx},{cy - ny} {x1},{y1} Z" fill="{color}"/>')


def group(pid, body, extra=""):
    return f'<g id="{pid}" {extra}>{body}</g>'


# ---------------------------------------------------------------- faces

def head_path(W, T, C, jaw=0.46, cheek=0.84, chin=1.03):
    return (f"M 0,{-T} C {W*0.58},{-T} {W},{-T*0.6} {W},{-T*0.06} "
            f"C {W},{C*0.38} {W*cheek},{C*0.74} {W*jaw},{C*0.93} "
            f"C {W*0.24},{C*chin} {-W*0.24},{C*chin} {-W*jaw},{C*0.93} "
            f"C {-W*cheek},{C*0.74} {-W},{C*0.38} {-W},{-T*0.06} "
            f"C {-W},{-T*0.6} {-W*0.58},{-T} 0,{-T} Z")


def eye(x, y, rx, ry, look=(0, 0), side=1, lashes=0, lid=0.0, pr=0.5,
        sparkle=True, tilt=0, pid="eye", lidcolor=None):
    """side=+1 for the eye on the viewer's right. lid = 0..1 how far the upper
    lid comes down. Returns (white, pupil, eyelid) svg strings."""
    n = uid("e")
    k = 1.33
    white_d = (f"M {x-rx},{y} C {x-rx},{y-ry*k} {x+rx},{y-ry*k} {x+rx},{y} "
               f"C {x+rx},{y+ry*k*0.97} {x-rx},{y+ry*k*0.97} {x-rx},{y} Z")
    tr = f' transform="rotate({tilt*side} {x} {y})"' if tilt else ""
    white = (f'<g id="{pid}-white"{tr}><path d="{white_d}" fill="#fffdfb"/>'
             f'<clipPath id="{n}"><path d="{white_d}"/></clipPath>'
             f'<path d="M {x-rx},{y-ry*0.35} C {x-rx*0.4},{y-ry*1.05} {x+rx*0.4},{y-ry*1.05} {x+rx},{y-ry*0.35} '
             f'L {x+rx},{y-ry*1.4} L {x-rx},{y-ry*1.4} Z" fill="#e9e1ea" clip-path="url(#{n})"/></g>')
    px, py = x + look[0], y - ry * 0.06 + look[1]
    r = rx * pr
    pupil = (f'<g id="{pid}-pupil" clip-path="url(#{n})"{tr}>'
             f'<path d="M {px-r},{py} C {px-r},{py-r*1.55} {px+r},{py-r*1.55} {px+r},{py} '
             f'C {px+r},{py+r*1.5} {px-r},{py+r*1.5} {px-r},{py} Z" fill="{INK}"/>')
    if sparkle:
        pupil += (f'<circle cx="{px-r*0.32}" cy="{py-r*0.36}" r="{r*0.36}" fill="#fff"/>'
                  f'<circle cx="{px+r*0.38}" cy="{py+r*0.36}" r="{r*0.15}" fill="#fff"/>')
    pupil += "</g>"
    # outline + heavy upper lid
    t = ry * 0.16
    lid_y = y - ry * k * 0.75 + lid * ry * 1.6
    ol = [f'<g id="{pid}-lid"{tr}>',
          f'<path d="{white_d}" fill="none" stroke="{INK}" stroke-width="2"/>']
    if lid > 0:
        ol.append(f'<path d="M {x-rx-1},{y} C {x-rx},{y-ry*k} {x+rx},{y-ry*k} {x+rx+1},{y} '
                  f'L {x+rx+1},{lid_y + ry*0.15} C {x+rx*0.4},{lid_y} {x-rx*0.4},{lid_y} {x-rx-1},{lid_y+ry*0.15} Z" '
                  f'fill="{lidcolor or "#f2cdb8"}" clip-path="url(#{n})"/>')
        ol.append(line(f"M {x-rx},{lid_y+ry*0.15} C {x-rx*0.4},{lid_y} {x+rx*0.4},{lid_y} {x+rx},{lid_y+ry*0.15}", 2.6))
    ol.append(f'<path d="M {x-rx-1.5},{y+1} C {x-rx},{y-ry*k-1.5} {x+rx},{y-ry*k-1.5} {x+rx+1.5},{y+1} '
              f'C {x+rx-1.5},{y-ry*k+t*3} {x-rx+1.5},{y-ry*k+t*3} {x-rx-1.5},{y+1} Z" fill="{INK}"/>')
    # lashes on the outer corner
    for i in range(lashes):
        a = [0.80, 0.91, 0.99][i]      # position along the lid, 0=inner 1=outer
        ang = math.pi * (1 - a)
        bx = x + side * (-math.cos(ang)) * rx
        by = y - math.sin(ang) * ry * 0.98
        L = [6.5, 7.5, 6.5][i]
        dirx, diry = side * (0.55 + 0.25 * i), -(0.85 - 0.35 * i)
        lx, ly = bx + dirx * L, by + diry * L
        ol.append(taper(bx - side * 1.2, by + 1.5, (bx + lx) / 2 - side * 0.8, (by + ly) / 2 - 1.2, lx, ly, 2.3))
    ol.append("</g>")
    return white, pupil, "".join(ol)


def brow(x, y, L, th, ang=0, arch=4, side=1, color=INK, pid=None):
    """Tapered eyebrow. side flips it so the thin tail points outward."""
    d = (f"M {-L/2},{th*0.3} C {-L/4},{-arch-th*0.7} {L/4},{-arch-th*0.5} {L/2},{-arch*0.1} "
         f"C {L/4},{-arch+th*0.5} {-L/4},{-arch+th*0.6} {-L/2},{th*0.3} Z")
    g = f' id="{pid}"' if pid else ""
    return (f'<g{g} transform="translate({x} {y}) rotate({ang*side}) scale({side} 1)">'
            f'<path d="{d}" fill="{color}" stroke="{color}" stroke-width="0.8" stroke-linejoin="round"/></g>')


def blush(x, y, rx, ry, color="#f19aa7", op=0.55, lines=True):
    n = uid("b")
    s = (f'<radialGradient id="{n}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
         f'<stop offset="0.65" stop-color="{color}" stop-opacity="{op*0.75}"/>'
         f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
         f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{n})"/>')
    if lines:
        for i in range(3):
            xx = x - rx * 0.35 + i * rx * 0.33
            s += line(f"M {xx+2},{y-ry*0.35} L {xx-2},{y+ry*0.3}", 1.2, "#d9707f", 0.8)
    return s


def mouth_open(x, y, w, h, tongue=True, teeth=True, smile=0.25, pid="mouth"):
    n = uid("m")
    d = (f"M {x-w},{y} C {x-w*0.45},{y+h*smile} {x+w*0.45},{y+h*smile} {x+w},{y} "
         f"C {x+w*0.85},{y+h*1.25} {x-w*0.85},{y+h*1.25} {x-w},{y} Z")
    s = [f'<g id="{pid}"><path d="{d}" fill="#6a2b37"/><clipPath id="{n}"><path d="{d}"/></clipPath>'
         f'<g clip-path="url(#{n})">']
    if teeth:
        s.append(f'<path d="M {x-w},{y-2} L {x+w},{y-2} L {x+w},{y+h*0.1+h*smile*0.8} '
                 f'C {x+w*0.4},{y+h*0.22+h*smile*0.6} {x-w*0.4},{y+h*0.22+h*smile*0.6} {x-w},{y+h*0.1+h*smile*0.8} Z" fill="#fffaf6"/>')
    if tongue:
        s.append(f'<path d="M {x-w*0.7},{y+h*1.05} C {x-w*0.55},{y+h*0.55} {x-w*0.1},{y+h*0.5} {x+w*0.05},{y+h*0.68} '
                 f'C {x+w*0.25},{y+h*0.5} {x+w*0.65},{y+h*0.55} {x+w*0.75},{y+h*1.05} Z" fill="#e07d88"/>')
    s.append("</g>")
    s.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    # small dimples at the corners
    s.append("</g>")
    return "".join(s)


# ---------------------------------------------------------------- knit motifs

def reindeer(x, y, s, color, flip=False):
    sx = -s if flip else s
    d = ("M -7,4 L -7,-1 C -7,-3 -5,-4 -3,-4 L 4,-4 L 6,-8 L 5,-12 L 7,-12 L 8,-9 L 9,-12 L 11,-12 "
         "L 10,-8 L 9,-6 C 11,-6 12,-5 12,-4 L 9,-3 L 8,-1 L 8,4 L 6,4 L 5,0 L -3,0 L -4,4 L -6,4 Z "
         "M -7,-3 L -9,-5 L -8,-2 Z")
    return f'<path d="{d}" fill="{color}" transform="translate({x} {y}) scale({sx} {s})"/>'


def snowflake(x, y, r, color, w=1.4):
    s = []
    for i in range(3):
        a = math.pi / 3 * i
        dx, dy = math.cos(a) * r, math.sin(a) * r
        s.append(f"M {x-dx:.2f},{y-dy:.2f} L {x+dx:.2f},{y+dy:.2f}")
    for i in range(6):
        a = math.pi / 3 * i
        bx, by = x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62
        for sgn in (-1, 1):
            b = a + sgn * 0.75
            s.append(f"M {bx:.2f},{by:.2f} L {bx - math.cos(b)*r*0.32:.2f},{by - math.sin(b)*r*0.32:.2f}")
    return line(" ".join(s), w, color)


def tree(x, y, s, color):
    d = "M 0,-9 L 6,-1 L 3,-1 L 7,5 L -7,5 L -3,-1 L -6,-1 Z"
    return f'<path d="{d}" fill="{color}" transform="translate({x} {y}) scale({s})"/>'


def knit_row(kind, y, x0, x1, step, color, curve=0.0012, cx=0, size=1.0, R=None):
    """Place motifs along a row that bows downward toward the sides,
    and squash them near the edges, so the pattern wraps around the body."""
    out = []
    R = R or max(abs(x0 - cx), abs(x1 - cx)) * 1.25
    x = x0
    i = 0
    while x <= x1 + 0.01:
        dx = x - cx
        yy = y + curve * dx * dx
        sq = math.sqrt(max(0.15, 1 - (dx / R) ** 2))
        if kind == "deer":
            out.append(f'<g transform="translate({x} {yy}) scale({sq} 1)">{reindeer(0, 0, size, color, flip=(dx > 0))}</g>')
        elif kind == "flake":
            out.append(f'<g transform="translate({x} {yy}) scale({sq} 1)">{snowflake(0, 0, 6*size, color, 1.3)}</g>')
        elif kind == "tree":
            out.append(f'<g transform="translate({x} {yy}) scale({sq} 1)">{tree(0, 0, size, color)}</g>')
        elif kind == "dot":
            out.append(f'<path d="M {x-2*size*sq},{yy} L {x},{yy-2*size} L {x+2*size*sq},{yy} L {x},{yy+2*size} Z" fill="{color}"/>')
        elif kind == "alt":
            if i % 2 == 0:
                out.append(f'<g transform="translate({x} {yy}) scale({sq} 1)">{reindeer(0, 0, size, color, flip=(dx > 0))}</g>')
            else:
                out.append(f'<g transform="translate({x} {yy}) scale({sq} 1)">{tree(0, 2, size*0.9, color)}</g>')
        x += step * (0.75 + 0.25 * sq)
        i += 1
    return "".join(out)


def zigzag(y, x0, x1, amp, step, color, w=2.2, curve=0.0012, cx=0):
    pts = []
    x = x0
    up = True
    while x <= x1 + 0.01:
        dx = x - cx
        pts.append(f"{x:.1f},{y + curve*dx*dx + (-amp if up else amp):.1f}")
        up = not up
        x += step
    return line("M " + " L ".join(pts), w, color)


def band(y, x0, x1, color, w=2.2, curve=0.0012, cx=0):
    pts = []
    x = x0
    while x <= x1 + 0.01:
        dx = x - cx
        pts.append(f"{x:.1f},{y + curve*dx*dx:.1f}")
        x += 6
    return line("M " + " L ".join(pts), w, color)


def ribs(x0, x1, y0, y1, step, color, op=0.5, w=1.1):
    s = []
    x = x0
    while x <= x1:
        s.append(f"M {x:.1f},{y0} L {x:.1f},{y1}")
        x += step
    return line(" ".join(s), w, color, op)
