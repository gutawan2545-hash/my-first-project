"""Phase 04 props library (cut-out, 2–3 flat tones per part, no outlines, gouacheFine texture when placed).

Every prop is drawn in CENTIMETRES with its origin at the bottom-centre (y up = negative), so the same
markup works on a detail sheet (scaled up) and in a scene at true size next to the cast:
    K = 4.6 character units per cm. A literal 3.4 (Xiaoyue ≈ 540 units ≈ 158 cm) makes hand props unreadably small
    next to 2.9-head bodies, so props are drawn about 1.35x their real size, as is usual for this kind of cartoon.
Each function returns (markup, width_cm, height_cm).

Sheet 1 (story gifts): PR-PHONE-NEW, PR-PHONE-BOX (closed / opened with the soap), PR-SOAP, PR-LIPSTICK,
PR-BEAR, PR-DRILL (the 1000-baht one and the 500-baht one Xiaoyue buys), PR-SOCKS.
"""
import math

K = 4.6
BURG, BURG_D, CREAM, CREAM_D, GOLD, GOLD_L = '#8e2a3a', '#6e1f2c', '#f4ece2', '#d9cdb8', '#c99a4a', '#e6c07a'
RED, RED_D, GREEN, GREEN_D = '#b8232f', '#951b26', '#2d6a52', '#245744'
PINK, PINK_L, PINK_D = '#e8a7b4', '#f4c2cc', '#c98b9c'

def P(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}"{extra}></path>'

def R(x, y, w, h, fill, rx=0, extra=''):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}"{extra}></rect>'

def C(x, y, r, fill, extra=''):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}"{extra}></circle>'

def E(x, y, rx, ry, fill, extra=''):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{fill}"{extra}></ellipse>'

def twinkle(x, y, s, c='#fff6ea', op=0.95):
    k = s * 0.14
    return P(f'M{x} {y-s} C{x+k} {y-k} {x+k} {y-k} {x+s} {y} C{x+k} {y+k} {x+k} {y+k} {x} {y+s} '
             f'C{x-k} {y+k} {x-k} {y+k} {x-s} {y} C{x-k} {y-k} {x-k} {y-k} {x} {y-s} Z', c, f' opacity="{op}"')

def box3d(x0, y0, w, h, d, front, top, side):
    """Front face at (x0,y0,w,h); top + right faces drawn with an oblique depth d (cm)."""
    dx, dy = d * 0.45, -d * 0.32
    return (P(f'M{x0} {y0} L{x0+dx} {y0+dy} L{x0+w+dx} {y0+dy} L{x0+w} {y0} Z', top)
            + P(f'M{x0+w} {y0} L{x0+w+dx} {y0+dy} L{x0+w+dx} {y0+h+dy} L{x0+w} {y0+h} Z', side)
            + R(x0, y0, w, h, front))

# ------------------------------------------------------------------ PR-PHONE-NEW
def phone_new(dream=False):
    w, h = 7.6, 15.6
    out = ''
    if dream:   # imagination halo (S01 / S05)
        out += E(0, -h / 2, 9, 11, 'url(#propHalo)')
        for x, y, s in ((-6.5, -14, 1.3), (6.2, -11, 1.0), (5.4, -2.6, 0.8), (-5.8, -4, 0.9), (0.5, -18.2, 0.7)):
            out += twinkle(x, y, s)
    out += R(-w / 2, -h, w, h, '#b9a6d6', 1.1) + R(w / 2 - 0.9, -h + 0.6, 0.9, h - 1.2, '#9c88bf', 0.4)
    out += R(-w / 2 - 0.18, -h + 3.2, 0.25, 1.6, '#9c88bf', 0.1) + R(-w / 2 - 0.18, -h + 5.3, 0.25, 1.6, '#9c88bf', 0.1)
    out += R(-w / 2 + 0.38, -h + 0.38, w - 0.76, h - 0.76, 'url(#phoneScreen)', 0.85)
    out += C(-1.4, -h + 6.2, 2.3, '#e8a7b4', ' opacity="0.55"') + C(1.6, -h + 8.6, 2.8, '#b9a6d6', ' opacity="0.5"') + C(-0.6, -h + 11.6, 1.6, '#fff1dc', ' opacity="0.35"')
    out += R(-1.05, -h + 0.85, 2.1, 0.62, '#15121c', 0.31)
    out += f'<text x="0" y="{-h + 3.9:.2f}" text-anchor="middle" font-family="EP Pinyin, Inter, sans-serif" font-size="1.5" font-weight="600" fill="#ffffff" opacity="0.9">12:25</text>'
    out += R(-1.4, -1.25, 2.8, 0.22, '#ffffff', 0.11, ' opacity="0.7"')
    out += P(f'M{-w/2+0.6} {-h+0.8} L{-w/2+3.2} {-h+0.8} L{-w/2+0.6} {-h+6.6} Z', '#ffffff', ' opacity="0.22"')
    return out, (20 if dream else w), (24 if dream else h)

