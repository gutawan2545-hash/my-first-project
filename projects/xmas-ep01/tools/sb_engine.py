"""Phase 05 storyboard engine: builds each shot as a real frame from the approved environments, cast and props.

A shot frame = world (1920x1080 environment + placed cast + props/effects) seen through a camera crop
(x, y, w; h = w * 9/16), plus storyboard notes drawn on top: camera-move arrows, an end-frame box for
push-ins, and the 4-line subtitle zone (bottom 35% of the frame) on dialogue shots.
"""
import os, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import props as pr  # noqa: E402
import env_living as lv  # noqa: E402
import env_park as park  # noqa: E402
import env_dream as dr  # noqa: E402
import env_bedroom as bd  # noqa: E402
import env_toolshop as tsh  # noqa: E402
import env_cosmetics as csm  # noqa: E402
import env_dollshop as dsh  # noqa: E402
import env_clothes as cls  # noqa: E402
from costume_sheet import xy_out  # noqa: E402
from expression_sheet import xy_expr  # noqa: E402
from look_sheet import xy_look, uniq  # noqa: E402
import rig  # noqa: E402
pr.STEAM_LOC = rig.ON     # Phase 06 rig: steam is animated by the animatic, drawings only mark where it rises

root = ch.root
NOTE = '#ff6b7d'
_n = [0]

def defs():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    d = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xyd = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    allm = d + xyd + pr.DEFS + park.DEFS + dr.DEFS + lv.EXTRA_DEFS + bd.DEFS + tsh.DEFS + csm.DEFS
    seen, out = set(), ''
    for m in re.finditer(r'<(linearGradient|radialGradient|clipPath|filter|pattern|mask)\b[^>]*\bid="([^"]+)".*?</\1>', allm, re.S):
        if m.group(2) not in seen:
            seen.add(m.group(2)); out += m.group(0)
    rest = re.sub(r'<(linearGradient|radialGradient|clipPath|filter|pattern|mask)\b[^>]*\bid="([^"]+)".*?</\1>', '', allm, flags=re.S)
    dof = ('<filter id="dof" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="4.5"></feGaussianBlur></filter>'
           '<clipPath id="frameClip"><rect x="0" y="0" width="1920" height="1080"></rect></clipPath>'
           '<filter id="dof2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="2.2"></feGaussianBlur></filter>')
    return f'<defs>{out}{rest}{dof}</defs>'

