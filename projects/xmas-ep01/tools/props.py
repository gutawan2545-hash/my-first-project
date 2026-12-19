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


# ================================================================== SHEET 2: boxes, lots, bags
def _bow(x, y, s, c1, c2, crooked=0.0):
    a = crooked
    return (f'<g transform="translate({x:.2f} {y:.2f}) rotate({a}) scale({s})">'
            + P('M0 0 C-5 -4.6 -6 1.4 -0.8 1.0 Z', c1) + P('M0 0 C5 -4.6 6 1.4 0.8 1.0 Z', c2)
            + C(0, 0.2, 1.1, c2) + P('M-0.5 0.9 L-2.6 5.6 L-1.1 5.0 Z', c1) + P('M0.5 0.9 L2.8 5.4 L1.3 5.0 Z', c2) + '</g>')

def number_tag(x, y, n, s=1.0):
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({s})">'
            + P('M0 0 L5.6 0 L5.6 6.4 L2.8 8.0 L0 6.4 Z', CREAM) + C(2.8, 1.4, 0.5, '#4a3f63')
            + f'<text x="2.8" y="6.0" text-anchor="middle" font-family="EP Pinyin, Inter, sans-serif" font-size="4.2" font-weight="700" fill="{BURG}">{n}</text></g>')

def wrapped(w, h, d, paper, top, side, motif, rib, rib_d, n=None, crooked=0.0, tape=False, bow_s=1.0):
    """Wrapped gift box, origin bottom-centre. motif(x0,y0,w,h) draws the paper pattern on the front face."""
    x0 = -w / 2 - d * 0.22
    dx, dy = d * 0.45, -d * 0.32
    out = box3d(x0, -h, w, h, d, paper, top, side)
    out += motif(x0, -h, w, h)
    rw = max(1.2, w * 0.09)
    cx = x0 + w / 2
    out += R(cx - rw / 2, -h, rw, h, rib) + R(x0, -h * 0.5 - rw / 2, w, rw, rib)                         # front ribbons
    out += P(f'M{x0+w} {-h*0.5-rw/2} L{x0+w+dx} {-h*0.5-rw/2+dy} L{x0+w+dx} {-h*0.5+rw/2+dy} L{x0+w} {-h*0.5+rw/2} Z', rib_d)   # side ribbon
    out += P(f'M{cx-rw/2} {-h} L{cx-rw/2+dx} {-h+dy} L{cx+rw/2+dx} {-h+dy} L{cx+rw/2} {-h} Z', rib_d)                       # top ribbon
    out += P(f'M{x0+dx/2} {-h+dy/2-rw/4} L{x0+w+dx/2} {-h+dy/2-rw/4} L{x0+w+dx/2} {-h+dy/2+rw/4} L{x0+dx/2} {-h+dy/2+rw/4} Z', rib, ' opacity="0.9"')
    if tape:
        for tx, ty, ang in ((x0 + w * 0.2, -h * 0.15, -18), (x0 + w * 0.74, -h * 0.82, 24), (x0 + w * 0.82, -h * 0.3, -8), (x0 + w * 0.12, -h * 0.7, 12)):
            tp = R(-1.8, -0.6, 3.6, 1.2, '#eef3f6', 0.1, ' opacity="0.65"')
            out += f'<g transform="translate({tx:.2f} {ty:.2f}) rotate({ang})">{tp}</g>'
    out += _bow(cx + dx / 2, -h + dy / 2, bow_s * max(0.9, w / 16), rib, rib_d, crooked)
    if n is not None:
        out += P(f'M{cx+rw/2} {-h+dy/2+1.2} C{cx+w*0.18} {-h+2} {cx+w*0.22} {-h+3} {cx+w*0.26} {-h+4.6}', 'none', ' stroke="#c9bca5" stroke-width="0.25"')
        out += number_tag(cx + w * 0.26 - 2.8 * max(1, w / 22), -h + 4.4, n, max(1, w / 22))
    return out

def m_snow(x0, y0, w, h):
    out = ''
    for i in range(int(w / 3.2)):
        for j in range(int(h / 3.6)):
            x = x0 + 1.6 + i * 3.2 + (1.6 if j % 2 else 0); y = y0 + 1.8 + j * 3.6
            if x < x0 + w - 1:
                out += twinkle(x, y, 0.7, '#e6ecf8', 0.85) if (i + j) % 3 else C(x, y, 0.35, '#e6ecf8')
    return out

def m_dots(c, step=3.0, r=0.55, jitter=False):
    def f(x0, y0, w, h):
        out = ''
        for i in range(int(w / step)):
            for j in range(int(h / step)):
                x = x0 + step / 2 + i * step + (step / 2 if j % 2 else 0); y = y0 + step / 2 + j * step
                if jitter:
                    x += ((i * 7 + j * 3) % 5 - 2) * 0.25; y += ((i * 3 + j * 5) % 5 - 2) * 0.25
                if x < x0 + w - r:
                    out += C(x, y, r, c)
        return out
    return f

def m_kraft(x0, y0, w, h):
    return ''.join(R(x0, y0 + j * 2.4, w, 0.18, '#9c7658', 0, ' opacity="0.4"') for j in range(int(h / 2.4)))

def m_stars_hearts(x0, y0, w, h):
    out = ''
    for i in range(int(w / 4)):
        for j in range(int(h / 4)):
            x = x0 + 2 + i * 4 + (2 if j % 2 else 0); y = y0 + 2 + j * 4
            if x > x0 + w - 1.5:
                continue
            if (i + j) % 2:
                out += twinkle(x, y, 0.9, '#f4ece2', 0.95)
            else:
                out += P(f'M{x} {y+0.9} C{x-1.4} {y-0.1} {x-0.8} {y-1.2} {x} {y-0.4} C{x+0.8} {y-1.2} {x+1.4} {y-0.1} {x} {y+0.9} Z', '#f6c6d2')
    return out

