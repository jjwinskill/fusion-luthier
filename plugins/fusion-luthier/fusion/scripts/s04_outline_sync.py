"""s04_outline_sync.py: bring LAYOUT_outline in line with design.json and fusion-handles.json, in place (P7, P34 step 4).
Safe to re-run. For each named fit point whose position, handle direction or handle length differs, it unfixes the
point and its handle, moves them, and fixes them again. It never adds or removes fit points: a different point count
is a topology change (re-fit with tools/outline_fit/, then rebuild the outline deliberately).
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s04_sync.json"""
import adsk.core, adsk.fusion, json, math, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
OUTLINE = os.path.join(PROJECT, "design", "outline")
TOL_MM, TOL_DEG = 0.001, 0.05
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
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back")
    sk = design.rootComponent.sketches.itemByName("LAYOUT_outline")
    if sk is None: raise RuntimeError("LAYOUT_outline missing: run s04_layout.py first")
    sp = sk.sketchCurves.sketchFittedSplines.item(0)
    d = json.load(open(os.path.join(OUTLINE, "design.json")))
    hl = json.load(open(os.path.join(OUTLINE, "fusion-handles.json")))["handle_mm"]
    pts = []
    for n, p in d["landmarks"].items():
        pts.append((n, p["x"], p["y"], p["dir"]))
        pts += [(e["name"], e["x"], e["y"], e["dir"]) for e in d["extra"] if e["after"] == n]
    ups = design.userParameters
    pts.append(("floor_apex", ups.itemByName("tongue_apex_x").value * 10, ups.itemByName("tongue_tip_y").value * 10, 180.0))
    if sp.fitPoints.count != len(pts): raise RuntimeError(f"{sp.fitPoints.count} fit points in Fusion, {len(pts)} in design.json")
    changed = []
    for i, (n, x, y, th) in enumerate(pts):
        fp = sp.fitPoints.item(i)
        h = sp.getTangentHandle(fp)
        if h is None: raise RuntimeError(f"{n}: no tangent handle")
        a, b = h.startSketchPoint, h.endSketchPoint
        want_x, want_y = x / 10, -y / 10
        thf, L = math.radians(-th), hl[n] / 10
        cur_ang = math.degrees(math.atan2(b.geometry.y - a.geometry.y, b.geometry.x - a.geometry.x))
        d_ang = (cur_ang - (-th) + 180) % 360 - 180
        d_ang = min(abs(d_ang), abs(abs(d_ang) - 180))          # a handle is a line: either sense is the same tangent
        cur_L = math.hypot(b.geometry.x - a.geometry.x, b.geometry.y - a.geometry.y)
        moved = math.hypot(fp.geometry.x - want_x, fp.geometry.y - want_y) * 10
        if moved < TOL_MM and d_ang < TOL_DEG and abs(cur_L - L) * 10 < TOL_MM: continue
        for q in (fp, a, b): q.isFixed = False
        fp.move(adsk.core.Vector3D.create(want_x - fp.geometry.x, want_y - fp.geometry.y, 0))
        g0 = fp.geometry
        a.move(adsk.core.Vector3D.create(g0.x - math.cos(thf) * L / 2 - a.geometry.x, g0.y - math.sin(thf) * L / 2 - a.geometry.y, 0))
        for q in (fp, a, b): q.isFixed = True
        changed.append({"name": n, "moved_mm": round(moved, 3), "turned_deg": round(d_ang, 2), "length_mm": [round(cur_L * 10, 2), round(L * 10, 2)]})
    design.computeAll()
    ev = sp.geometry.evaluator; ok, p0, p1 = ev.getParameterExtents()
    sample = [(round(q.x * 10, 3), round(q.y * 10, 3)) for q in [ev.getPointAtParameter(p0 + (p1 - p0) * k / 3000)[1] for k in range(3000)]]
    with open(os.path.join(PROJECT, "fusion", "state", "s04_outline_sample.json"), "w") as f: json.dump(sample, f)
    out = {"stage": "s04 outline sync", "changed": changed, "fully_constrained": sp.isFullyConstrained, "unhealthy": unhealthy(tl)}
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", "s04_sync.json"), "w") as f: f.write(txt)
    print(txt)
