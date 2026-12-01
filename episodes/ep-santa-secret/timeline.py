"""Times every shot and subtitle from the real narration (character timestamps from ElevenLabs),
then mixes the soundtrack: narration, an original Christmas-fantasy score (music box, strings pad,
bells, swelling at the end) and sound effects. Music sits in the mid range, ~9 dB under the voice.
Writes timeline.json + mix.wav (48 kHz stereo)."""
import json, subprocess, re
import numpy as np
from shots import SHOTS, SUBS

SR = 48000
R = json.load(open('vo/report.json'))['lines']

def load_mp3(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

VO = {}; AL = {}
for k, v in R.items():
    p = v['best']['path']; VO[k] = load_mp3(p)
    a = json.load(open(p.replace('.mp3', '.align.json')))
    AL[k] = (''.join(a['characters']), a['character_start_times_seconds'], a['character_end_times_seconds'])

def at(k, phrase):
    s, st, _ = AL[k]; i = s.find(phrase)
    assert i >= 0, (k, phrase)
    return st[i]

DESIGN = [7.0, 8.6, 10.0, 10.4, 11.0, 11.5]
LEAD = [0.9, 0.35, 0.35, 0.35, 0.35, 0.35]
TAIL = [0.45, 0.45, 0.45, 0.45, 0.45, 2.3]
CUTS = {1: [('s01b', 'บ้านและ', -.2)], 2: [('s02b', 'ที่มีชื่อว่า', -.25)], 3: [('s03b', 'และมีเรื่องเล่า', -.15)],
        4: [('s04b', 'มีเหล่าเอลฟ์', -.2)], 5: [('s05b', 'ห้องเก็บ', -.7), ('s05c', 'ห้องวางแผน', -.35), ('s05d', 'และคอกกวาง', .35)],
        6: [('s06b', 'แล้วถ้าจดหมาย', -.25)]}
CHUNK_KEY = {}   # subtitle chunk -> (scene, phrase in narration)
phr = ['คุณเคยสงสัย', 'บ้านและ', 'ตามตำนาน', 'ที่มีชื่อว่า', 'ชื่อของภูเขา', 'และมีเรื่องเล่า', 'ในโลกแห่ง', 'มีเหล่าเอลฟ์', 'คอยผลิต',
       'ลองจินตนาการ', 'แผนกจัดการ', 'ห้องเก็บ', 'ห้องวางแผน', 'และคอกกวาง', 'แม้ทั้งหมด', 'แต่ทุกปี', 'แล้วถ้าจดหมาย', 'ปีนี้คุณ']
scn = [1, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6]

t = 0.0; scenes = []; vo_at = {}
for n in range(1, 7):
    k = f'n{n}'; d = len(VO[k]) / SR
    need = LEAD[n - 1] + d + TAIL[n - 1]; dur = max(DESIGN[n - 1], need)
    lead = LEAD[n - 1] + (dur - need) * .3
    scenes.append(dict(n=n, t0=round(t, 3), t1=round(t + dur, 3), vo=round(t + lead, 3), vo_len=round(d, 3)))
    vo_at[n] = t + lead; t += dur
TOTAL = round(t, 3)

shots = []
for sc in scenes:
    ids = [s['id'] for s in SHOTS if s['scene'] == sc['n']]
    cuts = [sc['t0']] + [vo_at[sc['n']] + at(f'n{sc["n"]}', ph) + off for _, ph, off in CUTS[sc['n']]] + [sc['t1']]
    for i, sid in enumerate(ids):
        s = next(x for x in SHOTS if x['id'] == sid)
        shots.append(dict(id=sid, t0=round(cuts[i], 3), t1=round(cuts[i + 1], 3), dur=round(cuts[i + 1] - cuts[i], 3), trans=s['trans'], title=s['title'], scene=sc['n']))

subs = []
for j, (a, b, th, en) in enumerate(SUBS):
    n = scn[j]; st = vo_at[n] + at(f'n{n}', phr[j]) - .08
    subs.append([round(st, 3), None, th, en])
for j in range(len(subs)):
    n = scn[j]
    end_scene = vo_at[n] + len(VO[f'n{n}']) / SR + .35
    nxt = subs[j + 1][0] - .05 if j + 1 < len(subs) and scn[j + 1] == n else end_scene
    subs[j][1] = round(nxt, 3)

json.dump(dict(total=TOTAL, scenes=scenes, shots=shots, subs=subs), open('timeline.json', 'w'), ensure_ascii=False, indent=1)
S = {s['id']: s for s in shots}
print('total', TOTAL); [print(s['id'], s['t0'], s['t1'], round(s['dur'], 2)) for s in shots]

# =========================================================== audio
N = int((TOTAL + .4) * SR); tt = np.arange(N) / SR
rng = np.random.default_rng(7)
L_ = np.zeros(N, np.float32); R_ = np.zeros(N, np.float32)

def add(sig, at_s, gain=1.0, pan=0.0):
    i = int(at_s * SR); sig = sig[:max(0, N - i)] * gain
    l = np.sqrt((1 - pan) / 2); r = np.sqrt((1 + pan) / 2)
    L_[i:i + len(sig)] += sig * l; R_[i:i + len(sig)] += sig * r

def lp(x, a):   # one-pole low-pass
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y

def lpf(x, cutoff):   # fast FFT low/band shaping
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / cutoff) ** 4), len(x)).astype(np.float32)

