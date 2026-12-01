"""Narration, subtitles and the edit plan. Timing comes from the real voice (ElevenLabs character
timestamps in vo/) when present, otherwise from an estimate at the channel's measured pace."""
import json, os, re

# female narrator (the script says ค่ะ/คะ) -> proposed voice: ตะวัน (IM6pYHlwZQDuZqGBrSYI)
VO = {
 'v1': 'เมื่อพูดถึงอียิปต์โบราณ หลายคนคงนึกถึงแมวที่ได้รับการยกย่องราวกับเป็นสัตว์ศักดิ์สิทธิ์ แต่รู้ไหมคะว่า สุนัขเองก็มีความสำคัญไม่แพ้กัน แล้วถ้าทั้งสองต้องมาแข่งกัน ใครจะชนะ?',
 'v2': 'หมาและแมวไม่ได้ปรากฏอยู่แค่ในชีวิตของราชวงศ์เท่านั้น หลักฐานทางศิลปะยังแสดงให้เห็นความสัมพันธ์ระหว่างสัตว์เหล่านี้กับมนุษย์ แต่รายละเอียดชีวิตสัตว์เลี้ยงของชาวบ้านยังมีหลักฐานน้อยกว่าของชนชั้นสูง',
 'v3': 'อียิปต์โบราณพึ่งพาการเกษตรเป็นอย่างมาก แต่เมื่อมีธัญพืชสะสมไว้จำนวนมาก สิ่งที่ตามมาก็คือหนู แมวจึงมีบทบาทสำคัญในการควบคุมสัตว์รบกวนและช่วยปกป้องเสบียงอาหาร',
 'v4': 'แมวยังเชื่อมโยงกับเทพีบัสเตต เทพีที่เกี่ยวข้องกับการปกป้อง ครอบครัว และความอุดมสมบูรณ์ ซึ่งมักปรากฏในรูปลักษณ์ของแมวหรือหญิงสาวที่มีศีรษะเป็นแมว',
 'v5a': 'แมวบางตัวได้รับการดูแลเป็นพิเศษ อย่างทามิว แมวของเจ้าชายทุตโมส พระโอรสของฟาโรห์อเมนโฮเทปที่ 3 ซึ่งเมื่อเสียชีวิตก็ได้รับโลงหินปูนแกะสลักอย่างประณีตเป็นของตัวเอง',
 'v5b': 'คนสมัยนี้ซื้อคอนโดแมวให้ลูก ส่วนเจ้าชายอียิปต์มีโลงหินให้แมวเลยค่ะ',
 'v6a': 'ส่วนฝั่งสุนัขก็มีหน้าที่สำคัญไม่แพ้กัน ภาพเขียนและภาพสลักโบราณแสดงให้เห็นว่าสุนัขถูกใช้ในการล่าสัตว์ รวมถึงมีบทบาทในการเฝ้าระวังและเป็นเพื่อนของมนุษย์',
 'v6b': 'ขณะที่หมากำลังทำงานอย่างขยันขันแข็ง แมวของเราก็ทำงานหนักเหมือนกันค่ะ... หนักไปทางนอน',
 'v7': 'และไม่ใช่แค่แมวที่ได้รับเกียรติเป็นพิเศษ จารึกสมัยราชอาณาจักรเก่ากล่าวถึงสุนัขชื่ออาบูติยู ซึ่งได้รับสิ่งของสำหรับพิธีฝังศพตามพระบัญชาของกษัตริย์',
 'v8': 'ส่วนสัตว์ตระกูลสุนัขก็เชื่อมโยงกับเทพอนูบิส เทพเจ้าที่เกี่ยวข้องกับการทำมัมมี่ การปกป้องผู้ตาย และพิธีกรรมในโลกหลังความตาย',
 'v9': 'เฮโรโดตุส นักประวัติศาสตร์ชาวกรีก บันทึกไว้ว่า เมื่อแมวในบ้านเสียชีวิตตามธรรมชาติ คนในบ้านจะโกนคิ้วเพื่อแสดงความอาลัย แต่ถ้าเป็นสุนัข พวกเขาจะโกนผมและขนตามร่างกายด้วย',
 'v10': 'นักโบราณคดีค้นพบมัมมี่ทั้งแมวและสัตว์ตระกูลสุนัขจำนวนมาก แต่การเป็นสัตว์ศักดิ์สิทธิ์ไม่ได้หมายความว่าจะมีชีวิตสุขสบายเสมอไป เพราะหลักฐานบ่งชี้ว่าสัตว์บางส่วนถูกเพาะเลี้ยงและฆ่าเพื่อใช้เป็นเครื่องถวายเทพเจ้า',
 'v11': 'ถ้าจะถามว่าใครสำคัญกว่ากัน คงตอบได้ยาก เพราะแมวมีบทบาทในการควบคุมสัตว์รบกวน ส่วนสุนัขช่วยล่าสัตว์และเฝ้าระวัง ทั้งสองยังเชื่อมโยงกับความเชื่อทางศาสนาในรูปแบบที่แตกต่างกัน',
 'v12a': 'ผ่านมาหลายพันปี หมาก็ยังเป็นเพื่อนที่ซื่อสัตย์ของมนุษย์',
 'v12b': 'ส่วนแมว... ก็ยังทำเหมือนมนุษย์เป็นพนักงานของตัวเองเหมือนเดิม',
}
EDITS = {'v10': 'เพิ่มคำว่า "หลักฐานบ่งชี้ว่า" เพราะการเพาะเลี้ยงและฆ่าสัตว์อนุมานจากหลักฐาน (ผลสแกนมัมมี่ลูกแมว Sci Rep 2020 และขนาดของสุสานอนูบิส) ไม่มีบันทึกตรง ๆ'}