def fig(cid, expr='base', look=0.0, gaze=0.0, out=True, blink=False, mouth=None):
    """A character figure (markup, ground y) with expression, look (head turn) and gaze. cid: xy dd gg mm bb cl.
    blink / mouth: Phase 06 rig variants (eyes closed, lip-sync mouth shape); arms are tagged for the rig."""
    _n[0] += 1
    if cid == 'xy':
        inner = re.search(r'</defs>(.*)</svg>', (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text(), re.S).group(1)
        ch.VIEW.update(gaze=gaze)
        svg = xy_expr(inner, expr)
        ch.VIEW.update(gaze=0.0)
        if expr == 'base' and (look or gaze):     # with an expression only the gaze moves (the approved art has one look rig)
            svg = xy_look(svg, look, gaze)
        if out:                                   # outfit first: a mouth shape may repeat the outline anchor xy_out uses
            svg = xy_out(svg)
        if mouth:
            svg = rig.xy_mouth(svg, expr, mouth)
        if blink:
            svg = rig.xy_blink(svg, f'xyb{_n[0]}')
        return uniq(rig.xy_tag(svg), f's{_n[0]}'), 566
    ch.VIEW.update(expr=expr, look=look, gaze=gaze, outfit='out' if out else 'home', blink=blink, mouth=mouth)
    g, gr = {'dd': ch.didi, 'gg': ch.gege, 'mm': ch.mama, 'bb': ch.baba, 'cl': ch.clerk}[cid]()
    ch.VIEW.update(expr='base', look=0.0, gaze=0.0, outfit='home', blink=False, mouth=None)
    return uniq(g, f's{_n[0]}'), gr

# hand positions in figure units (x in the 400-wide figure box, y from the figure's own top)
HANDS = {'xy': ((122, 386), (278, 386)), 'dd': ((130, 386), (270, 386)), 'mm': ((127, 394), (273, 394)),
         'bb': ((123, 409), (277, 409)), 'gg': ((120, 408), (280, 408)), 'cl': ((126, 406), (274, 406))}
FACE = {'xy': 210, 'mm': 210, 'bb': 210, 'gg': 210, 'cl': 210, 'dd': 232}     # face-centre y in figure units
GROUND = {'dd': 508}

def put(cid, x, feet, sc, expr='base', look=0.0, gaze=0.0, out=True, hold=None, shade='#5e6a90', chest=None, split=False):
    """Place a figure; hold = list of (hand 0/1, prop markup in cm, dx, dy) drawn over the hand;
    chest = (prop markup, dy, k) held in both hands on the figure's centre line. split=True returns (figure, props)."""
    g, gr = fig(cid, expr, look, gaze, out)
    m = park.place(g, gr, x, feet, sc, shade)
    if rig.ON:
        v = {'base': g, 'noarm': ch.strip_arms(g)}
        if ch.EXPRS[expr][1] != 'closed':
            v['blink'] = fig(cid, expr, look, gaze, out, blink=True)[0]
        if cid in rig.SPEAK:
            for k in ('rest', 'a', 'e', 'o'):
                v[k] = fig(cid, expr, look, gaze, out, mouth=k)[0]
        locks = [('L' if HANDS[cid][h][0] < 200 else 'R') for h, *_ in (hold or [])] + (['L', 'R'] if chest else [])
        place = f'translate({x - 200*sc:.1f} {feet - gr*sc:.1f}) scale({sc:.3f})'
        # held props are drawn inside the figure (figure units), so they move with it (walk) and are not occluders
        fx0, fy0 = x - 200 * sc, feet - gr * sc
        props = ''
        for hnd, pm, dx, dy in (hold or []):
            hx, hy = HANDS[cid][hnd]
            props += (f'<g filter="url(#gouacheFine)" transform="translate({hx + dx:.2f} {hy + dy:.2f}) scale({pr.K:.4f})">{pm}</g>')
        if chest:
            pm, dy, k = chest
            props += (f'<g filter="url(#gouacheFine)" transform="translate(200 {HANDS[cid][0][1] + dy:.2f}) scale({pr.K * k:.4f})">{pm}</g>')
        v = {k_: g_ + props for k_, g_ in v.items()}
        walk = cid in rig.WALK
        sh = (x + 8, feet + 4, 68 * sc, 9 * sc, shade) if walk else None
        m = ('' if walk else m[:m.index('<g transform=')]) + rig.register(cid, place, gr, v, look, locks, expr, out=out, shadow=sh)
        return (m, '') if split else m
    p = ''
    for hnd, pm, dx, dy in (hold or []):
        hx, hy = HANDS[cid][hnd]
        X = x - 200 * sc + hx * sc + dx * sc
        Y = feet - gr * sc + hy * sc + dy * sc
        p += f'<g filter="url(#gouacheFine)" transform="translate({X:.1f} {Y:.1f}) scale({pr.K * sc:.3f})">{pm}</g>'
    if chest:
        pm, dy, k = chest
        Y = feet - gr * sc + HANDS[cid][0][1] * sc + dy * sc
        p += f'<g filter="url(#gouacheFine)" transform="translate({x:.1f} {Y:.1f}) scale({pr.K * sc * k:.3f})">{pm}</g>'
    return (m, p) if split else m + p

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
CLEAN = os.environ.get('SB_CLEAN') == '1'   # Phase 06 animatic plates: no notes (arrows, tags, end boxes, subtitle zone)

def arrow(x0, y0, x1, y1, label='', w=6):
    if CLEAN:
        return ''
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
    if CLEAN:
        return ''
    w = len(text) * size * 0.62 + 30
    return (f'<rect x="{x - w/2:.0f}" y="{y - size*0.85:.0f}" width="{w:.0f}" height="{size*1.35:.0f}" rx="{size*0.6:.0f}" fill="{NOTE}"></rect>'
            f'<text x="{x:.0f}" y="{y + size*0.25:.0f}" text-anchor="middle" font-family="EP Thai Bold, sans-serif" font-size="{size}" fill="#ffffff">{text}</text>')

def endbox(x, y, w, label='เฟรมจบ'):
    if CLEAN:
        return ''
    h = w * 9 / 16
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" fill="none" stroke="{NOTE}" stroke-width="6" stroke-dasharray="22 14"></rect>'
            + tag(x + 90, y + 34, label, 26))

def subzone():
    if CLEAN:
        return ''
    return ('<rect x="0" y="700" width="1920" height="380" fill="#0c1026" opacity="0.28"></rect>'
            '<line x1="0" x2="1920" y1="700" y2="700" stroke="#ffffff" stroke-width="3" stroke-dasharray="12 10" opacity="0.55"></line>'
            '<text x="1890" y="735" text-anchor="end" font-family="EP Thai, sans-serif" font-size="26" fill="#ffffff" opacity="0.75">เขตซับ 4 บรรทัด</text>')

