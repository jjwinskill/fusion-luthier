"""contour_sheet.py: draw the top's heights as a true-scale contour map, for S6 and P5 (before and after Josh's edits).
Reads <project>/fusion/state/top_grid.json (fusion/checks/top_grid.py), the outline's named spots
(design/outline/outline-nurbs.json), the edge-height and hardware rows of design/parameters.md, and the Form's cage.
Left: the plan from above, neck up, bass on the left, 2 px = 1 mm, shaded light (low) to dark (high), a line every
1 mm and a labelled line every 5 mm, the hardware seats dashed, the cage's points with their heights.
Right: the height 2 mm inside the edge, all the way round, with draft 11's starting heights at the named spots.
Usage: python3 contour_sheet.py <name> "<label line>" [<grid json> [<lo>,<hi>]]   ->  <project>/fusion/shots/<name>.svg and .png
(qlmanage). The grid defaults to `fusion/state/top_grid.json`; a proposal from `propose.py` (`design/dome/<name>_grid.json`)
works too. Give the same lo,hi (mm) to sheets you mean to compare, so their colours match."""
import html, json, math, os, re, subprocess, sys

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 2.0                                          # px per mm
RAMP = ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced",
        "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"]   # one hue, light (low) to dark (high)
INK, MUTED, GRID = "#1f2328", "#59636e", "#d0d7de"
SPOTS = [  # outline spot, its edge-height parameter, a plain label
    ("mouth_bass", "edge_h_mouths", "bass neck mouth"), ("horn_bass_inner", "edge_h_horn_bass_inner", "bass horn, inner"),
    ("horn_bass_tip", "edge_h_horn_bass_tip", "bass horn tip"), ("shoulder_bass", "edge_h_shoulder_bass", "bass shoulder"),
    ("waist_bass", "edge_h_waist_bass", "armpit"), ("bout_bass", "edge_h_bout_bass", "lower bass bout"),
    ("tail", "edge_h_tail", "tail"), ("bout_treble", "edge_h_bout_treble", "lower treble bout"),
    ("waist_treble", "edge_h_waist_treble", "treble waist"), ("shoulder_treble", "edge_h_shoulder_treble", "treble shoulder"),
    ("horn_treble_tip", "edge_h_horn_treble_tip", "treble horn tip"), ("cutaway_treble", "edge_h_cutaway_treble", "treble cutaway"),
    ("mouth_treble", "edge_h_mouths", "treble neck mouth")]

