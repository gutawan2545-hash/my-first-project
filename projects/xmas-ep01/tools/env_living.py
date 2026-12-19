"""Phase 03 sheet 1: ENV-02 living room + Christmas tree (S02, S04–S07).

Front view, flat wall + floor, same gouache / grain / paper filters as the approved Scene 01.
Palette: muted-purple wallpaper, dusty-pink curtains and rug, forest-green sofa, tree in red/gold/pink/purple.
Warm light comes from real sources (fireplace, tree lights, floor lamp, string lights); the window is cool night blue.
No story props here (numbered gifts, cat box, phone…): those are Phase 04.

Run: python3 -I tools/env_living.py
Out: assets/environments/living-room.svg, src/generated/env_living.ts
"""
import json, math, random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402

root = ch.root
W, H = 1920, 1080
FLOOR = 704          # wall/floor line
STAND = 905          # where characters' feet land in the scale check

def P(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}"{extra}></path>'

def rect(x, y, w, h, fill, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}></rect>'

def glow(cx, cy, r, op=1.0, grad='lampGlow'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})" opacity="{op}" style="mix-blend-mode:screen"></circle>'

rnd = random.Random(12)

# ---------------------------------------------------------------- wall
def wall():
    out = rect(0, 0, W, FLOOR, '#f3e5cf')
    out += ''.join(rect(x, 0, 30, FLOOR, '#efdec5') for x in range(10, W, 64))           # soft stripes
    out += ''.join(P(f'M{x} {y-5} L{x+4} {y} L{x} {y+5} L{x-4} {y} Z', '#e3a7b0', ' opacity="0.55"')
                   for x in range(42, W, 64) for y in range(70, 500, 72))                 # tiny diamonds
    out += rect(0, 0, W, 34, '#fbf4e8') + rect(0, 34, W, 6, '#e2d0b4')                    # crown moulding
    out += rect(0, 512, W, 192, '#faf3e7')                                                # wainscot
    out += ''.join(rect(x + 14, 540, 150, 140, 'none', ' stroke="#e6d8c2" stroke-width="5" rx="6"') for x in range(0, W, 178))
    out += rect(0, 506, W, 14, '#fffaf1') + rect(0, 518, W, 4, '#dcc9ab')                 # chair rail
    out += rect(0, FLOOR - 18, W, 20, '#d6c2a2')                                          # baseboard
    return out

# ---------------------------------------------------------------- floor + rug
def floor():
    out = rect(0, FLOOR, W, H - FLOOR, 'url(#floorWood)')
    vp = 960
    for x in range(-900, 2900, 120):                       # plank seams converge a little toward the back
        xt = vp + (x - vp) * 0.62
        out += f'<path d="M{xt:.0f} {FLOOR} L{x} {H}" stroke="#9a6a45" stroke-width="2" opacity="0.45"></path>'
    for i, y in enumerate([724, 752, 790, 840, 902, 978, 1064]):
        out += f'<path d="M0 {y} L{W} {y}" stroke="#9a6a45" stroke-width="{1.2 + i*0.3:.1f}" opacity="0.18"></path>'
    # cool window light on the floor
    out += P('M250 708 L660 708 L900 1080 L300 1080 Z', '#fff3dc', ' opacity="0.28" style="mix-blend-mode:screen" filter="url(#soft)"')
    # rug: dusty pink, burgundy border, ivory diamonds
    rug = 'M600 770 L1320 770 L1470 1030 L450 1030 Z'
    out += P('M592 776 L1328 776 L1482 1040 L438 1040 Z', '#8a5a3a', ' opacity="0.3" filter="url(#soft)"')
    out += P(rug, '#c43a44')
    out += P('M624 784 L1296 784 L1430 1014 L490 1014 Z', '#f0b3c0')
    out += P('M664 800 L1256 800 L1372 994 L548 994 Z', 'none', ' stroke="#f4ece2" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"')
    out += ''.join(P(f'M{x} {y-14} L{x+18} {y} L{x} {y+14} L{x-18} {y} Z', '#dc8ea0') for x, y in [(960, 850), (800, 910), (1120, 910), (960, 960)])
    out += ''.join(P(f'M{x} {y-6} L{x+8} {y} L{x} {y+6} L{x-8} {y} Z', '#f4ece2', ' opacity="0.85"') for x, y in [(960, 850), (800, 910), (1120, 910), (960, 960)])
    out += ''.join(f'<path d="M{x} 1031 L{x - 2} 1044" stroke="#f4ece2" stroke-width="3" stroke-linecap="round"></path>' for x in range(462, 1460, 18))
    return out

