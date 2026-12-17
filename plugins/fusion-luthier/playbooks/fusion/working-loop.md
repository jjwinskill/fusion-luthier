# The working loop (P3) and coaching Josh (P4)

How Claude changes the Fusion design, and how it coaches Josh through work he does by hand. The read-only **state check** and **snapshot** below are what P0 (`playbooks/session.md`) uses to see where the model stands. Set-up is in `setup.md`, script rules in `script-conventions.md`, inspection recipes in `inspection.md`.

## Who does what

Acronyms here: MCP (Model Context Protocol, the link Claude uses to drive Fusion), CNC (computer numerical control), GUI (graphical user interface).

| Claude (scripts) | Josh (the Fusion window) |
|---|---|
| User parameters, datums and layout sketches from our data: outline, routes, crease line, hardware footprints | Shaping the dome in the Form workspace (push and pull) |
| Extrudes, cuts, sweeps, lofts, splits, fillets, hardware dummies | Judging the look: raking light, Zebra, the Fly photo beside it |
| Setting up the Form cage: a plane at the right size and face count | Saying when a stage is right |
| Checks: health, thickness, weight, clearances, Zebra set-up | Approving saves, versions, exports, and anything sent to the shop |
| Exports, when Josh says so | Anything done in a dialog, coached by Claude (P4) |

**Why this split:**
- Eleven code-built carve drafts didn't converge, and a dense 352-point Form cage fitted to draft 11 copied every flaw of its source [E1-T38]. Josh: "I wanted you to follow the idea, not transcribe it" [E1-T26].
- Freeform shaping by eye is what the Form workspace is for. Jeff Strater, a Fusion developer, shaped his guitar's Form by push and pull [B1·3].
- Production works the same way: CNC files for carved tops often come from hand-made masters. Gibson scanned a hand-carved Les Paul top [D1·4] [D1-A2].

## Ground rules

- **Fusion is Josh's.** Save, close or export only when he says so [A0-07]. When unsure, ask.
- **Look before writing.** Never write from memory of what the design "should" contain. Josh may have edited it by hand [A1·17].
- **No writing while a dialog is open.** The server refuses a normal script then [A0]. Look with read-only scripts, and ask Josh to close the dialog when a write is due.
- **An edit mode left open (Edit Form, a sketch) isn't a dialog.** Read it with `design.activeEditObject` (the timeline can't be read inside Edit Form). If Josh says he isn't editing, close it through the API, `FormFeature.cast(design.activeEditObject).finishEdit()`, and carry on; it marks the document modified [tested 2026-12-14, A3; rule 19].
- **Undo, don't patch forward.** A broken rebuild doesn't heal [A1·17].
- **One stage per script,** each a standalone file in `fusion/scripts/` (`fusion/README.md`).
- **Zero warnings.** A yellow warning means Fusion lost a reference and is using cached geometry. Fix it before the next step; never report it as "healthy enough" [E3·3 pp. 22–23].

## State check and snapshot

Run the state check at the start of any Fusion work (P0), before every writing script, and after Josh's hand edits. Everything in it is read-only.

1. Confirm the server answers and the right document is active. `fusion_mcp_read` `{"queryType": "document", "operation": "open"}` lists open documents with `isActive` and `isModified` [A0] [A0-09].
   - The active document must be `fusion_doc` (`<project>/design/parameters.md`), saved. "Untitled" never counts.
   - If `fusion_doc` says "not set", there's no rebuild document yet: say so, and route to P34 step 0 (`playbooks/body/method-timeline.md`). Read-only looks at the old reference design are fine meanwhile.
   - If another document is active, ask Josh to switch. If he agrees, Claude can find it with `{"queryType": "document", "operation": "search", "name": "<fusion_doc>"}` and open it with `fusion_mcp_execute` `document` `open` and its `fileId` [A0].
   Done when: the active document's name equals `fusion_doc` and it's saved, or you've routed to P34 step 0.
2. Run `fusion/checks/state_report.py` with `readOnly: true`. It reports:
   - the document name, and its saved and modified flags;
   - `designType` and the length units;
   - every timeline item: index, name, type, health, suppressed, group; and the marker position;
   - components and bodies (name, solid, visible, volume in cm³);
   - sketches, construction planes and user parameters (name, expression, value in mm, comment), with every `status: placeholder` parameter listed separately, so an unsettled value is never mistaken for a decision (`<project>/design/parameters.md`, the Fusion column).
   Done when: the report printed, and either no item is in error or warning, or the unhealthy ones are listed for P29.
3. Compare it with the snapshot `<project>/fusion/state/last.json`: timeline count, item names, the last group, the marker, parameter expressions and body volumes. Any difference Claude didn't make is Josh's hand edit. Describe it to him in a line or two, and never overwrite it [A1-E2][A1·17].
   Done when: every difference is accounted for, as Josh's edit or as a change already in `<project>/decisions/log/`.