# ------------------------------------------------------------------ PR-SOAP
def soap(bubbles=True):
    """White bar of soap seen a little from above: a soft rounded pillow, 3 flat tones."""
    w, h = 9.6, 5.4
    out = R(-w / 2, -h, w, h, '#d3d6e4', 2.3)                       # body / shade
    out += R(-w / 2, -h, w, h - 1.6, '#eceef4', 2.3)                 # side band
    out += R(-w / 2 + 0.5, -h + 0.25, w - 1.0, h - 2.5, '#f9f9fb', 1.9)   # top face
    out += E(0, -h + 1.6, 2.6, 0.75, '#e4e6ee') + E(0, -h + 1.5, 2.0, 0.48, '#f3f4f8')   # embossed oval
    out += R(-w / 2 + 1.0, -h + 0.55, 2.4, 0.42, '#ffffff', 0.2, ' opacity="0.9"')
    if bubbles:
        for x, y, r in ((4.4, -7.6, 0.75), (5.6, -9.0, 0.45), (-4.2, -7.0, 0.55), (3.2, -9.8, 0.35)):
            out += C(x, y, r, '#dfe4f6', ' opacity="0.75"') + C(x - r * 0.3, y - r * 0.3, r * 0.3, '#ffffff', ' opacity="0.9"')
    return out, 12, 10

# ------------------------------------------------------------------ PR-PHONE-BOX
def phone_box(opened=False):
    w, h, d = 9.6, 17.2, 5.4
    if not opened:
        out = box3d(-w / 2 - 1.2, -h, w, h, d, '#efe8dc', '#f8f3ea', '#d8cdbb')
        x0 = -w / 2 - 1.2
        out += R(x0 + 2.0, -h + 3.0, w - 4.0, h - 7.4, '#c8c2d6', 0.7) + R(x0 + 2.5, -h + 3.5, w - 5.0, h - 8.4, '#a99fc0', 0.5)
        out += R(x0 + 2.9, -h + 3.9, w - 5.8, 0.4, '#ffffff', 0.2, ' opacity="0.5"')
        out += R(x0 + 2.2, -3.0, w - 4.4, 0.35, '#b9b0a2', 0.15) + R(x0 + 3.0, -2.2, w - 6.0, 0.3, '#c9c0b2', 0.15)
        # wear: scuffed corners, a faded strip of tape over the top, a crease
        out += P(f'M{x0} {-h} L{x0+1.2} {-h} L{x0} {-h+1.4} Z', '#cfc4b0') + P(f'M{x0+w} 0 L{x0+w-1.3} 0 L{x0+w} {-1.2} Z', '#cfc4b0')
        out += P(f'M{x0+w*0.55} {-h-1.3} L{x0+w*0.55+1.6} {-h-1.3} L{x0+w*0.55+1.5} {-h+2.4} L{x0+w*0.55-0.1} {-h+2.4} Z', '#eadcb8', ' opacity="0.85"')
        out += P(f'M{x0+0.6} {-h*0.42} L{x0+w-0.8} {-h*0.40}', 'none', ' stroke="#d9d0c0" stroke-width="0.18"')
        return out, 14, 20
    # opened: lid stood up behind, base tray in front, the soap sitting inside (S05 reveal)
    tray_h = 4.2
    x0 = -w / 2 - 1.2
    dx, dy = d * 0.45, -d * 0.32
    out = P(f'M{x0+dx-0.2} {-tray_h+dy} L{x0+dx+0.6} {-tray_h+dy-h+1} L{x0+w+dx+0.6} {-tray_h+dy-h+1} L{x0+w+dx-0.2} {-tray_h+dy} Z', '#e3dacb')   # lid behind
    out += P(f'M{x0+dx+1.6} {-tray_h+dy-h*0.72} L{x0+w+dx-1.6} {-tray_h+dy-h*0.72} L{x0+w+dx-1.8} {-tray_h+dy-4} L{x0+dx+1.4} {-tray_h+dy-4} Z', '#cfc6d8', ' opacity="0.8"')
    out += P(f'M{x0} {-tray_h} L{x0+dx} {-tray_h+dy} L{x0+w+dx} {-tray_h+dy} L{x0+w} {-tray_h} Z', '#6e6474')            # dark inside
    out += P(f'M{x0+0.4} {-tray_h} L{x0+dx+0.2} {-tray_h+dy+0.25} L{x0+w+dx-0.4} {-tray_h+dy+0.25} L{x0+w-0.3} {-tray_h} Z', '#cfc4b4')  # inner wall
    out += f'<g transform="translate({x0 + w/2 + 1.0:.2f} {-tray_h + 1.2}) scale(0.78)">{soap(False)[0]}</g>'   # soap sits inside
    out += P(f'M{x0+w} {-tray_h} L{x0+w+dx} {-tray_h+dy} L{x0+w+dx} {dy} L{x0+w} 0 Z', '#d8cdbb') + R(x0, -tray_h, w, tray_h, '#efe8dc')
    out += P(f'M{x0} {-tray_h} L{x0+1} {-tray_h} L{x0} {-tray_h+1} Z', '#cfc4b0')
    return out, 15, 22

