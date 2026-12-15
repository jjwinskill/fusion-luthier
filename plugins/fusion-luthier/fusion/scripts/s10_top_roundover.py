"""s10_top_roundover.py: stage S10, the top round-over (`playbooks/body/dome-crease-edges.md`, "The round-over", step 1).
TRIAL: option A, "Strat, eased" (14 Dec), revised 15 Dec after Josh's review (D-120, D-121, D-122). Josh hasn't picked
it, so the sizes are constants here, not in parameters.md.
Variable-radius fillets round the top's perimeter edge of "Body blank", after S9 (the back): the same sizes as the back,
except: the Crisp fold, 1/8" where the crease meets the edge (s ~318 with the 15 Dec crease), easing back to 3/8"
over 40 mm below it and to the elbow's 1/4" over 25 mm above it (the elbow is only 51 mm away, D-121); the treble
horn's inner side easing steadily from 3/16" at the tip to 1/2" at the armpit (D-120); and no 1/8" taper at the neck
screws (1/2" beside the neck pocket: B1-P5 wants it small where it meets the pocket, which isn't cut yet, so that's
flagged, not built). Radius points every STEP mm, evenly (sparse points let the fillet sag near the treble tip, 15 Dec).
The top edge is several edges: the dome's (split where S9 split the side face, but tangent there) and the S8 scoop's,
not tangent where the scoop meets the dome. Each tangent run is one edge set, positions by length along the run; every
set reads the same sizes-by-place, so they agree where they meet.
HEAL = True first fills the notch S8's cut left in the top edge at s ~298 mm (two faces under 0.5 cm2; 5.4 mm deep at
the side, 0.7 mm in from it, wood any round-over here takes off): Delete Face, which heals the solid. A fillet can't
run through the notch. SETBACK = True uses setback corners where edge sets meet at an angle.
s = mm round LAYOUT_outline from the neck pocket's bass corner, as in s09 and `tools/edges/edge_probe.py`.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s10.json"""
import adsk.core, adsk.fusion, json, os, math

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
STAGE, COMP, BODY, AFTER, BACK = "s10 top round-over", "Body", "Body blank", "s09 back round-over", "s09 back round-over"
def V(expr): return adsk.core.ValueInput.createByString(expr)
def Vr(x): return adsk.core.ValueInput.createByReal(x)
H = adsk.fusion.FeatureHealthStates
HEAL, SETBACK = True, False
NOTCH_AREA = 0.5          # cm2: faces this small on the top edge are S8's notch

# --- trial: option A (14 Dec, not Josh's pick yet): sizes by place, as (s mm, size) knots; cosine ease between them ---
IN = 25.4
SIZE = {'1/2"': IN / 2, '3/8"': IN * 3 / 8, '5/16"': IN * 5 / 16, '1/4"': IN / 4, '3/16"': IN * 3 / 16, '1/8"': IN / 8}
KNOTS = [(0, '1/2"'), (115, '1/2"'),            # beside the neck pocket: 1/2" (flag: B1-P5 wants it small at the pocket)
         (160, '3/16"'), (181, '3/16"'),      # bass horn tip (spot 1, 6.5 mm corner)
         (250, '1/4"'), (280, '1/4"'),        # bass horn's outer corner (spot 9, 10.4 mm; its bend runs s 264-282), as the back
         (305, '1/8"'), (358, '1/8"'),        # the Crisp fold: where the crease meets the edge (s ~318) and 40 mm on (D-121)
         (398, '3/8"'), (620, '3/8"'),        # the low bass side (spot 5), where the edge is about 25 mm tall; held steady
                                              # through s ~600, where the scoop's edge meets the dome's at a kink
         (670, '1/2"'), (1108, '1/2"'),       # tail and treble side
         (1208, '3/16"'), (1226, '3/16"'),    # treble horn: one ease over the last 100 mm of its outer side; 3/16" round the tip
         (1365, '1/2"'), (99999, '1/2"')]     # inner side: one ease from the tip to 1/2" at the armpit (D-120); round the heel
