# Illustrated props (screen space). Anchor = bottom-centre on the floor (x, y); s = px per cm at that depth.
# 2-3 tone block shading, light from the left, soft contact shadow. Real-world sizes in cm.
from env import shade, uid, T, EN, TH

def _sh(x, y, w, s, op=.35):
    return f'<ellipse cx="{x+w*.08*s:.1f}" cy="{y:.1f}" rx="{w*.55*s:.1f}" ry="{max(1.5, w*.09*s):.1f}" fill="#3a2e2a" opacity="{op}" filter="url(#soft2)"/>'

def G(x, y, s, inner):
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">{inner}</g>'

def drill(x, y, s, col='#2a9d8f', flip=False):
    """cordless drill standing on its battery (28 cm tall)"""
    d, l = shade(col, -.25), shade(col, .22)
    f = ' scale(-1,1)' if flip else ''
    g = (f'<g transform="scale(1,1){f}">'
         '<rect x="-9" y="-6" width="18" height="6" rx="1.5" fill="#24262c"/><rect x="-9" y="-6" width="18" height="2" rx="1" fill="#3a3d45"/>'
         f'<rect x="-8" y="-10" width="16" height="5" rx="1" fill="{col}"/>'
         f'<path d="M -4,-10 L 3,-10 L 5,-20 L -2,-20 Z" fill="#2b2d33"/><path d="M -4,-10 L -1,-10 L 1,-20 L -2,-20 Z" fill="#3a3d45"/>'
         f'<path d="M -6,-20 L 10,-20 C 13,-20 14,-22 14,-24 L 14,-27 C 14,-29 12,-30 10,-30 L -7,-30 C -9,-30 -10,-28 -10,-26 L -10,-23 C -10,-21 -8,-20 -6,-20 Z" fill="{col}"/>'
         f'<path d="M -7,-30 L 10,-30 C 12,-30 14,-29 14,-27 L -10,-27 C -10,-29 -9,-30 -7,-30 Z" fill="{l}"/>'
         f'<path d="M -6,-20 L 10,-20 C 13,-20 14,-22 14,-23 L -10,-23 C -10,-21 -8,-20 -6,-20 Z" fill="{d}"/>'
         '<rect x="14" y="-28.5" width="5" height="7" rx="1" fill="#2b2d33"/><rect x="19" y="-27" width="3" height="4" fill="#b9bec6"/><rect x="22" y="-25.8" width="7" height="1.6" fill="#d7dbe1"/>'
         '<rect x="-3" y="-28" width="7" height="2" rx="1" fill="#24262c"/><circle cx="-6" cy="-25" r="1.3" fill="#f0e6d0"/></g>')
    return _sh(x, y, 18, s) + G(x, y, s, g)

def toolbox(x, y, s, col='#e2604a', open_=True):
    """plastic toolbox 50 x 26 x 24 cm, front view with a hint of top"""
    d, l = shade(col, -.25), shade(col, .2)
    g = (f'<rect x="-25" y="-22" width="50" height="22" rx="2.5" fill="{col}"/><rect x="-25" y="-4" width="50" height="4" rx="1.5" fill="{d}"/>'
         f'<rect x="-25" y="-22" width="50" height="3" fill="{l}"/><rect x="-6" y="-18" width="12" height="5" rx="1" fill="#2b2d33"/><rect x="-4" y="-17" width="8" height="2" fill="#c9cdd4"/>'
         '<rect x="-22" y="-12" width="4" height="7" rx="1" fill="#2b2d33"/><rect x="18" y="-12" width="4" height="7" rx="1" fill="#2b2d33"/>')
    if open_:
        g += (f'<path d="M -25,-22 L 25,-22 L 22,-27 L -22,-27 Z" fill="#2b2d33"/>'
              f'<path d="M -25,-22 L 25,-22 L 28,-46 L -22,-46 Z" fill="{shade(col,-.12)}"/><path d="M -22,-46 L 28,-46 L 28,-43 L -22,-43 Z" fill="{l}"/>'
              # tools sticking up out of the tray
              '<rect x="-18" y="-36" width="3" height="12" rx="1" fill="#e9b04a" transform="rotate(-8 -16 -30)"/><rect x="-17" y="-40" width="1.2" height="6" fill="#c9cdd4" transform="rotate(-8 -16 -30)"/>'
              '<rect x="-10" y="-34" width="3.4" height="10" rx="1" fill="#2a9d8f"/><rect x="-9" y="-38" width="1.2" height="5" fill="#c9cdd4"/>'
              '<path d="M 0,-24 L 3,-38 L 6,-38 L 4,-24 Z M 6,-24 L 5,-38 L 8,-38 L 10,-24 Z" fill="#d0503c"/>'
              '<rect x="12" y="-31" width="12" height="7" rx="1" fill="#f2efe8"/><rect x="12" y="-31" width="12" height="2" fill="#d0503c"/>')
    return _sh(x, y, 54, s) + G(x, y, s, g)

