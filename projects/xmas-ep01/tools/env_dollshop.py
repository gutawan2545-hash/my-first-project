"""Phase 03 sheet 5: ENV-05 doll / toy shop (S03C — Mama finds a cute gift).

Same technique as the approved rooms. A cosy toy shop: dusty-lavender walls, honey-wood shelving
(kept muted so the frame is not yellow), plush bunnies / elephants / ducks, dolls in boxes, a dollhouse,
a toy train on the top shelf, a shop window with snow, a store tree and warm-white string lights.
No teddy bears anywhere: the pink teddy bear (PR-BEAR) is the hero prop in Phase 04, so the round
pedestal at front-right is left empty for it. Extra (CH-EX option B): one shopper browsing the shelves.

Run: python3 -I tools/env_dollshop.py
Out: assets/environments/dollshop.svg, dollshop-cast.svg, src/generated/env_dollshop.ts
"""
import json, math, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import extras  # noqa: E402
from env_living import P, rect, glow, EXTRA_DEFS, W, H, FLOOR, STAND  # noqa: E402
from env_toolshop import place  # noqa: E402

root = ch.root
rnd = random.Random(15)
WOOD, WOOD_D, WOOD_L = '#8a6a5a', '#6e5246', '#a3826f'

def wall():
    out = rect(0, 0, W, FLOOR, '#6f6486')
    out += f'<rect width="{W}" height="{FLOOR}" filter="url(#blotch)" opacity="0.3"></rect>'
    for x in range(40, W, 120):      # tiny star pattern wallpaper
        for y in range(70, FLOOR - 60, 110):
            yy = y + (55 if (x // 120) % 2 else 0)
            out += f'<circle cx="{x}" cy="{yy}" r="3" fill="#867ba0"></circle>'
    out += rect(0, 0, W, 22, '#5a5072') + rect(0, FLOOR - 16, W, 18, '#463d5a')
    return out

def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorWood)')
    for i, y in enumerate([724, 752, 788, 834, 892, 964, 1050]):
        out += f'<path d="M0 {y} L{W} {y}" stroke="#4a362e" stroke-width="{1.4 + i*0.35:.1f}" opacity="0.5"></path>'
    # round rug under the pedestal area
    out += f'<ellipse cx="1420" cy="900" rx="330" ry="70" fill="#8a78b8" opacity="0.85"></ellipse>'
    out += f'<ellipse cx="1420" cy="900" rx="300" ry="60" fill="none" stroke="#e8a7b4" stroke-width="6" opacity="0.8"></ellipse>'
    return out

# ---------- toys (cut-out shapes, no outlines) ----------
def bunny(x, y, s, c, cs):
    e = (f'<ellipse cx="{x}" cy="{y}" rx="{16*s:.1f}" ry="{18*s:.1f}" fill="{c}"></ellipse>'
         f'<circle cx="{x}" cy="{y-24*s:.1f}" r="{13*s:.1f}" fill="{c}"></circle>'
         f'<ellipse cx="{x-6*s:.1f}" cy="{y-46*s:.1f}" rx="{4*s:.1f}" ry="{13*s:.1f}" fill="{c}"></ellipse>'
         f'<ellipse cx="{x+6*s:.1f}" cy="{y-46*s:.1f}" rx="{4*s:.1f}" ry="{13*s:.1f}" fill="{cs}"></ellipse>'
         f'<ellipse cx="{x+5*s:.1f}" cy="{y+2*s:.1f}" rx="{9*s:.1f}" ry="{14*s:.1f}" fill="{cs}" opacity="0.6"></ellipse>'
         f'<circle cx="{x-4*s:.1f}" cy="{y-26*s:.1f}" r="{1.6*s:.1f}" fill="#2a2230"></circle><circle cx="{x+4*s:.1f}" cy="{y-26*s:.1f}" r="{1.6*s:.1f}" fill="#2a2230"></circle>')
    return e

def elephant(x, y, s, c, cs):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{22*s:.1f}" ry="{17*s:.1f}" fill="{c}"></ellipse>'
            f'<circle cx="{x}" cy="{y-22*s:.1f}" r="{15*s:.1f}" fill="{c}"></circle>'
            f'<ellipse cx="{x-15*s:.1f}" cy="{y-22*s:.1f}" rx="{9*s:.1f}" ry="{11*s:.1f}" fill="{cs}"></ellipse>'
            f'<ellipse cx="{x+15*s:.1f}" cy="{y-22*s:.1f}" rx="{9*s:.1f}" ry="{11*s:.1f}" fill="{cs}"></ellipse>'
            + P(f'M{x-4*s:.1f} {y-16*s:.1f} L{x+4*s:.1f} {y-16*s:.1f} L{x+3*s:.1f} {y-2*s:.1f} L{x-3*s:.1f} {y-2*s:.1f} Z', c)
            + f'<circle cx="{x-5*s:.1f}" cy="{y-25*s:.1f}" r="{1.6*s:.1f}" fill="#2a2230"></circle><circle cx="{x+5*s:.1f}" cy="{y-25*s:.1f}" r="{1.6*s:.1f}" fill="#2a2230"></circle>')

