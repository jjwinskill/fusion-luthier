# Open decisions: Josh's pending calls

Each item gives the question, the options with their trade-offs, the research behind it, and when to raise it. **Respect every "Raise" line.** An item marked deferred or pinned stays quiet until its trigger, even when a procedure touches it: leave its value out (it gets no Fusion parameter, `<project>/design/parameters.md`) and say so in one line. If a check fails because of it, give the numbers in one line, add "<the question> is deferred (OPEN-nn)", and don't recommend.

When Josh decides, follow P33 (`playbooks/decisions.md`): add the decision to `DECISIONS.md`, delete the item here, and log it.

Values are named, not quoted: see `<project>/design/parameters.md`. Finding IDs such as `[C2-H4]` are explained in `research/README.md`.

## Quick list

| # | Question | Raise |
|---|---|---|
| OPEN-01 | Pocket depth versus pitch (string-height stack-up) | **Raised by Josh 22 Dec** (the pocket is modelled); the final depth waits for the measured bridge |
| OPEN-02 | Neck: any CNC, or all by hand? | Before the shop package (P18) |
| OPEN-03 | Finish type, look and masking | Masking list before P18; finish after the neck fits |
| OPEN-04 | Flip and back cut (stock, hold-down, registration) | **Raised by Josh 15 Dec:** ask the shop on 16 Dec how they flip and register |
| OPEN-05 | Neck details: radius, board wood, nut width, profile, tuners, truss rod, heel fit | Neck stage (P21); heel fit before P18 |
| OPEN-06 | Cavity cover material | Before P18 |
| OPEN-07 | Upper strap-button position | Before P18 |
| OPEN-08 | Side-jack type | Before the carve fixes the jack edge |
| OPEN-09 | Arm or horn thickness after strength testing | After the strength test on the Fusion body (P8) |
| OPEN-10 | Body wood: alder confirmed, or maple? | With OPEN-09 |
| OPEN-11 | Weight: is about 7.1–7.3 lb fine? | At the dome stage (P15) |
| OPEN-12 | Float or deck the vibrato | Set-up; routes allow both |
| OPEN-14 | (Brand settled 13 Dec as D-094: the StewMac Modern pair.) Still open: cover colour, black or cream, with OPEN-03 | With the finish decisions |
| OPEN-15 | Rolled edge versus a fillet's edge angle | Round-over stage (P5) |
| OPEN-16 | Neck-pocket side walls beside the shelves | Dome stage (P5) |
| OPEN-17 | Handover extras: contour map, station sheet | Before P18 |
| OPEN-18 | Hollows tighter than the shop's ball | After the shop names its ball (P20) |
| OPEN-19 | Build-stage questions | At each stage |
| OPEN-23 | Neck ferrule model | Before the shop package if the counterbores are machined; else at the neck fit |
| OPEN-24 | Stud inserts before or after finishing | **Parked** (D-077); settle before the mock-up (P25) |
| OPEN-29 | The heel: the body's back flowing into the neck | Neck pocket stage (S11+, P21) |
| OPEN-30 | A Strat-style belly cut on the back | After the crease and round-overs (P9) |

---

### OPEN-01. Pocket depth versus pitch: the string-height stack-up

**Raised by Josh, 22 Dec:** "we'll need to fix neck pocket I think to be the correct thickness". The print model (D-129) uses a provisional depth; the depth that gets cut still waits for the bridge's measured saddle range (P17). Before that it was deferred until the rebuild stage, when the pocket is modelled (P34 stage S11, `playbooks/body/routes-holes.md`). Josh, 13 Dec, asked to settle it during research: "We're not there yet." Don't raise it before then. Meanwhile, if a check fails because of it (P14's stack-up, P17's saddle heights), give the numbers in one line, add "pocket depth is deferred (OPEN-01)", and don't recommend. No shop question states a depth.

**The question.** With the settled 1° heel pitch [D-032, D-033], a 15.9 mm pocket and a normal 25 mm heel, the fret plane sits about 14.5–14.7 mm above the top at the saddles. The Gotoh's saddles can serve a fret plane only up to about 10–11 mm, so they fall 3–5 mm short [C2-S1, C2-H4]. C3 got about 4.4 mm independently, by comparing with a Strat [C3-S4].

