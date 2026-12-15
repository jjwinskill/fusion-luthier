"""s06_dome.py: P34 step 6, stage S6, the Form set-up (`playbooks/body/dome-crease-edges.md`, "Set up the Form").
In Body: one Form, "Dome (Form)", started from a plane over the outline, 8 x 8 faces (9 x 9 points, Strater's known-good
cage [C0]), all four-sided, symmetry off. Starting heights come from a few design numbers, never a height map [D-039]:
  - the outer ring of points at the edge heights (`edge_h_*`, draft 11's, starting points only [D-006, D-039]), each
    point taking the height of the nearest outline spot, interpolated along the outline between the landmarks;
  - a level spine just under `t_blank`: the rows under the bridge plate and both pickups, and the pocket and heel zone
    (the centre point over the floor under the neck) [B1-D2]; the crest stays under `t_blank` [B1-P4];
  - every other point eased from its nearest edge height up to the spine (steepest at the edge, level into the spine).
Then the shape goes in: on offset-fly, roughed in by `s06b_rough_in.py` from a proposal (D-108, which replaced D-007's hand sculpting). Inside it, `design.timeline` raises: read it before startEdit or after finishEdit [A3].
One feature, so no group (Fusion needs two [A3]); the feature carries the stage name in the report.
TRIAL = True rolls everything back after the report (the script raises on purpose).
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s06.json"""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s06 dome", "Body"
NAME, SURFACE = "Dome (Form)", "Dome surface"
TRIAL = False
MM = 0.1                                        # API lengths are cm: 1 mm = 0.1 cm
def mm(v): return v * MM
H = adsk.fusion.FeatureHealthStates

OVERHANG = 30.0     # mm past the outline's box on every side; the rule is >= 25 [B1-D1]; 5 spare for outline edits (P7)
FACES = (8, 8)      # across (X), along (Y) [C0]; grow only by whole loops, cap about 8 x 10 [B1-Rec1]
CREST_GAP = 0.1     # mm: the spine sits just under t_blank, so the Form never lies on the blank's top face
                    # (a tangent or coincident face is where Split fails [B1-R4])
EDGE_H = {          # outline landmark (outline-nurbs.json "named_mm", Fusion frame) -> its edge-height parameter
    "mouth_bass": "edge_h_mouths", "horn_bass_inner": "edge_h_horn_bass_inner", "horn_bass_tip": "edge_h_horn_bass_tip",
    "shoulder_bass": "edge_h_shoulder_bass", "waist_bass": "edge_h_waist_bass", "bout_bass": "edge_h_bout_bass",
    "tail": "edge_h_tail", "bout_treble": "edge_h_bout_treble", "waist_treble": "edge_h_waist_treble",
    "shoulder_treble": "edge_h_shoulder_treble", "horn_treble_tip": "edge_h_horn_treble_tip",
    "cutaway_treble": "edge_h_cutaway_treble", "mouth_treble": "edge_h_mouths",
    "floor_apex": "edge_h_mouths"}              # the floor under the neck runs mouth to mouth
