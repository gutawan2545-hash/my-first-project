"""The six Lin family characters, front view, lineup pose.
Local origin of every character = centre of the feet on the ground, y up is negative.
Each body part is its own <g id> so it can be rigged later."""
from lib import *

SKIN, SKIN_SH, SKIN_LT = "#f8dccb", "#ebb9a3", "#fde9dd"
CREAM, CREAM_SH = "#f2e3d5", "#dcc6b4"
BURG, BURG_SH, BURG_LT = "#843c49", "#672b38", "#9a4b58"
LID = "#f2cbb6"


def face_base(cx, cy, W, T, C, skin=SKIN, sh=SKIN_SH, ears=True, jaw=0.46, cheek=0.84, chin=1.03,
              hair_shadow=None, ear_y=(-6, 22), pre="x"):
    hp = head_path(W, T, C, jaw, cheek, chin)
    out = [f'<g id="{pre}-head" transform="translate({cx} {cy})" data-pivot="0,{C}">']
    if ears:
        y0, y1 = ear_y
        for s in (-1, 1):
            ed = (f"M {s*(W-4)},{y0} C {s*(W+12)},{y0-8} {s*(W+17)},{y1-2} {s*(W-2)},{y1+4} Z")
            out.append(part(ed, skin, sh, (s*3, 2), 2.2, pid=f"{pre}-ear-{'l' if s<0 else 'r'}",
                            inner=line(f"M {s*(W+1)},{y0+4} C {s*(W+9)},{y0+2} {s*(W+10)},{y1-6} {s*(W+1)},{y1-2}", 1.4, sh)))
    inner = ""
    if hair_shadow:
        inner += f'<path d="{hair_shadow}" fill="{sh}" opacity="0.85" transform="translate(4 8)"/>'
    # neck shadow under chin is drawn on the neck; soft side-of-nose / temple patches here
    out.append(part(hp, skin, sh, (9, 3), 2.6, pid=f"{pre}-face", inner=inner))
    out.append("</g>")
    return "".join(out)


def nose(x, y, s=1.0, color=INK):
    return (f'<g id="nose">{fill(f"M {x+1*s},{y-8*s} C {x+7*s},{y-2*s} {x+8*s},{y+5*s} {x+2*s},{y+7*s} C {x+5*s},{y+2*s} {x+4*s},{y-3*s} {x+1*s},{y-8*s} Z", SKIN_SH, 0.9)}'
            f'{line(f"M {x-1*s},{y-6*s} C {x+6*s},{y-1*s} {x+7*s},{y+5*s} {x+1*s},{y+6*s} C {x-1*s},{y+6.5*s} {x-3*s},{y+5.5*s} {x-4*s},{y+4*s}", 2.1*s, color)}</g>')


def glasses(cx, cy, ex, rx, ry, w=4.2, color=INK, shape="soft", temple=58):
    out = ['<g id="glasses">']
    for s in (-1, 1):
        x = cx + s * ex
        if shape == "soft":
            d = (f"M {x-rx},{cy-ry*0.1} C {x-rx},{cy-ry*1.05} {x-rx*0.6},{cy-ry*1.1} {x},{cy-ry*1.08} "
                 f"C {x+rx*0.6},{cy-ry*1.1} {x+rx},{cy-ry*1.05} {x+rx},{cy-ry*0.1} "
                 f"C {x+rx},{cy+ry*0.95} {x+rx*0.55},{cy+ry*1.02} {x},{cy+ry} "
                 f"C {x-rx*0.55},{cy+ry*1.02} {x-rx},{cy+ry*0.95} {x-rx},{cy-ry*0.1} Z")
        else:
            d = (f"M {x-rx},{cy} C {x-rx},{cy-ry*1.33} {x+rx},{cy-ry*1.33} {x+rx},{cy} "
                 f"C {x+rx},{cy+ry*1.33} {x-rx},{cy+ry*1.33} {x-rx},{cy} Z")
        out.append(f'<path d="{d}" fill="#ffffff" opacity="0.12"/>')
        out.append(line(f"M {x-rx*0.55},{cy-ry*0.55} L {x-rx*0.2},{cy-ry*0.85}", 2.2, "#ffffff", 0.75))
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"/>')
        out.append(line(f"M {cx + s*(ex+rx)},{cy-ry*0.35} L {cx + s*temple},{cy-ry*0.2}", w*0.8, color))
    out.append(line(f"M {cx-ex+rx},{cy-ry*0.25} C {cx-6},{cy-ry*0.55} {cx+6},{cy-ry*0.55} {cx+ex-rx},{cy-ry*0.25}", w*0.75, color))
    out.append("</g>")
    return "".join(out)


def ground_shadow(rx, ry=10):
    return f'<ellipse cx="0" cy="2" rx="{rx}" ry="{ry}" fill="#c9a9bf" opacity="0.45"/>'


