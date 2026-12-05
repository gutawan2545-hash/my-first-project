# Supporting cast (front view only for Phase 01)
from cast import tone

def electrician():  # ช่างไฟ 45
    h = '#1c1a1f'
    hair = (f'<path d="M -35,-8 C -38,-42 -22,-58 0,-58 C 22,-58 38,-42 35,-8 L 32,-20 C 28,-32 16,-40 0,-40 C -16,-40 -28,-32 -32,-20 Z" fill="{h}"/>'
            f'<path d="M -34,-26 C -30,-50 -14,-57 0,-57 C -12,-52 -22,-42 -26,-30 Z" fill="#3b3a42"/>'
            f'<path d="M 20,-54 L 24,-50 L 18,-48 Z M -6,-57 L -2,-52 L -8,-51 Z" fill="#8a8a92"/>'
            # square glasses
            f'<g fill="#fff" fill-opacity=".06" stroke="#2d2c33" stroke-width="1.6"><rect x="-23" y="-9" width="18" height="13" rx="3"/><rect x="5" y="-9" width="18" height="13" rx="3"/></g>'
            f'<path d="M -5,-3 L 5,-3 M -23,-4 L -31,-5 M 23,-4 L 31,-5" stroke="#2d2c33" stroke-width="1.6"/>')
    fe = {'front': '<path d="M -9,19 C -5,17 5,17 9,19 L 8,20.5 C 4,19.5 -4,19.5 -8,20.5 Z" fill="#1c1a1f"/><path d="M -5,13 C -9,15 -10,19 -9,23 M 5,13 C 9,15 10,19 9,23" fill="none" stroke="#9a643e" stroke-width="1" opacity=".7"/>'}
    return {
        'name': 'elec', 'face': 'long', 'skin': tone('#d09868', '#e0b083', '#b37b51', '#97613b'),
        'brow': '#1c1a1f', 'browth': 2.6, 'lip': '#8b4c40', 'blusho': .18,
        'hair': {'front': hair}, 'face_extra': fe, 'default': {'mouth': 'neutral', 'lid': .35, 'brow': (1, 0)},
        'shirt': tone('#30486a', '#41608a', '#233752'), 'pants': tone('#3c3e45', '#50535c', '#2c2e33'),
        'shoes': tone('#2e2b29', '#45403c', '#211f1d'), 'shoe': 'boot', 'sleeve': 'short', 'sw': 44, 'cw': 37,
        'collar': {'front': '<path d="M -12,49 L -4,64 L 0,56 L 4,64 L 12,49" fill="#233752"/>'},
        'over': {'front': (
            # orange cable coil over the shoulder + tool pouch with pliers
            '<path d="M -40,60 L -52,96" stroke="#d1643c" stroke-width="4"/><circle cx="-50" cy="124" r="26" fill="none" stroke="#d1643c" stroke-width="5"/><circle cx="-50" cy="124" r="20" fill="none" stroke="#b5502e" stroke-width="4"/><circle cx="-50" cy="124" r="14" fill="none" stroke="#d1643c" stroke-width="3"/>'
            '<rect x="-46" y="222" width="92" height="9" fill="#5a4636"/><path d="M 22,226 L 46,226 L 44,262 L 24,262 Z" fill="#6c5442"/><path d="M 28,226 L 32,210 L 34,226 Z M 36,226 L 40,212 L 42,226 Z" fill="#c33c3c"/><path d="M 30,212 L 32,204 L 34,212 Z" fill="#9aa0aa"/>'
            '<rect x="-38" y="232" width="14" height="22" rx="2" fill="#e3c24a"/><rect x="-35" y="235" width="8" height="6" fill="#262830"/>')},
    }

