"""layout_sheet.py: the layout sketches from above at true scale, for tours (P0) and plan pictures.
Reads <project>/fusion/state/layout_now.json (fusion/checks/layout_dump.py). Neck up, bass on the left, 2 px = 1 mm.
Usage: python3 layout_sheet.py <name> "<label line>"  ->  <project>/fusion/shots/<name>.svg and .png (qlmanage)."""
import html, json, os, subprocess, sys

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 2.0
INK, MUTED = "#1f2328", "#59636e"
LAYERS = [  # sketch, colour (categorical order), plain label, note
    ("LAYOUT_neck_joint", "#257de0", "neck pocket, floor under the neck, 4 neck screws", "pocket depth open (OPEN-01)"),
    ("LAYOUT_pickups", "#f47230", "pickup routes (P-90 soapbars)", "depths from the flat top datum"),
    ("LAYOUT_controls", "#00b894", "controls: rear cavity, two pots, toggle", "strap buttons wait (OPEN-07)"),
    ("LAYOUT_trem", "#f2a600", "vibrato stud points", "bridge rows to re-read (C-10)"),
    ("LAYOUT_crease", "#ee7fac", "crease line (line, arc, line)", "from the arm's underside (D-040)"),
]

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "layout"
    label = sys.argv[2] if len(sys.argv) > 2 else ""
    d = json.load(open(os.path.join(PROJECT, "fusion", "state", "layout_now.json")))
    ring = [p for c in d["LAYOUT_outline"]["curves"] for p in c["pts"]]
    xmin, xmax = min(p[0] for p in ring) - 15, max(p[0] for p in ring) + 15
    ymin, ymax = min(p[1] for p in ring) - 15, max(p[1] for p in ring) + 15
    W = Hh = 1400
    ox, oy = 50, 110
    def P(x, y): return (ox + (x - xmin) * K, oy + (ymax - y) * K)
    T = [f'<rect width="{W}" height="{Hh}" fill="#ffffff"/>']
    def text(x, y, size, s, extra="", fill=INK):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica" font-size="{size}" fill="{fill}" {extra}>{html.escape(s)}</text>')
    def poly(pts, colour, width, dash=""):
        dd = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in pts)
        T.append(f'<path d="{dd}" stroke="{colour}" stroke-width="{width}" fill="none" {dash}/>')
    text(40, 48, 28, "offset-fly: the layout sketches, from above", 'font-weight="bold"')
    text(40, 80, 18, label, fill=MUTED)
    for c in d["LAYOUT_centre_scale"]["curves"]:
        poly([p for p in c["pts"] if ymin <= p[1] <= ymax], MUTED, 1, 'stroke-dasharray="3 5"')
    poly(ring + ring[:1], INK, 2.5)
    for sk, col, lab, note in LAYERS:
        for c in d[sk]["curves"]:
            if c["construction"] or "Spline" in c["type"]: continue   # a projected copy of the outline, not this sketch's own line
            poly(c["pts"], col, 2.5)
        for x, y in d[sk]["points"]:
            p = P(x, y)
            T.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="#ffffff" stroke="{col}" stroke-width="2.5"/>')
    by = oy + (ymax - ymin) * K + 30
    T.append(f'<line x1="{ox}" y1="{by:.1f}" x2="{ox + 100 * K:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="3"/>')
    text(ox, by + 22, 15, "100 mm (true scale: 2 px = 1 mm)")
    lx, ly = ox + (xmax - xmin) * K + 40, 150
    text(lx, ly, 18, "What's drawn", 'font-weight="bold"')
    rows = [(INK, "the outline (D-107), an exact copy of the drawing", "settled"),
            (MUTED, "the strings' centreline and the scale (dashed)", "settled")] + [(c, l, n) for _, c, l, n in LAYERS]
    for k, (col, lab, note) in enumerate(rows):
        y = ly + 40 + k * 56
        T.append(f'<line x1="{lx}" y1="{y - 5}" x2="{lx + 34}" y2="{y - 5}" stroke="{col}" stroke-width="4"/>')
        text(lx + 46, y, 16, lab)
        text(lx + 46, y + 21, 14, note, fill=MUTED)
    text(lx, ly + 40 + len(rows) * 56 + 10, 14, "Small open circles are sketch points: screws, studs, centres.", fill=MUTED)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
