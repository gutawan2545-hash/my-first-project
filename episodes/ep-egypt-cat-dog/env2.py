"""Detailed shared environments for the polish pass (same look as the upgraded shots 1–3):
layered fore/mid/background, textured mud-brick, stone, wood and sand, light beams with dust, AO at contact lines.
All in 540x960 design units. Light direction is given per set so characters' rim filters can match."""
import random
from core import glow, motes, contact
from env import jar, palm, pyramid, glyph_band, column, oil_lamp

def bricks(x0, y0, x1, y1, col, seed=4, op=(.25, .55)):
    r = random.Random(seed); out = ''
    for row, y in enumerate(range(y0, y1, 22)):
        off = 0 if row % 2 else 26
        for x in range(x0 - off, x1, 52):
            out += f'<rect x="{x + r.uniform(-2, 2):.0f}" y="{y}" width="50" height="20" rx="2" fill="{col}" opacity="{r.uniform(*op):.2f}"/>'
    return out

def basket(x, y, s=1, grain=True):
    g_ = ('<path d="M -34,-40 C -20,-60 20,-60 34,-40 Z" fill="#e8c27a"/><path d="M -10,-52 C 0,-58 14,-56 30,-42 L 34,-40 L 0,-40 Z" fill="#c89a52"/>'
          + ''.join(f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="#a87a3a"/>' for cx, cy in [(-18, -46), (-4, -50), (10, -47), (20, -44), (-10, -43), (4, -44)])) if grain else ''
    return (f'<g transform="translate({x},{y}) scale({s})">{g_}<path d="M -38,-40 L 38,-40 L 30,0 L -30,0 Z" fill="#b07a42"/>'
            '<path d="M 10,-40 L 38,-40 L 30,0 L 8,0 Z" fill="#8a5a30"/><path d="M -38,-40 L -20,-40 L -16,0 L -30,0 Z" fill="#cc955a"/>'
            + ''.join(f'<path d="M {-36+i*2},{-32+i*8} L {36-i*2},{-32+i*8}" stroke="#6e4426" stroke-width="2" opacity=".55"/>' for i in range(4))
            + '<rect x="-40" y="-44" width="80" height="7" rx="3" fill="#8a5a30"/></g>')

def sack(x, y, s=1, col='#d8c09a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -30,0 C -40,-40 -30,-70 -14,-80 L -18,-92 L 18,-92 L 14,-80 C 30,-70 40,-40 30,0 Z" fill="{col}"/>'
            '<path d="M 6,-80 C 26,-68 34,-40 30,0 L 14,0 C 20,-30 18,-60 6,-80 Z" fill="#000" opacity=".18"/>'
            '<path d="M -16,-84 L 16,-84" stroke="#8a6a44" stroke-width="4"/><path d="M -22,-40 C -10,-36 10,-36 22,-40" stroke="#b8a07a" stroke-width="1.4" fill="none"/></g>')

def herbs(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M 0,0 L 0,30" stroke="#5a3a24" stroke-width="2"/>'
            + ''.join(f'<path d="M 0,30 C {dx},{50+i*6} {dx*1.4},{70+i*8} {dx*.8},{90+i*6}" stroke="#6a8a4a" stroke-width="5" fill="none" stroke-linecap="round"/>' for i, dx in enumerate((-10, -4, 3, 9)))
            + '</g>')

def storeroom(beam_x=380, seed=6, window=True, warm=True):
    """Mud-brick granary storeroom: shelves with jars, hanging herbs, sacks and baskets, straw floor,
    a high window throwing a warm beam down-left, AO along the wall base. Floor line at y 700."""
    r = random.Random(seed)
    wall = ('<rect x="-80" y="-80" width="700" height="800" fill="url(#e2-terra)"/>' + bricks(-80, -10, 640, 700, '#6e3426', seed)
            + bricks(-80, -10, 640, 700, '#b8694a', seed + 1, (.0, .18)))
    win = ''
    if window:
        win = (f'<g transform="translate({beam_x-64},70)"><rect x="-8" y="-8" width="144" height="186" rx="4" fill="#3a1c1c"/>'
               '<rect x="0" y="0" width="128" height="170" fill="url(#e2-winSky)"/><circle cx="84" cy="128" r="16" fill="#fff0c8"/>'
               '<path d="M 0,140 L 40,110 L 80,140 Z" fill="#c96a5a" opacity=".8"/>'
               f'<g fill="#5a2a36">{palm(36, 168, 110, 6, True, seed)}</g>'
               '<rect x="0" y="150" width="128" height="20" fill="#c98a5a"/><rect x="-14" y="-14" width="156" height="10" fill="#a85a3e"/>'
               '<rect x="-14" y="170" width="156" height="10" fill="#7a3a2a"/></g>')
    shelf = ('<rect x="-80" y="300" width="250" height="12" fill="#5a2a22"/><rect x="-80" y="312" width="250" height="6" fill="#3a1a18" opacity=".6"/>'
             + jar(-10, 300, .9, '#b56a42') + jar(46, 300, .7, '#c98a5a') + jar(100, 300, .8, '#9a5a3a') + jar(148, 300, .55, '#c27a4a')
             + '<rect x="400" y="380" width="220" height="12" fill="#5a2a22"/>' + jar(450, 380, .6, '#a86a44') + jar(500, 380, .75, '#b8784a'))
    hang = herbs(220, -10, 1.0) + herbs(270, -10, .8)
    floor = ('<path d="M -80,700 L 640,700 L 640,1080 L -80,1080 Z" fill="url(#e2-earth)"/>'
             + ''.join(f'<path d="M {r.uniform(-60,620):.0f},{r.uniform(712,1040):.0f} l {r.uniform(8,18):.0f},{r.uniform(-4,2):.0f}" stroke="#e0a868" stroke-width="1.4" opacity="{r.uniform(.35,.7):.2f}"/>' for _ in range(46))
             + '<rect x="-80" y="694" width="720" height="22" fill="#2a1014" opacity=".35" filter="url(#b8)"/>')   # AO wall/floor
    props = (sack(40, 704, 1.0) + sack(92, 708, .8, '#c9b08a') + basket(520, 706, 1.1) + basket(452, 712, .8) + jar(600, 706, 1.1, '#a05a36'))
    light = ''
    if window:
        light = (f'<g style="mix-blend-mode:screen"><path d="M {beam_x-64},76 L {beam_x+64},76 L {beam_x-40},820 L {beam_x-330},820 Z" fill="url(#e2-sunBeam)" filter="url(#b8)"/></g>'
                 + f'<path d="M {beam_x-330},740 L {beam_x-40},740 L {beam_x+10},820 L {beam_x-300},830 Z" fill="#ffd9a0" opacity=".22" filter="url(#b8)"/>'
                 + glow(beam_x, 160, 260, 'sunGlow', cls='', op=.3))
    dust = f'<g class="dustdrift" style="animation-duration:18s">{motes(seed + 50, (beam_x - 320, 120, beam_x + 40, 720), 24, "#ffe6c0")}</g>'
    tint = '<rect x="-80" y="-80" width="700" height="1120" fill="#7a2a4a" opacity=".08" style="mix-blend-mode:soft-light"/>'
    return dict(back=wall + win + shelf + hang + floor, props=props, light=light + dust, tint=tint)

def temple_hall(lamp_x=470):
    """Night temple hall: carved glyph wall, two columns, offering table with lamps, tiled floor (y 820)."""
    wall = ('<rect x="-80" y="-80" width="700" height="1120" fill="url(#templeDark)"/><rect x="-80" y="-80" width="700" height="1120" fill="#000" filter="url(#stone)" opacity=".45"/>'
            + ''.join(f'<path d="M -80,{y} L 640,{y}" stroke="#14142a" stroke-width="2"/>' for y in range(40, 820, 70))
            + '<rect x="150" y="90" width="240" height="560" fill="#262a48" opacity=".8"/>'
            + ''.join(glyph_band(166 + i * 38, 110, 26, 520, 30 + i, '#7c84c0', 'none') for i in range(6))
            + '<rect x="146" y="84" width="248" height="8" fill="#c8a04a" opacity=".8"/><rect x="146" y="650" width="248" height="8" fill="#8a6a2e" opacity=".8"/>')
    cols = f'<g filter="url(#b1)">{column(40, 40, 820, 64, True, 4)}{column(500, 40, 820, 64, True, 6)}</g>'
    floor = ('<path d="M -80,820 L 640,820 L 640,1080 L -80,1080 Z" fill="#23243a"/>'
             + ''.join(f'<path d="M {x},820 L {270 + (x-270)*1.8:.0f},1080" stroke="#33354f" stroke-width="1.4"/>' for x in range(-60, 640, 70))
             + ''.join(f'<path d="M -80,{y} L 640,{y}" stroke="#33354f" stroke-width="1.4"/>' for y in (850, 900, 970))
             + '<rect x="-80" y="812" width="720" height="18" fill="#05040a" opacity=".45" filter="url(#b8)"/>')
    table = (f'<rect x="{lamp_x-60}" y="740" width="120" height="14" fill="#5a4a3a"/><rect x="{lamp_x-52}" y="754" width="10" height="66" fill="#4a3a2e"/>'
             f'<rect x="{lamp_x+42}" y="754" width="10" height="66" fill="#3a2e24"/>' + oil_lamp(lamp_x - 30, 740, .9, 200) + oil_lamp(lamp_x + 26, 740, .7, 150)
             + f'<ellipse cx="{lamp_x}" cy="736" rx="18" ry="6" fill="#c8a04a"/><circle cx="{lamp_x-6}" cy="728" r="7" fill="#7a9a4a"/><circle cx="{lamp_x+6}" cy="730" r="6" fill="#b8492e"/>')
    dust = f'<g class="dustdrift" style="animation-duration:20s">{motes(77, (60, 200, 520, 800), 22, "#ffe2b8")}</g>'
    return dict(back=wall + cols + floor, props=table, light=dust)

def desert_vista(seed=3):
    """Wide desert at day: layered dunes with ripple lines, three pyramids, palm clusters, rocks and scrub."""
    r = random.Random(seed)
    sky_ = '<rect x="-200" y="-120" width="1000" height="700" fill="url(#skyDay)"/>' + glow(110, 160, 260, 'sunGlow', cls='', op=.8) + '<circle cx="110" cy="160" r="26" fill="#fff7e4"/>'
    far = (pyramid(440, 520, 220, False, .45) + pyramid(300, 520, 140, False, .55) + pyramid(560, 520, 110, False, .6)
           + '<rect x="-200" y="512" width="1000" height="30" fill="#e2c896" opacity=".8"/>')
    mid = ('<path d="M -200,560 C 0,520 200,566 380,532 C 520,508 640,548 800,522 L 800,1080 L -200,1080 Z" fill="#d8b47a"/>'
           + ''.join(f'<path d="M {x},{y} q 30,-6 60,0" stroke="#c49a60" stroke-width="1.6" fill="none" opacity=".7"/>' for x, y in [(r.uniform(-150, 700), r.uniform(570, 660)) for _ in range(16)])
           + palm(-40, 610, 200, 6, False, seed) + palm(10, 616, 150, -4, False, seed + 1) + palm(640, 600, 210, -8, False, seed + 2))
    near = ('<path d="M -200,700 C 40,660 300,712 800,664 L 800,1080 L -200,1080 Z" fill="#e6c48a"/>'
            + ''.join(f'<path d="M {x},{y} q 40,-8 80,0" stroke="#d2a86a" stroke-width="2" fill="none" opacity=".75"/>' for x, y in [(r.uniform(-150, 700), r.uniform(720, 920)) for _ in range(22)])
            + ''.join(f'<g transform="translate({x},{y})"><ellipse rx="{w}" ry="{w*.45:.0f}" fill="#a8845a"/><ellipse cx="{-w*.3:.0f}" cy="{-w*.15:.0f}" rx="{w*.6:.0f}" ry="{w*.3:.0f}" fill="#c8a272"/></g>'
                      for x, y, w in [(-60, 760, 26), (640, 740, 30), (120, 940, 18)])
            + ''.join(f'<path d="M {x},{y} l -6,-16 M {x},{y} l 0,-20 M {x},{y} l 7,-15" stroke="#8a8a4a" stroke-width="2.2" stroke-linecap="round"/>' for x, y in [(-30, 760), (600, 744), (180, 950), (700, 900)]))
    fg = '<g filter="url(#b8)"><path d="M -200,1000 C 100,940 300,990 800,930 L 800,1080 L -200,1080 Z" fill="#c49a5e"/></g>'
    return dict(sky=sky_, far=far, mid=mid, near=near, fg=fg)

def scribe_desk(x0=40, y0=110, w=460, h=560):
    """Top-down scribe's desk: dark wood, a papyrus sheet (x0,y0,w,h), reed pens, ink palette, lamp glow.
    Returns (under, over): draw `under`, then the graphic on the sheet, then `over`."""
    wood = ('<rect x="-80" y="-80" width="700" height="1120" fill="#3a2420"/>'
            + ''.join(f'<path d="M -80,{y} C 100,{y+6} 300,{y-6} 640,{y+4}" stroke="#2a1814" stroke-width="{1 + (y % 3)}" fill="none" opacity=".7"/>' for y in range(-60, 1060, 26))
            + glow(x0 + w * .7, y0 + h * .35, 520, 'lampGlow', cls='', op=.55))
    sheet = (f'<rect x="{x0+8}" y="{y0+12}" width="{w}" height="{h}" fill="#0a0612" opacity=".45" filter="url(#b8)"/>'
             f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#papyrusG)"/><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#000" filter="url(#papyrus)" opacity=".5"/>'
             f'<rect x="{x0-10}" y="{y0-16}" width="{w+20}" height="26" rx="12" fill="#c8a670"/><rect x="{x0-10}" y="{y0-16}" width="{w+20}" height="8" rx="4" fill="#e0c48e"/>'
             f'<rect x="{x0-10}" y="{y0+h-10}" width="{w+20}" height="26" rx="12" fill="#b08c58"/>')
    over = ('<g transform="translate(70,840) rotate(-18)"><rect x="-90" y="-26" width="180" height="52" rx="6" fill="#5a3a2a"/><rect x="-90" y="-26" width="180" height="10" rx="5" fill="#7a5238"/>'
            '<ellipse cx="-50" cy="2" rx="14" ry="10" fill="#141014"/><ellipse cx="-14" cy="2" rx="14" ry="10" fill="#a83a2a"/><rect x="14" y="-6" width="68" height="14" rx="3" fill="#2a1a14"/></g>'
            '<path d="M 330,880 L 520,800" stroke="#c8a466" stroke-width="5" stroke-linecap="round"/><path d="M 514,802 L 524,798" stroke="#141014" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M 350,910 L 530,850" stroke="#b8945a" stroke-width="4" stroke-linecap="round"/>'
            f'<g class="dustdrift" style="animation-duration:22s">{motes(88, (40, 100, 520, 900), 16, "#ffe6c0")}</g>')
    return wood + sheet, over

DEFS2 = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="e2-terra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2228"/><stop offset=".55" stop-color="#7e3e34"/><stop offset="1" stop-color="#9a5238"/></linearGradient>
<linearGradient id="e2-earth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8643e"/><stop offset="1" stop-color="#4e2622"/></linearGradient>
<linearGradient id="e2-winSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a8a"/><stop offset=".5" stop-color="#e07a6a"/><stop offset="1" stop-color="#ffc98a"/></linearGradient>
<linearGradient id="e2-sunBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2b0" stop-opacity="0"/></linearGradient>
</defs></svg>'''
