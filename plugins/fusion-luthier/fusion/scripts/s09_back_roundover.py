"""s09_back_roundover.py: stage S9, the back round-over (`playbooks/body/dome-crease-edges.md`, "The round-over", step 2).
TRIAL: option A, "Strat, eased" (14 Dec), revised 15 Dec after Josh's review (D-120, D-122). Josh hasn't picked it, so
the sizes are constants here, not in parameters.md.
One variable-radius fillet on the back's perimeter edge of "Body blank", its own feature, built before the top's (S10):
1/2" along the body, easing to 3/16" into each horn tip, 1/4" round the bass horn's outer corner (the elbow, 10.4 mm:
the 5/16" trial narrowed into a lip just past it), 3/8" along the low bass side, and 1/8" round the neck-screw area,
so the back stays flat round every ferrule (Koch p.115; Fender tightens to 1/8" at the heel). The treble horn eases in
one steady run each side: 1/2" to 3/16" over the last 100 mm of its outer side, and from 1/8" at the armpit to 3/16"
at the tip on its inner side, never growing in between (D-120). Each size change is a cosine ease, never a step.
Where: s = mm round LAYOUT_outline from the neck pocket's bass corner, the way `tools/edges/edge_probe.py` measures
(spots: 8 neck pocket 6, 1 bass horn tip 170.4, 9 bass horn outer corner 266.6, 4 bass waist 339, 5 lower bass bout 507,
6 tail 777, 7 lower treble bout 927, 2 treble horn tip 1216.8, 3 treble cutaway 1365). Radius points go every STEP mm,
evenly (sparse points let the fillet sag between them, 15 Dec), mapped onto the edge by length (POS_MODE). After
building, the script measures the radius it got every 1 mm all round (reported every 2 mm) (where the flat back now ends) against the plan,
and the flat ring left round each ferrule.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s09.json"""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
STAGE, COMP, BODY, AFTER = "s09 back round-over", "Body", "Body blank", "s08 crease"
MM = 0.1
def V(expr): return adsk.core.ValueInput.createByString(expr)
def Vr(x): return adsk.core.ValueInput.createByReal(x)
H = adsk.fusion.FeatureHealthStates

# --- trial: option A (14 Dec, not Josh's pick yet): sizes by place, as (s mm, size) knots; cosine ease between them ---
IN = 25.4
SIZE = {'1/2"': IN / 2, '3/8"': IN * 3 / 8, '5/16"': IN * 5 / 16, '1/4"': IN / 4, '3/16"': IN * 3 / 16, '1/8"': IN / 8}
KNOTS = [(0, '1/8"'), (3, '1/8"'),            # neck-screw area (heel end, bass side): back flat round the front ferrules
         (50, '1/2"'), (115, '1/2"'),
         (160, '3/16"'), (181, '3/16"'),      # bass horn tip (spot 1, 6.5 mm corner)
         (250, '1/4"'), (280, '1/4"'),        # bass horn's outer corner (spot 9, 10.4 mm; its bend runs s 264-282): 1/4", eased in and
                                              # out (the 5/16" trial narrowed to 5.7 mm just past it: the lip, D-120)
         (330, '3/8"'), (555, '3/8"'),        # on down the low bass side (spots 4-5), where the edge is about 25 mm tall
         (605, '1/2"'), (1108, '1/2"'),       # tail and treble side
         (1208, '3/16"'), (1226, '3/16"'),    # treble horn: one ease over the last 100 mm of its outer side; 3/16" round the tip (spot 2,
                                              # 6.5 mm corner, its bend s 1213-1224)
         (1366, '1/8"'), (99999, '1/8"')]     # inner side: one ease from the tip to 1/8" at the armpit (D-120), then round the heel
                                              # (rear treble ferrule 14.6 mm from the edge)
# --- end trial constants ---
STEP = 5.0                # mm between radius points along the edge, evenly (4 mm left a 1.3 mm dip at s 294 and 3 mm
                          # failed to build, 15 Dec)