def bpf(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x)).astype(np.float32)

def env(n, a=.005, r=.3):
    x = np.arange(n) / SR
    return (np.minimum(1, x / a) * np.exp(-x / r)).astype(np.float32)

def reverb(x, secs=2.2, wet=.35, seed=3):
    n = int(secs * SR); r = np.random.default_rng(seed)
    ir = (r.standard_normal(n) * np.exp(-np.arange(n) / SR * 3.2 / secs)).astype(np.float32); ir /= np.sqrt((ir ** 2).sum())
    y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[:len(x)]
    return (x * (1 - wet) + y.astype(np.float32) * wet * 1.4).astype(np.float32)

def note(f, dur, kind='box'):
    n = int(dur * SR); x = np.arange(n) / SR
    if kind == 'box':      # music box / celesta: bright partials, fast decay
        s = np.sin(2*np.pi*f*x) + .35*np.sin(2*np.pi*4.0*f*x)*np.exp(-x*6) + .18*np.sin(2*np.pi*2.76*f*x)*np.exp(-x*9)
        return (s * env(n, .002, .55)).astype(np.float32)
    if kind == 'bell':
        s = np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*2.4*f*x)*np.exp(-x*2) + .3*np.sin(2*np.pi*5.95*f*x)*np.exp(-x*4)
        return (s * env(n, .002, 1.2)).astype(np.float32)
    if kind == 'pizz':
        s = np.sin(2*np.pi*f*x) + .4*np.sin(2*np.pi*2*f*x) + .2*np.sin(2*np.pi*3*f*x)
        return (s * env(n, .004, .18)).astype(np.float32)
    if kind == 'brass':
        vib = 1 + .004*np.sin(2*np.pi*5*x)
        s = sum((1/h) * np.sin(2*np.pi*f*h*x*vib) for h in range(1, 7))
        a = np.minimum(1, x/.25) * np.minimum(1, (dur - x)/.4)
        return (s * a * .5).astype(np.float32)
    raise ValueError

def chord_pad(fs, dur, swell=1.0):
    n = int(dur * SR); x = np.arange(n) / SR
    s = np.zeros(n, np.float32)
    for f in fs:
        for det in (-.003, .0, .003):
            ph = rng.uniform(0, 6.28)
            s += (np.sin(2*np.pi*f*(1+det)*x + ph) + .35*np.sin(2*np.pi*2*f*(1+det)*x + ph) + .15*np.sin(2*np.pi*3*f*(1+det)*x)).astype(np.float32)
    a = np.minimum(1, x / (1.0 * swell)) * np.minimum(1, (dur - x) / 1.0)
    return (s * a / len(fs) / 3).astype(np.float32)

# ---- score: original waltz-like theme in D major, 3/4 at 84 bpm
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
beat = 60 / 84; bar = beat * 3
D, Bm, G, A = [62, 66, 69], [59, 62, 66], [55, 59, 62], [57, 61, 64]
prog = [D, Bm, G, A, D, Bm, G, A]
theme = [(74, 0, 1), (76, 1, .5), (78, 1.5, .5), (81, 2, 1), (78, 3, 2), (76, 5, 1), (74, 6, 1), (73, 7, .5), (74, 7.5, .5), (76, 8, 1),
         (71, 9, 2), (69, 11, 1), (74, 12, 1), (78, 13, 1), (76, 14, 1), (73, 15, 3)]
