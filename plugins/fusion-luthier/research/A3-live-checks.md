# A3: live checks on Josh's Fusion (read-only), 12 Dec 2026

Run by the playbook session through `runs/2026-10-25-offset-fly/drawings/fusion/fusion_mcp.py`, against Josh's open (unsaved) design. Every call was read-only: the `tools/list` protocol call, two `apiDocumentation` reads, and `readOnly: true` scripts that only read the timeline or introspect classes. Nothing in the design changed.

## Environment

- Fusion 2707.1.23, macOS, Personal licence (Z-up, mm display).
- Scripts run on Python 3.14.7. **numpy is not available**: write plain-Python maths, or compute outside Fusion and pass numbers in.

## The API documentation read works

`{"queryType": "apiDocumentation", "searchPattern": "^SplitBodyFeatures$", "apiCategory": "class"}` returned the class with its members. A member query with a class filter returned the full signature and description:
`{"queryType": "apiDocumentation", "searchPattern": "createInput", "apiCategory": "member", "filter": "adsk.fusion.SplitBodyFeatures"}`.
Our earlier empty result came from calling it without `searchPattern`/`apiCategory`. (A Mac user in the A1 sources reported empty results; on this build it works.)

## Names confirmed (they were UNVERIFIED in A2)

- `adsk.fusion.FeatureHealthStates`: `HealthyFeatureHealthState`, `WarningFeatureHealthState`, `ErrorFeatureHealthState`, `SuppressedFeatureHealthState`, `RolledBackFeatureHealthState`, `UnknownFeatureHealthState`.
- `adsk.fusion.CalculationAccuracy`: `Low`, `Medium`, `High`, `VeryHigh` + `CalculationAccuracy`.
- `adsk.core.CameraTypes`: `OrthographicCameraType`, `PerspectiveCameraType`, `PerspectiveWithOrthoFacesCameraType`.
- `adsk.core.MeasureResults`: `value`, `positionOne`, `positionTwo`, `positionThree`.
- `PhysicalProperties`: `area`, `volume`, `mass`, `density`, `centerOfMass`, `accuracy`, moments and principal axes.
- `Features.itemByName`, `FormFeatures.itemByName`, `RemoveFeatures.itemByName`, `PatchFeatures.createInput/add/itemByName`: all exist.
- `Features` also has `boundaryFillFeatures`, `thickenFeatures`, `offsetFeatures`, `offsetFacesFeatures`, `createPath`, `sweepFeatures`, `combineFeatures`, `splitFaceFeatures`, `ruledSurfaceFeatures`, `extendFeatures`, `trimFeatures`, `stitchFeatures`. (No separate `variableRadiusFilletFeatures`: variable radius is an edge set on the fillet input.)
- `BoundaryFillFeatureInput`: `bRepCells`, `cancel`, `tools`, `operation`, `isRemoveTools`.
- `LoftFeatureInput`: `loftSections`, `centerLineOrRails`, `isSolid`, `isClosed`, `isTangentEdgesMerged`, `participantBodies`, `start/endLoftEdgeAlignment`.
- `FormFeature`: `startEdit`, `finishEdit`, `updateBRep`, `tSplineBodies`, **`tSplineManager`** (the November 2026 manager lives on the Form feature, not on `Design`), `bodies`, `healthState`, `errorOrWarningMessage`.
- `Component`: `findBRepUsingRay`, `getPhysicalProperties`, `bodyGroups`, `sketchGroups`.
- `Design`: `computeAll`, `findEntityByToken`, `findAttributes`, `analyses` (the analysis collections hang off `design.analyses`).
- `ExportManager.create…`: STEP, STL, IGES, SAT, SMT, OBJ, 3MF, USD, Fusion archive, and `createDXFSketchExportOptions`.
- Retired but still callable on this build: `Sketch.saveAsDXF`, and `FilletFeatureInput.addConstantRadiusEdgeSet` / `addVariableRadiusEdgeSet` / `isG2` / `isTangentChain`. Use the replacements anyway (`createDXFSketchExportOptions`; `edgeSetInputs`), since retired calls can vanish in any release.

## The open design (timeline read, 12 Dec, ~10:45 PM)

Document "Untitled", never saved, modified. Parametric. 10 timeline items, marker at the end, all healthy:
0 "Body outline (horn C)" sketch; 1 "Extrude1" (the 44 mm blank, unnamed); 2 "Top of blank (44 mm)" plane; 3–6 the hidden layout sketches (top routes; rear cavities; controls with side jack; crease line); 7 "Carve (Form) - edit this to shape the top"; 8 "Split blank by carve"; 9 "Remove offcut".
Bodies: "Carved body" (solid) and "Carve surface (Form)" (hidden surface). No user parameters, no components, no timeline groups.

## Still untested (needs a writing script, so it waits for Josh's go-ahead)

*Answered 13 Dec by the first-session tests below: 1 by T1, 2 by T2, 3 by T3, 4 by T4, 5 by T6.*

