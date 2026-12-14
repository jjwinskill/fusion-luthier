"""fit_probe.py (runs in Fusion, rolls itself back): build the outline spline through the named points of
fit-work/design_work.json with their tangent directions, tune each tangent handle's length against body-profile.dxf
for up to BUDGET_S seconds, save the lengths and a 3000-point sample to fit-work/state.json, then raise.
Work in progress for P34 step 4 (A3, 13 Dec 2026)."""
import adsk.core, adsk.fusion, json, math, os, time

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
DESIGN = os.path.join(OUTLINE, "fit-work", "design_work.json")   # working copy; extra fit points are added here first
DXF = os.path.join(OUTLINE, "body-profile.dxf")
STATE = os.path.join(OUTLINE, "fit-work", "state.json")      # best handle lengths so far (mm) and a dense sample, carried between calls
BUDGET_S = 38

def dxf_pts():
    L = open(DXF).read().splitlines(); P = [(L[i].strip(), L[i + 1].strip()) for i in range(0, len(L) - 1, 2)]
    k = next(i for i, (c, v) in enumerate(P) if c == '0' and v == 'LWPOLYLINE')
    xs, ys = [], []
    for c, v in P[k:]:
        if c == '0' and v == 'ENDSEC': break
        if c == '10': xs.append(float(v))
        if c == '20': ys.append(float(v))
    return list(zip(xs, ys))

def run(_context: str):
    t0 = time.time()
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != 'offset-fly': raise RuntimeError('wrong doc')
    d = json.load(open(DESIGN)); lm = d['landmarks']; ex = d['extra']
    pts = []
    for n in lm:
        p = lm[n]; pts.append((n, p['x'], p['y'], p['dir']))
        for e in ex:
            if e['after'] == n: pts.append((e['name'], e['x'], e['y'], e['dir']))
    pts.append(('floor_apex', -10.0, -248.3, 180.0))
    D = dxf_pts()[::6]                                   # about 1040 target points
    root = design.rootComponent
    sk = root.sketches.add(root.xYConstructionPlane)
    coll = adsk.core.ObjectCollection.create()
    for n, x, y, th in pts: coll.add(adsk.core.Point3D.create(x / 10, -y / 10, 0))
    sp = sk.sketchCurves.sketchFittedSplines.add(coll); sp.isClosed = True
    hs, L = [], []
    for i in range(len(pts)):
        h = sp.activateTangentHandle(sp.fitPoints.item(i)); hs.append(h)
        a, b = h.startSketchPoint.geometry, h.endSketchPoint.geometry
        L.append(math.hypot(b.x - a.x, b.y - a.y) * 10)
    if os.path.exists(STATE):
        st = json.load(open(STATE))
        known = dict(zip(st.get('names', []), st.get('L_mm', [])))   # keep tuned lengths by name; new points start at Fusion's default
        L = [known.get(p[0], L[i]) for i, p in enumerate(pts)]
    def setL(i, Lmm):
        g0 = sp.fitPoints.item(i).geometry; a = hs[i].startSketchPoint
        thf = math.radians(-pts[i][3]); l = Lmm / 10
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * l / 2 - a.geometry.x, g0.y - math.sin(thf) * l / 2 - a.geometry.y, 0))
    for i in range(len(pts)): setL(i, L[i])
    def score():
        ev = sp.geometry.evaluator
        ok, p0, p1 = ev.getParameterExtents()
        N = 1500
        S = [ev.getPointAtParameter(p0 + (p1 - p0) * k / N)[1] for k in range(N)]
        S = [(q.x * 10, q.y * 10) for q in S]
        g = {}
        for k in range(N):
            a = S[k]; b = S[(k + 1) % N]
            for cx in range(int(min(a[0], b[0]) // 5) - 1, int(max(a[0], b[0]) // 5) + 2):
                for cy in range(int(min(a[1], b[1]) // 5) - 1, int(max(a[1], b[1]) // 5) + 2):
                    g.setdefault((cx, cy), []).append(k)
        worst, tot = 0.0, 0.0
        for p in D:
            best = 1e9
            for k in g.get((int(p[0] // 5), int(p[1] // 5)), ()):
                a = S[k]; b = S[(k + 1) % N]; dx, dy = b[0] - a[0], b[1] - a[1]; l2 = dx * dx + dy * dy
                t = 0 if l2 == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2))
                dd = math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
                if dd < best: best = dd
            if best == 1e9: best = 10.0                      # farther than a cell: count as 10 mm
            worst = max(worst, best); tot += best
        return worst + 0.2 * tot / len(D), worst, tot / len(D)
    cur, w, m = score()
    start = (round(w, 3), round(m, 3))
    passes = 0
    while time.time() - t0 < BUDGET_S:
        improved = False
        only = set(json.load(open(os.path.join(OUTLINE, "fit-work", "only.json")))) if os.path.exists(os.path.join(OUTLINE, "fit-work", "only.json")) else None
        for i in range(len(pts)):
            if only is not None and pts[i][0] not in only: continue
            for f in (0.7, 0.85, 1.15, 1.35):
                if time.time() - t0 > BUDGET_S: break
                old = L[i]; setL(i, old * f)
                s, w2, m2 = score()
                if s < cur - 1e-4: cur, w, m = s, w2, m2; L[i] = old * f; improved = True
                else: setL(i, old)
        passes += 1
        if not improved: break
    ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
    samp = [(round(q.x * 10, 3), round(q.y * 10, 3)) for q in [ev.getPointAtParameter(p0 + (p1 - p0) * k / 3000)[1] for k in range(3000)]]
    json.dump({'names': [p[0] for p in pts], 'points': [[p[1], -p[2]] for p in pts], 'L_mm': [round(x, 3) for x in L], 'worst': round(w, 3), 'mean': round(m, 3), 'samples': samp}, open(STATE, 'w'))
    print(json.dumps({'start': start, 'now': (round(w, 3), round(m, 3)), 'passes': passes, 'secs': round(time.time() - t0, 1)}))
    raise RuntimeError('optimizer probe: rolled back on purpose')
