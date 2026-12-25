# Changing the body: P7, P9, P10, P11, P12

Each procedure changes the Fusion body. Before the rebuild there's no body: P7 has a paper-only branch (below), and the others wait for the stage that builds their feature. Every Fusion change goes through the working loop (P3, `playbooks/fusion/working-loop.md`). Each one ends the same way: re-run the P14 rows it names (`checks.md`), then log.

**The common ending,** referred to below as "finish":
1. Run the named P14 rows, and write the report.
   Done when: every named row has a result.
2. Log it in `<project>/decisions/log/YYYY-MM.md`: what changed, parameters old → new, the check results, the version. If Josh chose something, record it as a decision (P33). If it changes what's next, rewrite `<project>/STATUS.md`.
   Done when: the log line exists, and STATUS is current.
3. Ask Josh whether to save a version (P31).
   Done when: he's answered.

Before any change, restate it: what moves, which way, by how much, and measured from what (`docs/working-with-josh.md`, rule 5, "restate before building"). Never change a settled input on your own [E1-T28].

## P7. Move outline points or lines

**When:** "move this line or point"; "change the outline"; "thin the arm" in plan; a P8 result that widens or narrows a horn.
**Reads:** `<project>/design/outline/design.json` (the one source for the outline's points); `<project>/design/references/fly/README.md`; the outline decision (D-107 on offset-fly) and D-104 to D-106.

**Before the rebuild** (no Fusion spline yet): do steps 1–2, then the paper checks only: P8's strength tool on the editor outline, the floors and the controls placement from the editor's `check.json`. Skip steps 3–5.

1. **Pin down the change:** which named point (`design.json`'s names), which way and how far. Show a plan view with the point labelled over the gold Fly photo trace, never the EGIL 3D model [D-031, E1-T10]. A calibrated Canvas of the photo in Fusion helps Josh judge [B1-St2].
   - If Josh describes a look rather than a move ("less knobby"), label the parts it could mean on the plan (A, B) and ask which; then ask what he's after there (on 13 Dec: "a mirror to the angles we have on the treble horn", D-105).
   - If the change is a new shape rather than a set move, draw options (`docs/working-with-josh.md`, rule 12). For the bass-horn tip, `tools/outline/horn_options.py` drew each option over today's outline at true scale, checked it (no unintended bend, the corner minimums, the angle Josh named) and then drew the finalists on the whole body; copy its pattern for another part. Work in rounds, and keep each round's sheet in `fusion/shots/`, so the options already tried can be named [13 Dec, D-107].

   Done when: Josh confirms point, direction and distance, or picks a drawn option.
1a. **An outline move is a decision.** Record it through P33, superseding the current outline decision (D-107 on offset-fly), with Josh's words.
   Done when: the new D-number is in `<project>/decisions/DECISIONS.md`, and the old decision's line is in the log.
2. **Change the source of truth first:** `design.json`, the master (D-104). Its `landmarks` and `extra` are the outline editor's points (17 on offset-fly); `on_outline` holds named spots on the edge (the crease starts at `fit_14`), which aren't used to draw the curve.
   - Make the change in `design.json`: in the outline editor in the sandbox run (`archive/README.md`; its `editor/README.md`), or by script for a change Josh picked from drawn options (`tools/outline/horn_options.py`, 14 Dec).
   - Check it exactly with `tools/outline/hobby.py` (the editor's curve maths in plain Python): no bend the design doesn't mean, outside corners at least `outline_min_r_out`, inside curves at least `outline_min_r_in` (D-106). Snap the `on_outline` spots onto the new curve. If it finds a wobble beside a point, look at that point's direction before its tension: the 13 Dec wobble at `horn_bass_inner` came from its direction, and also needed the next point's tension at 1.0 or more [A3].
   - Run the editor's `rebuild.py --flat` on a copy of the design (the editor's carve block is stale, check C-3, so judge its outline checks flat). That writes `check.json`, `outline.dxf` and `body-profile.dxf` into the editor's `edits/`. Re-save `outline_lock` with the move.
   - Copy the results back to `<project>/design/outline/`, then write the curve for Fusion: `python3 tools/outline/hobby.py nurbs` (`outline-nurbs.json`). Don't copy the points into `<project>/design/parameters.md`: `design.json` is their one source.

   Done when: `design.json`, both DXF (drawing exchange format) files and `outline-nurbs.json` are updated, `outline_lock` matches the editor points, `check.json` passes flat, and `hobby.py` matches `body-profile.dxf` within 0.3 mm [tested 2026-12-14].
3. **Swap the curve in Fusion, in place:** run `fusion/scripts/s04_outline_sync.py`. Fusion holds the drawing's own curve as a fixed spline, and `replaceGeometry` swaps it while keeping its identity, so the profile, the blank and features built on its edges (a round-over in the test) follow, healthy [tested 2026-12-14, T16]. It also moves the outline's named points.
   - Never delete and redraw the spline: side faces carry its identity, and a new spline loses every downstream feature, the round-overs first [E3·3 pp.17–19]. The one exception so far was the switch from the fitted copy to the exact one on 14 Dec, made while nothing but script-built stages depended on it (`fusion/scripts/reset_from.py`, then S4–S5 rebuilt).
   - If Josh changes the outline in Fusion himself, stop: the master is `design.json` (D-104). Ask him to show the change, and make it there.

   Done when: `s04_outline_sync.py` reports one profile, nothing unhealthy, and `fusion/checks/edge_radii.py` shows the drawing's bends and radii.
4. **Health:** `computeAll`, then zero errors and zero warnings [E3·3 pp.22–23]. The profile must still be one closed region with the floor. The crease line must still follow the projected arm edge. The Form plane must still overhang the outline by ≥ 25 mm; widen it if not [B1-D1]. If anything breaks, P29.
   Done when: zero errors and zero warnings, and the overhang is printed.
5. **Flex the round-overs:** run P3's flex test on `edge_r_top` and `edge_r_back`. A tighter curve can make a fillet fail [B1-R4].
   Done when: both pass their ranges.
6. **Finish** with these P14 rows:
   - floor under the neck, the floors and walls near the edge, the side-jack edge;
   - controls placement (rims ≥ 30 mm from the edge) [D-053];
   - the top-edge height plot [E1-M6];
   - P8, if a horn or the armpit moved [D-038];
   - P15, weight; and balance if the bass horn moved, since it carries the strap button [C2-Ba3];
   - flip origin: record the new bounding-box offset [C1-S1].

   Done when: the rows pass. Then take a plan shot over the gold photo, labelled with the version, and run P16's fresh-eyes review if the change is about matching the Fly [D-012].

## P9. Add or remove a belly cut or forearm bevel

**When:** "add a belly cut", "add a forearm bevel", "take the contour off".
**Reads:** `dome-crease-edges.md`; `routes-holes.md` ("The back"); D-036, D-042.

None is planned. Fender's Strat dresses away both the arm area of the top and the back behind the waist; Hiscock calls the back cut "comfort contouring" [Hiscock p.125, Hiscock p.339].

1. **Confirm with Josh:** which one (a forearm bevel on the top of the bass lower bout, or a belly cut on the back), where, and how deep. Record it as a decision (P33).
   Done when: the decision is logged.
2. **For a forearm bevel, offer two ways.** Our top is a sculpted dome, so the bevel can live in the Form: Strater pushed his Form down "where your arm rests" (P5) [B1·3]. Or make it numeric, as below. Josh picks.
   Done when: Josh has picked.
3. **Add its parameters first** (`belly_angle`, `belly_depth`, `belly_start_y`, `belly_end_x`, or for a forearm bevel the `bevel_*` set; never `arm_*`, which is the vibrato arm), each with a source. Don't port the old editor's `carve.forearm` and `carve.belly` blocks (OPEN.md check C-3) [E1-M12].
   Done when: the parameters exist, with comments.
4. **Build the reference geometry from the root,** never from body faces: an angled construction plane from the datums, and a `LAYOUT_back_contours` sketch [E3·3 p.20].
   Done when: the plane's definition names only root geometry and parameters.
5. **Make the cut:**
   - **Forearm bevel:** the tilted plane plus an associative 3-point arc, then a split or an extrude-cut, with the body as the only participant [B1-Md1]. If the contour wraps over the edge, make a separate tool body and Combine-cut [B1-C1].
   - **Belly cut:** a profile sketch and an angled plane through both faces, then cut [B1-Md2]. Keep it off both cover areas: the back stays flat there [D-042], unless the cover is printed to follow the curve [D-131].

   Done when: the cut exists and is healthy.
6. **Put it in the right place:** stage S9, after the dome and crease, before the round-overs and routes. Insert it mid-timeline with the insert variant in `script-conventions.md` (untested: first-session test T10), then move the marker to the end [E3·3 p.6].
   Done when: the timeline shows it inside S9, and the marker is at the end.
7. **Reference depths:** a vintage Strat arm contour leaves about 9.5–12.7 mm (⅜–½") of side at its deepest; budget bodies cut shallower. No published belly-cut depth exists [B1-C5, B1-C8]. If Josh wants a number, run P32.
   Done when: the chosen depth carries its source in its parameter comment.
8. **Finish** with these P14 rows:
   - health across the whole timeline: the round-overs and routes after the new cut are the likely casualties [E3·3 p.6];
   - Accessibility from the cut's side; Minimum Radius at `r_ball` where it blends;
   - the floors (armpit, jack edge) and the cavity roof; the covers still flat;
   - P8 if it reaches a horn; P15;
   - P3's flex test on the new parameters, and a Zebra shot if it blends into the back.

**To remove one:** suppress it. Use Remove only if Josh says so, never a plain delete [E3·28].

## P10. Add or remove a pickup or a control

**When:** "add a pickup", "drop the tone knob", "add a switch".
**Reads:** `routes-holes.md`; D-051–D-055; the part's drawing.

1. **To remove:** suppress its route, holes, wire channel and dummy [B1-St9]. Delete only stages Claude owns that have nothing after them (`script-conventions.md`). Take it out of the depth table, the by-hand list and `<project>/parts/parts-list.md`.
   Done when: the features are suppressed, and the lists are updated.
2. **To add a pickup:**
   - its route in its own sketch on `Top of blank`, sized from the maker's drawing, with corners within `routes-holes.md`'s rules;
   - its centre on `LAYOUT_pickups`;
   - its floor from the pickup floor window (P14);
   - its wire path, with a well if a straight drill can't reach [C2-S4].

   Done when: the route, well and channel line exist and are healthy.
3. **To add a control:**
   - a hole on `Top of blank`, cut from the top, placed on `LAYOUT_controls` by the placement rules [D-053];
   - the cavity extended to reach it, keeping ≥ `lid_min` over it;
   - for a switch, the relief rule [C2-S3];
   - the cavity deep enough for the part's depth behind the panel (P13).

   Done when: the hole and cavity are healthy, and the lid probe has a value.
4. **Finish** with these P14 rows: walls between routes; wire channels (drill access for each new one); wood over the cavity and controls placement; P13 for the new part; P15; P8 if it's near a horn.

## P11. Try a different part

**When:** "try this bridge", "what about these pickups", "a different jack", "the 42 mm block".
**Reads:** the part's drawing; `routes-holes.md`; `playbooks/parts.md` (the parts gate); `<project>/decisions/DECISIONS.md` (the part's D-number).

0. **Check the decision first.** If the part changes a settled decision (a humbucker instead of a P-90 changes D-051), give Josh the trade-off (`playbooks/decisions.md`, "Changing a settled decision"), and build it only as a variant (step 5) until he decides through P33. Ask which position, if it's one pickup.
   Done when: Josh has the trade-off, or the part changes no decision.

1. **Get the drawing:** the maker's free, public dimension drawing, saved to `<project>/parts/drawings/` with its URL and date [D-015].
   Done when: the file is saved.
2. **Enter its parameters,** each tagged "drawing", "estimate" or "measured" [D-022]. A part in one position uses that position's names (`pu_l_bridge`, not `pu_l_neck`): break the neck route's expression only if the neck pickup changes too. Wiring for anything but two P-90s isn't in `playbooks/after-the-cut/electronics.md`: run P32 before wiring it.
   Done when: every parameter the part sets has a value and a status.
3. **Place it from the right reference:**
   - a vibrato from its stud or pivot line (`stud_y`), never from y = 0 [C2-S2];
   - pickups from the floor window [C2-P3];
   - a jack from its wall thickness and spot face [C2-Ho4].

   Done when: each placement is dimensioned from that reference.
4. **Build its dummy** by script from the parameters, in its own `HW_` component. If the maker offers a STEP (Standard for the Exchange of Product model data) model, upload it, insert it, then Break Link, so the design stays one document [E3·11, E3·13]. Never drag it [E3·3 pp.45–46]. Suppress the old dummy until the checks pass, then Remove it [E3·28].
   Done when: the new dummy exists at every travel state.
5. **To compare two parts side by side,** keep each as a parameter set, `fusion/variants/<name>.json`, listing only the parameters that differ. Configurations can't be authored on the Personal licence [E3·5].
   Done when: each variant's file exists, and the baseline is a saved version (P31).
6. **If the saddles run out of travel:** when the measured rear limit falls short of the low E's witness point by Δ, move the stud line Δ toward the tail [C2-B4]. Shortening the saddle spring gains a little at set-up [C2-B3].
   Done when: the saddle-envelope row passes.
7. **Finish** with the P14 rows the part touches:
   - a bridge: the stack-up, stud line, saddle envelope, plate seat;
   - pickups: the floor window, string to floor, cover rims;
   - pots or toggle: wood over the cavity;
   - a jack: its edge wall;
   - always: P13 at each travel state, and P15 with the part's weight.

   Mark the part "measure before the cut" in `<project>/parts/parts-list.md` (P17).

## P12. Change the scale, thickness or wood

**When:** "a 25-inch scale", "make it thinner", "maple instead".
**Reads:** `<project>/design/parameters.md`; D-035, D-061; OPEN-10.

**Scale** (25.5" is settled [D-061]; changing it reopens a decision):
1. Change `scale`; the fret expressions follow (P21).
   Done when: the 22nd fret's y matches the new fret table.
2. Move the stud line by the bridge maker's rule for that scale. StewMac's 6.35 mm (¼") offset is for 25.5" [C2·1]; using it at another scale is an estimate [H1 §1]. Run P32 first.
   Done when: `stud_y` carries a source for the new scale.
3. **Finish** with: the neck pickup against the board's end; the pickup windows; the stack-up; the pocket against the fret positions; P15.

**Thickness:**
1. Change `t_blank`. `Top of blank` is offset from the origin, so every top route's floor moves with it [E3·3 p.20].
   Done when: `computeAll` passes with zero warnings.
2. Check the Form still fits: crest ≤ `t_blank`, and the Split still crosses everywhere (P5 step 4).
   Done when: both pass.
3. Check the blank you can buy: 8/4 alder, surfaced two sides, can come at `blank_stock` [D-035].
   Done when: a real blank thickness is named.
4. **Finish** with: bridge ≥ `bridge_min`; the stack-up (H_fp depends on `t_blank` − `pocket_d`); the pickup windows; the floors and the wood over the cavity; P15; and P8, after updating the strength tool, which hard-codes the blank thickness (a code task in `<project>/STATUS.md`).

**Wood** (alder is settled [D-035]; maple is OPEN-10):
1. Set `rho_alder` (the body wood's density; rename it if the wood changes) from the weighed blank (P17) [C3-N-J].
   Done when: the density's status is "measured", or "estimate" with its source.
2. Re-run P8 in the new wood. The woods' specific gravity, MOE (modulus of elasticity) and MOR (modulus of rupture), at 12% moisture from the Wood Handbook, are `wood_alder`, `wood_soft_maple` and `wood_hard_maple` in `<project>/design/parameters.md`; `tools/strength/fea.py` holds the same values.
   Done when: both ratios are reported for the new wood.
3. **Finish** with P15: maple makes a much heavier body (OPEN-11). How the finish differs by wood is in the after-the-cut playbooks (P25).
