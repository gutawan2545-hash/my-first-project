"""Phase 04 sheet 4: set pieces and decor.
  props-carousel         PR-CAROUSEL assembled + four steps of its turn
  props-carousel-layers  the seven layers it is built from (which turn, which stay)
  props-decor            PR-TREE (the approved ENV-02 tree, S04 state with gifts 1-5) + PR-DECOR pieces
  carousel spin          src/generated/props_carousel_spin.ts: 135 frames = one 120 degree turn, loops seamlessly

Run: python3 -I tools/props_sheet4.py
"""
import json, math, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
import props as pr  # noqa: E402
import prop_carousel as pc  # noqa: E402
import env_living as lv  # noqa: E402
from env_living import P, rect, glow  # noqa: E402
from look_sheet import T, BG  # noqa: E402
from props_sheet1 import shadow  # noqa: E402

root = ch.root
NIGHT = ('<rect width="1920" height="1080" fill="#161d36"></rect>')

def g(markup, x, y, s, filt=True):
    f = ' filter="url(#gouacheFine)"' if filt else ''
    return f'<g{f} transform="translate({x} {y}) scale({s})">{markup}</g>'

def plate_carousel():
    out = (BG + T(70, 80, 42, 'Phase 04 · แผ่นที่ 4: ม้าหมุน (แยกชิ้นหมุนได้)', anchor='start', fam='EP Thai Bold')
           + T(70, 116, 22, 'หน้าตาเดียวกับม้าหมุนในฉากสวนสนุกที่ผ่านแล้ว · ม้า 9 ตัวหมุนรอบเสากลาง ขึ้นลงสลับกัน ไฟวิ่ง', '#b9b3c9', anchor='start'))
    out += g(pc.assembled(0.0, 0), 560, 860, 1.12)
    out += T(560, 990, 24, 'ประกอบครบ', '#f2c46d', fam='EP Thai Bold')
    steps = [(0, 'เริ่ม'), (1, '+10°'), (2, '+20°'), (3, '+30°')]
    for i, (k, lab) in enumerate(steps):
        col, row = i % 2, i // 2
        cx, base = 1220 + col * 470, 520 + row * 420
        out += f'<rect x="{cx - 220}" y="{base - 360}" width="440" height="400" rx="18" fill="#1f2746"></rect>'
        out += g(pc.assembled(k * math.pi / 18, k), cx, base - 66, 0.6)
        out += T(cx, base + 26, 20, f'จังหวะ {i + 1} · {lab}', '#d8d2e6')
    out += T(1455, 1010, 18, 'หมุนครบ 120° ภาพกลับมาตรงเดิมพอดี วนซ้ำได้ไม่สะดุด · ดูแอนิเมชันจริงในหน้า Preview', '#b9b3c9')
    return out

def plate_layers():
    out = (BG + T(70, 80, 42, 'ม้าหมุน: แยก 7 ชั้น', anchor='start', fam='EP Thai Bold')
           + T(70, 116, 22, 'ชั้นสีชมพู = หมุนตามมุม · ชั้นสีเทา = อยู่กับที่ · เรียงจากหลังไปหน้า ซ้อนกันได้ภาพประกอบครบ', '#b9b3c9', anchor='start'))
    L = pc.carousel(0.0, 0)
    names = [('back', 'ผนังกระจกด้านใน', False), ('floor', 'พื้นหมุน', True), ('riders_b', 'ม้าแถวหลัง (มืดลง เล็กลง)', True),
             ('column', 'เสากลาง', False), ('riders_f', 'ม้าแถวหน้า', True), ('skirt', 'ขอบพื้น + ไฟวิ่ง', False), ('canopy', 'หลังคาหมุน + แถบไฟ', True)]
    for i, (key, name, turns) in enumerate(names):
        col, row = i % 4, i // 4
        cx, top = 60 + col * 450 + 225, 150 + row * 440
        out += f'<rect x="{cx - 215}" y="{top}" width="430" height="420" rx="18" fill="#1f2746"></rect>'
        out += g(L[key], cx, top + 300, 0.58)
        out += f'<rect x="{cx - 200}" y="{top + 14}" width="{60 if turns else 76}" height="26" rx="13" fill="{"#c27f92" if turns else "#4a4f66"}"></rect>'
        out += T(cx - 200 + (30 if turns else 38), top + 33, 15, 'หมุน' if turns else 'อยู่กับที่', '#ffffff', fam='EP Thai Bold')
        out += T(cx, top + 392, 20, f'{i + 1}. {name}', '#f2c46d', fam='EP Thai Bold')
    cx, top = 60 + 3 * 450 + 225, 590
    out += f'<rect x="{cx - 215}" y="{top}" width="430" height="420" rx="18" fill="#26304f"></rect>'
    out += g(pc.assembled(0.0, 0, False), cx, top + 300, 0.58) + T(cx, top + 392, 20, 'รวม 1–7', '#f2c46d', fam='EP Thai Bold')
    return out

