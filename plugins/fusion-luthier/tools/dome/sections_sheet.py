"""sections_sheet.py: true-scale slices through the top, a proposal against today's, for Josh to judge a dome (P5).

Each slice is drawn at 2 px per mm both ways (no height exaggeration): the proposal filled as wood from the back to
its top, today's top as a dashed line, the blank's flat top (44 mm) dotted, and the hardware seats the slice crosses
as dark bars. Reads two grids in `top_grid.py`'s format (Fusion frame: X = x, Y = -y).

Usage: python3 sections_sheet.py <name> "<label line>" "<name A>|<grid A>" ["<name B>|<grid B>"] [today=<grid>]
  -> <project>/fusion/shots/<name>.svg and .png (qlmanage). A is filled as wood, B drawn as a solid orange line,
  today's top (`fusion/state/top_grid.json`, or `today=<grid>`) as a dashed blue line.
"""
import html, json, os, subprocess, sys

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 2.0
INK, MUTED, GRID, WOOD, BLUE = "#1f2328", "#59636e", "#d0d7de", "#e8d3b0", "#2370cd"
# design frame (x bass -, y neck -): (title, fixed axis, value, from, to, ends, seats crossed [(label, a, b)])
SLICES = [
    ("Across the saddles (y 0)", "y", 0.0, -200, 200, ("bass edge", "treble edge"), [("bridge plate", -41.2, 47.6)]),
    ("Across the bridge pickup", "y", -44.0, -200, 200, ("bass edge", "treble edge"), [("bridge pickup", -43.6, 43.6)]),
    ("Across the neck pickup", "y", -140.0, -200, 200, ("bass edge", "treble edge"), [("neck pickup", -43.6, 43.6)]),
    ("Across the armpit and the treble cutaway", "y", -185.0, -200, 200, ("bass armpit", "treble cutaway"), [("neck pocket", -28, 28)]),
    ("Along the centre line, neck end left", "x", 0.0, -260, 140, ("neck end", "tail"),
     [("pocket end", -182, -158.2), ("neck pickup", -158.2, -121.8), ("bridge pickup", -62.2, -25.8), ("bridge plate", -22.85, 17.15)]),
    ("Down the bass side (x -85), through the horn and past the armpit, neck end left", "x", -85.0, -340, 140, ("horn tip", "lower bass bout"), []),
]

def load(path):
    g = json.load(open(path))
    return g["xs"], g["ys"], g["z"], g["ring"]

def inside(ring, x, y):
    c = False
    for i in range(len(ring)):
        (x1, y1), (x2, y2) = ring[i], ring[i - 1]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def sample(g, x, y):
    xs, ys, z, ring = g
    if not inside(ring, x, y): return None
    if not (xs[0] <= x <= xs[-1] and ys[0] <= y <= ys[-1]): return None
    st = xs[1] - xs[0]; i = min(int((x - xs[0]) / st), len(xs) - 2); j = min(int((y - ys[0]) / st), len(ys) - 2)
    c = [z[j][i], z[j][i + 1], z[j + 1][i], z[j + 1][i + 1]]
    if any(v is None for v in c): return None
    u = (x - xs[i]) / st; v = (y - ys[j]) / st
    return c[0] * (1 - u) * (1 - v) + c[1] * u * (1 - v) + c[2] * (1 - u) * v + c[3] * u * v

