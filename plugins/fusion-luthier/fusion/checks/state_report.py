"""Read-only state report for the open Fusion design: the state check in playbooks/fusion/working-loop.md.
Prints one JSON line. Run it with readOnly: true (fusion_mcp_execute script), or from the repo root:
python3 fusion/lib/fusion_mcp.py script fusion/checks/state_report.py --readonly
Save the line as <project>/fusion/state/last.json after every accepted change (working-loop.md, step 4)."""
import json
import adsk.core, adsk.fusion

LENGTH_UNITS = {"mm", "cm", "m", "in", "ft"}  # Parameter.value is in internal units (cm) for every length unit
SNAPSHOT_PATH = ""  # to save the snapshot, set to the full path of <project>/fusion/state/last.json (working-loop.md, step 4)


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

    def row(it, i, group):
        e = it.entity
        return {"i": i, "name": it.name, "type": type(e).__name__ if e else None,
                "health": it.healthState, "suppressed": it.isSuppressed, "in_group": group}

    # A collapsed group hides its features from tl.item(i), and a group's own health is always
    # Unknown (5), so list each group's features and judge health on them only [A3, 13 Dec].
    items = []
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            items.append({"i": i, "name": it.name, "type": "TimelineGroup",
                          "collapsed": g.isCollapsed, "features": g.count})
            items.extend(row(g.item(j), None, it.name) for j in range(g.count))
        else:
            items.append(row(it, i, None))
    out["timeline"] = {"count": tl.count, "marker": tl.markerPosition, "items": items}
    out["unhealthy"] = [x["name"] for x in items if x.get("health") in (1, 2)]  # warning or error

    comps = []
    for c in d.allComponents:
        bodies = []
        for b in c.bRepBodies:
            vol = b.physicalProperties.volume if b.isSolid else None   # cm^3
            bodies.append({"name": b.name, "solid": b.isSolid, "visible": b.isVisible,
                           "volume_cm3": round(vol, 3) if vol is not None else None})
        comps.append({"name": c.name, "bodies": bodies,
                      "sketches": [s.name for s in c.sketches],
                      "planes": [p.name for p in c.constructionPlanes],
                      "axes": [a.name for a in c.constructionAxes]})
    out["components"] = comps

    params, placeholders = [], []
    for p in d.userParameters:
        mm = round(p.value * 10.0, 4) if p.unit in LENGTH_UNITS else None
        params.append({"name": p.name, "expression": p.expression, "unit": p.unit,
                       "value_mm": mm, "value": p.value, "comment": p.comment})
        if "status: placeholder" in (p.comment or ""):
            placeholders.append(p.name)
    out["user_parameters"] = params
    out["placeholders"] = placeholders
    txt = json.dumps(out, separators=(",", ":"))
    if SNAPSHOT_PATH:                       # save it, and print a short summary instead of the whole report
        with open(SNAPSHOT_PATH, "w") as f: f.write(txt + "\n")
        print(json.dumps({"snapshot": SNAPSHOT_PATH.split("/fusion/")[-1], "version": out["version"], "modified": out["modified"],
                          "timeline": tl.count, "parameters": len(params), "unhealthy": out["unhealthy"]}))
    else:
        print(txt)
