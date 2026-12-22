# Parameters: every value for this guitar

The one place this guitar's numbers live, apart from the outline's points, which live only in `<project>/design/outline/design.json`. Playbooks cite a value by its name (`pocket_d`), never by the number. Names in backticks are the Fusion user-parameter names.

**Source tags:**
- `drawing`: a maker's drawing or data sheet (part not in hand yet);
- `estimate`: derived, scaled or judged, so confirm before it sets a cut;
- `measured`: measured on the real part or body (none yet: nothing is bought);
- `decision D-0nn`: a settled decision in `<project>/decisions/DECISIONS.md`;
- a research ID such as `C2-H4` (finding, see `research/README.md`) or `C2 §2.5` (section).

**Open values** say **open** and point to `<project>/decisions/OPEN.md`. Don't choose them, and don't load them into Fusion.

**The Fusion column** says which rows P34's stage S1 loads as Fusion user parameters (P21 does the same for the neck block):
- **yes:** every name in the row has one settled number or an expression, and a stage script reads it to build geometry. "About", "(start)" and "(default)" values count as settled for modelling; their status comment says what they are.
- **no:** open, proposed or not set; a range or a choice; a list or a point; text; a check target or a record. A feature that needs a "no" value waits until Josh settles it (its OPEN item's Raise line says when). If Josh wants to model ahead, load it under its own name at a value he gives, with the comment `status: placeholder`, and the state report lists it until it's replaced. A row of a part's several sizes (a dummy, a route) is split into single-value names, each set to yes, by the stage that first needs it.
- When P33 or P17 settles a row to one number, set it to yes.
- **placeholder `v`:** a provisional single value for modelling ahead of a decision or a measured part (D-126, 15 Dec: routes and holes for the shop meeting). The stage that needs it (S11–S13 today) loads it with the comment `status: placeholder`; S1 skips it, and the state report lists it until P33 or P17 replaces it. Each such row says why it is provisional.

**Words.** "The arm" in Josh's words is usually the bass horn (D-040's "bass arm"); `arm_socket` and `arm_d` are the vibrato arm; a forearm bevel uses `bevel_*`. A horn's "thickness" is top to back (judged by strength, `horn_force_min`); its "width" is in plan (`horn_bass_pinch`). Ask which, if it isn't clear.

**Changing a value:** if it records a decision, run P33 (`playbooks/decisions.md`); if it comes from a measurement, run P17. Then log it in `<project>/decisions/log/`. The flex test's ranges (`flex_min`, `flex_max`) are in their own group near the end.

**Frames.**
- **Design frame** (this file, `design.json`, the research): mm; x = 0 on the strings, bass side negative; y = 0 at the theoretical scale point, `scale` from the nut, uncompensated; the neck toward −y; z = 0 on the back.
- **Fusion frame:** Z up, the neck toward +Y, so Fusion y = −design y. That's a mirror image, so directions become −θ: work out normals and "outward" in the Fusion frame. The API works in cm and radians.
- **Gotoh stud frame** (H1): origin where the stud line meets the centreline, +y toward the tail. Design y = stud-frame y + `stud_y`.
- **Neck frame** (B3): x along the centreline from the nut slot's fret-side face; z = 0 on the glue plane.