def painter():  # ช่างสี 52
    g = '#9a99a0'
    hair = (f'<path d="M -35,-6 C -37,-22 -34,-32 -28,-36 L -26,-20 L -30,-6 Z" fill="{g}"/><path d="M 35,-6 C 37,-22 34,-32 28,-36 L 26,-20 L 30,-6 Z" fill="#7c7b82"/>'
            f'<path d="M -12,-44 C -4,-47 6,-47 12,-44" fill="none" stroke="#fbe0c4" stroke-width="3" opacity=".35"/>'
            f'<path d="M -6,-46 L -2,-52 L 2,-46 Z" fill="{g}"/>')
    fe = {'front': '<path d="M -12,-26 Q 0,-28.5 12,-26" fill="none" stroke="#9a6640" stroke-width="1" opacity=".7"/><path d="M -6,12 C -11,15 -12,20 -10,25 M 6,12 C 11,15 12,20 10,25" fill="none" stroke="#9a6640" stroke-width="1.1" opacity=".7"/>'}
    sp = '#e9e6e0'
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [
        (-20, 90, 4, '#7aa3b8'), (14, 130, 3, '#c98a6a'), (-10, 180, 5, '#8fb39a'), (24, 200, 3, '#7aa3b8'), (-28, 300, 4, '#c98a6a'),
        (20, 350, 5, '#8fb39a'), (-14, 410, 3, '#7aa3b8'), (30, 260, 2.5, '#c98a6a'), (-34, 140, 2.5, '#8fb39a')])
    return {
        'name': 'painter', 'face': 'round', 'skin': tone('#d8a072', '#e8b78b', '#bb8459', '#9e6a41'),
        'brow': '#7c7b82', 'browth': 3, 'lip': '#94523f', 'blusho': .3, 'wrinkles': True,
        'hair': {'front': hair}, 'face_extra': fe, 'default': {'mouth': 'smile', 'lid': .3, 'brow': (-2, 1)},
        'shirt': tone(sp, '#f6f4ef', '#c9c5bc'), 'pants': tone('#dcd8cf', '#ebe8e1', '#bdb8ad'),
        'shoes': tone('#5a5752', '#76726b', '#46433f'), 'shoe': 'sneaker', 'sleeve': 'short', 'sw': 48, 'cw': 44, 'belly': 14,
        'collar': {'front': '<path d="M -12,49 C -8,61 8,61 12,49" fill="none" stroke="#c9c5bc" stroke-width="4"/>'},
        'over': {'front': dots + (
            # paint roller in his hand
            '<rect x="51" y="240" width="5" height="40" fill="#c9c5bc"/><path d="M 53,280 L 53,292 L 76,292" fill="none" stroke="#9aa0aa" stroke-width="3"/>'
            '<rect x="66" y="286" width="34" height="14" rx="6" fill="#7aa3b8"/><rect x="66" y="286" width="34" height="5" rx="2.5" fill="#9cc0d2"/>')},
    }

