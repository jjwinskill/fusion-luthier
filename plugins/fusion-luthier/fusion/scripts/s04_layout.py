"""s04_layout.py: the first layout sketches at the root (P34 step 4). Run once.
- LAYOUT_centre_scale: the centreline from the scale point to the nut (`scale`) and the stud line (`stud_y`, `stud_sp`),
  construction lines, dimensioned by parameter.
- LAYOUT_outline: the drawing's own curve, exactly (D-104): one fixed spline built from
  design/outline/outline-nurbs.json (written from design.json by tools/outline/hobby.py: 18 cubic pieces, the floor
  arc included), plus fixed, named sketch points (attribute fusion-luthier/name) where other sketches start from the
  outline (NAMED). Edit it in place with s04_outline_sync.py (replaceGeometry keeps downstream references [A3, T16]).
  Fusion frame: X = x, Y = -y.
The other layout sketches (neck joint, pickups, controls, trem, crease) are s04b.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s04.json"""
import adsk.core, adsk.fusion, json, math, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")  # Fusion's Python doesn't know the repo
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s04 layout", None
OUTLINE = os.path.join(PROJECT, "design", "outline")
def V(expr): return adsk.core.ValueInput.createByString(expr)
P3 = adsk.core.Point3D.create
H = adsk.fusion.FeatureHealthStates
DIM = adsk.fusion.DimensionOrientations

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:  # groups can't nest, so one level is enough
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5), so test its features
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

NAMED = ("fit_14",)                            # named points other sketches use: the crease starts at fit_14 (s04b)

def outline_curve():
    """The exact outline from outline-nurbs.json, refusing a file older than design.json (regenerate it first)."""
    src, nbf = os.path.join(OUTLINE, "design.json"), os.path.join(OUTLINE, "outline-nurbs.json")
    if os.path.getmtime(nbf) < os.path.getmtime(src):
        raise RuntimeError("outline-nurbs.json is older than design.json: run tools/outline/hobby.py nurbs")
    nb = json.load(open(nbf))
    pts = [P3(x / 10, y / 10, 0) for x, y in nb["points_mm"]]
    c = adsk.core.NurbsCurve3D.createNonRational(pts, nb["degree"], nb["knots"], False)
    if c is None: raise RuntimeError("outline-nurbs.json doesn't make a valid curve")
    return c, nb

def bends(sp, n=6000):
    """(bends, tightest radius mm) of a sketch curve, from Fusion's exact derivatives [A3]."""
    ev = sp.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    ts = [t0 + (t1 - t0) * k / n for k in range(n)]
    _, d1 = ev.getFirstDerivatives(ts); _, d2 = ev.getSecondDerivatives(ts)
    sg, kmax = [], 0.0
    for a, b in zip(d1, d2):
        sp_ = math.hypot(a.x, a.y)
        k = (a.x * b.y - a.y * b.x) / sp_ ** 3 / 10 if sp_ else 0.0
        kmax = max(kmax, abs(k))
        if abs(k) > 1 / 3000: sg.append(1 if k > 0 else -1)
    return sum(1 for j in range(len(sg)) if sg[j] != sg[j - 1]), round(1 / kmax, 2)

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument                    # the document guard: saved, and named fusion_doc
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    comp = design.rootComponent
    start, out = tl.count, {"stage": STAGE}
    for n in ("LAYOUT_centre_scale", "LAYOUT_outline"):
        if comp.sketches.itemByName(n): raise RuntimeError(f"{n!r} already exists; S4 runs once")
    ups = design.userParameters
    for n in ("scale", "stud_y", "stud_sp"):
        if ups.itemByName(n) is None: raise RuntimeError(f"{n} missing: run S1 first")

    # --- LAYOUT_centre_scale ---
    sk = comp.sketches.add(comp.xYConstructionPlane); sk.name = "LAYOUT_centre_scale"
    lines, gc, dims = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions
    o = sk.originPoint
    scale = ups.itemByName("scale").value
    centre = lines.addByTwoPoints(o, P3(0, scale, 0)); centre.isConstruction = True
    gc.addVertical(centre)
    dims.addDistanceDimension(o, centre.endSketchPoint, DIM.VerticalDimensionOrientation, P3(-3, scale / 2, 0)).parameter.expression = "scale"
    sy, ss = -ups.itemByName("stud_y").value, ups.itemByName("stud_sp").value
    stud = lines.addByTwoPoints(P3(-ss / 2, sy, 0), P3(ss / 2, sy, 0)); stud.isConstruction = True
    gc.addHorizontal(stud)
    gc.addSymmetry(stud.startSketchPoint, stud.endSketchPoint, centre)
    dims.addDistanceDimension(stud.startSketchPoint, stud.endSketchPoint, DIM.HorizontalDimensionOrientation, P3(0, sy - 1.5, 0)).parameter.expression = "stud_sp"
    dims.addDistanceDimension(o, stud.startSketchPoint, DIM.VerticalDimensionOrientation, P3(-ss / 2 - 2, sy / 2, 0)).parameter.expression = "-stud_y"
    out["centre_scale"] = {"nut_y_mm": round(centre.endSketchPoint.geometry.y * 10, 3), "stud_line_y_mm": round(stud.startSketchPoint.geometry.y * 10, 3),
                           "stud_sp_mm": round((stud.endSketchPoint.geometry.x - stud.startSketchPoint.geometry.x) * 10, 3),
                           "fully_constrained": all(e.isFullyConstrained for e in (centre, stud))}

    # --- LAYOUT_outline: the drawing's curve, exactly (D-104) ---
    crv, nb = outline_curve()
    sk2 = comp.sketches.add(comp.xYConstructionPlane); sk2.name = "LAYOUT_outline"
    sp = sk2.sketchCurves.sketchFixedSplines.addByNurbsCurve(crv)
    ev = sp.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    _, S = ev.getPointsAtParameters([t0 + (t1 - t0) * k / 20000 for k in range(20000)])
    named = {}
    for name in NAMED:
        x, y = nb["named_mm"][name]
        q = sk2.sketchPoints.add(P3(x / 10, y / 10, 0)); q.isFixed = True
        q.attributes.add("fusion-luthier", "name", name)
        named[name] = round(min(q.geometry.distanceTo(p) for p in S) * 10, 4)      # mm off the curve
    nbends, rmin = bends(sp)
    out["outline"] = {"kind": "fixed spline (exact)", "control_points": len(nb["points_mm"]), "profiles": sk2.profiles.count,
                      "area_cm2": round(sk2.profiles.item(0).areaProperties().area, 3) if sk2.profiles.count else None,
                      "bends": nbends, "tightest_r_mm": rmin, "named_off_curve_mm": named,
                      "fully_constrained": sp.isFullyConstrained and all(p.isFullyConstrained for p in sk2.sketchPoints if p.attributes.itemByName("fusion-luthier", "name"))}
    if sk2.profiles.count != 1: raise RuntimeError(f"LAYOUT_outline has {sk2.profiles.count} profiles, expected one")
    sample = [(round(S[k].x * 10, 3), round(S[k].y * 10, 3)) for k in range(0, 20000, 20)]
    with open(os.path.join(PROJECT, "fusion", "state", "s04_outline_sample.json"), "w") as f: json.dump(sample, f)

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end > start:                             # a group needs at least 2 features [tested 2026-12-13, A3]
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
