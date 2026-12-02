"""Narration, subtitles and the edit plan. Timing comes from the real voice (ElevenLabs character
timestamps in vo/) when present, otherwise from an estimate at the channel's measured pace."""
import json, os, re

# female narrator (the script says ค่ะ/คะ) -> proposed voice: ตะวัน (IM6pYHlwZQDuZqGBrSYI)
VO = {
 'v1': 'พูดถึงอียิปต์โบราณ หลายคนนึกถึงแมวก่อนเลย เพราะแมวที่นั่นถูกยกย่องแทบจะเป็นสัตว์ศักดิ์สิทธิ์ แต่รู้ไหมคะ หมาก็สำคัญไม่แพ้กันเลยนะ แล้วถ้าสองตัวนี้มาแข่งกัน ใครจะชนะ?',
 'v2': 'หมากับแมวไม่ได้อยู่แค่ในวังนะคะ ภาพวาดโบราณบอกเราว่าพวกมันอยู่ใกล้ชิดกับคนมาก แต่ถ้าเป็นสัตว์เลี้ยงของชาวบ้านธรรมดา หลักฐานจะมีน้อยกว่าของคนชั้นสูงเยอะเลย',
 'v3': 'ชาวอียิปต์ทำนาเป็นหลัก พอเก็บข้าวไว้เยอะ ๆ ก็มีแขกไม่ได้รับเชิญตามมา นั่นก็คือหนู แมวเลยกลายเป็นยามเฝ้าโกดัง คอยจับหนู และช่วยปกป้องเสบียงอาหาร',
 'v4': 'แมวยังผูกพันกับเทพีบัสเตต เทพีผู้ดูแลบ้าน ครอบครัว และความอุดมสมบูรณ์ ซึ่งมักโผล่มาในร่างแมว หรือเป็นผู้หญิงหัวแมวค่ะ',
 'v5a': 'แมวบางตัวได้รับการดูแลแบบพิเศษสุด ๆ อย่างทามิว แมวของเจ้าชายทุตโมส ลูกชายของฟาโรห์อเมนโฮเทปที่สาม ตอนทามิวตาย ก็ได้โลงหินปูนแกะสลักสวย ๆ เป็นของตัวเองเลย',
 'v5b': 'สมัยนี้เราซื้อคอนโดแมวให้ลูก แต่เจ้าชายอียิปต์จัดโลงหินให้แมวเลยค่ะ',
 'v6a': 'ฝั่งหมาก็งานยุ่งไม่แพ้กัน ภาพวาดและภาพสลักโบราณบอกเราว่า หมาเป็นผู้ช่วยล่าสัตว์ แถมยังเฝ้าบ้าน และเป็นเพื่อนคู่ใจของคนด้วย',
 'v6b': 'ระหว่างที่หมาทำงานกันหัวหมุน แมวของเราก็ขยันไม่แพ้กันค่ะ... ขยันนอน',
 'v7': 'แล้วไม่ได้มีแค่แมวนะที่ได้รับเกียรติ มีจารึกโบราณเล่าถึงหมาชื่ออาบูติยู ที่กษัตริย์สั่งให้มอบของสำหรับงานศพให้มันด้วย',
 'v8': 'ส่วนสัตว์ตระกูลสุนัข ก็ผูกพันกับเทพอนูบิส เทพผู้ดูแลการทำมัมมี่ ปกป้องคนตาย และพิธีกรรมหลังความตาย',
 'v9': 'เฮโรโดตุส นักประวัติศาสตร์ชาวกรีกเขียนไว้ว่า ถ้าแมวในบ้านตายตามธรรมชาติ คนในบ้านจะโกนคิ้วไว้ทุกข์ แต่ถ้าเป็นหมา จะโกนทั้งหัวทั้งตัวเลยค่ะ',
 'v10': 'นักโบราณคดีเจอมัมมี่แมวและสัตว์ตระกูลสุนัขเยอะมาก แต่การเป็นสัตว์ศักดิ์สิทธิ์ ไม่ได้แปลว่าชีวิตจะสบายเสมอไปนะคะ เพราะหลักฐานบ่งชี้ว่า บางตัวถูกเลี้ยงไว้เพื่อฆ่าเป็นเครื่องบูชาเทพเจ้า',
 'v11': 'สรุปแล้วใครสำคัญกว่ากัน ตอบยากเลยค่ะ แมวช่วยจับหนู หมาช่วยล่าสัตว์และเฝ้าบ้าน แล้วทั้งสองตัวก็ผูกพันกับความเชื่อทางศาสนาคนละแบบ',
 'v12a': 'ผ่านไปหลายพันปี หมาก็ยังเป็นเพื่อนแท้ของมนุษย์',
 'v12b': 'ส่วนแมว... ก็ยังคิดว่ามนุษย์เป็นพนักงานของมันเหมือนเดิม',
}
EDITS = {'v10': 'เพิ่มคำว่า "หลักฐานบ่งชี้ว่า" เพราะการเพาะเลี้ยงและฆ่าสัตว์อนุมานจากหลักฐาน (ผลสแกนมัมมี่ลูกแมว Sci Rep 2020 และขนาดของสุสานอนูบิส) ไม่มีบันทึกตรง ๆ'}

