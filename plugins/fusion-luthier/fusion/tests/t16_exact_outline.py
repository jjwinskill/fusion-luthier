"""t16_exact_outline.py (rolls itself back): can Fusion hold the drawing's curve exactly, and can it be edited in place?
Builds a fixed spline from <project>/design/outline/outline-nurbs.json (`sketchFixedSplines.addByNurbsCurve`), checks
the profile and the curve's bends, extrudes it 44 mm and rounds its top edge 3 mm, then swaps in OTHER's curve with
`SketchFixedSpline.replaceGeometry` and checks that the extrude and the round-over follow, healthy. Then raises, so
the model is unchanged. For D-104 (13-14 Dec 2026). Standalone (MCP or Scripts and Add-ins)."""
import adsk.core, adsk.fusion, json, math, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
NEW = os.path.join(PROJECT, "design", "outline", "outline-nurbs.json")
OTHER = "/private/tmp/claude-501/s/156124991182/scratchpad/nurbs_before.json"
H = adsk.fusion.FeatureHealthStates

def curve(path):
    nb = json.load(open(path))
    pts = [adsk.core.Point3D.create(x / 10, y / 10, 0) for x, y in nb["points_mm"]]
    c = adsk.core.NurbsCurve3D.createNonRational(pts, nb["degree"], nb["knots"], False)
    if c is None: raise RuntimeError("createNonRational returned None")
    return c

def bends(sk_curve, n=6000):
    ev = sk_curve.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    ts = [t0 + (t1 - t0) * k / n for k in range(n)]
    _, d1 = ev.getFirstDerivatives(ts); _, d2 = ev.getSecondDerivatives(ts)
    sg, kmax = [], 0.0
    for a, b in zip(d1, d2):
        s = math.hypot(a.x, a.y)
        k = (a.x * b.y - a.y * b.x) / s ** 3 / 10 if s else 0.0
        kmax = max(kmax, abs(k))
        if abs(k) > 1 / 3000: sg.append(1 if k > 0 else -1)
    return sum(1 for j in range(len(sg)) if sg[j] != sg[j - 1]), round(1 / kmax, 2)

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != "offset-fly": raise RuntimeError("wrong document")
    root = design.rootComponent
    out = {"has_addByNurbsCurve": hasattr(adsk.fusion.SketchFixedSplines, "addByNurbsCurve"),
           "has_replaceGeometry": hasattr(adsk.fusion.SketchFixedSpline, "replaceGeometry")}
    sk = root.sketches.add(root.xYConstructionPlane); sk.name = "T16"
    sp = sk.sketchCurves.sketchFixedSplines.addByNurbsCurve(curve(NEW))
    out.update(closed=sp.geometry.isClosed if hasattr(sp.geometry, "isClosed") else None, profiles=sk.profiles.count,
               area_cm2=round(sk.profiles.item(0).areaProperties().area, 3), bends_min_r=bends(sp),
               fully_constrained=sp.isFullyConstrained)
    ext = root.features.extrudeFeatures
    e = ext.addSimple(sk.profiles.item(0), adsk.core.ValueInput.createByString("44 mm"),
                      adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    body = e.bodies.item(0)
    top = max(body.faces, key=lambda f: f.pointOnFace.z)
    edges = adsk.core.ObjectCollection.create()
    for ed in top.edges: edges.add(ed)
    fi = root.features.filletFeatures.createInput()
    fi.edgeSetInputs.addConstantRadiusEdgeSet(edges, adsk.core.ValueInput.createByString("3 mm"), True)
    f = root.features.filletFeatures.add(fi)
    out["before"] = {"volume_cm3": round(body.physicalProperties.volume, 3), "extrude": int(e.healthState), "fillet": int(f.healthState),
                     "fillet_faces": f.faces.count}
    ok = sp.replaceGeometry(curve(OTHER))
    design.computeAll()
    body = e.bodies.item(0)
    out["after_replace"] = {"returned": ok, "volume_cm3": round(body.physicalProperties.volume, 3), "extrude": int(e.healthState),
                            "fillet": int(f.healthState), "fillet_faces": f.faces.count, "profiles": sk.profiles.count,
                            "bends_min_r": bends(sp), "msg": [e.errorOrWarningMessage, f.errorOrWarningMessage]}
    print(json.dumps(out))
    raise RuntimeError("t16: rolled back on purpose")
