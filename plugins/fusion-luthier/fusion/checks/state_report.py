"""Read-only state report for the open Fusion design: the state check in playbooks/fusion/working-loop.md.
Prints one JSON line. Run it with readOnly: true (fusion_mcp_execute script), or from the repo root:
python3 fusion/lib/fusion_mcp.py script fusion/checks/state_report.py --readonly
Save the line as <project>/fusion/state/last.json after every accepted change (working-loop.md, step 4)."""
import json
import adsk.core, adsk.fusion

LENGTH_UNITS = {"mm", "cm", "m", "in", "ft"}  # Parameter.value is in internal units (cm) for every length unit


def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    d = adsk.fusion.Design.cast(app.activeProduct)
    out = {
        "doc": doc.name,
        "data_file": doc.dataFile.name if doc.isSaved else None,
        "version": doc.dataFile.versionNumber if doc.isSaved else None,
        "saved": doc.isSaved,
        "modified": doc.isModified,
        "offline": app.isOffLine,
        "design_type": d.designType,          # 1 = parametric
        "design_intent": d.designIntent,      # 2 = Hybrid
        "units": d.unitsManager.defaultLengthUnits,
    }
    tl = d.timeline
    items = []
    for i in range(tl.count):
        it = tl.item(i)
        e = it.entity
        items.append({
            "i": i, "name": it.name, "type": type(e).__name__ if e else None,
            "health": it.healthState, "suppressed": it.isSuppressed,
            "group": it.isGroup, "in_group": it.parentGroup.name if it.parentGroup else None,
        })
    out["timeline"] = {"count": tl.count, "marker": tl.markerPosition, "items": items}
    out["unhealthy"] = [x["name"] for x in items if x["health"] != 0 and not x["suppressed"]]

    comps = []
    for c in d.allComponents:
        bodies = []
        for b in c.bRepBodies:
            vol = b.physicalProperties.volume if b.isSolid else None   # cm^3
            bodies.append({"name": b.name, "solid": b.isSolid, "visible": b.isVisible,
                           "volume_cm3": round(vol, 3) if vol is not None else None})
        comps.append({"name": c.name, "bodies": bodies,
                      "sketches": [s.name for s in c.sketches],
                      "planes": [p.name for p in c.constructionPlanes]})
    out["components"] = comps

    params, placeholders = [], []
    for p in d.userParameters:
        mm = round(p.value * 10.0, 4) if p.unit in LENGTH_UNITS else None
        row = {"name": p.name, "expression": p.expression, "unit": p.unit,
               "value_mm": mm, "value": p.value, "comment": p.comment}
        params.append(row)
        if "status: placeholder" in (p.comment or ""):
            placeholders.append(p.name)
    out["user_parameters"] = params
    out["placeholders"] = placeholders
    print(json.dumps(out, separators=(",", ":")))
