"""Phase 06+ sound: music cues and sound effects (ElevenLabs, generated once and kept in public/audio/),
then a full mixdown of voice + music + effects for the animatic (public/audio/mix_animatic.mp3).

The sound design follows the SFX / BGM columns of data/storyboard.json. Each shot gets a music directive and a
list of effects (SOUND below). Mixing rules:
  - voice is the loudest element; music sits ~10 dB under the voice and ducks a further ~4 dB while anyone talks
  - music cues loop with a crossfade, fade in / out over 1-2 s, never cut hard except where the board asks for it
    (record scratch, "music stops")
  - effects are placed at seconds from the shot start ('v' = from the voice line start)

python3 -I sound.py            generate missing assets, then mix
python3 -I sound.py --mix      mix only
"""
import json, math, os, pathlib, ssl, subprocess, sys, urllib.request
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUD = ROOT / 'public/audio'
SR = 44100

# ---------------- asset library ----------------
MUSIC = {   # id: (prompt, seconds)
    'park': ('Gentle cozy instrumental Christmas music for a children\'s cartoon, celesta and sleigh bells with soft '
             'pizzicato strings and light glockenspiel, relaxed medium tempo, warm, magical and playful, '
             'loopable, no vocals', 90),
}
SFX = {     # id: (prompt, seconds or None)
    'amb_park': ('Distant outdoor Christmas fair ambience at night in winter: soft far-away crowd murmur, faint '
                 'children laughing far away, light cold breeze, no music', 22),
    'sleigh': ('Sleigh bells jingling gently, passing by in the distance', 3.5),
    'musicbox': ('Antique carousel music box playing a gentle tinkling waltz melody, slightly distant', 12),
    'carousel_mech': ('Soft mechanical whirring, light creaking and gentle clanking of a slowly turning vintage '
                      'carousel', 8),
    'snow_steps': ('Two people walking side by side on fresh snow, soft crunchy footsteps, close', 6),
    'sparkle': ('Soft magical sparkle chime, short bright twinkle, cartoon', 1.5),
    'harp_up': ('Short bright harp glissando going up, cartoon', 2),
    'scratch': ('Vinyl record scratch, comedic music stop, cartoon', 1.2),
    'wind': ('Cold winter wind whistling softly through an empty fair', 7),
    'slurp': ('Slurping through a straw at the bottom of an almost empty paper cup, comedic', 2),
}

# ---------------- per shot design ----------------
# music: ('start', cue, fade_in) | ('cont',) | ('duck', dB) | ('stop', fade) | ('cut',) | ('silent',)
#        | ('start_at', cue, sec, fade_in)
# sfx:   [(id, at, gain_dB, opts)] at = seconds from shot start, or 'v+0.1' = from the voice start
SOUND = {
    'S01-SH01': dict(music=('start', 'park', 4.0),
                     sfx=[('amb_park', 0, -16, {'bed': 'S01-SH11'}), ('sleigh', 2.2, -14, {}),
                          ('musicbox', 4.5, -20, {})]),
    'S01-SH02': dict(music=('cont',), sfx=[('snow_steps', 0.3, -10, {})]),
    'S01-SH03': dict(music=('cont',), sfx=[('sparkle', 'v+0.05', -12, {})]),
    'S01-SH04': dict(music=('duck', -9), sfx=[('musicbox', 0, -9, {'fade_out': 1.0}), ('carousel_mech', 0, -16, {})]),
    'S01-SH05': dict(music=('cont',), sfx=[]),
    'S01-SH06': dict(music=('cont',), sfx=[]),
    'S01-SH07': dict(music=('cont',), sfx=[]),
    'S01-SH08': dict(music=('cont',), sfx=[('harp_up', 'end-0.2', -10, {})]),
    'S01-SH09': dict(music=('cont',), sfx=[]),
    'S01-SH10': dict(music=('cut_at', 'v+1.1'), sfx=[('scratch', 'v+1.05', -6, {})]),
    'S01-SH11': dict(music=('silent',), sfx=[('wind', 0, -12, {}), ('slurp', 1.6, -8, {}),
                                             ('musicbox', 3.0, -20, {'fade_in': 1.5})]),
}

