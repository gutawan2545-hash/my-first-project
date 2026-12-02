"""Characters for 'Cats vs Dogs in Ancient Egypt' in the Odd Hours cut-out style:
flat blocks (light / mid / shadow), no outlines, light from the left, house almond eyes.
Cat and dog never talk: they act with eyes, ears, tail and body."""
from core import mirror, g, contact

# ---------------------------------------------------------------- palettes
C = dict(o='#e8913f', ol='#f6ae62', os='#c46f2c', od='#a85a22', w='#fbf3e6', ws='#e2d1ba', pink='#e8a09a', nose='#d9797f',
         iris='#a9c95c', iris2='#dbe88f', line='#4a2a18')
D = dict(d='#3c3d48', dl='#5a5c6c', ds='#272832', dd='#15161c', cr='#9a9aa8', crs='#7a7a88', nose='#0d0d12', ear='#6e6070',
         ear2='#584c5c', eye='#d6a03c', pupil='#120c08', line='#0d0d12', collar='#2f6fb0', gold='#e0b04a')
GOLD = dict(g='#e0b04a', gl='#f4d27a', gs='#b07e2a')
LAPIS, TURQ, CARN = '#2f5fa8', '#3aa6a0', '#b8492e'

def _lidpath(cx, cy, r, state):
    """Cat eyelid (fur-coloured) shapes over a round eye."""
    if state == 'half':      # deadpan
        return f'M {cx-r-2},{cy-r-3} L {cx+r+2},{cy-r-3} L {cx+r+2},{cy-1} C {cx+r*.4},{cy-2.5} {cx-r*.4},{cy-2.5} {cx-r-2},{cy-1} Z'
    if state == 'sleepy':
        return f'M {cx-r-2},{cy-r-3} L {cx+r+2},{cy-r-3} L {cx+r+2},{cy+3} C {cx+r*.4},{cy+1.5} {cx-r*.4},{cy+1.5} {cx-r-2},{cy+3} Z'
    if state == 'annoyed':   # flat, slanted down toward the nose
        k = 1 if cx < 0 else -1
        return f'M {cx-r-2},{cy-r-3} L {cx+r+2},{cy-r-3} L {cx+r+2},{cy-2+k*3} L {cx-r-2},{cy-2-k*3} Z'
    return ''

def cat_eye(cx, cy, r=10, state='open', look=0, pupil='slit'):
    if state == 'closed':
        return f'<path d="M {cx-r},{cy} Q {cx},{cy+r*.55} {cx+r},{cy}" fill="none" stroke="{C["line"]}" stroke-width="2" stroke-linecap="round"/>'
    pw, ph = (2.6, r * .75) if pupil == 'slit' else (r * .55, r * .7)
    px = cx + look
    lid = _lidpath(cx, cy, r, state)
    lidline = ''
    if state in ('half', 'sleepy', 'annoyed'):
        y = cy - 1 if state == 'half' else (cy + 3 if state == 'sleepy' else cy - 2)
        lidline = f'<path d="M {cx-r},{y} Q {cx},{y-1.5} {cx+r},{y}" fill="none" stroke="{C["line"]}" stroke-width="1.8"/>'
    col = C['o'] if cx < 0 else C['os']
    return (f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="{C["iris"]}"/><circle cx="{cx}" cy="{cy+r*.25}" r="{r*.62}" fill="{C["iris2"]}" opacity=".7"/>'
            f'<ellipse cx="{px}" cy="{cy}" rx="{pw}" ry="{ph}" fill="#1e1a14"/>'
            f'<circle cx="{px-r*.35}" cy="{cy-r*.38}" r="{r*.24}" fill="#fff"/><circle cx="{px+r*.3}" cy="{cy+r*.35}" r="{r*.1}" fill="#fff"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{C["line"]}" stroke-width="1.6"/>'
            + (f'<path d="{lid}" fill="{col}"/>' if lid else '') + lidline + '</g>')

def cat_head(state='half', look=0, mouth='w', pupil='slit', blink=True):
    o = C
    ears = (f'<g class="earL"><path d="M -42,-22 L -37,-72 L -11,-44 Z" fill="{o["ol"]}"/><path d="M -36,-32 L -33,-62 L -18,-44 Z" fill="{o["pink"]}"/></g>'
            f'<g class="earR earTw"><path d="M 42,-22 L 37,-72 L 11,-44 Z" fill="{o["os"]}"/><path d="M 36,-32 L 33,-62 L 18,-44 Z" fill="#c9837e"/></g>')
    head = 'M -46,-4 C -48,-34 -26,-48 0,-48 C 26,-48 48,-34 46,-4 C 44,20 26,34 0,34 C -26,34 -44,20 -46,-4 Z'
    m = {'w': f'<path d="M 0,9 L 0,12.5 M -8,13 Q -4,17.5 0,12.5 Q 4,17.5 8,13" fill="none" stroke="#6a3a2a" stroke-width="1.7" stroke-linecap="round"/>',
         'lick': f'<path d="M 0,9 L 0,12.5 M -8,13 Q -4,17.5 0,12.5 Q 4,17.5 8,13" fill="none" stroke="#6a3a2a" stroke-width="1.7" stroke-linecap="round"/><ellipse cx="2" cy="19" rx="4.5" ry="5" fill="#e07f8a"/>',
         'meow': '<path d="M -7,12 C -6,24 6,24 7,12 Z" fill="#5a2a2a"/><ellipse cx="0" cy="20" rx="3.6" ry="2.2" fill="#e07f8a"/>',
         'smug': f'<path d="M 0,9 L 0,12 M -9,12 Q -4,18 0,12 Q 5,18 11,10" fill="none" stroke="#6a3a2a" stroke-width="1.7" stroke-linecap="round"/>',
         'flat': '<path d="M 0,9 L 0,12 M -7,14 L 7,14" fill="none" stroke="#6a3a2a" stroke-width="1.7" stroke-linecap="round"/>'}[mouth]
    lids = ''
    if blink and state not in ('closed',):
        lids = (f'<g class="blink"><circle cx="-19" cy="-10" r="11" fill="{o["o"]}"/><circle cx="19" cy="-10" r="11" fill="{o["os"]}"/>'
                f'<path d="M -29,-9 Q -19,-4 -9,-9 M 9,-9 Q 19,-4 29,-9" fill="none" stroke="{o["line"]}" stroke-width="2" stroke-linecap="round"/></g>')
    return f'''<g class="catHead">{ears}
<path d="M -46,-4 L -56,4 L -45,9 L -52,17 L -38,20 Z" fill="{o['ol']}"/><path d="M 46,-4 L 56,4 L 45,9 L 52,17 L 38,20 Z" fill="{o['os']}"/>
<path d="{head}" fill="{o['o']}"/>
<path d="M 18,-44 C 36,-36 48,-20 46,-4 C 44,16 30,30 12,33 C 26,22 34,8 34,-6 C 34,-22 28,-36 18,-44 Z" fill="{o['os']}"/>
<path d="M -46,-6 C -46,-26 -36,-40 -22,-46 C -32,-36 -38,-22 -38,-8 C -38,8 -30,22 -18,30 C -34,24 -46,10 -46,-6 Z" fill="{o['ol']}"/>
<path d="M -6,-47 C -4,-30 -8,-16 -13,-3 L 13,-3 C 8,-16 4,-30 6,-47 Z" fill="{o['w']}"/>
<path d="M -30,-38 L -22,-31 L -32,-30 Z M -40,-24 L -30,-20 L -41,-16 Z M 30,-38 L 22,-31 L 32,-30 Z M 40,-24 L 30,-20 L 41,-16 Z" fill="{o['od']}"/>
<path d="M -24,10 C -26,-4 -10,-6 0,2 C 10,-6 26,-4 24,10 C 22,24 10,32 0,32 C -10,32 -22,24 -24,10 Z" fill="{o['w']}"/>
<path d="M 0,2 C 10,-6 26,-4 24,10 C 22,24 10,32 0,32 C 9,26 14,16 12,4 Z" fill="{o['ws']}"/>
<ellipse cx="-28" cy="12" rx="6" ry="3" fill="{o['pink']}" opacity=".4"/><ellipse cx="28" cy="12" rx="6" ry="3" fill="{o['pink']}" opacity=".4"/>
{cat_eye(-19, -10, 10, state, look, pupil)}{cat_eye(19, -10, 10, state, look, pupil)}{lids}
<path d="M -5,3 L 5,3 L 0,8.5 Z" fill="{o['nose']}"/>
<g class="mouthC">{m}</g>
<g stroke="#fffaf0" stroke-width="1" opacity=".75" stroke-linecap="round"><path d="M -18,11 L -52,6 M -18,14 L -52,16 M 18,11 L 52,6 M 18,14 L 52,16"/></g>
</g>'''

