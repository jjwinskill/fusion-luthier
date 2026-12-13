# A2: Fusion API scripting patterns for an agent-driven model

Researcher slice: how Claude should write Fusion API (application programming interface) Python scripts that run through the local Fusion MCP (Model Context Protocol) server's `fusion_mcp_execute` tool, for the offset-fly body.
Researched 2026-12-12. Sources are numbered at the end; `[n]` marks a citation. **UNVERIFIED** marks claims I could not confirm from a source in this session (usually API names I know from the reference but did not open). Check those with a quick read-only script before relying on them.

---

## Key findings (do's and don'ts)

**Do**
1. **Pass every length to geometry calls in cm (centimetres), every angle in radians.** These are the "database units" and "the internal units always use these types without any exceptions" [1]. Use `ValueInput.createByString("44 mm")` for anything that becomes a feature or parameter value, so the units are explicit and the value can stay an expression [1][3].
2. **Drive features from named user parameters** (`ValueInput.createByString("body_thk")`). A string input is "evaluated the same as other strings entered by the user", so parameter names and expressions such as `hole_depth / 2` work [1]. The feature then stays editable in the timeline and in Josh's Parameters dialog.
3. **Upsert parameters**: look a parameter up by name, create it only if it is missing, otherwise set `.expression` [3][4][6]. Setting an expression recomputes the model; Autodesk's own animation sample changes a parameter in a loop and renders an image after each change [32].
4. **Let exceptions escape `run()`.** Print the traceback first if you like, then `raise`. A third-party guide to this exact MCP tool says "any exception comes back as the error" and advises not catching exceptions in `run` [21]. A swallowed exception very likely also means **no rollback**, leaving a half-built model (UNVERIFIED that the rollback is triggered by the exception; see Q5).
5. **Check timeline state before writing**: design is parametric, marker is at the end, and no feature is in an error state. The marker position, rollback and health are all readable on `Timeline` and `TimelineObject` [12][13].
6. **Name everything you create**, and find things by name (or by stored entity token) next run. Tokens must be resolved with `Design.findEntityByToken`, never compared as strings [8][9][14].
7. **Wrap each modelling stage in a named timeline group** (`timeline.timelineGroups.add(start, end)`) so Josh sees "Stage 3: neck pocket" not 14 loose features [11]. Groups cannot contain an existing group [11].
8. **Verify numerically, then visually.** Volume, area and centre of mass from `getPhysicalProperties`, thickness from ray casts, clearances from `measureMinimumDistance`, then a fixed-camera image [24][25][27][32][33].
9. **Use the new DXF export**: `ExportManager.createDXFSketchExportOptions(filename, sketch)` (January 2025, still marked preview). `Sketch.saveAsDXF` was retired in July 2025 [45][46][47].
10. **Keep one Form feature per sculpted body** and edit it with `startEdit()`/`finishEdit()`. After API edits made outside edit mode, call `FormFeature.updateBRep()` so the solid catches up [14][16].

**Don't**
1. Don't use `createByReal(44)` thinking it means 44 mm: a real is read in database units, so it is 44 cm [1][3].
2. Don't call `ui.messageBox`, `ui.selectEntity` or any other modal or interactive call in an MCP script. Nobody is there to click, so the tool call blocks (UNVERIFIED for this server, but these calls wait for user input).
3. Don't call `doc.save()` inside the script if the server wraps scripts in a transaction: "Saving a document is not supported within any of the Command related events" because a transaction is open [48][49]. Save through the MCP server's document action, and only when Josh asks [21].
4. Don't leave a Boundary Fill input dangling. Creating the input "starts a boundary fill transaction"; if you never call `add` or `cancel`, "it leaves Fusion in a bad state and there will be undo problems and possibly a crash" [35].
5. Don't switch `design.designType` to direct modelling to "speed things up". It throws away the timeline (UNVERIFIED wording; Fusion's own behaviour when you choose "Do not capture design history").
6. Don't compare entity tokens as strings; the same entity can give different token strings over time [9][14].
7. Don't rely on `Camera.viewOrientation` for pixel-repeatable screenshots; the reference says the orientation "may not be consistent between views" [33]. Set `eye`, `target` and `upVector` explicitly.

---

## Q1. Units and values

**Facts**
- Design database units: length cm, angle radians, mass kg. CAM uses some different units [1].
- `ValueInput.createByString(s)`: evaluated like typed user input. A unitless string such as `"3"` takes the user's active units; `"3 in"` is always inches; expressions (`"3/2"`) and parameter names are allowed [1].
- `ValueInput.createByReal(x)`: "the value is assumed to be in database units of whatever unit is needed" [1]. In `UserParameters.add`, 5 with a length unit is 5 cm and 5 with an angle unit is 5 radians [3].
- Raw geometry (`Point3D.create`, sketch points, ray origins) takes no units: always cm. An Autodesk forum answer: for sketch points "you'll have to specify those values in centimeters" [55].
- `UnitsManager` [1][2]:
  - `evaluateExpression(expr, units)` returns a value in database units.
  - `isValidExpression(expr, units)` checks an expression before you use it.
  - `convert(value, fromUnits, toUnits)` converts between units.
  - `formatValue(...)` replaces the retired `formatInternalValue` for display strings.
  - `defaultLengthUnits` gives the display unit ("mm" for Josh); `internalUnits` gives the internal-units string used in conversions.
- `STLExportOptions.surfaceDeviation` and `maximumEdgeLength` are in cm; `normalDeviation` is in radians [41]. `measureMinimumDistance` returns cm [27].

