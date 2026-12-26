# Routes, pockets and holes: S11–S13 (provisional)

Written 15 Dec 2026 for the shop meeting on Wed 16 Dec (D-126): enough to show the body is cuttable, curves and pockets included. **Nothing here is final.** Every value is cited by name from `design/parameters.md`; values marked "placeholder" there are loaded by the stage scripts with `status: placeholder`, and the state report lists them. The method is `playbooks/body/routes-holes.md`; the checks are `design/cuttability_checks.md`.

**Words used here.** CNC is computer numerical control (the shop's router). The **datum** is `Top of blank`, the flat plane at `t_blank` (44 mm) above the back; heights ("z") are measured up from the back. Top routes are cut **down from the datum** by their depth, so each floor sits at a fixed height whatever the carve does; back routes are cut **up from the back** [B2-D1, B2-R2]. "Stud frame" means measured from where the bridge's stud line crosses the centreline, + toward the tail. The carve figures come from the saved M07 model's measured top (`fusion/state/top_grid.json`); the S8–S10 rebuild under way tonight changes the bass-side crease and edges, not these areas, so re-read them from the stage reports.

**Bits** (D-106: the shop's flat spiral bits are 1/4", 3/8" and 1/2"): an inside corner of radius r needs a bit of radius at most r − `corner_margin` (0.5 mm). So r ≥ 6.85 takes the 1/2" bit; 5.26–6.85 the 3/8"; 3.68–5.26 the 1/4". D-106's 7 mm minimum is for the outline's inside curves; routes with smaller corners need the 1/4" or 3/8" bit, which D-106 lists. Holes of 6.35 mm or less are drilled.

**Firm or provisional.** "Firm" means set by a settled decision or a standard, and not waiting on anything. Nothing in this list is fully firm: the parts are unbought (the parts gate, P17), OPEN-01 is deferred to exactly this stage, and C-10's bridge figures are read from a drawing, not the part.

## S11: top routes (from the datum, down) — `fusion/scripts/s11_top_routes.py`

| Item, in plain words | Sketch source | Depth, floor | Corners → bit | Parameters | Status, and why |
|---|---|---|---|---|---|
| **Neck pocket**: the flat-floored slot the neck's heel sits in, from the heel's end out to the NiteFly arc (it runs off the body at the arc). The 1° neck angle is cut on the heel, not the floor (D-033) | `TOP_neck_pocket`, projected from `LAYOUT_neck_joint` and the outline | `pocket_d` **15.9** → floor z 28.1. Wood under the floor 28.1 (24.1 over the ferrule counterbores); target ≥ 24 (`floor_pocket_min`). Walls above the floor: rear 12.6–14.1, bass side 9.2–14.1, treble side 4.5–12.4 (shallow at the treble mouth, where the round-over drops); a Fender's are 15.9 all round (OPEN-16, Josh judges) | rear corners `pocket_r` 6.35 → **3/8"** (a 1/2" bit would cut it with no margin; B3-K5 allows up to 1/2") | `pocket_w`, `pocket_r`, `heel_end_y`, `pocket_d` | **Provisional: OPEN-01.** `pocket_d` is a placeholder at today's 15.9; the string-height stack-up fails at it (below). Josh's call at this stage, no recommendation |
| **Neck pickup route**: the soapbar pocket nearest the neck | `TOP_pu_neck`, projected from `LAYOUT_pickups` | `pu_d_neck` **21** → floor z 23; 17.4–20.1 below the carve at its edge | `pu_r_neck` 4 → **1/4"** | `pu_l_neck` × `pu_w_neck`, `pu_r_neck`, `pu_y_neck`, `pu_d_neck` | **Provisional:** the depth is C2's start value for the deep-pocket stack-up (OPEN-01), and the cover isn't measured (route = cover + 2 × `pu_clr`; corner ≤ the cover's) |
| **Bridge pickup route** | `TOP_pu_bridge`, projected from `LAYOUT_pickups` | `pu_d_bridge` **19** → floor z 25; 18.3–18.9 below the carve; 9.1 mm of wood over the spring cavity below it | `pu_r_bridge` 4 → **1/4"** | `pu_*_bridge` | **Provisional:** as the neck route. Cut deep: foam fixes a deep floor, a shallow one means re-routing [C2-P3] |
| **Bridge wire well**: a small, deeper pocket inside the bridge route, so the hand-drilled channel from the neck pickup has somewhere to arrive (C-8); hidden under the pickup | `TOP_wire_well`: a rounded rectangle from `pu_y_bridge`'s front wall | `well_d` **29** → floor z 15 | `well_r` 3.7 → **1/4"** | `well_x0`, `well_x1` (x 33–42), `well_in`, `well_l`, `well_d`, `well_r` | **Provisional.** Moved from C2's "front wall" to the route's **treble end**: the spring cavity runs under the bridge route (x ±29, ceiling z 15.9), and a centred well to z 15 would break into it. At x ≥ 33 it keeps `min_wall` (4.0) beside it. Channel angle to be re-checked when drilled (P14 drill-access row) |
| **Vibrato slot, top half**: the opening the bridge's block hangs through; meets the block pocket from the back | `TOP_trem_slot`: rounded rectangle from `stud_y` | `trem_top_d` **28.6** (StewMac's 1-1/8") → floor z 15.4; through where it meets the block pocket | `trem_r` 5.5 → **3/8"** (needs about 1-1/8" of cutting length) | `trem_top_x0/x1/y0/y1` (x ±34, stud y +11.5 to +35), `trem_top_d`, `trem_r` | **Provisional:** H1's estimate for the 510's 42 mm block; the VS-100N drawing doesn't place its block along the strings (`block_y`: measure, P17). Its rear wall shows **1 mm behind the VS-100N's plate** at rest (the plate ends at +34) |
| **Arm-insert notch**: a deeper pocket beside the slot, on the treble side, for the vibrato arm's threaded socket that hangs about 28 mm under the plate | `TOP_arm_notch`: rounded rectangle from `stud_y` | `notch_d` **32** → floor z 12 | `trem_r` 5.5 → **3/8"** | `notch_x0/x1/y0/y1` (x +30 to +46, stud y +11.5 to +36), `notch_d` | **Provisional:** covers both bridges' sockets plus the 12° dive swing. The VS-100N's socket is about 7 mm further forward than the 510's, so the notch is longer than H1's; its rear shows **2 mm behind the VS-100N's plate** at rest |
| **Plate seat**: the flat area the bridge plate rests on (D-089) | — (not cut) | The carve over both plates' footprint is **43.59–43.90**, 0.10–0.41 below the datum, falling toward the rear bass corner (M07) | — | `plate_seat`, `bridge_min` | **Not cut tonight:** S11 measures it. A 0.5 mm facing cut would make it flat but leaves a shallow recess round the plate; the alternative is lifting the dome's spine 0.1 mm there (S6, Josh's). Block margin today: VS-100N 2.6–2.9 mm, 510 1.6–1.9 |

## S12: back routes (from the back, up) — `fusion/scripts/s12_back_routes.py`

| Item, in plain words | Sketch source | Height, ceiling | Corners → bit | Parameters | Status, and why |
|---|---|---|---|---|---|
| **Control-cavity cover ledge**: the shallow step round the cavity that the cover drops into, flush with the back | `BACK_cavity_ledge`: the cavity offset by `ledge_w` | `rebate_d` **3.2** up | `cav_r` + `ledge_w` = 23.5 → **1/2"** | `cav_*`, `ledge_w` (7.5), `rebate_d` | **Provisional:** `cover_t` is open (OPEN-06: a 3 mm cover assumed); `ledge_w` is the middle of 7–8. **Flag (D-042):** the ledge's tail-treble corner comes 9.0 mm from the body's edge, inside the back's 12.7 mm round-over; the back there has risen about 0.55 mm, so the cover's corner stands that much proud |
| **Control cavity** | `BACK_cavity`, projected from `LAYOUT_controls` | `cav_d` **35** → ceiling z 35. Wood above (the lid): volume pot 8.4, tone pot 6.9, thinnest 4.0 at the cavity's tail-treble corner; targets ≥ `lid_min` 3.2, ≤ `lid_pot_max` 12 | `cav_r` 16 → **1/2"** | `cav_x`, `cav_y`, `cav_w` × `cav_h`, `cav_r`, `cav_d` | **Provisional:** `cav_d` is a start value "set from the dome"; it passes today (it could go to 35.7 before the thinnest spot reaches 3.2). `lid_min` is the shop's call |
| **Toggle relief**: a round pocket over the toggle inside the cavity, leaving thin wood so the mini toggle's short thread reaches through | `BACK_toggle_relief`: a circle on the layout's toggle point | up to `z_top_toggle` − `lid_toggle_set` (40.93 − 4 = **36.93**); lid at the toggle 4.0 (3.5–4.5 under the nut) | Ø `toggle_relief_d` 22 (radius 11) → **1/2"** | `toggle_relief_d`, `lid_toggle_set`, `z_top_toggle` (measured by S12) | **Provisional:** `lid_toggle` is "≤ 4.5 until the switch is measured" (D-101); also fits the Switchcraft fallback's frame (D-100) |
| **Block pocket**: the deep pocket from the back the block and springs swing in; meets the top slot to make the through opening | `BACK_trem_block`: rounded rectangle from `stud_y` | up to `t_blank` − `trem_cav_lid` = **39.2** (StewMac: 3/16" under the top); about 4.1–4.7 mm of wood over it outside the slot | `trem_cav_r` 7 → **1/2"** (39 mm reach: long-flute bit, or cut from both sides, B2-R7) | `trem_cav_x0/x1/y0/y1` (x ±36, stud y +8 to +42), `trem_cav_lid`, `trem_cav_r` | **Provisional:** H1's estimate; VS-100N block position unpublished. **Flag:** its front wall is 3.25 mm from each stud-insert hole (below `min_wall` 4; the string pull loads the insert away from it) |
| **Spring cavity**: the shallow pocket for the springs and claw, running toward the neck from the block pocket | `BACK_spring_cavity`: rounded rectangle from `stud_y` | `spring_cav_d` **15.9** (StewMac) → ceiling z 15.9 | `spring_cav_r` 10 → **1/2"** | `spring_cav_x0/x1/y0/y1` (x ±29, stud y −85.5 to +10), `spring_cav_d`, `spring_cav_r` | **Provisional:** width is the middle of 57–60. Fits under the 86 × 138 mm cover with 7 mm a side and 5.25 at each end; the back is flat there (54 mm from the edge) |

## S13: holes — `fusion/scripts/s13_holes.py`

| Item, in plain words | Sketch source | Depth | Tool | Parameters | Status, and why |
|---|---|---|---|---|---|
| **Pot holes** (volume, tone), through the lid from the top | `TOP_control_holes`, the layout's points | `t_blank` − `cav_d` / 2: through the lid into the cavity | Ø `pot_hole_d` 10 → helix with the **1/4"** bit | `vol_*`, `tone_*`, `pot_hole_d` | **Firm** in place and size (D-053, C2-Ho1); oversize for finish |
| **Toggle hole** | the same sketch | as the pots | Ø `toggle_hole_d` 6.5 → **drill** (a 1/4" bit cuts 6.35) | `toggle_*`, `toggle_hole_d` | Firm (D-055, D-100) |
| **Stud-insert holes**: the two press-fit sockets the bridge's pivot studs screw into | `TOP_stud_inserts`, `LAYOUT_trem`'s points | `insert_depth` **24** from the datum | Ø `insert_d` **9.5** → helix with the **1/4"** bit (or a 3/8" drill) | `stud_y`, `stud_sp`, `insert_d`, `insert_depth` | **Provisional:** `stud_sp` 56 sits between StewMac's 55.56 and Gotoh's 56.8 (measure); `insert_d` is the small end of 9.5–9.8 (measure the knurl). Pressed in before or after finishing: OPEN-24 |
| **Neck-screw holes**: four body clearance holes on the NiteFly pattern | `BACK_neck_screws`, `LAYOUT_neck_joint`'s points | through (`t_blank` from the back; 28.1 of wood) | Ø `clear_d` 4.8 → **drill** (ask the shop; else by hand) | `screw_*`, `clear_d` | **Firm** in place (D-034); the light countersink and the neck pilots are by hand (P26) |
| **Ferrule counterbores**: the recesses on the back the screw ferrules sit in, flush | `BACK_ferrules`, the same points | `ferrule_cb_depth` **4** up | Ø `ferrule_cb_d` **15.5** → helix with the **1/2"** bit | `ferrule_cb_d`, `ferrule_cb_depth` | **Provisional: OPEN-23** (ferrule model). The back round-over leaves 2.8–3.4 mm of flat round the front pair and the rear treble (S9 report) |

**By hand, not on the CNC** (listed in the S13 report, not modelled tonight; modelling them in `Checks` comes later): the side jack's bore and spot face (OPEN-08; a 3-axis machine can't drill sideways), the wire channels (D-059), the strap buttons (OPEN-07), the claw-screw pilots, the pot anti-rotation lug holes (3 mm, direction set by the pot bought), the cover-screw pilots, the neck pilots. **Not built tonight:** S14 (the cover, cut from sheet; waits on OPEN-06) and S15 (hardware dummies).

## C-10: the bridge rows, re-read for the VS-100N (D-093)

Source: Gotoh's VS-100N dimension drawing, downloaded from Amplified Parts' product page on 13 Dec (`research/downloads/F2/vs100n/`; https://www.amplifiedparts.com/sites/default/files/associated_files/p-ggt_vs100n.jpg), read again 15 Dec; StewMac's VS-100N page (#3533), read 13 Dec in F2: "2-3/16" (55.56 mm) stud spacing", 2-1/8" string spread, in stock (F2-2, sources 2 and 9). Written into `parameters.md` as "provisional (spec sheet, unmeasured)", old values kept in each note:

| Row | Was (510) | Now (VS-100N drawing) |
|---|---|---|
| `plate_w` / `plate_l` / `plate_t` | 73.5 / 40 / 2.6 | **88.8 / 38 / 3.2** (88.8 = 41.2 bass + 47.6 treble, over the rear 25.5 mm; the front 12.5 mm is 72.6 wide; 3.2 read from the side view, approximate) |
| `pivot_from_front` | 3.8 | **4** |
| `saddle_pitch` | 10.8 | 10.8 (unchanged; 54 = 10.8 × 5; saddles 10 × 31.8, 5.6 / 6.0 / 6.3 tall) |
| `arm_d` | 5.5 | 5.5 (unchanged) |
| `sad_min` / `sad_max` | 8.6–10.3 / 12.6–14.3 | **8.8–10.5 / 11.8–15.5** (3.2 + 5.6 decked, F2-15; up = down + 3–5) |
| `arm_socket` (note) | +39.0, +25.2 | VS-100N about **+38.5, +18.3**, nut 11.2 across (scaled) |
| `stud_sp`, `block_w` / `block_h` | 56; 64 / 42 | unchanged: drawing 56.8 at the notch centres, StewMac 55.56; the envelope covers the 63 × 41 block |

**Not published anywhere read:** the block's position along the strings, and any travel clearance or routing outline (StewMac's template #2270 carries outlines, not on the web; its sheet gives only the depths used above). So the slot, notch and block pocket stay estimates until the bridge is measured.

## OPEN-01: the stack-up at today's pocket, in one line

`pocket_d` 15.9 (placeholder), 1° pitch, `heel_thk` 25, seat 43.9 (the carve at the saddles): **H_fp 13.7 mm** (the fret plane's height over the seat) against the VS-100N's window of about 8.3–12.0 (`sad_min` − 0.5 to `sad_max` − `h_sad_hi`, drawing estimates): **fails by 1.7–5.4 mm**; the strings would need 15.8–17.2 mm over the seat. Pocket depth is deferred (OPEN-01). (OPEN-01's text says 14.7 because it used the old 42.94 mm top at the saddles; D-089's flat seat makes it 13.7.)

## Walls and floors (offline, from the parameters; the check script measures them on the model)

| Between | Wood | Target |
|---|---|---|
| neck pocket ↔ neck pickup route | 17.8 | ≥ `min_wall` 4 |
| bridge pickup route ↔ vibrato slot | 30.9 | ≥ 4 |
| bridge pickup route ↔ stud-insert holes | 14.7 | ≥ 4 |
| bridge pickup floor ↔ spring cavity ceiling (vertical) | 9.1 | ≥ 4 |
| wire well ↔ spring cavity | 4.0 | ≥ 4 (exactly; at `spring_cav_x1` 30 it fails) |
| stud-insert holes ↔ block pocket | **3.25** | ≥ 4: **fails** |
| control cavity ↔ block pocket / spring cavity | 29.1 / 36.1 | ≥ 4 |
| arm notch ↔ control cavity | 19.1 | ≥ 4 |
| neck pickup route ↔ spring cavity (plan) | 29.9 | ≥ 4 |
| pocket floor ↔ ferrule floors | 24.1 | ≥ `floor_pocket_min` 24 |
| cover ledge ↔ body edge | 9.0 | ≥ 12.7 (the back round-over) for a flat cover: **fails** |

## What Josh decides (each raised at its own stage)

1. **OPEN-01, pocket depth versus pitch** (this stage is its trigger): keep 1° and deepen the pocket to about 19.5–20.5; a thinner heel; less or no pitch (reopens D-032); higher saddles if the measured range allows. Tonight's cut uses 15.9 as a placeholder only.
2. **The shared bridge envelope shows behind the VS-100N's plate** (1 mm at the slot, 2 mm at the notch) because the backup 510's plate is 2.2 mm longer. Route the envelope as D-093 says and accept it, or route for the VS-100N alone and re-route by hand if the 510 is ever fitted. Settles after the bridge is measured.
3. **The cavity cover's corner and the back round-over (D-042):** a 35 mm corner radius on the ledge keeps the cover 1 mm clear of the round-over (the ledge narrows to 3.5 mm at the corners, where no screws go); or a smaller back round-over along that stretch; or accept a cover corner about 0.5 mm proud. **Since D-131 (24 Dec): or print the cover with its outer face following the back** (drawn that way in the print model, 26 Dec: a 12.7 mm radius that starts on an arc 47.29 mm from the point (−4.41, −3.16) in the cover's own axes; `design/print-model/source/control_cover.part.txt`).
4. **Stud inserts 3.25 mm from the block pocket:** move the block pocket's front wall back 0.75 mm (check the pull-up swing), or accept it (the strings pull the inserts the other way). For the build, not tonight.
5. The plate seat: leave the carve as is (0.3 mm slope under the plate), cut a 0.5 mm seat, or lift the dome there.

## Running them (for the overnight agent)

1. Before S11: S8–S10 rebuilt and healthy, at the end of the timeline, in the `offset-fly` design (the guard wants that saved design open, not an Untitled one; unsaved changes are fine, and saving stays Josh's call, D-008); then `s01_parameters.py` once, so the C-10 values load (they only touch rows no feature uses yet).
2. Each script: run with `TRIAL = True` first (builds, checks, writes `fusion/state/sNN.json` with `"trial": true`, then rolls back on purpose), read the report, then set `TRIAL = False` and run it for real. S12 needs S11 built, S13 needs S12. If a call nears 60 s, split S11 with `PARTS`.
3. After S13: `fusion/checks/cuttability.py` mode by mode (`design/cuttability_checks.md`), then P3's flex test for S11–S13 (`pocket_d`, `pu_d_*`, `cav_d`, `toggle_relief_d`).
4. Known risks: the sketches go in the root on the datums (S5's tested pattern: a root profile cut into `Body`); every cut takes `participantBodies`. If a profile pick fails, the script raises and Fusion rolls back.
