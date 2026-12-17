# Recovery: a broken timeline (P29), no connection (P30), and the first-session tests

What to do when the model breaks, when Claude can't reach Fusion, or when Fusion updates. The first-session tests at the end settle the open questions other procedures wait on.

## P29. Repair a broken timeline

Acronyms here: GUI (graphical user interface), API (application programming interface).

**When:** "the timeline's broken", "everything's red"; the state check or a script's report lists an item in error or warning; a flex test fails; Josh edited the outline in Fusion and the timeline went red.
**Reads:** the state check (`working-loop.md`); the reference rules and editing table (`script-conventions.md`); the scripts in `fusion/scripts/`; the last lines of `<project>/decisions/log/`; for an outline edit, `<project>/design/outline/design.json` and P7.

1. Stop adding features [E3·1].
   Done when: no writing script runs until step 9 passes.
2. **If Claude's last script caused it,** undo with `fusion_mcp_update` `undo`, then run the state check. One script is one undo step [tested 2026-12-13]. Rethink the step. Don't write a second script to "fix it back": a broken rebuild doesn't heal [A1·17] [A1-N5].
   Done when: the state matches the snapshot from before the script.
3. **If a parameter change caused it,** undo. If the undo history is gone (Fusion restarted), set the parameter back, run `design.computeAll()`, and compare with the snapshot. Typing a value back may not restore the same model, so check [A2-Q4b][E3·4].
   Done when: the state matches the snapshot, or the differences are listed for Josh.
4. **If Josh's GUI edit caused it** (often a big Form pull that stops the Split crossing the blank), ask him to undo it or pull it back, and coach him (P4). Large pulls can break downstream features; small moves, then recheck the Split [B1·3] [B1-Ma1]. Never rebuild or delete his work [A1·17].
   Done when: the timeline is healthy again, or Josh has chosen to keep the edit and fix downstream (go on to step 5).
4a. **If the outline was edited in Fusion by hand:** the outline is an exact copy of the drawing, a fixed spline that can't be dragged (D-104 on offset-fly), so a hand edit means it was redrawn or replaced.
   1. Ask Josh what he changed and why; ask him to undo it.
   2. Make the change in `<project>/design/outline/design.json` instead (P7), and swap the curve in place (`fusion/scripts/s04_outline_sync.py`).
   Done when: `LAYOUT_outline` holds the original fixed spline with the new curve, and the timeline is healthy.
5. **Otherwise, find the first failure.** Take the earliest unhealthy item in timeline order; later failures usually cascade from it [E3·1]. Read its `errorOrWarningMessage` [A2·13]:
   - "lost projections" or reference failures in a sketch: a projected entity lost its source. This causes about 90% of yellow warnings, by Strater's guess [E3·4];
   - "target body is lost" or "profile reference is lost": a feature lost its input, often after a split or a restructure [E3·4];
   - "using cached geometry" (yellow): the feature has stopped following the model [E3·3 pp. 22–23];
   - a Split with "No intersection": the tool no longer crosses the body. The Form plane must be larger than the outline [B1-D1], by at least 25 mm all round [judgement, from B1]. Editing the Split and pressing OK can also clear it (step 8) [E3·24];
   - a failed fillet: radius larger than the local concave radius, sliver faces, or near-tangent edges [B1-R4]. Probe the curvature (`inspection.md`) and use a smaller radius, or fix the shape upstream;
   - Finish Form fails with faces listed: Repair Body, then Make Uniform, which moves the shape. If errors stay, rebuild the cage rather than add points [B1·9][B1·10][B1·17] [B1-Ma3];
   - a body "missing" after a Split was deleted: it came back as a different object. Re-find it by type and size [tested 2026-12-12].
   Done when: you can name the first failing item and its cause.
