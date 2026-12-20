"""Phase 06+ sound: music cues and sound effects (ElevenLabs, generated once and kept in public/audio/),
then a full mixdown of voice + music + effects for the animatic (public/audio/mix_animatic.mp3).

The sound design follows the SFX / BGM columns of data/storyboard.json. Each shot gets a music directive and a
list of effects (SOUND below). Mixing rules:
  - voice is the loudest element; music sits ~10 dB under the voice and ducks a further ~4 dB while anyone talks
  - music cues loop with a crossfade, fade in / out over 1-2 s, never cut hard except where the board asks for it
    (record scratch, "music stops")
  - effects are placed at seconds from the shot start ('v' = from the voice line start)

python3 -I sound.py            generate missing assets, then mix
python3 -I sound.py --mix      mix only
"""
import json, math, os, pathlib, ssl, subprocess, sys, urllib.request
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUD = ROOT / 'public/audio'
SR = 44100

# ---------------- asset library ----------------
MUSIC = {   # id: (prompt, seconds)
    'park': ('Gentle cozy instrumental Christmas music for a children\'s cartoon, celesta and sleigh bells with soft '
             'pizzicato strings and light glockenspiel, relaxed medium tempo, warm, magical and playful, '
             'loopable, no vocals', 90),
    'home': ('Cozy indoor Christmas instrumental for a children\'s cartoon, soft piano with gentle sleigh bells and light '
             'celesta, warm family living room, relaxed medium tempo, loopable, no vocals', 90),
    'scheme': ('Sneaky mischievous tiptoe cartoon music, pizzicato strings and bassoon, playful plotting, light and '
               'comedic, loopable, no vocals', 45),
    'shop': ('Cheerful walking-tempo shopping music for a children\'s cartoon, pizzicato strings, ukulele and '
             'glockenspiel, Christmas season, light, loopable, no vocals', 90),
    'comic': ('Bouncy comedic cartoon music, bassoon and tuba with light percussion and woodblock, silly and playful, '
              'loopable, no vocals', 60),
    'party': ('Bright festive Christmas celebration instrumental, jingle bells, light brass and strings, joyful, '
              'children\'s cartoon, loopable, no vocals', 60),
    'suspense': ('Light playful suspense music for a children\'s game, soft ticking pizzicato and muted bells, gentle '
                 'building anticipation, not scary, loopable, no vocals', 45),
    'fun': ('Fast fun upbeat Christmas instrumental, jingle bells, xylophone and pizzicato, energetic and playful, '
            'children\'s cartoon, loopable, no vocals', 60),
    'learn': ('Relaxed educational background music, soft marimba with light sleigh bells and gentle pads, calm and '
              'friendly, children\'s language lesson, loopable, no vocals', 120),
    'cute': ('Cute sweet playful tune, xylophone and pizzicato with soft bells, light, children\'s cartoon, loopable, '
             'no vocals', 45),
    'warm': ('Warm heartfelt Christmas instrumental, soft piano and cello, tender family moment by the fireplace, slow, '
             'loopable, no vocals', 90),
}
SFX = {     # id: (prompt, seconds or None)
    'amb_park': ('Distant outdoor Christmas fair ambience at night in winter: soft far-away crowd murmur, faint '
                 'children laughing far away, light cold breeze, no music', 22),
    'sleigh': ('Sleigh bells jingling gently, passing by in the distance', 3.5),
    'musicbox': ('Antique carousel music box playing a gentle tinkling waltz melody, slightly distant', 12),
    'carousel_mech': ('Soft mechanical whirring, light creaking and gentle clanking of a slowly turning vintage '
                      'carousel', 8),
    'snow_steps': ('Two people walking side by side on fresh snow, soft crunchy footsteps, close', 6),
    'sparkle': ('Soft magical sparkle chime, short bright twinkle, cartoon', 1.5),
    'harp_up': ('Short bright harp glissando going up, cartoon', 2),
    'scratch': ('Vinyl record scratch, comedic music stop, cartoon', 1.2),
    'wind': ('Cold winter wind whistling softly through an empty fair', 7),
    'slurp': ('Slurping through a straw at the bottom of an almost empty paper cup, comedic', 2),
    'fire': ('Cozy fireplace crackling softly indoors, gentle wood pops, no music', 15),
    'clock': ('Quiet wall clock ticking slowly in a quiet room', 6),
    'clap2': ('Two quick hand claps by one adult, indoor', 1.0),
    'ding': ('Single bright soft bell ding, cartoon notification, clean', 1.0),
    'bill': ('Crisp paper banknote flicked and snapped', 1.0),
    'hup': ('Short comedic cartoon slide whistle going up, quick surprise', 0.8),
    'rimshot': ('Comedic drum hit ba-dum-tss rimshot, cartoon', 1.5),
    'huff': ('Short comedic deflating muted trombone note, sulky', 1.2),
    'pop': ('Soft light cartoon pop, bubble pop, user interface element appearing', 0.6),
    'pizz_up': ('Mischievous rising pizzicato strings scale, sneaky cartoon plotting', 3),
    'shop_bell': ('Shop door bell jingling as the door opens', 2),
    'tools': ('Metal hand tools clinking gently in a hardware store', 3),
    'pickup': ('Picking up a small boxed product from a shelf, light cardboard handling', 1.0),
    'calc': ('Calculator buttons beeping quickly, cartoon', 1.5),
    'gasp': ('Comedic cartoon shock sting, quick orchestral hit with cymbal, surprise', 1.5),
    'ching': ('Old cash register cha-ching with bell', 1.5),
    'tape': ('Packing tape pulled off a roll, long tearing sound', 1.5),
    'thud': ('Heavy cardboard box set down on a wooden floor, soft thud', 1.0),
    'boxpop': ('Small cardboard box lid popping open, light cartoon pop', 0.6),
    'door': ('Bedroom door closing quietly with a soft latch click', 1.2),
    'cardboard': ('Cardboard box flaps rustling and being opened', 1.5),
    'plop': ('Bar of soap dropped into a small cardboard box, soft plop', 0.6),
    'lid': ('Small box lid closing firmly, short tap', 0.5),
    'popper': ('Party popper bang with confetti', 1.2),
    'horn': ('Party horn blower toot, festive', 1.2),
    'bell': ('Single small handbell ring, clear pure tone', 1.2),
    'jar': ('Folded paper slips shaken inside a glass jar', 2.5),
    'drumroll': ('Snare drum roll building suspense, ending with a light cymbal crash', 4),
    'cheer': ('Small family cheering happily indoors, a few people, short', 2),
    'unfold': ('Unfolding a small piece of paper', 0.8),
    'shake': ('Shaking a wrapped gift box, things rattling inside', 2.5),
    'rattle': ('Muffled thumps of an object inside a shaken cardboard box', 2),
    'tear': ('Ripping gift wrapping paper quickly', 1.5),
    'wow': ('Choir singing a short magical aah sting, wonder', 2),
    'giggle': ('Short playful staccato pizzicato notes like someone holding back a giggle, cartoon', 2),
    'bubbles': ('A few small soap bubbles popping, cartoon', 1.2),
    'crickets': ('Crickets chirping in an awkward silence, comedic', 4),
    'bonk': ('Soft comedic low cartoon bonk', 0.8),
    'squish': ('Squishy thump of a bar of soap pressed into a hand, cartoon', 0.6),
    'laugh': ('Family laughing together happily in a living room, adults and kids', 4),
    'cap': ('Lipstick cap pulled off, small pop', 0.5),
    'sigh': ('Short descending slide whistle, a disappointed sigh, cartoon', 1.2),
    'aww': ('Small group of people saying aww in disappointment, comedic', 2),
    'boing': ('Cartoon spring boing, jack in the box popping up', 1.2),
    'applause': ('One person clapping hands quickly and excitedly, indoor', 1.5),
    'chatter': ('Soft indistinct family chatter in a living room, quiet, no music', 6),
    'drill': ('Cordless power drill revving briefly, whirring', 1.2),
    'tapestop': ('Sweet music box melody slowing down and detuning like a tape stop, comedic', 2.5),
    'spoon': ('Teaspoon clinking on a ceramic plate and mug, cozy', 2),
    'sip': ('Sipping hot cocoa from a mug, gentle slurp', 1.0),
    'meow': ('Single sleepy house cat meow, soft', 1.2),
    'snore': ('Cat softly purring and snoring while sleeping', 3),
    'beep': ('Smartphone camera timer button tap beep', 0.5),
    'countdown': ('Smartphone self timer countdown beeps, beep beep beep, speeding up', 4),
    'shutter': ('Camera shutter click', 1.0),
    'whoosh': ('Soft light whoosh, panel sliding in', 0.8),
    'chime': ('Short bright bell chime, two notes', 1.5),
    'tick5': ('Game show clock ticking steadily', 5),
    'click': ('Soft user interface click, game menu selection', 0.5),
    'correct': ('Game show correct answer ding dong chime, cheerful', 1.5),
}

