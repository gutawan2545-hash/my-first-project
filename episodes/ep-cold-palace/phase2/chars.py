# Approved Phase 01 characters (front view only), placed into scenes at true height.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'phase1'))
import build as B, cat as CAT, body as BODY
from parts import G, P, S
import world

# head-top / feet in drawing units, and real height in metres
SPEC = {'lin': (-70, 452, 1.62), 'emp': (-62, 504, 1.78), 'eun': (-48, 476, 1.66), 'tao': (-68, 428, 1.52)}

ANIM = False   # set by phase3/anim.py: each figure carries blink / talk variants

def fig(ch, look='A', expr='neutral', tilt=0, exo=None, prop=''):
    if not ANIM:
        return B.person(ch, 'F', look, expr, tilt, exo) + prop
    import parts
    base = dict(parts.EXPR[expr]); base.update(B.EXO.get(ch, {}).get(expr) or {}); base.update(exo or {})
    blink = dict(base); blink['eye'] = dict(closed='relax'); blink['eyeR'] = dict(closed='relax')
    talk_m = 'open' if base.get('mo') not in ('O', 'grin', 'open') else 'gasp'
    talk = dict(base); talk['mo'] = talk_m
    tb = dict(blink); tb['mo'] = talk_m
    v = lambda o: B.person(ch, 'F', look, expr, tilt, o)
    return (f'<g class="actor" data-ch="{ch}"><g class="v0">{v(base)}</g><g class="v1" display="none">{v(blink)}</g>'
            f'<g class="v2" display="none">{v(talk)}</g><g class="v3" display="none">{v(tb)}</g></g>' + prop)

def put(cam, ch, X, Z, look='A', expr='neutral', tilt=0, exo=None, prop='', Y=0.0):
    top, feet, h = SPEC[ch]
    return world.place(cam, fig(ch, look, expr, tilt, exo, prop), X, Z, h, feet - top, feet, Y)

def put_cat(cam, X, Z, kind='smug', Y=0.0):
    # sitting cat is about 0.30 m tall, well under knee height
    svg = CAT.sit_front(kind)
    return world.place(cam, svg, X, Z, 0.30, 256, 170, Y)

def at(svg, x, y, s):
    return f'<g transform="translate({x},{y}) scale({s})">{svg}</g>'

# ---------------------------------------------------------------- props held at the clasped hands (y ~ 192 in body units)
def prop_scroll(open_=False):
    if open_:
        return (P('M -46,170 L 46,170 L 46,226 L -46,226 Z', '#f3e6c4') + P('M -50,166 L -42,166 L -42,230 L -50,230 Z', '#8a5a3a')
                + P('M 42,166 L 50,166 L 50,230 L 42,230 Z', '#8a5a3a') + S('M -30,184 L 30,184 M -30,196 L 26,196 M -30,208 L 20,208', '#b08a5a', 2)
                + P('M -6,214 L 6,214 L 6,224 L -6,224 Z', '#c9443a'))
    return P('M -34,180 L 34,180 L 34,198 L -34,198 Z', '#f0dcae') + P('M -38,176 L -30,176 L -30,202 L -38,202 Z', '#8a5a3a') + P('M 30,176 L 38,176 L 38,202 L 30,202 Z', '#8a5a3a')

def prop_teacup():
    return (P('M -12,180 L 12,180 L 9,196 L -9,196 Z', '#e8f1ec') + P('M 2,180 L 12,180 L 9,196 L 1,196 Z', '#bcd3c8')
            + P('M -12,180 C -6,177 6,177 12,180 C 6,183 -6,183 -12,180 Z', '#9fbf8a') + S('M -10,186 L 10,186', '#5f8f80', 1.2))

def prop_broom():
    return S('M 26,60 L 6,300', '#9a7a52', 4) + P('M -10,296 L 22,296 L 36,370 L -26,370 Z', '#c9b27a') + S('M -6,310 L -16,366 M 6,310 L 4,368 M 16,310 L 24,366', '#a8905a', 1.5)

def prop_brush():
    return S('M 8,188 L 34,120', '#5a3a2a', 3) + P('M 34,120 L 38,108 L 31,116 Z', '#1a1418')

