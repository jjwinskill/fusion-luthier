"""diag_sheet.py: the 15 Dec diagnosis sheets for Josh's five red circles on the option A round-over trial
(M06 + unsaved S9/S10). Local only: reads what `diag_probe.py` and `diag_shots.py` wrote (read-only Fusion probes)
from DATA, and draws true-scale sheets into <project>/fusion/shots/2026-12-15_diag_*.png.
  $PY diag_sheet.py <data dir>
DATA holds ro.json (MODE roundover), crease.json (MODE crease), scoop_face.json (MODE face), xsec.json (MODE xsec)
and raw/*.png (diag_shots.py). Python: ~/Documents/ci-sandbox/shape-tooling/.venv (numpy, scipy, matplotlib, PIL)."""
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from PIL import Image
from scipy.interpolate import RegularGridInterpolator

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
PROJ = os.path.join(ROOT, "projects", "offset-fly")
SHOTS = os.path.join(PROJ, "fusion", "shots")
DATA = sys.argv[1]
LABEL = "offset-fly M06 + trial round-overs, option A (not saved) · 15 Dec 2026"
SECS = np.arange(215, -50, -12.0)          # the S8 section planes, Fusion y (mm)
IN = 25.4
SIZE = {'1/2"': IN / 2, '3/8"': IN * 3 / 8, '5/16"': IN * 5 / 16, '1/4"': IN / 4, '3/16"': IN * 3 / 16, '1/8"': IN / 8}
KB = [(0, '1/8"'), (3, '1/8"'), (50, '1/2"'), (115, '1/2"'), (160, '3/16"'), (181, '3/16"'), (230, '5/16"'), (305, '5/16"'),
      (345, '3/8"'), (555, '3/8"'), (605, '1/2"'), (1160, '1/2"'), (1205, '3/16"'), (1228, '3/16"'), (1278, '1/2"'),
      (1316, '1/2"'), (1366, '1/8"'), (99999, '1/8"')]                       # s09_back_roundover.py KNOTS
KT = [(0, '1/2"'), (115, '1/2"'), (160, '3/16"'), (181, '3/16"'), (230, '5/16"'), (270, '5/16"'), (302, '1/4"'), (345, '1/4"'),
      (395, '3/8"'), (595, '3/8"'), (645, '1/2"'), (1160, '1/2"'), (1205, '3/16"'), (1228, '3/16"'), (1278, '1/2"'),
      (99999, '1/2"')]                                                       # s10_top_roundover.py KNOTS


def r_at(s, K):
    for (a, ra), (b, rb) in zip(K, K[1:]):
        if a <= s <= b:
            ra, rb = SIZE[ra], SIZE[rb]
            return ra if ra == rb else ra + (rb - ra) * (1 - math.cos(math.pi * (s - a) / (b - a))) / 2


def head(fig, sub):
    import textwrap
    fig.text(0.01, 0.988, LABEL, fontsize=13, weight="bold", va="top")
    fig.text(0.01, 0.962, "\n".join(textwrap.wrap(sub, 190)), fontsize=9.5, va="top", color="#333")