TARTAN, TARTAN_D = '#b8232f', '#2d6a52'

def gift(n):
    """Numbered exchange gifts. Proposed mapping (who wrapped → who opens):
    1 Gege's (phone box + soap) → Xiaoyue S05 · 2 Didi's lipstick → Mama S06A · 3 Baba's nested boxes → Didi S06B
    4 Mama's bear → Gege S06C · 5 Xiaoyue's drill → Baba S06D"""
    if n == 1:   # Gege: blue snowflake paper, silver ribbon, neat-ish
        return wrapped(15, 23, 8, '#3b5bab', '#5574c0', '#2c4688', m_snow, '#d6dae4', '#aab1c2', 1), 26, 32
    if n == 2:   # Didi: green paper, red dots, too much tape, crooked bow
        return wrapped(15, 17, 7, GREEN, '#3a7a62', GREEN_D, m_dots('#b8232f', 3.2, 0.6, True), '#e8c35a', '#c99a4a', 2, crooked=-24, tape=True), 24, 26
    if n == 3:   # Baba: huge kraft box, tartan-ish ribbon (red with green edge)
        return wrapped(44, 40, 30, '#b38b6a', '#c49c7a', '#977157', m_kraft, TARTAN, '#951b26', 3, bow_s=1.1), 64, 56
    if n == 4:   # Mama: pink polka paper, big satin bow
        return wrapped(32, 34, 22, PINK, PINK_L, PINK_D, m_dots('#ffffff', 3.4, 0.75), RED, RED_D, 4, bow_s=1.35), 50, 50
    if n == 5:   # Xiaoyue: red paper, cream stars + pink hearts, gold ribbon
        return wrapped(30, 20, 14, RED, '#c9333f', RED_D, m_stars_hearts, GOLD, '#a87f3a', 5), 44, 34
    raise ValueError(n)

def gifts_row():
    out, x = '', -110
    for n in (1, 2, 3, 4, 5):
        g, w, h = gift(n)
        out += f'<g transform="translate({x + w/2:.1f} 0)">{g}</g>'
        x += w + 3
    return out, 220, 56

# ------------------------------------------------------------------ PR-NESTBOX
NEST = [(38, 34, '#e9dcc6', '#f3e9d8', '#cdbda4', RED), (31, 28, '#2d6a52', '#3a7a62', '#245744', CREAM),
        (25, 22, '#b9a6d6', '#cbbbe4', '#9c88bf', RED), (19, 17, '#e8a7b4', PINK_L, PINK_D, GREEN),
        (14, 12, '#f4ece2', '#fbf6ee', '#d9cdb8', BURG), (9, 7, RED, '#c9333f', RED_D, CREAM)]

def lidded(w, h, base, top, side, band, open_lid=False):
    d = w * 0.7
    x0 = -w / 2 - d * 0.22
    out = box3d(x0, -h, w, h, d, base, top, side)
    lh = max(1.4, h * 0.18)
    if open_lid:   # lid tipped back, open dark top
        dx, dy = d * 0.45, -d * 0.32
        out += P(f'M{x0} {-h} L{x0+dx} {-h+dy} L{x0+w+dx} {-h+dy} L{x0+w} {-h} Z', '#4a3a40')
        out += f'<g transform="translate({x0 + w*0.55:.2f} {-h + dy - lh*0.6:.2f}) rotate(-14)">{R(-w/2-0.6, -lh, w+1.2, lh, base)}{R(-w/2-0.6, -lh, w+1.2, lh*0.35, band)}</g>'
    else:
        out += R(x0 - 0.5, -h - 0.3, w + 1.0, lh, base) + R(x0 - 0.5, -h - 0.3, w + 1.0, lh * 0.35, band)
        out += P(f'M{x0+w+0.5} {-h-0.3} L{x0+w+0.5+d*0.45} {-h-0.3-d*0.32} L{x0+w+0.5+d*0.45} {-h-0.3+lh-d*0.32} L{x0+w+0.5} {-h-0.3+lh} Z', side)
    return out

def nest_row(open_last=True):
    out, x = '', -66
    for i, (w, h, b, t, s, band) in enumerate(NEST):
        last = i == len(NEST) - 1
        out += f'<g transform="translate({x + w/2:.1f} 0)">{lidded(w, h, b, t, s, band, open_lid=last and open_last)}</g>'
        if last and open_last:   # socks peeking out of the smallest box
            out += f'<g transform="translate({x + w/2 + 0.6:.1f} {-h + 0.6}) scale(0.32) rotate(-8)">{sock(RED, RED_D)}</g>'
        x += w + 6
    return out, 160, 40

