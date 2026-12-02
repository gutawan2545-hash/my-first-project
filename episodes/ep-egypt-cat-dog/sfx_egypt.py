"""Generates the episode's sound-effect library with ElevenLabs sound generation -> sfx/<name>.wav (48 kHz mono).
Only missing files are generated. The API key is injected by the network proxy."""
import json, os, subprocess, urllib.request
API = 'https://api.elevenlabs.io/v1/sound-generation'
LIB = {
 'nile_amb':  ('gentle desert wind, soft Nile water lapping, a few distant birds, calm ambience', 10),
 'whoosh':    ('quick soft cinematic whoosh, airy, clean', 1.0),
 'lick':      ('cat licking its paw, small wet licking sounds, close up, cute', 2.5),
 'purr':      ('cat purring contentedly, close, warm', 3.0),
 'pop':       ('soft bubbly UI pop, gentle, short', 0.5),
 'ding':      ('tiny bright bell ding, light and cute', 1.0),
 'mice':      ('mice scurrying and squeaking on grain sacks', 2.5),
 'grain':     ('dry grain pouring from a woven basket', 2.0),
 'temple':    ('large ancient stone temple ambience, soft echo, low wind, calm', 8),
 'jingle':    ('delicate gold jewelry jingling softly', 1.2),
 'scribble':  ('reed pen scratching on papyrus, writing', 1.6),
 'scratch':   ('comedic vinyl record scratch stop', 1.0),
 'paws_sand': ('dog paws trotting on sand, light footsteps', 2.5),
 'bark':      ('one short friendly dog bark, medium sized dog', 0.8),
 'barks_happy': ('happy dog barking twice, excited and friendly', 1.6),
 'flop':      ('soft fabric whump of a cat flopping down on a cushion', 0.7),
 'collar':    ('small metal tags jingling on a dog collar while walking', 1.2),
 'stone':     ('heavy stone slab sliding and grinding', 2.0),
 'crickets':  ('quiet desert night crickets, calm', 6),
 'scale':     ('wooden balance scale tipping, soft wooden clack', 1.2),
 'scroll':    ('papyrus scroll unrolling, dry paper rustle', 1.5),
 'drip':      ('water drip echoing in a stone tunnel, low wind', 5),
 'scan':      ('soft scanner hum with two small beeps, clean, not harsh', 3.0),
 'birds_dusk': ('small birds chirping as they return to their nests at dusk', 4.0),
 'meow':      ('short lazy cat meow', 1.0),
 'village':   ('distant ancient village ambience, people talking softly far away, goats, calm', 8),
}
os.makedirs('sfx', exist_ok=True)
for name, (prompt, dur) in LIB.items():
    wav = f'sfx/{name}.wav'
    if os.path.exists(wav): continue
    req = urllib.request.Request(API + '?output_format=mp3_44100_128', data=json.dumps(
        {'text': prompt, 'duration_seconds': dur, 'prompt_influence': 0.5}).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=180) as r: open(f'sfx/{name}.mp3', 'wb').write(r.read())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'sfx/{name}.mp3', '-ar', '48000', '-ac', '1', wav], check=True)
    print('ok', name, dur, flush=True)
