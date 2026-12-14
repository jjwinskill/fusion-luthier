"""ring_tune.py (runs in Fusion, rolls itself back): tune tangent-handle lengths on the model's own LAYOUT_outline, in
place, so the spline bends like body-profile.dxf around the WHOLE ring, not just near the point being tuned.
Each try is scored on the whole outline, in this order:
  1. the largest gap to the drawing, above GAP_MAX (D-044's outline_tol);
  2. bending-direction changes with no drawing change within MATCH_MM, plus drawing changes Fusion misses;
  3. how much tighter than the drawing the tightest spots are (Fusion radius / drawing radius, below RATIO);
  4. the largest gap.
Coordinate descent over FACTORS on the handle lengths of TUNE (and DIRS for points whose direction is a fitting knob),
starting from fusion-handles.json. Progress is saved to fit-work/ring_tune.json after each point, so a rerun carries on;
delete that file to start again. Reads fit-work/drawing_ref.json (the drawing's points, curvature and bends; made by drawing_ref.py).
Added 13 Dec 2026 at S5: the per-region tuner (corner_tune.py) fixed corners inside its boxes and kinked the spline
just outside them (A3). Frames: Fusion X = x, Fusion Y = -y."""
import adsk.core, adsk.fusion, json, math, os, time, bisect

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
OUT = os.path.join(OUTLINE, "fit-work", "ring_tune.json")
GAP_MAX, MATCH_MM, RATIO, BUDGET_S, N = 0.85, 10.0, 0.8, 36, 6000
FACTORS = [0.5, 0.7, 0.85, 1.0, 1.2, 1.45]
TUNE = ["horn_bass_inner", "fit_2", "detail_1", "horn_bass_tip", "fit_3", "pt_1", "fit_4", "shoulder_bass", "fit_13",
        "fit_5", "fit_14", "fit_15", "waist_bass", "pt_2", "fit_10", "fit_22", "shoulder_treble", "fit_23"]
DIRS = {"fit_22": [-66.4, -64.4, -62.4]}          # fit_22's direction is a fitting knob (S4 turned it 4 degrees)
ROUNDS = 2