# ---------------------------------------------------------------- window with snowy night
def window():
    x0, y0, x1, y1 = 236, 150, 612, 498
    sky = rect(x0, y0, x1 - x0, y1 - y0, 'url(#skyHome)')
    roofs = P(f'M{x0} 420 L290 390 L340 420 L340 405 L400 372 L470 410 L470 398 L520 380 L612 420 L{x1} {y1} L{x0} {y1} Z', '#8f9cc4')
    snowcap = P('M236 420 L290 390 L340 420 L332 422 L290 398 L246 424 Z M340 405 L400 372 L470 410 L460 412 L400 380 L350 408 Z M470 398 L520 380 L612 420 L600 422 L520 388 L480 402 Z', '#ffffff')
    lit = ''.join(rect(x, y, 10, 13, '#ffe2b0', ' opacity="0.95"') for x, y in [(280, 440), (300, 440), (392, 424), (412, 446), (520, 430), (560, 452)])
    flakes = ''.join(f'<circle cx="{rnd.uniform(x0+8, x1-8):.0f}" cy="{rnd.uniform(y0+8, 410):.0f}" r="{rnd.choice([1.6, 2.2, 3])}" fill="#ffffff" opacity="{rnd.choice([0.7, 0.9, 1])}"></circle>' for _ in range(46))
    moon = '<circle cx="540" cy="214" r="26" fill="#fffaf0" opacity="0.9"></circle>' + glow(540, 214, 90, 0.6, 'moonGlow')
    clip = f'<clipPath id="winGlass"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"></rect></clipPath>'
    glass = f'<defs>{clip}</defs><g clip-path="url(#winGlass)">{sky}{moon}{roofs}{snowcap}{lit}{flakes}</g>'
    frame = (f'<rect x="{x0-14}" y="{y0-14}" width="{x1-x0+28}" height="{y1-y0+28}" fill="none" stroke="#fffaf2" stroke-width="16"></rect>'
             f'<path d="M{(x0+x1)/2} {y0} L{(x0+x1)/2} {y1} M{x0} {(y0+y1)/2 - 20} L{x1} {(y0+y1)/2 - 20}" stroke="#fffaf2" stroke-width="10"></path>'
             + rect(x0 - 34, y1 + 10, x1 - x0 + 68, 16, '#fffaf2') + rect(x0 - 30, y1 + 26, x1 - x0 + 60, 6, '#dcc9ab')
             + P(f'M{x0} {y1-18} C{x0+60} {y1-34} {x1-60} {y1-34} {x1} {y1-18} L{x1} {y1} L{x0} {y1} Z', '#eef1f6', ' opacity="0.9"'))
    # curtains (dusty pink) on a gold rod, tied back with burgundy
    rod = rect(170, 122, 508, 8, '#c99a4a') + '<circle cx="168" cy="126" r="9" fill="#c99a4a"></circle><circle cx="680" cy="126" r="9" fill="#c99a4a"></circle>'
    cl = 'M182 130 L292 130 C286 220 262 330 252 392 C266 452 252 540 246 612 L176 612 C180 520 176 420 182 130 Z'
    folds = '<path d="M206 140 C206 300 200 460 204 600 M232 140 C230 260 222 360 218 400 M226 410 C230 480 224 560 222 606" stroke="#a8303a" stroke-width="5" fill="none" stroke-linecap="round"></path>'
    tie = P('M190 384 C220 376 256 380 266 392 C254 404 220 408 190 402 Z', '#e0b45a')
    left = P(cl, '#cf4048') + folds + tie
    right = f'<g transform="translate(860 0) scale(-1 1)">{left}</g>'
    return glass + frame + left + right + rod