6. **Fix it with a more stable reference.** Roll the marker to just before the item (`timelineObject.rollTo(True)`; collapse its group first, since `rollTo` fails on an expanded group) [A2·13]. Then:
   - re-project from a root layout sketch or datum instead of a face or edge, following the reference order in `script-conventions.md` [E3·3 p. 20];
   - re-pick a lost body or profile;
   - for a lost sketch plane, Redefine Sketch Plane, then check the sketch didn't flip or lose its projections [E3·28].
   Claude fixes its own stages by editing them in place. For an item Josh made, show him the item and coach the fix (P4) [A1·17].
   Done when: the item reports healthy.
7. **Step forward one feature at a time** (`timeline.movetoNextStep()`, lower-case "t") and fix the next failure the same way [E3·1][A2·13].
   Done when: the marker is at the end.
8. **A failure with nothing visibly wrong:** ask Josh to edit the feature and press OK without changes. A forum case of a Split failing this way cleared like that [E3·24]. Then run `computeAll` [A3].
   Done when: the feature reports healthy.
9. **Close out.** `timeline.moveToEnd()`, `design.computeAll()`, then the health check: zero errors and zero warnings [E3·3 p. 23].
   Done when: the state check is clean.
10. **Last resort:** restore the last good version (P31, "Go back", in `save-export.md`). Never call `timeline.deleteAllAfterMarker()` without Josh's explicit yes: it deletes every feature after the marker [A2·13] [judgement].
    Done when: Josh has chosen, and the restored model passes step 9.

**Log:** in `<project>/decisions/log/`: what broke, the first failing item, the cause, the reference you replaced and what with. If a playbook step caused it, add a guardrail line to that step through P32 [E3·1].

### Timeline API, for repairs

From the API reference [A2·12][A2·13] [A2-Q4a]:
- `Timeline.markerPosition` runs from 0 (start) to `count` (end). New features go in at the marker, so a script run while rolled back inserts mid-history.
- `Timeline.moveToBeginning()`, `moveToEnd()`, `movetoNextStep()` (lower-case "t"), `moveToPreviousStep()`, `play()`.
- `Timeline.deleteAllAfterMarker()` deletes everything after the marker. Only with Josh's explicit yes.
- `TimelineObject.rollTo(rollBefore)`: True puts the marker before the item, False after it. It fails on an expanded group.
- `TimelineObject` also has `healthState`, `errorOrWarningMessage`, `isSuppressed` (settable), `isRolledBack`, `index`, `entity`, `parentGroup` and `isGroup`. Groups report Unknown health, so check their members.
- `reorder(i)` after `canReorder(i)`; `deleteObject()` after `isDeletable`. Prefer Remove or suppression to deleting [A2-Q8h].
- `design.computeAll()` forces a full recompute [A3].

## P30. Claude can't reach Fusion, or Fusion updated

Acronyms here: MCP (Model Context Protocol), API (application programming interface), JSON (JavaScript Object Notation).

**When:** the Fusion tools are missing; calls fail or time out; "Claude can't reach Fusion"; "Fusion updated"; the tools look different.
**Reads:** `setup.md`; `research/A0-fusion-mcp-tools-list.md`; `research/A3-live-checks.md`.

1. Check in this order:
   1. Fusion is running, with the design open in the Design workspace, not the Home tab [A1·3] [tested 2026-12-12]. If it stopped answering in the middle of a script, look for a macOS pop-up first: one held a script for 21½ minutes, which finished once Josh answered it [tested 2026-12-13, A3].
   2. Preferences > General > API: the box is ticked and Applied, and the port is 27182, matching `.mcp.json` [A1·14][A1·15]. If the box or port field is missing, update Fusion [A1·3] [A1-S1].
   3. `/mcp` or `claude mcp list` shows `fusion` connected [A1·10].
   4. The session started after Fusion. If not, restart Claude Code in the repository folder [A1·10][A1·18].
   Done when: a `fusion_mcp_read` `licensing` call answers.
