"""Test frame 01: puts the approved chars.py cat & dog into test-frame-01.html between <!--CHARS--> markers,
and injects the house defs/CSS between <!--DEFS--> markers. Run: python3 testframe.py"""
import re
from core import DEFS, contact
from chars import EG_DEFS, EXTRA_CSS, cat_sit, dog_sit
from css import ANIM_CSS

P = 'test-frame-01.html'
s = open(P).read()

chars = (
    # contact shadows, pushed slightly right-forward of each animal
    '<g opacity=".9">' + contact(410, 702, 78, 9) + contact(162, 714, 80, 9) + '</g>'
    # dog: behind, right, looking at the cat; warm rim on the side facing the sun
    + dog_sit('translate(405,431) scale(1.35)', 'eager', look=-3, filt='litWarm')
    # cat: front, left, signature half-lidded deadpan, glancing toward the dog
    + cat_sit('translate(150,516) scale(1.14)', 'half', look=3, filt='litWarmR')
)
s = re.sub(r'<!--CHARS-->.*?<!--/CHARS-->', lambda m: '<!--CHARS-->' + chars + '<!--/CHARS-->', s, flags=re.S)
s = re.sub(r'<!--DEFS-->.*?<!--/DEFS-->', lambda m: '<!--DEFS--><style>' + ANIM_CSS + EXTRA_CSS + '</style>' + DEFS + EG_DEFS + '<!--/DEFS-->', s, flags=re.S)
open(P, 'w').write(s)
print('ok', len(s))
