"""wiggle_probe.py (runs in Fusion, rolls itself back): rebuild the outline spline from design.json and
fusion-handles.json, then try scale factors on the handle lengths of TUNE, and report for each try the curvature sign
changes and the largest gap to body-profile.dxf inside REGION (Fusion frame, mm). Used 13 Dec 2026 to remove a
small wiggle near fit_22 on the treble horn."""
import adsk.core, adsk.fusion, json, math, os, itertools

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
TUNE = ["fit_22", "shoulder_treble"]
FACTORS = [0.6, 0.8, 1.0, 1.25, 1.5]
REGION = (125, 160, 185, 245)          # x0, x1, y0, y1 in mm, Fusion frame

def dxf_region():
    L = open(os.path.join(OUTLINE, "body-profile.dxf")).read().splitlines()
    P = [(L[i].strip(), L[i + 1].strip()) for i in range(0, len(L) - 1, 2)]
    k = next(i for i, (c, v) in enumerate(P) if c == '0' and v == 'LWPOLYLINE')
    xs, ys = [], []
    for c, v in P[k:]:
        if c == '0' and v == 'ENDSEC': break
        if c == '10': xs.append(float(v))
        if c == '20': ys.append(float(v))
    x0, x1, y0, y1 = REGION
    return [(x, y) for x, y in zip(xs, ys) if x0 <= x <= x1 and y0 <= y <= y1]

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != 'offset-fly': raise RuntimeError('wrong doc')
    d = json.load(open(os.path.join(OUTLINE, "design.json")))
    hl = json.load(open(os.path.join(OUTLINE, "fusion-handles.json")))["handle_mm"]
    pts = []
    for n, p in d["landmarks"].items():
        pts.append((n, p["x"], p["y"], p["dir"]))
        pts += [(e["name"], e["x"], e["y"], e["dir"]) for e in d["extra"] if e["after"] == n]
    ups = design.userParameters
    pts.append(("floor_apex", ups.itemByName("tongue_apex_x").value * 10, ups.itemByName("tongue_tip_y").value * 10, 180.0))
    root = design.rootComponent
    sk = root.sketches.add(root.xYConstructionPlane)
    coll = adsk.core.ObjectCollection.create()
    for n, x, y, th in pts: coll.add(adsk.core.Point3D.create(x / 10, -y / 10, 0))
    sp = sk.sketchCurves.sketchFittedSplines.add(coll); sp.isClosed = True
    hs = [sp.activateTangentHandle(sp.fitPoints.item(i)) for i in range(len(pts))]
    def setL(i, Lmm, ddir=0.0):
        g0 = sp.fitPoints.item(i).geometry; a = hs[i].startSketchPoint
        thf = math.radians(-(pts[i][3] + ddir)); l = Lmm / 10
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * l / 2 - a.geometry.x, g0.y - math.sin(thf) * l / 2 - a.geometry.y, 0))
    for i, p in enumerate(pts): setL(i, hl[p[0]])
    D = dxf_region(); x0, x1, y0, y1 = REGION
    idx = {p[0]: i for i, p in enumerate(pts)}
    def measure():
        ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
        R, sg = [], []
        for k in range(4000):
            t = p0 + (p1 - p0) * k / 4000
            q = ev.getPointAtParameter(t)[1]; x, y = q.x * 10, q.y * 10
            if not (x0 <= x <= x1 and y0 <= y <= y1): continue
            R.append((x, y))
            d1 = ev.getFirstDerivative(t)[1]; d2 = ev.getSecondDerivative(t)[1]
            sp1 = math.hypot(d1.x, d1.y)
            kap = (d1.x * d2.y - d1.y * d2.x) / sp1 ** 3 / 10 if sp1 else 0   # signed curvature, 1/mm (exact, from derivatives)
            if abs(kap) > 1 / 3000: sg.append(1 if kap > 0 else -1)
        flips = sum(1 for i in range(1, len(sg)) if sg[i] != sg[i - 1])
        gap = max(min(math.dist(p, q) for q in R) for p in D) if R and D else 99
        return flips, round(gap, 3)
    out = {}
    def dump(key):
        ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
        out[key] = [(round(q.x * 10, 3), round(q.y * 10, 3)) for q in [ev.getPointAtParameter(p0 + (p1 - p0) * k / 3000)[1] for k in range(3000)]]
    dump("base")
    n22 = idx["fit_22"]
    for f in (0.6, 0.8, 1.0, 1.25, 1.5):
        for dd in (-8.0, -4.0, 4.0, 8.0):
            setL(n22, hl["fit_22"] * f, dd)
            dump(json.dumps({"fit_22": f, "ddir": dd}))
    json.dump(out, open(os.path.join(OUTLINE, "fit-work", "wiggle_trials.json"), "w"))
    print("variants dumped:", len(out))
    raise RuntimeError("wiggle probe: rolled back on purpose")