music = np.zeros(N, np.float32); padm = np.zeros(N, np.float32); perc = np.zeros(N, np.float32); brass = np.zeros(N, np.float32)
end_music = TOTAL + .3
sc = {s['n']: s for s in scenes}
t0 = 0.15
while t0 < end_music:
    for m, b0, ln in theme:
        st = t0 + b0 * beat
        if st > end_music - .3: break
        nt = note(NOTE(m), 1.6, 'box')
        i = int(st * SR); music[i:i + len(nt)] += nt[:max(0, N - i)]
    for k, ch in enumerate(prog):
        st = t0 + k * bar * 2 / 2 * 1.0 * (18 / 8 / 3) if False else t0 + k * (18 * beat / 8)
        if st > end_music: break
        if st >= sc[3]['t0'] - 1:      # strings pad from scene 3
            p = chord_pad([NOTE(x) for x in ch], 18 * beat / 8 + 1.0)
            i = int(st * SR); padm[i:i + len(p)] += p[:max(0, N - i)]
        if sc[4]['t0'] <= st < sc[6]['t0']:   # light pizzicato bass-line + bells on the workshop scenes
            for bb in range(3):
                pz = note(NOTE(ch[0]), .5, 'pizz'); i = int((st + bb * 18 * beat / 24) * SR); perc[i:i + len(pz)] += pz[:max(0, N - i)] * (1 if bb == 0 else .55)
        if st >= sc[6]['t0'] + 3.0:       # swell: soft brass for the finale
            br = note(NOTE(ch[1]), 18 * beat / 8 + .3, 'brass'); i = int(st * SR); brass[i:i + len(br)] += br[:max(0, N - i)]
    t0 += 18 * beat
# final chord rings out on the question
fin = chord_pad([NOTE(x) for x in [62, 66, 69, 74]], 4.0, .6)
i = int((TOTAL - 2.6) * SR); padm[i:i + len(fin)] += fin[:max(0, N - i)] * 2.2
for m, dt in [(86, 0), (81, .25), (78, .5), (74, .75)]:
    nb = note(NOTE(m), 2.5, 'bell') * .5; i = int((TOTAL - 2.4 + dt) * SR); music[i:i + len(nb)] += nb[:max(0, N - i)]

# music level curve per scene (quiet opening, fuller workshop, biggest at the end)
lvl = np.ones(N, np.float32) * .55
for n, v in {1: .5, 2: .6, 3: .65, 4: .8, 5: .85, 6: 1.0}.items():
    i0 = int(sc[n]['t0'] * SR); lvl[i0:] = v
lvl = np.convolve(lvl, np.ones(SR) / SR, mode='same').astype(np.float32)
lvl[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))
score = reverb(music * .30 + padm * .16 + perc * .20 + brass * .12, 2.4, .38) * lvl

# ---- narration
voice = np.zeros(N, np.float32)
for n in range(1, 7):
    v = VO[f'n{n}']; i = int(vo_at[n] * SR); voice[i:i + len(v)] += v
venv = np.convolve(np.abs(voice), np.ones(2400) / 2400, mode='same')
duck = 1 - .35 * np.clip(venv / .03, 0, 1)
duck = np.convolve(duck, np.ones(4800) / 4800, mode='same').astype(np.float32)

# set music ~9 dB under the narration (RMS while speaking)
spk = venv > .01
v_rms = np.sqrt((voice[spk] ** 2).mean()); m_rms = np.sqrt(((score * duck)[spk] ** 2).mean())
score *= (v_rms / m_rms) * 10 ** (-9 / 20)

# ---- sound effects
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def whoosh(d=.9, lo=300, hi=3000):
    n = noise(d); x = np.linspace(0, 1, len(n))
    s = bpf(n, lo, hi) * np.sin(np.pi * x) ** 2
    return s / (np.abs(s).max() + 1e-6)
def crunch():
    n = noise(.22); return bpf(n * (rng.random(len(n)) < .25), 800, 6000) * env(len(n), .01, .06)
def click(f=2500, d=.03): return bpf(noise(d), f * .6, f * 1.6) * env(int(d * SR), .001, .006)
def thud(): x = np.arange(int(.35 * SR)) / SR; return (np.sin(2*np.pi*90*x) * np.exp(-x*14) + bpf(noise(.35), 200, 900) * .3 * np.exp(-x*20)).astype(np.float32)
def flip(): n = noise(.32); x = np.linspace(0, 1, len(n)); return bpf(n, 1500, 7000) * np.sin(np.pi * x) * .6
def creak(d=1.4):
    x = np.arange(int(d * SR)) / SR; f = 180 + 90 * np.sin(2*np.pi*.9*x) + 40 * rng.standard_normal(len(x)).cumsum() / SR
    ph = 2*np.pi*np.cumsum(f) / SR; s = np.sign(np.sin(ph)) * (np.sin(2*np.pi*23*x) > -.2)
    return bpf(s.astype(np.float32), 300, 2200) * np.minimum(1, x/.1) * np.minimum(1, (d-x)/.2) * .4
def jingle(d=.6):
    out = np.zeros(int(d * SR), np.float32)
    for _ in range(14):
        f = rng.uniform(3000, 6500); x = np.arange(int(.18 * SR)) / SR; s = np.sin(2*np.pi*f*x) * np.exp(-x*30)
        i = int(rng.uniform(0, d - .18) * SR); out[i:i + len(s)] += s.astype(np.float32)
    return out * .25
def wind(d, gain=1.0):
    n = noise(d); s = bpf(n, 250, 1400); x = np.arange(len(s)) / SR
    return s * (.55 + .45 * np.sin(2*np.pi*.11*x + 1) * np.sin(2*np.pi*.07*x)) * gain