# --- end trial constants ---
STEP = 5.0                # mm between radius points along an edge, evenly (as S9)
POS_MODE = "length"       # fillet positions are fractions of the edge's length (checked on S9, 14 Dec)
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


def col(*items):
    c = adsk.core.ObjectCollection.create()
    for it in items: c.add(it)
    return c

def side_face(body, comp, skip=frozenset()):
    """The side: every face next to S9's round-over that isn't the back or S9's (the fillet can split it in two)."""
    s9 = [f for f in comp.features.filletFeatures.itemByName(BACK).faces]
    ids = {f.tempId for f in s9}
    back = [f for f in body.faces if f.geometry.objectType == adsk.core.Plane.classType() and abs(f.boundingBox.maxPoint.z) < 1e-4]
    ids |= {f.tempId for f in back}
    nb = {}
    for f in s9:
        for e in f.edges:
            for g in e.faces:
                if g.tempId not in ids and g.tempId not in skip: nb[g.tempId] = g
    if not 1 <= len(nb) <= 3: raise RuntimeError(f"expected the side above S9 as 1-3 faces, found {len(nb)}")
    return list(nb.values()), ids

def top_edges(sides, low_ids):
    side_ids = {f.tempId for f in sides}
    out = {}
    for side in sides:
        for lp in side.loops:
            for e in lp.edges:
                others = [g for g in e.faces if g.tempId not in side_ids]
                if not others: continue                          # a seam, or where the side's faces meet
                if any(g.tempId in low_ids for g in others): continue    # S9's round-over below
                out[e.tempId] = e
    return list(out.values())

def chains(tops, s_of, P):
    """Group the top edges into runs that meet tangentially, each in connected order, with a joint (f, s) table."""
    info = []
    for e in tops:
        F, S = edge_table(e, s_of, P, max(40, int(e.length * 10 / 3)))
        info.append([e, F, S])
    # order by start s, unwrapped; chain while the next edge starts where this one ends and they're tangent
    info.sort(key=lambda q: min(q[2][0], q[2][-1]) % P)
    def tang(a, b):   # a's end tangent vs b's start tangent
        ea, eb = a[0].evaluator, b[0].evaluator
        _, a0, a1 = ea.getParameterExtents(); _, b0, b1 = eb.getParameterExtents()
        _, ta = ea.getTangent(a1); _, tb = eb.getTangent(b0); ta.normalize(); tb.normalize()
        return ta.dotProduct(tb) > 0.9999 and a[0].endVertex == b[0].startVertex
    out = []
    used = set()
    for q in info:
        if id(q) in used: continue
        run_ = [q]; used.add(id(q))
        grew = True
        while grew:
            grew = False
            for r in info:
                if id(r) not in used and tang(run_[-1], r): run_.append(r); used.add(id(r)); grew = True
            for r in info:
                if id(r) not in used and tang(r, run_[0]): run_.insert(0, r); used.add(id(r)); grew = True
        out.append(run_)
    tables = []
    for run_ in out:
        tot = sum(r[0].length for r in run_); cum = 0.0; F, S = [], []
        for r in run_:
            for f, s in zip(r[1], r[2]):
                if S:
                    while s - S[-1] > P / 2: s -= P
                    while S[-1] - s > P / 2: s += P
                F.append((cum + f * r[0].length) / tot); S.append(s)
            cum += r[0].length
        tables.append(([r[0] for r in run_], F, S))
    return tables
def dihedral(e, p):
    """Angle between the normals of an edge's two faces at point p (degrees): 0 = smooth, larger = crisper."""
    n = []
    for f in e.faces:
        _, v = f.evaluator.getNormalAtPoint(p); n.append(v)
    return math.degrees(n[0].angleTo(n[1]))