4. After every accepted change, and before the session ends, write the report as the new snapshot: `<project>/fusion/state/last.json`.
   Done when: the snapshot's timeline count and parameter values match Fusion's.

`state_report.py` prints one JSON (JavaScript Object Notation) line with the fields above, plus the data file's name, its version number and Fusion's offline flag. Claude saves that line to `<project>/fusion/state/last.json` with its own file tools [judgement; extended 2026-12-13].

## P3. Any change Claude makes in Fusion

**When:** any request that ends in a write to the design: a parameter change, a new stage, an edit to a stage Claude owns. Also the change procedures in `body/` and `neck/` (P5–P13, P21), which hand their Fusion edits to this loop.
**Reads:** `<project>/STATUS.md`; the procedure that sent you here; `<project>/design/parameters.md`; `script-conventions.md`; the stage's script in `fusion/scripts/`.

1. Restate the change in one line: what moves, by how much, measured from what, and which part is the model and which the reference (`docs/working-with-josh.md`, rule 5, "restate before building"). If it would change a settled decision, stop and ask.
   Done when: Josh has said yes, or his request already named the change and its numbers.
2. Run the state check (above). Take a screenshot if the change is visual [A1·17].
   Done when: the state is accounted for, and `activeCommand` returns `null` or `isDefaultCommand: true`, so no dialog is open [A0].
3. Look up every API (application programming interface) call you haven't used in this design, with `apiDocumentation`, or `help()` and `dir()` in a read-only script. Testers warn against trusting remembered Fusion signatures [A1·16][A1·17]. Several calls were retired in 2025–26, among them `Sketch.saveAsDXF`, `Sketch.project` (use `project2`) and the fillet input's `addConstantRadiusEdgeSet` [A2·37][A2·45][A3].
   Done when: each new call's signature has been read in this session.
4. Write one stage as one script, `fusion/scripts/sNN_<stage>.py`, from the template in `script-conventions.md`. One stage is one logical step: "add the parameters", "cut the neck pocket", "sweep the crease tool". To change an existing stage, edit it in place ("Editing what's already there" in `script-conventions.md`). Never run a create script a second time [E3·3 pp. 17–19].
   Done when: the file exists, carries the template's guards, and every number in it is a parameter name or a string with units.
5. Run it with `fusion_mcp_execute` `script` (no `readOnly`). Read the inner result, not just the transport status: the server can return transport success with an inner `"success": false` [A1·16]. Keep every script under about 45 s: the call gives up at about 60 s while Fusion carries on and finishes the script [tested 2026-12-13, A3]. If a call times out, don't run it again; check with the state check.
   Done when: the script's final JSON report line is in the reply, or the state check shows what it did.
