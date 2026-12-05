# Cast for "The Contractor Survival Guide". Colours and per-view hair/props.
H = '#15141a'

def tone(b, l, s, ss=None):
    return {'b': b, 'l': l, 's': s, 'ss': ss or s}

# ------------------------------------------------------------------ TAWAN
def _tawan_hair(hair='#15141a', hi='#3a3848', messy=False):
    front = (
        f'<path d="M -36,-4 C -41,-38 -30,-60 -6,-64 C 18,-67 38,-55 38,-28 L 36,-5 L 32,-16 L 31,-28 C 22,-40 6,-44 -10,-42 C -22,-38 -30,-28 -32,-16 Z" fill="{hair}"/>'
        f'<path d="M 15,-52 C 0,-52 -19,-43 -31,-21 L -24,-24 L -26,-13 L -16,-26 L -13,-16 L -6,-30 L 0,-22 L 4,-35 L 11,-30 Z" fill="{hair}"/>'
        f'<path d="M 15,-52 C 25,-50 34,-41 36,-26 L 30,-19 L 28,-31 L 24,-25 L 22,-39 Z" fill="{hair}"/>'
        f'<path d="M -27,-44 C -19,-56 -6,-61 7,-60 C -3,-56 -14,-50 -21,-40 Z" fill="{hi}"/>'
        f'<path d="M -6,-30 L -1,-46 L 0,-22 Z M -16,-26 L -10,-40 L -13,-16 Z" fill="{hi}" opacity=".7"/>'
        f'<path d="M 2,-62 C 8,-69 14,-70 18,-68 C 14,-66 12,-63 12,-60 Z" fill="{hair}"/>'
        f'<path d="M -36,-12 L -31,-13 L -31,3 Z" fill="{hair}"/><path d="M 36,-12 L 31,-13 L 31,3 Z" fill="{hair}"/>')
    if messy:
        front += (f'<path d="M -30,-50 L -44,-56 L -36,-44 Z M 26,-54 L 40,-62 L 34,-48 Z M 6,-64 L 4,-76 L 14,-66 Z M -14,-62 L -20,-72 L -8,-64 Z" fill="{hair}"/>'
                  f'<path d="M -2,-26 C 2,-18 4,-12 2,-6 L 0,-14 Z" fill="{hair}"/>')
    side = (
        f'<path d="M -6,-40 C -24,-40 -36,-30 -36,-12 C -36,0 -33,8 -28,12 L -22,10 L -18,0 C -16,-8 -14,-14 -8,-18 Z" fill="{hair}"/>'
        f'<path d="M 30,-20 C 33,-40 18,-57 -4,-59 C -26,-59 -40,-43 -37,-18 C -36,-6 -33,2 -27,6 L -23,-6 L -15,-12 C -8,-13 -2,-16 2,-22 C 12,-25 22,-24 30,-17 Z" fill="{hair}"/>'
        f'<path d="M 26,-24 C 34,-28 39,-24 38,-16 L 32,-18 L 33,-12 L 27,-16 Z" fill="{hair}"/>'
        f'<path d="M -24,-44 C -14,-54 0,-57 12,-54 C 2,-52 -10,-46 -16,-38 Z" fill="{hi}"/>'
        f'<path d="M 2,-22 L 6,-10 L 8,-23 Z" fill="{hair}"/>'
        f'<path d="M 6,-59 C 12,-66 18,-66 22,-63 C 18,-62 16,-60 15,-57 Z" fill="{hair}"/>')
    if messy:
        side += f'<path d="M -30,-46 L -44,-50 L -36,-38 Z M 0,-58 L -2,-70 L 8,-60 Z" fill="{hair}"/>'
    s34 = (
        f'<path d="M -35,-4 C -40,-38 -27,-61 -2,-64 C 22,-66 37,-52 34,-28 L 32,-9 L 29,-22 C 20,-40 4,-44 -10,-42 C -22,-38 -28,-28 -30,-16 Z" fill="{hair}"/>'
        f'<path d="M 19,-52 C 2,-52 -16,-43 -28,-21 L -21,-24 L -23,-13 L -13,-26 L -10,-16 L -3,-30 L 3,-22 L 7,-35 L 14,-30 Z" fill="{hair}"/>'
        f'<path d="M 19,-52 C 28,-50 34,-41 34,-28 L 30,-20 L 28,-32 L 25,-26 L 24,-39 Z" fill="{hair}"/>'
        f'<path d="M -25,-45 C -16,-57 -2,-61 11,-59 C 1,-56 -10,-50 -18,-41 Z" fill="{hi}"/>'
        f'<path d="M -3,-30 L 2,-46 L 3,-22 Z" fill="{hi}" opacity=".7"/>'
        f'<path d="M 6,-62 C 12,-69 18,-70 22,-67 C 18,-66 16,-63 16,-60 Z" fill="{hair}"/>'
        f'<path d="M -34,-12 L -29,-13 L -29,3 Z" fill="{hair}"/>')
    if messy:
        s34 += f'<path d="M -28,-50 L -42,-56 L -34,-44 Z M 26,-56 L 38,-64 L 32,-50 Z M 8,-64 L 6,-76 L 16,-66 Z" fill="{hair}"/>'
    return {'front': front, 'side': side, '34': s34}

TAWAN_SKIN = tone('#f2cda6', '#fbe0c4', '#deaa83', '#c78e68')

