"""top_grid.py: read-only. The heights of the top, for P5's baseline and the P14 rows "Crest" and "Top-edge height":
ray probes from above every GRID mm over the outline (one cell past it, for drawings), and the top edge sampled EDGE_IN mm inside the outline every
EDGE_STEP mm round it [E1-M6]. TARGET names the body whose hits count: "Dome surface" while the Form is the top (S6),
"Body blank" once the Split has cut it (S7 on); the highest hit on it is the top. Also lists the Form's cage points.
Run it with readOnly: true, or: python3 fusion/lib/fusion_mcp.py script fusion/checks/top_grid.py --readonly
Writes <project>/fusion/state/top_grid.json (tools/dome/contour_sheet.py draws it) and prints a summary."""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
TARGET = "Dome surface"
GRID, EDGE_IN, EDGE_STEP = 5.0, 2.0, 5.0       # mm
N_SAMPLE = 2000

def inside(p, ring):
    x, y, c = p[0], p[1], False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    root = design.rootComponent
    P, Vc = adsk.core.Point3D.create, adsk.core.Vector3D.create
    sk = root.sketches.itemByName("LAYOUT_outline")
    ev = sk.sketchCurves.sketchFixedSplines.item(0).worldGeometry.evaluator
    _, t0, t1 = ev.getParameterExtents()
    _, pts = ev.getPointsAtParameters([t0 + (t1 - t0) * k / N_SAMPLE for k in range(N_SAMPLE)])
    ring = [(p.x * 10.0, p.y * 10.0) for p in pts]

    def top(x, y):
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(x / 10.0, y / 10.0, 30.0), Vc(0, 0, -1),
                                      adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        z = [hp.item(k).z * 10.0 for k in range(hp.count) if found.item(k).body.name == TARGET]
        return round(max(z), 3) if z else None

    xs_, ys_ = [p[0] for p in ring], [p[1] for p in ring]
    gx = [GRID * k for k in range(math.floor(min(xs_) / GRID) - 1, math.ceil(max(xs_) / GRID) + 2)]
    gy = [GRID * k for k in range(math.floor(min(ys_) / GRID) - 1, math.ceil(max(ys_) / GRID) + 2)]
    ins = [[inside((x, y), ring) for x in gx] for y in gy]
    z = [[top(x, y) for x in gx] for y in gy]    # one cell past the outline too, so a drawing can clip to it

    area2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))
    side = 1.0 if area2 > 0 else -1.0             # counter-clockwise: inside is to the left of travel
    edge, s, nxt = [], 0.0, 0.0
    for k in range(N_SAMPLE):
        a, b = ring[k - 1], ring[(k + 1) % N_SAMPLE]
        if k: s += math.dist(ring[k - 1], ring[k])
        if s + 1e-9 < nxt: continue
        nxt += EDGE_STEP
        tx, ty = b[0] - a[0], b[1] - a[1]
        n = math.hypot(tx, ty)
        px, py = ring[k][0] - side * ty / n * EDGE_IN, ring[k][1] + side * tx / n * EDGE_IN
        edge.append([round(s, 1), round(px, 2), round(py, 2), top(px, py)])

    cage = []
    for c in design.allComponents:
        for f in c.features.formFeatures:
            for b in f.tSplineBodies:
                cage += [[round(v.geometry.x * 10, 2), round(v.geometry.y * 10, 2), round(v.geometry.z * 10, 3)]
                         for v in b.vertices]
    flat = [(v, x, y) for row, mrow, y in zip(z, ins, gy) for v, m, x in zip(row, mrow, gx) if m and v is not None]
    ez = [e[3] for e in edge if e[3] is not None]
    out = {"target": TARGET, "version": doc.dataFile.versionNumber if doc.isSaved else None,
           "modified": doc.isModified, "grid_mm": GRID, "xs": gx, "ys": gy, "z": z,
           "inside": ["".join("1" if m else "0" for m in r) for r in ins],
           "edge_in_mm": EDGE_IN, "edge": edge, "cage": cage, "ring": [[round(x, 2), round(y, 2)] for x, y in ring[::4]]}
    with open(os.path.join(PROJECT, "fusion", "state", "top_grid.json"), "w") as fh: fh.write(json.dumps(out))
    crest = max(flat)
    print(json.dumps({"target": TARGET, "points": len(flat), "missed": sum(1 for r, m in zip(z, ins) for v, k in zip(r, m) if k and v is None),
                      "crest": {"z": crest[0], "x": crest[1], "y": crest[2]}, "lowest": min(flat)[0],
                      "edge": {"n": len(edge), "min": min(ez), "max": max(ez)}, "cage_points": len(cage)}))
