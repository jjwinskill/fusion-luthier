import numpy as np, json
from PIL import Image
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.colors as mc
from scipy import ndimage as ndi
SRC = "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/references/images/fly-gold-front.webp"
im = np.asarray(Image.open(SRC).convert("RGB")).astype(float) / 255
hsv = mc.rgb_to_hsv(np.clip(ndi.uniform_filter(im, size=(5, 5, 1)), 0, 1))
h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
gold = (h >= 31) & (h <= 62) & (s >= 0.10) & (v >= 0.30)
shine = (s < 0.16) & (v > 0.80)                      # specular highlights on the gold
dark = v < 0.25                                       # pickups, bridge, knobs, fretboard
m = gold | shine
m = ndi.binary_opening(m, iterations=2)
lab, n = ndi.label(m)
sizes = ndi.sum(m, lab, range(1, n + 1))
m = lab == (1 + int(np.argmax(sizes)))
m = ndi.binary_closing(m, iterations=6)
m = ndi.binary_fill_holes(m)
# Under the bass horn (the outer armpit) the edge rolls over into a shaded bronze band
# (hue 25-35, saturated) that the gold test misses, which cut a notch into the outline.
# Add that band back there only: elsewhere the same colours include shadow on the wood.
band = (h >= 25) & (h <= 35) & (s >= 0.55) & (v >= 0.30)
add = ndi.binary_opening(band & ndi.binary_dilation(m, iterations=25) & ~m, iterations=1)
lab, n = ndi.label(add | m)
grown = ndi.binary_fill_holes(ndi.binary_closing(lab == lab[m][0], iterations=3))
X0, X1, Y0, Y1 = 400, 660, 480, 760          # px box around the bass armpit
m[Y0:Y1, X0:X1] = grown[Y0:Y1, X0:X1]
np.save("mask.npy", m)
fig, ax = plt.subplots(figsize=(12, 12))
ax.imshow(im); ax.contour(m, levels=[0.5], colors="cyan", linewidths=1.0)
ax.set_axis_off(); plt.tight_layout(); plt.savefig("mask_check.png", dpi=80)
print("mask px", int(m.sum()))
