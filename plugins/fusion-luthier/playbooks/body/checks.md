# Body checks: P14 (all checks), P8 (strength), P13 (fit), P15 (weight and balance)

Every change procedure ends by re-running the P14 rows it names. Run the full table before any export. How to probe, measure and take screenshots is in `playbooks/fusion/inspection.md`.

## P14. Run the checks

**When:** "run the checks"; before any export (P18); at the end of P5–P12, for the rows they name.
**Reads:** the check table below; `<project>/design/parameters.md`; the last report in `fusion/checks/reports/`.

1. **Health first:** `computeAll`, then zero errors and zero warnings. A yellow warning is a failure: the feature is using cached geometry [E3·3 pp.22–23].
   Done when: the state report shows zero errors and zero warnings.
2. **Scripted rows:** read-only, one script per group in `fusion/checks/`, each printing one JSON (JavaScript Object Notation) line in mm. Write a missing script the first time its row is needed.
   Done when: every scripted row has a value.
3. **GUI rows** (graphical user interface only): ask Josh to run them from Inspect, then read his screenshots (P4) [A2·30].
   Done when: every GUI row has a screenshot and a reading.
4. **Report:** write `fusion/checks/reports/<date>_<version>.md` with one line per row: value, target, pass or fail, and the target's source tag (industry, house rule, shop's call, Josh's preference) [E1-M7].
   Done when: the report exists, and every row has a result or says what it waits on (a measured part, P17; a shop answer, P20).
5. **On a fail:**
   - never change a settled input to make it pass; ask Josh, with the trade-off [E1-T28];
   - if the fix is an open decision, point to its OPEN item, and respect its trigger;
   - an open clash is a blocker: log it before building on it [E1-M12].

   Done when: every fail is logged with its next action.

**Log:** in `<project>/decisions/log/`, the report's name and its fails. If the fails change what's next, update `<project>/STATUS.md`.

## The check table

**Model and surface**

