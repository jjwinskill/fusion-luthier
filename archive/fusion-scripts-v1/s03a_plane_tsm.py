import adsk.core, adsk.fusion
# a T-spline plane over the body (cm; neck toward +Y), 15 x 21 faces; prints its TSM text and removes it again
X0, Y0, XS, YS, NX, NY = -17.0, -12.3, 33.5, 46.2, 15, 21
def run(_context: str):
    app = adsk.core.Application.get()
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    ff = root.features.formFeatures.add()
    ff.startEdit()
    tb = ff.tSplineBodies
    pi = tb.createPlaneInput(adsk.core.Point3D.create(X0, Y0, 0), adsk.core.Vector3D.create(1, 0, 0),
                             adsk.core.Vector3D.create(0, 1, 0), XS, YS)
    pi.xFaceCount = NX; pi.yFaceCount = NY
    body = tb.addByShapeInput(pi)
    txt = body.getTSMDescription()
    ff.finishEdit()
    ff.deleteMe()
    print(txt)
