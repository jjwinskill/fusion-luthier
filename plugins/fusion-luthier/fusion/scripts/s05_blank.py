"""s05_blank.py: P34 step 5, the body blank. In Body, extrude LAYOUT_outline's one closed profile from Back by t_blank,
named "Body blank". Then ray-probe it at Fusion X 0, Y 230 and Y 240 mm (the floor under the neck; the first Fusion
model had no body there [E1-M5]). Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s05.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s05 blank", "Body"
MM = 0.1                                        # API lengths are cm: 1 mm = 0.1 cm
def mm(v): return v * MM
def V(expr): return adsk.core.ValueInput.createByString(expr)
H = adsk.fusion.FeatureHealthStates
PROBES_Y = (0, 230, 240)                        # Fusion Y, mm, at X 0; the floor ends near Y = -tongue_tip_y (248.3)

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5)
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    root = design.rootComponent
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    if comp is None: raise RuntimeError(f"component {COMP!r} missing: run the structure stage first")
    if comp.bRepBodies.count: raise RuntimeError(f"{COMP} already holds {comp.bRepBodies.count} bodies: S5 has run")
    sk = root.sketches.itemByName("LAYOUT_outline")
    if sk is None or sk.profiles.count != 1:
        raise RuntimeError("LAYOUT_outline must have exactly one closed profile (S4)")
    back = root.constructionPlanes.itemByName("Back")
    top = root.constructionPlanes.itemByName("Top of blank")
    if back is None or top is None: raise RuntimeError("datums missing: run S3")
    start, out = tl.count, {"stage": STAGE}

    prof = sk.profiles.item(0)
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.FromEntityStartDefinition.create(back, V("0 mm"))   # from Back, by name
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(V("t_blank")),
                         adsk.fusion.ExtentDirections.PositiveExtentDirection)
    f = ext.add(inp)
    f.name = "Body blank"
    body = f.bodies.item(0)
    body.name = "Body blank"

    bb = body.boundingBox
    hits = {}
    for y in PROBES_Y:
        found = root.findBRepUsingRay(adsk.core.Point3D.create(0, mm(y), mm(200)),
                                      adsk.core.Vector3D.create(0, 0, -1),
                                      adsk.fusion.BRepEntityTypes.BRepBodyEntityType, -1.0, False, None)
        hits[str(y)] = [b.name for b in found]
    tops = [fc for fc in f.endFaces]
    out.update(bodies=comp.bRepBodies.count, solid=body.isSolid,
               volume_cm3=round(body.physicalProperties.volume, 3),
               profile_area_cm2=round(prof.areaProperties().area, 3),
               z_mm=[round(bb.minPoint.z * 10, 3), round(bb.maxPoint.z * 10, 3)],
               x_mm=[round(bb.minPoint.x * 10, 2), round(bb.maxPoint.x * 10, 2)],
               y_mm=[round(bb.minPoint.y * 10, 2), round(bb.maxPoint.y * 10, 2)],
               top_of_blank_z_mm=round(top.geometry.origin.z * 10, 3),
               faces=body.faces.count, edges=body.edges.count,
               top_face_edges=[fc.edges.count for fc in tops], probes_hit=hits)

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end > start:                             # a group needs at least 2 features [tested 2026-12-13, A3]
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start if end > start else None, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as fh: fh.write(txt)
    print(txt)
