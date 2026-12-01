"""Cover for 'The Secret of Santa Claus' on the channel cover template (same fixed slots as cover/cover.py).
python3 cover_santa.py -> cover.html ; node render_cover.js -> out/cover.png (1080x1920)"""
import json, random
from kit import DEFS as KDEFS, stars, aurora, snow, pine, reindeer, glow, motes
from shots import korva, fells, forest_band

T = json.load(open('../../cover/cover_template.json'))
S = T['slots']
EP = {'episode': 'ตอนพิเศษคริสต์มาส', 'title1': 'ความลับของ', 'title2_before': '', 'title2_hl': 'ซานตาคลอส', 'title2_after': '',
      'rule': 'ตำนานฟินแลนด์ • ภูเขาที่ได้ยินคำขอ'}

sil = '#0b0f24'
team = ''.join(reindeer(f'translate({i*-108},{(i%2)*7}) scale(.46)', silhouette=sil, gallop=True) for i in range(4))
sleigh = (f'<g transform="translate(-500,8)"><path d="M -58,-10 L 58,-10 C 78,-10 88,-30 82,-48 L 68,-44 C 70,-32 64,-25 54,-25 L -38,-25 C -48,-48 -58,-58 -68,-58 Z" fill="{sil}"/>'
          f'<path d="M -78,6 L 88,6 C 98,6 102,-2 98,-8" fill="none" stroke="{sil}" stroke-width="4"/><path d="M -20,-25 C -16,-58 20,-58 24,-25 Z" fill="{sil}"/>'
          f'<circle cx="-4" cy="-56" r="11" fill="{sil}"/><path d="M -10,-64 L 8,-78 L 14,-62 Z" fill="{sil}"/></g><path d="M -440,-18 L -40,-18" stroke="{sil}" stroke-width="1.3"/>')
r = random.Random(3)
ART = f'''
<rect width="540" height="960" fill="url(#cvSky)"/>
{stars(9, 170, (0, 0, 540, 760))}
{aurora(330, 1)}
<circle cx="300" cy="560" r="520" fill="url(#moonGlow)"/>
<circle cx="300" cy="560" r="128" fill="#eef1fb"/><circle cx="336" cy="532" r="22" fill="#dde3f3"/><circle cx="256" cy="602" r="15" fill="#dde3f3"/><circle cx="318" cy="630" r="10" fill="#dde3f3"/>
<g transform="translate(610,560) scale(.92)">{team}{sleigh}</g>
<g transform="translate(0,330)">{fells()}</g>
<g transform="translate(0,190)">{korva(290, 600, 1.05)}</g>
<g transform="translate(150,788)"><rect x="-12" y="-9" width="24" height="14" fill="#2a2030"/><path d="M -16,-9 L 0,-21 L 16,-9 Z" fill="#dfe6fb"/><rect x="-5" y="-5" width="5" height="5" fill="#ffd08a"/></g>
{glow(148, 784, 46, 'lampGlow', cls='')}
<path d="M -40,820 C 140,800 320,812 580,790 L 580,960 L -40,960 Z" fill="url(#snowGround)"/>
{forest_band(850, 41, 22, 60, 110, ('#16223e', '#263862', '#0b1222', '#c9d6f2'), x0=-40, x1=580)}
<g filter="url(#b4)">{forest_band(1010, 42, 6, 230, 320, ('#070c18', '#0e1628', '#03050a', '#8a9ac4'), x0=-120, x1=660)}</g>
{snow(7, 90, .6, 1.4, .75, dur=12)}{snow(8, 26, 1.6, 2.6, .85, dur=8)}
{motes(5, (180, 440, 420, 700), 18, '#eef2ff')}
<rect width="540" height="470" fill="url(#cvTop)"/>
<rect width="540" height="960" fill="url(#cvVig)"/>
<rect width="540" height="960" filter="url(#grain)" opacity=".08" style="mix-blend-mode:screen"/>
'''
CDEFS = '''<defs>
<linearGradient id="cvSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040b"/><stop offset=".45" stop-color="#0d1236"/><stop offset=".8" stop-color="#1d2552"/><stop offset="1" stop-color="#2b3266"/></linearGradient>
<linearGradient id="cvTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030a" stop-opacity=".92"/><stop offset=".7" stop-color="#05030a" stop-opacity=".45"/><stop offset="1" stop-color="#05030a" stop-opacity="0"/></linearGradient>
<radialGradient id="cvVig" cx="50%" cy="58%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
</defs>'''
TEXT = f'''
<g id="logo" transform="translate({S['logo'][0]},{S['logo'][1]})"><ellipse rx="22" ry="16.5" fill="#7a1fff"/>
  <path d="M -16.5,0 C -9,-9.5 9,-9.5 16.5,0 C 9,9.5 -9,9.5 -16.5,0 Z" fill="#05040a"/><circle r="4.6" fill="#d6b0ff"/></g>
<text id="episode" x="{S['margin_left']}" y="{S['episode_y']}" class="t" font-size="{S['episode_size']}" font-weight="500" fill="#c9b8ec" letter-spacing=".5">{EP['episode']}</text>
<g class="t" font-weight="700" font-size="{S['title_size']}" fill="#ffffff" stroke="#07050c" stroke-width="3" paint-order="stroke">
  <text id="title1" x="{S['margin_left']}" y="{S['title1_y']}">{EP['title1']}</text>
  <text id="title2" x="{S['margin_left']}" y="{S['title2_y']}">{EP['title2_before']}<tspan fill="#c9a8ff">{EP['title2_hl']}</tspan>{EP['title2_after']}</text>
</g>
<g id="rule" transform="translate({S['margin_left']},{S['rule_y']})">
  <rect width="0" height="{S['rule_h']}" rx="7" fill="#8e1b24"/>
  <text x="14" y="{S['rule_h']/2 + S['rule_size']*0.36:.1f}" class="t" font-size="{S['rule_size']}" font-weight="600" fill="#fff4f2">{EP['rule']}</text>
</g>'''
html = f'''<!doctype html><meta charset="utf-8"><title>Odd Hours cover</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&display=swap">
<style>html,body{{margin:0;background:#000}}svg#cover{{display:block;width:540px;height:960px}}.t{{font-family:"IBM Plex Sans Thai","Noto Sans Thai",sans-serif}}</style>
{KDEFS}<svg id="cover" viewBox="0 0 540 960" xmlns="http://www.w3.org/2000/svg">{CDEFS}{ART}{TEXT}</svg>
<script>
document.fonts.ready.then(() => {{
  const g = document.querySelector('#rule'), t = g.querySelector('text');
  g.querySelector('rect').setAttribute('width', (t.getBBox().width + 28).toFixed(1));
  const maxR = 540 - {S['margin_right']};
  for (const id of ['title1', 'title2', 'rule']) {{ const b = document.getElementById(id).getBBox(); const x = id==='rule' ? {S['margin_left']} + b.width : b.x + b.width; if (x > maxR) document.body.dataset.overflow = id; }}
  document.body.dataset.ready = '1';
}});
</script>'''
open('cover.html', 'w').write(html); print('cover.html built')
