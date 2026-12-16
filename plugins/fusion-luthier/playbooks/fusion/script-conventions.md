# Script conventions

How Claude writes Fusion API (application programming interface) scripts for this repository: the template, units, parameters, naming, references, editing what's there, and the traps. Every writing script runs inside the working loop (P3, `working-loop.md`). What lives where in `fusion/` is in `fusion/README.md`.

## The script tool's rules

From the server's own description of `fusion_mcp_execute` `script` [A0], plus what we've seen:

- **Entry point:** a top-level `def run(_context: str):`. Output comes back only through `print()`. One tester saw a payload without a top-level `run` re-run the previous script [A1·16].
- **Output cap:** printed output is capped at 1 MiB per script [A0]. One user saw the cap act as cumulative for the Fusion session, after which scripts ran but returned nothing [A1·17] (test T7). Print one compact JSON (JavaScript Object Notation) line, and write the same report to a file in `<project>/fusion/state/` so it can be read back [A1·17] [A1-D9].
- **`readOnly: true`** is for scripts that only read. They may run while Josh has a dialog open; a normal script is refused then. It is enforced: a write raises "Cannot modify the design from a read-only context". `executeTextCommand` is outside the enforcement, so a read-only script never calls it [A0].
- **Don't catch exceptions inside `run`.** The exception is how the tool reports the failure and where it happened [A0]. Printing a traceback and re-raising is fine; swallowing it is not, and probably defeats the rollback [A2·21]. `try`/`finally` with no `except` is fine, since the exception still escapes [judgement].
- **Rollback:** a script that raises rolls back everything it did, a Form it left in edit mode included, and parameter values exactly [tested 2026-12-13, T2 and T9]. While a Form is in edit mode inside a script, `design.timeline` raises "this is not a parametric design": read the timeline before `startEdit()` or after `finishEdit()`.
- **Python only,** and don't switch to TypeScript to dodge an error [A0].
- **No dialogs:** no `ui.messageBox`, `inputBox` or `selectEntity`, and never open or end commands from a script. Nobody is there to click, and one user's Fusion exited after a script opened and then ended an Extrude dialog [A1·17] [A2-N2]. The one exception: when Josh needs the Scripts and Add-Ins dialog, a script may open it for him (`ui.commandDefinitions.itemById("ScriptsManagerCommand").execute()`), and never closes it [tested 2026-12-13].
- **Standalone:** each script runs both through the server and from Fusion's Scripts and Add-ins dialog, so it imports only `adsk`, the standard library and nothing from this repository. Shared helpers live in `fusion/lib/common.py` and are pasted into each script between `# --- common.py ---` marker lines, after one tester's "prepend a helper library" pattern [A1·17] [judgement]. Fusion's Python has no numpy: do heavy maths outside Fusion and pass numbers in [A3].

## Template for a writing script

MCP is the Model Context Protocol server; the template works the same when Josh runs it from the dialog.

```python
"""sNN_<stage>.py: <one line>. Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/sNN.json"""
import adsk.core, adsk.fusion, json, os

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/<name>")  # Fusion's Python doesn't know the repo; P1 sets <name>
DOC_NAME = "<fusion_doc>"                       # from design/parameters.md; never "Untitled"
STAGE, COMP = "sNN <stage>", "Body"             # COMP = None for root stages (parameters, datums, layout)
MM = 0.1                                        # API lengths are cm: 1 mm = 0.1 cm
def mm(v): return v * MM
def V(expr): return adsk.core.ValueInput.createByString(expr)  # "44 mm", "t_blank - pocket_d"
H = adsk.fusion.FeatureHealthStates

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:  # groups can't nest, so one level is enough
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5), so test its features
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument                    # the document guard: saved, and named fusion_doc
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    comp = design.rootComponent if COMP is None else next(
        (c for c in design.allComponents if c.name == COMP), None)
    if comp is None: raise RuntimeError(f"component {COMP!r} missing: run the structure stage first")
    start, out = tl.count, {"stage": STAGE}

    # ... build this stage in comp: inputs from parameters, every item named ...

    end = tl.count - 1                          # before grouping: a collapsed group counts as one item [A3]
    if end >= start:
        g = tl.timelineGroups.add(start, end); g.name = STAGE
    out.update(features=end - start + 1, group_index=start, unhealthy=unhealthy(tl))   # add the stage's own numbers
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
```

