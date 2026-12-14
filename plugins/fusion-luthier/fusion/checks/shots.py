"""shots.py: the body's fixed views (`playbooks/fusion/inspection.md`, "Fixed views for the body"): plan from above,
side from the bass side, a low raking three-quarter view, and that view with Zebra stripes both ways. The same
cameras every time, 1600 x 1000 px, saved as <project>/fusion/shots/<PREFIX>_<view>.png. Sketches, datums, the
origin and the HW_* dummies are hidden.
PREVIEW_SPLIT (for S6, before S7 exists): split the blank with the dome Form's surface and hide the offcut and the
surface, so the pictures show the carved body the Form makes now, and the report says whether the Split crosses
(P5 step 4). Always raises at the end, so Fusion rolls back the split, the Zebra and the visibility [tested
2026-12-13, T2 and T9]; the PNGs stay on disk. Set PREFIX before a run. Standalone (MCP or Scripts and Add-ins)."""
import adsk.core, adsk.fusion, json, os

DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
SHOTS = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/fusion/shots")
PREFIX = "<date>_<stage>"                       # e.g. "2026-12-14_S6_dome-start"
COMP, BLANK, SURFACE = "Body", "Body blank", "Dome surface"
PREVIEW_SPLIT = True
W, H_PX = 1600, 1000
H = adsk.fusion.FeatureHealthStates

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    if "<" in PREFIX: raise RuntimeError("set PREFIX")
    root = design.rootComponent
    comp = next(c for c in design.allComponents if c.name == COMP)
    P, Vc = adsk.core.Point3D.create, adsk.core.Vector3D.create
    out = {"prefix": PREFIX}
    surf = comp.bRepBodies.itemByName(SURFACE)
    body = comp.bRepBodies.itemByName(BLANK)
    if PREVIEW_SPLIT:
        if surf is None or body is None: raise RuntimeError(f"need {BLANK!r} and {SURFACE!r} in {COMP}")
        sp = comp.features.splitBodyFeatures
        f = sp.add(sp.createInput(body, surf, True))
        pieces = list(f.bodies)
        out["split"] = {"health": int(f.healthState), "pieces": len(pieces),
                        "volumes_cm3": [round(b.physicalProperties.volume, 2) for b in pieces]}
        if f.healthState != H.HealthyFeatureHealthState or len(pieces) < 2:
            raise RuntimeError(f"the Split doesn't cross: {out}")
        pieces.sort(key=lambda b: b.physicalProperties.centerOfMass.z)
        body = pieces[0]                        # the lower piece is the body; the offcut is above [dome-crease-edges.md S7]
        for b in pieces[1:]: b.isLightBulbOn = False
        surf.isLightBulbOn = False
        out["carved_cm3"] = round(body.physicalProperties.volume, 2)
    root.isSketchFolderLightBulbOn = False
    root.isConstructionFolderLightBulbOn = False
    root.isOriginFolderLightBulbOn = False
    for occ in root.occurrences:
        if occ.component.name.startswith("HW_"): occ.isLightBulbOn = False

    vp = app.activeViewport
    was = vp.camera
    bb = body.boundingBox
    cx, cy = (bb.minPoint.x + bb.maxPoint.x) / 2, (bb.minPoint.y + bb.maxPoint.y) / 2
    zt = bb.maxPoint.z
    def shoot(view, ctype, eye, target, up):
        cam = vp.camera
        cam.cameraType = ctype
        cam.eye, cam.target, cam.upVector = eye, target, up
        cam.isSmoothTransition = False
        cam.isFitView = True
        vp.camera = cam
        vp.refresh(); adsk.doEvents()
        path = os.path.join(SHOTS, f"{PREFIX}_{view}.png")
        out.setdefault("saved", {})[view] = vp.saveAsImageFile(path, W, H_PX)
    ortho, persp = adsk.core.CameraTypes.OrthographicCameraType, adsk.core.CameraTypes.PerspectiveCameraType
    rake = (P(cx - 40, cy - 55, zt + 14), P(cx, cy, zt * 0.6), Vc(0, 0, 1))   # from the tail and bass side, low
    shoot("plan", ortho, P(cx, cy, 200), P(cx, cy, 0), Vc(0, 1, 0))           # neck up, bass on the left
    shoot("side-bass", ortho, P(-200, cy, zt / 2), P(0, cy, zt / 2), Vc(0, 0, 1))
    shoot("raking", persp, *rake)
    za = design.analyses.zebraAnalyses
    ctx = body.createForAssemblyContext(root.allOccurrencesByComponent(comp).item(0))   # analyses need the proxy [A3]
    zi = za.createInput([ctx])
    zi.isHighQuality = True                      # the fast display steps the stripes, which reads as a flaw that isn't there
    zebra = za.add(zi)
    shoot("raking-zebra", persp, *rake)
    zebra.isLightBulbOn = False                  # then the same stripes turned 90 degrees [B1-S1]
    zi2 = za.createInput([ctx])
    zi2.isVertical = not zi.isVertical
    zi2.isHighQuality = True
    za.add(zi2)
    shoot("raking-zebra-90", persp, *rake)
    vp.camera = was
    vp.refresh()
    print(json.dumps(out))
    raise RuntimeError("shots: rolled back on purpose (this is the normal end)")
