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