# ------------------------------------------------------------------ PR-CATBOX
def catbox(parts=False):
    """Open cardboard box Delta sleeps in (S06B, S07): flaps out, a soft dent, a scrap of tissue."""
    w, h, d = 30, 11, 22
    x0 = -w / 2 - d * 0.22
    dx, dy = d * 0.45, -d * 0.32
    K1, K2, K3, IN = '#c49c7a', '#b38b6a', '#977157', '#6e5042'
    out = P(f'M{x0+dx} {-h+dy} L{x0+dx+2} {-h+dy-8} L{x0+w+dx-2} {-h+dy-8} L{x0+w+dx} {-h+dy} Z', K3)             # back flap
    out += P(f'M{x0} {-h} L{x0+dx} {-h+dy} L{x0+w+dx} {-h+dy} L{x0+w} {-h} Z', IN)                                    # opening
    out += P(f'M{x0+0.6} {-h} L{x0+dx+0.4} {-h+dy+0.4} L{x0+w+dx-0.6} {-h+dy+0.4} L{x0+w-0.4} {-h} Z', '#8a6852', ' opacity="0.6"')
    out += P(f'M{x0+w*0.25} {-h+dy*0.5} C{x0+w*0.45} {-h+dy*0.5-1.6} {x0+w*0.7} {-h+dy*0.5+0.6} {x0+w*0.85} {-h+dy*0.6} L{x0+w*0.8} {-h+dy*0.3} C{x0+w*0.6} {-h+dy*0.2} {x0+w*0.4} {-h+dy*0.1} {x0+w*0.25} {-h+dy*0.5} Z', '#f6dfe4', ' opacity="0.9"')   # tissue
    back = out
    out = P(f'M{x0+w} {-h} L{x0+w+dx} {-h+dy} L{x0+w+dx} {dy} L{x0+w} 0 Z', K3) + R(x0, -h, w, h, K1)
    out += P(f'M{x0} {-h} L{x0-5} {-h-6} L{x0+w*0.1} {-h-5} L{x0+3} {-h} Z', K2)                                     # left flap
    out += P(f'M{x0+w} {-h} L{x0+w+dx+5} {-h+dy+6} L{x0+w+dx+3} {-h+dy} L{x0+w+dx} {-h+dy} Z', K2)                      # right flap
    out += P(f'M{x0} {-h} L{x0+w*0.15} {-h+6} L{x0+w*0.85} {-h+6} L{x0+w} {-h} L{x0+w-2} {-h+4} L{x0+2} {-h+4} Z', K2, ' opacity="0.0"')
    out += R(x0 + w * 0.42, -h, w * 0.16, h, '#d8c2a0', 0, ' opacity="0.7"')                                         # tape strip
    out += P(f'M{x0+3} {-5} L{x0+9} {-5} L{x0+6} {-9} Z', '#8a6852', ' opacity="0.55"')                                # "this way up" arrow
    out += P(f'M{x0+w*0.62} {-h*0.62} C{x0+w*0.7} {-h*0.56} {x0+w*0.78} {-h*0.6} {x0+w*0.84} {-h*0.54}', 'none', ' stroke="#977157" stroke-width="0.3"')   # dent crease
    if parts:
        return back, out
    return back + out, 48, 30

# ------------------------------------------------------------------ PR-LOTS
def slip(n=None, folded=True):
    if folded:
        return P('M-2.6 -1.6 L2.6 -1.6 L2.2 1.6 L-2.2 1.6 Z', CREAM) + P('M-2.6 -1.6 L2.6 -1.6 L0 0.2 Z', CREAM_D)
    return (R(-3.6, -4.4, 7.2, 8.8, '#fbf6ee', 0.4) + P('M-3.6 0 L3.6 0', 'none', ' stroke="#e3d8c6" stroke-width="0.25"')
            + f'<text x="0" y="2.6" text-anchor="middle" font-family="EP Pinyin, Inter, sans-serif" font-size="6.4" font-weight="700" fill="{BURG}">{n}</text>')

def lots():
    """Glass jar with five folded number slips + slip no.1 unfolded (S04 我抽到了一号！)."""
    out = ''
    out += E(-8, -0.2, 9.2, 1.4, '#b9c6dc', ' opacity="0.35"')
    out += R(-17, -20, 18, 20, '#cfe0f0', 4.0, ' opacity="0.28"') + R(-17, -20, 18, 20, 'none', 4.0)
    for x, y, a in ((-12, -3.2, 18), (-6, -2.8, -12), (-9, -6.6, 40), (-4, -6.4, -30), (-12.6, -8.6, 5)):
        out += f'<g transform="translate({x} {y}) rotate({a})">{slip()}</g>'
    out += R(-16.0, -19.0, 3.0, 16.0, '#ffffff', 1.5, ' opacity="0.35"') + R(-17, -20, 18, 20, '#dde8f4', 4.0, ' opacity="0.12"')
    out += R(-17.8, -23.0, 19.6, 3.6, '#d9cdb8', 1.2) + R(-17.8, -23.0, 19.6, 1.2, CREAM, 0.6)                    # lid
    out += R(-17.2, -17.4, 18.4, 2.0, RED) + _bow(-8, -16.4, 0.7, RED, RED_D)
    out += f'<g transform="translate(9 -5.2) rotate(-8)">{slip(1, folded=False)}</g>'
    return out, 32, 26

# ------------------------------------------------------------------ PR-BAGS
def bag(w, h, c, cs, ct, icon, label, ink):
    d = w * 0.38
    x0 = -w / 2 - d * 0.22
    dx, dy = d * 0.45, -d * 0.32
    out = P(f'M{x0+w*0.25} {-h} C{x0+w*0.25} {-h-7} {x0+w*0.75} {-h-7} {x0+w*0.75} {-h}', 'none', f' stroke="{cs}" stroke-width="0.9"')
    out += box3d(x0, -h, w, h, d, c, ct, cs)
    out += P(f'M{x0} {-h} L{x0+dx} {-h+dy} L{x0+w+dx} {-h+dy} L{x0+w} {-h} Z', '#3a2f3a', ' opacity="0.55"')
    out += P(f'M{x0+w*0.3} {-h+0.2} C{x0+w*0.34} {-h-4} {x0+w*0.6} {-h-4.6} {x0+w*0.7} {-h+0.2} Z', '#f6e3e8', ' opacity="0.9"')   # tissue
    out += P(f'M{x0+w*0.25} {-h+0.2} C{x0+w*0.25} {-h-6} {x0+w*0.75} {-h-6} {x0+w*0.75} {-h+0.2}', 'none', f' stroke="{ct}" stroke-width="0.9"')
    out += icon(x0 + w / 2, -h * 0.58)
    out += f'<text x="{x0 + w/2:.2f}" y="{-h*0.2:.2f}" text-anchor="middle" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="{w*0.13:.2f}" font-weight="700" fill="{ink}">{label}</text>'
    return out