def _tawan_props(bag=True, tape=True, phone=True):
    strap = '#2a2e38'
    B = {'front': (
        f'<path d="M -30,54 L -22,52 L 44,214 L 36,218 Z" fill="{strap}"/>'
        f'<path d="M -30,54 L -26,53 L 40,216 L 36,218 Z" fill="#3a3f4c"/>'
        f'<rect x="40" y="188" width="10" height="30" rx="2" fill="#e8edf3"/><rect x="47" y="182" width="9" height="34" rx="2" fill="#a9bad2"/>'
        f'<circle cx="45" cy="188" r="5" fill="#dce3ec"/><circle cx="51.5" cy="182" r="4.5" fill="#8fa3c0"/>'
        f'<path d="M 26,206 L 70,206 L 72,262 L 24,262 Z" fill="#3a3f4d"/>'
        f'<path d="M 26,206 L 70,206 L 70,236 L 26,236 Z" fill="#4a5164"/>'
        f'<path d="M 26,206 L 34,206 L 34,236 L 26,236 Z" fill="#5a6278"/>'
        f'<rect x="44" y="230" width="9" height="10" rx="1.5" fill="#8b93a6"/>'
        f'<path d="M 26,262 L 72,262 L 72,264 L 24,264 Z" fill="#23262f"/>'),
      'side': (
        f'<path d="M -10,52 L -4,50 L 26,206 L 20,208 Z" fill="{strap}"/>'
        f'<path d="M -30,198 L -14,198 L -12,256 L -30,256 Z" fill="#3a3f4d"/><path d="M -30,198 L -24,198 L -24,256 L -30,256 Z" fill="#2c303b"/>'
        f'<rect x="-28" y="180" width="8" height="22" rx="2" fill="#e8edf3"/>'),
      '34': (
        f'<path d="M -34,58 L -26,55 L 34,214 L 26,218 Z" fill="{strap}"/>'
        f'<path d="M -34,58 L -30,57 L 30,216 L 26,218 Z" fill="#3a3f4c"/>'
        f'<rect x="34" y="186" width="9" height="30" rx="2" fill="#e8edf3"/><circle cx="38.5" cy="186" r="4.5" fill="#dce3ec"/>'
        f'<path d="M 20,206 L 52,206 L 52,262 L 18,262 Z" fill="#3a3f4d"/><path d="M 20,206 L 52,206 L 52,236 L 20,236 Z" fill="#4a5164"/>'
        f'<path d="M 20,206 L 27,206 L 27,236 L 20,236 Z" fill="#5a6278"/><rect x="34" y="230" width="8" height="10" rx="1.5" fill="#8b93a6"/>')}
    TP = {'front': ('<rect x="-36" y="238" width="18" height="18" rx="5" fill="#363944"/><rect x="-36" y="238" width="18" height="6" rx="3" fill="#cf5a43"/>'
                    '<rect x="-34" y="253" width="8" height="4" fill="#e9e4d8"/><circle cx="-27" cy="248" r="3" fill="#4a4e5c"/>'),
          'side': '<rect x="-18" y="238" width="14" height="18" rx="5" fill="#363944"/><rect x="-18" y="238" width="14" height="6" rx="3" fill="#cf5a43"/>',
          '34': ('<rect x="-34" y="238" width="17" height="18" rx="5" fill="#363944"/><rect x="-34" y="238" width="17" height="6" rx="3" fill="#cf5a43"/>'
                 '<rect x="-32" y="253" width="8" height="4" fill="#e9e4d8"/>')}
    PH = {'front': ('<rect x="-60" y="248" width="13" height="24" rx="2.5" fill="#1b1d25"/><rect x="-58.5" y="250" width="10" height="20" rx="1.5" fill="#33405e"/>'
                    '<path d="M -58.5,250 L -52,250 L -58.5,262 Z" fill="#53628a" opacity=".6"/>'),
          'side': '<rect x="-2" y="248" width="12" height="22" rx="2.5" fill="#1b1d25"/><rect x="7" y="250" width="2.5" height="18" fill="#33405e"/>',
          '34': '<rect x="-60" y="248" width="13" height="24" rx="2.5" fill="#1b1d25"/><rect x="-58.5" y="250" width="10" height="20" rx="1.5" fill="#33405e"/>'}
    out = {}
    for v in ('front', 'side', '34'):
        out[v] = (B[v] if bag else '') + (TP[v] if tape else '') + (PH[v] if phone else '')
    return out

def _crew(col, view, w=12):
    if view == 'front':
        return f'<path d="M -{w},49 C -8,61 8,61 {w},49" fill="none" stroke="{col}" stroke-width="4"/>'
    if view == '34':
        return f'<path d="M -{w-2},49 C -6,61 10,61 {w+2},50" fill="none" stroke="{col}" stroke-width="4"/>'
    return f'<path d="M -8,50 C 0,56 8,56 12,51" fill="none" stroke="{col}" stroke-width="4"/>'

def tawan(state='early', bag=True, tape=True, phone=True):
    messy = state == 'chaos'
    c = {
        'name': 'tawan', 'face': 'oval', 'skin': TAWAN_SKIN,
        'lid': '#1a1416', 'iris': '#3b2418', 'brow': '#1c1718', 'browth': 3.3,
        'lip': '#b06a5a', 'blushc': '#e48a76', 'blusho': .26, 'crease': True,
        'hair': _tawan_hair(messy=messy),
        'shirt': tone('#26282f', '#383b46', '#18191f'),
        'pants': tone('#857c6c', '#9d9483', '#675f52'),
        'shoes': tone('#eeebe4', '#ffffff', '#d3cec4'),
        'shoe': 'sneaker', 'sleeve': 'short', 'sw': 48, 'cw': 41,
        'default': {'mouth': 'smile'},
        'over': _tawan_props(bag, tape, phone),
        'collar': {v: _crew('#121318', v) for v in ('front', 'side', '34')},
        # small chest emblem: a set-square, his own little mark
        'torso_extra': '<path d="M -28,84 L -14,84 L -28,98 Z" fill="none" stroke="#8d93a8" stroke-width="2"/>',
        'torso_extra_34': '<path d="M -26,84 L -14,84 L -26,97 Z" fill="none" stroke="#8d93a8" stroke-width="2"/>',
    }
    if state == 'chaos':
        c['default'] = {'mouth': 'flat', 'lid': .45, 'bags': True, 'brow': (2, 2)}
        c['face_extra'] = {'front': '<path d="M 8,-30 L 14,-28" stroke="#c78e68" stroke-width="1"/>'}
    if state == 'pro':
        c['default'] = {'mouth': 'proud', 'lid': .18}
    return c

