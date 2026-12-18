"""Phase 02 sheet 3: expressions, front view only.

Same kit for everyone: eyes (open / wide / closed / heavy lid), brows, mouth, blush. Hair, face shape,
ears and body never change. Expression table: characters.EXPRS. Xiaoyue's approved art is changed only in
its eyes+brows group, mouth and cheek opacity; 'base' returns her approved file untouched.

Run: python3 -I tools/expression_sheet.py
Out: assets/characters/expr-xy.svg, expr-family.svg, expr-others.svg, src/generated/expressions.ts
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
from look_sheet import uniq, T, BG  # noqa: E402

root = ch.root
XY_BROWS = '<path d="M163.5 177 Q172 172 180.5 176 M219.5 176 Q228 172 236.5 177" fill="none" stroke="#3a2a24" stroke-width="2.8" stroke-linecap="round"></path>'
XY_MOUTH = '<path d="M192 239 Q200 245.5 208 239" fill="none" stroke="#c9535a" stroke-width="3" stroke-linecap="round"></path>'
ORDER = ['base', 'happy', 'surprise', 'confused', 'sad', 'shy', 'smug']

def xy_expr(svg, name):
    if name == 'base':
        return svg
    brows, mouth, kw, cheeks, extra = ch.apply_expr(name, XY_BROWS, XY_MOUTH, dict(scale=1.15, flick=True, lid=3.4, dy=8), 0.85)
    eyes = ch.eyes(f'xy{name}', **kw).replace('SKIN', '#fbe7d3')
    ch.VIEW['gaze'] = 0.0
    i = svg.index('<g id="eyes"'); j = svg.index('</g>\n<ellipse cx="168"', i) + 4
    out = svg[:i] + f'<g id="eyes" data-layer="Eyes">{eyes}{brows}</g>' + svg[j:]
    for cx in ('168', '232'):
        out = out.replace(f'<ellipse cx="{cx}" cy="229" rx="9" ry="6.4" fill="#f5a9aa" opacity="0.85">',
                          f'<ellipse cx="{cx}" cy="229" rx="9" ry="6.4" fill="#f5a9aa" opacity="{cheeks:.2f}">', 1)
    assert XY_MOUTH in out
    return out.replace(XY_MOUTH, mouth + extra, 1)

def faces(name):
    ch.VIEW.update(expr=name, look=0.0, gaze=0.0)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    inner = re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)
    out = {'xy': xy_expr(inner, name), 'bb': ch.baba()[0], 'mm': ch.mama()[0], 'gg': ch.gege()[0],
           'dd': ch.didi()[0], 'cl': ch.clerk()[0], 'dt': ch.delta()}
    ch.VIEW.update(expr='base', look=0.0, gaze=0.0)
    return out

CY0 = {'bb': 92, 'mm': 100, 'gg': 92, 'xy': 92, 'dd': 92, 'cl': 92}

def grid(sets, rows, title, sub):
    """rows of characters x 7 expression columns, bust crops."""
    SB, CW, Y0, RH = 1.0, 246, 196, 292
    body = ''
    for c, name in enumerate(ORDER):
        body += T(290 + c * CW, Y0 - 16, 26, ch.EXPRS[name][0], '#f2c46d', fam='EP Thai Bold')
    for r, (cid, label) in enumerate(rows):
        y = Y0 + r * RH
        body += T(40, y + 140, 24, label.split(' ')[0], '#f4ece2', anchor='start', fam='EP Hanzi') + T(40, y + 172, 20, label.split(' ', 1)[1], '#b9b3c9', anchor='start')
        for c, name in enumerate(ORDER):
            x = 290 + c * CW
            fig = uniq(sets[name][cid], f'g{cid}{c}')
            body += f'<rect x="{x - 118}" y="{y}" width="236" height="272" rx="16" fill="#1d2540"/>'
            if cid == 'dt':
                body += (f'<defs><clipPath id="bx{cid}{c}"><rect x="{x-118}" y="{y}" width="236" height="272" rx="16"/></clipPath></defs>'
                         f'<g clip-path="url(#bx{cid}{c})"><g transform="translate({x - 4} {y + 318}) scale(3.4)">{fig}</g></g>')
            else:
                body += (f'<defs><clipPath id="bx{cid}{c}"><rect x="{x-118}" y="{y}" width="236" height="272" rx="16"/></clipPath></defs>'
                         f'<g clip-path="url(#bx{cid}{c})"><g transform="translate({x - 200*1.25:.1f} {y - CY0[cid]*1.25:.1f}) scale(1.25)">{fig}</g></g>')
    head = T(70, 86, 46, title, anchor='start', fam='EP Thai Bold') + T(70, 126, 24, sub, '#b9b3c9', anchor='start')
    return BG + head + body

def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>.*?</defs>', src, re.S).group(0)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    xy_defs = re.search(r'<defs>.*?</defs>', xy.split('<svg', 1)[1], re.S).group(0)
    sets = {n: faces(n) for n in ORDER}

    # sheet A: Xiaoyue, 2 rows (4 + 3), big busts
    SC, W, H = 1.25, 240, 300
    body = ''
    for n, name in enumerate(ORDER):
        row, col = divmod(n, 4)
        x = 260 + col * 466 + (233 if row else 0)
        top = 168 + row * 452
        fig = uniq(sets[name]['xy'], f'a{n}')
        body += (f'<defs><clipPath id="ea{n}"><rect x="80" y="60" width="{W}" height="{H}" rx="18"/></clipPath></defs>'
                 f'<g transform="translate({x - 200*SC:.1f} {top - 60*SC:.1f}) scale({SC})"><rect x="80" y="60" width="{W}" height="{H}" rx="18" fill="#1d2540"/>'
                 f'<g clip-path="url(#ea{n})">{fig}</g></g>')
        body += T(x, top + H*SC + 44, 30, ch.EXPRS[name][0], fam='EP Thai Bold')
    sheetA = (BG + T(70, 86, 46, 'Expressions · 小月 เสี่ยวเยว่', anchor='start', fam='EP Thai Bold') +
              T(70, 126, 24, 'Phase 02 แผ่นที่ 3 · หน้าตรงอย่างเดียว · เปลี่ยนแค่ตา คิ้ว ปาก และแก้ม · ช่องแรกคือฉบับที่ผ่านแล้ว', '#b9b3c9', anchor='start') + body)

    sheetB = grid(sets, [('bb', '爸爸 คุณพ่อ'), ('mm', '妈妈 คุณแม่'), ('gg', '哥哥 พี่ชาย')],
                  'Expressions · ครอบครัว (1)', 'Phase 02 แผ่นที่ 3 · ใช้ชุดสีหน้าเดียวกับเสี่ยวเยว่ · ตา คิ้ว ปาก ปรับตามหน้าของแต่ละคน')
    sheetC = grid(sets, [('dd', '弟弟 น้องชาย'), ('cl', '店员 พนักงานร้าน'), ('dt', '德尔塔 แมวเดลต้า')],
                  'Expressions · ครอบครัว (2)', 'Phase 02 แผ่นที่ 3 · แมวไม่พูด แสดงอารมณ์ด้วยตาและปากเท่านั้น')
    out = {}
    for name, sheet in (('expr-xy', sheetA), ('expr-family', sheetB), ('expr-others', sheetC)):
        full = defs + xy_defs + sheet
        out[name] = full
        (root/f'assets/characters/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{full}</svg>')
    (root/'src/generated/expressions.ts').write_text('// Generated by tools/expression_sheet.py — do not edit by hand.\n'
        f'export const EXPR_XY_SHEET = {json.dumps(out["expr-xy"])};\n'
        f'export const EXPR_FAMILY_SHEET = {json.dumps(out["expr-family"])};\n'
        f'export const EXPR_OTHERS_SHEET = {json.dumps(out["expr-others"])};\n')
    base = re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)
    print('ok · Xiaoyue base untouched:', xy_expr(base, 'base') == base)

if __name__ == '__main__':
    main()