# ---------------- generation ----------------
def _post(url, body, out):
    ctx = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE', '/root/.ccr/ca-bundle.crt'))
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers={'xi-api-key': 'proxy', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, context=ctx, timeout=600) as r:
        out.write_bytes(r.read())

def generate():
    for d in ('music', 'sfx'):
        (AUD / d).mkdir(parents=True, exist_ok=True)
    for k, (p, s) in MUSIC.items():
        f = AUD / 'music' / f'{k}.mp3'
        if not f.exists():
            print('music', k)
            _post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128',
                  {'prompt': p, 'music_length_ms': int(s * 1000), 'force_instrumental': True}, f)
    for k, (p, s) in SFX.items():
        f = AUD / 'sfx' / f'{k}.mp3'
        if not f.exists():
            print('sfx', k)
            body = {'text': p, 'prompt_influence': 0.5}
            if s:
                body['duration_seconds'] = s
            _post('https://api.elevenlabs.io/v1/sound-generation', body, f)

# ---------------- mixing ----------------
def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def norm(x, peak_db):
    p = np.abs(x).max()
    return x * (10 ** (peak_db / 20) / p) if p > 0 else x

def rms_db(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)

def to_level(x, db):
    """Scale a clip so its loud parts (RMS of the top 30% of 50 ms windows) sit at db dBFS."""
    w = SR // 20
    n = len(x) // w
    if n == 0:
        return x
    r = np.sqrt((x[:n * w] ** 2).reshape(n, w * 2).mean(1))
    top = np.sort(r)[-max(1, int(n * 0.3)):].mean()
    g = 10 ** (db / 20) / (top + 1e-9)
    return x * min(g, 10 ** (-2 / 20) / (np.abs(x).max() + 1e-9))      # never above -2 dBFS peak

