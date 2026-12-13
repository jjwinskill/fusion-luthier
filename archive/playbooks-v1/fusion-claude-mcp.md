# Playbook: Claude + Autodesk Fusion through Fusion's MCP server

For the offset fly, and for any later Fusion project. Draft of 12 Dec 2026, for Josh to review (grill pending).

**What this covers:** setting up the connection, the tools, and the loop Claude follows to change a Fusion design safely. It also covers how the work splits between Claude and Josh, script conventions, inspection and screenshots, saving and exports, and the traps we already hit.

**Sources:** numbers in brackets point to the list at the end. The research behind it is in `playbooks/research/`: A0 (the server's own tool list), A1 (MCP servers), A2 (API patterns), A3 (live checks on Josh's Fusion). Lines marked **(tested)** were run on Josh's Mac, Fusion 2707.1.23, Personal licence.

---

## 1. What it is

MCP (Model Context Protocol) is the open protocol Claude uses to call tools on a server. Autodesk ships an official MCP server inside the Fusion desktop app [1][2]. While Fusion is open, it listens on your own machine and lets Claude:

- read the design (screenshots, documents, the dialog you have open, the API (application programming interface) reference);
- run Fusion API scripts (Python) inside the live design;
- undo and redo.

It runs locally, with no sign-in. Fusion and the scripts stay on the Mac [2][7]. What Claude reads back (script output, screenshots, document names) goes into the Claude conversation like any other chat content.

**What it's good at:** precise, numeric, repeatable work. That means parameters, sketches built from data, extrudes and cuts, sweeps, fillets, checks and exports. Users report that prismatic, dimensioned parts work well, and that organic or freeform shapes made from prompts come back wrong [16][17][18][25][28]. So the sculpted dome is Josh's job, by eye in the Form workspace, with Claude coaching (section 5).

---

## 2. Set up (once)

### 2.1 In Fusion

1. Preferences > General > API > tick **"Fusion MCP Server (runs locally on this device)"**, then click **Apply**, then OK. A user reports that the setting is lost without Apply [14][15].
2. It serves `http://127.0.0.1:27182/mcp` (Streamable HTTP, hypertext transfer protocol). The port can be changed in the same panel; clients must match [1]. **(tested)**
3. Open a design before connecting. Commands fail with no design open, and screenshots fail in the Home tab [3]. **(tested)**
4. When you're not using it, untick the box. The port has no authentication, so any program on the Mac can drive Fusion while it's on (my inference from [2]).

### 2.2 Claude Code (what we use)

Autodesk documents Claude Desktop, Cursor and VS Code (Visual Studio Code). For Claude Code it says to use the same URL with the client's own MCP set-up [1]. Two independent users run it this way [17][18]:

```bash
claude mcp add --transport http --scope user fusion http://127.0.0.1:27182/mcp
```

- Order: start Fusion, open the design, then start the Claude Code session. MCP tools load when a session starts [10][18].
- Check with `/mcp` or `claude mcp list` [10].
- Don't use `--web` or a claude.ai custom connector. Those connect from Anthropic's servers, which can't reach your localhost [10][13].
- **Until it's added**, Claude talks to the server from the shell with `runs/2026-10-25-offset-fly/drawings/fusion/fusion_mcp.py` (read, shot, script, undo). That's how every call on 12 Dec was made **(tested)**. Native tools are better: screenshots show inline, and calls are logged as tool calls.

### 2.3 Claude Desktop (chat app)

Settings > Connectors > Browse > "Autodesk Fusion" from the connector directory, no URL needed [1][8]. It's a local desktop extension that proxies to the same port [9]. It works only in the Desktop app's chat, not in Claude Code or claude.ai.

### 2.4 Licence notes