# ============================================================== DAD
def dad():
    HAIR, HAIR_SH, GRAY = "#2b2228", "#1d171c", "#8f8794"
    GREEN, GREEN_SH, GREEN_LT = "#35483e", "#27362e", "#41574b"
    PANT, PANT_SH, PANT_LT = "#9c7a5e", "#7c5e48", "#ad8c70"
    SHOE, SHOE_SH = "#5a3a2c", "#3f281e"
    SHIRT = "#7d8a7c"
    o = [ground_shadow(110)]
    # ---- legs / trousers
    tr = ("M -90,-298 C -92,-220 -88,-120 -80,-34 L -14,-34 C -12,-110 -8,-166 0,-192 "
          "C 8,-166 12,-110 14,-34 L 82,-34 C 88,-120 92,-220 90,-298 Z")
    o.append(part(tr, PANT, PANT_SH, (10, 4), pid="dad-trousers", hatch=True,
                  inner=line("M -50,-250 C -48,-170 -47,-100 -47,-36 M 50,-250 C 49,-170 48,-100 48,-36", 1.4, PANT_SH)
                  + line("M -70,-128 C -60,-122 -40,-122 -28,-130 M 30,-132 C 42,-124 60,-124 72,-130", 1.3, PANT_SH)
                  + line("M -16,-60 C -18,-80 -16,-100 -14,-112 M 18,-62 C 20,-82 18,-100 16,-114", 1.2, PANT_SH)
                  + fill("M -86,-280 C -84,-220 -80,-150 -76,-60 L -70,-60 C -74,-150 -78,-220 -80,-280 Z", PANT_LT, 0.6)))
    for s in (-1, 1):
        cuff = f"M {s*80},-56 C {s*60},-60 {s*30},-60 {s*14},-56 L {s*14},-34 L {s*80},-34 Z"
        o.append(part(cuff, PANT_LT, PANT_SH, (s*4, 4), 2.2, pid=f"dad-cuff-{'l' if s<0 else 'r'}"))
        shoe = (f"M {s*80},-38 C {s*88},-24 {s*92},-6 {s*80},0 C {s*60},3 {s*24},3 {s*12},0 "
                f"C {s*4},-4 {s*6},-22 {s*14},-38 Z")
        o.append(part(shoe, SHOE, SHOE_SH, (s*5, 4), pid=f"dad-foot-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*20},-30 C {s*34},-34 {s*58},-34 {s*70},-28 L {s*68},-24 C {s*56},-28 {s*34},-28 {s*22},-26 Z", "#7a5341", 0.9)
                      + line(f"M {s*86},-8 C {s*60},-6 {s*30},-6 {s*8},-8", 1.6, "#2a1b14")))
    # ---- torso
    torso = ("M -26,-522 C -55,-518 -84,-512 -96,-496 C -104,-466 -103,-400 -100,-340 "
             "C -99,-322 -98,-308 -96,-292 C -60,-286 60,-286 96,-292 C 98,-308 99,-322 100,-340 "
             "C 103,-400 104,-466 96,-496 C 84,-512 55,-518 26,-522 C 14,-510 -14,-510 -26,-522 Z")
    pat = (knit_row("flake", -478, -78, 78, 26, CREAM, 0.0016, size=0.75)
           + band(-462, -100, 100, CREAM, 2, 0.0016)
           + knit_row("alt", -432, -78, 78, 31, CREAM, 0.0016, size=1.45)
           + band(-406, -104, 104, CREAM, 2, 0.0016)
           + zigzag(-392, -104, 104, 5, 9, CREAM, 2.2, 0.0016)
           + band(-378, -104, 104, CREAM, 2, 0.0016)
           + knit_row("dot", -360, -90, 90, 15, CREAM, 0.0016, size=1.4)
           + zigzag(-338, -104, 104, 3, 7, "#8c5a52", 2.0, 0.0016))
    o.append(part(torso, GREEN, GREEN_SH, (12, 4), 2.6, pid="dad-torso", hatch=True,
                  inner=pat + fill("M -90,-480 C -94,-420 -92,-360 -90,-310 L -84,-310 C -86,-360 -86,-420 -82,-482 Z", GREEN_LT, 0.7)
                  + line("M -40,-300 C -30,-330 -10,-338 6,-330 M 40,-460 C 52,-440 60,-420 62,-396", 1.2, GREEN_SH, 0.8)))
    hem = "M -96,-312 C -60,-306 60,-306 96,-312 L 96,-292 C 60,-286 -60,-286 -96,-292 Z"
    o.append(part(hem, GREEN, GREEN_SH, (4, 3), 2.2, pid="dad-hem", inner=ribs(-96, 96, -314, -288, 5, GREEN_SH, 0.9, 1.2)))
    # neck
    neck = "M -17,-556 C -17,-544 -18,-530 -20,-516 L 20,-516 C 18,-530 17,-544 17,-556 Z"
    o.append(part(neck, SKIN, SKIN_SH, (6, 0), 2.2, pid="dad-neck",
                  inner=fill("M -20,-556 C -10,-540 10,-540 20,-556 L 20,-536 C 8,-530 -8,-530 -20,-536 Z", SKIN_SH)))
    o.append(part("M -26,-522 C -14,-506 14,-506 26,-522 L 22,-500 C 10,-494 -10,-494 -22,-500 Z", SHIRT, None, pid="dad-shirt", sw=2))
    rib = "M -32,-526 C -16,-506 16,-506 32,-526 L 36,-516 C 18,-494 -18,-494 -36,-516 Z"
    o.append(part(rib, GREEN, GREEN_SH, (3, 3), 2.2, pid="dad-neckrib",
                  inner=line("M -30,-518 L -28,-512 M -20,-512 L -19,-505 M -10,-509 L -10,-502 M 0,-508 L 0,-501 M 10,-509 L 10,-502 M 20,-512 L 19,-505 M 30,-518 L 28,-512", 1.1, GREEN_SH)))
    for s in (-1, 1):
        o.append(part(f"M {s*24},-526 L {s*3},-508 L {s*14},-492 L {s*36},-512 Z", SHIRT, "#66725f", (s*2, 2), 2, pid=f"dad-collar-{'l' if s<0 else 'r'}"))
    # ---- arms
    # viewer-left: hand in pocket
    larm = ("M -86,-506 C -106,-500 -118,-470 -120,-430 C -121,-398 -116,-370 -104,-344 "
            "C -98,-330 -94,-316 -90,-298 L -64,-306 C -70,-326 -78,-348 -84,-372 C -90,-398 -92,-426 -90,-458 Z")
    o.append('<g id="dad-arm-l" data-pivot="-92,-500">')
    o.append(part(larm, GREEN, GREEN_SH, (8, 4), 2.6, pid="dad-upperarm-l", hatch=True,
                  inner=line("M -104,-380 C -98,-376 -92,-378 -88,-384 M -110,-410 C -104,-404 -98,-404 -94,-410", 1.3, GREEN_SH)
                  + knit_row("dot", -440, -112, -94, 12, CREAM, 0, size=1.2)
                  + zigzag(-420, -120, -88, 4, 7, CREAM, 2, 0)))
    o.append(part("M -92,-322 L -64,-332 L -60,-306 L -88,-296 Z", GREEN, GREEN_SH, (3, 3), 2.2, pid="dad-cuff-l",
                  inner=line("M -86,-320 L -82,-298 M -80,-324 L -76,-300 M -74,-326 L -70,-302 M -68,-328 L -64,-304", 1.1, GREEN_SH)))
    # pocket lip over the wrist
    o.append(part("M -96,-292 C -84,-286 -72,-282 -58,-286 L -56,-276 C -70,-272 -86,-276 -98,-282 Z", PANT, PANT_SH, (2, 3), 2, pid="dad-pocket-l"))
    o.append("</g>")
    # viewer-right: hanging, relaxed
    o.append('<g id="dad-arm-r" data-pivot="92,-500">')
    rarm = ("M 86,-506 C 108,-500 118,-468 120,-430 C 122,-396 120,-356 116,-318 "
            "L 92,-318 C 91,-352 90,-396 90,-440 C 90,-460 88,-480 86,-506 Z")
    o.append(part(rarm, GREEN, GREEN_SH, (8, 4), 2.6, pid="dad-upperarm-r", hatch=True,
                  inner=knit_row("dot", -440, 96, 114, 12, CREAM, 0, size=1.2)
                  + zigzag(-420, 88, 122, 4, 7, CREAM, 2, 0)
                  + line("M 96,-380 C 102,-376 108,-376 114,-382", 1.3, GREEN_SH)))
    o.append(part("M 91,-336 L 118,-336 L 117,-314 L 91,-314 Z", GREEN, GREEN_SH, (3, 3), 2.2, pid="dad-cuff-r",
                  inner=ribs(92, 118, -338, -312, 4.5, GREEN_SH, 0.9)))
    hand = ("M 94,-316 C 89,-300 90,-282 97,-272 C 104,-262 116,-266 119,-280 "
            "C 121,-292 120,-304 116,-316 Z")
    o.append(part(hand, SKIN, SKIN_SH, (5, 3), 2.3, pid="dad-hand-r",
                  inner=line("M 97,-300 C 92,-292 93,-284 99,-282", 1.6)
                  + line("M 104,-276 L 104,-284 M 110,-274 L 111,-283", 1.3, SKIN_SH)))
    o.append("</g>")
    # ---- head
    cx, cy = 0, -600
    W, T, C = 58, 74, 64
    hair_front = ("M -61,-588 C -68,-626 -60,-668 -26,-684 C 0,-694 34,-692 54,-676 "
                  "C 68,-664 70,-636 62,-600 L 57,-602 C 56,-622 50,-636 38,-644 "
                  "C 22,-634 2,-636 -16,-650 C -28,-640 -42,-632 -50,-614 C -54,-604 -56,-596 -56,-588 Z")
    o.append(f'<g id="dad-head-rig" {hs(1.1, -536)}>')
    # face is drawn in head-local coords
    hsl = translate_path(hair_front, 0, 600)
    o.append(face_base(cx, cy, W, T, C, jaw=0.5, cheek=0.9, chin=1.02, hair_shadow=hsl, ear_y=(-8, 22), pre="dad"))
    o.append('<g id="dad-face-parts">')
    for s in (-1, 1):
        # under-eye soft shade, temple
        pass
    o.append(blush(cx - 34, cy + 24, 13, 7, op=0.45))
    o.append(blush(cx + 34, cy + 24, 13, 7, op=0.45))
    e = [eye(cx + s * 23, cy - 2, 12.5, 15.5, look=(1.5, 1), side=s, lid=0.18, pr=0.62, pid=f"dad-eye-{'l' if s<0 else 'r'}", lidcolor=LID) for s in (-1, 1)]
    for w_, p_, l_ in e:
        o.append(w_ + p_ + l_)
    o.append(brow(cx - 24, cy - 28, 30, 6.5, ang=-4, arch=4, side=-1, color=HAIR, pid="dad-brow-l"))
    o.append(brow(cx + 24, cy - 28, 30, 6.5, ang=-4, arch=4, side=1, color=HAIR, pid="dad-brow-r"))
    o.append(nose(cx + 1, cy + 18, 1.25))
    # warm closed smile with smile lines
    o.append('<g id="dad-mouth">' + fill(f"M {cx-16},{cy+40} C {cx-6},{cy+50} {cx+8},{cy+50} {cx+18},{cy+39} C {cx+10},{cy+46} {cx-6},{cy+46} {cx-16},{cy+40} Z", INK)
             + line(f"M {cx-16},{cy+40} C {cx-6},{cy+50} {cx+8},{cy+50} {cx+18},{cy+39}", 2.6)
             + line(f"M {cx-19},{cy+37} C {cx-17},{cy+39} {cx-16},{cy+41} {cx-17},{cy+43}", 1.6)
             + line(f"M {cx+21},{cy+36} C {cx+19},{cy+38} {cx+18},{cy+40} {cx+19},{cy+42}", 1.6)
             + line(f"M {cx-6},{cy+54} C {cx-1},{cy+56} {cx+4},{cy+56} {cx+8},{cy+54}", 1.4, SKIN_SH) + "</g>")
    o.append(glasses(cx, cy - 2, 23, 19, 17, 4.4, INK, "soft", 60))
    o.append("</g>")
    # hair
    hair_in = (line("M -40,-660 C -20,-676 10,-680 40,-668 M -46,-640 C -30,-660 -6,-666 20,-660 "
                    "M -16,-650 C -6,-664 14,-672 36,-670 M 10,-640 C 24,-648 40,-652 52,-648", 1.5, "#4a3c46")
               + line("M -58,-592 C -60,-610 -58,-628 -52,-644 M -54,-600 C -54,-616 -50,-632 -44,-646 "
                      "M 60,-604 C 62,-620 60,-636 54,-650 M 47,-640 C 52,-650 50,-660 44,-668 M -36,-662 C -28,-672 -18,-678 -6,-680", 1.8, GRAY, 0.95)
               + fill("M -48,-664 C -36,-678 -16,-686 4,-686 C -12,-680 -30,-672 -42,-660 Z", "#4f434c", 0.9))
    o.append(part(hair_front, HAIR, HAIR_SH, (6, 5), 2.6, pid="dad-hair-front", inner=hair_in))
    # tufts above the part
    o.append(part("M -22,-684 C -26,-698 -18,-708 -6,-706 C -14,-700 -14,-692 -10,-686 Z", HAIR, None, pid="dad-tuft", sw=2.2))
    o.append(part("M 4,-690 C 6,-702 18,-708 28,-700 C 18,-700 12,-694 12,-688 Z", HAIR, None, pid="dad-tuft2", sw=2.2))
    o.append("</g>")
    return "".join(o)


