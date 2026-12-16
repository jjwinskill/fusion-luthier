"""s08_crease_cut.py: stage S8, the crease and scoop cut (`playbooks/body/dome-crease-edges.md`, S8, from option
`NAME`, D-117; D-124 from 15 Dec evening), from the smooth tool of `tools/dome/crease_sections.py` (`design/dome/<NAME>_smoothsections.json`,
15 Dec; checked offline first by `tools/dome/crease_tool_check.py`).
In Body: a construction plane at each section's y (Fusion frame), one sketch on each holding that section: the floor
as one exact cubic NURBS (all sections share its knots, so the loft matches them point to point), starting at the
crease's corner; from the corner a line rising clear of the dome inboard; closed over the top at TOP. A sketch
"S8 crease rail" holds one 3D NURBS through every corner (the crease's line, LIFT above the dome), guiding the loft
(RAIL). A solid loft through the sections is the tool; Combine (cut) with the body.
Guards: document, nothing open for editing, timeline healthy and at its end, S7 done, no cut yet.
TRIAL = True rolls back after the report. Report: <project>/fusion/state/s08.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME, STAGE, COMP, BODY, NAME = "offset-fly", "s08 crease", "Body", "Body blank", "crease_S10"   # D-124 (M07: crease_L10)
TRIAL = False
SECTIONS = "_smoothsections.json"
RAIL = False              # 15 Dec night: no rail, 48 sections (8 mm apart low down; Josh: "yes"). Was True:
                          # guide the loft by the crease rail. 15 Dec evening: the rail ripples the scoop +-0.03 mm at the
                          # section pitch (accepted by Josh: within the CNC's own scallops). Without it the scoop is within
                          # 0.006 mm (p95) of the field, but the crease line wanders up to 0.15 mm between sections 12 mm apart
MERGE_TANGENT = True      # merge tangent loft faces
def mm(v): return v * 0.1
H = adsk.fusion.FeatureHealthStates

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
    app = adsk.core.Application.get(); design = adsk.fusion.Design.cast(app.activeProduct); doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}")
    if design.activeEditObject != design.rootComponent: raise RuntimeError("something is open for editing: close it first (P4, rule 19)")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    root = design.rootComponent; comp = next(c for c in design.allComponents if c.name == COMP)
    if comp.features.splitBodyFeatures.count == 0: raise RuntimeError("S7 (the Split) hasn't run")
    if comp.features.combineFeatures.count: raise RuntimeError("Body already has a Combine: S8 has run")
    body = comp.bRepBodies.itemByName(BODY)
    acc = adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy
    vol0 = body.getPhysicalProperties(acc).volume
    data = json.load(open(os.path.join(PROJECT, "design", "dome", NAME + SECTIONS)))
    knots = data["knots"]; deg = data["degree"]
    P = adsk.core.Point3D.create
    start = tl.count; profiles = []
    out = {"stage": STAGE, "trial": TRIAL, "option": NAME, "tool": data["mode"], "sections": len(data["sections"]), "rail": RAIL}

    def to_sketch(s2, x, y, z, flat=True):
        q = s2.modelToSketchSpace(P(mm(x), mm(y), mm(z)))
        if flat:
            if abs(q.z) > 1e-5: raise RuntimeError(f"point ({x}, {y}, {z}) is {q.z * 10:.4f} mm off its section's plane")
            q.z = 0
        return q

    for st in data["sections"]:
        y = st["y"]
        pin = comp.constructionPlanes.createInput()
        pin.setByOffset(root.xZConstructionPlane, adsk.core.ValueInput.createByReal(mm(y)))
        pl = comp.constructionPlanes.add(pin); pl.name = f"S8 plane y {y:.1f}"
        s2 = comp.sketches.add(pl); s2.name = f"S8 section y {y:.1f}"
        cps = [to_sketch(s2, *p) for p in st["floor"]]
        crv = adsk.core.NurbsCurve3D.createNonRational(cps, deg, knots, False)
        if crv is None: raise RuntimeError(f"section y {y}: NURBS refused")
        spl = s2.sketchCurves.sketchFixedSplines.addByNurbsCurve(crv)
        if spl is None: raise RuntimeError(f"section y {y}: fixed spline refused")
        cx, _, cz = st["corner"]; ex, _, ez = st["rise_end"]; fx, _, fz = st["floor"][-1]; top = st["top"]
        L = s2.sketchCurves.sketchLines
        l1 = L.addByTwoPoints(spl.startSketchPoint, to_sketch(s2, ex, y, ez))
        l2 = L.addByTwoPoints(l1.endSketchPoint, to_sketch(s2, ex, y, top))
        l3 = L.addByTwoPoints(l2.endSketchPoint, to_sketch(s2, fx, y, top))
        L.addByTwoPoints(l3.endSketchPoint, spl.endSketchPoint)
        if s2.profiles.count != 1: raise RuntimeError(f"section y {y}: {s2.profiles.count} profiles")
        profiles.append(s2.profiles.item(0))
    rail = None
    if RAIL:
        rs = comp.sketches.add(comp.xYConstructionPlane); rs.name = "S8 crease rail"
        r = data["rail_corner"]
        cps = [to_sketch(rs, *p, flat=False) for p in r["points"]]
        rc = adsk.core.NurbsCurve3D.createNonRational(cps, r["degree"], r["knots"], False)
        rail = rs.sketchCurves.sketchFixedSplines.addByNurbsCurve(rc)
        if rail is None: raise RuntimeError("the crease rail was refused")
        out["rail_mm"] = {"length": round(rail.length * 10, 1)}
    lofts = comp.features.loftFeatures
    li = lofts.createInput(adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    for p in profiles: li.loftSections.add(p)
    li.isSolid = True; li.isTangentEdgesMerged = MERGE_TANGENT
    if rail is not None:
        if li.centerLineOrRails.addRail(rail) is None: raise RuntimeError("addRail refused")
    lf = lofts.add(li); lf.name = "S8 scoop tool"; tool = lf.bodies.item(0)
    out["tool_faces"] = tool.faces.count
    tools = adsk.core.ObjectCollection.create(); tools.add(tool)
    ci = comp.features.combineFeatures.createInput(body, tools)
    ci.operation = adsk.fusion.FeatureOperations.CutFeatureOperation; ci.isKeepToolBodies = False
    cf = comp.features.combineFeatures.add(ci); cf.name = "S8 crease and scoop cut"
    body = comp.bRepBodies.itemByName(BODY)
    def z_at(x, y):
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(mm(x), mm(y), mm(300)), adsk.core.Vector3D.create(0, 0, -1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        hits = [hp.item(k).z * 10 for k in range(hp.count) if found.item(k).body.name == BODY]
        return round(max(hits), 2) if hits else None
    end = tl.count - 1
    if end > start: g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(loft_health=int(lf.healthState), loft_message=lf.errorOrWarningMessage, cut_health=int(cf.healthState),
               removed_cm3=round(vol0 - body.getPhysicalProperties(acc).volume, 3), volume_cm3=round(body.getPhysicalProperties(acc).volume, 3),
               solids=sum(1 for b in comp.bRepBodies if b.isSolid), body_faces=body.faces.count,
               probes={"armpit 10 mm in": z_at(-95, 178), "waist mid": z_at(-100, 120), "arm (inboard of crease)": z_at(-90, 195), "bridge": z_at(3.2, 2.85)},
               timeline=tl.count, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", "s08.json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose " + txt)