def reel(x, y, s, col='#e2604a'):
    """cable reel on a frame, 34 cm"""
    d = shade(col, -.25)
    g = ('<path d="M -14,0 L -10,-30 M 14,0 L 10,-30" stroke="#3a3d45" stroke-width="2.4"/><path d="M -10,-30 L 10,-30" stroke="#3a3d45" stroke-width="2.4"/>'
         f'<circle cx="0" cy="-15" r="14" fill="{col}"/><circle cx="0" cy="-15" r="14" fill="none" stroke="{d}" stroke-width="2"/>'
         '<circle cx="0" cy="-15" r="10.5" fill="#2b2d33"/>' + ''.join(f'<circle cx="0" cy="-15" r="{r}" fill="none" stroke="#3d4048" stroke-width=".6"/>' for r in (5, 7, 9))
         + f'<circle cx="0" cy="-15" r="4" fill="{col}"/><rect x="-3" y="-17" width="6" height="4" rx="1" fill="#f2efe8"/><circle cx="-1.2" cy="-15" r=".6" fill="#2b2d33"/><circle cx="1.2" cy="-15" r=".6" fill="#2b2d33"/>')
    return _sh(x, y, 32, s) + G(x, y, s, g)

def carton(x, y, s, w=50, h=34, top=10, label='', col='#c9a274', seed=0):
    """corrugated carton, front + top (top = apparent depth in cm on screen)"""
    d, l = shade(col, -.18), shade(col, .2)
    g = (f'<path d="M {-w/2},{-h} L {w/2},{-h} L {w/2-top*.35},{-h-top} L {-w/2+top*.35},{-h-top} Z" fill="{l}"/>'
         f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="{col}"/><rect x="{-w/2}" y="{-h}" width="{w*.14}" height="{h}" fill="{shade(col,.06)}"/>'
         f'<rect x="{w/2-w*.12}" y="{-h}" width="{w*.12}" height="{h}" fill="{d}"/>'
         f'<rect x="-4" y="{-h-top}" width="8" height="{top}" fill="#d9c9ad" opacity=".9"/><rect x="-4" y="{-h}" width="8" height="{h*.35}" fill="#d9c9ad" opacity=".9"/>'
         f'<path d="M {-w/2+3},{-h*.25} L {w/2-3},{-h*.25}" stroke="{d}" stroke-width=".6" stroke-dasharray="2 2"/>')
    if label:
        g += f'<rect x="{-w/2+5}" y="{-h*.68}" width="{min(w-10, len(label)*3.2+6)}" height="9" fill="#fbf8f2"/>' + T(-w / 2 + 8, -h * .68 + 6.6, label, 5, '#4a3a2a', 700)
        g += '<path d="M 10,-8 l 4,-4 l 4,4 M 14,-12 l 0,8" stroke="#4a3a2a" stroke-width=".8" fill="none"/>'
    return _sh(x, y, w, s) + G(x, y, s, g)

def bucket(x, y, s, label='#3d7fd0'):
    g = ('<path d="M -13,-30 L 13,-30 L 11,0 L -11,0 Z" fill="#f2efe9"/><path d="M 5,-30 L 13,-30 L 11,0 L 4,0 Z" fill="#dcd7ce"/>'
         f'<rect x="-12.4" y="-22" width="24.8" height="10" fill="{label}"/><rect x="4.6" y="-22" width="7.8" height="10" fill="{shade(label,-.2)}"/>'
         '<ellipse cx="0" cy="-30" rx="13" ry="2.6" fill="#e6e1d8"/><path d="M -13,-28 C -13,-40 13,-40 13,-28" stroke="#9aa0aa" stroke-width="1" fill="none"/>'
         '<path d="M -6,-30 C -6,-26 -3,-24 -3,-21" stroke="#e9e2d6" stroke-width="1.6" fill="none" opacity=".8"/>')
    return _sh(x, y, 28, s) + G(x, y, s, g)

def sawhorse(x, y, s, w=90, col='#d79a58'):
    """wooden sawhorse 75 cm tall, front view: splayed legs + top beam"""
    d = shade(col, -.25); l = shade(col, .2)
    g = (f'<path d="M {-w/2+6},-70 L {-w/2-4},0 L {-w/2+2},0 L {-w/2+12},-70 Z M {w/2-6},-70 L {w/2+4},0 L {w/2-2},0 L {w/2-12},-70 Z" fill="{col}"/>'
         f'<path d="M {-w/2+14},-70 L {-w/2+8},-2 L {-w/2+12},-2 L {-w/2+18},-70 Z M {w/2-14},-70 L {w/2-8},-2 L {w/2-12},-2 L {w/2-18},-70 Z" fill="{d}"/>'
         f'<rect x="{-w/2}" y="-76" width="{w}" height="8" fill="{col}"/><rect x="{-w/2}" y="-76" width="{w}" height="2.4" fill="{l}"/><rect x="{-w/2}" y="-70" width="{w}" height="2" fill="{d}"/>'
         f'<path d="M {-w/2+2},-40 L {w/2-2},-40" stroke="{d}" stroke-width="2.4"/>')
    return _sh(x, y, w, s) + G(x, y, s, g)

