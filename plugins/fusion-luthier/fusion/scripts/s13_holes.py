"""s13_holes.py: stage S13, the holes (`playbooks/body/routes-holes.md`, S13), PROVISIONAL (D-126).
In Body, after S12, into "Body blank" only (participantBodies), each set from the root layout's own points
(projected, linked) in its own root sketch:
  - TOP_control_holes (from `Top of blank`): pots Ø `pot_hole_d` at `vol_*` and `tone_*`, the toggle Ø `toggle_hole_d`
    at `toggle_*`, cut `t_blank` - `cav_d` / 2: through the lid into the cavity's air, whatever `cav_d` becomes;
  - TOP_stud_inserts (from `Top of blank`): Ø `insert_d` (placeholder) × `insert_depth` at the studs (`stud_y`, `stud_sp`);
  - BACK_neck_screws (from `Back`): Ø `clear_d` through (`t_blank`) at LAYOUT_neck_joint's four screw points (D-034);
  - BACK_ferrules (from `Back`): Ø `ferrule_cb_d` × `ferrule_cb_depth` (placeholders, OPEN-23) at the same points (D-067).
By hand, not cut here (listed in the report and in design/routes_s11-s13.md): jack bore and spot face, wire channels,
strap buttons, claw-screw pilots, pot lug holes, cover-screw pilots, neck pilots. Modelling them in `Checks` is a later step.
Done when every hole sits on its layout point within 0.05 mm. TRIAL = True builds, checks, writes the report, then
raises so Fusion rolls everything back. S12 must be in the timeline. Report: <project>/fusion/state/s13.json"""
import adsk.core, adsk.fusion, json, math, os, re, time

TRIAL = False
STAGE, AFTER, REPORT = "s13 holes", "s12 back routes", "s13.json"
NEED = ["t_blank", "cav_d", "pot_hole_d", "toggle_hole_d", "vol_x", "vol_y", "tone_x", "tone_y", "toggle_x", "toggle_y",
        "stud_y", "stud_sp", "insert_depth", "clear_d", "screw_across", "screw_rear_from_end", "heel_end_y",
        "screw_front_bass_x", "screw_front_bass_y", "screw_front_treble_x", "screw_front_treble_y"]
PH = ["insert_d", "ferrule_cb_d", "ferrule_cb_depth", "pocket_d"]
BY_HAND = {"jack bore and spot face": "jack_x, jack_y, jack_facing; jack_bore_d open (OPEN-08); jack_spot_d",
           "wire channels": "neck route -> bridge well, bridge route -> cavity, jack -> cavity, ground: spring cavity -> cavity (chan_*)",
           "strap buttons": "strap_upper (open, OPEN-07), strap_tail; strap_pilot_d x strap_depth; strap_spot_d",
           "claw-screw pilots": "claw_screw, through the spring cavity's front wall",
           "pot lug holes": "pot_lug_d at pot_lug_off; direction set by the pot bought, or snap the lug off",
           "cover-screw pilots": "cover_screw_pilot, once the covers are cut",
           "neck pilots": "pilot_d, drilled through the body into the neck (P26)"}

# --- common (s11-s13): pasted into each route script; keep the copies identical ---
PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
COMP, BODY = "Body", "Body blank"
H = adsk.fusion.FeatureHealthStates
DIM = adsk.fusion.DimensionOrientations
ACC = adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy
def V(expr): return adsk.core.ValueInput.createByString(expr)
def P(x_mm, y_mm, z_mm=0.0): return adsk.core.Point3D.create(x_mm / 10, y_mm / 10, z_mm / 10)  # mm -> cm

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5), so test its features
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def named(tl, prefix):  # names of timeline groups and features (inside groups too) starting with prefix
    hits = []
    for i in range(tl.count):
        it = tl.item(i)
        if it.name.startswith(prefix): hits.append(it.name)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            hits += [g.item(j).name for j in range(g.count) if g.item(j).name.startswith(prefix)]
    return hits

def guards(app, stage, after, partial=False):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument                    # the document guard: saved, and named fusion_doc
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    if not named(tl, after): raise RuntimeError(f"{after!r} isn't in the timeline: this stage goes after it")
    if named(tl, stage) and not partial: raise RuntimeError(f"{stage!r} is already in the timeline: this stage has run")
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    body = comp.bRepBodies.itemByName(BODY) if comp else None
    if body is None or not body.isSolid: raise RuntimeError(f"{COMP}/{BODY} missing or not solid")
    return design, tl, comp, body