# subtitle chunks: (vo key, Thai with | line breaks, English)
SUBS = [
 ('v1', 'เมื่อพูดถึงอียิปต์โบราณ', 'When we think of ancient Egypt,'),
 ('v1', 'หลายคนคงนึกถึงแมวที่ได้รับการยกย่อง|ราวกับเป็นสัตว์ศักดิ์สิทธิ์', 'many picture cats revered almost like sacred animals.'),
 ('v1', 'แต่รู้ไหมคะว่า|สุนัขเองก็มีความสำคัญไม่แพ้กัน', 'But did you know dogs mattered just as much?'),
 ('v1', 'แล้วถ้าทั้งสองต้องมาแข่งกัน|ใครจะชนะ?', 'So if the two went head to head, who would win?'),
 ('v2', 'หมาและแมวไม่ได้ปรากฏอยู่|แค่ในชีวิตของราชวงศ์เท่านั้น', 'Dogs and cats were not only part of royal life.'),
 ('v2', 'หลักฐานทางศิลปะยังแสดงให้เห็น|ความสัมพันธ์ระหว่างสัตว์เหล่านี้กับมนุษย์', 'Art shows how closely they lived with people,'),
 ('v2', 'แต่รายละเอียดชีวิตสัตว์เลี้ยงของชาวบ้าน|ยังมีหลักฐานน้อยกว่าของชนชั้นสูง', 'but we know far less about ordinary families\' pets than the elite\'s.'),
 ('v3', 'อียิปต์โบราณพึ่งพา|การเกษตรเป็นอย่างมาก', 'Ancient Egypt depended heavily on farming.'),
 ('v3', 'แต่เมื่อมีธัญพืชสะสมไว้จำนวนมาก|สิ่งที่ตามมาก็คือหนู', 'Where grain piles up, mice follow.'),
 ('v3', 'แมวจึงมีบทบาทสำคัญ|ในการควบคุมสัตว์รบกวน', 'So cats played a key role in pest control'),
 ('v3', 'และช่วยปกป้องเสบียงอาหาร', 'and protecting food stores.'),
 ('v4', 'แมวยังเชื่อมโยงกับเทพีบัสเตต', 'Cats were also linked to the goddess Bastet,'),
 ('v4', 'เทพีที่เกี่ยวข้องกับการปกป้อง|ครอบครัว และความอุดมสมบูรณ์', 'associated with protection, family and fertility,'),
 ('v4', 'ซึ่งมักปรากฏในรูปลักษณ์ของแมว|หรือหญิงสาวที่มีศีรษะเป็นแมว', 'often shown as a cat or a woman with a cat\'s head.'),
 ('v5a', 'แมวบางตัวได้รับการดูแลเป็นพิเศษ', 'Some cats got special treatment,'),
 ('v5a', 'อย่างทามิว แมวของเจ้าชายทุตโมส|พระโอรสของฟาโรห์อเมนโฮเทปที่ 3', 'like Ta-Miu, cat of Prince Thutmose, son of Amenhotep III.'),
 ('v5a', 'ซึ่งเมื่อเสียชีวิตก็ได้รับโลงหินปูน|แกะสลักอย่างประณีตเป็นของตัวเอง', 'When she died, she got her own finely carved limestone coffin.'),
 ('v5b', 'คนสมัยนี้ซื้อคอนโดแมวให้ลูก', 'Today we buy our cats a cat tree.'),
 ('v5b', 'ส่วนเจ้าชายอียิปต์|มีโลงหินให้แมวเลยค่ะ', 'An Egyptian prince gave his a stone coffin.'),
 ('v6a', 'ส่วนฝั่งสุนัขก็มีหน้าที่สำคัญไม่แพ้กัน', 'Dogs had important jobs too.'),
 ('v6a', 'ภาพเขียนและภาพสลักโบราณแสดงให้เห็นว่า|สุนัขถูกใช้ในการล่าสัตว์', 'Ancient paintings and reliefs show dogs used for hunting,'),
 ('v6a', 'รวมถึงมีบทบาทในการเฝ้าระวัง|และเป็นเพื่อนของมนุษย์', 'as guards, and as companions.'),
 ('v6b', 'ขณะที่หมากำลังทำงานอย่างขยันขันแข็ง', 'While the dog works hard,'),
 ('v6b', 'แมวของเราก็ทำงานหนักเหมือนกันค่ะ...', 'our cat works hard too...'),
 ('v6b', 'หนักไปทางนอน', 'at sleeping.'),
 ('v7', 'และไม่ใช่แค่แมว|ที่ได้รับเกียรติเป็นพิเศษ', 'And cats were not the only ones honoured.'),
 ('v7', 'จารึกสมัยราชอาณาจักรเก่า|กล่าวถึงสุนัขชื่ออาบูติยู', 'An Old Kingdom inscription names a dog, Abuwtiyuw,'),
 ('v7', 'ซึ่งได้รับสิ่งของสำหรับพิธีฝังศพ|ตามพระบัญชาของกษัตริย์', 'given burial goods by order of the king.'),
 ('v8', 'ส่วนสัตว์ตระกูลสุนัข|ก็เชื่อมโยงกับเทพอนูบิส', 'Canines were linked to the god Anubis,'),
 ('v8', 'เทพเจ้าที่เกี่ยวข้องกับการทำมัมมี่|การปกป้องผู้ตาย', 'god of mummification and protector of the dead,'),
 ('v8', 'และพิธีกรรมในโลกหลังความตาย', 'and of rites for the afterlife.'),
 ('v9', 'เฮโรโดตุส นักประวัติศาสตร์ชาวกรีก|บันทึกไว้ว่า', 'The Greek historian Herodotus wrote'),
 ('v9', 'เมื่อแมวในบ้านเสียชีวิตตามธรรมชาติ|คนในบ้านจะโกนคิ้วเพื่อแสดงความอาลัย', 'that when a house cat died naturally, the family shaved their eyebrows,'),
 ('v9', 'แต่ถ้าเป็นสุนัข|พวกเขาจะโกนผมและขนตามร่างกายด้วย', 'but for a dog they shaved their head and whole body.'),
 ('v10', 'นักโบราณคดีค้นพบมัมมี่ทั้งแมว|และสัตว์ตระกูลสุนัขจำนวนมาก', 'Archaeologists have found huge numbers of cat and canine mummies.'),
 ('v10', 'แต่การเป็นสัตว์ศักดิ์สิทธิ์|ไม่ได้หมายความว่าจะมีชีวิตสุขสบายเสมอไป', 'But being sacred did not always mean a comfortable life:'),
 ('v10', 'เพราะหลักฐานบ่งชี้ว่าสัตว์บางส่วน|ถูกเพาะเลี้ยงและฆ่า|เพื่อใช้เป็นเครื่องถวายเทพเจ้า', 'evidence suggests some were bred and killed as offerings to the gods.'),
 ('v11', 'ถ้าจะถามว่าใครสำคัญกว่ากัน|คงตอบได้ยาก', 'So who mattered more? Hard to say.'),
 ('v11', 'เพราะแมวมีบทบาท|ในการควบคุมสัตว์รบกวน', 'Cats controlled pests,'),
 ('v11', 'ส่วนสุนัขช่วยล่าสัตว์และเฝ้าระวัง', 'dogs hunted and kept watch,'),
 ('v11', 'ทั้งสองยังเชื่อมโยงกับความเชื่อทางศาสนา|ในรูปแบบที่แตกต่างกัน', 'and both were tied to religion in different ways.'),
 ('v12a', 'ผ่านมาหลายพันปี|หมาก็ยังเป็นเพื่อนที่ซื่อสัตย์ของมนุษย์', 'Thousands of years later, dogs are still our loyal friends,'),
 ('v12b', 'ส่วนแมว...', 'and cats...'),
 ('v12b', 'ก็ยังทำเหมือนมนุษย์|เป็นพนักงานของตัวเองเหมือนเดิม', 'still treat humans like their staff.'),
]