**Staying safe with cm.** Never write a bare number that means millimetres. Use one helper and name every variable with its unit:

```python
MM = 0.1                      # cm per mm
def mm(v): return v * MM      # mm -> cm (API units)
def to_mm(v_cm): return v_cm / MM

def P(x_mm, y_mm, z_mm=0.0):  # world point from mm
    return adsk.core.Point3D.create(mm(x_mm), mm(y_mm), mm(z_mm))

def V(expr):                  # ValueInput from an expression with units / param names
    return adsk.core.ValueInput.createByString(expr)

um = design.unitsManager      # (design = adsk.fusion.Design.cast(app.activeProduct))
assert um.isValidExpression('44 mm', 'cm')
thk_cm = um.evaluateExpression('body_thk', 'mm')  # always returns database units (cm)
print('body_thk =', to_mm(thk_cm), 'mm')
```

Print every reported value back in mm (`to_mm`) so Josh's numbers and the script's numbers match. Angles: `math.radians(4.5)` for geometry, `createByString("4.5 deg")` for feature inputs.

---

## Q2. User parameters

**API.** `design.userParameters.add(name, valueInput, units, comment)` returns the `UserParameter`, or null on failure [3].
- `units` is a unit string ("mm", "deg"). An empty string makes a unitless number; `"Text"` makes a text parameter [3].
- A string value "is used as an expression", like the Parameters dialog, e.g. `"5 + Length"`; its units must match the unit type [3].
- Booleans: there is no boolean ValueInput. Use a unitless parameter with expression `"true"`/`"false"` (evaluates to 1/0) [3].
- Text parameters need quoted literals (`"'Gotoh 37'"`) or `textValue` [3][4].

**Expressions.** `Parameter.expression` gets or sets the expression. A bare number uses document default units; `"6.25 in"` pins the units; other parameters and arithmetic are allowed (`"Length / 2"`) [4]. Anything you can type in the dialog works from the API, according to a forum answer quoted in search results [6].

**Lookup.** `design.userParameters.itemByName(name)` (or `design.allParameters.itemByName`) takes the name as shown in the Parameters dialog and returns null if there is none [6].

**Naming rules.** Not documented. The user manual says only that a name must be unique [5]. There is a forum bug report about spaces in parameter names [7]. **Safe convention (UNVERIFIED as a rule, but never fails):** lowercase letters, digits and underscores, starting with a letter (`body_thk`, `neck_pocket_d`, `bridge_post_x`). Avoid names that are also unit names (`mm`, `in`, `ft`, `deg`); expression parsing can confuse them (UNVERIFIED).

**Model parameters.** Every feature dimension is a model parameter (`d12` and so on). If the feature input was `createByString("body_thk")`, its model parameter's expression is `body_thk`, so changing the user parameter drives it [1][4].

```python
def ensure_param(design, name, expr, units='mm', comment=''):
    ups = design.userParameters
    p = ups.itemByName(name)
    if p is None:
        p = ups.add(name, adsk.core.ValueInput.createByString(expr), units, comment)
        if p is None:
            raise RuntimeError(f'could not create parameter {name}={expr}')
        print(f'+ param {name} = {p.expression}')
    elif p.expression != expr:
        old = p.expression
        p.expression = expr                      # triggers recompute
        print(f'~ param {name}: {old} -> {p.expression}')
    return p

ensure_param(design, 'body_thk', '44 mm', comment='blank thickness')
ensure_param(design, 'top_carve_depth', 'body_thk * 0.25')
```

After a parameter change, run the health check from Q4. A parameter edit can break a downstream fillet or split without raising an exception.

---

## Q3. Naming and finding things

**Names.**
- Bodies (`body.name`), sketches (`sketch.name`), construction planes (`plane.name`), features (`feature.name`) and timeline objects (`timelineObject.name`) all have settable names. The timeline object's name is shared with the underlying feature [13][14].
- Find them with `comp.bRepBodies.itemByName`, `comp.sketches.itemByName`, `comp.constructionPlanes.itemByName` and `comp.features.itemByName` (UNVERIFIED: these collection `itemByName` methods exist in the reference, not opened this session).

**Entity tokens** [8][9][10][14]:
- `entity.entityToken` is a string you can store (in a file or a text parameter) and resolve later with `design.findEntityByToken(token)`.
- It returns a **list**. Usually it has one item, but if a face was later split, "all pieces representing the original face are returned", the first being the closest match. An empty list means the entity is gone.
- Token strings for the same entity can differ over time. Resolve both tokens and compare the entities instead.
- Features and components are the stable things to token. Faces are fragile because modelling changes them.

**Attributes** (UNVERIFIED, from the reference, not opened): `entity.attributes.add(groupName, name, value)` and `design.findAttributes(groupName, name)` tag an entity by role ("offsetfly"/"role" = "carve_tool"). The tag survives renames, so it is a good second key alongside names.

**Timeline groups.** `design.timeline.timelineGroups.add(startIndex, endIndex)` groups consecutive items. It returns null on failure, and fails if any item in the range is already a group [11]. A `TimelineGroup` is a `TimelineObject`, so set `.name` [13]. Since November 2026 the browser can also be organised with nested groups: `Component.bodyGroups`, `sketchGroups`, `constructionGroups` [16].

**Idempotent scripts: which strategy?**