1. Is one `fusion_mcp_execute` run exactly one undo step? (Add two sketches, undo once, count.)
2. Does a script that raises roll back everything it did, including a Form left in edit mode?
3. Which calls does `readOnly` allow (camera changes, `saveAsImageFile`, `TemporaryBRepManager`, `computeAll`)?
4. The script timeout.
5. How `createDXFSketchExportOptions` writes splines (SPLINE entities or polylines).

## 13 Dec 2026: P34 step 0, the first save and test T5

Run through the Fusion MCP with Josh's go-ahead ("use MCP where you can").
- **Offline mode.** Fusion had switched itself offline at 10:02 after a short internet drop ("Autosave is temporarily disabled for all documents"), and refused to go back online: "onlineSwitchFailed: High error rate for client calls" (app log). Setting `app.isOffLine = False` from a script triggered the same refusal. `DataProjects.add` raised "System in offline state". A Fusion restart cleared it. Check `app.isOffLine` before any data operation.
- **Project.** `hub.dataProjects.add("fusion-luthier", ...)` created the project once online.
- **New design.** `app.documents.add(FusionDesignDocumentType)` from an MCP script: parametric, `designIntent` 2 (Hybrid), length units mm, empty timeline.
- **First save by script.** `doc.saveAs("offset-fly", project.rootFolder, description, "")` returned True from an MCP script. `doc.name` read "offset-fly v0" at once and "offset-fly v1" after upload; `doc.dataFile.name` is "offset-fly"; `versionNumber` 1, its description the one passed to `saveAs`.
- **T5, Create version.** `CreateVersionCommand` exists but is disabled and hidden. `dataFile.createDataVersion("M00 Empty design: saved")` raised "Create version is not applicable for this file"; `createMilestone` raised "failed to create milestone". Caveat: the design had no change since version 1; retry `createDataVersion` once at the first save after S1, and note whether that save makes version 2.
- **Restore.** `DataFile.promote()` exists; untested (needs two versions).
- **The reference.** Josh saved the 12 Dec model himself, read-only, as "ref - prev project import - read-only" in Admin Project.

## 13 Dec 2026: first-session tests (P34 step 0.4)

In an unsaved scratch design created by script (`app.documents.add`), each script carrying the scratch guard. Fusion 2707.1.23, Personal, through the Fusion MCP.

- **T1 Undo count: one successful script is one undo step.** A script added two sketches (timeline 0 → 2); one MCP `undo` removed both (timeline 0, `canUndo` false). [tested 2026-12-13]
- **T2 Rollback: a failing script rolls back everything, a Form in edit mode included.** A script added a sketch and an empty Form (`formFeatures.add()`), called `startEdit()`, then failed. Afterwards: timeline 0, no sketch, no Form, and `activeEditObject` was the root component, so nothing was left in edit mode. Also learned: while a Form is in edit mode inside a script, `design.timeline` raises "this is not a parametric design"; read the timeline before `startEdit()` or after `finishEdit()`. [tested 2026-12-13]
- **T9 Rollback as a flex tool: exact.** With `t9_w` = 10 mm driving an extrude (15.0 cm³), a script set it to 20 mm, ran `computeAll()` (30.0 cm³, healthy), then raised. Read back: `t9_w` 10 mm, 15.0 cm³, healthy. So a flex test can set, compute, measure and raise, and the model comes back unchanged. [tested 2026-12-13]
- **T3 Read-only limits** (one `readOnly: true` call each):
  - camera change (`viewport.camera = cam`): allowed;
  - `viewport.saveAsImageFile(path, 800, 600)`: allowed, wrote the PNG;
  - `TemporaryBRepManager.get().createBox(...)`: allowed (note: it's in `adsk.fusion`, not `adsk.core`);
  - `design.computeAll()`: **refused**, "Cannot modify the design from a read-only context";
  - writing a file with Python's `open()` into `<project>/fusion/state/`: allowed (probe removed).
  [tested 2026-12-13]
- **T4 Script timeout: the MCP call gives up at about 60 s, but Fusion finishes the script.** A read-only script sleeping 60 s returned "The operation timed out" to Claude, while Fusion's log shows the script completed (success, 60 001 ms). A 45 s sleep returned normally. So keep every call under about 45 s and split longer jobs; after a timeout, don't rerun: check the state, because the script may still be running or have finished. (Not the 5 minutes A1·10 expected. Whether the 60 s limit is Claude Code's or the server's is unknown.) The 240 s run was skipped: it could only time out the same way. [tested 2026-12-13]
- **T6 DXF splines: a true SPLINE, degree 5, 2D.** `exportManager.createDXFSketchExportOptions(path, sketch)` + `execute` wrote AutoCAD R14 (AC1014), `$INSUNITS` 4 (mm), coordinates in mm. A 5-point fitted spline came out as one SPLINE entity: degree 5, 25 control points, 31 knots, no fit points, flag 70 = 4. Lines stayed LINE. Every Z was 0. Ask the shop (P19/P20) whether its CAM reads degree-5 splines; if not, convert to degree 3 or arcs before sending. [tested 2026-12-13]
- **T8 Moving fit points: `SketchPoint.move(vector)` on `spline.fitPoints.item(i)` moves it in place.** A fitted spline closed by three lines, extruded 10 mm, with a 2 mm fillet on all four top edges (`filletInput.edgeSetInputs.addConstantRadiusEdgeSet(edges, value, True)`). Moving the middle fit point 5 mm: extrude and fillet stayed healthy, still 4 fillet faces, volume 70.42 → 71.59 cm³. [tested 2026-12-13]
- **T10 Insert variant: works as written.** With two collapsed groups (A, then B), `groupA.rollTo(False)` returned True and put the marker just after A (marker 1 of 2); a new sketch landed at index 1, between A and B; `timeline.moveToEnd()` put the marker back at the end. [tested 2026-12-13]
- **Groups and health (found during T10): a health check must look inside groups.**
  - A timeline group's own `healthState` is always 5, `UnknownFeatureHealthState`, even when every feature in it is healthy.
  - A collapsed group counts as one item: `timeline.count` and `timeline.item(i)` don't list its features. Read them through `adsk.fusion.TimelineGroup.cast(item)`, then `group.count` and `group.item(j)`.
  - A feature inside a collapsed group raises "InternalValidationError" on `.index`.
  - So a check that reads only the top level flags every group as unhealthy and misses errors inside groups. Skip the group's own state and test its children. (`state_report.py` and the template's `unhealthy()` fixed the same day.)
  - Enum values: Healthy 0, Warning 1, Error 2, Suppressed 3, RolledBack 4, Unknown 5.