def need(design, names):
    miss = [n for n in names if design.userParameters.itemByName(n) is None]
    if miss: raise RuntimeError(f"missing parameters {miss}: run s01_parameters.py first (it loads the Fusion 'yes' rows)")

def mmv(design, n): return design.userParameters.itemByName(n).value * 10   # a length parameter in mm

def placeholder_rows():
    """parameters.md rows whose Fusion cell reads 'placeholder <v>[ / <v> ...]': {name: (value mm, source)}."""
    rows, NAME = {}, re.compile(r"`([A-Za-z_][A-Za-z0-9_]*)`")
    for line in open(os.path.join(PROJECT, "design", "parameters.md"), encoding="utf-8"):
        if not line.startswith("| `"): continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 6 or not c[3].lower().startswith("placeholder"): continue
        names = NAME.findall(c[0])
        vals = [v.strip() for v in re.sub(r"\([^)]*\)", "", c[3])[len("placeholder"):].replace("−", "-").split("/")]
        if len(vals) != len(names) or c[2] != "mm":
            raise RuntimeError(f"placeholder row {c[0]!r}: {len(names)} names, {len(vals)} values, unit {c[2]!r}")
        src = re.sub(r"\s+", " ", c[4].replace("`", ""))
        for n, v in zip(names, vals): rows[n] = (float(v), src)
    return rows

def load_placeholders(design, names):
    """Upsert each name from its placeholder row (comment 'status: placeholder'). A parameter that S1 or P33 has
    settled (no 'placeholder' in its comment) wins and is left alone."""
    rows, ups, used = placeholder_rows(), design.userParameters, {}
    for n in names:
        p = ups.itemByName(n)
        if p is not None and "status: placeholder" not in (p.comment or ""):
            used[n] = [round(p.value * 10, 4), "settled"]; continue
        if n not in rows: raise RuntimeError(f"{n}: no 'placeholder' row in parameters.md and no Fusion parameter")
        v, src = rows[n]
        expr, cmt = f"{v} mm", f"src: {src}; status: placeholder (D-126)"
        if p is None: ups.add(n, V(expr), "mm", cmt)
        else:
            if abs(p.value * 10 - v) > 1e-9: p.expression = expr
            if p.comment != cmt: p.comment = cmt
        used[n] = [v, "placeholder"]
    return used

def sketch_on(root, plane, name):
    """A root sketch on a datum plane whose sketch axes are the world's (checked), so P(x, y) works in it."""
    if root.sketches.itemByName(name): raise RuntimeError(f"sketch {name!r} already exists: a partial run is left")
    sk = root.sketches.add(plane); sk.name = name
    q = sk.modelToSketchSpace(P(10, 20, plane.geometry.origin.z * 10))
    if abs(q.x - 1) > 1e-6 or abs(q.y - 2) > 1e-6 or abs(q.z) > 1e-6:
        raise RuntimeError(f"{name}: sketch axes aren't the world's ({q.x:.4f}, {q.y:.4f}, {q.z:.4f})")
    return sk

def centreline(sk, design):  # construction centreline from the origin, as in s04b
    cl = sk.sketchCurves.sketchLines.addByTwoPoints(sk.originPoint, P(0, mmv(design, "scale"))); cl.isConstruction = True
    sk.geometricConstraints.addVertical(cl)
    sk.sketchDimensions.addDistanceDimension(sk.originPoint, cl.endSketchPoint, DIM.VerticalDimensionOrientation,
                                             P(-15, mmv(design, "scale") / 2)).parameter.expression = "scale"
    return cl

def point_at(sk, cl, x_expr, y_expr, x_mm, Y_mm):
    """A sketch point at (x_mm, Y_mm), dimensioned from the origin by expressions (magnitudes) [s04b, tested]."""
    pt = sk.sketchPoints.add(P(x_mm, Y_mm)); dims = sk.sketchDimensions
    if abs(x_mm) < 1e-6: sk.geometricConstraints.addCoincident(pt, cl)
    else: dims.addDistanceDimension(sk.originPoint, pt, DIM.HorizontalDimensionOrientation, P(x_mm / 2, Y_mm + 4)).parameter.expression = x_expr
    dims.addDistanceDimension(sk.originPoint, pt, DIM.VerticalDimensionOrientation, P(x_mm + 4, Y_mm / 2)).parameter.expression = y_expr
    return pt

