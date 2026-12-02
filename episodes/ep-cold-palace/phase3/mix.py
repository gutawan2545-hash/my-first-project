# Audio mix: voice on top, Chinese score 8-10 dB under it (ducked while anyone speaks, cut for the jokes),
# sound effects placed on the shots, ambience beds per location.
import json, subprocess
TL = json.load(open('timeline.json')); CARD = json.load(open('card.json'))
S = {s['n']: s for s in TL['shots']}
L = {l['key']: l for l in TL['lines']}
t = lambda n, off=0.0: round(S[n]['t0'] + off, 3)
end = lambda k: round(L[k]['t'] + L[k]['dur'], 3)
FX = [  # (file, time, gain dB)
    ('magic', 0.0, -8), ('creak', t(3), -12), ('scroll', t(3, 0.25), -10), ('woodblock', end('L1') + 0.15, -6),
    ('creak', t(5), -9), ('swoosh', t(5), -12), ('chime', end('L2') - 0.2, -10), ('brush', t(11, 0.2), -10),
    ('swoosh', t(12), -14), ('swoosh', t(13), -14), ('swoosh', t(14), -14), ('abacus', t(16, 0.3), -10), ('swoosh', t(17), -14),
    ('steps', t(18), -10), ('broom', t(19), -11), ('tiles', t(20), -11), ('brush', t(21), -12), ('sanding', t(22), -12),
    ('swoosh', t(23), -14), ('pour', t(25, 0.2), -10), ('purr', t(27), -9), ('creak', t(28), -10), ('gong', t(29), -9), ('chime', t(29, 0.3), -11),
    ('swoosh', t(30), -13), ('koi', t(34, 0.4), -12), ('swoosh', t(35), -14), ('swoosh', t(37), -12), ('cup', t(38, 0.8), -10),
    ('koi', t(39, 0.3), -11), ('woodblock', t(40, 0.6), -7), ('swoosh', t(41), -12), ('swoosh', t(43), -12), ('steps', t(43, 0.2), -12),
    ('cup', t(46, 0.15), -8), ('woodblock', end('L4') + 0.35, -6), ('purr', t(48, 0.5), -12),
] + [('click', c, -10) for c in CARD['clicks']]
BEDS = [('wind', t(5), t(10), -22), ('birds', t(29), t(36), -24), ('dusk', t(36), t(37), -24), ('birds', t(38), t(41), -26), ('birds', t(43), t(48), -26), ('dusk', t(48), TL['total'], -22)]
# music cut for the punchlines (time ranges)
CUTS = [(L['L1']['t'] - 0.25, end('L1') + 0.6), (L['L4']['t'] - 0.4, S[47]['t1'] - 0.2)]
TOTAL = TL['total'] + CARD['dur']


def run(ins, fl, out):
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '44100', '-ac', '2', out], check=True)
PAD = f'apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}'
# 1) voice stem
ins, fl, tags = [], [], []
for i, ln in enumerate(TL['lines']):
    ins += ['-i', ln['path']]; d = int(ln['t'] * 1000)
    fl.append(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=7,adelay={d}|{d}[v{i}]'); tags.append(f'[v{i}]')
fl.append(f'{"".join(tags)}amix=inputs={len(tags)}:normalize=0:duration=longest,{PAD}[o]')
run(ins, fl, 'audio/stem_voice.wav')
# 2) effects + ambience stem
ins, fl, tags = [], [], []; k = 0
for name, tt, g in FX:
    ins += ['-i', f'audio/sfx/{name}.mp3']; d = int(max(0, tt) * 1000)
    fl.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo,volume={g}dB,adelay={d}|{d}[f{k}]'); tags.append(f'[f{k}]'); k += 1
for name, a, b, g in BEDS:
    ins += ['-stream_loop', '-1', '-i', f'audio/sfx/{name}.mp3']; d = int(a * 1000)
    fl.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{b-a:.2f},afade=t=in:d=0.6,afade=t=out:st={max(0,b-a-0.8):.2f}:d=0.8,volume={g}dB,adelay={d}|{d}[f{k}]'); tags.append(f'[f{k}]'); k += 1
fl.append(f'{"".join(tags)}amix=inputs={len(tags)}:normalize=0:duration=longest,{PAD}[o]')
run(ins, fl, 'audio/stem_sfx.wav')
# 3) music stem: cut for punchlines, about 9 dB under the voice, ducked further while anyone speaks
vol = "volume='" + '*'.join(f"if(between(t,{a:.2f},{b:.2f}),0.06,1)" for a, b in CUTS) + "':eval=frame"
run(['-i', 'audio/score.mp3', '-i', 'audio/stem_voice.wav'],
    [f'[0:a]aresample=44100,aformat=channel_layouts=stereo,{PAD},afade=t=out:st={TOTAL-1.2:.2f}:d=1.2,{vol},volume=-14dB[m]',
     '[m][1:a]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=500,' + PAD + '[o]'], 'audio/stem_music.wav')
# 4) final
run(['-i', 'audio/stem_voice.wav', '-i', 'audio/stem_music.wav', '-i', 'audio/stem_sfx.wav'],
    [f'[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.89,{PAD}[o]'], 'audio/mix.wav')
print('mix ok', round(TOTAL, 2))
