"""s03_datums.py: the root datums, from origin geometry only (P34 step 3). Run once.
`Back` = XY offset 0; `Top of blank` = XY offset `t_blank` (never the blank's top face); `Centreline` = YZ x XY (the strings, Fusion Y).
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s03.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")  # Fusion's Python doesn't know the repo
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s03 datums", None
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
    planes, axes = comp.constructionPlanes, comp.constructionAxes
    for n in ("Back", "Top of blank"):
        if planes.itemByName(n): raise RuntimeError(f"{n!r} already exists; S3 runs once")
    if axes.itemByName("Centreline"): raise RuntimeError("'Centreline' already exists; S3 runs once")
    if design.userParameters.itemByName("t_blank") is None: raise RuntimeError("t_blank missing: run S1 first")
    for n, off in (("Back", "0 mm"), ("Top of blank", "t_blank")):
        pi = planes.createInput()
        pi.setByOffset(comp.xYConstructionPlane, V(off))
        planes.add(pi).name = n
    ai = axes.createInput()
    ai.setByTwoPlanes(comp.yZConstructionPlane, comp.xYConstructionPlane)
    axes.add(ai).name = "Centreline"
    top = adsk.fusion.ConstructionPlaneOffsetDefinition.cast(planes.itemByName("Top of blank").definition)
    out.update(top_of_blank={"on_xy": top.planarEntity == comp.xYConstructionPlane, "offset": top.offset.expression,
                             "z_mm": round(top.offset.value * 10, 3)})

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end >= start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