# subtitle chunks: (vo key, Thai with | line breaks, English)
SUBS = [
 ('v1', 'พูดถึงอียิปต์โบราณ|หลายคนนึกถึงแมวก่อนเลย', 'Say "ancient Egypt" and most people think of cats first,'),
 ('v1', 'เพราะแมวที่นั่นถูกยกย่อง|แทบจะเป็นสัตว์ศักดิ์สิทธิ์', 'because cats there were treated almost like sacred animals.'),
 ('v1', 'แต่รู้ไหมคะ|หมาก็สำคัญไม่แพ้กันเลยนะ', 'But guess what? Dogs mattered just as much.'),
 ('v1', 'แล้วถ้าสองตัวนี้มาแข่งกัน|ใครจะชนะ?', 'So if these two went head to head, who would win?'),
 ('v2', 'หมากับแมวไม่ได้อยู่|แค่ในวังนะคะ', 'Dogs and cats didn\'t just live in palaces.'),
 ('v2', 'ภาพวาดโบราณบอกเราว่า|พวกมันอยู่ใกล้ชิดกับคนมาก', 'Old paintings show they lived close to people,'),
 ('v2', 'แต่ถ้าเป็นสัตว์เลี้ยงของชาวบ้านธรรมดา|หลักฐานจะมีน้อยกว่าของคนชั้นสูงเยอะเลย', 'but we know much less about ordinary families\' pets than the elite\'s.'),
 ('v3', 'ชาวอียิปต์ทำนาเป็นหลัก', 'Egyptians mostly lived off farming.'),
 ('v3', 'พอเก็บข้าวไว้เยอะ ๆ|ก็มีแขกไม่ได้รับเชิญตามมา|นั่นก็คือหนู', 'Store lots of grain and uninvited guests show up: mice.'),
 ('v3', 'แมวเลยกลายเป็นยามเฝ้าโกดัง|คอยจับหนู', 'So cats became the warehouse guards, catching mice'),
 ('v3', 'และช่วยปกป้องเสบียงอาหาร', 'and protecting the food supply.'),
 ('v4', 'แมวยังผูกพันกับเทพีบัสเตต', 'Cats were also tied to the goddess Bastet,'),
 ('v4', 'เทพีผู้ดูแลบ้าน|ครอบครัว และความอุดมสมบูรณ์', 'protector of home, family and fertility,'),
 ('v4', 'ซึ่งมักโผล่มาในร่างแมว|หรือเป็นผู้หญิงหัวแมวค่ะ', 'often shown as a cat or a cat-headed woman.'),
 ('v5a', 'แมวบางตัวได้รับการดูแล|แบบพิเศษสุด ๆ', 'Some cats got VIP treatment,'),
 ('v5a', 'อย่างทามิว แมวของเจ้าชายทุตโมส|ลูกชายของฟาโรห์อเมนโฮเทปที่สาม', 'like Ta-Miu, cat of Prince Thutmose, son of Amenhotep III.'),
 ('v5a', 'ตอนทามิวตาย|ก็ได้โลงหินปูนแกะสลักสวย ๆ|เป็นของตัวเองเลย', 'When she died, she got her own beautifully carved limestone coffin.'),
 ('v5b', 'สมัยนี้เราซื้อคอนโดแมวให้ลูก', 'Today we buy our cats a cat tree.'),
 ('v5b', 'แต่เจ้าชายอียิปต์|จัดโลงหินให้แมวเลยค่ะ', 'An Egyptian prince gave his a stone coffin.'),
 ('v6a', 'ฝั่งหมาก็งานยุ่งไม่แพ้กัน', 'Dogs were just as busy.'),
 ('v6a', 'ภาพวาดและภาพสลักโบราณบอกเราว่า|หมาเป็นผู้ช่วยล่าสัตว์', 'Ancient paintings and carvings show dogs helping on the hunt,'),
 ('v6a', 'แถมยังเฝ้าบ้าน|และเป็นเพื่อนคู่ใจของคนด้วย', 'guarding the house, and keeping people company.'),
 ('v6b', 'ระหว่างที่หมาทำงานกันหัวหมุน', 'While the dogs worked flat out,'),
 ('v6b', 'แมวของเราก็ขยันไม่แพ้กันค่ะ...', 'our cat worked just as hard...'),
 ('v6b', 'ขยันนอน', 'at sleeping.'),
 ('v7', 'แล้วไม่ได้มีแค่แมวนะ|ที่ได้รับเกียรติ', 'And cats weren\'t the only ones honoured.'),
 ('v7', 'มีจารึกโบราณ|เล่าถึงหมาชื่ออาบูติยู', 'An ancient inscription tells of a dog named Abuwtiyuw,'),
 ('v7', 'ที่กษัตริย์สั่งให้มอบ|ของสำหรับงานศพให้มันด้วย', 'whose burial gifts were ordered by the king himself.'),
 ('v8', 'ส่วนสัตว์ตระกูลสุนัข|ก็ผูกพันกับเทพอนูบิส', 'Canines were tied to the god Anubis,'),
 ('v8', 'เทพผู้ดูแลการทำมัมมี่|ปกป้องคนตาย', 'god of mummification and protector of the dead,'),
 ('v8', 'และพิธีกรรมหลังความตาย', 'and of rites for the afterlife.'),
 ('v9', 'เฮโรโดตุส นักประวัติศาสตร์ชาวกรีก|เขียนไว้ว่า', 'The Greek historian Herodotus wrote'),
 ('v9', 'ถ้าแมวในบ้านตายตามธรรมชาติ|คนในบ้านจะโกนคิ้วไว้ทุกข์', 'that when a house cat died naturally, the family shaved their eyebrows,'),
 ('v9', 'แต่ถ้าเป็นหมา|จะโกนทั้งหัวทั้งตัวเลยค่ะ', 'but for a dog they shaved their head and whole body.'),
 ('v10', 'นักโบราณคดีเจอมัมมี่แมว|และสัตว์ตระกูลสุนัขเยอะมาก', 'Archaeologists have found loads of cat and canine mummies.'),
 ('v10', 'แต่การเป็นสัตว์ศักดิ์สิทธิ์|ไม่ได้แปลว่าชีวิตจะสบายเสมอไปนะคะ', 'But being sacred didn\'t always mean an easy life:'),
 ('v10', 'เพราะหลักฐานบ่งชี้ว่า|บางตัวถูกเลี้ยงไว้เพื่อฆ่า|เป็นเครื่องบูชาเทพเจ้า', 'evidence suggests some were bred to be killed as offerings to the gods.'),
 ('v11', 'สรุปแล้วใครสำคัญกว่ากัน|ตอบยากเลยค่ะ', 'So who mattered more? Tough call.'),
 ('v11', 'แมวช่วยจับหนู', 'Cats caught mice,'),
 ('v11', 'หมาช่วยล่าสัตว์และเฝ้าบ้าน', 'dogs hunted and guarded the house,'),
 ('v11', 'แล้วทั้งสองตัวก็ผูกพัน|กับความเชื่อทางศาสนาคนละแบบ', 'and both were tied to religion in their own way.'),
 ('v12a', 'ผ่านไปหลายพันปี|หมาก็ยังเป็นเพื่อนแท้ของมนุษย์', 'Thousands of years later, dogs are still our true friends,'),
 ('v12b', 'ส่วนแมว...', 'and cats...'),
 ('v12b', 'ก็ยังคิดว่ามนุษย์|เป็นพนักงานของมันเหมือนเดิม', 'still think humans are their staff.'),
]