- **`TimelineGroups` lookup:** iterate it (`next(g for g in tl.timelineGroups if g.name == ...)`); a collapsed group's `isCollapsed` can be set before `rollTo`.
- **Negative test of the group-aware health check:** a script set the 2 mm fillet inside collapsed group B to 60 mm and ran `computeAll()`. The top-level list showed only `[T10_A 5, T10_insert 0, T10_B 5]`, so it would have missed the failure; the group-aware `unhealthy()` returned `T8_fillet`, health 2, "could not be created at the requested size". The script then raised and rolled the change back. Editing a fillet's radius: `ConstantRadiusFilletEdgeSet.cast(fillet.edgeSets.item(0)).radius.expression`. [tested 2026-12-13]
- **T7 Output cap: not run, by choice.** Its method (six scripts printing about 200 KB each) would pour about 1.2 MB of output into Claude's context for one answer. The MCP tool's own description now states the cap per call: "Printed and logged lines and any serialized result are capped at 1 MiB combined". Our reports are a few KB, so keep each call's output small and the question doesn't arise. Run T7 only if a call's output is ever cut short. (13 Dec 2026)
- **T11 Scripts and Add-ins dialog: a script packaged like Fusion's template runs, silently; the report file is the way back.** `fusion/tests/t11_dialog_probe/` copies Fusion's own new-script template (`Libraries/Neutron/Python/Default` in the app bundle): a folder holding `<name>.py` and `<name>.manifest`, manifest `"autodeskProduct": "Fusion", "type": "script"`. Claude opened the dialog by script (`ui.commandDefinitions.itemById("ScriptsManagerCommand").execute()`; in the UI it's the UTILITIES tab, or Shift+S). Josh added the folder with "+", "Script or add-in from device", and ran it.
  - It wrote `report.json` beside itself (17:25:20), so `__file__` is the real path in a dialog run (in an MCP run it's a temporary file).
  - Josh saw nothing happen. Neither the `print()` line nor the `app.log()` line appears in Fusion's app log; `app.log` goes to the TEXT COMMANDS palette (not checked). So a script run from the dialog must write its report to a file, as `fusion/README.md` requires.
  - `_context` arrives as a dict, `{"IsApplicationStartup": false}`, not a string.
  - Fusion added `.vscode/launch.json` (a debugger attach on port 9000) to the folder when it was added; `.vscode/` folders under `fusion/` are git-ignored.
  [tested 2026-12-13]
- **Step 0.5, the document guard's dry run:** the guard (`doc.dataFile.name` compared with `fusion_doc`) refused a fresh unsaved scratch design ("wrong document 'Untitled' (saved: False)") and passed on "offset-fly v1". Both scratch designs were closed without saving. [tested 2026-12-13]
- **Template bug found while saving it as `fusion/scripts/_template.py`:** the report path was `REPO = "~/..."` joined with `fusion/state/`. Python's `open()` doesn't expand `~`, and the state folder moved to `<project>/fusion/state/` in the restructure (D-078), so every stage's report write would have failed. Now `PROJECT = os.path.expanduser(".../projects/<name>")`. (13 Dec 2026)

## 13 Dec 2026: stage S1, the parameters

- **S1 loaded 86 user parameters** into offset-fly (`fusion/scripts/s01_parameters.py`, reading `parameters.md` at run time; the Neck section is P21's). The state report matched every value; no extras, no placeholders, timeline still empty.
- **Fusion re-spaces expressions:** `scale - scale / 2 ^ (1 / 12)` is stored as `scale - scale / 2 ^ ( 1 / 12 )`. Compare expressions with whitespace removed. `^` works for powers.
- **A macOS pop-up blocked a script for 21½ minutes.** It opened as S1 started (run through `fusion/lib/fusion_mcp.py` from the shell); Fusion stopped answering MCP calls until Josh answered it, and then the script finished normally (log: success, 1 294 826 ms). The client gave up after its own timeout; Fusion didn't. What the pop-up asked isn't recorded yet. If Fusion stops answering mid-script, look for a system dialog before anything else.

## 13 Dec 2026: the first checkpoint, M01 (P31)

- **Every save is a numbered version on Personal.** After S1, `computeAll()` and a clean health check, the MCP's `document` `save` made version 2, described "User Saved" (version 1 was the first save). This settles T5's open half: no Create version, but each save is a version you can go back to. `dataFile.latestVersionNumber` still read 1 straight afterwards while `versionNumber` and `versions` showed 2: trust `versions`.
- **The MCP save can't take a description.** The API has `Document.save(description)` ("saves a version"), and `saveAs` worked from a script, so the next checkpoint tries `doc.save("M02 …")` in a script to put the `M<nn>` name into Fusion's history. Untested here; it worked for M02 (13 Dec) and M03 (14 Dec).
- **A Fusion archive export works from a read-only script:** `exportManager.createFusionArchiveExportOptions(path)` + `execute` wrote `offset-fly_M01_2026-12-13.f3d` (34 778 bytes, parameters only) into `<project>/fusion/state/versions/M01/`. `.f3d` files are git-ignored.


## 13 Dec 2026: stages S2 and S3

- **Each new component is a timeline feature** in a parametric design: S2's nine `occurrences.addNewComponent` calls made nine items, grouped as "s02 components". `allComponents` lists the root component too, under the document's name ("offset-fly v2").
- **Read timeline indices before grouping.** Once grouped and collapsed, the nine items count as one, so a report taken after `timelineGroups.add` showed `[0, 0]`. The template now records `end = tl.count - 1` before grouping, and groups a single-item stage too (`end >= start`).
- **S3:** `Back` (XY offset 0), `Top of blank` (XY offset `t_blank`, 44 mm) and `Centreline` (YZ × XY, along Fusion Y) made from origin geometry and grouped as "s03 datums". `ConstructionPlaneOffsetDefinition.cast(plane.definition)` gives `planarEntity` and `offset.expression`, which is how P34 step 3's "done when" is checked. Component creation items are named after the occurrence, with a leading space (" Body:1").
- `state_report.py` now lists construction axes, and can save the snapshot itself (`SNAPSHOT_PATH`), printing only a summary.
- **The flex probe works as a reusable check:** `fusion/checks/flex_probe.py` (set `PARAM`, `VALUE`) sets one value, recomputes, prints health, body volumes and datum heights, then raises; the report arrives in the error text. First use, after S3: `t_blank` 42 and 46 mm, both healthy, and the parameters matched the baseline afterwards.

- **Second internet drop, 19:41–19:44:** Fusion went offline and switched autosave off again, then reconnected by itself when the connection came back (no "error rate" refusal this time). Open work stayed in memory, unsaved. Unsaved stages are cheap to rebuild from their scripts, but save at each checkpoint rather than leaving several stages unsaved.

## 13 Dec 2026: stage S4, fitting the outline (work in progress)

All in rolled-back trial runs; nothing is in the model yet. Tools: `tools/outline_fit/` (fit_probe.py runs in Fusion; deviation.py and add_points.py run outside). Working state: `<project>/design/outline/fit-work/`.
- **Tangent handles:** `spline.activateTangentHandle(fitPoint)` returns a sketch line pinned by a midpoint constraint to the fit point, so it's symmetric: moving one end moves the other, and the direction's sign doesn't matter. Setting angle and length by moving one end lands exactly.
- **Handle length matters a lot, and Fusion's defaults are long** (130–200 mm on this body). With the 18 named points (13 landmarks, 4 extras, the floor apex) and the editor's directions, the defaults gave the best global fit: 8.9 mm worst, 1.5 mm average against `body-profile.dxf`. Scaling every handle shorter or longer only made it worse; with no handles it was 17 mm.
- **Per-handle tuning** (coordinate descent inside Fusion) reached 5.6 mm worst, 1.1 mm average, and then stalled. The editor's curves (Hobby's, with different handle lengths on each side of a point) can't be matched span by span with 18 Fusion fit points.
- **Adding named points** at the worst spot of each span over 0.5 mm (P34 step 4's method): 30 points → 3.3 mm worst, 0.41 average; **43 points → 0.82 mm worst, 0.13 mm average**, with four short stretches over 0.5 mm (bass waist under the horn 0.82, tail 0.72, treble horn tip 0.53, bass horn tip 0.50). A further three points made it worse (new points start with poor handle lengths) and the tuner ran out of time.
- **Speed limit:** with 43+ points one Fusion run spends most of its 60 s just rebuilding the spline and its handles, so the tuner can't finish a pass. A faster method is needed before pushing below 0.5 mm: tune only the spans near new points, sample fewer points, or compute handle lengths from the editor's curves directly.
- **Not tried yet:** an exact copy of the drawing as a fixed NURBS spline (`sketchFixedSplines.addByNurbsCurve`): no deviation at all, but it can't be edited by moving named points in Fusion, only by regenerating it from the outline file. That choice belongs to OPEN-13.
- Picture: `<project>/fusion/shots/2026-12-13_S4_outline-fit_43pt.svg` (and .png).
- **Built into the model** (D-044, Josh: "Accept 0.8 mm"): `fusion/scripts/s04_layout.py` made `LAYOUT_centre_scale` (centreline to the nut at `scale`, stud line at `stud_y`, `stud_sp` apart; fully constrained by parameter dimensions) and `LAYOUT_outline` (43 fit points, handles from `design/outline/fusion-handles.json`, every point and handle end fixed: fully constrained). Fixing both handle ends alongside the midpoint constraint is accepted. In the model: 0.82 mm worst, 0.13 mm average.
- **Bends check (P34 step 5, numerically):** curvature combs need solid edges (`CurvatureCombAnalyses.createInput` takes BRep edges), so they wait for the blank (S5). Until then `tools/outline_fit/bends.py` counts where the curve changes bending direction on a 2 mm resample, ignoring stretches straighter than a 3 m radius. A cruder count gave 16 against 8 (noise on near-straight stretches); this one gave the drawing's 8 plus two extra, a double wiggle about 4 mm long near `fit_22` on the treble horn's outer edge (6 mm bend radius). Handle length alone couldn't remove it; turning `fit_22` 4° (and shortening its handle to 0.8×) did: 8 bends, as the drawing, same fit. Applied in place by `fusion/scripts/s04_outline_sync.py`, which re-syncs the outline from the files and can be re-run. Curvature measured inside Fusion from close samples was unreliable; judge bends outside it. **Superseded at S5:** Fusion's exact curvature (`edge_radii.py`) showed 18 bends and short ripples this coarse count can't see, and the 4° turn of `fit_22` itself forced one (next section).
- **`doc.save(description)` works from an MCP script** (interim save after S4 part 1): it returned True, and Fusion's history shows version 3 with that description. So checkpoints can carry their `M<nn>` names into Fusion (P31 step 3).

## 13 Dec 2026: stage S4 part 2, the other layout sketches

`fusion/scripts/s04b_layout_parts.py` (with a `DRY_RUN` switch that builds, reports and rolls back) made `LAYOUT_neck_joint`, `LAYOUT_pickups`, `LAYOUT_controls`, `LAYOUT_trem` and `LAYOUT_crease`, every one fully constrained, grouped "s04b layout parts". What the API taught on the way:
- **`Sketch.project` is retired:** use `sketch.project2([entities], isLinked=True)`; it returns a list. Projecting a fit point gives a linked reference point.
- **No tangency to a projected spline:** `addTangent(line, projectedSpline)` and `addTangent(circle, projectedSpline)` both raise "invalid geometry". So the crease can't be made tangent to the outline, and a point can't keep a set distance from the arc through the API.
- **`addTwoPointRectangle` adds no horizontal or vertical constraints** through the API (only its corner joins, which the fillets replace); add them yourself before filleting, or the rectangle can rotate.
- **Angular dimensions can land on the mirror-image solution.** A line-to-centreline angle let the crease's second line settle at 68° with the arc sweeping the long way round, even though the starting geometry was right and the label sat in the right sector. Tying the second line to the first by the corner angle between them (`180 deg - (crease_a2 - crease_a1)`) fixed it. Always read back each line's direction after dimensioning.
- **Don't put a radial dimension's label at the arc's centre:** "Some input argument is invalid".
- **The front neck screws' 14 mm inset is the shortest distance to the arc**, not a distance along the strings: at D-034's positions (`check.json`) the distances are 13.98 and 14.0 mm, while a along-the-strings inset put the treble screw 10 mm off. With no tangency available, they're placed by value (`screw_front_bass_y`, `screw_front_treble_y`) and the stage reports their distance to the arc.
- **The crease's start:** the bass arm's underside runs at about 44° overall (chord from (−135, −224) to (−113, −203)) but its tangent is about 49–50° locally, so "collinear with the edge" means the chord. The first line starts at outline point `fit_14` (linked, so outline edits move it) and runs at `crease_a1`.
- Flex after S4: `t_blank` 42 and 46 mm, healthy. Picture: `<project>/fusion/shots/2026-12-13_S4_layout.svg`.


## 13 Dec 2026: stage S5, the blank, and the outline's real curvature

`fusion/scripts/s05_blank.py` extruded `LAYOUT_outline`'s one closed profile (876.3 cm²) in `Body`, starting from `Back` by name (`FromEntityStartDefinition`) and running `t_blank` up: "Body blank", 3 855.9 cm³ (area × 44 mm exactly), z 0–44 mm, top level with `Top of blank`. A root sketch's profile extrudes into a subcomponent directly. Ray probes (`rootComponent.findBRepUsingRay`, straight down) at Fusion X 0, Y 0, 230 and 240 mm all hit it. Flex `t_blank` 42 and 46 mm: healthy, volume and datum followed. Saved as M02 (Fusion version 4) by `fusion/scripts/save_version.py`.
- **A timeline group needs at least two features:** `timelineGroups.add(i, i)` raises "At least 2 features needed for a group". A one-feature stage stays ungrouped, with the stage's name on the feature; the template groups only when it has two or more.
- **Curvature combs by script:** `design.analyses.curvatureCombAnalyses.createInput(edges)` takes a Python list (an `ObjectCollection` raises a type error), of edges in the root's context (`edge.createForAssemblyContext(occurrence)`). `density` must be 2–100; Fusion's defaults (50, scale 10) draw horn-tip teeth hundreds of mm long and are too coarse to read. 100 and 2.0 worked. Frame the camera on the body *before* adding the comb, or fit-view zooms out to the teeth. `fusion/checks/comb_shot.py` adds the comb, hides sketches and datums, looks straight down, saves the PNG, puts the camera back and raises, so the model keeps no analysis and no changed visibility (checked after: 0 analyses, folders as before).
- **The comb showed what S4's bend count missed.** `fusion/checks/edge_radii.py` (read-only) reads the edge's exact curvature from Fusion's evaluator (`getCurvatures`, `getTangents`): the S4 outline changed bending direction **18 times, not 8**, and its tightest spot was a **1.47 mm** radius at the treble shoulder. Against the drawing (`body-profile.dxf`, 0.23 mm point spacing, measured over ±1.8 mm): the drawing bends 10 times (8 with S4's coarser count), and is tighter than 30 mm only at its corners (treble shoulder 3.1–3.3 mm, bass horn tip 5.7–6, bass shoulder 10.3, inside the bass horn 14.7). Fusion's copy was sharper at all four, with small S-ripples at both shoulders. S4's `bends.py` averaged over ±6 mm, so ripples a few mm long vanished in it: judge bends from the exact curvature, spot by spot against the drawing, not by counting on a coarse resample.
- **A wrong-side tangent forces an S-bend.** For one spline span to bend one way, its end tangents must lie on opposite sides of the chord between its points. S4's 4° turn of `fit_22` put both of its span's tangents on the same side, so that span had to ripple whatever the handle lengths. The drawing's tangent there is −62.4°; −64.4° (the whole-ring tuner's pick) keeps the span on the right side and fits better. Every other point is within 1.3° of the drawing's tangent.
- **Tuning handles box by box kinks the curve outside the boxes.** `tools/outline_fit/corner_tune.py` fixed the bass shoulder in its box (9.1 mm, no ripple) by shortening `fit_4`'s handle to 0.28×, which made a 19 mm bend where the drawing is straight, and shortened `horn_bass_inner`'s handle into a 4.9 mm corner just outside its box: 20 bends overall. `tools/outline_fit/ring_tune.py` scores every try on the whole ring instead (gap within `outline_tol` first, then bends with no drawing bend within 10 mm, then spots under 0.8 of the drawing's radius, then gap): 18 → 14 bends, 8 → 5 unmatched, tightest 1.47 → 2.32 mm, worst gap 0.82 → 0.76 mm (S4's own measure), mean 0.14 mm. A focused pass with wider factors found nothing better: one handle at a time has reached its limit.
- **Still sharper than drawn** (check C-11): the bass shoulder 3.2 mm with a small S (drawing 11.7), the treble shoulder 2.3 mm with two ripples on its approach (drawing 3.3), the bass horn tip 3.8 mm (6.7), inside the bass horn 6.7 mm (14.9). The extra fit point tried halfway round the treble shoulder (`fit_26`, by `SketchFittedSpline.addFitPoint(parameter)`, in place) didn't help. Not tried: curvature handles (`activateCurvatureHandle` exists), and an exact fixed-spline copy of the drawing (OPEN-13).
- **Speed:** rebuilding the 44-point spline and activating its tangent handles costs about 70 s per run (37 s activating, 30 s setting lengths), too long for one call. Tune the model's own spline in place instead: `getTangentHandle` is instant, unfix only the handles being tuned, roll the timeline to just after the "s04 layout" group, and raise at the end. About 0.3–1 s per try.
- **`rollTo` on a sketch inside a collapsed group fails** ("Associated feature is invalid"); roll to the group instead (`group.rollTo(False)`).
- **The drawing itself, checked exactly** (after Josh: "obviously I don't want any wobbles"): `tools/outline/hobby.py` ports the editor's curve (Hobby's rule, from the sandbox run's `template/guitarshape/core.py` and `editor/extra.py`) to plain Python and reproduces `body-profile.dxf` to 0.25 mm worst, 0.03 mm average (the difference is the editor's 4-per-mm polygon). The drawing is 18 cubic pieces: 8 real bends plus a 1 mm S at `horn_bass_inner`, caused by the point's direction (the first piece after it starts bending the wrong way), not its 3.0 tension; turning it from −158.1° to −150° removes it. Fusion's extra bends were all the fitted copy's. So Fusion gets the exact curve from now on (D-104).
- **Removing the S at `horn_bass_inner` takes two points:** turning `horn_bass_inner` to −150° is enough only while `detail_1` (the wrist) keeps a tension of 1.0 or more; at 0.875 or below the piece between them starts bending the wrong way again, whatever `horn_bass_inner`'s direction (−150° to −128° tried). Found while drawing OPEN-25's Halfway option.