def frame(world, cam, notes='', dialogue=False):
    x, y, w = cam
    h = w * 9 / 16
    k = 1920 / w     # camera = a plain transform (a nested <svg> viewport breaks the tiled grain filters)
    rig.CAMS.append((x, y, w))
    view = f'<g transform="scale({k:.5f}) translate({-x} {-y})">{world}</g>'
    return view + (subzone() if dialogue else '') + notes


def face(cid, feet, sc):
    return feet - GROUND.get(cid, 566) * sc + FACE[cid] * sc

def cam(cx, fy, w, at=0.4):
    """Crop of width w centred on x=cx with the face line fy at `at` of the frame height."""
    return (round(cx - w / 2), round(fy - at * w * 9 / 16), w)

def item(pm, x, y, s, filt=True):
    """A prop (cm units, origin bottom centre) in world space at character scale s."""
    f = ' filter="url(#gouacheFine)"' if filt else ''
    return f'<g{f} transform="translate({x:.1f} {y:.1f}) scale({pr.K * s:.3f})">{pm}</g>'

def shadow(x, y, rx, op=0.4):
    return f'<ellipse cx="{x+8:.0f}" cy="{y+4:.0f}" rx="{rx:.0f}" ry="{max(6, rx*0.12):.0f}" fill="#1d1424" opacity="{op}" filter="url(#soft)"></ellipse>'

def cat(x, feet, s=1.0, expr='base', look=0.0, gaze=0.0, box=False):
    """Delta (the approved sitting front view). box=True: sitting in the cardboard cat box."""
    ch.VIEW.update(expr=expr, look=look, gaze=gaze)
    d = ch.delta()
    ch.VIEW.update(expr='base', look=0.0, gaze=0.0)
    if not box:
        if rig.ON:
            return shadow(x, feet, 34 * s) + rig.register('dt', f'translate({x} {feet}) scale({s})', 0, {'base': d}, kind='cat')
        return shadow(x, feet, 34 * s) + f'<g transform="translate({x} {feet}) scale({s})">{d}</g>'
    back, front = pr.catbox(parts=True)
    k = pr.K * s * 0.8
    return (shadow(x, feet, 48 * k * 0.7) + f'<g filter="url(#gouacheFine)" transform="translate({x} {feet}) scale({k:.3f})">{back}</g>'
            + f'<g transform="translate({x - 11*s:.1f} {feet - 6*k:.1f}) scale({s})">{d}</g>'
            + f'<g filter="url(#gouacheFine)" transform="translate({x} {feet}) scale({k:.3f})">{front}</g>')

def zzz(x, y, s=1.0):
    return ''.join(f'<text x="{x + i*24*s:.0f}" y="{y - i*28*s:.0f}" font-family="EP Pinyin, sans-serif" font-size="{(26 + i*9)*s:.0f}" fill="#f4ece2" opacity="0.85">z</text>' for i in range(3))

# ---------------------------------------------------------------- locations
def living(people='', under=False, front=''):
    """ENV-02 living room. under=True: the five numbered gifts under the tree (S04 state)."""
    g = ''
    if under:
        for n, dx, dy in ((3, -125, -40), (4, 150, -34), (1, -60, 0), (2, 35, 6), (5, 150, 12)):
            m, w, h = pr.gift(n)
            g += shadow(1560 + dx, 782 + dy, w * pr.K * 0.35) + item(m, 1560 + dx, 782 + dy, 1.0)
    return lv.scene() + g + people + front

def bedroom(people=''):
    return bd.scene() + people

