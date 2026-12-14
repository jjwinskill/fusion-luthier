"""edge_radii.py: the plan radii along the blank's top edge, from Fusion's own curve maths (exact, not from samples).
Read-only. Prints the tightest spots (local curvature peaks below MAX_R), the minimum radius, and the number of
bends (where the edge changes bending direction, ignoring stretches straighter than STRAIGHT_R) and where they are. Points are given
in the design frame (x = Fusion X, y = -Fusion Y), in mm. Standalone (MCP or Scripts and Add-ins), readOnly."""
import adsk.core, adsk.fusion, json, math

DOC_NAME = "offset-fly"
COMP, BODY = "Body", "Body blank"
N, MAX_R, STRAIGHT_R = 6000, 30.0, 3000.0       # samples; report peaks tighter than MAX_R mm

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r}")
    comp = next(c for c in design.allComponents if c.name == COMP)
    body = comp.bRepBodies.itemByName(BODY)
    top = max(body.faces, key=lambda f: f.pointOnFace.z)
    edge = top.edges.item(0)
    ev = edge.evaluator
    ok, t0, t1 = ev.getParameterExtents()
    ts = [t0 + (t1 - t0) * i / N for i in range(N)]
    _, pts = ev.getPointsAtParameters(ts)
    _, tans = ev.getTangents(ts)
    _, dirs, ks = ev.getCurvatures(ts)
    signed = []
    for tg, d, k in zip(tans, dirs, ks):
        z = tg.x * d.y - tg.y * d.x                 # turning left (+) or right (-) in plan
        signed.append(k * (1 if z >= 0 else -1) * 0.1)   # 1/cm -> 1/mm
    xy = [(round(p.x * 10, 2), round(-p.y * 10, 2)) for p in pts]
    peaks = []
    for i in range(N):
        a, b, c = abs(signed[i - 1]), abs(signed[i]), abs(signed[(i + 1) % N])
        if b >= a and b > c and b > 1 / MAX_R:
            peaks.append({"r_mm": round(1 / b, 2), "turn": "+" if signed[i] > 0 else "-", "at": xy[i]})
    thr = 1 / STRAIGHT_R
    sg = [(i, 1 if v > thr else -1) for i, v in enumerate(signed) if abs(v) > thr]
    infl = [xy[sg[j][0]] for j in range(len(sg)) if sg[j][1] != sg[j - 1][1]]
    bends = len(infl)
    imax = max(range(N), key=lambda i: abs(signed[i]))
    length = sum(math.dist(xy[i], xy[(i + 1) % N]) for i in range(N))
    print(json.dumps({"edge_length_mm": round(length, 1), "min_r_mm": round(1 / abs(signed[imax]), 2),
                      "min_r_at": xy[imax], "bends": bends, "inflections": infl,
                      "peaks": sorted(peaks, key=lambda p: p["r_mm"])}))