def duck(x, y, s, c, cs):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{18*s:.1f}" ry="{13*s:.1f}" fill="{c}"></ellipse>'
            f'<circle cx="{x-6*s:.1f}" cy="{y-17*s:.1f}" r="{10*s:.1f}" fill="{c}"></circle>'
            + P(f'M{x-15*s:.1f} {y-17*s:.1f} L{x-25*s:.1f} {y-14*s:.1f} L{x-15*s:.1f} {y-11*s:.1f} Z', '#d9824a')
            + f'<ellipse cx="{x+6*s:.1f}" cy="{y+1*s:.1f}" rx="{9*s:.1f}" ry="{7*s:.1f}" fill="{cs}"></ellipse>'
            f'<circle cx="{x-8*s:.1f}" cy="{y-19*s:.1f}" r="{1.5*s:.1f}" fill="#2a2230"></circle>')

def doll_box(x, y, c):
    """Boxed doll: window box with a doll (black hair) in a dress."""
    out = rect(x, y - 96, 56, 96, c) + rect(x + 6, y - 84, 44, 74, '#f4ece2')
    out += f'<circle cx="{x+28}" cy="{y-66}" r="9" fill="#f3d3b8"></circle>' + P(f'M{x+18} {y-66} C{x+18} {y-80} {x+38} {y-80} {x+38} {y-66} L{x+40} {y-50} L{x+36} {y-50} L{x+36} {y-66} L{x+20} {y-66} L{x+20} {y-50} L{x+16} {y-50} Z', '#1c1820')
    out += P(f'M{x+20} {y-56} L{x+36} {y-56} L{x+42} {y-18} L{x+14} {y-18} Z', rnd.choice(['#b8232f', '#8a78b8', '#e8a7b4', '#2d6a52']))
    out += rect(x, y - 96, 56, 10, '#c99a4a')
    return out