# ------------------------------------------------------------------ PR-DECOR pieces (scene units, origin bottom-centre)
COLS = ['#b8232f', '#c99a4a', '#e8a7b4', '#8a78b8']

def bauble(x, y, r, c, band=None):
    out = rect(x - r * 0.28, y - r - r * 0.32, r * 0.56, r * 0.36, '#c99a4a') + f'<circle cx="{x}" cy="{y - r * 1.38:.1f}" r="{r*0.16:.1f}" fill="none" stroke="#c99a4a" stroke-width="{r*0.08:.1f}"></circle>'
    out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>'
    out += P(f'M{x + r*0.2:.1f} {y - r*0.97:.1f} A{r} {r} 0 0 1 {x + r*0.2:.1f} {y + r*0.97:.1f} A{r*1.2} {r} 0 0 0 {x + r*0.2:.1f} {y - r*0.97:.1f} Z', '#000', ' opacity="0.16"')
    if band:
        out += f'<path d="M{x - r*0.96:.1f} {y - r*0.2:.1f} Q{x} {y + r*0.12:.1f} {x + r*0.96:.1f} {y - r*0.2:.1f}" stroke="{band}" stroke-width="{r*0.22:.1f}" fill="none"></path>'
    out += f'<circle cx="{x - r*0.38:.1f}" cy="{y - r*0.38:.1f}" r="{r*0.24:.1f}" fill="#ffffff" opacity="0.55"></circle>'
    return out

def baubles():
    out = ''
    for i, (x, r, b) in enumerate([(-105, 30, '#f4ece2'), (-35, 26, None), (35, 30, '#f4ece2'), (105, 26, None)]):
        out += bauble(x, -r - 4, r, COLS[i], b)
    return out, 260, 90

def garland():
    out = ''
    pts = [(-200 + i * 20, -60 + 60 * 4 * (i / 20) * (1 - i / 20)) for i in range(21)]
    for i, (x, y) in enumerate(pts):
        out += f'<ellipse cx="{x}" cy="{y:.1f}" rx="26" ry="13" transform="rotate({(-25 if i % 2 else 20)} {x} {y:.1f})" fill="{"#1f4a3a" if i % 2 else "#2d5e4a"}"></ellipse>'
    for i, (x, y) in enumerate(pts[1::3]):
        out += f'<circle cx="{x}" cy="{y + 12:.1f}" r="9" fill="{COLS[i % 4]}"></circle><circle cx="{x-3}" cy="{y + 9:.1f}" r="2.6" fill="#fff" opacity="0.6"></circle>'
    for i, (x, y) in enumerate(pts[::2]):
        out += f'<circle cx="{x + 6}" cy="{y - 6:.1f}" r="3.6" fill="#ffe8c2"></circle>' + glow(x + 6, round(y - 6), 16, 0.7, 'bulbGlow')
    for x in (-200, 200):
        out += P(f'M{x} -78 C{x-18} -92 {x-24} -70 {x-6} -72 Z M{x} -78 C{x+18} -92 {x+24} -70 {x+6} -72 Z', '#b8232f') + f'<circle cx="{x}" cy="-76" r="4" fill="#9b1d27"></circle>'
    return '<g transform="translate(0 0)">' + out + '</g>', 440, 110

def star():
    s = ' '.join(f'{(60 if k % 2 == 0 else 25) * math.sin(k * math.pi / 5):.1f},{-66 - (60 if k % 2 == 0 else 25) * math.cos(k * math.pi / 5):.1f}' for k in range(10))
    half = ' '.join(f'{(60 if k % 2 == 0 else 25) * math.sin(k * math.pi / 5):.1f},{-66 - (60 if k % 2 == 0 else 25) * math.cos(k * math.pi / 5):.1f}' for k in range(0, 6)) + ' 0,-66'
    return (glow(0, -66, 120, 0.7, 'bulbGlow') + f'<polygon points="{s}" fill="#c99a4a"></polygon><polygon points="{half}" fill="#e6c07a"></polygon>'
            + f'<polygon points="{s}" fill="#f2c46d" transform="translate(0 -66) scale(0.45) translate(0 66)"></polygon>'), 140, 140

def bows():
    out = ''
    for x, c, cd in ((-70, '#b8232f', '#9b1d27'), (70, '#e8a7b4', '#c27f92')):
        out += P(f'M{x-6} -64 L{x-30} -4 L{x-16} -10 L{x-10} 0 L{x+2} -60 Z M{x+6} -64 L{x+30} -4 L{x+16} -10 L{x+10} 0 L{x-2} -60 Z', cd)
        out += P(f'M{x} -66 C{x-40} -100 {x-58} -50 {x-8} -58 Z M{x} -66 C{x+40} -100 {x+58} -50 {x+8} -58 Z', c)
        out += P(f'M{x} -66 C{x-28} -88 {x-40} -60 {x-8} -60 Z', '#fff', ' opacity="0.12"')
        out += rect(x - 9, -72, 18, 16, cd, ' rx="5"')
    return out, 230, 110