def factory():  # ช่างไม้โรงงาน 40
    h = '#1a181d'
    hair = (f'<path d="M -34,-10 C -36,-42 -20,-56 0,-56 C 20,-56 36,-42 34,-10 L 32,-22 C 26,-34 14,-40 0,-40 C -14,-40 -26,-34 -32,-22 Z" fill="{h}"/>'
            f'<path d="M -32,-24 C -26,-46 -10,-53 2,-53 C -10,-48 -20,-38 -24,-28 Z" fill="#35333d"/>'
            # safety glasses pushed up
            f'<path d="M -28,-40 C -16,-46 16,-46 28,-40 L 26,-31 C 14,-36 -14,-36 -26,-31 Z" fill="#9ec3d6" fill-opacity=".55" stroke="#4a5462" stroke-width="1.4"/>')
    fe = {'front': '<path d="M -10,30 C -4,34 4,34 10,30" fill="none" stroke="#7d5232" stroke-width="1" opacity=".4"/>'}
    return {
        'name': 'factory', 'face': 'square', 'skin': tone('#cf9568', '#dfad82', '#b17a4f', '#935f38'),
        'brow': '#1a181d', 'browth': 3.6, 'lip': '#8a4b3d', 'blusho': .2,
        'hair': {'front': hair}, 'face_extra': fe, 'default': {'mouth': 'neutral', 'brow': (1.5, -1)},
        'shirt': tone('#6f727b', '#868a94', '#575a62'), 'pants': tone('#3d4048', '#50545e', '#2d2f35'),
        'shoes': tone('#3a3633', '#524c47', '#2a2725'), 'shoe': 'boot', 'sleeve': 'short', 'sw': 50, 'cw': 43,
        'collar': {'front': (
            '<path d="M -12,49 C -8,61 8,61 12,49" fill="none" stroke="#575a62" stroke-width="4"/>'
            # ear muffs round the neck
            '<path d="M -26,56 C -14,70 14,70 26,56" fill="none" stroke="#2c2e35" stroke-width="5"/><rect x="-34" y="50" width="14" height="20" rx="6" fill="#d36a3c"/><rect x="20" y="50" width="14" height="20" rx="6" fill="#b2562f"/>')},
        'over': {'front': (
            # canvas apron with pencils, sawdust
            '<path d="M -26,74 L 26,74 L 32,120 C 38,150 38,250 34,330 L -34,330 C -38,250 -38,150 -32,120 Z" fill="#6d5640"/>'
            '<path d="M -26,74 L -16,74 L -24,330 L -34,330 C -38,250 -38,150 -32,120 Z" fill="#7e6650"/><path d="M 18,74 L 26,74 L 32,120 C 38,150 38,250 34,330 L 24,330 Z" fill="#59452f"/>'
            '<path d="M -26,74 L -40,62 M 26,74 L 40,62" stroke="#59452f" stroke-width="4"/>'
            '<rect x="-24" y="180" width="48" height="34" fill="#59452f"/><rect x="-14" y="166" width="3" height="18" fill="#d9a04a"/><rect x="-8" y="170" width="3" height="14" fill="#c33c3c"/><rect x="8" y="164" width="8" height="18" rx="1" fill="#e9e4d8"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#e2c9a4" opacity=".8"/>' for x, y in [(-20, 120), (-6, 140), (12, 110), (20, 260), (-16, 290), (4, 240), (26, 150)]))},
    }

def clerk():  # พนักงานร้านวัสดุ 27
    h = '#1b1418'
    back = f'<path d="M 26,-40 C 44,-44 52,-20 44,10 C 40,24 34,30 30,32 C 36,14 36,-10 26,-26 Z" fill="{h}"/>'
    hair = (f'<path d="M -34,-4 C -38,-42 -20,-58 2,-58 C 24,-58 38,-42 34,-4 L 30,-18 C 26,-32 14,-38 2,-40 C -10,-36 -24,-28 -30,-14 Z" fill="{h}"/>'
            f'<path d="M -28,-44 C -18,-54 -4,-57 8,-55 C -4,-51 -14,-46 -20,-38 Z" fill="#3e3038"/>'
            f'<circle cx="28" cy="-36" r="4" fill="#3f7a5c"/>')
    return {
        'name': 'clerk', 'face': 'soft', 'skin': tone('#efc7a0', '#f9dbbc', '#dba680', '#c48c66'),
        'brow': '#2a1d1e', 'browth': 2.4, 'lip': '#b05e5e', 'blushc': '#e8847c', 'blusho': .36, 'crease': True, 'lashes': True,
        'hair': {'front_back': back, 'front': hair}, 'default': {'mouth': 'smile'},
        'shirt': tone('#2f5c49', '#3e7660', '#224436'), 'pants': tone('#2a2b31', '#3a3c44', '#1e1f24'),
        'shoes': tone('#2a2b31', '#3a3c44', '#1e1f24'), 'shoe': 'loafer', 'sleeve': 'short', 'sw': 40, 'cw': 34,
        'collar': {'front': '<path d="M -12,49 L -4,62 L 0,55 L 4,62 L 12,49 L 7,48 L 0,56 L -7,48 Z" fill="#224436"/><rect x="10" y="84" width="20" height="9" rx="2" fill="#eef0ec"/><rect x="12" y="87" width="12" height="2" fill="#8a948e"/>'},
        'over': {'front': '<rect x="-58" y="230" width="16" height="30" rx="4" fill="#3a3d46"/><rect x="-56" y="234" width="12" height="9" rx="1" fill="#7fc4a0"/><rect x="-54" y="260" width="8" height="10" fill="#2a2b31"/>'},
    }

