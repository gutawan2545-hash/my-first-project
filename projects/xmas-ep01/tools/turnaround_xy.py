"""Phase 02 sheet 2 (pilot): Xiaoyue turnaround — front (approved, untouched) / 3-4 / side.

3/4 and side face the viewer's LEFT, so the Santa-hat tip trails behind her.
Same construction as the approved front: head unit 158, chin y=264, ground y=566, silhouette-only
outline #4a3128 (5.4) behind the fills, grain filter on the whole figure, same colours.

Run: python3 -I tools/turnaround_xy.py
Out: assets/characters/xiaoyue/xiaoyue-34.svg, xiaoyue-side.svg, assets/characters/turnaround-xy.svg,
     src/generated/turnaround.ts (TURNAROUND_XY_SHEET)
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from characters import P, OUT, circ, root, HEAD_TOP, CHIN  # noqa: E402

C = dict(hair='#1d1c21', strand='#302f36', skin='#fbe7d3', neck='#f2d5bd', neck_sh='#e6c0a4',
         knit='#7a1e2b', knit_dk='#651823', knit_line='#4e1019', ivory='#f4ece2', skirt='#efe4cf', pleat='#dccdb0',
         sock='#f8f6f2', sock_top='#e6e2da', boot='#4a2f22', boot_hi='#6b4532', hat='#b8232f', hat_dk='#8e1a26',
         fur='#f7f2ea', cheek='#f5a9aa', nose='#ec9a98', lip='#c9535a', brow='#3a2a24', lash='#221815')
EYE = 'M191 198 C187 186.5 170 184.5 163 194 C169 203.5 186 204.5 191 198 Z'

def S(d, color, w, extra=''):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{extra}></path>'

def eye_at(pid, cx, cy, sx=1.15, sy=1.15, flip=False):
    """Xiaoyue's approved eye, drawn at centre (cx,cy). flip mirrors it (viewer's-right eye)."""
    one = (P(EYE, '#fbf8f3') +
           f'<g clip-path="url(#ey_{pid})"><circle cx="177.5" cy="195.5" r="7.6" fill="#6b4128"></circle>'
           '<circle cx="177.5" cy="195.5" r="5.3" fill="#4a2b1b"></circle><circle cx="177.5" cy="195.8" r="3.4" fill="#1c130f"></circle></g>' +
           S('M189 186.5 C182 181 170 181 165 186', '#e2b79a', 1.2) +
           S('M164.5 196.8 C170.5 203.5 185 204.5 190 200', '#9a6a58', 1.1, ' opacity="0.75"') +
           S('M191.8 198.4 C187 186 170 184 162.4 193.6', C['lash'], 3.4) + S('M164 192.5 L156.5 189.5', C['lash'], 2.6))
    k = -1 if flip else 1
    hl = (f'<circle cx="{cx+3.6*sx/1.15:.1f}" cy="{cy-3.1:.1f}" r="{2.6*min(sx,sy)/1.15:.2f}" fill="#fff"></circle>'
          f'<circle cx="{cx-3.2*sx/1.15:.1f}" cy="{cy+4.4:.1f}" r="1.25" fill="#fff" opacity="0.85"></circle>')
    return (f'<defs><clipPath id="ey_{pid}"><path d="{EYE}"></path></clipPath></defs>'
            f'<g transform="translate({cx} {cy}) scale({sx*k} {sy}) translate(-177.5 -195)">{one}</g>{hl}')

def figure(pid, sil, layers):
    frame = '<rect x="90" y="40" width="260" height="10" fill="#000" opacity="0"></rect>'
    outline = f'<g fill="{OUT}" stroke="{OUT}" stroke-width="5.4" stroke-linejoin="round">' + ''.join(f'<path d="{d}"></path>' for d in sil) + '</g>'
    return f'<g id="xy-{pid}"><g filter="url(#grain)">{frame}{outline}{"".join(layers)}</g></g>'

def flakes(pts, color=None):
    color = color or C['ivory']
    return ''.join(S(f'M{x-3} {y} L{x+3} {y} M{x} {y-3} L{x} {y+3} M{x-2.2} {y-2.2} L{x+2.2} {y+2.2} M{x-2.2} {y+2.2} L{x+2.2} {y-2.2}', color, 1.3) for x, y in pts)

def diamond_band(x0, x1, clip_id, clip_d):
    dia = ''.join(P(f'M{x} 306 L{x+4} 300 L{x+8} 306 L{x+4} 312 Z', C['ivory']) for x in range(x0, x1, 10))
    lines = S(f'M{x0-4} 296 L{x1+4} 296 M{x0-4} 316 L{x1+4} 316', C['ivory'], 2)
    return f'<defs><clipPath id="{clip_id}"><path d="{clip_d}"></path></clipPath></defs><g clip-path="url(#{clip_id})">{dia}{lines}</g>'

def pearls(pts):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#ffffff" opacity="0.75"></circle>' for x, y in pts)

def bezier_pts(p0, p1, p2, p3, n):
    out = []
    for i in range(n):
        t = (i + 0.5) / n
        x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t**2*p2[0] + t**3*p3[0]
        y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t**2*p2[1] + t**3*p3[1]
        out.append((round(x, 1), round(y, 1)))
    return out

# ============================================================== 3/4 view (facing viewer's left)
def three_quarter():
    back_hair = ('M192 107 C148 107 128 146 127 204 C126 260 126 318 128 346 C129 366 138 378 151 376 C157 375 161 370 163 364 '
                 'L246 364 C248 374 254 382 265 381 C279 380 287 366 288 346 C290 318 290 260 289 204 C287 146 252 107 192 107 Z')
    strands = S('M134 200 Q122 292 140 380 M150 214 Q138 300 150 378 M276 196 Q286 290 264 380 M262 214 Q270 300 254 378', C['strand'], 4, ' opacity="0.9"')
    # legs: far (viewer's left) slightly higher, near leg in front
    far_leg = 'M171 460 C170 480 170 503 171 536 L190 536 C191 503 191 480 190 460 Z'
    near_leg = 'M207 462 C206 482 206 505 207 542 L229 542 C230 505 230 482 229 462 Z'
    far_socks = P('M170.6 468 L190.4 468 L190.4 524 L170.6 524 Z', C['sock']) + P('M170.6 468 L190.4 468 L190.4 476 L170.6 476 Z', C['sock_top'])
    near_socks = P('M206.5 470 L229.5 470 L229.5 528 L206.5 528 Z', C['sock']) + P('M206.5 470 L229.5 470 L229.5 478 L206.5 478 Z', C['sock_top'])
    boot = 'M169 520 L196 520 L196.5 546 C202 549 204 556 201 560 C197 566 186 566 177 566 C165 566 155 562 155 553 C155 545 163 542 169 541 Z'
    far_boot = f'<g transform="translate(0 -5)">{P(boot, C["boot"])}{P("M172 526 L178 526 L178 544 L172 544 Z", C["boot_hi"])}</g>'
    near_boot_d = 'M205 520 L232 520 L232.5 546 C238 549 240 556 237 560 C233 566 222 566 213 566 C201 566 191 562 191 553 C191 545 199 542 205 541 Z'
    near_boot = P(near_boot_d, C['boot']) + P('M208 526 L214 526 L214 544 L208 544 Z', C['boot_hi'])
    # arms
    far_sleeve = 'M162 282 C144 286 132 300 128 330 C126 346 127 358 129 368 L152 368 C152 350 151 330 152 302 C154 294 157 288 162 286 Z'
    far_hand = 'M131 330 C130 344 130 355 129 365 C122 371 123 392 139 396 C154 398 159 386 153 370 C151 360 150 346 150 334 Z'
    torso = 'M156 280 C146 284 143 296 143 314 C143 340 145 368 146 398 L256 398 C258 368 260 340 260 314 C260 296 256 284 246 280 C230 271 172 271 156 280 Z'
    near_sleeve = 'M236 281 C258 285 272 300 276 330 C278 346 277 358 275 368 L246 368 C246 350 247 330 246 302 C244 294 240 288 236 285 Z'
    near_hand = 'M271 330 C272 344 272 355 273 365 C281 371 280 393 262 397 C245 399 239 386 246 370 C248 360 249 346 249 334 Z'
    skirt = 'M148 390 C172 393 226 393 252 390 C262 414 270 440 274 462 C250 471 152 471 126 462 C132 440 140 414 148 390 Z'
    neck = 'M180 246 C180 256 180 264 179.5 273 C186 275.5 196 275.5 202.5 273 C202 264 202 256 202 246 Z'
    collar = 'M162 268 C174 276 204 276 218 268 L222 276 C204 286 174 286 158 276 Z'
    face = ('M198 118 C234 118 254 146 254 190 C254 228 238 252 210 261 C202 264 194 265 188 264 C178 262 166 254 158 242 '
            'C152 232 149 220 148 208 C146 196 146 190 147 182 C150 144 168 118 198 118 Z')
    face_line = 'M148 196 C149 220 156 238 166 250 C174 258 182 263 188 264 C194 265 202 264 210 261 C238 252 254 228 254 192'
    ear = 'M247 198 C263 192 274 203 272 215 C270 228 260 234 247 230 Z'
    front_hair = ('M127 206 C121 156 144 108 188 106 C242 104 284 148 280 206 L272 198 C270 178 260 160 240 154 '
                  'C218 149 196 150 182 137 C174 142 162 146 152 152 C140 162 134 180 132 199 Z')
    front_strands = S('M186 110 Q222 102 276 166 M186 122 Q234 118 274 206 M190 136 Q232 138 266 214 M178 112 Q146 110 116 178', C['strand'], 3.2, ' opacity="0.9"')
    hat = 'M132 132 C144 84 190 58 242 58 C280 60 308 76 318 100 C300 92 284 92 270 104 C268 114 266 120 264 126 C244 116 222 112 198 112 C174 112 150 118 132 132 Z'
    hat_fold = 'M242 58 C280 60 308 76 318 100 C302 94 288 94 274 102 C278 86 264 68 242 58 Z'
    brim = ('M120 160 C130 128 162 112 198 112 C234 112 266 128 280 160 C272 162 266 160 262 156 C250 138 226 128 198 128 '
            'C170 128 148 138 136 156 C132 160 126 162 120 160 Z')
    pom = circ(320, 104, 14)
    sil = [back_hair, far_sleeve, far_hand, far_leg, near_leg, boot, near_boot_d, torso, near_sleeve, near_hand, skirt, neck, face, ear, front_hair, hat, brim, pom]
    clip_t = torso
    feats = (
        S('M156 177 Q163 172.5 170 176', C['brow'], 2.8) + S('M205.5 176 Q214 172 222.5 177', C['brow'], 2.8) +
        eye_at('q1', 162, 203, 0.84, 1.15) + eye_at('q2', 214, 203, 1.15, 1.15, flip=True) +
        f'<ellipse cx="160" cy="229" rx="6.6" ry="6.2" fill="{C["cheek"]}" opacity="0.85"></ellipse>'
        f'<ellipse cx="222" cy="229" rx="9" ry="6.4" fill="{C["cheek"]}" opacity="0.85"></ellipse>' +
        f'<circle cx="183" cy="223" r="3.4" fill="{C["nose"]}"></circle>' +
        S('M175 239 Q183.5 245.5 192 239', C['lip'], 3))
    layers = [
        P(back_hair, C['hair']), f'<g clip-path="url(#qBack)">{strands}</g>',
        P(far_leg, C['skin']), far_socks, far_boot,
        P(far_sleeve, C['knit']), P('M128 358 L152 358 L152 372 L128 372 Z', C['knit_dk']), P(far_hand, C['skin']),
        P(near_leg, C['skin']), near_socks, near_boot,
        P(torso, C['knit']), diamond_band(144, 262, 'qTorso', clip_t),
        flakes([(166, 340), (200, 352), (236, 338), (178, 376), (222, 372)]),
        P(collar, C['knit_dk']),
        P(skirt, C['skirt']), P('M180 394 L170 470 L180 470 L186 394 Z M222 394 L232 470 L224 470 L216 394 Z', C['pleat']),
        P(near_sleeve, C['knit']), P('M246 358 L276 358 L276 372 L246 372 Z', C['knit_dk']),
        P(near_hand, C['skin']),
        P(neck, C['neck']), P('M180 257 L202 257 L202 267 C196 270.5 186 270.5 180 267 Z', C['neck_sh']),
        P(ear, C['skin']), S(ear[:-2], OUT, 1.8), S('M261 209 C266 213 266 221 261 224', '#e0b898', 1.6),
        P(face, C['skin']), S(face_line, OUT, 1.8),
        P(front_hair, C['hair']), f'<g clip-path="url(#qFront)">{front_strands}</g>',
        f'<g clip-path="url(#qLow)">{P(face, C["skin"])}{S(face_line, OUT, 1.8)}</g>',
        '<circle cx="264.5" cy="229" r="3.4" fill="#fbf8f2" stroke="#d9c89c" stroke-width="1.2"></circle>',
        P(hat, C['hat']), P(hat_fold, C['hat_dk']), P(brim, C['fur']),
        pearls(bezier_pts((120, 160), (130, 128), (162, 112), (198, 112), 5) + bezier_pts((198, 112), (234, 112), (266, 128), (280, 160), 5)),
        P(pom, C['fur']),
        feats,
    ]
    defs = (f'<defs><clipPath id="qBack"><path d="{back_hair}"></path></clipPath><clipPath id="qFront"><path d="{front_hair}"></path></clipPath>'
            '<clipPath id="qLow"><rect x="100" y="198" width="200" height="90"></rect></clipPath></defs>')
    return defs + figure('34', sil, layers)

# ============================================================== side view (facing viewer's left)
def side():
    face = ('M202 118 C180 118 162 132 158 158 C156 170 156 182 157 194 C156 202 153 209 150 214 C148 218 150 222 155 223 '
            'C156 229 157 234 158 239 C158 248 161 256 168 262 C178 268 200 266 214 258 C226 250 232 236 236 220 '
            'C240 196 236 160 226 140 C220 126 212 118 202 118 Z')
    back_hair = ('M200 104 C244 102 272 138 274 196 C277 260 276 320 272 356 C270 376 256 386 242 383 C228 380 222 368 222 354 '
                 'C222 320 224 292 226 270 C230 240 236 212 230 184 C222 152 204 132 176 126 Z')
    hair_cap = 'M151 172 C140 132 164 102 204 102 C244 102 270 130 270 168 L238 170 C226 150 206 140 186 142 C175 150 166 160 160 170 C157 173 154 174 151 172 Z'
    ear = 'M214 200 C226 192 240 202 238 216 C236 230 224 236 214 230 C211 220 211 210 214 200 Z'
    torso = 'M184 276 C170 284 166 300 167 320 C168 346 170 372 171 398 L229 398 C230 372 232 346 232 320 C232 300 228 284 216 276 C206 272 194 272 184 276 Z'
    sleeve = 'M188 282 C178 290 175 310 177 334 C178 346 180 358 181 368 L213 368 C214 356 216 340 216 326 C218 304 214 288 206 282 Z'
    hand = 'M185 368 C180 382 184 398 198 399 C212 400 215 386 211 368 Z'
    skirt = 'M170 390 C190 393 212 393 230 390 C242 414 250 440 256 462 C228 471 176 471 150 462 C156 440 162 414 170 390 Z'
    neck = 'M190 246 C190 256 190 264 189 273 C196 276 206 276 212 273 C211 264 211 256 212 246 Z'
    collar = 'M182 272 C192 280 210 280 220 272 L222 280 C208 288 192 288 178 280 Z'
    far_leg = 'M196 462 C195 482 195 505 196 538 L214 538 C215 505 215 482 214 462 Z'
    near_leg = 'M184 462 C183 482 183 505 184 542 L205 542 C206 505 206 482 205 462 Z'
    boot = 'M182 520 L208 520 L208.5 546 C210 554 210 562 205 566 L172 566 C161 566 156 561 157 555 C159 547 170 544 182 541 Z'
    hat = 'M150 126 C160 82 200 62 240 64 C278 66 300 88 306 116 C292 106 276 104 266 112 C264 120 262 126 262 134 C240 118 206 114 176 116 C166 118 156 120 150 126 Z'
    hat_fold = 'M240 64 C278 66 300 88 306 116 C292 108 280 106 268 110 C270 92 258 74 240 64 Z'
    brim = ('M140 156 C148 122 178 106 206 106 C238 106 262 124 270 156 C264 160 258 158 254 154 C246 134 228 122 206 122 '
            'C184 122 164 134 156 152 C152 158 146 160 140 156 Z')
    pom = circ(306, 118, 13)
    sil = [back_hair, far_leg, near_leg, boot, torso, skirt, sleeve, hand, neck, face, ear, hair_cap, hat, brim, pom]
    eye_white = 'M159 196 C164 187 176 186 182 193 C179 201 168 203 159 196 Z'
    feats = (
        f'<defs><clipPath id="sEye"><path d="{eye_white}"></path></clipPath></defs>' +
        P(eye_white, '#fbf8f3') +
        '<g clip-path="url(#sEye)"><circle cx="166" cy="195.5" r="7" fill="#6b4128"></circle><circle cx="165.4" cy="195.5" r="4.8" fill="#4a2b1b"></circle>'
        '<circle cx="165" cy="195.8" r="3" fill="#1c130f"></circle></g>' +
        S('M183.4 194.4 C178 185.6 166 185 158.4 194.6', C['lash'], 3.4) + S('M182 191 L189 187.2', C['lash'], 2.6) +
        S('M160.5 198 C166 202.5 175 202 180.5 197.5', '#9a6a58', 1.1, ' opacity="0.75"') +
        '<circle cx="168.4" cy="192.4" r="2.3" fill="#fff"></circle><circle cx="163.2" cy="199.4" r="1.1" fill="#fff" opacity="0.85"></circle>' +
        S('M162 176.5 Q171 171.5 180 175', C['brow'], 2.8) +
        f'<ellipse cx="188" cy="228" rx="9" ry="6.4" fill="{C["cheek"]}" opacity="0.85"></ellipse>' +
        f'<circle cx="153.4" cy="217.6" r="2.6" fill="{C["nose"]}" opacity="0.9"></circle>' +
        S('M157.5 239 Q161.5 242.5 167 240', C['lip'], 3))
    layers = [
        P(back_hair, C['hair']),
        P(far_leg, '#efd6c2'), P('M195.6 470 L214.4 470 L214.4 526 L195.6 526 Z', '#ece8e0'),
        f'<g transform="translate(10 -3)">{P(boot, "#3e271c")}</g>',
        P(near_leg, C['skin']), P('M183.6 470 L205.4 470 L205.4 528 L183.6 528 Z', C['sock']), P('M183.6 470 L205.4 470 L205.4 478 L183.6 478 Z', C['sock_top']),
        P(boot, C['boot']), P('M196 526 L202 526 L202 544 L196 544 Z', C['boot_hi']),
        P(torso, C['knit']), diamond_band(166, 232, 'sTorso', torso),
        flakes([(176, 340), (222, 350), (180, 380), (224, 380)]),
        P(collar, C['knit_dk']),
        P(skirt, C['skirt']), P('M196 394 L186 470 L196 470 L202 394 Z M224 394 L238 468 L230 469 L218 394 Z', C['pleat']),
        P(sleeve, C['knit']), P('M180 358 L214 358 L213 372 L181 372 Z', C['knit_dk']),
        flakes([(196, 322), (200, 344)]),
        P(hand, C['skin']),
        P(neck, C['neck']), P('M190 257 L212 257 L212 267 C206 270.5 196 270.5 190 267 Z', C['neck_sh']),
        # long hair falling over the back of the shoulder
        P('M226 262 C228 300 226 336 224 360 C226 376 236 384 248 383 C262 382 272 372 273 352 C276 320 276 290 274 262 Z', C['hair']),
        S('M236 268 Q238 320 232 372 M252 266 Q258 322 250 378 M266 270 Q270 320 262 376', C['strand'], 3.6, ' opacity="0.9"'),
        P(face, C['skin']),
        P(ear, C['skin']), S('M214 200 C226 192 240 202 238 216 C236 230 224 236 214 230', OUT, 1.8), S('M220 208 C226 212 226 220 220 224', '#e0b898', 1.6),
        '<circle cx="222" cy="233" r="3.4" fill="#fbf8f2" stroke="#d9c89c" stroke-width="1.2"></circle>',
        P(hair_cap, C['hair']), S('M170 120 Q210 106 252 130 M160 140 Q190 122 228 132', C['strand'], 3, ' opacity="0.9"'),
        P(hat, C['hat']), P(hat_fold, C['hat_dk']), P(brim, C['fur']),
        pearls(bezier_pts((140, 156), (148, 122), (178, 106), (206, 106), 5) + bezier_pts((206, 106), (238, 106), (262, 124), (270, 156), 4)),
        P(pom, C['fur']),
        feats,
    ]
    return figure('side', sil, layers)

# ============================================================== sheet
def main():
    src = (root/'assets/reference/scene01-approved-v5.svg').read_text()
    defs = re.search(r'<defs>.*?</defs>', src, re.S).group(0)
    xy = (root/'assets/characters/xiaoyue/xiaoyue-front.svg').read_text()
    front = re.search(r'</defs>(.*)</svg>', xy, re.S).group(1)
    xy_defs = re.search(r'<defs>.*?</defs>', xy.split('<svg', 1)[1], re.S)
    q, s = three_quarter(), side()
    d = root/'assets/characters/xiaoyue'
    for name, g in (('34', q), ('side', s)):
        (d/f'xiaoyue-{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="100 40 240 540" width="480" height="1080">{defs}{g}</svg>')

    SC, GROUND = 1.55, 930
    unit = (CHIN - HEAD_TOP) * SC
    views = [(400, front, 'หน้าตรง', 'ฉบับที่ผ่านแล้ว ไม่แก้'), (960, q, 'มุม 3/4', 'หันซ้าย ตาฝั่งไกลแคบลง หูฝั่งไกลซ่อน'),
             (1520, s, 'ด้านข้าง 90°', 'หันซ้ายเต็มข้าง ตาเดียว หูอยู่กลางหัว')]
    guides = ''.join(f'<line x1="120" x2="1800" y1="{GROUND - k*unit:.1f}" y2="{GROUND - k*unit:.1f}" stroke="#c99a4a" stroke-width="1.2" stroke-dasharray="6 10" opacity="0.45"/>'
                     f'<text x="1830" y="{GROUND - k*unit + 7:.1f}" fill="#f2c46d" font-size="22" font-family="EP Pinyin, sans-serif">{k}</text>' for k in (1, 2, 3))
    marks = [('ตา', 203), ('คาง', 264), ('ไหล่', 282), ('เอว', 398), ('ชายกระโปรง', 466)]
    guides += ''.join(f'<line x1="120" x2="1800" y1="{GROUND - (566-y)*SC:.1f}" y2="{GROUND - (566-y)*SC:.1f}" stroke="#7d8fc4" stroke-width="1" stroke-dasharray="2 8" opacity="0.5"/>'
                      f'<text x="112" y="{GROUND - (566-y)*SC + 6:.1f}" text-anchor="end" fill="#9aa3c0" font-size="18" font-family="EP Thai, sans-serif">{n}</text>' for n, y in marks)
    body = ''
    for x, g, t1, t2 in views:
        body += f'<ellipse cx="{x}" cy="{GROUND+4}" rx="{70*SC:.0f}" ry="10" fill="#0b1020" opacity="0.45"/>'
        body += f'<g transform="translate({x - 200*SC:.1f} {GROUND - 566*SC:.1f}) scale({SC})">{g}</g>'
        body += (f'<text x="{x}" y="{GROUND+62}" text-anchor="middle" fill="#f4ece2" font-size="34" font-family="EP Thai Bold, sans-serif">{t1}</text>'
                 f'<text x="{x}" y="{GROUND+98}" text-anchor="middle" fill="#b9b3c9" font-size="22" font-family="EP Thai, sans-serif">{t2}</text>')
    ground = f'<line x1="120" x2="1800" y1="{GROUND}" y2="{GROUND}" stroke="#f4ece2" stroke-width="2" opacity="0.7"/>'
    title = ('<text x="70" y="86" fill="#f4ece2" font-size="46" font-family="EP Thai Bold, sans-serif">Turnaround · 小月 เสี่ยวเยว่</text>'
             '<text x="70" y="126" fill="#b9b3c9" font-size="24" font-family="EP Thai, sans-serif">Phase 02 แผ่นที่ 2 (ตัวนำร่อง) · ทุกมุมใช้เส้นระดับเดียวกัน · ผ่านแล้วจะใช้วิธีเดียวกันกับทุกตัว</text>')
    bg = '<rect width="1920" height="1080" fill="#161d36"/><rect width="1920" height="1080" filter="url(#paper)" opacity="0.25" style="mix-blend-mode:multiply"/>'
    extra_defs = xy_defs.group(0) if xy_defs else ''
    sheet = bg + title + guides + ground + body
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{defs}{extra_defs}{sheet}</svg>'
    (root/'assets/characters/turnaround-xy.svg').write_text(svg)
    (root/'src/generated/turnaround.ts').write_text('// Generated by tools/turnaround_xy.py — do not edit by hand.\n'
                                                    f'export const TURNAROUND_XY_SHEET = {json.dumps(defs + extra_defs + sheet)};\n')
    print('ok')

if __name__ == '__main__':
    main()
