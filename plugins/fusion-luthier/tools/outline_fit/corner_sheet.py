"""corner_sheet.py (runs outside Fusion): a true-scale sheet of the outline with its problem corners circled and zoomed.
Each zoom shows the drawing (body-profile.dxf), Fusion's copy (fusion/state/s04_outline_sample.json, written by
s04_outline_sync.py) and, for both, the line where a ROUND_R round-over would start on the top face: where that line
loops back on itself, the corner is too tight for the round-over. Writes an SVG (and a PNG through macOS qlmanage) to
<project>/fusion/shots/. Edit SPOTS, MARKS and LABEL for a new sheet. Added 13 Dec 2026 for check C-11."""
import json, math, os, subprocess, html

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
OUTLINE = os.path.join(PROJECT, "design", "outline")
NAME = "2026-12-13_M02_outline-corners"
LABEL = "offset-fly · M02 (Fusion version 4) · the outline as built, with its tight corners · 13 Dec 2026"
ROUND_R = 5.0                       # mm: the top round-over's upper value (edge_r_top 2.5-5) and the back's middle (4-6)
SPOTS = [  # number, Fusion-frame centre (x, Y) mm, zoom window (mm square), title, caption lines
    (1, (-143.4, 238.6), 28.0, "Bass shoulder: the outer corner below the bass horn",
     ["You drew a soft corner here: {d} mm radius, about the edge of a nickel.",
      "Fusion's copy pinches it to {f} mm, with a small wobble just above it.",
      "That's my copying error, not your shape.",
      "Why it matters: the red dashed line loops back on itself, so a 5 mm",
      "round-over can't wrap this corner. Fusion's rounding would fail here, and",
      "a router would leave a sharp ridge. Fix: mine, in the refit."]),
    (2, (151.6, 228.1), 14.0, "Treble horn: its outer corner",
     ["You drew this one sharp: {d} mm radius, about as round as a pencil.",
      "Fusion's copy is sharper still ({f} mm), with two tiny wobbles before it",
      "(under half a millimetre; sanding takes them out).",
      "Why it matters: your own drawn corner is already tighter than a 5 mm",
      "round-over (the grey dashed line loops too). So this one is your call at",
      "the edge stage: round the corner a bit more, or a smaller round-over here."]),
    (3, (-100.1, 329.1), 14.0, "Bass horn: the top corner of its tip",
     ["Drawn at {d} mm radius, copied at {f} mm.",
      "Same problem as 1: too tight for a 5 mm round-over in the copy,",
      "fine in your drawing. My copying error; mine to fix."]),
    (4, (-91.6, 259.4), 40.0, "Bass horn: the inside curve under its tip",
     ["Drawn at {d} mm radius, copied at {f} mm.",
      "This is an inside curve, so a round-over follows it fine, and a",
      "half-inch router bit still fits. Only the look differs a little.",
      "Mine to fix."]),
]
MARKS = [  # letter, centre, rx, ry (mm), label side, text
    ("A", (-80.0, 302.0), 30.0, 36.0, "right", "A: the tip bulges toward the neck past a narrower 'wrist'"),
    ("B", (-124.0, 212.0), 30.0, 46.0, "left", "B: the corner pokes out, then the edge cuts back in"),
]
W = H = 1800

def ring_from_dxf(path):
    L = open(path).read().splitlines(); P = [(L[i].strip(), L[i + 1].strip()) for i in range(0, len(L) - 1, 2)]
    k = next(i for i, (c, v) in enumerate(P) if c == '0' and v == 'LWPOLYLINE')
    xs, ys = [], []
    for c, v in P[k:]:
        if c == '0' and v == 'ENDSEC': break
        if c == '10': xs.append(float(v))
        if c == '20': ys.append(float(v))
    D = [(xs[0], ys[0])]
    for p in zip(xs, ys):
        if math.dist(p, D[-1]) > 1e-6: D.append(p)
    if math.dist(D[0], D[-1]) < 1e-6: D.pop()
    return D

