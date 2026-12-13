# Parts: the parts gate, measuring, and re-checking (P17)

Until a part is in Josh's hands, its parameters come from the maker's drawing or an estimate. This file says what to measure on each part, where the numbers go, and which checks to re-run. A different model of part (not just a measurement) goes to P11 first.

Acronyms and names in this file: CNC (computer numerical control); CTS (CTS Corporation, the pot maker); P-90 (a Gibson-style single-coil pickup).

## The parts gate

**Rule:** no cut file goes to the shop for cutting (P18) until every part that sets an irreversible cut is measured, or its cut is on the safe side and Josh has said yes to that in writing (`<project>/decisions/`). The gate itself is settled (`<project>/decisions/DECISIONS.md`: nothing is bought, so measure before the cut files go out). A review package for a shop conversation can go out earlier, labelled "for review, not for cutting" [judgement].

| Part | Irreversible cut it sets | Safe side if it can't be measured in time |
|---|---|---|
| Bridge (VS-100N for the offset fly) | `pocket_d` (through the string-height stack-up), `stud_y`, every trem route, `insert_d` | Pocket depth: OPEN-01, deferred until the rebuild models the pocket; its trade-offs are there [C2-S1]. Trem routes with full dive clearance [C2-B6] |
| P-90s | `pu_d_bridge`, `pu_d_neck`, route size | Depth at the deep end of the pickup window [C2-P3] |
| Mini toggle | `lid_toggle`, `toggle_relief_d` | Keep the back relief [C2-Ho3] |
| Pots | wood over the cavity at the pots | Long bushings leave a wide margin [C3-S6] |
| Fretboard | the nut position the stud line is measured from | Measure before the body is cut [B3-D1] |
| Alder blank | the depth-table header, `rho_alder` | No safe side: measure it [C1-L13][C3-N-J] |
| Jack, channels, strap buttons, ferrules | nothing on the machine if done by hand | Drill by hand afterwards (P27, P26) |

## What to order next: the gate first, then stock risk

Acronyms in this section: CNC (computer numerical control); CTS (the pot maker); RWRP (reverse-wound, reverse-polarity); US (United States).

**Rule:** every fitted part is sourced through P35 (`playbooks/sourcing.md`) before it's listed here. Its tier and backup go in the parts list. Order in waves. Wave 1 holds every gate part and every part ranked "buy early", because buying them early also unblocks the cut files [F1 ranking]. Choose parts that stay in stock, over custom or boutique ones [D-075]. Stock notes are from 13 Dec 2026: before Josh orders, check live stock at the first-choice seller and at one other [F1-4].

**Before suggesting an order:**
1. Check that the open item for each part (column below) is answered, or log it in `<project>/decisions/OPEN.md` for Josh.
   Done when: every part in the wave has its open item answered or logged.
2. Check live stock and price for each part, and write them with the date in `<project>/parts/parts-list.md`.
   Done when: each row has a dated stock note.
3. Group the wave by seller, give Josh the total before shipping, and say which part is the long pole.
   Done when: Josh has the list, the total and the long pole. Josh buys; Claude never orders.