# ------------------------------------------------------------------ PR-LIPSTICK
def lipstick(cap_off=True):
    out = ''
    out += R(-1.0, -3.2, 2.0, 3.2, BURG, 0.25) + R(0.45, -3.0, 0.5, 2.8, BURG_D, 0.2)
    out += R(-1.0, -3.6, 2.0, 0.45, GOLD, 0.1) + R(-0.85, -6.2, 1.7, 2.6, GOLD, 0.15) + R(0.35, -6.0, 0.45, 2.3, '#a87f3a', 0.1)
    if cap_off:
        out += P('M-0.7 -6.2 L0.7 -6.2 L0.7 -7.6 L-0.7 -8.6 Z', RED) + P('M0.15 -6.2 L0.7 -6.2 L0.7 -7.6 L0.15 -8.0 Z', RED_D)
        out += P('M-0.45 -6.4 L-0.2 -6.4 L-0.2 -8.2 L-0.45 -8.4 Z', '#e0505a', ' opacity="0.8"')
    else:
        out += R(-1.0, -9.6, 2.0, 3.8, BURG, 0.3) + R(0.45, -9.4, 0.5, 3.4, BURG_D, 0.2) + R(-1.0, -6.1, 2.0, 0.35, GOLD, 0.1)
    return out, 3, 10

def lipstick_set():
    """Gift box with a window: one red lipstick inside, gold bow — plus the lipstick itself, cap off."""
    w, h, d = 11.0, 15.0, 4.0
    x0 = -12.0
    out = box3d(x0, -h, w, h, d, PINK, PINK_L, PINK_D)
    out += R(x0 + 2.2, -h + 2.6, w - 4.4, h - 5.6, '#f6e3e8', 1.6) + R(x0 + 2.6, -h + 3.0, w - 5.2, h - 6.4, '#5a2b3e', 1.3)
    out += f'<g transform="translate({x0 + w/2:.2f} {-3.4}) scale(0.82)">{lipstick(cap_off=False)[0]}</g>'
    out += P(f'M{x0+2.8} {-h+3.4} L{x0+4.6} {-h+3.4} L{x0+2.8} {-h+7.4} Z', '#ffffff', ' opacity="0.22"')
    out += R(x0, -h, w, 1.2, BURG) + R(x0 + w * 0.68, -h, 1.2, h, BURG, 0, ' opacity="0.9"')
    bx, by = x0 + w * 0.68 + 0.6, -h - 0.2      # bow
    out += P(f'M{bx} {by} C{bx-3.2} {by-2.6} {bx-3.6} {by+0.8} {bx-0.4} {by+0.5} Z', GOLD) + P(f'M{bx} {by} C{bx+3.2} {by-2.6} {bx+3.6} {by+0.8} {bx+0.4} {by+0.5} Z', GOLD_L)
    out += C(bx, by + 0.1, 0.7, '#a87f3a') + P(f'M{bx-0.3} {by+0.5} L{bx-1.6} {by+3.4} L{bx-0.6} {by+3.0} Z', GOLD) + P(f'M{bx+0.3} {by+0.5} L{bx+1.8} {by+3.2} L{bx+0.7} {by+3.0} Z', GOLD_L)
    out += f'<g transform="translate(4.0 0) scale(1.35)">{lipstick(True)[0]}</g>'
    out += f'<g transform="translate(8.6 -0.9) rotate(90)">{R(-1.0, -3.6, 2.0, 3.6, BURG, 0.3)}{R(-1.0, -0.4, 2.0, 0.4, GOLD, 0.1)}</g>'
    return out, 25, 20

