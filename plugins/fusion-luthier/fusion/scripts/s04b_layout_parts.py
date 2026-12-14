"""s04b_layout_parts.py: the rest of the root layout sketches (P34 step 4). Run once (set DRY_RUN = False).
- LAYOUT_neck_joint: pocket `pocket_w` wide from the heel end (`heel_end_y`), rear corners `pocket_r`, sides running to the
  outline (they meet it at the mouths), closed by the NiteFly arc of the projected outline; neck-screw points: rear pair
  `screw_across` apart, `screw_rear_from_end` from the heel end; front pair at `screw_front_bass_x` / `screw_front_treble_x`,
  `screw_inset` in from the arc.
- LAYOUT_pickups: the two routes, `pu_l_*` x `pu_w_*`, corners `pu_r_*`, centred on the strings at `pu_y_*`.
- LAYOUT_controls: pot holes (`vol_*`, `tone_*`, `pot_hole_d`), toggle hole and relief (`toggle_*`), the rear cavity
  (`cav_*`), the side-jack point and its facing (`jack_*`). Strap buttons wait for OPEN-07.
- LAYOUT_trem: the stud-insert points (`stud_y`, `stud_sp`). The route outlines come at S11, after check C-10.
- LAYOUT_crease: line, arc, line (D-040): the first line continues the bass arm's underside into the body at plan direction
  `crease_a1` (dimensioned from the centreline as 90 deg - crease_a1), `crease_l1` long, from the outline's named point fit_14 (linked); arc `crease_r`; second line at
  `crease_a2` (crease_a2 - 90 deg from the centreline) to `crease_y_end`.
Fusion frame: X = x, Y = -y (design y). Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s04b.json"""
import adsk.core, adsk.fusion, json, math, os

DRY_RUN = False                                 # True: build, report, then roll back on purpose
PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
STAGE = "s04b layout parts"
START_NAME = "fit_14"                           # the crease's start: LAYOUT_outline's sketch point with this name (s04_layout.py)
H = adsk.fusion.FeatureHealthStates
DIM = adsk.fusion.DimensionOrientations
def P(x_mm, y_mm): return adsk.core.Point3D.create(x_mm / 10, y_mm / 10, 0)   # Fusion-frame mm -> cm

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