def prop_rope_end():
    return '<circle cx="-30" cy="196" r="10" fill="none" stroke="#b08a5c" stroke-width="3"/>'

def prop_fishfood():
    return P('M -14,182 C -14,198 14,198 14,182 Z', '#e9e1d2') + '<circle cx="-4" cy="184" r="2" fill="#c98a5a"/><circle cx="4" cy="185" r="2" fill="#c98a5a"/>'

def prop_snack():
    return P('M -18,190 L 18,190 L 14,198 L -14,198 Z', '#dfeee6') + '<circle cx="-6" cy="186" r="5" fill="#f4d6dc"/><circle cx="6" cy="186" r="5" fill="#e9e1d2"/>'

# ---------------------------------------------------------------- seated (upper body + drape over a seat)
def seated(ch, look='A', expr='neutral', tilt=0, exo=None, prop='', drape=None):
    """upper body only (clipped above the hips) with the robe falling over the knees; feet near y 300."""
    import parts
    cid = parts.uid('seat')
    up = fig(ch, look, expr, tilt, exo, '')
    col = drape or {'A': '#a7b8ca', 'B': '#9a8e7e', 'C': '#b9dccb'}.get(look, '#a7b8ca')
    if ch == 'tao':
        col = drape or '#b8c4a8'
    lap = (P('M -46,170 C -70,190 -78,240 -74,290 L 74,290 C 78,240 70,190 46,170 Z', col)
           + P('M 20,172 C 50,190 66,240 74,290 L 40,290 C 40,240 34,200 20,172 Z', '#00000022')
           + P('M -36,286 C -36,300 -6,300 -6,288 Z', '#4f5d70') + P('M 6,288 C 6,300 36,300 36,286 Z', '#4f5d70'))
    return (f'<clipPath id="{cid}"><path d="M -200,-200 L 200,-200 L 200,176 L -200,176 Z"/></clipPath>'
            + lap + f'<g clip-path="url(#{cid})">{up}</g>' + prop)

def put_seated(cam, ch, X, Z, Y=0.45, **kw):
    top, feet, h = SPEC[ch]
    svg = seated(ch, **kw)
    return world.place(cam, svg, X, Z, h, feet - top, 296, Y)

# ---------------------------------------------------------------- extras: other concubines and palace workers (recoloured from approved bodies)
def concubine(variant=0, expr='happy', tilt=0):
    cols = [('#bccad8', '#e9b7c4'), ('#bccad8', '#d9c2ea'), ('#bccad8', '#f2c7a8')][variant]
    svg = fig('lin', 'A', expr, tilt)
    swaps = {'#bccad8': cols[1], '#d9e3ec': '#fbe4ea' if variant == 0 else ('#ece0f6' if variant == 1 else '#fbe2d2'),
             '#93a6ba': '#c98a9e' if variant == 0 else ('#a98ac4' if variant == 1 else '#d49a7e'),
             '#a7b8ca': '#d9a0b2' if variant == 0 else ('#bba2d6' if variant == 1 else '#e6b394'),
             '#c5d2df': '#f0c6d2' if variant == 0 else ('#d6c4ea' if variant == 1 else '#f4d0b8')}
    for a, b in swaps.items():
        svg = svg.replace(a, b)
    return svg

def worker(variant=0, expr='neutral'):
    svg = fig('eun', 'A', expr, 0)
    sw = [{'#5d4262': '#5a6a7e', '#7a5c7f': '#76869a', '#45304a': '#45526a', '#e7d8b0': '#5a6a7e', '#1c1a22': '#3a3a40'},
          {'#5d4262': '#7a6a52', '#7a5c7f': '#94836a', '#45304a': '#5e503e', '#e7d8b0': '#7a6a52', '#1c1a22': '#4a3e34'}][variant]
    for a, b in sw.items():
        svg = svg.replace(a, b)
    return svg

def put_svg(cam, svg, ch, X, Z, Y=0.0):
    top, feet, h = SPEC[ch]
    return world.place(cam, svg, X, Z, h, feet - top, feet, Y)