def cat_sit(t='', state='half', look=0, mouth='w', filt=None, pose='sit', pupil='slit', head_rot=0):
    """Front view, sitting. pose: sit | lick (left paw up to the mouth)."""
    o = C
    fl = f' filter="url(#{filt})"' if filt else ''
    body = (f'<path d="M 54,150 C 92,148 96,182 50,182 C 20,184 0,178 -14,173" fill="none" stroke="{o["os"]}" stroke-width="17" stroke-linecap="round"/>'
            f'<g class="tailTip"><path d="M -14,173 C -26,170 -34,164 -36,158" fill="none" stroke="{o["o"]}" stroke-width="15" stroke-linecap="round"/><circle cx="-36" cy="157" r="7.5" fill="{o["w"]}"/></g>'
            f'<ellipse cx="-50" cy="140" rx="24" ry="28" fill="{o["ol"]}"/><ellipse cx="50" cy="140" rx="24" ry="28" fill="{o["os"]}"/>'
            f'<path d="M -44,24 C -66,50 -74,120 -60,158 C -50,172 50,172 60,158 C 74,120 66,50 44,24 Z" fill="{o["o"]}"/>'
            f'<path d="M -44,24 C -66,50 -74,120 -60,158 L -42,163 C -54,120 -52,62 -30,30 Z" fill="{o["ol"]}"/>'
            f'<path d="M 30,30 C 52,62 54,120 42,163 L 60,158 C 74,120 66,50 44,24 Z" fill="{o["os"]}"/>'
            f'<path d="M -50,80 L -40,86 L -52,92 Z M -54,104 L -42,108 L -55,114 Z M 50,80 L 40,86 L 52,92 Z M 54,104 L 42,108 L 55,114 Z" fill="{o["od"]}"/>'
            f'<path d="M -26,26 C -38,64 -36,120 -24,156 L 24,156 C 36,120 38,64 26,26 Z" fill="{o["w"]}"/>'
            f'<path d="M 4,30 C 18,70 18,120 12,156 L 24,156 C 36,120 38,64 26,26 Z" fill="{o["ws"]}"/>')
    if pose == 'lick':
        legs = (f'<path d="M 10,110 L 26,110 L 26,164 L 10,164 Z" fill="{o["ws"]}"/><ellipse cx="18" cy="166" rx="13" ry="8" fill="{o["ws"]}"/>'
                f'<g class="lickPaw"><path d="M -30,120 C -36,90 -24,50 -6,36 L 6,44 C -6,60 -14,92 -12,122 Z" fill="{o["w"]}"/>'
                f'<ellipse cx="0" cy="34" rx="12" ry="9" fill="{o["w"]}"/><g fill="{o["pink"]}"><circle cx="-4" cy="31" r="2"/><circle cx="2" cy="29" r="2"/><circle cx="7" cy="32" r="2"/></g></g>')
        hd = cat_head('closed', 0, 'lick', blink=False)
        head = f'<g class="lickHead" transform="rotate(-10)">{hd}</g>'
        return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{legs}{head}</g></g></g>'
    legs = (f'<path d="M -26,110 L -10,110 L -10,164 L -26,164 Z" fill="{o["w"]}"/><path d="M 10,110 L 26,110 L 26,164 L 10,164 Z" fill="{o["ws"]}"/>'
            f'<ellipse cx="-18" cy="166" rx="13" ry="8" fill="{o["w"]}"/><ellipse cx="18" cy="166" rx="13" ry="8" fill="{o["ws"]}"/>'
            f'<path d="M -22,164 L -22,172 M -14,164 L -14,172 M 14,164 L 14,172 M 22,164 L 22,172" stroke="{o["ws"]}" stroke-width="1.2"/>')
    head = f'<g transform="rotate({head_rot})">{cat_head(state, look, mouth, pupil)}</g>'
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{legs}{head}</g></g></g>'

def cat_side_head(eye='closed', look=0):
    """Full side profile (facing left), origin at the head centre."""
    o = C
    e = {'closed': f'<path d="M -26,-6 Q -19,-1 -12,-6" fill="none" stroke="{o["line"]}" stroke-width="2" stroke-linecap="round"/>',
         'half': f'<path d="M -26,-6 C -22,-12 -14,-12 -11,-6 C -15,-3 -22,-3 -26,-6 Z" fill="{o["iris"]}"/><ellipse cx="{-18+look}" cy="-6" rx="1.6" ry="3" fill="#1e1a14"/><path d="M -27,-7 L -10,-7" stroke="{o["line"]}" stroke-width="1.8"/><path d="M -27,-12 L -10,-12 L -10,-7 L -27,-7 Z" fill="{o["o"]}"/>',
         'open': f'<path d="M -26,-6 C -22,-14 -14,-14 -11,-6 C -15,-1 -22,-1 -26,-6 Z" fill="{o["iris"]}"/><ellipse cx="{-18+look}" cy="-6" rx="1.8" ry="4" fill="#1e1a14"/><circle cx="-21" cy="-9" r="1.2" fill="#fff"/><path d="M -27,-6 C -22,-15 -14,-15 -10,-6" fill="none" stroke="{o["line"]}" stroke-width="1.6"/>',
         'wide': f'<circle cx="-18" cy="-6" r="7" fill="{o["iris"]}"/><circle cx="{-19+look}" cy="-6" r="4.5" fill="#1e1a14"/><circle cx="-21" cy="-9" r="1.6" fill="#fff"/><circle cx="-18" cy="-6" r="7" fill="none" stroke="{o["line"]}" stroke-width="1.6"/>'}[eye]
    return f'''<g class="catSideHead">
<path d="M 4,-26 L 12,-56 L 22,-22 Z" fill="{o['os']}"/>
<g class="earTw"><path d="M -10,-28 L -6,-60 L 8,-30 Z" fill="{o['ol']}"/><path d="M -7,-32 L -5,-52 L 3,-32 Z" fill="{o['pink']}"/></g>
<path d="M -34,-4 C -34,-26 -18,-36 0,-34 C 20,-32 30,-18 28,0 C 26,16 12,26 -6,26 C -22,26 -34,16 -34,-4 Z" fill="{o['o']}"/>
<path d="M 8,-32 C 22,-26 30,-14 28,0 C 26,16 12,26 -6,26 C 6,18 14,8 14,-6 C 14,-18 12,-26 8,-32 Z" fill="{o['os']}"/>
<path d="M -34,-4 C -40,0 -42,6 -38,10 C -34,16 -22,20 -12,18 C -16,10 -22,2 -34,-4 Z" fill="{o['w']}"/>
<path d="M -40,2 L -36,0 L -37,5 Z" fill="{o['nose']}"/>
<path d="M -6,-30 L -2,-22 M 2,-32 L 4,-24" stroke="{o['od']}" stroke-width="2.5" stroke-linecap="round"/>
{e}
<g stroke="#fffaf0" stroke-width=".9" opacity=".7"><path d="M -28,8 L -58,4 M -28,11 L -56,14"/></g>
</g>'''

def cat_sleep(t='', pose='loaf', filt=None, eye='closed'):
    """Side view on the ground (facing left), origin at ground centre. pose: loaf | sprawl."""
    o = C
    fl = f' filter="url(#{filt})"' if filt else ''
    if pose == 'loaf':
        body = (f'<g class="tailTip"><path d="M 84,-12 C 102,6 50,14 -10,12 C -40,11 -60,8 -74,6" fill="none" stroke="{o["os"]}" stroke-width="14" stroke-linecap="round"/><circle cx="-74" cy="6" r="7" fill="{o["w"]}"/></g>'
                f'<path d="M -80,-12 C -82,-54 -30,-74 20,-72 C 66,-70 94,-48 90,-16 C 88,-4 80,0 70,0 L -66,0 C -76,0 -80,-4 -80,-12 Z" fill="{o["o"]}"/>'
                f'<path d="M -80,-12 C -82,-54 -30,-74 20,-72 C 66,-70 94,-48 90,-16 C 62,-52 -20,-58 -80,-12 Z" fill="{o["ol"]}"/>'
                f'<path d="M -70,-4 C -30,-14 40,-14 86,-8 C 84,-2 78,0 70,0 L -66,0 Z" fill="{o["w"]}"/>'
                f'<path d="M 0,-70 C 4,-60 2,-52 -4,-46 M 26,-70 C 32,-60 30,-50 24,-44 M 52,-64 C 58,-56 58,-46 52,-40" fill="none" stroke="{o["od"]}" stroke-width="4" stroke-linecap="round"/>'
                f'<ellipse cx="-70" cy="-6" rx="16" ry="8" fill="{o["w"]}"/><ellipse cx="-50" cy="-4" rx="14" ry="7" fill="{o["ws"]}"/>')
        head = g(cat_side_head(eye), 'translate(-70,-30) rotate(6)')
    else:  # sprawl: stretched long, paws out, belly showing
        body = (f'<g class="tailTip"><path d="M 96,-10 C 118,-8 130,-20 136,-34" fill="none" stroke="{o["os"]}" stroke-width="13" stroke-linecap="round"/><circle cx="136" cy="-35" r="6.5" fill="{o["w"]}"/></g>'
                f'<path d="M 80,-8 L 124,-2 L 124,6 L 80,4 Z" fill="{o["ws"]}"/><ellipse cx="126" cy="2" rx="9" ry="6" fill="{o["w"]}"/>'
                f'<path d="M -96,-10 C -98,-42 0,-50 70,-40 C 104,-34 108,-6 92,0 L -86,0 C -94,0 -96,-4 -96,-10 Z" fill="{o["o"]}"/>'
                f'<path d="M -96,-10 C -98,-42 0,-50 70,-40 C 104,-34 108,-6 104,-14 C 60,-34 -30,-36 -96,-10 Z" fill="{o["ol"]}"/>'
                f'<path d="M -80,-6 C -20,-20 50,-20 96,-6 L 92,0 L -86,0 Z" fill="{o["w"]}"/>'
                f'<path d="M -84,-8 L -140,-6 L -140,2 L -84,2 Z" fill="{o["w"]}"/><ellipse cx="-142" cy="-2" rx="9" ry="6" fill="{o["w"]}"/>'
                f'<path d="M -10,-46 C -6,-38 -8,-30 -14,-26 M 20,-46 C 26,-38 24,-30 18,-26" fill="none" stroke="{o["od"]}" stroke-width="4" stroke-linecap="round"/>')
        head = g(cat_side_head(eye), 'translate(-104,-22) rotate(-14)') + '<ellipse cx="-138" cy="-14" rx="3" ry="2.4" fill="#e07f8a"/>'
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{head}</g></g></g>'