def hs(k, py):
    """transform that scales the head about the chin/neck point (0, py)"""
    return f'transform="translate(0 {py}) scale({k}) translate(0 {-py})" data-pivot="0,{py}"'


def translate_path(d, dx, dy):
    """Shift every coordinate pair in an absolute M/C/L/Z path."""
    import re
    def rep(m):
        x, y = float(m.group(1)), float(m.group(2))
        return f"{x+dx:g},{y+dy:g}"
    return re.sub(r"(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)", rep, d)


# ============================================================== MOM
def mom():
    HAIR, HAIR_SH, HAIR_LT = "#6b4635", "#4c2f25", "#8c5f47"
    o = [ground_shadow(120)]
    cx, cy = 0, -508
    W, T, C = 54, 68, 58
    # hair back (behind everything)
    hb = ("M 0,-594 C 58,-596 90,-562 88,-516 C 96,-500 100,-484 94,-468 C 104,-456 104,-434 92,-424 "
          "C 98,-410 90,-396 76,-398 C 70,-388 56,-388 50,-398 C 44,-392 36,-394 32,-404 L -32,-404 "
          "C -36,-394 -44,-392 -50,-398 C -56,-388 -70,-388 -76,-398 C -90,-396 -98,-410 -92,-424 "
          "C -104,-434 -104,-456 -94,-468 C -100,-484 -96,-500 -88,-516 C -90,-562 -58,-596 0,-594 Z")
    o.append(f'<g {hs(1.12, -450)}>')
    o.append(part(hb, HAIR, HAIR_SH, (8, 6), 2.6, pid="mom-hair-back",
                  inner=line("M -84,-440 C -92,-428 -88,-412 -76,-410 C -70,-410 -68,-416 -70,-420 M 84,-440 C 92,-428 88,-412 76,-410 C 70,-410 68,-416 70,-420 "
                             "M -84,-496 C -92,-484 -90,-470 -82,-464 M 84,-496 C 92,-484 90,-470 82,-464 "
                             "M -60,-412 C -58,-402 -50,-398 -44,-402 M 60,-412 C 58,-402 50,-398 44,-402", 1.5, HAIR_SH)))
    o.append("</g>")
    # legs (ankles) + shoes
    for s in (-1, 1):
        o.append(part(f"M {s*30},-60 L {s*28},-30 L {s*14},-30 L {s*14},-60 Z", SKIN, SKIN_SH, (s*3, 0), 2, pid=f"mom-ankle-{'l' if s<0 else 'r'}"))
        sh = f"M {s*34},-34 C {s*42},-20 {s*44},-6 {s*34},0 L {s*10},0 C {s*4},-4 {s*6},-22 {s*12},-34 Z"
        o.append(part(sh, "#3a2c33", "#231a20", (s*4, 3), pid=f"mom-foot-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*16},-28 C {s*22},-31 {s*30},-31 {s*34},-28 L {s*33},-25 C {s*28},-27 {s*22},-27 {s*17},-25 Z", "#6a5560")))
    # skirt
    sk = ("M -70,-322 C -86,-236 -106,-130 -122,-50 C -100,-40 -60,-38 -30,-42 C -10,-38 10,-38 30,-42 "
          "C 60,-38 100,-40 122,-50 C 106,-130 86,-236 70,-322 Z")
    pleats = line("M -52,-318 C -60,-230 -74,-130 -84,-46 M -26,-318 C -30,-230 -36,-130 -40,-42 M 0,-318 C 0,-230 0,-130 0,-40 "
                  "M 26,-318 C 30,-230 36,-130 40,-42 M 52,-318 C 60,-230 74,-130 84,-46", 1.4, CREAM_SH)
    pleats += fill("M -40,-300 C -46,-220 -54,-120 -58,-44 L -50,-42 C -44,-120 -38,-220 -34,-300 Z", "#fbf1e6", 0.8)
    pleats += fill("M 12,-300 C 14,-220 16,-120 18,-40 L 26,-41 C 22,-120 20,-220 18,-300 Z", "#fbf1e6", 0.8)
    o.append(part(sk, CREAM, CREAM_SH, (12, 4), 2.6, pid="mom-skirt", hatch=True, inner=pleats))
    # torso
    torso = ("M -20,-432 C -48,-428 -70,-422 -80,-404 C -88,-370 -86,-326 -80,-302 "
             "C -50,-296 50,-296 80,-302 C 86,-326 88,-370 80,-404 C 70,-422 48,-428 20,-432 Z")
    rib = "".join(line(f"M {x},-424 C {x*1.06},-380 {x*1.05},-340 {x*1.02},-300", 1.1, BURG_SH, 0.75) for x in range(-66, 70, 9))
    o.append(part(torso, BURG, BURG_SH, (11, 4), 2.6, pid="mom-torso", hatch=True,
                  inner=rib + fill("M -74,-400 C -80,-370 -80,-330 -76,-306 L -70,-306 C -73,-330 -73,-370 -68,-400 Z", BURG_LT, 0.8)))
    # neck + mock collar
    o.append(part("M -14,-462 C -14,-450 -15,-438 -16,-426 L 16,-426 C 15,-438 14,-450 14,-462 Z", SKIN, SKIN_SH, (5, 0), 2.2, pid="mom-neck",
                  inner=fill("M -16,-462 C -8,-448 8,-448 16,-462 L 16,-444 C 6,-438 -6,-438 -16,-444 Z", SKIN_SH)))
    o.append(part("M -20,-440 C -8,-436 8,-436 20,-440 L 24,-424 C 10,-418 -10,-418 -24,-424 Z", BURG, BURG_SH, (3, 3), 2.2, pid="mom-collar",
                  inner=ribs(-22, 22, -442, -418, 4, BURG_SH, 0.9)))
    # arms with hands clasped at the waist
    for s in (-1, 1):
        sl = (f"M {s*66},-414 C {s*86},-410 {s*98},-392 {s*100},-366 C {s*102},-346 {s*98},-326 {s*86},-318 "
              f"C {s*68},-310 {s*46},-310 {s*28},-314 L {s*30},-342 C {s*44},-342 {s*58},-344 {s*70},-348 "
              f"C {s*72},-368 {s*70},-392 {s*62},-410 Z")
        o.append(part(sl, BURG, BURG_SH, (s*6 if s>0 else 6, 5), 2.6, pid=f"mom-arm-{'l' if s<0 else 'r'}", hatch=True,
                      inner=line(f"M {s*76},-360 C {s*82},-354 {s*86},-346 {s*86},-336 M {s*60},-330 C {s*54},-326 {s*48},-324 {s*40},-324", 1.3, BURG_SH)
                      + "".join(line(f"M {s*x},-340 L {s*(x+1)},-314", 1, BURG_SH, 0.7) for x in range(32, 48, 4))))
    hands = ("M -30,-346 C -22,-354 22,-354 30,-346 C 34,-332 30,-314 20,-308 C 6,-302 -6,-302 -20,-308 "
             "C -30,-314 -34,-332 -30,-346 Z")
    o.append(part(hands, SKIN, SKIN_SH, (5, 4), 2.3, pid="mom-hands",
                  inner=line("M -14,-340 C -12,-330 -12,-320 -14,-312 M -4,-342 C -2,-332 -2,-320 -4,-308 M 6,-342 C 8,-332 8,-320 6,-308 "
                             "M 16,-340 C 18,-330 18,-320 16,-312", 1.3, SKIN_SH)
                  + line("M -26,-332 C -20,-336 -14,-336 -10,-330", 1.6)))
    # head
    hf = ("M 18,-596 C -28,-600 -72,-574 -74,-522 C -76,-500 -72,-480 -66,-464 C -70,-452 -64,-438 -52,-440 "
          "C -56,-450 -56,-462 -54,-474 C -58,-494 -54,-510 -42,-520 C -24,-532 2,-536 18,-552 "
          "C 28,-540 42,-528 50,-510 C 56,-494 58,-474 56,-458 C 60,-446 70,-446 72,-458 "
          "C 78,-486 76,-528 66,-556 C 56,-582 40,-596 18,-596 Z")
    o.append(f'<g id="mom-head-rig" {hs(1.12, -450)}>')
    o.append(face_base(cx, cy, W, T, C, ears=False, jaw=0.44, cheek=0.82, chin=1.04, hair_shadow=translate_path(hf, 0, 508), pre="mom"))
    o.append(blush(cx - 32, cy + 22, 12, 7))
    o.append(blush(cx + 32, cy + 22, 12, 7))
    for s in (-1, 1):
        w_, p_, l_ = eye(cx + s * 21, cy - 2, 13.5, 17.5, look=(1, 0.5), side=s, lashes=3, lid=0.0, pr=0.64, pid=f"mom-eye-{'l' if s<0 else 'r'}")
        o.append(w_ + p_ + l_)
    o.append(brow(cx - 22, cy - 30, 26, 3.2, ang=4, arch=5, side=-1, color=HAIR_SH, pid="mom-brow-l"))
    o.append(brow(cx + 22, cy - 30, 26, 3.2, ang=4, arch=5, side=1, color=HAIR_SH, pid="mom-brow-r"))
    o.append(nose(cx + 1, cy + 16, 1.0))
    o.append(mouth_open(cx + 1, cy + 33, 15, 13, teeth=True, smile=0.2, pid="mom-mouth"))
    # earrings
    for s in (-1, 1):
        o.append(f'<g id="mom-earring-{"l" if s<0 else "r"}">'
                 + line(f"M {s*50},{cy+14} L {s*50},{cy+20}", 1.4, "#b8862f")
                 + part(f"M {s*50},{cy+19} C {s*54},{cy+19} {s*55},{cy+26} {s*50},{cy+28} C {s*45},{cy+26} {s*46},{cy+19} {s*50},{cy+19} Z", "#e3b04b", "#b8862f", (s*1.5, 1.5), 1.5)
                 + "</g>")
    hin = (line("M -40,-520 C -28,-544 -6,-562 22,-574 M -60,-490 C -58,-526 -40,-556 -10,-576 M 30,-548 C 42,-540 54,-524 60,-504 "
                "M -66,-470 C -60,-464 -58,-456 -60,-448 M 64,-470 C 66,-462 66,-456 64,-450", 1.5, HAIR_SH)
           + fill("M -30,-570 C -14,-580 8,-582 22,-578 C 6,-574 -10,-568 -22,-560 Z", HAIR_LT, 0.9))
    o.append(part(hf, HAIR, HAIR_SH, (6, 5), 2.6, pid="mom-hair-front", inner=hin))
    o.append("</g>")
    return "".join(o)