- **It works on the free Personal licence today (tested):** the licensing read says "Personal", isHobbyist.
- **Risk:** Autodesk's launch post says the MCP server is "available to Fusion subscribers" [7]. On 28 Jan 2027 Personal becomes the free "Starter" plan, which keeps Personal's capabilities with "limited AI capacity" [31]. No source says whether Starter keeps the MCP server. If it goes, the fallback is the same Python scripts, run by Josh from Fusion's Scripts and Add-ins dialog.
- **Personal limits that matter here:** non-commercial use, 10 active editable documents, STEP and STL export allowed, DXF only from sketches, IGES and 3D DXF probably paid-only [B2 2–4].

---

## 3. The tools

The server's own list, read on 12 Dec (full text in `research/A0-fusion-mcp-tools-list.md`) **(tested)**:

| Tool | What it does | Use it? |
|---|---|---|
| `fusion_mcp_read` | `queryType`: `licensing`, `projects`, `document` (search / open / recent), `apiDocumentation`, `screenshot`, `activeCommand` | Yes, freely: it changes nothing |
| `fusion_mcp_execute` | `featureType`: `script` (Python or TypeScript in the live design), `document` (open / close / save), `purchase`, `editImage`, `generatePowerpoint`, `powerpointSchema`, `previewImage` | `script`: yes. `document`: only when Josh says so. The rest: no |
| `fusion_mcp_update` | `undo`, `redo` (returns `canUndo` / `canRedo`; refuses during an interactive command) | Yes |
| `fusion_mcp_electronics_read` | PCB (printed circuit board) and schematic data | Not for us |

**Never call:**
- `purchase`: it opens Fusion's Purchase Manager. On Personal, buying Flex tokens moves you to the commercial version [A0][30].
- `editImage` / `generatePowerpoint`: AI image and slide-deck features that spend a monthly allowance [A0].
- `document` `save` / `close` without Josh's say-so. The tool's own text: documents "should not be saved unless expressly instructed" [A0].

**The useful reads:**
- **`screenshot`:** `direction` = `current`, `top`, `bottom`, `front`, `back`, `left`, `right` or `iso-top-right` and the other three iso corners; width and height 32–4096 px [A0]. Changing the direction doesn't always frame the whole model, so fit the view first when it matters [16].
- **`activeCommand`:** the open dialog's name and every input value: distances with their expressions, selections with entity types, checkboxes, dropdowns, tables [A0]. This is the coaching tool (section 5).
- **`apiDocumentation`:** the API reference, straight from Fusion **(tested)**. It needs `searchPattern` (a regular expression) and `apiCategory` (`class`, `member`, `description` or `all`), plus an optional `filter`:
  ```json
  {"queryType": "apiDocumentation", "searchPattern": "^SplitBodyFeatures$", "apiCategory": "class"}
  {"queryType": "apiDocumentation", "searchPattern": "createInput", "apiCategory": "member", "filter": "adsk.fusion.SplitBodyFeatures"}
  ```
  It returns about five matches per query, so find the class first, then its member [16]. If it ever comes back empty, use `help(obj)` or `dir()` in a read-only script [17].

**`script` rules, from the tool's own description [A0]:**
- Python entry point `def run(_context: str):`. Output comes back only through `print()`, capped at 1 MiB combined [A0]. One user saw that cap behave as cumulative per Fusion session [17].
- `readOnly: true` is for scripts that only read. They may run while Josh has a dialog open; a normal script is refused then. The flag is enforced: a write raises "Cannot modify the design from a read-only context". `executeTextCommand` isn't covered by the enforcement, so a read-only script must not call it.
- **Don't catch exceptions inside `run`.** An exception is how the tool reports the failure and where it happened. A script that raises is rolled back **(tested: failed scripts roll back)**. Printing the traceback and then re-raising is fine; swallowing it is not.
- Use Python, not TypeScript, and don't switch languages to dodge an error.
- After every script, verify by reading back or by screenshot.

---

## 4. The working loop (every change)

Use this loop for every change Claude makes to the design. Each step is one tool call or a few.