- The guards come from [A2·12][A2·13] and the testers' document guard [A1·17][A1·18]. Warnings fail the check because a warning is a lost reference [E3·3 pp. 22–23]. The health enum names are confirmed [A3].
- **Never run a writing script in an unsaved design.** `DOC_NAME` is always `fusion_doc`, never "Untitled": the old reference design was "Untitled" too. Until `fusion_doc` is set and saved (P34 step 0), no stage script runs. `isSaved` is read by `state_report.py` [A3].
- `doc.name` carries a version suffix: "offset-fly v0" just after the first save, "offset-fly v1" once it uploads. `doc.dataFile.name` is plain "offset-fly", so the guard compares that [tested 2026-12-13, A3].
- **First-session test scripts** (`recovery.md`) are the one exception, and they use the opposite guard: `if app.activeDocument.isSaved: raise RuntimeError("tests run only in an unsaved scratch design")`. So a test can never write into the reference or `fusion_doc`.
- A timeline group can't contain another group [A2·11]. Name each group for its stage, one component's features together [E3·3 p. 6]. A group needs at least two features; a one-feature stage carries the stage's name on the feature instead [tested 2026-12-13, A3].
- `rollTo` on a feature inside a collapsed group fails ("Associated feature is invalid"); roll to the group [tested 2026-12-13, A3].
- A feature inside a collapsed group raises on `.index`; read its group's children instead. `TimelineGroup.deleteMe(True)` deletes a group with everything in it (`reset_from.py`) [tested 2026-12-13 and 14, A3].
- **Analyses by script:** `design.analyses` offers Zebra, Curvature Comb, Curvature Map, Draft, Minimum Radius, Section, Accessibility and Isocurve, each through `createInput` and `add`. `createInput` takes a Python list, not an `ObjectCollection`, of root-context entities: a body or edge inside a component goes in as its proxy (`createForAssemblyContext(occurrence)`), or `add` fails with "object is not in the assembly context of this component". Comb `density` is 2–100. For Zebra set `isHighQuality = True` (the fast display steps the stripes, which reads as a flaw that isn't there); `isVertical` turns the stripes 90°. Frame the camera on the body before adding a comb, or the fit takes in the comb's teeth. Add the analysis, take the picture, then raise, so the model keeps nothing (`fusion/checks/comb_shot.py`, `shots.py`). Only combs and Zebra have been tried; the others may retire some "GUI-only" checks once tested [tested 2026-12-13 and 14, A3].
- **An exact curve:** `sketchFixedSplines.addByNurbsCurve(NurbsCurve3D.createNonRational(points, degree, knots, False))` holds a drawn curve exactly (a closed cubic with tripled knots makes one profile), and `SketchFixedSpline.replaceGeometry(curve)` swaps it in place, keeping the extrude and a round-over on its edge healthy [tested 2026-12-14, T16].
- **Areas and volumes for comparisons:** pass `CalculationAccuracy.VeryHighCalculationAccuracy` to `areaProperties` / `getPhysicalProperties`. The default read the exact outline's area 0.8 cm² low (876.29 against 877.09) [tested 2026-12-14].
- **A rolled-back script still sets `isModified`.** To show the model equals the last version, compare a state report with that version's snapshot (they differed only in `modified` on 14 Dec).
- **Splines:** read curvature from the curve's evaluator (`getCurvatures`, `getFirstDerivatives`/`getSecondDerivatives`), never from close samples. `activateTangentHandle` costs about 0.8 s a point, so tune an existing spline in place with `getTangentHandle` rather than rebuilding it. `addFitPoint(parameter)` and `activateCurvatureHandle` exist [tested 2026-12-13, A3].
- Report the numbers the stage was meant to produce, in mm, in `out`.

**Insert variant** (a feature that belongs mid-timeline, such as a belly cut): name the group to insert after, call its `timelineObject.rollTo(False)` with the group collapsed (`rollTo` fails on an expanded group), build, group the new items, then `timeline.moveToEnd()`. Drop the "rolled back" guard only in this variant [A2·12][A2·13] [judgement, from E3]. The marker lands just after the group, and new features go there [tested 2026-12-13, T10]. Find a group by iterating `timeline.timelineGroups` and matching its name.

## Model structure

Build top-down, from one skeleton [E3·1][E3·4][E3·18]:
- **One Hybrid design** holds the guitar: Body, Cover, Neck and the hardware dummies as components, sharing one parameter table. It keeps us inside Personal's 10 editable documents and away from cross-document parameters [E3·9][E3·13][B3·5].
- **The root component holds only** user parameters, datum planes and axes built from origin geometry, and small single-purpose layout sketches (`LAYOUT_outline`, `LAYOUT_neck_joint`, …) [E3·1][E3·4]. Bodies live in components.
- **Create the components first,** before any geometry. Restructuring later is itself a timeline feature, and it is blocked while the timeline is rolled back [E3·3 pp. 7–10][E3·21].
- **Components reference the root layout, never each other.** A chain of references is "a house of cards" [E3·4].
- **Hardware dummies are built in place by script** from layout points. Never drag a component: each drag leaves a Capture Position in the timeline [E3·3 pp. 45–46]. If Josh places a part by hand, tie it with a rigid joint to a layout sketch point [judgement, from E3·3 p. 20].
- Keep the design parametric. Never switch to direct modelling: it throws the timeline away [A2-N5][E3·14].
- Fusion has no design-template command. The template for a new guitar is these scripts plus the parameter file (P1, `playbooks/new-project.md`) [E3·22].

The build order of the stages is in the body and neck playbooks.

## References: use the most stable one

When a sketch or feature needs a reference, take the first that will do [E3·3 p. 20][E3·4]:
1. origin planes and axes;
2. construction planes, axes and points built only from origin geometry and parameters (`Top of blank` is the XY plane offset by `t_blank`, never the blank's top face);
3. layout sketch curves and points;
4. a whole body;
5. a face;
6. an edge (two face references, so about twice as fragile);
7. a vertex (avoid).

Never reference fillet or chamfer edges or faces, faces or edges of the carved top, or faces made later in the timeline [E3·1][B1·7]. Never sketch directly on a face: it projects that face's edges automatically. Sketch on a datum plane [E3·28][B2·12].

## Sketches

- **Fully constrain** before making features: horizontal and vertical first, then dimensions tied to parameters [E3·1] [B2-D4b]. Rectangles and lines added by the API come with no constraints [A1·17][A1·18] [A1-E4].
- **Fix a scripted spline's points** once placed, or it isn't fully constrained [B2-D4b][E3·3 p. 63].
- **Prefer equal dimensions to many Equal, Symmetry or Tangent constraints;** those slow a sketch badly [E3·3 pp. 64–66]. Split one big sketch into purpose-made ones [E3·1].
- **Big sketches:** set `sketch.isComputeDeferred = True` while adding many curves, then back to `False` (one test: 25 s down to 2 s). Projections come back empty while deferred [A2·50].
- **Projecting:** `Sketch.project` is retired; use `sketch.project2([entities], isLinked=True)`, which returns a list. Projecting a fit point gives a linked reference point [tested 2026-12-13, A3].
- **Angle dimensions can settle on the mirror-image solution,** even from the right starting geometry: read back each line's direction after solving, and tie one line to another by their corner angle where you can [tested 2026-12-13, A3].
- **Don't put a radial dimension's label at the arc's centre:** it raises "Some input argument is invalid" [tested 2026-12-13, A3].

## Units

- Raw numbers given to geometry (`Point3D`, sketch points, ray origins, `createByReal`) are **cm**; angles are **radians** [A2·1][A2·3]. `createByReal(44)` means 44 cm.
- Feature and parameter inputs use `ValueInput.createByString("44 mm")` or a parameter name, so the units are explicit and the timeline stays editable [A2·1].
- `design.unitsManager.evaluateExpression(expr, "mm")` returns cm; `isValidExpression(expr, units)` checks an expression first [A2·1][A2·2] [A2-Q1].
- Print every number back in mm. Export tolerances are in cm and radians even though Josh's display is mm [A2·41].
- In parameter expressions `pi` silently evaluates to 0. Use a number, or `PI` after checking it evaluates [A1·17].
- A symmetric extrude's distance is half the total [A1·17][A1·18] [A1-T5].
- Josh's Fusion is Z-up with mm display [A3]; the back is Z = 0 and the neck points to +Y, so Fusion y = −design y [E1-M1]. On a sketch on the XZ plane, sketch +Y is world −Z; use `sketch.modelToSketchSpace` rather than guessing [A1·17][A1·18].

## Parameters

- **Upsert by name:** create it if missing, otherwise set `.expression`. Setting it recomputes the design, so run the health check after [A2·3][A2·4].
- **Names:** lowercase letters, digits and underscores, starting with a letter (`t_blank`, `pocket_d`). Avoid unit names such as `mm` or `in` [A2·5][A2·7]. Use the names in `<project>/design/parameters.md` exactly.
- **Comment** each with its source and status, for example `src: Gotoh FE1 drawing; status: drawing` (`UserParameters.add` takes a comment) [A2·3] [judgement, from E3·1].
- **Derive secondaries from primaries** by expression. No literals in a feature with design meaning, no mixed literals and parameters, no circular references [E3·1]. Function arguments are separated by `;` [B3·11].
- **Fusion re-spaces expressions** (`2 ^ (1 / 12)` is stored as `2 ^ ( 1 / 12 )`): compare expressions with the whitespace removed. `^` works for powers [tested 2026-12-13, A3].
- **After a batch of edits,** run `design.computeAll()` before measuring [A2-Q4b][A3].
- **To undo a change,** undo. Typing the old value back may not restore the same model [E3·4].
- Fusion can't flag unused parameters [E3·4]. Configurations can't be authored on Personal, so variants are parameter sets kept as files [E3·5].

## Naming and finding

- Name every body, sketch, plane, feature and group. Fusion has no feature comments, so the name is the comment [E3·2][E3·4]. Find them next time with `itemByName` on `bRepBodies`, `sketches`, `constructionPlanes`, `features` and the feature collections [A3]. Edit by name, never by timeline index [A1·17].
- After an undo or a deleted Split, the original solid comes back as a different object. Re-find it by type and size, not by name [tested 2026-12-12].
- For stable references across scripts, store `entityToken` and resolve it with `design.findEntityByToken`. It returns a list (a split face comes back in pieces). Compare entities, never token strings [A2·8][A2·9].

## Editing what's already there

| Situation | Do |
|---|---|
| Parameters | Upsert. Always safe [A2·3] |
| A stage Claude owns, with nothing after it | Delete the stage's items and rebuild it from its script [A2-Q3c] |
| A stage with features after it | Edit in place: parameter expressions, sketch geometry, extents [A2-Q3c] |
| Anything Josh made in the GUI (graphical user interface) | Never delete. Ask, or change it through parameters [A1·17] |

- **Edit sketch geometry in place.** Fusion tags each side face with the ID of the sketch curve that made it. Delete a curve and draw a new one, and every downstream reference to that face is lost, even if it looks identical. Move or re-dimension the existing curve [E3·3 pp. 15–19].
- **Never run a create script twice** on a design that already has its stage (`fusion/README.md` explains `s01_outline.py`) [E3·3 pp. 17–19] [A2-Q3c].
- **Moving a fitted spline's points by script:** `spline.fitPoints.item(i).move(adsk.core.Vector3D.create(dx, dy, 0))` (cm) moves the point in place; the extrude and the fillets on it stay healthy [tested 2026-12-13, T8].
- **Take features out with Remove or suppression,** not `deleteMe()`. Remove is a timeline entry; deleting caused timeline errors in one forum case [E3·28] [A2-Q8h]. The one exception is rebuilding whole script-built stages from the end of the timeline, with Josh's OK and a proof that nothing unsaved is lost (`playbooks/body/method-timeline.md`, "Re-running stages after a method change"; `reset_from.py`).

## Form (T-spline) scripts

- Make a plane with `TSplineBodies.createPlaneInput(origin, xDir, yDir, xSize, ySize)` plus `addByShapeInput`. Never hand-write TSM (T-spline mesh) text: it is a half-edge format [tested 2026-12-12]. The origin is the plane's corner (lowest X and Y), not its centre; set `xFaceCount` and `yFaceCount` (they start at 2); the symmetry flags start off [tested 2026-12-14].
- `TSplineVertex.move(vector)` moves a point by the vector, not to it. Vertices come in no particular order: find each by its position [tested 2026-12-14].
- `TSplineVertex.move` rejects zero-length vectors; `vertex.edges` is a plain list; `TSplineEdge.isCreased` is settable; `vertex.smoothGeometry` gives the point on the smooth surface [tested 2026-12-12].
- Pair `startEdit()` with `finishEdit()` in `try`/`finally`. After API edits outside edit mode, call `updateBRep()`; it does nothing while in edit mode [A2·14].
- The November 2026 editing tools (insert point or edge, subdivide, edit form) are on `formFeature.tSplineManager` [A3]. Read `EditFormInput` before writing per-vertex `move` loops: it may move many vertices in one call [A2·16] [A2-O9].
- The Form body works directly as a Split tool; no Convert step [tested 2026-12-12][E3·24]. Never Convert the Form to a base feature: it freezes the dome [judgement, from E3·24].
- Dense cages fitted to data copy every flaw, and inverse-smoothing a cage from target heights rippled along the waist [E1-T38]. Keep cages coarse. What worked (14 Dec): a coarse cage (10 × 9 faces) fitted to a smooth target by bounded least squares with a smoothness term and no handle above the top (`tools/dome/propose.py`): within 0.2 mm of the target, no ripple [tested 2026-12-14].
- **Loops where you want them:** build the plane with the extra faces, then move every handle in X and Y as well as Z, to its column and row. With every knot interval 1, that surface is the cubic B-spline over the handles in uniform parameter, end handles interpolated, that `propose.py` previews: measured within 0.004 mm at 3,505 points [tested 2026-12-14, `s06b_rough_in.py`].
- **Replacing a Form nobody has shaped:** check its handle heights against the set-up's (`fusion/state/s06.json`), then `deleteMe()` the FormFeature and build a new one with the same name; the timeline keeps its count. Never over Josh's shaping [tested 2026-12-14].
- **A Form open in Edit Form:** read it through `design.activeEditObject` (a FormFeature); the component's `formFeatures` reads 0 and the timeline raises meanwhile. `FormFeature.finishEdit()` from a script closes it, and marks the document modified [tested 2026-12-14]. Edit Form can lose faces by accident (62 of 64 after Josh only looked around; no handle moved): read the face count too before trusting a Form [tested 2026-12-14].
- Once the round-over exists, inserting edges or creases into the Form can rename the top's edges and break the fillet. Warn Josh before any insert, and expect P29 on the round-over [judgement, from E3·3].

- **Rays:** `findBRepUsingRay(origin, direction, BRepFaceEntityType, -1.0, False, hitPoints)` fills `hitPoints` (an `ObjectCollection`) in the same order as the faces it returns; filter on `face.body.name`. About 230 rays a second [tested 2026-12-14].

## Things that bite

Acronyms here: STEP (Standard for the Exchange of Product model data), JSON (JavaScript Object Notation).

- **Cuts:** set `participantBodies` on every extrude, sweep or loft cut, so a cut never hits a hardware dummy [A2·39].
- **Boundary Fill:** creating its input opens a transaction. Call `add` or `cancel()`; leaving it open can crash Fusion [A2·35].
- **Loft:** `isSolid` defaults to True; set False for a surface. Sections with different vertex counts twist [A2·36] [A2-Q8b].
- **Offset and thicken:** past the smallest concave radius the result self-intersects and fails [A2-Q8e].
- **Fillets:** to change a built fillet's radius, `ConstantRadiusFilletEdgeSet.cast(fillet.edgeSets.item(0)).radius.expression` [tested 2026-12-13, A3]. To make one, use `edgeSetInputs`. The old add methods are retired; they still work on Fusion 2707, but retired calls can vanish in any release [A2·37][A3]. Fillets go late, one per radius [B1·7]. If corners fail, try `isRollingBallCorner = False` (setback) [A2·37] [A2-Q8g].
- **Long jobs:** the MCP call gives up at about 60 s, while Fusion runs the script to the end; a 45 s script returns normally [tested 2026-12-13, T4]. If Fusion stops answering in the middle of a script, look for a macOS pop-up before anything else: one held S1 for 21½ minutes, and the script finished once Josh answered it [tested 2026-12-13, A3]. Keep each call under about 45 s and split longer work (STEP export, interference checks, big builds) into stages. After a timeout, don't rerun; check with a read-only script [A1·17][A1·18].
- **Ray grids on a carved body are slow, and Fusion answers nothing until they finish:** an 8,165-ray probe with a curvature reading at each point left Fusion busy (about 80% CPU) for 20+ minutes on offset-fly's M07 body, and every later call, read-only included, queued behind it. Sample a face with its evaluator in one batch instead (a few hundred by a few hundred points), keep each call well under the client's 600 s limit, and never send a second call while one is still running [tested 2026-12-15].
- **Rail-guided lofts ripple between sections:** a loft held to a rail along the crease passed exactly through each section and swung S-shaped between them (±0.03 mm, 3–4° of tilt at 5 mm spacing), enough to make a later fillet along that face swell and pinch. Without the rail, 48 sections kept the crease line within 0.05 mm and the face within 0.007 mm of the design [tested 2026-12-15, F9].
- **"Success" with a failure inside:** read the inner JSON, not just the transport status [A1·16].