# ============================================================== BROTHER
def brother():
    HAIR, HAIR_SH, HAIR_LT = "#2e2423", "#1f1817", "#4a3a37"
    RED, RED_SH, RED_LT = "#8a3a47", "#6a2a36", "#9d4b57"
    PANT, PANT_SH = "#45414b", "#34303a"
    o = [ground_shadow(108)]
    tr = ("M -84,-306 C -86,-220 -82,-120 -74,-36 L -12,-36 C -10,-110 -6,-166 0,-190 "
          "C 6,-166 10,-110 12,-36 L 74,-36 C 82,-120 86,-220 84,-306 Z")
    o.append(part(tr, PANT, PANT_SH, (10, 4), pid="bro-trousers", hatch=True,
                  inner=line("M -64,-120 C -54,-114 -36,-114 -26,-122 M 28,-124 C 38,-116 56,-116 66,-122 "
                             "M -14,-56 C -16,-80 -14,-100 -12,-110 M 16,-58 C 18,-80 16,-100 14,-112", 1.3, PANT_SH)
                  + fill("M -80,-290 C -78,-220 -74,-150 -70,-60 L -64,-60 C -68,-150 -72,-220 -74,-290 Z", "#56525d", 0.8)))
    for s in (-1, 1):
        up = (f"M {s*76},-40 C {s*86},-26 {s*90},-12 {s*84},-6 L {s*8},-6 C {s*4},-14 {s*6},-28 {s*14},-40 Z")
        o.append(part(up, "#8d8a96", "#6c6976", (s*4, 4), pid=f"bro-foot-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*30},-36 L {s*44},-30 M {s*28},-30 L {s*44},-24 M {s*26},-24 L {s*42},-18", 1.6, "#f4efe9")
                      + fill(f"M {s*58},-38 C {s*70},-36 {s*80},-28 {s*84},-18 L {s*76},-16 C {s*72},-26 {s*64},-32 {s*56},-34 Z", "#a9a6b2")))
        sole = f"M {s*88},-12 C {s*90},-4 {s*86},1 {s*78},1 L {s*12},1 C {s*6},1 {s*4},-5 {s*6},-12 Z"
        o.append(part(sole, "#f6f1ec", "#d9d1cc", (s*2, 2), 2.2, pid=f"bro-sole-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*84},-4 L {s*10},-4", 1.1, "#bdb4b0")))
    torso = ("M -24,-506 C -52,-502 -80,-496 -90,-480 C -98,-450 -96,-380 -92,-310 "
             "C -56,-302 56,-302 92,-310 C 96,-380 98,-450 90,-480 C 80,-496 52,-502 24,-506 "
             "C 12,-494 -12,-494 -24,-506 Z")
    pat = (knit_row("dot", -470, -72, 72, 16, CREAM, 0.0016, size=1.3)
           + band(-458, -96, 96, CREAM, 2, 0.0016)
           + knit_row("alt", -432, -72, 72, 30, CREAM, 0.0016, size=1.4)
           + band(-408, -98, 98, CREAM, 2, 0.0016)
           + knit_row("flake", -360, -70, 70, 28, CREAM, 0.0016, size=0.9)
           + zigzag(-336, -96, 96, 4, 8, CREAM, 2.1, 0.0016))
    o.append(part(torso, RED, RED_SH, (12, 4), 2.6, pid="bro-torso", hatch=True, inner=pat))
    o.append(part("M -92,-326 C -56,-318 56,-318 92,-326 L 92,-306 C 56,-298 -56,-298 -92,-306 Z", RED, RED_SH, (4, 3), 2.2,
                  pid="bro-hem", inner=ribs(-92, 92, -328, -298, 5, RED_SH, 0.9)))
    o.append(part("M -16,-540 C -16,-528 -17,-516 -19,-502 L 19,-502 C 17,-516 16,-528 16,-540 Z", SKIN, SKIN_SH, (5, 0), 2.2, pid="bro-neck",
                  inner=fill("M -19,-540 C -9,-526 9,-526 19,-540 L 19,-520 C 8,-514 -8,-514 -19,-520 Z", SKIN_SH)))
    o.append(part("M -30,-510 C -16,-492 16,-492 30,-510 L 34,-500 C 18,-482 -18,-482 -34,-500 Z", RED, RED_SH, (3, 3), 2.2, pid="bro-neckrib",
                  inner=ribs(-34, 34, -512, -480, 4.5, RED_SH, 0.9)))
    for s in (-1, 1):
        o.append(part(f"M {s*22},-510 L {s*3},-494 L {s*12},-480 L {s*32},-500 Z", "#f7f2ec", "#ddd2ca", (s*2, 2), 2, pid=f"bro-collar-{'l' if s<0 else 'r'}"))
    # crossed arms
    o.append(part("M -80,-494 C -100,-484 -110,-450 -110,-410 C -110,-390 -106,-372 -96,-366 L -76,-380 "
                  "C -78,-410 -78,-450 -74,-476 Z", RED, RED_SH, (6, 4), 2.6, pid="bro-upperarm-l",
                  inner=knit_row("dot", -450, -100, -84, 10, CREAM, 0, size=1.1)))
    o.append(part("M -104,-370 C -60,-358 20,-364 84,-380 L 84,-410 C 20,-398 -50,-394 -100,-404 Z", RED, RED_SH, (3, 6), 2.6,
                  pid="bro-forearm-l", hatch=True, inner=line("M -60,-372 C -40,-368 -20,-368 0,-372", 1.3, RED_SH)))
    o.append(part("M 80,-494 C 100,-484 110,-450 110,-410 C 110,-394 106,-382 98,-378 L 76,-386 "
                  "C 78,-414 78,-450 74,-476 Z", RED, RED_SH, (6, 4), 2.6, pid="bro-upperarm-r",
                  inner=knit_row("dot", -450, 84, 100, 10, CREAM, 0, size=1.1)))
    o.append(part("M 106,-392 C 60,-382 -20,-388 -56,-402 L -58,-432 C -20,-420 50,-418 100,-428 Z", RED, RED_SH, (3, 6), 2.6,
                  pid="bro-forearm-r", hatch=True,
                  inner=line("M 20,-394 C 40,-392 60,-392 80,-396", 1.3, RED_SH)
                  + ribs(-56, -36, -436, -398, 4, RED_SH, 0.9)
                  + line("M -38,-432 L -36,-400", 2, INK)))
    o.append(part("M -58,-432 C -70,-444 -88,-442 -94,-430 C -98,-418 -92,-404 -78,-400 C -68,-398 -60,-402 -56,-408 Z",
                  SKIN, SKIN_SH, (4, 3), 2.3, pid="bro-hand-r",
                  inner=line("M -90,-428 C -84,-428 -78,-426 -74,-420 M -92,-418 C -86,-416 -80,-414 -76,-408", 1.4, SKIN_SH)))
    # head
    cx, cy = 0, -584
    W, T, C = 56, 72, 62
    hf = ("M -60,-576 C -72,-604 -66,-646 -40,-664 C -30,-684 -6,-690 8,-680 C 24,-692 48,-686 56,-666 "
          "C 72,-650 72,-614 62,-582 L 56,-588 C 56,-604 50,-616 42,-622 C 38,-612 30,-606 22,-604 "
          "C 22,-614 18,-622 12,-628 C 4,-616 -8,-610 -20,-608 C -16,-616 -14,-624 -14,-630 "
          "C -26,-622 -38,-618 -48,-608 C -52,-598 -54,-588 -54,-576 Z")
    o.append(f'<g id="bro-head-rig" {hs(1.1, -522)}>')
    o.append(face_base(cx, cy, W, T, C, jaw=0.48, cheek=0.88, chin=1.02, hair_shadow=translate_path(hf, 0, 584), ear_y=(-6, 22), pre="bro"))
    o.append(blush(cx - 33, cy + 24, 12, 6.5, op=0.42))
    o.append(blush(cx + 33, cy + 24, 12, 6.5, op=0.42))
    for s, lk in ((-1, (2.5, 0)), (1, (2.5, 0))):
        w_, p_, l_ = eye(cx + s * 22, cy - 2, 13.5, 17, look=lk, side=s, lid=0.12 if s < 0 else 0.0, pr=0.62,
                         pid=f"bro-eye-{'l' if s<0 else 'r'}", lidcolor=LID)
        o.append(w_ + p_ + l_)
    # playful: one brow up, one level
    o.append(brow(cx - 23, cy - 28, 28, 6, ang=-2, arch=2, side=-1, color=HAIR, pid="bro-brow-l"))
    o.append(brow(cx + 23, cy - 36, 28, 6, ang=-10, arch=6, side=1, color=HAIR, pid="bro-brow-r"))
    o.append(nose(cx + 1, cy + 17, 1.1))
    # cheeky lopsided grin
    o.append('<g id="bro-mouth">')
    o.append(mouth_open(cx + 3, cy + 34, 18, 12, teeth=True, tongue=True, smile=0.15, pid="bro-mouth-shape"))
    o.append("</g>")
    o.append(glasses(cx, cy - 2, 22, 18.5, 17.5, 2.6, "#3a2c2c", "round", 58))
    hin = (line("M -44,-652 C -30,-668 -10,-676 10,-672 M -30,-640 C -16,-658 6,-664 30,-660 M 20,-650 C 34,-660 50,-656 60,-640 "
                "M -56,-620 C -50,-636 -40,-646 -26,-650", 1.5, HAIR_LT)
           + fill("M -36,-664 C -20,-680 2,-684 14,-678 C -2,-676 -18,-670 -30,-660 Z", HAIR_LT, 0.9))
    o.append(part(hf, HAIR, HAIR_SH, (6, 5), 2.6, pid="bro-hair-front", inner=hin))
    o.append(part("M -12,-684 C -18,-700 -8,-714 6,-710 C -2,-704 -2,-694 2,-684 Z", HAIR, None, pid="bro-tuft1", sw=2.2))
    o.append(part("M 18,-686 C 22,-702 36,-706 44,-696 C 34,-696 28,-690 28,-682 Z", HAIR, None, pid="bro-tuft2", sw=2.2))
    o.append(part("M 58,-650 C 70,-656 78,-650 80,-640 C 72,-644 66,-642 62,-636 Z", HAIR, None, pid="bro-tuft3", sw=2.2))
    o.append("</g>")
    return "".join(o)