# ------------------------------------------------------------------ PR-BEAR
def bear():
    """Big pink teddy bear, front view, sitting (≈ 45 cm)."""
    L, M, S, MZ = PINK_L, PINK, PINK_D, '#f7e3e6'
    out = ''
    out += E(-9.0, -5.0, 5.0, 4.2, M) + E(9.0, -5.0, 5.0, 4.2, S)                    # legs
    out += E(-9.6, -4.6, 2.8, 2.6, MZ) + E(9.6, -4.6, 2.8, 2.6, '#ecd3d8')            # foot pads
    out += E(0, -13.0, 11.0, 11.5, M) + E(3.8, -12.6, 6.6, 10.4, S, ' opacity="0.55"') + E(-5.0, -16.0, 4.0, 6.0, L, ' opacity="0.6"')
    out += E(0, -11.6, 6.4, 6.6, MZ)                                                  # tummy patch
    out += P('M-9.8 -20.5 C-15.6 -18.2 -16.2 -11.2 -13.0 -9.6 C-10.8 -8.6 -9.2 -12.6 -8.4 -16.2 Z', M)    # arms
    out += P('M9.8 -20.5 C15.6 -18.2 16.2 -11.2 13.0 -9.6 C10.8 -8.6 9.2 -12.6 8.4 -16.2 Z', S)
    out += C(-9.0, -32.6, 3.8, M) + C(9.0, -32.6, 3.8, S) + C(-9.0, -32.6, 2.1, MZ) + C(9.0, -32.6, 2.1, '#ecd3d8')   # ears
    out += E(0, -28.6, 10.4, 9.4, M) + E(4.6, -28.0, 5.6, 8.2, S, ' opacity="0.5"') + E(-5.4, -31.0, 3.6, 3.4, L, ' opacity="0.7"')   # head
    out += E(0, -25.4, 4.6, 3.6, MZ) + E(0, -26.7, 1.5, 1.05, '#7a4a52')                                                       # muzzle + nose
    out += P('M0 -25.7 L0 -24.4 M-1.4 -23.7 C-0.8 -23.1 -0.2 -23.4 0 -24.4 C0.2 -23.4 0.8 -23.1 1.4 -23.7', 'none', ' stroke="#7a4a52" stroke-width="0.32" stroke-linecap="round"')
    out += C(-3.7, -30.2, 1.0, '#2a2230') + C(3.7, -30.2, 1.0, '#2a2230') + C(-3.4, -30.5, 0.32, '#ffffff') + C(4.0, -30.5, 0.32, '#ffffff')
    out += E(-6.6, -27.0, 1.6, 0.8, '#e88a9a', ' opacity="0.7"') + E(6.6, -27.0, 1.6, 0.8, '#e88a9a', ' opacity="0.7"')
    bx, by = 0, -20.4                                                                   # red bow
    out += P(f'M{bx} {by} C{bx-5} {by-3.4} {bx-5.4} {by+3.0} {bx-0.6} {by+0.8} Z', RED) + P(f'M{bx} {by} C{bx+5} {by-3.4} {bx+5.4} {by+3.0} {bx+0.6} {by+0.8} Z', RED_D)
    out += C(bx, by + 0.2, 1.1, '#a01d28') + P(f'M{bx-0.5} {by+1} L{bx-2.2} {by+5.2} L{bx-0.9} {by+4.6} Z', RED) + P(f'M{bx+0.5} {by+1} L{bx+2.4} {by+5.0} L{bx+1.0} {by+4.6} Z', RED_D)
    out += P('M-2.6 -11.0 C-2.6 -12.6 -0.6 -12.8 0 -11.6 C0.6 -12.8 2.6 -12.6 2.6 -11.0 C2.6 -9.6 0.8 -8.6 0 -7.8 C-0.8 -8.6 -2.6 -9.6 -2.6 -11.0 Z', '#d97a8e', ' opacity="0.85"')
    return out, 34, 38

