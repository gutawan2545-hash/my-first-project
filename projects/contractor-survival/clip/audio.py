# Music + SFX bed for the Contractor Survival preview (no voice yet). Mid-range only (phone speakers),
# music changes per scene as in the brief; SFX placed on the storyboard times.  -> mix.wav (48 kHz stereo)
import numpy as np, wave, json

SR = 48000
TOTAL = 120.0
N = int(TOTAL * SR) + SR
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def put(buf, sig, at, gain=1.0):
    i0 = int(at * SR)
    if i0 >= len(buf): return
    n = min(len(sig), len(buf) - i0)
    buf[i0:i0 + n] += sig[:n] * gain

def env_adsr(n, a=.005, r=.3):
    x = np.arange(n) / SR
    return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / r)

def note(f, dur, kind='marimba'):
    n = int(dur * SR); x = np.arange(n) / SR
    if kind == 'marimba':
        s = np.sin(2*np.pi*f*x) + .35*np.sin(2*np.pi*4*f*x)*np.exp(-x*30) + .2*np.sin(2*np.pi*10*f*x)*np.exp(-x*60)
        return (s * env_adsr(n, .002, .22)).astype(np.float32)
    if kind == 'piano':
        s = np.sin(2*np.pi*f*x) + .45*np.sin(2*np.pi*2*f*x)*np.exp(-x*1.5) + .18*np.sin(2*np.pi*3.01*f*x)*np.exp(-x*3)
        return (s * env_adsr(n, .004, .9)).astype(np.float32)
    if kind == 'pizz':
        s = np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*2*f*x) + .25*np.sin(2*np.pi*3*f*x)
        return (s * env_adsr(n, .003, .12)).astype(np.float32)
    if kind == 'bass':   # mid-register "bass" (>= 110 Hz) so phones play it
        s = np.sin(2*np.pi*f*x) + .6*np.sin(2*np.pi*2*f*x) + .3*np.sin(2*np.pi*3*f*x)
        return (s * env_adsr(n, .005, .18)).astype(np.float32)
    if kind == 'pad':
        e = np.minimum(1, x / .6) * np.minimum(1, (dur - x) / .6)
        s = sum(np.sin(2*np.pi*f*d*x) for d in (1, 1.004, .996)) / 3 + .25*np.sin(2*np.pi*2*f*x)
        return (s * e).astype(np.float32)

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def reverb(x, secs=1.4, mix=.25):
    n = int(secs * SR); ir = rng.standard_normal(n).astype(np.float32) * np.exp(-np.arange(n) / SR * 4.5)
    ir /= np.abs(ir).sum() / 3
    y = np.convolve(x, ir[::8], mode='full')[:len(x)] if False else fft_conv(x, ir)
    return x * (1 - mix) + y * mix

def fft_conv(x, h):
    L = len(x) + len(h) - 1; nf = 1 << (L - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)].astype(np.float32)

music = np.zeros(N, np.float32)
C = {'C': [60, 64, 67], 'G': [55, 59, 62], 'Am': [57, 60, 64], 'F': [53, 57, 60], 'Dm': [50, 53, 57], 'E': [52, 56, 59], 'Bb': [58, 62, 65], 'Em': [52, 55, 59], 'D': [50, 54, 57]}

