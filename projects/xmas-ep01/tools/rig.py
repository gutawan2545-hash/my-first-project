"""Phase 06 motion rig: cut every character of a shot into moving pieces without redrawing anything.

When SB_RIG=1, sb_engine.put()/cat() do not draw the figure into the world; they leave a placeholder §R<n>§
and register an instance here with the figure variants the renderer needs:
  base   the figure as approved (expression, look, outfit)
  noarm  the same figure with both arms taken out (what lies under the arms: torso, hair, coat)
  blink  eyes closed (skipped when the expression already has closed eyes)
  rest/a/e/o  lip-sync mouths (only for the characters who speak in the shot)
tools/storyboard.py (SB_RIG=1) writes one JSON per shot (public/rig/src/<shot>.json) and the job list
(src/generated/rig_jobs.ts). The RigW / RigM compositions render the jobs (plate without the cast, the world with
one character, masks); tools/rig_post.py cuts the sprites. The Animatic composition moves the sprites:
breathing, a little sway, head turns and nods, arm swings and talking gestures, blinks and lip-sync.

Pieces (figure units, 400-wide box): head = y < 266 (pivot at the neck 200,270); body = y > 252 without the
arms; arms = the visible sleeve + cuff + hand (pivot at the shoulder). Props held in a hand lock that arm.
"""
import os, re
import characters as ch

ON = os.environ.get('SB_RIG') == '1'
INST = []       # instances of the shot being built
SPEAK = set()   # cids that speak in the shot being built (set by storyboard.py before the build)
CAMS = []       # camera of every frame() call during the build
WALK = {}       # cid -> walk-in spec for the shot being built (set by storyboard.py); walkers get no baked shadow

# Xiaoyue's approved file: her arm paths (sleeves, cuffs, hands; the sleeve-edge line is split in two)
XY_EDGE = 'M150 282 C147 300 146 322 146 352 M250 282 C253 300 254 322 254 352'
XY_EDGE_L, XY_EDGE_R = 'M150 282 C147 300 146 322 146 352', 'M250 282 C253 300 254 322 254 352'
XY_ARM_D = {
    'M121 330 C120 344 120 355 119 365 C111 371 112 393 130 397 C147 399 153 386 146 370 C144 360 143 346 143 334 Z',
    'M 279 330 C 280 344 280 355 281 365 C 289 371 288 393 270 397 C 253 399 247 386 254 370 C 256 360 257 346 257 334 Z',
    'M158 280 C136 284 121 300 116 330 C114 346 115 358 117 368 L146 368 C146 350 145 330 146 302 C148 294 152 286 158 284 Z',
    'M 242 280 C 264 284 279 300 284 330 C 286 346 285 358 283 368 L 254 368 C 254 350 255 330 254 302 C 252 294 248 286 242 284 Z',
    'M116 358 L146 358 L146 372 L116 372 Z', 'M 284 358 L 254 358 L 254 372 L 284 372 Z', XY_EDGE_L, XY_EDGE_R}

def xy_tag(svg):
    m = re.search(r'<path d="' + re.escape(XY_EDGE) + r'"([^>]*)></path>', svg)
    if m:
        a = m.group(1)
        svg = svg.replace(m.group(0), f'<path d="{XY_EDGE_L}"{a}></path><path d="{XY_EDGE_R}"{a}></path>', 1)
    return ch.tag_arms(svg, XY_ARM_D)

def group_span(svg, i):
    """[i, j) of the <g> element that starts at i."""
    depth = 0
    for m in re.finditer(r'<g\b[^>]*>|</g>', svg[i:]):
        depth += 1 if m.group(0) != '</g>' else -1
        if depth == 0:
            return i, i + m.end()
    raise ValueError('unclosed g')

def xy_blink(svg, pid):
    """Xiaoyue: swap her two eyes for closed lids, keep her brows (whatever the expression)."""
    i = svg.index('<g id="eyes"'); i, j = group_span(svg, i)
    grp = svg[i:j]
    brows = ''.join(re.findall(r'<path d="[^"]*" fill="none" stroke="#3a2a24"[^>]*></path>', grp))
    ch.VIEW['blink'] = True
    eyes = ch.eyes(pid, scale=1.15, flick=True, lid=3.4, dy=8)
    ch.VIEW['blink'] = False
    return svg[:i] + f'<g id="eyes" data-layer="Eyes">{eyes}{brows}</g>' + svg[j:]

def xy_mouth(svg, expr, kind):
    from expression_sheet import XY_MOUTH
    old = XY_MOUTH if expr == 'base' else ch._mouth(ch.EXPRS[expr][6], '#c9535a')
    assert old in svg, expr
    return svg.replace(old, ch.viseme(kind, '#c9535a'), 1)

# pivots and cut lines (figure units)
NECK = (200, 270)
SHOULDER = {'xy': 150, 'mm': 158, 'bb': 152, 'gg': 150, 'dd': 160, 'cl': 154}   # x of the left shoulder pivot
SHOULDER_Y = 286
BEHIND = {'bb', 'gg', 'dd', 'cl'}      # sleeves drawn behind the torso (arms go under the body layer)

def eye_mouth(look):
    """Regions (figure units) that the blink / mouth variants replace: (eyes ellipse, mouth ellipse)."""
    ex, mx = ch.SHIFT['eyes'] * look, ch.SHIFT['mouth'] * look
    return (200 + ex, 204, 60, 16), (200 + mx, 245, 22, 14)

def register(cid, place, ground, variants, look=0.0, locks=(), expr='base', kind='human', out=False, shadow=None):
    """shadow = (cx, cy, rx, ry, colour) in world units when the shadow is not baked into the plate (it moves)."""
    iid = len(INST)
    INST.append(dict(iid=iid, cid=cid, place=place, ground=ground, variants=variants, look=look,
                     locks=sorted(set(locks)), expr=expr, kind=kind, out=out, shadow=shadow,
                     walk=WALK.get(cid) if kind == 'human' else None))
    return f'§R{iid}§'
