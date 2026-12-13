import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.signal import find_peaks
SRC = "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/references/images/fly-gold-front.webp"
im = np.asarray(Image.open(SRC).convert("RGB")).astype(float) / 255
g = im.mean(2)
# fretboard edges per row: the dark board between x 820 and 1110
L, R, ys = [], [], []
for y in range(10, 700, 5):
    row = ndi.uniform_filter1d(g[y, 800:1120], 5)
    dark = np.where(row < 0.22)[0]
    if len(dark) < 100: continue
    L.append(800 + dark.min()); R.append(800 + dark.max()); ys.append(y)
L, R, ys = map(np.array, (L, R, ys))
pl, pr = np.polyfit(ys, L, 1), np.polyfit(ys, R, 1)
print("board left edge x = %.4f*y + %.1f, right edge x = %.4f*y + %.1f" % (*pl, *pr))
cen = (pl + pr) / 2
ang = np.degrees(np.arctan(cen[0]))
print("centreline x = %.4f*y + %.1f  (tilt %.2f deg); board width at y=0: %.1f px, at y=700: %.1f px" % (cen[0], cen[1], ang, np.polyval(pr - pl, 0), np.polyval(pr - pl, 700)))
# frets: bright thin rows inside the board (sample a band left of centre, between strings)
prof = []
for y in range(0, 740):
    xc = np.polyval(cen, y); hw = np.polyval(pr - pl, y) / 2 - 12
    xs = np.arange(int(xc - hw), int(xc + hw))
    prof.append(np.median(g[y, xs]))
prof = np.array(prof)
pk, props = find_peaks(prof, prominence=0.04, distance=12)
print("fret rows (px):", pk.tolist())
np.savez("frets.npz", pk=pk, prof=prof, cen=cen, pl=pl, pr=pr)
