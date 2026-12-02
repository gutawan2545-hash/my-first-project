"""Cover for 'แมว VS หมา ของอียิปต์โบราณ' on the channel cover template (same fixed slots as cover/cover.py):
eye logo top-left, episode label, two-line title with one lavender word, dark-red rule tag. Text stays in the top half;
the bottom half is the episode's hero picture: the approved shot-1 scene (cat and dog on the temple terrace at sunset).
usage: python3 cover_egypt.py -> cover_egypt.html ; node render_cover_egypt.js -> ../../out/cover_egypt.png"""
import json, re, sys
sys.path.insert(0, '../../cover')

EP = {
    'episode': 'Odd Hours · เรื่องเล่าอียิปต์โบราณ',
    'title1': 'แมว VS หมา',
    'title2_before': 'ยุค', 'title2_hl': 'อียิปต์', 'title2_after': '',
    'rule': 'ใครคือสัตว์เลี้ยงเบอร์ 1?',
}
SLOT = json.load(open('../../cover/cover_template.json'))['slots']      # the channel's fixed positions
S = SLOT

src = open('test-frame-01.html').read()
house = src[src.index('<!--DEFS-->'):src.index('<!--/DEFS-->')]          # house CSS + character/light defs
tf_defs = src[src.index('<defs>', src.index('<svg viewBox="0 0 540 960"')):src.index('</defs>', src.index('<svg viewBox="0 0 540 960"')) + 7]
scene = src[src.index('<g class="cam">') + len('<g class="cam">'):src.index('</g><!-- /cam -->')]

ART = f'''
<rect width="540" height="960" fill="#07050c"/>
<rect width="540" height="200" fill="#1e1a46"/>   <!-- sky top colour continues above the scene: no seam -->
<g transform="translate(-27,175) scale(1.1)">{scene}</g>
<rect width="540" height="560" fill="url(#cv-topfade)"/>
<rect width="540" height="960" fill="url(#cv-vig)"/>
<rect width="540" height="960" filter="url(#cv-grain)" opacity=".08" style="mix-blend-mode:screen"/>
<rect width="540" height="960" filter="url(#cv-grain)" opacity=".05" style="mix-blend-mode:overlay"/>
'''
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
</g>
'''
DEFS = '''<defs>
<linearGradient id="cv-topfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07050c" stop-opacity=".97"/><stop offset=".55" stop-color="#0d0814" stop-opacity=".8"/><stop offset="1" stop-color="#0d0814" stop-opacity="0"/></linearGradient>
<radialGradient id="cv-vig" cx="50%" cy="62%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>
<filter id="cv-grain" filterUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><feTurbulence type="fractalNoise" baseFrequency="1.9" numOctaves="1" seed="4"/><feColorMatrix type="saturate" values="0"/></filter>
</defs>'''

html = f'''<!doctype html><meta charset="utf-8"><title>Odd Hours cover · Egypt</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&display=swap">
<style>html,body{{margin:0;background:#000}}#cover{{display:block;width:540px;height:960px}}.t{{font-family:"IBM Plex Sans Thai","Noto Sans Thai",sans-serif}}</style>
{house}<style>#cover *{{animation:none!important}}</style>
<svg id="cover" viewBox="0 0 540 960" xmlns="http://www.w3.org/2000/svg">{tf_defs}{DEFS}{ART}{TEXT}</svg>
<script>
document.fonts.ready.then(() => {{
  const g = document.querySelector('#rule'), t = g.querySelector('text');
  g.querySelector('rect').setAttribute('width', (t.getBBox().width + 28).toFixed(1));
  const maxR = 540 - {S['margin_right']};
  for (const id of ['title1', 'title2', 'episode']) {{ const b = document.getElementById(id).getBBox(); if (b.x + b.width > maxR) document.body.dataset.overflow = (document.body.dataset.overflow || '') + id + ' '; }}
  document.body.dataset.ready = '1';
}});
</script>'''
open('cover_egypt.html', 'w').write(html)
print('cover_egypt.html built')
