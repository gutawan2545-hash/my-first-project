"""Ruoxi technical test: cut the 6 approved drawings out of the sheet, then make
pixel-aligned expression frames by swapping only face features onto frame 1's body.
Nothing is redrawn: every pixel comes from the supplied artwork."""
import numpy as np, cv2, os, json
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets"); os.makedirs(OUT, exist_ok=True)
DBG = os.environ.get("DBG", "/tmp")
PAD = 220
src = cv2.imread(os.path.join(HERE, "src", "ruoxi_sheet.png"))
src = cv2.copyMakeBorder(src, 0, 0, PAD, PAD, cv2.BORDER_REPLICATE)
CX = [193, 550, 893, 1235, 1588, 1953]
HALF = 200
cells = [src[:, c + PAD - HALF:c + PAD + HALF].copy() for c in CX]
H, W = cells[0].shape[:2]
NAMES = ["neutral", "eyes_closed", "look_side", "smile", "surprised", "talk_gesture"]


def lab(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)


def figure_alpha(img):
    """Background is the warm paper colour; keep the one connected figure (with its
    floor shadow) and drop the little 'pop' tick marks."""
    L = lab(img)
    bg = np.median(L[5:60, 5:60].reshape(-1, 3), 0)
    d = np.linalg.norm(L - bg, axis=2)
    fg = d > 14
    fg = ndi.binary_closing(fg, iterations=2)
    fg = ndi.binary_fill_holes(fg)
    lbl, n = ndi.label(fg)
    sizes = ndi.sum(fg, lbl, range(1, n + 1))
    keep = 1 + int(np.argmax(sizes))
    m = lbl == keep
    # floor shadow is a separate soft blob under the shoes: keep blobs touching y>650
    for i in range(1, n + 1):
        ys, xs = np.where(lbl == i)
        if sizes[i - 1] > 400 and ys.min() > 640:
            m |= lbl == i
    # soft 1px edge
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.7)
    return np.clip(a * 1.15, 0, 1)


def face_mask(img):
    """Skin of the face (with eyes/mouth holes filled) inside the head box."""
    L = lab(img)
    head = np.zeros(img.shape[:2], bool); head[95:262, 110:300] = True
    skin = (L[..., 2] > 144) & (L[..., 0] > 150) & head
    skin = ndi.binary_opening(skin, iterations=1)
    lbl, n = ndi.label(skin)
    sizes = ndi.sum(skin, lbl, range(1, n + 1))
    face = lbl == 1 + int(np.argmax(sizes))
    face = ndi.binary_fill_holes(ndi.binary_closing(face, iterations=4))
    # cut off the neck: the face is above the narrowest row of the skin column
    return face


def eye_mouth_boxes(face):
    ys, xs = np.where(face)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    return y0, y1, x0, x1


faces = [face_mask(c) for c in cells]
info = []
for i, f in enumerate(faces):
    ys, xs = np.where(f)
    info.append(dict(cy=float(ys.mean()), cx=float(xs.mean()), top=int(ys.min()), bot=int(ys.max()),
                     left=int(xs.min()), right=int(xs.max()), area=int(f.sum())))
print(json.dumps(info, indent=0))
dbg = []
for c, f in zip(cells, faces):
    v = c.copy(); v[f] = (v[f] * 0.5 + np.array([0, 255, 0]) * 0.5).astype(np.uint8)
    dbg.append(v[60:300])
cv2.imwrite(os.path.join(DBG, "facemasks.png"), cv2.resize(np.hstack(dbg), None, fx=1.2, fy=1.2))

# ---- align faces on the cheek/chin outline (rows below the eyes)
def cheek_center(img):
    L = lab(img)
    xs_all = []
    for y in range(186, 212):
        row = (L[y, 110:300, 2] > 144) & (L[y, 110:300, 0] > 150)
        xs = np.where(row)[0]
        if len(xs) > 40:
            xs_all.append((xs.min() + xs.max()) / 2 + 110)
    return float(np.median(xs_all))

centers = [cheek_center(c) for c in cells]
print("cheek centres", [round(c, 1) for c in centers])

# ---- feature regions, in frame-1 coordinates
def ellipse_mask(cx, cy, rx, ry, feather=2.2):
    m = np.zeros((H, W), np.float32)
    cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
    return cv2.GaussianBlur(m, (0, 0), feather)[..., None]

EYES = ellipse_mask(217, 136, 52, 36)
MOUTH = ellipse_mask(224, 190, 32, 17)


def aligned(i):
    dx = centers[0] - centers[i]
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    return cv2.warpAffine(cells[i], M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)


base = cells[0].astype(np.float32)
alpha = figure_alpha(cells[0])
A = {i: aligned(i) for i in range(6)}


def compose(eyes=None, mouth=None):
    img = base.copy()
    if eyes is not None:
        img = img * (1 - EYES) + A[eyes] * EYES
    if mouth is not None:
        img = img * (1 - MOUTH) + A[mouth] * MOUTH
    return img


FRAMES = {
    "neutral": compose(),
    "blink": compose(eyes=1),
    "look_side": compose(eyes=2),
    "smile": compose(eyes=3, mouth=3),
    "surprised": compose(eyes=4, mouth=4),
    "mouth_closed": compose(),
    "mouth_open": compose(mouth=3),
    "mouth_mid": compose(mouth=5),
    "mouth_o": compose(mouth=4),
}
# crop to the figure's box (+margin) so every frame shares one canvas
ys, xs = np.where(alpha > 0.02)
y0, y1, x0, x1 = max(ys.min() - 6, 0), min(ys.max() + 6, H), max(xs.min() - 6, 0), min(xs.max() + 6, W)
for name, img in FRAMES.items():
    rgba = np.dstack([np.clip(img, 0, 255), alpha * 255]).astype(np.uint8)[y0:y1, x0:x1]
    cv2.imwrite(os.path.join(OUT, f"ruoxi_{name}.png"), rgba)
print("canvas", x1 - x0, y1 - y0)
strip = [cv2.cvtColor(np.clip(FRAMES[n], 0, 255).astype(np.uint8)[80:240, 130:300], cv2.COLOR_BGR2BGRA)[..., :3] for n in FRAMES]
cv2.imwrite(os.path.join(DBG, "expr.png"), cv2.resize(np.hstack(strip), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