1. **Look first (read-only).** Run the state script (section 7.1): document name and saved state, timeline items with health, marker position, bodies, user parameters. Take a screenshot if the change is visual. Never write from memory of what the design "should" contain: Josh may have edited it by hand.
2. **Look up the API** for any call you haven't used in this design (`apiDocumentation`, or `dir()` in a read-only script). Testers warn against trusting remembered Fusion signatures [16][17]. Several calls changed in 2025–26: `Sketch.saveAsDXF` and the fillet input's `addConstantRadiusEdgeSet` are retired [A2 37, 45–47].
3. **Write one stage as one script.** One stage is one logical step: "add the parameters", "cut the neck pocket", "sweep the crease tool". Use the template (section 6). The script checks the document and the timeline marker before it writes, names everything it makes, wraps its features in a named timeline group, and ends by printing a compact report.
4. **Verify, numbers first.** The report includes the timeline health. Health errors don't raise, so a script can "succeed" with a broken feature downstream [A2 12, 13]. Then read back the numbers the step was meant to produce (depth, thickness, volume), then a screenshot from a fixed direction. A picture alone hides a 2 mm mistake [16].
5. **Keep or undo.** If it's wrong, undo (`fusion_mcp_update`) rather than writing a second script to "fix it back". A broken rebuild doesn't heal [17]. How many undo steps one script makes is untested (section 12), so count with a read-only check after undoing.
6. **Log it.** Note what changed and why in `TODO.md` (decisions) and the run folder (scripts), as it happens.
7. **Checkpoint.** At milestones, ask Josh whether to save a version (section 9).

**Keep scripts in files:** `runs/2026-10-25-offset-fly/drawings/fusion/sNN_<stage>.py`, numbered in build order, so the whole model can be rebuilt or reviewed from the folder [17][18].

---

## 5. Who does what

| Claude (scripts) | Josh (Fusion window) |
|---|---|
| User parameters | Shaping the dome in the Form workspace (push and pull) |
| Sketches from our data: outline, routes, crease line, hardware footprints | Judging the look: raking light, Zebra, the Fly photo beside it |
| Extrudes, cuts, sweeps, lofts, split, fillets | Saying when a stage is right |
| Checks: thickness, weight, clearances, health, Zebra set-up | Approving saves, exports and anything sent to the shop |
| Exports: STEP, STL, DXF | |
| Setting up the Form cage (a plane at the right size and face count) | |

**Why this split:** eleven code-built carves didn't converge, and fitting a dense 352-point T-spline cage to draft 11 copied every flaw of the source. Josh: "follow the idea, not transcribe it". Freeform shaping by eye is what the Form workspace is for. Jeff Strater, a Fusion developer, shaped his guitar's Form by push and pull [B1 3].

**Coaching Josh through a dialog:**
1. Josh opens the command (for example Edit Form) and makes a selection.
2. Claude reads it with `activeCommand` (read-only, works mid-command): which entities are selected, and the current distance or angle with its expression.
3. Claude takes `screenshot` views and says what to move, by how much and why ("select the second row from the tail, move it 3 mm down"). Moves by rows and loops, not single points. Single-point pulls make dimples [B1].
4. Josh clicks OK. Claude runs the state script and a check (Zebra screenshot, thickness probe).
5. Claude can't write while the dialog is open, and that's on purpose: it never edits under Josh's cursor.

**Telling Claude what you mean in the model:** select the faces or edges, then say "this". Claude reads `ui.activeSelections` in a read-only script. One tester advises caution with selection reads [16]; the community server frankhommers/autodesk-fusion-mcp is built round this idea [20].

---

## 6. Script conventions

### 6.1 Template for a writing script