def free_entities(sk):
    """Sketch curves and points that aren't fully constrained (projected, linked geometry counts as fixed)."""
    free = []
    for c in sk.sketchCurves:
        if not c.isReference and not c.isFullyConstrained: free.append(type(c).__name__)
    for p in sk.sketchPoints:
        ce = getattr(p, "connectedEntities", None)
        if not p.isReference and not p.isFullyConstrained and (ce is None or ce.count == 0):
            free.append("SketchPoint")
    return free

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    comp = design.rootComponent
    names = ("LAYOUT_neck_joint", "LAYOUT_pickups", "LAYOUT_controls", "LAYOUT_trem", "LAYOUT_crease")
    for n in names:
        if comp.sketches.itemByName(n): raise RuntimeError(f"{n!r} already exists; S4b runs once")
    outline_sk = comp.sketches.itemByName("LAYOUT_outline")
    if outline_sk is None: raise RuntimeError("LAYOUT_outline missing: run s04_layout.py first")
    sc = outline_sk.sketchCurves                  # the exact copy is a fixed spline (D-104); older builds had a fitted one
    outline = sc.sketchFixedSplines.item(0) if sc.sketchFixedSplines.count else sc.sketchFittedSplines.item(0)
    start_pt = next((q for q in outline_sk.sketchPoints
                     if (a := q.attributes.itemByName("fusion-luthier", "name")) is not None and a.value == START_NAME), None)
    if start_pt is None: raise RuntimeError(f"LAYOUT_outline has no point named {START_NAME!r}: rebuild it with s04_layout.py")
    ups = design.userParameters
    def v(n): return ups.itemByName(n).value * 10              # mm (lengths)
    start, out = tl.count, {"stage": STAGE, "dry_run": DRY_RUN}

    # outline samples (Fusion frame, mm) for initial placements
    ev = outline.geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
    OS = []
    for k in range(4000):
        t = t0 + (t1 - t0) * k / 4000
        q = ev.getPointAtParameter(t)[1]; d1 = ev.getFirstDerivative(t)[1]
        OS.append((q.x * 10, q.y * 10, math.degrees(math.atan2(d1.y, d1.x))))
    def arc_y(x, ylo, yhi):   # outline Y at x within a Y band (the floor arc)
        c = [(abs(p[0] - x), p[1]) for p in OS if ylo <= p[1] <= yhi]
        return min(c)[1]

    def new_sketch(name):
        sk = comp.sketches.add(comp.xYConstructionPlane); sk.name = name
        lines = sk.sketchCurves.sketchLines
        cl = lines.addByTwoPoints(sk.originPoint, P(0, v("scale"))); cl.isConstruction = True
        sk.geometricConstraints.addVertical(cl)
        sk.sketchDimensions.addDistanceDimension(sk.originPoint, cl.endSketchPoint, DIM.VerticalDimensionOrientation, P(-15, v("scale") / 2)).parameter.expression = "scale"
        return sk, cl

    def point_at(sk, cl, x_expr, y_expr, x_mm, Y_mm):
        """A sketch point at (x_mm, Y_mm), dimensioned from the origin by expressions (magnitudes)."""
        pt = sk.sketchPoints.add(P(x_mm, Y_mm)); dims = sk.sketchDimensions
        if abs(x_mm) < 1e-6: sk.geometricConstraints.addCoincident(pt, cl)
        else: dims.addDistanceDimension(sk.originPoint, pt, DIM.HorizontalDimensionOrientation, P(x_mm / 2, Y_mm + 4)).parameter.expression = x_expr
        dims.addDistanceDimension(sk.originPoint, pt, DIM.VerticalDimensionOrientation, P(x_mm + 4, Y_mm / 2)).parameter.expression = y_expr
        return pt

    def rounded_rect(sk, cl, centre, w_expr, h_expr, r_expr, cx, cy, w, h, r):
        """Rectangle centred on `centre`, sides offset by expressions, four corner fillets of r_expr."""
        lines, gc, dims = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions
        rect = lines.addTwoPointRectangle(P(cx - w / 2, cy - h / 2), P(cx + w / 2, cy + h / 2))
        L = [rect.item(i) for i in range(4)]
        horiz = [l for l in L if abs(l.startSketchPoint.geometry.y - l.endSketchPoint.geometry.y) < 1e-9]
        vert = [l for l in L if l not in horiz]
        bottom, top = sorted(horiz, key=lambda l: l.startSketchPoint.geometry.y)
        left, right = sorted(vert, key=lambda l: l.startSketchPoint.geometry.x)
        for l in (top, bottom): gc.addHorizontal(l)                # addTwoPointRectangle adds no constraints through the API [A3]
        for l in (left, right): gc.addVertical(l)
        dims.addOffsetDimension(top, centre, P(cx + w / 2 + 3, cy + h / 4)).parameter.expression = f"({h_expr}) / 2"
        dims.addOffsetDimension(bottom, centre, P(cx + w / 2 + 3, cy - h / 4)).parameter.expression = f"({h_expr}) / 2"
        dims.addOffsetDimension(left, centre, P(cx - w / 4, cy + h / 2 + 3)).parameter.expression = f"({w_expr}) / 2"
        dims.addOffsetDimension(right, centre, P(cx + w / 4, cy + h / 2 + 3)).parameter.expression = f"({w_expr}) / 2"
        corners = [(bottom, left), (bottom, right), (top, left), (top, right)]
        arcs = []
        for a, b in corners:                                   # a horizontal, b vertical: the corner is (b's x, a's y)
            pa = adsk.core.Point3D.create(b.startSketchPoint.geometry.x, a.startSketchPoint.geometry.y, 0)
            arcs.append(sk.sketchCurves.sketchArcs.addFillet(a, pa, b, pa, r / 10))
        for arc in arcs:
            dims.addRadialDimension(arc, P(cx, cy)).parameter.expression = r_expr
        diag = {"lines_fc": [l.isFullyConstrained for l in (top, bottom, left, right)], "arcs_fc": [a.isFullyConstrained for a in arcs],
                "centre_fc": centre.isFullyConstrained, "arc_constraints": [[type(c).__name__ for c in a.geometricConstraints] for a in arcs[:1]],
                "line_constraints": [type(c).__name__ for c in top.geometricConstraints]}
        return {"diag": diag, "w": round((right.startSketchPoint.geometry.x - left.startSketchPoint.geometry.x) * 10, 3),
                "h": round((top.startSketchPoint.geometry.y - bottom.startSketchPoint.geometry.y) * 10, 3)}

    # --- LAYOUT_neck_joint ---
    sk, cl = new_sketch("LAYOUT_neck_joint")
    lines, gc, dims = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions
    proj = sk.project2([outline], True)[0]
    Yh, w, r = -v("heel_end_y"), v("pocket_w"), v("pocket_r")
    yb, yt = arc_y(-w / 2, Yh + 20, 300), arc_y(w / 2, Yh + 10, 300)
    left = lines.addByTwoPoints(P(-w / 2, Yh), P(-w / 2, yb))
    right = lines.addByTwoPoints(P(w / 2, Yh), P(w / 2, yt))
    rear = lines.addByTwoPoints(left.startSketchPoint, right.startSketchPoint)
    gc.addVertical(left); gc.addVertical(right); gc.addHorizontal(rear)
    gc.addCoincident(left.endSketchPoint, proj); gc.addCoincident(right.endSketchPoint, proj)
    gc.addSymmetry(left, right, cl)
    dims.addOffsetDimension(left, right, P(0, Yh + 30)).parameter.expression = "pocket_w"
    dims.addOffsetDimension(rear, sk.originPoint, P(-w, Yh / 2)).parameter.expression = "-heel_end_y"
    a1 = sk.sketchCurves.sketchArcs.addFillet(rear, rear.startSketchPoint.geometry, left, left.startSketchPoint.geometry, r / 10)
    a2 = sk.sketchCurves.sketchArcs.addFillet(rear, rear.endSketchPoint.geometry, right, right.startSketchPoint.geometry, r / 10)
    for a in (a1, a2): dims.addRadialDimension(a, P(0, Yh + 5)).parameter.expression = "pocket_r"
    sa, sr = v("screw_across"), v("screw_rear_from_end")
    p1 = sk.sketchPoints.add(P(-sa / 2, Yh + sr)); p2 = sk.sketchPoints.add(P(sa / 2, Yh + sr))
    gc.addHorizontalPoints(p1, p2); gc.addSymmetry(p1, p2, cl)
    dims.addDistanceDimension(p1, p2, DIM.HorizontalDimensionOrientation, P(0, Yh + sr + 4)).parameter.expression = "screw_across"
    dims.addOffsetDimension(rear, p1, P(-sa / 2 - 4, Yh + sr / 2)).parameter.expression = "screw_rear_from_end"
    screws = {"rear_bass": p1, "rear_treble": p2}
    cands = [p for p in OS if Yh + 10 <= p[1] <= 300 and -40 <= p[0] <= 40]          # the floor arc, sampled
    inset = {}
    for key, xn, yn, xexpr in (("front_bass", "screw_front_bass_x", "screw_front_bass_y", "-screw_front_bass_x"),
                               ("front_treble", "screw_front_treble_x", "screw_front_treble_y", "screw_front_treble_x")):
        # placed by value (D-034's design positions); Fusion won't make a point keep a distance from a projected spline
        x, Y = v(xn), -v(yn)
        ps = sk.sketchPoints.add(P(x, Y))
        dims.addDistanceDimension(sk.originPoint, ps, DIM.HorizontalDimensionOrientation, P(x / 2, Y - 4)).parameter.expression = xexpr
        dims.addDistanceDimension(sk.originPoint, ps, DIM.VerticalDimensionOrientation, P(x + 4, Y / 2)).parameter.expression = f"abs({yn})"
        inset[key] = round(min(math.hypot(p[0] - x, p[1] - Y) for p in cands), 2)
        screws[key] = ps
    out["neck_joint"] = {"screws_design_mm": {k: [round(p.geometry.x * 10, 2), round(-p.geometry.y * 10, 2)] for k, p in screws.items()},
                         "pocket_side_ends_design_mm": [[round(l.endSketchPoint.geometry.x * 10, 2), round(-l.endSketchPoint.geometry.y * 10, 2)] for l in (left, right)],
                         "front_inset_mm": inset, "profiles": sk.profiles.count, "free": free_entities(sk)}

    # --- LAYOUT_pickups ---
    sk, cl = new_sketch("LAYOUT_pickups")
    pk = {}
    for pos in ("neck", "bridge"):
        Yc = -v(f"pu_y_{pos}")
        c = point_at(sk, cl, None, f"abs(pu_y_{pos})", 0, Yc)
        pk[pos] = rounded_rect(sk, cl, c, f"pu_l_{pos}", f"pu_w_{pos}", f"pu_r_{pos}", 0, Yc, v(f"pu_l_{pos}"), v(f"pu_w_{pos}"), v(f"pu_r_{pos}"))
        pk[pos]["centre_design_y"] = round(-c.geometry.y * 10, 2)
    out["pickups"] = {"routes": pk, "free": free_entities(sk)}

    # --- LAYOUT_controls ---
    sk, cl = new_sketch("LAYOUT_controls")
    lines, gc, dims, circles = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions, sk.sketchCurves.sketchCircles
    ctr = {}
    for nm, d_expr, extra in (("vol", "pot_hole_d", None), ("tone", "pot_hole_d", None), ("toggle", "toggle_hole_d", "toggle_relief_d")):
        x, Y = v(f"{nm}_x"), -v(f"{nm}_y")
        c = point_at(sk, cl, f"{nm}_x", f"{nm}_y", x, Y)
        circ = circles.addByCenterRadius(c, v(d_expr) / 20)
        dims.addDiameterDimension(circ, P(x + 6, Y + 6)).parameter.expression = d_expr
        if extra:
            c2 = circles.addByCenterRadius(c, v(extra) / 20); c2.isConstruction = True
            dims.addDiameterDimension(c2, P(x - 12, Y - 12)).parameter.expression = extra
        ctr[nm] = [round(c.geometry.x * 10, 2), round(-c.geometry.y * 10, 2)]
    cx, cY = v("cav_x"), -v("cav_y")
    cc = point_at(sk, cl, "cav_x", "cav_y", cx, cY)
    cav = rounded_rect(sk, cl, cc, "cav_w", "cav_h", "cav_r", cx, cY, v("cav_w"), v("cav_h"), v("cav_r"))
    jx, jY = v("jack_x"), -v("jack_y")
    jp = point_at(sk, cl, "jack_x", "jack_y", jx, jY)
    fa = math.radians(-ups.itemByName("jack_facing").value * 180 / math.pi)        # out (+x) and toward the tail (-Y)
    jl = lines.addByTwoPoints(jp, P(jx + 20 * math.cos(fa), jY + 20 * math.sin(fa))); jl.isConstruction = True
    dims.addDistanceDimension(jl.startSketchPoint, jl.endSketchPoint, DIM.AlignedDimensionOrientation, P(jx + 14, jY - 4)).parameter.expression = "20 mm"
    dims.addAngularDimension(jl, cl, P(jx + 6, jY - 14)).parameter.expression = "jack_facing"
    ctr["jack"] = [round(jx, 2), round(-jY, 2)]
    out["controls"] = {"centres_design_mm": ctr, "cavity": cav, "free": free_entities(sk)}

    # --- LAYOUT_trem ---
    sk, cl = new_sketch("LAYOUT_trem")
    gc, dims = sk.geometricConstraints, sk.sketchDimensions
    sY, ss = -v("stud_y"), v("stud_sp")
    s1 = sk.sketchPoints.add(P(-ss / 2, sY)); s2 = sk.sketchPoints.add(P(ss / 2, sY))
    gc.addHorizontalPoints(s1, s2); gc.addSymmetry(s1, s2, cl)
    dims.addDistanceDimension(s1, s2, DIM.HorizontalDimensionOrientation, P(0, sY - 4)).parameter.expression = "stud_sp"
    dims.addDistanceDimension(sk.originPoint, s1, DIM.VerticalDimensionOrientation, P(-ss / 2 - 4, sY / 2)).parameter.expression = "-stud_y"
    out["trem"] = {"studs_design_mm": [[round(p.geometry.x * 10, 2), round(-p.geometry.y * 10, 2)] for p in (s1, s2)], "free": free_entities(sk)}

    # --- LAYOUT_crease ---
    sk, cl = new_sketch("LAYOUT_crease")
    lines, gc, dims = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions
    proj = sk.project2([outline], True)[0]
    a1 = ups.itemByName("crease_a1").value; a2 = ups.itemByName("crease_a2").value     # radians, design-frame plan directions
    d1 = (math.cos(-a1), math.sin(-a1)); d2 = (math.cos(-a2), math.sin(-a2))            # Fusion frame
    # start: the outline's named point fit_14, where the bass arm's underside enters the body; the underside runs at
    # about crease_a1 overall (parameters.md). Fusion won't make a line tangent to a projected spline.
    fp = start_pt
    sp_ref = sk.project2([fp], True)[0]
    S = (fp.geometry.x * 10, fp.geometry.y * 10)
    L1, R = v("crease_l1"), v("crease_r")
    P1 = (S[0] + L1 * d1[0], S[1] + L1 * d1[1])
    rn1 = (d1[1], -d1[0]); rn2 = (d2[1], -d2[0])                                     # right normals (a right turn in Fusion)
    C = (P1[0] + R * rn1[0], P1[1] + R * rn1[1])
    P2 = (C[0] - R * rn2[0], C[1] - R * rn2[1])
    Yend = -v("crease_y_end"); tt = (Yend - P2[1]) / d2[1]
    E = (P2[0] + tt * d2[0], P2[1] + tt * d2[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    s_ = ((E[0] - S[0]) * d2[1] - (E[1] - S[1]) * d2[0]) / den
    I = (S[0] + s_ * d1[0], S[1] + s_ * d1[1])
    l1 = lines.addByTwoPoints(P(S[0], S[1]), P(I[0], I[1]))
    l2 = lines.addByTwoPoints(l1.endSketchPoint, P(E[0], E[1]))
    arc = sk.sketchCurves.sketchArcs.addFillet(l1, P(I[0], I[1]), l2, P(I[0], I[1]), R / 10)
    gc.addCoincident(l1.startSketchPoint, sp_ref)
    dims.addDistanceDimension(l1.startSketchPoint, l1.endSketchPoint, DIM.AlignedDimensionOrientation, P((S[0] + P1[0]) / 2 - 6, (S[1] + P1[1]) / 2)).parameter.expression = "crease_l1"
    if arc is None: raise RuntimeError("crease fillet failed")
    dims.addRadialDimension(arc, P((P1[0] + P2[0]) / 2 + 4, (P1[1] + P2[1]) / 2 + 4)).parameter.expression = "crease_r"
    dims.addAngularDimension(l1, cl, P(S[0] + 15, S[1] + 4)).parameter.expression = "90 deg - crease_a1"
    # line 2 is tied to line 1 by the corner angle between them, measured in the wedge holding the arc; a direct angle
    # to the centreline let Fusion settle on the mirror-image solution (the arc sweeping the long way round)
    mid = ((P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2)
    tp = (I[0] + 0.5 * (mid[0] - I[0]), I[1] + 0.5 * (mid[1] - I[1]))
    dims.addAngularDimension(l1, l2, P(tp[0], tp[1])).parameter.expression = "180 deg - (crease_a2 - crease_a1)"
    dims.addDistanceDimension(sk.originPoint, l2.endSketchPoint, DIM.VerticalDimensionOrientation, P(E[0] - 10, Yend / 2)).parameter.expression = "-crease_y_end"
    g = lambda sp: [round(sp.geometry.x * 10, 2), round(-sp.geometry.y * 10, 2)]
    dirdeg0 = lambda l: -math.degrees(math.atan2(l.endSketchPoint.geometry.y - l.startSketchPoint.geometry.y, l.endSketchPoint.geometry.x - l.startSketchPoint.geometry.x))
    flipped = False
    if abs(dirdeg0(l2) - math.degrees(a2)) > 0.5:
        raise RuntimeError(f"crease line 2 runs at {dirdeg0(l2):.1f} deg, wanted {math.degrees(a2):.1f}")
    dirdeg = lambda l: round(-math.degrees(math.atan2(l.endSketchPoint.geometry.y - l.startSketchPoint.geometry.y, l.endSketchPoint.geometry.x - l.startSketchPoint.geometry.x)), 2)
    out["crease"] = {"start_point": START_NAME, "start_design_mm": g(l1.startSketchPoint), "line1_end": g(l1.endSketchPoint), "line2_start": g(l2.startSketchPoint),
                     "end_design_mm": g(l2.endSketchPoint), "line1_dir_deg": dirdeg(l1), "line2_dir_deg": dirdeg(l2),
                     "line1_len_mm": round(l1.length * 10, 3), "line2_dim_flipped": flipped, "arc_r_mm": round(arc.radius * 10, 3), "free": free_entities(sk)}

    end = tl.count - 1
    if end >= start and not DRY_RUN:
        grp = tl.timelineGroups.add(start, end); grp.name = STAGE
    out.update(features=end - start + 1, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    if DRY_RUN:
        print(txt)
        raise RuntimeError("s04b dry run: rolled back on purpose")
    with open(os.path.join(PROJECT, "fusion", "state", "s04b.json"), "w") as f: f.write(txt)
    print(txt)