# ------------------------------------------------------------------ PR-DRILL
def drill(cheap=False):
    """Side view cordless drill (prop, not a character). cheap=True: the smaller 500-baht one Xiaoyue buys."""
    body, body_d, trim = ('#2d8a7a', '#236e62', '#c9cfd8') if cheap else (RED, RED_D, '#2f2f38')
    s = 0.82 if cheap else 1.0
    g = ''
    g += R(-9.5, -5.2, 13.0, 4.2, trim, 0.8) + R(-9.5, -2.6, 13.0, 1.6, '#1f1f26' if not cheap else '#aeb6c2', 0.6)        # battery
    g += P('M-6.6 -5.2 L-2.2 -5.2 L0.6 -15.4 L-4.0 -15.4 Z', body_d) + P('M-6.0 -5.2 L-3.6 -5.2 L-0.6 -15.4 L-2.8 -15.4 Z', body)   # handle
    g += R(-1.6, -12.8, 1.4, 2.2, '#2a2230', 0.4)                                                                             # trigger
    g += R(-9.0, -21.6, 17.6, 7.2, body, 3.4) + R(-9.0, -16.8, 17.6, 2.4, body_d, 1.0) + R(-7.6, -21.0, 6.0, 1.0, '#ffffff', 0.5, ' opacity="0.25"')   # motor housing
    g += R(-10.4, -21.0, 2.6, 6.0, trim, 1.0)                                                                                  # rear cap
    for k in range(4):
        g += R(-6.6 + k * 1.3, -20.2, 0.5, 2.6, trim, 0.2, ' opacity="0.7"')                                                 # vents
    g += P('M8.6 -20.4 L12.6 -19.6 L12.6 -16.4 L8.6 -15.6 Z', '#3a3a44') + P('M12.6 -19.2 L15.2 -18.6 L15.2 -17.4 L12.6 -16.8 Z', '#8a8f9c')   # chuck
    g += R(15.2, -18.35, 6.4, 0.7, '#b8bec9', 0.3)                                                                             # bit
    if not cheap:
        g += C(4.6, -18.0, 0.7, '#fff1dc') + R(-8.4, -4.6, 3.4, 1.4, '#b8232f', 0.4)
    else:
        g += R(1.0, -19.6, 4.2, 1.2, CREAM, 0.5, ' opacity="0.8"')
    return f'<g transform="scale({s})">{g}</g>', 32 * s, 23 * s

def price_tag(text, fill=CREAM, ink=BURG):
    out = P('M0 0 L7.6 0 L9.4 2.0 L7.6 4.0 L0 4.0 Z', fill) + C(7.8, 2.0, 0.45, '#4a3f63')
    out += f'<text x="3.7" y="2.95" text-anchor="middle" font-family="EP Thai Bold, sans-serif" font-size="2.3" fill="{ink}">{text}</text>'
    return out

def drills():
    out = f'<g transform="translate(-20 0)">{drill(False)[0]}</g>'
    out += f'<g transform="translate(9 0)">{drill(True)[0]}</g>'
    out += P('M-10.4 -14.6 C-12 -10 -14 -8 -16.4 -7.2', 'none', ' stroke="#c9bca5" stroke-width="0.22"') + f'<g transform="translate(-25.6 -8.6)">{price_tag("฿1,000")}</g>'
    out += P('M15.6 -12.8 C16.8 -9.6 18.4 -8.4 20.4 -7.6', 'none', ' stroke="#c9bca5" stroke-width="0.22"') + f'<g transform="translate(19.6 -9.6)">{price_tag("฿500", "#f6d9cf", "#2d6a52")}</g>'
    return out, 58, 24

