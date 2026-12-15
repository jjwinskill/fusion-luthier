"""diag_shots.py: read-only close-ups for the 15 Dec diagnosis (Josh's five red circles). Moves only the camera,
saves each view with saveAsImageFile, then puts the camera back as it was. Creates, edits and saves nothing in the
design; run with readOnly: true through fusion/lib/fusion_mcp.py, with VIEWS and OUT_DIR replaced.
VIEWS: [name, eye [x, y, z], target [x, y, z], up [x, y, z], "persp" | "ortho", ortho half-width mm], Fusion frame, mm."""
import adsk.core, adsk.fusion, json, os

DOC_NAME = "offset-fly"
OUT_DIR = "/tmp"
VIEWS = []
W, H_PX = 1600, 1000


def run(_context: str):
    app = adsk.core.Application.get()
    if app.activeDocument.dataFile is None or app.activeDocument.dataFile.name != DOC_NAME:
        raise RuntimeError("wrong document %r" % app.activeDocument.name)
    P, V = adsk.core.Point3D.create, adsk.core.Vector3D.create
    vp = app.activeViewport
    was = vp.camera
    out = {}
    try:
        for name, eye, tgt, up, kind, half in VIEWS:
            cam = vp.camera
            cam.cameraType = (adsk.core.CameraTypes.OrthographicCameraType if kind == "ortho"
                              else adsk.core.CameraTypes.PerspectiveCameraType)
            cam.eye = P(*[c / 10 for c in eye]); cam.target = P(*[c / 10 for c in tgt]); cam.upVector = V(*up)
            cam.isSmoothTransition = False
            cam.isFitView = False
            if kind == "ortho":
                cam.setExtents(2 * half / 10, 2 * half / 10 * H_PX / W)
            vp.camera = cam
            vp.refresh(); adsk.doEvents()
            path = os.path.join(OUT_DIR, name + ".png")
            out[name] = vp.saveAsImageFile(path, W, H_PX)
    finally:
        vp.camera = was
        vp.refresh()
    print(json.dumps(out))