# ---------------------------------------------------------------- sofa under the window
def sofa():
    out = P('M150 560 C150 536 176 528 200 528 L650 528 C674 528 700 536 700 560 L700 640 L150 640 Z', '#3f7d5f')       # back
    out += P('M150 560 C150 536 176 528 200 528 L420 528 C330 534 220 546 160 596 Z', '#58977a', ' opacity="0.7"')
    out += P('M128 606 C128 588 140 580 160 580 L180 580 L180 712 L128 712 Z', '#336b51') + P('M670 580 L690 580 C710 580 722 588 722 606 L722 712 L670 712 Z', '#336b51')
    out += P('M176 640 L674 640 L674 706 L176 706 Z', '#38735a') + P('M176 640 L674 640 L674 654 L176 654 Z', '#58977a')
    out += rect(150, 712, 14, 14, '#3a2a1e') + rect(688, 712, 14, 14, '#3a2a1e')
    # cushions: red with ivory tree, ivory with red heart-diamond
    out += P('M206 578 C204 560 220 552 240 554 L304 560 C322 562 330 576 326 596 L320 632 L212 632 Z', '#b8232f')
    out += P('M266 572 L284 604 L248 604 Z', '#f4ece2') + rect(263, 604, 6, 8, '#f4ece2')
    out += P('M544 560 L610 554 C630 552 646 560 644 578 L638 632 L530 632 L524 596 C520 576 528 562 544 560 Z', '#f4ece2')
    out += P('M586 578 L600 592 L586 606 L572 592 Z', '#b8232f')
    # tartan throw over the arm
    out += f'<defs><clipPath id="throw"><path d="M640 572 L700 566 L716 700 L650 704 Z"></path></clipPath></defs><g clip-path="url(#throw)">{ch.tartan(630, 560, 720, 710)}</g>'
    return out

def floor_lamp():
    x = 86
    shade = P(f'M{x-46} 330 L{x+46} 330 L{x+32} 262 L{x-32} 262 Z', '#e9a3b2') + P(f'M{x-46} 330 L{x+46} 330 L{x+44} 322 L{x-44} 322 Z', '#c97b8e')
    pole = rect(x - 4, 330, 8, 370, '#2e2420') + P(f'M{x-30} 712 L{x+30} 712 L{x+22} 698 L{x-22} 698 Z', '#2e2420')
    return pole + shade

