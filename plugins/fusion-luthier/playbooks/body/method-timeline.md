# The body: method and timeline

How the body is built in Autodesk Fusion, and in what order. Each stage is one script, run through the working loop (P3, `playbooks/fusion/working-loop.md`). P1 uses this file to start a new guitar. The rebuild uses it stage by stage, starting at step 0 [D-018]: `<project>/STATUS.md` says which stage is next.

The detail for each stage lives beside it:
- the dome, crease and edges (stages S6–S10): `dome-crease-edges.md`;
- routes, holes and the back (S11–S15): `routes-holes.md`;
- the checks: `checks.md`.

Script mechanics (template, units, naming, the reference-stability rules, editing in place) are in `playbooks/fusion/script-conventions.md`. This file doesn't repeat them.

## Frames

- **Design frame** (`<project>/design/outline/design.json` and the research files): millimetres; x = 0 on the strings, bass side negative; y = 0 at the theoretical scale point (not the saddles; the studs sit at `stud_y`); the neck toward −y [C2-S5].
- **Fusion frame:** Z up; the neck toward +Y; the back of the body at Z = 0, `Top of blank` at Z = `t_blank`. Fusion Y = −design y, so a design direction θ becomes −θ [E1-T18]. The two frames are mirror images, so work out normals and "outward" in the Fusion frame, never in design coordinates [judgement].
- After every transfer between frames, check the signs on one known point [E1-T18].

## The method

Outline sketch → blank (outline plus the floor under the neck) → one coarse sculpted Form → Split Body → numeric crease, scoop and round-overs → routes cut down from a flat datum → holes → checks → export.
- Jeff Strater, a Fusion architect at Autodesk, built his parametric sculpted guitar this way. Edit the outline or the Form, and everything downstream recomputes [B1·1, B1·3].
- Rhino's surfacing experts model a carved top the same way: one oversized, low-point surface trimmed by the outline, with sharp features cut separately [D2·5].
- Strater's cutting choices (flat finishing bit, tabs, flip) are the shop's call, not targets [D2-A13, D-009].

**Build it top-down** (skeleton modelling). Parameters, datum planes and layout sketches sit at the root. Bodies sit in components that reference only that root layout, never each other [E3·4, E3·18]. Take references in the stability order in `script-conventions.md`: origin geometry first, faces and edges last, fillets and the carved top never [E3·3 p.20].

## Timeline

| Stage | Group | What | Component | Who |
|---|---|---|---|---|
| S0 | Documents | reference saved, names, new design saved, first-session tests | — | Josh, with Claude |
| S1 | Parameters | the rows marked Fusion "yes" in `<project>/design/parameters.md` | root | Claude |
| S2 | Components | `Body`, `Neck`, `Cover`, `Checks`, `HW_trem`, `HW_pu_neck`, `HW_pu_bridge`, `HW_controls`, `HW_jack` | root | Claude |
| S3 | Datums | `Back`, `Top of blank`, `Centreline` | root | Claude |
| S4 | Layout | the `LAYOUT_` sketches | root | Claude |
| S5 | Blank | outline plus floor, extruded `t_blank` | Body | Claude |
| S6 | Dome | one coarse Form | Body | Claude sets up and roughs it in from Josh's description; Josh judges it in 3D [D-108] |
| S7 | Split | Split Body by the Form; Remove the offcut | Body | Claude |
| S8 | Crease | crease and scoop tool, cut, fade fillet | Body | Claude |
| S9 | Back contours | back edge round; a belly or forearm cut if one is added (none planned) | Body | Claude |
| S10 | Round-over | top perimeter fillet, one feature per radius | Body | Claude; Josh judges |
| S11 | Top routes | neck pocket, pickup routes, wire wells, plate seat, trem slot, arm notch | Body | Claude |
| S12 | Back routes | cavity ledge and cavity, toggle relief, block pocket, spring cavity | Body | Claude |
| S13 | Holes | pots, toggle, stud inserts, neck screws and ferrules, lug holes; by-hand holes modelled and marked | Body | Claude |
| S14 | Cover | rear cover from the ledge sketch | Cover | Claude |
| S15 | Dummies | hardware for fit only, with travel states | `HW_*` | Claude |

Export is P18 (`playbooks/shop/export-package.md`). Stock, pins and flip geometry are P28, pinned until Josh opens it (OPEN-04).

**Why this order:**
- Fillets go late, one feature per radius, big before small, concave before convex [B1·7].
- The round-over comes before the routes, so the neck pocket trims the fillet cleanly instead of the fillet running round a pocket corner [judgement, on B1·7].
- The structure comes first. Restructuring components later is itself a timeline feature, and it's blocked while the timeline is rolled back [E3·3 pp.7–10].

