"""Phase 05 storyboard engine: builds each shot as a real frame from the approved environments, cast and props.

A shot frame = world (1920x1080 environment + placed cast + props/effects) seen through a camera crop
(x, y, w; h = w * 9/16), plus storyboard notes drawn on top: camera-move arrows, an end-frame box for
push-ins, and the 4-line subtitle zone (bottom 35% of the frame) on dialogue shots.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import props as pr  # noqa: E402
import env_living as lv  # noqa: E402
import env_park as park  # noqa: E402
import env_dream as dr  # noqa: E402
from costume_sheet import xy_out  # noqa: E402
from expression_sheet import xy_expr  # noqa: E402
from look_sheet import xy_look, uniq  # noqa: E402

root = ch.root
NOTE = '#ff6b7d'
_n = [0]

def defs():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    d = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xyd = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    allm = d + xyd + pr.DEFS + park.DEFS + dr.DEFS + lv.EXTRA_DEFS
    seen, out = set(), ''
    for m in re.finditer(r'<(linearGradient|radialGradient|clipPath|filter|pattern|mask)\b[^>]*\bid="([^"]+)".*?</\1>', allm, re.S):
        if m.group(2) not in seen:
            seen.add(m.group(2)); out += m.group(0)
    rest = re.sub(r'<(linearGradient|radialGradient|clipPath|filter|pattern|mask)\b[^>]*\bid="([^"]+)".*?</\1>', '', allm, flags=re.S)
    return f'<defs>{out}{rest}</defs>'

def fig(cid, expr='base', look=0.0, gaze=0.0, out=True):
    """A character figure (markup, ground y) with expression, look (head turn) and gaze. cid: xy dd gg mm bb cl."""
    _n[0] += 1
    if cid == 'xy':
        inner = re.search(r'</defs>(.*)</svg>', (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text(), re.S).group(1)
        ch.VIEW.update(gaze=gaze)
        svg = xy_expr(inner, expr)
        ch.VIEW.update(gaze=0.0)
        if expr == 'base' and (look or gaze):     # with an expression only the gaze moves (the approved art has one look rig)
            svg = xy_look(svg, look, gaze)
        if out:
            svg = xy_out(svg)
        return uniq(svg, f's{_n[0]}'), 566
    ch.VIEW.update(expr=expr, look=look, gaze=gaze, outfit='out' if out else 'home')
    g, gr = {'dd': ch.didi, 'gg': ch.gege, 'mm': ch.mama, 'bb': ch.baba, 'cl': ch.clerk}[cid]()
    ch.VIEW.update(expr='base', look=0.0, gaze=0.0, outfit='home')
    return uniq(g, f's{_n[0]}'), gr

# hand positions in figure units (x in the 400-wide figure box, y from the figure's own top)
HANDS = {'xy': ((122, 386), (278, 386)), 'dd': ((130, 386), (270, 386))}

def put(cid, x, feet, sc, expr='base', look=0.0, gaze=0.0, out=True, hold=None, shade='#5e6a90'):
    """Place a figure; hold = list of (hand 0/1, prop markup in cm, dx, dy) drawn over the hand."""
    g, gr = fig(cid, expr, look, gaze, out)
    m = park.place(g, gr, x, feet, sc, shade)
    for hnd, pm, dx, dy in (hold or []):
        hx, hy = HANDS[cid][hnd]
        X = x - 200 * sc + hx * sc + dx * sc
        Y = feet - gr * sc + hy * sc + dy * sc
        m += f'<g filter="url(#gouacheFine)" transform="translate({X:.1f} {Y:.1f}) scale({pr.K * sc:.3f})">{pm}</g>'
    return m

def cup(kind):
    return pr.takeaway_cup(*( (pr.PINK, pr.PINK_D) if kind == 'xy' else (pr.GREEN, pr.GREEN_D, '#cfe3d6') ))[0]

def bubble(cx, cy, s, broken=False, content=None):
    """Thought bubble (same shape as the approved ENV-08 bubble plate) centred at (cx, cy), scale s."""
    circ = [(1180, 330, 170), (1400, 270, 190), (1620, 330, 160), (1300, 470, 150), (1520, 480, 150)]
    rim = ''.join(f'<circle cx="{x}" cy="{y}" r="{r+14}" fill="#fbf2ea"></circle>' for x, y, r in circ)
    rim += '<ellipse cx="1400" cy="390" rx="344" ry="184" fill="#fbf2ea"></ellipse>'
    inner = f'<g clip-path="url(#dreamCloud)"><g transform="translate(1040 90) scale(0.375)">{content or dr.dream()}</g></g>'
    sh = f'<g transform="translate(14 18)" opacity="0.25" filter="url(#soft)">{rim.replace("#fbf2ea", "#1d1424")}</g>'
    body = f'<g filter="url(#gouacheFine)">{sh}{rim}</g>' + inner
    if broken:
        cracks = ('M1400 120 L1370 250 L1420 330 L1360 450 L1410 560 M1370 250 L1250 230 M1420 330 L1560 300 L1640 380 '
                  'M1360 450 L1230 500 M1410 560 L1540 600')
        body += f'<path d="{cracks}" stroke="#fbf2ea" stroke-width="16" fill="none" stroke-linejoin="round"></path>'
        body += f'<path d="{cracks}" stroke="#3a2a4a" stroke-width="5" fill="none" stroke-linejoin="round"></path>'
        shards = [(1060, 160, 30, -20), (1740, 220, 26, 30), (1100, 600, 22, 40), (1760, 560, 30, -35), (1500, 60, 20, 15), (1260, 660, 18, -50)]
        body += ''.join(f'<path d="M{x} {y} l{r} {r*0.3} l{-r*0.4} {r} Z" fill="#fbf2ea" transform="rotate({a} {x} {y})"></path>' for x, y, r, a in shards)
    return f'<g transform="translate({cx - 1400*s:.1f} {cy - 370*s:.1f}) scale({s})">{body}</g>'

def trail(pts):
    return '<g filter="url(#gouacheFine)">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fbf2ea"></circle>' for x, y, r in pts) + '</g>'

# ---------------------------------------------------------------- storyboard notes (drawn in frame space 1920x1080)
def arrow(x0, y0, x1, y1, label='', w=6):
    import math
    a = math.atan2(y1 - y0, x1 - x0); L = 34
    hx1, hy1 = x1 - L * math.cos(a - 0.45), y1 - L * math.sin(a - 0.45)
    hx2, hy2 = x1 - L * math.cos(a + 0.45), y1 - L * math.sin(a + 0.45)
    out = (f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{NOTE}" stroke-width="{w}" stroke-dasharray="18 12" fill="none"></path>'
           f'<path d="M{x1} {y1} L{hx1:.1f} {hy1:.1f} L{hx2:.1f} {hy2:.1f} Z" fill="{NOTE}"></path>')
    if label:
        out += tag((x0 + x1) / 2, (y0 + y1) / 2 - 22, label)
    return out

def tag(x, y, text, size=30):
    w = len(text) * size * 0.62 + 30
    return (f'<rect x="{x - w/2:.0f}" y="{y - size*0.85:.0f}" width="{w:.0f}" height="{size*1.35:.0f}" rx="{size*0.6:.0f}" fill="{NOTE}"></rect>'
            f'<text x="{x:.0f}" y="{y + size*0.25:.0f}" text-anchor="middle" font-family="EP Thai Bold, sans-serif" font-size="{size}" fill="#ffffff">{text}</text>')

def endbox(x, y, w, label='เฟรมจบ'):
    h = w * 9 / 16
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" fill="none" stroke="{NOTE}" stroke-width="6" stroke-dasharray="22 14"></rect>'
            + tag(x + 90, y + 34, label, 26))

def subzone():
    return ('<rect x="0" y="700" width="1920" height="380" fill="#0c1026" opacity="0.28"></rect>'
            '<line x1="0" x2="1920" y1="700" y2="700" stroke="#ffffff" stroke-width="3" stroke-dasharray="12 10" opacity="0.55"></line>'
            '<text x="1890" y="735" text-anchor="end" font-family="EP Thai, sans-serif" font-size="26" fill="#ffffff" opacity="0.75">เขตซับ 4 บรรทัด</text>')

def frame(world, cam, notes='', dialogue=False):
    x, y, w = cam
    h = w * 9 / 16
    k = 1920 / w     # camera = a plain transform (a nested <svg> viewport breaks the tiled grain filters)
    view = f'<g transform="scale({k:.5f}) translate({-x} {-y})">{world}</g>'
    return view + (subzone() if dialogue else '') + notes