def rounded_rect(sk, centre, w_expr, h_expr, r_expr, cx, cy, w, h, r):
    """Rectangle centred on `centre`, sides offset by expressions, four corner arcs of r_expr [s04b, tested]."""
    lines, gc, dims = sk.sketchCurves.sketchLines, sk.geometricConstraints, sk.sketchDimensions
    rect = lines.addTwoPointRectangle(P(cx - w / 2, cy - h / 2), P(cx + w / 2, cy + h / 2))
    L = [rect.item(i) for i in range(4)]
    horiz = [l for l in L if abs(l.startSketchPoint.geometry.y - l.endSketchPoint.geometry.y) < 1e-9]
    vert = [l for l in L if l not in horiz]
    bottom, top = sorted(horiz, key=lambda l: l.startSketchPoint.geometry.y)
    left, right = sorted(vert, key=lambda l: l.startSketchPoint.geometry.x)
    for l in (top, bottom): gc.addHorizontal(l)                  # addTwoPointRectangle adds no constraints through the API [A3]
    for l in (left, right): gc.addVertical(l)
    dims.addOffsetDimension(top, centre, P(cx + w / 2 + 3, cy + h / 4)).parameter.expression = f"({h_expr}) / 2"
    dims.addOffsetDimension(bottom, centre, P(cx + w / 2 + 3, cy - h / 4)).parameter.expression = f"({h_expr}) / 2"
    dims.addOffsetDimension(left, centre, P(cx - w / 4, cy + h / 2 + 3)).parameter.expression = f"({w_expr}) / 2"
    dims.addOffsetDimension(right, centre, P(cx + w / 4, cy + h / 2 + 3)).parameter.expression = f"({w_expr}) / 2"
    arcs = []
    for a, b in [(bottom, left), (bottom, right), (top, left), (top, right)]:
        pa = adsk.core.Point3D.create(b.startSketchPoint.geometry.x, a.startSketchPoint.geometry.y, 0)
        arcs.append(sk.sketchCurves.sketchArcs.addFillet(a, pa, b, pa, r / 10))
    for arc in arcs:
        if arc is None: raise RuntimeError(f"{sk.name}: corner arc failed (r {r} mm on {w} x {h})")
        dims.addRadialDimension(arc, P(cx, cy)).parameter.expression = r_expr
    return arcs

def free_entities(sk):
    free = [type(c).__name__ for c in sk.sketchCurves if not c.isReference and not c.isFullyConstrained]
    free += ["SketchPoint" for p in sk.sketchPoints if not p.isReference and not p.isFullyConstrained
             and (getattr(p, "connectedEntities", None) is None or p.connectedEntities.count == 0)]
    return free

def layout_point(design, sk_name, x_mm, Y_mm, tol=0.05):
    """The layout sketch's own point at Fusion (x, Y) mm, within tol (the layout sketches lie on XY: sketch = world)."""
    sk = design.rootComponent.sketches.itemByName(sk_name)
    best = min(((math.hypot(p.geometry.x * 10 - x_mm, p.geometry.y * 10 - Y_mm), p) for p in sk.sketchPoints
                if not p.isReference), key=lambda t: t[0])
    if best[0] > tol: raise RuntimeError(f"{sk_name}: no point within {tol} mm of ({x_mm:.2f}, {Y_mm:.2f}); nearest {best[0]:.3f} mm")
    return best[1], round(best[0], 4)

def profile_round(sk, X, Y):
    """The smallest profile whose box holds (X, Y) mm."""
    best = None
    for i in range(sk.profiles.count):
        pr = sk.profiles.item(i); bb = pr.boundingBox
        if bb.minPoint.x <= X / 10 <= bb.maxPoint.x and bb.minPoint.y <= Y / 10 <= bb.maxPoint.y:
            a = pr.areaProperties(ACC).area
            if best is None or a < best[0]: best = (a, pr)
    if best is None: raise RuntimeError(f"{sk.name}: no profile round ({X}, {Y}) mm")
    return best[1]

