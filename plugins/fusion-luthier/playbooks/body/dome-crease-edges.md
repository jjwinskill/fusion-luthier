# Dome, crease and edges

Stages S6–S10 of `method-timeline.md`, and the procedures for changing them later: P5 (the dome) and P6 (the crease and scoop). Josh decides the dome's shape and judges it in 3D; Claude sets it up, roughs it in by script from his description, scripts the numeric features and runs the checks [D-108, which replaced D-007's "Josh sculpts"]. On a project where the owner sculpts by hand, coach him (P4) instead of step 5 of the rough-in. Coaching a dialog is P4 (`playbooks/fusion/working-loop.md`); Form scripting traps are in `playbooks/fusion/script-conventions.md`.

## Set up the Form (stage S6)

**Why a Form.** One T-spline Form, started from a flat plane and shaped by push and pull, is smooth by construction (curvature-continuous, G2, except at star points). It stays editable: edit the Form and the split body updates [B1·3, B1·9].
- Contour lines lofted between rings bring back lumps on a free dome [B1-M2].
- Professionals carve a master by hand and the CNC (computer numerical control) router copies it. Josh shaping by eye is the same idea [D1-A2].
- Class-A (automotive) surfacing isn't needed for a wooden top: G2 by construction, Zebra and sections are enough [D2-M4].

Claude scripts the set-up: `fusion/scripts/s06_dome.py` does steps 1–3 in one Form feature, "Dome (Form)", and reports the cage, the heights it set and the surface at the named spots [tested 2026-12-14, A3].
1. **Make the Form plane** centred on the outline, overhanging it by at least 25 mm all round, so the Split always crosses the whole body [B1-D1]. The script centres it across on the strings (X = 0), so a column of points runs down the centreline, and leaves 30 mm past the outline's box, 5 mm spare for outline edits (P7). The plane input's origin is its corner, not its centre [tested 2026-12-14, A3].
   Done when: the plane's extents exceed the outline's bounding box by ≥ 25 mm on all four sides.
2. **Give it 6 × 8 faces (7 × 9 points) or Strater's 8 × 8 (81 points),** all four-sided, symmetry off. 8 × 8 is the one known-good count, read from his file; 6 × 8 is round one's judgement [C0, B1-Rec1]. Grow only by inserting whole edge loops where a feature needs one, and stop at about 8 × 10. For scale, the failed fit had 352 points [E1-T38].
   The script uses 8 × 8 (on offset-fly, faces about 47 × 62 mm).
   Done when: the cage read shows the face count, with no T-points or stars (every face four-sided; each point meets 4 edges inside, 3 on a side, 2 at a corner).
3. **Set the starting heights from a few design numbers,** not a height map [D-039]:
   - the outer rows from the `edge_h_*` parameters: draft 11's edge heights, used only as a starting point for Josh to shape from. They aren't targets, and no later check compares against them [D-006, D-039];
   - the crest near the bridge just under `t_blank`;
   - a flat row under the bridge plate (a vibrato's plate rests on the top), and the pocket and heel zone level [B1-D2]. **Pickups need a flat seat only if they sit on the top** (in rings, or by mounting ears). Pickups that drop into their routes, like soapbar P-90s, sit on flat route floors cut straight down; the carve only sets how much of each cover shows, so keep each cover's rim at least `pu_rim_below_top` under the surface (C2-P4, C2 §2.3) [D-112 on offset-fly].

   The script's rule: the outer ring of points (all outside the outline) takes the edge height of its nearest outline spot, read round the outline between the named spots; a level spine just under `t_blank` (0.1 mm under, so the Form never lies on the blank's top face, where a Split fails [B1-R4]) covers the rows from the bridge plate to the pocket end, in the columns within half a face of the pickups' ends, plus the centre point over the floor under the neck; every other point inside the outline eases from its nearest edge height up to the spine, steepest at the edge; points over air take their nearest edge height. On a cage this coarse the seats come out near level, not flat: the bridge plate's area varied 1.8 mm at the start [tested 2026-12-14]. Flattening them is part of Josh's shaping (P5 step 5 checks it).

   Done when: the cage's outer rows start at the `edge_h_*` heights (read back within 0.5 mm, which only confirms the script placed them) [judgement]. From here Josh moves them freely.
