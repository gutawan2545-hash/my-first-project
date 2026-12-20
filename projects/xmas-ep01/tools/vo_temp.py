"""Phase 06: temporary voice-over (scratch VO) for the animatic, via the ElevenLabs text-to-speech API.

Not the final cast. One library voice per character (see VOICES); 'family' lines are all five voices mixed.
Also voices the reading-only shots (S04 numbers, S05 and S08 vocab/sentences/quiz) as Xiaoyue, with a gap
after each item so viewers can repeat.

Cached: a clip is only requested again if its text or voice changes (key = hash of voice+model+text).
Run: python3 -I tools/vo_temp.py
Out: public/vo/<id>.mp3 and data/vo_temp.json (id, speaker, text, file, seconds)
"""
import hashlib, json, pathlib, subprocess, sys, urllib.request

root = pathlib.Path(__file__).resolve().parents[1]
OUT = root / 'public/vo'
CACHE = root / 'assets/audio/vo_cache'
MODEL = 'eleven_v3'
VOICES = {   # ElevenLabs library voices (temporary casting)
    'xiaoyue': 'ROYU5z7ZV4pLveqTU0Do',   # Xiaoyu - Sweet and Gentle (young female)
    'didi':    'ncfVpckS6VF8edUd8USJ',   # Lily Xu - Sweet & Energetic (bright, stands in for a young boy)
    'gege':    'NQeNmZaYigdXrzsGNA9w',   # Muye - Calm Modern Mandarin (young male)
    'mama':    'upsDIwcLEC8zo0iyX5kE',   # Mei - Graceful and Serene (middle-aged female)
    'baba':    'wRGvBzuCaQQE2Z3xUMlm',   # Ming - Calm and Storied (middle-aged male)
    'clerk':   'G7hYRdg2L7YRMnIuBwxY',   # Henry - Clear & Professional (male)
}
GAP = 1.6   # seconds of silence after each item in a reading list (time to repeat)

def tts(voice, text, lang='zh'):
    key = hashlib.sha1(f'{voice}|{MODEL}|{text}{"" if lang == "zh" else "|" + lang}'.encode()).hexdigest()[:16]
    f = CACHE / f'{key}.mp3'
    if not f.exists():
        body = json.dumps({'text': text, 'model_id': MODEL, 'language_code': lang}).encode()
        req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128', body,
                                     {'Content-Type': 'application/json', 'xi-api-key': 'proxy-injected'})
        with urllib.request.urlopen(req, timeout=120) as r:
            f.write_bytes(r.read())
        print('  tts', key, text)
    return f

TRIM = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,'
        'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse')

def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)

def seconds(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).decode())

def items():
    sc = json.loads((root/'data/script.json').read_text())
    out = [dict(id=l['id'], speaker=l['speaker'], parts=[l['hanzi']]) for l in sc['lines']]
    sb = json.loads((root/'data/storyboard.json').read_text())
    for s in sb:
        if s['line_id'] or not s['dialogue']:
            continue
        parts = [p.strip() for p in s['dialogue'].replace(' / ', '·').split('·') if p.strip()]
        parts = [p.replace('A. ', 'A，').replace('B. ', 'B，').replace('C. ', 'C，') for p in parts]
        out.append(dict(id=s['shot'], speaker='xiaoyue', parts=parts))
    # reading-only shots that have no dialogue field
    # numbers: Chinese, a short breath, the Thai word, then time to repeat -> (text, language, gap after)
    nums = [('一', 'หนึ่ง'), ('二', 'สอง'), ('三', 'สาม'), ('四', 'สี่'), ('五', 'ห้า')]
    out.append(dict(id='S04-NUMBERS', speaker='xiaoyue',
                    parts=[q for i, (z, th) in enumerate(nums) for q in ((z, 'zh', 0.35), (th, 'th', 1.2 if i < 4 else 0.0))]))
    out.append(dict(id='S05-VOCAB', speaker='xiaoyue', parts=['手机', '肥皂', '这不是手机，这是肥皂。']))
    return out

def main():
    OUT.mkdir(parents=True, exist_ok=True); CACHE.mkdir(parents=True, exist_ok=True)
    man = []
    for it in items():
        dst = OUT / f'{it["id"]}.mp3'
        if it['speaker'] == 'family':          # everyone together: mix the five voices
            clips = [tts(VOICES[c], it['parts'][0]) for c in ('xiaoyue', 'didi', 'gege', 'mama', 'baba')]
            ff(*sum((['-i', str(c)] for c in clips), []), '-filter_complex', f'amix=inputs={len(clips)}:normalize=0,volume=0.55,{TRIM}', '-b:a', '128k', str(dst))
        elif isinstance(it['parts'][0], tuple):   # mixed-language list with its own gaps; keeps each part's start time
            marks, t, segs = [], 0.0, []
            for k, (txt, lang, gap) in enumerate(it['parts']):
                seg = CACHE / f'_seg{k}.wav'
                ff('-i', str(tts(VOICES[it['speaker']], txt, lang)), '-af', f'{TRIM},apad=pad_dur={gap}', '-ar', '44100', '-ac', '1', str(seg))
                marks.append(dict(text=txt, lang=lang, at=round(t, 3))); t += seconds(seg); segs.append(seg)
            ff(*sum((['-i', str(c)] for c in segs), []), '-filter_complex',
               ''.join(f'[{i}:a]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=0:a=1', '-b:a', '128k', str(dst))
            it['marks'] = marks
            for c in segs: c.unlink()
        else:
            clips = [tts(VOICES[it['speaker']], p) for p in it['parts']]
            if len(clips) == 1:
                ff('-i', str(clips[0]), '-af', TRIM, '-b:a', '128k', str(dst))
            else:                               # list read-out: item, gap, item, gap ...
                n = len(clips)
                inputs = sum((['-i', str(c)] for c in clips), [])
                chain = ''.join(f'[{i}:a]{TRIM},apad=pad_dur={GAP}[p{i}];' for i in range(n - 1)) + f'[{n-1}:a]{TRIM}[p{n-1}];'
                cat = ''.join(f'[p{i}]' for i in range(n))
                ff(*inputs, '-filter_complex', f'{chain}{cat}concat=n={n}:v=0:a=1', '-b:a', '128k', str(dst))
        man.append(dict(id=it['id'], speaker=it['speaker'], text=' / '.join(p if isinstance(p, str) else p[0] for p in it['parts']), file=f'vo/{dst.name}', seconds=round(seconds(dst), 2),
                        **({'marks': it['marks']} if 'marks' in it else {})))
    (root/'data/vo_temp.json').write_text(json.dumps(man, ensure_ascii=False, indent=1))
    print('ok vo', len(man), 'clips ·', round(sum(m['seconds'] for m in man)), 's of speech')

if __name__ == '__main__':
    main()
