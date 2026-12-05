# python3 preview.py out.html mod1 [mod2 ...]  -> page with every SHOT of the given modules at 540x960
import sys, importlib
from env import DEFS
h = ['<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Inter:wght@500;600;700&display=swap"><style>body{margin:0;background:#222;display:flex;flex-wrap:wrap;gap:10px;padding:10px}svg{width:540px;height:960px}</style></head><body>',
     f'<svg width="0" height="0" style="position:absolute;width:0;height:0"><defs>{DEFS}</defs></svg>']
for m in sys.argv[2:]:
    for n, *_r, f in importlib.import_module(m).SHOTS: h.append(f())
open(sys.argv[1], 'w').write(''.join(h) + '</body></html>')