def shot(ax, path, circles, title, crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    ax.imshow(im); ax.set_axis_off(); ax.set_title(title, fontsize=9, loc="left")
    for (cx, cy, r, n) in circles:
        if crop: cx, cy = cx - crop[0], cy - crop[1]
        ax.add_patch(Circle((cx, cy), r, fill=False, ec="red", lw=2.2))
        ax.text(cx + r * 0.75, cy - r * 0.75, str(n), color="red", fontsize=14, weight="bold")


def scalebar(ax, x, y, mm=10):
    ax.plot([x, x + mm], [y, y], "k", lw=2); ax.text(x + mm / 2, y + 1, f"{mm} mm", ha="center", fontsize=7)


ro = json.load(open(os.path.join(DATA, "ro.json")))
st = np.array([[np.nan if v is None else v for v in r] for r in ro["stations"]], float)
S, SX, SY, SK, WT, WB = st[:, 0], st[:, 1], st[:, 2], st[:, 3], st[:, 4], st[:, 5]
WT[WT > 50] = np.nan; WB[WB > 50] = np.nan                  # rays that crossed the narrow tip to the far side
e6 = json.load(open(os.path.join(PROJ, "fusion", "state", "versions", "M06", "offset-fly_M06_2026-12-14_edge_profiles.json")))
es = np.array([r[:5] for r in e6["stations"]], float)
NX, NY = np.interp(S, es[:, 0], es[:, 3]), np.interp(S, es[:, 0], es[:, 4])
nn = np.hypot(NX, NY); NX, NY = NX / nn, NY / nn
ring = np.array(e6["ring"])

# ---------- sheet 1: the treble horn, spots 1 and 2 ----------
fig = plt.figure(figsize=(16, 11))
head(fig, "Spots 1 and 2: the treble horn. Measured in Fusion (read-only rays), 1 mm apart round the edge. "
          "s = mm round the outline from the neck pocket's bass corner (tip at s 1217, armpit at s 1365).")
ax = fig.add_axes([0.005, 0.50, 0.37, 0.42])
shot(ax, os.path.join(DATA, "raw", "s1_treble_tip_top.png"), [(665, 525, 95, 1)],
     "1  Top, from the treble side: the round-over narrows suddenly ~32 mm before the tip")
ax = fig.add_axes([0.38, 0.50, 0.20, 0.42])
shot(ax, os.path.join(SHOTS, "2026-12-14_roundover_A_bottom.png"), [(560, 400, 130, 2)],
     "2  Back, from below (14 Dec picture, same trial)", crop=(380, 200, 900, 760))
ax = fig.add_axes([0.60, 0.47, 0.39, 0.46])
m = (S >= 1100) & (S <= 1420)
ax.plot(ring[:, 0], ring[:, 1], color="0.2", lw=1.2, label="outline")
for W, c, lab in ((WT, "tab:red", "top round-over ends (built)"), (WB, "tab:blue", "back round-over ends (built)")):
    ax.plot(SX[m] + NX[m] * W[m], SY[m] + NY[m] * W[m], color=c, lw=1.3, label=lab)
pt = np.array([r_at(s, KT) for s in S[m]])
ax.plot(SX[m] + NX[m] * pt, SY[m] + NY[m] * pt, color="tab:red", lw=0.8, ls="--", label="top, as planned (option A)")
k1 = np.argmin(np.abs(S - 1185)); ax.add_patch(Circle((SX[k1], SY[k1]), 9, fill=False, ec="red", lw=2)); ax.text(SX[k1] + 7, SY[k1] - 12, "1", color="red", fontsize=13, weight="bold")
for s_, t_ in ((1160, "s 1160"), (1205, "1205"), (1217, "tip"), (1278, "1278"), (1316, "1316"), (1365, "armpit 1365")):
    k = np.argmin(np.abs(S - s_)); ax.plot(SX[k], SY[k], "k.", ms=4); ax.text(SX[k] - NX[k] * 3, SY[k] - NY[k] * 3, t_, fontsize=7, ha="center")
for s_ in (1185, 1300):
    k = np.argmin(np.abs(S - s_)); ax.text(SX[k] + NX[k] * 16, SY[k] + NY[k] * 16, "2", color="tab:blue", fontsize=13, weight="bold", ha="center")
ax.set_xlim(20, 165); ax.set_ylim(170, 250); ax.set_aspect("equal"); ax.legend(fontsize=7, loc="lower left")
scalebar(ax, 30, 243); ax.set_title("Plan, true scale (Fusion x, y in mm; neck up)", fontsize=9, loc="left")
ax = fig.add_axes([0.05, 0.10, 0.90, 0.32])
pb = np.array([r_at(s, KB) for s in S[m]])
ax.plot(S[m], pt, "--", color="tab:red", lw=1, label="top, planned radius")
ax.plot(S[m], WT[m], color="tab:red", lw=1.8, label="top, built (plan width of the round-over)")
ax.plot(S[m], pb, "--", color="tab:blue", lw=1, label="back, planned radius")
ax.plot(S[m], WB[m], color="tab:blue", lw=1.8, label="back, built")
ax.axvline(1216.8, color="0.5", lw=0.8); ax.text(1218, 13.3, "tip", fontsize=8)
ax.axvline(1365, color="0.5", lw=0.8); ax.text(1367, 0.5, "armpit (cutaway)", fontsize=8)
ax.annotate("1: top dips to 4.8 mm at s 1185-86\n(planned 8.0): 3.2 mm under, over ~10 mm", xy=(1185.5, 4.85), xytext=(1110, 2.0),
            fontsize=8.5, color="tab:red", arrowprops=dict(arrowstyle="->", color="tab:red"))
ax.annotate("2: back, outer side: 1/2\" to 3/16\" in 45 mm (s 1160-1205),\nending 12 mm before the tip", xy=(1180, 9.4), xytext=(1235, 1.2),
            fontsize=8.5, color="tab:blue", arrowprops=dict(arrowstyle="->", color="tab:blue"))
ax.annotate("2: back, inner side: grows back to 1/2\" (s 1228-1278),\nthen shrinks to 1/8\" at the armpit (s 1316-1366)", xy=(1300, 12.7), xytext=(1290, 7.5),
            fontsize=8.5, color="tab:blue", arrowprops=dict(arrowstyle="->", color="tab:blue"))
ax.set_xlim(1100, 1420); ax.set_ylim(0, 14); ax.set_xlabel("s, mm round the outline"); ax.set_ylabel("round-over size, mm")
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=4)
fig.savefig(os.path.join(SHOTS, "2026-12-15_diag_1-2_treble-horn.png"), dpi=110); plt.close(fig)