## P34. Build or rebuild the body, stage by stage

**When:** "build the body", "rebuild it in Fusion", "start the rebuild"; a new guitar's build (P1 step 13).
**Reads:** `<project>/STATUS.md` (the next stage); `<project>/design/parameters.md`; `playbooks/fusion/working-loop.md` and `script-conventions.md`; for step 0, `playbooks/fusion/recovery.md` (first-session tests) and `save-export.md` (T5); OPEN-20.

Each stage from S1 on is one script, `fusion/scripts/sNN_<stage>.py`, run through P3 and wrapped in a timeline group named for the stage. A one-feature stage (S5) stays ungrouped, with the stage's name on the feature: Fusion needs two features for a group [tested 2026-12-13, A3]. P3 runs the flex test after each stage; the table further down says what each stage flexes.

0. **S0, the documents, before any writing script.** Saving, closing and exporting need Josh's say-so [D-008]. With it, Claude can do them through the MCP: create a project, create a design, save it under a name and folder, close a scratch design without saving [tested 2026-12-13, A3]. First check `app.isOffLine`: an offline Fusion can't create projects or save to the cloud, and a restart clears a stuck offline state (A3).
   1. **Keep the old design as a reference.** Ask Josh to save the open "Untitled" design under a name of his choosing that isn't `fusion_doc` (for example "offset-fly ref 2026-12-12"). It stays a reference until the new design matches it [D-018].
      Done when: the state check lists it as saved under that name, and `<project>/STATUS.md`'s Fusion state names it.
   2. **Names.** Raise OPEN-20: Josh picks `fusion_project` and `fusion_doc`, and the version-description form. Record them through P33 in `<project>/design/parameters.md`.
      Done when: neither row says "not set", and neither name is "Untitled".
   3. **The new design.** Create the project `fusion_project` if it's new (`hub.dataProjects.add`), then a new design (`app.documents.add`), check it's parametric, Hybrid and in mm (the new-design default [E3·9]), and save it there as `fusion_doc` (P31 step 3). Run first-session test T5 at this save (`save-export.md`).
      Done when: the state check shows the active document saved (`isSaved` true) and named `fusion_doc`, and T5 has a dated result in `research/A3-live-checks.md`.
   4. **First-session tests, in a separate scratch design.** Create a new design by script and leave it unsaved. Run the other tests there (`recovery.md`); each test script refuses to run in a saved document, so it can't touch the reference or `fusion_doc`. Afterwards close the scratch design without saving (`fusion_mcp_execute` `document` `close`, with Josh's OK).
      Done when: each test has a dated result in A3, and the scratch design is closed.
   5. **The guard.** Every writing script carries the document guard from `script-conventions.md`: it refuses to write unless the active document is saved and named `fusion_doc`. "Untitled" never passes [D-018].
      Done when: the template in `fusion/scripts/` (or the first stage script) has the guard, and a dry run in the scratch design is refused.