def cut(comp, body, profiles, plane, dist_expr, up, name):
    """Extrude-cut from a datum plane by a distance expression, into BODY only (participantBodies) [A2-39]."""
    ext = comp.features.extrudeFeatures
    obj = profiles
    if isinstance(profiles, list):
        obj = adsk.core.ObjectCollection.create()
        for p in profiles: obj.add(p)
    inp = ext.createInput(obj, adsk.fusion.FeatureOperations.CutFeatureOperation)
    inp.startExtent = adsk.fusion.FromEntityStartDefinition.create(plane, V("0 mm"))
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(V(dist_expr)),
                         adsk.fusion.ExtentDirections.PositiveExtentDirection if up else adsk.fusion.ExtentDirections.NegativeExtentDirection)
    inp.participantBodies = [comp.bRepBodies.itemByName(BODY) or body]   # re-found: the body object may be stale after a cut
    t0 = time.time(); f = ext.add(inp); f.name = name
    if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState):
        raise RuntimeError(f"{name}: {f.errorOrWarningMessage}")
    return f, round(time.time() - t0, 2)

def end_z(f):  # heights (mm) of a cut's end faces: its floor (top routes) or ceiling (back routes)
    return sorted({round(fc.pointOnFace.z * 10, 3) for fc in f.endFaces})

class Surf:
    """Heights of the body's top or back at (x, y), by projecting onto its faces' own surfaces: no rays
    (rays crawl once the variable round-overs exist, 15 Dec; and never big ray grids [conventions])."""
    def __init__(self, body):
        self.faces = []
        for fc in body.faces:
            bb = fc.boundingBox
            self.faces.append((fc, bb.minPoint.x * 10, bb.maxPoint.x * 10, bb.minPoint.y * 10, bb.maxPoint.y * 10))
    def z(self, x, y, top=True):
        best = None
        for fc, x0, x1, y0, y1 in self.faces:
            if not (x0 - 0.01 <= x <= x1 + 0.01 and y0 - 0.01 <= y <= y1 + 0.01): continue
            fe = fc.evaluator; q = P(x, y, 44.0 if top else 0.0); ok, q2, prm = False, None, None
            for _ in range(6):
                ok, prm = fe.getParameterAtPoint(q)
                if not ok: break
                ok, q2 = fe.getPointAtParameter(prm)
                if not ok or (abs(q2.x * 10 - x) < 1e-5 and abs(q2.y * 10 - y) < 1e-5): break
                q = P(x, y, q2.z * 10)
            if not ok or abs(q2.x * 10 - x) > 1e-4 or abs(q2.y * 10 - y) > 1e-4 or not fe.isParameterOnFace(prm): continue
            okn, n = fe.getNormalAtParameter(prm)
            if not okn or abs(n.z) < 0.05: continue             # walls
            zz = q2.z * 10
            best = zz if best is None else (max(best, zz) if top else min(best, zz))
        return None if best is None else round(best, 3)

def edge_ring(sk, prof, n_per_curve=6, push=1.5):
    """Points `push` mm outside a profile's outer loop, pushed away from its box centre (fine for the rounded
    rectangles; on the pocket, points past the body's edge find no top and drop out)."""
    bb = prof.boundingBox; cx, cy = (bb.minPoint.x + bb.maxPoint.x) * 5, (bb.minPoint.y + bb.maxPoint.y) * 5
    pts = []
    for i in range(prof.profileLoops.count):
        lp = prof.profileLoops.item(i)
        if not lp.isOuter: continue
        for j in range(lp.profileCurves.count):
            ev = lp.profileCurves.item(j).geometry.evaluator; ok, t0, t1 = ev.getParameterExtents()
            for k in range(n_per_curve):
                ok, q = ev.getPointAtParameter(t0 + (t1 - t0) * (k + 0.5) / n_per_curve)
                x, y = q.x * 10, q.y * 10; d = math.hypot(x - cx, y - cy) or 1.0
                pts.append((x + push * (x - cx) / d, y + push * (y - cy) / d))
    return pts

