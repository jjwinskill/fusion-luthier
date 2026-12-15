"""edge_probe.py: read-only Fusion probe of the body's top edge, for the round-over sheets (roundover_sections.py).

Runs inside Fusion (readOnly: true); roundover_sections.py --probe sends it through fusion/lib/fusion_mcp.py with the
settings below filled in. It creates, edits and saves nothing: it only evaluates the outline sketch and casts rays.
  MODE "perimeter": stations every STEP mm round the outline: point, inward normal, signed plan curvature
                    (+ = outside corner), and the top's height at each inset in INSETS (mm in from the edge).
  MODE "ring":      the outline itself, N_LEN points (about 0.37 mm apart), no rays.
  MODE "curvature": plan radius every 0.2 mm inside each [from, to] window in WINDOWS (arc length, mm), no rays.
  MODE "sections":  for each station in SPOTS (arc length, mm), the top and the back every SEC_STEP mm in, to SEC_LEN.
Frame: Fusion's (x right, y toward the neck, z up from the back), mm. Prints one JSON object."""
import adsk.core, adsk.fusion, json, math, time

DOC_NAME, TARGET = "offset-fly", "Body blank"
MODE = "perimeter"
STEP = 3.0
INSETS = [0.1, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10, 11.5, 13, 14.5, 16, 18, 20, 22.5, 25, 28]
SPOTS, SEC_STEP, SEC_LEN = [], 0.25, 45.0
WINDOWS = []
N_LEN = 4000

def run(_context: str):
    t_start = time.time()
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if doc.dataFile is None or doc.dataFile.name != DOC_NAME:
        raise RuntimeError("wrong document %r" % doc.name)
    root = design.rootComponent
    P, V = adsk.core.Point3D.create, adsk.core.Vector3D.create
    ev = root.sketches.itemByName("LAYOUT_outline").sketchCurves.sketchFixedSplines.item(0).worldGeometry.evaluator
    _, t0, t1 = ev.getParameterExtents()
    _, total = ev.getLengthAtParameter(t0, t1)
    total *= 10.0
    _, pts = ev.getPointsAtParameters([t0 + (t1 - t0) * k / N_LEN for k in range(N_LEN)])
    ring = [(p.x * 10, p.y * 10) for p in pts]
    area2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))
    side = 1.0 if area2 > 0 else -1.0            # counter-clockwise: inside is to the left of travel

    def hits(x, y):
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(x / 10, y / 10, 30.0), V(0, 0, -1),
                                      adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        return [hp.item(k).z * 10 for k in range(hp.count) if found.item(k).body.name == TARGET]

    def station(s):
        _, t = ev.getParameterAtLength(t0, s / 10.0)
        _, p = ev.getPointAtParameter(t)
        _, tg = ev.getTangent(t)
        _, d, k = ev.getCurvature(t)
        n = math.hypot(tg.x, tg.y)
        nx, ny = -side * tg.y / n, side * tg.x / n
        conv = 1.0 if (d.x * nx + d.y * ny) > 0 else -1.0
        return p.x * 10, p.y * 10, nx, ny, conv * k / 10.0

    out = {"doc": doc.name, "version": doc.dataFile.versionNumber, "modified": doc.isModified,
           "perimeter_mm": round(total, 2), "mode": MODE}
    if MODE == "perimeter":
        out["insets"] = INSETS
        rows, s = [], 0.0
        while s < total - 1e-6:
            x, y, nx, ny, kap = station(s)
            zs = []
            for u in INSETS:
                h = hits(x + nx * u, y + ny * u)
                zs.append(round(max(h), 3) if h else None)
            rows.append([round(s, 2), round(x, 3), round(y, 3), round(nx, 5), round(ny, 5), round(kap, 6), zs])
            s += STEP
        out["stations"] = rows
    elif MODE == "ring":
        out["ring"] = [[round(x, 4), round(y, 4)] for x, y in ring]
    elif MODE == "curvature":
        out["windows"] = []
        for a, b in WINDOWS:
            best, s = None, a
            while s <= b:
                x, y, nx, ny, kap = station(s)
                if best is None or kap > best[3]: best = [round(s, 2), round(x, 3), round(y, 3), kap, round(nx, 5), round(ny, 5)]
                s += 0.2
            best[3] = round(1.0 / best[3], 3) if best[3] > 0 else None     # tightest outside radius, mm
            out["windows"].append(best)
    else:
        secs = []
        for s in SPOTS:
            x, y, nx, ny, kap = station(s)
            prof, u = [], 0.05
            while u <= SEC_LEN + 1e-9:
                h = hits(x + nx * u, y + ny * u)
                prof.append([round(u, 3), round(max(h), 3) if h else None, round(min(h), 3) if h else None])
                u += SEC_STEP
            secs.append({"s": s, "x": round(x, 3), "y": round(y, 3), "nx": round(nx, 5), "ny": round(ny, 5),
                         "k": round(kap, 6), "profile": prof})
        out["sections"] = secs
    out["seconds"] = round(time.time() - t_start, 1)
    print(json.dumps(out))
