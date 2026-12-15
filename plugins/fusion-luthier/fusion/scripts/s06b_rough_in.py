"""s06b_rough_in.py: rough in the dome from a proposal (D-108; `playbooks/body/dome-crease-edges.md`, "Rough in the
dome by script", step 5). Replaces the S6 Form with one built from the proposal's handle grid: a plane with the
proposal's face counts, every handle moved to its place and height (`tools/dome/propose.py` writes them:
`<project>/design/dome/<name>.json`, `handle_z` with `checks.handles.cols` / `rows`, design frame).

The proposal models the surface as a cubic B-spline over the handles in uniform parameter with the handles placed
anywhere: a T-spline face grid with every knot interval 1 behaves that way inside its border, so moving the plane's
handles in X and Y as well as Z (to the loop positions) gives the proposal's surface. Measure the real one after
(`fusion/checks/top_grid.py`): it replaces the estimate.

Guards: the right document; nobody in Edit Form (P4); the timeline at its end and healthy; one Form, "Dome (Form)",
whose handles still sit at the S6 heights (`fusion/state/s06.json`), so nothing Josh shaped is overwritten. It reports
the old Form's face count: Edit Form can lose faces by accident (62 of 64 on 14 Dec, no handle moved); that alone
doesn't stop it, since the Form is replaced whole.
TRIAL = True rolls everything back after the report. Report: <project>/fusion/state/s06b.json
"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
PROPOSAL = "dome_G"                             # <project>/design/dome/<name>.json
DOC_NAME, COMP, NAME, SURFACE = "offset-fly", "Body", "Dome (Form)", "Dome surface"
TRIAL = False
H = adsk.fusion.FeatureHealthStates
def mm(v): return v * 0.1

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
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}")
    if design.activeEditObject != design.rootComponent:
        raise RuntimeError(f"something is open for editing ({design.activeEditObject.objectType}): ask Josh to click Finish Form (P4)")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    forms = comp.features.formFeatures
    if forms.count != 1 or forms.item(0).name != NAME: raise RuntimeError(f"expected one Form {NAME!r}, found {forms.count}")
    old = forms.item(0)
    s06 = json.load(open(os.path.join(PROJECT, "fusion", "state", "s06.json")))
    faces_before = old.tSplineBodies.item(0).faces.count
    zs = sorted(round(v.geometry.z * 10, 2) for v in old.tSplineBodies.item(0).vertices)
    want = sorted(round(h, 2) for row in s06["heights"] for h in row)
    if len(zs) != len(want) or max(abs(a - b) for a, b in zip(zs, want)) > 0.05:
        raise RuntimeError("the Form's handles have moved since S6: Josh has shaped it; stop and ask")
    pr = json.load(open(os.path.join(PROJECT, "design", "dome", PROPOSAL + ".json")))
    cols = pr["checks"]["handles"]["cols"]; rows = pr["checks"]["handles"]["rows"]; Z = pr["handle_z"]   # design frame
    X = cols; Y = sorted(-r for r in rows)                                    # Fusion frame: Y = -y
    zf = {(i, len(rows) - 1 - j): Z[j][i] for j in range(len(rows)) for i in range(len(cols))}   # Fusion row index
    t_blank = design.userParameters.itemByName("t_blank").value * 10
    if max(max(r) for r in Z) > t_blank: raise RuntimeError("a handle above t_blank")

    start = tl.count
    old.deleteMe()                                          # a rebuild of S6's own Form, not of Josh's shaping (guarded above)
    form = comp.features.formFeatures.add()
    P, Vc = adsk.core.Point3D.create, adsk.core.Vector3D.create
    nx, ny = len(X) - 1, len(Y) - 1
    inp = form.tSplineBodies.createPlaneInput(P(mm(X[0]), mm(Y[0]), 0), Vc(1, 0, 0), Vc(0, 1, 0), mm(X[-1] - X[0]), mm(Y[-1] - Y[0]))
    inp.xFaceCount, inp.yFaceCount = nx, ny
    inp.isXSymmetric = inp.isYSymmetric = inp.isZSymmetric = False
    dx, dy = (X[-1] - X[0]) / nx, (Y[-1] - Y[0]) / ny
    form.startEdit()
    try:
        tsb = form.tSplineBodies.addByShapeInput(inp)
        tsb.name = SURFACE
        for v in tsb.vertices:
            g = v.geometry
            i, j = round((g.x * 10 - X[0]) / dx), round((g.y * 10 - Y[0]) / dy)
            v.move(Vc(mm(X[i]) - g.x, mm(Y[j]) - g.y, mm(zf[(i, j)]) - g.z))
    finally:
        form.finishEdit()
    form.name = NAME
    tsb = form.tSplineBodies.item(0)
    worst, valence = 0.0, {}
    for v in tsb.vertices:
        g = v.geometry
        i = min(range(len(X)), key=lambda k: abs(X[k] - g.x * 10)); j = min(range(len(Y)), key=lambda k: abs(Y[k] - g.y * 10))
        worst = max(worst, abs(g.x * 10 - X[i]), abs(g.y * 10 - Y[j]), abs(g.z * 10 - zf[(i, j)]))
        valence[len(v.edges)] = valence.get(len(v.edges), 0) + 1
    sbody = form.bodies.item(0); sbody.name = SURFACE
    root = design.rootComponent
    def zs_(x, y):                                          # design frame in, surface height out
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(mm(x), mm(-y), mm(300)), Vc(0, 0, -1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        hits = [hp.item(k).z * 10 for k in range(hp.count) if found.item(k).body.name == SURFACE]
        return round(max(hits), 3) if hits else None
    plate = [zs_(-41.2 + 88.8 * a / 6, -22.85 + 40 * b / 4) for a in range(7) for b in range(5)]
    plate = [z for z in plate if z is not None]
    probes = {"bridge plate centre": zs_(3.2, -2.85), "bridge pickup centre": zs_(0, -44), "neck pickup centre": zs_(0, -140),
              "bass horn narrow (wrist)": zs_(-88, -262), "armpit 5 mm in": zs_(-98, -181)}
    pv = pr["checks"]
    out = {"stage": "s06b rough-in", "trial": TRIAL, "proposal": PROPOSAL, "feature": form.name, "health": int(form.healthState),
           "faces": [nx, ny], "old_form_faces": faces_before, "cage": {"faces": tsb.faces.count, "points": tsb.vertices.count, "valence": valence,
           "worst_readback_mm": round(worst, 4)}, "cols_mm": X, "rows_mm_fusion": Y,
           "plate": {"min": min(plate), "max": max(plate), "range": round(max(plate) - min(plate), 3)},
           "plate_estimate": pv["seats"]["bridge plate"], "probes": probes, "timeline": tl.count,
           "features_added": tl.count - start, "unhealthy": unhealthy(tl)}
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", "s06b.json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose")