# ------------------------------------------------------------------ SOMCHAI 58
def _somchai_hair():
    g, d, w = '#5b5a61', '#3a393f', '#b9b8bf'
    front = (
        f'<path d="M -35,-8 C -38,-40 -24,-58 0,-59 C 24,-58 38,-40 35,-8 L 32,-16 L 31,-26 C 22,-38 8,-42 0,-42 C -10,-42 -24,-38 -31,-26 L -32,-16 Z" fill="{d}"/>'
        f'<path d="M -31,-27 C -26,-45 -12,-52 2,-52 C 18,-52 28,-44 31,-30 C 24,-39 10,-44 0,-43 C -12,-43 -24,-38 -31,-27 Z" fill="{g}"/>'
        f'<path d="M -22,-50 L -16,-56 L -12,-50 L -6,-57 L -2,-50 L 4,-58 L 8,-50 L 14,-56 L 16,-49 Z" fill="{w}" opacity=".7"/>'
        f'<path d="M -35,-8 L -32,-16 L -31,-26 L -36,-20 Z" fill="{w}"/><path d="M 35,-8 L 32,-16 L 31,-26 L 36,-20 Z" fill="{g}"/>'
        f'<path d="M -24,-48 C -16,-56 -4,-58 6,-57 C -4,-54 -12,-50 -18,-44 Z" fill="{w}"/>')
    side = (
        f'<path d="M 28,-26 C 26,-44 12,-54 -6,-54 C -26,-54 -38,-40 -36,-18 C -35,-6 -32,4 -28,10 L -22,8 L -18,-2 C -16,-10 -12,-16 -6,-20 C 4,-26 14,-28 28,-26 Z" fill="{d}"/>'
        f'<path d="M 26,-30 C 22,-44 8,-50 -6,-50 C -20,-50 -30,-42 -34,-30 C -24,-38 -8,-40 6,-36 Z" fill="{g}"/>'
        f'<path d="M -30,-16 C -30,-8 -28,-2 -26,2 L -22,-8 Z" fill="{w}"/>'
        f'<path d="M -16,-48 L -10,-54 L -6,-48 L 0,-55 L 4,-48 L 10,-53 L 12,-46 Z" fill="{w}" opacity=".7"/>'
        # pencil behind the ear
        f'<path d="M -22,-12 L 10,-20 L 11,-17 L -21,-9 Z" fill="#d9a04a"/><path d="M 10,-20 L 15,-19 L 11,-17 Z" fill="#3a2e26"/><path d="M -22,-12 L -18,-13 L -17,-10 L -21,-9 Z" fill="#c4c2bc"/>')
    s34 = (
        f'<path d="M -34,-8 C -37,-40 -22,-58 2,-59 C 24,-58 36,-40 32,-10 L 30,-18 L 29,-28 C 20,-39 8,-42 0,-42 C -10,-42 -22,-38 -29,-27 L -30,-16 Z" fill="{d}"/>'
        f'<path d="M -29,-28 C -24,-45 -10,-52 4,-52 C 18,-52 27,-44 29,-31 C 22,-39 10,-44 0,-43 C -12,-43 -22,-38 -29,-28 Z" fill="{g}"/>'
        f'<path d="M -20,-50 L -14,-56 L -10,-50 L -4,-57 L 0,-50 L 6,-58 L 10,-50 L 16,-56 L 18,-49 Z" fill="{w}" opacity=".7"/>'
        f'<path d="M -34,-8 L -30,-16 L -29,-26 L -35,-20 Z" fill="{w}"/>'
        f'<path d="M -22,-48 C -14,-56 -2,-58 8,-57 C -2,-54 -10,-50 -16,-44 Z" fill="{w}"/>')
    return {'front': front, 'side': side, '34': s34}

def _somchai_face_extra():
    s = '#96633f'
    f = (f'<path d="M -14,-24 Q 0,-26.5 14,-24 M -10,-29 Q 0,-31 10,-29" fill="none" stroke="{s}" stroke-width="1" opacity=".75"/>'
         f'<path d="M -6,12 C -11,15 -12,20 -10,25 M 6,12 C 11,15 12,20 10,25" fill="none" stroke="{s}" stroke-width="1.2" opacity=".8"/>'
         # thin salt-and-pepper moustache
         f'<path d="M -10,19 C -6,16.5 -2,17 0,18.2 C 2,17 6,16.5 10,19 C 6,19.6 3,20.2 0,19.6 C -3,20.2 -6,19.6 -10,19 Z" fill="#4a4950"/>'
         f'<path d="M -6,18.6 L -3,18.4 M 3,18.4 L 6,18.6" stroke="#b9b8bf" stroke-width=".8"/>')
    s34 = (f'<path d="M -12,-24 Q 2,-26.5 18,-24 M -8,-29 Q 3,-31 14,-29" fill="none" stroke="{s}" stroke-width="1" opacity=".75"/>'
           f'<path d="M 2,12 C -3,15 -4,20 -2,25 M 16,12 C 19,15 19,20 17,24" fill="none" stroke="{s}" stroke-width="1.2" opacity=".8"/>'
           f'<path d="M -1,19 C 3,16.5 6,17 8,18.2 C 10,17 13,16.5 16,19 C 13,19.6 10,20.2 8,19.6 C 5,20.2 2,19.6 -1,19 Z" fill="#4a4950"/>')
    side = (f'<path d="M 14,-24 Q 22,-25 28,-23" fill="none" stroke="{s}" stroke-width="1" opacity=".75"/>'
            f'<path d="M 22,12 C 18,15 18,20 20,24" fill="none" stroke="{s}" stroke-width="1.2" opacity=".8"/>'
            f'<path d="M 22,19 C 26,17 30,17.6 32,19 C 28,20.4 25,20.4 22,19 Z" fill="#4a4950"/>')
    return {'front': f, '34': s34, 'side': side}

def _pakhaoma(view):
    # chequered loincloth towel round the neck, a very Thai site detail
    pat = 'url(#pkm)'
    if view == 'front':
        return (f'<path d="M -22,46 C -10,60 10,60 22,46 L 28,54 C 14,70 -14,70 -28,54 Z" fill="{pat}"/>'
                f'<path d="M 14,60 L 26,56 L 30,120 L 18,122 Z" fill="{pat}"/><path d="M 18,122 L 30,120 L 31,126 L 19,128 Z" fill="#6d3b48"/>'
                f'<path d="M 22,58 L 28,56 L 30,120 L 26,121 Z" fill="#000" opacity=".18"/>')
    if view == '34':
        return (f'<path d="M -20,46 C -8,60 12,60 24,47 L 30,55 C 16,70 -12,70 -26,54 Z" fill="{pat}"/>'
                f'<path d="M 16,60 L 26,57 L 28,118 L 18,120 Z" fill="{pat}"/><path d="M 22,58 L 26,57 L 28,118 L 24,119 Z" fill="#000" opacity=".2"/>')
    return (f'<path d="M -14,46 C -6,56 10,58 16,48 L 22,56 C 12,68 -8,66 -18,56 Z" fill="{pat}"/>'
            f'<path d="M 10,58 L 20,56 L 24,112 L 14,114 Z" fill="{pat}"/>')