def section(t0, t1, bpm, prog, style, gain=1.0):
    beat = 60 / bpm; t = t0; k = 0
    while t < t1 - 1e-3:
        ch = C[prog[k % len(prog)]]; bar_end = min(t + 4 * beat, t1)
        if style == 'inspire':     # piano arpeggios + pad, swelling
            put(music, note(hz(ch[0] - 12), 4 * beat + .6, 'pad') * .25, t, gain)
            for i, m in enumerate([ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]):
                at = t + i * beat / 2
                if at < t1: put(music, note(hz(m), 1.4, 'piano') * .32, at, gain * (0.6 + 0.4 * (t - t0) / max(t1 - t0, 1)))
        elif style == 'comedy':    # bouncy marimba + mid bass + light shaker
            for i in range(8):
                at = t + i * beat / 2
                if at >= t1: break
                if i % 2 == 0: put(music, note(hz(ch[0] - 12 + (7 if i % 4 else 0)), .3, 'bass') * .28, at, gain)
                m = [ch[0], ch[2], ch[1], ch[2] + 12, ch[1] + 12, ch[2], ch[0] + 12, ch[1]][i] + 12
                put(music, note(hz(m), .4, 'marimba') * .22, at + (0.03 if i % 2 else 0), gain)
                sh = rng.standard_normal(int(.05 * SR)).astype(np.float32) * np.exp(-np.arange(int(.05 * SR)) / SR * 80)
                put(music, np.diff(sh, prepend=0) * .05, at + beat / 4, gain)
        elif style == 'suspense':  # staccato pizzicato walking line, minor
            for i in range(8):
                at = t + i * beat / 2
                if at >= t1: break
                m = [ch[0], ch[0], ch[2], ch[0], ch[1], ch[0], ch[2] - 1, ch[2]][i]
                put(music, note(hz(m), .2, 'pizz') * .22, at, gain)
                if i % 4 == 0: put(music, note(hz(ch[0] - 12), .3, 'bass') * .22, at, gain)
        elif style == 'busy':      # fast 16ths, tense
            for i in range(16):
                at = t + i * beat / 4
                if at >= t1: break
                m = ch[i % 3] + (12 if i % 4 == 3 else 0) + 12
                put(music, note(hz(m), .14, 'pizz') * .15, at, gain)
                if i % 4 == 0: put(music, note(hz(ch[0] - 12), .25, 'bass') * .25, at, gain)
        elif style == 'warm':
            put(music, note(hz(ch[0]), 4 * beat + .8, 'pad') * .16, t, gain)
            put(music, note(hz(ch[2] - 12), 4 * beat + .8, 'pad') * .12, t, gain)
            for i, m in enumerate([ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12]):
                at = t + i * beat
                if at < t1: put(music, note(hz(m), 2.0, 'piano') * .26, at, gain)
        elif style == 'gentle':
            for i in range(4):
                at = t + i * beat
                if at < t1: put(music, note(hz([ch[0], ch[2], ch[1], ch[2]][i] + 12), .6, 'marimba') * .18, at, gain)
            put(music, note(hz(ch[0]), 4 * beat + .5, 'pad') * .09, t, gain)
        t = bar_end; k += 1

section(0.0, 10.5, 96, ['C', 'G', 'Am', 'F'], 'inspire')
section(16.0, 26.5, 112, ['F', 'C', 'Dm', 'Bb'], 'comedy')
section(28.0, 42.0, 100, ['Am', 'Am', 'Dm', 'E'], 'suspense')
section(42.0, 63.0, 112, ['G', 'D', 'Em', 'C'], 'comedy')
section(64.0, 69.0, 112, ['G', 'D', 'Em', 'C'], 'comedy')
section(69.0, 89.5, 132, ['Am', 'F', 'Dm', 'E'], 'busy')
section(89.5, 92.0, 70, ['Am'], 'warm', .5)
section(92.0, 97.0, 132, ['Am', 'F', 'Dm', 'E'], 'busy', .8)
section(97.0, 110.0, 80, ['C', 'G', 'Am', 'F'], 'warm')
section(110.0, 119.4, 96, ['F', 'C', 'Dm', 'G'], 'gentle')
music = reverb(music, 1.6, .22)
# hard stops: match cut (10.5), silence 26.5-28, record scratch 119.4
lvl = np.ones(N, np.float32)
for a, b in ((10.5, 16.0), (26.5, 28.0), (119.4, TOTAL + 1)):
    lvl[int(a * SR):int(b * SR)] = 0
lvl = np.convolve(lvl, np.ones(480) / 480, mode='same').astype(np.float32)
music *= lvl

# ------------------------------------------------------------------ SFX
sfx = np.zeros(N, np.float32)
def tone(f, d, a=.003, r=None, kind='sin'):
    n = int(d * SR); x = np.arange(n) / SR
    s = np.sin(2*np.pi*f*x) if kind == 'sin' else np.sign(np.sin(2*np.pi*f*x)) * .5
    e = np.minimum(1, x / a) * (np.exp(-x / r) if r else np.minimum(1, (d - x) / .01))
    return (s * e).astype(np.float32)
def noise(d, lo=300, hi=4000, r=None):
    n = int(d * SR); s = rng.standard_normal(n).astype(np.float32)
    f = np.fft.rfft(s); fr = np.fft.rfftfreq(n, 1 / SR); f[(fr < lo) | (fr > hi)] = 0
    s = np.fft.irfft(f, n).astype(np.float32); s /= np.abs(s).max() + 1e-9
    if r: s *= np.exp(-np.arange(n) / SR / r)
    return s
def click(at, g=.25): put(sfx, noise(.02, 1500, 6000, .004), at, g)
def ui(at, g=.18): put(sfx, tone(1800, .05, r=.02), at, g)
def ding(at, f=1320, g=.22): put(sfx, tone(f, .6, r=.18) + .4 * tone(f * 2.01, .6, r=.1), at, g)
def ting(at, g=.25): put(sfx, tone(2637, .5, r=.15) + .6 * tone(3520, .5, r=.12), at, g)
def whoosh(at, d=.6, g=.3):
    s = noise(d, 400, 5000); x = np.linspace(0, 1, len(s)); put(sfx, s * np.sin(np.pi * x) ** 2, at, g)