def crackle(d, rate=14):
    out = np.zeros(int(d * SR), np.float32)
    for _ in range(int(d * rate)):
        c = click(rng.uniform(1500, 5000), .02) * rng.uniform(.2, 1); i = int(rng.uniform(0, d - .03) * SR); out[i:i + len(c)] += c
    return out + bpf(noise(d), 100, 600) * .08
def pen(d):
    n = noise(d); x = np.arange(len(n)) / SR
    return bpf(n, 2500, 8000) * (.4 + .6 * (np.sin(2*np.pi*5.5*x) > 0)) * .25
def snort():
    n = noise(.5); x = np.linspace(0, 1, len(n)); return bpf(n, 150, 900) * np.sin(np.pi * x) ** .5 * np.exp(-x * 2)

sfx = np.zeros((2, N), np.float32)
def fx(sig, at_s, gain, pan=0.0):
    i = int(at_s * SR); sig = sig[:max(0, N - i)] * gain
    sfx[0, i:i + len(sig)] += sig * np.sqrt((1 - pan) / 2); sfx[1, i:i + len(sig)] += sig * np.sqrt((1 + pan) / 2)

# scene 1: wind, book, pages, pen, little bell on the map pin
fx(wind(S['s02b']['t1'], .5), 0, .10)
fx(thud(), S['s01a']['t0'] + 1.25, .35, -.1); fx(flip(), S['s01a']['t0'] + 1.95, .3, .1); fx(flip(), S['s01a']['t0'] + 2.25, .25, .15)
fx(pen(2.0), S['s01b']['t0'] + .3, .25, .1)
fx(note(NOTE(93), 1.6, 'bell'), S['s01b']['t0'] + 2.85, .12, .3)
# transitions
for sid, g in (('s02a', .22), ('s03b', .3), ('s04a', .3), ('s04b', .25), ('s06b', .28)):
    fx(whoosh(1.0), S[sid]['t0'] - .45, g)
fx(jingle(.8), S['s02b']['t0'] + 1.0, .25, .6)
# scene 3: wind continues, pencils for the three kids, soft whispers -> skip, keep pencils
fx(wind(S['s03a']['dur'], .4), S['s03a']['t0'], .10)
for k in range(3): fx(pen(1.1), S['s03b']['t0'] + .3 + k * .45, .18, (-.6, 0, .6)[k])
# scene 4: footsteps on snow, door creak, interior bloom (gears, hammer, fire)
for k in range(4): fx(crunch(), S['s04a']['t0'] + .15 + k * .38, .45, (-.1, .1)[k % 2])
fx(creak(1.6), S['s04a']['t0'] + 1.3, .3)
fx(wind(S['s04a']['dur'], .3), S['s04a']['t0'], .12)
wb = S['s04b']
for k in range(int(wb['dur'] * 4)): fx(click(1800, .03), wb['t0'] + k * .25, .22 if k % 2 == 0 else .12, .3)
for k in range(int(wb['dur'] / 1.4)): fx(thud() * .6, wb['t0'] + .5 + k * 1.4, .25, -.5)
fx(crackle(wb['dur']), wb['t0'], .18, -.7)
# scene 5 montage
fx(flip(), S['s05a']['t0'] + .3, .25); fx(flip(), S['s05a']['t0'] + 1.1, .2, .3); fx(flip(), S['s05a']['t0'] + 2.0, .2, -.3)
fx(creak(.8), S['s05b']['t0'] + .2, .2, .3); fx(thud(), S['s05b']['t0'] + 1.3, .2, .3)
fx(pen(1.6), S['s05c']['t0'] + .3, .2, .2)
fx(snort(), S['s05d']['t0'] + .6, .3, .3); fx(jingle(.5), S['s05d']['t0'] + 1.4, .2, .2)
# scene 6: fire + paper, then the sleigh bells crossing left -> right
fx(crackle(S['s06a']['dur']), S['s06a']['t0'], .14, .6)
fx(flip() * .6, S['s06a']['t0'] + 1.0, .2)
sb = S['s06b']; steps = 30
for k in range(steps):
    p = k / steps; fx(jingle(.35), sb['t0'] + .3 + p * 4.8, .22 * np.sin(np.pi * min(1, p * 1.1)) + .05, -0.9 + 1.8 * p)

mixL = voice * .95 + score * duck + sfx[0]
mixR = voice * .95 + score * duck + sfx[1]
mix = np.stack([mixL, mixR], 1)
pk = np.abs(mix).max(); mix = mix / pk * .89
# measure levels
def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
print('voice rms dB (speaking)', round(db(voice[spk]), 1), ' music rms dB (speaking)', round(db((score * duck)[spk]), 1))
import wave
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('mix.wav', round(N / SR, 2), 's')
