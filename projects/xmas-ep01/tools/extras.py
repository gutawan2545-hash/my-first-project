"""Background extras CH-EX (user choice: option B — full body, same style as the cast, plain face, never speak).

Built from the same body kit as the cast (characters.py). Everyone has black hair (series rule).
Faces are kept simple: small eyes without flick, plain brows, a short closed mouth, light blush.
Extras wear outdoor winter clothes (they are shoppers / park visitors).

ex_a: man ~40, grey beanie, olive parka, jeans
ex_b: woman ~30, bob hair, burgundy coat, ivory scarf
ex_c: young woman ~20, long ponytail, cream puffer, pink scarf
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import characters as ch  # noqa: E402
from characters import (P, OUT, VIEW, torso, sleeve, hand, leg, shoe, neck, head, assemble, fit, mirror, coat, COATS)

COATS.update({
    'ex_a': dict(col=('#5e6a45', '#4a5536', '#717e56'), trim='#3a3a30', scarf=('#3a3d48', '#c99a4a'), style='puffer'),
    'ex_b': dict(col=('#7a1e2b', '#5e1520', '#923040'), trim='#c99a4a', scarf=('#f4ece2', '#7a1e2b'), style='wool'),
    'ex_c': dict(col=('#efe6d6', '#d6cab6', '#fbf6ee'), trim='#c99a4a', scarf=('#e8a7b4', '#f4ece2'), style='puffer'),
})

PLAIN_BROWS = '<path d="M163 176 Q172 172.5 181 175 M219 175 Q228 172.5 237 176" fill="none" stroke="#2a2226" stroke-width="3.4" stroke-linecap="round"></path>'
PLAIN_MOUTH = '<path d="M194 240 Q200 243 206 240" fill="none" stroke="#a8554f" stroke-width="2.6" stroke-linecap="round"></path>'
HAIR = '#1d1c21'

def _person(pid, skin, sh, ground, top, hem, shw, chw, cuff, legc, shoec, front_hair, back_hair='', sil_hair=(), hw=56, jaw=3):
    t = torso(top, hem, shw, chw)
    sl = sleeve(top, cuff, shw, chw, 30)
    hd = hand(200 - chw - 6, cuff + 10, 1.0)
    l1 = leg(hem, ground - 15, 200 - chw + 8, 198); s1 = shoe(200 - chw / 2 + 4, ground, 20, 16)
    nk, nks = neck(sh, 12)
    body = (P(nk, sh) + nks + P(l1, legc) + mirror(P(l1, legc)) + P(s1, shoec) + mirror(P(s1, shoec)) +
            P(sl, '#3a3d48') + mirror(P(sl, '#3a3d48')) + P(hd, skin) + mirror(P(hd, skin)) + P(t, '#3a3d48'))
    CS, cart = coat(pid, top, hem + 40, shw, chw, cuff, 30, [hd], skin)
    body += cart
    hm, hs = head(pid, skin, sh, hw=hw, jaw=jaw, eye_kw=dict(scale=0.98, flick=False, lid=2.6), brows=PLAIN_BROWS, mouth=PLAIN_MOUTH, cheeks=0.45)
    sil = list(sil_hair) + [nk, t, sl, l1, s1, hd] + hs + CS
    sil_m = [sl, l1, s1, hd]
    g = assemble(pid, sil, back_hair, body, hm, front_hair).replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + mirror(''.join(f'<path d="{d}"></path>' for d in sil_m)), 1)
    return fit(g, ground, [hd], [s1]), ch.XY_GROUND

def ex_a():
    """Man ~40: grey beanie, olive puffer, jeans."""
    hair = P('M132 198 C122 150 152 112 200 112 C250 112 280 150 268 198 L262 186 C256 170 244 160 228 158 L172 158 C156 160 144 170 138 186 Z', HAIR)
    beanie = ('M132 170 C126 104 274 104 268 170 C240 158 160 158 132 170 Z')
    cuffb = 'M128 176 C126 156 274 156 272 176 C240 166 160 166 128 176 Z'
    front = hair + P(beanie, '#6b6f7a') + P(cuffb, '#565a64') + ''.join(f'<path d="M{x} 118 L{x} 160" stroke="#5a5e68" stroke-width="2.4"></path>' for x in range(160, 250, 14)).replace('118', '132') + '<circle cx="200" cy="104" r="10" fill="#6b6f7a"></circle>'
    return _person('ex_a', '#efcfb2', '#ddb492', 620, 272, 432, 52, 66, 418, '#4a6a9a', '#3a2a1e', front,
                   sil_hair=['M132 198 C122 150 152 112 200 112 C250 112 280 150 268 198 Z', beanie, cuffb, ch.circ(200, 104, 10)], hw=58, jaw=6)

def ex_b():
    """Woman ~30: black bob, burgundy coat, ivory scarf."""
    back = P('M200 110 C150 110 126 150 126 204 C126 236 130 262 140 280 L260 280 C270 262 274 236 274 204 C274 150 250 110 200 110 Z', HAIR)
    front = P('M128 210 C120 156 150 110 200 110 C250 110 280 156 272 210 L262 198 C258 170 246 154 226 150 L174 150 C154 154 142 170 138 198 Z', HAIR)
    return _person('ex_b', '#f6dcc6', '#e8c4a8', 560, 270, 404, 46, 60, 376, '#2c2f38', '#2e2420', front, back,
                   sil_hair=['M200 110 C150 110 126 150 126 204 C126 236 130 262 140 280 L260 280 C270 262 274 236 274 204 C274 150 250 110 200 110 Z'], hw=55, jaw=2)

def ex_c():
    """Young woman ~20: high ponytail, cream puffer, pink scarf."""
    tail = 'M232 114 C250 98 274 102 278 126 C282 154 274 184 264 204 C264 176 258 150 244 130 Z'
    front = (P('M130 206 C120 150 152 108 200 108 C250 108 282 150 270 206 L262 190 C256 166 244 150 224 146 C208 150 190 150 176 146 C156 150 144 166 138 190 Z', HAIR) +
             '<circle cx="236" cy="114" r="9" fill="#e8a7b4"></circle>')
    return _person('ex_c', '#f8e0cc', '#ecc9ae', 552, 270, 400, 44, 58, 372, '#3a3d48', '#f4f1ec', front, P(tail, HAIR),
                   sil_hair=['M130 206 C120 150 152 108 200 108 C250 108 282 150 270 206 Z', tail], hw=54, jaw=1)

EXTRAS = {'ex_a': ex_a, 'ex_b': ex_b, 'ex_c': ex_c}


def main():
    """Sheet: the three extras side by side (Phase 03 sheet 3 companion)."""
    import json, re
    from look_sheet import T, BG
    root = ch.root
    defs = re.search(r'<defs>.*?</defs>', (root/'assets/reference/scene01-approved-v5.svg').read_text(), re.S).group(0)
    S, GROUND = 1.32, 890
    INFO = [('ex_a', 'ผู้ชาย ~40', 'หมวกไหมพรมเทา · แจ็กเก็ตบุนวมเขียวมะกอก · ยีนส์', 560),
            ('ex_b', 'ผู้หญิง ~30', 'ผมบ๊อบ · โค้ตแดงเลือดหมู · ผ้าพันคอครีม', 960),
            ('ex_c', 'ผู้หญิง ~20', 'ผมหางม้า · แจ็กเก็ตบุนวมครีม · ผ้าพันคอชมพู', 1360)]
    body = ''
    for cid, who, desc, x in INFO:
        g, ground = EXTRAS[cid]()
        body += f'<ellipse cx="{x}" cy="{GROUND+4}" rx="{70*S:.0f}" ry="9" fill="#0b1020" opacity="0.45"/>'
        body += f'<g transform="translate({x - 200*S:.1f} {GROUND - ground*S:.1f}) scale({S:.3f})">{g}</g>'
        body += T(x, GROUND + 56, 30, who, '#f2c46d', fam='EP Thai Bold') + T(x, GROUND + 92, 20, desc, '#d8d2e6')
    sheet = (BG + T(70, 86, 46, 'ตัวประกอบ CH-EX (แบบ B)', anchor='start', fam='EP Thai Bold') +
             T(70, 126, 24, 'เต็มตัว ลายเส้นเดียวกับตัวหลัก · หน้าเรียบ ไม่พูด · ผมดำทุกคน · ชุดกันหนาวเพราะเป็นลูกค้า/คนเดินเที่ยว · ใช้ใน S01 และ S03', '#b9b3c9', anchor='start') +
             f'<line x1="70" x2="1860" y1="{GROUND}" y2="{GROUND}" stroke="#f4ece2" stroke-width="2"/>' + body)
    (root/'assets/characters/extras.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{defs}{sheet}</svg>')
    (root/'src/generated/extras.ts').write_text('// Generated by tools/extras.py — do not edit by hand.\n'
                                                f'export const EXTRAS_SHEET = {json.dumps(defs + sheet)};\n')
    print('ok extras', list(EXTRAS))

if __name__ == '__main__':
    main()