def main():
    name, label = sys.argv[1], sys.argv[2]
    base = next((a[6:] for a in sys.argv[3:] if a.startswith("today=")), os.path.join(PROJECT, "fusion", "state", "top_grid.json"))
    props = [a.split("|") for a in sys.argv[3:] if not a.startswith("today=")]
    P = load(props[0][1]); PB = load(props[1][1]) if len(props) > 1 else None
    Tg = load(base)
    W = int(60 + 400 * K + 260); top = 200; gap = 92
    H = top + len(SLICES) * (44 * K + gap) + 40
    S = max(W, int(H))
    T = [f'<rect width="{S}" height="{S}" fill="white"/>']
    def text(x, y, size, s, fill=INK, anchor="start", weight="normal"):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica, Arial" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(s)}</text>')
    text(60, 44, 26, "offset-fly: slices through the top, the proposals against today's", weight="bold")
    text(60, 74, 16, label)
    for i, line in enumerate(["True scale both ways (2 px = 1 mm), no height exaggeration. Slice positions in the design frame (y 0 at the saddles).",
                              f"Wood colour: {props[0][0]}." + (f" Solid orange line: {props[1][0]}." if PB else "") + " Dashed blue: today's starting sheet. Dotted grey: the blank's top, 44 mm.",
                              "Dark bars: the hardware seats each slice crosses. Before the round-over, the crease and the scoop."]):
        text(60, 100 + 20 * i, 15, line, fill=MUTED)
    # key: where each slice runs, on a small plan (neck up, bass left)
    ring = P[3]; ks = 0.3; kx0 = W - 175; ky0 = 18
    rxmin = min(p[0] for p in ring); rymax = max(p[1] for p in ring)
    KP = lambda X_, Y_: (kx0 + (X_ - rxmin) * ks, ky0 + (rymax - Y_) * ks)
    T.append('<polygon points="' + " ".join(f"{KP(*p)[0]:.1f},{KP(*p)[1]:.1f}" for p in ring) + f'" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>')
    for n, (title, ax, val, a, b, ends, seats) in enumerate(SLICES):
        (x1, y1), (x2, y2) = ((a, val), (b, val)) if ax == "y" else ((val, a), (val, b))
        p1, p2 = KP(x1, -y1), KP(x2, -y2)
        T.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{BLUE}" stroke-width="1.5"/>')
        text(p1[0] - 4, p1[1] + 4, 11, str(n + 1), fill=BLUE, anchor="end", weight="bold")
    for n, (title, ax, val, a, b, ends, seats) in enumerate(SLICES):
        oy = top + n * (44 * K + gap) + 24; base = oy + 44 * K
        X = lambda s: 60 + (s - a) * K
        Z = lambda h: base - h * K
        def pt(s):
            x, y = (s, val) if ax == "y" else (val, s)
            return x, -y                          # Fusion frame
        prof, tod, pb = [], [], []
        s = a
        while s <= b:
            fx, fy = pt(s); prof.append((s, sample(P, fx, fy))); tod.append((s, sample(Tg, fx, fy)))
            pb.append((s, sample(PB, fx, fy) if PB else None)); s += 2.0
        text(60, oy - 30, 16, f"{n + 1}. {title}", weight="bold")
        T.append(f'<line x1="{X(a):.1f}" y1="{Z(44):.1f}" x2="{X(b):.1f}" y2="{Z(44):.1f}" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="2 4"/>')
        run = []; runs = []
        def flush():
            if len(run) > 1:
                d = f"M{X(run[0][0]):.1f},{base:.1f} " + " ".join(f"L{X(s):.1f},{Z(h):.1f}" for s, h in run) + f" L{X(run[-1][0]):.1f},{base:.1f} Z"
                T.append(f'<path d="{d}" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>')
                runs.append(list(run))
        for s_, h in prof:
            if h is None: flush(); run = []
            else: run.append((s_, h))
        flush()
        for line, colour, dash in ((tod, BLUE, ' stroke-dasharray="6 4"'), (pb, "#f47230", "")):
            seg = []
            for s_, h in line + [(None, None)]:
                if h is None:
                    if len(seg) > 1:
                        T.append('<polyline points="' + " ".join(f"{X(q):.1f},{Z(r):.1f}" for q, r in seg) +
                                 f'" fill="none" stroke="{colour}" stroke-width="1.8"{dash}/>')
                    seg = []
                else: seg.append((s_, h))
        for lab, s0, s1 in seats:
            T.append(f'<rect x="{X(s0):.1f}" y="{Z(44) - 7:.1f}" width="{(s1 - s0) * K:.1f}" height="4" fill="{INK}"/>')
            text(X((s0 + s1) / 2), Z(44) - 11, 11, lab, fill=MUTED, anchor="middle")
        if runs:
            text(X(runs[0][0][0]) - 6, Z(runs[0][0][1]) + 5, 12, f"{runs[0][0][1]:.0f}", fill=INK, anchor="end")
            text(X(runs[-1][-1][0]) + 6, Z(runs[-1][-1][1]) + 5, 12, f"{runs[-1][-1][1]:.0f}", fill=INK)
        hs = [h for _, h in prof if h is not None]
        if hs:
            first = next(s_ for s_, h in prof if h is not None); last = [s_ for s_, h in prof if h is not None][-1]
            text(X(first), base + 16, 12, ends[0], fill=MUTED)
            text(X(last), base + 16, 12, ends[1], fill=MUTED, anchor="end")
            text(X(b) + 20, Z(44) + 4, 12, f"{props[0][0].split(' (')[0]}: highest {max(hs):.1f}", fill=MUTED)
            text(X(b) + 20, Z(44) + 20, 12, f"lowest {min(hs):.1f} mm", fill=MUTED)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(S), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
