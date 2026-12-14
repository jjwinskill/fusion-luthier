"""plans_sheet.py: tops side by side from above, one scale and one colour range, for Josh to compare shapes (P5, rule 12).

Each panel: the top's height in colour (light low, dark high), a white line every 1 mm and a bold one every 5 mm,
the hardware seats dashed, and a short caption. Reads grids in `top_grid.py`'s format (Fusion frame).

Usage: python3 plans_sheet.py <name> "<label line>" <lo>,<hi> "<title 1>|<caption 1>|<grid 1>" ["<title 2>|..." ...]
  -> <project>/fusion/shots/<name>.svg and .png (qlmanage).
"""
import html, json, os, subprocess, sys
from contour_sheet import contours, RAMP, INK, MUTED

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 1.3                                          # px per mm, every panel the same: true scale, no distortion
SEATS = [("bridge plate", -41.2, 47.6, -17.15, 22.85), ("bridge pickup", -43.6, 43.6, 25.8, 62.2),
         ("neck pickup", -43.6, 43.6, 121.8, 158.2), ("neck pocket", -28.0, 28.0, 176.0, 248.3)]   # Fusion frame

def main():
    name, label, rng = sys.argv[1], sys.argv[2], sys.argv[3]
    lo, hi = (float(v) for v in rng.split(","))
    panels = [a.split("|") for a in sys.argv[4:]]
    G = [json.load(open(p[2])) for p in panels]
    ring = G[0]["ring"]
    xmin = min(p[0] for p in ring) - 8; xmax = max(p[0] for p in ring) + 8
    ymin = min(p[1] for p in ring) - 8; ymax = max(p[1] for p in ring) + 8
    PW, PH = (xmax - xmin) * K, (ymax - ymin) * K
    gap, top = 40, 170
    W = int(len(G) * (PW + gap) + gap); H = int(top + PH + 190)
    S = max(W, H)
    T = [f'<rect width="{S}" height="{S}" fill="white"/>']
    def text(x, y, size, s, fill=INK, anchor="start", weight="normal"):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica, Arial" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(s)}</text>')
    text(gap, 44, 26, "offset-fly: the top from above, side by side", weight="bold")
    text(gap, 74, 16, label)
    text(gap, 100, 15, "Same true scale for every panel (100 mm bar below). Colour: height above the back, light = low, dark = high, "
         f"{lo:.0f} to {hi:.0f} mm.", fill=MUTED)
    text(gap, 120, 15, "White lines every 1 mm, bold every 5 mm: lines close together mean a steeper fall. Dashed: the bridge plate, "
         "pickups and neck pocket.", fill=MUTED)
    def colour(z):
        t = min(max((z - lo) / (hi - lo), 0.0), 1.0)
        return RAMP[min(int(t * len(RAMP)), len(RAMP) - 1)]
    for n, (g, (title, cap, _)) in enumerate(zip(G, panels)):
        ox = gap + n * (PW + gap); oy = top + 30
        P = lambda x, y: (ox + (x - xmin) * K, oy + (ymax - y) * K)        # neck up, bass side left
        rd = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in g["ring"]) + " Z"
        T.append(f'<defs><clipPath id="b{n}"><path d="{rd}"/></clipPath></defs><g clip-path="url(#b{n})">')
        xs, ys, z, st = g["xs"], g["ys"], g["z"], g["grid_mm"]
        for j, y in enumerate(ys):
            for i, x in enumerate(xs):
                if z[j][i] is None: continue
                a = P(x - st / 2, y + st / 2)
                T.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{st * K + 0.5:.1f}" height="{st * K + 0.5:.1f}" fill="{colour(z[j][i])}"/>')
        for lev in range(int(lo) + 1, int(hi) + 1):
            major = lev % 5 == 0
            d = "".join(f"M{P(*a)[0]:.1f},{P(*a)[1]:.1f} L{P(*b)[0]:.1f},{P(*b)[1]:.1f} " for a, b in contours(xs, ys, z, lev))
            if d: T.append(f'<path d="{d}" stroke="#ffffff" stroke-opacity="{0.95 if major else 0.5}" stroke-width="{1.8 if major else 0.8}" fill="none"/>')
        T.append("</g>")
        T.append(f'<path d="{rd}" stroke="{INK}" stroke-width="1.6" fill="none"/>')
        for lab, x0, x1, y0, y1 in SEATS:
            a, b = P(x0, y1), P(x1, y0)
            T.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="5 3"/>')
        text(ox, oy - 14, 18, title, weight="bold")
        for i, line in enumerate(cap.split("; ")):
            text(ox, oy + PH + 26 + 19 * i, 14, line, fill=INK if i == 0 else MUTED)
    by = top + 30 + PH + 26 + 19 * 5 + 10
    T.append(f'<line x1="{gap}" y1="{by}" x2="{gap + 100 * K:.1f}" y2="{by}" stroke="{INK}" stroke-width="3"/>')
    text(gap, by + 20, 14, "100 mm")
    for i, c in enumerate(RAMP):
        T.append(f'<rect x="{gap + 160 + i * 20}" y="{by - 8}" width="20" height="14" fill="{c}"/>')
    text(gap + 160, by + 22, 13, f"{lo:.0f} mm", fill=MUTED); text(gap + 160 + len(RAMP) * 20, by + 22, 13, f"{hi:.0f} mm", fill=MUTED, anchor="end")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(S), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