| Name | Value | Unit | Fusion | Source | Note |
|---|---|---|---|---|---|
| **Fusion project** | | | | | |
| `fusion_project` | fusion-luthier | — | no | decision D-019 | Fusion project (folder) the design is saved in; chosen at the rebuild's first save |
| `fusion_doc` | offset-fly | — | no | decision D-019 | name of the rebuild design, set at P34 step 0. "Untitled" never qualifies: the old reference design is "Untitled" today, and scripts refuse to write until the active, saved document has this name |
| **Scale and layout** | | | | | |
| `scale` | 647.7 | mm | yes | decision D-061 | 25.5"; nut to design y = 0 |
| `frets` | 22 | — | yes | decision D-061 | |
| `fN` | `scale - scale / 2 ^ (N / 12)` | mm | yes | B3 §4.1 | nut to fret N; a script writes all 22 |
| `f1` / `f12` / `f22` | `fN` at N = 1, 12, 22 (36.35 / 323.85 / 465.95) | mm | yes | B3 §2.3 | computed; the fret script writes them |
| `fb_end` | 472 | mm | yes | B3 §2.3 | board end, between slots 22 and 23; design y ≈ −175.7, about 17 mm clear of the neck pickup route |
| `stud_to_nut` | 641.35 ± 0.2 | mm | no | C2-B5 | check target: `scale` − abs(`stud_y`) |
| `pu_y_neck` | −140 | mm | yes | decision D-030 | neck pickup centre (`design.json` `pickups.neck_y`) |
| `pu_y_bridge` | −44 | mm | yes | decision D-030 | bridge pickup centre (run brief `offset-fly.json`, inherited by the design) |
| **Body and blank** | | | | | |
| `t_blank` | 44 | mm | yes | decision D-035 | finished thickness: back z 0, top datum z = `t_blank` |
| `blank_stock` | 1¾" (44.5), two-piece alder from 8/4 | mm | no | decision D-035 | arrives thicker and is faced first, the shop's call [C1-S3]; 14 × 20½" (356 × 521 mm) fits with room to hold down (TODO 12 Dec) |
| `blank_t_raw` | — | mm | no | measured | blank thickness as received, at 6–8 points (P17); the depth-table header |
| `body_w` × `body_l` | 310.5 × 438.4 | mm | no | decision D-030 | outline bounding box (`check.json`) |
| `body_area` | 865.6 | cm² | no | decision D-030 | outline area (`check.json`) |
| `bbox_offset_x` | 2.3, bass side | mm | no | estimate | bounding-box centre vs the string centreline, from `outline.svg`'s extents (C1 got about 1.9 from the knot points alone [C1-S1]): never zero on "centre of stock" |
| `bridge_min` | 44 | mm | no | decision D-089, D-093 | flat bridge seat at `t_blank` over the plate and block: about 3 mm under a 41 mm block (VS-100N), 2 mm under the 42 mm backup |
| `z_top_saddle` | 42.94 | mm | no | estimate | carved top at (0, 0) in drafts 10–11; feeds the stack-up. Re-measure on the Fusion body |
| `rho_alder` | 0.45 | g/cm³ | no | decision D-043 | red alder about 450 kg/m³ [B2·23]. Weigh the blank and correct it [C3-N-J]. `design.json`'s 0.38 is stale (OPEN, check C-3) |
| `wood_alder` | SG 0.41, MOE 9.5, MOR 68 | —, GPa, MPa | no | estimate | Wood Handbook at 12% moisture (`tools/strength/fea.py`) |
| `wood_soft_maple` | SG 0.54, MOE 11.3, MOR 92 | —, GPa, MPa | no | estimate | same source; for OPEN-10 |
| `wood_hard_maple` | SG 0.63, MOE 12.6, MOR 109 | —, GPa, MPa | no | estimate | same source; for OPEN-10 |
| **Outline** | | | | | |
| outline points | `<project>/design/outline/design.json` (`landmarks` and `extra`) | mm | no | decision D-030 | the one source for the named points (x, y, tangent direction, tension) until OPEN-13 settles it; P7 changes them. Not copied here |
| `outline_tol` | 0.85 | mm | no | decision D-044, superseded by D-104 | was the largest deviation allowed for a fitted Fusion spline; Fusion now gets an exact copy, so this only bounds the check that the copy matches the drawing |
| `outline_min_r_out` | 6.5 | mm | no | decision D-106 | smallest radius for an outside corner of the outline: a 1/4" (6.35 mm) round-over bit can follow it |
| `outline_min_r_in` | 7 | mm | no | decision D-106 | smallest radius for an inside curve of the outline: a 1/2" (6.35 mm radius) bit cuts it, with margin [B2] |
| **Horn strength** | | | | | |
| `horn_bass_pinch` | 36.7 wide, 89.2 long, index 3.89 | mm | no | decision D-030 | `check.json`; the index is a quick screen only [E1 M4] |
| `horn_treble_pinch` | 24.0 wide, 39.4 long, index 3.82 | mm | no | decision D-030 | `check.json`; the stub tip only, not a weakness (log 12 Dec) |
| `horn_index_min` | 3.8 | — | no | decision D-001 | run brief's screen line; the strength test (FEA, finite element analysis) governs, by `horn_force_min` (D-115) |
| `horn_t_min` | **retired 14 Dec** (was alder 39, soft maple 30, hard maple 27) | mm | no | decision D-111, D-115 | replaced by `horn_force_min` (via `horn_ratio_min`, itself retired): the 13 Dec figures came from one unchecked mesh (P8, "Mesh check") |
| `horn_force_min` | 0.98 (100 kg) | kN | no | decision D-115 | every load case's breaking force on the fine test mesh (`horn_test.py --check`): face and side knocks, strap pulls along the horn and toward the player, at the narrow part and the elbow |
| `horn_ratio_min` | **retired 14 Dec** (was 1.15) | — | no | decision D-115 | the ratio to the reference is reported for information only |
| `horn_ref_force` | coarse mesh: face 2.15, sideways 2.22; fine: face 1.87, sideways 1.96 | kN | no | estimate (FEA, 14 Dec) | the pre-C horn (`design/strength/ref_outline.json`), uncarved alder, at its bending strength, with the floor under the neck: `design/strength/horn_ref_lc5_L5.json` and `horn_ref_lc5_L8_f2.json`. Ratios to it are for information (D-115), and only on the same mesh. The 13 Dec 2.5 / 2.7 came from a slightly different outline sampling |
| **Floors and clearances (checks)** | | | | | |
| `floor_pocket_min` | ≥ 24; ≥ 23.5 if `pocket_d` is 20.5; fail < 18 | mm | no | C2-H4 | wood under the pocket floor; a house rule (run brief: warn 24, fail 18; builders report 10–18, a Fender about 28.6) [E1-M7] |
| `floor_armpit_min` | ≥ 20 | mm | no | estimate | at the bass waist edge, inside the round-over; a house rule (TODO 12 Dec proposal) [E1-M7] |
| `floor_jack_min` | ≥ 25 | mm | no | estimate | edge thickness at the side jack, kept flat there; a house rule (TODO 12 Dec) [E1-M7] |
| `edge_warn` / `horn_tip_warn` | 6 / 12 | mm | no | estimate | run brief: thinner edges chip, thinner horn tips snap |
| `min_wall` | 4 | mm | no | estimate | wood between neighbouring routes (pocket ↔ neck pickup, slot ↔ bridge pickup, cavity ↔ spring cavity) [B2-C1]; the old editor's wall check (`hardware.apply`, `wall_mm`). The pinned stock frame (P28) sets its own value with the shop |
| `ctrl_edge_min` | 30 | mm | no | decision D-053 | every knob or toggle rim from the edge; keep out of the outer ~25 mm |
| `ctrl_string_min` | 50 | mm | no | decision D-053 | control cluster from the high E string (volume today 55) |
| `knob_tilt_max` | 3.5 across 25 (about 8°); bad past 5 | mm | no | estimate | knob seat tilt on the carve (TODO 12 Dec) |
| **Dome, crease and edges** | | | | | |
| `form_plane` | about 360 × 490, overhang ≥ 25 | mm | no | B1 §8 | Form start plane. As built at S6 (14 Dec): 375.2 × 498.8, 30 past the outline's box, centred across on the strings (`s06_dome.py`) |
| `form_cage` | 6 × 8 faces (or 8 × 8); cap about 8 × 10 | faces | no | C0; B1-Rec1 | grow by whole loops only. As built at S6: 8 × 8, with a level spine 0.1 under `t_blank` as the start (`s06_dome.py`). **As built after the rough-in (14 Dec, option G, `s06b_rough_in.py`): 10 × 9 faces**, whole loops at x ±65 and a row at y +40 (design), handles from `design/dome/dome_G.json` |
| `dome_rough_in` | option G: edges mouths 40, bass horn inner and wrist 42, tip 35, pt_1 34, bass shoulder 31, armpit 33, lower bass bout 25, tail 38.5, lower treble bout 37, treble waist 37 (pt_3 36.5, pt_2 35), treble shoulder 31, treble horn tip 28, treble cutaway 38; built along rays from the bridge plate (fan ±12°), crown 2.0, plate weight 150, no cover-rim floors | mm | no | decision D-108, D-112–D-114 | the heights before the round-over that the rough-in used (`tools/dome/propose.py dome_G --radial --crown 2.0 --loops --loop-y 40 --plate-w 150 --no-floors`; `design/dome/dome_G.json`, M04). They replace draft 11's `edge_h_*` as the shape's source; change them through `propose.py`, never by hand in Fusion |
| `edge_h_horn_bass_inner` | 40.0 | mm | yes | estimate | draft 11's edge heights above the back, before the round-over: **starting heights** for the Form's outer rows, not targets. Josh shapes from them freely, and no check compares against them [D-006, D-039] (archive v1 §1.5) |
| `edge_h_horn_bass_tip` | 33.0 | mm | yes | estimate | as above |
| `edge_h_shoulder_bass` | 30.0 | mm | yes | estimate | as above |
| `edge_h_waist_bass` | 27.0 | mm | yes | estimate | armpit edge |
| `edge_h_bout_bass` | 23.0 | mm | yes | estimate | lower bass bout |
| `edge_h_mouths` | 38.5 | mm | yes | estimate | both neck mouths |
| `edge_h_tail` | 38.5 | mm | yes | estimate | |
| `edge_h_bout_treble` | 37.0 | mm | yes | estimate | lower treble bout |
| `edge_h_waist_treble` | 36.0 | mm | yes | estimate | |
| `edge_h_shoulder_treble` | 24.0 | mm | yes | estimate | |
| `edge_h_horn_treble_tip` | 23.0 | mm | yes | estimate | |
| `edge_h_cutaway_treble` | 36.0 | mm | yes | estimate | |
| `crease_a1` | 44 | ° | yes | decision D-040 | plan direction measured from the +x axis in the design frame, as B1 §2 and the v1 playbook give it (so 90 − `crease_a1` from the centreline; `crease_a2` likewise). First line along the bass arm's underside (horn C's underside runs straight at about 43° from −135, −224 to −113, −203); draw it collinear with the projected outline edge [E1 M3] |
| `crease_l1` | 50 | mm | yes | decision D-040 | length of that first line |
| `crease_r` | 40 | mm | yes | decision D-040 | tangent arc |
| `crease_a2` | 112 | ° | yes | decision D-040 | second line, down the waist |
| `crease_y_end` | −40 | mm | yes | decision D-040 | where the line ends and fades |
| `crease_tilt`, `scoop_r`, `scoop_depth_edge`, `fade_r_start`, `fade_r_mid`, `fade_r_end` | **option L10 (D-117):** scoop depth at the edge up to 10, capped so the bass edge only falls; the lower bout eased 2 down; fade from 45% of the crease; blend radius 2 at the arm, 6 through the curve (to 55%), widening to 40; the hollow runs on 90 past the crease's end and 12 past the edge at the arm | mm | no | decision D-117 | `tools/dome/crease.py crease_L10 --depth 10 --edge-follow --bout-drop 2 --fade-from 0.45 --widen-from 0.55 --r-start 2 --r-mid 6 --r-end 40 --end-run 90`; the Fusion cut (S8) builds from these, never a single sweep |
| `edge_r_top` | 12.7 (1/2") along the body; eases to 4.8 (3/16") at both horn tips (on the treble horn from its armpit), 6.35 (1/4") round the bass horn's elbow, 9.5 (3/8") along the low bass side, 3.2 (1/8") where the crease meets the edge | mm | no | decision D-119, D-120, D-122; built in M07 (exact knots in `fusion/scripts/s10_top_roundover.py`) | top round-over. The crease junction may change (the scoop streaks, log 15 Dec) |
| `edge_r_back` | 12.7 (1/2") along the body; 4.8 (3/16") at both horn tips, 6.35 (1/4") round the bass horn's elbow, 9.5 (3/8") along the low bass side, 3.2 (1/8") by the neck screws | mm | no | decision D-119, D-120, D-122; built in M07 (exact knots in `fusion/scripts/s09_back_roundover.py`) | back round-over, its own feature; the back stays flat round every ferrule |
| `belly_angle`, `belly_depth`, `belly_start_y`, `belly_end_x` (a forearm bevel: `bevel_*`, the same set) | not set | °, mm | no | — | only if Josh adds a belly cut or forearm bevel (P9); none planned. Production depths unpublished [B1-C8] |
| **Neck pocket and joint** | | | | | |
| `pocket_w` | 56 | mm | yes | decision D-034 | `design.json` `pocket_width_mm` |
| `pocket_d` | **open**: 15.9 in Fusion (M09); 19.5 in the print model (D-129); 19.5–20.5 proposed | mm | placeholder 15.9 | OPEN-01 | the cut depth waits for the measured bridge; the options and their trade-offs are in OPEN-01 |
| `pocket_r` | 6.35 | mm | yes | estimate | pocket end corners; end-corner cutter ≤ 12.7 [B3-K5] |
| `pocket_end_y` | −176 | mm | yes | decision D-034 | pocket's closed end (run brief) |
| `heel_end_y` | `pocket_end_y` (−176) | mm | yes | C2-H5 | Fusion expression `= pocket_end_y`; the lever for the pitch in the stack-up |
| `heel_len` | about 72 | mm | no | C3 §1 #7 | pocket end to the NiteFly arc |
| `tongue_tip_y` | −248.3 | mm | yes | decision D-034 | floor under the neck, arc tip, about fret 16.6 |
| `tongue_apex_x` | −10 | mm | yes | decision D-034 | arc apex offset (`design.json`) |
| `pitch` | 1 | ° | yes | decision D-032 | on the heel; the floor is flat [D-033] |
| `heel_thk` | **open**: 25 at the body end today (23.7 at the arc) | mm | no | C2 §2.2; OPEN-01 | tied to `pocket_d` by the stack-up; a thinner heel is one of OPEN-01's options |
| `heel_w` | `pocket_w` (56) | mm | yes | decision D-034 | Fusion expression `= pocket_w` |
| `heel_end_r` | `pocket_r` (6.35) | mm | yes | estimate | Fusion expression `= pocket_r` |
| `heel_blend` | about 12.7 | mm | yes | Koch p.163 | where the neck's back carve starts, measured toward the nut from where the body edge crosses the neck (the NiteFly arc) |
| `pocket_clr` | 0 (proposed) | mm | no | OPEN-05 | pocket at nominal, heel sanded to fit (Thorn) [D1-C8] |
| `heel_over` | 0.2–0.4 a side (proposed) | mm | no | D1-C8 | heel oversize to hand-fit; OPEN-05 #9 |
| `screw_across` | 38.1 | mm | yes | decision D-034 | rear pair spacing |
| `screw_rear_from_end` | 9.5 | mm | yes | decision D-034 | rear pair from the pocket end |
| `screw_front_bass_x` / `screw_front_treble_x` | −14.5 / 8.8 | mm | yes | decision D-034 | front pair on the arc |
| `screw_inset` | 14 | mm | yes | decision D-034 | front pair: the shortest distance from each screw to the NiteFly arc (`design.json`), not a distance along the strings, which put the treble screw 10 mm off [A3, 13 Dec]; split out at S4 for `LAYOUT_neck_joint` |
| `screw_edge_margin` | 10 | mm | no | decision D-034 | `design.json` |
| `screw_pos` | rear ±19.05, −185.5; front bass −14.5, −232.36; front treble 8.8, −216.7 | mm | no | decision D-034 | `check.json`; 27.5–28.1 mm of wood under each |
| `screw_front_bass_y` / `screw_front_treble_y` | −232.36 / −216.7 | mm | yes | decision D-034 | front pair's design y (`check.json`), split out at S4: Fusion's API won't tie a point to the projected arc by a tangent, so `LAYOUT_neck_joint` places them by value and reports their distance to the arc (≥ `screw_inset`) |
| `clear_d` | 4.8 | mm | yes | C2-Ho10 | body clearance (3/16"), lightly countersunk on the back |
| `pilot_d` | 3.6 | mm | yes | B3·47 | neck pilot in roasted maple (StewMac 3.2 for plain maple) |
| `neck_screw_len` | 32–35 | mm | no | estimate | E6 §1 #4: tip ≥ 3 mm short of the board glue line. Measure the ferrule and heel |
| `ferrule_d` | about 15 | mm | no | Koch p.23 | round neck ferrule, about 4 mm thick, in a 15–16 mm counterbore; estimate until the ferrule is bought (OPEN-23) |
| `ferrule_seat` | about 4 | mm | no | estimate | the ferrule's seat depth (its thickness under the flange) [Koch p.23]; measure the part [E6, B3-K8] |
| `ferrule_cb_d` / `ferrule_cb_depth` | 15–16 / `ferrule_seat` (about 4) | mm | placeholder 15.5 / 4 | estimate | the counterbores on the back of the body, so the ferrules sit flush [Koch p.23]; final from the ferrule bought (OPEN-23) |
| **Pickups and wire** | | | | | |
| `pu_l_bridge` × `pu_w_bridge`, `pu_r_bridge` | 87.3 × 36.5, 4 | mm | yes | decision D-051 (`pu_r_bridge`: estimate) | bridge route, the standard soapbar size; the corner radius is checked against the cover's corners |
| `pu_l_neck` × `pu_w_neck`, `pu_r_neck` | `pu_l_bridge` × `pu_w_bridge`, `pu_r_bridge` | mm | yes | decision D-051 | neck route: Fusion expressions, so the two match until a part for one position differs (P11) |
| `pu_clr` | 0.85 | mm | no | decision D-051 | route over the cover, a side: the standard route over an 85.6 × 34.8 cover. When P17 measures a cover, route = cover + 2 × `pu_clr` |
| `pu_d_bridge` | 19 (start) | mm | yes | C2-S5 | from the top datum; final from the stack (OPEN-01) and the pickups bought |
| `pu_d_neck` | 21 (start) | mm | yes | C2-S5 | as above |
| `wire_well_bridge` | about 12 × 20, to z 15 (29 from the datum) | mm | no | C2 §2.4 | hidden in the bridge route at its front wall; a neck-route well is optional. Split for S11 into `well_*` (provisional section below): placed at the route's treble end, so it stays `min_wall` clear of the spring cavity under the route |
| `pu_spring` | 3–8 | mm | no | estimate | spring or foam under the pickup [C2 §2.3] |
| `pu_rim_below_top` | ≥ 2 | mm | no | C2-P4 | cover rim below the carved surface |
| `string_to_floor` | ≥ 30 (≥ 34 for tall P-90s) | mm | no | C3-S5 | low E string to each route floor |
| `pu_screw_len` | floor to cover top + 10 | mm | no | C2-P5 | pickup mounting screws |
| `string_span` | bridge pickup 52.7; saddles 54.0; neck pickup 49.9 | mm | no | estimate | E to E (`clashes.json`); a 50 mm bridge P-90 leaves each E 1.4 mm outside its pole (OPEN-14) |
| `chan_lead_d` / `chan_ground_d` | 6.35 / 3.2–4.8 | mm | no | C2-W2 | hand-drilled channels, 305 mm (12") aircraft bits |
| `chan_cover_min` | 3 | mm | no | C2 §2.4 | wood above a channel |
| `chan_slopes` | neck→bridge well 14.4–16.0; bridge→cavity 16.5–24.9; ground about 9 (rising) | ° | no | C2 §2.4 | drillable windows; neck→bridge isn't drillable without the well (OPEN check C-8) |
| **Bridge: Wilkinson/Gotoh VS-100N** (D-093; the backup Gotoh 510TS-FE1 is routed in the same envelope; stud frame unless marked) | | | | | |
| `stud_y` | −6.35 | mm | yes | C2-B2 | design y of the stud line (StewMac: 25-1/4" from the nut). Final from the measured saddle travel; if the rear limit is short by Δ, move it Δ toward the tail [C2-B4] |
| `stud_sp` | 56 (measure: 55.6–56.8) | mm | yes | drawing | StewMac gives 55.56, Gotoh's drawing 56.8 at the notch centres; knife edges accept about 55.5–57. Measure the bought VS-100N [F2-16] |
| `stud` | M6 × 23.5 | mm | no | drawing | |
| `insert` | Ø10 × 22.5, knurled | mm | no | drawing | |
| `insert_d` | 9.5–9.8 | mm | placeholder 9.5 | estimate | hole for the insert: measure the knurl [C2 §2.5]. The placeholder takes the small end: a tight hole can be opened by hand, a loose one can't be closed. The VS-100N's inserts are the 510's (Ø10 × 22.5, knurled) [F2-2] |
| `insert_depth` | 24 | mm | yes | C2 §2.5 | from the plate seat, insert flush; CNC from the top |
| `plate_w` / `plate_l` / `plate_t` | 88.8 / 38 / 3.2 | mm | yes | drawing (Gotoh's VS-100N drawing via Amplified Parts, F2-2, read again 15 Dec); provisional (spec sheet, unmeasured) | VS-100N: 88.8 overall (41.2 bass, 47.6 treble of the centreline) over the rear 25.5 mm; the front 12.5 mm is 72.6 wide (36.5 bass, 36.1 treble); arm boss on the treble rear. `plate_t` 3.2 is read from the side view [approximate]. **Was 73.5 (83.5 with the arm boss) / 40 / 2.6, the 510's [H1 §1]** (check C-10) |
| `plate_seat` | union of VS-100N (front 12.5 mm: x −36.5 to +36.1; rear 25.5 mm: x −41.2 to +47.6; y −4 to +34) and 510 (x −36.75 to +36.75, boss to +46.75; y −3.8 to +36.2) | mm | no | drawing; provisional (spec sheet, unmeasured) | flat seat at `t_blank` [D-089]; confirm with P13 on both drawings [F2-16] |
| `pivot_from_front` | 4 | mm | yes | drawing (VS-100N drawing, F2-2); provisional (spec sheet, unmeasured) | stud notch behind the plate front edge. **Was 3.8, the 510's [H1 §1]** (check C-10) |
| `saddle_pitch` | 10.8 (54 E to E) | mm | yes | drawing (VS-100N drawing, F2-2); provisional (spec sheet, unmeasured) | the same on both bridges. VS-100N saddles 10 wide × 31.8 long, 5.6 tall (strings 1 and 6), 6.0 (2 and 5), 6.3 (3 and 4). **Was noted as the 510's saddle, 10.8 × 20 × 6 tall** (check C-10) |
| `block_w` / `block_h` | 64 / 42 (shared envelope) | mm | yes | decision D-093 | VS-100N block 63 × 41; backup 510TS-FE1 64 × 42. Route the envelope of both [F2-16] |
| `block_y` | front 13.7 at the plate (15.7 below the chamfer); rear about 28.7 | mm | no | drawing | the 510's; rear and thickness (about 13) are scaled estimates. **The VS-100N drawing doesn't place its block along the strings: measure it (P17)** before the routes are final |
| `arm_socket` | 510: centre about +39.0, +25.2; nut envelope to x +44.9, y +31.2; insert about 28 below the plate. VS-100N: centre about +38.5, +18.3 (22.3 behind the plate's front edge: 16.7 + 11.2 / 2 on the side view); nut 11.2 across, so about y +12.7 to +23.9; insert about 27–28 below the plate | mm | no | drawing; provisional (spec sheet, unmeasured) | centres and depths are scaled estimates [H1 §1; VS-100N drawing, read 15 Dec]. F2-2's "about 22 mm behind the stud line" reads as behind the plate's front edge |
| `arm_d` | 5.5 | mm | yes | drawing (VS-100N drawing, F2-2); provisional (spec sheet, unmeasured) | Ø5.5 on both bridges (check C-10: the value was the 510's, and is the same) |
| `trem_top_route` | start x ±34, y +11.5 to +35 (68 × 23.5), 28.6 deep | mm | no | estimate | H1's 42 mm-block size, the closer start for the 41/42 envelope [F2-16]. Split for S11 into `trem_top_*` (provisional section below). The VS-100N's plate ends at y +34, so the envelope's rear wall (+35) shows 1 mm behind it at rest |
| `trem_arm_notch` | x +34 to +46, y +17 to +36, 31–32 deep | mm | no | estimate | H1 §1, C3 §3 #2 (the 510). The VS-100N's socket sits about 7 mm further forward (`arm_socket`), so S11's envelope runs y +11.5 to +36 (`notch_*` below); its rear shows 2 mm behind the VS-100N's plate at rest |
| `trem_block_cav` | x ±36 (72 wide; ≥ 66), y +8 to +42, to 4.8 under the top | mm | no | estimate | from the back [H1 §1, C2 §2.1]; split for S12 into `trem_cav_*` (provisional section below) |
| `spring_cav_d` | 15.9 | mm | yes | C2-B1 | from the back (StewMac i-2270) |
| `spring_cav_w` / total rear length | 57–60 forward of the block / about 125–130 | mm | no | estimate | fits under an 86 × 138 cover with ≥ 4 mm margin [H1 §1]; split for S12 into `spring_cav_*` (provisional section below) |
| `claw_screw` | 11.1 from the back; 2.8 pilot | mm | no | C2-B1 | claw screws through the spring cavity's front wall, by hand, 305 mm aircraft bit |
| `dive_max` / `pullup_max` | 12 / 6 | ° | yes | estimate | travel the routes must clear; block bottom swings about 8 mm toward the tail at full dive |
| `float_gap` | **open**: 0 (decked) or 2.4–3.2 (floating) | mm | no | OPEN-12 | rear gap of the plate |
| `sad_min` / `sad_max` | 8.8–10.5 / 11.8–15.5 | mm | no | estimate; provisional (spec sheet, unmeasured) | the string's underside at the saddle, above the plate's underside (the surface the plate sits on), saddles fully down / up [C2-H3]. VS-100N: 3.2 plate + 5.6 saddle decked, 1–1.7 more floating [F2-15]; up = down + 3–5 of height-screw travel (C2's rule). **Was 8.6–10.3 / 12.6–14.3, the 510's.** Measure (P17) |
| `h_sad_lo` / `h_sad_hi` | 2.1 / 3.5 | mm | no | C2-H1 | string height needed over the fret plane at the saddle |
| `witness_targets` | high E 7.9–8.9; low E 9.9–11.4 behind the studs | mm | no | C2-B2 | must lie inside the measured travel less 0.5 mm |
| `sad_rear_lim` | about 10.6 behind the studs | mm | no | estimate | rearmost saddle front edge; the low E is at or past it [C2 §2.1]. Measure |
| `sad_front_lim` | about 2–3 behind the studs | mm | no | estimate | foremost saddle position [C2 §2.1]. Measure |
| **Controls, cavity and cover** | | | | | |
| `vol_x`, `vol_y` | 80.0, 15.0 | mm | yes | decision D-053 | `design.json` |
| `tone_x`, `tone_y` | 80.0, 62.0 | mm | yes | decision D-053 | straight below the volume, 47 apart |
| `toggle_x`, `toggle_y` | 114.6, 38.5 | mm | yes | decision D-053 | |
| `cav_w` × `cav_h`, `cav_r` | 62.0 × 76.8, r 16 | mm | yes | decision D-053 | rear cavity, centre 96.1, 38.5; 16.6 mm wall to the edge, 29 to the Gotoh's rear cavity |
| `cav_x`, `cav_y` | 96.1, 38.5 | mm | yes | decision D-053 | centre of the rear control cavity (`design.json` `hardware.control`); split out at S4 so `LAYOUT_controls` can place the cavity |
| `cav_d` | 35 (start) | mm | yes | estimate | from the back; set from the dome so the lid fits (`design.json` says 40 on the flat body) |
| `lid_min` | 3.2 | mm | no | D1-A1 | wood over the cavity everywhere; the shop's call |
| `lid_pot_max` | about 12–15 | mm | no | estimate | long-bushing pot with an inner nut, about 12 [H1 §5, C3-S6] |
| `lid_toggle` | ≤ 4.5 until measured; then the measured limit | mm | no | decision D-101; C2-Ho3 | the thickest wood the measured mini allows with its nut fully engaged (thread length less washer, nut and any inner nut; P17), never below `lid_min`. The Switchcraft 12120X fallback (D-100) also fits (8.89 mm of thread less its knurled nut, about 3 mm scaled from the drawing). `check.json`'s switch `lid_max` 6.0 is stale |
| `toggle_relief_d` | 22 | mm | yes | decision D-100; Switchcraft 12120X drawing rev B | from the back inside the cavity. Clears the Switchcraft's 17.5 × 12.2 mm frame (21.3 mm diagonal) as well as the mini; 1.5 mm inside the cavity's side wall. The frame's 17.5 mm side and its 32.7 mm lug span run along the cavity's length (lever throws across the strings); 23.5 mm deep below the wood, inside `cav_d` |
| `pot_hole_d` | 10 | mm | yes | C2-Ho1 | through the lid from the top, after the carve; no counterbore |
| `toggle_hole_d` | 6.5 | mm | yes | C2-Ho3 | mini toggle, 1/4" thread |
| `toggle_alt_hole_d` | 12.7 | mm | no | decision D-100; StewMac #1242 | drill-out for the Switchcraft short (15/32-32 bushing), only if the mini fails at the bare-wood mock-up, before the finish. Not modelled |
| `pot_lug_d` / `pot_lug_off` | 3 / 10.4 | mm | yes | C2-Ho2 | anti-rotation lug hole from inside the cavity, or snap the lug off; estimate until the pot is in hand |
| `ledge_w` | 7–8 | mm | placeholder 7.5 | C2-W4 | cover ledge where screws go. At 7.5 the ledge's tail-treble corner comes 9.0 mm from the body edge, inside the back's 12.7 mm round-over (D-042 wants the back flat under the cover): see `design/routes_s11-s13.md` |
| `cover_t` | **open** | mm | no | OPEN-06 | wood 3–4, plastic 2–3 |
| `cover_clr` | 0.2–0.3 | mm | no | B2 §Routes | cover to rebate |
| `foil_t` | 0.065–0.075 a layer (0.07–0.15 on the ledge) | mm | no | C2-W3 | copper tape; doubled at overlaps. Measure the tape |
| `rebate_d` | `cover_t` + `foil_t` + finish if unmasked | mm | no | C2-W3 | |
| `cover_screw_pilot` | 1.6–2.0, 10–12 deep | mm | no | C2-Ho8 | #4 (2.8 mm) screws in alder |
| **Side jack** | | | | | |
| `jack_x`, `jack_y` | 134.4, 83.8 | mm | yes | decision D-056 | lower treble edge |
| `jack_facing` | 45 | ° | yes | decision D-056 | facing out and down; the bore's angle |
| `jack_wall` | 16.6 | mm | no | decision D-056 | edge to cavity (TODO 12 Dec) |
| `jack_bore_d` | **open**: 12 (barrel) or 9.53 (#11) | mm | no | OPEN-08 | by hand; measure the jack bought |
| `jack_spot_d` | 18–19 | mm | no | C2-Ho4 | square to the bore (barrel jack); estimate until the jack is in hand. Use this name only |
| **Strap buttons** | | | | | |
| `strap_upper` | about −95, −315 | mm | no | estimate | back of the bass horn, frets 11.7–12.5 [C2 §2.7]; **open**, OPEN-07 |
| `strap_tail` | about 61, 108 | mm | no | estimate | at the tail point [C2 §2.7] |
| `strap_pilot_d` / `strap_depth` | 3.0 / 24 | mm | yes | C2-Ho7 | S-Lock M screw 4.0 × 22; estimate until the screw size is in hand. Use these names only |
| `strap_spot_d` | 13–14 | mm | no | C2-Ho7 | flat, square to the screw. Use this name only |
| **Tools, machining and finish** | | | | | |
| `r_ball` | 6.35 (default) | mm | no | D1-S1 | finishing ball radius, set from the shop's tool; professionals use 12.7–19 |
| `r_tool` | 3.175 | mm | yes | estimate | smallest flat cutter, 1/4" (ask the shop) |
| `corner_margin` | 0.5 | mm | yes | B2 §Routes | route corner radius ≥ `r_tool` + this |
| `min_radius_checks` | 6.35, 12.7, 19.05 | mm | no | D1-S1 | Minimum Radius analysis bands |
| `slope_bands` | 30, 45 | ° | no | D1 §3.1 | re-band at the shop's angle [D2-D2] |
| `sand_allow` | 0.3–0.4 | mm | no | D1-C7 | hand sanding removes this; leave no more |
| `tol_wood` | ±0.025–0.13 | mm | no | D1-S4 | production router tolerance in wood |
| `finish_t` | **open**: nitro 0.10; wipe-on poly 0.13; Tru-Oil 0.18 a face | mm | no | OPEN-03 | unmasked features only [E5 Proc. 12] |
| **Routes and holes for S11–S13: provisional single values** (D-126; stud frame for `trem_*`, `notch_*` and `spring_cav_*`; design frame elsewhere; every row waits on a measured part or a decision before it can be final) | | | | | |
| `trem_top_x0` / `trem_top_x1` / `trem_top_y0` / `trem_top_y1` | −34 / 34 / 11.5 / 35 | mm | placeholder −34 / 34 / 11.5 / 35 | estimate | top half of the through slot, from `trem_top_route` (H1's 510 size); the VS-100N's block position along the strings isn't published (`block_y`) |
| `trem_top_d` | 28.6 | mm | placeholder 28.6 | estimate (StewMac i-2270, 1-1/8") | from the datum, as StewMac's template depth [H1 §1] |
| `notch_x0` / `notch_x1` / `notch_y0` / `notch_y1` | 30 / 46 / 11.5 / 36 | mm | placeholder 30 / 46 / 11.5 / 36 | estimate | arm-insert notch: the envelope of the 510's socket (H1) and the VS-100N's, about 7 mm further forward (`arm_socket`), plus the 12° dive swing |
| `notch_d` | 32 | mm | placeholder 32 | estimate | from the datum: the insert hangs about 28 below the plate [H1 §1] |
| `trem_r` | 5.5 | mm | placeholder 5.5 | estimate | slot and notch corners: a 3/8" bit (4.76 radius + `corner_margin`); keeps the 510 block's corners clear |
| `trem_cav_x0` / `trem_cav_x1` / `trem_cav_y0` / `trem_cav_y1` | −36 / 36 / 8 / 42 | mm | placeholder −36 / 36 / 8 / 42 | estimate | block pocket from the back, from `trem_block_cav` [H1 §1] |
| `trem_cav_lid` | 4.8 | mm | placeholder 4.8 | estimate (StewMac i-2270, 3/16") | wood left under `t_blank` over the block pocket |
| `trem_cav_r` | 7 | mm | placeholder 7 | estimate | block-pocket corners: a 1/2" bit (D-106) |
| `spring_cav_x0` / `spring_cav_x1` / `spring_cav_y0` / `spring_cav_y1` | −29 / 29 / −85.5 / 10 | mm | placeholder −29 / 29 / −85.5 / 10 | estimate | 58 wide (the middle of 57–60), running forward from the block pocket; 127.5 long overall with it, under the 86 × 138 cover with ≥ 4 mm margin [H1 §1] |
| `spring_cav_r` | 10 | mm | placeholder 10 | estimate | a 1/2" bit (D-106) |
| `well_x0` / `well_x1` | 33 / 42 | mm | placeholder 33 / 42 | estimate | bridge wire well across the strings (design x): `min_wall` clear of the spring cavity (x ≤ 29) and inside the route's treble corner |
| `well_in` / `well_l` | 1 / 20 | mm | placeholder 1 / 20 | estimate | the well starts `well_in` behind the bridge route's front wall and runs `well_l` toward the tail [C2 §2.4] |
| `well_d` | 29 | mm | placeholder 29 | C2 §2.4 | from the datum (floor at z 15); safe because it is beside the spring cavity, not over it |
| `well_r` | 3.7 | mm | placeholder 3.7 | estimate | `r_tool` + `corner_margin`: a 1/4" bit |
| `rebate_d` | 3.2 | mm | placeholder 3.2 | estimate | cover ledge depth from the back: `cover_t` (open, OPEN-06; a 3 mm cover assumed) + foil; fixed once the cover material is chosen |
| `lid_toggle_set` | 4 | mm | placeholder 4 | decision D-101 (target inside it) | wood left over the toggle relief at the toggle's centre: inside `lid_min`–`lid_toggle` (3.2–4.5) until the switch is measured |
| `z_top_toggle` | measured by S12 on the model (M07: 40.93) | mm | no | measured (model) | the carved top at the toggle; S12 stores it as a parameter, and the relief's ceiling is `z_top_toggle` − `lid_toggle_set` |
| **Flex test ranges** (E3's starting ranges; Claude sets them, D-103) | | | | | |
| `t_blank` flex | `flex_min` 42, `flex_max` 46 | mm | no | estimate (E3 flex list) | the range each feature must survive (`playbooks/fusion/working-loop.md`, flex test) |
| `pocket_d` flex | `flex_min` 15.9, `flex_max` 20.5 | mm | no | estimate (E3 flex list) | covers both sides of OPEN-01 |
| `pu_d_bridge`, `pu_d_neck` flex | `flex_min` 17, `flex_max` 21 | mm | no | estimate (E3 flex list) | E3 gives one `pu_d` range; applied to both |
| `cav_d` flex | `flex_min` 32, `flex_max` 38 | mm | no | estimate (E3 flex list) | |
| `edge_r_top` flex | `flex_min` 2.5, `flex_max` 6 | mm | no | estimate (E3 flex list) | |
| `edge_r_back` flex | `flex_min` 3, `flex_max` 8 | mm | no | estimate (E3 flex list) | |
| crease and scoop flex (`crease_l1`, `crease_r`, `crease_tilt`, `scoop_r`, `scoop_depth_edge`, `fade_r_*`) | `flex_min` −30%, `flex_max` +30% of the set value | — | no | estimate (E3 flex list) | `scoop_r` never below `r_ball` |
| **Stock and flip (pinned)** | | | | | |
| `blank_L`, `blank_W`, `frame_margin`, `tab_w`, `tab_h` | not set | mm | no | B2-P2 | P28 only; pinned until Josh opens OPEN-04. The frame's own minimum wall comes from the shop then. Flip pins use `pin_d` (Neck group) unless the shop says otherwise |
| **Weight and balance** | | | | | |
| `target_guitar_kg` | 2.95 (6.5 lb) | kg | no | decision D-043 | whole guitar [C3-S2]; OPEN-11 |
| `body_max` | 1.40 | kg | no | C3-S2 | body alone, at `rho_alder`, with `kg_neck_hw` 1.55 |
| `kg_neck_hw` | 1.55 | kg | no | decision D-043 | the template's neck-and-hardware allowance |
| `kg_neck_hw_real` | 1.7–2.2 (about 1.95) | kg | no | C3-S3 | realistic allowance; report the guitar with both until parts are weighed |
| `weight_flat` | 6.74 | lb | no | estimate | uncarved body plus allowance, at the editor's density (`check.json`) |
| `m_parts` | Gotoh 0.60; springs and claw 0.10; two P-90s 0.30; electronics and cover 0.15; neck 0.59; tuners 0.22; strings and screws 0.08 | kg | no | estimate | C2 §2.7; replace with weighed parts (`<project>/parts/parts-list.md`) |
| `rho_neck` / `rho_board` | 0.68 / 0.80 | g/cm³ | no | estimate | for the balance script [C2 §2.7]. `rho_board` assumes a maple board; ebony is about 1.1–1.2 (board wood: OPEN-05 #2) |
| `balance_t_min` | 0.25 (estimate today 0.44) | — | no | C2-Ba2 | centre of mass along the strap line from the upper button |
| **Neck** | | | | | |
| `nut_w` | **open**: 42 or 43 | mm | no | OPEN-05 | brief; the print model uses 43 |
| `fb_end_w` | about 55 (or 56 to match the heel) | mm | no | B3 §2.3 | OPEN-05 #7 |
| `fb_thk` | 5.95 | mm | yes | drawing | StewMac board; measure |
| `fb_w_blank` | 60.3 | mm | yes | drawing | StewMac board before tapering |
| `fb_slot` / `nut_slot` | 0.58 / 3.18 | mm | yes | drawing | StewMac, slotted for 24 frets |
| `fb_r_nut` / `fb_r_end` | **open**: 241.3 / 241.3 (9.5") as bought | mm | no | B3 §2.3; OPEN-05 #1 | 7.25" is 184.15; unequal values make a cone; the print model uses 9.5" |
| `d1` / `d12` | **open**: 21.0 / 22.4–22.9 to start | mm | no | B3 §3.1; OPEN-05 #4 | depth with the board, without frets; the print model uses 21.0 / 22.5 |
| `back1` / `back12` | `d1 - fb_thk` / `d12 - fb_thk` | mm | no | B3 §2.3 | maple alone |
| `side_flat` | 1.5 | mm | yes | estimate | vertical side under the board edge [B3-G3] |
| `rho1` / `rho12` / `rho_heel` | **open**: 0.45 / 0.45 / 0.45 to start | — | no | B3 §3.2; OPEN-05 #4 | conic profile shape: C 0.41–0.45, D 0.5–0.6, U 0.6–0.7 |
| `hs_thk` | 13.7 (13.7–15.5 by tuner) | mm | no | B3·15 | set from the tuner bought (OPEN-05 #5) |
| `hs_drop` | 0–3 | mm | no | B3 §5.2 | headstock face below the glue plane; OPEN-05 #5. The print model uses 3, which leaves four strings short of `break_min` (check C-21) |
| `hs_trans` | 40 | mm | yes | estimate | neck-to-headstock transition length, starting behind the adjuster pocket [B3-G3] |
| `tr_w` / `tr_d` / `tr_len` | 6.35 / 9.53 / 457 | mm | no | drawing | StewMac Hot Rod Low-profile 18" (#2652); OPEN-05 #6 |
| `tr_adj_w` / `tr_adj_len` | 9.53 / 54 | mm | no | drawing | adjuster pocket at the headstock |
| `tuner_d` | 10 | mm | no | B3 §5.3 | most locking tuners; set from the tuner bought |
| `tuner_pitch_min` | 23.5 | mm | no | B3-G3 | Gotoh SG381 minimum post spacing (snippet) |
| `pin_d` | 6.35 | mm | yes | B3 §2.3 | 1/4" registration dowels: neck template pins, and the body's flip pins if OPEN-04 opens |
| `fret_w` / `fret_h` | 2.79 / 1.45 | mm | yes | B3 §2.3 | jumbo crown; about 1.2–1.3 high after levelling |
| `break_min` | 5 | ° | no | C2-X2 | string break angle at the nut, every string |
| **Electronics** | | | | | |
| `pot_value` / `taper` | 500 | kΩ | no | decision D-052 | CTS, audio taper, long bushing |
| `tone_cap` | 0.022 | µF | no | decision D-052 | |
| **Set-up targets** | | | | | |
| `string_gauge` | **open**: 10–46 assumed | thou | no | OPEN-19 | sets the spring count [E6 Q2] |
| `relief` | 0.10–0.30 (Fender 0.25) | mm | no | E6 §1 #3 | |
| `action_12` | high E 1.2–1.6; low E 1.2–2.0 | mm | no | E6 §1 #3 | |
| `nut_clear` | plain 0.18–0.30; wound 0.33–0.51 | mm | no | E6 §1 #3 | over fret 1 |
| `pu_height` | bass 2.4; treble 1.6 | mm | no | E6 §1 #3 | string to pole at the last fret |