def ic_wrench(x, y):
    return f'<g transform="translate({x} {y}) rotate(-35)">' + R(-0.8, -4, 1.6, 8, CREAM, 0.6) + C(0, -4.4, 2.0, CREAM) + R(-0.7, -6.6, 1.4, 2.4, GREEN) + '</g>'
def ic_lips(x, y):
    return P(f'M{x-4} {y} C{x-2.6} {y-2.4} {x-0.8} {y-2.2} {x} {y-1.2} C{x+0.8} {y-2.2} {x+2.6} {y-2.4} {x+4} {y} C{x+2} {y+2.6} {x-2} {y+2.6} {x-4} {y} Z', RED)
def ic_bunny(x, y):
    return (E(x - 1.2, y - 4.2, 0.9, 2.6, '#f4ece2') + E(x + 1.2, y - 4.2, 0.9, 2.6, '#f4ece2') + C(x, y - 0.6, 2.4, '#f4ece2')
            + C(x - 0.8, y - 0.9, 0.3, '#5a2b3e') + C(x + 0.8, y - 0.9, 0.3, '#5a2b3e'))
def ic_sweater(x, y):
    return P(f'M{x-2.6} {y-3} L{x+2.6} {y-3} L{x+4.6} {y-1} L{x+3.4} {y+0.6} L{x+2.6} {y} L{x+2.6} {y+3.4} L{x-2.6} {y+3.4} L{x-2.6} {y} L{x-3.4} {y+0.6} L{x-4.6} {y-1} Z', CREAM) + R(x - 2.6, y + 0.6, 5.2, 1.0, RED)

def bags():
    items = [(bag(18, 22, GREEN, GREEN_D, '#3a7a62', ic_wrench, '五金', CREAM), 'tool'),
             (bag(16, 20, PINK, PINK_D, PINK_L, ic_lips, '美妆', BURG), 'cos'),
             (bag(18, 21, '#b9a6d6', '#9c88bf', '#cbbbe4', ic_bunny, '玩具', '#4a3f63'), 'toy'),
             (bag(20, 23, BURG, BURG_D, '#a23a4a', ic_sweater, '冬装', CREAM), 'clo')]
    out, x = '', -48
    for g, _ in items:
        out += f'<g transform="translate({x} 0)">{g}</g>'
        x += 30
    return out, 120, 32

SHEET2 = [
    ('PR-GIFT', 'กล่อง 1 · พี่ชายห่อ (มือถือ→สบู่)', 'S04 · S05', lambda: gift(1)),
    ('PR-GIFT', 'กล่อง 2 · น้องชายห่อ (ลิปสติก)', 'S04 · S06A', lambda: gift(2)),
    ('PR-GIFT', 'กล่อง 3 · คุณพ่อห่อ (กล่องซ้อน)', 'S04 · S06B', lambda: gift(3)),
    ('PR-GIFT', 'กล่อง 4 · คุณแม่ห่อ (หมีชมพู)', 'S04 · S06C', lambda: gift(4)),
    ('PR-GIFT', 'กล่อง 5 · เสี่ยวเยว่ห่อ (สว่าน)', 'S04 · S06D', lambda: gift(5)),
    ('PR-NESTBOX', 'กล่องซ้อน 6 ใบ จนถึงถุงเท้า', 'S03D · S06B', nest_row),
    ('PR-CATBOX', 'กล่องกระดาษที่เดลต้านอน', 'S06B · S07', catbox),
    ('PR-LOTS', 'โหลจับฉลาก + ฉลากหมายเลข 1', 'S04', lots),
]

# ================================================================== SHEET 3: food, drinks, camera, money
COCOA, COCOA_D = '#6b3f2e', '#55301f'
LAV, LAV_D, LAV_L = '#b9a6d6', '#9c88bf', '#d6c9ea'

STEAM_LOC = False      # Phase 06 rig: steam is animated, the drawing only marks where it rises from

def steam(x, y, s=1.0, op=0.32):
    if STEAM_LOC:
        return (f'<rect data-loc="steam" x="{x - 2.4*s:.2f}" y="{y - 8.2*s:.2f}" width="{4.8*s:.2f}" height="{8.2*s:.2f}" '
                f'fill="#ff0000" style="visibility:hidden"></rect>')
    out = ''
    for dx, hh in ((-1.6, 6.5), (0.6, 8.2), (2.4, 5.6)):
        a = x + dx * s
        out += P(f'M{a} {y} C{a-1.2*s} {y-hh*0.3*s} {a+1.4*s} {y-hh*0.55*s} {a+0.1*s} {y-hh*s} '
                 f'C{a+1.0*s} {y-hh*0.6*s} {a-0.4*s} {y-hh*0.35*s} {a+0.7*s} {y} Z', '#fff6ee', f' opacity="{op}"')
    return out