def cat_pounce(t='', filt=None):
    """Mid-air leap (facing left), ears forward, eyes wide."""
    o = C
    fl = f' filter="url(#{filt})"' if filt else ''
    return f'''<g transform="{t}"><g{fl}>
<path d="M 70,-30 C 96,-40 118,-62 128,-86" fill="none" stroke="{o['os']}" stroke-width="13" stroke-linecap="round"/><circle cx="128" cy="-87" r="6.5" fill="{o['w']}"/>
<path d="M 60,-22 L 108,10 L 100,18 L 52,-8 Z" fill="{o['os']}"/><ellipse cx="108" cy="16" rx="10" ry="6" fill="{o['ws']}"/>
<path d="M -80,-24 C -76,-52 10,-62 60,-48 C 84,-40 84,-14 66,-8 C 30,-2 -40,-2 -70,-8 C -80,-10 -82,-16 -80,-24 Z" fill="{o['o']}"/>
<path d="M -80,-24 C -76,-52 10,-62 60,-48 C 84,-40 84,-24 80,-28 C 40,-48 -30,-44 -80,-24 Z" fill="{o['ol']}"/>
<path d="M -66,-10 C -20,-16 30,-14 64,-10 L 60,-6 C 30,-2 -40,-2 -66,-6 Z" fill="{o['w']}"/>
<path d="M -60,-14 L -124,10 L -120,20 L -54,-4 Z" fill="{o['w']}"/><ellipse cx="-126" cy="16" rx="10" ry="6" fill="{o['w']}"/>
<path d="M -50,-12 L -110,24 L -104,32 L -44,0 Z" fill="{o['ws']}"/>
<path d="M -10,-56 C -6,-46 -8,-38 -14,-32 M 20,-56 C 26,-46 24,-38 18,-32" fill="none" stroke="{o['od']}" stroke-width="4" stroke-linecap="round"/>
{g(cat_side_head('wide'), 'translate(-92,-40) rotate(-10)')}
</g></g>'''

def cat_sit_side(t='', eye='half', filt=None, chin=-6):
    """Upright sitting profile (facing right): the pose of the Bastet cat statues."""
    o = C
    fl = f' filter="url(#{filt})"' if filt else ''
    head = g(cat_side_head(eye), f'translate(24,-150) scale(-1,1) rotate({chin})')
    return f'''<g transform="{t}"><g{fl}><g class="breathe">
<path d="M -40,0 C -70,-2 -76,-30 -60,-40" fill="none" stroke="{o['os']}" stroke-width="13" stroke-linecap="round"/>
<path d="M -56,0 C -74,-30 -66,-70 -36,-86 C -20,-120 0,-136 18,-126 C 34,-118 34,-90 26,-60 L 30,0 Z" fill="{o['o']}"/>
<path d="M -56,0 C -74,-30 -66,-70 -36,-86 C -20,-120 0,-136 18,-126 C 0,-120 -20,-96 -30,-70 C -46,-50 -50,-24 -44,0 Z" fill="{o['ol']}"/>
<path d="M 8,-124 C 30,-118 34,-92 26,-62 L 30,0 L 12,0 C 14,-40 18,-80 8,-124 Z" fill="{o['w']}"/>
<path d="M 14,-60 L 30,-60 L 32,0 L 16,0 Z" fill="{o['ws']}"/><ellipse cx="30" cy="0" rx="12" ry="5" fill="{o['w']}"/>
<path d="M -40,-60 C -34,-54 -34,-46 -40,-40 M -30,-80 C -24,-74 -24,-66 -30,-60" fill="none" stroke="{o['od']}" stroke-width="4" stroke-linecap="round"/>
<path d="M -40,0 C -10,6 20,6 40,2" fill="none" stroke="{o['o']}" stroke-width="12" stroke-linecap="round"/><circle cx="42" cy="2" r="6" fill="{o['w']}"/>
{head}</g></g></g>'''

def cat_walk(t='', filt=None, eye='half'):
    """Walking profile (facing right): legs swing (CSS), tail up."""
    o = C
    fl = f' filter="url(#{filt})"' if filt else ''
    leg = lambda x, cls, col: (f'<g class="{cls}" style="transform-origin:{x}px -40px"><path d="M {x-7},-44 L {x+7},-44 L {x+6},-2 L {x-5},-2 Z" fill="{col}"/>'
                               f'<ellipse cx="{x+2}" cy="-1" rx="9" ry="4.5" fill="{o["w"] if col!=o["os"] else o["ws"]}"/></g>')
    head = g(cat_side_head(eye), 'translate(82,-76) scale(-1,1)')
    return f'''<g transform="{t}"><g{fl}><g class="bob">
<g class="tailUp"><path d="M -66,-56 C -96,-70 -100,-110 -84,-128" fill="none" stroke="{o['os']}" stroke-width="13" stroke-linecap="round"/><circle cx="-84" cy="-129" r="6.5" fill="{o['w']}"/></g>
{leg(-48, 'walkB', o['os'])}{leg(52, 'walkB', o['os'])}
<path d="M -72,-48 C -74,-80 0,-92 50,-84 C 80,-78 90,-56 78,-40 C 50,-30 -40,-30 -64,-36 C -72,-38 -72,-42 -72,-48 Z" fill="{o['o']}"/>
<path d="M -72,-48 C -74,-80 0,-92 50,-84 C 80,-78 90,-56 86,-62 C 50,-80 -30,-78 -72,-48 Z" fill="{o['ol']}"/>
<path d="M -60,-38 C -20,-44 40,-44 76,-40 L 74,-36 C 40,-30 -40,-30 -60,-34 Z" fill="{o['w']}"/>
<path d="M -20,-86 C -16,-76 -18,-66 -24,-60 M 10,-88 C 14,-78 12,-68 6,-62" fill="none" stroke="{o['od']}" stroke-width="4" stroke-linecap="round"/>
{leg(-34, 'walkA', o['o'])}{leg(64, 'walkA', o['o'])}
{head}</g></g></g>'''

# ---------------------------------------------------------------- DOG (tesem-type hound, as in Egyptian art)
def dog_side_head(mouth='closed', ear='up'):
    """Profile (facing right), origin near the back of the skull."""
    d = D
    m = {'closed': f'<path d="M 30,8 L 62,6" stroke="{d["dd"]}" stroke-width="1.6" stroke-linecap="round"/>',
         'pant': f'<path d="M 30,6 L 62,4 L 58,14 C 48,16 38,14 30,10 Z" fill="#5a2620"/><path d="M 40,12 C 44,24 52,24 54,13 Z" fill="#e07f8a"/>',
         'bark': f'<path d="M 30,4 L 64,2 L 58,22 C 46,24 36,18 30,10 Z" fill="#4a1e1a"/><path d="M 40,16 C 44,24 52,22 54,17 Z" fill="#e07f8a"/>'}[mouth]
    eartip = '-48' if ear == 'up' else '-38'
    return f'''<g class="dogHead">
<g class="earTw"><path d="M -2,-8 L -6,{eartip} L 16,-12 Z" fill="{d['d']}"/><path d="M 1,-12 L -2,{int(eartip)+10} L 11,-13 Z" fill="{d['ear']}"/></g>
<path d="M -14,4 C -12,-12 10,-18 24,-10 L 60,0 C 68,2 70,8 64,11 L 30,14 C 12,16 -10,16 -14,4 Z" fill="{d['d']}"/>
<path d="M -14,4 C -12,-12 10,-18 24,-10 L 60,0 C 40,-4 10,-8 -14,4 Z" fill="{d['dl']}"/>
<path d="M 20,10 L 62,8 C 66,9 66,11 62,12 L 30,14 C 24,14 20,12 20,10 Z" fill="{d['cr']}"/>
<ellipse cx="65" cy="4" rx="5" ry="4" fill="{d['nose']}"/>
{m}
<path d="M 12,-6 C 16,-11 22,-11 25,-6 C 22,-3 16,-3 12,-6 Z" fill="{d['eye']}"/><circle cx="18.5" cy="-6.6" r="2.4" fill="{d['pupil']}"/><circle cx="17" cy="-7.5" r="1.3" fill="#fff"/>
<path d="M 10,-7 C 15,-13 22,-13 27,-7" fill="none" stroke="{d['line']}" stroke-width="1.6"/>
<circle cx="18" cy="-13" r="2" fill="{d['cr']}" opacity=".8"/>
</g>'''