# ---------------------------------------------------------------- fireplace, mantel garland, stockings, wreath
def fireplace():
    cx = 960
    out = P(f'M{cx-230} 404 L{cx+230} 404 L{cx+230} {FLOOR} L{cx-230} {FLOOR} Z', '#fbf6ee')
    out += ''.join(rect(cx - 230 + (k % 2) * 30 + i * 60, 430 + j * 34, 54, 28, '#d9cdb8', ' rx="4"')
                   for j in range(8) for i in range(-1, 8) for k in [j] if -230 < -230 + (k % 2) * 30 + i * 60 + 54 <= 460) if False else ''
    out += ''.join(rect(cx - 226 + ((j % 2) * 28) + i * 58, 424 + j * 34, 50, 26, '#f1e8da', ' rx="4"')
                   for j in range(8) for i in range(8) if cx - 226 + ((j % 2) * 28) + i * 58 + 50 < cx + 228)
    out += rect(cx - 250, 392, 500, 22, '#fffbf4') + rect(cx - 250, 408, 500, 6, '#e2d3bc')   # mantel shelf
    opening = P(f'M{cx-126} {FLOOR} L{cx-126} 560 C{cx-126} 512 {cx+126} 512 {cx+126} 560 L{cx+126} {FLOOR} Z', '#4a2a26')
    out += P(f'M{cx-142} {FLOOR} L{cx-142} 556 C{cx-142} 498 {cx+142} 498 {cx+142} 556 L{cx+142} {FLOOR} Z', '#e4d6c0') + opening
    # small, calm fire (peach / warm white, not saturated yellow)
    logs = rect(cx - 70, 674, 140, 16, '#5a3a2a', ' rx="8"') + rect(cx - 56, 662, 112, 14, '#6b4532', ' rx="7"')
    fire = (P(f'M{cx-54} 664 C{cx-60} 628 {cx-30} 612 {cx-24} 584 C{cx-8} 606 {cx+6} 596 {cx+4} 566 C{cx+30} 594 {cx+56} 622 {cx+52} 664 Z', '#f08a5d') +
            P(f'M{cx-34} 664 C{cx-36} 640 {cx-16} 628 {cx-10} 610 C{cx} 626 {cx+10} 620 {cx+12} 602 C{cx+26} 626 {cx+38} 640 {cx+34} 664 Z', '#ffc58f') +
            P(f'M{cx-14} 664 C{cx-14} 650 {cx-4} 642 {cx} 632 C{cx+6} 644 {cx+14} 650 {cx+14} 664 Z', '#fff1dc'))
    out += logs + fire + glow(cx, 640, 160, 0.5, 'fireGlow')
    # garland along the mantel
    g = ''
    for i in range(13):
        x = cx - 246 + i * 41
        g += f'<ellipse cx="{x}" cy="{388 + (i % 2) * 4}" rx="30" ry="14" fill="{"#1f4a3a" if i % 2 else "#2d5e4a"}"></ellipse>'
    g += P(f'M{cx-250} 398 C{cx-210} 444 {cx-150} 444 {cx-110} 404 C{cx-70} 444 {cx-10} 444 {cx+30} 404 C{cx+70} 444 {cx+130} 444 {cx+170} 404 C{cx+200} 436 {cx+236} 438 {cx+250} 404', 'none', ' stroke="#2a5a46" stroke-width="16" stroke-linecap="round"')
    cols = ['#b8232f', '#c99a4a', '#e8a7b4', '#8a78b8']
    for i, (x, y) in enumerate([(cx-210, 430), (cx-150, 434), (cx-90, 420), (cx-20, 432), (cx+40, 420), (cx+100, 434), (cx+160, 422), (cx+220, 426), (cx-240, 386), (cx+240, 388), (cx-60, 380), (cx+80, 382)]):
        c = cols[i % 4]
        g += f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"></circle><circle cx="{x-2.5}" cy="{y-2.5}" r="2.4" fill="#ffffff" opacity="0.6"></circle>'
    bulbs = ''.join(f'<circle cx="{cx - 236 + i*37}" cy="{396 + 8*math.sin(i*1.3)}" r="3.4" fill="#ffe8c2"></circle>' + glow(cx - 236 + i*37, 396 + 8*math.sin(i*1.3), 16, 0.7, 'bulbGlow') for i in range(14))
    # stockings: red, green, pink, purple, ivory + a tiny one for the cat
    st = ''
    for i, (c, cuff) in enumerate([('#b8232f', '#f4ece2'), ('#1f4a3a', '#f4ece2'), ('#d995a6', '#f4ece2'), ('#8a78b8', '#f4ece2'), ('#f4ece2', '#b8232f')]):
        x = cx - 180 + i * 80
        st += f'<path d="M{x} 414 L{x} 440" stroke="#c99a4a" stroke-width="2"></path>'
        st += P(f'M{x-15} 438 L{x+15} 438 L{x+15} 486 C{x+15} 500 {x+28} 504 {x+30} 516 C{x+30} 530 {x+14} 532 {x+2} 526 L{x-15} 512 Z', c)
        st += rect(x - 18, 432, 36, 14, cuff, ' rx="4"')
        st += P(f'M{x-15} 500 L{x+5} 516', 'none', f' stroke="{cuff}" stroke-width="3" opacity="0.6"')
    x = cx + 210
    st += f'<path d="M{x} 414 L{x} 430" stroke="#c99a4a" stroke-width="2"></path>' + P(f'M{x-9} 428 L{x+9} 428 L{x+9} 456 C{x+9} 464 {x+16} 466 {x+17} 472 C{x+17} 480 {x+8} 481 {x+1} 478 L{x-9} 470 Z', '#e79a4a') + rect(x - 11, 424, 22, 9, '#f4ece2', ' rx="3"')
    # candles on the mantel
    cand = ''
    for x in (cx - 226, cx + 226):
        cand += rect(x - 8, 350, 16, 42, '#f4ece2') + rect(x - 8, 350, 5, 42, '#ffffff', ' opacity="0.5"') + P(f'M{x} 334 C{x-6} 342 {x-4} 350 {x} 350 C{x+4} 350 {x+6} 342 {x} 334 Z', '#ffc58f') + glow(x, 340, 40, 0.8, 'bulbGlow')
    # wreath above the mantel
    wr = ''
    for i in range(22):
        a = i / 22 * 2 * math.pi
        wr += f'<ellipse cx="{960 + 70*math.cos(a):.1f}" cy="{240 + 70*math.sin(a):.1f}" rx="26" ry="16" transform="rotate({math.degrees(a)+90:.0f} {960 + 70*math.cos(a):.1f} {240 + 70*math.sin(a):.1f})" fill="{"#1f4a3a" if i % 2 else "#2d5e4a"}"></ellipse>'
    for i in range(10):
        a = i / 10 * 2 * math.pi + 0.3
        wr += f'<circle cx="{960 + 72*math.cos(a):.1f}" cy="{240 + 72*math.sin(a):.1f}" r="6" fill="{cols[i % 4]}"></circle>'
    wr += P('M960 300 C930 286 914 296 916 312 C918 326 940 324 960 310 C980 324 1002 326 1004 312 C1006 296 990 286 960 300 Z', '#b8232f')
    wr += P('M954 306 L938 352 L952 348 L960 360 Z M966 306 L982 352 L968 348 L960 360 Z', '#9b1d27') + '<circle cx="960" cy="306" r="9" fill="#b8232f"></circle>'
    wr += '<path d="M960 120 L960 168" stroke="#c99a4a" stroke-width="3"></path>'
    return out + g + bulbs + st + cand + wr