# ------------------------------------------------------------------ PR-SOCKS
def sock(fill=RED, shade=RED_D, flip=False):
    f = -1 if flip else 1
    X = lambda x: f * x
    out = P(f'M{X(-3.2)} -24 L{X(3.2)} -24 L{X(3.4)} -7.0 L{X(10.6)} -5.6 C{X(13.2)} -5.0 {X(13.4)} 0 {X(10.6)} 0 L{X(-0.8)} 0 C{X(-3.8)} 0 {X(-3.8)} -3.0 {X(-3.6)} -5.0 Z', fill)
    out += P(f'M{X(1.6)} -24 L{X(3.2)} -24 L{X(3.4)} -7.0 L{X(1.9)} -7.2 Z', shade, ' opacity="0.8"')
    out += R(min(X(-3.6), X(3.6)), -26.4, 7.2, 3.2, CREAM, 0.6) + ''.join(R(-3.0 + k * 1.2 if not flip else -3.0 + k * 1.2, -26.2, 0.35, 2.8, CREAM_D, 0.1) for k in range(6))
    out += P(f'M{X(-3.6)} -5.0 C{X(-3.8)} -3.0 {X(-3.8)} 0 {X(-0.8)} 0 L{X(1.2)} 0 L{X(0.8)} -4.0 C{X(0.2)} -5.2 {X(-1.6)} -5.6 {X(-3.6)} -5.0 Z', GREEN)       # heel
    out += P(f'M{X(10.6)} -5.6 C{X(13.2)} -5.0 {X(13.4)} 0 {X(10.6)} 0 L{X(8.8)} 0 C{X(8.4)} -2.4 {X(8.6)} -4.4 {X(9.2)} -5.8 Z', GREEN)                   # toe
    out += R(min(X(-3.3), X(3.3)), -20.2, 6.6, 3.0, CREAM, 0)                                                                                              # pattern band
    for k in range(5):
        x = -2.6 + k * 1.3
        out += P(f'M{X(x)} -17.6 L{X(x+0.65)} -19.8 L{X(x+1.3)} -17.6 Z', GREEN)
    for x, y in ((-1.2, -13.0), (1.4, -10.4), (-0.4, -9.0)):
        out += twinkle(X(x), y, 0.75, CREAM, 0.95)
    return out

def socks():
    out = f'<g transform="translate(-5 0)">{sock(RED, RED_D)}</g>' + f'<g transform="translate(3.6 -1.2)">{sock("#c9333f", RED_D)}</g>'
    out += P('M-6.6 -25.6 C-2 -28.6 3 -28.6 7.6 -25.6', 'none', ' stroke="#c9bca5" stroke-width="0.3"') + R(-1.4, -31.4, 4.6, 4.4, CREAM, 0.6) + C(0.9, -30.2, 0.5, '#4a3f63')
    return out, 24, 32

# ------------------------------------------------------------------ registry for sheet 1
SHEET1 = [
    ('PR-PHONE-NEW', 'มือถือเครื่องใหม่ (ในจินตนาการ)', 'S01 · S05', lambda: phone_new(True)),
    ('PR-PHONE-BOX', 'กล่องมือถือเก่า (ปิด)', 'S03E · S05', lambda: phone_box(False)),
    ('PR-PHONE-BOX', 'กล่องมือถือเปิด เจอสบู่', 'S05', lambda: phone_box(True)),
    ('PR-SOAP', 'สบู่ก้อนสีขาว', 'S03E · S05 · S07', lambda: soap(True)),
    ('PR-LIPSTICK', 'ชุดลิปสติกสีแดง', 'S03B · S06A', lipstick_set),
    ('PR-BEAR', 'ตุ๊กตาหมีสีชมพูตัวใหญ่', 'S03C · S06C', bear),
    ('PR-DRILL', 'สว่าน ฿1,000 กับ ฿500 (ตัวที่ซื้อ)', 'S03A · S06D', drills),
    ('PR-SOCKS', 'ถุงเท้าคริสต์มาส 1 คู่', 'S03D · S06B · S07', socks),
]

DEFS = ('<linearGradient id="phoneScreen" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#5d4c8c"></stop><stop offset="0.6" stop-color="#a77fae"></stop><stop offset="1" stop-color="#e3a9b8"></stop></linearGradient>'
        '<radialGradient id="propHalo"><stop offset="0" stop-color="#fff4ea" stop-opacity="0.85"></stop><stop offset="0.6" stop-color="#f6c6d2" stop-opacity="0.35"></stop><stop offset="1" stop-color="#d8c8f0" stop-opacity="0"></stop></radialGradient>')