def offset_in(R, r):
    n = len(R)
    area = sum(R[i][0] * R[(i + 1) % n][1] - R[(i + 1) % n][0] * R[i][1] for i in range(n))
    s = 1 if area > 0 else -1                 # counter-clockwise: the inside is on the left
    out = []
    for i in range(n):
        a, b = R[i - 1], R[(i + 1) % n]
        tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        out.append((R[i][0] - s * ty / L * r, R[i][1] + s * tx / L * r))
    return out

def path(pts, f, closed=False):
    return "M" + " L".join(f"{f(p)[0]:.1f},{f(p)[1]:.1f}" for p in pts) + (" Z" if closed else "")

def runs_near(R, c, half):
    """Pieces of the ring inside a square window round c, so a clipped polyline doesn't jump across the window."""
    pieces, cur = [], []
    for p in R:
        if abs(p[0] - c[0]) <= half and abs(p[1] - c[1]) <= half: cur.append(p)
        elif cur: pieces.append(cur); cur = []
    if cur: pieces.append(cur)
    return pieces

def main():
    D = ring_from_dxf(os.path.join(OUTLINE, "body-profile.dxf"))
    dense = os.path.join(PROJECT, "fusion", "state", "s04_outline_dense.json")   # fusion/checks/outline_dense.py
    F = [tuple(p) for p in json.load(open(dense if os.path.exists(dense) else
                                          os.path.join(PROJECT, "fusion", "state", "s04_outline_sample.json")))]
    Doff, Foff = offset_in(D, ROUND_R), offset_in(F, ROUND_R)
    T = []
    def text(x, y, size, s, extra=""):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica" font-size="{size}" {extra}>{html.escape(s)}</text>')
    T.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    text(40, 50, 30, "Where Fusion's outline is sharper than your drawing", 'font-weight="bold"')
    text(40, 82, 19, LABEL)
    # main view, true scale
    S, X0, Y0 = 1.95, -200.0, 345.0
    mv = lambda p: (40 + (p[0] - X0) * S, 120 + (Y0 - p[1]) * S)
    T.append(f'<path d="{path(F, mv, True)}" fill="#ead9b0" stroke="#5a4a2a" stroke-width="1.6"/>')
    text(40, 1045, 17, "Top view, neck up, bass side on the left. True scale; each zoom has its own scale bar.")
    T.append(f'<line x1="40" y1="1070" x2="{40 + 100 * S:.1f}" y2="1070" stroke="#000" stroke-width="3"/>')
    text(48 + 100 * S, 1076, 17, "100 mm")
    for letter, c, rx, ry, side, label in MARKS:
        cx, cy = mv(c)
        T.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx * S:.1f}" ry="{ry * S:.1f}" fill="none" stroke="#7a3db8" stroke-width="2.5" stroke-dasharray="9,6"/>')
        lx = cx + rx * S + 12 if side == "right" else cx - rx * S - 40
        text(lx, cy + 10, 34, letter, 'font-weight="bold" fill="#7a3db8"')
    for num, c, _z, title, _ in SPOTS:
        cx, cy = mv(c)
        T.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="13" fill="none" stroke="#d01010" stroke-width="3"/>')
        dx = 16 if c[0] > 0 else -34
        text(cx + dx, cy - 14, 24, str(num), 'font-weight="bold" fill="#d01010"')
    # zooms
    BOX, XZ, CAPX = 260, 790, 1075
    def fit_circle(R, c, half, step):
        """The circle that fits the ring's sharpest bend near c (3-point circle, step samples each side)."""
        n, best = len(R), None
        for i in range(n):
            p = R[i]
            if abs(p[0] - c[0]) > half or abs(p[1] - c[1]) > half: continue
            a, b = R[(i - step) % n], R[(i + step) % n]
            d = 2 * (a[0] * (p[1] - b[1]) + p[0] * (b[1] - a[1]) + b[0] * (a[1] - p[1]))
            if abs(d) < 1e-12: continue
            ux = ((a[0]**2 + a[1]**2) * (p[1] - b[1]) + (p[0]**2 + p[1]**2) * (b[1] - a[1]) + (b[0]**2 + b[1]**2) * (a[1] - p[1])) / d
            uy = ((a[0]**2 + a[1]**2) * (b[0] - p[0]) + (p[0]**2 + p[1]**2) * (a[0] - b[0]) + (b[0]**2 + b[1]**2) * (p[0] - a[0])) / d
            r = math.dist((ux, uy), p)
            if best is None or r < best[2]: best = (ux, uy, r)
        return best
    for k, (num, c, zoom_mm, title, lines) in enumerate(SPOTS):
        top = 120 + k * 330
        Z = BOX / zoom_mm
        zv = lambda p, c=c, top=top: (XZ + BOX / 2 + (p[0] - c[0]) * Z, top + BOX / 2 - (p[1] - c[1]) * Z)
        cid = f"clip{num}"
        T.append(f'<clipPath id="{cid}"><rect x="{XZ}" y="{top}" width="{BOX}" height="{BOX}"/></clipPath>')
        T.append(f'<rect x="{XZ}" y="{top}" width="{BOX}" height="{BOX}" fill="#faf6ec" stroke="#888"/>')
        g = [f'<g clip-path="url(#{cid})">']
        half = zoom_mm / 2 + 8
        for piece in runs_near(Doff, c, half): g.append(f'<path d="{path(piece, zv)}" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="6,5"/>')
        for piece in runs_near(Foff, c, half): g.append(f'<path d="{path(piece, zv)}" fill="none" stroke="#d01010" stroke-width="2" stroke-dasharray="6,5"/>')
        for piece in runs_near(D, c, half): g.append(f'<path d="{path(piece, zv)}" fill="none" stroke="#9a9a9a" stroke-width="6" stroke-linecap="round"/>')
        for piece in runs_near(F, c, half): g.append(f'<path d="{path(piece, zv)}" fill="none" stroke="#1f4fbf" stroke-width="2.2"/>')
        circ = []
        for R, step, col, who in ((D, 8, "#7d7d7d", "drawing"), (F, 6, "#1f4fbf", "copy")):
            fc = fit_circle(R, c, 3.0, step)
            if fc:
                ccx, ccy = zv((fc[0], fc[1]))
                g.append(f'<circle cx="{ccx:.1f}" cy="{ccy:.1f}" r="{fc[2] * Z:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>')
                g.append(f'<circle cx="{ccx:.1f}" cy="{ccy:.1f}" r="3" fill="{col}"/>')
                circ.append((who, fc[2], col))
        g.append("</g>"); T += g
        bar = 5 if zoom_mm < 20 else 10
        radius = {who: r for who, r, _ in circ}
        T.append(f'<rect x="{XZ + 4}" y="{top + BOX - 30}" width="{bar * Z + 70}" height="26" fill="#faf6ec" opacity="0.85"/>')
        T.append(f'<line x1="{XZ + 10}" y1="{top + BOX - 12}" x2="{XZ + 10 + bar * Z}" y2="{top + BOX - 12}" stroke="#000" stroke-width="3"/>')
        text(XZ + 16 + bar * Z, top + BOX - 6, 15, f"{bar} mm")
        T.append(f'<rect x="{XZ + 36}" y="{top + 6}" width="180" height="44" fill="#faf6ec" opacity="0.85"/>')
        for j, (who, r, col) in enumerate(circ):
            text(XZ + 40, top + 22 + j * 20, 15, f"{who}: {r:.1f} mm circle", f'fill="{col}" font-weight="bold"')
        text(XZ + 8, top + 24, 26, str(num), 'font-weight="bold" fill="#d01010"')
        text(CAPX, top + 22, 21, f"{num}. {title}", 'font-weight="bold"')
        for j, line in enumerate(lines):
            text(CAPX, top + 52 + j * 25, 18, line.format(d=f"{radius.get('drawing', 0):.1f}", f=f"{radius.get('copy', 0):.1f}"))
    # key and the round-over explainer
    ky = 1460
    text(790, ky, 19, "In the zooms:", 'font-weight="bold"')
    T.append(f'<line x1="925" y1="{ky - 6}" x2="975" y2="{ky - 6}" stroke="#9a9a9a" stroke-width="6"/>'); text(985, ky, 17, "your drawing")
    T.append(f'<line x1="1110" y1="{ky - 6}" x2="1160" y2="{ky - 6}" stroke="#1f4fbf" stroke-width="2.5"/>'); text(1170, ky, 17, "Fusion's copy (what would be cut)")
    text(790, ky + 105, 17, "Thin circles: the circle that fits each corner (grey: your drawing; blue: the copy). Smaller circle = sharper corner.")
    text(790, ky + 30, 17, "Dashed lines: where a 5 mm round-over would start on the top face, for your drawing (grey) and the copy (red).")
    text(790, ky + 55, 17, "A gentle corner gives a smooth dashed line. A corner tighter than 5 mm makes it loop back on itself: that's")
    text(790, ky + 80, 17, "where the rounded edge pinches to a ridge on the real body, and where Fusion's rounding fails.")
    # cross-section sketch of a round-over
    bx, by = 60, 1130
    text(bx, by, 19, "A round-over, seen as a slice through the edge:", 'font-weight="bold"')
    sx, sy, r = bx + 40, by + 80, 60
    T.append(f'<path d="M{sx},{sy} L{sx + 260 - r},{sy} A{r},{r} 0 0 1 {sx + 260},{sy + r} L{sx + 260},{sy + 230} L{sx},{sy + 230} Z" fill="#ead9b0" stroke="none"/>')
    T.append(f'<path d="M{sx},{sy} L{sx + 260 - r},{sy} A{r},{r} 0 0 1 {sx + 260},{sy + r} L{sx + 260},{sy + 230}" fill="none" stroke="#5a4a2a" stroke-width="4"/>')
    T.append(f'<line x1="{sx + 260 - r}" y1="{sy - 25}" x2="{sx + 260 - r}" y2="{sy + 8}" stroke="#d01010" stroke-width="2.5" stroke-dasharray="6,5"/>')
    text(sx + 60, sy + 120, 17, "body (top face up)")
    text(sx + 270, sy + 40, 17, "rounded edge, radius 5 mm")
    text(sx + 140, sy - 30, 17, "rounding starts here", 'fill="#d01010"')
    text(bx, by + 350, 17, "The round-over is the soft rounded edge around the top and back (planned 2.5–6 mm).")
    text(bx, by + 375, 17, "On the top face it starts 5 mm in from the edge: the dashed line in the zooms.")
    # the question
    qy = 1615
    text(790, qy, 21, "Your 'knob' on the bass horn: is it A or B (or both)?", 'font-weight="bold" fill="#7a3db8"')
    text(790, qy + 30, 17, "A: the tip bulges toward the neck past a narrower 'wrist', like a knob on a stick. Like the treble horn")
    text(790, qy + 55, 17, "    would mean the inner edge tapering straight to the tip.")
    text(790, qy + 85, 17, "B: the outer corner pokes out (spot 1), then the edge cuts back in below it. Like the treble horn would")
    text(790, qy + 110, 17, "    mean one smooth run from the horn down the bass side, with no point and no notch.")
    text(790, qy + 140, 17, "Spots 1, 3 and 4 are all on the bass horn, so reshaping it fixes them in the same pass.")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", NAME + ".svg")
    open(out, "w").write(svg)
    tmp = os.path.dirname(out)
    subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", tmp, out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(tmp, NAME + ".png"))
    print(out)

if __name__ == "__main__":
    main()