1a. **Fusion busy and answering nothing for a long time** (a heavy probe, a long build): wait while its CPU use shows it working, and check the stage's report file. If it stays stuck, Josh force-quits Fusion [tested 2026-12-15]:
   - only unsaved work is lost; the last saved version is intact;
   - reopen the document at its last saved version; if Fusion offers to recover the unsaved document, decline, so the model is in a known, clean state;
   - run the state check against that version's snapshot (P31), then redo the lost stages with their scripts (offset-fly's crease cut took about 4 minutes to redo);
   - on 15 Dec the cause was a heavy probe, not memory: look at what was running before blaming the machine.
   Done when: the document is open at a known version and the state check matches its snapshot.
2. Probe from the shell: `python3 fusion/lib/fusion_mcp.py read '{"queryType": "licensing"}'`. If the shell answers but the native tools don't, work through the shell client for this session [tested 2026-12-12].
   Done when: you know whether the server is down or only this session's tools are.
3. **Fix the set-up before changing route.** If Fusion misbehaves (a sign-in loop, offline mode, the server not listening), use Autodesk's MCP troubleshooting page [A1·3] and ask Josh to repair or restart Fusion. Don't switch to another tool or to home-made geometry code without his decision. A fixable sign-in loop once led to eleven code-built drafts that didn't converge, and Josh's repair later took minutes [E1-C5][E1-T36]. Never install "Autodesk Fusion Data MCP Server" as a fix: it is a separate cloud server [A1-N3].
   Done when: the server answers, or Josh has decided to work offline (step 5).
4. **After a Fusion update,** or when the tools look different. Tools are discovered at connect time and may change between releases [A1·2][A1·4] [A1-T1]:
   - capture `tools/list` with the shell client's `call` helper to `research/A0-<date>-fusion-mcp-tools-list.md`, and compare it with A0;
   - update the tool table in `setup.md`;
   - re-run the first-session tests below.
   Done when: the new list is saved, the differences are in `setup.md`, and the tests have dated results in A3.
5. **If the server stays down, work offline** through Fusion's Scripts and Add-ins dialog:
   - Claude writes the stage or check script. Every script is standalone (`script-conventions.md`), so the same file runs here.
   - Josh runs it from the dialog. The script writes its JSON report to `<project>/fusion/state/`, and Claude reads that file. Josh sends screenshots of anything visual.
   - Package it as a folder holding `<name>.py` and `<name>.manifest`, like `fusion/tests/t11_dialog_probe/` (`fusion/README.md`). A dialog run shows nothing on screen, so the report file is the only way back [tested 2026-12-13, T11].
   - Checks that don't need Fusion run outside it, on an exported STEP (Standard for the Exchange of Product model data) file.
   Done when: Josh has run the script and its report file is in `<project>/fusion/state/`.
6. **After 28 Jan 2027,** Personal becomes "Starter", and no source says whether it keeps the MCP server or the API [A1·31]. If they go, step 5 becomes the normal way of working. Tell Josh, and log it.
   Done when: Josh knows, and `<project>/STATUS.md` says how Fusion work runs now.

**Log:** in `<project>/decisions/log/`: the symptom, the cause, the fix, and the Fusion version. A new tool list or test result also goes in `research/`.

## First-session tests

Run them with Josh present and with his go-ahead: T1, T2 and T8–T10 write scratch geometry, T5, T7 and T11 need his hands, T4 ties Fusion up for minutes, and T6 is an export. For the rebuild they're P34 step 0. Run every test except T5 in a separate scratch design that Josh opens and never saves, and close it without saving afterwards. Each test script carries the scratch guard (`script-conventions.md`): it refuses to run in a saved document, so it can't touch the reference design or `fusion_doc` [judgement]. T5 runs at the first save of `fusion_doc`. Record each result, dated, in `research/A3-live-checks.md`. Then update the step that waits on it and tag that step `[tested <date>]`.