# ---------------- per shot design ----------------
# music: ('start', cue, fade_in) | ('cont',) | ('duck', dB) | ('stop', fade) | ('cut',) | ('silent',)
#        | ('start_at', cue, sec, fade_in)
# sfx:   [(id, at, gain_dB, opts)] at = seconds from shot start, or 'v+0.1' = from the voice start
SOUND = {
    'S01-SH01': dict(music=('start', 'park', 4.0),
                     sfx=[('amb_park', 0, -16, {'bed': 'S01-SH11'}), ('sleigh', 2.2, -14, {}),
                          ('musicbox', 4.5, -20, {})]),
    'S01-SH02': dict(music=('cont',), sfx=[('snow_steps', 0.3, -10, {})]),
    'S01-SH03': dict(music=('cont',), sfx=[('sparkle', 'v+0.05', -12, {})]),
    'S01-SH04': dict(music=('duck', -9), sfx=[('musicbox', 0, -9, {'fade_out': 1.0}), ('carousel_mech', 0, -16, {})]),
    'S01-SH05': dict(music=('cont',), sfx=[]),
    'S01-SH06': dict(music=('cont',), sfx=[]),
    'S01-SH07': dict(music=('cont',), sfx=[]),
    'S01-SH08': dict(music=('cont',), sfx=[('harp_up', 'end-0.2', -10, {})]),
    'S01-SH09': dict(music=('cont',), sfx=[]),
    'S01-SH10': dict(music=('cut_at', 'v+1.1'), sfx=[('scratch', 'v+1.05', -6, {})]),
    'S01-SH11': dict(music=('silent',), sfx=[('wind', 0, -12, {}), ('slurp', 1.6, -8, {}),
                                             ('musicbox', 3.0, -20, {'fade_in': 1.5})]),
}