**Options:**
- **Keep 1°, deepen the pocket** to about 19.5–20.5 mm (C2's pick). That leaves 23.5–24.5 mm under the floor, still above the 18 mm fail line. Cut deep: a too-deep pocket takes a veneer shim; a too-shallow one has to be re-routed. A heel shim makes it worse, because it adds angle [C2-H4].
- **Thinner heel.** Limited by the neck's depth near the heel, about 23–24 mm. Less wood under the truss-rod channel and less screw engagement [C3-S4, C3-N-A].
- **Less or no pitch.** About 17 mm of pocket with none. Reopens D-032.
- **Higher saddles** (a Fender-thick heel): only if the measured saddle range allows it [C3 Q2].

**Research:** C2 §2.2 (method, table, script), C3 §1 #4. Parameters: `pocket_d`, `heel_thk`, `fret_h`, `heel_end_y`, `sad_min`, `sad_max`, `h_sad_lo`, `h_sad_hi`.
**Josh, 14 Dec:** "This is going to be a guitar that's going to need a short action." Action is set at the saddles and isn't raised by this stack-up; what the stack-up sets is whether the saddles can reach the fret line at all, how proud the pickups stand (about 12.5–12.7 mm above the wood with today's 15.9 mm pocket), and how much the dome can crown near the bridge pickup.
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

### OPEN-04. The flip and the back cut (raised by Josh, 15 Dec)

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

**Added 24 Dec (D-131):** a 3D-printed plastic cover, flat inside and curved outside where the back curves, in something tougher than PLA. It opens up a curved one-piece cover, and a belly cut that runs closer to the covers (OPEN-30).
**24 Dec:** both versions are on the print model's plate 6, for Josh to compare by hand: two covers (control cover in its ledge, StewMac-size 86 × 138 spring cover on the surface), or one cover over both. Picture: `fusion/shots/2026-12-24_print-model_covers-two-or-one.png`.
**26 Dec:** the control cover now curves at the corner by the jack (C-17). The one-piece cover is still flat; there it would stand about 0.9 mm off the back at full size, 0.7 mm on the print (calculated).

### OPEN-07. Upper strap-button position

**Raise:** before the shop package, if the spot faces are to be modelled [judgement]. The holes themselves are drilled by hand.

**Proposal:** on the back of the bass horn, between frets 11.7 and 12.5, as the Fly does. C2's balance estimate passes `balance_t_min` comfortably, so no neck dive expected [C2 §2.7, C2-Ba3]. Josh hasn't confirmed it [C2 owner Q4]. The horn carries the strap load there, which bears on OPEN-09.
**Sizes:** `strap_pilot_d`, `strap_depth` and `strap_spot_d` [C2-Ho7].

**24 Dec:** the print model has a Schaller-size button at the proposed spot; it stands 10 mm proud of the flat back.

### OPEN-08. Side-jack type

**Raise:** before the carve fixes the jack edge, since the spot face needs a flat on the 45° edge [judgement].

**Options** [C2 §2.5, C2 owner Q2]:
- **Barrel jack**, Switchcraft 151 or Allparts EP-0151 (recommended): one 11.9–12.7 mm bore through the `jack_wall`, a `jack_spot_d` spot face square to the bore. Least hand work.
- **Switchcraft #11 long-thread:** takes at most 6.35 mm of panel, so it needs an outside counterbore about Ø19–22 mm and 10–11 mm deep, with a cup or ferrule. More hand work.
- Rejected: an edge plate. A flat plate won't seat on a carved 45° edge.

**Note:** `<project>/design/outline/design.json` still says "Switchcraft #11 jack on an edge plate" (check C-2).

**24 Dec:** the print model uses the recommended barrel jack (Switchcraft 151). Inside the hollow its nut lands on the cavity's curved corner, so the real one needs a small flat spot there. No cover screw goes in the corner beside it: the holes would meet.

### OPEN-09. Arm or horn thickness after strength testing

