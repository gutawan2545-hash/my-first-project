"""Copy the rendered clean plates (out/animatic-plates/element-NNN.jpeg, frame i = shot i) to
public/animatic/sb/<shot>.jpg at 1920 wide for the Animatic composition."""
import json, os, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shots = [s['shot'] for s in json.load(open(os.path.join(ROOT, 'data/animatic.json')))]
src = sorted(glob.glob(os.path.join(ROOT, 'out/animatic-plates/element-*.jpeg')))
assert len(src) == len(shots), (len(src), len(shots))
dst = os.path.join(ROOT, 'public/animatic/sb'); os.makedirs(dst, exist_ok=True)
for f, s in zip(src, shots):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', 'scale=1920:-2', '-q:v', '3', os.path.join(dst, s + '.jpg')], check=True)
print(len(shots), 'plates ->', dst)
