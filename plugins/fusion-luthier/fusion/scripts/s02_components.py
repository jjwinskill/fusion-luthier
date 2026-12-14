"""s02_components.py: create the empty components, before any geometry (P34 step 2). Run once.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s02.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")  # Fusion's Python doesn't know the repo
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s02 components", None
MM = 0.1                                        # API lengths are cm: 1 mm = 0.1 cm
def mm(v): return v * MM
def V(expr): return adsk.core.ValueInput.createByString(expr)  # "44 mm", "t_blank - pocket_d"
H = adsk.fusion.FeatureHealthStates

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
    names = ["Body", "Neck", "Cover", "Checks", "HW_trem", "HW_pu_neck", "HW_pu_bridge", "HW_controls", "HW_jack"]
    have = [c.name for c in design.allComponents]
    if any(n in have for n in names): raise RuntimeError(f"components already exist: {[n for n in names if n in have]}; S2 runs once")
    for n in names:                                   # at the origin, no transform: dummies are built in place later
        occ = comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = n
    out.update(components=[o.component.name for o in comp.occurrences], root_bodies=comp.bRepBodies.count)

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end >= start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