# ---- S02-S08 (from the SFX / BGM columns of data/storyboard.json) ----
C = ('cont',)
def _sh(sc, n): return f'{sc}-SH{n:02d}'
_AN = {a['shot']: a for a in json.load(open(ROOT / 'data/animatic.json'))}
def _spread(shot, k, a=0.0, b=0.0):
    """k evenly spaced times across the voice line of a shot (seconds from the shot start)."""
    z = _AN[shot]
    t0, t1 = z['vo_at'] + a, z['vo_at'] + (z['vo_sec'] or z['dur'] - 1) - b
    return [round(t0 + (t1 - t0) * i / max(1, k - 1), 2) for i in range(k)]
def _marks(shot, vo_id, lang):
    """Start times (from the shot start) of the parts of a mixed-language reading list in one language."""
    m = next(v for v in json.load(open(ROOT / 'data/vo_temp.json')) if v['id'] == vo_id)
    return [round(_AN[shot]['vo_at'] + k['at'], 2) for k in m['marks'] if k['lang'] == lang]
SOUND.update({
    # S02 living room, the gift-exchange rules
    'S02-SH01': dict(music=('start', 'home', 3.0), sfx=[('fire', 0, -24, {'bed': 'S02-SH13'}), ('clock', 0.5, -24, {}),
                                                         ('clap2', 0.0, -10, {})]),
    'S02-SH02': dict(music=C, sfx=[]),
    'S02-SH03': dict(music=C, sfx=[]),
    'S02-SH04': dict(music=C, sfx=[]),
    'S02-SH05': dict(music=C, sfx=[('bill', 0.4, -12, {}), ('ding', 'v+0.1', -12, {})]),
    'S02-SH06': dict(music=C, sfx=[('hup', 0.2, -12, {})]),
    'S02-SH07': dict(music=('dip', 've+0.0', 0.7), sfx=[('rimshot', 've+0.05', -9, {})]),
    'S02-SH08': dict(music=C, sfx=[('huff', 0.4, -14, {})]),
    'S02-SH09': dict(music=C, sfx=[]),
    'S02-SH10': dict(music=C, sfx=[('pop', t, -15, {}) for t in _spread('S02-SH10', 3)]),
    'S02-SH11': dict(music=('duck', -5), sfx=[]),
    'S02-SH12': dict(music=C, sfx=[]),
    'S02-SH13': dict(music=('start', 'scheme', 1.0), sfx=[('pizz_up', 0.3, -12, {}), ('ding', 've+0.2', -11, {})]),
    # S03 shopping
    'S03A-SH01': dict(music=('start', 'shop', 1.5), sfx=[('shop_bell', 0.2, -11, {}), ('tools', 1.0, -20, {})]),
    'S03A-SH02': dict(music=C, sfx=[('pickup', 1.4, -14, {})]),
    'S03A-SH03': dict(music=C, sfx=[]),
    'S03A-SH04': dict(music=C, sfx=[('ding', 'v+0.2', -12, {})]),
    'S03A-SH05': dict(music=('dip', 'v+0.1', 0.9), sfx=[('calc', 0.1, -15, {}), ('gasp', 'v+0.1', -12, {})]),
    'S03A-SH06': dict(music=C, sfx=[('ding', 'v+0.1', -12, {})]),
    'S03A-SH07': dict(music=C, sfx=[('bill', 0.5, -12, {}), ('ching', 've+0.1', -11, {})]),
    'S03B-SH01': dict(music=C, sfx=[]),
    'S03B-SH02': dict(music=C, sfx=[('sparkle', 0.5, -12, {})]),
    'S03B-SH03': dict(music=C, sfx=[]),
    'S03C-SH01': dict(music=C, sfx=[]),
    'S03C-SH02': dict(music=('duck', -4), sfx=[('musicbox', 0.2, -17, {'fade_out': 1.0, 'cut': 2.8})]),
    'S03C-SH03': dict(music=C, sfx=[]),
    'S03D-SH01': dict(music=C, sfx=[]),
    'S03D-SH02': dict(music=('start', 'comic', 0.6), sfx=[('tape', 0.8, -14, {}), ('boxpop', 2.9, -13, {}),
                                                          ('boxpop', 4.7, -12, {}), ('tape', 6.0, -14, {})]),
    'S03D-SH03': dict(music=('stop_end', 1.0), sfx=[('thud', 0.4, -10, {})]),
    'S03E-SH01': dict(music=('start', 'scheme', 0.5), sfx=[('door', 0.2, -11, {})]),
    'S03E-SH02': dict(music=C, sfx=[('cardboard', 0.5, -14, {})]),
    'S03E-SH03': dict(music=C, sfx=[('plop', 0.8, -11, {}), ('lid', 1.7, -11, {})]),
    'S03E-SH04': dict(music=C, sfx=[('ding', 'v+0.3', -10, {'rate': 1.25})]),
    'S03E-SH05': dict(music=('silent',), sfx=[]),
    'S03E-SH06': dict(music=('silent',), sfx=[('rimshot', 0.8, -10, {})]),
    # S04 Christmas night, drawing numbers
    'S04-SH01': dict(music=('start', 'party', 2.0), sfx=[('fire', 0, -24, {'bed': 'S04-SH11'}), ('sleigh', 0.6, -20, {})]),
    'S04-SH02': dict(music=C, sfx=[('popper', 'v+0.1', -10, {}), ('horn', 'v+0.4', -14, {})]),
    'S04-SH03': dict(music=('duck', -6), sfx=[('bell', t, -12, {'rate': 2 ** (sem / 12)})
                                              for t, sem in zip(_marks('S04-SH03', 'S04-NUMBERS', 'zh'), (0, 2, 4, 5, 7))]),
    'S04-SH04': dict(music=('start', 'suspense', 1.0), sfx=[('jar', 0.3, -12, {})]),
    'S04-SH05': dict(music=C, sfx=[('hup', 0.2, -12, {})]),
    'S04-SH06': dict(music=C, sfx=[]),
    'S04-SH07': dict(music=C, sfx=[]),
    'S04-SH08': dict(music=('stop', 0.5), sfx=[('drumroll', 0.0, -10, {'cut': 3.3, 'fade_out': 0.3})]),
    'S04-SH09': dict(music=('start', 'party', 0.4), sfx=[('unfold', 0.3, -12, {}), ('ding', 'v+0.0', -11, {}),
                                                         ('cheer', 'v+0.4', -15, {})]),
    'S04-SH10': dict(music=('start', 'fun', 1.0), sfx=[x for t in _spread('S04-SH10', 4, -0.4)
                                                       for x in (('unfold', t, -13, {}), ('ding', t + 0.35, -12, {}))]),
    'S04-SH11': dict(music=('duck', -6), sfx=[('shake', 0.5, -13, {}), ('shake', 4.0, -13, {})]),
    # S05 Xiaoyue opens the phone box
    'S05-SH01': dict(music=('start', 'suspense', 1.5), sfx=[('rattle', 0.4, -12, {})]),
    'S05-SH02': dict(music=C, sfx=[('tear', 0.3, -11, {})]),
    'S05-SH03': dict(music=('start', 'party', 0.3), sfx=[('wow', 0.1, -13, {}), ('sparkle', 0.6, -12, {})]),
    'S05-SH04': dict(music=C, sfx=[]),
    'S05-SH05': dict(music=('duck', -5), sfx=[('giggle', 0.4, -12, {})]),
    'S05-SH06': dict(music=('cut_at', 3.0), sfx=[('scratch', 2.95, -7, {}), ('bubbles', 3.4, -14, {})]),
    'S05-SH07': dict(music=('silent',), sfx=[]),
    'S05-SH08': dict(music=('silent',), sfx=[('crickets', 0, -17, {}), ('clock', 0, -18, {})]),
    'S05-SH09': dict(music=('start', 'comic', 1.5), sfx=[('ding', 'v+0.1', -12, {}), ('bonk', 've+0.2', -13, {})]),
    'S05-SH10': dict(music=('start', 'learn', 1.0), sfx=[('pop', t, -14, {}) for t in _spread('S05-SH10', 3, -0.2)]),
    'S05-SH11': dict(music=('start', 'comic', 0.8), sfx=[]),
    'S05-SH12': dict(music=C, sfx=[('huff', 0.3, -13, {})]),
    'S05-SH13': dict(music=C, sfx=[]),
    'S05-SH14': dict(music=C, sfx=[('squish', 'v+0.3', -11, {})]),
    'S05-SH15': dict(music=('stop_end', 1.5), sfx=[('laugh', 0.3, -13, {})]),
    # S06A Mama's lipstick
    'S06A-SH01': dict(music=('start', 'home', 1.5), sfx=[('tape', 0.3, -13, {})]),
    'S06A-SH02': dict(music=C, sfx=[('sparkle', 0.6, -12, {})]),
    'S06A-SH03': dict(music=C, sfx=[('cap', 0.4, -11, {})]),
    'S06A-SH04': dict(music=C, sfx=[]),
    'S06A-SH05': dict(music=('start', 'warm', 1.5), sfx=[]),
    'S06A-SH06': dict(music=C, sfx=[]),
    'S06A-SH07': dict(music=C, sfx=[('sparkle', 0.3, -12, {})]),
    'S06A-SH08': dict(music=C, sfx=[]),
    'S06A-SH09': dict(music=('dip', 0.2, 0.9), sfx=[('sigh', 'v+0.1', -13, {})]),
    # S06B Didi's giant box
    'S06B-SH01': dict(music=('start', 'comic', 0.8), sfx=[('thud', 2.4, -10, {})]),
    'S06B-SH02': dict(music=C, sfx=[('tear', 0.3, -11, {})]),
    'S06B-SH03': dict(music=C, sfx=[('boxpop', 0.6, -11, {})]),
    'S06B-SH04': dict(music=C, sfx=[('boxpop', 0.4, -11, {}), ('rimshot', 've+0.1', -11, {})]),
    'S06B-SH05': dict(music=C, sfx=[('boxpop', 0.4 + 0.95 * k, -12, {'rate': 2 ** (2 * k / 12)}) for k in range(6)]
                      + [('thud', 6.2, -12, {'rate': 1.3})]),
    'S06B-SH06': dict(music=('duck', -6), sfx=[]),
    'S06B-SH07': dict(music=('stop', 0.3), sfx=[('aww', 0.5, -13, {})]),
    'S06B-SH08': dict(music=('silent',), sfx=[]),
    'S06B-SH09': dict(music=('start', 'comic', 0.5), sfx=[('rimshot', 've+0.15', -10, {})]),
    # S06C Gege's bear
    'S06C-SH01': dict(music=('start', 'home', 1.0), sfx=[('rattle', 0.4, -15, {})]),
    'S06C-SH02': dict(music=('dip', 0.3, 1.1), sfx=[('boing', 0.4, -10, {})]),
    'S06C-SH03': dict(music=('silent',), sfx=[]),
    'S06C-SH04': dict(music=('start', 'comic', 0.5), sfx=[('applause', 0.2, -13, {})]),
    'S06C-SH05': dict(music=C, sfx=[]),
    'S06C-SH06': dict(music=C, sfx=[]),
    'S06C-SH07': dict(music=('start', 'cute', 1.2), sfx=[('chatter', 0, -21, {})]),
    # S06D Baba's drill
    'S06D-SH01': dict(music=('start', 'fun', 0.6), sfx=[('sparkle', 0.3, -12, {})]),
    'S06D-SH02': dict(music=C, sfx=[('drill', 0.2, -12, {}), ('drill', 've+0.2', -12, {})]),
    'S06D-SH03': dict(music=C, sfx=[]),
    'S06D-SH04': dict(music=('start', 'warm', 1.2), sfx=[]),
    'S06D-SH05': dict(music=('start', 'cute', 0.8), sfx=[('sparkle', 0.4, -12, {'rate': 1.2})]),
    'S06D-SH06': dict(music=('stop', 0.4), sfx=[('tapestop', 0.0, -12, {}), ('wind', 1.5, -17, {'cut': 3.4})]),
    'S06D-SH07': dict(music=('silent',), sfx=[]),
    'S06D-SH08': dict(music=('start', 'party', 0.3), sfx=[('laugh', 0.2, -12, {})]),
    # S07 cocoa, cake and the family photo
    'S07-SH01': dict(music=('start', 'warm', 2.0), sfx=[('fire', 0, -25, {'bed': 'S07-SH18'}), ('spoon', 1.2, -17, {})]),
    'S07-SH02': dict(music=C, sfx=[('sip', 1.0, -14, {})]),
    'S07-SH03': dict(music=C, sfx=[]),
    'S07-SH04': dict(music=C, sfx=[]),
    'S07-SH05': dict(music=C, sfx=[]),
    'S07-SH06': dict(music=C, sfx=[('sip', 've+0.2', -12, {})]),
    'S07-SH07': dict(music=('silent',), sfx=[('clock', 0.2, -17, {})]),
    'S07-SH08': dict(music=('start', 'warm', 1.5), sfx=[]),
    'S07-SH09': dict(music=C, sfx=[]),
    'S07-SH10': dict(music=C, sfx=[]),
    'S07-SH11': dict(music=('stop', 0.3), sfx=[('cardboard', 0.3, -12, {})]),
    'S07-SH12': dict(music=('start', 'cute', 0.6), sfx=[]),
    'S07-SH13': dict(music=C, sfx=[('meow', 0.8, -12, {}), ('snore', 3.0, -16, {})]),
    'S07-SH14': dict(music=C, sfx=[]),
    'S07-SH15': dict(music=('start', 'fun', 1.0), sfx=[('beep', 've+0.2', -12, {})]),
    'S07-SH16': dict(music=C, sfx=[('countdown', 1.0, -13, {})]),
    'S07-SH17': dict(music=('start', 'party', 0.4), sfx=[]),
    'S07-SH18': dict(music=C, sfx=[('shutter', 0.2, -8, {})]),
    # S08 the park lesson
    'S08-SH01': dict(music=('start', 'learn', 2.0), sfx=[('amb_park', 0, -20, {'bed': 'S08-SH19'}), ('snow_steps', 0.2, -11, {}),
                                                         ('musicbox', 1.0, -22, {})]),
    'S08-SH02': dict(music=C, sfx=[]),
    'S08-SH03': dict(music=C, sfx=[('whoosh', 1.0, -13, {})]),
    'S08-SH07': dict(music=C, sfx=[('chime', 0.3, -12, {})]),
    'S08-SH16': dict(music=('start', 'park', 2.0), sfx=[]),
    'S08-SH17': dict(music=C, sfx=[('pop', 0.6, -12, {})]),
    'S08-SH18': dict(music=C, sfx=[('sleigh', 0.5, -15, {})]),
    'S08-SH19': dict(music=('stop_end', 5.0), sfx=[('musicbox', 0.3, -14, {'fade_in': 1.5, 'fade_out': 3.0, 'cut': 6.5})]),
})
for n in (4, 5, 6):
    SOUND[_sh('S08', n)] = dict(music=C, sfx=[('pop', t, -14, {}) for t in _spread(_sh('S08', n), 3, -0.3)])