## 14 Dec 2026: the exact outline (D-104) and the S4–S5 rebuild

- **T16, an exact curve, edited in place: pass** (`fusion/tests/t16_exact_outline.py`, rolled back). `NurbsCurve3D.createNonRational(points, 3, knots, False)` from the drawing's 18 cubic pieces (55 control points, knots tripled at the joins) and `sketchFixedSplines.addByNurbsCurve` made one closed, fully constrained profile with the drawing's 8 bends and 6.51 mm tightest corner. A 44 mm extrude and a 3 mm round-over on its top edge were healthy. `SketchFixedSpline.replaceGeometry(other)` returned True; after `computeAll` the extrude and round-over were still healthy and followed the new curve (volume 3 856.2 → 3 850.0 cm³), and the curve's bends and radius were the other drawing's exactly (10, 3.09 mm). So outline edits can be swapped in without losing downstream features.
- **The rebuild:** with the model shown equal to M02 (a state report matched M02's snapshot in everything but `modified`, which a rolled-back script leaves set), `fusion/scripts/reset_from.py` deleted S5, S4b and S4 (timeline 5 → 2); `s04_layout.py` (now the exact copy), `s04b_layout_parts.py` (crease from the outline's named point `fit_14`) and `s05_blank.py` rebuilt them: all fully constrained, healthy, the S4b numbers as on 13 Dec; blank 877.09 cm² × 44 mm, probes hit; edge 8 bends, tightest 6.51 mm outside and 13.5 mm inside; flex 42 and 46 mm healthy. `TimelineGroup.deleteMe(True)` deletes a group and its contents.
- **Accuracy:** the profile's default `areaProperties()` read 876.29 cm²; `VeryHighCalculationAccuracy` gave 877.09, the drawing's own area, and the volume matched it × 44 mm. Use the high setting for comparisons.
- **The editor's own check on the new outline** (`rebuild.py --flat`, the editor's stale carve left out): PASS; bass horn index 3.89 → 4.25, treble 3.82 → 3.80 (needs 3.8); neck joint OK, screws 14.0 mm from the edge.