# ------------------------------------------------------------------ PR-DRINK (S01, from the 热饮 hut)
def takeaway_cup(sleeve, sleeve_d, mark=PINK_L):
    H, top, bot = 12.0, 4.4, 3.2
    hw = lambda y: bot + (top - bot) * (-y / H)
    out = P(f'M{-bot} 0 L{bot} 0 L{top} {-H} L{-top} {-H} Z', '#f6efe6')
    out += P(f'M{bot-1.1} 0 L{bot} 0 L{top} {-H} L{top-1.3} {-H} Z', '#ddd2c3')
    y0, y1 = -8.6, -3.8
    out += P(f'M{-hw(y1)-0.15} {y1} L{hw(y1)+0.15} {y1} L{hw(y0)+0.15} {y0} L{-hw(y0)-0.15} {y0} Z', sleeve)
    out += P(f'M{hw(y1)-1.2} {y1} L{hw(y1)+0.15} {y1} L{hw(y0)+0.15} {y0} L{hw(y0)-1.3} {y0} Z', sleeve_d)
    hx, hy, s = -0.4, -6.2, 0.9   # little heart mark on the sleeve
    out += P(f'M{hx} {hy+s} C{hx-2.2*s} {hy-0.4*s} {hx-1.1*s} {hy-1.9*s} {hx} {hy-0.8*s} C{hx+1.1*s} {hy-1.9*s} {hx+2.2*s} {hy-0.4*s} {hx} {hy+s} Z', mark)
    out += R(-top - 0.45, -H - 1.0, 2 * top + 0.9, 1.1, '#4a3f63', 0.5)            # lid rim
    out += P(f'M{-top+0.4} {-H-1.0} C{-top+0.8} {-H-2.3} {top-0.8} {-H-2.3} {top-0.4} {-H-1.0} Z', '#5d5077')   # lid dome
    out += R(1.2, -H - 2.05, 1.6, 0.5, '#3a3150', 0.25)                              # sip hole
    out += R(-top + 0.5, -H + 0.6, 1.0, H - 1.6, '#ffffff', 0.5, ' opacity="0.35"')
    out += steam(0.2, -H - 2.4, 0.8)
    return out, 2 * top + 1, H + 9

def drinks():
    a, _, _ = takeaway_cup(PINK, PINK_D)
    b, _, _ = takeaway_cup(GREEN, GREEN_D, '#cfe3d6')
    return f'<g transform="translate(-6 0)">{a}</g><g transform="translate(6.5 0)">{b}</g>', 24, 21

# ------------------------------------------------------------------ PR-CUP-S07 mugs + cake
def mug(body, body_d, body_l, motif, mc=CREAM):
    w, h = 8.4, 9.0
    out = P(f'M{w/2-0.3} {-h+2.2} C{w/2+3.6} {-h+1.6} {w/2+3.8} {-2.8} {w/2-0.3} {-2.2} L{w/2-0.3} {-3.6} '
            f'C{w/2+2.2} {-3.9} {w/2+2.1} {-h+3.4} {w/2-0.3} {-h+3.5} Z', body_d)              # handle
    out += P(f'M{-w/2} {-h} L{w/2} {-h} L{w/2} -1.0 Q{w/2} 0 {w/2-1.0} 0 L{-w/2+1.0} 0 Q{-w/2} 0 {-w/2} -1.0 Z', body)
    out += P(f'M{w/2-1.6} {-h} L{w/2} {-h} L{w/2} -1.0 Q{w/2} 0 {w/2-1.0} 0 L{w/2-1.6} 0 Z', body_d)
    out += R(-w / 2 + 0.5, -h + 1.4, 0.9, h - 2.8, body_l, 0.45, ' opacity="0.8"')
    out += E(0, -h, w / 2, 1.15, body_l) + E(0, -h + 0.05, w / 2 - 0.55, 0.82, COCOA) + E(0.5, -h + 0.25, w / 2 - 1.6, 0.42, COCOA_D)
    for x, y, c in ((-1.4, -h - 0.15, '#ffffff'), (0.6, -h - 0.35, PINK_L), (1.8, -h + 0.05, '#ffffff')):   # marshmallows
        out += R(x - 0.6, y - 0.45, 1.2, 0.9, c, 0.3)
    cx, cy = -0.4, -h / 2 + 0.2
    if motif == 'heart':
        out += P(f'M{cx} {cy+1.3} C{cx-2.6} {cy-0.4} {cx-1.3} {cy-2.3} {cx} {cy-1.0} C{cx+1.3} {cy-2.3} {cx+2.6} {cy-0.4} {cx} {cy+1.3} Z', mc)
    elif motif == 'star':
        pts = ' '.join(f'{cx + (1.8 if i % 2 == 0 else 0.75) * math.sin(i * math.pi / 5):.2f},{cy - (1.8 if i % 2 == 0 else 0.75) * math.cos(i * math.pi / 5):.2f}' for i in range(10))
        out += f'<polygon points="{pts}" fill="{mc}"></polygon>'
    elif motif == 'flake':
        for a in range(3):
            t = a * math.pi / 3
            out += f'<line x1="{cx - 1.8*math.cos(t):.2f}" y1="{cy - 1.8*math.sin(t):.2f}" x2="{cx + 1.8*math.cos(t):.2f}" y2="{cy + 1.8*math.sin(t):.2f}" stroke="{mc}" stroke-width="0.42" stroke-linecap="round"></line>'
    elif motif == 'tree':
        out += P(f'M{cx} {cy-2.0} L{cx+1.7} {cy+1.2} L{cx-1.7} {cy+1.2} Z', mc) + R(cx - 0.3, cy + 1.2, 0.6, 0.7, mc)
    elif motif == 'stripes':
        for y in (-h + 2.6, -h + 4.2, -h + 5.8):
            out += R(-w / 2, y, w - 1.6, 0.6, mc) + R(w / 2 - 1.6, y, 1.6, 0.6, CREAM_D)
    out += steam(0.2, -h - 0.6, 0.75, 0.28)
    return out, w + 3.5, h + 7

MUGS = [('#2d6a52', '#245744', '#3d8064', 'tree', 'คุณพ่อ'), (BURG, BURG_D, '#a23a4a', 'heart', 'คุณแม่'),
        ('#34446e', '#283658', '#45578a', 'flake', 'พี่ชาย'), (PINK, PINK_D, PINK_L, 'star', 'เสี่ยวเยว่'),
        (LAV, LAV_D, LAV_L, 'stripes', 'น้องชาย')]

def mugs_row():
    out, x = '', -26
    for body, d, l, m, _ in MUGS:
        g, _, _ = mug(body, d, l, m)
        out += f'<g transform="translate({x} 0)">{g}</g>'
        x += 13
    return out, 64, 16