# ---------------------------------------------------------------- Christmas tree (red, gold, pink, purple)
def tree():
    cx, top, base = 1560, 118, 742
    tiers = [(top + 30, 230, 64), (top + 130, 330, 104), (top + 250, 450, 146), (top + 380, 590, 190), (top + 500, base - 6, 226)]
    out = P(f'M{cx-150} {base+14} C{cx-150} {base-14} {cx+150} {base-14} {cx+150} {base+14} C{cx+150} {base+40} {cx-150} {base+40} {cx-150} {base+14} Z', '#f4ece2')   # tree skirt
    out += P(f'M{cx-150} {base+14} C{cx-150} {base+40} {cx+150} {base+40} {cx+150} {base+14} C{cx+110} {base+30} {cx-110} {base+30} {cx-150} {base+14} Z', '#b8232f')
    out += rect(cx - 18, base - 50, 36, 50, '#5a3a2a')
    for i, (y0, y1, hw) in enumerate(tiers):
        d = f'M{cx} {y0-60} C{cx-hw*0.4} {y0+ (y1-y0)*0.3} {cx-hw*0.8} {y1-30} {cx-hw} {y1} C{cx-hw*0.5} {y1+16} {cx+hw*0.5} {y1+16} {cx+hw} {y1} C{cx+hw*0.8} {y1-30} {cx+hw*0.4} {y0+(y1-y0)*0.3} {cx} {y0-60} Z'
        out += P(d, '#1f4a3a')
        out += P(f'M{cx} {y0-60} C{cx-hw*0.4} {y0+(y1-y0)*0.3} {cx-hw*0.8} {y1-30} {cx-hw} {y1} C{cx-hw*0.6} {y1+8} {cx-hw*0.3} {y1+10} {cx-hw*0.1} {y1+11} C{cx-hw*0.25} {y1-40} {cx-hw*0.15} {y0+20} {cx} {y0-60} Z', '#2d6a52')
        out += ''.join(f'<path d="M{cx-hw+k*hw/3:.0f} {y1-2} L{cx-hw+k*hw/3+hw/6:.0f} {y1+12} L{cx-hw+(k+1)*hw/3:.0f} {y1+2}" fill="#173a2d"></path>' for k in range(6))
    # gold tinsel garland: diagonal swags
    for y, hw in [(top + 150, 92), (top + 280, 138), (top + 410, 180), (top + 530, 214)]:
        out += f'<path d="M{cx-hw} {y} C{cx-hw/2} {y+46} {cx+hw/2} {y+6} {cx+hw} {y+40}" stroke="#c99a4a" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="1 7"></path>'
    # baubles
    cols = ['#b8232f', '#c99a4a', '#e8a7b4', '#8a78b8']
    spots = [(1528, 230), (1596, 268), (1500, 350), (1622, 380), (1560, 420), (1460, 470), (1650, 500), (1530, 540), (1600, 590), (1430, 620), (1690, 640), (1500, 668), (1580, 690), (1640, 690)]
    for i, (x, y) in enumerate(spots):
        r = 13 if i % 3 else 16
        out += f'<path d="M{x} {y-r-6} L{x} {y-r}" stroke="#c99a4a" stroke-width="2"></path><circle cx="{x}" cy="{y}" r="{r}" fill="{cols[i % 4]}"></circle>'
        out += f'<circle cx="{x-r*0.35:.1f}" cy="{y-r*0.35:.1f}" r="{r*0.28:.1f}" fill="#ffffff" opacity="0.55"></circle>'
    # bows
    for x, y in [(1478, 420), (1662, 552)]:
        out += P(f'M{x} {y} C{x-18} {y-14} {x-24} {y+6} {x-6} {y+4} Z M{x} {y} C{x+18} {y-14} {x+24} {y+6} {x+6} {y+4} Z', '#b8232f') + f'<circle cx="{x}" cy="{y+1}" r="4" fill="#9b1d27"></circle>'
    # warm string lights
    for i in range(40):
        t = i / 40
        y = top + 70 + t * 600
        hw = 40 + t * 200
        x = cx + hw * 0.9 * math.sin(i * 2.4)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.6" fill="#ffe8c2"></circle>' + glow(round(x), round(y), 18, 0.75, 'bulbGlow')
    # star
    star = ' '.join(f'{cx + (34 if k % 2 == 0 else 14) * math.sin(k * math.pi / 5):.1f},{top + 16 - (34 if k % 2 == 0 else 14) * math.cos(k * math.pi / 5):.1f}' for k in range(10))
    out += f'<polygon points="{star}" fill="#c99a4a"></polygon><polygon points="{star}" fill="#f2c46d" transform="translate({cx} {top+16}) scale(0.6) translate({-cx} {-top-16})"></polygon>'
    out += glow(cx, top + 16, 90, 0.7, 'bulbGlow')
    return out