def shelves():
    out = ''
    for ux, uw in ((300, 460), (1170, 460)):
        out += rect(ux, 150, uw, FLOOR - 150, WOOD_D) + rect(ux + 14, 166, uw - 28, FLOOR - 180, '#5b4a5e')
        out += rect(ux, 150, uw, 18, WOOD_L)
        for r, y in enumerate((280, 410, 540)):
            out += rect(ux + 14, y, uw - 28, 14, WOOD) + rect(ux + 14, y + 14, uw - 28, 4, WOOD_D)
            xs = range(ux + 50, ux + uw - 30, 64)
            for k, x in enumerate(xs):
                kind = (k + r + (ux // 300)) % 4
                if r == 1:
                    out += doll_box(x - 28, y, ['#d995a6', '#8a78b8', '#b9c6dc', '#e8a7b4'][k % 4])
                elif kind == 0:
                    out += bunny(x, y - 18, 1.3, '#f4ece2', '#d9cdb8')
                elif kind == 1:
                    out += elephant(x, y - 17, 1.2, '#9fb0c8', '#8496b0')
                elif kind == 2:
                    out += duck(x, y - 13, 1.2, '#f2e6c8', '#dcceaa')
                else:
                    out += bunny(x, y - 18, 1.3, '#b9a6d6', '#9c88bf')
        # bottom: lidded toy chest drawers
        out += rect(ux + 14, 560, uw - 28, FLOOR - 574, '#7a5d50') + rect(ux + uw / 2 - 2, 570, 4, FLOOR - 590, '#5e463c')
        out += rect(ux + uw / 4 - 16, 620, 32, 8, '#c99a4a', ' rx="4"') + rect(ux + 3 * uw / 4 - 16, 620, 32, 8, '#c99a4a', ' rx="4"')
        # top shelf: toy train / blocks
        out += train(ux + 40, 150) if ux < 1000 else blocks(ux + 60, 150)
        # string lights along the top
        out += P(f'M{ux-6} 176 C{ux+uw*0.25} 206 {ux+uw*0.75} 206 {ux+uw+6} 176', 'none', ' stroke="#2d5e4a" stroke-width="12" stroke-linecap="round"')
        for k in range(7):
            t = (k + 0.5) / 7; bx = ux + uw * t; by = 176 + 30 * 4 * t * (1 - t) * 0.75 + 8
            out += f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="5" fill="{["#fff1dc", "#e8a7b4", "#fff1dc", "#b9a6d6"][k % 4]}"></circle>'
    return out

def train(x, y):
    out = ''
    for i, c in enumerate(['#b8232f', '#2d6a52', '#8a78b8', '#c99a4a']):
        cx = x + i * 92
        out += rect(cx, y - 52, 78, 40, c, ' rx="4"') + f'<circle cx="{cx+18}" cy="{y-8}" r="9" fill="#2a2230"></circle><circle cx="{cx+60}" cy="{y-8}" r="9" fill="#2a2230"></circle>'
        if i == 0:
            out += rect(cx + 44, y - 82, 30, 32, c, ' rx="3"') + rect(cx + 8, y - 72, 12, 22, '#2a2230')
    return out

def blocks(x, y):
    out = ''
    for i, (c, ch_) in enumerate([('#e8a7b4', '圣'), ('#9fb0c8', '诞'), ('#b9a6d6', '快'), ('#f2e6c8', '乐')]):
        bx = x + i * 84
        out += rect(bx, y - 62, 60, 60, c, ' rx="4"') + P(f'M{bx+60} {y-62} L{bx+60} {y-2} L{bx+50} {y-2} L{bx+50} {y-62} Z', '#000', ' opacity="0.12"')
        out += f'<text x="{bx+30}" y="{y-20}" font-family="EP Hanzi, Noto Sans SC, sans-serif" font-size="34" font-weight="700" text-anchor="middle" fill="#3a2f4a">{ch_}</text>'
    return out

def window_and_tree():
    x0, x1, y0, y1 = 800, 1130, 170, 520
    out = rect(x0 - 16, y0 - 16, x1 - x0 + 32, y1 - y0 + 32, '#efe6d6') + rect(x0, y0, x1 - x0, y1 - y0, 'url(#sky)')
    out += P(f'M{x0} {y1-40} C{x0+80} {y1-70} {x0+200} {y1-50} {x1} {y1-70} L{x1} {y1} L{x0} {y1} Z', '#dfe4ee')
    for _ in range(26):
        out += f'<circle cx="{rnd.uniform(x0+8, x1-8):.0f}" cy="{rnd.uniform(y0+8, y1-60):.0f}" r="{rnd.choice([1.4, 2, 2.6])}" fill="#eef1f6"></circle>'
    out += rect((x0 + x1) / 2 - 4, y0, 8, y1 - y0, '#efe6d6') + rect(x0, (y0 + y1) / 2 - 4, x1 - x0, 8, '#efe6d6')
    # awning-style valance + garland
    for k in range(6):
        vx = x0 - 16 + k * (x1 - x0 + 32) / 6
        out += P(f'M{vx:.0f} {y0-20} L{vx + (x1-x0+32)/6:.0f} {y0-20} L{vx + (x1-x0+32)/6:.0f} {y0+10} C{vx + (x1-x0+32)/9:.0f} {y0+26} {vx + (x1-x0+32)/18:.0f} {y0+26} {vx:.0f} {y0+10} Z', '#b8232f' if k % 2 else '#f4ece2')
    out += rect(x0 - 26, y1 + 16, x1 - x0 + 52, 18, '#efe6d6')
    # window sill toys: a small rocking horse silhouette + snow globe
    out += f'<circle cx="{x1-70}" cy="{y1-10}" r="24" fill="#b9c6dc" opacity="0.9"></circle>' + rect(x1 - 92, y1 + 4, 44, 12, '#c99a4a', ' rx="3"') + P(f'M{x1-80} {y1-4} L{x1-70} {y1-26} L{x1-60} {y1-4} Z', '#2d6a52')
    # dollhouse under the window
    hx, hy = 885, FLOOR
    out += P(f'M{hx-6} {hy-104} L{hx+80} {hy-146} L{hx+166} {hy-104} Z', '#a24a6e') + rect(hx + 6, hy - 104, 148, 104, '#efe6d6')
    for (wx, wy) in ((hx + 22, hy - 92), (hx + 96, hy - 92), (hx + 22, hy - 44)):
        out += rect(wx, wy, 42, 34, '#f6dfc4') + rect(wx + 19, wy, 4, 34, '#efe6d6') + glow(wx + 21, wy + 17, 24, 0.35, 'bulbGlow')
    out += rect(hx + 100, hy - 48, 34, 48, '#8a78b8') + rect(hx + 6, hy - 54, 148, 5, '#d9cdb8')
    # store tree (far right corner)
    cx, top, base = 1790, 260, FLOOR
    for y0_, y1_, hw in [(top, top + 120, 58), (top + 70, top + 240, 92), (top + 160, base - 30, 124)]:
        out += P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx + hw} {y1_} Z', '#2d6a52') + P(f'M{cx} {y0_} L{cx - hw} {y1_} L{cx - hw*0.2} {y1_} Z', '#3a7a62')
    out += rect(cx - 14, base - 30, 28, 30, '#7a4f38')
    for i, (x, y) in enumerate([(1778, 350), (1808, 400), (1760, 450), (1822, 480), (1790, 540), (1740, 590), (1840, 600)]):
        out += f'<circle cx="{x}" cy="{y}" r="9" fill="{["#e8a7b4", "#8a78b8", "#b8232f", "#c99a4a"][i % 4]}"></circle>'
    out += P(f'M{cx} {top-20} L{cx+7} {top-4} L{cx+22} {top-4} L{cx+10} {top+6} L{cx+15} {top+22} L{cx} {top+12} L{cx-15} {top+22} L{cx-10} {top+6} L{cx-22} {top-4} L{cx-7} {top-4} Z', '#c99a4a')
    # door at far left (wreath)
    out += rect(40, 210, 210, FLOOR - 210, '#efe6d6') + rect(56, 226, 178, FLOOR - 226, '#4f6b5e') + rect(76, 250, 138, 170, 'url(#sky)')
    out += f'<circle cx="145" cy="335" r="42" fill="none" stroke="#2d5e4a" stroke-width="16"></circle>' + P('M135 372 L145 362 L155 372 L150 392 L145 380 L140 392 Z', '#b8232f')
    out += f'<circle cx="214" cy="520" r="7" fill="#c99a4a"></circle>'
    return out

def pendants():
    out = ''
    for x in (540, 965, 1410):
        out += rect(x - 2, 0, 4, 22, '#3a2f3a') + P(f'M{x-36} 54 C{x-36} 30 {x-22} 20 {x} 20 C{x+22} 20 {x+36} 30 {x+36} 54 Z', '#e8a7b4')
        out += f'<ellipse cx="{x}" cy="54" rx="27" ry="5" fill="#fff1dc"></ellipse>'
        out += P(f'M{x-27} 54 L{x+27} 54 L{x+150} {FLOOR} L{x-150} {FLOOR} Z', '#fff1dc', ' opacity="0.06" style="mix-blend-mode:screen" filter="url(#soft)"')
        out += glow(x, 60, 120, 0.5, 'lampGlow')
    return out

def pedestal():
    """Round display pedestal front-right, left EMPTY for PR-BEAR (Phase 04)."""
    cx, top = 1420, 700
    out = f'<ellipse cx="{cx + 20}" cy="{top + 166}" rx="170" ry="18" fill="#1b1220" opacity="0.45" filter="url(#soft)"></ellipse>'
    out += rect(cx - 140, top + 16, 280, 150, '#d995a6') + rect(cx - 140, top + 16, 60, 150, '#e8b6c2') + rect(cx + 90, top + 16, 50, 150, '#c27f92')
    out += f'<ellipse cx="{cx}" cy="{top + 166}" rx="140" ry="18" fill="#c27f92"></ellipse>'
    out += f'<ellipse cx="{cx}" cy="{top + 16}" rx="150" ry="24" fill="#f6efe4"></ellipse><ellipse cx="{cx}" cy="{top + 12}" rx="138" ry="18" fill="#fbf5ec"></ellipse>'
    # garland + bows round the rim
    out += P(f'M{cx-148} {top+30} C{cx-80} {top+64} {cx+80} {top+64} {cx+148} {top+30}', 'none', ' stroke="#2d5e4a" stroke-width="12" stroke-linecap="round"')
    for x in (cx - 140, cx, cx + 140):
        y = top + 34 + (22 if x == cx else 0)
        out += P(f'M{x} {y} C{x-18} {y-14} {x-22} {y+8} {x-4} {y+6} Z M{x} {y} C{x+18} {y-14} {x+22} {y+8} {x+4} {y+6} Z', '#b8232f')
    # little "NEW" tag stand (empty card, text-free so nothing is spoiled)
    out += rect(cx + 70, top - 40, 6, 46, '#c99a4a') + rect(cx + 52, top - 62, 44, 28, '#f4ece2', ' rx="3"')
    return out

def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#roomWarm)" style="mix-blend-mode:screen"></rect>'
            + f'<rect width="{W}" height="{H}" fill="url(#vignette)" opacity="0.7"></rect>')