POS_MODE = "length"       # fillet positions as fractions of the edge's length ("param": of its parameter range)
SCREWS = {"rear bass": (-19.05, 185.5), "rear treble": (19.05, 185.5), "front bass": (-14.5, 232.36), "front treble": (8.8, 216.7)}
FERRULE_CB_R = 8.0        # mm: a 16 mm counterbore, the top of ferrule_cb_d's range
SPOTS = {"1 bass horn tip": 170.4, "2 treble horn tip": 1216.8, "3 treble cutaway": 1365.0, "4 bass waist": 339.0,
         "5 lower bass bout": 507.0, "6 tail": 777.0, "7 lower treble bout": 927.0, "8 neck pocket": 6.0,
         "9 bass horn outer corner": 266.6}

def r_at(s, P):
    """Option A's radius (mm) at s (mm round the outline)."""
    s %= P
    for (a, ra), (b, rb) in zip(KNOTS, KNOTS[1:]):
        if a <= s <= b:
            ra, rb = SIZE[ra], SIZE[rb]
            if ra == rb: return ra
            return ra + (rb - ra) * (1 - math.cos(math.pi * (s - a) / (b - a))) / 2
    return SIZE[KNOTS[-1][1]]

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

def outline(root):
    """s_of(point) -> mm round LAYOUT_outline; plan_dist(point) -> mm from the outline, in plan; perimeter in mm."""
    ev = root.sketches.itemByName("LAYOUT_outline").sketchCurves.sketchFixedSplines.item(0).worldGeometry.evaluator
    _, t0, t1 = ev.getParameterExtents()
    _, tot = ev.getLengthAtParameter(t0, t1)
    def foot(p):
        _, t = ev.getParameterAtPoint(adsk.core.Point3D.create(p.x, p.y, 0))
        return t
    def s_of(p):
        _, L = ev.getLengthAtParameter(t0, foot(p)); return L * 10
    def plan_dist(p):
        _, q = ev.getPointAtParameter(foot(p)); return math.hypot(p.x - q.x, p.y - q.y) * 10
    return s_of, plan_dist, tot * 10

def edge_table(edge, s_of, P, n):
    """(fractions along the edge, s there, unwrapped so it runs continuously)."""
    ev = edge.evaluator; _, t0, t1 = ev.getParameterExtents(); _, L = ev.getLengthAtParameter(t0, t1)
    F, S = [], []
    for i in range(n + 1):
        f = i / n
        if POS_MODE == "length": _, t = ev.getParameterAtLength(t0, L * f)
        else: t = t0 + (t1 - t0) * f
        _, p = ev.getPointAtParameter(t)
        s = s_of(p)
        if S:
            while s - S[-1] > P / 2: s -= P
            while S[-1] - s > P / 2: s += P
        F.append(f); S.append(s)
    return F, S

def f_at(s, F, S):
    """Fraction along the edge where it passes s (linear in the table; S runs one way)."""
    up = S[-1] > S[0]
    for i in range(len(S) - 1):
        a, b = S[i], S[i + 1]
        if (a <= s <= b) if up else (b <= s <= a):
            return F[i] + (F[i + 1] - F[i]) * ((s - a) / (b - a) if b != a else 0)
    return None

