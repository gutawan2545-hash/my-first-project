# Collect every storyboard shot (parts 1-3) into one page + shots.json for the clip renderer
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'phase02v2'))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'phase02v2'))
from env import DEFS
import sb_part1, sb_part2

def secs(t):
    m, s = t.split(':'); return int(m) * 60 + float(s)

shots, svgs = [], []
for mod in (sb_part1, sb_part2):
    for scene, name, rng, lst in mod.SCENES:
        for n, fr, tm, act, snd, fn in lst:
            a, b = re.split('[–-]', tm)
            svgs.append(fn())
            shots.append(dict(n=n, scene=scene, frame=fr, t0=secs(a), t1=secs(b), graphic=fr.startswith('Graphic') and 'in scene' not in fr))
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{margin:0;background:transparent}svg.f{display:block;width:540px;height:960px}</style></head><body>'
        f'<svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>'
        + ''.join(s.replace('<svg viewBox="0 0 540 960"', '<svg class="f" viewBox="0 0 540 960"', 1) for s in svgs) + '</body></html>')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)))
open(os.path.join(out, 'frames.html'), 'w').write(html)
json.dump(shots, open(os.path.join(out, 'shots.json'), 'w'), ensure_ascii=False, indent=1)
gaps = [(shots[i]['n'], shots[i]['t1'], shots[i+1]['t0']) for i in range(len(shots) - 1) if abs(shots[i]['t1'] - shots[i+1]['t0']) > 1e-6]
print(len(shots), 'shots', shots[-1]['t1'], 's · gaps:', gaps)
