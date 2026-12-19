"""PR-CAROUSEL: the ENV-01 vintage carousel as a separable, spinning set piece (Phase 04 sheet 4).

Same look as the carousel in the approved park (burgundy + cream canopy, gold bulbs, cream / pink / lavender
horses), rebuilt around its own origin (deck centre = 0,0, scene units at park scale) and split into layers:
  back      inner mirror wall (static)
  floor     deck top with turning floor boards
  riders_b  horses + poles on the far half of the ring (dimmer, smaller, behind the column)
  column    centre column (static)
  riders_f  horses + poles on the near half
  skirt     deck front rim with chasing bulbs
  canopy    turning striped roof + valance, static gold band with chasing bulbs, spire
carousel(theta, chase) -> dict of layer markup. theta is the ring angle in radians. 9 horses in a cream /
pink / lavender cycle, 12 roof stripes, 12 valance scallops and a bob that depends only on the angle, so the
whole picture repeats exactly every 120 degrees: a seamless loop needs only that much turn.
"""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from env_living import P, rect, glow  # noqa: E402
from env_park import horse, BURG, BURG_D, CREAM, CREAM_D, GOLD  # noqa: E402

R, BAND, ROOF, RH = 300, -270, -400, 228
ORDER = ['back', 'floor', 'riders_b', 'column', 'riders_f', 'skirt', 'canopy']
N = 9
HORSES = [(CREAM, CREAM_D), ('#e8a7b4', '#c27f92'), ('#b9a6d6', '#9c88bf')] * 3

def mix(a, b, t):
    a, b = [int(a[i:i+2], 16) for i in (1, 3, 5)], [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))

def bulb(x, y, r, on):
    c = '#fff1dc' if on else '#c9a07a'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"></circle>' + (glow(round(x), round(y), r * 4, 0.6, 'bulbGlow') if on else '')

def _front_spans(theta, n):
    """Angular spans of n equal stripes that face the camera, as (x0, x1, k) on a unit circle."""
    step = 2 * math.pi / n
    out = []
    for k in range(-n, 2 * n):
        a0, a1 = theta + k * step, theta + (k + 1) * step
        a0, a1 = max(a0, -math.pi / 2), min(a1, math.pi / 2)
        if a1 > a0:
            out.append((math.sin(a0), math.sin(a1), k % n))
    return out

def rider(i, theta):
    a = theta + i * 2 * math.pi / N
    z = math.cos(a)                       # +1 nearest the camera
    x = RH * math.sin(a)
    bob = 16 * math.sin(3 * a)
    y = -128 + bob + z * 10
    s = 1.18 + 0.12 * z
    sx = 0.42 + 0.58 * abs(z)
    flip = z >= 0                          # ring turns so the near half travels left
    c, cs = HORSES[i]
    dim = max(0.0, -z) * 0.45
    c, cs = mix(c, '#3a2a3e', dim), mix(cs, '#2c2032', dim)
    pole_c, pole_l = mix(GOLD, '#3a2a3e', dim), mix('#e6c07a', '#3a2a3e', dim)
    foot = z * 20
    out = rect(round(x - 4, 1), BAND + 40, 8, round(foot - BAND - 40, 1), pole_c) + rect(round(x - 2, 1), BAND + 40, 3, round(foot - BAND - 40, 1), pole_l)
    out += f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.3f} 1) translate({-x:.1f} {-y:.1f})">{horse(x, y, c, cs, flip, s)}</g>'
    return z, out