# ---------- sheet 2: the bass horn's elbow, back, spot 3 ----------
fig = plt.figure(figsize=(16, 10))
head(fig, "Spot 3: the back at the bass horn's elbow (outer corner, plan radius 10.4 mm, at s 266.6). "
          "Seen from below, so the bass horn is on the right. The dotted line is one of the crease's section sketches, edge-on.")
ax = fig.add_axes([0.01, 0.42, 0.48, 0.50])
shot(ax, os.path.join(DATA, "raw", "s3_bass_elbow_back.png"), [(690, 690, 140, 3)], "3  From below, true-scale (orthographic) view")
ax = fig.add_axes([0.53, 0.45, 0.45, 0.46])
for sec, c in zip(ro["profiles"], ("0.5", "tab:green", "tab:red", "tab:orange", "0.2", "0.7")):
    if sec["s"] not in (250, 280, 305): continue
    pr = np.array([[np.nan if v is None else v for v in r] for r in sec["profile"]], float)
    ax.plot(pr[:, 0], pr[:, 3], color=c, lw=1.6, label=f"s {sec['s']:.0f}" + (" (the narrow spot)" if sec["s"] == 280 else ""))
ax.set_xlim(-1, 16); ax.set_ylim(-0.5, 10); ax.set_aspect("equal"); ax.grid(alpha=0.3)
ax.set_xlabel("mm in from the edge"); ax.set_ylabel("height above the back, mm"); ax.legend(fontsize=8)
ax.set_title("Back edge sections, true scale: the round-over is 5/16\" (7.9 mm) either side, about 7 at s 280", fontsize=9, loc="left")
ax = fig.add_axes([0.06, 0.07, 0.90, 0.28])
m = (S >= 190) & (S <= 380)
ax.plot(S[m], [r_at(s, KB) for s in S[m]], "--", color="tab:blue", lw=1, label="back, planned (5/16\" held s 230-305)")
ax.plot(S[m], WB[m], color="tab:blue", lw=1.8, label="back, built")
ax2 = ax.twinx(); rr = np.where(SK[m] > 1e-4, 1 / np.maximum(SK[m], 1e-4), np.nan)
ax2.plot(S[m], rr, color="0.6", lw=1); ax2.set_ylim(0, 120); ax2.set_ylabel("outline's plan radius, mm (grey; convex only)", color="0.4")
ax.annotate("3: narrows to 5.7 mm at s 285 (planned 7.94):\n2.2 mm under, s 279-294, just past the corner", xy=(285, 5.71), xytext=(300, 3.2),
            fontsize=8.5, color="tab:blue", arrowprops=dict(arrowstyle="->", color="tab:blue"))
