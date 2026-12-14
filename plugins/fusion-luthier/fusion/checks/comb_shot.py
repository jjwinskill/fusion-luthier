"""comb_shot.py: curvature combs on the blank's top edge, as a top-view picture (P34 step 5, S5 done-when).
Adds a curvature-comb analysis on the top edge of BODY, hides sketches and datums, looks straight down
(orthographic, neck up), saves a PNG to OUT, puts the camera back, then raises on purpose so Fusion rolls the
analysis and the folder visibility back [rollback, tested 2026-12-13, T2 and T9]. The PNG stays on disk.
Set OUT, DENSITY and SCALE before a run. Standalone (MCP or Scripts and Add-ins)."""
import adsk.core, adsk.fusion, json, os

DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
COMP, BODY = "Body", "Body blank"
OUT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/fusion/shots/comb_raw.png")
DENSITY, SCALE = 100, 2.0                       # density 2-100; Fusion's defaults (50, 10) are too coarse and too long [A3]
W, H_PX = 1600, 1600

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r}: see P34 step 0")
    root = design.rootComponent
    comp = next(c for c in design.allComponents if c.name == COMP)
    body = comp.bRepBodies.itemByName(BODY)
    if body is None: raise RuntimeError(f"no body {BODY!r} in {COMP}")
    occ = root.allOccurrencesByComponent(comp).item(0)
    top = max(body.faces, key=lambda f: f.pointOnFace.z)          # the face at t_blank
    edges = [e.createForAssemblyContext(occ) for e in top.edges]  # a Python list, not an ObjectCollection [A3]
    root.isSketchFolderLightBulbOn = False
    root.isConstructionFolderLightBulbOn = False
    root.isOriginFolderLightBulbOn = False
    vp = app.activeViewport
    was = vp.camera
    bb = body.boundingBox
    cy = (bb.minPoint.y + bb.maxPoint.y) / 2
    cam = vp.camera
    cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType
    cam.target = adsk.core.Point3D.create(0, cy, 0)
    cam.eye = adsk.core.Point3D.create(0, cy, 200)
    cam.upVector = adsk.core.Vector3D.create(0, 1, 0)             # Fusion +Y, toward the neck, points up
    cam.isFitView = True
    vp.camera = cam
    vp.refresh(); adsk.doEvents()                                 # frame the body before the comb exists
    cca = design.analyses.curvatureCombAnalyses
    inp = cca.createInput(edges)
    if DENSITY is not None: inp.density = DENSITY
    if SCALE is not None: inp.scale = SCALE
    comb = cca.add(inp)
    out = {"edges": len(edges), "density": comb.density, "scale": comb.scale}

    vp.refresh(); adsk.doEvents()
    out["saved"] = vp.saveAsImageFile(OUT, W, H_PX)
    vp.camera = was
    vp.refresh()
    print(json.dumps(out))
    raise RuntimeError("comb shot: rolled back on purpose (this is the normal end)")