def worklight(x, y, s, col='#e2604a'):
    """tripod LED work light 160 cm; returns (svg, lamp_screen_xy)"""
    g = ('<path d="M 0,-110 L -30,0 M 0,-110 L 28,0 M 0,-110 L 4,6" stroke="#2f3238" stroke-width="2"/><path d="M 0,-110 L 0,-150" stroke="#2f3238" stroke-width="2.6"/>'
         f'<rect x="-16" y="-170" width="32" height="22" rx="2" fill="{col}"/><rect x="-16" y="-170" width="32" height="4" fill="{shade(col,.2)}"/>'
         '<rect x="-13" y="-165" width="26" height="14" rx="1" fill="#fffbea"/><path d="M -16,-150 L -20,-146 M 16,-150 L 20,-146" stroke="#2f3238" stroke-width="2"/>')
    return _sh(x, y, 60, s) + G(x, y, s, g), (x, y - 158 * s)

def ladder(x, y, s, h=150, col='#c9cdd4'):
    """aluminium A-frame step ladder, front view"""
    d = shade(col, -.2)
    g = (f'<path d="M -24,0 L -9,{-h} M 24,0 L 9,{-h}" stroke="{col}" stroke-width="4"/><path d="M -20,0 L -7,{-h+6} M 20,0 L 7,{-h+6}" stroke="{d}" stroke-width="2.4"/>'
         + ''.join(f'<rect x="{-24+15*f+1:.1f}" y="{-h*f-2:.1f}" width="{48-30*f-2:.1f}" height="4" fill="{d}"/><rect x="{-24+15*f+1:.1f}" y="{-h*f-2:.1f}" width="{48-30*f-2:.1f}" height="1.4" fill="#eef0f3"/>' for f in (.25, .5, .75))
         + f'<rect x="-12" y="{-h-6}" width="24" height="7" rx="1" fill="#e2604a"/><rect x="-26" y="-3" width="8" height="3" fill="#2b2d33"/><rect x="18" y="-3" width="8" height="3" fill="#2b2d33"/>')
    return _sh(x, y, 50, s) + G(x, y, s, g)

def board_stack(x, y, s, w=120, n=6, face='#f3efe8', core='#8db596', band='#f7f4ee', top=14, film=None):
    """stack of 16 mm boards lying flat, seen from the front with a visible top"""
    g = ''
    for i in range(n):
        yy = -i * 1.8
        g += f'<rect x="{-w/2}" y="{yy-1.8:.1f}" width="{w}" height="1.8" fill="{band if i%3 else core}"/>'
    yt = -n * 1.8
    g += f'<path d="M {-w/2},{yt:.1f} L {w/2},{yt:.1f} L {w/2-top*.4},{yt-top:.1f} L {-w/2+top*.4},{yt-top:.1f} Z" fill="{face}"/>'
    if film:
        g += f'<path d="M {-w/2+w*.3},{yt:.1f} L {w/2},{yt:.1f} L {w/2-top*.4},{yt-top:.1f} L {-w/2+w*.42},{yt-top:.1f} Z" fill="{film}" opacity=".8"/>'
    return _sh(x, y, w, s, .3) + G(x, y, s, g)

def tape_measure(x, y, s, ext=0):
    g = ('<rect x="-4" y="-7.5" width="8" height="7.5" rx="2.2" fill="#2b2d33"/><rect x="-4" y="-7.5" width="8" height="2.6" rx="1.2" fill="#cf5a43"/><circle cx="0" cy="-3.4" r="1.6" fill="#4a4e5c"/>')
    if ext:
        g += f'<rect x="4" y="-1.4" width="{ext}" height="1.4" fill="#f0e6c8"/>' + ''.join(f'<rect x="{4+i*2.5:.1f}" y="-1.4" width=".25" height="{.9 if i%4 else 1.4}" fill="#2b2d33"/>' for i in range(int(ext / 2.5)))
    return G(x, y, s, g)

def level(x, y, s, w=60):
    g = (f'<rect x="{-w/2}" y="-5" width="{w}" height="5" rx="1" fill="#e2604a"/><rect x="{-w/2}" y="-5" width="{w}" height="1.4" fill="#ef8a74"/>'
         '<rect x="-5" y="-4.2" width="10" height="3" rx="1.4" fill="#bfe7b0"/><circle cx="0" cy="-2.7" r=".8" fill="#fff"/>')
    return _sh(x, y, w, s, .3) + G(x, y, s, g)
