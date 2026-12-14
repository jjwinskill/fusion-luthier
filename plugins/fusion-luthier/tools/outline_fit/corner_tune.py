"""corner_tune.py (runs in Fusion, rolls itself back): rebuild the outline spline from design.json and
fusion-handles.json (in place, on LAYOUT_outline, timeline rolled to just after its group), then, region by region, tune the tangent-handle lengths of the points named in REGIONS so the
spline bends like body-profile.dxf there: no extra changes of bending direction, its tightest radius no tighter than
the drawing's (TARGET_R), and the gap to the drawing within GAP_MAX. Coordinate descent over FACTORS; progress is
saved to fit-work/corner_tune.json after each region, so a rerun carries on. Added 13 Dec 2026 at S5, when the blank's
curvature combs showed the shoulders sharper than the drawing (A3). Frames: Fusion X = x, Fusion Y = -y; boxes below
are Fusion frame, mm."""
import adsk.core, adsk.fusion, json, math, os, time

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
OUT = os.path.join(OUTLINE, "fit-work", "corner_tune.json")
GAP_MAX, BUDGET_S, N = 0.85, 28, 8000
FACTORS = [0.4, 0.55, 0.7, 0.85, 1.0, 1.2, 1.45]
INSERT = {}   # new named points not yet in the model: name: (x, y, dir, after), design frame; inserted in place.
              # Tried 13 Dec: "fit_26": (149.16, -233.67, -135.1, "shoulder_treble"), halfway round the treble
              # shoulder's corner; it didn't remove the ripple there (A3).
REGIONS = {   # name: (points to tune, box x0 x1 y0 y1 in Fusion mm, drawing's tightest radius mm, drawing's flips)
    "shoulder_bass":   (["fit_4", "shoulder_bass", "fit_13", "fit_5"], (-152, -128, 218, 252), 9.0, 0),
    "shoulder_treble": (["fit_10", "fit_22", "shoulder_treble", "fit_23"], (136, 160, 208, 246), 2.9, 0),
    "horn_bass_tip":   (["horn_bass_tip", "fit_3", "pt_1", "fit_4"], (-112, -84, 318, 336), 5.0, 0),
    "horn_bass_inner": (["horn_bass_inner", "fit_2", "detail_1", "horn_bass_tip"], (-100, -82, 248, 272), 13.5, 0),
}

def dxf_all():
    L = open(os.path.join(OUTLINE, "body-profile.dxf")).read().splitlines()
    P = [(L[i].strip(), L[i + 1].strip()) for i in range(0, len(L) - 1, 2)]
    k = next(i for i, (c, v) in enumerate(P) if c == '0' and v == 'LWPOLYLINE')
    xs, ys = [], []
    for c, v in P[k:]:
        if c == '0' and v == 'ENDSEC': break
        if c == '10': xs.append(float(v))
        if c == '20': ys.append(float(v))
    return list(zip(xs, ys))

def inbox(p, b, pad=0.0):
    return b[0] - pad <= p[0] <= b[1] + pad and b[2] - pad <= p[1] <= b[3] + pad

