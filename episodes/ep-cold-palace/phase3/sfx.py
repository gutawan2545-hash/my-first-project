"""Sound effects from ElevenLabs sound generation (Chinese-flavoured where it fits)."""
import json, urllib.request, os, concurrent.futures as cf
os.makedirs('audio/sfx', exist_ok=True)
FX = {
 'magic': ('magical time travel shimmer whoosh with soft chime glissando', 2.5),
 'gong': ('large Chinese gong single soft hit with long resonance', 4),
 'creak': ('old heavy wooden palace door slowly creaking open', 3),
 'woodblock': ('two quick Chinese wooden block knocks, comedic timing', 1),
 'scroll': ('paper scroll unrolling quickly', 1.2),
 'brush': ('calligraphy brush strokes on rice paper', 2),
 'abacus': ('wooden abacus beads clicking fast', 1.5),
 'steps': ('several people walking on stone carrying wooden planks', 2.5),
 'broom': ('straw broom sweeping stone courtyard rhythmically', 2.5),
 'tiles': ('light hammer tapping ceramic roof tiles into place', 2),
 'sanding': ('sanding old wood by hand', 2),
 'pour': ('bucket of water poured into a stone pond with splash', 2.5),
 'purr': ('cat purring contentedly close up', 2.5),
 'chime': ('wind chimes and guzheng glissando sparkle reveal', 3),
 'click': ('short soft UI click', 0.5),
 'cup': ('porcelain teacup set down gently on wooden table', 1),
 'birds': ('peaceful garden ambience with songbirds and light breeze', 8),
 'wind': ('cold lonely wind through an empty courtyard, distant crow', 8),
 'swoosh': ('soft paper swoosh for an animated graphic', 1),
 'dusk': ('evening garden ambience with crickets and distant water', 8),
 'koi': ('koi fish splashing gently at the pond surface', 2),
 'stop': ('record stops abruptly, comedic silence cue', 0.8),
}
def gen(k):
    text, d = FX[k]
    req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128',
                                 data=json.dumps({'text': text, 'duration_seconds': d, 'prompt_influence': 0.5}).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=300) as r:
        open(f'audio/sfx/{k}.mp3', 'wb').write(r.read())
    return k
with cf.ThreadPoolExecutor(4) as ex:
    for k in ex.map(gen, FX):
        print('ok', k, flush=True)
