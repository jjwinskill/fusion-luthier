import adsk.core, adsk.fusion, math
TOP = {"neck pocket": [[-2.8, 28.0885], [-2.8, 18.235], [-2.7969, 18.1728], [-2.7727, 18.0507], [-2.725, 17.9357], [-2.693, 17.8822], [-2.614, 17.786], [-2.5178, 17.707], [-2.4643, 17.675], [-2.3493, 17.6273], [-2.2272, 17.6031], [2.165, 17.6], [2.2889, 17.6122], [2.3493, 17.6273], [2.4643, 17.675], [2.5178, 17.707], [2.614, 17.786], [2.693, 17.8822], [2.7517, 17.992], [2.7727, 18.0507], [2.7969, 18.1728], [2.8, 18.235], [2.8, 28.0885]], "neck pickup (P90 soapbar)": [[3.965, 15.825], [-3.965, 15.825], [-4.043, 15.8173], [-4.1181, 15.7946], [-4.2188, 15.7342], [-4.2976, 15.6472], [-4.3478, 15.5411], [-4.3631, 15.4642], [-4.365, 12.575], [-4.3573, 12.497], [-4.3346, 12.4219], [-4.2742, 12.3212], [-4.1872, 12.2424], [-4.0811, 12.1922], [-3.965, 12.175], [3.965, 12.175], [4.043, 12.1827], [4.1181, 12.2054], [4.1872, 12.2424], [4.2742, 12.3212], [4.3346, 12.4219], [4.3631, 12.5358], [4.365, 15.425], [4.3573, 15.503], [4.3346, 15.5781], [4.2976, 15.6472], [4.2478, 15.7078], [4.1872, 15.7576], [4.1181, 15.7946], [4.043, 15.8173]], "bridge pickup (P90 soapbar)": [[3.965, 6.225], [-3.965, 6.225], [-4.043, 6.2173], [-4.1181, 6.1946], [-4.2188, 6.1342], [-4.2742, 6.0788], [-4.3346, 5.9781], [-4.3631, 5.8642], [-4.365, 2.975], [-4.3573, 2.897], [-4.3346, 2.8219], [-4.2742, 2.7212], [-4.1872, 2.6424], [-4.0811, 2.5922], [-3.965, 2.575], [3.965, 2.575], [4.043, 2.5827], [4.1181, 2.6054], [4.1872, 2.6424], [4.2742, 2.7212], [4.3346, 2.8219], [4.3631, 2.9358], [4.365, 5.825], [4.3573, 5.903], [4.3346, 5.9781], [4.2976, 6.0472], [4.2478, 6.1078], [4.1872, 6.1576], [4.1181, 6.1946], [4.043, 6.2173]], "bridge plate": [[3.6, 2.2], [3.6, -2.2], [-3.6, -2.2], [-3.6, 2.2]], "trem slot": [[3.9, -0.4], [3.9, -1.8], [-3.9, -1.8], [-3.9, -0.4]]}
REAR = {"trem spring cavity": [[2.25, 7.2], [-2.3088, 7.1971], [-2.4242, 7.1742], [-2.4796, 7.1543], [-2.5833, 7.0989], [-2.6743, 7.0243], [-2.7489, 6.9333], [-2.7792, 6.8828], [-2.8242, 6.7742], [-2.8385, 6.7171], [-2.85, 6.6], [-2.85, -2.0], [-2.8385, -2.1171], [-2.8242, -2.1742], [-2.8043, -2.2296], [-2.7489, -2.3333], [-2.7138, -2.3806], [-2.6306, -2.4638], [-2.5328, -2.5292], [-2.4242, -2.5742], [-2.3088, -2.5971], [-2.25, -2.6], [2.25, -2.6], [2.3671, -2.5885], [2.4242, -2.5742], [2.5328, -2.5292], [2.6306, -2.4638], [2.6743, -2.4243], [2.7138, -2.3806], [2.7792, -2.2828], [2.8242, -2.1742], [2.8471, -2.0588], [2.85, -2.0], [2.8471, 6.6588], [2.8242, 6.7742], [2.8043, 6.8296], [2.7489, 6.9333], [2.6743, 7.0243], [2.5833, 7.0989], [2.4796, 7.1543], [2.3671, 7.1885]], "trem block pocket": [[2.85, -0.2], [2.85, -2.6], [-2.85, -2.6], [-2.85, -0.2]], "control cavity (rear)": [[6.517, -6.334], [6.578, -6.644], [6.755, -7.017], [6.956, -7.262], [7.287, -7.508], [7.579, -7.629], [7.988, -7.689], [8.303, -7.658], [8.691, -7.519], [9.062, -7.244], [9.371, -6.781], [9.481, -6.358], [9.5, -5.497], [9.636, -5.241], [9.941, -5.097], [11.594, -5.087], [11.925, -5.004], [12.162, -4.878], [12.488, -4.552], [12.654, -4.199], [12.7, -3.74], [12.563, -3.274], [12.24, -2.88], [11.809, -2.656], [11.466, -2.605], [9.941, -2.603], [9.754, -2.546], [9.603, -2.422], [9.5, -2.203], [9.483, -1.366], [9.422, -1.056], [9.245, -0.683], [9.044, -0.438], [8.581, -0.129], [8.158, -0.019], [7.721, -0.037], [7.309, -0.181], [7.046, -0.356], [6.768, -0.662], [6.619, -0.941], [6.519, -1.342]]}
HOLES = {"volume": [8.0, -1.5], "tone": [8.0, -6.2], "switch": [11.459999999999999, -3.85]}
CREASE = {"S": [-13.5024, 22.9185], "P": [-9.9128, 19.4379], "M": [-8.7838, 17.3939], "E": [-8.9885, 15.0678], "F": [-13.4601, 4.0]}
JACK = [13.440000000000001, -8.379999999999999]
JDIR = [0.7071067811865476, -0.7071067811865475]
P3 = lambda x, y: adsk.core.Point3D.create(x, y, 0)
def poly(sk, pts):
    L = sk.sketchCurves.sketchLines
    first = prev = None
    for x, y in pts:
        p = P3(x, y)
        if prev is None:
            first = prev = p; continue
        ln = L.addByTwoPoints(prev, p); prev = ln.endSketchPoint
        if first.__class__ is adsk.core.Point3D: first = ln.startSketchPoint
    L.addByTwoPoints(prev, first)