## 14 Dec 2026: stage S6, the Form set-up

- **The plane:** `TSplineBodies.createPlaneInput(origin, xDir, yDir, xSize, ySize)` puts `origin` at the plane's corner (lowest X and Y), not its centre; `xFaceCount` and `yFaceCount` start at 2; `isXSymmetric`, `isYSymmetric`, `isZSymmetric` start off. A rolled-back probe at 6 × 8 gave 63 points, 48 faces, 110 edges, the surface's area exactly the plane's.
- **`s06_dome.py`, run for real** (one feature, "Dome (Form)", about 3 s): 375.2 × 498.8 mm, 8 × 8 faces, 81 points; every face four-sided; valence 4 / 3 / 2 at 49 / 28 / 4 points (no stars). `TSplineVertex.move(vector)` moves by the vector: all 81 heights read back exact. `TSplineBody.name` and the Form's B-rep body name are settable. Health clean; flex `t_blank` 42 and 46 mm healthy (the Form doesn't follow `t_blank`).
- **The starting surface:** crest 43.9 mm; 22.6% of the top within 1 mm of it, 34.3% within 2 mm (the Fly's top about 5% within 1 mm; our code-era drafts 28–31%). Seats at the start: bridge plate area 42.05–43.85 mm, bridge pickup 43.22–43.90, neck pickup 42.44–43.90, pocket 40.15–43.59. Heights at the named spots, 2 mm inside the edge, against draft 11's: armpit 33.9 (27.0), lower bass bout 27.2 (23.0), treble cutaway 39.4 (36.0), treble neck mouth 42.2 (38.5); the rest within 2 mm except the treble horn tip 26.2 (23.0). Sheet: `fusion/shots/2026-12-14_S6_dome_start.png`.
- **Rays:** `findBRepUsingRay(..., BRepFaceEntityType, -1.0, False, hitPoints)` fills `hitPoints` in the order of the faces it returns; 3,505 grid rays plus 293 edge rays took about 15 s (`fusion/checks/top_grid.py`).
- **Analyses:** `design.analyses` has `zebraAnalyses`, `curvatureMapAnalyses`, `draftAnalyses`, `minimumRadiusAnalyses`, `sectionAnalyses`, `accessibilityAnalyses`, `isoCurveAnalyses`, `curvatureCombAnalyses` (each `createInput` and `add`) and `environmentMapAnalyses` (`add` only). Zebra's `createInput` needs the body's assembly-context proxy, or `add` raises "object is not in the assembly context of this component"; its input has `isHighQuality`, `isVertical`, `repeats`, `opacity`, `isLocked`. Without `isHighQuality` the stripes are stepped by the display mesh. Minimum Radius, Draft and the rest weren't tried.
- **Split preview** (`fusion/checks/shots.py`, `PREVIEW_SPLIT`, rolled back): `splitBodyFeatures.createInput(blank, formSurfaceBody, True)` on the starting dome: healthy, 2 pieces, the body 3437.6 cm³ and the offcut 421.7 cm³. So the Split crosses the whole blank at the start. Zebra on the split body: long, gentle stripes; one wide stripe over the bass horn, where it's nearly flat.

## 14 Dec 2026, evening: the dome roughed in, and the strength runs

- **Edit Form from a script:** while Josh has a Form open, `design.activeEditObject` is the FormFeature; `component.features.formFeatures` reads 0 and `design.timeline` raises ("this is not a parametric design"). `FormFeature.cast(design.activeEditObject).finishEdit()` from an MCP script closes it; the document then reads modified. Josh's Form had lost two faces (62 of 64) with every handle unmoved.
- **`s06b_rough_in.py`** (trial, then real): `FormFeature.deleteMe()` on the unshaped S6 Form, then a new "Dome (Form)" from a 10 × 9-face plane, every handle moved in X, Y and Z to option G's grid (columns −187.61 … 187.61 with loops at ±65; rows with a loop at Fusion Y −40): 110 handles, valence 4 / 3 / 2 at 72 / 34 / 4, readback 0.0, healthy, timeline count unchanged (6). The bridge plate area read 43.773–43.900 by rays, as the preview said (0.13).
- **The preview is exact:** `top_grid.py` on the new Form (3,505 points, none missed) matched `propose.py`'s uniform-parameter cubic B-spline (end handles interpolated) within 0.004 mm, mean 0.001. Fusion's T-spline plane with all knot intervals 1 behaves as that B-spline inside its border, with handles placed anywhere in X and Y.
- **Split preview on G:** healthy, 2 pieces, body 3483.7 cm³ + offcut 375.4 cm³. Zebra both ways: continuous.
- **Save:** `save_version.py` as M04 → Fusion version 8, `.f3d` 270,610 bytes.
- **Strength runs** (`tools/strength/horn_test.py`, outside Fusion): the 13 Dec numbers depended on the mesh (reference horn 2.15 / 2.17 / 1.87 kN at 5 / 3 / 2 mm pieces; 4–10% from outline sampling alone). A 1.5 mm, 10-layer mesh filled 24 GB of swap. The fine mesh found a top-surface hot spot at G's wrist the coarse missed (2.55 → 1.97 kN). A run took 27 min of clock for 25 s of work while the laptop slept. Details: P8, "Mesh check" and "Running it".

## 15–16 Dec 2026: the crease without a rail, the round-overs, the routes and the shop files

Written in the lessons pass of 17 Dec; detail in the offset-fly log (15–16 Dec) and the playbooks named.
- **Crease tool loft** (`s08_crease_cut.py`): with a rail through every section's corner the scoop rippled ±0.03 mm between sections (3–4° of tilt at the section spacing); without the rail, 48 sections (3–8 mm apart) kept the crease within 0.05 mm and the scoop within 0.007 mm of the design. 23 point-fitted sections with no corner point pulsed at every plane and wobbled ±0.5 mm (M06). `dome-crease-edges.md`, S8 step 2.
- **Variable fillets:** radius points every 5 mm by length; a pinched 3/8" round-over (swelling to 8.4 mm, then a point, then a 0.3 mm sliver) reported healthy, so measure the built radius (`diag_probe.py` `MODE radius`); setback corners changed nothing; radius points driven by parameters failed to build; at a 3° fold the fillet built garbage. `dome-crease-edges.md`, round-overs.
- **Hangs:** an 8,165-ray probe kept Fusion at about 82% CPU for 20+ minutes with 74% of 32 GB free; a force-quit lost only the unsaved cut, and the document reopened at its last saved version. A save on the M08 body took about 30 minutes (the whole timeline recomputes). `working-loop.md`, "Long jobs"; `recovery.md` step 1a.
- **Routes by projection:** heights from the faces' own surfaces, not rays, once variable round-overs exist; TRIAL runs roll back. `routes-holes.md`.
- **DXF:** the sketch DXF export was refused through the API; R12 closed polylines written outside Fusion matched the sketches within 0.003 mm. STEP export wrote AP214. `export-package.md`, P18.