| Wave | Part | First choice | Drop-in if it's out | Stock risk | Answer first |
|---|---|---|---|---|---|
| 1 | Vibrato | The offset fly: Wilkinson/Gotoh VS-100N, chosen through P35 (D-093) [F2-2] | Gotoh 510TS-FE1 with the 42 mm block, routed in the shared envelope [F2-16] | Tier 1 | — |
| 1 | P-90 pair | StewMac Modern Soapbar: RWRP neck + original bridge [F1-7][F1-8] | Seymour Duncan SP90-1n/b; check the cover size against the route [F1-7] | **Buy early** | OPEN-14 (brand, RWRP) |
| 1 | Fretboard | StewMac pre-slotted 25.5", 9-1/2" or compound [F1-14] | Another maker's pre-slotted 25.5" board with 0.023" slots | Watch | OPEN-05 (radius, wood) |
| 1 | Mini toggle, on-on-on | StewMac DPDT mini, either finish [F1-11] | Any mini with a 6.35 mm hole and the right lug map [E6 §1 #2] | Watch | C-1 |
| 1 | Pots × 2 | StewMac #0117, CTS 500 kΩ audio, long bushing [F1-9] | Allparts EP-0686 (the same CTS part) | Always | — |
| 1 | Cover sheet | Pickguard blank or offcut [F1-19] | Any 2–3 mm sheet | Always | OPEN-06 |
| 1 | Alder blank (if Josh supplies it) | StewMac 2-piece stock blank [F1-20] | A local 8/4 alder board, measured | Watch | OPEN-10 |
| 1 | Ferrules (only if the counterbores are machined) | StewMac neck ferrules [F1-17] | Allparts recessed bushings | Always | OPEN-23 |
| 2 | Barrel side jack | Allparts EP-0151 (Switchcraft 151) [F1-12] | Switchcraft 152 (stereo), same barrel | Always | OPEN-08 |
| 2 | Strap locks | Schaller S-Lock, size chosen by `strap_pilot_d` [F1-18] | Another S-Lock finish | Always | — |
| 3 | Truss rod | StewMac Hot Rod Low-profile 18" #2652 [F1-16] | A 6 × 9 mm two-way rod (a different channel) | Always | OPEN-05 |
| 3 | Fret wire | StewMac stainless wide/highest **#0150-S** × 3 (not #0150, which is nickel-silver) [F1-15] | Jescar FW57110-S | Always | — |
| — | Tuners | **Not yet: after the headstock design** (layout: six in line or 3+3, OPEN-05). Then source them under P35 | — | — | OPEN-05 (layout) |
| 3 | Neck blank | StewMac torrefied maple, if quartersawn and big enough [F1-21] | Another roasted, quartersawn blank | Watch | D-062 size check |
| 3 | Neck screws, nut, side dots | — | — | Always | `neck_screw_len` after the ferrules are measured |
| 4 | Tone capacitor, knobs, wire, foil, cover screws, strings | — | — | Always | — |

If a wave-1 part can't arrive before the cut files go out, use the safe side in the gate table above, and get Josh's yes in writing.

## P17. Parts arrived, or Josh measured something

**When:**
- "The parts arrived", "the Gotoh came", "I measured X";
- before a cut package goes out (the gate above);
- after the body is cut, for the pocket and neck measurements.

**Reads:** `<project>/parts/parts-list.md`; `<project>/design/parameters.md`; the measure list below; the last check report.

1. **Log the arrival.** Open `<project>/parts/parts-list.md` (for a new guitar, copy its columns). Its statuses are to choose, chosen, ordered, in hand, measured. Set the part's status to "in hand". [judgement]
   Done when: the part has a row marked "in hand".
2. **Check it's the part we designed for.** Compare the model number with the parameter block's source. A different model goes to P11, then comes back here.
   Done when: the model matches, or P11 is started.
3. **Measure, one value at a time.** Read Josh the part's rows from the measure list, and say exactly what each is measured from and to, before he measures. For the bridge's string heights (`sad_min`, `sad_max`): the string's underside at the saddle, above the plate's underside (the surface the plate sits on), saddles fully down, then fully up. A reading from the saddle top or the plate's top surface is a different number: convert it (add `plate_t` for a plate-top reading) and log what was measured. If Josh gives a value without saying what it was measured from, ask before recording it. Ask which instrument he used. Take each length twice with digital calipers; if the readings differ by more than 0.05 mm, take a third and use the middle one. Weigh on a kitchen scale to 1 g. [judgement]
   Done when: every row for that part has a value, or "can't measure" with the reason.
4. **Record** each value in `<project>/parts/parts-list.md`: value, unit, date, instrument, who measured, and the drawing's value beside it.
   Done when: the values are in the file in the same turn they were given (working-with-josh rule 1).
5. **Update the parameters.** In `<project>/design/parameters.md`, set each parameter the part feeds to the measured value, change its status from "drawing" or "estimate" to "measured", and point its source at the parts-list row and date. A row that's now one number gets Fusion "yes". If a measured value differs from the drawing by more than 0.2 mm, flag it in the report to Josh. [judgement on the threshold]
   Done when: no parameter that this part feeds still says "drawing" or "estimate", except values marked "can't measure".
6. **Update Fusion** through the working loop (P3), only in a session where Josh has Fusion open. Upsert each parameter with the comment `src: measured YYYY-MM-DD (instrument); status: measured` (a parameter comment holds it [A2·3]; the format is [judgement]). Then `computeAll` and the health check; fix every warning, yellow included [E3·3 p.23].
   Done when: the state report shows the new values and no warnings.
7. **Re-run the checks the part feeds** (table below), through P13, P14 and P15.
   Done when: each listed check has a pass or fail in the check report.
8. **Apply the rules that measurements trigger:**
   - **Short saddle travel.** If the measured rear limit falls short of the low E's witness point by Δ, move the stud line Δ toward the tail (C2's example, in design coordinates: −6.35 → −5.0) and re-check the high E [C2-B4]. Every trem route moves with `stud_y`.
   - **String height.** Run the stack-up with the real saddle heights. If it fails, give Josh the numbers in one line and add "pocket depth is deferred (OPEN-01)". Don't recommend a depth or push the decision.
   - **Irreversible cuts.** List every cut whose size changed. If a package already sits in `<project>/shop/outbox/`, mark it superseded; the next one goes through P18 into a new folder.
   Done when: each rule is applied or marked "not triggered".
