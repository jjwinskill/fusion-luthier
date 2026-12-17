# Saving, versions and exports (P31)

How the Fusion design is saved, how versions are made and restored, and how Claude exports STEP, STL, DXF and Fusion archive files by script. What goes in the shop package, and the checks before it leaves, are P18 (`playbooks/shop/export-package.md`).

## Saves and versions changed in 2026

Acronyms here: CE (collaborative editing), API (application programming interface).

- **A save may no longer be a version.** Since June 2026, on Fusion's CE hubs, a save records the work in the design history with a timestamp but "does not create a version" [E3·6].
- **File > Create version** (formerly "milestone") makes a numbered version and requires a description [E3·6][E3·7]. Milestones "aren't available for single-user (personal) storage accounts" [E3·7], and Autodesk's plan comparison ticks "Version control" only for the paid plan [E3·8].
- **On Josh's Personal hub (test T5, 13 Dec):** there is no Create version. The menu command is hidden and disabled, and the API's `DataFile.createDataVersion` ("not applicable for this file") and `createMilestone` both fail. Every save makes a new numbered version: the first save made version 1 with its description, and the next (through the MCP) made version 2, described "User Saved" [tested 2026-12-13, A3].
- Autodesk's advice: save often, and create a version before a review, at a release checkpoint, at a major decision and at a hand-off, named for its purpose [E3·6].
- Fusion's Compare Versions is unreliable by users' reports [E3·23]. Compare from our own snapshots instead (step 5 below).
- Branching is not available today, and Configurations can't be authored on Personal [E3·5][E3·25].

## First-session test T5: save versus version

Run it with Josh at the first save of the rebuild design (P34 step 0, `playbooks/body/method-timeline.md`). Only Josh can click through Fusion's menus.

1. Josh saves the new design into the project as `fusion_doc` (P31, step 3).
   Done when: the state check shows `isSaved` true and `isModified` false, and the active document's name is `fusion_doc` (note whether `doc.name` adds a version suffix: `script-conventions.md`).
2. Ask Josh: is there a **File > Create version** command? In the Data Panel's history, does the save show as a save, or as a numbered version (V1)?
   Done when: Josh has answered both questions.
3. If Create version exists, Josh makes one: `M00 Empty design: saved`. Ask him to note the clicks that open an older version and make it current again.
   Done when: the version shows in the history, and the restore clicks are written down.
4. Record the answers, dated, in `research/A3-live-checks.md`. Rewrite P31 steps 4 and "Go back" to the tested behaviour, tagged `[tested <date>]`, and drop the untested branch.
   Done when: P31 has one tested way to make and restore a version.

## P31. Save, make a version, go back to an earlier one

**When:** "save this", "save a version", "this is good"; the end of a stage or a milestone (P3 asks); "go back to yesterday's", "go back to the earlier one".
**Reads:** `<project>/STATUS.md`; the state check in `working-loop.md`; the fixed views and thickness grid in `inspection.md`; `<project>/decisions/log/`.

### Save and make a version

1. Get Josh's say-so. Save only when he says so [A0-07]. When you ask, say that his yes also covers the version's snapshot exports (step 5) [judgement].
   Done when: Josh has said yes in this session.
2. Run `design.computeAll()` [A3], then the health check: zero errors and zero warnings. Don't make a version of a broken model [E3·3 p. 23].
   Also compare a fresh state report with `<project>/fusion/state/last.json`: the same timeline, parameters and body volumes. A difference nobody logged is a hand edit, so account for it before saving [judgement; done before M03, 14 Dec].
   Done when: the state check shows a clean timeline, and matches `last.json` or every difference is explained.
3. Save. The first save of a new design names and places it: a script calls `Document.saveAs(fusion_doc, <the fusion_project root folder>, <description>, "")`. Later saves: a script calls `doc.save("<description>")`, which puts the description into Fusion's version history; check `app.isOffLine` first. `fusion/scripts/save_version.py` does steps 2–3 and step 5's archive in one run: set its `DESCRIPTION` [tested 2026-12-13, M02]. Both work from an MCP script [tested 2026-12-13, A3]. The MCP's own `document` `save` also works but labels the version "User Saved". Either way, only on Josh's say-so.
   **A save recomputes the whole timeline:** on offset-fly's carved body with variable round-overs (M08) it took about 30 minutes, with Fusion's window frozen throughout. Tell the owner before starting, save when he doesn't need Fusion, don't resend the call when it gives up, and confirm afterwards with a short read-only state check [tested 2026-12-15]. Skip heavy snapshot probes (the full `top_grid`) on such a body; note which were skipped.
   Done when: the state check shows `isSaved` true and `isModified` false. Read the new number from `dataFile.versionNumber` or `versions`: `latestVersionNumber` lagged one behind straight after a save [tested 2026-12-13, A3].
