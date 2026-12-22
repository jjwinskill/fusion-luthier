# The neck model in Fusion (P21)

The neck lives in the same Fusion design as the body, as a `Neck` component driven by the same parameter table. Josh builds the neck by hand (whether any of it goes to the CNC (computer numerical control) shop is open: `<project>/decisions/OPEN.md`). So the model has three jobs:
1. prove the neck fits the body: heel, screws, string height;
2. be the source of the full-size templates (P23);
3. optionally, the neck's CNC files (P22).

**The rule that shapes everything here:** the neck pocket and the heel both take their outline from one root layout sketch, `LAYOUT_neck_joint`. Neither component projects the other's geometry. Experienced Fusion users keep skeleton sketches at the root and avoid references between components, because a chain of references breaks "like a house of cards" [E3·4]. This replaces the older plan of projecting the heel into the pocket sketch [B3-D3].

Acronyms in this file: GUI (graphical user interface), API (application programming interface).

## P21. Design or change the neck

**When:**
- "design the neck", "change the neck";
- a change of radius, nut width, profile, headstock, truss rod or tuners;
- a neck part was measured (P17).

**Reads:** `<project>/design/parameters.md` (neck block, plus `pocket_*`, `heel_*`, `stud_y`, `t_blank`); `<project>/decisions/OPEN.md` (neck items); `<project>/parts/parts-list.md`; `playbooks/fusion/working-loop.md` (P3, P4).

**Who does what:** Claude scripts the parameters, layouts, station planes, channel, holes and checks. Josh drives the lofts, the transitions and the heel blend in the GUI, with coaching (P4): loft failures are easier to see than to script around [B3-G7].

1. **Confirm the open choices.** Read the neck items in `<project>/decisions/OPEN.md` (OPEN-05): radius, board wood, nut width, profile and depths, tuner model, truss-rod model, board-end width against the heel. Ask about any that block the step you're on. A value that's still open gets no Fusion parameter: the feature that needs it waits, or, if Josh wants to model ahead, uses a placeholder at a value he gives (`<project>/design/parameters.md`, the Fusion column). `pocket_d` and `heel_thk` belong to OPEN-01, which the body's pocket stage raises: use what Josh decided there, or his placeholder, and don't push the decision.
   Done when: each choice is decided, or has a placeholder Josh gave, or its feature is listed as waiting.
2. **Parameters.** Upsert the neck block's Fusion "yes" rows (reference table below), each with a source and status comment [A2·3], plus any placeholder Josh gave, commented `status: placeholder`. A short script writes the 22 fret expressions, since parameters can't loop [B3-D5]. Make secondaries expressions, not copies: `heel_w` = `pocket_w`, `heel_end_r` = `pocket_r` [E3·1].
   Done when: every "yes" name in the neck block exists in Fusion with a comment, and every placeholder is listed in the state report.
3. **Component.** Create `Neck` if stage 2 of the new-design set-up didn't. Restructuring later is itself a timeline feature and can't be done while the timeline is rolled back [E3·3 pp.7–10]. Never drag it; it's built in place from root references [E3·3 pp.45–46].
   Done when: `Neck` exists in the root, with no bodies in the root component.
4. **Side layout and the glue plane (root).** Sketch `LAYOUT_neck_side` on the root YZ plane (the string centreline):
   - the pocket floor at `t_blank` − `pocket_d`, and the heel end at `heel_end_y`, each dimensioned from the origin, not projected from another sketch [E3·4];
   - the glue line: `heel_thk` − `fb_thk` above the floor at the heel's body end, falling toward the nut at `pitch`, so the heel is thickest at its body end [B3-D8];
   - the board top (`fb_thk` up) and the fret plane (`fret_h` above that);
   - the centre rail: the back's depth on the centreline, `d1` and `d12` below the board top at frets 1 and 12, straight between and on to the heel start [B3 §2.4 step 2];
   - the headstock face `hs_drop` below the glue line, its back `hs_thk` further down, and the transition of length `hs_trans`, starting behind the adjuster pocket [B3-N4].
   Then make the datum `Neck glue plane`: a plane at 90° to YZ through the glue line (API: check `ConstructionPlaneInput.setByAngle` with `apiDocumentation` first; UNVERIFIED).
   Done when: the sketch is fully constrained (black), every dimension is a parameter, and the plane exists.
