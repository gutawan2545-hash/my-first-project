"""Character sheet panels for the Egypt episode (house sheet: #1b1f2b panel, neutral light from the left)."""
from core import *
from chars import *

def panel(w, h, inner, label, note=''):
    return (f'<figure class="cs"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<rect width="{w}" height="{h}" fill="#1b1f2b"/><rect y="{h-90}" width="{w}" height="90" fill="#161a24"/>{inner}</svg>'
            f'<figcaption><b>{label}</b><small>{note}</small></figcaption></figure>')

def lab(x, y, t):
    return f'<text x="{x}" y="{y}" font-size="12" fill="#9aa0b8" text-anchor="middle" {FONT_TH}>{t}</text>'

def sheet():
    out = []
    out.append(panel(420, 640, contact(210, 556, 90, 9) + cat_sit('translate(210,370) scale(1.12)', 'half'),
                     'แมว · หน้าตรง', 'แมวส้มสลับขาว ตัวอวบ ตากลมสีเขียวมะกอก หูตั้ง (ไม่ใช่ดีน) · ท่าประจำคือตาปรือ หน้าตาย'))
    faces = (g(cat_head('half'), 'translate(80,110) scale(.95)') + lab(80, 186, 'หน้าตาย')
             + g(cat_head('open', 0, 'smug'), 'translate(210,110) scale(.95)') + lab(210, 186, 'ภูมิใจ')
             + g(cat_head('annoyed', 0, 'flat'), 'translate(340,110) scale(.95)') + lab(340, 186, 'ไม่พอใจ')
             + g(cat_head('open', 0, 'meow', pupil='round'), 'translate(80,290) scale(.95)') + lab(80, 366, 'ตาโต · ร้อง')
             + g(cat_head('closed', 0, 'w', blink=False), 'translate(210,290) scale(.95)') + lab(210, 366, 'หลับ')
             + cat_sit('translate(340,262) scale(.5)', pose='lick') + lab(340, 366, 'เลียขา')
             + cat_sleep('translate(140,520) scale(.8)', 'loaf') + cat_sleep('translate(320,540) scale(.62)', 'sprawl'))
    out.append(panel(420, 640, faces, 'แมว · สีหน้าและท่านอน', 'สื่อสารด้วยตา หู หาง ไม่พูดภาษาคน · นอนขดกับนอนเหยียด ใช้กับมุกเปลี่ยนท่านอน'))
    act = (cat_pounce('translate(220,180) scale(1.0)') + lab(210, 250, 'กระโจน (ใส่ motion blur ในคลิป)')
           + cat_walk('translate(120,420) scale(.85)') + lab(120, 450, 'เดิน')
           + contact(320, 540, 50, 6) + cat_sit_side('translate(310,540) scale(.9)') + lab(310, 570, 'นั่งท่ารูปปั้นบัสเตต'))
    out.append(panel(420, 640, act, 'แมว · ท่าเคลื่อนไหว', 'หันข้างเต็ม 90° ตามคู่มือช่อง · เคลื่อนไหวช้าและมั่นใจ ยกเว้นตอนจับหนู'))
    out.append(panel(420, 640, contact(210, 556, 70, 8) + dog_sit('translate(210,350) scale(1.02)', 'eager'),
                     'หมา · หน้าตรง', 'หมาล่าเนื้อแบบ tesem ในศิลปะอียิปต์: ตัวเพรียว ขายาว หูตั้งสูง หางม้วน · ปลอกคอหนังสีน้ำเงินลายทอง'))
    dfaces = (g(dog_head_front('eager'), 'translate(80,140) scale(.9)') + lab(80, 210, 'กระตือรือร้น')
              + g(dog_head_front('serious'), 'translate(210,140) scale(.9)') + lab(210, 210, 'จริงจัง')
              + g(dog_head_front('proud', -2), 'translate(340,140) scale(.9)') + lab(340, 210, 'ภูมิใจ')
              + contact(120, 540, 70, 7) + dog_side('translate(120,540) scale(.85)', 'stand') + lab(120, 568, 'ยืน · หางกระดิก')
              + dog_side('translate(310,520) scale(.8)', 'run') + lab(310, 568, 'วิ่ง'))
    out.append(panel(420, 640, dfaces, 'หมา · สีหน้าและท่า', 'เคลื่อนไหวเร็ว กระตือรือร้น เป็นมิตร · หูกระดิก หอบ หางกระดิก'))
    people = (contact(80, 560, 50, 6) + human('f', 'translate(80,330) scale(.5)', hair='wig')
              + contact(210, 560, 50, 6) + human('m', 'translate(210,330) scale(.5)', hair='short')
              + contact(340, 560, 50, 6) + human('p', 'translate(340,330) scale(.5)', hair='sidelock')
              + lab(80, 590, 'หญิงชาวอียิปต์') + lab(210, 590, 'ชาย / เจ้าของบ้าน') + lab(340, 590, 'เจ้าชายทุตโมส'))
    out.append(panel(420, 640, people, 'มนุษย์', 'หน้าแบบช่อง ตาอัลมอนด์ขอบอายไลเนอร์ (kohl) · วิกผมเปีย ผ้าลินิน สร้อยคอกว้าง (wesekh) · เจ้าชายแต่งแบบนักบวช sem: หนังเสือพาดไหล่ ผมเปียข้างเดียว'))
    mourn = (g(human_head('m', 'short', brows=False, mouth='flat'), 'translate(120,200) scale(1.6)') + lab(120, 300, 'ไว้ทุกข์แมว: โกนคิ้ว')
             + g(human_head('m', 'shaved', brows=False, mouth='flat'), 'translate(300,200) scale(1.6)') + lab(300, 300, 'ไว้ทุกข์หมา: โกนทั้งหัวและคิ้ว')
             + mouse('translate(210,450) scale(1.6)') + lab(210, 490, 'หนู'))
    out.append(panel(420, 640, mourn, 'ตัวประกอบมุกไว้ทุกข์ · หนู', 'ตามคำเล่าของเฮโรโดตุส (Histories 2.66) · ใช้หน้าเดียวกับชายเจ้าของบ้าน'))
    gods = (contact(120, 560, 60, 7) + bastet('translate(120,320) scale(.52)')
            + contact(300, 560, 60, 7) + anubis('translate(290,320) scale(.52)')
            + lab(120, 590, 'บัสเตต (รูปปั้นสำริด)') + lab(300, 590, 'อนูบิส (ขนบภาพอียิปต์)'))
    out.append(panel(420, 640, gods, 'เทพเจ้า', 'บัสเตต: หญิงศีรษะแมว ถือซิสตรัม · อนูบิส: ศีรษะสัตว์ตระกูลสุนัขสีดำ ถือคทา was และอังค์ หัวกับขาหันข้าง ลำตัวหันหน้าตามศิลปะอียิปต์'))
    sc = (contact(130, 560, 60, 6) + human('m', 'translate(130,330) scale(.5)') + dog_side('translate(280,560) scale(.62)') + cat_sit('translate(380,500) scale(.33)')
          + '<path d="M 20,330 L 400,330" stroke="#3a3f52" stroke-dasharray="4 4"/>' + lab(330, 600, 'สัดส่วนจริง: หมาไหล่ราวเข่าคน · แมวนั่งสูงไม่เกินเข่า'))
    out.append(panel(420, 640, sc, 'เทียบขนาด', 'ใช้สัดส่วนนี้ทุกฉากที่คนกับสัตว์อยู่ระยะเดียวกัน'))
    return ''.join(out)

PALETTE = [('แมว ส้ม', C['o']), ('แมว ส้มเงา', C['os']), ('แมว ขาว', C['w']), ('ตาแมว', C['iris']), ('หมา น้ำตาล', D['d']), ('หมา เงา', D['ds']),
           ('หมา ครีม', D['cr']), ('ปลอกคอ', D['collar']), ('ผิวชาย', SKIN['m']['skin']), ('ผิวหญิง', SKIN['f']['skin']), ('ลาพิส', LAPIS), ('ทอง', '#e0b04a')]
