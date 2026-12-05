# Premium motion-graphics components (charcoal / white / cool grey, red = bad, green = good).
# Elements carry class="a" + style="--d:<delay>s" so the preview page can play them in order;
# the still frame shows the end state.
from scene import esc

CH, CH2, WH, CG, RED, GRN = '#1c1e24', '#272a32', '#f4f3f0', '#9aa0ad', '#e0404c', '#3fae7a'
TH = 'IBM Plex Sans Thai, sans-serif'; EN = 'Inter, sans-serif'

def a(d, svg, kind='up'):
    return f'<g class="a {kind}" style="--d:{d}s">{svg}</g>'

def T(x, y, s, size=12, col=WH, w=500, anchor='start', fam=TH, extra=''):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

def card(x, y, w, h, title=None, op=.92):
    out = (f'<rect x="{x+4}" y="{y+8}" width="{w}" height="{h}" rx="14" fill="#000" opacity=".35" filter="url(#soft)"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CH}" fill-opacity="{op}" stroke="#3a3e48" stroke-width="1"/>')
    if title:
        out += T(x + 22, y + 34, title, 15, WH, 700) + f'<rect x="{x+22}" y="{y+44}" width="34" height="3" fill="{CG}"/>'
    return out

def counter(x, y, final, size=30, col=WH, anchor='end', prefix='', suffix=' ฿', start=0, d=0):
    """number that counts up in the preview (data-to), shows final value in the still"""
    s = f'{prefix}{final:,}{suffix}'.replace('-', '−')
    return (f'<text class="cnt" data-from="{start}" data-to="{final}" data-pre="{prefix}" data-suf="{suffix}" style="--d:{d}s" x="{x}" y="{y}" '
            f'font-family="{EN}" font-size="{size}" font-weight="700" fill="{col}" text-anchor="{anchor}">{esc(s)}</text>')

ICONS = {
    'alarm': '<circle cx="0" cy="2" r="9" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M 0,-3 L 0,2 L 4,4 M -9,-8 L -5,-11 M 9,-8 L 5,-11" stroke="currentColor" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
    'cart': '<path d="M -11,-8 L -7,-8 L -3,6 L 8,6 L 11,-4 L -5,-4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/><circle cx="-2" cy="10" r="2" fill="currentColor"/><circle cx="7" cy="10" r="2" fill="currentColor"/>',
    'key': '<circle cx="-5" cy="0" r="5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M 0,0 L 11,0 M 7,0 L 7,4 M 10,0 L 10,3" stroke="currentColor" stroke-width="2.2" fill="none"/>',
    'helmet': '<path d="M -11,5 C -11,-8 11,-8 11,5 Z M -13,5 L 13,5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M 0,-7 L 0,-2" stroke="currentColor" stroke-width="2.2"/>',
    'box': '<path d="M -10,-6 L 0,-11 L 10,-6 L 10,7 L 0,12 L -10,7 Z M -10,-6 L 0,-1 L 10,-6 M 0,-1 L 0,12" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    'truck': '<path d="M -12,-6 L 3,-6 L 3,6 L -12,6 Z M 3,-2 L 9,-2 L 12,2 L 12,6 L 3,6" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="-7" cy="8" r="2.4" fill="currentColor"/><circle cx="8" cy="8" r="2.4" fill="currentColor"/>',
    'wrench': '<path d="M -9,9 L 4,-4 M 4,-4 C 2,-9 6,-13 11,-11 L 7,-7 L 9,-5 L 13,-9 C 15,-4 11,0 6,-2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    'people': '<circle cx="-5" cy="-5" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6" cy="-4" r="3.4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M -12,9 C -12,1 2,1 2,9 M 2,6 C 4,1 12,1 12,8" fill="none" stroke="currentColor" stroke-width="2"/>',
}

def icon(name, x, y, col=WH, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" color="{col}" style="color:{col}">{ICONS[name]}</g>'

PREVIEW_CSS = '''
.a{animation:aIn .7s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d)}
.a.up{--ty:14px}.a.left{--tx:-24px}.a.pop{--sc:.6}
@keyframes aIn{from{opacity:0;transform:translate(var(--tx,0),var(--ty,0)) scale(var(--sc,1))}to{opacity:1;transform:none}}
.a{transform-box:fill-box;transform-origin:center}
.draw{stroke-dasharray:var(--len);stroke-dashoffset:var(--len);animation:draw 1.2s ease-out forwards;animation-delay:var(--d)}
@keyframes draw{to{stroke-dashoffset:0}}
.grow{transform-box:fill-box;transform-origin:left center;animation:grow .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d)}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){.a,.draw,.grow{animation:none}}
'''

PREVIEW_JS = '''
function playCounters(root){root.querySelectorAll('.cnt').forEach(el=>{const from=+el.dataset.from,to=+el.dataset.to,pre=el.dataset.pre||'',suf=el.dataset.suf||'';
const d=parseFloat(getComputedStyle(el).getPropertyValue('--d'))||0;const t0=performance.now()+d*1000,dur=1100;
const f=n=>pre+Math.round(n).toLocaleString('en-US').replace('-','\\u2212')+suf;
el.textContent=f(from);(function tick(now){const p=Math.min(1,Math.max(0,(now-t0)/dur)),e=1-Math.pow(1-p,3);el.textContent=f(from+(to-from)*e);if(p<1)requestAnimationFrame(tick)})(performance.now())})}
function replay(fig){const svg=fig.querySelector('svg');const c=svg.cloneNode(true);svg.replaceWith(c);playCounters(c)}
'''