def run(_context: str):
    t_start = time.time()
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != 'offset-fly': raise RuntimeError('wrong doc')
    d = json.load(open(os.path.join(OUTLINE, "design.json")))
    hl = json.load(open(os.path.join(OUTLINE, "fusion-handles.json")))["handle_mm"]
    prog = json.load(open(OUT)) if os.path.exists(OUT) else {"factors": {}, "regions": {}}
    pts = []
    for n, p in d["landmarks"].items():
        pts.append((n, p["x"], p["y"], p["dir"]))
        pts += [(e["name"], e["x"], e["y"], e["dir"]) for e in d["extra"] if e["after"] == n]
    names_now = [p[0] for p in pts]
    new = [n for n in INSERT if n not in names_now]
    for n in new:
        x, y, th, after = INSERT[n]
        pts.insert(names_now.index(after) + 1, (n, x, y, th)); names_now = [p[0] for p in pts]
    ups = design.userParameters
    pts.append(("floor_apex", ups.itemByName("tongue_apex_x").value * 10, ups.itemByName("tongue_tip_y").value * 10, 180.0))
    idx = {p[0]: i for i, p in enumerate(pts)}
    sk = design.rootComponent.sketches.itemByName("LAYOUT_outline")   # tune the model's own spline, in place:
    sp = sk.sketchCurves.sketchFittedSplines.item(0)                   # rebuilding it costs about 70 s [A3]
    if sp.fitPoints.count != len(pts) - len(new): raise RuntimeError("fit point count differs from design.json")
    grp = next(g for g in design.timeline.timelineGroups if g.name == "s04 layout")
    grp.rollTo(False)                          # marker after the outline's group (a sketch inside a collapsed group
                                               # refuses rollTo, "Associated feature is invalid" [A3]): nothing
                                               # downstream recomputes per try
    for n in new:                              # add the point where the spline passes nearest, then put it exactly
        i = idx[n]; want = adsk.core.Point3D.create(pts[i][1] / 10, -pts[i][2] / 10, 0)
        ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
        ts = [p0 + (p1 - p0) * k / 20000 for k in range(20000)]
        _, Q = ev.getPointsAtParameters(ts)
        t_best = ts[min(range(len(Q)), key=lambda k: Q[k].distanceTo(want))]
        fp = sp.addFitPoint(t_best)
        got = sp.fitPoints.item(i)
        if got.geometry.distanceTo(want) > 0.1: raise RuntimeError(f"{n}: inserted at the wrong index")
        got.move(adsk.core.Vector3D.create(want.x - got.geometry.x, want.y - got.geometry.y, 0))
        sp.activateTangentHandle(got)
        hl[n] = (hl[pts[i - 1][0]] + hl[pts[i + 1][0]]) / 2      # start between its neighbours' lengths
    hs = [sp.getTangentHandle(sp.fitPoints.item(i)) for i in range(len(pts))]
    fac = dict(prog["factors"])
    for rn, (names, *_r) in REGIONS.items():
        for n in names:
            for q in (hs[idx[n]].startSketchPoint, hs[idx[n]].endSketchPoint): q.isFixed = False
    def setL(name):
        i = idx[name]; g0 = sp.fitPoints.item(i).geometry; a = hs[i].startSketchPoint
        thf = math.radians(-pts[i][3]); l = hl[name] * fac.get(name, 1.0) / 10
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * l / 2 - a.geometry.x,
                                         g0.y - math.sin(thf) * l / 2 - a.geometry.y, 0))
    for n in fac: setL(n)
    for n in new: setL(n)
    D = dxf_all()

    def sample():
        ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
        ts = [p0 + (p1 - p0) * k / N for k in range(N)]
        _, P = ev.getPointsAtParameters(ts)
        _, D1 = ev.getFirstDerivatives(ts)
        _, D2 = ev.getSecondDerivatives(ts)
        S = []
        for q, a, b in zip(P, D1, D2):
            s1 = math.hypot(a.x, a.y)
            S.append((q.x * 10, q.y * 10, (a.x * b.y - a.y * b.x) / s1 ** 3 / 10 if s1 else 0.0))
        return S
    def score(S, box):
        R = [s for s in S if inbox(s, box)]
        if not R: return None
        sg = [1 if s[2] > 0 else -1 for s in R if abs(s[2]) > 1 / 3000]
        flips = sum(1 for i in range(1, len(sg)) if sg[i] != sg[i - 1])
        minr = 1 / max(abs(s[2]) for s in R)
        Db = [p for p in D if inbox(p, box)]
        Rp = [s for s in S if inbox(s, box, 3)]
        g1 = max(min((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 for s in Rp) for p in Db) ** 0.5
        Dp = [p for p in D if inbox(p, box, 3)]
        g2 = max(min((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 for p in Dp) for s in R) ** 0.5
        return {"flips": flips, "min_r": round(minr, 2), "gap": round(max(g1, g2), 3)}
    def cost(m, target_r, target_flips):
        return (max(0, m["flips"] - target_flips), max(0.0, m["gap"] - GAP_MAX),
                -min(m["min_r"] / target_r, 1.0), m["gap"])

    for rname, (names, box, target_r, target_flips) in REGIONS.items():
        if rname in prog["regions"]: continue
        if time.time() - t_start > BUDGET_S: break
        before = score(sample(), box)
        best = cost(before, target_r, target_flips); done = False
        for rnd in range(2):
            for n in names:
                keep = fac.get(n, 1.0)
                for f in FACTORS:
                    if time.time() - t_start > BUDGET_S + 12: break
                    fac[n] = keep * f if rnd else f
                    setL(n)
                    c = cost(score(sample(), box), target_r, target_flips)
                    if c < best: best, keep = c, fac[n]
                fac[n] = keep; setL(n)
        after = score(sample(), box)
        prog["inserted"] = {n: {"index": idx[n], "base_handle_mm": round(hl[n], 3)} for n in new} or prog.get("inserted", {})
        prog["regions"][rname] = {"before": before, "after": after, "target_r": target_r,
                                  "factors": {n: round(fac.get(n, 1.0), 4) for n in names}}
        prog["factors"] = {k: round(v, 4) for k, v in fac.items()}
        json.dump(prog, open(OUT, "w"), indent=1)
    if len(prog["regions"]) == len(REGIONS):   # all regions tuned: dump a dense sample of the whole ring for deviation.py
        S = sample()
        prog["sample"] = [(round(s[0], 3), round(s[1], 3)) for s in S[::2]]
        prog["curv"] = [round(s[2], 6) for s in S[::2]]
        json.dump(prog, open(OUT, "w"))
    print(json.dumps({k: v for k, v in prog["regions"].items()}))
    raise RuntimeError("corner tune: rolled back on purpose")
