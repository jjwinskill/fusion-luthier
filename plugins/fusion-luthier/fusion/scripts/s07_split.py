"""s07_split.py: stage S7, the Split (`playbooks/body/dome-crease-edges.md`, "Split and remove"). In Body: Split Body
with "Body blank" as the target and the dome Form's surface ("Dome surface") as the tool, used directly, no Convert
[tested 2026-12-12, E3·24]; then Remove the upper piece, found by position (the higher centre of mass), not by order.
The kept piece keeps the name "Body blank" (`fusion/checks/top_grid.py` reads it from S7 on); the Form stays live
and hidden, so editing it updates the carved top. Two features, grouped "s07 split".
Guards: the right document, nothing open for editing (P4), the timeline at its end and healthy, the Form and blank
present, and no Split yet (it refuses to run twice). TRIAL = True rolls everything back after the report.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s07.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"
STAGE, COMP = "s07 split", "Body"
BLANK, SURFACE, FORM = "Body blank", "Dome surface", "Dome (Form)"
TRIAL = False
def mm(v): return v * 0.1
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
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}")
    if design.activeEditObject != design.rootComponent:
        raise RuntimeError(f"something is open for editing ({design.activeEditObject.objectType}): close it first (P4, rule 19)")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    comp = next((c for c in design.allComponents if c.name == COMP), None)
    if comp.features.splitBodyFeatures.count: raise RuntimeError("Body already has a Split: S7 has run")
    if comp.features.formFeatures.count != 1 or comp.features.formFeatures.item(0).name != FORM: raise RuntimeError("no dome Form (S6)")
    blank, surf = comp.bRepBodies.itemByName(BLANK), comp.bRepBodies.itemByName(SURFACE)
    if blank is None or surf is None: raise RuntimeError(f"need {BLANK!r} and {SURFACE!r} in {COMP}")
    vol_blank = blank.physicalProperties.volume
    start, out = tl.count, {"stage": STAGE, "trial": TRIAL}

    sp = comp.features.splitBodyFeatures
    split = sp.add(sp.createInput(blank, surf, True))
    split.name = "Split by dome"
    pieces = sorted(split.bodies, key=lambda b: b.physicalProperties.centerOfMass.z)
    if split.healthState != H.HealthyFeatureHealthState or len(pieces) != 2:
        raise RuntimeError(f"the Split doesn't cross cleanly: health {int(split.healthState)}, {len(pieces)} pieces")
    keep, offcut = pieces
    vols = {"kept": round(keep.physicalProperties.volume, 2), "offcut": round(offcut.physicalProperties.volume, 2)}
    rem = comp.features.removeFeatures.add(offcut)
    rem.name = "Remove offcut"
    keep.name = BLANK
    surf.isLightBulbOn = False

    root = design.rootComponent
    P, Vc = adsk.core.Point3D.create, adsk.core.Vector3D.create
    def z_at(x, y):                                          # design frame in; highest hit on the kept body
        hp = adsk.core.ObjectCollection.create()
        found = root.findBRepUsingRay(P(mm(x), mm(-y), mm(300)), Vc(0, 0, -1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        hits = [hp.item(k).z * 10 for k in range(hp.count) if found.item(k).body.name == BLANK]
        return round(max(hits), 3) if hits else None
    solids = [b.name for b in comp.bRepBodies if b.isSolid and b.isVisible]
    end = tl.count - 1
    if end > start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(blank_cm3=round(vol_blank, 2), volumes_cm3=vols, split_health=int(split.healthState), remove_health=int(rem.healthState),
               visible_solids=solids, probes={"bridge plate": z_at(3.2, -2.85), "bridge pickup": z_at(0, -44), "neck pickup": z_at(0, -140),
               "bass horn wrist": z_at(-88, -262), "armpit 5 mm in": z_at(-98, -181), "lower bass bout 5 mm in": z_at(-150, -11)},
               features=end - start + 1, timeline=tl.count, unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    if not TRIAL:
        with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as fh: fh.write(txt)
    print(txt)
    if TRIAL: raise RuntimeError("TRIAL: rolled back on purpose")
