import numpy as np, json
from scipy import ndimage as ndi
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon
m = np.load("mask.npy"); d = np.load("frets.npz"); pl, pr, cen = d["pl"], d["pr"], d["cen"]
S_PX = 3.8525            # px per mm: frets 11-24 of a 25.5 in scale (humbuckers then measure 70.3 mm)
Y_SADDLE = 1325.5        # px, the fret series' limit (same for any fret numbering)
# mouth: where the gold body first touches each side of the fretboard
def first_gold(xf, side):
    for y in range(300, 900):
        x = int(round(np.polyval(xf, y))) + (-4 if side == "bass" else 4)
        if m[y, x - 2:x + 3].all():
            return x - (-4 if side == "bass" else 4), y
xb, yb = first_gold(pl, "bass"); xt, yt = first_gold(pr, "treble")
print("mouth px: bass", (xb, yb), "treble", (xt, yt))
# close the neck: fill between the board edges from the mouth line down past the neck pickup
body = m.copy()
for y in range(min(yb, yt), 905):
    x0, x1 = int(np.polyval(pl, y)) - 2, int(np.polyval(pr, y)) + 2
    yline = yb + (yt - yb) * (np.arange(x0, x1) - xb) / (xt - xb)       # straight mouth line
    cols = np.arange(x0, x1)[y >= yline]
    body[y, cols] = True
body = ndi.binary_fill_holes(ndi.binary_closing(body, iterations=2))
cs = plt.contour(body.astype(float), levels=[0.5]); paths = cs.allsegs[0]; plt.close()
px = max(paths, key=len)                      # (x, y) in px
# to the guitarshape frame: rotate the neck axis upright about the saddle centre, scale, shift
x0 = np.polyval(cen, Y_SADDLE); th = np.arctan(cen[0])
c, s = np.cos(th), np.sin(th)
def to_mm(p):
    p = np.asarray(p, float) - [x0, Y_SADDLE]
    xr = p[:, 0] * c - p[:, 1] * s; yr = p[:, 0] * s + p[:, 1] * c      # turns the centreline upright
    return np.c_[xr, yr] / S_PX
mm = to_mm(px)
mouth = to_mm([[xb, yb], [xt, yt]])
poly = Polygon(mm).buffer(0)
b = poly.bounds
print("mouth mm:", mouth.round(1).tolist())
print("size %.1f x %.1f mm, x %.1f..%.1f, y %.1f..%.1f, area %.0f cm2" % (b[2]-b[0], b[3]-b[1], b[0], b[2], b[1], b[3], poly.area/100))
json.dump({"name": "Parker Fly (gold, traced from the front photo)", "source": "references/images/fly-gold-front.webp",
           "method": "colour mask; scale 3.8525 px/mm from frets 11-24 on 25.5 in (humbuckers 70.3 mm); saddle line from the fret series; neck axis from the fretboard edges (tilt corrected 1.05 deg)",
           "mouth": mouth.round(2).tolist(),
           "outline": [[round(float(x), 2), round(float(y), 2)] for x, y in poly.simplify(0.15).exterior.coords]},
          open("fly_gold_outline.json", "w"))
np.save("px_contour.npy", px)
