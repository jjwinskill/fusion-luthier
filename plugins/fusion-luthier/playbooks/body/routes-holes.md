# Routes, holes and the back

Stages S11–S15 of `method-timeline.md`: what to cut, where it's placed from, and the rules each feature follows. P10 and P11 (`changes.md`) use this file to add, remove or swap a feature. Values live in `<project>/design/parameters.md`; the depth table and the file package are P18 (`playbooks/shop/export-package.md`).

## Build order (S11–S15)

Each stage is one script through P3, following the rules below. Finish each with health at zero errors and zero warnings, then P3's flex test.

1. **S11, top routes,** in the `Body` component: neck pocket; pickup routes and wire wells; plate seat; through slot (top half); arm-insert notch.
   Done when: each route's floor height is printed and matches `t_blank` minus its depth parameter.
2. **S12, back routes:** cavity ledge, then cavity; toggle relief; block pocket; spring cavity; through slot (back half).
   Done when: each floor is printed, and the lid probes at every control have a value (P14).
3. **S13, holes:** pots, toggle, stud inserts, neck screws, ferrule counterbores, pot lug holes. Model the by-hand features (jack bore and spot face, wire channels, strap buttons) in `Checks`, marked "by hand".
   Done when: every hole sits on its layout point, within 0.05 mm [judgement].
4. **S14, cover,** in the `Cover` component (below).
   Done when: the cover drops into the ledge with `cover_clr` all round.
5. **S15, hardware dummies,** one component each, built in place from layout points by script, never dragged, with travel states for the vibrato (P13) [E3·3 pp.45–46].
   Done when: P13's Interference check runs clean at every travel state.

**How S11–S13 ran** (offset-fly, 15 Dec: `fusion/scripts/s11_top_routes.py`, `s12_back_routes.py`, `s13_holes.py`; `fusion/checks/cuttability.py`) [tested 2026-12-15, M09]:
- **Before routing, check the hardware rows match the chosen part.** The bridge rows in `parameters.md` still carried the backup bridge's figures after the bridge choice changed; caught only at S11 (offset-fly check C-10). Re-read each route's part rows from the chosen part's drawing first, and say which values are from a drawing and which are measured.
- **Write the route list first** (`<project>/design/routes_s11-s13.md`): each route in plain words, its sketch source, depth and floor, corners and bit, parameters, and firm or provisional with why.
- **TRIAL first.** Each script has `TRIAL = True`: it builds, checks, writes its report to `<project>/fusion/state/`, then raises so Fusion rolls everything back. Run it for real only once the trial report is right.
- **Placeholders come from `parameters.md`:** a row whose Fusion cell reads "placeholder <value>" is upserted with the comment `status: placeholder`; a parameter already settled wins. The state report lists every placeholder, so nothing provisional passes for a decision.
- **Heights by projection, never rays.** Route-edge heights, lids and local depths come from projecting points onto the faces' own surfaces. Once the variable round-overs exist, rays crawl, and big ray grids freeze Fusion (`script-conventions.md`).
- **The stack-up check fires when the pocket is first modelled:** run P14's string-height stack-up at S11. On offset-fly it failed by 1.7–5.4 mm at the placeholder `pocket_d` (C-15, OPEN-01), so the pocket was cut provisional and the failure went in the README.
- **The checks** run read-only after S13, one mode per call (`faces`, `routes`, `walls`, `stack`), sampling faces with their evaluators. The `walls` mode measured gaps between floor levels instead of wall thickness; until it's fixed, take wall thickness from the drawing and say so.

## Rules for every route

