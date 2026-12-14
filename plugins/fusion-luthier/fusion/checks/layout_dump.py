"""layout_dump.py: read-only. Samples every curve and loose point of the root LAYOUT_ sketches, in the Fusion frame (mm),
to <project>/fusion/state/layout_now.json for `tools/outline/layout_sheet.py` (tours, P0; and any plan picture of the
layout). Works while Josh has a Form open in Edit Form (it never reads the timeline).
Run it with readOnly: true, or: python3 fusion/lib/fusion_mcp.py script fusion/checks/layout_dump.py --readonly"""
import adsk.core, adsk.fusion, json, os
OUT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/fusion/state/layout_now.json")
def run(_context: str):
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    out = {}
    for sk in root.sketches:
        if not sk.name.startswith("LAYOUT_"): continue
        curves = []
        for c in sk.sketchCurves:
            ev = c.worldGeometry.evaluator
            ok, t0, t1 = ev.getParameterExtents()
            n = 400 if c.objectType.endswith(("Spline", "FixedSpline")) else 40
            ok, pts = ev.getPointsAtParameters([t0 + (t1 - t0) * k / n for k in range(n + 1)])
            curves.append({"type": c.objectType.split("::")[-1], "construction": c.isConstruction,
                           "pts": [[round(p.x * 10, 2), round(p.y * 10, 2)] for p in pts]})
        pts = [[round(p.worldGeometry.x * 10, 2), round(p.worldGeometry.y * 10, 2)] for p in sk.sketchPoints
               if not p.connectedEntities or p.connectedEntities.count == 0]
        out[sk.name] = {"curves": curves, "points": pts}
    with open(OUT, "w") as fh: fh.write(json.dumps(out))
    print(json.dumps({k: (len(v["curves"]), len(v["points"])) for k, v in out.items()}))