5. **Plan layout (root).** Sketch `LAYOUT_neck_plan` on `Neck glue plane`: the centreline; the nut line `scale` from the scale point (Y = 0); fret lines at `fN`; the board end at `fb_end`; board edges from ±`nut_w`/2 to ±`fb_end_w`/2; Josh's headstock outline and tuner centres; the truss-rod channel and adjuster pocket. **Don't draw the heel here**: it comes only from `LAYOUT_neck_joint`.
   Done when: fully constrained, and the flex test (step 15) moves the frets with `scale`.
6. **Station planes.** Offset the root XZ plane to each station: just behind the nut, fret 1, fret 5, fret 12, and the heel start. The heel start sits `heel_blend` toward the nut from where the body's edge crosses the neck (the NiteFly arc, on the centreline); Koch starts the carve about 12.7 mm (half an inch) out from that line [Koch p.163]. Name them `ST_nut`, `ST_f1`, `ST_f5`, `ST_f12`, `ST_heel`. Planes from origin geometry are the most stable reference [E3·3 p.20]. Being vertical rather than square to the 1° neck changes a depth by under 0.01 mm [judgement].
   Done when: five named planes exist, each driven by an expression.
7. **Station profiles (in `Neck`).** On `ST_nut`, `ST_f1`, `ST_f12` and `ST_heel`, sketch the half-profile, taking its points by Project/Intersect from the root layouts only [B3 §2.4 step 4][E3·4]:
   - a vertical line `side_flat` down from the board edge at the glue plane;
   - a conic from there to the centre-bottom point on the centre rail, tangent vertical at the shoulder and horizontal at the bottom, with that station's rho (table below) [B3-D4];
   - a closing line along the glue plane.
   Mirror it, or draw both halves for an asymmetric neck [B3-Pr2]. `ST_f5` gets no profile: its template section comes from the lofted body (P23).
   Done when: each profile is one closed, black region.
8. **Loft the shaft (Josh, coached).** Profiles in order, Guide Type Rails: the centre rail and the two board-edge lines [B3 §2.4 step 5]. Two errors and their fixes: "rail doesn't intersect the profile" means Project/Intersect the rail into each profile sketch; "rail isn't smooth" means the rail needs tangent constraints [B3·5, B3·6]. Use a loft, not T-splines: T-splines don't update from parameters [B3-N1].
   Done when: one solid shaft body, the loft is healthy, and Section Analysis at each station matches its sketch within 0.05 mm.
9. **Heel.** In `Neck`, extrude the heel region of `LAYOUT_neck_joint` (the pocket's outline, from the heel end to the NiteFly arc) from the pocket floor (a start offset of −`pocket_d` from the sketch's plane) up to `Neck glue plane`. The tilted plane builds the pitch in: no wedge to split off. The pocket floor stays flat and the pitch is on the heel (settled); don't port the old `hardware.py` `angle_deg`, which tilted the floor the wrong way [C2-Q5].
   Then the blend (Josh, coached): loft from the shaft's end profile at `ST_heel` to the heel's end face at the arc, tangent (G1) at the shaft, and join all three [B3 §2.4 step 7]. All the shaping happens between `ST_heel` and the arc. Inside the arc, the heel sits in the pocket and keeps its full section [E4 §1 item 2][Koch p.163].
   Done when: the heel is healthy, and Interference between the heel and the body shows no overlap.
10. **Headstock: the owner's own design.** An original outline, never a copy of a maker's; the project's decisions say which influences are welcome (offset-fly: D-130). Josh gives the shape (a sketch, a photo of a drawing, or points); Claude draws it in `LAYOUT_neck_plan` as lines and arcs tied to parameters, and shows it true-scale and labelled (working-with-josh rule 8).
    - Extrude from the face (`hs_drop` below the glue plane) down by `hs_thk`, set from the bought tuner's maximum (13.7–15.5 mm across Fender, Bailey and Gotoh listings) [B3-H3][E4·14].
    - Join it with a short tangent loft that starts behind the adjuster pocket, never over it [B3-N4]. No volute is needed on a flat one-piece head [B3-H5].
    - Tuner holes `tuner_d`, spaced ≥ `tuner_pitch_min`. Put the high strings' posts nearest the nut, and use staggered or height-adjustable posts, so every string breaks at least `break_min` over the nut with no string trees [B3-D7].
    Done when: Josh approves the outline, and the break-angle check passes.