| Test | Question | Method | Updates |
|---|---|---|---|
| T1 Undo count | Is one successful script one undo step? A plain script makes one undo entry per change [A2·17]; the server may wrap each run | Script adds two sketches; undo once; count the timeline read-only | P3 step 8; P29 step 2 |
| T2 Rollback | Does a script that raises roll back everything, including a Form left in edit mode? One failed script rolled back on 12 Dec [tested 2026-12-12] | Script adds a sketch, calls `startEdit()` on a scratch Form, then raises; read back the timeline and the Form's edit state | `script-conventions.md`, rollback line |
| T3 Read-only limits | Does `readOnly` allow a camera change, `saveAsImageFile`, `TemporaryBRepManager`, `computeAll`, and writing a file to `<project>/fusion/state/`? [A2-O1][A2-Q6f] | One read-only script per call; note which raise | `inspection.md`; the state snapshot |
| T4 Script timeout | How long can a script run? [A2-O4] | Read-only scripts that sleep 60 s, then 240 s, printing before and after | `script-conventions.md`, long jobs |
| T5 Save versus version | Is a save a version on Personal? Is there File > Create version? How is an old version restored? [E3·6][E3·7] | Inside P31 at Josh's first save (`save-export.md`) | P31 |
| T6 DXF splines | How does `createDXFSketchExportOptions` write splines: SPLINE (which degree) or polylines? Is everything 2D, at Z = 0? [A2-O8][B2·10][D2-S1] | Export the outline sketch; read the file with ezdxf outside Fusion | `save-export.md`, DXF; P18 |
| T7 Output cap | Is the 1 MiB print cap cumulative per Fusion session, and does a restart reset it? [A1·17] [A1-O2] | Six read-only scripts printing about 200 KB each; restart Fusion; repeat | `script-conventions.md`, output cap |
| T8 Moving fit points | Which call moves a fitted spline's points in place, and do the fillets on the extruded side face survive? [E3·3 pp. 15–19] | Scratch spline, extrude and fillet; move one fit point by script; check health | `script-conventions.md`; P7 |
| T9 Rollback as a flex tool | Does a script that sets a parameter and then raises restore it exactly? [E3·4] | Set a parameter, record health, raise; read the parameter and volumes back | Flex test, `working-loop.md` |
| T10 Insert variant | Does `rollTo(False)` on a collapsed group put the marker just after it, so new features land there? [A2·13] | Two scratch groups; roll to after the first; add a sketch; read its index | Insert variant, `script-conventions.md` |
| T11 Scripts and Add-ins | How must a script be packaged to run from Fusion's own dialog, and where does its `print()` output go? [judgement] | Josh adds one read-only check to the dialog and runs it; check its report file appears | P30 step 5; `fusion/README.md` |
| T12 Appearance API | On Josh's build, do `Appearance.color`, `roughness` and `colorTexture` exist and set? Do face and occurrence overrides work? Is an appearance change a timeline feature, and does `readOnly` refuse it? [F3-11][F3-12] | Scratch body; copy a library appearance; set colour, roughness and a texture; assign to body, then one face; read back; count the timeline | P36 steps 2, 5, 7 |
| T13 Local render | Does `startLocalRender` write a PNG on the Mac under Personal? How long at 1600 × 1000, quality 75? Is the scene captured at queue time (two renders queued with different appearances)? [F3-6][F3-9] | Queue two renders with a colour change between them; check both files in a later call | P36 step 8 |
| T14 In-canvas across calls | Can one call `start` an advanced in-canvas render and a later call `saveImage` it? [F3-7][F3-15] | Start; wait; read `iterations`; save; stop | P36 step 9 |
| T15 Texture mapping | Does a grain `colorTexture` map sensibly on the carved top, and can its scale and rotation be set by script? [F3-12] | Apply a grid image as the texture; take a plan view and a raking view | P36 step 6 |

Done when: every row has a dated result in A3, and each step in the "Updates" column carries the tested answer. T12–T15 serve only the finish previews, so they may wait until P36 (agreed with Josh, 13 Dec 2026).