def dog_side(t='', pose='stand', filt=None, mouth='closed', cls=''):
    """Profile (facing right), origin at ground centre. pose: stand | run | proud."""
    d = D
    fl = f' filter="url(#{filt})"' if filt else ''
    def leg(x0, y0, x1, y1, w, col, c=''):
        return (f'<g class="{c}" style="transform-origin:{x0}px {y0}px"><path d="M {x0-w},{y0} L {x0+w},{y0} L {x1+w*.6},{y1} L {x1-w*.6},{y1} Z" fill="{col}"/>'
                f'<ellipse cx="{x1+3}" cy="{y1}" rx="{w+1}" ry="3.5" fill="{d["dd"]}"/></g>')
    if pose == 'run':
        legs_far = (leg(36, -70, 80, -30, 5, d['ds']) + leg(-44, -78, -96, -44, 6, d['ds']))
        legs_near = (leg(46, -68, 96, -44, 6, d['d']) + leg(-52, -80, -88, -26, 7, d['d']))
    else:
        legs_far = (leg(36, -70, 40, 0, 5, d['ds'], 'legF') + leg(-44, -80, -40, 0, 6, d['ds'], 'legB'))
        legs_near = (leg(48, -68, 50, 0, 6, d['d'], 'legF2') + leg(-54, -82, -50, 0, 7, d['d'], 'legB2')
                     + f'<path d="M -60,-80 C -66,-56 -66,-40 -58,-30 L -48,-32 C -54,-48 -52,-64 -46,-80 Z" fill="{d["d"]}"/>')
    chest = '-74' if pose != 'proud' else '-80'
    head_t = 'translate(70,-150)' if pose != 'run' else 'translate(92,-118) rotate(10)'
    neck = ('<path d="M 30,-110 C 40,-128 56,-146 66,-156 L 86,-148 C 78,-132 66,-110 58,-94 Z" fill="{0}"/>'.format(d['d']) if pose != 'run'
            else '<path d="M 40,-110 C 56,-118 74,-122 86,-124 L 96,-108 C 82,-104 68,-96 58,-88 Z" fill="{0}"/>'.format(d['d']))
    body = (f'<path d="M -66,-100 C -50,-112 20,-116 44,-112 C 62,-108 68,-92 60,{chest} C 56,-66 48,-62 40,-64 C 20,-70 0,-84 -24,-84 C -40,-84 -52,-76 -60,-80 C -70,-84 -72,-94 -66,-100 Z" fill="{d["d"]}"/>'
            f'<path d="M -66,-100 C -50,-112 20,-116 44,-112 C 62,-108 68,-98 66,-94 C 40,-104 -20,-106 -66,-100 Z" fill="{d["dl"]}"/>'
            f'<path d="M 42,-104 C 60,-100 64,-86 58,-72 C 54,-66 48,-64 42,-66 C 46,-78 46,-92 42,-104 Z" fill="{d["cr"]}"/>'
            f'<path d="M -10,-82 C 10,-78 26,-70 40,-64" fill="none" stroke="{d["ds"]}" stroke-width="3" opacity=".6"/>')
    tail = (f'<g class="wag" style="transform-origin:-64px -100px"><path d="M -64,-100 C -84,-118 -86,-150 -64,-154 C -44,-158 -40,-134 -54,-128" fill="none" stroke="{d["d"]}" stroke-width="9" stroke-linecap="round"/></g>')
    collar = f'<path d="M 40,-122 L 62,-108" stroke="{d["collar"]}" stroke-width="7" stroke-linecap="round"/><circle cx="46" cy="-118" r="1.6" fill="{d["gold"]}"/><circle cx="54" cy="-113" r="1.6" fill="{d["gold"]}"/>'
    if pose == 'run':
        collar = f'<path d="M 54,-112 L 64,-96" stroke="{d["collar"]}" stroke-width="7" stroke-linecap="round"/>'
    return f'<g transform="{t}" class="{cls}"><g{fl}><g class="{"bob" if pose!="run" else "gallop"}">{legs_far}{tail}{body}{neck}{collar}{legs_near}{g(dog_side_head(mouth if pose!="run" else "pant"), head_t)}</g></g></g>'

def dog_head_front(mood='eager', look=0, blink=True):
    d = D
    head = 'M -26,-30 C -26,-50 26,-50 26,-30 C 26,-10 16,10 11,34 C 7,45 -7,45 -11,34 C -16,10 -26,-10 -26,-30 Z'
    eye = 'M -20,-14 C -17,-21 -8,-21 -5,-14 C -8,-9 -17,-9 -20,-14 Z'
    m = {'eager': '<path d="M -9,47 C -7,58 7,58 9,47 Z" fill="#4a1e1a"/><path d="M -5,52 C -5,64 5,64 5,52 Z" fill="#e07f8a"/>',
         'serious': f'<path d="M -6,48 L 6,48" stroke="{d["dd"]}" stroke-width="1.8" stroke-linecap="round"/>',
         'proud': f'<path d="M -8,47 Q 0,52 8,47" fill="none" stroke="{d["dd"]}" stroke-width="1.8" stroke-linecap="round"/>',
         'bark': '<path d="M -10,46 C -8,62 8,62 10,46 Z" fill="#3a1614"/><path d="M -5,54 C -5,62 5,62 5,54 Z" fill="#e07f8a"/>'}[mood]
    lids = ''
    if blink:
        lids = (f'<g class="blink"><path d="M -21,-14 C -17,-22 -8,-22 -4,-14 C -8,-8 -17,-8 -21,-14 Z" fill="{d["d"]}"/><path d="{mirror("M -21,-14 C -17,-22 -8,-22 -4,-14 C -8,-8 -17,-8 -21,-14 Z")}" fill="{d["ds"]}"/>'
                f'<path d="M -20,-12 Q -12,-8 -5,-12 M 20,-12 Q 12,-8 5,-12" stroke="{d['line']}" stroke-width="1.8" fill="none" stroke-linecap="round"/></g>')
    brow_y = -26 if mood != 'serious' else -24
    return f'''<g class="dogHeadF">
<g class="earL"><path d="M -24,-34 L -34,-98 L -5,-44 Z" fill="{d['dl']}"/><path d="M -22,-42 L -29,-86 L -11,-48 Z" fill="{d['ear']}"/></g>
<g class="earR earTw"><path d="M 24,-34 L 34,-98 L 5,-44 Z" fill="{d['ds']}"/><path d="M 22,-42 L 29,-86 L 11,-48 Z" fill="{d['ear2']}"/></g>
<path d="{head}" fill="{d['d']}"/>
<path d="M 10,-46 C 22,-42 26,-34 26,-30 C 26,-10 16,10 11,34 C 8,40 4,44 2,44 C 8,20 14,0 14,-20 C 14,-32 12,-40 10,-46 Z" fill="{d['ds']}"/>
<path d="M -26,-30 C -26,-42 -20,-48 -12,-49 C -18,-40 -20,-24 -16,-6 C -14,8 -10,22 -8,34 C -14,14 -26,-10 -26,-30 Z" fill="{d['dl']}"/>
<path d="M -12,8 C -9,30 -7,42 0,45 C 7,42 9,30 12,8 C 6,13 -6,13 -12,8 Z" fill="{d['cr']}"/>
<circle cx="-12" cy="{brow_y}" r="3" fill="{d['cr']}"/><circle cx="12" cy="{brow_y}" r="3" fill="{d['crs']}"/>
<path d="{eye}" fill="{d['eye']}"/><path d="{mirror(eye)}" fill="{d['eye']}"/>
<circle cx="{-12+look}" cy="-14.5" r="3.6" fill="{d['pupil']}"/><circle cx="{12+look}" cy="-14.5" r="3.6" fill="{d['pupil']}"/>
<circle cx="{-14+look}" cy="-16.5" r="1.4" fill="#fff"/><circle cx="{10+look}" cy="-16.5" r="1.4" fill="#fff"/>
<path d="M -21,-14 C -17,-22 -8,-22 -4,-14 M 21,-14 C 17,-22 8,-22 4,-14" fill="none" stroke="{d['line']}" stroke-width="1.7"/>
{lids}
<path d="M -7,36 C -7,31 7,31 7,36 C 7,41 3,44 0,44 C -3,44 -7,41 -7,36 Z" fill="{d['nose']}"/><ellipse cx="-2.5" cy="34" rx="2" ry="1.2" fill="#fff" opacity=".35"/>
<g class="mouthD">{m}</g>
</g>'''