9. **Update the gate.** In `<project>/parts/parts-list.md`, mark which rows of the gate table are now measured.
   Done when: the gate status says which parts still block a cut package.

**Log:** in `<project>/decisions/log/YYYY-MM.md`, the part, the values that moved, the checks re-run and their results. In `<project>/STATUS.md`, the gate status and any new decision for Josh.

## Measure list

Each value feeds the parameters named; their values live only in `<project>/design/parameters.md`. Names marked * are new (see the note at the end).

**Two-point vibrato (the offset fly: VS-100N; the measure list was written for the Gotoh 510, which shares studs and inserts)** [C2-Q][C3-Q][H1 §1][F2-2]

| Measure | Feeds |
|---|---|
| Each saddle's front-most and rear-most string-contact point, relative to the stud centres | `sad_rear_lim`*, `sad_front_lim`*, `witness_targets`, the saddle envelope, `stud_y` [C2-B2] |
| The string's underside at the saddle, above the plate's underside, saddles fully down and fully up (step 3) | `sad_min`, `sad_max`, the stack-up [C2-H3] |
| Stud lift range; stud thread and length | stack-up; insert depth [C2-Q] |
| Insert: smooth-body and knurl diameters, length | `insert_d`, `insert_depth` [C2-Ho9] |
| Block: width, thickness along the strings (scaled, not dimensioned), height, front face to the stud line | `block_w`, `block_h`, `block_y`, the trem block pocket [H1 §1][C3-Q] |
| Block swing at full dive and full pull-up; arm-insert depth below the plate and its position | `dive_max`, `pullup_max`, dummy travel states, `arm_socket`, the arm notch [C2-B6][C3-Q] |
| Plate outline and arm boss | plate seat [H1 §1] |
| Saddle-screw hex size; weight | set-up (E6); weight and balance [C2-Ba1] |

**P-90 soapbars** [C2-Q][C3-Q][H1 §2]

| Measure | Feeds |
|---|---|
| Cover length, width and height | that position's route, cover + 2 × `pu_clr` (`pu_l_bridge`, `pu_w_bridge`, or the neck's); route corners ≤ the cover's own corner [B2-R6] |
| Overall height, pole tops to screw tips; pole protrusion | `pu_d_bridge`, `pu_d_neck`, the pickup floor window [C2-P3] |
| Mounting-screw spacing and length; spring free and squashed length | screw length ≈ floor to cover top + 10 mm [C2-P5] |
| DC (direct current) resistance; weight | wiring log (E6); weight and balance [C2-Ba1] |

**Controls and jack** [C2-Q][C3-Q]

| Part | Measure | Feeds |
|---|---|---|
| CTS pots | bushing length and thread; nut and washer thickness; hole size on their sheet; anti-rotation lug size and offset from the bushing | wood over the cavity at the pots; `pot_hole_d`; `pot_lug_d`*, `pot_lug_off`* (or snap the lug off) [C2-Ho1][C2-Ho2] |
| Mini toggle | threaded bushing length; nut and washer thickness; stated maximum panel; hole size; lug mapping | `lid_toggle`, `toggle_relief_d`, `toggle_hole_d` [C2-Ho3]; wiring (E6) |
| Barrel jack | bore diameter; minimum and maximum wall; outer nut and washer diameter; thread length | `jack_bore_d`*, `jack_spot_d`*, the jack-wall probe [C2-Ho4] |
| Strap buttons | screw size (S, M or L) and length; button base diameter | `strap_pilot_d`*, `strap_spot_d`* [C2-Ho7] |
| Cavity cover | sheet thickness; copper-foil tape thickness; screw size and length | `cover_t`, `foil_t`*; rebate depth = cover + foil (+ finish if unmasked) [C2-W3][C2-Ho8] |

**Other parts:** knobs (diameter; fit on the split shaft); the toggle tip (thread); springs and claw (the spring count for the gauge, OPEN-19; claw screw length); the nut (width to the slot, `nut_slot`); side-dot rod (diameter).