def courier():  # คนขนส่ง 38
    h = '#17161b'
    hair = (f'<path d="M -36,-24 C -36,-54 -20,-64 0,-64 C 20,-64 36,-54 36,-24 Z" fill="#2d3a57"/>'
            f'<path d="M -36,-24 C -36,-54 -20,-64 -6,-64 C -18,-56 -24,-42 -25,-24 Z" fill="#3c4b6e"/>'
            f'<path d="M -40,-26 C -26,-32 26,-32 40,-26 C 42,-22 40,-18 36,-18 C 20,-23 -20,-23 -36,-18 C -40,-18 -42,-22 -40,-26 Z" fill="#212b40"/>'
            f'<path d="M -35,-20 L -34,-6 L -30,-18 Z M 35,-20 L 34,-6 L 30,-18 Z" fill="{h}"/>')
    stub = ''.join(f'<circle cx="{x}" cy="{y}" r=".8" fill="#4a3a36" opacity=".55"/>' for x, y in
                   [(-14, 26), (-10, 30), (-6, 33), (0, 34), (6, 33), (10, 30), (14, 26), (-12, 22), (12, 22), (-4, 36), (4, 36), (0, 31), (-8, 27), (8, 27)])
    return {
        'name': 'courier', 'face': 'square', 'skin': tone('#c08658', '#d29b6c', '#a26c42', '#87562f'),
        'brow': '#17161b', 'browth': 3.4, 'lip': '#80463a', 'blusho': .18,
        'hair': {'front': hair}, 'face_extra': {'front': stub}, 'default': {'mouth': 'flat', 'lid': .2},
        'shirt': tone('#25262c', '#36383f', '#18191d'), 'pants': tone('#4c5040', '#5f6450', '#3a3d31'),
        'shoes': tone('#2e2b29', '#45403c', '#211f1d'), 'shoe': 'boot', 'sleeve': 'short', 'sw': 49, 'cw': 42,
        'collar': {'front': '<path d="M -12,49 C -8,61 8,61 12,49" fill="none" stroke="#18191d" stroke-width="4"/>'},
        'over': {'front': (
            '<path d="M -40,64 L -12,52 L -6,140 L 6,140 L 12,52 L 40,64 L 42,226 L -42,226 Z" fill="#d9703a"/>'
            '<path d="M -40,64 L -26,58 L -28,226 L -42,226 Z" fill="#e8874f"/><path d="M 28,58 L 40,64 L 42,226 L 28,226 Z" fill="#b85a2c"/>'
            '<rect x="-42" y="150" width="84" height="8" fill="#d8dde4"/><rect x="-42" y="190" width="84" height="8" fill="#d8dde4"/>'
            # delivery slip on a clipboard in hand
            '<rect x="40" y="232" width="26" height="34" rx="2" fill="#5a4636"/><rect x="43" y="238" width="20" height="26" fill="#f1ede4"/><path d="M 46,244 L 60,244 M 46,249 L 60,249 M 46,254 L 56,254" stroke="#9aa0aa" stroke-width="1.2"/>')},
    }

SUP = [('ช่างไฟ', '45 ปี', 167, electrician, 'ผอม ใส่แว่นกรอบเหลี่ยม หนวดบาง พาดสายไฟสีส้มไว้บนไหล่ คาดซองเครื่องมือ'),
       ('ช่างสี', '52 ปี', 163, painter, 'ตัวกลม หัวล้านตรงกลาง ผมด้านข้างหงอก เสื้อกางเกงขาวเปื้อนสี ถือลูกกลิ้ง'),
       ('ช่างไม้โรงงาน', '40 ปี', 171, factory, 'ไหล่กว้าง แว่นเซฟตี้ดันไว้บนหัว ที่ครอบหูคล้องคอ ผ้ากันเปื้อนผ้าใบมีขี้เลื่อยเกาะ'),
       ('พนักงานร้านวัสดุ', '27 ปี', 158, clerk, 'มัดผมหางม้า เสื้อโปโลเขียวไม่มีโลโก้ ป้ายชื่อ ถือเครื่องสแกน'),
       ('คนขนส่ง', '38 ปี', 172, courier, 'หนวดเคราขึ้นครึ้ม หมวกแก๊ป เสื้อกั๊กสะท้อนแสง ถือใบส่งของ')]