def dog_sit(t='', mood='eager', look=0, filt=None, chest_out=False):
    d = D
    fl = f' filter="url(#{filt})"' if filt else ''
    sx = 1.08 if chest_out else 1
    body = (f'<g class="wag" style="transform-origin:34px 180px"><path d="M 34,182 C 60,176 70,150 56,138 C 44,128 34,142 44,150" fill="none" stroke="{d["ds"]}" stroke-width="9" stroke-linecap="round"/></g>'
            f'<ellipse cx="-34" cy="168" rx="20" ry="26" fill="{d["dl"]}"/><ellipse cx="34" cy="168" rx="20" ry="26" fill="{d["ds"]}"/>'
            f'<g transform="scale({sx},1)"><path d="M -20,36 C -40,70 -44,150 -38,192 L 38,192 C 44,150 40,70 20,36 Z" fill="{d["d"]}"/>'
            f'<path d="M -20,36 C -40,70 -44,150 -38,192 L -24,192 C -28,140 -28,80 -10,40 Z" fill="{d["dl"]}"/>'
            f'<path d="M 12,40 C 28,80 30,140 26,192 L 38,192 C 44,150 40,70 20,36 Z" fill="{d["ds"]}"/>'
            f'<path d="M -13,48 C -20,90 -18,140 -12,172 L 12,172 C 18,140 20,90 13,48 Z" fill="{d["cr"]}"/><path d="M 2,50 C 12,90 12,140 8,172 L 12,172 C 18,140 20,90 13,48 Z" fill="{d["crs"]}"/></g>'
            f'<path d="M -20,120 L -9,120 L -9,198 L -20,198 Z" fill="{d["cr"]}"/><path d="M 9,120 L 20,120 L 20,198 L 9,198 Z" fill="{d["crs"]}"/>'
            f'<ellipse cx="-14" cy="199" rx="9" ry="4.5" fill="{d["cr"]}"/><ellipse cx="14" cy="199" rx="9" ry="4.5" fill="{d["crs"]}"/>'
            f'<path d="M -16,44 C -6,52 6,52 16,44" fill="none" stroke="{d["collar"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="-8" cy="49" r="1.7" fill="{d["gold"]}"/><circle cx="0" cy="50.5" r="1.7" fill="{d["gold"]}"/><circle cx="8" cy="49" r="1.7" fill="{d["gold"]}"/>')
    hd = g(dog_head_front(mood, look), 'translate(0,-2)' if not chest_out else 'translate(0,-8) rotate(-4)')
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{hd}</g></g></g>'

# ---------------------------------------------------------------- HUMANS (ancient Egyptian, house face)
SKIN = {'m': dict(skin='#c88a5e', sh='#a86c46', lit='#dca27a', deep='#8e5636'),
        'f': dict(skin='#d6a070', sh='#b87e54', lit='#e8b88c', deep='#9a6440'),
        'p': dict(skin='#c48a62', sh='#a46a46', lit='#d8a27c', deep='#8a5434')}
FACE = 'M -32,-14 C -32,-46 32,-46 32,-14 L 31,6 C 29,22 13,37 0,40 C -13,37 -29,22 -31,6 Z'

def human_head(kind='m', hair='short', brows=True, mouth='smile', look=0, expr='calm', blink=True):
    s = SKIN[kind]
    eye = 'M -21,-3 C -17,-8 -9,-8 -5,-1.5 C -9,1.2 -17,1.2 -21,-3 Z'
    kohl = 'M -23,-3 C -17,-10 -9,-10 -4,-1.6 L -5,-.6 C -9,-6.4 -17,-6.4 -21,-2.2 L -29,-5.4 Z'
    low = 'M -20,0 C -15,2.2 -10,2.2 -6,.6'
    back = front = ''
    if hair == 'wig':      # long black wig, straight bangs, braided side panels, gold band
        back = ('<path d="M -40,-20 C -46,-60 46,-60 40,-20 L 44,74 L 22,74 L 22,10 L -22,10 L -22,74 L -44,74 Z" fill="#17121a"/>'
                + ''.join(f'<path d="M {x},10 L {x},74" stroke="#2a2232" stroke-width="1.5"/>' for x in (-38, -32, -27, 27, 32, 38)))
        front = ('<path d="M -36,-12 C -38,-50 38,-50 36,-12 L 36,-20 C 20,-22 -20,-22 -36,-20 Z" fill="#17121a"/>'
                 '<path d="M -34,-22 C -20,-26 20,-26 34,-22 L 34,-18 C 20,-21 -20,-21 -34,-18 Z" fill="#2a2232"/>'
                 '<path d="M -36,-30 C -20,-35 20,-35 36,-30 L 36,-25 C 20,-30 -20,-30 -36,-25 Z" fill="#e0b04a"/>'
                 '<circle cx="0" cy="-33" r="4" fill="#3aa6a0"/><path d="M -24,-44 C -14,-50 -2,-50 6,-48 C -4,-44 -14,-40 -20,-34 Z" fill="#3a3046"/>'
                 '<path d="M -36,-12 L -36,40 L -30,40 L -30,0 Z M 36,-12 L 36,40 L 30,40 L 30,0 Z" fill="#17121a"/>')
    elif hair == 'short':
        front = ('<path d="M -33,-12 C -36,-44 -20,-54 0,-54 C 20,-54 36,-44 33,-12 C 30,-26 22,-34 0,-36 C -22,-34 -30,-26 -33,-12 Z" fill="#17121a"/>'
                 '<path d="M -26,-40 C -18,-50 -6,-52 4,-51 C -6,-46 -14,-42 -20,-34 Z" fill="#33303f"/>')
    elif hair in ('shaved', 'sidelock'):
        front = (f'<path d="M -32,-14 C -32,-50 32,-50 32,-14 C 30,-30 20,-40 0,-41 C -20,-40 -30,-30 -32,-14 Z" fill="{s["skin"]}"/>'
                 f'<path d="M 12,-44 C 26,-38 32,-26 32,-14 L 26,-14 C 26,-26 22,-36 12,-44 Z" fill="{s["sh"]}"/>'
                 f'<ellipse cx="-14" cy="-38" rx="9" ry="4" fill="{s["lit"]}" opacity=".9" transform="rotate(-18 -14 -38)"/>')
        if hair == 'sidelock':
            front += (''.join(f'<ellipse cx="34" cy="{-16+i*9}" rx="5" ry="5.5" fill="{"#17121a" if i%2==0 else "#2a2232"}"/>' for i in range(6))
                      + '<rect x="30" y="38" width="8" height="5" rx="2" fill="#e0b04a"/>')
    br = ''
    if brows:
        if kind == 'f':
            br = '<path d="M -22,-12 C -17,-15.5 -10,-15.5 -6,-12.6 L -6.4,-11 C -10,-13.4 -16,-13.4 -21.4,-10.6 Z" fill="#17121a"/>'
        else:
            br = '<path d="M -23,-12.6 L -6,-12.2 L -6,-9.4 L -22,-9.6 Z" fill="#17121a"/>'
        br += f'<path d="{mirror(br.split(chr(34))[1])}" fill="#17121a"/>'
    else:   # mourning: shaved eyebrows -> faint skin bumps only
        br = f'<path d="M -22,-11 C -16,-13 -10,-13 -6,-11.4 M 22,-11 C 16,-13 10,-13 6,-11.4" stroke="{s["sh"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    lip = '#a8504a' if kind == 'f' else '#8a4a40'
    m = {'smile': f'<path d="M -7,24 Q 0,28.5 7,24" fill="none" stroke="{lip}" stroke-width="2" stroke-linecap="round"/>' + ('<path d="M -6,24.5 Q 0,29.5 6,24.5 Q 0,26.5 -6,24.5 Z" fill="#c4626a"/>' if kind == 'f' else ''),
         'flat': f'<path d="M -6,25 L 6,25" stroke="{lip}" stroke-width="2" stroke-linecap="round"/>',
         'sad': f'<path d="M -6,27 Q 0,23.5 6,27" fill="none" stroke="{lip}" stroke-width="2" stroke-linecap="round"/>',
         'o': f'<ellipse cx="0" cy="25" rx="3.4" ry="4" fill="#6a2f30"/>',
         'talk': f'<ellipse cx="0" cy="25" rx="5" ry="3.6" fill="#6a2f30"/>'}[mouth]
    sadlids = ''
    if expr == 'sad':
        sadlids = (f'<path d="M -22,-4.5 C -17,-9 -9,-9 -4,-3.5 L -4,-6 L -22,-8 Z" fill="{s["skin"]}"/><path d="M 22,-4.5 C 17,-9 9,-9 4,-3.5 L 4,-6 L 22,-8 Z" fill="{s["skin"]}"/>')
    lidsb = ''
    if blink:
        lidsb = (f'<g class="blink"><path d="M -22,-3 C -17,-9.5 -9,-9.5 -4,-1.6 C -9,1.6 -17,1.6 -22,-3 Z" fill="{s["skin"]}"/><path d="M 22,-3 C 17,-9.5 9,-9.5 4,-1.6 C 9,1.6 17,1.6 22,-3 Z" fill="{s["skin"]}"/>'
                 f'<path d="M -22,-1.6 C -17,1.4 -9,1.4 -4,-1 L -29,-4.4 M 22,-1.6 C 17,1.4 9,1.4 4,-1 L 29,-4.4" stroke="#14100e" stroke-width="2" fill="none" stroke-linecap="round"/></g>')
    ear = f'<ellipse cx="-32" cy="2" rx="5" ry="8" fill="{s["skin"]}"/><ellipse cx="32" cy="2" rx="5" ry="8" fill="{s["deep"]}"/>'
    earring = '<circle cx="-32" cy="13" r="3.2" fill="#e0b04a"/><circle cx="32" cy="13" r="3.2" fill="#b07e2a"/>' if kind == 'f' else ''
    return f'''<g class="humanHead">{back}{ear}{earring}
<path d="{FACE}" fill="{s['skin']}"/>
<path d="M 16,-34 C 30,-28 34,-14 32,4 C 30,22 14,37 0,40 C 11,32 19,20 20,4 C 21,-10 19,-22 16,-34 Z" fill="{s['sh']}"/>
<path d="M -33,-12 C -33,-30 -28,-38 -22,-41 C -28,-32 -29,-20 -29,-10 L -28,6 C -27,18 -21,28 -15,34 C -23,30 -29,20 -31,6 Z" fill="{s['lit']}"/>
<path d="M 2,3 L 6.5,15 L 1,17 Z" fill="{s['sh']}"/>
<ellipse cx="-18" cy="12" rx="6" ry="3" fill="#d9776a" opacity=".3"/><ellipse cx="18" cy="12" rx="6" ry="3" fill="#c46a5e" opacity=".3"/>
<path d="{eye}" fill="#fbf4ea"/><path d="{mirror(eye)}" fill="#efe2d4"/>
<circle cx="{-13+look}" cy="-2.6" r="4.3" fill="#5a3422"/><circle cx="{13+look}" cy="-2.6" r="4.3" fill="#5a3422"/>
<circle cx="{-13+look}" cy="-2.2" r="3.1" fill="#7a4a2c" opacity=".6"/><circle cx="{13+look}" cy="-2.2" r="3.1" fill="#7a4a2c" opacity=".6"/>
<circle cx="{-13+look}" cy="-2.6" r="2.3" fill="#140c08"/><circle cx="{13+look}" cy="-2.6" r="2.3" fill="#140c08"/>
<circle cx="{-14.6+look}" cy="-4.2" r="1.3" fill="#fff"/><circle cx="{11.4+look}" cy="-4.2" r="1.3" fill="#fff"/>
<circle cx="{-11.6+look}" cy="-1" r=".6" fill="#fff" opacity=".8"/><circle cx="{14.4+look}" cy="-1" r=".6" fill="#fff" opacity=".8"/>
<path d="{kohl}" fill="#120e10"/><path d="{mirror(kohl)}" fill="#120e10"/>
<path d="{low} M {mirror(low)[2:]}" fill="none" stroke="#120e10" stroke-width="1.2"/>
{sadlids}{lidsb}{br}
<g class="mouthH">{m}</g>{front}</g>'''

