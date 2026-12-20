"""Phase 06: animated motion-graphic overlays drawn by Remotion on top of the rig plates.

- S04-SH03 number tiles 一–五: each tile lights up and blinks when its Chinese number is spoken,
  the Thai word under it bounces when the Thai word is spoken (times from the marks in data/vo_temp.json).
- S08-SH10..15 quiz cards: every choice shows pinyin + Thai meaning (HSK 1–2 viewers), the highlight steps
  A/B/C on the click sounds and the timer bar runs with the 5-second tick (tools/sound.py), then the answer card.

The cards cover the static versions baked into the plates (same position, slightly larger).
Run: python3 -I tools/mg_overlay.py   ->  src/generated/mg.ts
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402

root = E.root
S = json.loads((root/'data/script.json').read_text())
AN = {a['shot']: a for a in json.loads((root/'data/animatic.json').read_text())}
VO = {m['id']: m for m in json.loads((root/'data/vo_temp.json').read_text())}

# ---- numbers ----
NUMS = [('一', 'yī', 'หนึ่ง'), ('二', 'èr', 'สอง'), ('三', 'sān', 'สาม'), ('四', 'sì', 'สี่'), ('五', 'wǔ', 'ห้า')]
TS, TH = 220, 228   # tile size; a little taller than the plate's 220 tile so it covers it

def tile(i, hi):
    hz, py, _ = NUMS[i]
    x, y = 250 + i * 300, 120
    inner = (E.T(x + TS/2, y + 112, 98, hz, E.BURG if hi else E.PURP, 'EP Hanzi')
             + E.T(x + TS/2, y + 156, 32, py, E.PINKT, 'EP Pinyin')
             + E.T(x + 36, y + 44, 30, str(i + 1), '#7b6a9a', 'EP Pinyin'))
    return E.card(x, y, TS, TH, inner, '#f2c46d' if hi else E.CREAM, rx=34)

def numbers():
    a = AN['S04-SH03']; m = VO['S04-NUMBERS']['marks']
    zh = [round(a['vo_at'] + k['at'], 3) for k in m if k['lang'] == 'zh']
    th = [round(a['vo_at'] + k['at'], 3) for k in m if k['lang'] == 'th']
    return dict(tiles=[dict(x=250 + i * 300, y=120, w=TS, h=TH, normal=tile(i, False), hi=tile(i, True), thai=NUMS[i][2])
                       for i in range(5)], zh=zh, th=th)

# ---- quiz ----
CHOICE = {v['hanzi']: (v['pinyin'], v['thai']) for v in S['vocab']}
CHOICE.update({'一百泰铢': ('yìbǎi tàizhū', 'หนึ่งร้อยบาท'), '五百泰铢': ('wǔbǎi tàizhū', 'ห้าร้อยบาท'),
               '一千泰铢': ('yìqiān tàizhū', 'หนึ่งพันบาท')})
QX, QY, QW, QH = 980, 96, 880, 624
ROW0, ROWH, ROWS = 272, 80, 96

def quiz_head(no, q):
    x, y, w = QX, QY, QW
    return (f'<rect x="{x+36}" y="{y+30}" width="190" height="52" rx="26" fill="{E.PURP}"></rect>' + E.T(x + 131, y + 67, 30, f'Quiz {no:02d}', '#ffffff', 'EP Pinyin')
            + E.T(x + w/2, y + 150, 50, q['hanzi'], E.PURP, 'EP Hanzi') + E.T(x + w/2, y + 198, 28, q['pinyin'], E.PINKT, 'EP Pinyin')
            + E.T(x + w/2, y + 238, 26, q['thai'], E.INK, 'EP Thai'))

def quiz_row(i, k, hz, state):
    """state: normal | hi (scanning highlight) | right | dim"""
    x, w = QX, QW
    yy = QY + ROW0 + i * ROWS
    py, th = CHOICE[hz]
    fill = {'normal': '#efe2f2', 'hi': '#f2c46d', 'right': '#2d6a52', 'dim': '#ece4da'}[state]
    ink = {'normal': E.INK, 'hi': E.BURG, 'right': '#ffffff', 'dim': '#a89cb0'}[state]
    sub = {'normal': E.PINKT, 'hi': '#8e2a3a', 'right': '#d9f0e4', 'dim': '#bdb2c4'}[state]
    disc = {'normal': E.PURP, 'hi': E.BURG, 'right': '#ffffff', 'dim': '#c9bfd2'}[state]
    tx = x + 150 + 40 * len(hz) + 26
    out = f'<rect x="{x+60}" y="{yy}" width="{w-120}" height="{ROWH}" rx="{ROWH/2}" fill="{fill}"></rect>'
    out += f'<circle cx="{x+104}" cy="{yy+ROWH/2}" r="25" fill="{disc}"></circle>' + E.T(x + 104, yy + ROWH/2 + 10, 28, k, '#2d6a52' if state == 'right' else '#ffffff', 'EP Thai Bold')
    out += E.T(x + 150, yy + 54, 40, hz, ink, 'EP Hanzi', 'start')
    out += E.T(tx, yy + 34, 28, py, sub, 'EP Pinyin', 'start') + E.T(tx, yy + 66, 26, th, ink, 'EP Thai', 'start')
    if state == 'right':
        out += E.T(x + w - 100, yy + 52, 30, 'ถูกต้อง', '#ffffff', 'EP Thai Bold', 'end')
    return out

def quiz():
    out = {}
    for n, q in enumerate(S['quiz'], 1):
        ask, rev = f'S08-SH{8 + 2 * n:02d}', f'S08-SH{9 + 2 * n:02d}'
        keys = list(q['choices'])
        a = AN[ask]; ve = a['vo_at'] + a['vo_sec']
        out[ask] = dict(card=E.card(QX, QY, QW, QH, quiz_head(n, q['question'])),
                        rows=[dict(normal=quiz_row(i, k, q['choices'][k], 'normal'), hi=quiz_row(i, k, q['choices'][k], 'hi')) for i, k in enumerate(keys)],
                        steps=[round(ve + 0.3 + 1.2 * j, 2) for j in range(4)],      # same times as the clicks in tools/sound.py
                        timer=[round(ve + 0.1, 2), 5.0],                             # the tick5 effect: start, length
                        box=[QX, QY, QW, QH])
        rows = ''.join(quiz_row(i, k, q['choices'][k], 'right' if k == q['answer'] else 'dim') for i, k in enumerate(keys))
        out[rev] = dict(card=E.card(QX, QY, QW, QH, quiz_head(n, q['question']) + rows), rows=[], steps=[], timer=None, box=[QX, QY, QW, QH])
    return out

def main():
    data = dict(numbers={'S04-SH03': numbers()}, quiz=quiz())
    data = json.loads(json.dumps(data, ensure_ascii=False).replace('url(#soft)', 'url(#mgsoft)'))
    (root/'src/generated/mg.ts').write_text('// Generated by tools/mg_overlay.py — do not edit by hand.\n'
                                            f'export const MG = {json.dumps(data, ensure_ascii=False)} as const;\n')
    print('ok mg', list(data['numbers']), list(data['quiz']))

if __name__ == '__main__':
    main()
