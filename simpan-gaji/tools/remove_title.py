# Usage: python3 -I remove_title.py <recording.mp4> <frames_out_dir>  (then rebuild the clean source, see REVIEW.md)
"""Remove the recording's burned-in intro title (t < 4 s, y 185-392 in the 720x1280 source): a static text mask
(letters + shadow, found against a clean plate), filled from a clean plate (median of frames 7.8-8.6 s, head in the
same place) relit per frame with a smooth local colour ratio, feathered in."""
import cv2, numpy as np, sys
src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
fr = [cap.read()[1] for _ in range(420)]
Y0, Y1 = 170, 430
plate = np.median(np.stack([f[Y0:Y1] for f in fr[234:259]]), axis=0).astype(np.float32)
pg = cv2.cvtColor(plate.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
gs = np.stack([cv2.cvtColor(f[Y0:Y1], cv2.COLOR_BGR2GRAY).astype(np.float32) for f in fr[30:112]])
bright = (gs.min(0) - pg) > 20
dark = (gs.max(0) - pg) < -22
m0 = ((bright | dark).astype(np.uint8) * 255)
m0[:185 - Y0] = 0
m0[400 - Y0:] = 0
def dil(m, r):
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
m_lo, m_hi = dil(m0, 8), dil(m0, 22)
m_lo[402 - Y0:] = 0  # the head sits just below the title
m_hi[402 - Y0:] = 0
m_full = np.zeros_like(m0); m_full[180 - Y0:402 - Y0] = 255  # entrance animation: the whole title band
cv2.imwrite(f"{out}/../mask_static.png", m_lo)
def G(x):
    return cv2.GaussianBlur(x, (0, 0), 28)
POOL = range(122, 420, 2)
def best_plate(f):  # the clean frame whose head (rows just below the title) matches this frame best
    ref = f[400:470].astype(np.float32)
    k = min(POOL, key=lambda j: np.abs(fr[j][400:470].astype(np.float32) - ref).mean())
    return fr[k][Y0:Y1].astype(np.float32)
base_plate = plate
for i in range(120):
    f = fr[i].copy()
    plate = base_plate
    pg = cv2.cvtColor(plate.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    m = m_full if i < 24 else (m_hi if i > 108 else m_lo)
    band = f[Y0:Y1].astype(np.float32)
    head_fix = None
    if i < 26:  # entrance animation: the title also slides over the top of the head, which sits lower here
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
        col = np.median(g[:, 280:440], axis=1)
        ht = next(y for y in range(370, 520) if (col[y:y + 18] < 105).all())  # head top: solid dark fabric (not a thin text shadow)
        m = m.copy(); m[max(0, ht - 3 - Y0):] = 0
        hg = np.median(g[ht + 20:ht + 60, 280:440])
        hx = np.zeros(f.shape[:2], np.uint8)
        hx[ht - 3:ht + 45, 200:520] = ((g[ht - 3:ht + 45, 200:520] - hg) > 38).astype(np.uint8) * 255
        head_fix = dil(hx, 4)
    valid = (dil(m, 18) == 0).astype(np.float32)[..., None]
    ratio = (G(band * valid) + 1) / (G(plate * valid) + 1)
    fill = np.clip(plate * ratio, 0, 255)
    a = (cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255)[..., None]
    f[Y0:Y1] = (band * (1 - a) + fill * a).astype(np.uint8)
    if head_fix is not None and head_fix.any():
        f = cv2.inpaint(f, head_fix, 6, cv2.INPAINT_TELEA)
    cv2.imwrite(f"{out}/{i:04d}.png", f)
# the title's entrance animation (frames 0-25) slides across the head and cannot be cleaned: hold the first clean frame
import shutil
for i in range(26):
    shutil.copy(f"{out}/0026.png", f"{out}/{i:04d}.png")
