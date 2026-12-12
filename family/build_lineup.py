"""Build lineup.html: the six-character lineup preview (16:9, designed at 1920x1080,
rendered at 2x = 3840x2160). Run: python3 build_lineup.py && node render_lineup.js"""
import base64, os
from characters import dad, mom, brother, ruoxi, kid, delta
from lib import INK, line

HERE = os.path.dirname(os.path.abspath(__file__))
GROUND = 960


def font(name, file):
    b = base64.b64encode(open(os.path.join(HERE, "fonts", file), "rb").read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{b}) format('woff2');}}"


CAST = [
    # id, draw, x, top-of-head y (for labels), zh, pinyin, thai, role
    ("dad", dad, 255, 238, "林志远", "Lín Zhìyuǎn", "หลิน จื้อหย่วน", "คุณพ่อ"),
    ("mom", mom, 565, 336, "苏婉晴", "Sū Wǎnqíng", "ซู หว่านฉิง", "คุณแม่"),
    ("bro", brother, 880, 236, "林宇辰", "Lín Yǔchén", "หลิน อวี่เฉิน", "พี่ชาย"),
    ("rx", ruoxi, 1190, 318, "林若曦", "Lín Ruòxī", "หลิน รั่วซี", "ตัวละครหลัก"),
    ("kid", kid, 1480, 466, "林小宇", "Lín Xiǎoyǔ", "หลิน เสี่ยวอวี่", "น้องชาย"),
    ("delta", delta, 1740, 728, "德尔塔", "Dé’ěrtǎ", "เด๋อเอ่อร์ถ่า", "แมว"),
]

DEFS = """
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
  <rect width="6" height="6" fill="none"/><line x1="0" y1="0" x2="0" y2="6" stroke="#29232E" stroke-width="0.9" opacity="0.16"/>
</pattern>
<filter id="pencil" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="4" result="warp"/>
  <feDisplacementMap in="SourceGraphic" in2="warp" scale="2.4" xChannelSelector="R" yChannelSelector="G" result="wob"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="11" result="grain"/>
  <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.12  0 0 0 0 0.2  0.55 0 0 0 -0.3" result="g2"/>
  <feComposite in="g2" in2="wob" operator="in" result="g3"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.05" numOctaves="2" seed="7" result="paint"/>
  <feColorMatrix in="paint" type="matrix" values="0 0 0 0 1  0 0 0 0 0.97  0 0 0 0 0.95  0.9 0 0 0 -0.42" result="p2"/>
  <feComposite in="p2" in2="wob" operator="in" result="p3"/>
  <feMerge><feMergeNode in="wob"/><feMergeNode in="g3"/></feMerge>
</filter>
<filter id="paper" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="2" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.33  0 0 0 0 0.42  0 0 0 -0.9 0.55"/>
</filter>
<filter id="brush" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="0.02 0.06" numOctaves="3" seed="9" result="t"/>
  <feDisplacementMap in="SourceGraphic" in2="t" scale="38" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%">
  <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="3" result="t"/>
  <feDisplacementMap in="SourceGraphic" in2="t" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>
</filter>
"""


def background():
    s = ['<g id="bg-layer">', '<rect width="1920" height="1080" fill="#f6e8e5"/>']
    # soft lavender brush washes behind the cast (painted, not a gradient)
    blobs = [
        ("M 60,980 C 40,800 90,640 160,560 C 230,480 260,700 330,620 C 400,540 420,420 520,470 C 610,520 600,700 700,640 "
         "C 790,590 800,470 900,500 C 1000,530 980,700 1080,660 C 1160,620 1170,520 1260,540 C 1360,560 1340,700 1440,700 "
         "C 1540,700 1560,600 1660,620 C 1760,640 1800,760 1860,820 L 1870,990 Z", "#e6d0df", 0.75),
        ("M 120,990 C 140,880 220,820 300,850 C 380,880 420,800 520,820 C 640,850 700,900 820,880 C 960,860 1040,800 1180,830 "
         "C 1320,860 1400,800 1540,830 C 1660,860 1760,860 1820,920 L 1820,1000 Z", "#dcc2d6", 0.6),
    ]
    for d, c, op in blobs:
        s.append(f'<path d="{d}" fill="{c}" opacity="{op}" filter="url(#brush)"/>')
    # little painted fir trees in the far back, very faint
    for x, h in ((70, 300), (1860, 260), (1010, 160), (395, 150)):
        y = 900
        d = (f"M {x},{y-h} L {x+h*0.18},{y-h*0.62} L {x+h*0.08},{y-h*0.62} L {x+h*0.26},{y-h*0.3} "
             f"L {x+h*0.12},{y-h*0.3} L {x+h*0.32},{y} L {x-h*0.32},{y} L {x-h*0.12},{y-h*0.3} "
             f"L {x-h*0.26},{y-h*0.3} L {x-h*0.08},{y-h*0.62} L {x-h*0.18},{y-h*0.62} Z")
        s.append(f'<path d="{d}" fill="#d3b8cf" opacity="0.55" filter="url(#brush)"/>')
    # floor wash and a pencil ground line
    s.append(f'<path d="M 0,{GROUND-6} C 400,{GROUND-14} 1500,{GROUND-2} 1920,{GROUND-10} L 1920,1080 L 0,1080 Z" fill="#efdcdc" opacity="0.9"/>')
    s.append(line(f"M 40,{GROUND+4} C 500,{GROUND-2} 1300,{GROUND+8} 1880,{GROUND}", 1.4, "#b892ad", 0.55))
    for x in range(60, 1880, 38):
        s.append(line(f"M {x},{GROUND+14} l 10,-6", 1, "#c4a3bb", 0.45))
    # sparse painted snow dots
    import random
    random.seed(5)
    for _ in range(70):
        x, y, r = random.uniform(20, 1900), random.uniform(120, 900), random.uniform(1.5, 3.6)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="0.55"/>')
    s.append("</g>")
    return "".join(s)