**Raise:** after the strength test has been run on the real Fusion body (P8). Josh, 13 Dec: the outline may still change, "e.g. a thinner arm if the planned strength testing allows".

**What we know** (FEA, finite element analysis, `tools/strength/`; updated 14 Dec): the rule is now an absolute floor, every load case breaking at `horn_force_min` (100 kg) or more on the fine mesh (D-115); the 13 Dec thickness minimums (`horn_t_min`) came from an unchecked mesh and are retired. The roughed-in dome (G, M04) in alder: weakest the face knock at about 200 kg; strap pulls about 250 kg at the elbow and 290 kg toward the player. The test takes carved tops now (P8); it still draws square edges (C-12). The old "carved-equivalent width" index was too generous.
**Linked:** OPEN-10 (wood), D-038 (keep today's bass-horn strength; check C-9), OPEN-07 (strap button on the horn). Procedure: P8, then P7 for an outline change.

### OPEN-10. Body wood: alder confirmed, or maple?

**Raise:** with OPEN-09.

Alder is decided [D-035]. On 12 Dec, asking for strength tests, Josh added: "it'll help us pick the wood for our blank too. My hypothesis is Alder or Maple."
**Trade-offs:** at 12% moisture, the woods' SG (specific gravity), MOE (stiffness) and MOR (bending strength) are `wood_alder`, `wood_soft_maple` and `wood_hard_maple` (Wood Handbook). Maple allows a thinner horn (its higher bending strength meets `horn_force_min` with less wood) but makes a much heavier body (OPEN-11). Changing it is P12.

### OPEN-11. Weight: is about 7.1–7.3 lb fine?

**Raise:** at the dome stage, when the weight check (P15) first runs on the Fusion body [judgement].

The 6.5 lb target (`target_guitar_kg`) [D-043] is the whole guitar. The body alone must then stay under `body_max`, and drafts were 1.27–1.34 kg. The neck-and-hardware allowance `kg_neck_hw` looks low: `kg_neck_hw_real` is realistic. So the guitar likely lands about 3.2–3.3 kg (7.1–7.3 lb): light for a Strat-class guitar, heavier than a Fly. Reaching `target_guitar_kg` would need a 1.0–1.1 kg body [C3-S2, C3-S3, C3-W, C3 Q1].
**Options:** accept about 7.2 lb, or carve more wood away (strength permitting, OPEN-09).

### OPEN-12. Float or deck the vibrato

**Raise:** at set-up. Cut the routes for full travel (`dive_max`, `pullup_max`), which serves both [judgement; C3-T1].

- **Floating:** a rear gap (`float_gap`), travel both ways, 3 springs; the least stable.
- **Decked:** the plate rests on the body, dive only, more springs, steadier tuning [E6 Q1, C3 Q3].

**24 Dec:** the print model shows it decked (flat on the top, dive only). Not a decision.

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

### OPEN-23. Neck ferrule model

**Raise:** before the shop package, if the ferrule counterbores on the back are to be machined; otherwise at the neck fit (P26).

Recessed ferrules are settled [D-067]; the part isn't. Koch describes round ferrules about 15 mm across and 4 mm thick in 15–16 mm counterbores [Koch p.23], which sets the start values of `ferrule_d` and `ferrule_seat`. No source gives this guitar's counterbore, so it comes from the ferrule bought [B3-K8]. The ferrule's seat depth also sets `neck_screw_len` [E6 §1 #4].

### OPEN-24. Stud inserts: before or after finishing?

**Raise:** at the grill of the playbooks; it must be settled before the bare-wood mock-up (P25). The after-the-cut playbooks set out both options and wait on this item (P25 step 7).

- **Before finishing** (the after-the-cut playbook's proposal [judgement]; E6 leaned this way): the strung bare-wood mock-up, the last point where the string-height stack-up can still be fixed, needs the inserts in [E6 §1 #1, E6 §4]. The threads are then plugged and masked for finishing, and pulling inserts out again risks the holes.
- **After finishing** (E5, C2, Hiscock): mask the insert holes, finish, then lightly countersink each hole and press the inserts in square with a drill press or clamp, never a hammer [E5 §1 #5, C2-Ho9, Hiscock p.622]. The mock-up would then run without inserts, or on studs in bare holes.

### OPEN-29. The heel: the body's back flowing into the neck

**Raise:** at the neck-pocket stage (S11+), with the neck design (P21).

Josh (15 Dec): "the shape of the body is going to flow nicely into the shape of the neck on the bottom where the neck sits into the pocket. We might end up using a screw plate there probably not though because of our screw pattern". Today the neck is bolted with arc screws and ferrules, no plate (D-034), and the back round-over shrinks to 1/8" by the screws so the back stays flat round each ferrule (option A trial). To settle: how the back and its edge sculpt into the heel, and how much flat the ferrules need. The pocket itself is cut straight down with the other routes.

### OPEN-30. A Strat-style belly cut on the back

**Raise:** once the crease and round-overs are settled (P9, "Add or remove a belly cut").

Josh (15 Dec): "I could see having a strat-like cutaway on the bottom as a way to get rid of some of the extra wood". The body is 44 mm alder with Strat-size round-overs (D-122), so the edges and back carry more wood than the Fly's. A belly (tummy) cut on the back takes weight off and makes it sit closer against the player. To show him: where a Strat's sits, how deep, what it does to the weight (the 6.5 lb limit, D-043) and to the back's flat areas (ferrules, control cover).

---

## Checks against settled decisions

Conflicts found between sources and a settled decision. Work to the decision; confirm once with Josh where marked.

- **C-1 (settled 13 Dec by D-100). Selector type.** Josh chose option C: the mini toggle, with the relief and cavity routed so a Switchcraft short straight 3-way fits if the mini fails at the mock-up. The options, review findings and stock are in the 13 Dec log.
- **C-2. The design file's jack note.** `<project>/design/outline/design.json` `hardware.control.side_jack.part` says "Switchcraft #11 jack on an edge plate". The edge plate is rejected [C2-Ho6]; fix the note when OPEN-08 is decided.
- **C-3. The design file's carve block is stale.** `design.json` `carve` (density 0.38 g/cm³, forearm, belly, horn thinning) belongs to the old editor. The Fusion Form replaces it. The density is the Slouch Fly's; Josh kept 0.45 [D-043]. Use `design.json` for the outline, the hardware positions and the neck joint only.
- **C-4. The pocket floor tilt.** The old `hardware.py` modelled `angle_deg` as a pocket floor deepening toward the heel, which tilts the neck the wrong way. Never port it: the floor is flat and the pitch is on the heel [D-033, C2-Q5].
- **C-5. The old trem routes.** The archived Fusion scripts and `hardware.py` use generic Fender sizes (57 mm block pocket, 78 mm slot) that don't fit the Gotoh's 64 mm block. Size every trem route from Gotoh's drawing and place it from `stud_y` [C3-S1, C2-S2].
- **C-6. The stud line.** StewMac's chart lists "Floyd Rose or Gotoh" at 25" from the nut; that row is for locking vibratos. The 510 follows the 25-1/4" row (`stud_y`). Don't "correct" it [E6 §1].
- **C-7 (resolved 14 Dec). Two outlines in `design.json`.** `outline_lock` was stale (saved before horn C); P7 re-saved it with D-107's change, so it matches the editor points again.
- **C-8. The neck-to-bridge pickup wire.** C2 adds a hidden wire well in the bridge route, because a straight hole can't be drilled under flat 19 mm floors [C2 §2.4]. Koch drills the pickup link from the neck pocket, before the neck goes on, with an extra-long 6 mm bit [Koch p.177]. The body playbooks offer both; the drill-access check (P14) decides which works on our routes. If both pass, it's Josh's call.
- **C-9 (resolved 13 Dec by D-071). "Today's strength" in D-038.** D-038 (12 Dec) says "keep today's bass-horn strength". It could have meant the pre-option-C horn, uncarved, or horn C at full thickness. Josh settled it in grill round 1: the reference is the pre-option-C horn, uncarved (`horn_ref_force`), which is the strength tool's reading and what `horn_t_min` rests on (P8). Nothing left to confirm.
  - The old journal consistently uses "today" for the uncarved pre-C outline, even in entries for horn C drafts: "pinch ≈ 32.8 mm-equivalent (today uncarved 31.9)".
  - The trade-off Josh answered was put in those terms ("would take the narrow point below today's uncarved strength"). His reply: "Keeping today's strength is correct".
  - Under the other reading, horn C at its full 44 mm (3.2 kN on a face knock, against 2.49 kN for the reference), any carve on the horn's narrow part would fail. That contradicts the Fly-style carve Josh asked for.

  Ask it as: "Keep the strength of the horn before option C, uncarved (what the 39 / 30 / 27 mm minimums use), or something stronger?"
- **C-10. Bridge rows still carry the Gotoh 510's figures (D-093).** Found at S1 (13 Dec): in `design/parameters.md` the bridge section is still headed "Gotoh 510TS-FE1", and `plate_w` 73.5, `plate_l` 40, `pivot_from_front` 3.8, `saddle_pitch` 10.8 and `arm_d` 5.5 are the 510's drawing values [H1 §1]. The VS-100N's plate is 88.8 × 38 [F2]. They're loaded in Fusion but no stage before S11 uses them. Before S11 and S15, re-read them from the VS-100N drawing (`research/downloads/F2/`, P13), keeping the routes on the shared envelope [D-093], and rename the section. Not Josh's call unless the drawing changes a route.
- **C-11 (resolved 14 Dec by D-104 and D-107). The Fusion outline was sharper than the drawing at four corners.** Fusion now holds the drawing's own curve exactly; the rebuilt blank's edge has the drawing's 8 bends and no corner under 6.5 mm (log, 14 Dec). The 13 Dec finding and the corner sheet (`fusion/shots/2026-12-13_M02_outline-corners.png`) are kept for the record.
- **C-12. The treble horn sits right at the strength bar.** On the D-107 outline, the outline editor's flat check gives the treble horn 3.80 against its 3.8 minimum (14 Dec; the bass horn went up to 4.25). Opening its outer corner to 6.5 mm (D-106) made the horn slightly longer. The carve will thin it (its edge starts at about 25–26 mm at S6), and P8's strength test doesn't model the treble horn yet (`playbooks/body/checks.md`, P8 step 7). Now that the dome is roughed in (M04), extend P8's region to the treble horn and run it before the round-over (S10). Not Josh's call unless it fails. **Josh, 14 Dec:** the round-overs ("heavy curving against these straight corners") and the crease and scoop will cost some strength, "but I think we should still be well within margin." So re-run P8 on the real body after S8 (crease and scoop) and after S10 (round-overs), the bass horn and the elbow as well as the treble horn, against D-115's 100 kg; model the round-overs in `horn_test.py` first (it draws square edges today). Starting margin on the bass horn: weakest about 200 kg (face knock); elbow strap toward the player about 250 kg, and about 230 kg with the armpit at 21 mm as a scoop stand-in (coarse mesh). **On hold (D-116, 14 Dec):** no strength runs unless Josh asks; raise this once, before the round-overs (S10), as his call.
- **C-13. "Keep today's bass-horn strength" (D-038) against the 100 kg floor (D-115).** D-038 (12 Dec) says the horns needn't be as aggressive as the Fly's, "keep today's bass-horn strength", and each horn low and sloped, never a mound. D-071 and then D-111 read "today's strength" as the uncarved pre-C horn; D-115 (14 Dec) replaced that with an absolute floor, in Josh's words "unless it's below 100 kilograms, I say go for it". So D-038's strength clause is now D-115's, and its shape clause (low, sloped, no mound) stands. Claude works to D-115 meanwhile; Josh to confirm, so D-038 can carry the note. Not blocking.
- **C-15. The string-height stack-up fails with today's pocket (OPEN-01, raised now the pocket is modelled).** `pocket_d` 15.9 with the 1° pitch, heel 25 and the seat at 43.9 puts the fret plane 13.7 mm over the bridge seat, against the VS-100N's window of about 8.3–12.0 mm (spec sheet, unmeasured): 1.7–5.4 mm too high. The pocket would need to go deeper, or the pitch change; settle once the bridge is measured (`design/routes_s11-s13.md`, 15 Dec). **22 Dec:** the print model uses 19.5 mm, which puts the fret plane 10.1 mm over the seat, mid-window, with 24.5 mm of wood under the neck. Fusion still has 15.9.
- **C-16. The shared bridge route shows 1–2 mm behind the VS-100N's plate** (spec-sheet footprint 88.8 × 38 mm): a visible gap behind the plate. Josh's call at the routes.
- **C-17. The cavity cover's corner lands on the back round-over,** about 0.55 mm proud (D-042). A 35 mm ledge corner would clear it. **24 Dec, D-131:** simplest fix is a printed cover whose outer face follows the back; the ledge stays flat and the cover is still about 2.5 mm thick at that corner. **26 Dec:** drawn that way in the print model on Josh's "Curve it": the face sits 0.1 mm below the line of the back all round, and is 2.7 mm thick just inside its bevelled rim. Not in Fusion yet; the real cover follows OPEN-06.
- **C-18. The stud-insert holes are 3.25 mm from the block pocket,** under the 4 mm minimum wall.
- **C-19. The bridge seat sits 0.10–0.41 mm below the top datum on M07** (D-089 wants a flat seat at the full 44 mm). The plate seat isn't cut yet; the S11 script measures it.
- **C-20. A wavy shading line below and beside the crease's lower end (M09).** Josh, 15 Dec (screenshot, shaded mode): "a strong warble of a line on the top". It is not the crease: the crease follows its layout line and ends mid-body. It's the soft edge where the scoop blends back into the dome. The design carries the scoop 90 mm past the crease end (`end_run`) and widens it 45 → 88.7 mm, so that edge has no deliberate path (seen in `design/dome/crease_S10_grid.json`'s bend map). Fix after the shop meeting: give the run-out a smooth, deliberate edge (a steady width, a clean fading curve, or a shorter run), shown in the 3D viewer first. **22 Dec: fixed in the print model, not in Fusion.** Josh asked for "a gradual curve"; `design/print-model/ridge/` moves the scoop so it leaves the dome at the dome's own slope. A break of up to about 2° remains for a few millimetres where the old line crosses the round-over. To carry it into Fusion once Josh likes the print.
- **C-21. The flat headstock leaves four strings short of `break_min` (22 Dec, print model).** With the face 3 mm below the board line, D, G, B and high E break about 2.4–4.8° over the nut, against 5°. Options for the real neck: Strat-style string guides, or a deeper drop (a thicker neck blank). Goes with OPEN-05 #5 (tuners).
- **C-22. The headstock is about 22 mm wide at its narrowest,** beside a tuner hole. String load looks minor by a hand estimate; a knock or a fall is the real risk. No strength test run (D-116). Raise when Josh has judged the print.
- **C-23. The VS-100N's block position is on Gotoh's drawing after all (24 Dec, print model).** `block_y` in `design/parameters.md` says the drawing doesn't place it. Read again: the block starts 16.7 mm behind the plate's front edge and is 11.2 mm thick, with a 3.7 mm step over its first 12 mm; `arm_socket` had taken the 11.2 for the arm nut. Modelled that way, it fits today's routes: at a 12° dive the block clears the wood by 1.7 mm and the plate by only about 0.36 mm. Confirm on the bought bridge (P17) before changing the rows or the routes.
- **C-24. The knife edge may rest about 2 mm behind the studs' centres (24 Dec, print model).** Scaled off the drawing, it bears in the stud's groove about 2.1 mm back, so the whole bridge sits about 2 mm nearer the tail than the project assumes. The routes still take it, but it shifts the saddles' reach (`stud_y`, `witness_targets`). Measure the bought bridge and stud (P17) before the stud holes are final.

## Not Josh's calls

These go to the shop (P19, `playbooks/shop/questions.md`) or the parts gate (P17, `<project>/parts/parts-list.md`), not to Josh: the finishing ball `r_ball`, the slope threshold, the minimum wood over a hollow cavity `lid_min`, and every "measure the part" value. Hold-down, tabs and the order of sides are the shop's too, but stay off the questions while OPEN-04 is pinned.