def collar(y=46, w=34, rows=(LAPIS, '#e0b04a', TURQ, CARN, '#e0b04a')):
    out = ''
    for i, c in enumerate(rows):
        r = w + i * 7
        out += f'<path d="M {-r},{y-8} C {-r},{y+i*7+12} {r},{y+i*7+12} {r},{y-8}" fill="none" stroke="{c}" stroke-width="6.5"/>'
    return out

def human(kind='m', t='', hair='short', brows=True, mouth='smile', look=0, expr='calm', filt=None, pose='stand', outfit=None, prop=''):
    """Front view standing, ~5.6 heads. kinds: m (man), f (woman), p (prince: sem-priest leopard skin + sidelock)."""
    s = SKIN[kind]
    fl = f' filter="url(#{filt})"' if filt else ''
    outfit = outfit or ('dress' if kind == 'f' else ('leopard' if kind == 'p' else 'kilt'))
    neck = f'<rect x="-9" y="20" width="18" height="36" fill="{s["skin"]}"/><path d="M -9,26 L 9,26 L 9,44 Q 0,40 -9,47 Z" fill="{s["sh"]}"/>'
    arms_down = (f'<path d="M -50,58 L -38,62 L -38,170 L -42,232 L -54,232 L -56,170 Z" fill="{s["skin"]}"/><path d="M -50,58 L -46,59 L -50,232 L -54,232 L -56,170 Z" fill="{s["lit"]}"/>'
                 f'<path d="M 50,58 L 38,62 L 38,170 L 42,232 L 54,232 L 56,170 Z" fill="{s["sh"]}"/>'
                 f'<ellipse cx="-48" cy="240" rx="8" ry="12" fill="{s["skin"]}"/><ellipse cx="48" cy="240" rx="8" ry="12" fill="{s["sh"]}"/>'
                 f'<rect x="-56" y="196" width="18" height="6" rx="2" fill="#e0b04a"/><rect x="38" y="196" width="18" height="6" rx="2" fill="#b07e2a"/>')
    if pose == 'mourn':   # hands clasped at the chest
        arms_down = (f'<path d="M -50,58 L -38,62 L -40,140 L -10,150 L -12,166 L -52,152 Z" fill="{s["skin"]}"/>'
                     f'<path d="M 50,58 L 38,62 L 40,140 L 10,150 L 12,166 L 52,152 Z" fill="{s["sh"]}"/>'
                     f'<ellipse cx="0" cy="156" rx="14" ry="11" fill="{s["skin"]}"/>')
    legs = (f'<path d="M -30,300 L -8,300 L -10,452 L -30,452 Z" fill="{s["skin"]}"/><path d="M 8,300 L 30,300 L 30,452 L 10,452 Z" fill="{s["sh"]}"/>'
            f'<path d="M -36,452 L -6,452 L -4,462 L -38,462 Z" fill="#c9a26a"/><path d="M 36,452 L 6,452 L 4,462 L 38,462 Z" fill="#a8824e"/>')
    if outfit == 'kilt':
        torso = (f'<path d="M -12,48 L 12,48 C 30,50 46,56 50,64 L 44,120 L 40,206 L -40,206 L -44,120 L -50,64 C -46,56 -30,50 -12,48 Z" fill="{s["skin"]}"/>'
                 f'<path d="M 22,52 C 36,56 46,60 50,64 L 44,120 L 40,206 L 28,206 C 32,150 32,100 22,52 Z" fill="{s["sh"]}"/>'
                 f'<path d="M -50,64 C -46,56 -30,50 -20,50 C -28,80 -34,130 -32,206 L -40,206 L -44,120 Z" fill="{s["lit"]}"/>'
                 f'<path d="M -44,196 L 44,196 L 50,310 L -50,310 Z" fill="#f4efe4"/><path d="M 20,196 L 44,196 L 50,310 L 26,310 Z" fill="#d8d0c2"/>'
                 + ''.join(f'<path d="M {x},210 L {x*1.12:.0f},308" stroke="#d8d0c2" stroke-width="1.4"/>' for x in range(-36, 20, 8))
                 + '<rect x="-46" y="192" width="92" height="12" fill="#e0b04a"/><rect x="-6" y="204" width="12" height="70" fill="#e8e0d0"/>')
        legs = legs.replace('M -30,300', 'M -30,306').replace('M 8,300', 'M 8,306')
    elif outfit == 'dress':
        torso = (f'<path d="M -12,48 L 12,48 C 30,50 42,56 46,64 L 42,120 L 34,200 L -34,200 L -42,120 L -46,64 C -42,56 -30,50 -12,48 Z" fill="{s["skin"]}"/>'
                 f'<path d="M -34,96 C -38,150 -46,300 -44,452 L 44,452 C 46,300 38,150 34,96 Z" fill="#f6f1e6"/>'
                 f'<path d="M 14,98 C 22,160 26,300 26,452 L 44,452 C 46,300 38,150 34,96 Z" fill="#d9d0c0"/>'
                 f'<path d="M -34,96 C -40,160 -44,300 -44,452 L -32,452 C -34,300 -30,160 -24,98 Z" fill="#ffffff"/>'
                 + ''.join(f'<path d="M {x},120 L {x*1.25:.0f},450" stroke="#ddd4c4" stroke-width="1.2"/>' for x in (-20, -8, 4, 16))
                 + f'<path d="M -24,96 L -18,56 M 24,96 L 18,56" stroke="#f6f1e6" stroke-width="7"/><path d="M -34,98 C -10,104 10,104 34,98" fill="none" stroke="#e0b04a" stroke-width="3"/>'
                 + '<g class="hem"><path d="M -44,436 C -20,442 20,442 44,436 L 44,452 L -44,452 Z" fill="#e8e0d0"/></g>')
        legs = (f'<path d="M -30,452 L -10,452 L -8,462 L -32,462 Z" fill="#c9a26a"/><path d="M 30,452 L 10,452 L 8,462 L 32,462 Z" fill="#a8824e"/>')
    else:   # leopard: sem-priest's panther skin over a long white kilt
        torso = (f'<path d="M -12,48 L 12,48 C 30,50 46,56 50,64 L 44,120 L 40,206 L -40,206 L -44,120 L -50,64 C -46,56 -30,50 -12,48 Z" fill="{s["skin"]}"/>'
                 f'<path d="M 22,52 C 36,56 46,60 50,64 L 44,120 L 40,206 L 28,206 C 32,150 32,100 22,52 Z" fill="{s["sh"]}"/>'
                 f'<path d="M -44,190 L 44,190 L 50,420 L -50,420 Z" fill="#f4efe4"/><path d="M 20,190 L 44,190 L 50,420 L 26,420 Z" fill="#d8d0c2"/>'
                 f'<path d="M -46,70 C -20,60 30,62 48,80 L 46,250 C 20,262 -20,262 -44,250 Z" fill="#d9a64e"/>'
                 f'<path d="M 20,68 C 34,72 44,76 48,80 L 46,250 C 40,254 34,256 28,257 C 30,190 30,120 20,68 Z" fill="#b8843a"/>'
                 + ''.join(f'<circle cx="{x}" cy="{y}" r="4.2" fill="#3a2414" opacity=".85"/><circle cx="{x}" cy="{y}" r="1.6" fill="#d9a64e"/>' for x, y in [(-30, 90), (-10, 84), (12, 92), (30, 104), (-24, 120), (2, 116), (24, 134), (-32, 150), (-8, 146), (16, 160), (-22, 182), (4, 178), (28, 196), (-30, 214), (-6, 210), (18, 226)])
                 + '<path d="M -46,70 L -58,92 L -48,96 Z" fill="#d9a64e"/><rect x="-46" y="186" width="92" height="10" fill="#e0b04a" opacity=".9"/>')
        legs = (f'<path d="M -30,420 L -10,420 L -10,452 L -30,452 Z" fill="{s["skin"]}"/><path d="M 10,420 L 30,420 L 30,452 L 10,452 Z" fill="{s["sh"]}"/>'
                f'<path d="M -36,452 L -6,452 L -4,462 L -38,462 Z" fill="#c9a26a"/><path d="M 36,452 L 6,452 L 4,462 L 38,462 Z" fill="#a8824e"/>')
    head = human_head(kind, hair, brows, mouth, look, expr)
    return (f'<g transform="{t}"><g{fl}>{legs}<g class="breathe">{neck}{torso}{collar()}{arms_down}{prop}'
            f'<g class="headBob">{head}</g></g></g></g>')