def low_table(x0=260, x1=1660, top=800):
    """Low wooden coffee table with a pink runner (S07 cake time); hides the seated cast below the waist."""
    n = (x1 - x0 - 500) // 20
    fringe = f'M{x0+250} {top+154} ' + ''.join(f'L{x0+250+i*20+10} {top+168} L{x0+250+(i+1)*20} {top+154} ' for i in range(n)) + 'Z'
    out = (f'<path d="M{x0} {top} L{x1} {top} L{x1+30} {top+34} L{x0-30} {top+34} Z" fill="#7d553d"></path>'
           f'<rect x="{x0-30}" y="{top+34}" width="{x1-x0+60}" height="{1080-top}" fill="#5a3c2c"></rect>'
           f'<rect x="{x0-30}" y="{top+34}" width="{x1-x0+60}" height="14" fill="#6e4a36"></rect>'
           f'<path d="M{x0+260} {top} L{x1-260} {top} L{x1-250} {top+34} L{x0+250} {top+34} Z" fill="#e8a7b4"></path>'
           f'<rect x="{x0+250}" y="{top+34}" width="{x1-x0-500}" height="120" fill="#e8a7b4"></rect>'
           f'<path d="{fringe}" fill="#e8a7b4"></path>'
           f'<rect x="{x0+250}" y="{top+136}" width="{x1-x0-500}" height="7" fill="#b8232f"></rect>'
           f'<rect x="{x0+250}" y="{top+34}" width="{x1-x0-500}" height="10" fill="#c98b9c"></rect>')
    return f'<g filter="url(#gouacheFine)">{out}</g>'

# ---------------------------------------------------------------- motion graphics (frame space 1920x1080; every one animates in)
CREAM, INK, PINKT, PURP, BURG = '#fbf2ea', '#2a1f3a', '#c9537a', '#6f5aa8', '#8e2a3a'

def card(x, y, w, h, inner='', fill=CREAM, rx=28, op=1.0):
    return (f'<g opacity="{op}"><rect x="{x+8}" y="{y+12}" width="{w}" height="{h}" rx="{rx}" fill="#120c1c" opacity="0.35" filter="url(#soft)"></rect>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"></rect>{inner}</g>')

def T(x, y, size, text, fill=INK, fam='EP Thai', anchor='middle'):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-family="{fam}, sans-serif" font-size="{size}" fill="{fill}">{text}</text>'

def icon(pm, x, y, s):
    """A prop (cm, origin bottom centre) drawn at frame position x, y; s = px per cm."""
    return f'<g filter="url(#gouacheFine)" transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">{pm}</g>'

def vocab_tile(x, y, w, h, v, pic=None, hi=False, dim=False):
    """Vocabulary card: picture, Hanzi (purple), pinyin (pink), Thai reading, Thai meaning. pic = (markup, w_cm, h_cm)."""
    inner = ''
    if pic is not None:
        pm, pw, ph = pic
        s = min(w * 0.6 / pw, h * 0.34 / ph)
        inner += icon(pm, x + w / 2, y + h * 0.42, s)
    inner += T(x + w/2, y + h*0.6, round(h*0.13), v['hanzi'], PURP, 'EP Hanzi')
    inner += T(x + w/2, y + h*0.71, round(h*0.068), v['pinyin'], PINKT, 'EP Pinyin')
    inner += T(x + w/2, y + h*0.81, round(h*0.058), v['thai_phonetic'], '#7b6a9a')
    inner += T(x + w/2, y + h*0.92, round(h*0.066), v['thai'], INK, 'EP Thai Bold')
    st = f'<rect x="{x-7}" y="{y-7}" width="{w+14}" height="{h+14}" rx="34" fill="none" stroke="#f2c46d" stroke-width="8"></rect>' if hi else ''
    return st + card(x, y, w, h, inner, op=0.45 if dim else 1.0)

def loc(text, sub=''):
    """Location title pill (top left), slides in at every new place."""
    w = len(text) * 31 + (len(sub) * 17 + 36 if sub else 0) + 64
    return (f'<rect x="48" y="44" width="{w}" height="66" rx="33" fill="#1d1630" opacity="0.84"></rect>'
            f'<rect x="48" y="44" width="14" height="66" rx="7" fill="#e8a7b4"></rect>'
            + T(80, 89, 34, text, CREAM, 'EP Thai Bold', 'start') + (T(80 + len(text) * 31 + 28, 89, 28, sub, '#c9b6ff', 'EP Hanzi', 'start') if sub else ''))

def label(x, y, text, fill='#f2c46d', ink='#2a1f3a', size=40):
    w = len(text) * size * 0.62 + 60
    return (f'<rect x="{x - w/2:.0f}" y="{y - size:.0f}" width="{w:.0f}" height="{size*1.5:.0f}" rx="{size*0.75:.0f}" fill="{fill}"></rect>'
            + T(x, y + size*0.22, size, text, ink, 'EP Thai Bold'))