def run(_context: str):
    t0 = time.time()
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != 'offset-fly': raise RuntimeError('wrong doc')
    d = json.load(open(os.path.join(OUTLINE, "design.json")))
    hl = json.load(open(os.path.join(OUTLINE, "fusion-handles.json")))["handle_mm"]
    ref = json.load(open(os.path.join(OUTLINE, "fit-work", "drawing_ref.json")))
    prog = json.load(open(OUT)) if os.path.exists(OUT) else {"fac": {}, "dir": {}, "done": [], "log": []}
    pts = []
    for n, p in d["landmarks"].items():
        pts.append([n, p["x"], p["y"], p["dir"]])
        pts += [[e["name"], e["x"], e["y"], e["dir"]] for e in d["extra"] if e["after"] == n]
    ups = design.userParameters
    pts.append(["floor_apex", ups.itemByName("tongue_apex_x").value * 10, ups.itemByName("tongue_tip_y").value * 10, 180.0])
    idx = {p[0]: i for i, p in enumerate(pts)}
    for n, th in prog["dir"].items(): pts[idx[n]][3] = th
    sk = design.rootComponent.sketches.itemByName("LAYOUT_outline")
    sp = sk.sketchCurves.sketchFittedSplines.item(0)
    if sp.fitPoints.count != len(pts): raise RuntimeError("fit point count differs from design.json")
    next(g for g in design.timeline.timelineGroups if g.name == "s04 layout").rollTo(False)   # nothing downstream recomputes
    hs = [sp.getTangentHandle(sp.fitPoints.item(i)) for i in range(len(pts))]
    fac = dict(prog["fac"])
    for n in TUNE:
        for q in (hs[idx[n]].startSketchPoint, hs[idx[n]].endSketchPoint): q.isFixed = False
    def setL(name):
        i = idx[name]; g0 = sp.fitPoints.item(i).geometry; a = hs[i].startSketchPoint
        thf = math.radians(-pts[i][3]); l = hl[name] * fac.get(name, 1.0) / 10
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * l / 2 - a.geometry.x,
                                         g0.y - math.sin(thf) * l / 2 - a.geometry.y, 0))
    for n in TUNE: setL(n)

    DP, DK, DI = [tuple(p) for p in ref["pts"]], ref["k"], [tuple(p) for p in ref["inflections"]]
    order = sorted(range(len(DP)), key=lambda i: DP[i][0]); DX = [DP[i][0] for i in order]
    def nearest_d(p, w=2.0):                       # index of the nearest drawing point
        while True:
            lo = bisect.bisect_left(DX, p[0] - w); hi = bisect.bisect_right(DX, p[0] + w)
            best, bi = 1e18, -1
            for j in order[lo:hi]:
                q = DP[j]; dd = (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2
                if dd < best: best, bi = dd, j
            if best <= w * w or w > 600: return bi, math.sqrt(best)
            w *= 2
    def measure():
        ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
        ts = [p0 + (p1 - p0) * k / N for k in range(N)]
        _, P = ev.getPointsAtParameters(ts); _, D1 = ev.getFirstDerivatives(ts); _, D2 = ev.getSecondDerivatives(ts)
        S = []
        for q, a, b in zip(P, D1, D2):
            s1 = math.hypot(a.x, a.y)
            S.append((q.x * 10, q.y * 10, (a.x * b.y - a.y * b.x) / s1 ** 3 / 10 if s1 else 0.0))
        sg = [(i, 1 if s[2] > 0 else -1) for i, s in enumerate(S) if abs(s[2]) > 1 / 3000]
        FI = [S[sg[j][0]][:2] for j in range(len(sg)) if sg[j][1] != sg[j - 1][1]]
        extra = sum(1 for f in FI if min(math.dist(f, q) for q in DI) > MATCH_MM)
        missing = sum(1 for q in DI if not FI or min(math.dist(f, q) for f in FI) > MATCH_MM)
        pen = 0.0                                  # tight spots: local curvature peaks tighter than 30 mm
        for i in range(N):
            k = abs(S[i][2])
            if k > 1 / 30 and k >= abs(S[i - 1][2]) and k > abs(S[(i + 1) % N][2]):
                j, _ = nearest_d(S[i][:2])
                kd = max(abs(DK[(j + m) % len(DK)]) for m in range(-8, 9))
                ratio = (1 / k) / (1 / kd) if kd else 99
                if ratio < RATIO: pen += RATIO - ratio
        gap = max(nearest_d(S[i][:2])[1] for i in range(0, N, 2))
        SX = sorted(S[::2]); sx = [s[0] for s in SX]
        def nearest_s(p, w=2.0):
            while True:
                lo = bisect.bisect_left(sx, p[0] - w); hi = bisect.bisect_right(sx, p[0] + w)
                best = min(((s[0] - p[0]) ** 2 + (s[1] - p[1]) ** 2 for s in SX[lo:hi]), default=1e18)
                if best <= w * w or w > 600: return math.sqrt(best)
                w *= 2
        gap = max(gap, max(nearest_s(p) for p in DP[::2]))
        return {"gap": round(gap, 3), "extra": extra, "missing": missing, "tight": round(pen, 3), "bends": len(FI),
                "min_r": round(1 / max(abs(s[2]) for s in S), 2)}
    def cost(m): return (round(max(0.0, m["gap"] - GAP_MAX), 3), m["extra"] + m["missing"], m["tight"], m["gap"])

    cur = measure()
    if not prog["log"]: prog["log"].append({"start": cur})
    best = cost(cur)
    queue = [(r, n) for r in range(ROUNDS) for n in TUNE]
    for r, n in queue:
        key = f"{r}:{n}"
        if key in prog["done"]: continue
        if time.time() - t0 > BUDGET_S: break
        keep_f, keep_d = fac.get(n, 1.0), pts[idx[n]][3]
        for th in DIRS.get(n, [keep_d]):
            pts[idx[n]][3] = th
            for f in FACTORS:
                fac[n] = (keep_f * f) if r else f
                setL(n); m = measure(); c = cost(m)
                if c < best: best, cur, keep_f, keep_d = c, m, fac[n], th
        fac[n], pts[idx[n]][3] = keep_f, keep_d; setL(n)
        if n in DIRS: prog["dir"][n] = keep_d
        prog["fac"] = {k: round(v, 4) for k, v in fac.items()}
        prog["done"].append(key); prog["log"].append({key: cur})
        json.dump(prog, open(OUT, "w"), indent=1)
    print(json.dumps({"done": len(prog["done"]), "of": len(queue), "now": cur, "start": prog["log"][0]["start"]}))
    raise RuntimeError("ring tune: rolled back on purpose")