```python
import adsk.core, adsk.fusion, json

DOC_NAME = "Offset fly body"      # refuse to run in any other document
STAGE = "Stage 2: user parameters"
MM = 0.1                          # the API works in cm: 1 mm = 0.1 cm
def mm(v): return v * MM
def V(expr): return adsk.core.ValueInput.createByString(expr)   # "44 mm", "t_blank - 15.9 mm", a parameter name

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None:
        raise RuntimeError("no active design")
    if app.activeDocument.name != DOC_NAME:
        raise RuntimeError(f"wrong document: {app.activeDocument.name!r}")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType:
        raise RuntimeError("design is not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count:
        raise RuntimeError(f"timeline rolled back ({tl.markerPosition}/{tl.count}): roll to the end first")
    root = design.rootComponent
    start = tl.count

    # ... build this stage, naming everything ...

    if tl.count - 1 > start:
        g = tl.timelineGroups.add(start, tl.count - 1)
        g.name = STAGE
    bad = [(i, tl.item(i).name, tl.item(i).errorOrWarningMessage) for i in range(tl.count)
           if not tl.item(i).isGroup and tl.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState]
    print(json.dumps({"stage": STAGE, "items": [start, tl.count - 1], "unhealthy": bad}))
```

No try/except round the body: an exception reports the failure and triggers the rollback. While the document is still "Untitled", the name guard checks "Untitled"; switch it once Josh saves the file.

### 6.2 Units

- Every raw number given to geometry (`Point3D`, sketch points, ray origins, `createByReal`) is in **cm**, and angles in **radians** [A2 1, 3]. `createByReal(44)` means 44 cm.
- For anything that becomes a feature or parameter, use `ValueInput.createByString("44 mm")` or a parameter name. Then the units are explicit and the timeline stays editable [A2 1].
- Print every number back in mm.
- Export tolerances are in cm and radians even though Josh's display is mm [A2 41].
- In parameter expressions `pi` silently evaluates to 0 [17]. Use a number or `PI` after checking it.
- Josh's Fusion is Z-up. On a sketch on the XZ plane, sketch +Y is world −Z [17][18]. Use `sketch.modelToSketchSpace` rather than guessing.

### 6.3 Parameters

- Upsert by name: create the parameter if it's missing, otherwise set `.expression`. Setting it recomputes the design, so run the health check after [A2 3, 4].
- Names: lowercase, digits and underscores, starting with a letter (`t_blank`, `neck_pocket_d`). Avoid unit names such as `mm` or `in` [A2 5, 7].
- Every feature input that has a design meaning takes a parameter name or expression, not a literal. Then Josh can change it in Modify > Change Parameters and the model follows.

### 6.4 Naming and finding

- Name every body, sketch, plane, feature and group. Find them next time with `itemByName` (on `bRepBodies`, `sketches`, `constructionPlanes`, `features`, `formFeatures` and the other feature collections) **(tested: these exist)**.
- After an undo or a deleted Split, the original solid comes back as a different object. Re-find it by type and size, not by name (learned 12 Dec).
- For stable references across scripts, store `entityToken` and resolve it with `design.findEntityByToken`. It returns a list (a face that was split comes back as several pieces). Don't compare token strings [A2 8, 9].

### 6.5 Editing what's already there

| Situation | Do |
|---|---|
| Parameters | Upsert. Always safe |
| A stage Claude owns with nothing after it | Delete the stage's items and rebuild it |
| A stage with features after it | Edit in place: parameter expressions, sketch geometry, extents. Deleting it breaks everything downstream |
| Anything Josh made in the GUI (graphical user interface) | Never delete. Ask, or change it through parameters |

### 6.6 Things that bite