def ribbon():
    out = f'<path d="M-170 -40 C-120 -110 -60 10 0 -60 C60 -130 120 -10 170 -70" stroke="#c99a4a" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="1 9"></path>'
    out += P('M-150 -10 C-110 -70 -40 30 10 -30 C60 -90 120 -20 160 -50 L164 -38 C120 -6 66 -74 20 -16 C-34 50 -104 -50 -142 2 Z', '#8a78b8')
    out += P('M-150 -10 C-110 -70 -40 30 10 -30 L14 -22 C-34 40 -104 -56 -142 2 Z', '#a594cc')
    for x, y in ((150, -44), (-148, -4)):
        out += P(f'M{x} {y} c10 14 -6 22 4 34 c8 10 -6 18 2 26', 'none', ' stroke="#8a78b8" stroke-width="5" stroke-linecap="round"')
    return out, 360, 130

def holly():
    out = ''
    for a in (-30, 30, 150, 210):
        out += (f'<g transform="translate(0 -40) rotate({a})">'
                + P('M0 0 C14 -10 28 -6 38 -16 C42 -6 52 -4 62 -6 C56 6 52 14 58 20 C44 18 34 24 28 18 C18 22 8 14 0 0 Z', '#2d6a52' if a % 60 else '#1f4a3a')
                + P('M2 0 L56 8', 'none', ' stroke="#173a2d" stroke-width="2"') + '</g>')
    for x, y in ((-8, -44), (8, -46), (0, -32)):
        out += f'<circle cx="{x}" cy="{y}" r="9" fill="#b8232f"></circle><circle cx="{x-3}" cy="{y-3}" r="2.6" fill="#ffb0b6"></circle>'
    return out, 140, 100

def lights():
    out = '<path d="M-190 -70 Q-95 -10 0 -60 Q95 -10 190 -70" stroke="#2c2540" stroke-width="3" fill="none"></path>'
    for i in range(11):
        t = i / 10
        x = -190 + 380 * t
        seg = (t * 2) % 1
        y = -70 + 60 * 4 * seg * (1 - seg) * 0.82 + 10
        out += rect(x - 3, y - 12, 6, 8, '#3a3346') + f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5.5" ry="8" fill="#ffe8c2"></ellipse>' + glow(round(x), round(y), 26, 0.75, 'bulbGlow')
    return out, 420, 100

def stockings():
    out = ''
    for i, (c, cuff) in enumerate([('#b8232f', '#f4ece2'), ('#1f4a3a', '#f4ece2'), ('#d995a6', '#f4ece2'), ('#8a78b8', '#f4ece2'), ('#f4ece2', '#b8232f')]):
        x = -200 + i * 80
        out += f'<path d="M{x} -112 L{x} -86" stroke="#c99a4a" stroke-width="2"></path>'
        out += P(f'M{x-15} -88 L{x+15} -88 L{x+15} -40 C{x+15} -26 {x+28} -22 {x+30} -10 C{x+30} 4 {x+14} 6 {x+2} 0 L{x-15} -14 Z', c)
        out += rect(x - 18, -94, 36, 14, cuff, ' rx="4"') + P(f'M{x-15} -26 L{x+5} -10', 'none', f' stroke="{cuff}" stroke-width="3" opacity="0.6"')
    x = 200
    out += f'<path d="M{x} -112 L{x} -96" stroke="#c99a4a" stroke-width="2"></path>' + P(f'M{x-9} -98 L{x+9} -98 L{x+9} -70 C{x+9} -62 {x+16} -60 {x+17} -54 C{x+17} -46 {x+8} -45 {x+1} -48 L{x-9} -56 Z', '#e79a4a') + rect(x - 11, -102, 22, 9, '#f4ece2', ' rx="3"')
    out += f'<path d="M-230 -112 L232 -112" stroke="#7a4f38" stroke-width="6"></path>'
    return out, 470, 125