# edit plan: per narration block, which shot starts at which phrase; silent beats after it
PLAN = [
 dict(vo='v1', lead=.7, shots=[('s01a', None), ('s01b', 'แต่รู้ไหม'), ('s01c', 'แล้วถ้าทั้งสอง')], tail=.9),
 dict(vo='v2', lead=.4, shots=[('s02a', None), ('s02b', 'หลักฐานทางศิลปะ')], tail=.6),
 dict(vo='v3', lead=.4, shots=[('s03a', None), ('s03b', 'แต่เมื่อมีธัญพืช'), ('s03c', 'และช่วยปกป้อง')], tail=.1, after=[('s03d', 1.2), ('s03e', 2.4)]),
 dict(vo='v4', lead=1.6, shots=[('s04a', None), ('s04b', 'เทพีที่เกี่ยวข้อง'), ('s04c', 'ซึ่งมักปรากฏ')], tail=1.4),
 dict(vo='v5a', lead=.5, shots=[('s05a', None), ('s05b', 'แมวของเจ้าชาย'), ('s05c', 'ซึ่งเมื่อเสียชีวิต')], tail=.5),
 dict(vo='v5b', lead=.1, shots=[('s05d', None)], tail=1.1),
 dict(vo='v6a', lead=.5, shots=[('s06a', None), ('s06b', 'แสดงให้เห็น'), ('s06c', 'รวมถึงมีบทบาท')], tail=.3),
 dict(vo='v6b', lead=.1, shots=[(None, None), ('s06d', 'แมวของเรา')], tail=1.2),
 dict(vo='v7', lead=.5, shots=[('s07a', None), ('s07b', 'จารึก')], tail=.3, after=[('s07c', 3.9)]),
 dict(vo='v8', lead=1.2, shots=[('s08a', None), ('s08b', 'ก็เชื่อมโยงกับเทพ'), ('s08c', 'และพิธีกรรม')], tail=1.4),
 dict(vo='v9', lead=.5, shots=[('s09a', None), ('s09b', 'เมื่อแมวในบ้าน')], tail=.6, after=[('s09c', 3.0), ('s09d', 2.6)]),
 dict(vo='v10', lead=.9, shots=[('s10a', None), ('s10b', 'แต่การเป็นสัตว์'), ('s10c', 'เพราะหลักฐาน')], tail=1.2),
 dict(vo='v11', lead=.5, shots=[('s11a', None), ('s11b', 'ทั้งสองยัง')], tail=.8),
 dict(vo='v12a', lead=1.2, shots=[('s12a', None)], tail=.5),
 dict(vo='v12b', lead=.1, shots=[('s12b', None)], tail=3.0),
]