def somchai():
    return {
        'name': 'somchai', 'face': 'square', 'skin': tone('#cf9667', '#dfad80', '#b07a50', '#93603d'),
        'lid': '#1d1614', 'iris': '#3a2418', 'brow': '#4b4a50', 'browth': 3.4,
        'lip': '#8f5446', 'blushc': '#c9705e', 'blusho': .22, 'wrinkles': True,
        'hair': _somchai_hair(), 'face_extra': _somchai_face_extra(),
        'shirt': tone('#5b6f86', '#7389a0', '#45546a'),
        'pants': tone('#55493f', '#6a5d51', '#40362e'),
        'shoes': tone('#3b302a', '#54463d', '#2b231f'),
        'shoe': 'boot', 'sleeve': 'rolled', 'sw': 49, 'cw': 43, 'belly': 7, 'neck': 10,
        'default': {'mouth': 'smile', 'lid': .3, 'brow': (-1, 1.5)},
        'collar': {
            'front': '<path d="M -12,49 L -4,64 L 0,56 L 4,64 L 12,49" fill="#45546a"/><path d="M 0,58 L 0,232" stroke="#45546a" stroke-width="1.2"/><circle cx="0" cy="80" r="1.6" fill="#c8ccd4"/><circle cx="0" cy="120" r="1.6" fill="#c8ccd4"/><circle cx="0" cy="160" r="1.6" fill="#c8ccd4"/><circle cx="0" cy="200" r="1.6" fill="#c8ccd4"/><rect x="-32" y="92" width="18" height="18" fill="#6a7f96"/><rect x="-32" y="92" width="18" height="4" fill="#45546a"/>',
            '34': '<path d="M 6,62 L 6,232" stroke="#45546a" stroke-width="1.2"/><circle cx="6" cy="120" r="1.6" fill="#c8ccd4"/><circle cx="6" cy="160" r="1.6" fill="#c8ccd4"/><circle cx="6" cy="200" r="1.6" fill="#c8ccd4"/><rect x="-28" y="92" width="16" height="18" fill="#6a7f96"/><rect x="-28" y="92" width="16" height="4" fill="#45546a"/>',
            'side': '',
        },
        'over': {v: _pakhaoma(v) for v in ('front', 'side', '34')},
        'legs_extra': '<rect x="-48" y="300" width="12" height="40" rx="2" fill="#4a3f36"/><rect x="36" y="300" width="12" height="40" rx="2" fill="#352d26"/>',
    }

# ------------------------------------------------------------------ EK 35
def _ek_hair():
    cap, capl, caps = '#2c2f36', '#41454f', '#1e2026'
    front = (
        f'<path d="M -35,-10 C -36,-36 -24,-50 0,-51 C 24,-50 36,-36 35,-10 L 33,-18 C 30,-30 20,-38 0,-38 C -20,-38 -30,-30 -33,-18 Z" fill="#17161b"/>'
        f'<path d="M -36,-28 C -36,-54 -20,-64 0,-64 C 20,-64 36,-54 36,-28 C 28,-36 16,-38 0,-38 C -16,-38 -28,-36 -36,-28 Z" fill="{cap}"/>'
        f'<path d="M -36,-28 C -36,-54 -20,-64 -6,-64 C -18,-56 -24,-44 -26,-34 Z" fill="{capl}"/>'
        f'<path d="M 18,-60 C 28,-54 34,-44 36,-28 C 32,-31 30,-32 26,-34 C 26,-44 24,-52 18,-60 Z" fill="{caps}"/>'
        f'<rect x="-9" y="-44" width="18" height="7" rx="2" fill="{caps}"/><rect x="-6" y="-42" width="12" height="3" rx="1" fill="#6c7280"/>'
        f'<circle cx="0" cy="-64" r="2.6" fill="{caps}"/>')
    side = (
        f'<path d="M 28,-26 C 26,-44 12,-54 -6,-54 C -26,-54 -38,-40 -36,-18 C -35,-6 -32,0 -28,4 L -22,-10 L -12,-16 C 0,-20 14,-26 28,-26 Z" fill="#17161b"/>'
        f'<path d="M 30,-28 C 30,-52 16,-64 -4,-64 C -24,-64 -38,-50 -38,-30 C -24,-34 10,-34 30,-28 Z" fill="{cap}"/>'
        f'<path d="M 26,-48 C 18,-58 6,-62 -6,-62 C 8,-56 16,-48 18,-38 Z" fill="{caps}"/>'
        # brim pointing backwards
        f'<path d="M -34,-32 L -58,-28 C -60,-26 -58,-23 -54,-23 L -32,-26 Z" fill="{caps}"/>')
    s34 = (
        f'<path d="M -34,-10 C -35,-36 -22,-50 2,-51 C 24,-50 34,-36 33,-10 L 31,-18 C 28,-30 18,-38 0,-38 C -18,-38 -28,-30 -31,-18 Z" fill="#17161b"/>'
        f'<path d="M -35,-28 C -35,-54 -18,-64 2,-64 C 22,-64 34,-54 34,-28 C 26,-36 14,-38 0,-38 C -14,-38 -26,-36 -35,-28 Z" fill="{cap}"/>'
        f'<path d="M -35,-28 C -35,-54 -18,-64 -4,-64 C -16,-56 -22,-44 -24,-34 Z" fill="{capl}"/>'
        f'<rect x="-3" y="-44" width="17" height="7" rx="2" fill="{caps}"/><rect x="0" y="-42" width="11" height="3" rx="1" fill="#6c7280"/>'
        f'<path d="M 34,-34 L 44,-30 C 46,-28 45,-25 42,-25 L 33,-27 Z" fill="{caps}"/>')
    return {'front': front, 'side': side, '34': s34}

def ek():
    fe = {
        'front': '<path d="M -3,34 Q 0,37 3,34 L 2,38 L -2,38 Z" fill="#2a2024"/>',
        '34': '<path d="M 5,34 Q 8,37 11,34 L 10,38 L 6,38 Z" fill="#2a2024"/>',
        'side': '<path d="M 20,36 L 26,35 L 24,39 Z" fill="#2a2024"/>',
    }
    return {
        'name': 'ek', 'face': 'round', 'skin': tone('#dba278', '#eab991', '#c0855f', '#a46c4a'),
        'lid': '#1b1414', 'iris': '#3a2418', 'brow': '#18141a', 'browth': 3.8,
        'lip': '#985446', 'blushc': '#d6735f', 'blusho': .34,
        'hair': _ek_hair(), 'face_extra': fe,
        'shirt': tone('#2f6b67', '#3f837e', '#22504d'),
        'pants': tone('#6e6b62', '#85827a', '#55534c'),
        'shoes': tone('#26272c', '#3a3b42', '#1b1c20'),
        'shoe': 'sandal', 'pantslen': 'shorts', 'sleeve': 'short', 'sw': 50, 'cw': 45, 'belly': 12, 'neck': 11,
        'default': {'mouth': 'grin', 'brow': (-2, 0)},
        'collar': {
            'front': '<path d="M -14,49 L -6,62 L 0,54 L 6,62 L 14,49 L 8,48 L 0,56 L -8,48 Z" fill="#22504d"/><rect x="-2" y="58" width="4" height="26" fill="#22504d"/><circle cx="0" cy="66" r="1.5" fill="#d9e2df"/><circle cx="0" cy="76" r="1.5" fill="#d9e2df"/>',
            '34': '<path d="M -10,49 L -2,62 L 4,54 L 10,62 L 18,50 L 12,48 L 4,56 L -4,48 Z" fill="#22504d"/><rect x="2" y="58" width="4" height="26" fill="#22504d"/>',
            'side': '<path d="M -6,48 L 6,56 L 12,49 Z" fill="#22504d"/>',
        },
        'over': {
            # phone, always in his hand
            'front': '<rect x="-64" y="242" width="13" height="25" rx="2.5" fill="#d8d3cc"/><rect x="-62.5" y="244" width="10" height="21" rx="1.5" fill="#22314e"/><rect x="-62.5" y="244" width="10" height="4" fill="#3fa06a"/>',
            '34': '<rect x="-62" y="242" width="13" height="25" rx="2.5" fill="#d8d3cc"/><rect x="-60.5" y="244" width="10" height="21" rx="1.5" fill="#22314e"/>',
            'side': '<rect x="-3" y="246" width="13" height="24" rx="2.5" fill="#d8d3cc"/>',
        },
        'torso_extra': '<rect x="-24" y="226" width="48" height="8" fill="#22504d" opacity=".5"/><rect x="16" y="90" width="14" height="4" rx="1" fill="#e2e6e4" opacity=".55"/>',
    }