def param_numbers(md, name):
    """The numbers in a parameters.md row's value cell (Unicode minus allowed)."""
    for line in md.splitlines():
        if line.startswith("| `" + name + "`"):
            cell = line.split("|")[2].replace("−", "-")
            return [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", cell)]
    raise KeyError(name)

def colour(z, lo, hi):
    t = min(max((z - lo) / (hi - lo), 0.0), 1.0)
    return RAMP[min(int(t * len(RAMP)), len(RAMP) - 1)]

def contours(xs, ys, z, level):
    """Marching squares; saddles split by the cell's mean. Returns segments in mm."""
    segs = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            c = [(xs[i], ys[j], z[j][i]), (xs[i + 1], ys[j], z[j][i + 1]),
                 (xs[i + 1], ys[j + 1], z[j + 1][i + 1]), (xs[i], ys[j + 1], z[j + 1][i])]
            if any(v[2] is None for v in c): continue
            def cross(a, b):
                (xa, ya, za), (xb, yb, zb) = c[a], c[b]
                t = (level - za) / (zb - za)
                return (xa + (xb - xa) * t, ya + (yb - ya) * t)
            edges = [e for e in range(4) if (c[e][2] > level) != (c[(e + 1) % 4][2] > level)]
            if len(edges) == 2:
                segs.append((cross(edges[0], (edges[0] + 1) % 4), cross(edges[1], (edges[1] + 1) % 4)))
            elif len(edges) == 4:
                hi_mid = sum(v[2] for v in c) / 4 > level
                pairs = ((0, 1), (2, 3)) if (c[0][2] > level) == hi_mid else ((3, 0), (1, 2))
                for a, b in pairs:
                    segs.append((cross(a, (a + 1) % 4), cross(b, (b + 1) % 4)))
    return segs

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "top_contours"
    label = sys.argv[2] if len(sys.argv) > 2 else ""
    g = json.load(open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(PROJECT, "fusion", "state", "top_grid.json")))
    named = json.load(open(os.path.join(PROJECT, "design", "outline", "outline-nurbs.json")))["named_mm"]
    md = open(os.path.join(PROJECT, "design", "parameters.md")).read()
    xs, ys, z, ring = g["xs"], g["ys"], g["z"], g["ring"]
    inside = g["inside"]
    zin = [v for row, m in zip(z, inside) for v, k in zip(row, m) if k == "1" and v is not None]
    lo, hi = math.floor(min(zin)), math.ceil(max(zin))
    if len(sys.argv) > 4: lo, hi = (int(v) for v in sys.argv[4].split(","))
    cmp = g.get("compare")                       # a proposal's own edge heights, in place of draft 11's

    W = Hh = 1500
    ox, oy = 60, 120                             # plan origin on the sheet
    xmin, ymax = min(p[0] for p in ring) - 15, max(p[1] for p in ring) + 15
    def P(x, y): return (ox + (x - xmin) * K, oy + (ymax - y) * K)
    T = []
    def text(x, y, size, s, extra="", fill=INK):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica" font-size="{size}" fill="{fill}" {extra}>{html.escape(s)}</text>')
    T.append(f'<rect width="{W}" height="{Hh}" fill="#ffffff"/>')
    text(40, 48, 28, "offset-fly: the proposed top's heights, from above" if cmp else "offset-fly: the top's heights, from above", 'font-weight="bold"')
    text(40, 82, 18, label, fill=MUTED)

    ring_d = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in ring) + " Z"
    T.append(f'<defs><clipPath id="body"><path d="{ring_d}"/></clipPath></defs>')
    T.append('<g clip-path="url(#body)">')
    g_mm = g["grid_mm"]
    for j, y in enumerate(ys):                   # shading: one square per sample, centred on it
        for i, x in enumerate(xs):
            if z[j][i] is None: continue
            a = P(x - g_mm / 2, y + g_mm / 2)
            T.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{g_mm * K + 0.6:.1f}" height="{g_mm * K + 0.6:.1f}" fill="{colour(z[j][i], lo, hi)}"/>')
    for lev in range(lo + 1, hi + 1):
        major = lev % 5 == 0
        d = "".join(f"M{P(*a)[0]:.1f},{P(*a)[1]:.1f} L{P(*b)[0]:.1f},{P(*b)[1]:.1f} " for a, b in contours(xs, ys, z, lev))
        if d: T.append(f'<path d="{d}" stroke="{"#ffffff" if major else "#ffffff"}" stroke-opacity="{0.95 if major else 0.55}" stroke-width="{2 if major else 1}" fill="none"/>')
    T.append('</g>')
    T.append(f'<path d="{ring_d}" stroke="{INK}" stroke-width="2" fill="none"/>')

    # Hardware seats and the pocket, dashed.
    stud = -param_numbers(md, "stud_y")[0]
    pl, pw = param_numbers(md, "pu_l_bridge")[:2]
    boxes = [("bridge plate", -41.2, 47.6, stud - 23.5, stud + 16.5),
             ("bridge pickup", -pl / 2, pl / 2, -param_numbers(md, "pu_y_bridge")[0] - pw / 2, -param_numbers(md, "pu_y_bridge")[0] + pw / 2),
             ("neck pickup", -pl / 2, pl / 2, -param_numbers(md, "pu_y_neck")[0] - pw / 2, -param_numbers(md, "pu_y_neck")[0] + pw / 2),
             ("neck pocket", -param_numbers(md, "pocket_w")[0] / 2, param_numbers(md, "pocket_w")[0] / 2,
              -param_numbers(md, "pocket_end_y")[0], -param_numbers(md, "tongue_tip_y")[0])]
    for lab, x0, x1, y0, y1 in boxes:
        a, b = P(x0, y1), P(x1, y0)
        T.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        text(a[0] + 4, b[1] - 6, 13, lab, 'font-style="italic"')
    cx = P(0, 0)[0]
    T.append(f'<line x1="{cx:.1f}" y1="{P(0, ymax)[1]:.1f}" x2="{cx:.1f}" y2="{P(0, min(p[1] for p in ring) - 10)[1]:.1f}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="2 4"/>')

    # The cage's points that sit over the body, with their heights.
    xmax, ymin = max(p[0] for p in ring) + 15, min(p[1] for p in ring) - 15
    for x, y, h in g["cage"]:
        if not (xmin <= x <= xmax and ymin <= y <= ymax): continue   # the outer ring sits past the plan's edge
        p = P(x, y)
        T.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
        text(p[0] + 6, p[1] - 5, 12, f"{h:.1f}", 'font-weight="bold"')

    # The named spots, numbered to match the edge plot.
    for n, (spot, par, lab) in enumerate(SPOTS, 1):
        p = P(*named[spot])
        T.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="9" fill="{INK}"/>')
        text(p[0], p[1] + 4.5, 12, str(n), 'text-anchor="middle" font-weight="bold"', fill="#ffffff")

    # Scale bar and key under the plan.
    by = oy + (ymax - min(r[1] for r in ring) + 15) * K + 30
    T.append(f'<line x1="{ox:.1f}" y1="{by:.1f}" x2="{ox + 100 * K:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="3"/>')
    text(ox, by + 22, 15, "100 mm (true scale: 2 px = 1 mm)")
    kx = ox + 260
    for n_, c in enumerate(RAMP):
        T.append(f'<rect x="{kx + n_ * 22:.1f}" y="{by - 10:.1f}" width="22" height="16" fill="{c}"/>')
    text(kx, by + 24, 14, f"{lo} mm", fill=MUTED)
    text(kx + len(RAMP) * 22, by + 24, 14, f"{hi} mm above the back", 'text-anchor="end"', fill=MUTED)
    text(kx + len(RAMP) * 22 + 14, by + 4, 14, "white lines every 1 mm, bold every 5 mm", fill=MUTED)

    # Right: the edge, 2 mm inside, all the way round.
    edge = [e for e in g["edge"] if e[3] is not None]
    L = max(e[0] for e in g["edge"])
    px0, px1, py0, py1 = 830, 1450, 170, 560
    zlo, zhi = 20, 45
    def Q(s, h): return (px0 + (px1 - px0) * s / L, py1 - (py1 - py0) * (h - zlo) / (zhi - zlo))
    text(px0 - 40, py0 - 40, 20, f"Height {g['edge_in_mm']:.0f} mm inside the edge, all the way round", 'font-weight="bold"')
    text(px0 - 40, py0 - 16, 15, "starting at the bass neck mouth, round the bass horn, the bass side, the tail, the treble side", fill=MUTED)
    for h in range(zlo, zhi + 1, 5):
        a, b = Q(0, h), Q(L, h)
        T.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{GRID}" stroke-width="1"/>')
        text(a[0] - 8, a[1] + 5, 13, f"{h}", 'text-anchor="end"', fill=MUTED)
    text(px0 - 40, py1 + 5 - (py1 - py0) / 2, 13, "mm", fill=MUTED)
    d = "M" + " L".join(f"{Q(e[0], e[3])[0]:.1f},{Q(e[0], e[3])[1]:.1f}" for e in edge)
    T.append(f'<path d="{d}" stroke="#2370cd" stroke-width="2" fill="none"/>')
    # Each spot: its distance round, from the nearest edge sample.
    rows = []
    for n, (spot, par, lab) in enumerate(SPOTS, 1):
        sx, sy = named[spot]
        e = min(g["edge"], key=lambda e: (e[1] - sx) ** 2 + (e[2] - sy) ** 2)
        start = cmp["values"][spot] if cmp else param_numbers(md, par)[0]
        a = Q(e[0], start)
        T.append(f'<rect x="{a[0] - 5:.1f}" y="{a[1] - 5:.1f}" width="10" height="10" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
        b = Q(e[0], zlo)
        T.append(f'<circle cx="{b[0]:.1f}" cy="{b[1] + 16:.1f}" r="9" fill="{INK}"/>')
        text(b[0], b[1] + 20.5, 12, str(n), 'text-anchor="middle" font-weight="bold"', fill="#ffffff")
        rows.append((n, lab, start, e[3]))
    ly = py1 + 60
    T.append(f'<line x1="{px0:.1f}" y1="{ly:.1f}" x2="{px0 + 30:.1f}" y2="{ly:.1f}" stroke="#2370cd" stroke-width="2"/>')
    text(px0 + 38, ly + 5, 14, "the proposed surface" if cmp else "the surface now")
    T.append(f'<rect x="{px0 + 175:.1f}" y="{ly - 5:.1f}" width="10" height="10" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    text(px0 + 193, ly + 5, 14, cmp["label"] if cmp else "draft 11's starting height (not a target)")

    ty = ly + 50
    text(px0 - 40, ty, 16, "Spot", 'font-weight="bold"'); text(px0 + 220, ty, 16, "proposed" if cmp else "draft 11", 'font-weight="bold"')
    text(px0 + 330, ty, 16, "surface" if cmp else "now", 'font-weight="bold"'); text(px0 + 420, ty, 16, "difference", 'font-weight="bold"')
    for k, (n, lab, start, now) in enumerate(rows):
        y = ty + 26 + k * 24
        text(px0 - 40, y, 15, f"{n:>2}  {lab}")
        text(px0 + 220, y, 15, f"{start:.1f}")
        text(px0 + 330, y, 15, "-" if now is None else f"{now:.1f}")
        text(px0 + 420, y, 15, "-" if now is None else f"{now - start:+.1f}")
    text(px0 - 40, ty + 26 + len(rows) * 24 + 10, 14, "mm above the back, before the round-over", fill=MUTED)

    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