def num_tile(x, y, s, hz, py, n=None, hi=False):
    fill = '#f2c46d' if hi else CREAM
    inner = T(x + s/2, y + s*0.6, round(s*0.5), hz, BURG if hi else PURP, 'EP Hanzi') + T(x + s/2, y + s*0.86, round(s*0.16), py, PINKT, 'EP Pinyin')
    if n is not None:
        inner += T(x + s*0.17, y + s*0.22, round(s*0.15), str(n), '#7b6a9a', 'EP Pinyin')
    return card(x, y, s, s, inner, fill, rx=round(s*0.16))

def quiz(no, q, opts, answer=None, timer=None, x=980, y=96, w=880):
    """Quiz card: question + A/B/C; timer = seconds left on the bar; answer reveals the right choice."""
    h = 580
    inner = (f'<rect x="{x+36}" y="{y+30}" width="190" height="52" rx="26" fill="{PURP}"></rect>' + T(x + 131, y + 67, 30, f'Quiz {no:02d}', '#ffffff', 'EP Pinyin'))
    inner += T(x + w/2, y + 150, 50, q['hanzi'], PURP, 'EP Hanzi') + T(x + w/2, y + 198, 28, q['pinyin'], PINKT, 'EP Pinyin')
    inner += T(x + w/2, y + 238, 26, q['thai'], INK, 'EP Thai')
    for i, (k, v) in enumerate(opts.items()):
        yy = y + 268 + i * 86
        right = answer == k
        dim = answer is not None and not right
        f = '#2d6a52' if right else ('#ece4da' if dim else '#efe2f2')
        ink = '#ffffff' if right else ('#a89cb0' if dim else INK)
        inner += f'<rect x="{x+60}" y="{yy}" width="{w-120}" height="68" rx="34" fill="{f}"></rect>'
        inner += f'<circle cx="{x+102}" cy="{yy+34}" r="24" fill="{"#ffffff" if right else (PURP if not dim else "#c9bfd2")}"></circle>' + T(x+102, yy+44, 28, k, '#2d6a52' if right else '#ffffff', 'EP Thai Bold')
        inner += T(x + 150, yy + 47, 36, v, ink, 'EP Hanzi', 'start')
        if right:
            inner += T(x + w - 96, yy + 46, 30, 'ถูกต้อง', '#ffffff', 'EP Thai Bold', 'end')
    if timer is not None:
        inner += (f'<rect x="{x+60}" y="{y+h-32}" width="{w-120}" height="12" rx="6" fill="#e3d8e6"></rect>'
                  f'<rect x="{x+60}" y="{y+h-32}" width="{(w-120)*timer/5:.0f}" height="12" rx="6" fill="#e8a7b4"></rect>'
                  + T(x + w - 60, y + h - 46, 26, f'นับถอยหลัง {timer} วินาที', '#7b6a9a', 'EP Thai Bold', 'end'))
    return card(x, y, w, h, inner)

def flash(op=0.85):
    return f'<rect width="1920" height="1080" fill="#ffffff" opacity="{op}"></rect>'

def photo(inner_frame, tilt=-2.5):
    """Freeze frame: the shot shrinks into a white-bordered printed photo, tilted, on a dark warm blur."""
    return (f'<rect width="1920" height="1080" fill="#1d1424" opacity="0.6"></rect>'
            f'<g transform="rotate({tilt} 960 470)"><rect x="300" y="60" width="1320" height="860" fill="#120c1c" opacity="0.4" filter="url(#soft)"></rect>'
            f'<rect x="290" y="44" width="1340" height="880" fill="#fbf7f0"></rect>'
            f'<g transform="translate(330 84) scale(0.6875)"><g clip-path="url(#frameClip)">{inner_frame}</g></g>'
            + T(960, 900, 34, '圣诞快乐 · 2026', '#8e2a3a', 'EP Hanzi') + '</g>')

def timed(start, shots):
    """Fill start/end from a scene start time and each shot's 'dur' (seconds)."""
    m, s = start.split(':'); t = int(m) * 60 + int(s)
    for sh in shots:
        sh['start'] = f'{t // 60:02d}:{t % 60:02d}'; t += sh.pop('dur')
        sh['end'] = f'{t // 60:02d}:{t % 60:02d}'
    return shots

def blur(m, strong=True, dim=0.92):
    """Depth-of-field blur is no longer used (user, Phase 05 review): everyone stays sharp. Kept as a no-op
    so the scene scripts' focus= arguments still work; the speaker is shown by framing and the camera only."""
    return m

def veil(m, op=0.28):
    """Behind a motion-graphic card: the scene stays sharp (no blur), just a soft warm dim so the card reads."""
    return m + f'<rect width="1920" height="1080" fill="#3a2630" opacity="{op}"></rect>'