# ------------------------------------------------------------------ YOUNG WORKER ~29
def _young_hair():
    hair, cap, capl, caps = '#1a1719', '#4b5442', '#5e6a53', '#383f31'
    front = (
        # longer hair poking out under the cap
        f'<path d="M -36,-30 L -38,10 L -32,4 L -33,16 L -28,-4 Z" fill="{hair}"/><path d="M 36,-30 L 38,10 L 32,4 L 33,16 L 28,-4 Z" fill="{hair}"/>'
        f'<path d="M -30,-22 L -18,-30 L -20,-16 L -10,-28 L -10,-18 L -2,-28 Z" fill="{hair}"/>'
        f'<path d="M -37,-26 C -37,-56 -20,-66 0,-66 C 20,-66 37,-56 37,-26 Z" fill="{cap}"/>'
        f'<path d="M -37,-26 C -37,-56 -20,-66 -6,-66 C -18,-58 -24,-44 -25,-26 Z" fill="{capl}"/>'
        f'<path d="M 20,-62 C 30,-54 37,-42 37,-26 L 29,-26 C 29,-42 26,-54 20,-62 Z" fill="{caps}"/>'
        # brim forward
        f'<path d="M -40,-28 C -26,-34 26,-34 40,-28 C 42,-24 40,-20 36,-20 C 20,-25 -20,-25 -36,-20 C -40,-20 -42,-24 -40,-28 Z" fill="{caps}"/>'
        f'<path d="M -40,-28 C -26,-34 -6,-35 6,-34 C -10,-31 -26,-28 -36,-23 C -40,-23 -41,-26 -40,-28 Z" fill="{capl}"/>'
        f'<circle cx="0" cy="-66" r="2.4" fill="{caps}"/><rect x="-7" y="-50" width="14" height="10" rx="2" fill="#c9c4b6" opacity=".85"/>')
    side = (
        f'<path d="M 24,-26 C 20,-36 8,-44 -8,-44 C -26,-44 -38,-32 -38,-14 C -38,2 -32,12 -26,18 L -22,6 L -18,12 L -16,-2 L -10,-6 L -6,-18 C 4,-22 14,-24 24,-26 Z" fill="{hair}"/>'
        f'<path d="M 28,-28 C 28,-54 14,-66 -6,-66 C -26,-66 -40,-52 -38,-28 Z" fill="{cap}"/>'
        f'<path d="M 18,-58 C 10,-64 0,-66 -8,-66 C 4,-60 10,-50 12,-40 Z" fill="{caps}"/>'
        f'<path d="M 24,-30 L 52,-26 C 54,-24 52,-20 48,-20 L 22,-23 Z" fill="{caps}"/>')
    s34 = (
        f'<path d="M -35,-30 L -37,10 L -31,4 L -32,16 L -27,-4 Z" fill="{hair}"/>'
        f'<path d="M -28,-22 L -16,-30 L -18,-16 L -8,-28 L -8,-18 L 0,-28 Z" fill="{hair}"/>'
        f'<path d="M -36,-26 C -36,-56 -18,-66 2,-66 C 22,-66 35,-56 35,-26 Z" fill="{cap}"/>'
        f'<path d="M -36,-26 C -36,-56 -18,-66 -4,-66 C -16,-58 -22,-44 -23,-26 Z" fill="{capl}"/>'
        f'<path d="M -34,-28 C -18,-34 30,-36 46,-27 C 48,-23 46,-19 42,-19 C 26,-24 -18,-25 -30,-21 C -34,-21 -36,-25 -34,-28 Z" fill="{caps}"/>'
        f'<rect x="-1" y="-50" width="13" height="10" rx="2" fill="#c9c4b6" opacity=".85"/>')
    return {'front': front, 'side': side, '34': s34}

def young():
    fe = {
        'front': '<circle cx="-35" cy="4" r="2.6" fill="#f2f2f2"/><path d="M -12,32 C -6,35 6,35 12,32" fill="none" stroke="#2a2024" stroke-width="1" opacity=".35"/>',
        '34': '<circle cx="-32" cy="4" r="2.6" fill="#f2f2f2"/>',
        'side': '<circle cx="-5" cy="2" r="2.6" fill="#f2f2f2"/>',
    }
    return {
        'name': 'young', 'face': 'long', 'skin': tone('#b98056', '#cc966b', '#9c6643', '#82522f'),
        'lid': '#191212', 'iris': '#2e1d16', 'brow': '#191519', 'browth': 2.8,
        'lip': '#7e4436', 'blushc': '#c46a55', 'blusho': .22,
        'hair': _young_hair(), 'face_extra': fe,
        'shirt': tone('#b4b8c0', '#cdd1d8', '#8f949e'),
        'pants': tone('#56698a', '#6c80a0', '#43536f'),
        'shoes': tone('#8b6a4b', '#a5835f', '#6c5038'),
        'shoe': 'boot', 'sleeve': 'long', 'sw': 46, 'cw': 38, 'neck': 8,
        'default': {'mouth': 'smirk', 'lid': .25},
        'collar': {
            # neck gaiter pulled down
            'front': '<path d="M -15,44 L 15,44 L 17,62 C 6,66 -6,66 -17,62 Z" fill="#3a3d45"/><path d="M -15,44 L -8,44 L -9,64 L -17,62 Z" fill="#4c505a"/>',
            '34': '<path d="M -12,44 L 18,44 L 20,62 C 8,66 -4,66 -14,62 Z" fill="#3a3d45"/>',
            'side': '<path d="M -12,42 L 12,46 L 14,62 L -14,62 Z" fill="#3a3d45"/>',
        },
        'legs_extra': '<circle cx="-30" cy="320" r="3" fill="#e6e2d8" opacity=".7"/><circle cx="-22" cy="352" r="2" fill="#e6e2d8" opacity=".7"/><circle cx="26" cy="300" r="2.4" fill="#d9d4c8" opacity=".6"/><circle cx="18" cy="380" r="3" fill="#d9d4c8" opacity=".5"/>',
        'torso_extra': '<path d="M -36,230 L 36,230" stroke="#8f949e" stroke-width="2"/><rect x="-30" y="226" width="60" height="8" fill="#3b3f47"/><rect x="-6" y="226" width="12" height="8" fill="#9a9ea6"/>',
    }