- **Sketch top routes on `Top of blank` and cut down by distance.** Each floor then lands at an absolute height that doesn't move when Josh reshapes the dome. The shop measures depth the same way, positive down from the top of stock [B2-D1, B2·12, B2·27].
- **Never cut "To object"** from the carved surface: the floor would follow the carve [B2-N1].
- **Back routes** are sketched on `Back` (Z = 0) and cut upward [B2-R2].
- **Never reference fillets or the carved top.** Route sketches reference root layout points (stud line, pickup centres), never other routes [B2-D3, E3·4].
- **Corner radii are drawn in the sketch** as true arcs, at least `r_tool` + `corner_margin` [B2-D2]. A route's corner radius must also be no bigger than the part's own corner radius, or the part sits proud [B2-R6]. The cutter at the neck pocket's end corners is at most 12.7 mm (½") [B3-K5].
- **One operation per sketch and per layer. Names are labels:** name a sketch for its operation and side (`TOP_neck_pocket`, `BACK_cavity`), with no depth in the name. Depth lives in its parameter and the depth table; the shop's own technology names win [D2·15, D2·16]. *(Replaces the v1 rule that put depths in sketch names.)*
- **Draw every closed profile in one direction** (all clockwise, say) and note it, since Maestro cuts opposite sides for opposite directions [D2-SC2].
- **Fully constrain each sketch,** with lines and true arcs, never polylines [B2-D4b, E3·1].
- **Every cut takes `participantBodies` = the body,** so it never hits a dummy [A2·39].
- **Record two depths for each route:** from the top of stock (what the shop's CAM, computer-aided manufacturing, uses) and the local depth below the carve at the route's edge (what the hardware sees) [B2-R1]. Both go in the depth table (P18).
- **Two-step cuts:** the plate recess, then the slot; the cover ledge, then the cavity [B2-R3, B2-R4].
- **Deep cavities** need a long-flute cutter or a stepped pocket. A through-opening can be cut half from each side, which halves the reach [B2-R7].

## Neck pocket (S11)

- From `LAYOUT_neck_joint`, `pocket_w` wide, corners `pocket_r`, **flat floor** at `t_blank − pocket_d`. The 1° pitch is on the heel [D-033]. The far end is the NiteFly arc [D-034]. A plain 2.5D pocket, which a DXF (drawing exchange format) file carries [B3-K5].
- **Depth:** `pocket_d` is set by the string-height stack-up (P14). Pocket depth versus pitch is **OPEN-01, deferred until the rebuild models the pocket.** This stage is that trigger: put OPEN-01 to Josh with its options, without recommending one. The pocket cut waits for his answer, or uses a placeholder at a value he gives (`<project>/design/parameters.md`, the Fusion column). Before this stage, a stack-up fail is one line of numbers plus "pocket depth is deferred (OPEN-01)".
- **Fit:** the pocket is cut at the heel's nominal size, `pocket_clr` 0 if Josh adopts Thorn's method (an oversize heel, sanded to fit) [D1-S4]. That's OPEN-05 item 9.
- **Wood under the floor** ≥ `floor_pocket_min`, a house rule: builders report 10–18 mm, a Fender has about 28.6 mm [E1-M7].
- **Masked** for finish (below).

## Vibrato routes, all from the stud line (S11–S13)

The offset fly's bridge is the Wilkinson/Gotoh VS-100N (41 mm block), with the Gotoh 510TS-FE1 (42 mm block) as the backup; the routes take the envelope of both [D-093, F2-16]. **Place every vibrato route from `stud_y`, never from y = 0** [C2-S2]. The stud line sits on the nut side of the scale point, at `stud_y` (negative): StewMac's template puts it `stud_to_nut` from the nut for a 25.5" scale [C2·1]. Don't "correct" it to StewMac's 25" row, which is for locking vibratos (OPEN.md check C-6). Size every route from Gotoh's drawing (`plate_*`, `trem_*`, `spring_*`, status "drawing") [C2·2]. The old Fender sizes don't fit the Gotoh's 64 mm block (OPEN.md check C-5) [C3-S1].

| Feature | Side | Rule |
|---|---|---|
| Plate seat | top | flat over the plate's whole footprint, arm boss included; at least 1 mm under the plate's front edge at `dive_max` [C2-B6] |
| Stud inserts | top | `insert_d` × `insert_depth`, `stud_sp` apart, on the CNC from the top in the plate set-up. Pressed in before or after finishing: OPEN-24 [C2-Ho9] |
| Through slot | top, half from each side | narrower than the plate, so it doesn't show, but wider than the block [C3-N-B] |
| Arm-insert notch | top | `trem_arm_notch` on the treble side, hidden under the arm boss; the insert hangs below the plate (`arm_socket`) [C3-N-B, H1 §1] |
| Block pocket | back | `trem_block_cav`; long enough for full dive and pull-up, proved by Interference at both limits (P13) [C2-B6, C3-N-B] |
| Spring cavity | back | `spring_cav_d` deep [C2-B1]; flat back around it, so the cover sits flat [D-042] |
| Claw screws | by hand | `claw_screw` pilots, with a long aircraft bit [C2-B1] |

- Cut the routes for full travel (`dive_max`, `pullup_max`), which serves a floating or a decked bridge. That choice is OPEN-12, at set-up [C3-T1].
- The body needs about `bridge_min` at the bridge for the 37 mm block [D-050].
- Gotoh publishes no routing drawing; the route sizes are estimates until the real bridge is measured (parts gate, P17) [H1 §1, D-022].

## Pickup routes (S11)

- **Size:** each position has its own names, `pu_l_bridge` × `pu_w_bridge`, corners `pu_r_bridge`, and the neck's (`_neck`, which follow the bridge's by expression), from the standard soapbar size [D-051]. That leaves `pu_clr` a side round the cover; when a measured cover re-sizes a route, keep `pu_clr` (H1 §2's "about 0.5 mm" is superseded). The corner must not exceed the cover's own corner radius [B2-R6].
- **Depth:** `pu_d_neck` and `pu_d_bridge`, each from the pickup floor window (P14). The 1° tilt and the string's rise toward the saddle put the neck pickup lower than the bridge pickup, so the two depths differ [C2-P3]. Cut at the deep end: foam or shims fix a deep floor, but a shallow one means re-routing [C2-P3]. Common practice is 19 mm (¾") from a flat top [Koch p.234, C3-N-B].
- **Mounting screws** go through the cover into wood. Keep the cavity and the wells clear of them: Strater lost a pickup screw's wood where his cavity crossed a pickup route [B1-St7]. Josh drills the pilots when the pickups arrive [D-051].
- **Cover rim** at least 2 mm below the surface (P14) [C2-P4].

## Wire wells and channels (S11, S13)

Josh drills the channels by hand [D-059].
- **The neck-to-bridge pickup channel can't be drilled straight** under flat floors: a ¼" bit would have to start too steep and arrive below the bridge route's floor [C2-S4]. Add `TOP_wire_well_bridge` (`wire_well_bridge`) inside the bridge route at its front wall, deeper than the floor, away from the mounting screws. A neck-route well is optional. The covers hide both [C2-S4].
- **Another way, from the trade:** drill the link between pickup routes from the neck pocket, before the neck goes on, with an extra-long 6 mm bit [Koch p.177]. Run the drill-access check (P14) on that path before dropping the well.
- **Model each channel** as a sketch line in the `Checks` component, marked "drill by hand": neck → bridge pickup, bridge pickup → cavity, jack bore → cavity, and the ground wire from the spring cavity to the control cavity [C2-W1].
- **Record each channel's length and entry angle,** so Josh buys the right drill [C1-L8]. Sizes: `chan_lead_d` for pickup leads, `chan_ground_d` for the ground wire; 305 mm (12") aircraft bits [C2-W2].
- Drill the bridge-to-cavity hole before the pots go in: it arrives beside the volume pot [C2-W1].

## Controls: holes, cavity and wood over it (S12, S13)

The controls are volume, tone and a 3-way mini toggle on the treble side, in a line parallel to the strings [D-053, D-055].
- **Holes from the top,** on `Top of blank`, in their own sketch, through to the cavity: `pot_hole_d` (CTS long bushings take 3/8"; the hole is oversize to allow for finish) and `toggle_hole_d` [C2-Ho1, C2-Ho3, D-052]. Koch drills each hole at the part's thread diameter [Koch p.177].
- **Control cavity from the back:** the ledge first (`cover_t` deep, `ledge_w` wide), then the cavity at `cav_d` with a flat ceiling [B2-R3, B1-Rec2].
- **`ledge_w` where cover screws go.** A #4 screw on a 6 mm ledge leaves only about 1.6 mm of wood each side [C2-W4]. *(Replaces v1's ~6 mm.)*
- **Wood over the cavity** (the lid), probed at each control (P14):
  - everywhere ≥ `lid_min`. No professional source publishes a minimum, so the value is the shop's call; `lid_min` holds a placeholder until the shop answers [D1-A1];
  - **at each pot: the measured bushing's limit, `lid_pot_max`, not 6 mm.** Long-bushing CTS pots take far more wood than 6 mm [C3-S6, H1 §5]. *(Replaces v1's "at most 6 mm at each pot".)*
  - **at the toggle: within the measured switch's panel limit,** `lid_toggle`. A mini toggle has only 7.9–8.7 mm of thread [C2-S3, C2-Ho3].
- **Toggle relief:** a round pocket `toggle_relief_d` from the back, inside the cavity, leaving `lid_toggle` [C2-S3]. Koch's practice is the same: the cavity needn't be thin everywhere, only where parts mount [Koch p.177].
- **Pot anti-rotation lug:** a hole `pot_lug_d` at `pot_lug_off` from each bushing, from inside the cavity, or snap the lug off [C2-Ho2].
- **If the dome leaves a pot too thick:** spot-face it from the top. Middle options: an angled flat cavity floor, or PRS-style knob contours sanded around the knob. Last resort: a cavity roof offset from the top, which needs a 3D finish from the back [D1-F6, B1-Md3].
- Placement rules (in line with the strings, clear of the high E, rims ≥ 30 mm from the edge, seat tilt) are P14 rows [D-053, E1-M8].

## Side jack (S13, by hand)

A side jack on the lower treble edge, facing out and down at `jack_facing`, bored by hand [D-056]. The type is **OPEN-08**, which sets `jack_bore_d`; research recommends the barrel jack (Switchcraft 151 type): one bore and a flat spot face `jack_spot_d` square to the bore [C2-Ho4]. Hiscock drills a barrel socket ½" (12.7 mm) [Hiscock p.337].
- Model the bore and spot face in `Checks`, so the wall probes see them, and mark them "by hand": a 3-axis machine can't drill sideways [C2-W1].
- Edge wall ≥ `floor_jack_min`, a house rule (P14) [E1-M7].
- `design.json` still says "#11 jack on an edge plate": OPEN.md check C-2.

## Neck screws, ferrules and strap buttons (S13)

- **Neck screw holes:** four, on the NiteFly arc pattern from `LAYOUT_neck_joint`, cut on the CNC; body clearance `clear_d`, lightly countersunk [C2-Ho10, D-034]. The neck pilots are drilled through the body by hand (P26).
- **Ferrule counterbores** on the back: `ferrule_cb_d` across, `ferrule_cb_depth` deep [D-067]. Koch sets 15 mm ferrules in 15–16 mm counterbores [Koch p.23]; the ferrule model is OPEN-23, so the counterbores wait for it or for a placeholder Josh gives. The ferrules change how far the screws reach into the neck [B3-K8].
- **Keep the back flat under the screws:** the back round-over stops short of them [Koch p.115].
- **Strap buttons:** the proposal puts the upper one on the back of the bass horn, between frets 11.7 and 12.5, and the lower at the tail (OPEN-07). Each gets a flat spot face `strap_spot_d` square to its screw, and a `strap_pilot_d` pilot drilled by hand [C2-Ho7, C2-Ba3, D-057]. Model the spot faces once Josh settles OPEN-07.

## Cover (S14)

Cut on the CNC [D-058], or 3D printed in a plastic tougher than PLA, with its outer face curved to follow the body where needed [D-131]. Print a curved one flat inside face down, or the curve hangs over air. The material is OPEN-06.
- Make it from the ledge sketch, offset inward by `cover_clr` [B2-R3].
- Its corner radii must be at least the ledge's, or it won't seat [B2-R3].
- Rebate depth = `cover_t` + shielding foil on the ledge (`foil_t`) + finish if the rebate isn't masked [C2-W3].
- Cover screws: `cover_screw_pilot`, by hand [C2-Ho8].

## Masking and finish allowance

Mask rather than add allowance [C2-F2]. The proposed list, which Josh agrees under OPEN-03:
- **Mask:** pocket floor and walls; the heel; the stud-insert holes; the cover rebates; the pot and toggle holes (plug them); the jack spot face.
- **Drill oversize instead:** `pot_hole_d`, `toggle_hole_d`.
- **Fine with finish:** strap and cover screw pilots.
- **Anything unmasked:** add `finish_t` per face to its diameter or clearance; it depends on the finish type, which is OPEN-03. Warmoth quotes finishes up to 0.30 mm [C2-F1, C2-F3, D1-F9].

The mask column goes in the depth table (P18).

## Locating holes (pinned)

Locating holes, pins and fixtures belong to the blank-and-flip topic, which Josh has pinned (OPEN-04). Don't offer them to the shop or model them until he opens it; P28 step 4 carries the research [D1-S3]. Hold-down is the shop's call [D-021].

## The back

- **Flat under the control cavity and the spring cavity,** so both covers sit flat [D-042]. A printed cover may follow a curve instead [D-131]; the ledge it sits on stays flat.
- **The back edge round** is its own feature (S9) [B1-R6].
- **No belly cut or forearm bevel is planned;** P9 adds one.
- **Back routes:** cavity ledge and cavity, toggle relief, pot lug holes, block pocket, spring cavity, ferrule counterbores.
- **Through features** must line up from both sides: the vibrato opening, the neck screw holes, the pot holes. List them for the depth table, so the shop can check the alignment at its first through-cut [C1-L11].
- **Which side is cut first,** and how it's held, are the shop's call [B1-D6, D-021].