def radius_points(s_lo, s_hi, P):
    """s values inside (s_lo, s_hi) where a radius is set: every STEP mm."""
    pts = set()                 # evenly, every STEP mm: with sparse points Fusion sagged between them (15 Dec)
    k = math.ceil(s_lo / STEP)
    while k * STEP < s_hi: pts.add(k * STEP); k += 1
    out = []
    for s in sorted(pts):
        if s - s_lo < 2 or s_hi - s < 2: continue
        if out and s - out[-1] < 1.0: continue
        out.append(s)
    return out

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument                    # the document guard: saved, and named fusion_doc
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    if design.activeEditObject != design.rootComponent: raise RuntimeError("something is open for editing: stop")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    if tl.item(tl.count - 1).name != AFTER: raise RuntimeError(f"expected {AFTER!r} last, found {tl.item(tl.count - 1).name!r}: never run a create script twice")
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    if comp is None: raise RuntimeError(f"component {COMP!r} missing")
    body = comp.bRepBodies.itemByName(BODY)
    if body is None or not body.isSolid: raise RuntimeError(f"no solid {BODY!r}")
    root = design.rootComponent
    s_of, plan_dist, P = outline(root)
    acc = adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy
    vol0 = body.getPhysicalProperties(acc).volume
    start, out = tl.count, {"stage": STAGE, "trial": "option A revised 15 Dec (not saved)", "pos_mode": POS_MODE, "step_mm": STEP}

    backs = [f for f in body.faces if f.geometry.objectType == adsk.core.Plane.classType()
             and abs(f.boundingBox.maxPoint.z) < 1e-4 and abs(f.boundingBox.minPoint.z) < 1e-4]
    if len(backs) != 1: raise RuntimeError(f"expected one flat back face, found {len(backs)}")
    back = backs[0]
    edges = [e for lp in back.loops if lp.isOuter for e in lp.edges]
    if len(edges) != 1: raise RuntimeError(f"expected the back's outline as one closed edge, found {len(edges)}")
    edge = edges[0]
    F, S = edge_table(edge, s_of, P, 600)
    s0, s1 = S[0], S[-1]
    mids = radius_points(min(s0, s1), max(s0, s1), P)
    pos = [f_at(s, F, S) for s in mids]
    rad = [r_at(s, P) for s in mids]
    coll = adsk.core.ObjectCollection.create(); coll.add(edge)
    fi = comp.features.filletFeatures.createInput()
    es = fi.edgeSetInputs.addVariableRadiusEdgeSet(coll, V(f"{r_at(s0, P):.4f} mm"), V(f"{r_at(s1, P):.4f} mm"), False)
    if not es.setMidRadii([V(f"{r:.4f} mm") for r in rad], [Vr(f) for f in pos]): raise RuntimeError("setMidRadii refused")
    fi.isRollingBallCorner = True
    ff = comp.features.filletFeatures.add(fi)
    ff.name = STAGE
    out.update(edge_s=[round(s0, 1), round(s1, 1)], radius_points=len(mids), health=int(ff.healthState),
               message=ff.errorOrWarningMessage)

    # measure what was built: the flat back now ends r in from the side, so r(s) = how far its edge is from the outline
    body = comp.bRepBodies.itemByName(BODY)
    backs = [f for f in body.faces if f.geometry.objectType == adsk.core.Plane.classType()
             and abs(f.boundingBox.maxPoint.z) < 1e-4 and abs(f.boundingBox.minPoint.z) < 1e-4]
    got, err, ferr = [], 0.0, {k: 1e9 for k in SCREWS}
    for e in (e for lp in backs[0].loops if lp.isOuter for e in lp.edges):
        ev = e.evaluator; _, t0, t1 = ev.getParameterExtents(); _, L = ev.getLengthAtParameter(t0, t1)
        n = max(2, int(L * 10 / 1.0))
        for i in range(n + 1):
            _, t = ev.getParameterAtLength(t0, L * i / n); _, p = ev.getPointAtParameter(min(max(t, t0), t1))
            s, r = s_of(p), plan_dist(p)
            got.append((s, r)); err = max(err, abs(r - r_at(s, P)))
            for k, (x, y) in SCREWS.items(): ferr[k] = min(ferr[k], math.hypot(p.x * 10 - x, p.y * 10 - y))
    def got_at(s): return min(got, key=lambda q: min(abs(q[0] - s), P - abs(q[0] - s)))[1]
    out["spots_mm"] = {k: {"target": round(r_at(s, P), 2), "built": round(got_at(s), 2)} for k, s in SPOTS.items()}
    out["max_error_mm"] = round(err, 2)
    got.sort()
    row, last = [], -9.0
    for s, r in got:
        if s - last >= 2.0: row.append([round(s, 1), round(r, 3), round(r_at(s, P), 3)]); last = s
    out["built_every_2mm"] = row                 # [s, built, plan]
    out["off_by_0.5mm"] = [[round(s, 1), round(r, 3), round(r_at(s, P), 3)] for s, r in got if abs(r - r_at(s, P)) > 0.5]   # every 1 mm
    out["flat_ring_round_ferrules_mm"] = {k: round(v - FERRULE_CB_R, 2) for k, v in ferr.items()}   # beyond a 16 mm counterbore
    out["volume_cm3"] = [round(vol0, 3), round(body.getPhysicalProperties(acc).volume, 3)]
    out["solids_in_body"] = sum(1 for b in comp.bRepBodies if b.isSolid)

    end = tl.count - 1                          # one feature: it carries the stage's name; no group (a group needs 2)
    if end > start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
    if out["unhealthy"]: raise RuntimeError(f"unhealthy after S9, rolled back: {out['unhealthy']}")
