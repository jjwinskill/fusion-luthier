"""rough_xxl.py (runs outside Fusion): a DRAFT 3-axis roughing pass for the carved top, as a plain-text Xilog (.xxl) program.

Added 16 Dec 2026 (offset-fly, Josh: "a preliminary roughing pass with a straight router 1/2 diameter or so").
Z-level roughing with a flat (straight) bit: at each level the bit goes only where the finished top, widened by the
bit's radius, lies at least STOCK below it, so it never cuts into the finished shape; it leaves terraces plus STOCK for
the ball-nose finishing pass. Raster lines along X, a ramped entry on each run, retract between runs.

Conventions copied from the shop's own example program (research F10, shop/answers.md 16 Dec): header
`H DX DY DZ -AD C=1 T=0 R=1 *MM /"DEF" BX BY BZ`; ISO-style G0/G1 blocks with `X= Y= Z= V= T= S=`; Z is depth below
the blank's top (negative = above it). ASSUMED, to confirm with the shop before anything runs: the tool number, V units
(m/min) and values, the origin (blank's front-left corner, X across the body, Y along it toward the neck), the blank size
and margin, and that the shop's Xilog accepts this text and converts it. DRAFT ONLY: simulate in the shop's software.

Usage: python rough_xxl.py <design grid json> <out.xxl> <preview.png>
"""
import json, sys, math
import numpy as np
from scipy.ndimage import maximum_filter

TOOL_D = 12.7          # 1/2" straight bit
TOOL_T = 110           # ASSUMED: the tool number in the shop's example; confirm which number is their 1/2" straight bit
RPM = 18000
V_CUT, V_PLUNGE = 8, 3 # ASSUMED m/min: about 0.23 mm per tooth with 2 flutes at 18,000 rpm, conservative for alder
STEP_DOWN = 3.0        # mm per level
STEP_OVER = 5.0        # mm between raster lines (about 40% of the bit)
STOCK = 1.5            # mm left above the finished top for the finishing pass
T_BLANK = 44.0
MARGIN = 25.0          # mm of blank beyond the body's outline on every side (ASSUMED)
CLEAR = -5.0           # Xilog Z for travel: 5 mm above the blank's top
RAMP = 25.0            # mm ramp length on entry
MIN_RUN = 4.0

grid_p, out_p, png_p = sys.argv[1:4]
g = json.load(open(grid_p))
xs = np.array(g['xs']); ys = np.array(g['ys']); step = g['grid_mm']
z = np.array(g['z'], float)
inside = np.array([[c == '1' for c in r] for r in g['inside']])
surf = np.where(inside, z, -1e9)                       # outside the outline: waste, no limit
rad = int(math.ceil((TOOL_D / 2 + step) / step))       # one extra cell, to be safe on a 2 mm grid
yy, xx = np.mgrid[-rad:rad + 1, -rad:rad + 1]
foot = (xx * step) ** 2 + (yy * step) ** 2 <= (TOOL_D / 2 + step) ** 2
limit = maximum_filter(surf, footprint=foot, mode='constant', cval=-1e9) + STOCK   # lowest the bit's tip may go

bx0, bx1 = xs[inside.any(0)].min(), xs[inside.any(0)].max()
by0, by1 = ys[inside.any(1)].min(), ys[inside.any(1)].max()
ox, oy = MARGIN - bx0, MARGIN - by0                    # body frame -> blank frame (origin: blank's front-left corner)
DX, DY = (bx1 - bx0) + 2 * MARGIN, (by1 - by0) + 2 * MARGIN
zmin = float(np.min(z[inside]))
levels = []
lv = T_BLANK - STEP_DOWN
while lv > zmin + STOCK - STEP_DOWN + 0.01:
    levels.append(max(lv, zmin + STOCK)); lv -= STEP_DOWN
levels = sorted(set(round(v, 3) for v in levels), reverse=True)

f = lambda v: f"{v:.3f}"
L = [f'H DX={f(DX)} DY={f(DY)} DZ={f(T_BLANK)} -AD C=1 T=0 R=1 *MM /"DEF" BX=0.000 BY=0.000 BZ=0.000',
     f';offset-fly top ROUGHING DRAFT - 1/2in straight bit - {len(levels)} levels of {STEP_DOWN} mm, {STOCK} mm left - simulate before running']
segs = []
first = True
for lev in levels:
    depth = T_BLANK - lev
    yline = ys[0]
    row_ys = np.arange(by0, by1 + 0.01, STEP_OVER)
    for k, yv in enumerate(row_ys):
        j = int(round((yv - ys[0]) / step))
        ok = inside[j] & (limit[j] <= lev)
        # runs of consecutive cuttable cells
        idx = np.flatnonzero(ok)
        if idx.size == 0: continue
        breaks = np.flatnonzero(np.diff(idx) > 1)
        starts = np.r_[idx[0], idx[breaks + 1]]; ends = np.r_[idx[breaks], idx[-1]]
        for s, e in zip(starts, ends):
            x0, x1 = xs[s], xs[e]
            if x1 - x0 < MIN_RUN: continue
            if k % 2: x0, x1 = x1, x0                 # alternate direction
            X0, X1, Y = x0 + ox, x1 + ox, yv + oy
            xr = X0 + math.copysign(min(RAMP, abs(X1 - X0)), X1 - X0)
            tool = f' T={TOOL_T} S={RPM}' if first else ''
            first = False
            L.append(f'G0 X={f(X0)} Y={f(Y)} Z={f(CLEAR)}{tool}')
            L.append(f'G1 X={f(xr)} Y={f(Y)} Z={f(depth)} V={V_PLUNGE}')
            L.append(f'G1 X={f(X1)} Y={f(Y)} V={V_CUT}')
            L.append(f'G1 X={f(X0)} Y={f(Y)}')
            L.append(f'G0 X={f(X0)} Y={f(Y)} Z={f(CLEAR)}')
            segs.append((x0, x1, yv, lev))
open(out_p, 'w', newline='\r\n').write('\n'.join(L) + '\n')

# a preview: the runs on the plan, coloured by level
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(7, 9))
ax.contour(xs, ys, inside.astype(float), levels=[0.5], colors='k', linewidths=1)
cm = plt.cm.viridis
for x0, x1, yv, lev in segs:
    ax.plot([x0, x1], [yv, yv], color=cm((T_BLANK - lev) / max(1, T_BLANK - levels[-1])), lw=1.2)
ax.set_aspect('equal'); ax.set_title(f'offset-fly top roughing DRAFT, 16 Dec: 1/2" straight bit\n{len(levels)} levels, {STEP_DOWN} mm down, {STEP_OVER} mm over, {STOCK} mm left; colour = depth (dark shallow, yellow deep)', fontsize=9)
ax.set_xlabel('X, body frame (mm)'); ax.set_ylabel('Y, toward the neck (mm)')
plt.tight_layout(); plt.savefig(png_p, dpi=110)
deep = T_BLANK - levels[-1]
print(f'blank DX {DX:.1f} DY {DY:.1f} DZ {T_BLANK}; levels {levels}; runs {len(segs)}; lines {len(L)}; deepest cut {deep:.1f} mm; min top {zmin:.1f}')
