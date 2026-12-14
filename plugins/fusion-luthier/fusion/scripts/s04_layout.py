"""s04_layout.py: the first layout sketches at the root (P34 step 4). Run once.
- LAYOUT_centre_scale: the centreline from the scale point to the nut (`scale`) and the stud line (`stud_y`, `stud_sp`),
  construction lines, dimensioned by parameter.
- LAYOUT_outline: one closed fit-point spline through the 43 named outline points (design.json's landmarks and extras
  in ring order, then the floor apex from `tongue_apex_x`, `tongue_tip_y`), each tangent handle set from design.json's
  `dir` and fusion-handles.json's length, every point and handle end fixed (D-044: within `outline_tol` of
  body-profile.dxf). Fusion frame: X = x, Y = -y, directions -theta.
The other layout sketches (neck joint, pickups, controls, trem, crease) are s04b.
Fit-point index -> name (P7 moves a point by name):
 0 mouth_bass, 1 fit_1, 2 horn_bass_inner, 3 fit_2, 4 detail_1, 5 horn_bass_tip, 6 fit_3, 7 pt_1, 8 fit_4,
 9 shoulder_bass, 10 fit_13, 11 fit_5, 12 fit_14, 13 waist_bass, 14 fit_15, 15 fit_6, 16 fit_16, 17 bout_bass,
 18 fit_7, 19 fit_17, 20 tail, 21 fit_18, 22 fit_8, 23 fit_19, 24 bout_treble, 25 fit_9, 26 fit_20, 27 waist_treble,
 28 fit_21, 29 pt_3, 30 pt_2, 31 fit_10, 32 fit_22, 33 shoulder_treble, 34 fit_23, 35 horn_treble_tip, 36 fit_24,
 37 cutaway_treble, 38 fit_11, 39 mouth_treble, 40 fit_12, 41 fit_25, 42 floor_apex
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

def ring(design):
    d = json.load(open(os.path.join(OUTLINE, "design.json")))
    pts = []
    for n, p in d["landmarks"].items():
        pts.append((n, p["x"], p["y"], p["dir"]))
        pts += [(e["name"], e["x"], e["y"], e["dir"]) for e in d["extra"] if e["after"] == n]
    ups = design.userParameters
    pts.append(("floor_apex", ups.itemByName("tongue_apex_x").value * 10, ups.itemByName("tongue_tip_y").value * 10, 180.0))
    return pts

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
    for n in ("scale", "stud_y", "stud_sp", "tongue_apex_x", "tongue_tip_y"):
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

    # --- LAYOUT_outline ---
    pts = ring(design)
    hl = json.load(open(os.path.join(OUTLINE, "fusion-handles.json")))["handle_mm"]
    missing = [p[0] for p in pts if p[0] not in hl]
    if missing: raise RuntimeError(f"no handle length for {missing}: re-tune with tools/outline_fit/")
    sk2 = comp.sketches.add(comp.xYConstructionPlane); sk2.name = "LAYOUT_outline"
    coll = adsk.core.ObjectCollection.create()
    for n, x, y, th in pts: coll.add(P3(x / 10, -y / 10, 0))
    sp = sk2.sketchCurves.sketchFittedSplines.add(coll)
    sp.isClosed = True
    if sp.fitPoints.count != len(pts): raise RuntimeError(f"spline has {sp.fitPoints.count} fit points, expected {len(pts)}")
    handles = []
    for i, (n, x, y, th) in enumerate(pts):
        fp = sp.fitPoints.item(i)
        h = sp.activateTangentHandle(fp)                      # a line pinned at its midpoint to the fit point [A3]
        g0, a = fp.geometry, h.startSketchPoint
        thf, L = math.radians(-th), hl[n] / 10
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * L / 2 - a.geometry.x, g0.y - math.sin(thf) * L / 2 - a.geometry.y, 0))
        handles.append(h)
    for i in range(len(pts)):
        sp.fitPoints.item(i).isFixed = True
        handles[i].startSketchPoint.isFixed = True
        handles[i].endSketchPoint.isFixed = True
    moved = max(math.hypot(sp.fitPoints.item(i).geometry.x * 10 - pts[i][1], sp.fitPoints.item(i).geometry.y * 10 + pts[i][2]) for i in range(len(pts)))
    out["outline"] = {"fit_points": sp.fitPoints.count, "closed": sp.isClosed, "max_point_shift_mm": round(moved, 4),
                      "fully_constrained": sp.isFullyConstrained, "names": [p[0] for p in pts]}
    ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
    sample = [(round(q.x * 10, 3), round(q.y * 10, 3)) for q in [ev.getPointAtParameter(p0 + (p1 - p0) * k / 3000)[1] for k in range(3000)]]
    with open(os.path.join(PROJECT, "fusion", "state", "s04_outline_sample.json"), "w") as f: json.dump(sample, f)

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end >= start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start, unhealthy=unhealthy(tl))
    out["outline"].pop("names")
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
