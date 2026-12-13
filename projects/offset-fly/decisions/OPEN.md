# Open decisions: Josh's pending calls

Each item gives the question, the options with their trade-offs, the research behind it, and when to raise it. **Respect every "Raise" line.** An item marked deferred or pinned stays quiet until its trigger, even when a procedure touches it: leave its value out (it gets no Fusion parameter, `<project>/design/parameters.md`) and say so in one line. If a check fails because of it, give the numbers in one line, add "<the question> is deferred (OPEN-nn)", and don't recommend.

When Josh decides, follow P33 (`playbooks/decisions.md`): add the decision to `DECISIONS.md`, delete the item here, and log it.

Values are named, not quoted: see `<project>/design/parameters.md`. Finding IDs such as `[C2-H4]` are explained in `research/README.md`.

## Quick list

| # | Question | Raise |
|---|---|---|
| OPEN-01 | Pocket depth versus pitch (string-height stack-up) | **Deferred** until the rebuild models the pocket |
| OPEN-02 | Neck: any CNC, or all by hand? | Before the shop package (P18) |
| OPEN-03 | Finish type, look and masking | Masking list before P18; finish after the neck fits |
| OPEN-04 | Flip and back cut (stock, hold-down, registration) | **Pinned**: only when Josh raises it |
| OPEN-05 | Neck details: radius, board wood, nut width, profile, tuners, truss rod, heel fit | Neck stage (P21); heel fit before P18 |
| OPEN-06 | Cavity cover material | Before P18 |
| OPEN-07 | Upper strap-button position | Before P18 |
| OPEN-08 | Side-jack type | Before the carve fixes the jack edge |
| OPEN-09 | Arm or horn thickness after strength testing | After the strength test on the Fusion body (P8) |
| OPEN-10 | Body wood: alder confirmed, or maple? | With OPEN-09 |
| OPEN-11 | Weight: is about 7.1–7.3 lb fine? | At the dome stage (P15) |
| OPEN-12 | Float or deck the vibrato | Set-up; routes allow both |
| OPEN-13 | Outline source of truth after the rebuild | First outline edit after the rebuild (P7) |
| OPEN-14 | (Brand settled 13 Dec as D-094: the StewMac Modern pair.) Still open: cover colour, black or cream, with OPEN-03 | With the finish decisions |
| OPEN-15 | Rolled edge versus a fillet's edge angle | Round-over stage (P5) |
| OPEN-16 | Neck-pocket side walls beside the shelves | Dome stage (P5) |
| OPEN-17 | Handover extras: contour map, station sheet | Before P18 |
| OPEN-18 | Hollows tighter than the shop's ball | After the shop names its ball (P20) |
| OPEN-19 | Build-stage questions | At each stage |
| OPEN-20 | Fusion names and the version scheme (follows the repo name, D-078) | At the rebuild's first save (P31, test T5) |
| OPEN-21 | Git tags for each Fusion version | At the first version (P31) |
| OPEN-22 | Flex ranges to test | Before the first flex test (after rebuild stage 1) |
| OPEN-23 | Neck ferrule model | Before the shop package if the counterbores are machined; else at the neck fit |
| OPEN-24 | Stud inserts before or after finishing | **Parked** (D-077); settle before the mock-up (P25) |

---

### OPEN-01. Pocket depth versus pitch: the string-height stack-up

**Raise:** deferred until the rebuild stage, when the pocket is modelled (P34 stage S11, `playbooks/body/routes-holes.md`). Josh, 13 Dec, asked to settle it during research: "We're not there yet." Don't raise it before then. Meanwhile, if a check fails because of it (P14's stack-up, P17's saddle heights), give the numbers in one line, add "pocket depth is deferred (OPEN-01)", and don't recommend. No shop question states a depth.

**The question.** With the settled 1° heel pitch [D-032, D-033], a 15.9 mm pocket and a normal 25 mm heel, the fret plane sits about 14.5–14.7 mm above the top at the saddles. The Gotoh's saddles can serve a fret plane only up to about 10–11 mm, so they fall 3–5 mm short [C2-S1, C2-H4]. C3 got about 4.4 mm independently, by comparing with a Strat [C3-S4].

