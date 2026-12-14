"""drawing_ref.py (runs outside Fusion): read body-profile.dxf and write fit-work/drawing_ref.json, the drawing's points
(Fusion frame, mm), its curvature at each point (3-point circle 16 samples apart, about 3.7 mm; 1/mm, Fusion-frame sign)
and its bends (where the curvature changes sign, ignoring stretches straighter than 1 m). ring_tune.py reads it; compare
fusion/checks/edge_radii.py's output against it (P34 step 5). Rerun after any outline edit. Added 13 Dec 2026 (A3)."""
import json, math, os

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
HALF, STRAIGHT_R = 8, 1000.0

def main():
    L = open(os.path.join(OUTLINE, "body-profile.dxf")).read().splitlines()
    P = [(L[i].strip(), L[i + 1].strip()) for i in range(0, len(L) - 1, 2)]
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
    n = len(D)
    def circ(a, b, c):
        ab, bc, ac = math.dist(a, b), math.dist(b, c), math.dist(a, c)
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        return 2 * cr / (ab * bc * ac) if ab * bc * ac else 0
    K = [circ(D[(i - HALF) % n], D[i], D[(i + HALF) % n]) for i in range(n)]
    sg = [(i, 1 if K[i] > 0 else -1) for i in range(n) if abs(K[i]) > 1 / STRAIGHT_R]
    infl = [D[sg[j][0]] for j in range(len(sg)) if sg[j][1] != sg[j - 1][1]]
    out = {"about": __doc__.split("\n")[0], "pts": [(round(x, 3), round(y, 3)) for x, y in D],
           "k": [round(v, 6) for v in K], "inflections": [(round(x, 2), round(y, 2)) for x, y in infl]}
    json.dump(out, open(os.path.join(OUTLINE, "fit-work", "drawing_ref.json"), "w"))
    print(f"{n} points, {len(infl)} bends")

if __name__ == "__main__":
    main()