def bit_for(r_mm, margin=0.5):  # the largest D-106 flat bit (1/4", 3/8", 1/2") that cuts an inside corner of radius r
    for name, rad in (('1/2"', 6.35), ('3/8"', 4.7625), ('1/4"', 3.175)):
        if r_mm >= rad + margin - 1e-9: return name
    return "smaller than 1/4\": by hand or a smaller bit (ask the shop)"

def finish(tl, start, stage, out, trial, report):
    """Group the stage, write the report, print it; in TRIAL, raise after writing so Fusion rolls everything back."""
    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    out.update(features=end - start + 1, unhealthy=unhealthy(tl), trial=trial)
    if not trial and end > start:
        g = tl.timelineGroups.add(start, end); g.name = stage
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", report), "w") as fh: fh.write(txt)
    print(txt)
    if trial: raise RuntimeError(f"TRIAL: {stage} built, checked and rolled back on purpose; report in fusion/state/{report}")
def in_poly(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def stud_rect(design, root, comp, body, plane, up, sk_name, pfx, r_name, depth_expr, label):
    """A vibrato route: a rounded rectangle given in the stud frame by `<pfx>_x0/x1/y0/y1` (design y = stud_y + y),
    its centre dimensioned from the origin through stud_y, so it moves with the stud line [C2-S2]."""
    sk = sketch_on(root, plane, sk_name); cl = centreline(sk, design)
    x0, x1, y0, y1 = [mmv(design, f"{pfx}_{k}") for k in ("x0", "x1", "y0", "y1")]
    cx, cY = (x0 + x1) / 2, -(mmv(design, "stud_y") + (y0 + y1) / 2)
    c = point_at(sk, cl, f"abs(({pfx}_x0 + {pfx}_x1) / 2)", f"abs(stud_y + ({pfx}_y0 + {pfx}_y1) / 2)", cx, cY)
    r = mmv(design, r_name)
    rounded_rect(sk, c, f"{pfx}_x1 - {pfx}_x0", f"{pfx}_y1 - {pfx}_y0", r_name, cx, cY, x1 - x0, y1 - y0, r)
    prof = profile_round(sk, cx, cY)
    f, sec = cut(comp, body, prof, plane, depth_expr, up, label)
    return sk, prof, f, sec, r

def route_row(design, sk, prof, f, sec, depth_mm, r, surf, top=True):
    """One route's numbers: its floor (or ceiling) against the datum and its depth, and the carve 1.5 mm outside
    its edge, so the local depth below the carve is recorded beside the depth from the datum [B2-R1]."""
    tb = mmv(design, "t_blank"); ez = end_z(f)
    want = round(tb - depth_mm, 3) if top else round(depth_mm, 3)
    row = {"end_z": ez, "expected_z": want, "matches": bool(ez) and abs((min(ez) if top else max(ez)) - want) < 0.01,
           "depth_mm": round(depth_mm, 3), "corner_r": round(r, 3) if r else None, "bit": bit_for(r) if r else None,
           "seconds": sec, "health": int(f.healthState), "sketch_free": free_entities(sk),
           "area_cm2": round(prof.areaProperties(ACC).area, 3)}
    if top and surf is not None and ez:
        zs = [z for z in (surf.z(x, y) for x, y in edge_ring(sk, prof)) if z is not None]
        if zs: row.update(carve_at_edge_z=[min(zs), max(zs)], local_depth=[round(min(zs) - min(ez), 2), round(max(zs) - min(ez), 2)])
    return row
# --- end common ---

def hole_tool(d):
    if d >= 6.35 + 0.4: return 'helix with a 1/4" bit'
    if d >= 6.35 - 0.01: return f'drill {d} mm (a 1/4" plunge cuts 6.35)'
    return f"drill {d} mm on the CNC if the shop has one, else by hand"

def run(_context: str):
    app = adsk.core.Application.get()
    design, tl, comp, body = guards(app, STAGE, AFTER)
    need(design, NEED)
    root = design.rootComponent
    top, back = root.constructionPlanes.itemByName("Top of blank"), root.constructionPlanes.itemByName("Back")
    t_start, start = time.time(), tl.count
    out = {"stage": STAGE, "doc": app.activeDocument.name,
           "provisional": "D-126: placeholders and unmeasured parts; see design/routes_s11-s13.md"}
    out["parameters"] = load_placeholders(design, PH)
    vol0 = body.getPhysicalProperties(ACC).volume
    v = lambda n: mmv(design, n)
    Yh = -v("heel_end_y") + v("screw_rear_from_end")
    screw_xy = {"rear_bass": (-v("screw_across") / 2, Yh), "rear_treble": (v("screw_across") / 2, Yh),
                "front_bass": (v("screw_front_bass_x"), -v("screw_front_bass_y")),
                "front_treble": (v("screw_front_treble_x"), -v("screw_front_treble_y"))}
    sets = [  # (key, sketch, plane, up, layout sketch, {point: (x, Y, diameter parameter)}, extent, label)
        ("control_holes", "TOP_control_holes", top, False, "LAYOUT_controls",
         {nm: (v(f"{nm}_x"), -v(f"{nm}_y"), "toggle_hole_d" if nm == "toggle" else "pot_hole_d") for nm in ("vol", "tone", "toggle")},
         "t_blank - cav_d / 2", "S13 pot and toggle holes"),
        ("stud_inserts", "TOP_stud_inserts", top, False, "LAYOUT_trem",
         {k: (s * v("stud_sp") / 2, -v("stud_y"), "insert_d") for k, s in (("bass", -1), ("treble", 1))},
         "insert_depth", "S13 stud insert holes"),
        ("neck_screws", "BACK_neck_screws", back, True, "LAYOUT_neck_joint",
         {k: (x, Y, "clear_d") for k, (x, Y) in screw_xy.items()}, "t_blank", "S13 neck screw holes"),
        ("ferrules", "BACK_ferrules", back, True, "LAYOUT_neck_joint",
         {k: (x, Y, "ferrule_cb_d") for k, (x, Y) in screw_xy.items()}, "ferrule_cb_depth", "S13 ferrule counterbores")]
    rows = {}
    for key, skn, plane, up, lay, pts, extent, label in sets:
        sk = sketch_on(root, plane, skn); offs = {}
        for nm, (x, Y, dname) in pts.items():
            lp, off = layout_point(design, lay, x, Y)                # Done when: on the layout point within 0.05 mm
            pr = sk.project2([lp], True)[0]
            circ = sk.sketchCurves.sketchCircles.addByCenterRadius(pr, v(dname) / 20)
            sk.sketchDimensions.addDiameterDimension(circ, P(x + 8, Y + 8)).parameter.expression = dname
            c = circ.centerSketchPoint.geometry
            offs[nm] = {"layout_offset_mm": off, "centre": [round(c.x * 10, 3), round(-c.y * 10, 3)], "d": round(v(dname), 3),
                        "tool": hole_tool(round(v(dname), 3))}
        profs = [sk.profiles.item(i) for i in range(sk.profiles.count)]
        if len(profs) != len(pts): raise RuntimeError(f"{skn}: {len(profs)} profiles for {len(pts)} holes (overlap?)")
        f, sec = cut(comp, body, profs, plane, extent, up, label)
        zs = [b for fc in f.faces for b in (fc.boundingBox.minPoint.z * 10, fc.boundingBox.maxPoint.z * 10)]
        rows[key] = {"holes": offs, "extent": extent, "extent_mm": round(design.unitsManager.evaluateExpression(extent, "mm") * 10, 3),
                     "wall_z_range": [round(min(zs), 3), round(max(zs), 3)] if zs else None, "end_z": end_z(f),
                     "seconds": sec, "health": int(f.healthState), "sketch_free": free_entities(sk),
                     "on_layout": all(o["layout_offset_mm"] <= 0.05 for o in offs.values())}
    out["holes"] = rows
    pf = v("t_blank") - v("pocket_d")
    out["wood_pocket_floor_to_ferrule_floor_mm"] = round(pf - v("ferrule_cb_depth"), 2)
    out["by_hand"] = BY_HAND
    body = comp.bRepBodies.itemByName(BODY)
    out.update(volume_cm3=[round(vol0, 3), round(body.getPhysicalProperties(ACC).volume, 3)],
               solids_in_body=sum(1 for b in comp.bRepBodies if b.isSolid), seconds=round(time.time() - t_start, 1))
    finish(tl, start, STAGE, out, TRIAL, REPORT)
