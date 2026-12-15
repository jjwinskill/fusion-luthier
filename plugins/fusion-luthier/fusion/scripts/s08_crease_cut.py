"""s08_crease_cut.py: stage S8, the crease and scoop cut (`playbooks/body/dome-crease-edges.md`, S8, from option
`NAME`, D-117). In Body: construction planes along `LAYOUT_crease` (the path, by fraction of its length), one sketch
on each holding that station's section from `tools/dome/crease_sections.py` (`design/dome/<NAME>_sections.json`:
the crisp scoop floor outboard, rising above the dome inboard, closed over the top), a solid loft through them (the
tool), then Combine (cut) with the body. The blend along the crease (radius widening 2 → 6 → 40 mm) is the next
step, a variable fillet. Guards: document, nothing open for editing, timeline healthy and at its end, S7 done, no
cut yet. TRIAL = True rolls back after the report. Report: <project>/fusion/state/s08.json"""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME, STAGE, COMP, BODY, NAME = "offset-fly", "s08 crease", "Body", "Body blank", "crease_L10"
TRIAL = False
SECTIONS = "_blendsections.json"                # "_parsections.json": the crisp cut (M05)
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
    body = comp.bRepBodies.itemByName(BODY); vol0 = body.physicalProperties.volume
    sk = root.sketches.itemByName("LAYOUT_crease")
    curves = adsk.core.ObjectCollection.create()
    for l in sk.sketchCurves.sketchLines:
        if not l.isConstruction: curves.add(l)
    for a in sk.sketchCurves.sketchArcs:
        if not a.isConstruction: curves.add(a)
    data = json.load(open(os.path.join(PROJECT, "design", "dome", NAME + SECTIONS)))   # parallel sections
    P = adsk.core.Point3D.create
    start = tl.count; profiles = []; out = {"stage": STAGE, "trial": TRIAL, "option": NAME, "sections": len(data["sections"])}
    for st in data["sections"]:
        pin = comp.constructionPlanes.createInput()
        pin.setByOffset(root.xZConstructionPlane, adsk.core.ValueInput.createByReal(mm(st["fusion_y"])))
        pl = comp.constructionPlanes.add(pin)
        s2 = comp.sketches.add(pl); s2.name = f"S8 section y {st['y']:.0f}"
        pts = adsk.core.ObjectCollection.create()
        for x, y, z in st["floor"]:
            q = s2.modelToSketchSpace(P(mm(x), mm(y), mm(z))); q.z = 0; pts.add(q)
        spl = s2.sketchCurves.sketchFittedSplines.add(pts)
        a, b = st["floor"][0], st["floor"][-1]
        ta = s2.modelToSketchSpace(P(mm(a[0]), mm(a[1]), mm(st["top"]))); ta.z = 0
        tb = s2.modelToSketchSpace(P(mm(b[0]), mm(b[1]), mm(st["top"]))); tb.z = 0
        L = s2.sketchCurves.sketchLines
        l1 = L.addByTwoPoints(spl.endSketchPoint, tb); l2 = L.addByTwoPoints(l1.endSketchPoint, ta); L.addByTwoPoints(l2.endSketchPoint, spl.startSketchPoint)
        if s2.profiles.count != 1: raise RuntimeError(f"section y {st['y']}: {s2.profiles.count} profiles")
        profiles.append(s2.profiles.item(0))
    lofts = comp.features.loftFeatures
    li = lofts.createInput(adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    for p in profiles: li.loftSections.add(p)
    li.isSolid = True
    lf = lofts.add(li); lf.name = "S8 scoop tool"; tool = lf.bodies.item(0)
    tools = adsk.core.ObjectCollection.create(); tools.add(tool)
    ci = comp.features.combineFeatures.createInput(body, tools)
    ci.operation = adsk.fusion.FeatureOperations.CutFeatureOperation; ci.isKeepToolBodies = False
    cf = comp.features.combineFeatures.add(ci); cf.name = "S8 crease and scoop cut"
    body = comp.bRepBodies.itemByName(BODY)
    def z_at(x, y):
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(mm(x), mm(-y), mm(300)), adsk.core.Vector3D.create(0, 0, -1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        hits = [hp.item(k).z * 10 for k in range(hp.count) if found.item(k).body.name == BODY]
        return round(max(hits), 2) if hits else None
    end = tl.count - 1
    if end > start: g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(loft_health=int(lf.healthState), cut_health=int(cf.healthState), removed_cm3=round(vol0 - body.physicalProperties.volume, 2),
               probes={"armpit 10 mm in": z_at(-95, -178), "waist mid": z_at(-100, -120), "arm (inboard of crease)": z_at(-90, -195), "bridge": z_at(3.2, -2.85)},
               timeline=tl.count, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", "s08.json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose")