# ------------------------------------------------------------------ CLIENT ~40
def _client_hair():
    h, hi = '#2a1d1e', '#4b3536'
    back = f'<path d="M -38,-10 C -42,-44 -22,-60 0,-60 C 22,-60 42,-44 38,-10 L 42,54 C 38,60 28,62 22,56 L -22,56 C -28,62 -38,60 -42,54 Z" fill="{h}"/>'
    front = (
        f'<path d="M -38,-6 C -40,-42 -22,-60 2,-60 C 26,-60 40,-42 38,-6 L 38,46 L 31,54 L 28,10 C 28,-12 22,-30 10,-40 C -6,-32 -22,-20 -30,-6 L -32,46 L -40,54 Z" fill="{h}"/>'
        f'<path d="M 10,-40 C -6,-34 -22,-22 -31,-4 L -26,-10 C -18,-24 -4,-34 10,-40 Z" fill="{hi}"/>'
        f'<path d="M -30,-48 C -20,-58 -6,-60 6,-58 C -6,-54 -18,-48 -24,-40 Z" fill="{hi}"/>'
        # tucked behind the right ear, gold stud
        f'<circle cx="34" cy="10" r="2" fill="#d8b46a"/>'
        f'<circle cx="-34" cy="10" r="2" fill="#e4c47e"/>')
    side_back = f'<path d="M -36,-14 C -40,-42 -18,-58 4,-56 C 22,-54 30,-40 30,-26 L 6,-28 C -6,-20 -10,-6 -8,14 L -10,52 C -20,60 -34,58 -40,50 Z" fill="{h}"/>'
    side = (f'<path d="M 30,-24 C 32,-46 16,-60 -4,-60 C -26,-60 -42,-44 -42,-16 L -42,50 C -36,58 -20,58 -14,52 L -15,14 C -18,2 -16,-10 -10,-17 C 2,-27 18,-28 30,-24 Z" fill="{h}"/>'
            f'<path d="M -42,-10 L -42,50 C -38,54 -34,55 -30,54 L -34,0 Z" fill="#3b2a2b"/>'
            f'<path d="M -24,-48 C -14,-56 0,-58 12,-55 C 2,-52 -10,-48 -16,-40 Z" fill="{hi}"/>'
            f'<circle cx="-6" cy="12" r="2" fill="#e4c47e"/>')
    b34 = f'<path d="M -38,-10 C -42,-44 -20,-60 2,-60 C 24,-60 38,-44 35,-10 L 38,52 C 32,60 24,60 20,54 L -22,56 C -28,62 -40,60 -42,52 Z" fill="{h}"/>'
    s34 = (f'<path d="M -37,-6 C -39,-42 -20,-60 4,-60 C 26,-60 37,-42 34,-6 L 35,44 L 29,52 L 27,8 C 27,-12 22,-30 14,-40 C -2,-32 -18,-20 -28,-6 L -31,46 L -38,54 Z" fill="{h}"/>'
           f'<path d="M 14,-40 C -2,-34 -18,-22 -29,-4 L -24,-10 C -14,-24 0,-34 14,-40 Z" fill="{hi}"/>'
           f'<path d="M -28,-48 C -18,-58 -4,-60 8,-58 C -4,-54 -16,-48 -22,-40 Z" fill="{hi}"/>'
           f'<circle cx="-30" cy="10" r="2" fill="#e4c47e"/>')
    return {'front_back': back, 'front': front, 'side_back': side_back, 'side': side, '34_back': b34, '34': s34}

def client():
    return {
        'name': 'client', 'face': 'soft', 'skin': tone('#f4d6be', '#fde6d4', '#e2b597', '#cc9a7c'),
        'lid': '#1a1216', 'iris': '#3b241c', 'brow': '#2a1d1e', 'browth': 2.4,
        'lip': '#a8565c', 'blushc': '#e88a84', 'blusho': .32, 'crease': True, 'lashes': True,
        'hair': _client_hair(),
        'shirt': tone('#ece7de', '#f8f5ef', '#cfc8bc'),
        'pants': tone('#4a4d57', '#5d616d', '#383a42'),
        'shoes': tone('#c7a48a', '#d9bba3', '#a8866d'),
        'shoe': 'loafer', 'sleeve': 'three', 'sw': 44, 'cw': 36, 'neck': 9,
        'default': {'mouth': 'smile', 'brow': (-1, 0)},
        'collar': {
            'front': '<path d="M -11,49 L 0,66 L 11,49 L 14,51 L 0,72 L -14,51 Z" fill="#cfc8bc"/><path d="M -10,49 L 0,64 L 10,49 Z" fill="#f4d6be"/><path d="M -5,60 Q 0,66 5,60" fill="none" stroke="#d8b46a" stroke-width="1.2"/>',
            '34': '<path d="M -8,49 L 3,66 L 14,50 L 17,52 L 3,72 L -11,51 Z" fill="#cfc8bc"/><path d="M -7,49 L 3,64 L 13,50 Z" fill="#f4d6be"/>',
            'side': '<path d="M -4,50 L 10,62 L 14,52 Z" fill="#f4d6be"/>',
        },
        'over': {
            # tablet held at her side, watch
            'front': '<rect x="-48" y="222" width="14" height="6" rx="1" fill="#c8ccd4"/><path d="M 34,238 L 66,232 L 70,290 L 38,296 Z" fill="#2b2e38"/><path d="M 37,240 L 64,235 L 67,286 L 40,291 Z" fill="#4a6a8a"/><path d="M 37,240 L 52,237 L 40,262 Z" fill="#7d99b8" opacity=".5"/>',
            '34': '<rect x="-55" y="222" width="14" height="6" rx="1" fill="#c8ccd4"/><path d="M 22,236 L 48,232 L 50,288 L 24,292 Z" fill="#2b2e38"/>',
            'side': '<path d="M -4,236 L 16,234 L 18,292 L -2,294 Z" fill="#2b2e38"/><path d="M 14,236 L 16,236 L 18,292 L 16,292 Z" fill="#4a6a8a"/>',
        },
        'hem': 232,
        'torso_extra': '<path d="M -35,226 L 35,226 L 36,232 L -36,232 Z" fill="#cfc8bc" opacity=".5"/>',
    }

