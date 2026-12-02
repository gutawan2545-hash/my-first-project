"""Dubs the Egypt episode narration with the designed storyteller voice (ElevenLabs eleven_v3, with character timestamps).
Writes vo/<key>.mp3, vo/<key>.wav and vo/<key>.align.json (read by script.build_timeline()).
Stops before passing the credit ceiling. The API key is injected by the network proxy.
Usage: python3 dub_egypt.py [key ...]   (no keys = all lines not yet recorded)"""
import json, os, sys, base64, subprocess, urllib.request
from script import VO

API = 'https://api.elevenlabs.io/v1'
VOICE = 'R1WTQRnRhm8G4JO3uPpZ'          # Odd Hours Storyteller TH (F), designed voice (was ตะวัน IM6pYHlwZQDuZqGBrSYI)
CEILING = 4000
os.makedirs('vo', exist_ok=True)
used_p = 'vo/credits_used.json'
used = json.load(open(used_p))['used'] if os.path.exists(used_p) else 0

keys = sys.argv[1:] or [k for k in VO if not os.path.exists(f'vo/{k}.align.json')]
for k in keys:
    text = VO[k]
    if used + len(text) > CEILING:
        raise SystemExit(f'STOP: {k} would pass the {CEILING}-character ceiling (used {used})')
    body = {'text': text, 'model_id': 'eleven_v3', 'language_code': 'th',
            'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8}}
    req = urllib.request.Request(f'{API}/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',
                                 data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.loads(r.read())
    used += len(text); json.dump({'used': used}, open(used_p, 'w'))
    open(f'vo/{k}.mp3', 'wb').write(base64.b64decode(d['audio_base64']))
    al = d.get('normalized_alignment') or d['alignment']
    json.dump(d['alignment'], open(f'vo/{k}.align.json', 'w'), ensure_ascii=False)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo/{k}.mp3', '-ar', '48000', '-ac', '1', f'vo/{k}.wav'], check=True)
    dur = d['alignment']['character_end_times_seconds'][-1]
    print(f'{k}: {len(text)} chars, {dur:.2f}s  (used {used})', flush=True)
print('done, characters used', used)
