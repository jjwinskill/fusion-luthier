"""horn_sheet.py: draw bass-horn strength results side by side, at true scale (P8).

Each panel is one top from `horn_test.py`: the horn seen from the front, neck up and bass side left, coloured by
height with a line every 1 mm (a darker, labelled line every 5 mm), the neck pocket dashed, the narrow part as a
line with its true-scale slice underneath, the peak stress marked, and the result against the reference.

Usage: python3 horn_sheet.py <name> "<label line>" <result label> [<result label> ...]
  reads <project>/design/strength/horn_<label>.json; writes <project>/fusion/shots/<name>.svg and .png (qlmanage).
"""
import html, json, math, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dome"))
from contour_sheet import contours, RAMP, INK, MUTED, GRID

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 2.0                                     # px per mm, true scale on every panel and slice
LO, HI = 20.0, 44.0                         # colour range, mm above the back
ORANGE, RED = "#f47230", "#ec4647"
MESH_NAME = {"lc5_L5": "coarse test mesh", "lc5_L8_f2": "fine test mesh"}

def colour(z):
    t = min(max((z - LO) / (HI - LO), 0.0), 1.0)
    return RAMP[min(int(t * len(RAMP)), len(RAMP) - 1)]

def main():
    name, label, runs = sys.argv[1], sys.argv[2], sys.argv[3:]
    R = [json.load(open(os.path.join(PROJECT, "design", "strength", f"horn_{r}.json"))) for r in runs]
    xs0 = min(p[0] for r in R for p in r["region"]); xs1 = max(p[0] for r in R for p in r["region"])
    ys0 = min(p[1] for r in R for p in r["region"]); ys1 = max(p[1] for r in R for p in r["region"])
    PW, PH = (xs1 - xs0) * K, (ys1 - ys0) * K
    gap, top, slice_h = 60, 200, 44 * K + 100
    W = max(int(len(R) * (PW + gap) + gap), 1100); Hh = int(top + PH + 40 + slice_h + 150)
    S = max(W, Hh)                                           # square canvas for qlmanage
    T = [f'<rect width="{S}" height="{S}" fill="white"/>']
    def text(x, y, size, s, fill=INK, anchor="start", weight="normal"):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica, Arial" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(s)}</text>')
    text(gap, 44, 26, "Bass horn: how far can it fall and keep its strength?", weight="bold")
    text(gap, 74, 16, label, fill=INK)
    for i, line in enumerate(["True scale, seen from the front, neck up, bass side left.",
                              "Colour and lines: height of the top above the back, a line every 1 mm, labelled every 5 mm.",
                              "Orange line: the horn's narrow part, sliced below. Red dot: where a knock on the face stresses the wood most.",
                              "Grey dashes: the neck pocket. The body carries on past the straight cut edges."]):
        text(gap, 98 + 20 * i, 15, line, fill=MUTED)
    for n, r in enumerate(R):
        ox = gap + n * (PW + gap); oy = top + 30
        X = lambda x: ox + (x - xs0) * K
        Y = lambda y: oy + (y - ys0) * K                     # most negative y (the neck end) at the top
        m = r["map"]; xs, ys, z = m["xs"], m["ys"], m["z"]; st = m["step"]
        clip = f"clip{n}"
        T.append(f'<clipPath id="{clip}"><polygon points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in r["region"]) + '"/></clipPath>')
        T.append(f'<g clip-path="url(#{clip})">')
        for j, yy in enumerate(ys):
            for i, xx in enumerate(xs):
                if z[j][i] is not None:
                    T.append(f'<rect x="{X(xx - st / 2):.1f}" y="{Y(yy - st / 2):.1f}" width="{st * K + 0.6:.1f}" '
                             f'height="{st * K + 0.6:.1f}" fill="{colour(z[j][i])}"/>')
        zz = [v for row in z for v in row if v is not None]
        for lev in range(int(math.floor(min(zz))) + 1, int(math.ceil(max(zz)))):
            major = lev % 5 == 0
            for (a, b) in contours(xs, ys, z, lev + 1e-6):
                T.append(f'<line x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}" '
                         f'stroke="{"#ffffff" if major else "#ffffff"}" stroke-opacity="{0.95 if major else 0.45}" '
                         f'stroke-width="{1.8 if major else 0.8}"/>')
        T.append("</g>")
        # labels on the 5 mm lines: at the grid point nearest each level along the narrow part's extension
        for lev in range(20, 45, 5):
            best = None
            for j, yy in enumerate(ys):
                for i, xx in enumerate(xs):
                    v = z[j][i]
                    if v is not None and abs(v - lev) < 0.6 and (best is None or yy < best[1]):
                        best = (xx, yy)
            if best: text(X(best[0]), Y(best[1]) + 5, 13, f"{lev}", fill=INK, anchor="middle", weight="bold")
        T.append('<polygon points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in r["region"]) +
                 f'" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        T.append(f'<g clip-path="url(#{clip})"><polyline points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in r["pocket"]) +
                 f'" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="6 4"/></g>')
        (p, q) = r["narrow"]
        T.append(f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{ORANGE}" stroke-width="3"/>')
        al = r["results"]["red alder"]; face = al["face knock (toward the back)"]
        T.append(f'<circle cx="{X(face["at"][0]):.1f}" cy="{Y(face["at"][1]):.1f}" r="5" fill="{RED}" stroke="white" stroke-width="2"/>')
        # heading and verdict
        tl = r["top"]; kind = tl.get("kind")
        head = {"flat": f"Flat horn, {tl.get('t', 0):g} mm", "surface": "Today's starting sheet"}.get(kind, r.get("label", ""))
        if kind == "soap film":
            e = tl["named"]
            head = f"Cutaway side {e['horn_bass_inner']:g}, tip {e['horn_bass_tip']:g}, outer side {e['shoulder_bass']:g}"
        text(ox, oy - 12, 17, head, weight="bold")
        ry = oy + PH + 34
        rat = r.get("ratio", {})
        al_ = r["results"]["red alder"]
        weakest = min([c["F_fail"] for c in al_.values()] + [c["elbow"]["F_fail"] for nm_, c in al_.items() if "elbow" in c and "strap" in nm_])
        ok = weakest >= 981.0                                 # D-115: 100 kg, every case
        text(ox, ry, 16, f"For information: face knock {rat.get('face knock', 0):.2f} x the reference, sideways {rat.get('sideways knock', 0):.2f} x",
             weight="bold" if ok else "normal")
        text(ox, ry + 22, 16, (f"Weakest case breaks at about {weakest / 9.81:.0f} kg: " + ("passes" if ok else "below") + " the 100 kg floor") + f" ({MESH_NAME.get(r['mesh']['key'], r['mesh']['key'])})",
             fill="#008a17" if ok else RED, weight="bold")
        # the slice across the narrow part, true scale
        prof = r["across_narrow"]; L = math.dist(p, q)
        sy = ry + 72; base = sy + 44 * K
        pts = [(ox + L * K * i / (len(prof) - 1), base - prof[i][2] * K) for i in range(len(prof))]
        T.append(f'<polygon points="{ox:.1f},{base:.1f} ' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) +
                 f' {ox + L * K:.1f},{base:.1f}" fill="#e8d3b0" stroke="{INK}" stroke-width="1.4"/>')
        T.append(f'<line x1="{ox:.1f}" y1="{base - 44 * K:.1f}" x2="{ox + L * K:.1f}" y2="{base - 44 * K:.1f}" stroke="{GRID}" stroke-dasharray="4 4"/>')
        text(ox, base + 18, 13, f"left end, cutaway side: {prof[0][2]:.1f} mm", fill=MUTED)
        text(ox, base + 36, 13, f"right end, outer side: {prof[-1][2]:.1f} mm", fill=MUTED)
        text(ox + L * K + 8, base - 44 * K + 5, 13, "44 mm (the top)", fill=MUTED)
        text(ox, sy - 22, 14, f"Slice across the narrow part ({L:.0f} mm long), true scale", fill=MUTED)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(S), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