def _strawberry(x, y, s=1.0):
    return (P(f'M{x} {y+1.5*s} C{x-1.4*s} {y+0.6*s} {x-1.3*s} {y-0.9*s} {x} {y-0.9*s} C{x+1.3*s} {y-0.9*s} {x+1.4*s} {y+0.6*s} {x} {y+1.5*s} Z', RED)
            + P(f'M{x+0.2*s} {y+1.3*s} C{x+1.1*s} {y+0.5*s} {x+1.2*s} {y-0.6*s} {x+0.4*s} {y-0.85*s} L{x+0.2*s} {y-0.9*s} Z', RED_D)
            + P(f'M{x-0.9*s} {y-0.8*s} L{x} {y-1.5*s} L{x+0.9*s} {y-0.8*s} L{x} {y-0.55*s} Z', '#3d8064')
            + C(x - 0.4 * s, y + 0.1 * s, 0.13 * s, '#f4c2cc') + C(x + 0.3 * s, y + 0.5 * s, 0.13 * s, '#f4c2cc'))

def _holly(x, y, s=1.0):
    leaf = lambda a: (f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'
                      + P('M0 0 C0.8 -0.6 1.6 -0.4 2.2 -1.0 C2.4 -0.4 3.0 -0.2 3.6 -0.4 C3.2 0.3 3.0 0.8 3.4 1.2 C2.6 1.1 2.0 1.4 1.6 1.0 C1.0 1.3 0.4 0.8 0 0 Z', '#2d6a52')
                      + '</g>')
    return leaf(-20) + leaf(200) + C(x - 0.3 * s, y - 0.5 * s, 0.6 * s, RED) + C(x + 0.5 * s, y - 0.1 * s, 0.6 * s, RED_D) + C(x - 0.5 * s, y - 0.7 * s, 0.18 * s, '#ffb0b6')

def cake():
    r, ry, H, base = 11.0, 2.6, 9.5, -2.2
    top = base - H
    out = E(0.6, -1.0, 15.5, 3.0, '#c9bfd2') + E(0, -1.4, 15.5, 2.9, '#ece6f1') + E(0, -1.6, 12.8, 2.2, '#f7f3f9')   # plate
    out += E(0, base, r, ry, '#ddd3d6') + R(-r, top, 2 * r, H, '#f8f2ec')
    out += P(f'M{r-4.2} {top} L{r} {top} L{r} {base} A{r} {ry} 0 0 1 {r-4.2} {base+ry*0.67} Z', '#e3d8da')
    out += R(-r, base - 2.6, 2 * r, 1.5, LAV) + R(r - 4.2, base - 2.6, 4.2, 1.5, LAV_D)          # lavender ribbon band
    for x in (-8, -4, 0, 4, 8):
        out += C(x, base - 1.85, 0.32, LAV_L)
    drips = [(-8.5, 2.6), (-4.8, 3.8), (-1.2, 2.0), (2.4, 3.4), (6.0, 2.2), (9.0, 3.0)]
    pts = []
    n = 60
    for i in range(n + 1):
        x = -r + 2 * r * i / n
        y = top + ry * math.sqrt(max(0, 1 - (x / r) ** 2))
        for dx, L in drips:
            y += L * math.exp(-((x - dx) / 0.75) ** 4)
        pts.append(f'{x:.2f} {y:.2f}')
    out += P(f'M{-r} {top} L' + ' L'.join(pts) + f' L{r} {top} A{r} {ry} 0 0 0 {-r} {top} Z', PINK)
    for dx, L in drips:
        y = top + ry * math.sqrt(max(0, 1 - (dx / r) ** 2)) + L - 0.6
        out += C(dx, y, 0.62, PINK)
    out += E(0, top, r, ry, PINK) + E(0, top - 0.25, r - 0.8, ry - 0.55, '#fbf6f2')
    for x in (-7.5, -2.5, 2.5, 7.5):
        out += C(x, top - 0.9, 1.0, '#ffffff') + C(x + 0.25, top - 1.35, 0.55, '#f4efea')       # cream dollops (back rim)
    for x in (-5.0, 0, 5.0):
        out += _strawberry(x, top - 1.6, 1.0)
    out += R(-4.3, top - 4.6, 8.6, 3.0, '#5a3a2c', 0.5) + R(-4.0, top - 4.3, 8.0, 2.4, '#6b4636', 0.4)   # chocolate plaque
    out += f'<text x="0" y="{top - 2.55:.2f}" text-anchor="middle" font-family="EP Hanzi, sans-serif" font-size="1.75" fill="#f8efe6">圣诞快乐</text>'
    out += _holly(-7.4, top + 0.8, 0.85) + _strawberry(7.6, top + 0.9, 0.9)
    out += R(-r + 0.8, top + 3.2, 1.1, H - 6.8, '#ffffff', 0.5, ' opacity="0.6"')
    return out, 32, 20

def cake_slice():
    out = E(0.4, -0.9, 8.6, 2.0, '#c9bfd2') + E(0, -1.2, 8.6, 1.9, '#ece6f1') + E(0, -1.35, 6.8, 1.4, '#f7f3f9')
    x0, x1, yb, yt = -4.6, 3.6, -1.6, -7.8
    out += P(f'M{x0} {yt} L{x1} {yt} L{x1 + 2.6} {yt - 1.6} L{x0 + 4.8} {yt - 2.4} Z', '#fbf6f2')    # top face
    out += P(f'M{x1} {yt} L{x1 + 2.6} {yt - 1.6} L{x1 + 2.6} {yb - 1.6} L{x1} {yb} Z', '#ebdfd8')       # outer frosted side
    out += P(f'M{x1 + 2.0} {yt - 1.2} L{x1 + 2.6} {yt - 1.6} L{x1 + 2.6} {yt + 1.4} Q{x1 + 2.3} {yt + 2.4} {x1 + 2.0} {yt + 1.2} Z', PINK)
    lay = [(yt, 0.9, '#fbf6f2'), (yt + 0.9, 1.6, '#f1dcc8'), (yt + 2.5, 0.9, '#fbf6f2'), (yt + 3.4, 1.6, '#f1dcc8'), (yt + 5.0, 1.2, '#e9d1bd')]
    for y, hh, c in lay:
        out += R(x0, y, x1 - x0, hh, c)
    for x in (-3.4, -1.2, 1.0, 3.0):
        out += E(x, yt + 2.95, 0.75, 0.42, RED)
    out += R(x0, yt, x1 - x0, 0.5, PINK)
    out += _strawberry(x0 + 4.0, yt - 2.0, 0.8)
    return out, 18, 12

