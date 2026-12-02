# Shot durations from the storyboard, stretched where a voice line needs room, then the silent shots
# are trimmed so the story stays near 113 s (plus A/B card and outro <= 120 s).
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
SB = json.load(open(os.path.join(HERE, '..', 'phase2', 'frames', 'shots.json')))
VO = json.load(open(os.path.join(HERE, 'audio', 'vo', 'report.json')))['results']

# line -> (first shot, offset into that shot, shots it may span)
LINES = {'E1': (3, 0.35), 'L1': (4, 0.55), 'N1': (7, 0.4), 'L2': (9, 0.45), 'L3': (13, 0.3), 'N2': (16, 0.35),
         'N3': (35, 0.5), 'E2': (41, 0.4), 'K1': (45, 0.45), 'L4': (46, 0.5)}
SPAN = {'N1': [7, 8], 'L3': [13, 14], 'N2': [16, 17], 'N3': [35, 36]}
TAIL = {'L1': 0.7, 'L4': 0.9, 'K1': 0.4}   # silence after the joke lines
MIN_SILENT = {'กราฟิก': 2.2}

dur = {s['n']: s['t1'] - s['t0'] for s in SB}
dur[4] = 3.0
for k, (n, off) in LINES.items():
    need = off + VO[k]['best']['dur'] + TAIL.get(k, 0.3)
    shots = SPAN.get(k, [n])
    have = sum(dur[x] for x in shots)
    if need > have:
        extra = need - have
        if len(shots) == 1:
            dur[n] += extra
        else:
            for x in shots:
                dur[x] += extra / len(shots)
voiced = set(x for k, (n, _) in LINES.items() for x in SPAN.get(k, [n]))
TARGET = 113.0
total = sum(dur.values())
if total > TARGET:
    silent = [n for n in dur if n not in voiced]
    room = sum(dur[n] - (2.2 if SB[n - 1]['kind'].startswith('กราฟิก') else 1.6) for n in silent)
    cut = min(total - TARGET, room)
    for n in silent:
        floor_ = 2.2 if SB[n - 1]['kind'].startswith('กราฟิก') else 1.6
        dur[n] -= (dur[n] - floor_) / room * cut
t = 0; shots = []
for s in SB:
    d = round(dur[s['n']], 3)
    shots.append(dict(n=s['n'], sc=s['sc'], t0=round(t, 3), t1=round(t + d, 3), kind=s['kind'], th=s['th'], en=s['en'], spk=s['spk']))
    t += d
start = {s['n']: s['t0'] for s in shots}
lines = []
for k, (n, off) in LINES.items():
    v = VO[k]
    lines.append(dict(key=k, who=v['who'], t=round(start[n] + off, 3), dur=v['best']['dur'], path=v['best']['path'], text=v['text']))
scenes = []
for s in shots:
    if not scenes or scenes[-1]['name'] != s['sc']:
        scenes.append(dict(name=s['sc'], t0=s['t0'], t1=s['t1']))
    scenes[-1]['t1'] = s['t1']
json.dump(dict(total=round(t, 3), shots=shots, lines=lines, scenes=scenes), open(os.path.join(HERE, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
print('story length', round(t, 2))
for sc in scenes:
    print(f"{sc['name']}: {sc['t0']:.1f}-{sc['t1']:.1f}")
