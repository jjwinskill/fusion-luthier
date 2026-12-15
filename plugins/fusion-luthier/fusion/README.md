# fusion/: the scripts that build and check the Fusion model

Everything Claude runs inside Autodesk Fusion lives here, as files, so the model can be rebuilt, reviewed or reused for the next guitar from this folder [A1·17][A1·18]. How to run a change is P3 (`playbooks/fusion/working-loop.md`); how to write a script is `playbooks/fusion/script-conventions.md`. The MCP (Model Context Protocol) server is set in `.mcp.json` at the repository root (P2, `playbooks/fusion/setup.md`).

## What lives where

| Folder | What's in it |
|---|---|
| `lib/` | `fusion_mcp.py`: the shell client for Fusion's MCP server (`read`, `shot`, `script`, `undo`). Use it when the native tools don't load (P30). Planned: `common.py`, the shared helpers (`mm()`, `V()`, parameter upsert, the health check, the report writer). Helpers are pasted into each script between `# --- common.py ---` marker lines, never imported. |
| `scripts/` | The build stages, `sNN_<stage>.py`, numbered in build order. Each makes one timeline group named `sNN <stage>`. A stage inserted later takes a letter (`s07a_belly_cut.py`). Empty until the rebuild starts. `_template.py` is the template from `script-conventions.md`, guards included: copy it for each stage. A one-feature stage is left ungrouped (Fusion needs two). `s06_dome.py` sets up the dome's Form (it refuses to run twice); `s06b_rough_in.py` replaces that unshaped Form with one built from a proposal's handle grid (`tools/dome/propose.py`; D-108, P5 "Rough in the dome by script"; trial mode first). Also: `s04_outline_sync.py` (swaps the exact outline in place from `outline-nurbs.json`, P7), `save_version.py` (P31: checks, saves with a description, writes the `.f3d`) and `reset_from.py` (deletes a script-built stage and everything after it, only when the design is saved, so the stage scripts can rebuild it). |
| `tests/` | Test scripts that need a file of their own: `t11_dialog_probe/` (T11, run from the Scripts and Add-ins dialog); `t16_exact_outline.py` (the exact outline and `replaceGeometry`, rolls itself back). The rest ran inline through the MCP; their results are in `research/A3-live-checks.md`. |
| `checks/` | Checks. `state_report.py`, the read-only state check P0 and P3 rely on (it can also save the snapshot). `flex_probe.py`, one end of the flex test: it changes a value, reports, then rolls itself back on purpose. `comb_shot.py`, the curvature-comb picture of the blank's top edge (rolls itself back). `edge_radii.py`, the blank edge's exact bends and tightest radii (read-only). `outline_dense.py`, a dense sample of the outline for close-up pictures (`tools/outline_fit/corner_sheet.py`; the file is git-ignored). `top_grid.py`, the top's heights on a grid and round the edge (read-only; `tools/dome/contour_sheet.py` draws them as a true-scale contour map). `layout_dump.py`, the layout sketches as points for `tools/outline/layout_sheet.py` (read-only; works while a Form is open). `shots.py`, the fixed views (plan, side, raking, raking with Zebra both ways); before S7 it can split the blank with the Form for the pictures, and it always rolls itself back. Planned: thickness probes under routes, weight and clearance checks. `checks/reports/` holds the P14 check reports. |
| `state/` | What the checks and scripts write: `last.json` (the snapshot P0 compares against), `sNN.json` (each stage's report), thickness grids, `flex_baseline.json`, and `versions/M<nn>/` (the snapshot taken at each Fusion version, P31). |
| `shots/` | Fixed-view images and drawn sheets, named `<date>_<stage>_<topic>_<view>.png` (the version goes in the caption; `playbooks/fusion/inspection.md`), and `review/<date>_<topic>/`, the frozen A/B packs for fresh-eyes reviews (P16). |
| `variants/` | Parameter sets for trying a part or a value side by side, `<name>.json`, listing only the parameters that differ from the saved version (P11; Configurations can't be authored on Personal). |

## The standalone rule

Every build stage is **one standalone script that runs both ways**:
1. through the MCP server: `fusion_mcp_execute` `script` with the file's text, or `python3 fusion/lib/fusion_mcp.py script fusion/scripts/sNN_<stage>.py`;
2. from Fusion's own Scripts and Add-ins dialog, run by Josh, if the server is unavailable (P30, `playbooks/fusion/recovery.md`).

So every script in `scripts/` and `checks/`:
- has a top-level `def run(_context: str):` and reports through `print()` [A0];
- imports only `adsk`, the Python standard library and nothing from this repository; Fusion's Python 3.14 has no numpy [A3];
- carries its own guards: the active document saved and named `fusion_doc` (never "Untitled"; P34 step 0), a parametric design, the timeline marker at the end, a healthy timeline (the template in `script-conventions.md`). First-session test scripts use the opposite guard: unsaved scratch designs only;
- prints one JSON (JavaScript Object Notation) report line and writes the same report to `state/`, so a run from the dialog can be read back [A1-D9] (read-only scripts may write files [tested 2026-12-13, T3]);
- never opens a dialog and never swallows an exception [A0];
- takes every design value from the user parameters, by name, never a literal (`<project>/design/parameters.md`).

**Packaging for the dialog** [tested 2026-12-13, T11]: a folder holding `<name>.py` and `<name>.manifest`, copied from `tests/t11_dialog_probe/` (Fusion's own template: `"autodeskProduct": "Fusion", "type": "script"`). Josh adds the folder once (UTILITIES tab > Scripts and Add-Ins, or Shift+S; "+", "Script or add-in from device"), then runs it from the list. Claude can open the dialog by script (`ScriptsManagerCommand`). A dialog run shows nothing: `print()` output goes nowhere Josh can see, so the script must write its report to a file, and Claude reads that.

Run a create stage **once** per design. To change a stage that has features after it, edit it in place; don't run its script again (below, and `script-conventions.md`, "Editing what's already there").

## History: `archive/fusion-scripts-v1/`

The scripts from the night of 12 Dec built a first probe model in an unsaved "Untitled" design. Keep them for their lessons; don't run them, and take outline data from `<project>/design/outline/`, not from them.

- **`s01_outline.py` breaks things if run again.**
  - It opens a **new document** every time it runs (`app.documents.add`), so it can't update an existing model at all.
  - Adapted to redraw the outline inside the existing design, it would break the model. Fusion tags each side face of the blank with the ID of the sketch curve that made it. A new spline has a new ID, so every downstream reference to those faces (the round-over fillets, anything projected from the side) is lost, even though the new curve looks identical [E3·3 pp. 15–19].
  - Its outline is one closed fitted spline through 290 points, which nobody can drag by hand [E1-T01].
  - It returns its summary instead of printing it, so the server probably reports nothing back [judgement, from A0].
  The outline changes by swapping the existing fixed spline's curve in place (P7, `playbooks/body/changes.md`; `s04_outline_sync.py`).
- **All v1 scripts** build in the root component, with no document or timeline guards, no parameters (the blank is the literal "44 mm"), no timeline groups, and routes as polylines [E1-T40].
- **`s02_blank_layout.py`** carries generic Fender vibrato sizes from the old editor: a 57 mm block pocket against the Gotoh's 64 mm block [E1-T41].
- **`s03a_plane_tsm.py`, `s03b_carve_form.py`** hand-write TSM (T-spline mesh) text. Use `createPlaneInput` and `addByShapeInput` instead [tested 2026-12-12].
- **`s04_carve_form_creased.py`** fits a dense 352-point cage to draft 11, the approach Josh rejected [E1-T38]. It also takes features out with `deleteMe()` rather than a Remove feature [A2-Q8h], and re-finds the blank as "the first solid" after deleting the Split.
- `carve_v11.tsm` and `plane_15x21.tsm` are the TSM files the s03 scripts used.