# ============================================================== RUOXI
def ruoxi():
    HAIR, HAIR_SH, HAIR_LT = "#2b2126", "#1c1519", "#4b3a42"
    PAT = "#b5525a"
    BOW, BOW_SH, BOW_LT = "#9e2f3c", "#76212d", "#bd4553"
    o = [ground_shadow(84)]
    cx, cy = 0, -500
    W, T, C = 56, 70, 56
    hb = ("M 0,-588 C 60,-590 84,-552 82,-496 C 80,-470 82,-446 88,-420 C 94,-380 96,-330 94,-292 "
          "C 92,-276 84,-266 74,-272 C 68,-262 58,-262 52,-272 C 46,-266 38,-268 34,-278 L -34,-278 "
          "C -38,-268 -46,-266 -52,-272 C -58,-262 -68,-262 -74,-272 C -84,-266 -92,-276 -94,-292 "
          "C -96,-330 -94,-380 -88,-420 C -82,-446 -80,-470 -82,-496 C -84,-552 -60,-590 0,-588 Z")
    o.append(f'<g {hs(1.16, -444)}>')
    o.append(part(hb, HAIR, HAIR_SH, (8, 4), 2.6, pid="rx-hair-back",
                  inner=fill("M -86,-430 C -90,-410 -92,-380 -92,-360 L -86,-362 C -86,-384 -84,-410 -80,-430 Z "
                             "M 80,-430 C 86,-410 90,-380 90,-360 L 84,-362 C 82,-384 80,-410 76,-430 Z", HAIR_LT, 0.8)
                  + line("M -78,-460 C -84,-400 -84,-340 -80,-282 M 78,-460 C 84,-400 84,-340 80,-282 "
                             "M -70,-420 C -74,-370 -72,-320 -62,-276 M 70,-420 C 74,-370 72,-320 62,-276 "
                             "M -88,-380 C -90,-340 -88,-310 -84,-290 M 88,-380 C 90,-340 88,-310 84,-290", 1.5, HAIR_LT, 0.8)))
    o.append("</g>")
    # legs
    for s in (-1, 1):
        lg = (f"M {s*38},-216 C {s*40},-170 {s*36},-130 {s*32},-100 C {s*30},-80 {s*31},-60 {s*31},-40 "
              f"L {s*11},-40 C {s*11},-60 {s*9},-80 {s*9},-100 C {s*7},-140 {s*5},-180 {s*4},-216 Z")
        o.append(part(lg, SKIN, SKIN_SH, (s*5 if s > 0 else 5, 0), 2.4, pid=f"rx-leg-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*20},-150 C {s*24},-146 {s*28},-146 {s*31},-150", 1.3, SKIN_SH)))
        sock = (f"M {s*33},-96 C {s*28},-90 {s*24},-98 {s*20},-92 C {s*16},-98 {s*12},-90 {s*9},-96 "
                f"C {s*9},-80 {s*10},-60 {s*10},-40 L {s*32},-40 C {s*32},-60 {s*32},-80 {s*33},-96 Z")
        o.append(part(sock, "#f6eee6", "#dfd1c4", (s*4, 3), 2.2, pid=f"rx-sock-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*12},-78 C {s*18},-76 {s*26},-76 {s*32},-80 "
                                 f"M {s*14},-62 C {s*20},-58 {s*26},-58 {s*31},-62", 1.3, "#d4c3b4")))
        shoe = (f"M {s*34},-44 C {s*42},-28 {s*44},-8 {s*34},0 C {s*24},3 {s*12},3 {s*6},0 "
                f"C {s*0},-6 {s*2},-28 {s*8},-44 Z")
        o.append(part(shoe, "#26212a", "#141116", (s*4, 3), 2.4, pid=f"rx-foot-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*8},-36 L {s*34},-36 L {s*35},-29 L {s*7},-29 Z", "#141116")
                      + f'<circle cx="{s*29}" cy="{-32.5}" r="2.6" fill="#d8b36a"/>'
                      + fill(f"M {s*14},-18 C {s*20},-22 {s*28},-22 {s*34},-16 L {s*33},-12 C {s*27},-16 {s*20},-16 {s*15},-14 Z", "#5a5160", 0.9)))
    # skirt
    sk = ("M -56,-304 C -64,-272 -76,-242 -90,-214 L -72,-206 L -54,-214 L -36,-205 L -18,-212 L 0,-204 "
          "L 18,-212 L 36,-205 L 54,-214 L 72,-206 L 90,-214 C 76,-242 64,-272 56,-304 Z")
    pl = line("M -40,-300 L -54,-214 M -20,-300 L -18,-212 M 0,-300 L 0,-204 M 20,-300 L 18,-212 M 40,-300 L 54,-214 "
              "M -30,-300 L -36,-205 M 30,-300 L 36,-205", 1.4, BURG_SH)
    pl += fill("M -20,-300 L -36,-205 L -28,-208 L -14,-300 Z", BURG_LT, 0.9) + fill("M 20,-300 L 18,-212 L 26,-210 L 26,-300 Z", BURG_LT, 0.9)
    o.append(part(sk, BURG, BURG_SH, (9, 3), 2.6, pid="rx-skirt", hatch=True, inner=pl))
    # torso
    torso = ("M -18,-424 C -40,-420 -58,-414 -66,-398 C -72,-368 -70,-322 -66,-294 "
             "C -40,-288 40,-288 66,-294 C 70,-322 72,-368 66,-398 C 58,-414 40,-420 18,-424 Z")
    pat = (knit_row("dot", -398, -52, 52, 12, PAT, 0.0018, size=1.2)
           + band(-388, -72, 72, PAT, 1.8, 0.0018)
           + snowflake(0, -360, 13, PAT, 2.2)
           + knit_row("flake", -360, -54, -30, 24, PAT, 0.0018, size=0.8)
           + knit_row("flake", -360, 30, 54, 24, PAT, 0.0018, size=0.8)
           + band(-334, -72, 72, PAT, 1.8, 0.0018)
           + zigzag(-322, -72, 72, 4, 7, PAT, 1.9, 0.0018)
           + knit_row("dot", -306, -56, 56, 12, PAT, 0.0018, size=1.1))
    o.append(part(torso, CREAM, CREAM_SH, (10, 4), 2.6, pid="rx-torso", hatch=True, inner=pat))
    o.append(part("M -66,-308 C -40,-302 40,-302 66,-308 L 66,-292 C 40,-286 -40,-286 -66,-292 Z", CREAM, CREAM_SH, (4, 3), 2.2,
                  pid="rx-hem", inner=ribs(-66, 66, -310, -286, 4.5, CREAM_SH, 0.9)))
    o.append(part("M -12,-452 C -12,-440 -13,-430 -14,-418 L 14,-418 C 13,-430 12,-440 12,-452 Z", SKIN, SKIN_SH, (4, 0), 2.2, pid="rx-neck",
                  inner=fill("M -14,-452 C -6,-440 6,-440 14,-452 L 14,-436 C 6,-432 -6,-432 -14,-436 Z", SKIN_SH)))
    o.append(part("M -17,-434 C -6,-430 6,-430 17,-434 L 21,-418 C 8,-412 -8,-412 -21,-418 Z", CREAM, CREAM_SH, (3, 3), 2.2, pid="rx-collar",
                  inner=ribs(-20, 20, -436, -410, 3.6, CREAM_SH, 0.9)))
    # front hair locks over the shoulders
    for s in (-1, 1):
        lk = (f"M {s*50},-486 C {s*62},-450 {s*68},-410 {s*68},-370 C {s*68},-344 {s*66},-322 {s*62},-306 "
              f"C {s*58},-314 {s*54},-322 {s*52},-330 C {s*50},-322 {s*48},-318 {s*44},-314 "
              f"C {s*48},-350 {s*48},-400 {s*42},-450 Z")
        o.append(part(lk, HAIR, HAIR_SH, (s*4 if s > 0 else 4, 3), 2.4, pid=f"rx-lock-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*54},-450 C {s*58},-410 {s*58},-370 {s*56},-334", 1.4, HAIR_LT, 0.9)))
    # sleeves + clasped hands
    for s in (-1, 1):
        sl = (f"M {s*54},-410 C {s*70},-402 {s*80},-372 {s*80},-342 C {s*80},-318 {s*74},-302 {s*58},-296 "
              f"C {s*44},-292 {s*32},-292 {s*20},-296 L {s*20},-320 C {s*32},-320 {s*44},-322 {s*54},-328 "
              f"C {s*56},-352 {s*54},-380 {s*50},-400 Z")
        o.append(part(sl, CREAM, CREAM_SH, (s*6 if s > 0 else 6, 5), 2.6, pid=f"rx-arm-{'l' if s<0 else 'r'}", hatch=True,
                      inner=knit_row("dot", -372, min(s*58, s*74), max(s*58, s*74), 9, PAT, 0, size=1.1)
                      + line(f"M {s*62},-350 C {s*66},-342 {s*70},-334 {s*70},-322", 1.3, CREAM_SH)
                      + ribs(min(s*22, s*36), max(s*22, s*36), -322, -294, 4, CREAM_SH, 0.9)))
    hands = ("M -22,-322 C -14,-330 14,-330 22,-322 C 26,-308 22,-292 12,-286 C 4,-282 -4,-282 -12,-286 "
             "C -22,-292 -26,-308 -22,-322 Z")
    o.append(part(hands, SKIN, SKIN_SH, (4, 3), 2.3, pid="rx-hands",
                  inner=line("M -10,-318 C -8,-308 -8,-298 -10,-290 M 0,-320 C 2,-310 2,-298 0,-286 M 10,-318 C 12,-308 12,-298 10,-290", 1.3, SKIN_SH)
                  + line("M -18,-310 C -14,-314 -8,-314 -4,-308", 1.5)))
    # head
    hf = ("M -6,-584 C -48,-584 -72,-556 -74,-512 C -75,-490 -72,-470 -66,-452 C -62,-470 -56,-492 -46,-506 "
          "C -34,-522 -18,-530 -6,-550 C 4,-530 20,-522 34,-508 C 48,-494 56,-472 60,-452 "
          "C 70,-470 74,-494 72,-516 C 70,-560 40,-586 -6,-584 Z")
    o.append(f'<g id="rx-head-rig" {hs(1.16, -444)}>')
    o.append(face_base(cx, cy, W, T, C, ears=False, jaw=0.44, cheek=0.8, chin=1.05, hair_shadow=translate_path(hf, 0, 500), pre="rx"))
    o.append(blush(cx - 32, cy + 20, 13, 7.5, op=0.6))
    o.append(blush(cx + 32, cy + 20, 13, 7.5, op=0.6))
    for s in (-1, 1):
        w_, p_, l_ = eye(cx + s * 21, cy - 4, 15.5, 19.5, look=(0.5, 0.5), side=s, lashes=3, pr=0.66, pid=f"rx-eye-{'l' if s<0 else 'r'}")
        o.append(w_ + p_ + l_)
    o.append(brow(cx - 22, cy - 34, 24, 3.0, ang=6, arch=5, side=-1, color=HAIR_SH, pid="rx-brow-l"))
    o.append(brow(cx + 22, cy - 34, 24, 3.0, ang=6, arch=5, side=1, color=HAIR_SH, pid="rx-brow-r"))
    o.append(nose(cx + 1, cy + 14, 0.9))
    o.append(mouth_open(cx + 1, cy + 30, 14, 13, teeth=True, smile=0.15, pid="rx-mouth"))
    hin = (line("M -6,-550 C -20,-560 -40,-566 -56,-556 M -6,-550 C 10,-560 34,-566 54,-552 "
                "M -52,-500 C -60,-480 -64,-466 -64,-456 M 52,-500 C 58,-482 60,-468 60,-456 "
                "M -40,-540 C -54,-530 -62,-514 -66,-496", 1.5, HAIR_LT)
           + fill("M -40,-572 C -24,-580 0,-582 16,-576 C 0,-572 -16,-566 -30,-558 Z", HAIR_LT, 0.9))
    o.append(part(hf, HAIR, HAIR_SH, (6, 4), 2.6, pid="rx-hair-front", inner=hin))
    # wispy strands at the part
    # bow
    o.append('<g id="rx-bow" data-pivot="-42,-582">')
    for d_ in ("M -50,-572 C -54,-560 -62,-546 -68,-536 L -58,-532 C -52,-544 -46,-556 -42,-568 Z",
               "M -40,-572 C -36,-560 -32,-548 -32,-536 L -22,-538 C -24,-552 -30,-564 -34,-574 Z"):
        o.append(part(d_, BOW, BOW_SH, (3, 2), 2.2))
    o.append(part("M -46,-582 C -72,-616 -104,-604 -98,-574 C -94,-554 -70,-558 -46,-574 Z", BOW, BOW_SH, (5, 5), 2.4,
                  inner=line("M -52,-580 C -66,-594 -82,-598 -88,-588 M -54,-576 C -68,-574 -80,-572 -88,-566", 1.4, BOW_SH)
                  + fill("M -84,-600 C -76,-604 -64,-600 -58,-592 C -68,-596 -76,-596 -82,-594 Z", BOW_LT)))
    o.append(part("M -38,-582 C -22,-616 10,-612 6,-586 C 4,-566 -18,-566 -38,-574 Z", BOW, BOW_SH, (5, 5), 2.4,
                  inner=line("M -32,-580 C -22,-596 -6,-600 0,-592 M -30,-576 C -18,-574 -6,-574 2,-578", 1.4, BOW_SH)
                  + fill("M -24,-602 C -16,-608 -6,-606 -2,-600 C -10,-602 -16,-600 -22,-598 Z", BOW_LT)))
    o.append(part("M -50,-588 C -44,-594 -36,-592 -34,-584 C -33,-572 -40,-566 -48,-570 C -54,-574 -55,-582 -50,-588 Z",
                  BOW, BOW_SH, (3, 3), 2.2))
    o.append("</g>")
    o.append("</g>")
    return "".join(o)