- **Cuts:** set `participantBodies` on every extrude, sweep or loft cut, so a cut never hits a hardware dummy or a reference body [A2 39].
- **Boundary Fill:** creating its input opens a transaction. Call `add` or `cancel()`; leaving it open can crash Fusion [A2 35].
- **Form edits:** pair `startEdit()` with `finishEdit()`. After API edits outside edit mode, call `updateBRep()` [A2 14]. The new T-spline editing tools (insert point or edge, subdivide, edit form) are on `formFeature.tSplineManager` (preview, November 2026) **(tested: present)**.
- **T-splines:** make planes with `TSplineBodies.createPlaneInput(origin, xDir, yDir, xSize, ySize)` + `addByShapeInput`, never hand-written TSM (T-spline mesh) text, which is a half-edge format. `TSplineVertex.move` rejects zero-length vectors. `vertex.edges` is a plain list. `TSplineEdge.isCreased` is settable. `vertex.smoothGeometry` gives the point on the smooth surface (learned 12 Dec).
- **No dialogs:** no `ui.messageBox`, `inputBox`, `selectEntity`, and don't open or end commands from a script. Nobody is there to click, and one user's Fusion exited after a script opened and then terminated an Extrude dialog [17].
- **Long jobs:** Claude Code gives up on an HTTP MCP call after 5 minutes of silence [10]. STEP export and interference checks can run longer while Fusion keeps working. Don't rerun; check with a read-only script [17][18]. Split long builds into stages.
- **Big sketches:** set `sketch.isComputeDeferred = True` while adding many curves, then back to False. In one test that took 25 s down to 2 s [A2 50].
- **No numpy:** Fusion's Python is 3.14 with no numpy **(tested)**. Do heavy maths outside Fusion and pass numbers in.
- **Script payload:** always include a top-level `def run(_context: str):`. One tester saw a payload without it re-run the previous script [16].
- **"Success" with a failure inside:** the server sometimes returns transport success with an inner `"success": false`. Read the JSON (JavaScript Object Notation) body, not just the status [16].

---

## 7. Inspection recipes (all read-only)

### 7.1 State

Print the document name and its saved and modified flags; `designType`; the timeline with each item's index, name, type, health and suppressed flag; the marker position; bodies (name, solid, visible); sketches; planes; user parameters (name and expression). Script: `runs/2026-10-25-offset-fly/drawings/fusion/state_report.py` (run it with `fusion_mcp.py script state_report.py --readonly`).

### 7.2 Thickness at a point

Use `rootComponent.findBRepUsingRay(origin, direction, BRepFaceEntityType, -1, False, hitPoints)`. Cast once from above and once from below, and subtract [A2 25]. Each face is reported once, at its first hit, and hidden bodies are skipped unless `visibleEntitiesOnly=False`. Run it on a grid (say every 20 mm) and print compact JSON, then compare it with our floors (40 mm at the bridge, 24 mm under the pocket floor, the bass horn root, the side-jack edge).

### 7.3 Weight

`body.getPhysicalProperties(adsk.fusion.CalculationAccuracy.HighCalculationAccuracy).volume` is in cm³. Weight in kg = volume × density in g/cm³ ÷ 1000, with alder at about 0.45 g/cm³ (450 kg/m³) [B2 23]. That avoids assigning materials by script. The enum names `Low`, `Medium`, `High` and `VeryHigh` exist **(tested)**.

### 7.4 Clearances

`app.measureManager.measureMinimumDistance(a, b)` returns `MeasureResults` with `.value` (cm), `.positionOne` and `.positionTwo` **(tested: names exist)**. Use it for wood between routes, bridge studs to the carve, and the cavity roof.

### 7.5 Surface quality

- Section and Zebra analyses can be created by script (`design.analyses`). They're display overlays, so add them, then take a screenshot [A2 28–31].
- Curvature Map, Accessibility, Draft and Minimum Radius analyses are GUI-only as far as we found. Josh runs those from the Inspect menu, and Claude reads the screenshot.

### 7.6 Form cage

Read `formFeature.tSplineBodies` read-only: vertex count, positions, `smoothGeometry`, creased edges. Use it to describe Josh's cage back to him in numbers ("the tail row is 3 mm higher than the bridge row").

---

## 8. Screenshots

- **Quick look:** the MCP `screenshot` with a direction. `top` for plan, `iso-top-right` for overall form.
- **Comparisons between versions:** a script with an explicit camera. A `Camera` is a copy: change `eye`, `target`, `upVector`, `cameraType` (`OrthographicCameraType` for plan and side), set `isSmoothTransition = False` and `isFitView`, then **assign it back** to `viewport.camera`. Then call `viewport.saveAsImageFile(path, w, h)` [A2 32, 33]. Avoid `viewOrientation` for repeatable images; the reference says it may not be consistent [A2 33]. Whether a camera change counts as a write under `readOnly` is untested.
- **Fixed views for this body:**
  - plan (orthographic, for overlay on the gold Fly photo trace);
  - side elevation from the bass side (the crease and waist);
  - a low raking three-quarter view (perspective, light across the top);
  - the same raking view with Zebra on.