def wreath():
    out = ''
    for i in range(22):
        a = i / 22 * 2 * math.pi
        x, y = 70 * math.cos(a), -90 + 70 * math.sin(a)
        out += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="26" ry="16" transform="rotate({math.degrees(a)+90:.0f} {x:.1f} {y:.1f})" fill="{"#1f4a3a" if i % 2 else "#2d5e4a"}"></ellipse>'
    for i in range(10):
        a = i / 10 * 2 * math.pi + 0.3
        out += f'<circle cx="{72*math.cos(a):.1f}" cy="{-90 + 72*math.sin(a):.1f}" r="6" fill="{COLS[i % 4]}"></circle>'
    out += P('M0 -30 C-30 -44 -46 -34 -44 -18 C-42 -4 -20 -6 0 -20 C20 -6 42 -4 44 -18 C46 -34 30 -44 0 -30 Z', '#b8232f')
    out += P('M-6 -24 L-22 22 L-8 18 L0 30 Z M6 -24 L22 22 L8 18 L0 30 Z', '#9b1d27') + '<circle cx="0" cy="-24" r="9" fill="#b8232f"></circle>'
    return '<g transform="translate(0 -30)">' + out + '</g>', 190, 220

DECOR = [('พวงมาลัยสน', garland), ('ลูกบอล 4 สี', baubles), ('ดาวยอดต้น', star), ('โบแดง · โบชมพู', bows),
         ('ริบบิ้นม่วง + สายทอง', ribbon), ('ใบฮอลลี่', holly), ('สายไฟประดับ', lights), ('ถุงเท้าแขวน 5 + แมว 1', stockings), ('พวงหรีด', wreath)]

def plate_decor():
    out = (BG + T(70, 80, 42, 'ต้นคริสต์มาสและของตกแต่ง', anchor='start', fam='EP Thai Bold')
           + T(70, 116, 22, 'ต้นเดียวกับในห้องนั่งเล่นที่ผ่านแล้ว · มีแดง ทอง ชมพู ม่วงทุกชิ้น · ใช้ซ้ำได้ทุกฉาก', '#b9b3c9', anchor='start'))
    out += '<rect x="70" y="150" width="600" height="880" rx="18" fill="#1f2746"></rect>'
    out += f'<g filter="url(#gouacheFine)" transform="translate({370 - 1560 * 0.98:.1f} {175 - 84 * 0.98:.1f}) scale(0.98)">{lv.tree()}</g>'
    gy = 175 + (782 - 84) * 0.98 - 14
    k = pr.K * 0.98
    for n, dx, dy in ((3, -125, -40), (4, 150, -34), (1, -60, 0), (2, 35, 6), (5, 150, 12)):
        m, w, h = pr.gift(n)
        out += g(m, 370 + dx, gy + dy, round(k, 3))
    out += T(370, 1000, 22, 'PR-TREE · สภาพ S04: กล่อง 1–5 ใต้ต้น', '#f2c46d', fam='EP Thai Bold')
    cw, chh, x0, y0 = 400, 292, 700, 150
    for i, (name, fn) in enumerate(DECOR):
        col, row = i % 3, i // 3
        cx, base = x0 + col * cw + cw / 2, y0 + row * chh + 210
        out += f'<rect x="{x0 + col*cw + 10}" y="{y0 + row*chh}" width="{cw - 20}" height="{chh - 14}" rx="18" fill="#1f2746"></rect>'
        m, w, h = fn()
        sc = min((cw - 70) / w, 165 / h, 1.4)
        out += g(m, round(cx), base, round(sc, 3))
        out += T(cx, base + 44, 20, name, '#f2c46d', fam='EP Thai Bold')
    return out

def spin_frames(n=135):
    frames = []
    for f in range(n):
        th = (2 * math.pi / 3) * f / n
        frames.append(NIGHT + T(960, 70, 30, 'PR-CAROUSEL · ทดสอบหมุน (วนซ้ำ)', '#d8d2e6', fam='EP Thai Bold')
                      + g(pc.assembled(th, (f // 9) % 3), 960, 880, 1.45))
    return frames

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>(.*?)</defs>', src, re.S).group(1)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>(.*?)</defs>', xy.split('<svg', 1)[1], re.S).group(1)
    alldefs = f'<defs>{defs}{xy_defs}{pr.DEFS}{lv.EXTRA_DEFS}</defs>'
    plates = {'carousel': plate_carousel(), 'carousel-layers': plate_layers(), 'decor': plate_decor()}
    for name, body in plates.items():
        (root/f'assets/props/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{alldefs}{body}</svg>')
    (root/'src/generated/props_set.ts').write_text('// Generated by tools/props_sheet4.py — do not edit by hand.\n'
        + ''.join(f'export const PROPS_{k.upper().replace("-", "_")} = {json.dumps(alldefs + v)};\n' for k, v in plates.items()))
    frames = spin_frames()
    (root/'src/generated/props_carousel_spin.ts').write_text('// Generated by tools/props_sheet4.py — do not edit by hand.\n'
        f'export const SPIN_DEFS = {json.dumps(alldefs)};\nexport const SPIN_FRAMES: string[] = {json.dumps(frames)};\n')
    full = alldefs + ''.join(plates.values()) + frames[0]
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    print('ok props sheet 4 · missing refs:', sorted(urls - ids), '· spin frame KB', len(frames[0]) // 1024)

if __name__ == '__main__':
    main()