# ---------------------------------------------------------------- GODS
def bastet(t='', bronze=True, filt=None):
    """Bastet as a woman with a cat's head, holding a sistrum. bronze=True renders it as a temple statue."""
    o = C
    head = (f'<g transform="translate(0,-6) scale(.9)">'
            f'<path d="M -42,-22 L -36,-74 L -10,-44 Z" fill="#2a2430"/><path d="M 42,-22 L 36,-74 L 10,-44 Z" fill="#1c1820"/>'
            f'<path d="M -34,-32 L -32,-62 L -18,-44 Z" fill="#4a3a4a"/><path d="M 34,-32 L 32,-62 L 18,-44 Z" fill="#3a2e3a"/>'
            f'<path d="M -40,-6 C -42,-34 -24,-48 0,-48 C 24,-48 42,-34 40,-6 C 38,14 22,26 10,36 L 0,44 L -10,36 C -22,26 -38,14 -40,-6 Z" fill="#2a2430"/>'
            f'<path d="M 14,-44 C 32,-36 42,-20 40,-6 C 38,14 22,26 10,36 C 20,20 26,6 26,-8 C 26,-24 22,-36 14,-44 Z" fill="#1c1820"/>'
            f'<path d="M -28,-12 C -24,-20 -14,-20 -10,-12 C -14,-6 -24,-6 -28,-12 Z" fill="#e0b04a"/><path d="M 28,-12 C 24,-20 14,-20 10,-12 C 14,-6 24,-6 28,-12 Z" fill="#e0b04a"/>'
            f'<ellipse cx="-19" cy="-12" rx="1.8" ry="4" fill="#14100e"/><ellipse cx="19" cy="-12" rx="1.8" ry="4" fill="#14100e"/>'
            f'<path d="M -30,-12 L -36,-16 M 30,-12 L 36,-16" stroke="#e0b04a" stroke-width="1.4"/>'
            f'<path d="M -4,18 L 4,18 L 0,23 Z" fill="#4a3a4a"/><circle cx="-26" cy="-2" r="1" fill="#e0b04a"/>'
            f'<circle cx="38" cy="-30" r="5" fill="none" stroke="#e0b04a" stroke-width="2.4"/><circle cx="38" cy="-24" r="2.4" fill="#e0b04a"/></g>')
    body = (f'<path d="M -12,48 L 12,48 C 30,50 42,56 46,64 L 42,120 L 34,200 L -34,200 L -42,120 L -46,64 C -42,56 -30,50 -12,48 Z" fill="#2a2430"/>'
            f'<path d="M -34,96 C -38,150 -46,300 -44,452 L 44,452 C 46,300 38,150 34,96 Z" fill="#2f7a6a"/>'
            f'<path d="M 14,98 C 22,160 26,300 26,452 L 44,452 C 46,300 38,150 34,96 Z" fill="#245a50"/>'
            + ''.join(f'<path d="M -40,{y} C -10,{y+6} 10,{y+6} 40,{y}" fill="none" stroke="#e0b04a" stroke-width="1.6" opacity=".8"/>' for y in (160, 240, 320, 400))
            + collar(46, 34, (LAPIS, '#e0b04a', TURQ, '#e0b04a'))
            + f'<path d="M -50,58 L -38,62 L -36,150 L -60,180 L -66,170 L -52,140 Z" fill="#2a2430"/><path d="M 50,58 L 38,62 L 38,170 L 42,232 L 54,232 L 56,170 Z" fill="#1c1820"/>'
            + '<g transform="translate(-64,176)"><path d="M 0,0 L 0,40" stroke="#e0b04a" stroke-width="4"/><path d="M -12,0 C -14,-30 14,-30 12,0" fill="none" stroke="#e0b04a" stroke-width="4"/>'
              '<path d="M -10,-10 L 10,-10 M -10,-18 L 10,-18" stroke="#e0b04a" stroke-width="2"/><circle cx="0" cy="-30" r="4" fill="#e0b04a"/></g>'
            + '<path d="M -30,452 L -10,452 L -8,462 L -32,462 Z" fill="#2a2430"/><path d="M 30,452 L 10,452 L 8,462 L 32,462 Z" fill="#1c1820"/>')
    flt = ' filter="url(#bronze)"' if bronze else (f' filter="url(#{filt})"' if filt else '')
    return f'<g transform="{t}"><g{flt}>{body}{head}</g></g>'

def anubis(t='', filt=None):
    """Anubis in Egyptian-art convention: profile head and legs, frontal torso. Facing right."""
    fl = f' filter="url(#{filt})"' if filt else ''
    sk, sks = '#6e4430', '#54321f'
    head = f'''<g transform="translate(4,-4)">
<path d="M -30,-20 C -36,10 -34,50 -26,80 L -6,80 L -8,-10 Z" fill="#2f5fa8"/>
{''.join(f'<path d="M {-32+i*1},{-10+i*12} L {-8},{-6+i*12}" stroke="#e0b04a" stroke-width="3.4"/>' for i in range(8))}
<g class="earTw"><path d="M -4,-50 L -8,-104 L 18,-56 Z" fill="#1a1820"/><path d="M -1,-56 L -4,-92 L 12,-58 Z" fill="#3a3040"/></g>
<path d="M -22,-30 C -18,-56 10,-64 26,-54 L 74,-36 C 82,-33 82,-26 74,-24 L 30,-18 C 8,-14 -18,-10 -22,-30 Z" fill="#1a1820"/>
<path d="M -22,-30 C -18,-56 10,-64 26,-54 L 74,-36 C 50,-44 10,-52 -22,-30 Z" fill="#3a3846"/>
<ellipse cx="78" cy="-31" rx="4.5" ry="3.6" fill="#0a090c"/>
<path d="M 8,-40 C 14,-46 24,-46 28,-40 C 24,-36 14,-36 8,-40 Z" fill="#e0b04a"/><circle cx="19" cy="-41" r="2" fill="#0a090c"/>
<path d="M 6,-40 C 14,-48 24,-48 30,-40 L 40,-42" fill="none" stroke="#e0b04a" stroke-width="1.6"/>
<path d="M 30,-22 L 70,-26" stroke="#0a090c" stroke-width="1.6"/>
</g>'''
    body = f'''
<path d="M -12,10 L 12,10 L 12,40 L -12,40 Z" fill="{sk}"/>
<path d="M -14,36 L 14,36 C 34,40 50,48 54,58 L 48,120 L 42,196 L -42,196 L -48,120 L -54,58 C -50,48 -34,40 -14,36 Z" fill="{sk}"/>
<path d="M 24,40 C 40,46 50,52 54,58 L 48,120 L 42,196 L 30,196 C 34,140 34,90 24,40 Z" fill="{sks}"/>
{collar(40, 36, (LAPIS, '#e0b04a', TURQ, '#e0b04a', CARN))}
<path d="M -44,190 L 44,190 L 70,300 L -30,300 Z" fill="#f4efe4"/><path d="M 10,192 L 44,190 L 70,300 L 40,300 Z" fill="#d8d0c2"/>
<rect x="-46" y="184" width="92" height="12" fill="#e0b04a"/>
<path d="M -54,58 L -42,62 L -46,170 L -58,172 Z" fill="{sk}"/><circle cx="-52" cy="180" r="9" fill="{sk}"/>
<g transform="translate(-52,190)"><path d="M 0,0 L 0,30" stroke="#e0b04a" stroke-width="5"/><path d="M -14,4 L 14,4" stroke="#e0b04a" stroke-width="5"/><ellipse cx="0" cy="-12" rx="8" ry="11" fill="none" stroke="#e0b04a" stroke-width="5"/></g>
<path d="M 54,58 L 42,62 L 46,140 L 80,146 L 82,132 L 56,128 Z" fill="{sks}"/><circle cx="84" cy="140" r="9" fill="{sks}"/>
<g><path d="M 84,-120 L 84,460" stroke="#d6a640" stroke-width="5"/><path d="M 84,-120 C 96,-130 104,-124 100,-114 L 84,-110" fill="#d6a640"/><path d="M 84,460 L 78,474 M 84,460 L 90,474" stroke="#d6a640" stroke-width="4"/></g>
<path d="M -20,300 L 0,300 L -6,452 L -24,452 Z" fill="{sk}"/><path d="M 20,300 L 42,300 L 60,452 L 42,452 Z" fill="{sks}"/>
<path d="M -30,452 L 6,452 L 8,462 L -32,462 Z" fill="#c9a26a"/><path d="M 36,452 L 74,452 L 76,462 L 34,462 Z" fill="#a8824e"/>'''
    return f'<g transform="{t}"><g{fl}><g class="breathe">{body}{head}</g></g></g>'