for n in (8, 9):
    SOUND[_sh('S08', n)] = dict(music=C, sfx=[('pop', t, -14, {}) for t in _spread(_sh('S08', n), 3, -0.3)])
for n in (10, 12, 14):    # quiz: clock ticks, the highlight steps A/B/C with a click
    SOUND[_sh('S08', n)] = dict(music=('start', 'suspense', 0.8),
                                sfx=[('tick5', 've+0.1', -15, {})] + [('click', f've+{0.3 + 1.2 * k:.1f}', -14, {}) for k in range(4)])
for n in (11, 13, 15):
    SOUND[_sh('S08', n)] = dict(music=('start', 'learn', 0.6), sfx=[('correct', 0.25, -10, {})])

# ---------------- generation ----------------
def _post(url, body, out):
    ctx = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE', '/root/.ccr/ca-bundle.crt'))
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers={'xi-api-key': 'proxy', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, context=ctx, timeout=600) as r:
        out.write_bytes(r.read())

def generate():
    for d in ('music', 'sfx'):
        (AUD / d).mkdir(parents=True, exist_ok=True)
    for k, (p, s) in MUSIC.items():
        f = AUD / 'music' / f'{k}.mp3'
        if not f.exists():
            print('music', k)
            _post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128',
                  {'prompt': p, 'music_length_ms': int(s * 1000), 'force_instrumental': True}, f)
    for k, (p, s) in SFX.items():
        f = AUD / 'sfx' / f'{k}.mp3'
        if not f.exists():
            print('sfx', k)
            body = {'text': p, 'prompt_influence': 0.5}
            if s:
                body['duration_seconds'] = s
            _post('https://api.elevenlabs.io/v1/sound-generation', body, f)