def string_lights():
    out = '<path d="M0 64 Q240 118 480 70 Q720 118 960 70 Q1200 118 1440 70 Q1680 118 1920 64" stroke="#5a7a5c" stroke-width="2.4" fill="none"></path>'
    for i in range(1, 32):
        x = i * 60
        seg = (x % 480) / 480
        y = 70 + 46 * 4 * seg * (1 - seg) * 0.98
        out += f'<circle cx="{x}" cy="{y + 6:.0f}" r="4.2" fill="#ffe8c2"></circle>' + glow(x, round(y + 6), 22, 0.65, 'bulbGlow')
    return out

def wall_frame():
    # small framed snowflake print between window and fireplace (no family photo: that is the S07 payoff)
    x, y = 1290, 250
    return (rect(x - 44, y - 56, 88, 112, '#c99a4a') + rect(x - 36, y - 48, 72, 96, '#e9dfcf') +
            ch.flake(x, y, 22, '#8a78b8', 3.4) + ch.flake(x, y, 9, '#e8a7b4', 2))

# ---------------------------------------------------------------- lighting + finish
def lighting():
    return (f'<rect width="{W}" height="{H}" fill="url(#roomWarm)" style="mix-blend-mode:screen"></rect>'
            + glow(86, 330, 260, 0.5, 'lampGlow') + glow(1560, 430, 420, 0.3, 'lampGlow') + glow(960, 640, 380, 0.5, 'fireGlow')
            + glow(420, 330, 520, 0.35, 'sunGlow')
            + f'<rect width="{W}" height="{H}" fill="url(#homeVig)"></rect>')

