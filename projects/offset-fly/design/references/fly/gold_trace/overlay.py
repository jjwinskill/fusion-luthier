"""Draw outlines (mm, guitarshape frame) back onto the gold photo: python overlay.py design.json [out.png]"""
import json, sys
import numpy as np
from PIL import Image
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/template")
from guitarshape import core
SRC = "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/references/images/fly-gold-front.webp"
S_PX, Y_SADDLE = 3.8525, 1325.5
cen = np.load("frets.npz")["cen"]
x0 = np.polyval(cen, Y_SADDLE); th = np.arctan(cen[0]); c, s = np.cos(th), np.sin(th)
def to_px(mm):
    q = np.asarray(mm, float) * S_PX
    return np.c_[q[:, 0] * c + q[:, 1] * s, -q[:, 0] * s + q[:, 1] * c] + [x0, Y_SADDLE]
im = np.asarray(Image.open(SRC).convert("RGB"))
design = core.load(sys.argv[1])
fitpx = to_px(core.outline(design, per_mm=2))
ks = core.knots(design)
kp = to_px([[k.x, k.y] for k in ks])
trace = np.load("px_contour.npy")
out = sys.argv[2] if len(sys.argv) > 2 else "overlay.png"
fig, ax = plt.subplots(figsize=(14, 14))
ax.imshow(im)
ax.plot(*trace.T, color="cyan", lw=1.0, label="photo edge (mask)")
ax.plot(*np.vstack([fitpx, fitpx[:1]]).T, color="#ff2bd6", lw=1.3, label="fitted design")
ax.scatter(*kp.T, s=22, c=["#ff2bd6" if k.name in core.RING else "#2b7bff" for k in ks], zorder=5)
ax.legend(loc="lower left"); ax.set_axis_off(); plt.tight_layout()
plt.savefig(out, dpi=72)
# crops of the tricky bits
for name, (xa, xb, ya, yb) in {"bass_horn": (380, 900, 60, 720), "treble_horn": (1080, 1620, 420, 960), "lower_bass": (300, 760, 900, 1700)}.items():
    fig, ax = plt.subplots(figsize=(7, 7 * (yb - ya) / (xb - xa)))
    ax.imshow(im[ya:yb, xa:xb], extent=[xa, xb, yb, ya])
    ax.plot(*trace.T, color="cyan", lw=1.2); ax.plot(*np.vstack([fitpx, fitpx[:1]]).T, color="#ff2bd6", lw=1.4)
    ax.set_xlim(xa, xb); ax.set_ylim(yb, ya); ax.set_axis_off(); plt.tight_layout()
    plt.savefig(out.replace(".png", f"_{name}.png"), dpi=72); plt.close()
# true size difference along the photo edge
from scipy.spatial import cKDTree
d, _ = cKDTree(fitpx).query(trace)
print("photo edge to fitted outline: mean %.1f px (%.2f mm), p95 %.1f px (%.2f mm), max %.1f px (%.2f mm)" % (d.mean(), d.mean()/S_PX, np.percentile(d,95), np.percentile(d,95)/S_PX, d.max(), d.max()/S_PX))