| Row | How | Target |
|---|---|---|
| Health | state report | zero errors, zero warnings [E3·3 pp.22–23] |
| Floor under the neck | ray probes at Fusion X 0, Y 230 and Y 240 (the floor ends near Y = −`tongue_tip_y`; don't probe past Y 245) | body present: top at `t_blank` before the pocket cut, `t_blank − pocket_d` after [E1-M5] |
| Smoothness | Zebra, banded Gaussian Curvature Map (GUI); combs on sections every 40–50 mm, and on the outline sketch | long, gentle stripes; no islands; no comb spikes [B1-S1, B1-S2, B1-S3, E1-M14] |
| Top-edge height | sample the top 2 mm inside the outline every 5 mm; plot against distance round it; both side elevations | no bump or dip that isn't designed; Zebra runs on across each horn root [E1-M6, D-041] |
| Crest | highest point of the top | ≤ `t_blank` [B1-P4] |
| Seats | Section Analysis through the bridge, pickups and pocket | flat, at their heights [B1-S4] |

**Wood and walls**

| Row | How | Target |
|---|---|---|
| Bridge area | probe | ≥ `bridge_min` [D-050] |
| Under the pocket floor | probe | ≥ `floor_pocket_min`, a house rule (builders 10–18 mm; a Fender about 28.6) [E1-M7] |
| Armpit edge | probe | ≥ `floor_armpit_min`, a house rule [E1-M7] |
| Side-jack edge | probe at the bore | ≥ `floor_jack_min`, a house rule [E1-M7] |
| Tongue edges and pocket mouth | probes | record them; mark "thin: tabs or a light final pass" for the shop [C1-L9] |
| Pocket side walls | probes at each wall's outer edge | record height and contact length each side; a Fender is 15.9 mm full length. Josh judges (OPEN-16) [C3-S7] |
| Walls between routes | `measureMinimumDistance`: pocket ↔ neck pickup, slot ↔ bridge pickup, cavity ↔ spring cavity | ≥ `min_wall` [B2-C1] |
| Horns | P8 | ratio ≥ 1.0 [D-038] |

**Strings, bridge and pickups**

| Row | How | Target |
|---|---|---|
| String-height stack-up | H_fp = (`t_blank` − `pocket_d`) + `heel_thk` + `fret_h` + (−`heel_end_y`)·tan(`pitch`) − Z_seat | `sad_min` − 0.5 ≤ H_fp ≤ `sad_max` − `h_sad_hi`: the fret plane reaches the saddle tops at their lowest setting [C2-H4, C2·3]. Hiscock sets the neck angle with the bridge at or near its lowest, for the same reason [Hiscock pp.76–77]. While `pocket_d` and `heel_thk` are open, run it for each of OPEN-01's options and label each. A fail: the numbers in one line, plus "pocket depth is deferred (OPEN-01)"; no recommendation |
| Stud line | nut face to the stud centres | `stud_to_nut` [C2-B5] |
| Saddle envelope | each witness point against the measured travel | `witness_targets` inside the travel, 0.5 mm clear at each end [C2-B2] |
| Plate seat | Section Analysis | flat; ≥ 1 mm under the plate's front edge at `dive_max` [C2-B6] |
| Pickup floors | floor window per pickup (below) | each cut floor inside its window, at the deep end [C2-P3] |
| String to floor | string's underside to each pickup floor | `string_to_floor` [C3-N-B] |
| Cover rims | rim height against the carved top | `pu_rim_below_top` [C2-P4] |
| Rod channel at the heel | `heel_thk` − rod channel depth; screw engagement (needs the Neck, P21) | wood left under the channel, and thread in the neck, both recorded [B3-T4, C3-N-A] |

**Stack-up terms** [C2-H1, C2-H4]: H_fp is the fret plane's height at the saddle line above the surface the bridge plate sits on. Z_seat is that surface's height: the carved top at X 0, Y 0 (`z_top_saddle`, re-measured on the model) until the plate seat is cut, then the seat's own Z, which replaces it. `h_sad_lo`–`h_sad_hi` is the string's height above the fret plane at the saddle: twice the 12th-fret action minus the nut clearance. `sad_min` and `sad_max` are the bridge's measured string heights above the plate's underside (the same surface), with the saddles fully down and fully up (P17 step 3 says exactly what to measure).

**Pickup floor window** [C2-P3]: floor_z = Z_fp(y_pu) + h_sad·(y_pu − y22)/(0 − y22) − g − p − H_below − s, and depth = `t_blank` − floor_z, where:
- Z_fp(y) = top at the saddles + H_fp + y·tan(`pitch`);
- y22 is the 22nd fret's design y;
- h_sad runs `h_sad_lo`–`h_sad_hi`;
- g is the pole gap, 1.6–3.2 mm [C2-P2];
- p is the pole height above the cover;
- H_below is cover top to the pickup's lowest point;
- s is the compressed spring or foam, 3–8 mm [judgement, C2-P3].

**Controls and channels**

| Row | How | Target |
|---|---|---|
| Wood over the cavity | probes and Section Analysis | ≥ `lid_min` everywhere (the shop's call; a placeholder until it answers) [D1-A1] |
| At each pot | probe | ≥ `lid_min` and ≤ `lid_pot_max` (the measured bushing's limit) [C3-S6] |
| At the toggle | probe | ≤ the measured panel limit; target and fail line `lid_toggle` [C2-Ho3] |
| Placement | sketch measurement | knobs in a line parallel to the strings; ≥ `ctrl_string_min` from the high E; rims ≥ `ctrl_edge_min` from the edge; seat tilt ≤ `knob_tilt_max` [D-053, E1-M8] |
| Wire channels | rays along each channel line | the shank's path back out is air; ≥ `chan_cover_min` of wood over the hole; it lands above the target floor + bit radius [C2-W5] |
| Through features | list | the vibrato opening, neck screw holes and pot holes line up from both sides [C1-L11] |

**Machining** (all GUI)

| Row | How | Target |
|---|---|---|
| Minimum radius | Minimum Radius Analysis at `min_radius_checks` and `r_ball` | flagged hollows listed, each accepted or raised (OPEN-18) [D1-S1, B2-C5] |
| Reach | Accessibility from +Z and −Z | every face green from one side, except by-hand features [B2-C3] |
| Undercuts | Draft Analysis from +Z | no negative draft on the carve [B2-C4] |
| Slope map | Draft, banded at `slope_bands` | for the shop conversation; re-band at the shop's angle (P20) [C0-3, D2-D2] |

**Fit, mass and shop geometry**

| Row | How | Target |
|---|---|---|
| Interference | P13 | none at any travel state [B2-C2] |
| Weight, balance | P15 | whole guitar against `target_guitar_kg`; t ≥ `balance_t_min` [D-043, C2-Ba2] |
| Origin | sketch measurement | the origin on the string centreline. The body's bounding-box centre is `bbox_offset_x` bass-side of it, so "centre of stock" is the wrong zero [C1-S1]. Pins and the flip are P28, pinned (OPEN-04) |

## P8. Strength: is it strong enough, can the arm or horn be thinner?

**When:** "is it strong enough?"; "thin the arm"; "make the horn thinner"; Josh quotes a strength result; horn rows moved in P5; a horn or the armpit moved in P7; the wood changed in P12.
**Cost first:** the fine mesh takes 5–10 minutes a run and real usage. On offset-fly Josh stopped routine runs (D-116): run P8 only when he asks, or raise it once when a change thins a horn or the armpit well beyond what was tested.
**Reads:** this section; `tools/strength/` and the results in `<project>/design/strength/`; `horn_force_min`, `horn_ref_force`, `horn_bass_pinch`, and "Words" in `<project>/design/parameters.md`; OPEN-09 and OPEN-10; D-038, D-115 and checks C-9, C-12, C-13.

**What we know** (finite element analysis, FEA, 13–14 Dec) [E1-T05, E1-M4]:
- `tools/strength/fea.py` is a free solver: orthotropic wood, grain along the body, Wood Handbook values. Checked against beam theory by `check_beam.py`: deflection within about 1.4%, root stress within about 5%.
- `horn_test.py` meshes the upper bass body (design x < 20, y < −150; `--cut-y` moves the cut), held where it's cut off, with the neck pocket beside the horn. Its top is a flat horn (thickness t beyond its root, blended over 30 mm), a soap film between edge heights (`--edges`), or a measured or proposed top (`--surface`). It applies 150 N at the strap button: knocks on the face and the side, and strap pulls along the horn and 45° toward the player.
- The face knock at the narrow part on the cutaway side, near design (−92, −262), at the surface, is usually the weakest case. A strap pull along the horn is far from it at the narrow part (about 18 kN), but at the elbow and toward the player strap pulls come within reach (2.4–2.8 kN on G, fine mesh), so they are judged too (D-115).
- **The reference** is the pre-option-C horn (`og_revisited_2_final`, kept as `<project>/design/strength/ref_outline.json`), uncarved, in alder. Its breaking forces are made per mesh setting (`horn_ref_<mesh>.json`; `horn_ref_force` gives the two standard ones). That's D-038's "today's strength" as D-071 settled it (check C-9); since D-115 its ratios are for information only (check C-13).
- **Horn C, alder, face / sideways (kN):** 44 mm 3.2 / 3.3; 36 mm 2.2 / 2.7; 30 mm 1.6 / 2.1; 26 mm 1.3 / 1.8; 22 mm 1.0 / 1.5. The 36–22 mm runs are in `horn_results.json`; the 44 mm figure is from the 13 Dec journal.
- **Retired 14 Dec (D-111, then D-115):** the thickness minimum `horn_t_min`. On 13 Dec, horn C's narrow part needed at least `horn_t_min` for its wood, confirmed by direct runs on 13 Dec at four thicknesses in all three woods (`horn_results_og_revisited_2_hornC_38_40_32_28.json`). The face knock governs, interpolated between the two runs that bracket the reference; sideways knocks need less. Re-run for any design change that touches the horn.
- **Mesh check, 14 Dec** [tested]: the 13 Dec figures came from one coarse mesh (`--lc 5`, 5 layers) and were never checked for convergence. Refining the mesh at the narrow part moved the reference horn's breaking force from 2.15 to 2.17 to 1.87 kN (face knock; 5, 3 and 2 mm pieces), and small changes in how the outline is sampled moved it by 4–10%. The ratio between two horns on the same mesh moves less (today's horn over the reference, face knock: 1.65, 1.57, 1.57 at 5, 3 and 2 mm; sideways 1.64, 1.43, 1.58). So never compare forces from different mesh settings, and decide on the fine mesh: D-111 passed at 1.15 times the reference on both meshes; D-115 replaced it the same day with an absolute floor of 100 kg on the fine mesh, which absorbs the spread with room to spare. A 1.5 mm, 10-layer mesh overflows memory on a 32 GB laptop (the direct solver's fill-in): don't. `horn_test.py` now reads the project's outline (no sandbox), takes carved tops (`--edges`, `--surface`) and mesh settings (`--lc`, `--fine`, `--layers`); `horn_sheet.py` draws results at true scale.
- **Running it, 14 Dec** [tested]: run `--check` in the background (`nohup … &`); the coarse mesh takes about 30 s, the fine about 5–10 min, two at a time slow each other. Keep the Mac awake: one run took 27 min of clock for 25 s of work because the laptop slept. Decide on the fine mesh: it found a hot spot on the top of option G's wrist that the coarse mesh smeared out (face knock 2.55 → 1.97 kN, ratio 1.19 → 1.05).
- **The elbow (strap pulls), 14 Dec** [tested]: Josh worries most about a strap lock pulling the horn, at the armpit where the arm's underside meets the body. `horn_test.py` now pulls the strap button along the horn and 45° toward the player, and reports the force at which the armpit (within 30 mm of `waist_bass`) reaches the wood's strength along the grain (MOR) or across it (tension across the grain, `Tperp`, about 2.9 MPa for alder): coarse mesh, alder. Uncarved: 8.4 kN along the horn (across the grain governs), 3.6 kN toward the player. Proposal A: 6.5 / 3.1 kN. With the armpit edge at 21 mm, standing in for the scoop: 4.3 / 2.3 kN, about 230 kg of pull. Judged by D-115's floor like every other case; extend the region with `--cut-y` (−60 checked; no reference needed for absolute forces this far above any strap load). Not modelled, by choice: the strap-button screw pulling out (Josh, 14 Dec: standard practice in an alder body, not worth the effort).
- **Limits:** wood varies 20–30% board to board, knocks aren't static loads, and the strap-button hole and grain runout aren't modelled. **Edges are square: the round-overs (S9–S10) and the crease and scoop (S8) aren't in the model yet**; model the round-overs in `horn_test.py` before the re-runs after S8 and S10 (C-12). The model covers the bass horn only; the treble horn needs its own region (C-12).
- **Retired:** the "pinch mm-equivalent" index. It skipped short horns, measured only the treble horn's tip, and overstated carved strength by about a fifth [E1-T05].

**How to run it** (outside Fusion, in the venv that holds gmsh, scikit-fem, meshio and shapely):
```bash
cd ~/Documents/dev/fusion-luthier/plugins/fusion-luthier/tools/strength
PY=~/Documents/ci-sandbox/shape-tooling/.venv/bin/python
$PY horn_test.py --surface <project>/fusion/state/top_grid.json --label <name> --check     # the carved horn, both meshes
$PY horn_test.py --edges mouth=40,inner=38,tip=30,outer=28,armpit=22 --label <name> --check  # a proposed carve
$PY horn_test.py flat 44 40 --label <name>                                                    # a flat horn, coarse mesh only
python3 horn_sheet.py <sheet name> "<label line>" <result label> ...                          # true-scale sheet
```
- It reads the project's outline (`<project>/design/outline/design.json`, through `tools/outline/hobby.py`) and writes `<project>/design/strength/horn_<label>.json`. `--design PATH` tests another outline in the editor's format.
- `--check` runs the top on the **coarse** mesh (5 mm pieces, 5 layers: about 30 s) and the **fine** mesh (2 mm at the narrow part, 8 layers: about 5–10 min), each against the reference made on the same mesh (`horn_ref_<mesh>.json`), and prints the weakest breaking force against `horn_force_min` (D-115), with the ratios to the reference for information. For a new mesh setting, make its reference first: `--make-ref --design <project>/design/strength/ref_outline.json` plus the mesh flags.
- `--edges` builds the smoothest top (a soap film) between the given edge heights and 44 mm round the pocket's closed end. Any crowned top with the same edges has at least this much wood, so a pass holds for it. `--surface` reads the Form's real heights from `fusion/checks/top_grid.py`'s output.
- It hard-codes `t_blank` (44) and today's pocket depth (15.9, OPEN-01). If either changes, update the tool, then remake the references.

**Steps:**
0. **If Josh quotes a result** ("the test says the horn can be 34 mm"), find it first: the results files in `<project>/design/strength/`, `horn_force_min`, and the log. If his figure differs from the record, show both, say where each came from, and ask which he means (`docs/working-with-josh.md`, rule 7). Don't act on either until he answers.
   Done when: the figure is found in the record, or Josh has said which one holds.
1. **Pin down the request:** which horn ("the arm" is usually the bass horn: `<project>/design/parameters.md`, "Words"), thinner how (in plan, the outline's width; or in thickness, the carve), by how much, and why (look, weight, feel).
   Done when: Josh confirms horn, kind and amount.
2. **Measure what's there:** probe the horn's thickness across its narrow part and its root in Fusion. Take the minimum as t [judgement]. **Before the dome is carved** there's no carved top to probe: test the proposed edge heights (`--edges`) instead.
   Done when: t is recorded, with a plan picture showing where it was measured (or, before the rebuild, the editor outline named).
3. **Run the test** with `--check`: the real carved top (`--surface`) once there is one, or the proposed edge heights (`--edges`) before, in the wood in question.
   Done when: face and sideways breaking forces are recorded on both meshes.
4. **Judge it** by the project's rule. On offset-fly: **pass when every load case breaks at `horn_force_min` (100 kg, about 1 kN) or more on the fine mesh** [D-115]: the knocks, the strap pulls, and the elbow. Report the ratio to the reference beside it, for information; never compare forces from different mesh settings. (D-111's ratio rule, at least 1.15 times the reference on both meshes, was replaced the same day.)
   Done when: the weakest case is reported to Josh in kilograms (rule 11), with the picture from step 2 (`horn_sheet.py`). Show where it measured before calling a horn weak [E1-M4].
5. **If it passes:** make the change: the outline through P7, the carve through a new proposal and rough-in (P5), or the crease parameters (P6). Then repeat steps 2–4 on the result.
   Done when: the re-run passes the project's rule.
6. **If it fails and Josh still wants it thinner,** give him the options that worked before: widen the horn in plan, as options C and D did, or a stiffer wood (P12, OPEN-10). A horn below the project's rule is his call, logged as an accepted risk with his words.
   Done when: Josh has chosen, and it's logged.
7. **The treble horn** isn't in the model. Extend the test's region before claiming anything about it [E1-T05].
   Done when: the region is extended, or the question is logged as open.

**Log:** in `<project>/decisions/log/`: horn, t or the top tested, wood, each case's breaking force on each mesh, the ratios for information, and the caveats. Update OPEN-09 if this was its trigger.

## P13. Does this part fit?

**When:** "does this part fit?"; a new or swapped part (P10, P11); the parts gate (P17).
**Reads:** the part's drawing in `<project>/parts/drawings/`; its parameters and their status.

1. **Build the dummy** from the drawing as its own `HW_` component, in place from layout points by script, never dragged [E3·3 pp.45–46]. Cuts leave it alone because every cut sets `participantBodies` [A2·39]. Give the vibrato its travel states: at rest, full dive, full pull-up.
   Done when: the dummy exists at each travel state.
2. **Interference:** ask Josh to run Inspect > Interference with each dummy at each state. Measure the clearances by script with `measureMinimumDistance`.
   Done when: no interference, and each clearance printed.
3. **Corners:** each route's corner radius ≤ the part's own corner radius, or the part sits proud [B2-R6].
   Done when: each pair is listed.
4. **Depth:** each cavity is deeper than the part's depth behind its panel or cover, with room for wires; pickup mounting screws are about floor-to-cover-top plus 10 mm [C2-P5, H1 §5].
   Done when: each depth is printed against the part's.
5. **Heights:** a centreline Section Analysis with the neck, board, frets and bridge dummy (the stack-up row in P14) [C2-H4].
   Done when: the string line's height at the saddles is printed.

**Log:** each clearance with the part's status tag. Values tagged "drawing" are checked again at the parts gate (P17) [D-022].

## P15. Weight and balance

**When:** "what does it weigh?"; "will it neck-dive?"; after any change to the dome, outline, cavities or wood.
**Reads:** `<project>/design/parameters.md` (`rho_alder`, `kg_neck_hw`, `kg_neck_hw_real`, `target_guitar_kg`); `<project>/parts/parts-list.md` for weighed parts.

1. **Density:** once the blank arrives, set `rho_alder` to its weighed mass ÷ its volume (P17) [C3-N-J]. Until then, `rho_alder` is red alder's average [D-043].
   Done when: the density's status is stated in the report.
2. **Body mass** = body volume × `rho_alder` (`inspection.md`).
   Done when: printed in kg, with its density and what it includes [E1-T03].
3. **`target_guitar_kg` is the whole guitar,** not the body [D-043, C3-S2]. Report the guitar twice: body + `kg_neck_hw` (the brief's rule), and body + `kg_neck_hw_real` (realistic) [C3-S3]. Once parts are weighed, sum the parts list instead [C2-Ba1].
   Done when: both totals are printed against `target_guitar_kg`.
4. **If it's over:** reaching `target_guitar_kg` with real hardware needs a body of about 1.0–1.1 kg [C3-W]. That's OPEN-11, Josh's call; don't carve wood away unasked.
   Done when: reported, with a pointer to OPEN-11.
5. **Balance:** centre of mass from each component's volume and density, plus point masses for the weighed parts. Strap points: A on the back of the bass horn, B at the tail. With CoM the centre of mass, t = (CoM − A)·(B − A) / |AB|². **Pass when `balance_t_min` ≤ t < 1**; the margin is judgement [C2-Ba2]. C2's estimate is in `balance_t_min`'s note.
   Done when: t is printed, with the masses used.
6. **After the neck is made,** find its balance point on a dowel and replace the estimate [C2-Ba4].
   Done when: the measured point is in `<project>/parts/parts-list.md`.

**Log:** in `<project>/decisions/log/`: the body mass, both totals, t and the density's status.