# ------------------------------------------------------------------ PR-CAMERA (S07 self-timer on a tripod)
def _leg(x0, y0, x1, y1, w0, w1, c, cl):
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang), math.cos(ang)
    q = lambda x, y, w, s: f'{x + nx*w*s:.2f} {y + ny*w*s:.2f}'
    out = P(f'M{q(x0, y0, w0, 1)} L{q(x1, y1, w1, 1)} L{q(x1, y1, w1, -1)} L{q(x0, y0, w0, -1)} Z', c)
    out += P(f'M{q(x0, y0, w0, 1)} L{q(x1, y1, w1, 1)} L{q(x1, y1, 0, 1)} L{q(x0, y0, 0, 1)} Z', cl)
    mx, my = x0 + (x1 - x0) * 0.5, y0 + (y1 - y0) * 0.5
    out += f'<circle cx="{mx:.2f}" cy="{my:.2f}" r="{w0*0.95:.2f}" fill="#24222c"></circle>'
    return out

def tripod_phone():
    head = -62.0
    out = _leg(0, head + 1, 3.0, -2.0, 0.9, 0.5, '#2f2c38', '#4a4658')               # back leg (behind)
    out += _leg(0, head + 1, -15.0, 0, 1.1, 0.6, '#3b3846', '#5a566c')
    out += _leg(0, head + 1, 15.0, 0, 1.1, 0.6, '#34313f', '#4d495f')
    for x in (-15.0, 15.0):
        out += E(x, 0, 1.3, 0.55, '#24222c')
    out += E(3.0, -2.0, 1.1, 0.45, '#24222c')
    out += R(-1.1, head - 5.0, 2.2, 7.0, '#5a566c', 0.4) + R(0.3, head - 5.0, 0.8, 7.0, '#3b3846', 0.3)   # centre column
    out += R(-2.6, head - 1.2, 5.2, 2.6, '#3b3846', 0.8)                                               # leg hub
    out += R(-1.8, head - 7.4, 3.6, 2.6, '#2f2c38', 0.5) + R(1.6, head - 6.6, 3.6, 0.8, '#4a4658', 0.4)   # pan head + handle
    # phone, landscape, back facing us (dusty-rose case)
    pw, ph = 16.0, 7.8
    py = head - 8.0
    out += R(-pw / 2, py - ph, pw, ph, '#d39aa6', 1.0) + R(-pw / 2, py - 1.4, pw, 1.4, '#b97f8c', 0.7)
    out += R(-1.2, py - ph - 0.7, 2.4, ph + 1.4, '#2f2c38', 0.4)                                        # clamp
    out += R(-pw / 2 + 0.8, py - ph + 0.8, 4.4, 4.4, '#b97f8c', 1.0)                                    # camera bump
    out += C(-pw / 2 + 2.1, py - ph + 2.1, 1.0, '#1b1924') + C(-pw / 2 + 2.1, py - ph + 2.1, 0.45, '#3d3a5a')
    out += C(-pw / 2 + 2.1, py - ph + 4.0, 1.0, '#1b1924') + C(-pw / 2 + 2.1, py - ph + 4.0, 0.45, '#3d3a5a')
    out += C(-pw / 2 + 4.0, py - ph + 2.1, 0.55, '#fff4e4')
    out += C(-pw / 2 + 4.0, py - ph + 2.1, 2.6, 'url(#propHalo)')                                     # blinking timer light
    out += R(-pw / 2 + 0.5, py - ph + 0.4, pw - 1.0, 0.7, '#ffffff', 0.35, ' opacity="0.3"')
    hx, hy, s = 3.6, py - ph / 2 + 0.6, 0.85
    out += P(f'M{hx} {hy+s} C{hx-2.2*s} {hy-0.4*s} {hx-1.1*s} {hy-1.9*s} {hx} {hy-0.8*s} C{hx+1.1*s} {hy-1.9*s} {hx+2.2*s} {hy-0.4*s} {hx} {hy+s} Z', '#f4c2cc')
    return out, 34, 80