# ------------------------------------------------------------------ FATHER ~56
def _father_hair():
    g, d, w = '#4a4950', '#2a292f', '#a9a8b0'
    front = (
        # receding hairline: high forehead, grey at the temples
        f'<path d="M -35,-6 C -38,-40 -24,-58 0,-58 C 24,-58 38,-40 35,-6 L 32,-18 L 30,-32 C 22,-42 14,-46 6,-46 C 2,-42 -2,-42 -6,-46 C -14,-46 -22,-42 -30,-32 L -32,-18 Z" fill="{d}"/>'
        f'<path d="M -30,-32 C -26,-48 -12,-55 0,-56 C -10,-52 -18,-46 -22,-40 Z" fill="{g}"/>'
        f'<path d="M -35,-6 L -32,-18 L -30,-32 L -36,-24 Z M 35,-6 L 32,-18 L 30,-32 L 36,-24 Z" fill="{w}"/>'
        # thin metal reading glasses
        f'<g fill="#fff" fill-opacity=".05" stroke="#8d8a86" stroke-width="1.2"><rect x="-23" y="-8" width="17" height="11" rx="3.5"/><rect x="6" y="-8" width="17" height="11" rx="3.5"/></g>'
        f'<path d="M -6,-3 Q 0,-5 6,-3 M -23,-4 L -31,-5 M 23,-4 L 31,-5" fill="none" stroke="#8d8a86" stroke-width="1.2"/>')
    side = (
        f'<path d="M 10,-46 C -10,-50 -30,-42 -35,-22 C -37,-8 -33,4 -28,10 L -22,8 L -18,-2 C -16,-10 -12,-18 -6,-24 C 0,-34 4,-42 10,-46 Z" fill="{d}"/>'
        f'<path d="M -30,-16 C -30,-8 -28,-2 -26,4 L -22,-6 Z" fill="{w}"/>'
        f'<path d="M 14,-4 L 28,-4 L 28,4 L 14,4 Z" fill="#fff" fill-opacity=".05" stroke="#8d8a86" stroke-width="1.2"/><path d="M 14,-2 L -6,-4" stroke="#8d8a86" stroke-width="1.2"/>')
    s34 = (
        f'<path d="M -34,-6 C -37,-40 -22,-58 2,-58 C 24,-58 36,-40 32,-8 L 30,-20 L 28,-32 C 22,-42 16,-46 10,-46 C 6,-42 2,-42 -2,-46 C -10,-46 -20,-42 -28,-32 L -30,-18 Z" fill="{d}"/>'
        f'<path d="M -28,-32 C -24,-48 -10,-55 2,-56 C -8,-52 -16,-46 -20,-40 Z" fill="{g}"/>'
        f'<path d="M -34,-6 L -30,-18 L -28,-32 L -35,-24 Z" fill="{w}"/>'
        f'<g fill="#fff" fill-opacity=".05" stroke="#8d8a86" stroke-width="1.2"><rect x="-13" y="-8" width="17" height="11" rx="3.5"/><rect x="12" y="-8" width="11" height="11" rx="3"/></g>'
        f'<path d="M 4,-3 Q 8,-5 12,-3 M -13,-4 L -28,-6" fill="none" stroke="#8d8a86" stroke-width="1.2"/>')
    return {'front': front, 'side': side, '34': s34}

def father():
    s = '#9a6640'
    fe = {'front': f'<path d="M -12,-30 Q 0,-32 12,-30 M -9,-35 Q 0,-36.5 9,-35" fill="none" stroke="{s}" stroke-width="1" opacity=".7"/><path d="M -6,12 C -10,15 -11,20 -9,25 M 6,12 C 10,15 11,20 9,25" fill="none" stroke="{s}" stroke-width="1.1" opacity=".75"/>',
          '34': f'<path d="M -8,-30 Q 4,-32 16,-30" fill="none" stroke="{s}" stroke-width="1" opacity=".7"/><path d="M 2,12 C -2,15 -3,20 -1,25" fill="none" stroke="{s}" stroke-width="1.1" opacity=".75"/>',
          'side': f'<path d="M 20,-30 Q 26,-31 30,-29" fill="none" stroke="{s}" stroke-width="1" opacity=".7"/>'}
    return {
        'name': 'father', 'face': 'long', 'skin': tone('#d7a27a', '#e6b991', '#ba8558', '#9e6a41'),
        'lid': '#1d1614', 'iris': '#3a2418', 'brow': '#3d3c42', 'browth': 3, 'wrinkles': True,
        'lip': '#8e5244', 'blushc': '#c9705e', 'blusho': .18,
        'hair': _father_hair(), 'face_extra': fe,
        'shirt': tone('#8a978c', '#a2afa4', '#6c786e'),
        'pants': tone('#3b4052', '#4d5368', '#2c3040'),
        'shoes': tone('#4a3a30', '#5e4b3f', '#36291f'),
        'shoe': 'sandal', 'sleeve': 'short', 'sw': 46, 'cw': 39, 'belly': 3, 'neck': 9,
        'default': {'mouth': 'flat', 'lid': .35, 'brow': (-3, 2)},
        'collar': {
            'front': '<path d="M -12,49 L -4,64 L 0,56 L 4,64 L 12,49" fill="#6c786e"/><path d="M 0,58 L 0,232" stroke="#6c786e" stroke-width="1.2"/><circle cx="0" cy="84" r="1.6" fill="#e2e4dc"/><circle cx="0" cy="124" r="1.6" fill="#e2e4dc"/><circle cx="0" cy="164" r="1.6" fill="#e2e4dc"/><circle cx="0" cy="204" r="1.6" fill="#e2e4dc"/><rect x="-30" y="92" width="16" height="16" fill="#97a499"/><rect x="-27" y="88" width="3" height="12" fill="#3b4052"/>',
            '34': '<path d="M 6,62 L 6,232" stroke="#6c786e" stroke-width="1.2"/><circle cx="6" cy="124" r="1.6" fill="#e2e4dc"/><circle cx="6" cy="164" r="1.6" fill="#e2e4dc"/><rect x="-26" y="92" width="15" height="16" fill="#97a499"/>',
            'side': ''},
        'over': {
            # a folded bank letter in his hand
            'front': '<path d="M -64,240 L -40,236 L -38,262 L -62,266 Z" fill="#efe9de"/><path d="M -60,246 L -44,243 M -60,251 L -44,248 M -60,256 L -50,254" stroke="#b5463f" stroke-width="1.1"/>',
            '34': '<path d="M -62,240 L -38,236 L -36,262 L -60,266 Z" fill="#efe9de"/><path d="M -58,246 L -42,243 M -58,251 L -42,248" stroke="#b5463f" stroke-width="1.1"/>',
            'side': '<path d="M 0,244 L 14,242 L 16,266 L 2,268 Z" fill="#efe9de"/>'},
    }