def labels():
    s = ['<g id="text-layer" font-family="Nunito, Mali, sans-serif">']
    s.append('<text x="60" y="1040" font-family="Gochi" font-size="46" fill="#51405F">Character Lineup</text>')
    s.append(line("M 58,1052 C 160,1048 290,1056 392,1048", 2.6, "#a88cbf", 0.8))
    s.append('<text x="414" y="1038" font-family="Mali" font-weight="600" font-size="21" fill="#79618F">ครอบครัวหลิน · Phase 01 Preview</text>')
    for cid, _, x, top, zh, py, th, role in CAST:
        y = top - 118
        s.append(f'<g id="label-{cid}" text-anchor="middle">')
        s.append(f'<text x="{x}" y="{y}" font-family="ZCOOL" font-size="44" fill="#51405F">{zh}</text>')
        s.append(f'<text x="{x}" y="{y+30}" font-family="Nunito" font-weight="700" font-size="21" fill="#79618F">{py}</text>')
        s.append(f'<text x="{x}" y="{y+64}" font-family="Mali" font-weight="600" font-size="21" fill="#79618F">{th} ({role})</text>')
        s.append(line(f"M {x+6},{y+76} C {x+12},{y+86} {x+8},{y+94} {x+2},{y+102} M {x-4},{y+96} L {x+2},{y+102} L {x+9},{y+97}", 2, "#a88cbf", 0.9))
        s.append("</g>")
    s.append("</g>")
    return "".join(s)


def build():
    cast = []
    for cid, fn, x, *_ in CAST:
        cast.append(f'<g id="char-{cid}" transform="translate({x} {GROUND})" filter="url(#pencil)">{fn()}</g>')
    css = (font("ZCOOL", "zcool.woff2") + font("Mali", "mali.woff2") + font("Nunito", "nunito.woff2")
           + font("Gochi", "gochi.woff2"))
    svg = (f'<svg id="lineup" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">'
           f"<defs>{DEFS}</defs>{background()}"
           f'<g id="character-layer">{"".join(cast)}</g>'
           f'<rect id="paper-grain" width="1920" height="1080" filter="url(#paper)" opacity="0.5" style="mix-blend-mode:multiply"/>'
           f"{labels()}</svg>")
    html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lin Family · Character Lineup Preview</title>
<meta name="claude:search" content="A 16:9 character lineup sheet for a 2D cartoon family series: a father, mother, older brother, the main character (a 24-year-old woman with a red bow), a little brother and an orange tabby cat, standing in a row in Christmas sweaters. Each is labelled with a Chinese name, pinyin and Thai name. Hand-drawn style with ink outlines, cel shading and paper grain on a pink-cream background.">
<style>{css}
html,body{{margin:0;background:#2a2430;}}
.stage{{max-width:1920px;margin:0 auto;}}
p{{font:15px/1.5 system-ui,sans-serif;color:#e9dfe9;max-width:1920px;margin:12px auto;padding:0 16px;}}
a{{color:#d8c2ff;}}
svg{{display:block;width:100%;height:auto;}}
</style></head>
<body><div class="stage">{svg}</div>
<p>Phase 01 · Character Lineup Preview — <a href="lineup-4k.png">open the 3840×2160 PNG</a></p></body></html>"""
    open(os.path.join(HERE, "lineup.html"), "w").write(html)
    print("wrote lineup.html", len(html) // 1024, "KB")


if __name__ == "__main__":
    build()