ax.axvline(266.6, color="0.5", lw=0.8); ax.text(268, 1, "outer corner", fontsize=8)
ax.set_xlim(190, 380); ax.set_ylim(0, 10.5); ax.set_xlabel("s, mm round the outline"); ax.set_ylabel("round-over size, mm")
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower right")
fig.savefig(os.path.join(SHOTS, "2026-12-15_diag_3_bass-elbow-back.png"), dpi=110); plt.close(fig)

# ---------- sheet 3: the crease, spots 4 and 5 ----------
cr = json.load(open(os.path.join(DATA, "crease.json")))
E = np.array([[np.nan if v is None else v for v in p] for p in cr["crease_edge"]["points"]], float)
if E[0, 1] < E[-1, 1]: E = E[::-1]
L = np.r_[0, np.cumsum(np.hypot(np.diff(E[:, 0]), np.diff(E[:, 1])))]
d = json.load(open(os.path.join(DATA, "scoop_face.json"))); nu, nv = d["nuv"]
R = np.array(d["rows"]).reshape(nu, nv, 8); X, Y, KY, ON = R[:, :, 0], R[:, :, 1], R[:, :, 4], R[:, :, 7] > 0
fig = plt.figure(figsize=(17, 12.5))
head(fig, "Spots 4 and 5: the crease and scoop (S8). Everything measured here is inboard of the round-overs, so it is M06 itself: "
          "the trial changed nothing there. Cyan lines = the 23 section planes the cutting tool was lofted through (12 mm apart).")
ax = fig.add_axes([0.005, 0.49, 0.33, 0.42])
shot(ax, os.path.join(SHOTS, "2026-12-14_roundover_A_top.png"), [(637, 449, 80, 4), (589, 803, 104, 5)],
     "Fusion, from above (picture of the same trial, 14 Dec)", crop=(380, 120, 1000, 1000))
ax = fig.add_axes([0.34, 0.49, 0.30, 0.42])
pc = ax.pcolormesh(X, Y, np.where(ON, KY, np.nan), cmap="RdBu_r", vmin=-0.01, vmax=0.01, shading="nearest")
for s_ in SECS: ax.axhline(s_, color="c", lw=0.7, alpha=0.8)
ax.plot(E[:, 0], E[:, 1], "k", lw=0.6)
ax.add_patch(Circle((-92, 178), 14, fill=False, ec="red", lw=2)); ax.text(-80, 188, "4", color="red", fontsize=13, weight="bold")
ax.add_patch(Circle((-118, 5), 30, fill=False, ec="red", lw=2)); ax.text(-95, 30, "5", color="red", fontsize=13, weight="bold")
ax.set_xlim(-155, -55); ax.set_ylim(-40, 200); ax.set_aspect("equal"); scalebar(ax, -150, -33, 20)
cb = fig.colorbar(pc, ax=ax, shrink=0.6); cb.set_label("curvature along y, 1/mm (red = rounding over)", fontsize=8)
ax.set_title("The scoop's own curvature, along y (from Fusion's surface): it changes in bands\nthat start and stop at the section planes", fontsize=9, loc="left")
ax = fig.add_axes([0.70, 0.49, 0.29, 0.42])
xs_ = json.load(open(os.path.join(DATA, "xsec.json")))["xsecs"]
g = json.load(open(os.path.join(PROJ, "design", "dome", "crease_L10_grid.json")))
I = RegularGridInterpolator((np.array(g["ys"]), np.array(g["xs"])), np.array([[np.nan if v is None else v for v in r] for r in g["z"]], float),
                            bounds_error=False, fill_value=np.nan)
