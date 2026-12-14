"""outline_dense.py: write a dense sample of LAYOUT_outline (N points, Fusion frame, mm) to
<project>/fusion/state/s04_outline_dense.json, for close-up pictures (tools/outline_fit/corner_sheet.py). Read-only;
the file is git-ignored (regenerate it). Standalone (MCP or Scripts and Add-ins), readOnly."""
import adsk.core, adsk.fusion, json, os
PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
N = 15000
def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile.name != "offset-fly": raise RuntimeError("wrong document")
    sp = design.rootComponent.sketches.itemByName("LAYOUT_outline").sketchCurves.sketchFittedSplines.item(0)
    ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
    _, P = ev.getPointsAtParameters([p0 + (p1 - p0) * k / N for k in range(N)])
    pts = [(round(q.x * 10, 4), round(q.y * 10, 4)) for q in P]
    json.dump(pts, open(os.path.join(PROJECT, "fusion", "state", "s04_outline_dense.json"), "w"))
    print(json.dumps({"points": len(pts), "version": app.activeDocument.dataFile.versionNumber}))