def phone_timer():
    pw, ph = 16.0, 7.8
    out = R(-pw / 2, -ph, pw, ph, '#2a2633', 1.0) + R(-pw / 2, -1.2, pw, 1.2, '#1e1b26', 0.7)
    sx, sy, sw, sh = -pw / 2 + 0.45, -ph + 0.45, pw - 0.9, ph - 0.9
    out += R(sx, sy, sw, sh, 'url(#phoneTimer)', 0.6)
    out += P(f'M{sx + 1.0} {sy + sh} L{sx + 2.6} {sy + 2.4} L{sx + 4.2} {sy + sh} Z', '#2d6a52', ' opacity="0.75"')     # tree in preview
    for i in range(9):
        out += C(sx + 1.2 + i * 1.6, sy + 1.2 + 0.5 * math.sin(i * 1.3), 0.22, '#ffe7c4', ' opacity="0.8"')
    for f in (1 / 3, 2 / 3):
        out += R(sx + sw * f, sy, 0.06, sh, '#ffffff', 0, ' opacity="0.35"') + R(sx, sy + sh * f, sw, 0.06, '#ffffff', 0, ' opacity="0.35"')
    out += C(-0.6, -ph / 2, 2.3, '#1b1924', ' opacity="0.45"')
    out += f'<text x="-0.6" y="{-ph/2 + 1.15:.2f}" text-anchor="middle" font-family="EP Pinyin, Inter, sans-serif" font-size="3.3" font-weight="700" fill="#ffffff">3</text>'
    out += C(pw / 2 - 1.9, -ph / 2, 1.05, '#ffffff') + C(pw / 2 - 1.9, -ph / 2, 0.78, '#f4f1f6')        # shutter
    out += C(sx + 1.0, sy + 0.9, 0.5, '#ffe7c4')                                                       # timer icon
    out += f'<text x="{sx + 1.8:.2f}" y="{sy + 1.25:.2f}" font-family="EP Pinyin, Inter, sans-serif" font-size="0.9" fill="#ffffff">10s</text>'
    return out, 17, 9

# ------------------------------------------------------------------ PR-MONEY (generic illustration, no real note design)
NOTE_C = {100: ('#e48f8a', '#c4625e', '#f6c3bc', 'หนึ่งร้อยบาท'), 500: ('#b39ad6', '#8a6fb8', '#ddd0f0', 'ห้าร้อยบาท'),
          1000: ('#b8a593', '#8e7a68', '#dccfc2', 'หนึ่งพันบาท')}

def banknote(v=500):
    w, h = 15.6, 7.2
    c, cd, cl, word = NOTE_C[v]
    out = R(-w / 2, -h, w, h, c, 0.3) + R(-w / 2 + 0.45, -h + 0.45, w - 0.9, h - 0.9, cl, 0.2) + R(-w / 2 + 0.75, -h + 0.75, w - 1.5, h - 1.5, c, 0.15)
    out += R(-w / 2 + 0.75, -h + 0.75, 4.6, h - 1.5, cd, 0.15)                                    # left panel
    for i in range(6):                                                                          # flower rosette
        a = i * math.pi / 3
        out += E(-w / 2 + 3.05 + 1.05 * math.cos(a), -h / 2 + 1.05 * math.sin(a), 0.85, 0.85, cl, ' opacity="0.55"')
    out += C(-w / 2 + 3.05, -h / 2, 0.75, cl)
    for k in range(4):                                                                          # wavy guilloche
        y = -h + 1.6 + k * 1.3
        d = f'M{-w/2 + 5.6} {y}' + ''.join(f' Q{-w/2 + 6.2 + j*1.2} {y - 0.45 if j % 2 == 0 else y + 0.45} {-w/2 + 6.8 + j*1.2} {y}' for j in range(0, 7, 1))
        out += f'<path d="{d}" fill="none" stroke="{cl}" stroke-width="0.12" opacity="0.7"></path>'
    out += E(w / 2 - 2.9, -h / 2 + 0.2, 1.9, 2.3, cl, ' opacity="0.75"')                           # plain watermark oval
    out += f'<text x="{w/2 - 1.0:.2f}" y="{-h + 2.0:.2f}" text-anchor="end" font-family="EP Pinyin, Inter, sans-serif" font-size="1.4" font-weight="700" fill="{cd}">{v}</text>'
    out += f'<text x="{-w/2 + 5.8:.2f}" y="{-1.15:.2f}" font-family="EP Pinyin, Inter, sans-serif" font-size="2.3" font-weight="800" fill="#ffffff">{v}</text>'
    out += f'<text x="{0.7:.2f}" y="{-h + 2.0:.2f}" text-anchor="middle" font-family="EP Thai Bold, sans-serif" font-size="0.85" fill="{cd}">{word}</text>'
    out += f'<text x="{-w/2 + 3.05:.2f}" y="{-1.2:.2f}" text-anchor="middle" font-family="EP Pinyin, Inter, sans-serif" font-size="1.3" font-weight="700" fill="{cl}">฿</text>'
    return out, w, h

def notes_fan():
    out = ''
    for v, dx, rot in ((100, -9.5, -10), (1000, 9.5, 10), (500, 0, 0)):
        g, _, _ = banknote(v)
        out += f'<g transform="translate({dx} {-0.4 if v != 500 else 0}) rotate({rot} 0 -3.6)">{g}</g>'
    return out, 36, 11

SHEET3 = [
    ('PR-DRINK', 'เครื่องดื่มร้อน 2 แก้ว (ร้าน 热饮)', 'S01', drinks),
    ('PR-CUP-S07', 'แก้วโกโก้ร้อน 5 ใบ คนละสี', 'S07', mugs_row),
    ('PR-CUP-S07', 'เค้กคริสต์มาส 圣诞快乐', 'S07', cake),
    ('PR-CUP-S07', 'เค้กแบ่งชิ้น (เสริม ใช้หรือไม่ก็ได้)', 'S07', cake_slice),
    ('PR-CAMERA', 'มือถือคุณแม่บนขาตั้ง (ด้านหลัง)', 'S07', tripod_phone),
    ('PR-CAMERA', 'หน้าจอตั้งเวลา นับ 3 2 1', 'S07', phone_timer),
    ('PR-MONEY', 'ธนบัตร 500 บาท (ภาพประกอบ)', 'S02 · S03A', lambda: banknote(500)),
    ('PR-MONEY', '100 · 500 · 1000 บาท สำหรับคำถามทบทวน', 'S08', notes_fan),
]

DEFS += ('<linearGradient id="phoneTimer" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#4a3d6e"></stop>'
         '<stop offset="0.65" stop-color="#8a6a96"></stop><stop offset="1" stop-color="#c98b9c"></stop></linearGradient>')
