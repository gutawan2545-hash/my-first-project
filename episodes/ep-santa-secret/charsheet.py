"""Character sheet panels (house style: #1b1f2b panel, neutral light from the left)."""
from kit import *

def panel(w, h, inner, label, note=''):
    return (f'<figure class="cs"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<rect width="{w}" height="{h}" fill="#1b1f2b"/><rect y="{h-90}" width="{w}" height="90" fill="#161a24"/>{inner}</svg>'
            f'<figcaption><b>{label}</b><small>{note}</small></figcaption></figure>')

def sheet():
    out = []
    # Santa full body + head close-up + reading pose
    out.append(panel(420, 640, contact(210, 556, 92, 10) + santa_stand('translate(210,190) scale(1.05)'),
                     'ซานตาคลอส (Joulupukki)', 'เต็มตัว · ราว 4.9 หัว (รวมหมวก) · หน้ากลมแก้มแดง เคราเป็นปอยใหญ่ แว่นครึ่งเลนส์สีทอง · ถุงมือหนังสีน้ำตาลแบบฟินแลนด์'))
    out.append(panel(420, 640, santa_reading('translate(210,250) scale(1.45)', filt=None),
                     'ซานต้า · ท่านั่งอ่านจดหมาย', 'ครึ่งตัว ใช้ในฉาก 6 · มือเปล่าถือจดหมายสองมือ · ตามองลงที่จดหมาย'))
    out.append(panel(420, 640, g(santa_head(0, 'smile'), 'translate(130,190) scale(2.0)') + g(santa_head(2, 'talk'), 'translate(300,470) scale(1.55)')
                     + f'<text x="24" y="36" font-size="13" fill="#9aa0b8" {FONT_TH}>สีหน้า: ยิ้ม · ขยับปาก (ลิปซิงก์)</text>',
                     'ซานต้า · หัวโคลสอัป', 'ตาทรงอัลมอนด์แบบเดียวกับเจม/ตะวัน (ประกายตาจุดเดียว) · คิ้วขาวหนาเป็นบล็อก · หนวดสองปอยงอน'))
    # Tonttu trio
    trio = (contact(100, 556, 50, 7) + tonttu('old', 'translate(100,400) scale(1.1)', pose='point')
            + contact(220, 556, 50, 7) + tonttu('girl', 'translate(220,400) scale(1.1)', pose='hold', prop=letter_paper('translate(0,88) scale(.55)', drawing=False))
            + contact(330, 556, 50, 7) + tonttu('boy', 'translate(330,400) scale(1.1)', pose='hammer'))
    out.append(panel(420, 640, trio + f'<text x="24" y="36" font-size="13" fill="#9aa0b8" {FONT_TH}>ตอนตุ (Tonttu) · สูงราวเอวซานต้า</text>',
                     'ตอนตุ (Tonttu) 3 ตัว', 'ภูตประจำบ้านของฟินแลนด์ · หูกลมแบบคน (ไม่ใช่หูแหลมแบบเอลฟ์ฝรั่ง) · หมวกแหลมแดง เสื้อขนแกะสีเทา ผ้ากันเปื้อนหนัง'))
    # Kids
    kids = (g('<rect x="-200" y="96" width="420" height="80" fill="#3a2a30"/>', 'translate(210,0)')
            + kid('th', 'translate(80,200) scale(.95)') + kid('fi', 'translate(210,200) scale(.95)') + kid('ke', 'translate(340,200) scale(.95)'))
    kids = (kid('th', 'translate(78,300) scale(.9)') + kid('fi', 'translate(210,300) scale(.9)') + kid('ke', 'translate(342,300) scale(.9)')
            + '<rect x="0" y="392" width="420" height="160" fill="#3d2a32"/><rect x="0" y="392" width="420" height="8" fill="#5a3c40"/>'
            + letter_paper('translate(84,420) rotate(-6) scale(.7)') + letter_paper('translate(214,420) rotate(4) scale(.7)') + letter_paper('translate(344,420) rotate(-3) scale(.7)'))
    out.append(panel(420, 640, kids + f'<text x="24" y="36" font-size="13" fill="#9aa0b8" {FONT_TH}>เด็ก 3 คนจาก 3 ที่ · ท่าเขียนจดหมาย (ครึ่งตัว)</text>',
                     'เด็ก ๆ ที่เขียนจดหมาย', 'ไทย · ฟินแลนด์ · เคนยา · 7–9 ขวบ · หน้าตรงแบบช่อง ตาโตขึ้นเล็กน้อยและมีประกายสองจุดตามวัย'))
    rd = (contact(170, 540, 110, 9) + reindeer('translate(150,462) scale(1.0)')
          + f'<g opacity=".6">{santa_stand("translate(362,352) scale(.6)")}</g><text x="330" y="580" font-size="11" fill="#80849a" {FONT_TH}>เทียบขนาด</text>')
    out.append(panel(420, 640, rd, 'กวางเรนเดียร์', 'หันข้างเต็ม 90° · ขนน้ำตาลเทา แผงคอสีครีม เขาแตกกิ่ง · สายรัดแดงกับกระดิ่งทอง · ไหล่สูงราวอกซานต้า'))
    return ''.join(out)

PALETTE = [('ซานต้า ผิว', '#f6d2bd'), ('เสื้อแดง', '#b8282e'), ('แดงเงา', '#8a1c26'), ('ขนขาว/เครา', '#f1eee9'), ('เครา เงา', '#d3cfd9'),
           ('ตอนตุ ผิว', '#f2c7a5'), ('หมวกแดง', '#b5333b'), ('เสื้อขนแกะ', '#8d8f9c'), ('ผ้ากันเปื้อน', '#7a4e36'),
           ('กวาง', '#7d5c45'), ('แผงคอ', '#ece2d0'), ('ทองกระดิ่ง', '#d6b06a')]