**Neck parts** [E4 §P1.2][B3-D1]

| Part | Measure | Feeds |
|---|---|---|
| Fretboard | nut-slot face to slots 1, 12 and 22 (slot 12 should be half the scale); thickness at the centre and edges; slot depth at the centre and edges of slots 1, 12, 22 (not published); nut-slot width | `fN` check, `fb_thk`; fretting (E4) [B3-D1][E4·5] |
| Fret wire | crown width and height; tang height including the barbs | `fret_w`, `fret_h` (stack-up); slot depth check [B3 §4.4] |
| Truss rod | overall length; bar width and depth; adjuster sleeve diameter and length; whether its sheet wants a closed channel end | `tr_len`, `tr_w`, `tr_d`, `tr_adj_w`, `tr_adj_len` [B3-D6][E4·1] |
| Tuners | bushing hole; maximum headstock thickness; post height and string-hole height; minimum post spacing; anti-rotation pin position; weight | `tuner_d`, `hs_thk`, `tuner_pitch_min`, break angles [B3-H3] |
| Neck screws and ferrules | screw length, root diameter, head type; ferrule outer diameter, flange diameter, seat depth | `neck_screw_len`*, `pilot_d` (= root diameter [C2-X3]), `ferrule_d`*, `ferrule_seat`* [B3-K8][Koch p.23] |
| Neck blank | thickness, width, length; flatness; ring orientation and runout; weight | enough for the heel and head [E4 §2.1] |

**Ferrules: what's known.** Koch describes round neck ferrules 15 mm across and 4 mm thick, set in 15–16 mm (5/8") counterbores, with 45 mm screws [Koch p.23]. Our heel is thinner than a Fender's, so our screws will be shorter: measure before buying them (P26). That's a starting estimate for `ferrule_d`. The counterbore depth for a recessed ferrule depends on the model bought, so `ferrule_seat` stays "estimate" until P17 measures it. The back under the neck screws stays flat, so the back round-over stops short of it [Koch p.115].

**Alder body blank** [C1-L13][C3-N-J]

| Measure | Feeds |
|---|---|
| Thickness at 6–8 points, as received | `blank_t_raw`*: the depth-table header (P18). If it's less than `t_blank` plus a facing allowance, stop and tell Josh (P12) |
| Length and width | `blank_L`, `blank_W` (only when P28 is open) |
| Flatness (straightedge and feeler gauges) and squareness; one piece or glued; checks and knots | stock-prep note for the shop [C1-L13] |
| Weight | density = mass ÷ (length × width × mean thickness) → `rho_alder` [C3-N-J] |

**After the body is cut** [E4 §P1.2][C2-Q]
- Neck pocket: width at the mouth and at the end, length, depth at four corners. These, not the model, set the heel fit (P26).
- The finished neck: weight, and its balance point on a dowel [C2-Ba4].

## Which checks to re-run

| Measured | Re-run | Procedure |
|---|---|---|
| Gotoh heights, `fret_h`, `fb_thk` | string-height stack-up; bridge seat; pickup floors | P14 |
| Gotoh saddle travel | saddle envelope; stud line to nut (from the real board's nut slot) [C2-B5] | P14 |
| Gotoh block, swing, arm, plate | trem route sizes; Interference at rest, full dive and full pull-up; plate seat ≥ 1 mm at `dive_max` [C2-B6] | P13, P14 |
| P-90 heights and covers | pickup floor windows; cover rim ≥ 2 mm below the surface [C2-P4]; walls to the neck pocket and the trem slot | P13, P14 |
| Pots, toggle | wood over the cavity at each pot; toggle roof | P14 |
| Jack, strap buttons, cover | jack wall; by-hand list; ledge depth and cover clearance | P14, P18 |
| Ferrules, screws | screw reach (tip ≥ 3 mm short of the board's glue line); screws against the truss rod | P21 checks |
| Fretboard, rod, tuners, frets | neck stations, channel, break angles, stack-up | P21 checks |
| Blank | depth-table header; body weight at the measured density | P18, P15 |
| Any weight | whole-guitar weight and balance, replacing the allowance with real parts | P15 |

## New parameters this file uses

For `<project>/design/parameters.md`, status "estimate" until measured: `sad_rear_lim`, `sad_front_lim`, `pot_lug_d`, `pot_lug_off`, `jack_bore_d`, `jack_spot_d`, `strap_pilot_d`, `strap_spot_d`, `foil_t`, `neck_screw_len`, `ferrule_d`, `ferrule_seat`, `blank_t_raw`.
