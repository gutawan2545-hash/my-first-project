"""Narration for 'The Secret of Santa Claus' with the channel's James voice (ElevenLabs v3).
Uses the with-timestamps endpoint so subtitles can follow the real voice. Hard credit ceiling.
The API key is injected by the network proxy; nothing here holds it."""
import json, os, base64, subprocess, urllib.request, re, difflib, sys
API = 'https://api.elevenlabs.io/v1'
VOICE = 'S2oNPNuiP27Jy2lVX5uZ'
CEILING = 1100
LINES = [
 ('n1', '[curious] คุณเคยสงสัยไหมว่า... ถ้าซานตาคลอสมีอยู่จริง บ้านและโรงงานผลิตของขวัญของเขา จะซ่อนอยู่ที่ไหน?'),
 ('n2', '[calm] ตามตำนานของชาวฟินแลนด์ ซานตาคลอสอาศัยอยู่บนภูเขาแห่งหนึ่งในแลปแลนด์... ที่มีชื่อว่า คอร์วาตุนตูริ'),
 ('n3', '[softly] ชื่อของภูเขาแห่งนี้ มีความหมายเกี่ยวกับใบหู และมีเรื่องเล่าว่า ซานต้าสามารถรับฟังความปรารถนาของเด็ก ๆ จากทั่วโลก ได้จากที่นี่'),
 ('n4', '[warm] ในโลกแห่งตำนาน ภายในที่พักของซานต้า มีเหล่าเอลฟ์ที่เรียกว่า ต็อนตุ คอยผลิตของเล่น อ่านจดหมาย และจัดเตรียมของขวัญตลอดทั้งปี'),
 ('n5', '[playful] ลองจินตนาการดูว่า โรงงานแห่งนี้อาจมีทั้งแผนกจัดการจดหมาย ห้องเก็บของขวัญ ห้องวางแผนเส้นทาง และคอกกวางเรนเดียร์ สำหรับการเดินทางในคืนคริสต์มาส'),
 ('n6', '[warm] แม้ทั้งหมดจะเป็นเพียงตำนานที่เล่าต่อกันมา แต่ทุกปี เด็ก ๆ ทั่วโลกก็ยังคงส่งจดหมายถึงซานต้า... แล้วถ้าจดหมายของคุณ ส่งไปถึงเขาได้จริง ๆ ปีนี้คุณจะขออะไร?'),
]
print('total chars', sum(len(t) for _, t in LINES))
used = 0; rep = {}
def post(url, body):
    r = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=180) as f: return f.read()
def tts(key, text, take, stab):
    global used
    if used + len(text) > CEILING: raise SystemExit(f'STOP ceiling (used {used})')
    body = {'text': text, 'model_id': 'eleven_v3', 'voice_settings': {'stability': stab}}
    try:
        d = json.loads(post(f'{API}/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128', body))
        audio = base64.b64decode(d['audio_base64']); al = d.get('alignment')
    except urllib.error.HTTPError as e:
        print('timestamps endpoint failed', e.code, e.read()[:200]); audio = post(f'{API}/text-to-speech/{VOICE}?output_format=mp3_44100_128', body); al = None
    used += len(text)
    p = f'vo/{key}_t{take}.mp3'; open(p, 'wb').write(audio)
    if al: json.dump(al, open(f'vo/{key}_t{take}.align.json', 'w'), ensure_ascii=False)
    return p
def stt(p):
    out = subprocess.run(['curl', '-s', '-X', 'POST', f'{API}/speech-to-text', '-F', 'model_id=scribe_v1', '-F', 'language_code=tha', '-F', f'file=@{p}'], capture_output=True, text=True, timeout=180).stdout
    try: return json.loads(out).get('text')
    except Exception: return None
norm = lambda s: re.sub(r'[\s\.\?\!…,"\'“”]|\[[^\]]*\]', '', s or '')
for key, text in LINES:
    takes = []
    for take, stab in ((1, .5), (2, .5)):
        if take == 2 and used + len(text) > CEILING: break
        p = tts(key, text, take, stab)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
        heard = stt(p); sc = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio() if heard else None
        takes.append(dict(path=p, take=take, dur=dur, score=sc, heard=heard))
        print(key, take, f'{dur:.2f}s', sc, heard, 'used', used, flush=True)
        if sc is None or sc >= .85: break
    best = max(takes, key=lambda x: (x['score'] or 0))
    rep[key] = dict(best=best, takes=takes, text=text)
    json.dump(dict(used=used, lines=rep), open('vo/report.json', 'w'), ensure_ascii=False, indent=1)
print('DONE used', used)
