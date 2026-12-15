"""s08b_crease_blend.py: stage S8, the blend on the crease edge (`dome-crease-edges.md`, S8 step 6; option L10, D-117):
one variable-radius fillet along the crease, crisp at the arm, widening down the waist (RADII at POSITIONS, 0 at the
arm). Finds the crease edge(s) on "Body blank" by position: every point sampled on the edge within TOL mm (in plan) of
the crease (`design/dome/<NAME>.json`) and on the top. Orders the chain from the arm. TRIAL = True rolls back.
Report: <project>/fusion/state/s08b.json"""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME, COMP, BODY, NAME = "offset-fly", "Body", "Body blank", "crease_L10"
POSITIONS, RADII = [0.0, 0.23, 0.36, 1.0], [2.0, 6.0, 6.0, 40.0]       # mm; L10's blend, positions on the 282 mm edge (the crease is 185 of it)
TOL = 3.0
END_TRY = [40.0, 25.0, 15.0, 10.0, 6.0]
TRIAL = True
def mm(v): return v * 0.1
H = adsk.fusion.FeatureHealthStates

def run(_context: str):
    app = adsk.core.Application.get(); design = adsk.fusion.Design.cast(app.activeProduct); doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError("wrong document")
    if design.activeEditObject != design.rootComponent: raise RuntimeError("something is open for editing")
    comp = next(c for c in design.allComponents if c.name == COMP)
    if comp.features.combineFeatures.count != 1: raise RuntimeError("S8's cut isn't there (or more than one Combine)")
    body = comp.bRepBodies.itemByName(BODY)
    cr = [(x * 0.1, -y * 0.1) for x, y in json.load(open(os.path.join(PROJECT, "design", "dome", NAME + ".json")))["crease"]]   # cm, Fusion frame
    def dist(p):                                           # plan distance to the crease polyline, cm
        best = 1e9
        for (ax, ay), (bx, by) in zip(cr, cr[1:]):
            vx, vy = bx - ax, by - ay; t = max(0, min(1, ((p.x - ax) * vx + (p.y - ay) * vy) / (vx * vx + vy * vy)))
            best = min(best, math.hypot(p.x - ax - t * vx, p.y - ay - t * vy))
        return best
    picked = []
    for e in body.edges:
        ev = e.evaluator; _, t0, t1 = ev.getParameterExtents()
        pts = []
        for k in range(7):
            try:
                ok, p = ev.getPointAtParameter(t0 + (t1 - t0) * (0.02 + 0.96 * k / 6))
                if ok: pts.append(p)
            except Exception:
                pass
        near = sum(dist(p) < mm(TOL) and mm(22) < p.z < mm(44.5) for p in pts)
        if near >= 3 and e.length > mm(50): picked.append(e)     # the crease edge runs on past the line's end, where the tool fades
    if not picked: raise RuntimeError("no crease edge found")
    start = adsk.core.Point3D.create(*cr[0], 0)
    def d0(e): return min(math.hypot(v.geometry.x - start.x, v.geometry.y - start.y) for v in (e.startVertex, e.endVertex))
    picked.sort(key=d0)
    edges = adsk.core.ObjectCollection.create()
    for e in picked: edges.add(e)
    first = picked[0]; sv = first.startVertex.geometry; ev_ = first.endVertex.geometry
    forward = math.hypot(sv.x - start.x, sv.y - start.y) <= math.hypot(ev_.x - start.x, ev_.y - start.y)
    pos, rad = (POSITIONS, RADII) if forward else ([1 - p for p in POSITIONS][::-1], RADII[::-1])
    tl = design.timeline; n0 = tl.count
    V = adsk.core.ValueInput.createByReal; ff = None; tried = []
    for end_r in END_TRY:                                   # the widest end the fillet will build, from RADII[-1] down
        r_ = list(rad); r_[-1 if forward else 0] = end_r
        fi = comp.features.filletFeatures.createInput()
        fi.addVariableRadiusEdgeSet(edges, V(mm(r_[0])), V(mm(r_[-1])), [V(p) for p in pos[1:-1]], [V(mm(r)) for r in r_[1:-1]])
        try:
            ff = comp.features.filletFeatures.add(fi); ff.name = "S8 crease blend"; tried.append((end_r, "ok")); break
        except Exception as ex:
            tried.append((end_r, str(ex)[:60]))
    if ff is None: raise RuntimeError(f"no end radius built: {tried}")
    out = {"stage": "s08b crease blend", "trial": TRIAL, "edges": len(picked), "length_mm": round(sum(e.length for e in picked) * 10, 1),
           "forward": forward, "tried": tried, "health": int(ff.healthState), "message": ff.errorOrWarningMessage, "timeline": tl.count, "radii_mm": RADII, "positions": POSITIONS}
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", "s08b.json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose")