RATE = 14.5
def estimate_alignment(text):
    """Fake character timestamps at the channel pace (until the real voice exists)."""
    t = 0.0; st = []
    for i, ch in enumerate(text):
        st.append(t)
        if ch == ' ': t += .12
        elif ch == '.': t += .15
        elif re.match(r'[A-Za-z0-9]', ch): t += .07
        elif ch in '?,!': t += .1
        else: t += 1 / RATE
    return text, st, t

def alignment(key):
    p = f'vo/{key}.align.json'
    if os.path.exists(p):
        a = json.load(open(p)); s = ''.join(a['characters'])
        return s, a['character_start_times_seconds'], a['character_end_times_seconds'][-1], True
    s, st, end = estimate_alignment(VO[key])
    return s, st, end, False

def build_timeline():
    t = 0.0; shots = []; vo_at = {}; real = True; cur = None
    for blk in PLAN:
        k = blk['vo']; s, st, end, is_real = alignment(k); real &= is_real
        vo_start = t + blk['lead']; vo_at[k] = (vo_start, end)
        for sid, ph in blk['shots']:
            if sid is None: continue
            at = t if ph is None else vo_start + st[s.find(ph)] - .15
            assert ph is None or s.find(ph) >= 0, (k, ph)
            if cur: cur['t1'] = round(at, 3)
            cur = dict(id=sid, t0=round(at, 3)); shots.append(cur)
        t = vo_start + end + blk['tail']
        for sid, d in blk.get('after', []):
            cur['t1'] = round(t, 3); cur = dict(id=sid, t0=round(t, 3)); shots.append(cur); t += d
    cur['t1'] = round(t, 3)
    for x in shots: x['dur'] = round(x['t1'] - x['t0'], 3)
    subs = []
    for i, (k, th, en) in enumerate(SUBS):
        s, st, end, _ = alignment(k); key = th.replace('|', '')[:8]
        j = s.find(key); assert j >= 0, (k, key)
        subs.append([round(vo_at[k][0] + st[j] - .05, 3), None, th, en, k])
    for i, x in enumerate(subs):
        nxt = subs[i + 1] if i + 1 < len(subs) else None
        endk = vo_at[x[4]][0] + vo_at[x[4]][1] + .35
        x[1] = round(min(endk, nxt[0] - .05) if nxt and nxt[4] == x[4] else endk, 3)
    return dict(total=round(t, 3), shots=shots, subs=[x[:4] for x in subs], vo=vo_at, estimated=not real)

if __name__ == '__main__':
    tl = build_timeline()
    json.dump(tl, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
    print('total', tl['total'], 'estimated' if tl['estimated'] else 'real voice')
    for s in tl['shots']: print(s['id'], s['t0'], round(s['dur'], 2))
    print('chars', sum(len(v) for v in VO.values()))