def hit(at, g=.35): put(sfx, noise(.3, 150, 1800, .06) + tone(160, .3, r=.08), at, g)
def ring(at, d=1.4, g=.16):
    for i in range(int(d / .5)):
        put(sfx, tone(880, .18) + tone(1100, .18), at + i * .5, g)
def line_ping(at, g=.2): put(sfx, tone(1568, .12, r=.06), at, g); put(sfx, tone(2093, .2, r=.08), at + .09, g)
def tick(at, g=.12): put(sfx, noise(.015, 2000, 7000, .003), at, g)

for i in range(4): click(0.6 + i * .7)
for i in range(6): tick(3.6 + i * .5, .15)
whoosh(6.4, .7, .35)
put(sfx, noise(.15, 200, 1500, .03), 10.5, .45)                 # wood knock on the match cut
for i in range(6): put(sfx, tone(1975, .09) * .9, 14.0 + i * .22, .22)   # alarm
hit(14.1, .3)
eng = noise(1.6, 120, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * np.arange(int(1.6 * SR)) / SR)); put(sfx, eng, 16.0, .12)
put(sfx, tone(2400, .08), 17.8, .2); put(sfx, tone(2400, .08), 18.4, .2); hit(19.0, .2)
for i in range(8): ui(20.6 + i * .25, .12)
for i in range(3): tick(22.6 + i * .5, .12)
for i in range(2): put(sfx, tone(425, .9), 24.1 + i * 1.2 * .5, .1)      # ringback
for i in range(5): put(sfx, tone(3000 + 400 * (i % 2), .07, r=.03), 25.4 + i * .18, .08)  # birds
fan = noise(1.5, 200, 900) * .5; put(sfx, fan, 26.5, .06)
for i in range(4): put(sfx, tone(3200 + 300 * (i % 2), .06, r=.03), 26.8 + i * .3, .07)
for i in range(12): click(28.2 + i * .14 + (.05 if i % 3 else 0), .14)
hit(28.3, .25)
for i in range(6): put(sfx, tone(1200 + 100 * (i % 3), .05), 31.2 + i * .3, .12)
for i in range(4): ting(34.3 + i * .55)
put(sfx, tone(110, .6) + tone(116, .6), 37.0, .18)                  # low buzzer
put(sfx, noise(.4, 1500, 6000), 39.4, .1)                            # zipper
hit(42.2, .25)
for i in range(6): put(sfx, tone(600 + i * 60, .04, r=.02), 46.8 + i * .45, .15)  # pops
for i in range(8): ui(50.2 + i * .3)
saw = noise(2.4, 900, 3000) * (0.7 + .3 * np.sin(np.arange(int(2.4 * SR)) / SR * 2 * np.pi * 3)); put(sfx, saw, 53.2, .07)
for i in range(3): put(sfx, tone(480, .4), 54.5 + i * .5, .07)        # busy tone
hit(56.1, .25)
for i in range(4): put(sfx, tone(700 + i * 90, .05, r=.025), 58.3 + i * .6, .18)
ring(69.1, 1.6, .14)
for d in range(5): line_ping(71.2 + d * 1.6)
for i in range(6): put(sfx, tone(1300, .05), 79.3 + i * .3, .1)
ting(80.0); ding(82.3, 988)
ring(85.0, 1.4, .13); ring(86.5, 1.4, .13); ring(88.0, 1.4, .13)
for i in range(3): put(sfx, tone(3400, .1, r=.04), 90.2 + i * .6, .07)   # spoon clinks
for i in range(10): click(92.2 + i * .15, .12)
for i in range(5): line_ping(92.6 + i * .35, .14)
for i in range(3): put(sfx, tone(660 - i * 110, .12, kind='sq'), 95.0 + i * .2, .1)   # low battery
whoosh(97.0, 1.2, .2)
put(sfx, noise(.12, 2000, 6000, .03), 101.5, .15)                    # pen tick
put(sfx, noise(.5, 600, 2500) * .6, 103.6, .08)                       # short drill
whoosh(105.6, .8, .2)
for i in range(14): tick(113.1 + i * .13, .1)
ring(116.0, .8, .15)
sc = noise(.5, 300, 4000); x = np.arange(len(sc)) / SR
put(sfx, (sc * np.sin(2 * np.pi * (300 + 1200 * np.abs(np.sin(2 * np.pi * 4 * x))) * x)).astype(np.float32), 119.4, .4)   # record scratch
sfx[int(119.95 * SR):] = 0

mix = music * .55 + sfx * .9
mix[int(120.0 * SR):] = 0
mix = mix[:int(TOTAL * SR)]
peak = np.abs(mix).max(); mix = mix / peak * .7
st = np.stack([mix, mix], 1)
st[:, 0] = mix * .98 + np.roll(mix, 120) * .02
st[:, 1] = mix * .98 + np.roll(mix, 220) * .02
pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('mix.wav', len(mix) / SR, 's')