def crease_edge(body, side_ids, skip=frozenset()):
    """The crease: the longest edge between two faces that are neither the side nor a fillet's."""
    best = None
    for e in body.edges:
        fs = list(e.faces)
        if len(fs) != 2 or any(f.tempId in side_ids or f.tempId in skip for f in fs): continue
        if any(f.geometry.objectType == adsk.core.Plane.classType() for f in fs): continue
        if best is None or e.length > best.length: best = e
    return best

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    if design.activeEditObject != design.rootComponent: raise RuntimeError("something is open for editing: stop")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    if tl.item(tl.count - 1).name != AFTER: raise RuntimeError(f"expected {AFTER!r} last, found {tl.item(tl.count - 1).name!r}: never run a create script twice")
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    body = comp.bRepBodies.itemByName(BODY)
    root = design.rootComponent
    s_of, plan_dist, P = outline(root)
    acc = adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy
    vol0 = body.getPhysicalProperties(acc).volume
    start, out = tl.count, {"stage": STAGE, "trial": "option A revised 15 Dec (not saved)", "heal": HEAL, "setback": SETBACK, "step_mm": STEP}

    sides, low_ids = side_face(body, comp)
    side_ids = {f.tempId for f in sides}
    # the crease before: dihedral angle at points along it, measured from its end at the edge
    ce = crease_edge(body, side_ids, low_ids)
    cev = ce.evaluator; _, c0, c1 = cev.getParameterExtents(); _, cL = cev.getLengthAtParameter(c0, c1)
    sv, ev_ = ce.startVertex.geometry, ce.endVertex.geometry
    top_end_first = sv.z > ev_.z                      # the crease meets the edge high on the bass arm, s ~314
    probes = []
    for d in (5, 10, 15, 20, 30, 50, 100):
        L = (d / 10) if top_end_first else (cL - d / 10)
        _, t = cev.getParameterAtLength(c0, L); _, p = cev.getPointAtParameter(min(max(t, c0), c1))
        probes.append((d, p, dihedral(ce, p)))
    out["crease_before"] = {"length_mm": round(cL * 10, 1), "angle_deg_at_mm_from_edge": {d: round(a, 1) for d, _, a in probes}}

    tops = top_edges(sides, low_ids)
    notch = {}
    for e in tops:
        for g in e.faces:
            if g.tempId not in side_ids and g.area < NOTCH_AREA: notch[g.tempId] = g
    out["top_edges_before"] = len(tops); out["notch_faces"] = [round(g.area * 100, 2) for g in notch.values()]
    if HEAL and notch:
        coll = adsk.core.ObjectCollection.create()
        for g in notch.values(): coll.add(g)
        df = comp.features.deleteFaceFeatures.add(coll)
        if df is None: raise RuntimeError("Delete Face (the notch) failed")
        df.name = "s10 fill S8 notch"
        out["heal_health"] = int(df.healthState)
        body = comp.bRepBodies.itemByName(BODY)
        sides, low_ids = side_face(body, comp)
        side_ids = {f.tempId for f in sides}
        tops = top_edges(sides, low_ids)
        out["notch_left"] = [round(g.area * 100, 2) for e in tops for g in e.faces if g.tempId not in side_ids and g.area < NOTCH_AREA]

    fi = comp.features.filletFeatures.createInput()
    sets = []
    for es_, F, S in chains(tops, s_of, P):              # one edge set per tangent run: separate sets meeting where the
        s0, s1 = S[0], S[-1]                             # side face is split failed to build (ASM_ABL_CAP_COMPLEX, 14 Dec)
        if abs(s1 - s0) < 0.5:                           # a vertical edge (the notch, if not healed): one size
            r = r_at(s0, P)
            fi.edgeSetInputs.addConstantRadiusEdgeSet(col(*es_), V(f"{r:.4f} mm"), False)
            sets.append([len(es_), round(s0, 1), round(s1, 1), "constant", round(r, 2)]); continue
        mids = radius_points(min(s0, s1), max(s0, s1), P)
        es = fi.edgeSetInputs.addVariableRadiusEdgeSet(col(*es_), V(f"{r_at(s0, P):.4f} mm"), V(f"{r_at(s1, P):.4f} mm"), False)
        if mids and not es.setMidRadii([V(f"{r_at(s, P):.4f} mm") for s in mids], [Vr(f_at(s, F, S)) for s in mids]):
            raise RuntimeError("setMidRadii refused")
        sets.append([len(es_), round(s0, 1), round(s1, 1), len(mids), round(r_at(s0, P), 2), round(r_at(s1, P), 2)])
    fi.isRollingBallCorner = not SETBACK
    out["edge_sets"] = sets
    ff = comp.features.filletFeatures.add(fi)
    ff.name = STAGE if tl.count - start == 1 else "s10 top round-over fillet"
    out.update(health=int(ff.healthState), message=ff.errorOrWarningMessage)

    # what was built
    body = comp.bRepBodies.itemByName(BODY)
    s10 = {f.tempId for f in ff.faces}
    sides, low_ids = side_face(body, comp, s10)
    side_ids = {f.tempId for f in sides}
    up, lo = [], []                                       # the straight side: where each round-over meets it
    for lp in (lp for f in sides for lp in f.loops):
        for e in lp.edges:
            others = {g.tempId for g in e.faces if g.tempId not in side_ids}
            if not others: continue
            dest = up if others & s10 else lo if others & low_ids else None
            if dest is None: continue
            cv = e.evaluator; _, t0, t1 = cv.getParameterExtents(); _, L = cv.getLengthAtParameter(t0, t1)
            n = max(2, int(L * 10 / 2.0))
            for i in range(n + 1):
                _, t = cv.getParameterAtLength(t0, L * i / n); _, p = cv.getPointAtParameter(min(max(t, t0), t1))
                dest.append((s_of(p), p.z * 10))
    def near(lst, s): return min(lst, key=lambda q: min(abs(q[0] - s), P - abs(q[0] - s)))[1] if lst else None
    straight = []
    for k in range(0, int(P), 3):
        a, b = near(up, k), near(lo, k)
        if a is not None and b is not None: straight.append((k, a - b))
    out["straight_side_mm"] = {k: round(near(straight, s) if straight else -1, 1) for k, s in SPOTS.items()}
    m = min(straight, key=lambda q: q[1]) if straight else None
    out["straight_side_min"] = [m[0], round(m[1], 1)] if m else None
    out["top_size_at_spots_mm"] = {k: round(r_at(s, P), 2) for k, s in SPOTS.items()}
    small = [(round(f.area * 100, 2), [round(f.pointOnFace.x * 10, 1), round(f.pointOnFace.y * 10, 1), round(f.pointOnFace.z * 10, 1)])
             for f in body.faces if f.area < 0.2]
    short = [(round(e.length * 10, 2), round(s_of(e.startVertex.geometry), 1)) for e in body.edges if e.length < 0.05]
    out["tiny_faces"] = small; out["short_edges"] = short; out["faces"] = body.faces.count
    ce = crease_edge(body, side_ids, s10 | low_ids)
    after = {}
    for d, p, a0 in probes:
        _, t = ce.evaluator.getParameterAtPoint(p); _, q = ce.evaluator.getPointAtParameter(t)
        after[d] = round(dihedral(ce, q), 1) if p.distanceTo(q) < 0.01 else "gone (%.1f mm off)" % (p.distanceTo(q) * 10)
    cends = [ce.startVertex.geometry, ce.endVertex.geometry]
    out["crease_after"] = {"length_mm": round(ce.length * 10, 1), "angle_deg_at_mm_from_edge": after,
                           "ends_mm_in_from_edge": [round(plan_dist(v), 1) for v in cends], "ends_s": [round(s_of(v), 1) for v in cends]}
    out["volume_cm3"] = [round(vol0, 3), round(body.getPhysicalProperties(acc).volume, 3)]
    out["solids_in_body"] = sum(1 for b in comp.bRepBodies if b.isSolid)

    end = tl.count - 1
    if end > start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
    if out["unhealthy"]: raise RuntimeError(f"unhealthy after S10, rolled back: {out['unhealthy']}")