def mouse(t='', run=True):
    return (f'<g transform="{t}"><g class="{"scurry" if run else ""}"><path d="M 18,-4 C 34,-4 44,-12 52,-6" fill="none" stroke="#c8a4a0" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M -20,-6 C -18,-20 14,-22 20,-8 C 22,-2 18,0 14,0 L -14,0 C -20,0 -22,-2 -20,-6 Z" fill="#8a8494"/>'
            f'<path d="M -20,-6 C -18,-20 14,-22 20,-8 C 6,-16 -10,-14 -20,-6 Z" fill="#a6a0b0"/>'
            f'<path d="M -20,-6 L -28,-4 L -20,-1 Z" fill="#8a8494"/><circle cx="-29" cy="-4" r="1.6" fill="#e8a0a8"/>'
            f'<circle cx="-12" cy="-16" r="5" fill="#a6a0b0"/><circle cx="-12" cy="-16" r="3" fill="#e8b0b4"/><circle cx="-18" cy="-8" r="1.4" fill="#141018"/>'
            f'<path d="M -10,0 L -12,3 M 8,0 L 10,3" stroke="#6a6474" stroke-width="2"/></g></g>')

EG_DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="bronze" color-interpolation-filters="sRGB" x="-10%" y="-10%" width="120%" height="120%"><feColorMatrix type="saturate" values="0" result="gr"/>
<feComponentTransfer in="gr" result="br"><feFuncR type="table" tableValues=".10 .42 .78 .98"/><feFuncG type="table" tableValues=".07 .28 .56 .82"/><feFuncB type="table" tableValues=".05 .16 .30 .50"/></feComponentTransfer>
<feOffset in="SourceAlpha" dx="-3" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation=".8" result="eb"/>
<feFlood flood-color="#ffe2a0"/><feComposite in2="eb" operator="in" result="rim"/><feMerge><feMergeNode in="br"/><feMergeNode in="rim"/></feMerge></filter>
<filter id="papyrus" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9 .02" numOctaves="2" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 .45  0 0 0 0 .34  0 0 0 0 .18  0 0 0 .45 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="stone" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="4" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  0 0 0 .5 -.1"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="xray" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 .55  0 0 0 0 .9  0 0 0 0 1  .33 .33 .33 0 0"/></filter>
<filter id="mblur" x="-40%" y="-10%" width="180%" height="120%"><feGaussianBlur stdDeviation="9 0"/></filter>
<linearGradient id="skyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f74b8"/><stop offset=".55" stop-color="#8db8de"/><stop offset="1" stop-color="#e6dcc8"/></linearGradient>
<linearGradient id="skyDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a5c"/><stop offset=".45" stop-color="#5a5a96"/><stop offset=".75" stop-color="#d89a8a"/><stop offset="1" stop-color="#f2c79a"/></linearGradient>
<linearGradient id="skyNightE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b22"/><stop offset=".6" stop-color="#16204a"/><stop offset="1" stop-color="#2a3266"/></linearGradient>
<linearGradient id="nile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f9ab0"/><stop offset=".5" stop-color="#2f7484"/><stop offset="1" stop-color="#1d4e5e"/></linearGradient>
<linearGradient id="nileDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8a0a8"/><stop offset=".5" stop-color="#5a6a96"/><stop offset="1" stop-color="#26345c"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2c690"/><stop offset="1" stop-color="#b8925e"/></linearGradient>
<linearGradient id="sandDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c49a86"/><stop offset="1" stop-color="#6a5068"/></linearGradient>
<linearGradient id="palaceWall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2ead8"/><stop offset=".6" stop-color="#ddd0b6"/><stop offset="1" stop-color="#b8a88e"/></linearGradient>
<linearGradient id="templeDark" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3a52"/><stop offset=".6" stop-color="#262840"/><stop offset="1" stop-color="#14162a"/></linearGradient>
<linearGradient id="tomb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2c3e"/><stop offset="1" stop-color="#14141f"/></linearGradient>
<linearGradient id="papyrusG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#efe0b8"/><stop offset="1" stop-color="#d4bd8c"/></linearGradient>
<linearGradient id="goldG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d98a"/><stop offset="1" stop-color="#c08a2e"/></linearGradient>
<linearGradient id="beamSun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2d8" stop-opacity=".45"/><stop offset="1" stop-color="#fff2d8" stop-opacity="0"/></linearGradient>
<linearGradient id="beamCool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".38"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>
<radialGradient id="sunGlow"><stop offset="0" stop-color="#fff6e0" stop-opacity=".9"/><stop offset=".25" stop-color="#ffe2b0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe2b0" stop-opacity="0"/></radialGradient>
<radialGradient id="duskSun"><stop offset="0" stop-color="#ffe6c0" stop-opacity=".95"/><stop offset=".3" stop-color="#f6b088" stop-opacity=".35"/><stop offset="1" stop-color="#f6b088" stop-opacity="0"/></radialGradient>
<radialGradient id="scanGlow"><stop offset="0" stop-color="#8fe6ff" stop-opacity=".5"/><stop offset="1" stop-color="#8fe6ff" stop-opacity="0"/></radialGradient>
</defs></svg>'''

EXTRA_CSS = '''
svg .earTw,svg .tailTip,svg .wag,svg .walkA,svg .walkB,svg .gallop,svg .scurry,svg .frond,svg .reed,svg .shimmer,svg .fly,svg .lickPaw,svg .lickHead,svg .headBob,svg .tailUp,svg .hem,svg .flameE,svg .pop{transform-box:fill-box}
.earTw{animation:earTw 5.2s infinite;transform-origin:50% 100%}
@keyframes earTw{0%,88%,100%{transform:rotate(0)}90%{transform:rotate(-9deg)}92%{transform:rotate(4deg)}94%{transform:rotate(0)}}
.tailTip{animation:tailTip 3.4s ease-in-out infinite;transform-origin:100% 50%}
@keyframes tailTip{0%,100%{transform:rotate(0)}50%{transform:rotate(-6deg)}}
.tailUp{animation:tailUp 1.6s ease-in-out infinite alternate;transform-origin:100% 100%}
@keyframes tailUp{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}
.wag{animation:wag .32s ease-in-out infinite alternate}
@keyframes wag{from{transform:rotate(-12deg)}to{transform:rotate(14deg)}}
.walkA{animation:walk .5s ease-in-out infinite alternate}.walkB{animation:walk .5s ease-in-out infinite alternate-reverse}
@keyframes walk{from{transform:rotate(-16deg)}to{transform:rotate(16deg)}}
.gallop{animation:gallop .28s ease-in-out infinite alternate}
@keyframes gallop{from{transform:translateY(0) rotate(-2deg)}to{transform:translateY(-10px) rotate(2deg)}}
.scurry{animation:scurry .12s linear infinite alternate}
@keyframes scurry{from{transform:translateY(0)}to{transform:translateY(-2px)}}
.frond{animation:frond 4.5s ease-in-out infinite alternate;transform-origin:0 0}
@keyframes frond{from{transform:rotate(-3deg)}to{transform:rotate(4deg)}}
.reed{animation:reed 3.2s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes reed{from{transform:skewX(-4deg)}to{transform:skewX(5deg)}}
.shimmer{animation:shimmer 3s linear infinite}
@keyframes shimmer{from{transform:translateX(0)}to{transform:translateX(-60px)}}
.fly{animation:fly 14s linear infinite}
@keyframes fly{from{transform:translateX(-120px)}to{transform:translateX(700px)}}
.lickPaw{animation:lick .45s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes lick{from{transform:rotate(0)}to{transform:rotate(-7deg) translateY(-3px)}}
.lickHead{animation:lickH .45s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes lickH{from{transform:rotate(-10deg)}to{transform:rotate(-14deg)}}
.headBob{animation:hb 4s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes hb{from{transform:rotate(-1deg)}to{transform:rotate(1.2deg)}}
.hem{animation:hem 2.6s ease-in-out infinite alternate;transform-origin:50% 0}
@keyframes hem{from{transform:skewX(-2deg)}to{transform:skewX(2deg)}}
.flameE{animation:flame .8s ease-in-out infinite alternate;transform-origin:50% 100%}
.dustdrift{animation:dustdrift 12s linear infinite}
@keyframes dustdrift{from{transform:translateX(0)}to{transform:translateX(80px)}}
'''
