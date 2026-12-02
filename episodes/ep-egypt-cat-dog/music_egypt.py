"""Generates the episode's music cues with ElevenLabs music (instrumental) -> music/<cue>.wav.
Cue lengths follow the real-voice timeline (scene groups) plus a crossfade tail. Only missing cues are generated."""
import json, os, subprocess, urllib.request
from script import build_timeline
from shots import SHOTS

TL = build_timeline(); T = {s['id']: s for s in TL['shots']}
def span(scenes):
    xs = [T[s['id']] for s in SHOTS if s['scene'] in scenes]
    return min(x['t0'] for x in xs), max(x['t1'] for x in xs)
BASE = ('Instrumental underscore for a cute, light-hearted 2D animated history explainer about cats and dogs in ancient Egypt. '
        'Mid-range instruments that play well on phone speakers, no heavy sub bass, no vocals, sits under a narrator. ')
CUES = {
 'A': ((1, 2, 3), BASE + 'Playful and curious: plucked oud, pizzicato strings, light frame drum and finger cymbals, a little harp, '
                   'bouncy medium tempo around 100 bpm, warm and sunny, gentle Middle-Eastern Phrygian colour.'),
 'B': ((4, 5), BASE + 'Graceful and a little mystical: harp arpeggios, soft ney flute melody, warm string pad, light hand percussion, '
                   'elegant palace mood, slow-medium tempo around 80 bpm.'),
 'C': ((6, 7), BASE + 'Adventurous walking rhythm: darbuka groove, plucked oud riff, light pizzicato, a hint of brass, cheerful hunting-trip feel, '
                   'tempo around 105 bpm, still soft enough for narration.'),
 'D': ((8, 9, 10), BASE + 'Serious and mysterious but not scary: low warm drone, slow ney flute, soft harp, distant frame drum, '
                   'solemn tomb and afterlife mood, sparse, slow around 70 bpm, gentle and respectful.'),
 'E': ((11, 12), BASE + 'Back to playful then warm and resolving: plucked oud and harp, light percussion, friendly ending that settles '
                   'on a warm final chord, medium tempo around 95 bpm.'),
}
os.makedirs('music', exist_ok=True)
plan = {}
for k, (scenes, prompt) in CUES.items():
    a, b = span(scenes); length = round(b - a + 3.0, 1); plan[k] = dict(t0=a, t1=b, length=length)
    wav = f'music/{k}.wav'
    if os.path.exists(wav): continue
    req = urllib.request.Request('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128', data=json.dumps(
        {'prompt': prompt, 'music_length_ms': int(length * 1000), 'model_id': 'music_v1', 'force_instrumental': True}).encode(),
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=600) as r: open(f'music/{k}.mp3', 'wb').write(r.read())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'music/{k}.mp3', '-ar', '48000', '-ac', '2', wav], check=True)
    print('ok', k, length, flush=True)
json.dump(plan, open('music/plan.json', 'w'), indent=1)