# ============================================================== LITTLE BROTHER
def kid():
    HAIR, HAIR_SH, HAIR_LT = "#2a2224", "#1b1517", "#463a3c"
    RED, RED_SH, RED_LT = "#b03a42", "#8c2c35", "#c14b52"
    SC, SC_SH, SC_LT = "#79618f", "#5e4a72", "#9178a8"
    CG, CG_SH, CG_LT = "#c8a98a", "#a6886c", "#d6b999"
    SKIN_K = "#f9dccb"
    o = [ground_shadow(78)]
    # shoes
    for s in (-1, 1):
        up = f"M {s*52},-36 C {s*62},-24 {s*66},-12 {s*60},-6 L {s*4},-6 C {s*0},-14 {s*2},-26 {s*8},-36 Z"
        o.append(part(up, "#c23b40", "#972a31", (s*4, 4), pid=f"kid-foot-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*44},-34 C {s*54},-30 {s*60},-22 {s*62},-14 L {s*54},-12 C {s*52},-20 {s*48},-26 {s*42},-30 Z", "#f6f1ec")
                      + line(f"M {s*14},-32 L {s*28},-28 M {s*12},-26 L {s*28},-22 M {s*12},-20 L {s*26},-16", 1.7, "#f6f1ec")))
        o.append(part(f"M {s*64},-12 C {s*66},-4 {s*62},1 {s*54},1 L {s*6},1 C {s*2},1 {s*0},-5 {s*2},-12 Z",
                      "#f6f1ec", "#d9d1cc", (s*2, 2), 2.2, pid=f"kid-sole-{'l' if s<0 else 'r'}",
                      inner=line(f"M {s*60},-4 L {s*6},-4", 1.1, "#bdb4b0")))
    # cargo pants
    pa = ("M -56,-194 C -58,-140 -58,-80 -54,-32 L -8,-32 C -8,-80 -4,-118 0,-134 "
          "C 4,-118 8,-80 8,-32 L 54,-32 C 58,-80 58,-140 56,-194 Z")
    pin = (line("M -50,-48 C -40,-44 -20,-44 -10,-48 M 10,-48 C 20,-44 40,-44 50,-48", 1.4, CG_SH)
           + line("M -40,-160 C -38,-140 -36,-120 -34,-100", 1.3, CG_SH))
    o.append(part(pa, CG, CG_SH, (8, 4), pid="kid-pants", hatch=True, inner=pin))
    for s in (-1, 1):
        pk = (f"M {s*56},-118 L {s*30},-118 C {s*28},-100 {s*28},-82 {s*30},-68 L {s*56},-68 Z")
        o.append(part(pk, CG, CG_SH, (s*3, 3), 2.2, pid=f"kid-pocket-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*57},-118 L {s*29},-118 L {s*29},-104 L {s*57},-104 Z", CG_LT)
                      + line(f"M {s*29},-104 L {s*57},-104", 1.8) + f'<circle cx="{s*43}" cy="-110" r="2.2" fill="{CG_SH}"/>'))
    # torso
    torso = ("M -18,-304 C -36,-300 -52,-294 -58,-278 C -64,-248 -64,-212 -60,-186 "
             "C -30,-180 30,-180 60,-186 C 64,-212 64,-248 58,-278 C 52,-294 36,-300 18,-304 Z")
    sm = ('<g id="kid-snowman">'
          + part("M -16,-234 C -18,-252 -8,-260 0,-260 C 8,-260 18,-252 16,-234 C 26,-228 26,-206 18,-198 C 8,-190 -8,-190 -18,-198 C -26,-206 -26,-228 -16,-234 Z",
                 "#fbf6f0", "#e2d8cf", (3, 3), 2)
          + fill("M -10,-262 L 10,-262 L 10,-272 C 6,-276 -6,-276 -10,-272 Z M -15,-261 L 15,-261 L 15,-257 L -15,-257 Z", "#2b2530")
          + f'<circle cx="-4" cy="-248" r="1.8" fill="{INK}"/><circle cx="5" cy="-248" r="1.8" fill="{INK}"/>'
          + fill("M 0,-244 L 12,-241 L 0,-240 Z", "#e7883c")
          + line("M -5,-237 C -1,-234 3,-234 6,-237", 1.3)
          + f'<circle cx="0" cy="-222" r="1.8" fill="{INK}"/><circle cx="0" cy="-212" r="1.8" fill="{INK}"/>'
          + fill("M -14,-236 C -6,-232 6,-232 14,-236 L 14,-231 C 6,-227 -6,-227 -14,-231 Z M 8,-232 L 14,-232 L 16,-220 L 10,-220 Z", "#6a8a6e")
          + "</g>")
    tin = (knit_row("flake", -280, -44, 44, 22, CREAM, 0.002, size=0.7) + sm
           + snowflake(-38, -230, 6, CREAM, 1.4) + snowflake(38, -222, 6, CREAM, 1.4)
           + snowflake(-34, -204, 4, CREAM, 1.2) + snowflake(36, -250, 4, CREAM, 1.2))
    o.append(part(torso, RED, RED_SH, (9, 4), 2.6, pid="kid-torso", hatch=True, inner=tin))
    o.append(part("M -60,-198 C -30,-192 30,-192 60,-198 L 60,-182 C 30,-176 -30,-176 -60,-182 Z", RED, RED_SH, (3, 3), 2.2,
                  pid="kid-hem", inner=ribs(-60, 60, -200, -176, 4.5, RED_SH, 0.9)))
    # arm on hip (viewer left)
    o.append(part("M -50,-290 C -70,-284 -84,-262 -88,-240 C -90,-226 -84,-212 -72,-206 L -60,-216 "
                  "C -64,-226 -66,-240 -60,-256 Z", RED, RED_SH, (5, 4), 2.6, pid="kid-arm-l", hatch=True,
                  inner=line("M -80,-246 C -76,-242 -72,-242 -68,-246", 1.3, RED_SH)))
    o.append(part("M -76,-216 C -84,-206 -80,-192 -68,-188 C -58,-186 -52,-194 -54,-204 C -56,-212 -64,-220 -76,-216 Z",
                  SKIN_K, SKIN_SH, (3, 3), 2.3, pid="kid-hand-l", inner=line("M -70,-206 C -66,-204 -62,-202 -58,-196", 1.3, SKIN_SH)))
    # raised fist (viewer right)
    o.append('<g id="kid-arm-r" data-pivot="50,-288">')
    o.append(part("M 44,-296 C 66,-304 98,-318 108,-344 C 114,-366 112,-396 108,-416 L 84,-416 "
                  "C 86,-396 88,-372 84,-358 C 74,-340 56,-326 38,-312 Z", RED, RED_SH, (6, 4), 2.6, pid="kid-upperarm-r", hatch=True,
                  inner=line("M 86,-352 C 92,-348 98,-346 104,-348", 1.3, RED_SH) + knit_row("flake", -380, 98, 98, 10, CREAM, 0, size=0.6)))
    o.append(part("M 84,-418 L 109,-418 L 110,-402 L 84,-402 Z", RED, RED_SH, (2, 2), 2.2, inner=ribs(85, 109, -420, -400, 4, RED_SH, 0.9)))
    o.append(part("M 82,-420 C 76,-440 84,-458 100,-460 C 116,-462 122,-446 118,-430 C 116,-420 110,-416 100,-416 C 92,-416 86,-416 82,-420 Z",
                  SKIN_K, SKIN_SH, (4, 3), 2.3, pid="kid-fist-r",
                  inner=line("M 86,-446 C 92,-450 98,-450 102,-446 M 86,-436 C 94,-440 102,-440 108,-436 M 88,-426 C 96,-430 104,-430 112,-428", 1.5)
                  + line("M 106,-454 C 112,-452 114,-446 112,-440", 1.3, SKIN_SH)))
    o.append("</g>")
    # neck + scarf
    o.append(part("M -14,-312 L -15,-296 L 15,-296 L 14,-312 Z", SKIN_K, SKIN_SH, (4, 0), 2.2, pid="kid-neck"))
    o.append(part("M -36,-312 C -14,-296 14,-296 36,-312 L 38,-292 C 14,-276 -14,-276 -38,-292 Z", SC, SC_SH, (3, 4), 2.4, pid="kid-scarf",
                  inner=line("M -26,-302 L -22,-284 M -12,-298 L -10,-280 M 2,-296 L 2,-278 M 14,-298 L 12,-280 M 26,-302 L 22,-284", 1.2, SC_SH)
                  + fill("M -34,-308 C -14,-294 14,-294 34,-308 L 34,-304 C 14,-290 -14,-290 -34,-304 Z", SC_LT, 0.9)))
    o.append(part("M 10,-294 L 32,-296 C 34,-272 36,-246 32,-224 L 12,-226 C 14,-250 14,-272 10,-294 Z", SC, SC_SH, (3, 3), 2.4, pid="kid-scarf-tail",
                  inner=fill("M 10,-266 L 34,-268 L 34,-260 L 11,-258 Z M 11,-246 L 35,-248 L 35,-240 L 12,-238 Z", SC_LT, 0.9)))
    o.append(line("M 14,-226 L 13,-216 M 19,-225 L 19,-215 M 24,-225 L 25,-215 M 29,-225 L 30,-216", 2.2, SC_SH))
    # head (big, round)
    cx, cy = 0, -356
    W, T, C = 60, 66, 56
    hf = ("M -62,-350 C -74,-380 -70,-416 -44,-432 C -36,-448 -14,-454 0,-446 C 14,-458 40,-452 50,-436 "
          "C 70,-424 76,-392 66,-356 L 60,-362 C 60,-376 54,-386 46,-392 C 42,-384 34,-378 26,-378 "
          "C 26,-388 22,-394 16,-398 C 8,-388 -4,-384 -14,-384 C -12,-392 -10,-398 -10,-402 "
          "C -24,-396 -38,-390 -50,-378 C -54,-370 -56,-360 -56,-350 Z")
    o.append(f'<g id="kid-head-rig" {hs(1.1, -300)}>')
    o.append(face_base(cx, cy, W, T, C, skin=SKIN_K, jaw=0.48, cheek=0.92, chin=1.06, hair_shadow=translate_path(hf, 0, 356), ear_y=(-2, 22), pre="kid"))
    o.append(blush(cx - 34, cy + 22, 15, 9, op=0.65))
    o.append(blush(cx + 34, cy + 22, 15, 9, op=0.65))
    for s in (-1, 1):
        w_, p_, l_ = eye(cx + s * 22, cy - 2, 15, 19, look=(0.5, -1.5), side=s, pr=0.64, pid=f"kid-eye-{'l' if s<0 else 'r'}")
        o.append(w_ + p_ + l_)
    o.append(brow(cx - 23, cy - 34, 22, 5, ang=-12, arch=4, side=-1, color=HAIR, pid="kid-brow-l"))
    o.append(brow(cx + 23, cy - 34, 22, 5, ang=-12, arch=4, side=1, color=HAIR, pid="kid-brow-r"))
    o.append(nose(cx + 1, cy + 14, 0.85))
    o.append(mouth_open(cx + 1, cy + 26, 17, 18, teeth=True, smile=0.12, pid="kid-mouth"))
    hin = (line("M -40,-424 C -24,-440 -4,-444 12,-440 M -28,-410 C -12,-426 10,-430 30,-424 M 26,-424 C 40,-430 54,-420 62,-404", 1.5, HAIR_LT)
           + fill("M -36,-428 C -22,-442 -2,-446 10,-442 C -4,-438 -18,-432 -28,-422 Z", HAIR_LT, 0.9))
    o.append(part(hf, HAIR, HAIR_SH, (6, 5), 2.6, pid="kid-hair-front", inner=hin))
    o.append(part("M -8,-448 C -16,-464 -6,-478 8,-474 C 0,-468 0,-458 4,-448 Z", HAIR, None, sw=2.2, pid="kid-tuft1"))
    o.append(part("M 14,-452 C 20,-466 34,-468 40,-458 C 30,-458 24,-454 24,-446 Z", HAIR, None, sw=2.2, pid="kid-tuft2"))
    o.append(part("M -50,-424 C -62,-430 -70,-424 -72,-414 C -64,-418 -58,-416 -54,-410 Z", HAIR, None, sw=2.2, pid="kid-tuft3"))
    o.append("</g>")
    return "".join(o)


