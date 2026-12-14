"""sNN_<stage>.py: <one line>. Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/sNN.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/<name>")  # Fusion's Python doesn't know the repo; P1 sets <name>
DOC_NAME = "<fusion_doc>"                       # from design/parameters.md; never "Untitled"
STAGE, COMP = "sNN <stage>", "Body"             # COMP = None for root stages (parameters, datums, layout)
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
    comp = design.rootComponent if COMP is None else next(
        (c for c in design.allComponents if c.name == COMP), None)
    if comp is None: raise RuntimeError(f"component {COMP!r} missing: run the structure stage first")
    start, out = tl.count, {"stage": STAGE}

    # ... build this stage in comp: inputs from parameters, every item named ...

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end > start:                             # a group needs at least 2 features [tested 2026-12-13, A3]
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start if end > start else None, unhealthy=unhealthy(tl))   # add the stage's own numbers
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