# ---------------- mixing ----------------
def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def norm(x, peak_db):
    p = np.abs(x).max()
    return x * (10 ** (peak_db / 20) / p) if p > 0 else x

def rms_db(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)

def to_level(x, db):
    """Scale a clip so its loud parts (RMS of the top 30% of 50 ms windows) sit at db dBFS."""
    w = SR // 20
    n = len(x) // w
    if n == 0:
        return x
    r = np.sqrt((x[:n * w] ** 2).reshape(n, w * 2).mean(1))
    top = np.sort(r)[-max(1, int(n * 0.3)):].mean()
    g = 10 ** (db / 20) / (top + 1e-9)
    return x * min(g, 10 ** (-2 / 20) / (np.abs(x).max() + 1e-9))      # never above -2 dBFS peak

def fade(x, fin=0.0, fout=0.0):
    x = x.copy()
    if fin > 0:
        n = min(len(x), int(fin * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fout > 0:
        n = min(len(x), int(fout * SR)); x[len(x) - n:] *= np.linspace(1, 0, n)[:, None]
    return x

def loop_to(x, n, xf=2.0):
    """Repeat x with a crossfade until it is n samples long."""
    if len(x) >= n:
        return x[:n]
    k = int(xf * SR)
    out = x.copy()
    while len(out) < n:
        a = out[-k:] * np.linspace(1, 0, k)[:, None] + x[:k] * np.linspace(0, 1, k)[:, None]
        out = np.concatenate([out[:-k], a, x[k:]])
    return out[:n]

def mix(scenes=None):
    A = json.load(open(ROOT / 'data/animatic.json'))
    total = A[-1]['start'] + A[-1]['dur']
    N = int(math.ceil(total * SR)) + SR
    voice, music, fx = (np.zeros((N, 2), np.float32) for _ in range(3))
    cache = {}
    get = lambda p: cache.setdefault(str(p), load(p))
    VOICE_DB = -16          # loud parts of the voice
    MUSIC_DB = VOICE_DB - 10
    # voice
    talk = np.zeros(N, np.float32)
    for s in A:
        if not s['vo']:
            continue
        v = to_level(get(ROOT / 'public' / s['vo']), VOICE_DB)
        i = int((s['start'] + s['vo_at']) * SR)
        voice[i:i + len(v)] += v[:N - i]
        talk[i:i + len(v)] = 1
    # duck envelope: 4 dB down while talking, 0.25 s attack / 0.6 s release
    k = int(0.6 * SR)
    env = np.convolve(talk, np.ones(k) / k, mode='same')
    env = np.clip(env * 3, 0, 1)
    duck = 10 ** (-4 * env / 20)

    def at(s, spec):
        if isinstance(spec, (int, float)):
            return s['start'] + spec
        if spec.startswith('ve'):
            return s['start'] + s['vo_at'] + (s['vo_sec'] or 0) + float(spec[3:]) * (1 if spec[2] == '+' else -1)
        if spec.startswith('v'):
            return s['start'] + s['vo_at'] + float(spec[2:]) * (1 if spec[1] == '+' else -1)
        if spec.startswith('end'):
            return s['start'] + s['dur'] + float(spec[4:]) * (1 if spec[3] == '+' else -1)
        raise ValueError(spec)

    # music: a list of (cue, t0, t1, fade_in, fade_out, gain_curve)
    gain = np.zeros(N, np.float32)       # per-sample music gain (linear), cue chosen by `cue_at`
    segs = []
    cur = None
    for s in A:
        d = SOUND.get(s['shot'])
        if not d or (scenes and s['scene'] not in scenes):
            if cur:
                segs.append(cur + [s['start'], 2.0]); cur = None
            continue
        m = d['music']
        t0, t1 = s['start'], s['start'] + s['dur']
        if m[0] == 'start' and cur and cur[0] == m[1]:
            pass                                    # same cue already playing: carry on
        elif m[0] == 'start':
            if cur:
                segs.append(cur + [t0, 1.5])
            cur = [m[1], t0, m[2]]
        elif m[0] in ('stop', 'silent') and cur:
            segs.append(cur + [t0, m[1] if m[0] == 'stop' else 0.4]); cur = None
        elif m[0] == 'stop_end' and cur:
            segs.append(cur + [t1, m[1]]); cur = None
        elif m[0] == 'cut_at' and cur:
            segs.append(cur + [at(s, m[1]), 0.05]); cur = None
        if m[0] == 'dip':                         # music drops out for a beat, then comes back
            a = int(at(s, m[1]) * SR); b = a + int(m[2] * SR); r = int(0.12 * SR)
            g = np.full(b - a + 2 * r, 0.06, np.float32)
            g[:r] = np.linspace(1, 0.06, r); g[-r:] = np.linspace(0.06, 1, r)
            gain[a - r:b + r] = g
        if m[0] == 'duck':
            a, b = int(t0 * SR), int(t1 * SR)
            r = int(0.5 * SR)
            g = np.ones(b - a + 2 * r, np.float32)
            g[r:-r] = 10 ** (m[1] / 20)
            g[:r] = np.linspace(1, 10 ** (m[1] / 20), r); g[-r:] = np.linspace(10 ** (m[1] / 20), 1, r)
            gain[a - r:b + r] = g
    if cur:
        segs.append(cur + [total, 2.0])
    mgain = np.where(gain > 0, gain, 1)
    for cue, t0, fin, t1, fout in segs:
        x = to_level(get(AUD / 'music' / f'{cue}.mp3'), MUSIC_DB)
        a, b = int(t0 * SR), int(t1 * SR)
        y = fade(loop_to(x, b - a), fin, fout)
        music[a:b] += y
    music *= (mgain * duck)[:, None]
    # effects
    for s in A:
        d = SOUND.get(s['shot'])
        if not d or (scenes and s['scene'] not in scenes):
            continue
        for sid, when, gdb, o in d['sfx']:
            x = get(AUD / 'sfx' / f'{sid}.mp3')
            if o.get('rate', 1) != 1:                    # pitch / speed change by resampling
                n2 = int(len(x) / o['rate'])
                xi = np.linspace(0, len(x) - 1, n2)
                x = np.stack([np.interp(xi, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1).astype(np.float32)
            if 'cut' in o:
                x = x[:int(o['cut'] * SR)]
            x = to_level(x, VOICE_DB + gdb)
            t = at(s, when)
            if 'bed' in o:     # ambience bed: loop until the end of the named shot
                e = next(z for z in A if z['shot'] == o['bed'])
                x = loop_to(x, int((e['start'] + e['dur'] - t) * SR), 3.0)
                x = fade(x, 2.0, 2.5)
            x = fade(x, o.get('fade_in', 0.02), o.get('fade_out', 0.15))
            i = int(t * SR)
            fx[i:i + len(x)] += x[:N - i]
    out = voice + music + fx
    pk = np.abs(out).max()
    if pk > 0.97:       # gentle safety limiter
        out = np.tanh(out / pk * 1.3) / np.tanh(1.3) * 0.97
    out = out[:int(total * SR)]
    wav = AUD / 'mix_animatic.wav'
    import wave
    with wave.open(str(wav), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-b:a', '192k', str(AUD / 'mix_animatic.mp3')], check=True)   # master to -16 LUFS
    wav.unlink()
    for name, x in (('voice', voice), ('music', music), ('fx', fx)):
        nz = x[np.abs(x).max(1) > 1e-4]
        print(f'{name:6s} rms {rms_db(nz):6.1f} dBFS  peak {20*np.log10(np.abs(x).max()+1e-9):6.1f}')
    print('ok', AUD / 'mix_animatic.mp3', f'{total:.1f}s')

if __name__ == '__main__':
    if '--mix' not in sys.argv:
        generate()
    mix()