def carousel(theta=0.0, chase=0):
    L = {}
    out = rect(-R + 30, BAND + 40, 2 * R - 60, -BAND - 40, '#3a2a3e')
    for k in range(7):
        px = -R + 50 + k * 80
        out += rect(px, BAND + 60, 56, 130, '#6a5a86', ' rx="26"') + rect(px + 8, BAND + 70, 40, 110, '#8a7ab0', ' rx="20" opacity="0.7"')
    L['back'] = out
    out = f'<ellipse cx="0" cy="0" rx="{R}" ry="26" fill="#9a7460"></ellipse>'
    for k in range(12):                                                    # turning floor boards
        a = theta + k * math.pi / 6
        out += f'<path d="M0 0 L{R * 0.98 * math.sin(a):.1f} {26 * 0.98 * math.cos(a):.1f}" stroke="#86624f" stroke-width="3"></path>'
    out += f'<ellipse cx="0" cy="0" rx="70" ry="8" fill="#86624f"></ellipse>'
    L['floor'] = out
    riders = sorted((rider(i, theta) for i in range(N)), key=lambda t: t[0])
    L['riders_b'] = ''.join(o for z, o in riders if z < 0)
    L['riders_f'] = ''.join(o for z, o in riders if z >= 0)
    out = rect(-46, BAND + 30, 92, -BAND - 30, CREAM) + rect(18, BAND + 30, 28, -BAND - 30, CREAM_D)
    for y in (BAND + 70, BAND + 150, BAND + 230):
        out += rect(-30, y, 60, 50, '#e8a7b4', ' rx="8"') + rect(-22, y + 8, 44, 34, '#f6dfc4', ' rx="6" opacity="0.8"')
    L['column'] = out
    out = P(f'M{-R} 0 L{-R} 40 C{-R*0.6} 82 {R*0.6} 82 {R} 40 L{R} 0 C{R*0.6} 42 {-R*0.6} 42 {-R} 0 Z', BURG)
    for k in range(13):
        t = k / 12; x = -R + 2 * R * t; y = 30 + 40 * 4 * t * (1 - t) * 0.9
        out += bulb(x, y, 4, (k + chase) % 3 != 0)
    out += P(f'M{-R} 40 C{-R*0.6} 82 {R*0.6} 82 {R} 40 L{R} 48 C{R*0.6} 90 {-R*0.6} 90 {-R} 48 Z', GOLD)
    L['skirt'] = out
    Rc = R + 20
    out = ''
    for s0, s1, k in _front_spans(theta, 12):                              # turning striped roof
        out += P(f'M0 {ROOF} L{Rc * s0:.1f} {BAND} L{Rc * s1:.1f} {BAND} Z', BURG if k % 2 else CREAM)
    out += P(f'M0 {ROOF} L{Rc} {BAND} L{R*0.55:.0f} {BAND} Z', '#000', ' opacity="0.12"')
    out += P(f'M0 {ROOF} L{-Rc} {BAND} L{-R + 40} {BAND} Z', '#fff', ' opacity="0.08"')
    out += P(f'M0 {ROOF-4} L-120 {ROOF+48} C-60 {ROOF+40} 60 {ROOF+44} 120 {ROOF+48} Z', '#eef1f6')
    out += rect(-3, ROOF - 60, 6, 60, GOLD) + f'<circle cx="0" cy="{ROOF-64}" r="13" fill="{GOLD}"></circle>'
    fx = 33 * math.cos(theta * 6)                                          # little pennant flutters with the turn
    out += P(f'M3 {ROOF-112} L{3 + fx:.1f} {ROOF-102} L3 {ROOF-92} Z', '#e8a7b4') + rect(-1.5, ROOF - 112, 3, 50, GOLD)
    out += rect(-Rc, BAND, 2 * Rc, 40, GOLD) + rect(-Rc + 6, BAND + 6, 2 * Rc - 12, 28, BURG_D)
    for k in range(15):
        out += bulb(-R - 4 + k * (2 * R + 8) / 14, BAND + 20, 5, (k + chase) % 3 != 0)
    for s0, s1, k in _front_spans(theta, 12):                              # turning valance scallops
        x0, x1 = Rc * s0, Rc * s1
        out += P(f'M{x0:.1f} {BAND+40} L{x1:.1f} {BAND+40} C{x1:.1f} {BAND+62} {x0:.1f} {BAND+62} {x0:.1f} {BAND+40} Z', CREAM if k % 2 else '#e8a7b4')
    L['canopy'] = out
    return L

def assembled(theta=0.0, chase=0, glow_on=True):
    L = carousel(theta, chase)
    halo = glow(0, -170, 420, 0.5, 'lampGlow') if glow_on else ''
    return (f'<ellipse cx="20" cy="56" rx="{R+30}" ry="34" fill="#0b1020" opacity="0.45" filter="url(#soft)"></ellipse>' + halo
            + ''.join(L[k] for k in ORDER))