6. Verify, numbers first:
   - **health** of the whole timeline: zero errors and zero warnings, read feature by feature inside groups (a group's own state is always Unknown, and a collapsed group hides its features: `script-conventions.md`, `unhealthy()`) [tested 2026-12-13, A3]. Health errors don't raise, so a script can "succeed" with a broken feature downstream [A2·13][E3·3 p. 23];
   - **the numbers the stage was meant to produce:** depth, thickness, volume, clearance (`inspection.md`);
   - **a picture** from a fixed view, labelled (`inspection.md`). A picture alone hides a 2 mm mistake [A1·16].
   Done when: health is clean, and each target number is printed beside its target.
7. After a stage that adds features, run the flex test (below). A single parameter edit skips it.
   Done when: the flex test passes, or its failures are fixed.
8. Keep or undo. If it's wrong, undo with `fusion_mcp_update` `undo`, then run the state check. One successful script is one undo step [tested 2026-12-13, A3]. Don't write a second script to "fix it back" [A1·17]. Don't put a parameter back by typing the old value; the model may not return to the same state [E3·4].
   Done when: the state check matches the expected new state, or the pre-change snapshot.
9. Before telling Josh a visual problem is fixed, run the fresh-eyes review (P16, `inspection.md`) [E1-C3][E1-T22].
   Done when: the reviewer's report is in and relayed, or the change wasn't a visual fix.
10. Snapshot and log. At a milestone (a stage finished, a check passed), ask Josh whether to make a version (P31).
    Done when: `<project>/fusion/state/last.json` is current and the log line is written.

**Log:** in `<project>/decisions/log/YYYY-MM.md`, one line per change: date, stage or change, parameters old → new, check results, script file, Fusion version label if one was made. In `<project>/STATUS.md`: last thing done, next.

## Flex test (after each new stage)

Test as you go: push each parameter you expect to change across its range while the stage is fresh [E3·4]. Onshape teaches the same practice [E3·18].

1. Read the flex list: the parameters in `<project>/design/parameters.md` that carry `flex_min` and `flex_max`. Claude sets the ranges, covering how far each value might plausibly move, and tells the owner only when a test finds a problem, unless the project's decisions give the ranges to the owner (offset-fly: D-103) [E3·4]. Skip a parameter that has no Fusion value yet.
   Done when: you have the list for the parameters this stage uses.
2. Record a baseline with the state check: health, body volumes, parameter values.
   Done when: the baseline is saved beside the snapshot as `<project>/fusion/state/flex_baseline.json`.
3. For each parameter, one script per end, `fusion/checks/flex_probe.py` with `PARAM` and `VALUE` set: set it to `flex_min`, run `design.computeAll()`, record the unhealthy features (looking inside groups: `script-conventions.md`) and the volumes, then raise on purpose. The failed script rolls everything back exactly, parameter and volumes included [tested 2026-12-13, T9]. Then the same at `flex_max`.
   Done when: each parameter has a min and a max result.
4. Run the state check against the baseline: same volumes, same health, same parameters.
   Done when: the state matches the baseline.
5. A feature that fails inside the range has a fragile reference. Fix it now with the reference rules in `script-conventions.md`, while the stage is fresh [E3·3 p. 20][E3·4].
   Done when: every listed parameter reaches both ends with zero errors and zero warnings.

## Long jobs (a build or check run that takes hours)

What the 15 Dec overnight build taught (S8–S13 rebuilt, checked and exported in one night) [tested 2026-12-15]:
- **Tell the owner first that Fusion's window freezes while a script runs.** He can't turn the model or click anything until it ends, and every later call, read-only included, queues behind it.
- **Check in with the owner at each milestone:** a stage built, a check passed or failed, before a save. Send the numbers and a picture, then carry on unless he redirects. Josh, 15 Dec: "Please check in with me along the way".
- **Confirm from the report files, with short checks.** The native MCP call gives up at about 60 s and the shell client (`fusion/lib/fusion_mcp.py`) at 600 s; Fusion finishes the script either way. Each stage script writes its report to `<project>/fusion/state/`: read that file, or run a short read-only state check, rather than sitting in a long wait or a polling loop. Never send a second call while one is still running.
- **Keep each probe light.** A big ray grid on the carved body held Fusion at about 80% CPU (central processing unit) for 20+ minutes (`script-conventions.md`). When Fusion stops answering, look for a macOS pop-up, then at Fusion's CPU use; on 15 Dec memory was not the cause (74% of 32 GB free), the probe was.
- **Budget the save:** a save recomputes the whole timeline (P31), about 30 minutes on a carved body with variable round-overs.
- **If it hangs for good,** P30's force-quit step.


## P4. Coach Josh through a dialog

**When:** "walk me through this", "what should I pull?"; any Edit Form; any check Josh runs by hand (Curvature Map, Accessibility, Draft, Minimum Radius: the API offers them, untested so far, A3 14 Dec); anything Josh does by hand in Fusion.
**Reads:** `inspection.md` (screenshots, the Form cage read); for the dome, `playbooks/body/dome-crease-edges.md`.

1. Ask Josh to open the command and make his selection.
   Done when: Josh says it's open.
2. Read it with `fusion_mcp_read` `{"queryType": "activeCommand"}`: the dialog's name and every input, selections with entity types, distances with their expressions [A0]. It is read-only and works mid-command.
   Done when: you can name the command, the selection count and each input value.
3. Look: screenshots from the fixed views (`inspection.md`). For a Form, read the cage in a read-only script and describe it in numbers ("the tail row is 3 mm higher than the bridge row").
   Done when: you have a picture and the numbers for the area being changed.
4. Say one move at a time: what to select, which way, how far, and why. For example: "select the second row from the tail, move it 3 mm down". Move rows and loops, not single points; single-point pulls make dimples [B1·9]. Keep moves small, and check the Split after a big pull: large pulls can break downstream features [B1·3] [B1-Ma1].
   Done when: Josh has made the move, or said no.
5. When Josh clicks OK, run the state check and the checks the calling procedure lists (for the dome, P5).
   Done when: the checks are reported to Josh, numbers and a picture.

Claude can't write while the dialog is open, and that's on purpose: it never edits under Josh's cursor [A0].

**Pointing at things.** Josh selects the faces or edges and says "this". Claude reads `app.userInterface.activeSelections` in a read-only script and reports the count and entity types before relying on it. One tester advises caution with selection reads [A1·16]; a community server is built round this idea [A1·20].

**Log:** in `<project>/decisions/log/`, what Josh changed by hand and the check results, so the next state check can account for it.