1. **S1, parameters.** Upsert the rows marked Fusion "yes" in `<project>/design/parameters.md`, and only those: rows that are open, ranges, lists or records stay out (that file's "Fusion column" rule). Give each its unit and a comment, `src: <source>; status: decision|drawing|measured|estimate|research`, so Josh sees the status in Change Parameters [A2·3, D-022] ("research" for a value from a finding or a book). `fusion/scripts/s01_parameters.py` does this by reading `parameters.md` at run time, so it can be rerun after any P33 or P17 change. Derive secondary values by expression; put no literal numbers in features [E3·1].
   Done when: the state report lists every "yes" row with a matching value, and no other user parameter except a placeholder Josh approved (marked `status: placeholder`).
2. **S2, components, before any geometry.** The design is a Hybrid design, the new-design default [E3·9]. Create the components in the table, `Neck` included, even though the neck is modelled later (P21), and make every body inside one [E3·21, E3·3 pp.7–10].
   Done when: the components exist and the root holds no bodies.
3. **S3, datums at the root,** built only from origin geometry [E3·3 p.20, B2·12]:
   - `Back` is the XY plane;
   - `Top of blank` is the XY plane offset by `t_blank`, never an offset from the blank's top face;
   - `Centreline` is an axis on the strings.

   Done when: `Top of blank`'s definition names the XY plane and `t_blank`.
4. **S4, layout sketches at the root,** small and single-purpose [E3·1]:
   - `LAYOUT_centre_scale`: centreline, scale point, stud line at `stud_y`;
   - `LAYOUT_outline`: the outline and floor (next section);
   - `LAYOUT_neck_joint`: the pocket and heel outline, from the heel end at `heel_end_y` out to the NiteFly arc, sized by `pocket_w` and `pocket_r` (`pocket_clr` joins once OPEN-05 #9 is settled). The pocket cut and the Neck's heel both use it; neither component projects the other [E3·4, D-034];
   - `LAYOUT_neck_side` and `LAYOUT_neck_plan`: the neck's side and plan layouts, drawn at P21 (`playbooks/neck/model.md`, steps 4–5). They sit at the root with the rest, and take the heel only from `LAYOUT_neck_joint`;
   - `LAYOUT_pickups`, `LAYOUT_controls` (pots, toggle, side jack, strap buttons) and `LAYOUT_trem`;
   - `LAYOUT_crease` (`dome-crease-edges.md`).

   Constrain each sketch fully, with lines and true arcs, not polylines [E3·1, B2-D4b]. Dimension angles from the centreline: "0°" means parallel to the strings [E1-T12, D-053].
   Done when: every layout sketch is fully constrained (black), or each free entity is named in the log with the reason.
5. **S5, the blank.** In `Body`, extrude the one closed profile of `LAYOUT_outline` from `Back` by `t_blank`. Name it "Body blank".
   `fusion/scripts/s05_blank.py` does this and the probes. Then step 5 of the outline section below: the comb picture (`fusion/checks/comb_shot.py`) and the exact radii (`fusion/checks/edge_radii.py`) [tested 2026-12-13, A3].
   Done when: `Body` holds one solid, and ray probes at Fusion X 0, Y 230 and Y 240 hit it (the floor ends near Y = −`tongue_tip_y`, so don't probe past Y 245). The first Fusion model had no body there [E1-M5, tested 2026-12-12]. And the comb picture is saved, labelled with the version.
6. **S6–S10:** follow `dome-crease-edges.md`.
   Done when: P5's checks pass after the round-over, and Josh says the top is right.
7. **S11–S15:** follow `routes-holes.md`.
   Done when: P14 passes, apart from rows that wait on measured parts (P17) or the shop's answers (P20), each listed in the report.

**Log:** after each stage, one line in `<project>/decisions/log/YYYY-MM.md`: stage, script, timeline count, health, flex result. Update `<project>/STATUS.md` with the next stage. Ask Josh whether to save a version (P31).

## Re-running stages after a method change

When the method for a built stage changes (on 14 Dec, the fitted outline became an exact copy, D-104), rebuild the stage from the scripts rather than patch it by hand [tested 2026-12-14, A3]:
1. **Only script-built work may go.** Everything from that stage to the end of the timeline must be stages the scripts made. `fusion/scripts/reset_from.py` refuses a Form, and anything else Josh made is never deleted [A1·17]. So once S6 exists, an outline change goes through P7 in place (`s04_outline_sync.py`), never a rebuild.
   Done when: the timeline from the stage on holds only script-built groups and features.
2. **Prove nothing is lost:** the design is saved with nothing unsaved, or a fresh state report matches the last version's snapshot in everything but `modified` (a rolled-back test leaves that flag set). Only then set `reset_from.py`'s `SAME_AS_SAVED`.
   Done when: the comparison is printed, or the design is saved.
3. **Delete from the stage on, with Josh's OK:** say in one line what will be deleted and rebuilt (as P29 step 10 asks before deleting features), then run `reset_from.py` with `FROM` set to the stage's group.
   Done when: its report lists what it deleted, and the timeline ends before the stage.
4. **Rerun the stage scripts in order,** each through P3 with its checks and the flex test, and compare the numbers with the previous run's reports in `<project>/fusion/state/`.
   Done when: every rebuilt stage is healthy, and its numbers match or differ only where the method changed. Then ask Josh about a version (P31).

## The outline, as an exact copy of the drawing (stage S4)

Fusion holds the drawing's own curve, exactly, never a spline fitted through points [D-104 on offset-fly, tested 2026-12-14]. The fitted copy (43 named points, 13 Dec) sat within 0.8 mm of the drawing but rippled: 18 bends against the drawing's 10, corners down to 1.5 mm (A3). The drawing is already smooth; copy it.
1. **The master is `<project>/design/outline/design.json`:** the editor's named points (`landmarks`, `extra`), each with `x`, `y`, `dir` and `tension`, plus the floor apex (`hardware.neck`'s `tongue_apex_x`, `tongue_tip_y`) [D-030, D-034, D-107]. `tools/outline/hobby.py` turns them into the drawing: cubic pieces by Hobby's rule, the same as the outline editor, matching `body-profile.dxf` within 0.3 mm.
   Done when: `hobby.py` audits the curve: only the bends the design means (offset-fly: 8), outside corners at least `outline_min_r_out`, inside curves at least `outline_min_r_in` (D-106).
2. **Write it for Fusion:** `python3 tools/outline/hobby.py nurbs` writes `outline-nurbs.json`: one cubic NURBS curve, exact (each piece a span, knots tripled at the joins), in the Fusion frame (Y = −y), with the named spots.
   Done when: the file is newer than `design.json` (the stage scripts refuse a stale one).
3. **Build it:** `fusion/scripts/s04_layout.py` adds it to `LAYOUT_outline` as a fixed spline (`sketchFixedSplines.addByNurbsCurve`), plus fixed, named sketch points (attribute `fusion-luthier/name`) where other sketches start from the outline (the crease at `fit_14`).
   Done when: one closed profile, the spline fully constrained, its bends and tightest radius as the audit's, and the named points on the curve within 0.05 mm.
4. **Edit it in place** (P7): change `design.json`, regenerate, then `fusion/scripts/s04_outline_sync.py` (`replaceGeometry` keeps the spline's identity).
5. **Show curvature combs.** No comb may flip sign, except at the horn tips and other intended corners [E1-M1, E1-M14]. Combs need solid edges, so take the comb picture on the blank's top edge at S5 (`fusion/checks/comb_shot.py`: density 100, scale 2; it rolls itself back). Judge bends from Fusion's exact curvature (`fusion/checks/edge_radii.py`), compared with the drawing spot by spot (`tools/outline_fit/drawing_ref.py`), never on a coarse resample: `tools/outline_fit/bends.py`'s ±6 mm count hid ripples a few mm long [tested 2026-12-13, A3]. Small steps in the comb at the drawing's points are where one piece meets the next (the editor's curve keeps direction, not bend, across a point); they aren't bends.
   Done when: every Fusion bend has a drawing bend within 10 mm, no spot is tighter than the drawing's, and a comb picture of the blank's top edge is saved, labelled with the version (S5).

## What each stage flexes

P3 runs the flex test (`working-loop.md`) after each stage, on the parameters that carry `flex_min` and `flex_max` in `<project>/design/parameters.md` [E3·4]. E3's starting list is below. Claude sets the ranges from the design file (how far each value might plausibly move), unless the project's decisions give them to the owner; in offset-fly, D-103. A parameter with no Fusion value yet (`pocket_d`, the round-over radii) is flexed once it has one.

| After stage | Flex these |
|---|---|
| S3–S5 | `t_blank` |
| S6–S7 | `t_blank` (the Split must still cross everywhere). The Form doesn't follow `t_blank`: report the crest against it, since below the crest's height the dome sits above the blank there and the top goes flat [tested 2026-12-14, A3] |
| S8 | the crease and scoop parameters, about ±30% (`crease_tilt`, `scoop_r`, `crease_r`, fade radii) |
| S9–S10 | `edge_r_back`, `edge_r_top` |
| S11 | `pocket_d`, `pu_d_neck`, `pu_d_bridge` |
| S12–S13 | `cav_d`, `toggle_relief_d` |

A flexed `pocket_d` range is a robustness test, not a choice of depth. The depth waits on OPEN-01, deferred until the rebuild models the pocket.

Flex by rollback: one script sets a value, recomputes, measures, then raises on purpose, and Fusion restores everything exactly, a Form in edit mode included [tested 2026-12-13, T2 and T9]. The flex test's steps are in `working-loop.md`.

## Never do (body)

General scripting don'ts are in `script-conventions.md`. For the body:
- Never re-run the outline's create script, or delete and redraw the outline spline. Swap the curve in place (P7, `s04_outline_sync.py`). The one exception is rebuilding script-built stages before the Form exists ("Re-running stages after a method change"). Fusion tags each side face with its sketch curve's ID, so a redrawn curve loses every downstream reference, the round-overs first [E3·3 pp.17–19].
- Never build the blank from the visible outline alone. The profile is outline plus floor [E1-T11, D-034].
- Never fit the Form to scan or height-map data, add cage points to chase a shape, or make a T-spline crease [B1-N1, B1-N2, E1-T38, D-039].
- Never measure a route depth from the carve ("To object"). Cut down from the flat datum [B2-N1].
- Never port old tool values unchecked. `hardware.py`'s trem routes are generic Fender sizes, and its `angle_deg` tilts the pocket floor the wrong way. An open clash in a check report is a blocker: log it before building on it [E1-M12, C2-Q5, D-033].
- Never send 3D curves in a DXF (drawing exchange format): SCM's Maestro software drops them. Never treat Strater's cutting numbers as targets [D2-A13].
- Never change a settled input (outline, hardware, layout) to make a check pass. Ask Josh, with the trade-off [E1-T28].
