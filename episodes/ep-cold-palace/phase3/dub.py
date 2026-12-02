"""Dubs The Cold Palace Makeover (ElevenLabs v3). Each take is checked with speech-to-text and
re-recorded if unclear; the closest take is kept. Stops before passing the credit ceiling.
The API key is injected by the network proxy; nothing here holds it."""
import json, os, re, subprocess, difflib
import urllib.request

API = 'https://api.elevenlabs.io/v1'
VOICE = {'N': 'R1WTQRnRhm8G4JO3uPpZ',   # Odd Hours Storyteller TH (F)
         'L': 'HmdKfx8YGb529nhdfgxg',   # Lin Yue: young, sweet, a bit cheeky
         'E': 'qJqi8XxeBcos4asE2nOV',   # eunuch: formal, around 40
         'K': 'bTU3YcWRdgcxQzaPPSNs'}   # emperor: early 30s
CEILING = 2000
# key, voice, text (v3 audio tags in brackets are not spoken)
PLAN = [
    ('E1', 'E', '[formal] ฝ่าบาทมีรับสั่ง... ให้เจ้าไปอยู่ตำหนักเย็น!'),
    ('L1', 'L', '[confused] เดี๋ยวนะ... ฉันเพิ่งมาถึงเองนะ!'),
    ('N1', 'N', 'ตำหนักเย็น... คือที่ที่ไม่มีสนมคนไหนอยากมาอยู่ [pause] แต่สำหรับนางแล้ว...'),
    ('L2', 'L', '[curious] พื้นที่ตั้งเยอะขนาดนี้... อยู่คนเดียวเลยเหรอ?'),
    ('L3', 'L', '[excited] ตรงนี้ทำห้องนอน ตรงนั้นทำสวน ส่วนตรงนี้... ทำบ่อปลา!'),
    ('N2', 'N', '[playful] เมื่อมีแผนแล้ว นางจึงนำเครื่องประดับบางส่วนไปแลกวัสดุ และขอความช่วยเหลือจากคนดูแลตำหนัก'),
    ('N3', 'N', '[warmly] จากตำหนักที่ไม่มีใครอยากมาอยู่... กลายเป็นสถานที่ที่นางไม่อยากออกไปไหนอีกเลย'),
    ('E2', 'E', '[hesitant] ฝ่าบาทพ่ะย่ะค่ะ... กระหม่อมว่าตำหนักเย็นตอนนี้ น่าอยู่กว่าตำหนักของพระองค์อีกพ่ะย่ะค่ะ'),
    ('K1', 'K', '[clears throat] ข้าจะคืนตำแหน่งให้เจ้า... กลับเข้าวังเสียเถอะ'),
    ('L4', 'L', '[calm] ไม่เพคะ... [pause] ที่นี่ไม่มีใครแย่งห้องน้ำกับหม่อมฉัน'),
]
os.makedirs('audio/vo', exist_ok=True)
used = 0

def post_json(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()

def spoken(text):
    return re.sub(r'\[[^\]]*\]', '', text)

def tts(key, v, text, take, stability):
    global used
    if used + len(text) > CEILING:
        raise SystemExit(f'STOP: next take would pass the {CEILING}-credit ceiling (used {used})')
    audio = post_json(f'{API}/text-to-speech/{VOICE[v]}?output_format=mp3_44100_128',
                      {'text': text, 'model_id': 'eleven_v3', 'voice_settings': {'stability': stability}})
    used += len(text)
    path = f'audio/vo/{key}_t{take}.mp3'
    open(path, 'wb').write(audio)
    return path

def stt(path):
    out = subprocess.run(['curl', '-s', '-X', 'POST', f'{API}/speech-to-text', '-F', 'model_id=scribe_v1', '-F', 'language_code=tha', '-F', f'file=@{path}'],
                         capture_output=True, text=True, timeout=180).stdout
    try:
        return json.loads(out).get('text')
    except Exception:
        return None

norm = lambda s: re.sub(r'[\s\.\?\!…,"\'“”]|\[[^\]]*\]', '', s)
results = {}
for key, v, text in PLAN:
    target = norm(spoken(text)); takes = []
    for take, stab in enumerate([0.5, 0.5, 1.0], start=1):
        path = tts(key, v, text, take, stab)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout or 0)
        heard = stt(path)
        score = difflib.SequenceMatcher(None, target, norm(heard or '')).ratio() if heard is not None else None
        takes.append(dict(path=path, take=take, dur=round(dur, 2), heard=heard, score=score))
        print(f'{key} take{take} dur={dur:.2f}s score={score} heard={heard!r} (credits {used})', flush=True)
        if score is None or score >= 0.88:
            break
    best = max(takes, key=lambda x: (x['score'] or 0, -x['take']))
    results[key] = dict(best=best, takes=takes, text=spoken(text).strip(), who=v)
    json.dump(dict(used=used, results=results), open('audio/vo/report.json', 'w'), ensure_ascii=False, indent=1)
print('DONE credits used', used)