| Situation | Strategy |
|---|---|
| Parameters | Upsert by name (Q2). Always safe. |
| A stage the agent owns and nothing downstream yet | Delete-and-rebuild the stage: roll to its first item, delete its items, rebuild, regroup. |
| A stage with downstream features (Josh's or later stages) | Edit in place: change parameter expressions, edit sketch geometry, change extents. Deleting it breaks everything after it. |
| Anything Josh built in the GUI | Never delete. Edit through parameters or ask him. |

```python
def stage(design, name, build_fn):
    """Run build_fn() and group everything it adds into one named timeline group."""
    tl = design.timeline
    if tl.markerPosition != tl.count:
        raise RuntimeError(f'timeline rolled back ({tl.markerPosition}/{tl.count}); roll to end first')
    start = tl.count
    build_fn()
    end = tl.count - 1
    if end > start:                         # a group needs at least 2 items (UNVERIFIED; 1 is harmless to skip)
        g = tl.timelineGroups.add(start, end)
        if g: g.name = name
    print(f'stage "{name}": timeline items {start}..{end}')
```

Before creating, check whether it already exists:

```python
existing = root.features.itemByName('cut_neck_pocket')   # UNVERIFIED method name
if existing:
    print('exists; editing in place'); ...
```

**Re-find by type after undo/delete** (already learned): when a Split Body is deleted, the original solid comes back under a different object. Find it by type and size (the largest solid by volume), not by name.

---

## Q4. Timeline hygiene

**Parametric vs direct.** Work parametric (`design.designType == adsk.fusion.DesignTypes.ParametricDesignType`). Parametric features have `isParametric`, `isSuppressed` and a `timelineObject`; `dissolve` applies only to non-parametric features [14]. Turning off history makes scripts faster, according to a forum user [52], but loses the editable timeline. Don't.

**Timeline API** [12][13]:
- `Timeline.markerPosition`: 0 is the start, `count` is the end.
- `Timeline` methods: `moveToBeginning`, `moveToEnd`, `movetoNextStep` (lower-case "t" in the reference), `moveToPreviousStep`, `play`, `deleteAllAfterMarker`, `item(i)`, `count`, `timelineGroups`.
- `TimelineObject`:
  - `rollTo(rollBefore)` moves the marker before or after the item; it fails on an expanded group.
  - `isSuppressed` is settable.
  - `healthState` and `errorOrWarningMessage` report problems; groups report Unknown health.
  - Also: `isRolledBack`, `index`, `entity`, `parentGroup`, `isGroup`, `deleteObject()` (check `isDeletable`), `reorder(i)`, `canReorder(i)`.
- **New features go in at the marker.** If Josh left the marker rolled back, a script inserts mid-history. Assert `markerPosition == count` in every writing script.

**Health check (run after every writing script and every parameter change):**

```python
def health_report(design):
    H = adsk.fusion.FeatureHealthStates    # enum names UNVERIFIED; print .healthState raw if this errors
    tl, bad = design.timeline, []
    for i in range(tl.count):
        to = tl.item(i)
        if to.isGroup:
            continue                          # groups always report Unknown
        if to.healthState not in (H.HealthyFeatureHealthState,):
            bad.append((i, to.name, int(to.healthState), to.errorOrWarningMessage))
    for b in bad: print('HEALTH', b)
    return bad
```

`design.computeAll()` forces a full recompute; use it after a batch of parameter edits, before measuring (UNVERIFIED: in the reference, not opened this session).

**Components vs bodies.** Use one component per physical part: body blank, neck (reference only), hardware dummies (bridge, pickups) as separate components. Use `root.occurrences.addNewComponent(adsk.core.Matrix3D.create())`, then `.component.name = 'Body'`. Features belong to the component they are created in (`comp.features...`). This is standard Fusion practice; the API cross-component features take a `creationOccurrence` [36]. Hardware dummies as components make clearance checks simple (`measureMinimumDistance` takes occurrences [27]).

**Keeping the Form in one feature** [14][15][16]:
- `comp.features.formFeatures.add()` makes an empty Form feature; its `tSplineBodies` collection creates and holds the T-spline bodies.
- `startEdit()` enters the Form edit mode; `finishEdit()` leaves it and regenerates the BRep (boundary representation) solid.
- `updateBRep()` regenerates the BRep from the current T-spline bodies after API edits such as creasing an edge, and "does nothing while the feature is in edit mode" [14].
- `tSplineManager` (preview) since November 2026 offers insert point, insert edge, add face, subdivide and edit form through `FormInsertPointInput`, `FormAddFaceInput`, `FormSubdivideInput` and `EditFormInput` [16].
- Always pair `startEdit`/`finishEdit` in `try/finally`. Leaving Fusion in Form edit mode after a failed script will confuse both Josh and the next script (UNVERIFIED whether the MCP rollback exits edit mode).

```python
form = root.features.formFeatures.itemByName('Form_top')   # UNVERIFIED itemByName on FormFeatures
form.timelineObject.rollTo(False)        # marker just after the form (False = roll after; UNVERIFIED arg meaning)
form.startEdit()
try:
    ...  # T-spline vertex/edge edits
finally:
    form.finishEdit()
design.timeline.moveToEnd()
```

---

## Q5. Undo and transactions

**Plain Fusion scripts** (no command): "every API call that causes a change within Fusion will show up as a separate operation in the undo list". The reference's example is a three-line triangle, which needs three Undos [17].

**Commands**: "any creation or edits that are done within the execute event handler are automatically grouped into a single transaction", and the undo list shows the command's name. "This capability is a big reason to use a command within a script." `executePreview` work is aborted and redone each time [17].

**No public transaction API.** Autodesk staff said there is no transaction manager in the public API [19]. A forum user found `app.executeTextCommand('Transaction.Start')` / `Transaction.Abort` "appears to work". It is undocumented, and a commenter warned it aborts everything between Start and Abort [19][20]. Not recommended.

**This MCP server.** Josh observed that failed scripts roll back, which means the server already wraps each `fusion_mcp_execute` run in something transaction-like.
- **UNVERIFIED** whether one successful run is **one** undo step. The server could run the script inside a command execute event (one step) or use a private transaction.
- Undo and redo are a separate `fusion_mcp_update` call that returns `canUndo`/`canRedo` and "fails gracefully mid-preview or during an interactive command" [21].
- **Test once, early:** run a script that adds two sketches, call undo once, then read `timeline.count` with a read-only script. Record the answer in the playbook.

**On exception.** The guide to this tool says the exception text is the tool error and advises not catching it [21]. Recommended pattern:

```python
import adsk.core, adsk.fusion, traceback

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    try:
        main(app, design)
    except Exception:
        print(traceback.format_exc())   # full stack in the tool output
        raise                           # keep the server's rollback
```

**Consequence of transaction wrapping:** `Document.save` is not allowed while a command transaction is open [48][49], so a save inside a script may fail. Use the MCP server's document save action instead [21].

---

## Q6. Read-only inspection for verification

All of these change nothing in the design, so they suit `readOnly` scripts. Whether `readOnly` blocks a camera change or `TemporaryBRepManager` use is UNVERIFIED.

**Physical properties** [24]: `body.getPhysicalProperties(accuracy)` returns a `PhysicalProperties` (area, density, mass, volume, moments, and centre of mass, UNVERIFIED property name `centerOfMass`).
- The default `LowCalculationAccuracy` is within ±1%. Use a higher level for final numbers (enum names beyond Low are UNVERIFIED).
- Units: cm³, cm², kg (database units [1]).
- Mass needs a material. Simpler: compute `mass_kg = volume_cm3 * density_g_cm3 / 1000` yourself with the alder density you trust, instead of assigning materials by script.
- `component.getPhysicalProperties` exists too (UNVERIFIED).

```python
pp = body.getPhysicalProperties(adsk.fusion.CalculationAccuracy.HighCalculationAccuracy)  # UNVERIFIED enum name
cm = pp.centerOfMass
bb = body.boundingBox
print(json.dumps({
  'volume_cm3': round(pp.volume, 1),
  'area_cm2': round(pp.area, 1),
  'com_mm': [round(c*10, 1) for c in (cm.x, cm.y, cm.z)],
  'bbox_mm': [[round(v*10,1) for v in bb.minPoint.asArray()], [round(v*10,1) for v in bb.maxPoint.asArray()]],
}))
```

`body.boundingBox` is axis-aligned. `app.measureManager.getOrientedBoundingBox` gives a tight box [26].

**Minimum distance** [27]: `app.measureManager.measureMinimumDistance(a, b)`.
- Accepts occurrences, bodies, faces, edges, vertices, construction geometry, sketch entities, plus temporary `Plane` and `Point3D`.
- Returns a `MeasureResults` "that contains the distance and the two points", in cm. Field names `value`, `positionOne`, `positionTwo` are UNVERIFIED.
- Use for: bridge-post clearance to the carve, cavity floor to the back, minimum wood between the neck pocket and the pickup route.

**Thickness by ray casting** [25]: `comp.findBRepUsingRay(origin, direction, entityType, proximityTolerance=-1, visibleEntitiesOnly=True, hitPoints=None)`.
- Returns entities sorted nearest-first. Pass an `ObjectCollection` as `hitPoints` to get the `Point3D`s, in the same order.
- **Gotcha:** "If an entity is hit more than once, it appears once, at its first intersection." If one face wraps around (possible on a converted T-spline), a single downward ray misses the second hit. Cast once from above and once from below.
- Hidden bodies are ignored unless `visibleEntitiesOnly=False`.

```python
def thickness_mm(root, body, x_mm, y_mm):
    F = adsk.fusion.BRepEntityTypes.BRepFaceEntityType
    def first_z(z0_cm, dz):
        hits = adsk.core.ObjectCollection.create()
        ents = root.findBRepUsingRay(adsk.core.Point3D.create(x_mm/10, y_mm/10, z0_cm),
                                     adsk.core.Vector3D.create(0, 0, dz), F, -1.0, False, hits)
        for i in range(ents.count):
            if ents.item(i).body == body:          # compare entities, not names
                return hits.item(i).z
        return None
    top = first_z(100.0, -1)    # from 1 m above, looking down
    bot = first_z(-100.0, 1)    # from 1 m below, looking up
    return None if top is None or bot is None else round((top - bot) * 10, 2)

grid = [(x, y, thickness_mm(root, body, x, y)) for x in range(-200, 201, 20) for y in range(-180, 181, 20)]
```

Print the grid as compact JSON, or write a CSV next to the run folder and plot it outside Fusion. Comparing that grid to the target height map is a better check than looking at a picture.

**Surface evaluation** (UNVERIFIED details, `SurfaceEvaluator` not opened): `face.evaluator` gives `getPointAtParameter`, `getParameterAtPoint`, `getNormalAtPoint` and `getCurvature`. Each returns a Python tuple with a success flag first, e.g. `(ok, maxTangent, maxCurvature, minCurvature)`. Print the raw tuple once to confirm the order. Curvature is 1/cm; `1/k * 10` gives the radius in mm. Sampling minimum radius along the edge band predicts fillet failure (Q8).

**Analyses** [28][29][30][31]:
- `SectionAnalyses.add(input)` (April 2023) and `ZebraAnalyses.createInput(...)` then `add` are scriptable.
- The `CurvatureMapAnalyses` page shows item access only; no create method was seen, so treat creation as GUI-only.
- No accessibility or draft analysis API was found (UNVERIFIED).
- These analyses are display overlays: create them, then screenshot (Q7). They return no numbers.

**Tessellation** (UNVERIFIED, not opened): `body.meshManager.createMeshCalculator()`, set a quality, then `.calculate()`, which gives `nodeCoordinatesAsDouble` and `nodeIndices`. Use it to dump a point cloud for an outside comparison against the photo trace or the height map.

**Scratch geometry without timeline entries** (UNVERIFIED, not opened): `adsk.fusion.TemporaryBRepManager.get()` can copy a body and run booleans and plane intersections in memory. It is ideal for "area of the section at x = 120 mm" checks that must not touch the design. A forum user recommends it for performance [50].

---

## Q7. Verification by screenshot

**API** [32][33]:
- `viewport.saveAsImageFile(path, width, height)` re-renders at the requested size ("not just scaled"). `0` means the current viewport size; the format comes from the file extension; returns a bool.
- A `Camera` is a temporary copy: "a Camera object is always temporary and not associated with anything". Modify it, then **assign it back** to `viewport.camera`.
- Camera properties: `eye`, `target`, `upVector`, `cameraType`, `perspectiveAngle`, `isFitView` (fit the whole model when applied), `isSmoothTransition` (set False for scripts), `viewOrientation`.
- `viewOrientation` "may not be consistent between views". Use an explicit eye, target and up vector for comparisons.

```python
def shot(app, path, eye_mm, target_mm=(0,0,0), up=(0,1,0), w=1600, h=1000, ortho=True, fit=True):
    vp = app.activeViewport
    cam = vp.camera
    cam.cameraType = (adsk.core.CameraTypes.OrthographicCameraType if ortho
                      else adsk.core.CameraTypes.PerspectiveCameraType)  # UNVERIFIED enum names
    cam.eye = adsk.core.Point3D.create(*[v/10 for v in eye_mm])
    cam.target = adsk.core.Point3D.create(*[v/10 for v in target_mm])
    cam.upVector = adsk.core.Vector3D.create(*up)
    cam.isSmoothTransition = False
    cam.isFitView = fit
    vp.camera = cam                 # must assign back
    vp.refresh()                    # UNVERIFIED; adsk.doEvents() also lets the redraw happen
    ok = vp.saveAsImageFile(path, w, h)
    print('saved' if ok else 'FAILED', path)

# Z-up: plan view looks straight down -Z with +Y up on screen
shot(app, '/abs/run/plan.png', eye_mm=(0, 0, 2000))
shot(app, '/abs/run/raking_3q.png', eye_mm=(900, -700, 450), up=(0, 0, 1), ortho=False)
```

**Good practice for an agent checking its own work**
- Fixed named camera presets: plan (orthographic, for overlay on the gold Fly photo trace), side elevation (orthographic), a raking three-quarter view (perspective), and a low grazing view for the carve.
- Use the same size every time so images diff cleanly. Save to the run folder with stage names.
- Hide sketches, construction geometry and hardware dummies, or isolate the body, before plan shots.
- Use the MCP screenshot tool's named directions for quick looks [21], and `saveAsImageFile` with explicit cameras for comparisons.
- Pair every picture with the numbers from Q6. A picture alone can hide a 2 mm mistake.
- For surface quality, add a zebra analysis by script (Q6), then shoot the raking view.

---

## Q8. Surface and solid features: entry points and pitfalls

All are on `comp.features`. The general pattern is `xxxFeatures.createInput(...)`, set properties, then `xxxFeatures.add(input)`. `add` returns null or raises on failure; check it.

**Form (T-spline) and conversion to BRep.**
- `formFeatures.add()`, then `tSplineBodies.add...`; the T-spline creation inputs (box, cylinder, sphere, torus, plane, quadball) date from October 2026 [14][15][16].
- The Form's result is an ordinary BRep body, `form.bodies` [14][54]. Later features (Split, Combine, Fillet) take that body directly.
- Using a Form body directly as a Split tool without a GUI Convert step is UNVERIFIED; test it.
- Forum: there is no direct API "convert T-spline to B-spline" call beyond the Form result body [53] (not opened; title only).
- Pitfall (already learned): dense fitted cages copy every flaw of the source. Keep cages sparse and hand-placed.

**Patch** (UNVERIFIED signature): `patchFeatures.createInput(boundaryCurve, operation)` with a closed edge loop or sketch profile. It gives an open surface body. Patch quality depends on boundary continuity settings.

**Loft** [36]:
- `loftFeatures.createInput(operation)`; then `loftSections.add(profileOrPointOrFace)`.
- `centerLineOrRails.addRail(curve)` or `addCenterLine(curve)` (method names UNVERIFIED).
- `isSolid` defaults to **True**; set False for a surface loft.
- Also: `isClosed`, `isTangentEdgesMerged`, `participantBodies` for cut and intersect, `start/endLoftEdgeAlignment`.
- Pitfalls: sections with different vertex counts twist. Rails must touch every section.

**Boundary Fill** [35]:
- `boundaryFillFeatures.createInput(tools, operation)`, where `tools` is an `ObjectCollection` of planes and open or closed bodies.
- Creating the input runs a partial compute and **opens a transaction**. You must `add` or `cancel()`.
- Pick cells with `input.bRepCells` and `cell.isSelected = True` (UNVERIFIED names).

```python
bf_in = feats.boundaryFillFeatures.createInput(tools, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
try:
    for i in range(bf_in.bRepCells.count):          # UNVERIFIED property names
        c = bf_in.bRepCells.item(i)
        c.isSelected = (i == wanted)
    feats.boundaryFillFeatures.add(bf_in)
except Exception:
    bf_in.cancel()
    raise
```

**Split Body** [34]:
- `splitBodyFeatures.createInput(splitBodies, splittingTool, isSplittingToolExtended)`.
- The tool can be a solid or open body, a construction plane, a profile or a face. Extension "if possible" makes the tool fully cross the body.
- Pitfalls: a surface that does not fully cross the body (with extension off) does nothing or errors. After the split, find the halves by geometry (centre-of-mass Z), not by order.

**Sweep cut** (UNVERIFIED signature): `path = comp.features.createPath(curve)`, then `sweepFeatures.createInput(profile, path, CutFeatureOperation)`.

**Extrude cut** [38][39]:
- `extrudeFeatures.createInput(profile, op)`.
- One side: `setOneSideExtent(DistanceExtentDefinition.create(V('cav_depth')), ExtentDirections.PositiveExtentDirection)`.
- Two sides: `setTwoSidesExtent(ext1, ext2)`.
- Up to a surface: `ToEntityExtentDefinition.create(entity, isChained, offset)` (UNVERIFIED signature; the sample edits an existing to-entity extent [38]).
- **Set `participantBodies = [body]`** on every cut, so a cut never hits hardware dummies or reference bodies [39].
- Pitfall: a profile sketched on a plane that later moves keeps its plane, so the cut depth from that plane silently changes. Prefer "to entity" (the back face) or a distance from a named plane parameter.

**Offset faces / surface offset** (UNVERIFIED names): `offsetFacesFeatures` (push or pull solid faces) versus `offsetFeatures.createInput(faces, distance, operation, isChainSelection)` (a new offset surface). Offsetting a sculpted top by more than its smallest concave radius self-intersects and fails.

**Thicken** (UNVERIFIED signature): `thickenFeatures.createInput(faces, thickness, isSymmetric, operation, isChainSelection)`. It has the same radius limit as offset.

**Fillet** [37][40]:
- Use `input = filletFeatures.createInput()`, then `input.edgeSetInputs.addConstantRadiusEdgeSet(edges, V('edge_r'), True)` or the variable-radius equivalent on `edgeSetInputs`.
- `FilletFeatureInput.addConstantRadiusEdgeSet` and the other add methods, `isG2` and `isTangentChain` are **retired**. Continuity is now per edge set (`continuity`). `isRollingBallCorner` stays [37].
- Why fillets fail (practitioner knowledge, not from a source):
  - The radius is larger than the local concave radius of an adjacent face, or larger than the face is wide, so the rolling ball runs off the face.
  - Tiny sliver faces or near-tangent edges, common after T-spline conversion and splits.
  - Corners where three or more filleted edges meet.
  - Filleting across a seam.
- Mitigations: sample the minimum curvature radius along the edge first (Q6), fillet smaller radii first, fillet before the cuts that create small faces, and try `isRollingBallCorner = False` (setback).

**Combine** (UNVERIFIED signature): `combineFeatures.createInput(targetBody, toolBodies_collection)`, with `.operation` = Join/Cut/Intersect and `.isKeepToolBodies`.

**Remove** (UNVERIFIED): `removeFeatures.add(body)`. This is a timeline entry, unlike `body.deleteMe()`; prefer it in parametric designs.

---

## Q9. Export from a script

**STEP**: `em = design.exportManager; opts = em.createSTEPExportOptions(path, geometry)`, then `em.execute(opts)` [42][44]. The geometry defaults to the root component (UNVERIFIED).

**STL** [41][43][44]: `em.createSTLExportOptions(geometry, path)`.
- `meshRefinement` is a preset that resets the four tolerances; the default is medium.
- `surfaceDeviation` and `maximumEdgeLength` are in **cm**; `normalDeviation` is in radians; setting any of them switches the preset to Custom.
- Also: `isBinaryFormat` (default True), `isOneFilePerBody`, and `unitType`, which starts from the design's default units (mm here).
- "Creation … does not perform the export"; call `execute` [43].

```python
em = design.exportManager
stl = em.createSTLExportOptions(body, '/abs/run/body.stl')
stl.surfaceDeviation = mm(0.01)       # 0.01 mm, given in cm
stl.normalDeviation  = math.radians(2)
stl.isBinaryFormat = True
print('stl', em.execute(stl))
```

**DXF from a sketch** [45][46][47]:
- `Sketch.saveAsDXF` is **retired (July 2025)**.
- Use `em.createDXFSketchExportOptions(filename, sketch)` (January 2025, marked preview), then `execute`.
- Options: `isConstructionExported`, `isPointsExported`, `isProjectedGeometryExported` (all default True; **set False** for a clean shop file) and `units` (default is the design units).
- How splines are written (true spline vs polyline) is not documented. Open the DXF in the CAM tool (or with ezdxf outside Fusion) and check entity types before sending it to the shop.

```python
sk = root.sketches.itemByName('outline_cnc')
dx = em.createDXFSketchExportOptions('/abs/run/outline.dxf', sk)
dx.isConstructionExported = False
dx.isPointsExported = False
dx.isProjectedGeometryExported = False
print('dxf', em.execute(dx))
```

**Saving and versions** [48][49]:
- The first save needs `doc.saveAs(name, dataFolder, description, tag)`.
- Afterwards `doc.save(description)` "Saves a version". Each save is a version, which makes a good checkpoint.
- Not allowed inside command events or open transactions, so from MCP use the server's save action, and only when Josh asks [21].
- Find the folder with `app.data.activeProject.rootFolder.dataFolders.itemByName('offset-fly')` (UNVERIFIED path).

---

## Q10. Script robustness

**Skeleton for every writing script:**

```python
import adsk.core, adsk.fusion, traceback, json, math

MM = 0.1
def mm(v): return v * MM

def main(app, design):
    if design is None:
        raise RuntimeError('no active Fusion design')
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType:
        raise RuntimeError('design is not parametric')
    tl = design.timeline
    if tl.markerPosition != tl.count:
        raise RuntimeError(f'timeline rolled back {tl.markerPosition}/{tl.count}')
    root = design.rootComponent
    out = {}
    # ... work, filling out{} ...
    out['health'] = health_report(design)
    print(json.dumps(out))            # one compact machine-readable line at the end

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    try:
        main(app, design)
    except Exception:
        print(traceback.format_exc())
        raise
```

- **No modal UI calls**: no `ui.messageBox`, `ui.inputBox` or `ui.selectEntity`. Only `print()` reaches Claude.
- **`adsk.doEvents()`** "pauses execution… and allows Fusion to process all messages currently in its queue". It is useful before a screenshot, and slows tight loops; an Autodesk sample notes it is not needed for rendering and "actually increases the time" [50].
- **Sketch speed**: set `sketch.isComputeDeferred = True` while adding many curves, then set it back to False. A user saw 25 s become 2 s [50].
  - Gotchas: projections return empty while deferred [50]; also set `sketch.areProfilesShown = False` [50].
  - Splitting thousands of curves across sketches helped in one test (2000 lines took 115 s; 20 × 100 took 13 s) [51].
- **Timeouts**: the MCP server's script timeout is not documented (UNVERIFIED). Keep each script to one stage, print progress lines, and split long builds (fits, dense grids) into several calls.
- **Python version and libraries**: Fusion's bundled Python and whether numpy is available are UNVERIFIED. Write plain-Python maths, or compute outside Fusion and pass numbers in.
- **Sketch space vs model space** (UNVERIFIED common gotcha): sketch coordinates are in the sketch's own frame. On XZ-plane sketches, sketch Y does not map to world +Z. Use `sketch.modelToSketchSpace(p)` / `sketchToModelSpace(p)` rather than guessing.

---

## Gotchas (collected)

1. `createByReal` means cm or radians. `"44"` as a string means the user's display units; `"44 mm"` is the only unambiguous form [1][3].
2. A rolled-back marker makes new features land mid-history [12][13].
3. Health errors don't raise exceptions. A feature can fail on recompute after a parameter change and the script "succeeds". Always run the health report [13].
4. `findEntityByToken` returns a list, possibly several faces or none [8].
5. Boundary Fill: `add` or `cancel`, never neither [35].
6. Fillet input add methods are retired; use `edgeSetInputs` [37].
7. `Sketch.saveAsDXF` is retired; use `createDXFSketchExportOptions` [45][46].
8. `findBRepUsingRay` reports each entity once, at its first hit, and skips hidden bodies by default [25].
9. A Camera is a copy; assign it back [33].
10. `Document.save` fails inside a transaction or command [48][49].
11. Timeline groups can't nest via `timelineGroups.add` [11] (browser groups can, since November 2026 [16]).
12. `updateBRep` is a no-op while the Form is in edit mode; `finishEdit` regenerates [14].
13. Catching exceptions without re-raising probably defeats the server's rollback [21] (UNVERIFIED mechanism).
14. Units of export tolerances are cm or radians even when the design displays mm [41].

---

## Open questions (test with a tiny script in the live session)

1. Is one successful `fusion_mcp_execute` run exactly one undo step? Test: add 2 sketches, undo once, count the timeline.
2. What triggers the rollback: any raised exception, or also a non-empty error print? Does it roll back a Form left in edit mode?
3. Which calls does `readOnly` allow (camera changes, `saveAsImageFile`, `TemporaryBRepManager`, `computeAll`)?
4. What is the script timeout?
5. Does `doc.save()` inside a script fail under this server, as the Command docs predict?
6. Exact enum and property names marked UNVERIFIED above: `FeatureHealthStates.*`, `CalculationAccuracy.*`, `MeasureResults` fields, `BoundaryFillFeatureInput.bRepCells`, `Features.itemByName`, `FormFeatures.itemByName`. Check them all in one read-only `dir()` script.
7. Can a Form body be the Split tool directly, or does it need converting first?
8. How do DXF exports write splines (SPLINE entities or polylines), and does the shop's CAM accept them?
9. What exactly does the November 2026 `TSplineManager` `EditFormInput` offer (soft modification, multi-vertex moves)? It may replace per-vertex `move` loops.

---

## Sources

1. Understanding Units in Fusion (API user manual). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Units_UM.htm
2. FusionUnitsManager Object (API reference). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_FusionUnitsManager.htm
3. UserParameters.add Method (introduced August 2014). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_UserParameters_add.htm
4. Parameter.expression Property. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Parameter_expression.htm
5. Create or edit parameters (Fusion user manual). https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-CHANGE-PARAMETERS.htm
6. ParameterList.itemByName Method (seen via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ParameterList_itemByName.htm
7. Forum: Bug, user parameter name with space char (title only). https://forums.autodesk.com/t5/fusion-support-forum/bug-user-parameter-name-with-space-char/m-p/12014101
8. Design.findEntityByToken Method (introduced September 2020). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_findEntityByToken.htm
9. Feature.entityToken Property (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Feature_entityToken.htm
10. Component.entityToken Property (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Component_entityToken.htm
11. TimelineGroups.add Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_TimelineGroups_add.htm
12. Timeline Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Timeline.htm
13. TimelineObject Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_TimelineObject.htm
14. FormFeature Object (introduced September 2015; updateBRep and tSplineManager listed). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_FormFeature.htm
15. FormFeatures.add Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_FormFeatures_add.htm
16. Fusion API What's New (November 2026 release; October 2026 notes via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/WhatsNew.htm
17. Creating Custom Fusion Commands (API user manual; transactions and undo). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Commands_UM.htm
18. Forum: Feature Request: Undo entire script execution rather than script procedures (via search summary). https://forums.autodesk.com/t5/fusion-360-api-and-scripts/feature-request-undo-entire-script-execution-rather-than-script/td-p/6521645
19. Forum: Transactions like in Revit (Solved; via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/transactions-like-in-revit/td-p/5801912
20. Forum: How do I "Undo" or delete a failed API operation? (via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts/how-do-i-quot-undo-quot-or-delete-a-failed-api-operation-aka-can/td-p/10052672
21. Fusion bridge: Fusion MCP server notes (third-party wiki on the official server's tools; not Autodesk). https://wiki.adom.inc/adom/fusion-bridge/files/fusion-mcp-server.md
22. Autodesk Fusion MCPs Overview. https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm
23. Autodesk Fusion MCP Server (help). https://help.autodesk.com/view/fusion360/ENU/?guid=ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html
24. BRepBody.getPhysicalProperties Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_BRepBody_getPhysicalProperties.htm
25. Component.findBRepUsingRay Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Component_findBRepUsingRay.htm
26. MeasureManager Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_MeasureManager.htm
27. MeasureManager.measureMinimumDistance Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_MeasureManager_measureMinimumDistance.htm
28. SectionAnalyses.add Method (introduced April 2023; via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_SectionAnalyses_add.htm
29. ZebraAnalyses.createInput Method (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ZebraAnalyses_createInput.htm
30. CurvatureMapAnalyses Object (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/CurvatureMapAnalyses.htm
31. Analysis Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Analysis.htm
32. Viewport.saveAsImageFile Method (introduced August 2014; Create Animation sample). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Viewport_saveAsImageFile.htm
33. Camera Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Camera.htm
34. SplitBodyFeatures.createInput Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_SplitBodyFeatures_createInput.htm
35. BoundaryFillFeatures.createInput Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_BoundaryFillFeatures_createInput.htm
36. LoftFeatureInput Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_LoftFeatureInput.htm
37. FilletFeatureInput Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_FilletFeatureInput.htm
38. Extrude Feature API Sample (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ExtrudeFeatureSample_Sample.htm
39. Manage Participant Bodies API Sample (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ParticipantBodiesSample_Sample.htm
40. Constant Radius Fillet API Sample (title only). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ConstantRadiusFillet_Sample.htm
41. STLExportOptions Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_STLExportOptions.htm
42. ExportManager.createSTEPExportOptions Method (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ExportManager_createSTEPExportOptions.htm
43. STL Export API Sample (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/STLExport_Sample.htm
44. Export to Other Formats API Sample (via search summary). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ExportToOtherFormats_Sample.htm
45. Sketch.saveAsDXF Method (retired July 2025). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Sketch_saveAsDXF.htm
46. ExportManager.createDXFSketchExportOptions Method (introduced January 2025, preview). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ExportManager_createDXFSketchExportOptions.htm
47. DXFSketchExportOptions Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_DXFSketchExportOptions.htm
48. Document.saveAs Method (introduced March 2015). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Document_saveAs.htm
49. Document.save Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Document_save.htm
50. Forum: Script to import thousands of lines is very slow (Solved; isComputeDeferred, doEvents; via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/script-to-import-thousands-of-lines-is-very-slow/td-p/9717134
51. Forum: Time taken for loops with N x 72 operations (Solved; via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/time-taken-for-do-loops-with-n-x-72-operations-computing-time/td-p/10096502
52. Forum: Improving C++ add-in performance (Solved; via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/improving-c-add-in-performance-creation-of-bodies-sketches-etc/td-p/6289768
53. Forum: Convert T-Spline to B-Spline? (title only). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/convert-t-spline-to-b-spline/td-p/13069499
54. Autodesk University handout: Customizing Fusion 360 Using its Programming Interface (older; via search summary). https://static.au-uw2-prd.autodesk.com/handout_5529_CD5529-CustomizingFusion.pdf
55. Forum: How to make points in inches instead of cm (via search summary). https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/how-to-make-points-in-inches-instead-of-cm/m-p/10945061

Budget note: about 45 searches and fetches were used, over the 30 asked for. The Autodesk reference had moved some pages (the old `ValueInput_createByString.htm` and `WhatsNew_UM.htm` URLs returned 404).
