"""s04_outline_sync.py: bring LAYOUT_outline in line with design.json, in place (P7 step 3, D-104).
The outline is an exact copy of the drawing: a fixed spline. This swaps in the curve from outline-nurbs.json with
`SketchFixedSpline.replaceGeometry`, which keeps the spline's identity, so the profile, the blank and later features
(round-overs) follow [tested 2026-12-14, T16]. It also moves the outline's named points (attribute fusion-luthier/name)
to their spots in outline-nurbs.json. Run tools/outline/hobby.py nurbs first; the script refuses a stale file.
Safe to re-run. Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s04_sync.json"""
import adsk.core, adsk.fusion, json, math, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
OUTLINE = os.path.join(PROJECT, "design", "outline")
H = adsk.fusion.FeatureHealthStates
P3 = adsk.core.Point3D.create

def features(tl):
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back")
    sk = design.rootComponent.sketches.itemByName("LAYOUT_outline")
    if sk is None: raise RuntimeError("LAYOUT_outline missing: run s04_layout.py first")
    if sk.sketchCurves.sketchFixedSplines.count != 1: raise RuntimeError("LAYOUT_outline isn't the exact copy (D-104): rebuild S4")
    sp = sk.sketchCurves.sketchFixedSplines.item(0)
    src, nbf = os.path.join(OUTLINE, "design.json"), os.path.join(OUTLINE, "outline-nurbs.json")
    if os.path.getmtime(nbf) < os.path.getmtime(src): raise RuntimeError("outline-nurbs.json is stale: run tools/outline/hobby.py nurbs")
    nb = json.load(open(nbf))
    crv = adsk.core.NurbsCurve3D.createNonRational([P3(x / 10, y / 10, 0) for x, y in nb["points_mm"]], nb["degree"], nb["knots"], False)
    ev = sp.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    _, before = ev.getPointsAtParameters([t0 + (t1 - t0) * k / 4000 for k in range(4000)])
    if not sp.replaceGeometry(crv): raise RuntimeError("replaceGeometry failed")
    moved = {}
    for q in sk.sketchPoints:
        a = q.attributes.itemByName("fusion-luthier", "name")
        if a is None: continue
        x, y = nb["named_mm"][a.value]
        d = math.hypot(q.geometry.x * 10 - x, q.geometry.y * 10 - y)
        if d > 0.001:
            q.isFixed = False; q.move(adsk.core.Vector3D.create(x / 10 - q.geometry.x, y / 10 - q.geometry.y, 0)); q.isFixed = True
        moved[a.value] = round(d, 3)
    design.computeAll()
    ev = sp.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    _, after = ev.getPointsAtParameters([t0 + (t1 - t0) * k / 4000 for k in range(4000)])
    shift = max(min(p.distanceTo(q) for q in after[::4]) for p in before[::20]) * 10
    sample = [(round(p.x * 10, 3), round(p.y * 10, 3)) for p in after[::4]]
    with open(os.path.join(PROJECT, "fusion", "state", "s04_outline_sample.json"), "w") as f: json.dump(sample, f)
    out = {"stage": "s04 outline sync", "max_edge_move_mm": round(shift, 3), "named_points_moved_mm": moved,
           "profiles": sk.profiles.count, "unhealthy": unhealthy(tl)}
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", "s04_sync.json"), "w") as f: f.write(txt)
    print(txt)
