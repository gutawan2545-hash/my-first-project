# layers/*.png + mix.wav -> out/contractor_survival_preview_4k.mp4 (2160x3840, 30 fps) + a 1080p copy
# Each shot: slow zoom on the picture, subtitle fades in on top (does not zoom), small eye watermark top-right
# (hidden on full-screen graphic cards). Shots cross-fade 0.3 s; the last shot hard-cuts (record scratch) to the outro.
import json, subprocess, os, sys
from PIL import Image

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H, F = 30, 2160, 3840, 0.3
shots = json.load(open('shots.json'))
os.makedirs('seg', exist_ok=True); os.makedirs('out', exist_ok=True)
logo = Image.open('../../../pipeline/v2/logo.png').crop((28, 38, 264, 260))
logo.thumbnail((96, 96)); a = logo.split()[3].point(lambda v: int(v * .6)); logo.putalpha(a); logo.save('eye.png')

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

only = set(sys.argv[1:])
for i, s in enumerate(shots):
    D = s['t1'] - s['t0']
    L = D + (F if i < len(shots) - 1 else 0)
    nf = round(L * FPS)
    out = f'seg/{i:02d}.mp4'
    if only and str(i) not in only and os.path.exists(out): continue
    zmax = 1.02 if s['graphic'] else 1.05
    z = f"1+{zmax-1:.3f}*on/{nf}"
    # alternate a gentle drift so consecutive shots do not move identically
    dx = ['0', f'(iw-iw/zoom)*0.15*on/{nf}', f'(iw-iw/zoom)*(-0.15)*on/{nf}'][i % 3]
    inputs = ['-loop', '1', '-framerate', str(FPS), '-t', f'{L:.3f}', '-i', f'layers/img_{i:02d}.png']
    fc = (f"[0:v]scale={W}:{H},zoompan=z='{z}':x='iw/2-(iw/zoom/2)+{dx}':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
          f"noise=c0s=4:c0f=t,format=yuv420p[v0]")
    last = 'v0'; k = 1
    sub = f'layers/sub_{i:02d}.png'
    if os.path.exists(sub):
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', f'{L:.3f}', '-i', sub]
        fc += f";[{k}:v]format=rgba,fade=in:st=0.12:d=0.3:alpha=1[s{k}];[{last}][s{k}]overlay=0:0:format=auto[v{k}]"
        last = f'v{k}'; k += 1
    if not s['graphic']:
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', f'{L:.3f}', '-i', 'eye.png']
        fc += f";[{k}:v]format=rgba[e];[{last}][e]overlay={W-96-56}:{56}:format=auto[v{k}]"
        last = f'v{k}'; k += 1
    run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc + f';[{last}]format=yuv420p[o]', '-map', '[o]',
         '-frames:v', str(nf), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', out])
    print(i, s['n'], f'{L:.2f}s', flush=True)

# cross-fade chain (offset = start time of the next shot)
inputs, fc, prev = [], '', '0:v'
for i in range(len(shots)):
    inputs += ['-i', f'seg/{i:02d}.mp4']
for i in range(1, len(shots)):
    off = shots[i]['t0']
    outl = f'x{i}'
    trans = 'fade' if i < len(shots) - 1 else 'fade'
    fc += f"[{prev}][{i}:v]xfade=transition={trans}:duration={F}:offset={off:.3f}[{outl}];"
    prev = outl
# outro (Odd Hours logo), scaled to 4K/30 fps, hard cut after the record scratch
inputs += ['-i', '../../../episodes/ep-4am-transfer/v2/outro.mp4', '-i', 'mix.wav']
no = len(shots)
fc += (f"[{no}:v]scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,setsar=1[ov];[{prev}]setsar=1[bv];[bv][ov]concat=n=2:v=1:a=0[v];"
       f"[{no+1}:a]aresample=48000,apad=pad_dur=0[ma];[{no}:a]aresample=48000[oa];[ma][oa]concat=n=2:v=0:a=1[a]")
run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'out/contractor_survival_preview_4k.mp4'])
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'out/contractor_survival_preview_4k.mp4', '-vf', 'scale=1080:1920:flags=lanczos',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'copy', '-movflags', '+faststart', 'out/contractor_survival_preview_1080p.mp4'])
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=width,height,r_frame_rate', '-of', 'compact',
                      'out/contractor_survival_preview_4k.mp4'], capture_output=True, text=True).stdout)