def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    out = []
    # 1. the 44 mm blank from the outline sketch
    sk0 = root.sketches.itemByName("Body outline (horn C)")
    prof = sk0.profiles.item(0)
    ext = root.features.extrudeFeatures.addSimple(prof, adsk.core.ValueInput.createByString("44 mm"), adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    ext.bodies.item(0).name = "Body blank (44 mm)"
    out.append("blank extruded")
    # 2. a plane on top of the blank
    pin = root.constructionPlanes.createInput()
    pin.setByOffset(root.xYConstructionPlane, adsk.core.ValueInput.createByString("44 mm"))
    topPlane = root.constructionPlanes.add(pin); topPlane.name = "Top of blank (44 mm)"
    # 3. top routes and the bridge plate
    sk = root.sketches.add(topPlane); sk.name = "Top routes (pocket, pickups, bridge plate, trem slot)"
    for n, pts in TOP.items():
        poly(sk, pts)
    # 4. rear cavities, on the back
    skr = root.sketches.add(root.xYConstructionPlane); skr.name = "Rear cavities (controls, trem)"
    for n, pts in REAR.items():
        poly(skr, pts)
    # 5. controls: pot and toggle holes, and the side jack position and direction
    skc = root.sketches.add(topPlane); skc.name = "Controls (volume, tone, toggle, side jack)"
    C = skc.sketchCurves.sketchCircles
    for n, (x, y) in HOLES.items():
        C.addByCenterRadius(P3(x, y), 0.6 if n == "switch" else 0.475)
    skc.sketchPoints.add(P3(*JACK))
    skc.sketchCurves.sketchLines.addByTwoPoints(P3(*JACK), P3(JACK[0] + 2.5 * JDIR[0], JACK[1] + 2.5 * JDIR[1]))
    # 6. the crease line: straight at the arm's angle, one arc, straight down the waist
    skk = root.sketches.add(topPlane); skk.name = "Crease line (arm angle, curve, straight)"
    L = skk.sketchCurves.sketchLines; A = skk.sketchCurves.sketchArcs
    l1 = L.addByTwoPoints(P3(*CREASE["S"]), P3(*CREASE["P"]))
    a1 = A.addByThreePoints(l1.endSketchPoint, P3(*CREASE["M"]), P3(*CREASE["E"]))
    l2 = L.addByTwoPoints(a1.endSketchPoint if a1.endSketchPoint.geometry.distanceTo(P3(*CREASE["E"])) < 1e-3 else a1.startSketchPoint, P3(*CREASE["F"]))
    out.append("sketches: " + ", ".join(s.name for s in root.sketches))
    app.activeViewport.fit()
    print("\n".join(out))
