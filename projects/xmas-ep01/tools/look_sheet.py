"""Phase 02 sheet 2: front-only "look" poses (the user chose this instead of 3/4 and side views).

The body, hair and face shape never move. To read as looking left/right, only ears, eyes (+brows),
nose, mouth (and cheeks with them) slide a little; the irises can also glance on their own.
Amounts live in characters.SHIFT. Xiaoyue's approved front SVG is shifted by the same amounts
(string transform, no redraw). look=0, gaze=0 gives back the approved art exactly.

Run: python3 -I tools/look_sheet.py
Out: assets/characters/looks-xy.svg, assets/characters/looks-cast.svg, src/generated/looks.ts
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402

root = ch.root
EAR_PREFIXES = ('M151 198 C135 192', 'M249 198 C265 192', 'M137 209 C132 213')

def xy_look(svg, look, gaze):
    S = ch.SHIFT
    ex, nx, mx, cx, ax, g = S['eyes']*look, S['nose']*look, S['mouth']*look, S['cheek']*look, S['ear']*look, S['gaze']*gaze
    out = svg
    # ears (fills, thin outlines, inner lines, silhouette outline copies) + earrings
    for pre in EAR_PREFIXES:
        out = re.sub(r'(<path d="' + re.escape(pre) + r'[^>]*></path>)', lambda m: ch.tx(m.group(1), ax), out)
    out = re.sub(r'(<g fill="#fbf8f2"[^>]*>.*?</g>)', lambda m: ch.tx(m.group(1), ax), out, count=1, flags=re.S)
    # eyes + brows (one group in the approved file)
    i = out.index('<g id="eyes"'); j = out.index('</g>\n<ellipse cx="168"', i) + 4
    eyes = out[i:j]
    k = [0]
    def iris(m):
        k[0] += 1
        local = g / 1.15 * (1 if k[0] == 1 else -1)   # 2nd eye is mirrored
        return f'<g clip-path="url(#eyeL)"><g transform="translate({local:.2f} 0)">{m.group(1)}</g></g>'
    eyes = re.sub(r'<g clip-path="url\(#eyeL\)">((?:<circle[^>]*></circle>){3})</g>', iris, eyes)
    eyes = eyes.replace('<g fill="#ffffff">', f'<g fill="#ffffff" transform="translate({g:.2f} 0)">', 1)
    out = out[:i] + ch.tx(eyes, ex) + out[j:]
    out = out.replace('<ellipse cx="168" cy="229"', f'<ellipse cx="{168+cx:.2f}" cy="229"', 1)
    out = out.replace('<ellipse cx="232" cy="229"', f'<ellipse cx="{232+cx:.2f}" cy="229"', 1)
    out = out.replace('<circle cx="200" cy="223" r="3.4"', f'<circle cx="{200+nx:.2f}" cy="223" r="3.4"', 1)
    m = '<path d="M192 239 Q200 245.5 208 239" fill="none" stroke="#c9535a" stroke-width="3" stroke-linecap="round"></path>'
    assert m in out
    out = out.replace(m, ch.tx(m, mx), 1)
    return out

def cast(look, gaze):
    ch.VIEW.update(look=look, gaze=gaze)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_inner = re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)
    xy_defs = re.search(r'<defs>.*?</defs>', xy.split('<svg', 1)[1], re.S).group(0)
    out = {'xy': xy_look(xy_inner, look, gaze), 'bb': ch.baba()[0], 'mm': ch.mama()[0], 'gg': ch.gege()[0],
           'dd': ch.didi()[0], 'cl': ch.clerk()[0], 'dt': ch.delta()}
    ch.VIEW.update(look=0.0, gaze=0.0)
    return out, xy_defs

def uniq(markup, tag):
    """Give clip ids inside a repeated figure a unique suffix."""
    ids = set(re.findall(r'<clipPath id="([^"]+)"', markup))
    for i in ids:
        markup = markup.replace(f'id="{i}"', f'id="{i}_{tag}"').replace(f'url(#{i})', f'url(#{i}_{tag})')
    return markup

BG = '<rect width="1920" height="1080" fill="#161d36"/><rect width="1920" height="1080" filter="url(#paper)" opacity="0.25" style="mix-blend-mode:multiply"/>'
def T(x, y, s, txt, fill='#f4ece2', fam='EP Thai', anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" font-size="{s}" font-family="{fam}, sans-serif">{txt}</text>'

LOOKS = [(-1, -1, 'หันซ้ายนิด', 'หู ตา จมูก ปาก เลื่อนซ้าย'), (0, -1, 'กรอกตาซ้าย', 'ขยับแค่ตาดำ'),
         (0, 0, 'หน้าตรง', 'ฉบับที่ผ่านแล้ว'), (0, 1, 'กรอกตาขวา', 'ขยับแค่ตาดำ'), (1, 1, 'หันขวานิด', 'หู ตา จมูก ปาก เลื่อนขวา')]

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>.*?</defs>', src, re.S).group(0)
    sets = {(l, g): cast(l, g) for l, g, *_ in LOOKS}
    xy_defs = sets[(0, 0)][1]

    # ---- sheet A: Xiaoyue, 5 looks, bust close-ups
    SC, W, H, TOP = 1.55, 240, 356, 200         # bust window: local x 80..320, y 44..400
    body = ''
    for n, (l, g, t1, t2) in enumerate(LOOKS):
        x = 190 + n * 385                           # screen x of the face centre line (local x=200)
        fig = uniq(sets[(l, g)][0]['xy'], f'a{n}')
        body += (f'<defs><clipPath id="bustA{n}"><rect x="80" y="44" width="{W}" height="{H}" rx="18"/></clipPath></defs>'
                 f'<g transform="translate({x - 200*SC:.1f} {TOP - 44*SC:.1f}) scale({SC})"><rect x="80" y="44" width="{W}" height="{H}" rx="18" fill="#1d2540"/>'
                 f'<g clip-path="url(#bustA{n})">{fig}</g></g>')
        body += (f'<line x1="{x}" x2="{x}" y1="{TOP + (150-44)*SC:.0f}" y2="{TOP + (280-44)*SC:.0f}" stroke="#f6a9bf" stroke-width="1.4" stroke-dasharray="3 6" opacity="0.7"/>')
        body += T(x, TOP + H*SC + 56, 34, t1, fam='EP Thai Bold') + T(x, TOP + H*SC + 92, 22, t2, '#b9b3c9')
    title = (T(70, 86, 46, 'Look Poses · 小月 เสี่ยวเยว่', anchor='start', fam='EP Thai Bold') +
             T(70, 126, 24, 'Phase 02 แผ่นที่ 2 · มุมหน้าตรงอย่างเดียว ตัว ผม และรูปหน้าอยู่กับที่ · เส้นประชมพู = กึ่งกลางหน้าเดิม', '#b9b3c9', anchor='start'))
    sheetA = BG + title + body
    sheetA_full = defs + xy_defs + sheetA

    # ---- sheet B: whole cast, turn-left / front / turn-right
    order = [('bb', '爸爸 คุณพ่อ'), ('mm', '妈妈 คุณแม่'), ('gg', '哥哥 พี่ชาย'), ('xy', '小月 เสี่ยวเยว่'), ('dd', '弟弟 น้องชาย'), ('cl', '店员 พนักงานร้าน'), ('dt', '德尔塔 เดลต้า')]
    rows = [LOOKS[0], LOOKS[2], LOOKS[4]]
    SB, CW, Y0, RH = 0.96, 246, 180, 292
    bodyB = ''
    for r, (l, g, t1, _) in enumerate(rows):
        y = Y0 + r * RH
        bodyB += T(40, y + 146, 24, t1, '#f2c46d', anchor='start', fam='EP Thai Bold')
        for c, (cid, name) in enumerate(order):
            x = 290 + c * CW
            fig = uniq(sets[(l, g)][0][cid], f'b{r}{c}')
            bodyB += f'<rect x="{x - 118}" y="{y}" width="236" height="272" rx="16" fill="#1d2540"/>'
            if cid == 'dt':
                bodyB += f'<g transform="translate({x - 8} {y + 252}) scale(2.35)">{fig}</g>'
            else:
                cy0 = {'bb': 56, 'mm': 90, 'gg': 80, 'xy': 62, 'dd': 70, 'cl': 62}[cid]
                bodyB += (f'<defs><clipPath id="bustB{r}{c}"><rect x="{x-118}" y="{y}" width="236" height="272" rx="16"/></clipPath></defs>'
                          f'<g clip-path="url(#bustB{r}{c})"><g transform="translate({x - 200*SB:.1f} {y - cy0*SB:.1f}) scale({SB})">{fig}</g></g>')
            if r == 0:
                bodyB += T(x, Y0 - 14, 22, name, '#d8d2e6')
    titleB = (T(70, 86, 46, 'Look Poses · ตัวละครทั้งหมด', anchor='start', fam='EP Thai Bold') +
              T(70, 126, 24, 'Phase 02 แผ่นที่ 2 · หันซ้ายนิด / หน้าตรง / หันขวานิด · ใช้ค่าขยับชุดเดียวกันทุกตัว', '#b9b3c9', anchor='start'))
    sheetB_full = defs + xy_defs + BG + titleB + bodyB

    for name, inner in (('looks-xy', sheetA_full), ('looks-cast', sheetB_full)):
        (root/f'assets/characters/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{inner}</svg>')
    (root/'src/generated/looks.ts').write_text('// Generated by tools/look_sheet.py — do not edit by hand.\n'
                                               f'export const LOOKS_XY_SHEET = {json.dumps(sheetA_full)};\n'
                                               f'export const LOOKS_CAST_SHEET = {json.dumps(sheetB_full)};\n')
    # sanity: look 0 / gaze 0 must reproduce the approved Xiaoyue
    base = re.search(r'</defs>(.*)</svg>', (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text(), re.S).group(1)
    z = xy_look(base, 0, 0)
    z = re.sub(r'<g transform="translate\(-?0\.00 0\)">((?:<circle[^>]*></circle>){3})</g>', r'\1', z).replace(' transform="translate(0.00 0)"', '')
    z = re.sub(r'cx="(\d+)\.00"', r'cx="\1"', z)
    print('ok · approved front unchanged at look 0:', z == base)

if __name__ == '__main__':
    main()
