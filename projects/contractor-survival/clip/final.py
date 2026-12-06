# Second stage (memory-safe): cross-fade the per-shot segments in chunks, then the chunks, add mix + outro.
import json, subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H, F, CH = 30, 2160, 3840, 0.3, 9
shots = json.load(open('shots.json'))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); sys.exit(1)

def chain(files, starts, out, crf='14', preset='veryfast'):
    """files[i] begins at starts[i] (seconds, relative to files[0]); each but the last carries +F overlap"""
    inp = sum((['-i', f] for f in files), [])
    if len(files) == 1:
        run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-c', 'copy', out]); return
    fc, prev = '', '0:v'
    for i in range(1, len(files)):
        fc += f"[{prev}][{i}:v]xfade=transition=fade:duration={F}:offset={starts[i]:.3f}[x{i}];"; prev = f'x{i}'
    run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-filter_complex', fc.rstrip(';'), '-map', f'[{prev}]',
         '-c:v', 'libx264', '-preset', preset, '-crf', crf, '-pix_fmt', 'yuv420p', '-r', str(FPS), out])

chunks, cstart = [], []
for k in range(0, len(shots), CH):
    idx = list(range(k, min(k + CH, len(shots))))
    t0 = shots[idx[0]]['t0']
    out = f'seg/chunk_{k//CH}.mp4'
    chain([f'seg/{i:02d}.mp4' for i in idx], [shots[i]['t0'] - t0 for i in idx], out)
    chunks.append(out); cstart.append(t0); print('chunk', k // CH, flush=True)
chain(chunks, cstart, 'seg/body.mp4', crf='16', preset='fast')
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'seg/body.mp4', '-i', '../../../episodes/ep-4am-transfer/v2/outro.mp4', '-i', 'mix.wav',
     '-filter_complex', f"[1:v]scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,setsar=1[ov];[0:v]setsar=1[bv];[bv][ov]concat=n=2:v=1:a=0[v];"
                        "[2:a]aresample=48000[ma];[1:a]aresample=48000[oa];[ma][oa]concat=n=2:v=0:a=1[a]",
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'out/contractor_survival_preview_4k.mp4'])
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'out/contractor_survival_preview_4k.mp4', '-vf', 'scale=1080:1920:flags=lanczos',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'copy', '-movflags', '+faststart', 'out/contractor_survival_preview_1080p.mp4'])
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=width,height,r_frame_rate', '-of', 'compact',
                      'out/contractor_survival_preview_4k.mp4'], capture_output=True, text=True).stdout)
