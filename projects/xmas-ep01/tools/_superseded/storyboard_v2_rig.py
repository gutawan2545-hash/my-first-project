"""Phase 05: build the shot-by-shot storyboard (one scene file per sheet: tools/sb_s01.py, ...).

Out: data/storyboard.json (every field the brief asks for, per shot)
     src/generated/storyboard.ts (one SVG frame per shot -> Remotion composition Storyboard, frame i = shot i)
Run: python3 -I tools/storyboard.py && npm run render:storyboard
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_engine as E  # noqa: E402
import sb_s01, sb_s02, sb_s03, sb_s04, sb_s05, sb_s06, sb_s07, sb_s08  # noqa: E402,E401

root = E.root
SCENES = [('S01', sb_s01), ('S02', sb_s02), ('S03', sb_s03), ('S04', sb_s04), ('S05', sb_s05), ('S06', sb_s06), ('S07', sb_s07), ('S08', sb_s08)]

# ---------------------------------------------------------------- Phase 06 motion rig (SB_RIG=1)
import os  # noqa: E402
ONLY = set(os.environ.get('SB_RIG_SHOTS', '').split(',')) - {''}
SPEAKERS = {'小月': {'xy'}, '弟弟': {'dd'}, '哥哥': {'gg'}, '妈妈': {'mm'}, '爸爸': {'bb'}, '店员': {'cl'},
            '全家': {'xy', 'dd', 'gg', 'mm', 'bb'}}
SPK = {a['shot']: a['speaker'] for a in json.loads((root/'data/animatic.json').read_text())} if E.rig.ON else {}
RIG_DEFS = ('<filter id="rigKey" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB">'
            '<feFlood flood-color="#ff00ff"></feFlood><feComposite in2="SourceAlpha" operator="in"></feComposite></filter>'
            '<filter id="rigR" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB">'
            '<feFlood flood-color="#ff0000"></feFlood><feComposite in2="SourceAlpha" operator="in"></feComposite></filter>'
            '<filter id="rigSoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"></feGaussianBlur></filter>'
            '<clipPath id="rigBody"><rect x="-2000" y="252" width="4400" height="4000"></rect></clipPath>'
            '<clipPath id="rigHead"><rect x="-2000" y="-4000" width="4400" height="4266"></rect></clipPath>'
            '<style>.rigmk [fill]:not([fill="none"]){fill:#000}.rigmk [stroke]:not([stroke="none"]){stroke:#000}'
            '.rigmk *{filter:none!important;opacity:1!important}'
            '.rigmk [data-arm="L"]{fill:#00ff00;stroke:#00ff00}.rigmk [data-arm="L"] [fill]:not([fill="none"]){fill:#00ff00}'
            '.rigmk [data-arm="L"] [stroke]:not([stroke="none"]){stroke:#00ff00}'
            '.rigmk [data-arm="R"]{fill:#0000ff;stroke:#0000ff}.rigmk [data-arm="R"] [fill]:not([fill="none"]){fill:#0000ff}'
            '.rigmk [data-arm="R"] [stroke]:not([stroke="none"]){stroke:#0000ff}</style>')
JOBS_W, JOBS_M, RIGGED = [], [], []

def rig_shot(sid, frame):
    inst = E.rig.INST
    placed = lambda i: f'<g transform="{i["place"]}">{i["variants"]["base"]}</g>'
    if len(E.rig.CAMS) != 1 or not inst:        # nested frames (photo) or no cast: a still plate
        for i in inst:
            frame = frame.replace(f'§R{i["iid"]}§', placed(i))
        inst = []
    out = []
    for i in inst:
        v = i['variants']
        if i['kind'] == 'cat':
            m1 = f'<g style="mix-blend-mode:screen"><g filter="url(#rigR)">{v["base"]}</g></g>'
            m2 = ''
        else:
            m1 = (f'<g style="mix-blend-mode:screen"><g filter="url(#rigR)"><g clip-path="url(#rigBody)">{v["noarm"]}</g></g></g>'
                  f'<g class="rigmk" style="mix-blend-mode:screen">{v["base"]}</g>')
            (ex, ey, erx, ery), (mx, my, mrx, mry) = E.rig.eye_mouth(i['look'])
            m2 = (f'<g style="mix-blend-mode:screen"><g filter="url(#rigR)"><g clip-path="url(#rigHead)">{v["base"]}</g></g></g>'
                  f'<ellipse cx="{ex}" cy="{ey}" rx="{erx}" ry="{ery}" fill="#00ff00" filter="url(#rigSoft)" style="mix-blend-mode:screen"></ellipse>'
                  f'<ellipse cx="{mx}" cy="{my}" rx="{mrx}" ry="{mry}" fill="#0000ff" filter="url(#rigSoft)" style="mix-blend-mode:screen"></ellipse>')
        out.append(dict(i, m1=m1, m2=m2))
        JOBS_W.extend([sid, i['iid'], k] for k in list(v) + ['key', 'alone'])
        JOBS_M.extend([sid, i['iid'], k] for k in ('m1', 'm2') if (k == 'm1' or m2))
    JOBS_W.append([sid, -1, 'plate'])
    if inst:
        RIGGED.append(sid)
    d = root/'public/rig/src'; d.mkdir(parents=True, exist_ok=True)
    (d/f'{sid}.json').write_text(json.dumps(dict(shot=sid, frame=frame, cam=E.rig.CAMS[0] if E.rig.CAMS else None, inst=out)))

def secs(t):
    m, s = t.split(':'); return int(m) * 60 + int(s)

def main():
    script = json.loads((root/'data/script.json').read_text())
    lines = {l['id']: l for l in script['lines']}
    shots, frames = [], []
    for sid, mod in SCENES:
        for s in mod.SHOTS:
            if isinstance(s['line'], dict):      # on-screen learning content read by Xiaoyue (S08 vocab / sentences / quiz)
                l = dict(s['line'], speaker_hanzi=s['line']['speaker'])
            else:
                l = lines.get(s['line']) if s['line'] else None
            rec = {'scene': sid, 'shot': s['id'], 'start': s['start'], 'end': s['end'], 'duration': secs(s['end']) - secs(s['start']),
                   'camera_angle': s['angle'], 'shot_size': s['size'], 'camera_movement': s['move'], 'character_position': s['pos'],
                   'character_action': s['action'], 'facial_expression': s['face'],
                   'speaker': l['speaker_hanzi'] if l else None, 'dialogue': l['hanzi'] if l else None,
                   'pinyin': l['pinyin'] if l else None, 'thai_phonetic': l['thai_phonetic'] if l else None,
                   'thai': l['thai'] if l else None, 'line_id': s['line'] if isinstance(s['line'], str) else None,
                   'sfx': s['sfx'], 'bgm': s['bgm'], 'transition': s['trans'], 'assets': s['assets']}
            shots.append(rec)
            if E.rig.ON:
                if ONLY and s['id'] not in ONLY:
                    continue
                E.rig.INST.clear(); E.rig.CAMS.clear()
                E.rig.SPEAK = SPEAKERS.get(SPK.get(s['id']), set())
            frames.append(s['build']())
            if E.rig.ON:
                rig_shot(s['id'], frames[-1])
    if E.rig.ON:
        (root/'src/generated/rig_jobs.ts').write_text('// Generated by SB_RIG=1 tools/storyboard.py — do not edit by hand.\n'
            f'export const RIG_DEFS = {json.dumps(E.defs() + RIG_DEFS)};\n'
            f'export const RIG_JOBS_W: [string, number, string][] = {json.dumps(JOBS_W)};\n'
            f'export const RIG_JOBS_M: [string, number, string][] = {json.dumps(JOBS_M)};\n')
        print('ok rig ·', len(RIGGED), 'shots rigged ·', len(JOBS_W), 'W jobs ·', len(JOBS_M), 'mask jobs'); return
    d = E.defs()
    if E.CLEAN:     # Phase 06: clean plates for the animatic (same shots, no storyboard notes)
        (root/'src/generated/animatic_frames.ts').write_text('// Generated by SB_CLEAN=1 tools/storyboard.py — do not edit by hand.\n'
            f'export const AF_DEFS = {json.dumps(d)};\nexport const AF_FRAMES: string[] = {json.dumps(frames)};\n')
        print('ok animatic plates ·', len(frames)); return
    (root/'data/storyboard.json').write_text(json.dumps(shots, ensure_ascii=False, indent=1))
    (root/'src/generated/storyboard.ts').write_text('// Generated by tools/storyboard.py — do not edit by hand.\n'
        f'export const SB_DEFS = {json.dumps(d)};\nexport const SB_FRAMES: string[] = {json.dumps(frames)};\n'
        f'export const SB_IDS: string[] = {json.dumps([s["shot"] for s in shots])};\n')
    full = d + ''.join(frames)
    ids = set(re.findall(r'id="([^"]+)"', full)); urls = set(re.findall(r'url\(#([^)]+)\)', full))
    tot = sum(s['duration'] for s in shots)
    print(f'ok storyboard · {len(shots)} shots · {tot}s · missing refs:', sorted(urls - ids), '· KB', len(full) // 1024)

if __name__ == '__main__':
    main()
