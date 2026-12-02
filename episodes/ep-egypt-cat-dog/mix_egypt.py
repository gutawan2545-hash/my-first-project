"""Mixes the episode soundtrack on the real-voice timeline -> out/mix.wav (48 kHz stereo).
Voice: vo/<key>.wav at each block's start. Music: cues A–E (music/) crossfaded per scene group, about 10 dB under the
voice, ducked a little more while she talks, cut for the comedy beats. SFX: sfx/ library placed per shot."""
import json, os, subprocess, wave, numpy as np
from script import build_timeline, VO

SR = 48000
TL = build_timeline(); T = {s['id']: s for s in TL['shots']}
N = int((TL['total'] + 0.5) * SR)

def ensure(p, ch):
    if not os.path.exists(p):   # wavs are not committed; rebuild from the committed mp3
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p[:-4] + '.mp3', '-ar', str(SR), '-ac', str(ch), p], check=True)
    return p
def load(p):
    ensure(p, 1)
    with wave.open(p) as w:
        ch, n = w.getnchannels(), w.getnframes(); x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
        assert w.getframerate() == SR, p
    return x.reshape(-1, ch).mean(1) if ch > 1 else x
def load2(p):
    ensure(p, 2)
    with wave.open(p) as w:
        ch, n = w.getnchannels(), w.getnframes(); x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, ch) if ch == 2 else np.stack([x, x], 1)
def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-9)
def db(v): return 10 ** (v / 20)
def add(buf, x, t, g=1.0):
    i = int(t * SR); x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g

# ---- voice (each line levelled to the same loudness, -20 dBFS RMS)
voice = np.zeros(N, np.float32); vact = np.zeros(N, np.float32)
for k in VO:
    x = load(f'vo/{k}.wav'); x = x * (db(-20) / rms(x[np.abs(x) > .01]))
    add(voice, x, TL['vo'][k][0]); i = int(TL['vo'][k][0] * SR); vact[i:i + len(x)] = 1

# ---- music: cues placed per scene group, 1.5 s crossfades, level -27 dBFS RMS (about 9–10 dB under the voice once ducked)
plan = json.load(open('music/plan.json')); music = np.zeros((N, 2), np.float32); XF = 1.5
for k, c in plan.items():
    x = load2(f'music/{k}.wav'); x = x * (db(-27) / rms(x))
    start = max(0, c['t0'] - .4); end = c['t1'] + XF; n = min(len(x), int((end - start) * SR))
    env = np.ones(n, np.float32); f = int(XF * SR)
    if start > 0: env[:f] = np.linspace(0, 1, f)
    if k != 'E': env[-f:] = np.linspace(1, 0, f)
    else: env[-int(3 * SR):] = np.linspace(1, 0, int(3 * SR))      # warm ending fades out into the outro
    i = int(start * SR); m = min(n, N - i); music[i:i + m] += x[:m] * env[:m, None]
# comedy beats: music stops dead, then eases back in at the next shot
cut = np.ones(N, np.float32)
def stop(sid, at=0.0, hold=None):
    s = T[sid]; a = int((s['t0'] + at) * SR); b = int((s['t1'] if hold is None else s['t0'] + at + hold) * SR)
    f = int(.06 * SR); cut[a:a + f] = np.minimum(cut[a:a + f], np.linspace(1, 0, f)); cut[a + f:b] = 0
    r = int(.8 * SR); cut[b:b + r] = np.minimum(cut[b:b + r], np.linspace(0, 1, r))