DEFS = EXTRA_DEFS

def scene(people=''):
    base = rect(0, 0, W, FLOOR, '#6f6486') + rect(0, FLOOR, W, H - FLOOR, '#6b4f44')
    back = wall() + shelves() + window_and_tree() + floor()
    return (base + f'<g filter="url(#gouache)">{back}</g>' + pendants()
            + people
            + f'<g filter="url(#gouacheFine)">{pedestal()}</g>'
            + lighting()
            + f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def people():
    ex_b, gb = extras.ex_b()
    ch.VIEW.update(outfit='out'); mm, gm = ch.mama(); ch.VIEW.update(outfit='home')
    return f'<g opacity="0.96">{place(ex_b, gb, 520, 795, 0.92)}</g>' + place(mm, gm, 960, STAND, 1.1)

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    alldefs = f'<defs>{defs}{DEFS}</defs>'
    bg = scene(); wc = scene(people())
    for name, body in (('dollshop', bg), ('dollshop-cast', wc)):
        (root/f'assets/environments/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{body}</svg>')
    (root/'src/generated/env_dollshop.ts').write_text('// Generated by tools/env_dollshop.py — do not edit by hand.\n'
                                                      f'export const ENV_DOLLSHOP = {json.dumps(alldefs + bg)};\n'
                                                      f'export const ENV_DOLLSHOP_CAST = {json.dumps(alldefs + wc)};\n')
    full = alldefs + wc
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok dollshop · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