4. **Take the baseline** (P5 step 1) before Josh touches it: the state report; the heights, `fusion/checks/top_grid.py` (target "Dome surface"), drawn by `tools/dome/contour_sheet.py`; and the fixed views, `fusion/checks/shots.py` with `PREVIEW_SPLIT`, which splits the blank with the Form for the pictures, so it also shows the Split crosses, and rolls itself back.
   Done when: the three are saved, labelled with the version, and Josh has the contour sheet.
5. **Hand over to Josh** with the coaching loop (P4): he opens the Form by double-clicking "Dome (Form)" in the timeline.
   Done when: Josh has the Form open in Edit Form.

**This guitar's dome brief** (ideas, never data to transcribe) [D-036, D-038, D-041, E1-T19]:
- The Fly's dome peaks near the bridge and falls about 29 mm to the bass edge and about 11 mm to the treble edge (the Fly's numbers, from the v1 playbook's notes). Our starting rows fall less (from just under `t_blank` to `edge_h_bout_bass` and `edge_h_bout_treble`); how far ours falls is Josh's to shape, not a target. Only about 5% of the Fly's top sits within 1 mm of its peak; our drafts' plateaus had 28–31%.
- **The top only falls going outward from its peak, horns included** [D-113 on offset-fly]: no dip followed by a rise, such as a sag between the pickups and a horn whose upper edge climbs back up. Build a proposal along rays from the peak (`propose.py --radial`), not from the nearest edge, which sags wherever a low stretch of edge (an armpit) is nearer than the high one (a horn's cutaway side) [tested 2026-12-14: option C climbed 3–4.6 mm, E none]. A hollow cut from the surface (offset-fly's crease and scoop) is exempt: a straight line from the peak can dip into it and come back out across a curved crease, and that isn't a wobble; check the climb on the surface before the cut [C-14 on offset-fly, 15 Dec].
- The bass horn reads as one tilted plane carrying on the upper bout's slope, never a mound. Judge it by contour pattern: straight, evenly spaced lines mean a plane; loops mean a mound [E1-T21].
- The treble horn falls gradually and continuously, with no step. No lip along the lower treble edge.
- Our horns sit higher than the Fly's, to keep the bass horn's strength [D-038] (P8).

**Rules for shaping the Form** (by script or by hand):
- Move rows and loops, not single points; single-point pulls make dimples [B1·9]. Make small moves, and check the Split after a big pull. Strater broke downstream features with "a little bit too much push pulling" [B1-Ma1].
- Keep the row under the bridge plate flat, and the pocket and heel zone level [B1-D2]. Pickups only if they sit on the top (step 3); route-dropped pickups need their cover rims kept under the surface (C2-P4).
- Nothing above `t_blank`, and about `bridge_min` at the bridge [D-050].
- One height at every point seen from above: no folds, nothing facing down. A 3-axis cutter only comes from above [B1-N5].
- Check Zebra (raking stripes, then turned 90°) every few moves [B1-S1].
- No crease in the Form. The crease is a separate numeric cut (S8). A subdivision crease drops curvature to zero across it [B1-M3, D2-M2].
- To finish: Utilities > Repair Body, then Make Uniform, then Finish Form. Make Uniform moves the shape, so look again after it [B1-D5].
- Better Display mode shows star points at G1; Better Performance shows them at G0 [B1-Ma2].
- Do the topology work (Repair Body, Make Uniform, whole-loop inserts) before the round-over exists. After that, vertex moves only: inserting edges or creases can rename the top's edges and break the fillet [judgement, from E3·3].

## Rough in the dome by script (D-108)