for sid in ('s01c', 's03c', 's04c', 's06d', 's09c', 's09d'): stop(sid)
stop('s05d', .15)                 # after the record scratch
stop('s12b', 0, 1.2)              # beat of silence before the warm ending
# ducking: -4 dB more under the voice, smoothed
k = int(.25 * SR); c = np.concatenate([[0], np.cumsum(vact)]); idx = np.arange(N)   # moving average via cumulative sum
sm = ((c[np.minimum(idx + k // 2, N)] - c[np.maximum(idx - k // 2, 0)]) / k).astype(np.float32)
music *= (cut * (1 - (1 - db(-4)) * sm))[:, None]

# ---- sound effects (peak-levelled, then per-cue gain in dB)
fx = np.zeros(N, np.float32)
P = {  # shot: [(sound, offset s, gain dB)]
 's01a': [('nile_amb', 0, -14)], 's01b': [('whoosh', 0, -8), ('whoosh', .14, -12), ('lick', 1.4, -12)], 's01c': [('lick', .2, -9)],
 's02a': [('purr', .6, -14)], 's02b': [('village', 0, -18), ('pop', .6, -12)],
 's03a': [('pop', t, -13) for t in (.8, 1.2, 1.6, 2.0, 2.4)], 's03b': [('mice', .3, -11), ('grain', 1.2, -14)],
 's03c': [('ding', .6, -10)], 's03d': [('whoosh', 0, -6)], 's03e': [('purr', 1.0, -12)],
 's04a': [('temple', 0, -16)], 's04b': [('scribble', .8, -15)], 's04c': [('ding', .3, -11)],
 's05a': [('temple', 0, -20)], 's05b': [('jingle', .5, -13)], 's05c': [('scribble', .6, -15)], 's05d': [('scratch', 0, -8), ('pop', .8, -12)],
 's06a': [('nile_amb', 0, -16)], 's06b': [('paws_sand', .3, -12)], 's06c': [('bark', .4, -10)] + [('pop', t, -13) for t in (1.2, 1.6, 2.0)],
 's06d': [('flop', 1.0, -10)], 's07a': [('collar', .3, -13)], 's07b': [('stone', .2, -13)],
 's07c': [('scribble', .2, -15)] + [('pop', t, -13) for t in (1.0, 1.4, 1.8)],
 's08a': [('crickets', 0, -17)], 's08b': [('temple', 0, -17)], 's08c': [('scale', .8, -10)],
 's09a': [('scroll', .2, -11)], 's09b': [('scribble', .5, -15)], 's09c': [('nile_amb', 0, -20)],
 's10a': [('drip', 0, -14)], 's10b': [('scan', .4, -15)], 's10c': [('pop', .6, -15)],
 's11a': [('pop', t, -13) for t in (.6, 1.1, 1.6, 2.1)], 's11b': [('bark', .4, -10)],
 's12a': [('barks_happy', .3, -10), ('paws_sand', .8, -15), ('birds_dusk', .5, -18)], 's12b': [('meow', 1.4, -12)],
}
from shots import SHOTS as _SH
K = {x['id']: max(1.0, x['dur'] / T[x['id']]['dur']) for x in _SH}   # same speed-up as the picture (clip.py)
cache = {}
for sid, cues in P.items():
    for name, off, g in cues:
        off = off / K[sid]
        if name not in cache: x = load(f'sfx/{name}.wav'); cache[name] = x / (np.abs(x).max() + 1e-9)
        x = cache[name].copy(); room = int((T[sid]['t1'] - T[sid]['t0'] - off + .4) * SR)
        if len(x) > room > 0: f_ = min(int(.3 * SR), room // 2); x[room - f_:room] *= np.linspace(1, 0, f_); x = x[:room]   # don't spill into the next shot
        add(fx, x, T[sid]['t0'] + off, db(g))

mix = np.stack([voice, voice], 1) * .95 + music + np.stack([fx, fx], 1) * .9
peak = np.abs(mix).max(); mix *= min(1.0, db(-1) / peak)
out = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
with wave.open('out/mix.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print('mix', round(len(out) / SR, 2), 's · voice rms', round(20 * np.log10(rms(voice[vact > 0])), 1), 'dB · music rms',
      round(20 * np.log10(rms(music[vact > 0])), 1), 'dB under voice · peak gain', round(20 * np.log10(min(1.0, db(-1) / peak)), 1), 'dB')