11. **Truss-rod channel.** Choose the rod first [B3-D6]. Cut the channel from the rectangle in `LAYOUT_neck_plan`, `tr_w` wide and `tr_d` deep from the glue plane, with the adjuster pocket (`tr_adj_w` × `tr_adj_len`) open at the headstock face and an access slot for the key [B3 §2.4 step 9].
    - StewMac Hot Rod low-profile: #2651/#2652 widen the channel's top 1.6 mm (1/16") each side over the last 54 mm; #2650/#2653 go 10.3 mm deep for the first 102 mm [E4·1]. A metric 6 × 9 mm rod needs a true 6 mm channel [B3·43].
    - Model the rod as a dummy body for clash checks only; cut the channel from the sketch, so swapping the rod (P11) can't break the cut [judgement, from E3·4].
    Done when: the channel matches the rod's sheet, and the wood checks below pass.
12. **Fretboard** (a body in `Neck`). Extrude the board plan up from the glue plane by `fb_thk`. The bought board is the datum: its measured slots win over the model [B3-D1].
    - One radius: cut the top with an arc of `fb_r_nut` swept along the centreline.
    - Compound: arcs `fb_r_nut` at the nut and `fb_r_end` at the board end, tops on one straight centreline, joined by a surface loft with two straight edge rails. That makes a cone, so straight lines along it stay straight [B3-F3].
    - Add the nut slot, side-dot positions midway between the real slots, and fret crown bodies (`fret_w` × `fret_h`) at each slot, for clearance checks [B3-F4].
    - If `fb_end_w` < `heel_w`, there's a step at each side of the heel: Josh's call (OPEN.md) [E4 §1 item 9].
    Done when: the board is healthy, and its slot 12 sits `f12` from the nut face (or at the measured value).
13. **Holes and dummies.** Screw pilots (`pilot_d`), marked "drill through the body by hand" (P26) [B3-D9]; screw and ferrule dummies from `neck_screw_len`, `ferrule_d` and `ferrule_seat`; tuner posts at their real heights. Every cut sets `participantBodies`, so dummies are never cut.
    Done when: each dummy exists and none is cut.
14. **Run the neck checks** (table below). Report each with its value, target and source.
    Done when: every row is pass, fail, or "waiting on a measured part".
15. **Flex test.** Push `nut_w`, `fb_r_nut`, `fb_r_end`, `d1`, `d12`, each rho, `hs_drop` and `side_flat` across their ranges, one at a time. Put each back with undo, never by typing the old value back [E3·4]. A feature that fails inside its range has a fragile reference: fix it now.
    Done when: every flex leaves the model healthy, and the state report after the undos matches the baseline.

**Log:** in `<project>/decisions/log/YYYY-MM.md`, what changed and the check results. Ask Josh about a version (P31). If the change moves a template, note that P23 must be reprinted.

## Neck parameters

Values live in `<project>/design/parameters.md`; this table says what each is and where its rule comes from.

| Parameter | What it is | Rule or source |
|---|---|---|
| `scale`, `fN` | nut to scale point; fret N from the nut | `fN` = `scale - scale / 2 ^ (N / 12)`; Fusion separates function arguments with `;` [B3-D5] |
| `fb_end` | board end from the nut | between slots 22 and 23, so the unused slots are cut off [B3 §2.3] |
| `nut_w`, `fb_end_w` | board width at the nut and the end | same edge margin at both ends; check against the bridge's string spacing [B3 §2.3] |
| `fb_thk`, `fb_r_nut`, `fb_r_end` | board thickness and radii | measured board [B3-D2]; equal radii make a cylinder, unequal a cone [B3-F3] |
| `fret_w`, `fret_h` | fret crown | the wire bought [B3-G3] |
| `d1`, `d12` | neck depth with the board, no frets | Fender Modern C 20.8 / 22.1; '60s C 20.8 / 22.9; Warmoth Standard Thin 20.3 / 21.6 [B3-Pr1]. The Fly is 1–2 mm slimmer than Gibson or PRS (Paul Reed Smith) [C3-A10]. Published depths vary, so judge by the printed templates [B3-N5] |
| `rho1`, `rho12`, `rho_heel` | conic shape per station | table below; `ST_nut` uses `rho1` [judgement] |
| `side_flat` | vertical side under the board edge | B3's design choice, unverified [B3-G3] |
| `heel_w`, `heel_end_r` | heel width and end radius | `= pocket_w`, `= pocket_r`; the corner cutter must be ≤ 2 × `pocket_r` [C1-L24] |
| `heel_end_y`, `heel_thk` | heel end; neck thickness with the board at the heel's body end | the string-height stack-up [C2-H5][C2-H4] |
| `heel_over` | oversize per side on what gets cut | below [D1-C8] |
| `heel_blend` | the blend zone: `ST_heel` to the body-edge line | Koch's half an inch [Koch p.163] |
| `pitch` | neck angle on the heel | settled [D-032, D-033] |
| `hs_thk`, `hs_drop`, `hs_trans` | headstock thickness, face drop, transition length | the tuner's maximum [B3-H3]; break-angle lever [B3 §5.2]; [B3-G3] |
| `tr_w`, `tr_d`, `tr_len`, `tr_adj_w`, `tr_adj_len` | channel and adjuster pocket | the rod bought [B3-D6][E4·1] |
| `tuner_d`, `tuner_pitch_min` | tuner hole; minimum post spacing | the tuner bought [B3-H3][B3-G3] |
| `pilot_d`, `clear_d` | neck pilot; body clearance | one size up in roasted maple; a free-passing hole in the body [B3-D9] |
| `neck_screw_len`, `ferrule_d`, `ferrule_seat` | screw and ferrule | measured (P17) [B3-K8][Koch p.23] |