EXTRA_DEFS = ('<linearGradient id="floorWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9945f"></stop><stop offset="1" stop-color="#dcac74"></stop></linearGradient>'
              '<radialGradient id="fireGlow"><stop offset="0" stop-color="#ffb98a" stop-opacity="0.75"></stop><stop offset="1" stop-color="#ffb98a" stop-opacity="0"></stop></radialGradient>'
              '<radialGradient id="moonGlow"><stop offset="0" stop-color="#cfe0ff" stop-opacity="0.6"></stop><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"></stop></radialGradient>'
              '<linearGradient id="skyHome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f97d6"></stop><stop offset="0.6" stop-color="#b4b9e6"></stop><stop offset="1" stop-color="#f2cfd8"></stop></linearGradient>'
              '<radialGradient id="sunGlow"><stop offset="0" stop-color="#fff6e4" stop-opacity="0.8"></stop><stop offset="1" stop-color="#fff6e4" stop-opacity="0"></stop></radialGradient>'
              '<radialGradient id="homeVig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#5a3428" stop-opacity="0"></stop><stop offset="1" stop-color="#5a3428" stop-opacity="0.28"></stop></radialGradient>'
              '<radialGradient id="roomWarm" cx="0.5" cy="0.62" r="0.6"><stop offset="0" stop-color="#fff0d8" stop-opacity="0.22"></stop><stop offset="1" stop-color="#ffc9a8" stop-opacity="0"></stop></radialGradient>')

def scene():
    back = wall() + wall_frame() + window() + fireplace() + floor()
    mid = sofa() + floor_lamp() + tree()
    base = rect(0, 0, W, FLOOR, '#f3e5cf') + rect(0, FLOOR, W, H - FLOOR, '#c9945f')   # under the filter, so wobbly edges never show white
    return (base + f'<g filter="url(#gouache)">{back}</g>'
            f'<g filter="url(#gouacheFine)">{mid}</g>'
            + string_lights() + lighting() +
            f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"></rect>')

def cast():
    chars = {'bb': ch.baba(), 'mm': ch.mama(), 'gg': ch.gege(), 'dd': ch.didi()}
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    chars['xy'] = (re.search(r'</defs>(.*)</svg>', xy, re.S).group(1), 566)
    S = 1.1
    out = ''
    for cid, x in [('bb', 560), ('mm', 760), ('xy', 960), ('gg', 1160), ('dd', 1340)]:
        g, ground = chars[cid]
        sc = S * (0.9 if cid == 'dd' else 1)
        out += f'<ellipse cx="{x+8}" cy="{STAND+4}" rx="{68*sc:.0f}" ry="10" fill="#1d1424" opacity="0.45" filter="url(#soft)"></ellipse>'
        out += f'<g transform="translate({x - 200*sc:.1f} {STAND - ground*sc:.1f}) scale({sc:.3f})">{g}</g>'
    out += f'<ellipse cx="1452" cy="{STAND+2}" rx="30" ry="6" fill="#1d1424" opacity="0.45" filter="url(#soft)"></ellipse><g transform="translate(1450 {STAND}) scale(1.0)">{ch.delta()}</g>'
    return out

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    alldefs = f'<defs>{defs}{xy_defs}{EXTRA_DEFS}</defs>'
    bg = scene()
    with_cast = bg + cast()
    (root/'assets/environments').mkdir(parents=True, exist_ok=True)
    (root/'assets/environments/living-room.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{bg}</svg>')
    (root/'assets/environments/living-room-cast.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{alldefs}{with_cast}</svg>')
    (root/'src/generated/env_living.ts').write_text('// Generated by tools/env_living.py — do not edit by hand.\n'
                                                    f'export const ENV_LIVING = {json.dumps(alldefs + bg)};\n'
                                                    f'export const ENV_LIVING_CAST = {json.dumps(alldefs + with_cast)};\n')
    full = alldefs + with_cast
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok living room · missing refs:', sorted(urls - ids))

if __name__ == '__main__':
    main()