4. Name the checkpoint. Personal has no Create version, but every save is a numbered version [tested 2026-12-13], so the save is the checkpoint. Its description, `M<nn> <stage>: <one line>` (D-019), goes in the log and the snapshot folder, for example `M04 Dome shaped: Zebra clean, bridge 40.2 mm` [E3·6]. Save from a script with `doc.save("M<nn> …")` so the `M<nn>` name shows in Fusion's history too [tested 2026-12-13].
   Done when: Josh confirms the version exists, or T5 says saves are the checkpoint.
5. Write the snapshot to `<project>/fusion/state/versions/M<nn>/` [E3·23]:
   - the state report as JSON (JavaScript Object Notation): `last.json` taken after the save, copied as `<fusion_doc>_M<nn>_<date>_state.json`;
   - once there's a top to measure, its heights (`fusion/checks/top_grid.py`'s `top_grid.json`; `inspection.md`);
   - copies of the fixed-view images from `<project>/fusion/shots/` (`fusion/checks/shots.py`), or the stage's own picture (the comb at S5);
   - a Fusion archive, `<fusion_doc>_M<nn>_<date>.f3d`, which `save_version.py` writes (Exports, below);
   - for cut-ready versions only, the STEP (Standard for the Exchange of Product model data) and DXF (drawing exchange format) set (P18).
   This is our own comparison and backup, independent of Fusion's version tools and of the licence change on 28 Jan 2027 [E3·23][A1·31].
   Done when: the folder holds every item on the list.
6. Update `<project>/fusion/state/last.json`, add the log line, and update `<project>/STATUS.md`.
   Done when: all three name `M<nn>`.