**When:** Josh describes the shape and wants Claude to rough it in, before he fine-tunes by eye. The shape stays his call [D-108].
1. **Propose it offline first.** `tools/dome/propose.py <name> --loops` builds a target from a few numbers (the flats under the hardware, edge heights round the outline, a crown between them), fits the Form's handle heights to it and writes the surface those handles give, in `top_grid.py`'s format (`<project>/design/dome/<name>_grid.json`), with its checks: seats flat (spread about a best-fit plane), crest ≤ `t_blank` − 0.1, knob tilt, the side-jack edge, the share of the top within 1 and 2 mm of the peak [tested 2026-12-14]. Make two or three options that differ in one idea each (rule 12).
   - **Check how the pickups mount before treating them as seats.** On 14 Dec the proposals held the pickups flat as well as the bridge plate, a rule carried over from builds whose pickups sit on the top in rings. That made a flat strip about 90 mm wide from the bridge to the neck pocket, about 18% of the top, and no proposal could dome the middle; Josh caught it (D-112). Soapbar P-90s drop into their routes, so only the bridge plate is a seat; the dome runs across the pickups within the cover-rim limit (C2-P4), which depends on the stack-up (OPEN-01).
   - **S6's 8 × 8 handles can't hold the seats flat with the falls starting at the seat edges:** the seats come out 0.6–0.8 mm out of flat. Whole loops of handles beside the seats (columns at x ±65, a row 40 mm behind the saddles: 10 × 9 faces, `--loops`) bring them to about 0.2 mm. Steadier falls (`--crown 1.0`) cost seat flatness (0.4–0.5 mm) and a second pair of columns barely helps [tested 2026-12-14].
   Done when: each option's checks are printed and its files saved.
   - **Softening the target doesn't fix a shoulder:** a 15–35 mm blur, with the plate put back flat, made the ease-back worse (0.43 → 1.16 mm per 10 mm) and lifted the edges; fix the profile and the handle layout instead [tested 2026-12-14].
   - **Make the fall change gradually, never at one point** (D-114 on offset-fly; the owner's aim is a fall that doesn't look abrupt, and an even rate is one way to get it): `--crown 2.0`, a parabola along each ray, bends at the same rate all the way from the flat to the edge. A crown below 2 bends hardest right at the flat's edge and reads as a shoulder, a quick drop then a straight ramp; offset-fly's E (crown 1.5) showed it as a dark band in raking light. Don't crowd extra handles beside the flat (a row 13 mm from the next one) and don't pin the pickup bands as hard floors: both put corners into the surface. Offset-fly's G: `--radial --crown 2.0 --loops --loop-y 40 --plate-w 150 --no-floors` (10 × 9 faces) [tested 2026-12-14].
   - **The ray fan thins a horn's cutaway side:** each point averages rays over ±12°, so at the bass horn's narrow part it mixes in the low tip and outer edge; G's cutaway side came out 37.4 mm against C's 40.6, and that face knock set G's strength. To thicken it, raise the horn's downhill edges (tip, outer side), which can't make anything climb [tested 2026-12-14].
   - **Build along rays from the peak** (`--radial`, D-113) and hold the plate hard (`--plate-w 150`): offset-fly's option E, plate flat to 0.18 mm, cover rims 2.9 / 3.65 mm, no climb on any line out from the bridge, 17% of the top within 1 mm of the peak, and the handles follow the target within 0.2 mm (the nearest-edge build: 0.7–0.8) [tested 2026-12-14].
   - **With only the bridge plate flat** (offset-fly, D-112): `--loops --loop-y 40,-35` (10 × 10 faces) holds the plate to 0.19 mm, keeps both cover rims 2 mm or more under the wood (with today's stack, OPEN-01), and leaves 14% of the top within 1 mm of the peak, against 21–23% with the pickups held flat. A steadier fall (`--crown 1.0`) breaks the rim limit and the plate's flatness with today's stack [tested 2026-12-14].
2. **Show them in 3D, then draw them.** Josh judges shape in 3D, not from height maps (14 Dec). `tools/dome/viewer_data.py` builds `<project>/design/dome/viewer/data.json` (the outline meshed, each version's heights, the hardware and the crease draped on it); `tools/dome/viewer/index.html` is the viewer (three.js, true scale, raking light he can swing round, version and view buttons, height lines on request). Publish both as one artifact (`publish_files`: `index.html`, `data.json`); a republish keeps the link. For the record and the fresh-eyes review, also draw the sheets at one true scale and one colour range: `plans_sheet.py`, `sections_sheet.py`, `contour_sheet.py <name> "<label>" <grid> <lo>,<hi>`.
   Done when: the viewer is published with every option and today's, and the sheets are saved with the outline version and date.
3. **Check the bass horn** on each option: `tools/strength/horn_test.py --surface <grid> --check` (on offset-fly every case at least `horn_force_min`, 100 kg, on the fine mesh, D-115). It also prints the strap pulls at the elbow (the armpit), along the grain and across it. Decide on the fine mesh: G passed the coarse and failed the fine under D-111.
   Done when: a PASS or FAIL per option, with the elbow forces.
4. **Fresh-eyes review** of the sheets (P16) [D-012]; then Josh picks one, or asks for changes.
   Done when: the reviewer's findings are relayed, and Josh has picked.
5. **Rough it in:** with Josh's OK and the Form closed (P4; if he says he isn't editing, close it through the API, rule 19), run `fusion/scripts/s06b_rough_in.py` with `PROPOSAL` set: first with `TRIAL = True` (it reports and rolls back), then for real. It refuses if anything is open for editing or any handle has moved since S6; it deletes the unshaped Form and builds "Dome (Form)" from the proposal's handle grid, moving every handle in X, Y and Z (script-conventions, "Loops where you want them"). Then measure (`top_grid.py`), compare with the preview, and run P5 steps 3–9 on the real surface; the measured top replaces the estimate. Offset-fly's G: every handle exact, the surface within 0.004 mm of the preview, healthy, the Split crossing [tested 2026-12-14, M04].
   Done when: the Form matches the option within the checks, and Josh has the measured sheet and the viewer updated with it.

## Split and remove (stage S7)

1. **Split Body** with the blank as the target and the Form body as the tool. The Form body works directly; don't Convert it [tested 2026-12-12, E3·24]. Remove the upper piece, found by position (the higher centre of mass), not by order.
   Done when: `Body` holds one solid, and Zebra plus a banded Gaussian Curvature Map show one colour family with no islands. Islands are dents or saddles [B1-S2].

## P5. Tweak the dome (after any Form edit)

**When:** "tweak the dome"; Josh has clicked OK on any Edit Form; horn rows need to move after P8.
**Reads:** this file; `checks.md` (P14 rows named below); `<project>/design/parameters.md` (`t_blank`, `bridge_min`, `r_ball`); the last snapshot in `<project>/fusion/state/`.

1. **Baseline, before Josh edits:** the state report, the heights (`fusion/checks/top_grid.py`, drawn by `tools/dome/contour_sheet.py`) and the fixed views (`fusion/checks/shots.py`; before S7, with `PREVIEW_SPLIT`) (`playbooks/fusion/inspection.md`) [judgement].
   Done when: all three are saved, labelled with the version.
2. **Coach the edit** (P4): rows and loops, small steps, and a Split check after any big pull [B1-Ma1].
   Done when: Josh clicks OK.
3. **Health:** `computeAll`, then every item after the Form healthy, with zero warnings. The Split, the crease cut and the fillets fail first [E3·3 pp.22–23]. If one stays red, P29.
   Done when: zero errors and zero warnings.
4. **The Split still crosses everywhere:** the plane overhangs by ≥ 25 mm, the crest is ≤ `t_blank`, and Draft Analysis from +Z shows nothing facing down [B1-D1, B1-N5].
   Done when: the crest height is printed and is ≤ `t_blank`, and Josh's Draft screenshot is clean.
5. **Seats:** Section Analysis through the bridge, both pickups and the pocket. The bridge seat stays flat and at its height [B1-S4]; pickups that sit on the top likewise. For pickups in their routes, print the surface round each route and check the cover rim stays at least `pu_rim_below_top` under it (C2-P4) [D-112].
   Done when: the bridge seat's height range is printed, flat within 0.2 mm [judgement], and each route-dropped pickup's lowest surface point round its route is printed against its cover rim.
6. **The surface checks in P14:** thickness probes on the 20 mm grid and the named floors, compared with the baseline; the Zebra raking shot beside the baseline; the edge-height plot round the outline [E1-M6].
   Done when: each has a result in the check report.
7. **Knock-on checks:**
   - P8, if horn rows moved;
   - P15, weight;
   - the controls rows (seat tilt and wood over the cavity), since the dome sets them [E1-T08];
   - Minimum Radius at `r_ball`, which Josh runs (below) until a script for it is tested (the API offers it, A3).

   Done when: each named check has a result.
8. **If Finish Form fails:** run Repair Body (it turns T-points into stars, or autorepairs), then Make Uniform, then look again. If errors stay, rebuild the cage rather than add points [B1-Ma3].
   Done when: Finish Form completes and step 3 passes.
9. **Before calling a shape fixed,** or showing Josh a comparison with the Fly: the fresh-eyes review (P16) [D-012].
   Done when: the reviewer's findings are relayed.

**Log:** in `<project>/decisions/log/`: which rows moved and by how much, the check results and the screenshot names. Ask Josh whether to save a version (P31).

## The crease and scoop (stage S8)

**What it is:** a sharp crease carrying the bass arm's underside line into the body. Outboard of it, a scoop falls to the armpit edge; inboard, the dome carries on [D-040]. Drafts 7–10 followed the Fly's 32° path, and Josh rejected it. The line comes from our own outline [E1-T27].

0. **Propose and show it first** (D-108; rule 8): `tools/dome/crease.py <name> --depth <mm>` cuts the carved top along `LAYOUT_crease` offline and writes a grid for the 3D viewer (`VIEWER_DENSE_NEAR=<name>.json viewer_data.py …` adds detail round the crease), the sheets and the strength test, with its checks: wood 5 mm inside the bass edge against `floor_armpit_min`, the climb check, the hollow's tightest radius, the volume removed [tested 2026-12-14].
   - **The scoop sits inside the crease's bend** and is wider than the bend's radius (offset-fly: hollow 45–89 mm wide, `crease_r` 40). Grading the cut by distance from the crease folds there, where two stretches of crease are equally near: a hidden ridge, a dip and rise, a "hollow" of a few millimetres. `crease.py` grades it with soap films (0 at the crease, 1 at the edge) instead. **A profile swept along the crease folds the same way:** in Fusion build the tool from lofted sections or from the graded surface, not one sweep (step 2) [tested 2026-12-14].
   - **Cut a top that runs past the edge.** The carved body's own height grid has nothing past the edge, and filling the gap left a jagged rim and a false 2–10 mm "hollow"; use the dome sheet's measurement (`fusion/state/versions/M<nn>/…_top_grid.json`) as the base [tested 2026-12-14].
   - **Keep the bass edge falling** (`--edge-follow`): the cut at the edge is capped so the edge, from the arm to the lower bout, never drops below the lowest height still to come; a plain scoop stays deep down the waist and the edge dips then rises back (offset-fly: 1.9 mm, against 0.43 capped and 0.58 for the uncreased body). The cap also makes the scoop deepest at the arm, tapering down the waist [tested 2026-12-14, fresh-eyes review].
   - **Keep the run-out short at the arm** (`--runout 12`): with 40 mm the hollow barely started at the arm (0.5 mm cut 2 mm outboard) and the crease was weakest where it should be crispest; with 12 mm it cuts 2.4 mm 2 mm outboard and 4–6.5 mm within 10 mm. The tightest hollow then comes down to about 10–12 mm radius, near the arm: fine for a ½" ball, a 1" ball rounds it a little [tested 2026-12-14].
   - **Deeper with the edge still falling** (`--bout-drop`): the edge can't go below its lowest point, the lower bout, so a deeper scoop needs the lower bout eased down a little too, fading out toward the tail (`--end-run 90`) [tested 2026-12-14].
   - **Josh found a crisp crease "joins the dome too abruptly"** (14 Dec): blend radius 7 at the arm, 16 through the turn, 32 into the fade, fading from 30% of the way, read as smooth; a 3 mm start showed as a thin bright line in raking light. Judge the patchiness of a preview with care: a flat-faceted mesh over a 2 mm grid looked "chunky and patchy"; `viewer_data.py` now interpolates cubically [tested 2026-12-14].
   - The one climb the check finds is at the crease's start, where a line from the bridge crosses from the scoop onto the arm: the crease edge standing above the hollow, as meant (offset-fly: 0.04 / 0.33 / 0.72 mm for 5 / 8 / 11 mm scoops).
   - **Where the crease meets the edge (the armpit), take the drop in a short steep face** (`--step-w <mm>`, handing back to the graded scoop along the crease by `--step-until`): the horn keeps its height, and the body beside it meets the horn's side lower down (offset-fly: about 10 mm down, a 12 mm face at about 52°, "Meets 10 mm down", D-124). The idea came from how the Fly's body meets its horn; take it as an idea, not data (rule 6). Grading the same drop across the whole scoop fanned it out to the edge, and the fan showed as streaks in the scoop and bumps in the round-over [tested 2026-12-15].
   - **Nothing is cut past the crease's arm end** with the step option: the crease's straight carry-on runs just inside the horn's curved underside, and the old grid cut a sliver between them (up to 2.4 mm at the edge, seen as "blotchiness" in the viewer). Fixed in `crease.py`; the Fusion tool never cut it. Grids made before 15 Dec still carry it [tested 2026-12-15].
   - **`--widen-from`** (default 0.65) sets how far down the crease its own blend holds before widening toward the lower join; record the value used, because the cutting tool (step 2) is rebuilt from the grid.
   Done when: the options are in the viewer, their checks printed, and Josh has picked one.
1. **Draw the line in `LAYOUT_crease`.** Project the outline point where the bass arm's underside enters the body (offset-fly: `fit_14`), linked, so outline edits move the line. Draw the first line from it, running into the body at the underside's overall direction (`crease_a1`), `crease_l1` long. Fusion's API can't make a line tangent to a projected spline [tested 2026-12-13, A3]. Join a tangent arc of `crease_r`, then a tangent line at `crease_a2` to `crease_y_end`. Never use a freeform spline: the "wonky question mark" was rejected [E1-M3].
   Done when: the sketch is fully constrained, each line reads back at its intended direction (an angle dimension can settle on the mirror-image solution: tie line 2 to line 1 by their corner angle), and moving the start point moves the line with it.
2. **Make the tool body: a solid loft through many sections, without a rail.** The general method is one profile swept along the path, or 3–5 sections lofted with the crease as a rail [B1-C2, B1-C3]. A crease carried from a design grid needs far more sections than that, and then the rail hurts (below). What works [tested 2026-12-15, M08; F8, F9]:
   - `tools/dome/crease_sections.py <name>` writes about 48 sections in **parallel planes** (fixed design y; planes square to the crease self-intersect inside its bend), spaced closest where the crease is tightest and where it meets the edge (3–5 mm), up to 8 mm apart low down. Each section is one exact cubic B-spline (common knots across all sections) with **the crease as an explicit corner point**, lifted just above the dome; inboard of the corner the tool rises clear. The tool starts in air past the arm and ends where the cut inside the body is zero.
   - `fusion/scripts/s08_crease_cut.py` (`RAIL = False`) lofts them as a solid and cuts with Combine.
   - **Why not a rail:** a rail through every corner held the crease exactly at each section but swung the scoop S-shaped between them (±0.03 mm, 3–4° of tilt in bands at the section spacing), and the top round-over then swelled and pinched along that edge. Without the rail, 48 sections kept the crease within 0.05 mm and the scoop within 0.007 mm of the design (`script-conventions.md`).
   - **Why not fewer, point-fitted sections:** 23 dense sections fitted through points, with no corner and no rail, put the crease in the middle of each fitted curve; its sharpness pulsed at every section plane and its line wobbled ±0.5 mm (M06's wavy crease) [tested 2026-12-15].
   Done when: one healthy tool body.
2a. **Gate the tool offline, then in Fusion.**
   - Offline, before anything goes to Fusion: `tools/dome/crease_tool_check.py <name>`. Pass: the bend between dome and scoop changes smoothly along the crease, with no pulse at any section plane; the crease line wobbles under 0.1 mm; what the cut leaves matches the design within 0.2 mm; and the streak measure (the scoop's tilt, high-passed along the crease, against the design) shows no banding. Offset-fly's 48-section tool: bend 3.25–14.25°, wobble 0.046 mm, match mean 0.008 mm, streak tilt 0.17° p99 [tested 2026-12-15].
   - The offline model leaves out Fusion's loft itself, so read back what Fusion built with the same numbers: `fusion/checks/diag_probe.py` (`MODE crease`, `face`, `topz`), which samples the faces with their own evaluators in batches, then `crease_tool_check.py --fusion <crease.json> --fusion-grid <grid.json>`. Never a ray grid (`script-conventions.md`).
   Done when: both gates pass, or the failure is shown to Josh with a picture.
3. **Shape the profile.** Its top edge starts at the crease and falls outboard at `crease_tilt`. For a hollow scoop, make it a concave arc of `scoop_r`, at least the finishing ball's radius (below) [B1-N4, D1-S1].
   Done when: `scoop_r` ≥ `r_ball`, printed.
4. **Make the tool leave cleanly.** At the horn end it runs out past the outline; at the fade end it passes just above the dome; along the crease it crosses the dome at a clear angle. Tangent intersections are where Split and Combine fail [B1-R4].
   Done when: the Combine in step 5 succeeds.
5. **Cut:** Combine (cut) with the body as the only participant [A2·39].
   Done when: the body's volume drops and health is clean.
6. **Fade it** [offset-fly 14 Dec: what worked instead was the blend built into the tool: the crisp floor near the arm, the option's finished top further down, held 0.15 mm above the dome where it runs out (`crease_sections.py`, `_blendsections.json`): healthy, within 0.02 mm of the design on average. The variable fillet had failed at every end radius, 40 down to 6 mm, "ASM_BL_CAP_COMPLEX": the crease edge ran into the side wall at the arm and died out nearly tangent at the fade; plan the blend into the tool there instead] with a variable-radius fillet on the crease edge: small in the middle (crisp), larger toward both ends (`fade_r_start`, `fade_r_mid`, `fade_r_end`). Use G1; raise to G2 only if G1 shows a line in Zebra [B1-C4, B1-R5].
   Done when: the fillet is healthy, and Zebra runs without a break across the fade.
7. **Judge it:** crisp near the horn, softer through the turn, by eye against the gold Fly photo [D-031].
   - Armpit edge ≥ `floor_armpit_min`, a house rule [E1-M7].
   - Horn strength by P8, the finite element analysis. The old "pinch mm-equivalent" index is retired [E1-M4].

   Done when: P5 steps 3–7 pass, and Josh approves the look.

## P6. Change the crease or scoop

**When:** "change the crease", "deeper scoop", "softer fade", "start the crease further in".
**Reads:** this file; the `crease_*`, `scoop_*` and `fade_r_*` parameters; `LAYOUT_crease`.

1. **Pin the change to parameters:** the line (`crease_l1`, `crease_r`, `crease_a2`, `crease_y_end`), the profile (`crease_tilt`, `scoop_r`, `scoop_depth_edge`) or the fade radii. The first line follows the arm's edge, so moving where it starts is an outline change (P7) [E1-M3, D-040].
   Done when: Josh confirms the parameter and its new value.
2. **Make the change through P3:** upsert, `computeAll`, health with zero warnings, including the projection in `LAYOUT_crease` [E3·3 pp.22–23]. A change to the scoop's shape means a new cutting tool: re-run `crease.py` (step 0), show it in the viewer, then `crease_sections.py` and both gates of S8 step 2a before the cut; then rebuild S9–S10 and measure them all round (the round-over follows the crease) [tested 2026-12-15].
   Done when: zero errors and zero warnings.
3. **Re-run P5 steps 3–7,** and ask Josh for Minimum Radius at `r_ball` on the scoop and fade.
   Done when: each has a result in the report.
4. **If the crease reaches the horn root,** run P8.
   Done when: P8's weakest case is reported, or the change is clear of the horn.

**Log:** in `<project>/decisions/log/`: the parameter, old → new, the reason and the check results. Ask about a version (P31).

## The round-over (stages S9 and S10)

0. **Size it from trade practice, then draw it** (sizes below). Draw true-scale edge sections of the real body at the standard bit sizes (`tools/edges/roundover_sections.py`, from a read-only `edge_probe.py`) and the plan with each size marked, before anything is built [tested 2026-12-14].
   Done when: the owner has picked sizes by place.
1. **Top edge (S10):** variable fillets on the top's perimeter, sized by place from `edge_r_top` (`fusion/scripts/s10_top_roundover.py`): smaller where it meets the neck pocket [B1-P5] and at tight corners, larger along the bouts. Josh judges it [B1·7].
   Done when: the fillet is healthy, the built radius is measured all round (below), and Josh approves the look.
2. **Back edge (S9):** its own feature, from `edge_r_back`, so the back's set-up can select it [B1-R6] (`fusion/scripts/s09_back_roundover.py`). Stop it short of the neck-screw area: the back stays flat under the ferrules [Koch p.115].
   Done when: a separate, healthy feature, measured all round, with the back flat round every ferrule.

3. **Strength after the round-over:** re-run P8 on the rounded body (both horns and the elbow), with the round-overs modelled in `horn_test.py` first; it draws square edges today. Likewise after the crease and scoop (S8). Offset-fly starts about 2× above its 100 kg floor (C-12).
   Done when: P8 passes on the rounded body, or Josh has the result.

**Round-over sizes** (F7):
- **Trade sizes on flat bodies:** a Strat about 7/16"–1/2" (11.1–12.7 mm) all round, tightening to 1/8" (3.2 mm) at the neck heel; a Tele 1/8"–1/4" (3.2–6.4 mm); a Les Paul back 1/8" [F7-1, F7-2, F7-5, F7-9]. Sharp-horned bodies run smaller: a Jackson-style Soloist 3/16" (4.8 mm) [F7-11, forum, one data point].
- **On a carved top the same radius looks smaller:** where the top falls toward the edge at angle a, the round-over's visible width is r × tan((90° − a)/2), about 0.7 r at 20° [F7-7, derived].
- **The tip rule:** a round-over larger than a corner's plan radius pinches into a ridge, and a CAD (computer-aided design) fillet tends to fail there. At or just under the plan radius it works [F7-8, derived]. Offset-fly's 6.5 mm horn tips take 3/16" (4.8 mm); 1/4" just fits [tested 2026-12-14].
- **Change size gradually, over a long run, never on a tight curve.** Ease from one size to the next over about 30–50 mm of straight-ish edge; on a horn, one ease from the armpit to the tip, not a quick drop near the tip, which left "this point on it that just juts out" [D-120 on offset-fly; tested 2026-12-15]. A size close to a corner's plan radius narrows visibly just past it (5/16", 76% of a 10.4 mm corner: 7.9 → 5.7 mm wide) [tested 2026-12-15].
- **Who cuts it in practice:** a bearing-guided round-over bit in a hand or table router after the CNC (computer numerical control) cut, in two passes, with tight spots finished by hand [F7-6, F7-15; Koch p.115]. The ball-nose can cut it in the 3D pass instead; that's the shop's call (below). Keep the fillet in the model either way [D1-F5].

**Building round-overs in Fusion** [tested 2026-12-14 and 2026-12-15, M07–M08]:
- **Radius points evenly every 5 mm along the edge, placed by length** (positions are fractions of the edge's length). Sparse points let the fillet sag between them: 3.2 mm under plan, 32 mm before a horn tip. Radius points driven by parameters failed to build.
- **Chain tangent edges into one edge set** per tangent run; every set reads the same sizes-by-place, so they agree where they meet.
- **Heal first:** a notch left by an earlier cut in the top edge (S8 left one 5.4 mm deep) stops the fillet; Delete Face heals it (`s10_top_roundover.py`, `HEAL`).
- **Measure the built radius all round** (`fusion/checks/diag_probe.py`, `MODE radius` and `roundover`, every 2 mm): **Fusion reports a pinched fillet as healthy.** On offset-fly a 3/8" round-over was healthy while it swelled to 8.4 mm, pinched to a point, then ran on as a sliver from 0.3 mm wide. Pass: no spot narrowing to a point, and the readings close to plan (M08: mean 0.02 mm, p95 0.12 mm) [judgement]; also check the short edges and tiny faces in the stage report.
- **It fails at a shallow fold** where the crease meets the edge (the dome and scoop 3–14° apart: at 3° it built garbage; at 10–15° it built) [F8], and **along a rippled edge** (the rail-lofted scoop, step 2 of S8). Fix the shape upstream; setback corners (`isRollingBallCorner = False`) changed nothing.

**Autodesk's fillet rules:** fillets late; one feature per radius; big before small; concave before convex. At awkward junctions, pick edges one at a time: the edge with no preview is the culprit [B1-D3, B1-R3].

**Why fillets fail on carved bodies** [B1-R4]:
1. the dome meets the side at a shallow, nearly tangent angle;
2. the radius is bigger than a tight concave curve (waist, scoop, horn tips);
3. T-spline-derived faces have changing curvature;
4. the edge chain runs into a pocket corner.

Fix them upstream: give the dome a clear edge angle (about 20° or more [judgement, B1-R5]), use smaller radius points where it's tight, and split the job into several features.

**Open, Josh's call:**
- **OPEN-15:** the Fly's rolled, no-lip edge fights a fillet's need for a clear edge angle. Where they clash, show him both, with screenshots [B1-O5].
- **Who cuts the round-over** (the ball, a round-over cutter, or Josh by hand) is a shop question (P19).

A rolled edge that wraps under the body splits at its widest line: the top half is cut from above, the bottom half after the flip or by hand [B1-P1, B1-R6].

## Concave radii and the finishing ball

Professionals finish carved tops with big ball-nose cutters: PRS (Paul Reed Smith) uses 38.1 mm, Ron Thorn 25.4 mm; hobby shops use 12.7 mm [D1·2, D1·5, D1-S1]. A ball can't finish a hollow tighter than its own radius; it leaves its radius there [B1-N4, D2-D1]. `r_ball` comes from the shop's ball; until the shop answers, check every likely size.

1. **Ask Josh to run** Inspect > Minimum Radius Analysis at 6.35, 12.7 and 19.05 mm, and at `r_ball` [B2·21, D1-S1]. The API offers `minimumRadiusAnalyses`; once a script is tested, Claude runs it instead (A3).
   Done when: a screenshot for each size.
2. **List every concave blend flagged:** the scoop, the crease fade, the dome into the hardware flats, the shelves beside the neck pocket, and any belly or forearm blend [D1-S1].
   Done when: the list is in the check report, with each blend's radius.
3. **For each one flagged at the shop's ball:** accept it at the ball's radius and sand, or ask the shop for a smaller ball there (P19). That's OPEN-18, raised once the shop names its ball.
   Done when: each flagged blend has a decision or a pointer to OPEN-18.