# ============================================================== DELTA
def delta():
    OR, OR_SH, OR_LT = "#e8963f", "#c9772f", "#f3b067"
    ST = "#b8652a"
    CR, CR_SH = "#f6e6cc", "#e3cba8"
    o = [ground_shadow(78, 9)]
    # tail curling up on the viewer's left, behind the body
    tail = ("M -40,-14 C -80,-14 -100,-44 -96,-84 C -94,-104 -84,-118 -72,-120 C -62,-120 -60,-110 -68,-104 "
            "C -80,-94 -82,-66 -76,-50 C -70,-36 -56,-30 -40,-32 Z")
    o.append(part(tail, OR, OR_SH, (6, 3), 2.4, pid="delta-tail",
                  inner=fill("M -94,-74 L -78,-72 L -78,-64 L -95,-66 Z M -90,-96 L -76,-90 L -78,-84 L -93,-88 Z "
                             "M -84,-40 L -72,-50 L -66,-44 L -78,-32 Z M -80,-114 L -70,-104 L -74,-100 L -84,-108 Z", ST)))
    body = ("M -34,-106 C -58,-94 -66,-56 -62,-26 C -60,-8 -50,0 -36,0 L 36,0 C 50,0 60,-8 62,-26 "
            "C 66,-56 58,-94 34,-106 Z")
    stripes = fill("M -60,-60 L -44,-62 L -46,-56 L -60,-52 Z M -60,-42 L -46,-44 L -48,-38 L -60,-34 Z "
                   "M 60,-60 L 44,-62 L 46,-56 L 60,-52 Z M 60,-42 L 46,-44 L 48,-38 L 60,-34 Z "
                   "M -56,-82 L -42,-80 L -44,-75 L -57,-76 Z M 56,-82 L 42,-80 L 44,-75 L 57,-76 Z", ST)
    o.append(part(body, OR, OR_SH, (8, 4), 2.6, pid="delta-body", inner=stripes))
    o.append(part("M -26,-104 C -32,-80 -30,-50 -20,-30 C -10,-22 10,-22 20,-30 C 30,-50 32,-80 26,-104 Z", CR, CR_SH, (4, 3), 2,
                  pid="delta-chest", inner=line("M -10,-80 L -6,-74 L -2,-80 M 2,-66 L 6,-60 L 10,-66 M -8,-52 L -4,-46 L 0,-52", 1.2, CR_SH)))
    # haunches
    for s in (-1, 1):
        o.append(part(f"M {s*58},-54 C {s*70},-30 {s*66},0 {s*42},2 L {s*28},2 C {s*32},-18 {s*40},-40 {s*50},-56 Z",
                      OR, OR_SH, (s*3, 3), 2.4, pid=f"delta-haunch-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*62},-30 L {s*50},-32 L {s*51},-26 L {s*62},-22 Z", ST)))
    # front legs
    for s in (-1, 1):
        lg = f"M {s*30},-72 C {s*32},-44 {s*32},-18 {s*31},-6 C {s*30},2 {s*10},2 {s*9},-6 C {s*8},-22 {s*9},-46 {s*11},-72 Z"
        o.append(part(lg, OR, OR_SH, (s*3, 2), 2.4, pid=f"delta-leg-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*30},-46 L {s*10},-44 L {s*10},-40 L {s*30},-42 Z M {s*31},-32 L {s*9},-30 L {s*9},-26 L {s*31},-28 Z", ST)
                      + fill(f"M {s*32},-14 C {s*32},-4 {s*30},4 {s*20},4 C {s*10},4 {s*8},-4 {s*8},-14 Z", CR)
                      + line(f"M {s*16},-2 L {s*16},-8 M {s*23},-2 L {s*23},-8", 1.3, CR_SH)))
    # collar + bell
    o.append(part("M -36,-106 C -14,-94 14,-94 36,-106 L 36,-96 C 14,-84 -14,-84 -36,-96 Z", BURG, BURG_SH, (2, 3), 2.2, pid="delta-collar"))
    o.append(part("M 0,-92 C 7,-92 10,-86 10,-82 C 10,-76 6,-72 0,-72 C -6,-72 -10,-76 -10,-82 C -10,-86 -7,-92 0,-92 Z",
                  "#e6b24c", "#b98629", (2, 2), 2, pid="delta-bell",
                  inner=line("M -9,-84 L 9,-84 M 0,-80 L 0,-73", 1.4, "#8b6220") + '<circle cx="-3" cy="-87" r="1.8" fill="#fff3c8"/>'))
    # head
    o.append(f'<g id="delta-head" {hs(1.14, -100)}>')
    for s in (-1, 1):
        ear = f"M {s*46},-160 C {s*50},-182 {s*48},-200 {s*42},-206 C {s*30},-202 {s*20},-192 {s*14},-182 Z"
        o.append(part(ear, OR, OR_SH, (s*3, 2), 2.4, pid=f"delta-ear-{'l' if s<0 else 'r'}",
                      inner=fill(f"M {s*40},-170 C {s*42},-182 {s*42},-192 {s*39},-197 C {s*32},-192 {s*26},-186 {s*22},-178 Z", "#f0a8a2")))
    hd = ("M 0,-190 C 32,-190 52,-172 54,-148 C 60,-140 62,-126 54,-120 C 52,-112 46,-104 36,-100 "
          "C 20,-92 -20,-92 -36,-100 C -46,-104 -52,-112 -54,-120 C -62,-126 -60,-140 -54,-148 C -52,-172 -32,-190 0,-190 Z")
    hin = (fill("M -14,-188 L -10,-170 L -6,-188 Z M -3,-190 L 0,-168 L 3,-190 Z M 6,-188 L 10,-170 L 14,-188 Z", ST)
           + fill("M -54,-136 L -40,-134 L -41,-130 L -55,-130 Z M -54,-124 L -42,-124 L -43,-120 L -54,-118 Z "
                  "M 54,-136 L 40,-134 L 41,-130 L 55,-130 Z M 54,-124 L 42,-124 L 43,-120 L 54,-118 Z", ST))
    o.append(part(hd, OR, OR_SH, (8, 3), 2.6, pid="delta-face", light=OR_LT, ld=(-5, -6), inner=hin))
    o.append(part("M -22,-128 C -26,-116 -20,-104 -8,-102 C -4,-101 4,-101 8,-102 C 20,-104 26,-116 22,-128 C 12,-136 -12,-136 -22,-128 Z",
                  CR, CR_SH, (3, 3), 1.8, pid="delta-muzzle"))
    o.append(blush(-34, -122, 10, 6, op=0.5, lines=False) + blush(34, -122, 10, 6, op=0.5, lines=False))
    for s in (-1, 1):
        w_, p_, l_ = eye(s * 22, -146, 13, 14.5, look=(0, 0.5), side=s, pr=0.7, pid=f"delta-eye-{'l' if s<0 else 'r'}")
        o.append(w_ + p_ + l_)
    o.append(part("M -6,-126 C -6,-130 6,-130 6,-126 C 6,-122 2,-119 0,-118 C -2,-119 -6,-122 -6,-126 Z", "#d98584", None, sw=1.6, pid="delta-nose"))
    o.append('<g id="delta-mouth">'
             + fill("M -10,-114 C -8,-104 8,-104 10,-114 C 6,-112 2,-112 0,-116 C -2,-112 -6,-112 -10,-114 Z", "#6a2b37")
             + fill("M -6,-110 C -4,-105 4,-105 6,-110 C 3,-109 -3,-109 -6,-110 Z", "#e07d88")
             + line("M 0,-118 L 0,-115 M -12,-114 C -8,-110 -3,-111 0,-115 C 3,-111 8,-110 12,-114", 1.8)
             + line("M -10,-114 C -8,-104 8,-104 10,-114", 1.8) + "</g>")
    o.append(line("M -28,-120 L -58,-126 M -28,-114 L -58,-112 M 28,-120 L 58,-126 M 28,-114 L 58,-112", 1.2, "#7a5a50", 0.8))
    o.append("</g>")
    return "".join(o)