N_SAMPLE = 2000     # points round the outline, from the sketch's own curve

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5)
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def inside(p, ring):  # even-odd test against the sampled outline
    x, y, c = p[0], p[1], False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def nearest(p, ring):
    best, bi = 1e18, 0
    for i, q in enumerate(ring):
        d = (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2
        if d < best: best, bi = d, i
    return bi, math.sqrt(best)

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    root = design.rootComponent
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    if comp is None: raise RuntimeError(f"component {COMP!r} missing: run S2")
    if comp.features.formFeatures.count: raise RuntimeError(f"{COMP} already has a Form: S6 has run (P5 edits it)")
    if comp.bRepBodies.itemByName("Body blank") is None: raise RuntimeError("no 'Body blank': run S5 first")
    sk = root.sketches.itemByName("LAYOUT_outline")
    if sk is None or sk.sketchCurves.sketchFixedSplines.count != 1: raise RuntimeError("LAYOUT_outline's fixed spline missing (S4)")
    up = design.userParameters
    def pmm(name):
        p = up.itemByName(name)
        if p is None: raise RuntimeError(f"parameter {name!r} missing: run S1")
        return p.value * 10.0
    t_blank = pmm("t_blank")
    h_c = t_blank - CREST_GAP
    with open(os.path.join(PROJECT, "design", "outline", "outline-nurbs.json")) as fh:
        named = json.load(fh)["named_mm"]

    # The outline, from the sketch's own curve (Fusion frame, mm), and the edge height along it.
    crv = sk.sketchCurves.sketchFixedSplines.item(0).worldGeometry
    ev = crv.evaluator
    _, t0, t1 = ev.getParameterExtents()
    _, pts = ev.getPointsAtParameters([t0 + (t1 - t0) * k / N_SAMPLE for k in range(N_SAMPLE)])
    ring = [(p.x * 10.0, p.y * 10.0) for p in pts]
    arc = [0.0]
    for a, b in zip(ring, ring[1:] + ring[:1]): arc.append(arc[-1] + math.dist(a, b))
    total = arc[-1]
    marks = sorted((arc[nearest(named[n], ring)[0]], pmm(par), n) for n, par in EDGE_H.items())
    def edge_h(i):                               # linear in arc length between landmarks, round the ring
        s = arc[i]
        for (sa, ha, _), (sb, hb, _) in zip(marks, marks[1:] + [(marks[0][0] + total,) + marks[0][1:]]):
            if sa <= s <= sb or sa <= s + total <= sb:
                ss = s if sa <= s <= sb else s + total
                return ha + (hb - ha) * (ss - sa) / (sb - sa)
        return marks[0][1]

    # The plane: centred across on the strings (X = 0) so a column runs down the centreline; along Y on the box.
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    half_x = max(-min(xs), max(xs)) + OVERHANG
    y0, y1 = min(ys) - OVERHANG, max(ys) + OVERHANG
    nx, ny = FACES
    dx, dy = 2 * half_x / nx, (y1 - y0) / ny
    cols = [-half_x + dx * i for i in range(nx + 1)]
    rows = [y0 + dy * j for j in range(ny + 1)]

    # The spine: under the bridge plate and both pickups, and the pocket and heel zone [B1-D2].
    y_stud, y_pocket, y_tip = -pmm("stud_y"), -pmm("pocket_end_y"), -pmm("tongue_tip_y")
    sp_cols = [i for i, x in enumerate(cols) if abs(x) <= pmm("pu_l_bridge") / 2 + dx / 2]
    sp_rows = [j for j, y in enumerate(rows) if y_stud - dy / 2 <= y <= y_pocket + dy / 2]
    heel = [(i, j) for i, x in enumerate(cols) for j, y in enumerate(rows)
            if abs(x) <= pmm("pocket_w") / 2 and y_pocket < y <= y_tip]
    spine = {(i, j) for i in sp_cols for j in sp_rows} | set(heel)
    rx0, rx1 = cols[sp_cols[0]], cols[sp_cols[-1]]
    ry0, ry1 = rows[sp_rows[0]], rows[sp_rows[-1]]

    target, role = {}, {}
    for i, x in enumerate(cols):
        for j, y in enumerate(rows):
            k, d_out = nearest((x, y), ring)
            e = edge_h(k)
            if (i, j) in spine:
                target[(i, j)], role[(i, j)] = h_c, "spine"
            elif i in (0, nx) or j in (0, ny) or not inside((x, y), ring):
                target[(i, j)], role[(i, j)] = e, "ring" if (i in (0, nx) or j in (0, ny)) else "outside"
            else:
                d_sp = math.hypot(max(rx0 - x, 0, x - rx1), max(ry0 - y, 0, y - ry1))
                t = d_out / (d_out + d_sp)
                target[(i, j)], role[(i, j)] = e + (h_c - e) * (1 - (1 - t) ** 2), "eased"
    if max(target.values()) > t_blank: raise RuntimeError("a starting height is above t_blank")

    start = tl.count
    form = comp.features.formFeatures.add()
    P, Vc = adsk.core.Point3D.create, adsk.core.Vector3D.create
    inp = form.tSplineBodies.createPlaneInput(P(mm(-half_x), mm(y0), 0), Vc(1, 0, 0), Vc(0, 1, 0),
                                              mm(2 * half_x), mm(y1 - y0))
    inp.xFaceCount, inp.yFaceCount = nx, ny
    inp.isXSymmetric = inp.isYSymmetric = inp.isZSymmetric = False
    moved = 0
    form.startEdit()
    try:
        tsb = form.tSplineBodies.addByShapeInput(inp)
        tsb.name = SURFACE
        for v in tsb.vertices:
            g = v.geometry
            i, j = round((g.x * 10.0 + half_x) / dx), round((g.y * 10.0 - y0) / dy)
            v.move(Vc(0, 0, mm(target[(i, j)])))  # the plane starts at Z 0; every target is > 0
            moved += 1
    finally:
        form.finishEdit()
    form.name = NAME

    # Read back: the cage (count, four-sided, no stars) and every point's height.
    tsb = form.tSplineBodies.item(0)
    valence = {}
    worst = 0.0
    for v in tsb.vertices:
        g = v.geometry
        i, j = round((g.x * 10.0 + half_x) / dx), round((g.y * 10.0 - y0) / dy)
        worst = max(worst, abs(g.z * 10.0 - target[(i, j)]))
        n = len(v.edges)
        valence[n] = valence.get(n, 0) + 1
    face_sides = sorted({len(f.edges) for f in tsb.faces})
    sbody = form.bodies.item(0)
    sbody.name = SURFACE

    # The surface itself at a few named places: ray from above, hit on the dome surface only.
    def zs(x, y):
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(mm(x), mm(y), mm(300)), Vc(0, 0, -1),
                                      adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        hits = [hp.item(k).z * 10.0 for k in range(hp.count) if found.item(k).body.name == sbody.name]
        return round(max(hits), 2) if hits else None
    edge_now = {n: {"edge_h": round(pmm(par), 1), "surface": zs(*named[n])} for n, par in EDGE_H.items()}
    def rect(xa, xb, ya, yb, n=5):
        v = [zs(xa + (xb - xa) * a / (n - 1), ya + (yb - ya) * b / (n - 1)) for a in range(n) for b in range(n)]
        v = [z for z in v if z is not None]
        return {"min": min(v), "max": max(v), "range": round(max(v) - min(v), 2)}
    pu_l, pu_w = pmm("pu_l_bridge"), pmm("pu_w_bridge")
    seats = {"bridge_plate": rect(-41.2, 47.6, y_stud - 23.5, y_stud + 16.5),   # plate_seat's x span (VS-100N), y from the studs
             "pu_bridge": rect(-pu_l / 2, pu_l / 2, -pmm("pu_y_bridge") - pu_w / 2, -pmm("pu_y_bridge") + pu_w / 2),
             "pu_neck": rect(-pu_l / 2, pu_l / 2, -pmm("pu_y_neck") - pu_w / 2, -pmm("pu_y_neck") + pu_w / 2),
             "pocket": rect(-pmm("pocket_w") / 2, pmm("pocket_w") / 2, y_pocket, y_tip - 5)}
    crest = max((zs(x, y) or 0, x, y) for x in range(-150, 151, 20) for y in range(-100, 331, 20) if inside((x, y), ring))

    end = tl.count - 1
    out = {"stage": STAGE, "trial": TRIAL, "feature": form.name, "health": int(form.healthState),
           "plane_mm": {"x": [round(-half_x, 2), round(half_x, 2)], "y": [round(y0, 2), round(y1, 2)]},
           "overhang_mm": {"bass": round(min(xs) + half_x, 2), "treble": round(half_x - max(xs), 2),
                           "tail": round(min(ys) - y0, 2), "neck": round(y1 - max(ys), 2)},
           "cage": {"faces": tsb.faces.count, "points": tsb.vertices.count, "face_sides": face_sides,
                    "valence": valence, "moved": moved, "worst_readback_mm": round(worst, 4)},
           "spacing_mm": [round(dx, 2), round(dy, 2)], "cols_mm": [round(c, 2) for c in cols],
           "rows_mm": [round(r, 2) for r in rows], "t_blank": t_blank, "spine_h": round(h_c, 2),
           "heights": [[round(target[(i, j)], 2) for i in range(nx + 1)] for j in range(ny + 1)],
           "roles": [[role[(i, j)][0] for i in range(nx + 1)] for j in range(ny + 1)],   # r ring, o outside, s spine, e eased
           "surface_body": {"name": sbody.name, "solid": sbody.isSolid, "area_cm2": round(sbody.area, 2)},
           "edge_heights": edge_now, "seats": seats, "crest_20mm_grid": {"z": crest[0], "x": crest[1], "y": crest[2]},
           "max_control_z": round(max(target.values()), 2), "features": end - start + 1,
           "timeline": tl.count, "unhealthy": unhealthy(tl)}
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose")
