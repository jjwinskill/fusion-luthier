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
| S6 | Dome | one coarse Form | Body | Claude sets up; Josh sculpts [D-007] |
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

## The outline, from named points (stage S4)

**Changing (D-104, 13 Dec 2026):** offset-fly now copies the drawing's own curve into Fusion exactly (its Bezier pieces, from `tools/outline/hobby.py`) instead of fitting a spline through named points, because the fitted copy rippled (A3). Steps 2–4 below describe the fitted method; they are rewritten once the exact copy has been built and tested. The bends check (step 5) stands.

Draw the outline once, from the named points in `<project>/design/outline/design.json` [D-030], and edit it in place after that [E1-M1, E3·3 pp.17–19].
- Don't use a dense fitted spline. The first Fusion outline (`archive/fusion-scripts-v1/s01_outline.py`) had 290 fit points, 5 mm apart, and nobody can move that by hand [E1-T01, E1-T14].
- Until Josh settles OPEN-13, `design.json` is the source of truth and Fusion follows it (P7).
- Use `design.json` for the outline, hardware positions and neck joint only. Its `carve` block belongs to the old editor (OPEN.md check C-3).

1. **Read the points:** the 13 named `landmarks`, plus the named `extra` points (4 today), each with `x`, `y`, `dir` (tangent direction, degrees) and `tension`.
   - Ring order is the outline editor's: `mouth_bass`, round the bass horn, down the bass side, the tail, up the treble side, round the treble horn, `mouth_treble`.
   - Each extra point goes in after the point its `after` field names. Where two follow the same point, keep their order in the `extra` list, which matches `outline_lock` [E1-M1].
   - Use `landmarks` and `extra`, not `outline_lock`: that's an older locked copy, and `check.json`'s `lock_moved` lists the points moved since.

   Done when: 17 points in ring order, each converted to the Fusion frame (Y = −y, direction −θ).
2. **Add the floor's apex:** one more point at (`tongue_apex_x`, `tongue_tip_y`), heading straight across. The floor under the neck is the NiteFly arc [D-034]. It carries both cutaway lines on under the neck, tangent to the outline at both mouths (`<project>/design/references/nitefly/README.md`), so the blank's profile is one closed, smooth curve.
   Done when: the apex replaces the editor's straight line across the neck mouth, giving 18 points.
3. **Sketch one closed fit-point spline through those points only.** Set each point's tangent from its `dir`. A point with a `dir_in` as well is a corner, and gets two tangents [E1-M1]. Then fix the points, so the sketch reads as fully constrained [E3·3 p.63].
   Done when: one closed spline with 18 fit points.
4. **Compare it with `<project>/design/outline/body-profile.dxf`** (outline plus floor, as the editor drew it).
   - Accept the spline if its largest deviation is within `outline_tol` (the owner's call; E1 proposed 0.5 mm; offset-fly accepted 0.85, D-044) [E1-M1]. Tune each tangent handle's length too: Fusion's defaults are long, and length matters as much as direction (`tools/outline_fit/`, A3 13 Dec).
   - Tune against the whole ring, never a box round the point: `tools/outline_fit/ring_tune.py` scores every try on the whole outline's gap, bends and tightest spots, on the model's own spline, in place. Tuning box by box fixed corners inside the boxes and kinked the curve just outside them [tested 2026-12-13, A3].
   - Keep each extra point's direction on the drawing's tangent. Two neighbouring tangents on the same side of the chord between their points force an S-bend, whatever the handle lengths (`fit_22`, A3 13 Dec).
   - If it misses, add one fit point at the worst spot, add it to `design.json`'s `extra` with a name, and repeat.
   - Small differences are expected. The editor draws each span as a cubic Bézier with Hobby's handles (`template/guitarshape/core.py` in the sandbox run). Fusion's fit-point spline is degree 5 [E3·17].

   Done when: the largest deviation is printed and is within `outline_tol`.
5. **Show curvature combs.** No comb may flip sign, except at the horn tips and other intended corners [E1-M1, E1-M14]. Combs need solid edges, so take the comb picture on the blank's top edge at S5 (`fusion/checks/comb_shot.py`: density 100, scale 2; it rolls itself back). Judge bends from Fusion's exact curvature, not a coarse resample: `fusion/checks/edge_radii.py` lists every bend and every spot tighter than 30 mm, and each is compared with the drawing at the same place (`tools/outline_fit/drawing_ref.py`). `tools/outline_fit/bends.py`'s ±6 mm count hid ripples a few mm long [tested 2026-12-13, A3].
   Done when: every Fusion bend has a drawing bend within 10 mm, no spot is tighter than 0.8 of the drawing's radius there, and a comb picture of the blank's top edge is saved, labelled with the version (S5). Anything left over is listed as a check in OPEN.md with what was tried.
6. **Map the points to their names:** write fit-point index → name in the stage script's header, so "move `shoulder_bass` 3 mm out" means one point (P7) [E1-M1].
   Done when: the map is in the script, and its names match `design.json`.

## What each stage flexes

P3 runs the flex test (`working-loop.md`) after each stage, on the parameters that carry `flex_min` and `flex_max` in `<project>/design/parameters.md` [E3·4]. E3's starting list is below. Claude sets the ranges from the design file (how far each value might plausibly move), unless the project's decisions give them to the owner; in offset-fly, D-103. A parameter with no Fusion value yet (`pocket_d`, the round-over radii) is flexed once it has one.

| After stage | Flex these |
|---|---|
| S3–S5 | `t_blank` |
| S6–S7 | `t_blank` (the Split must still cross everywhere) |
| S8 | the crease and scoop parameters, about ±30% (`crease_tilt`, `scoop_r`, `crease_r`, fade radii) |
| S9–S10 | `edge_r_back`, `edge_r_top` |
| S11 | `pocket_d`, `pu_d_neck`, `pu_d_bridge` |
| S12–S13 | `cav_d`, `toggle_relief_d` |

A flexed `pocket_d` range is a robustness test, not a choice of depth. The depth waits on OPEN-01, deferred until the rebuild models the pocket.

Flex by rollback: one script sets a value, recomputes, measures, then raises on purpose, and Fusion restores everything exactly, a Form in edit mode included [tested 2026-12-13, T2 and T9]. The flex test's steps are in `working-loop.md`.

## Never do (body)

General scripting don'ts are in `script-conventions.md`. For the body:
- Never re-run the outline's create script, or delete and redraw the outline spline. Move its points in place (P7). Fusion tags each side face with its sketch curve's ID, so a redrawn curve loses every downstream reference, the round-overs first [E3·3 pp.17–19].
- Never build the blank from the visible outline alone. The profile is outline plus floor [E1-T11, D-034].
- Never fit the Form to scan or height-map data, add cage points to chase a shape, or make a T-spline crease [B1-N1, B1-N2, E1-T38, D-039].
- Never measure a route depth from the carve ("To object"). Cut down from the flat datum [B2-N1].
- Never port old tool values unchecked. `hardware.py`'s trem routes are generic Fender sizes, and its `angle_deg` tilts the pocket floor the wrong way. An open clash in a check report is a blocker: log it before building on it [E1-M12, C2-Q5, D-033].
- Never send 3D curves in a DXF (drawing exchange format): SCM's Maestro software drops them. Never treat Strater's cutting numbers as targets [D2-A13].
- Never change a settled input (outline, hardware, layout) to make a check pass. Ask Josh, with the trade-off [E1-T28].
