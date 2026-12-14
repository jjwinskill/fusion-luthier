"""flex_probe.py: one end of the flex test (playbooks/fusion/working-loop.md, step 3).
Sets PARAM to VALUE, recomputes, reports health, body volumes and datum heights, then raises on purpose,
so Fusion rolls everything back exactly [tested 2026-12-13, T9]. The report comes back with the error.
Set PARAM and VALUE before each run, e.g. "t_blank", "42 mm". Standalone (MCP or Scripts and Add-ins)."""
import adsk.core, adsk.fusion, json

DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
PARAM, VALUE = "<param>", "<value with unit>"
H = adsk.fusion.FeatureHealthStates

def features(tl):  # every feature, inside groups too [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    p = design.userParameters.itemByName(PARAM)
    if p is None: raise RuntimeError(f"no parameter {PARAM!r}")
    was = p.expression
    p.expression = VALUE
    design.computeAll()
    tl = design.timeline
    out = {"flex": PARAM, "from": was, "to": VALUE,
           "unhealthy": [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
                         if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)],
           "volumes_cm3": {f"{c.name}/{b.name}": round(b.physicalProperties.volume, 3)
                           for c in design.allComponents for b in c.bRepBodies if b.isSolid},
           "planes_z_mm": {pl.name: round(pl.geometry.origin.z * 10, 3)
                           for pl in design.rootComponent.constructionPlanes}}
    print(json.dumps(out))
    raise RuntimeError("flex probe: rolled back on purpose (this is the normal end)")