# edit plan: per narration block, which shot starts at which phrase; silent beats after it
PLAN = [
 dict(vo='v1', lead=.7, shots=[('s01a', None), ('s01b', 'แต่รู้ไหม'), ('s01c', 'แล้วถ้าสองตัว')], tail=.9),
 dict(vo='v2', lead=.4, shots=[('s02a', None), ('s02b', 'ภาพวาดโบราณ')], tail=.6),
 dict(vo='v3', lead=.4, shots=[('s03a', None), ('s03b', 'พอเก็บข้าว'), ('s03c', 'และช่วยปกป้อง')], tail=.1, after=[('s03d', 1.2), ('s03e', 2.4)]),
 dict(vo='v4', lead=1.6, shots=[('s04a', None), ('s04b', 'เทพีผู้ดูแล'), ('s04c', 'ซึ่งมักโผล่')], tail=1.4),
 dict(vo='v5a', lead=.5, shots=[('s05a', None), ('s05b', 'แมวของเจ้าชาย'), ('s05c', 'ตอนทามิวตาย')], tail=.5),
 dict(vo='v5b', lead=.1, shots=[('s05d', None)], tail=1.1),
 dict(vo='v6a', lead=.5, shots=[('s06a', None), ('s06b', 'บอกเราว่า'), ('s06c', 'แถมยังเฝ้าบ้าน')], tail=.3),
 dict(vo='v6b', lead=.1, shots=[(None, None), ('s06d', 'แมวของเรา')], tail=1.2),
 dict(vo='v7', lead=.5, shots=[('s07a', None), ('s07b', 'มีจารึก')], tail=.3, after=[('s07c', 3.9)]),
 dict(vo='v8', lead=1.2, shots=[('s08a', None), ('s08b', 'ก็ผูกพันกับเทพ'), ('s08c', 'และพิธีกรรม')], tail=1.4),
 dict(vo='v9', lead=.5, shots=[('s09a', None), ('s09b', 'ถ้าแมวในบ้าน')], tail=.6, after=[('s09c', 3.0), ('s09d', 2.6)]),
 dict(vo='v10', lead=.9, shots=[('s10a', None), ('s10b', 'แต่การเป็นสัตว์'), ('s10c', 'เพราะหลักฐาน')], tail=1.2),
 dict(vo='v11', lead=.5, shots=[('s11a', None), ('s11b', 'แล้วทั้งสองตัว')], tail=.8),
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

PACE = .7   # scales the silent lead-in/tail around each narration block (faster storytelling)
def build_timeline():
    t = 0.0; shots = []; vo_at = {}; real = True; cur = None
    for blk in PLAN:
        k = blk['vo']; s, st, end, is_real = alignment(k); real &= is_real
        vo_start = t + blk['lead'] * PACE; vo_at[k] = (vo_start, end)
        for sid, ph in blk['shots']:
            if sid is None: continue
            at = t if ph is None else vo_start + st[s.find(ph)] - .15
            assert ph is None or s.find(ph) >= 0, (k, ph)
            if cur: cur['t1'] = round(at, 3)
            cur = dict(id=sid, t0=round(at, 3)); shots.append(cur)
        t = vo_start + end + blk['tail'] * (PACE if blk['tail'] < 2 else 1)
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