**Options:**
- **Keep 1°, deepen the pocket** to about 19.5–20.5 mm (C2's pick). That leaves 23.5–24.5 mm under the floor, still above the 18 mm fail line. Cut deep: a too-deep pocket takes a veneer shim; a too-shallow one has to be re-routed. A heel shim makes it worse, because it adds angle [C2-H4].
- **Thinner heel.** Limited by the neck's depth near the heel, about 23–24 mm. Less wood under the truss-rod channel and less screw engagement [C3-S4, C3-N-A].
- **Less or no pitch.** About 17 mm of pocket with none. Reopens D-032.
- **Higher saddles** (a Fender-thick heel): only if the measured saddle range allows it [C3 Q2].

**Research:** C2 §2.2 (method, table, script), C3 §1 #4. Parameters: `pocket_d`, `heel_thk`, `fret_h`, `heel_end_y`, `sad_min`, `sad_max`, `h_sad_lo`, `h_sad_hi`.
**Needs first:** the Gotoh's measured saddle range (parts gate, P17). If it can't be measured in time, C2's advice is the deep end, since a too-deep pocket takes a shim [C2-H4]; that's input for Josh's call, not a default.
**Affects:** the stack-up check (P14), pickup depths `pu_d_bridge` and `pu_d_neck`, the neck model (P21), the depth table (P18).

### OPEN-02. Neck: any CNC, or all by hand?

**Raise:** no deferral given. Natural point: before the shop package (P18), because neck files add work to the one shop day [judgement].

**The question.** Josh's brief says "I'm making the neck myself" [D-060]. The old plan had the CNC cut the precise parts: heel, truss-rod channel, headstock outline and tuner holes, and the back if the shop day allowed. E4 assumed no neck CNC at all.

**Options:**
- **All by hand from a template pack** (E4): a 1:1 plan template, side elevation, station sections, a facet table, radius gauges and a truss-rod detail, printed from Fusion. Router, drill press and hand tools. No neck files for the shop [E4 §1 #1, E4 §P1.3].
- **Shop cuts the template boards only** (plywood or acrylic from DXF), Josh does the rest [E4 Q1].
- **Minimum CNC:** channel, headstock outline, tuner holes and heel outline, all 2.5D DXF work [B3 §9 #7]. Needs two centreline pins in the waste and a hold-down along the length [C1-L21, C1-L22].
- **Plus the 1° heel face and a rough back carve:** 3D work, needing STEP and the shop's 3D licence [B3 §8].

**Research:** E4 (whole report), B3 §8–9, C1 §2.5–2.7 (neck flip failures 2–10 mm). Procedure P22 exists only if this lands on any CNC.

### OPEN-03. Finish type, look and masking

**Raise:** agree the masking list before the shop package (it puts a "mask" column in the depth table). Choose the finish itself after the neck fits and every hole is drilled, which is the build order E5 and E6 recommend [judgement on timing].

**Options** [E5 §1 #2, §2.3]:
- **Wipe-on oil-based polyurethane** (ColorTone Wipe-On Poly, Arm-R-Seal): no spray gear, a moderately tough satin to semi-gloss film, can be tinted. E5's default for a first build at home.
- **Tru-Oil:** the easiest, but a thinner, softer film. Best on the roasted maple neck.
- **Aerosol nitrocellulose:** the classic gloss, solid colour or burst, and easy to repair. Extremely flammable, 9–12 coats over several days, 1–4 weeks of cure before buffing, and it needs a safe outdoor space. StewMac ships its cans only within the contiguous 48 US states.
- **Water-based lacquer or polyurethane:** low fumes, but made for an HVLP (high-volume, low-pressure) gun; no guitar-grade rattle can was found.

**Also Josh's:** the look (natural, see-through colour, solid, burst) and sheen; the neck's finish (oil and wax, or a satin film like the body); finishing before or after the neck is fitted (E5 and StewMac say after); where he'd spray; the season [E5 Q1–8].
**Sets:** `finish_t` for unmasked features (one value per finish, in `<project>/design/parameters.md`) and the masking list [C2-F2, C2-F3]. Before the body is cut, a finish choice is logged here as a proposal (`body-prep-finish.md`).
**Research:** E5 (whole report), C2 §2.6.

### OPEN-04. The flip and the back cut (pinned)

**Raise:** pinned by Josh on 12 Dec: "the body blank and cut to the back are something you and I will need to discuss later, so let's put a pin in that". Open it only when Josh raises it. Keep it off the shop questions until then: nothing about the back side, through features lining up, the flip, pins, tabs, stock size or hold-down (`playbooks/shop/questions.md`). Also on his pins list.

**The topic.** How the shop holds the single body blank, the blank's size, and how the back gets cut: flipping the blank and lining the two sides up.

**Josh's idea (12 Dec):** leave the body tabbed to a full-width frame, cut the back, then cut the tabs by hand, with registration pins for the flip. It's a standard method.

**Research to bring when it opens:**
- every documented flip failure was origin or pin geometry, 2–10 mm. Name one origin on the string centreline; the body's bounding-box centre is `bbox_offset_x` bass-side of it [C1-S1];
- production holds parts on pinned vacuum fixtures, locating on holes in areas routed later, not tabs [D1-S3];
- archtop makers leave a continuous border about 6 × 8 mm [D2 §1]; Maestro has face layers for a one-file, two-sided job [D2-H1];
- pins drilled through in one operation, a round and a diamond pin, an L-shaped check slot [C1-L15 to L17];
- stock parameters for then: `blank_L`, `blank_W`, `frame_margin`, `tab_*`, `min_wall` [B2-P2].

Most of this is the shop's call. Procedure: P28 (`playbooks/shop/export-package.md`).

### OPEN-05. Neck details

**Raise:** at the neck stage (P21), one at a time, except the heel fit, which the pocket needs before the shop package. The parts and the template pack inform each [E4 §P1.1].

1. **Radius.** Josh: "probably match the Jazzmaster" (12 Dec).
   - 9.5" as bought: buy and go; easier low action with big bends.
   - 7.25" (vintage Jazzmaster): re-radius a 9.5" board with an 8" radius block. It removes about 0.29 mm at the board edges at the nut and 0.49 mm at the end, so measure the edge slot depth before fretting. Jumbo stainless on 7.25" is the hardest first fret job: tight bends, the shallowest edge slots, more choking [E4 §1 #4, B3 §9 #1].
   - Compound 10"→14.5": sold pre-slotted [B3 §9 #1].
2. **Fretboard wood: maple or ebony.** Maple about US$30, ebony about $65. A maple board needs a finish plan before fretting; ebony needs only oil, so it's the simpler first build [E4 §1 #10, B3 §9 #2].
3. **Nut width: 42 or 43 mm** (brief). 43 gives the high E more room for vibrato and bends; both fit the 56 mm heel [B3 §9 #3].
4. **Profile and depths** `d1`, `d12`: a C between Modern C (20.8 / 22.1 mm) and '60s C (20.8 / 22.9), or Standard Thin (20.3 / 21.6) for a slimmer, Fly-like feel. The Fly is about 1 mm slimmer at fret 1 and 1.5–2 mm at fret 12. Decide by holding printed templates [B3 §9 #4, C3 Q4, C3-A10].
5. **Tuners and break angle.** Locking is settled [D-065]. Open: the model (Gotoh SG381 MG-T, H.A.P.-M, Hipshot Grip-Lock, Graph Tech Ratio), staggered or height-adjustable posts, the layout, and `hs_drop`. The tuner sets `hs_thk`, `tuner_d` and the pin position. Aim for at least `break_min` of break on every string without string trees [B3 §9 #5, E4 §1 #8, C2-X2].
6. **Truss rod:** StewMac Hot Rod Low-profile 18" (#2652, a 6.35 × 9.53 mm channel, documented install) or a 6 × 9 mm rod (true 6 mm channel) [B3 §9 #6, E4 §1 #3].
7. **Board end width:** 56 mm to match the heel, or about 55 mm with a 0.5 mm step each side [E4 §1 #9].
8. **Nut:** pre-slotted, or cut from a blank [E4 Q6].
9. **Heel fit:** Ron Thorn's method, with the pocket cut at nominal (`pocket_clr` 0) and the heel `heel_over` oversize each side, sanded to fit? Or a modelled clearance? Shop tolerances (`tol_wood`) swamp a 0.05 mm gap [D1-C8, D1 Q2, D2 Q3].

### OPEN-06. Cavity cover material

**Raise:** before the shop package: it sets `cover_t`, the rebate and the ledge [judgement].

**Options** (discussed 12 Dec): wood from the blank's offcut, grain-matched, about 3–4 mm; plastic, black or tortoise, 2–3 mm (the usual); aluminium or brass, if the shop's router cuts metal. Recessed flush in a CNC ledge, or screwed on the surface. The back is flat at both cavities, so flat covers work [D-042].
**Also:** a separate spring-cavity cover, or one Fly-style cover over both rear cavities (TODO 12 Dec).
**Fixed by research:** the ledge is 7–8 mm wide where screws go [C2-W4]; rebate depth = `cover_t` + shielding tape + finish if unmasked [C2-W3].

### OPEN-07. Upper strap-button position

**Raise:** before the shop package, if the spot faces are to be modelled [judgement]. The holes themselves are drilled by hand.

**Proposal:** on the back of the bass horn, between frets 11.7 and 12.5, as the Fly does. C2's balance estimate passes `balance_t_min` comfortably, so no neck dive expected [C2 §2.7, C2-Ba3]. Josh hasn't confirmed it [C2 owner Q4]. The horn carries the strap load there, which bears on OPEN-09.
**Sizes:** `strap_pilot_d`, `strap_depth` and `strap_spot_d` [C2-Ho7].

### OPEN-08. Side-jack type

**Raise:** before the carve fixes the jack edge, since the spot face needs a flat on the 45° edge [judgement].

**Options** [C2 §2.5, C2 owner Q2]:
- **Barrel jack**, Switchcraft 151 or Allparts EP-0151 (recommended): one 11.9–12.7 mm bore through the `jack_wall`, a `jack_spot_d` spot face square to the bore. Least hand work.
- **Switchcraft #11 long-thread:** takes at most 6.35 mm of panel, so it needs an outside counterbore about Ø19–22 mm and 10–11 mm deep, with a cup or ferrule. More hand work.
- Rejected: an edge plate. A flat plate won't seat on a carved 45° edge.

**Note:** `<project>/design/outline/design.json` still says "Switchcraft #11 jack on an edge plate" (check C-2).

### OPEN-09. Arm or horn thickness after strength testing

**Raise:** after the strength test has been run on the real Fusion body (P8). Josh, 13 Dec: the outline may still change, "e.g. a thinner arm if the planned strength testing allows".

**What we know** (FEA, finite element analysis, 13 Dec, `tools/strength/`): knocks govern, and strap pull is negligible. To keep the reference strength (`horn_ref_force`; check C-9), horn C's narrow part needs at least `horn_t_min` for its wood, confirmed by direct runs on 13 Dec (the face knock governs; `<project>/design/strength/horn_results_og_revisited_2_hornC_38_40_32_28.json`). The test is comparative and uses a flat-horn approximation; extend it to read the STEP solid before trusting it on the carved horn. The old "carved-equivalent width" index was too generous.
**Linked:** OPEN-10 (wood), D-038 (keep today's bass-horn strength; check C-9), OPEN-07 (strap button on the horn). Procedure: P8, then P7 for an outline change.

### OPEN-10. Body wood: alder confirmed, or maple?

**Raise:** with OPEN-09.

Alder is decided [D-035]. On 12 Dec, asking for strength tests, Josh added: "it'll help us pick the wood for our blank too. My hypothesis is Alder or Maple."
**Trade-offs:** at 12% moisture, the woods' SG (specific gravity), MOE (stiffness) and MOR (bending strength) are `wood_alder`, `wood_soft_maple` and `wood_hard_maple` (Wood Handbook). Maple allows a thinner horn (`horn_t_min`) but makes a much heavier body (OPEN-11). Changing it is P12.

### OPEN-11. Weight: is about 7.1–7.3 lb fine?

**Raise:** at the dome stage, when the weight check (P15) first runs on the Fusion body [judgement].

The 6.5 lb target (`target_guitar_kg`) [D-043] is the whole guitar. The body alone must then stay under `body_max`, and drafts were 1.27–1.34 kg. The neck-and-hardware allowance `kg_neck_hw` looks low: `kg_neck_hw_real` is realistic. So the guitar likely lands about 3.2–3.3 kg (7.1–7.3 lb): light for a Strat-class guitar, heavier than a Fly. Reaching `target_guitar_kg` would need a 1.0–1.1 kg body [C3-S2, C3-S3, C3-W, C3 Q1].
**Options:** accept about 7.2 lb, or carve more wood away (strength permitting, OPEN-09).

### OPEN-12. Float or deck the vibrato

**Raise:** at set-up. Cut the routes for full travel (`dive_max`, `pullup_max`), which serves both [judgement; C3-T1].

- **Floating:** a rear gap (`float_gap`), travel both ways, 3 springs; the least stable.
- **Decked:** the plate rests on the body, dive only, more springs, steadier tuning [E6 Q1, C3 Q3].

### OPEN-13. Outline source of truth after the rebuild

**Raise:** at the first outline edit after the rebuild (P7).

Is the master `<project>/design/outline/design.json` (named points, with the archived editor's checks), or the Fusion outline sketch? E3 and P7 assume the design file first, then an in-place edit of the Fusion spline [E2 §4 Q2, E3 §P3]. The outline editor lives in the sandbox run, outside the repo (`archive/README.md`). P29 step 4a also reaches this trigger, when Josh edits the outline in Fusion.

### OPEN-14. Pickup purchase details

**Raise:** when buying pickups (P11, P17).

- **Bridge spacing:** a standard 50 mm bridge P-90 leaves each E string about 1.4 mm outside its pole on the Gotoh's 54 mm spread; an F-spaced one (52.3 mm) lines up within 0.2 mm. F-spaced soapbars are rare (Lollar to order) and move the mounting screws. The route is the same either way (TODO 12 Dec, H1 §2).
- **A matched pair with the bridge pickup RWRP** (reverse-wound, reverse-polarity) for a hum-cancelling middle position [E6 Q5].
- **Brand:** open [D-051].

### OPEN-15. Rolled edge versus a fillet's edge angle

**Raise:** at the round-over stage (P5).

The Fly look rolls the dome into the side with no lip. A fillet needs a clear edge angle, about 20° or more, to build reliably. Where they clash: build the roll into the Form and accept a vertical wall below it, or set a minimum carve-to-side angle [B1-O5, E2 §4 Q9].

### OPEN-16. Neck-pocket side walls beside the shelves

**Raise:** at the dome stage, when the shelves beside the pocket are shaped (P5).

If the carve falls to Fly-style shelves beside the pocket, the pocket walls are only about 9–11 mm tall at their outer edge, where a Fender has 15.9 mm all round. The screws carry the load. It's a check for Josh to judge, not a redesign [C3-S7].

### OPEN-17. Handover extras

**Raise:** before the shop package (P18).

1. Include a contour map and a station sheet (sections with heights)? Extra drawing work for Claude, and it doubles as Josh's check on the cut body [D2 Q2].
2. Accept D2's verdicts: Strater's modelling method stays; his cutting choices are the shop's call [D2 Q1]. D-009 already leans this way.

**Affects:** P18 step 11, P23's station-sheet branch, and P24, which uses the model's section screenshots if there's no station sheet.

### OPEN-18. Hollows tighter than the shop's finishing ball

**Raise:** after the shop names its ball (P20).

With a big ball (25–38 mm, as PRS and Thorn use), tight hollows such as the scoop and the shelf blends come out at the ball's radius. Accept that and sand them crisp by hand, or open them up in the model [D1 Q3]. If the shop offers a flat end mill on the gentle treble side and a ball only on the steep bass side, is that OK [C1 Q1]?

### OPEN-19. Build-stage questions

Raise each at its stage:
- **String gauge** (`string_gauge`; 10–46 assumed): sets the spring count [E6 Q2].
- **Toggle direction:** which way is "neck"? Les Paul convention is lever up for the neck pickup [E6 Q3].
- **String ground protection:** Koch's option puts a 220 kΩ resistor and a 1 nF capacitor (rated at least 500 V), in parallel, in the bridge ground, so a mains fault in an amp can't reach the player through the strings [Koch pp.64–65]. Standard wiring grounds the strings directly (E6). Josh's call at wiring (P25).
- **Tools on hand:** iron, meter, drill press, calipers, sanders, work light [E6 Q7, E5 Q7].
- **Sanding time in the plan:** about 1 hour of careful sanding after the CNC (PRS's figure), more after a flat-cutter finish [D1 Q1, C1 Q4].

### OPEN-20. Fusion names and the version scheme

**Raise:** at the rebuild's first save, when Josh saves the new design (P31 and first-session test T5, `playbooks/fusion/save-export.md`).

- **Names:** the Fusion project (`fusion_project`) and the design's name (`fusion_doc`). Scripts and the state check look the document up by `fusion_doc`, so it must be unique; the old reference design is also "Untitled" today.
- **Version descriptions:** the proposal is `M<nn> <stage>: <one line>`, for example `M04 Dome shaped: Zebra clean, bridge 40.2 mm` [E3·6]. Autodesk advises clear names at each review, checkpoint, decision or hand-off. Josh may prefer another form.
- **Depends on T5:** since Autodesk's 2026 change a plain save may not be a version, and File > Create version may not exist on the Personal licence [E3 §2.6]. If it doesn't, the `M<nn>` checkpoints live in our snapshots and log only.

### OPEN-21. Git tags for each Fusion version

**Raise:** at the first version (P31).

Should each Fusion version get a git commit tagged with the same `M<nn>` name, holding the scripts, the snapshot and the log at that point? Onshape's practice of pinning to an unchanging version suggests it [E3 §2.6]. Commits happen only when Josh says so, and large binaries (`.f3d`, STEP, STL) stay out unless he wants them (`save-export.md`, P31 step 7).

### OPEN-22. Flex ranges to test

**Raise:** before the first flex test, which runs after the rebuild's first stage that adds features (`playbooks/fusion/working-loop.md`).

E3 proposed starting ranges, its own judgement, for `t_blank`, `pocket_d`, `pu_d_bridge` and `pu_d_neck`, `cav_d`, `edge_r_top`, `edge_r_back`, and ±30% on the crease and scoop parameters [E3·4]. They're in `<project>/design/parameters.md` as `flex_min` and `flex_max`. The working loop's flex test waits for Josh's answer. Josh confirms or changes them: a wider range catches more fragile references but takes longer to run.

### OPEN-23. Neck ferrule model

**Raise:** before the shop package, if the ferrule counterbores on the back are to be machined; otherwise at the neck fit (P26).

Recessed ferrules are settled [D-067]; the part isn't. Koch describes round ferrules about 15 mm across and 4 mm thick in 15–16 mm counterbores [Koch p.23], which sets the start values of `ferrule_d` and `ferrule_seat`. No source gives this guitar's counterbore, so it comes from the ferrule bought [B3-K8]. The ferrule's seat depth also sets `neck_screw_len` [E6 §1 #4].

### OPEN-24. Stud inserts: before or after finishing?

**Raise:** at the grill of the playbooks; it must be settled before the bare-wood mock-up (P25). The after-the-cut playbooks set out both options and wait on this item (P25 step 7).

- **Before finishing** (the after-the-cut playbook's proposal [judgement]; E6 leaned this way): the strung bare-wood mock-up, the last point where the string-height stack-up can still be fixed, needs the inserts in [E6 §1 #1, E6 §4]. The threads are then plugged and masked for finishing, and pulling inserts out again risks the holes.
- **After finishing** (E5, C2, Hiscock): mask the insert holes, finish, then lightly countersink each hole and press the inserts in square with a drill press or clamp, never a hammer [E5 §1 #5, C2-Ho9, Hiscock p.622]. The mock-up would then run without inserts, or on studs in bare holes.

---

## Checks against settled decisions

Conflicts found between sources and a settled decision. Work to the decision; confirm once with Josh where marked.

- **C-1. Selector type (D-055). Reopened 13 Dec, waiting on Josh's pick:** "we will want to rethink the toggle if it's a risk." The writing-round brief (13 Dec) lists the 3-way mini toggle as settled; TODO (12 Dec) still had the short Switchcraft as the alternative. Until Josh picks, keep the mini's values. P35 findings (13 Dec):
  - **The mini's risk:** Seymour Duncan doesn't recommend 3-way minis for pickup selection, citing guitarists' reports of a loud "pop" when switching (blog, 30 Aug 2024: a report, not a measurement). On-on-on minis come in two internal types, so meter one before wiring [E6 §1 #2]. StewMac's #1224 names no maker. A failed mini is a cheap swap from the back; the hole size is the irreversible part.
  - **The reviews (13 Dec, Josh asked whether they mention popping):** StewMac's 60 reviews of its DPDT minis (Sep 2010 to Jun 2022, all variants, on the seller's own site) never say "pop". One reviewer (2012, phase and coil-tap use) disliked "switch noise" in the amp; one (2011) had a scratchy switch, cured with contact cleaner; several call it quiet. About seven used it for pickup switching, with no noise complaints. None report breakage: one was overheated while soldering, the lugs sit close together, and the black finish wears. Allparts shows no reviews. A web search found no source for the pop beyond Seymour Duncan's blog. Net: the pop is weakly supported; the newest review is from 2022, so the part may have changed since.
  - **A. Keep the mini:** StewMac #1224 black $5.49 (chrome #1223 out); Allparts EP-0080-010 chrome $17.14. Tier 1 black, Tier 2 chrome. Fit as today: `toggle_hole_d` 6.5, `lid_toggle` ≤ 4.5, `toggle_relief_d` 18.
  - **B. Switchcraft short straight 3-way,** the usual selector on thin two-pickup bodies such as the SG: StewMac #1242 chrome $36.99 (88 reviews); Allparts EP-4066-000, nickel with a black tip, $41.99. Both in stock: Tier 1. Fit changes: a 12.7 mm hole; thread height 8.74 mm, so the wood over the cavity there can be thicker than the mini allows (about 6 mm, the old `check.json` figure; confirm on the part); 22.2 mm deep below it, inside `cav_d`; the frame is 17.5 mm wide, and the toggle is 12.5 mm from the cavity's side wall, so the frame's long side runs along the cavity's length (P13 confirms on the part). A tip sits on the bat: its colour goes with OPEN-14.
  - **C. Route for both:** drill the mini's 6.5 mm hole, but size the cavity and relief for B's frame. If the mini disappoints in the bare-wood mock-up, drill out to 12.7 mm before the finish.
  - Sources: seymourduncan.com/blog/latest-updates/introduction-to-3-way-toggle-switches; the StewMac and Allparts product pages (stock rows in `<project>/parts/parts-list.md`).
- **C-2. The design file's jack note.** `<project>/design/outline/design.json` `hardware.control.side_jack.part` says "Switchcraft #11 jack on an edge plate". The edge plate is rejected [C2-Ho6]; fix the note when OPEN-08 is decided.
- **C-3. The design file's carve block is stale.** `design.json` `carve` (density 0.38 g/cm³, forearm, belly, horn thinning) belongs to the old editor. The Fusion Form replaces it. The density is the Slouch Fly's; Josh kept 0.45 [D-043]. Use `design.json` for the outline, the hardware positions and the neck joint only.
- **C-4. The pocket floor tilt.** The old `hardware.py` modelled `angle_deg` as a pocket floor deepening toward the heel, which tilts the neck the wrong way. Never port it: the floor is flat and the pitch is on the heel [D-033, C2-Q5].
- **C-5. The old trem routes.** The archived Fusion scripts and `hardware.py` use generic Fender sizes (57 mm block pocket, 78 mm slot) that don't fit the Gotoh's 64 mm block. Size every trem route from Gotoh's drawing and place it from `stud_y` [C3-S1, C2-S2].
- **C-6. The stud line.** StewMac's chart lists "Floyd Rose or Gotoh" at 25" from the nut; that row is for locking vibratos. The 510 follows the 25-1/4" row (`stud_y`). Don't "correct" it [E6 §1].
- **C-7. Two outlines in `design.json` (resolved, for reference).** `outline_lock` (11 Dec) differs from `landmarks` at `pt_1` and `waist_bass`. The `landmarks` are current: they carry horn option C (`pt_1` 10 mm out; `waist_bass` 10 mm out and 8 mm down) [D-030], and `check.json` lists exactly those two as `lock_moved`. The lock was saved by the editor on 11 Dec at 17:55, before horn C was adopted on 12 Dec. `outline.dxf` passes through the named points (0.0 mm) and misses the locked ones by 10–13 mm, so **the lock is stale: drop it or re-save it, and don't follow it** (parent session, 13 Dec). The bounding-box offset (`bbox_offset_x`) still holds, because neither moved point sets the x extremes. P7 re-saves the lock with the next outline move.
- **C-8. The neck-to-bridge pickup wire.** C2 adds a hidden wire well in the bridge route, because a straight hole can't be drilled under flat 19 mm floors [C2 §2.4]. Koch drills the pickup link from the neck pocket, before the neck goes on, with an extra-long 6 mm bit [Koch p.177]. The body playbooks offer both; the drill-access check (P14) decides which works on our routes. If both pass, it's Josh's call.
- **C-9 (resolved 13 Dec by D-071). "Today's strength" in D-038.** D-038 (12 Dec) says "keep today's bass-horn strength". It could have meant the pre-option-C horn, uncarved, or horn C at full thickness. Josh settled it in grill round 1: the reference is the pre-option-C horn, uncarved (`horn_ref_force`), which is the strength tool's reading and what `horn_t_min` rests on (P8). Nothing left to confirm.
  - The old journal consistently uses "today" for the uncarved pre-C outline, even in entries for horn C drafts: "pinch ≈ 32.8 mm-equivalent (today uncarved 31.9)".
  - The trade-off Josh answered was put in those terms ("would take the narrow point below today's uncarved strength"). His reply: "Keeping today's strength is correct".
  - Under the other reading, horn C at its full 44 mm (3.2 kN on a face knock, against 2.49 kN for the reference), any carve on the horn's narrow part would fail. That contradicts the Fly-style carve Josh asked for.

  Ask it as: "Keep the strength of the horn before option C, uncarved (what the 39 / 30 / 27 mm minimums use), or something stronger?"

## Not Josh's calls

These go to the shop (P19, `playbooks/shop/questions.md`) or the parts gate (P17, `<project>/parts/parts-list.md`), not to Josh: the finishing ball `r_ball`, the slope threshold, the minimum wood over a hollow cavity `lid_min`, and every "measure the part" value. Hold-down, tabs and the order of sides are the shop's too, but stay off the questions while OPEN-04 is pinned.
