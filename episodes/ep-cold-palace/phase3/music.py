"""Score: one ElevenLabs music track whose sections follow the scene times in timeline.json."""
import json, urllib.request
TL = json.load(open('timeline.json'))
STY = [
 (['mysterious', 'magical shimmer', 'guzheng harmonics', 'soft taiko pulse', 'xiao flute'], ['vocals', 'drum kit'], 'time travel, ends with a sudden stop'),
 (['melancholic', 'slow erhu solo', 'sparse guzheng', 'wind'], ['vocals', 'drums'], 'sad deserted palace, last 3 seconds turn bright and playful'),
 (['playful', 'bouncy pizzicato', 'guzheng plucks', 'woodblock', 'dizi melody', 'light percussion'], ['vocals'], 'clever planning, upbeat'),
 (['energetic', 'rhythmic', 'pipa and guzheng ostinato', 'small drums', 'dizi', 'cheerful montage'], ['vocals', 'electric guitar'], 'renovation montage, steady driving beat'),
 (['grand', 'cinematic', 'warm strings with guzheng', 'swelling erhu and dizi', 'big gong', 'triumphant'], ['vocals'], 'grand reveal, builds to a proud climax'),
 (['comedic', 'courtly', 'brisk pizzicato', 'pipa', 'woodblock', 'playful bassoon-like sheng'], ['vocals'], 'rumours spread, palace gossip'),
 (['light comedic', 'gentle guzheng', 'warm', 'sparse', 'pauses for jokes', 'soft ending'], ['vocals', 'heavy drums'], 'emperor visits, ends warm and cosy'),
]
secs = []
for (pos, neg, note), sc in zip(STY, TL['scenes']):
    secs.append({'section_name': sc['name'].split(' · ')[1], 'positive_local_styles': pos + [note], 'negative_local_styles': neg,
                 'duration_ms': int(round((sc['t1'] - sc['t0']) * 1000)), 'lines': []})
secs.append({'section_name': 'question card', 'positive_local_styles': ['gentle guzheng loop', 'curious', 'light'], 'negative_local_styles': ['vocals'], 'duration_ms': 4400, 'lines': []})
plan = {'positive_global_styles': ['traditional Chinese orchestra', 'cinematic fantasy', 'cozy', 'instrumental', 'mid-range mix', 'pentatonic'],
        'negative_global_styles': ['vocals', 'singing', 'lyrics', 'EDM', 'heavy bass', 'rock'], 'sections': secs}
req = urllib.request.Request('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', data=json.dumps({'composition_plan': plan}).encode(), headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=580) as r:
    open('audio/score.mp3', 'wb').write(r.read())
json.dump(plan, open('audio/score_plan.json', 'w'), ensure_ascii=False, indent=1)
print('score ok')