- Same image size every time, saved to `drawings/fusion/shots/` with the stage name.
- Hide sketches, construction planes and hardware dummies before plan shots.
- Always pair a picture with numbers (section 7).

---

## 9. Saving, versions and exports

- **The design is unsaved today.** It's "Untitled" and has never been saved **(tested)**. A Fusion crash loses it. First step of the build: Josh saves it into a project folder (for example "Offset fly"), as "Offset fly body". Each later save is a version, which is the checkpoint to roll back to.
- Claude saves only when Josh asks, through `fusion_mcp_execute` `document` `save` [A0]. `doc.save()` inside a script is likely to fail, since saving isn't allowed during an open transaction [A2 48, 49].
- Personal allows 10 active editable documents, so keep experiments as versions of one document, not as copies.
- **Exports, by script** (each writes a file on the Mac, no save needed):
  - **STEP:** `design.exportManager.createSTEPExportOptions(path, body_or_component)`, then `execute` [A2 42, 44]. Check the `FILE_SCHEMA` line for AP214 or AP242 [B2 11].
  - **STL** (backup for the carve): `createSTLExportOptions(body, path)` with custom refinement: surface deviation about 0.005–0.01 mm (given in cm), normal deviation 2–5°, maximum edge 2–5 mm [B2 5, 6].
  - **DXF** (drawing exchange format): `createDXFSketchExportOptions(path, sketch)` with `isConstructionExported`, `isPointsExported` and `isProjectedGeometryExported` set False, and `units` in mm [A2 45–47]. Fusion may write degree-5 splines, which many CAM (computer-aided manufacturing) programs can't read, so check the entity types with ezdxf outside Fusion and convert to polylines and arcs if the shop needs them [B2 10].
- Send nothing to the shop without Josh's go-ahead.

---

## 10. Do's and don'ts (one page)

**Do**
- Start Fusion, open the design, then start Claude.
- Look before writing; look up the API before using a call.
- One stage per script, every number a parameter or a string with units, everything named, each stage in a timeline group.
- Check health, numbers and then a picture after every script.
- Undo, rather than patching forward.
- Let Josh sculpt; coach with `activeCommand` and screenshots.
- Save versions at milestones, with Josh's OK.
- Log decisions to `TODO.md` as they happen.

**Don't**
- Don't port fitted or scanned data into a dense Form cage. Follow the idea, not the data.
- Don't write while Josh has a dialog open (the server refuses anyway); use read-only scripts to look.
- Don't catch and swallow exceptions; don't open dialogs from scripts.
- Don't use `createByReal` for millimetres.
- Don't save, close, export to the shop or touch `purchase`, `editImage` or `generatePowerpoint` unasked.
- Don't trust a screenshot alone, or a "success" without the health check.

---

## 11. Lessons from this project (12 Dec)

- **Dense fitted Form cages fail.** 352 control points fitted to draft 11 (RMS, root mean square, error 0.22 mm) reproduced every crinkle. Fitting accuracy was the wrong goal.
- **Inverse-smoothing a cage from heights** rippled along the waist. Dead end.
- **Code-built height fields** (drafts 1–11) didn't converge on a smooth, cohesive top. CAD (computer-aided design) surfaces through a few drawn lines and a coarse cage are the right tool.
- **Re-find bodies by type** after deleting a Split.
- **The API reference is available in-session:** `apiDocumentation` works once given `searchPattern` and `apiCategory`.

---

## 12. First-session tests (need a writing script, so they wait for Josh's go-ahead)