def fade(x, fin=0.0, fout=0.0):
    x = x.copy()
    if fin > 0:
        n = min(len(x), int(fin * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fout > 0:
        n = min(len(x), int(fout * SR)); x[len(x) - n:] *= np.linspace(1, 0, n)[:, None]
    return x

def loop_to(x, n, xf=2.0):
    """Repeat x with a crossfade until it is n samples long."""
    if len(x) >= n:
        return x[:n]
    k = int(xf * SR)
    out = x.copy()
    while len(out) < n:
        a = out[-k:] * np.linspace(1, 0, k)[:, None] + x[:k] * np.linspace(0, 1, k)[:, None]
        out = np.concatenate([out[:-k], a, x[k:]])
    return out[:n]

def mix(scenes=None):
    A = json.load(open(ROOT / 'data/animatic.json'))
    total = A[-1]['start'] + A[-1]['dur']
    N = int(math.ceil(total * SR)) + SR
    voice, music, fx = (np.zeros((N, 2), np.float32) for _ in range(3))
    cache = {}
    get = lambda p: cache.setdefault(str(p), load(p))
    VOICE_DB = -16          # loud parts of the voice
    MUSIC_DB = VOICE_DB - 10
    # voice
    talk = np.zeros(N, np.float32)
    for s in A:
        if not s['vo']:
            continue
        v = to_level(get(ROOT / 'public' / s['vo']), VOICE_DB)
        i = int((s['start'] + s['vo_at']) * SR)
        voice[i:i + len(v)] += v[:N - i]
        talk[i:i + len(v)] = 1
    # duck envelope: 4 dB down while talking, 0.25 s attack / 0.6 s release
    k = int(0.6 * SR)
    env = np.convolve(talk, np.ones(k) / k, mode='same')
    env = np.clip(env * 3, 0, 1)
    duck = 10 ** (-4 * env / 20)

    def at(s, spec):
        if isinstance(spec, (int, float)):
            return s['start'] + spec
        if spec.startswith('v'):
            return s['start'] + s['vo_at'] + float(spec[2:]) * (1 if spec[1] == '+' else -1)
        if spec.startswith('end'):
            return s['start'] + s['dur'] + float(spec[4:]) * (1 if spec[3] == '+' else -1)
        raise ValueError(spec)

    # music: a list of (cue, t0, t1, fade_in, fade_out, gain_curve)
    gain = np.zeros(N, np.float32)       # per-sample music gain (linear), cue chosen by `cue_at`
    segs = []
    cur = None
    for s in A:
        d = SOUND.get(s['shot'])
        if not d or (scenes and s['scene'] not in scenes):
            if cur:
                segs.append(cur + [s['start'], 2.0]); cur = None
            continue
        m = d['music']
        t0, t1 = s['start'], s['start'] + s['dur']
        if m[0] == 'start':
            if cur:
                segs.append(cur + [t0, 1.5])
            cur = [m[1], t0, m[2]]
        elif m[0] in ('stop', 'silent') and cur:
            segs.append(cur + [t0, m[1] if m[0] == 'stop' else 0.4]); cur = None
        elif m[0] == 'cut_at' and cur:
            segs.append(cur + [at(s, m[1]), 0.05]); cur = None
        if m[0] == 'duck':
            a, b = int(t0 * SR), int(t1 * SR)
            r = int(0.5 * SR)
            g = np.ones(b - a + 2 * r, np.float32)
            g[r:-r] = 10 ** (m[1] / 20)
            g[:r] = np.linspace(1, 10 ** (m[1] / 20), r); g[-r:] = np.linspace(10 ** (m[1] / 20), 1, r)
            gain[a - r:b + r] = g
    if cur:
        segs.append(cur + [total, 2.0])
    mgain = np.where(gain > 0, gain, 1)
    for cue, t0, fin, t1, fout in segs:
        x = to_level(get(AUD / 'music' / f'{cue}.mp3'), MUSIC_DB)
        a, b = int(t0 * SR), int(t1 * SR)
        y = fade(loop_to(x, b - a), fin, fout)
        music[a:b] += y
    music *= (mgain * duck)[:, None]
    # effects
    for s in A:
        d = SOUND.get(s['shot'])
        if not d or (scenes and s['scene'] not in scenes):
            continue
        for sid, when, gdb, o in d['sfx']:
            x = get(AUD / 'sfx' / f'{sid}.mp3')
            x = to_level(x, VOICE_DB + gdb)
            t = at(s, when)
            if 'bed' in o:     # ambience bed: loop until the end of the named shot
                e = next(z for z in A if z['shot'] == o['bed'])
                x = loop_to(x, int((e['start'] + e['dur'] - t) * SR), 3.0)
                x = fade(x, 2.0, 2.5)
            x = fade(x, o.get('fade_in', 0.02), o.get('fade_out', 0.15))
            i = int(t * SR)
            fx[i:i + len(x)] += x[:N - i]
    out = voice + music + fx
    pk = np.abs(out).max()
    if pk > 0.97:       # gentle safety limiter
        out = np.tanh(out / pk * 1.3) / np.tanh(1.3) * 0.97
    out = out[:int(total * SR)]
    wav = AUD / 'mix_animatic.wav'
    import wave
    with wave.open(str(wav), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-b:a', '192k', str(AUD / 'mix_animatic.mp3')], check=True)   # master to -16 LUFS
    wav.unlink()
    for name, x in (('voice', voice), ('music', music), ('fx', fx)):
        nz = x[np.abs(x).max(1) > 1e-4]
        print(f'{name:6s} rms {rms_db(nz):6.1f} dBFS  peak {20*np.log10(np.abs(x).max()+1e-9):6.1f}')
    print('ok', AUD / 'mix_animatic.mp3', f'{total:.1f}s')

if __name__ == '__main__':
    if '--mix' not in sys.argv:
        generate()
    mix()