## Profile shapes

The half-profile is a conic from the shoulder to the centre-bottom point; rho sets how far it bulges toward the corner. Fusion takes rho strictly between 0 and 1 [B3-D4].

| Shape | Rho | How |
|---|---|---|
| C | 0.41–0.45 (0.414 is a true quarter-ellipse) | tangent vertical at the shoulder, horizontal at the bottom |
| D (flatter back) | 0.5–0.6 | the same, with a smaller `side_flat` |
| U (full shoulders) | 0.6–0.7 | the same, deeper |
| V | about 0.3–0.4 on the shoulder | release the bottom tangent and set an angle; a small fillet at the point |
| Asymmetric | bass higher than treble | draw both halves separately [B3-Pr2] |

Rho can change along the neck: a V at fret 1 blending to a C at fret 12 is a '50s pattern [B3-Pr2].

## The oversize heel (hand fit)

Cut the pocket at nominal (`pocket_clr` 0) and make the heel `heel_over` oversize a side, then sand it to fit: it should drop in or be a little snug [D1-C8][B3-K1]. Ron Thorn mills heels 0.38 mm over and hand-sands them just before assembly, because wood moves [D1·5]. Wood routers hold about ±0.025–0.13 mm [D2-T1], so a modelled 0.05 mm gap would be lost in the noise. Status: proposed, Josh to confirm (`<project>/decisions/OPEN.md`).
- **In the model** the heel is at the fit size, so Interference shows zero overlap.
- **On what gets cut**, the outline is offset outward by `heel_over`: the plan template (P23) and any CNC heel (P22) [judgement].
- The pocket and heel are masked for finish, so no finish allowance [C2-F2].

## Neck checks

| Check | How | Target | Source |
|---|---|---|---|
| Stations | Section Analysis at each station | depth within 0.05 mm of `d1`, `d12`; Josh judges the printed templates by hand | [B3 §2.4 step 12][B3-N5] |
| Heel and pocket | Interference, heel against body | no overlap; both from `LAYOUT_neck_joint` | [E3·4] |
| Pitch | probe the heel at both ends | thicker at the body end by L × tan(`pitch`) | [B3-D8] |
| Heel blend | depth at `ST_heel`: carved back against the heel underside | close enough to blend without a hump (Josh judges) | [C2-Q][judgement] |
| Wood under the channel | probe at the heel, and behind the channel at the nut | heel: report it with the screw engagement; nut: ≥ 3 mm over the rod | [B3-T4][C3-N-A][Koch p.165] |
| Screws against the rod | Interference, screw bodies against the rod; offset from the centreline | no clash; screws ≥ 9 mm off the centreline | [B3-K10] |
| Screw reach | screw tip against the board's glue line | tip ≥ 3 mm short of it; recompute after the ferrule seat | [B3-K8][judgement] |
| Break angle | arctan((string height over the face at the nut − string-hole height) ÷ nut-to-post distance) per tuner | ≥ `break_min` on every string, rising evenly | [B3-H2][B3-D7] |
| Headstock | transition start; `hs_thk` | behind the adjuster pocket; ≤ the tuner's maximum | [B3-N4][B3-H3] |
| String height | the stack-up with the real `fret_h`, `heel_thk`, `pitch` | the fret plane at the saddles inside the bridge's measured range | [C2-H4] |
| Set-up reach | from the stack-up | the bridge can reach the action, relief and float targets (P25 has them). Floating the vibrato or decking it is Josh's call | [C3-A9][C3-T1] |
| Nut position | the stud line to the board's nut face, along the fret plane | `stud_to_nut` | [C2-B5] |
| Board end | the board end against the neck-pickup route | clear | [B3 §4.3] |