Run these in the first build session, on a scratch sketch that gets undone:
1. **Undo steps:** is one successful script one undo step? Add two sketches, undo once, count the timeline. A2 found that plain scripts make one undo entry per change [A2 17], but the server may wrap each run.
2. **Rollback:** does a script that raises roll back everything, including a Form left in edit mode?
3. **Read-only limits:** does `readOnly` allow a camera change and `saveAsImageFile`?
4. **DXF splines:** export the outline sketch and check its entity types. SCM's Maestro imports only 2D DXF entities and drops 3D splines and 3D polylines, so every spline must come out planar (2D). Its degree also matters: if Fusion writes degree-5 splines that Maestro mishandles, convert them to arcs and polylines (see `fusion-guitar-bodies-necks.md` 1.12) [D2 §1].

Record the answers here and in `research/A3-live-checks.md`.

---

## Sources

Research files: A0 `research/A0-fusion-mcp-tools-list.md` (the server's own tool list, 12 Dec 2026); A2 `research/A2-fusion-api-patterns.md` (citations written [A2 n] refer to its source list); A3 `research/A3-live-checks.md`; B2 `research/B2-routes-structure-export.md` ([B2 n]); B1 `research/B1-carved-bodies.md` ([B1 n]).

1. Autodesk Help, "Connecting to the Autodesk Fusion MCP Server". https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html
2. Autodesk Help, "Autodesk Fusion MCP Server". https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html.html
3. Autodesk Help, Fusion MCP Server troubleshooting. https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_troubleshooting_html.html
7. Autodesk Platform Services blog, "Bringing Fusion onto Claude for Creative Work", 28 Apr 2026. https://aps.autodesk.com/blog/bringing-fusion-claude-creative-work
8. Claude connector directory, "Autodesk Fusion". https://claude.com/connectors/autodesk-fusion
9. Mirror of the directory bundle (manifest, index.js). https://github.com/yazdipour/ant.dir.gh.autodesk.fusion-mcp
10. Claude Code docs, "Connect Claude Code to tools via MCP". https://code.claude.com/docs/en/mcp
13. anthropics/claude-ai-mcp issue #208 (claude.ai connectors can't reach private addresses). https://github.com/anthropics/claude-ai-mcp/issues/208
14. Adom wiki, "Autodesk's Fusion MCP server". https://wiki.adom.inc/api/pages/adom/fusion-bridge/files/fusion-mcp-server.md
15. Adom wiki, "fusion-mcp-and-preferences". https://wiki.adom.inc/api/pages/adom/fusion-bridge-macos/files/skills/fusion-mcp-and-preferences/SKILL.md
16. MkGut/fusion-master-skill (README, references/fusion-mcp.md). https://github.com/MkGut/fusion-master-skill
17. cmorss/claude-fusion-mcp (docs/fusion-api-pitfalls.md, docs/workflow.md). https://github.com/cmorss/claude-fusion-mcp
18. hughminhphan/agentic-hardware-stack, skills/fusion-agentic-cad. https://github.com/hughminhphan/agentic-hardware-stack
20. frankhommers/autodesk-fusion-mcp. https://github.com/frankhommers/autodesk-fusion-mcp
25. Hackaday, "Ever Seen Claude Use Fusion 360?", 26 Jul 2026. https://hackaday.com/2026/07/26/ever-seen-claude-use-fusion-360/
28. adam.new, "Fusion MCP" (vendor page; read via search summary). https://adam.new/fusion-mcp
30. Autodesk Fusion Blog, "Changes to Autodesk Assistant in Fusion beginning October 6th" (read via search summary). https://www.autodesk.com/products/fusion-360/blog/changes-to-autodesk-assistant-in-autodesk-fusion-beginning-october-6th/
31. Autodesk Fusion Blog, "Introducing the New Autodesk Fusion Plans" (read via search summary). https://autodesk.com/products/fusion-360/blog/introducing-new-autodesk-fusion-plans-what-you-need-to-know

Numbering follows `research/A1-fusion-mcp-servers.md`, where the full list (35 sources) lives.