for k, (off, c) in zip((1, 19), ((0, "tab:purple"), (9, "tab:green"))):
    s_ = xs_[k]; pr = np.array([[np.nan if v is None else v for v in r] for r in s_["profile"]], float)
    u = pr[:, 0]; zf = pr[:, 1]; zd = I(np.c_[s_["y"] + s_["dy"] * u, s_["x"] + s_["dx"] * u])
    ax.plot(u, zf - off, color=c, lw=1.6, label=f"Fusion (M06), y {s_['y']:.0f}" + ("  [spot 4]" if k == 1 else "  [spot 5]"))
    ax.plot(u, zd - off, color=c, lw=1, ls="--", label=f"design L10, y {s_['y']:.0f}")
ax.set_xlim(-25, 28); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.legend(fontsize=7, loc="lower left")
ax.set_xlabel("mm across the crease (- = inboard, + = into the scoop)"); ax.set_ylabel("height, mm (lower pair shifted down 9 mm)")
ax.set_title("Across the crease, true scale: the design rounds the crease over\n~10 mm; Fusion keeps a sharp corner, 0.45-0.8 mm higher at the line", fontsize=9, loc="left")
ax = fig.add_axes([0.05, 0.06, 0.92, 0.36])
ax.plot(L, E[:, 3], color="k", lw=1.3, label="crease bend in Fusion (angle between the dome and the scoop at the crease edge)")
for s_ in SECS:
    k = np.argmin(np.abs(E[:, 1] - s_))
    if abs(E[k, 1] - s_) < 1: ax.axvline(L[k], color="c", lw=0.9); ax.text(L[k], 56, f"y {s_:.0f}", fontsize=6.5, ha="center", color="teal")
ax.axvspan(0, 40, color="red", alpha=0.06); ax.text(2, 3, "4: where the crease meets the edge", fontsize=8, color="red")
ax.axvspan(160, L[-1], color="red", alpha=0.06); ax.text(163, 3, "5: lower bass side", fontsize=8, color="red")
ax.set_xlim(0, L[-1]); ax.set_ylim(0, 60); ax.grid(alpha=0.3)
ax.set_xlabel("mm along the crease, from the arm end (bass waist) toward the tail"); ax.set_ylabel("bend, degrees")
ax.set_title("Every local peak in the crease's sharpness sits within 2.2 mm of a section plane (9 of 9): the crease pulses every 12 mm "
             "instead of fading steadily (D-117)", fontsize=9, loc="left")
ax.legend(fontsize=8, loc="upper right")
fig.savefig(os.path.join(SHOTS, "2026-12-15_diag_4-5_crease.png"), dpi=110); plt.close(fig)

# ---------- sheet 4: the section sketches (Josh's question) ----------
p = os.path.join(DATA, "raw", "sk_overview.png")
if os.path.exists(p):
    fig = plt.figure(figsize=(16, 10.5))
    head(fig, "The \"lot of points\" under the body: S8's 23 cross-section sketches (\"S8 section y -215\" ... \"S8 section y 49\"), each on its "
              "own construction plane, 12 mm apart; 30-61 fit points each, 1134 in all. Made by s08_crease_cut.py; the loft through them was the crease's cutting tool.")
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.86]); shot(ax, p, [], "Fusion, read-only view (nothing hidden or changed)")
    fig.savefig(os.path.join(SHOTS, "2026-12-15_diag_sketches.png"), dpi=100); plt.close(fig)
print("written to", SHOTS)
