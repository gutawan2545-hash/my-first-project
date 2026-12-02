# The Cold Palace as one 3D layout in metres, drawn through a pinhole camera.
# Same model for every Before / After / renovation stage, so structure, doors and camera always match.
# X right, Y up, Z away from the gate. Frame is 540x960 (9:16).
import math, random

W, H = 540, 960

# ------------------------------------------------------------------ shared look (Odd Hours style)
DEFS = '''<defs>
<filter id="stipple" filterUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="1" seed="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="discrete" tableValues="0 0 1"/><feFuncG type="discrete" tableValues="0 0 1"/><feFuncB type="discrete" tableValues="0 0 1"/></feComponentTransfer></filter>
<filter id="grain" filterUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
<filter id="moteBlur" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="1.1"/></filter>
<filter id="moteGlow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="dof" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="dof2" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="3.2"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="haze" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter>
<radialGradient id="gVig" gradientUnits="userSpaceOnUse" cx="270" cy="420" r="680"><stop offset=".6" stop-color="#05060a" stop-opacity="0"/><stop offset="1" stop-color="#05060a" stop-opacity=".45"/></radialGradient>
<radialGradient id="lantG"><stop offset="0" stop-color="#fff1e0" stop-opacity=".9"/><stop offset=".4" stop-color="#ffd9bc" stop-opacity=".35"/><stop offset="1" stop-color="#ffd0b0" stop-opacity="0"/></radialGradient>
<linearGradient id="skyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f8ee0"/><stop offset=".6" stop-color="#9fcff2"/><stop offset="1" stop-color="#e4f2fa"/></linearGradient>
<linearGradient id="skyGrey" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a92ae"/><stop offset="1" stop-color="#cfd2de"/></linearGradient>
<linearGradient id="skyDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a78"/><stop offset=".5" stop-color="#6a4fae"/><stop offset=".82" stop-color="#ec8fa8"/><stop offset="1" stop-color="#fcc8a8"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb0c0"/><stop offset="1" stop-color="#1f6a80"/></linearGradient>
<linearGradient id="waterDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4f7e"/><stop offset="1" stop-color="#232a4a"/></linearGradient>
<linearGradient id="beamG" gradientUnits="objectBoundingBox" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#fff4ea" stop-opacity=".28"/><stop offset="1" stop-color="#fff4ea" stop-opacity="0"/></linearGradient>
</defs>'''

TEX = ('<rect width="540" height="960" fill="url(#gVig)"/>'
       '<rect width="540" height="960" filter="url(#stipple)" opacity=".09" style="mix-blend-mode:overlay"/>'
       '<rect width="540" height="960" filter="url(#grain)" opacity=".05" style="mix-blend-mode:screen"/>')

def dust(seed, box, n, col='#fff6ec'):
    r = random.Random(seed); x0, y0, x1, y1 = box; near = far = ''
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1)
        if r.random() < 0.45:
            far += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.4,2.4):.1f}" opacity="{r.uniform(.25,.45):.2f}"/>'
        else:
            near += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(.6,1.5):.1f}" opacity="{r.uniform(.55,.95):.2f}"/>'
    return f'<g fill="{col}"><g filter="url(#moteBlur)">{far}</g><g filter="url(#moteGlow)">{near}</g></g>'

def mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x+(y-x)*t):02x}' for x, y in zip(a, b))

# ------------------------------------------------------------------ camera
class Cam:
    def __init__(self, x=0, y=1.6, z=2.0, f=444, hy=430, cx=270, yaw=0.0, pitch=0.0):
        self.x, self.y, self.z, self.f, self.hy, self.cx = x, y, z, f, hy, cx
        self.ca, self.sa = math.cos(yaw), math.sin(yaw)
        self.cp, self.sp = math.cos(pitch), math.sin(pitch)
    def view(self, X, Y, Z):
        dx, dz = X - self.x, Z - self.z
        vx, vy, vz = dx * self.ca - dz * self.sa, Y - self.y, dx * self.sa + dz * self.ca
        if self.sp:
            vy, vz = vy * self.cp + vz * self.sp, -vy * self.sp + vz * self.cp
        return vx, vy, vz
    def p(self, X, Y, Z):
        vx, vy, vz = self.view(X, Y, Z)
        vz = max(vz, 0.05)
        return self.cx + self.f * vx / vz, self.hy - self.f * vy / vz
    def depth(self, X, Y, Z):
        return self.view(X, Y, Z)[2]
    def scale(self, X, Z, meters=1.0):
        return self.f * meters / max(self.depth(X, 0, Z), 0.05)

NEAR = 0.25

def _clip(cam, pts):
    v = [cam.view(*q) for q in pts]
    out = []
    n = len(v)
    for i in range(n):
        a, b = v[i], v[(i + 1) % n]
        ain, bin_ = a[2] >= NEAR, b[2] >= NEAR
        if ain:
            out.append(a)
        if ain != bin_:
            t = (NEAR - a[2]) / (b[2] - a[2])
            out.append(tuple(a[k] + (b[k] - a[k]) * t for k in range(3)))
    return [(cam.cx + cam.f * x / z, cam.hy - cam.f * y / z) for x, y, z in out]

def poly(cam, pts, fill, extra=''):
    s = _clip(cam, pts)
    if len(s) < 3:
        return ''
    d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in s) + ' Z'
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def line(cam, a, b, stroke, w=1.0, extra=''):
    s = _clip(cam, [a, b, b])
    if len(s) < 2:
        return ''
    (x1, y1), (x2, y2) = s[0], s[1]
    return f'<path d="M {x1:.1f},{y1:.1f} L {x2:.1f},{y2:.1f}" stroke="{stroke}" stroke-width="{w}" fill="none" {extra}/>'

def lerp3(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def quad_pt(c, u, v):
    """bilinear point in quad c=(p00,p10,p11,p01)."""
    a = lerp3(c[0], c[1], u); b = lerp3(c[3], c[2], u)
    return lerp3(a, b, v)

def grid(cam, c, nu, nv, stroke, w=0.8, extra=''):
    o = ''
    for i in range(1, nu):
        o += line(cam, quad_pt(c, i / nu, 0), quad_pt(c, i / nu, 1), stroke, w, extra)
    for j in range(1, nv):
        o += line(cam, quad_pt(c, 0, j / nv), quad_pt(c, 1, j / nv), stroke, w, extra)
    return o

def sub(c, u0, v0, u1, v1):
    return (quad_pt(c, u0, v0), quad_pt(c, u1, v0), quad_pt(c, u1, v1), quad_pt(c, u0, v1))

def ellipse3(cam, cx, y, cz, rx, rz, fill, n=28, extra='', wobble=0.0, seed=1):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + (r.uniform(-wobble, wobble) if wobble else 0)
        pts.append((cx + rx * k * math.cos(a), y, cz + rz * k * math.sin(a)))
    return poly(cam, pts, fill, extra)

def place(cam, svg, X, Z, height_m, units_h, feet_units, Y=0.0, flip=False):
    """put a front-view character group so its feet stand on (X, Y, Z) and it is height_m tall."""
    sx, sy = cam.p(X, Y, Z)
    s = cam.scale(X, Z, height_m) / units_h
    fl = ' scale(-1,1)' if flip else ''
    sh = f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{70*s:.1f}" ry="{10*s:.1f}" fill="#1a1018" opacity=".45" filter="url(#soft)"/>'
    return f'<g class="placed">' + sh + f'<g transform="translate({sx:.1f},{sy - feet_units*s:.1f}) scale({s:.4f}){fl}"><g class="breath" data-feet="{feet_units}">{svg}</g></g></g>'