# ------------------------------------------------------------------ MOTHER ~53
def _mother_hair():
    h, hi, gr = '#1c1619', '#3d3036', '#8f8a90'
    front = (
        # centre part, pulled back into a low bun
        f'<path d="M -35,-4 C -38,-40 -20,-58 0,-58 C 20,-58 38,-40 35,-4 L 31,-14 C 28,-30 14,-42 0,-44 C -14,-42 -28,-30 -31,-14 Z" fill="{h}"/>'
        f'<path d="M 0,-44 C -12,-42 -26,-32 -31,-14 L -28,-18 C -22,-32 -12,-40 0,-44 Z M 0,-44 C 12,-42 26,-32 31,-14 L 28,-18 C 22,-32 12,-40 0,-44 Z" fill="{hi}"/>'
        f'<path d="M -26,-48 C -18,-55 -8,-57 0,-57 C -8,-53 -16,-48 -20,-42 Z" fill="{gr}" opacity=".8"/>'
        f'<path d="M -2,-57 L 0,-44 L 2,-57 Z" fill="#e8c3a0" opacity=".5"/>'
        f'<circle cx="-35" cy="10" r="1.8" fill="#d8b46a"/><circle cx="35" cy="10" r="1.8" fill="#c9a45c"/>')
    side = (
        f'<path d="M 26,-34 C 22,-50 6,-58 -10,-56 C -28,-54 -38,-38 -36,-18 C -35,-6 -31,2 -26,6 L -20,4 L -18,-6 C -16,-14 -10,-22 -2,-28 C 8,-34 18,-36 26,-34 Z" fill="{h}"/>'
        f'<ellipse cx="-38" cy="6" rx="11" ry="12" fill="{h}"/><path d="M -46,0 C -42,-4 -36,-4 -32,0" fill="none" stroke="{hi}" stroke-width="2"/>'
        f'<path d="M -20,-48 C -10,-54 2,-56 12,-52 C 2,-50 -8,-46 -14,-40 Z" fill="{gr}" opacity=".8"/>'
        f'<circle cx="-6" cy="12" r="1.8" fill="#d8b46a"/>')
    s34 = (
        f'<ellipse cx="-34" cy="6" rx="8" ry="11" fill="{h}"/>'
        f'<path d="M -34,-4 C -37,-40 -18,-58 2,-58 C 22,-58 36,-40 32,-6 L 29,-16 C 26,-30 14,-42 4,-44 C -10,-42 -26,-30 -29,-14 Z" fill="{h}"/>'
        f'<path d="M 4,-44 C -8,-42 -24,-32 -29,-14 L -26,-18 C -20,-32 -8,-40 4,-44 Z" fill="{hi}"/>'
        f'<path d="M -24,-48 C -16,-55 -6,-57 2,-57 C -6,-53 -14,-48 -18,-42 Z" fill="{gr}" opacity=".8"/>'
        f'<circle cx="-31" cy="10" r="1.8" fill="#d8b46a"/>')
    return {'front': front, 'side': side, '34': s34}

def mother():
    s = '#b98763'
    fe = {'front': f'<path d="M -6,12 C -10,15 -11,20 -9,24 M 6,12 C 10,15 11,20 9,24" fill="none" stroke="{s}" stroke-width="1" opacity=".7"/>',
          '34': f'<path d="M 2,12 C -2,15 -3,20 -1,24" fill="none" stroke="{s}" stroke-width="1" opacity=".7"/>', 'side': ''}
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#e9d3d3" opacity=".7"/>' for x in (-28, -14, 0, 14, 28) for y in (80, 110, 140, 170, 200))
    batik = ''.join(f'<path d="M -44,{y} L 44,{y}" stroke="#8d6559" stroke-width="2.4"/><path d="M -44,{y+6} L 44,{y+6}" stroke="#4f3333" stroke-width="1"/>' for y in (300, 360, 420)) + \
            ''.join(f'<path d="M {x},{y} l 5,-6 l 5,6 l -5,6 Z" fill="#a37a66" opacity=".6"/>' for x in (-34, -14, 6, 26) for y in (330, 390))
    return {
        'name': 'mother', 'face': 'soft', 'skin': tone('#ecc49e', '#f6d7b6', '#d8a47c', '#c08a62'),
        'lid': '#1a1216', 'iris': '#3b241c', 'brow': '#2a1d1e', 'browth': 2.5, 'crease': True, 'wrinkles': True,
        'lip': '#9a5a58', 'blushc': '#e08a7c', 'blusho': .3,
        'hair': _mother_hair(), 'face_extra': fe,
        'shirt': tone('#b9858a', '#cc9ca0', '#976a70'),
        'pants': tone('#6e4a4a', '#835b59', '#563939'),
        'shoes': tone('#5a4636', '#6e5846', '#46362a'),
        'shoe': 'sandal', 'pantslen': 'skirt', 'skirt_pat': batik, 'sleeve': 'short', 'sw': 42, 'cw': 36, 'belly': 4, 'neck': 8.5,
        'default': {'mouth': 'flat', 'brow': (-4, 1)},
        'torso_extra': dots,
        'collar': {'front': '<path d="M -12,49 C -8,61 8,61 12,49" fill="none" stroke="#976a70" stroke-width="4"/>',
                   '34': '<path d="M -10,49 C -6,61 10,61 14,50" fill="none" stroke="#976a70" stroke-width="4"/>',
                   'side': '<path d="M -8,50 C 0,56 8,56 12,51" fill="none" stroke="#976a70" stroke-width="4"/>'},
        'over': {
            # calculator, adding up the debt
            'front': '<rect x="38" y="236" width="20" height="28" rx="3" fill="#3a3d46"/><rect x="41" y="239" width="14" height="6" rx="1" fill="#a9c4b2"/><path d="M 42,250 h3 m3,0 h3 m3,0 h2 M 42,255 h3 m3,0 h3 m3,0 h2 M 42,260 h3 m3,0 h3 m3,0 h2" stroke="#9aa0aa" stroke-width="2"/>',
            '34': '<rect x="30" y="236" width="17" height="28" rx="3" fill="#3a3d46"/>', 'side': ''},
    }

MAIN = [('tawan', tawan), ('somchai', somchai), ('ek', ek), ('young', young), ('client', client)]