7. Commit the scripts, data, snapshot and log (the repo's standing OK, D-069), then tag that commit `M<nn>` with an annotated tag carrying the checkpoint's description (`git tag -a M<nn> -m "M<nn> <stage>: <one line>"`) and push the tag (D-102). Leave large binary files (`.f3d`, STEP, STL, stereolithography mesh) out unless Josh wants them. In a repo without a standing OK, list what's ready and wait for the owner [judgement, after E3·18].
   Done when: the commit exists, or Josh has the list.

### Go back to an earlier version

1. Find the version in `<project>/decisions/log/` and `<project>/fusion/state/versions/`. Show Josh its label, date and fixed views, so he can confirm it's the one he means.
   Done when: Josh names the version to restore.
2. Make it current. The API has `DataFile.promote()`, which makes an older version the latest [A3]; it's untested here, so the first time, ask Josh to watch the Data Panel's history, and write the result into this step [judgement].
   Done when: Josh says the version is open and current.
3. Run the state check and compare it with that version's snapshot: same timeline count, parameters and body volumes.
   Done when: they match, or the differences are explained.
4. Rewrite `<project>/fusion/state/last.json`. Log which version is live and why. In `<project>/STATUS.md`, list the stages whose scripts in `fusion/scripts/` are now ahead of the model.
   Done when: the log and `<project>/STATUS.md` name the live version.
5. If Fusion's own history is lost (for example after the licence change), the version's `.f3d` archive is the fallback. Josh uploads it through the Data Panel; it uses one of his 10 editable documents [E3·13] [judgement].
   Done when: the restored design passes step 3 against the snapshot.

### Experiments and variants

- Keep experiments as versions of one document. Personal allows 10 active editable documents [E3·13].
- A variant that is a parameter change is a parameter set kept as a file. Make a version first, so there's a clean way back [E3·5].
- Only a change of topology justifies Save As. It costs a document slot, so set the old copy read-only afterwards. Save As leaves external references pointing at the originals [E3·13][E3·22].
- Move and rename Fusion files only inside the Data Panel; outside it, references break [E3·15].

**Log:** in `<project>/decisions/log/YYYY-MM.md`: date, `M<nn>`, what changed since the last version, parameters old → new, check results, scripts used, snapshot path. For a restore: which version, why, and what's now out of date.

## Exports

Acronyms here: STEP (Standard for the Exchange of Product model data), STL (stereolithography mesh), DXF (drawing exchange format), CAM (computer-aided manufacturing), AP (application protocol), API (application programming interface).

**Rules:**
- Every export writes a file on the Mac, and needs Josh's say-so. His yes to a version covers its snapshot. Nothing goes to the shop without his go-ahead (P18) [A0-07] [judgement].
- Export only from a saved, clean version, and put the design name, version and date in every file name, for example `offset-fly_M23_2026-12-20_TOP_neck_pocket.dxf`. After any design change, re-export the whole set and move superseded files to an `old/` folder. The first outline files once went out stale [E1-M9][E1-T09].
- Use absolute paths. Snapshot files go to `<project>/fusion/state/versions/M<nn>/`; shop files to `<project>/shop/outbox/<date>/` (P18).
- Exports can run past the MCP call's limit (about 60 s [tested 2026-12-13, T4]) while Fusion keeps working. Don't rerun: check that the file exists and has stopped growing [A1·10][A1·17].

```python
em = design.exportManager
# STEP: the master 3D file. Check the FILE_SCHEMA line afterwards (AP214 or AP242).
em.execute(em.createSTEPExportOptions(path_step, body_or_component))
# STL: custom refinement; tolerances in cm and radians.
stl = em.createSTLExportOptions(body, path_stl)
stl.surfaceDeviation = mm(0.01); stl.normalDeviation = math.radians(2); stl.maximumEdgeLength = mm(2)
stl.isBinaryFormat = True
em.execute(stl)
# DXF: one sketch per file, clean.
dx = em.createDXFSketchExportOptions(path_dxf, sketch)
dx.isConstructionExported = False; dx.isPointsExported = False; dx.isProjectedGeometryExported = False
em.execute(dx)                                   # set dx.units to mm if the design isn't in mm
# Fusion archive (.f3d): the native model, for backup.
em.execute(em.createFusionArchiveExportOptions(path_f3d))
```

- **STEP:** `createSTEPExportOptions(path, geometry)` then `execute` [A2·42][A2·44]. STEP export is kept on Personal [B2·2][B2·3]. Fusion reportedly writes AP214; read the `FILE_SCHEMA` line to confirm [B2·11]. CAM vendors want STEP for 3-axis work [D2-S3].
- **STL:** `createSTLExportOptions(body, path)`. Setting any tolerance switches the preset to Custom, and `meshRefinement` resets all four. `surfaceDeviation` and `maximumEdgeLength` are in cm; `normalDeviation` is in radians [A2·41][A2·43]. Start at a surface deviation of 0.005–0.01 mm, normal deviation 2–5° and maximum edge 2–5 mm [judgement, from B2·5][B2·6]. STL is a viewing backup; the shop gets STEP [D2-S3].
- **DXF:** on 15 Dec Fusion refused the sketch DXF export through the API for the route sketches, so the shop files were written outside Fusion as R12 closed polylines from the sketches' own geometry (P18 step 4) [tested 2026-12-15]. The API route, for the record: `createDXFSketchExportOptions(path, sketch)` (January 2025, still marked preview); `Sketch.saveAsDXF` was retired in July 2025; it still works on Fusion 2707, but don't rely on it [A2·45][A2·46][A3]. Turn construction, points and projected geometry off; `units` defaults to the design's [A2·47]. On Personal, DXF comes only from sketches [B2·4].
  - Fusion may write degree-5 splines, and many low-end CAM programs read only degree-3 [B2·10]. The shop's software imports only 2D entities and drops 3D splines and 3D polylines [D2-S1].
  - So check every DXF outside Fusion with ezdxf: entity types, all Z = 0, closed profiles. Convert splines to polylines and arcs if the shop needs it [B2·10] [B2-E3]. Fusion writes a fitted spline as one degree-5 SPLINE entity (R14 DXF, mm, every Z = 0) [tested 2026-12-13, T6]: ask the shop whether its CAM reads degree 5. ezdxf isn't installed on Josh's Mac; reading the DXF text directly worked for the test.
- **Fusion archive (`.f3d`):** `createFusionArchiveExportOptions(path)` (the root component by default) + `execute`; it works from a read-only script [tested 2026-12-13, A3]. The native model, for backup only; not for the shop [B2·1]. Git-ignored.
- **Other formats:** the API also lists IGES (Initial Graphics Exchange Specification), SAT, SMT, OBJ, 3MF and USD [A3]. IGES and 3D DXF appear paid-only on Personal [B2·4], so an API call existing doesn't mean the licence allows it.
- **Before anything leaves:** the round-trip check (re-open the STEP and compare volume, look at the STL for facets, re-insert each DXF on Z = 0) is part of P18 [B2-C8].
