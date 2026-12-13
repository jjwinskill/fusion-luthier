# B3: Modelling the neck in Fusion, and what the numbers should be

Researcher B3, 2026-12-12. Scope: a parametric bolt-on neck in Autodesk Fusion for the offset fly (25.5" scale, 22 frets, roasted quartersawn maple, StewMac pre-slotted board, jumbo stainless frets, two-way rod adjusted at the headstock, flat original headstock with locking tuners, 56 mm heel with the 1° pitch cut into the heel, Gotoh 510TS-FE1 vibrato).

Conventions: numbers in mm with inches in brackets. "[n]" points to the numbered Sources list at the end. **UNVERIFIED** marks anything I could not confirm from a source. "Computed" marks numbers I worked out myself from the formulas shown (the script is reproducible: fret formula, sagitta, cone ratio, arctangent).

Access caveat: the Autodesk forums, Warmoth and fender.com refused direct fetches (HTTP 403/404). Claims from those sites come from search-result excerpts of the named pages, and are marked "(snippet)" in Sources.

---

## 1. Key findings (do's and don'ts)

**Do**

1. **Treat the bought board as the datum.** The StewMac board's slots and its 3.18 mm (1/8") Fender-style nut slot set the scale, so the model's x = 0 is the fret-side face of that nut slot, and the board's real slots win over the model [19][20]. Measure the real board (nut-slot face to slot 12 should be 323.85 mm (12.750")) before locking the bridge position.
2. **Know what StewMac sells.** StewMac's radiused Fender-scale slotted boards come in 9.5", 12" and compound 10"→13"→14.5". All are 5.95 mm (15/64") thick, 60.3 mm (2-3/8") wide untapered blanks with 24 slots of 0.58 mm (0.023"). **No 7.25" option was found** [19][20][21]. "Match the Jazzmaster" at 7.25" means re-radiusing a 9.5" board by hand (see Fretboard).
3. **Keep one Fusion design with the neck and body as components, driven by one table of user parameters.** Project the heel outline into the pocket sketch and offset it by a clearance parameter, so the heel and pocket can't drift apart (method below; the forum trouble with cross-design parameters is a reason to avoid separate designs [5]).
4. **Draw each back-profile station as a conic curve with one "rho" parameter.** Fusion conics take an exact rho between 0 and 1, and in the API it's a settable property, so profile shape becomes a number Claude can script [9][10]. Loft the stations with rails that touch every profile exactly (use Project/Intersect), and keep the rails tangent-continuous; those are the two classic loft failures [5][6].
5. **Use Fusion's own expression syntax for fret maths:** `scale - scale / 2 ^ (n / 12)`. Fusion supports `^`, `pow(a; b)`, `sqrt`, `if(...)`, and uses `;` (never commas) between arguments [11]. User parameters can't loop, so a short API (application programming interface) script writes the 22 expressions [12].
6. **Pick the truss rod before modelling its channel.** StewMac's Hot Rod Low-profile needs a 6.35 × 9.53 mm (1/4" × 3/8") straight channel and a 9.53 mm (3/8") adjuster pocket 51–54 mm (2"–2-1/8") long, depending on the model [41]. The common 6 × 9 mm rods need a true 6 mm channel: 1/4" is too loose, 7/32" too tight [43].
7. **Get break angle without string trees.** With locking tuners and a vibrato, trees add friction that hurts return-to-pitch [32][33]. Use the tuners' post heights (staggered or Gotoh H.A.P. height-adjustable posts), the headstock layout and the headstock-face drop to reach about **5° or more** on every string, rising evenly across the strings [34][35] (forum consensus, not a standard).
8. **Cut the 1° pitch so the heel is thickest at its body end.** The effect is the same as a Fender shim at the back of the pocket. Over a 76 mm (3") heel, 1° is a 1.33 mm difference (computed).
9. **Drill the neck pilot holes through the body, not from the model.** StewMac marks the neck through the body's holes and drills with a depth-stop block [46]. This absorbs any CNC (computer numerical control) registration error between the two parts. Pilot 3.2 mm (1/8") in maple, going one size up (3.6 mm, 9/64") in roasted maple; the body clearance hole is 4.8 mm (3/16") [47][48][49].
10. **Register two-sided CNC work with two pins on the flip axis (the neck centreline), in waste at both ends.** Pins that aren't exactly on the flip axis are the usual cause of a 0.2–0.5 mm side-to-side offset [54][55][56].

**Don't**

- Don't model the neck back in T-splines (Fusion's freeform sculpting mode) if you want parametric updates. Forum advice is that T-splines don't update from parameters [4] (snippet).
- Don't assume DXF (Drawing Exchange Format) covers everything. DXF is 2D, so it handles the outline, channel, holes and pockets. The back carve and the 1° heel face are 3D surfaces: they need a 3D file such as STEP (Standard for the Exchange of Product model data), or a fixture workaround (see CNC).
- Don't place neck screws over the truss-rod channel. In the NiteFly arc, keep every pilot hole's edge at least about 3 mm clear of the channel walls, which sit ±3.2 mm from the centreline. Or limit pilot depth so it stops below the channel floor (computed check; see Heel).
- Don't put the truss-rod access cut where the neck is thinnest. Dantzig notes the rod cut-out already weakens the headstock junction [32], so start the transition curve behind the adjuster pocket.
- Don't trust published neck depths as exact. Owners measure Warmoth necks thinner or thicker than listed [17] (snippet). Model the numbers, then check printed templates in hand.

---

## 2. Modelling method in Fusion (step by step)

Terms: CAD (computer-aided design), CAM (computer-aided manufacturing), API (application programming interface), MCP (Model Context Protocol, the bridge Claude uses to drive Fusion).

### 2.1 What already exists

- **GuitarEngine** (BradAndersonJr, Apache 2.0 licence) is a Fusion add-in that generates a fretboard. It has no tagged releases, 24 commits, and installs manually through Scripts and Add-ins [1]. Its parameter list is a useful naming template: scaleLength, fretNumber, fretboardHeight, nutLength, endLength, radius, nutRadius, endRadius, tangWidth, tangDepth, firstFretThickness, twelfthfretThickness, headstockThickness, machinePostHoleDiameter, nutToPost, and more [3]. Its defaults, in inches: 25.5 scale, 22 frets, 0.25 board, 1.6527 nut width, 2.1875 end width, 7.25 radius (10 and 16 for compound), 0.023 tang width, 0.073 tang depth, 0.80 / 0.85 at the 1st / 12th fret, 0.5625 headstock, 0.40 post hole, 1.5 nut-to-first-post [2]. It's a reference, not a dependency: Claude can script the same thing through the API against Josh's own parameters.
- An older forum add-in ("Guitar creation add-in WIP") built the neck "core" from user inputs and left the profile to be hand-tuned [4] (snippet).
- A standalone fret calculator that writes DXF files exists (fretboard_calc.py on Hackaday) but isn't needed: the board comes pre-slotted (search result, not read).

### 2.2 Structure (components)

```
Offset Fly (one design)
├── Body                (pocket sketch projects Neck/Heel outline)
└── Neck
    ├── NeckShaft       (one-piece maple: shaft + heel + headstock)
    ├── Fretboard       (bought part: 5.95 thick, radius, nut slot, taper)
    ├── Frets           (22 crown bodies, for action/clearance checks only)
    ├── TrussRod        (simple body: used as the channel cutting tool)
    ├── Tuners          (simplified posts at real hole heights, for break angles)
    └── Hardware        (screws, ferrules: for clash checks)
```

Origin: x along the neck centreline, x = 0 at the nut-slot face (fret side) and positive toward the bridge; y across the neck; z = 0 at the board/neck glue plane, positive toward the strings.

### 2.3 Suggested user parameters

| Name | Start value | Expression / note |
|---|---|---|
| `scale` | 647.7 mm | 25.5 in |
| `f1` | 36.35 mm | `scale - scale / 2 ^ (1/12)` |
| `f12` | 323.85 mm | `scale / 2` |
| `f22` | 465.95 mm | `scale - scale / 2 ^ (22/12)` |
| `fb_end` | 472 mm | `f22 + 6 mm`; lands between slot 22 (465.95) and slot 23 (476.15), so the unused slots are cut off |
| `nut_w` | 42 mm | or 43 (open decision) |
| `fb_end_w` | 55 mm | computed: same edge margin as the nut gives 54.8 mm (42 nut) or 55.4 mm (43 nut) at `fb_end`, assuming 10.5 mm bridge spacing (UNVERIFIED for the 510TS-FE1) |
| `heel_w` | 56 mm | fixed by the body |
| `fb_thk` | 5.95 mm | StewMac 15/64"; measure the real board |
| `fb_r_nut`, `fb_r_end` | 241.3 / 241.3 mm | 9.5" cylinder; set different values for a compound (cone) |
| `fret_w`, `fret_h` | 2.79 / 1.45 mm | jumbo crown 0.110 × 0.057" [26] |
| `d1`, `d12` | 21.0 / 22.4 mm | neck depth incl. board, no frets (profile table) |
| `back1`, `back12` | `d1 - fb_thk`, `d12 - fb_thk` | depth of the maple alone |
| `side_flat` | 1.5 mm | vertical side under the board edge before the curve (UNVERIFIED design choice) |
| `rho1`, `rho12`, `rho_heel` | 0.45 | conic shape; see Profiles |
| `hs_thk` | 13.7 mm | 0.540", Fender [15] |
| `hs_drop` | 0–3 mm | headstock face below the glue plane (break-angle lever) |
| `hs_trans` | 40 mm | length of the neck-to-headstock transition (UNVERIFIED design choice) |
| `tr_w`, `tr_d`, `tr_len` | 6.35 / 9.53 / 457 mm | StewMac Low-profile 18"; change to suit the rod [41][42] |
| `tr_adj_w`, `tr_adj_len` | 9.53 / 54 mm | adjuster pocket [41] |
| `heel_len` | from body | pocket length |
| `heel_thk` | from action stack | set by the body/bridge researcher; Fender pocket is 15.9 mm (5/8") [50] |
| `heel_end_r` | 6.35 mm | fixed |
| `pitch` | 1 deg | fixed |
| `pocket_clr` | 0.05 mm | per side (UNVERIFIED; see Heel) |
| `pilot_d`, `clear_d` | 3.6 / 4.8 mm | roasted maple pilot; body clearance [47][49] |
| `tuner_d` | 10 mm | most locking tuners [36][38][39] |
| `tuner_pitch_min` | 23.5 mm | Gotoh SG381 minimum post spacing [36] (snippet) |
| `pin_d` | 6.35 mm | 1/4" registration dowels [53] |

### 2.4 Steps

1. **Plan sketch (XY at z = 0).** Draw the centreline, the nut line at x = 0, the lines at `f1`, `f12`, `f22` and `fb_end`, and the two board edges as straight lines from ±`nut_w`/2 to ±`fb_end_w`/2. Add the heel rectangle (`heel_w` wide, end radius `heel_end_r`) and the headstock outline. Every dimension references a parameter. This sketch is the source for the DXF outline later.
2. **Side sketch (XZ).** Draw the back's centreline depth line: −`back1` at `f1`, −`back12` at `f12`, straight between them and extended to the heel start. Add the headstock: face at −`hs_drop`, back at −(`hs_drop` + `hs_thk`), plus the transition curve of length `hs_trans` behind the nut. This line becomes the **centre rail**.
3. **Station planes.** Offset construction planes (YZ) at x = `f1`, x = `f12`, and x = the heel start (where the body floor's arc meets the neck centreline). Add an optional station at x = 0 (or a few mm behind it) so the loft ends cleanly at the transition. Offset planes driven by parameters is the forum approach [4] (snippet).
4. **Profile at each station.** Project the board-edge points (Project/Intersect from the plan sketch) and the centre-rail point (from the side sketch). Draw one half-profile:
   - a short vertical line `side_flat` down from the edge point;
   - a **conic curve** from that point to the centre-bottom point, with its control vertex at the corner (edge x, bottom z) and rho = `rhoN` [9][10];
   - a closing line along the glue plane.

   Mirror the half about the centreline, or draw both halves separately for an asymmetric neck. Constrain the conic tangent to vertical at the shoulder and horizontal at the bottom.
5. **Loft.** Select the station profiles in order, with Guide Type set to Rails: the centre rail and the two board-edge lines. Fusion's loft offers Rails or Centerline guides and end conditions Connected (G0, position only), Tangent (G1) and Curvature (G2), and Tangent Edges can be merged [8]. If you see "rail does not intersect all profiles", Project/Intersect the rail into each profile sketch. If you see "rail is not smooth", the rail needs tangent constraints [5][6]. A thread on lofting between curves found a hollow along the centreline with two edge rails, fixed by adding the centre curve as a rail [5] (snippet).
6. **Headstock and transition.** Extrude the headstock outline from the face (z = −`hs_drop`) down by `hs_thk`. Join it to the shaft with a second loft from the last shaft station to a profile on the headstock-back plane, Tangent (G1) at the shaft end. A variable-radius fillet works if the loft fights you. Flat headstock: no volute needed (see Headstock).
7. **Heel.** Extrude the heel outline down to `heel_thk`. Blend the carved back into it along the body floor's arc: project the arc into a sketch on the neck's back, split the back face along it, then loft or fillet from the carved section to the heel's flat sides, with G1 at the carved side. Where the carved back meets the heel, the depth is the heel's depth at that x.
8. **Pitch.** Create a plane at angle (`pitch`) through the heel's body-end bottom edge, rotated so that the nut-side end of the heel loses material, then Split Body and remove the wedge. Over a 76 mm (3") heel that's 1.33 mm (computed).
9. **Truss-rod channel.** Sketch a rectangle on the glue plane, `tr_w` wide, centred, from the heel-end stop to the adjuster end, and Extrude-cut it `tr_d` deep. Add the wider adjuster pocket (`tr_adj_w` × `tr_adj_len`) at the headstock end, open onto the headstock face (details in Truss rod).
10. **Fretboard component.** Extrude the board plan from z = 0 up by `fb_thk`. Cut the top with the radius surface (a cylinder or cone, see Fretboard), then the nut slot (3.18 mm wide), side-dot holes, and optional fret bodies.
11. **Holes.** Tuner holes (`tuner_d`), screw pilots (`pilot_d`), and registration pins (`pin_d`, in waste beyond both ends).
12. **Checks.** Use Section Analysis at each station to compare against printed templates. Run Interference between neck, body and screws. Measure string height over the last fret and the break angle at each tuner.

Claude's role: steps 1–3 and 9–11 script well (sketches, dimensions and expressions through the API). Steps 4–7 are where Josh should drive in the GUI (graphical user interface), with Claude coaching, because loft and fillet failures are easier to see than to script around.

---

## 3. Profiles

Shapes in brief: Fender describes **C** as a rounded oval, **D** as slimmer and flatter-backed, **U** as fuller with broad shoulders, and **V** as pointed. All four are symmetrical. **Asymmetric** necks (from the 1970s on) are fuller on one side, usually the bass side [16].

### 3.1 Typical depths (including the fretboard; whether frets are included is not stated, UNVERIFIED)

| Profile | 1st fret mm (in) | 12th fret mm (in) | Maple alone, 1st / 12th (minus 5.95 board) | Source |
|---|---|---|---|---|
| Warmoth Standard Thin (C-ish, slim) | 20.3 (0.800) | 21.6 (0.850) | 14.4 / 15.6 | [17] snippet; also GuitarEngine defaults [2] |
| Fender American Standard Modern C | 20.8 (0.820) | 22.1 (0.870) | 14.9 / 16.1 | [13] snippet |
| Fender '60s C (Vintera Mod) | 20.8 (0.820) | 22.9 (0.900) | 14.9 / 16.9 | [14] snippet |
| Fender Deep C (American Professional) | 20.8 (0.820) | 23.4 (0.920) | 14.9 / 17.4 | [13] snippet |
| Fender soft V (Clapton / Classic Player '50s) | 21.6 (0.850) | 22.6 (0.890) | 15.6 / 16.6 | [13][15] snippets |
| Fender '57 soft V | 21.6 (0.850) | 25.1 (0.990) | 15.6 / 19.2 | [13] snippet |
| Fender '69 U | 21.6 (0.850) | 23.1 (0.910) | 15.6 / 17.2 | [13] snippet |
| Fender '51 U | 24.1 (0.950) | 25.4 (1.000) | 18.2 / 19.4 | [13] snippet |
| Fender '52 U | 25.1 (0.990) | 25.1 (0.990) | 19.2 / 19.2 | [13] snippet |
| Warmoth Fatback (round, thick) | 24.5 (0.965) | 24.5 (0.965) | 18.6 / 18.6 | [17] snippet |
| Warmoth Boatneck (V-ish, small shoulders) | 24.5 (0.965) | 24.5 (0.965) | 18.6 / 18.6 | [17] snippet |
| Ibanez Wizard III (thin D) | 19 (0.75) | 21 (0.83) | 13 / 15 | **UNVERIFIED** |
| Fender AV II 1966 Jazzmaster ("1966 C", 7.25") | not published | not published | | [18] |

Suggested start for Josh: a C between Modern C and '60s C. That's `d1` = 21.0 mm (0.827"), `d12` = 22.4–22.9 mm (0.88–0.90"), `rho` ≈ 0.45. Adjust from printed templates.

### 3.2 Drawing each profile as a cross-section sketch

The half-profile is a conic from the shoulder point S (the board edge, `side_flat` below the glue plane) to the bottom point B (on the centreline, at depth `backN`), with its control vertex V at the corner (S.y, B.z). Rho sets how far the curve bulges toward V. In standard conic maths, rho < 0.5 is an ellipse, 0.5 a parabola and > 0.5 a hyperbola. Fusion's help confirms rho selects among these three and must be strictly between 0 and 1 [9][10]. The exact thresholds and the 0.414 value below are standard geometry.

| Shape | How to draw | Rho / notes |
|---|---|---|
| **C** | One conic S→B, tangent vertical at S and horizontal at B | ~0.41–0.45; 0.414 (√2 − 1) gives a true quarter-ellipse |
| **D** (flatter back, fuller shoulders) | Same, higher rho, smaller `side_flat` | ~0.5–0.6 |
| **U** (full, broad shoulders) | Same, high rho; depth is high too | ~0.6–0.7 |
| **V** (soft) | Release the horizontal tangent at B and give B an angle constraint (e.g. each half at 35–45° from horizontal); add a small fillet or second conic at the point | rho ~0.3–0.4 on the shoulder conic; the point radius sets "soft" vs "hard" (UNVERIFIED values) |
| **Asymmetric** | Separate bass and treble half-profiles: bass with higher rho / fuller shoulder, treble lower; optionally offset B 1–3 mm toward the bass side | UNVERIFIED offsets; tune by feel |

Profiles can change along the neck: give each station its own rho (for example, a V at the 1st fret blending to a C at the 12th, as on many '50s necks).

Alternatives: an ellipse (Fusion has an ellipse tool, but its constraint options are clumsy), or a spline with tangent handles (flexible but harder to parametrise). The conic is the cleanest single-number control (my assessment).

---

## 4. Fretboard and frets

### 4.1 Scale and fret positions

Formula: distance from nut to fret n = scale − scale / 2^(n/12). As a Fusion expression: `scale - scale / 2 ^ (n / 12)` [11].

Computed for 647.7 mm (25.5"):

| Fret | mm (in) | Fret | mm (in) | Fret | mm (in) |
|---|---|---|---|---|---|
| 1 | 36.35 (1.431) | 9 | 262.58 (10.338) | 17 | 405.09 (15.948) |
| 2 | 70.66 (2.782) | 10 | 284.19 (11.189) | 18 | 418.70 (16.484) |
| 3 | 103.05 (4.057) | 11 | 304.59 (11.992) | 19 | 431.56 (16.990) |
| 4 | 133.62 (5.261) | 12 | 323.85 (12.750) | 20 | 443.69 (17.468) |
| 5 | 162.47 (6.397) | 13 | 342.03 (13.466) | 21 | 455.14 (17.919) |
| 6 | 189.71 (7.469) | 14 | 359.18 (14.141) | 22 | 465.95 (18.344) |
| 7 | 215.41 (8.481) | 15 | 375.38 (14.779) | 23 | 476.15 (18.746) |
| 8 | 239.67 (9.436) | 16 | 390.66 (15.380) | 24 | 485.78 (19.125) |

Side-dot centres, midway between frets (computed): 3 → 86.9; 5 → 148.0; 7 → 202.6; 9 → 251.1; 12 (double) → 314.2; 15 → 367.3; 17 → 397.9; 19 → 425.1; 21 → 449.4 mm. Common dot diameters are 2 mm (5/64") or 1/16" (**UNVERIFIED**; set by whatever dots Josh buys).

### 4.2 Radius: cylinder vs cone

- **Cylinder (single radius).** On a plane across the neck, draw an arc of radius `fb_r` whose top point lies on the board's centreline top, then Extrude it along x as a surface (or as a cutting body). Use it to cut the board top. The edge drop (sagitta) is r − √(r² − (w/2)²) (computed):

  | Radius | drop at w = 42 mm | at 50 mm | at 56 mm |
  |---|---|---|---|
  | 7.25" (184.2 mm) | 1.20 | 1.70 | 2.14 |
  | 9.5" (241.3 mm) | 0.92 | 1.30 | 1.63 |
  | 10" (254 mm) | 0.87 | 1.23 | 1.55 |
  | 12" (304.8 mm) | 0.72 | 1.03 | 1.29 |
  | 14.5" (368.3 mm) | 0.60 | 0.85 | 1.07 |

- **Compound = cone.** A properly made compound board is a section of a cone [29] (snippet). One CAD (computer-aided design) method: arcs of the two end radii at the nut and board-end stations, lofted, with the arc tops kept on one straight centreline so the centreline stays straight for levelling [30] (snippet). In Fusion: two station sketches with the arcs (`fb_r_nut`, `fb_r_end`), top points coincident with the straight centreline, then Loft as a surface with two straight edge rails. The result is a ruled surface, and straight lines along it stay straight, which is the property you want.
  - StewMac's 10" / 13" / 14.5" board is almost exactly linear in radius over length. A straight fit through the nut and 22nd values predicts 13.13" at the 12th, against StewMac's stated 13", so it is a cone with its apex about 1035 mm behind the nut (computed) [19].
  - Hartstein's formula ties a "string-true" cone to string spread: R(x) = Rn·(1 + x·(Sf − Sn)/(Df·Sn)) [28]. With 35 mm E-to-E at the nut and 52.5 mm at the bridge (UNVERIFIED for the 510TS-FE1), the apex sits about 1295 mm behind the nut (computed). That gives:
    - 7.25" at the nut → 9.1" at the 12th and 9.9" at the 22nd;
    - 9.5" → 11.9" and 12.9";
    - 10" → 12.5" and 13.6" (computed).
  - Caveat: Mottola's measurements found real strings don't form a true cone. Jaén concluded the difference between a cone and a cylinder is insignificant once frets are levelled [28]. Some builders find most compound boards flatter than the "theoretically correct" cone [29] (snippet). Practical reading: compound is a feel choice, not a necessity.

### 4.3 The bought board: what the model must still carry

The StewMac board arrives radiused (9.5", 12" or compound), slotted for 24 frets at 0.58 mm (0.023"), with a 3.18 mm (1/8") flat-bottomed Fender nut slot. It is a 60.3 × 517.5 × 5.95 mm (2-3/8 × 20-3/8 × 15/64") untapered blank "ready for trimming" [19][20]. Maple and ebony are both offered (maple about $30–34, ebony about $65–70) [19][20].

The model still needs:

1. **Datum:** the nut-slot face as x = 0, plus the actual measured slot positions (check slots 1, 12 and 22 against the table).
2. **Taper outline:** `nut_w` to `fb_end_w`, symmetric about the string centreline. This is the board's trim line and the neck's edge rail.
3. **End cut:** `fb_end`, between slots 22 and 23. Check it clears the neck pickup route (body researcher).
4. **Thickness and radius:** for the action stack, the neck depth convention, glue-up cauls, and (if going 7.25") the re-radius.
5. **Side dots:** positions and diameter. Face inlays, if any.
6. **Frets as bodies** (2.79 × 1.45 mm crowns), to check string clearance over the last frets and the action at the 1° pitch.
7. **Glue-up registration** (**UNVERIFIED** common practice): small locating pins through two fret slots or in the waste at each end, so the board can't skate on the glue. The slots chosen must still take frets afterwards, or the pins go in the trimmed-off area beyond slot 22.
8. **Re-radius to 7.25" (if chosen):** going from 9.5" to 7.25" removes about 0.3 mm at the board edges at the nut and about 0.5 mm at 56 mm width (computed from the sagitta table). That reduces slot depth at the edges by the same amount, so check edge slot depth against the tang height afterwards (StewMac slot depth is not published; **UNVERIFIED**).

### 4.4 Frets and slots

- Slot width: StewMac boards are 0.58 mm (0.023"), and StewMac stainless wire is sized for that slot [20][22]. Jescar wire also fits a 0.023" slot [26] (snippet).
- Jumbo stainless crown: Jescar FW57110-S is 2.79 mm wide × 1.45 mm high (0.110 × 0.057") [26]. Fender's 6100 "super jumbo" is 2.79 × 1.40 mm (0.110 × 0.055") [27] (snippet). StewMac's stainless "Wide/highest" is its modern jumbo [22].
- Tang: StewMac lists a wide fret's tang height as 1.52 mm (0.060") [24] (snippet). A pre-cut Wide/Highest set listing says "tang .074" (1.88 mm)" [25], which may be total height or barb depth (unclear; **UNVERIFIED**).
  - Tang body about 0.5 mm (0.020"), barbs about 0.9–1.0 mm (0.035–0.040") (**UNVERIFIED**; no datasheet read).
  - Rule: the slot must be at least as deep as the tang is tall. A too-tall tang never seats; a too-short tang leaves a visible gap [23].
  - StewMac's depth gauge has lines at about 1.52 mm (0.060") and 1.90 mm (0.075") and fits radiused boards [24].
- Stainless notes: no overbending needed (it holds the radius it's bent to); all StewMac fretting tools work except the Fret Tang Nippers; brighter sound; harder on tools [22][23].

---

## 5. Headstock

### 5.1 Flat vs angled

- **Flat (Fender-style).** One piece of maple, grain continuous into the head, no angled joinery [32]. Fender's flat headstocks are 13.7 mm (0.540") thick [15] (snippet). The face sits below the board plane, so the string drops behind the nut. Strings far from the nut drop very little, which is why Fender adds trees on the B and E strings [35] (snippet), and trees add friction that hurts tuning, especially with a vibrato [32][33].
- **Angled.** Necks are typically pitched 7–17° [32]; 10–14° is the usual electric range (task brief, not separately sourced). Made either from a thick one-piece blank, a scarf joint, or a "fully constructed" neck. Dantzig calls the one-piece angled head a "shortcut for breakage" along the grain, and the volute a manufacturing shortcut whose extra wood sits below the line of most breaks [32].
  - Extra blank depth a one-piece angled head needs (computed: headstock length × sin angle): 150 mm head at 3° → 7.9 mm; at 10° → 26 mm; at 13° → 34 mm.
  - So anything over about 3–5° needs a scarf joint, which is extra work and outside Josh's flat-head plan.

### 5.2 Break angle on a flat headstock

Break angle = arctan((string height at nut above the headstock face − string-hole height on the post) / distance from nut to post).

Computed examples, string-hole heights assumed (**UNVERIFIED**: read the real tuner drawing):

| String height above face at nut | Hole height | 40 mm | 80 mm | 120 mm | 160 mm |
|---|---|---|---|---|---|
| 7.5 mm (face ≈ glue plane, `hs_drop` = 0) | 3 mm | 6.4° | 3.2° | 2.2° | 1.6° |
| 7.5 mm | 5 mm | 3.6° | 1.8° | 1.2° | 0.9° |
| 10.5 mm (`hs_drop` = 3 mm) | 3 mm | 10.6° | 5.4° | 3.6° | 2.7° |
| 10.5 mm | 5 mm | 7.8° | 3.9° | 2.6° | 2.0° |

Targets: about 5° minimum, 6–7.5° comfortable, and even progression across the strings [34][35] (snippets). A Strat/Tele is about 6° near the nut, and some strings get only about 3° [35] (snippet).

Levers, best first for a vibrato guitar:

1. **Layout.** Put the high strings' posts nearest the nut (3+3, 4+2 or another original layout), because distance kills angle.
2. **Staggered or height-adjustable locking posts.**
   - Kluson Revolution: 18/19/20 mm posts [40].
   - Graph Tech Ratio: 19/20/21 mm [39].
   - Gotoh H.A.P.-M (Height Adjustable Post) range 16.5–21.5 mm (SD91 version: 8.8 mm press-fit hole) [37].
   - The Gotoh SG381 MG-T is fixed-height: 10 mm hole, 6 mm post, about 20 mm post height [36] (snippet).
3. **Headstock face drop (`hs_drop`).** Every 1 mm added raises every string's angle. It costs a deeper step behind the nut (more wood removed near the truss-rod adjuster) and a thicker neck blank.
4. Trees: last resort (friction) [32][33].

Locking tuners are mainly a string-change convenience [32]. They don't remove the need for break angle at a standard (non-locking) nut.

### 5.3 Tuner holes and headstock thickness

- 10 mm hole for screw-in bushings:
  - Gotoh SG381 MG-T: 10 mm (13/32") [36];
  - Hipshot Grip-Lock: 10 mm (13/32") [38];
  - Graph Tech Ratio: 10 mm [39];
  - Kluson Revolution: 25/64" (9.9 mm) [40].
- Press-fit vintage style: Gotoh SD91 H.A.P.-M uses 8.8 mm [37]. StewMac replacement necks are drilled 10.5 mm for most sealed tuners [46].
- Schaller M6 Locking: 10 mm (**UNVERIFIED**, not found).
- SG381 limits (snippet [36], conflicting): minimum post spacing 23.5 mm; maximum headstock thickness 15.25 mm (another listing says 13.75 mm). 13.7 mm (0.540") fits both; GuitarEngine defaults to 14.3 mm (0.5625") [2].
- Buy the tuners before finalising `tuner_d` and `hs_thk`, and check the anti-rotation screw/pin position on the back.

### 5.4 Truss-rod access at the headstock

With a flat face at or below the glue plane, the adjuster can sit just behind the nut, reached through a slot in the face (Fender "headstock adjust" style). The StewMac Low-profile rod's adjuster needs a 9.53 mm (3/8") hole 51–54 mm (2–2-1/8") deep, depending on model [41]. Because the 3-axis router can't drill along the neck axis easily, make it a milled pocket from the top, continuous with the channel and open at the face (see Truss rod). Start the transition curve behind the pocket so the thinnest wood isn't where the access cut is [32].

### 5.5 Volute

Not needed on a flat one-piece head: the grain runs straight through, and the volute's job is pitched heads [32]. It's optional as a styling choice, or as extra wood under the adjuster pocket.

---

## 6. Truss rod

| Rod | Section | Channel | Adjuster | Source |
|---|---|---|---|---|
| StewMac Hot Rod Low-profile 2-way | not published | 6.35 wide × 9.53 deep (1/4 × 3/8"), straight, depth measured from the bottom of the board | 9.53 (3/8") Ø pocket, 51 mm (#2650/#2653) or 54 mm (#2651/#2652) deep. The #2650/#2653 also need 10.3 mm (13/32") depth for the first 102 mm (4"); the #2651/#2652 need the channel 1.6 mm (1/16") wider each side to 54 mm | [41] |
| StewMac Hot Rod (Allen/hex/spoke versions) | various | per the instructions | | [42] |
| Göldo WSMMG two-way | 6 × 9 mm, 465 mm long | 6 mm | | [45] |
| Dictum dual-action | 6 × 9 mm, 460 mm | 6 mm | 4 mm hex (size 4) | [44] |
| Hosco two-way (Philadelphia Luthier Tools) | 6.0 × 8.9 mm (0.236 × 0.352") | 6 mm: 1/4" too wide, 7/32" too narrow | | [43] |
| LMI, Allparts, Gotoh | **not found** | | | |

- StewMac Low-profile lengths: 311, 362 and 457 mm (12-1/4", 14-1/4", 18") overall, including the nut [42] (snippet).
- Length for this neck (computed): the board ends at about 472 mm; the heel probably ends near there. An 18" (457 mm) rod starting about 10 mm in from the heel end puts the adjuster just behind the nut, which is what headstock adjust wants. Set `tr_len` from the rod actually bought, and check the heel-end anchor stays in solid wood.
- **Straight vs curved channel:** with a separate glued fretboard, use a straight channel, routed with a fence before shaping, flat side of the rod toward the board [41]. Curved channels belong to one-piece necks with a rear-routed rod (the skunk stripe); not this build.
- **Modelling:** model the rod as a body, then Combine → Cut it (or the channel sketch) from the shaft. Parameters `tr_w`, `tr_d`, `tr_len` and the adjuster pocket. Keep a filler strip in mind if the rod sits below the glue plane (none is needed if the channel depth matches the rod) [41].
- **Interaction with neck screws:** the channel floor sits 9.53 mm below the glue plane. If the maple at the heel is, say, 20 mm deep, only about 10.5 mm remains under the channel on the centreline (computed example). Keep screws off-centre (see Heel).

---

## 7. Heel and pocket fit

- **Fit target:** the neck should "just drop into the pocket, or be a little snug"; don't force it [46][51] (snippet).
  - With both parts CNC-cut from one model, a starting allowance of about 0.05–0.10 mm (0.002–0.004") per side between heel and pocket is a reasonable guess (**UNVERIFIED**; no primary number found).
  - Leave the heel sides and pocket walls unfinished, or allow for finish build-up. Fine-fit by hand: sanding a heel side is a fitting step, not a test cut.
- **Pocket depth:** Strat/Tele pockets are 15.9 mm (5/8") [50] (snippet). Builders use 14.3–15.9 mm (9/16–5/8") with Fender-type bridges [52] (snippet).
  - With the 510TS-FE1 and a 1° heel pitch, `heel_thk` comes from the action stack: bridge saddle height, string height over the last fret, and fret height. That's for the body/bridge researcher.
  - Fusion keeps them linked if `heel_thk` and `pocket_depth` reference the same stack parameters.
- **Keeping heel and pocket matched in Fusion:**
  1. Keep body and neck as components in one design.
  2. In the pocket sketch, Project the heel's bottom outline from the Neck component, then Offset it outward by `pocket_clr`.
  3. Extrude-cut to `pocket_depth`.
  4. The pocket's end radius follows automatically: `heel_end_r` + `pocket_clr`. A CNC (computer numerical control) cutter must be ≤ 2 × that radius (12.7 mm, 1/2") to reach the corner.

  Separate designs linked by Derive also work, but forum users report renamed parameters after copying derived designs [5] (snippet; thread title only).
- **1° pitch on the heel:** the plane-at-angle and split method in §2.4 step 8. The thick end is the body end. Over 64/76/89 mm (2.5/3/3.5") of heel the difference is 1.12/1.33/1.55 mm (computed). Check the floor stays flat and the heel's pitched face is a true plane (CNC note below).
- **Screws, ferrules, pilot holes:**
  - Standard neck screws are 44.45 mm (1-3/4"). Drill 3.2 mm (1/8") in the neck and 4.8 mm (3/16") clearance in the body [47]. The pilot should equal the screw's root diameter [48] (snippet). In roasted maple, go one size up (e.g. 3.6 mm, 9/64") [49] (snippet).
  - Depth: about 2 mm beyond the screw tip and no more, so you don't reach the board [48] (MIMF snippet). Mark the bit with tape or use a depth block [46].
  - Smooth-shank screws need a two-step hole [47].
  - Recessed ferrules reduce the body thickness the screw passes through, so the screw engages deeper into the neck. Recompute the depth after the ferrule counterbore (recessed ferrule sizes: **UNVERIFIED**; body researcher).
- **Drilling through body into neck:**
  1. Clamp the neck in the pocket.
  2. Mark through the body holes with a screw used as a centre punch, or an 11/64" bit run in reverse.
  3. Drill the neck on a drill press through a guide block about 25 mm (1") thick, which sets depth and squareness [46].
  4. Wax the screws [46].
- **Arc-pattern check (computed):** with a 6.35 mm channel (±3.2 mm) and a 3.6 mm pilot, any screw closer than about 7 mm to the centreline must stop short of the channel floor. Easier: keep the four screws at least about 9 mm off the centreline. Add an Interference check in Fusion between the screw bodies and the truss-rod body.

---

## 8. CNC for necks

Terms: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (Drawing Exchange Format), STEP (Standard for the Exchange of Product model data).

### 8.1 Registration for two-sided work

- The usual method:
  1. Cut side A.
  2. Drill reference holes that carry through into the spoilboard.
  3. Flip onto pins.
  4. Re-zero Z only.

  If the holes are drawn in the model and mirrored, X and Y don't need re-zeroing [54] (snippet).
- Use **two pins on the centreline**, one beyond the headstock tip and one beyond the heel end, in waste, so the flip axis is the neck centreline [54][55] (snippets). Four pins must straddle the flip axis exactly. A fixture that isn't the expected width gives a mismatch equal to the error [56] (snippet). One builder saw 0.2–0.5 mm offset from an imperfect mirror [54] (snippet).
- One pin hole can be the work zero (X0Y0) for both sides, with Z set from a reference block [53][55].
- Alternatives builders use:
  - **tuner holes** cut first from the back, then used for indexing and bolting [57] (snippet, 2014 thread);
  - a cradle located off the **truss-rod channel**, with the headstock bolted through tuner holes [57] (snippet);
  - a **vacuum fixture** with pins holding the neck face-down for the channel and profile [57] (snippet).

  Using two separate jigs invites registration error [57].

### 8.2 Suggested operation order (my synthesis, for Josh's plan)

The blank stays oversize in width and length, with the pin holes in the waste.

1. **Op A, glue face up:**
   - face the glue plane flat;
   - drill two 6.35 mm (1/4") pin holes on the centreline through into the spoilboard;
   - cut the truss-rod channel and adjuster pocket;
   - step the headstock face down by `hs_drop` (if used);
   - drill the tuner holes through;
   - cut the outline: headstock fully, the neck edges to the board line plus about 0.5 mm for flush-trim after the board is glued (**UNVERIFIED** allowance); leave tabs or leave the outline uncut at the pins.
2. **Op B, flipped onto the pins, glue face down:**
   - Headstock back: face to `hs_thk`.
   - Heel: cut the underside, including the 1° pitch.
   - Back carve (optional): rough with a flat end mill, finish with a ball nose along the neck. Tool and stepover examples: 6–12 mm (1/4–1/2") ball, 0.5–1 mm stepover (**UNVERIFIED**; no primary source read).
   - Support: if `hs_drop` > 0, the headstock face doesn't touch the spoilboard on the flip, so it needs a spacer of that thickness under it.
3. **Then by hand:**
   - glue the board (with locating pins);
   - flush-trim the board edges;
   - blend the back (if not CNC-finished), the headstock transition and the heel blend;
   - side dots, frets, nut, finish.

Carving the back **before** the board goes on means the part sits on a flat glue face for Op B. Carving after needs a cradle for the radiused board, which is harder.

### 8.3 Machine vs hand

| Feature | CNC? | Why |
|---|---|---|
| Truss-rod channel + adjuster pocket | Yes (2.5D: flat-bottomed pockets at set depths) | Accuracy, straightness |
| Headstock outline + tuner holes | Yes (2.5D) | Spacing must match the tuners |
| Heel outline + end radius | Yes (2.5D) | Must match the pocket from the same model |
| Heel 1° underside | 3D, or 2.5D on a 1° wedge fixture, or by hand on a sanding jig | DXF can't describe a tilted face |
| Neck back carve | Optional 3D rough (+ finish) | DXF can't do it; hand carving from printed station templates works well |
| Neck screw pilots | By hand through the body | Absorbs registration error [46] |
| Transitions, shoulders, board edges | By hand | Feel |

### 8.4 Files to export

- **DXF** per operation from Fusion sketches (right-click the sketch, Save as DXF): outline, channel, adjuster pocket, tuner holes, pin holes, heel outline. Put the depths in layer names or a separate sheet, and the origin at pin 1.
- **STEP** of the neck body (and the fixture) if the shop accepts 3D, for the back carve and heel pitch. Or G-code from Fusion CAM post-processed for the shop's controller. (What Fusion's free Personal licence allows in CAM, such as rapids and tool changes, is **UNVERIFIED** here; check with the Fusion-licence researcher.)
- **A PDF (Portable Document Format) drawing** with stock size, X0Y0 / Z0 definition, pin positions, tool list and depths.
- **Printed 1:1 profile templates** at the 1st, 5th, 12th and heel stations (from Section Analysis or station sketches) for hand carving.
- Fusion Manufacture threads cover top/back alignment for necks specifically [58][59] (not read: 403).

---

## 9. Open decisions for Josh (with trade-offs)

1. **Radius: 7.25", 9.5", or compound.**
   - 9.5" pre-slotted: buy and go [21]. Modern feel; easier low action with big bends.
   - 7.25": the true Jazzmaster feel [18], but no pre-slotted 7.25" StewMac board was found. Re-radiusing a 9.5" board removes 0.3–0.5 mm at the edges and makes the edge slots that much shallower (computed). Bends choke more easily at low action (common knowledge; **UNVERIFIED**).
   - Compound 10"→14.5" pre-slotted [19]: rounder near the nut, flatter up high. A "string-true" cone from 7.25" would be about 7.25"→9.9" (computed), but nobody sells that pre-slotted.
2. **Board wood: maple vs ebony.** Maple about $30–34, ebony about $65–70 [19][20]. Ebony isn't uniformly black (StewMac sells a stain) [20]. Maple on roasted maple reads as one-piece. Whether a maple board gets finished over is the finish researcher's call.
3. **Nut width: 42 vs 43 mm.** Board width at the end is about 54.8 vs 55.4 mm with equal edge margins (computed). Either fits the 56 mm heel. 43 gives more room on the high E for vibrato and bends.
4. **Profile and depth.** Pick a C between Modern C (20.8/22.1 mm) and '60s C (20.8/22.9 mm) as a start, or Standard Thin (20.3/21.6) to echo a slim Fly-like feel. Decide by holding printed templates. Symmetric or asymmetric.
5. **Headstock layout and break-angle strategy.**
   - (a) Staggered or H.A.P. locking posts plus a layout with the trebles near the nut: no trees, best for the vibrato.
   - (b) Deeper face drop (2–3 mm): a simple lever, but it removes wood near the adjuster.
   - (c) String tree as backup.
   - Decide tuners first: SG381 MG-T (fixed 20 mm posts, 10 mm hole) vs H.A.P.-M vs Hipshot Grip-Lock vs Graph Tech Ratio.
6. **Truss rod model.** StewMac Low-profile (1/4" channel, documented install) vs a 6 × 9 mm rod (6 mm channel, cheaper, metric cutter). The choice sets `tr_w`, `tr_d`, `tr_len` and the adjuster pocket.
7. **CNC scope.** Minimum: channel, headstock outline, tuner holes, heel outline (all 2.5D/DXF). Plus heel pitch (3D or wedge fixture). Plus back rough (3D, needs the shop to take STEP/G-code). Hand-carving the back keeps the job DXF-only.
8. **Registration scheme.** Two centreline pins in waste (simplest, and it needs a longer blank) vs tuner holes as indexing (shorter blank; the holes must be cut first and exactly).
9. **Pocket clearance value.** `pocket_clr` 0.05 vs 0.10 mm per side, depending on the shop's cutter accuracy (ask them) and whether the pocket gets finish.
10. **Volute.** None (flat head; structurally unnecessary) vs a small decorative one that also backs the adjuster pocket.

---

## 10. Sources

Dates are given where known. "(snippet)" means the page refused direct fetching and the claim comes from the search engine's excerpt of that page.

1. BradAndersonJr, *GuitarEngine: Fusion 360 add-in for creating a customized guitar fretboard* (GitHub, Apache 2.0), https://github.com/BradAndersonJr/GuitarEngine, accessed 2026-12-12.
2. GuitarEngine `guitar_engine/config.py` (DEFAULTS), https://raw.githubusercontent.com/BradAndersonJr/GuitarEngine/master/guitar_engine/config.py, accessed 2026-12-12.
3. GuitarEngine `defaultParameters.py`, https://raw.githubusercontent.com/BradAndersonJr/GuitarEngine/master/defaultParameters.py, accessed 2026-12-12.
4. Autodesk Fusion forums: "Guitar creation add-in WIP, help desired", https://forums.autodesk.com/t5/api-and-scripts/guitar-creation-add-in-wip-help-desired/m-p/6934055; "Adding parametrically controlled curve in two directions to a body", https://forums.autodesk.com/t5/fusion-design-validate-document/adding-parametrically-controlled-curve-in-two-directions-to-a/m-p/7902365; "Guitar neck & heel contour help", https://forums.autodesk.com/t5/fusion-360-design-validate/guitar-neck-amp-heel-contour-help/td-p/7075977 (snippets: offset planes driven by user parameters; T-splines not parametric).
5. Autodesk Fusion forum, "Gah! Struggling with loft feature" (2023), https://forums.autodesk.com/t5/fusion-design-validate-document/gah-struggling-with-loft-feature/td-p/12292440; and "Derive parameters to multiple designs are renamed after copy", https://forums.autodesk.com/t5/fusion-design-validate-document/derive-parameters-to-multiple-designs-are-renamed-after-copy/m-p/8644269 (snippets).
6. Autodesk Fusion forum, "Rail misses the profile", https://forums.autodesk.com/t5/fusion-design-validate-document/rail-misses-the-profile/td-p/10916688 (snippet).
7. (Reserved; not used.)
8. Autodesk Fusion Help, "Loft" (solid), https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-LOFT-SOLID.htm, accessed 2026-12-12.
9. Autodesk Fusion Help, "Create conic curves in sketches", https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-CONIC-CURVE.htm.
10. Autodesk Fusion API, "SketchConicCurve.rhoValue", https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/SketchConicCurve_rhoValue.htm.
11. Autodesk Fusion Help, "Parameters reference" (operators, functions, `;` separator), https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-76272551-3275-46C4-AE4D-10D58B408C20.htm, accessed 2026-12-12.
12. Autodesk Fusion API, "Parameter.expression", https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Parameter_expression.htm.
13. Fender Support, "What are the first/twelfth fret measurements of my neck?" (KA-01913), https://support.fender.com/en-us/knowledgebase/article/KA-01913 (snippet; direct fetch returned 404).
14. Fender, "Roasted Maple Vintera Mod 60s Telecaster neck" (0.820"/0.900"), https://www.fender.com/en-US/parts/necks/roasted-maple-vintera-mod-60s-telecaster-neck-21-medium-jumbo-frets-9.5-c-shape/0999892920.html (snippet).
15. Fender, replacement neck spec pages listing 0.540" headstock thickness, e.g. American Professional Stratocaster neck, https://fender.com/en-US/parts/necks/american-professional-stratocaster-neck-22-narrow-tall-frets-9.5-radius/0993012921.html; Classic Player '50s neck 0.850/0.890", https://fender.com/en-US/parts/necks/classic-player-50s-stratocaster-neck-soft-v-shape---maple-fingerboard/0991102921.html (snippets).
16. Fender, "C, U, V: which neck shape is for you?", https://www.fender.com/articles/instruments/c-u-v-which-neck-shape-is-for-you (snippet).
17. Warmoth, "Guitar neck profiles", https://warmoth.com/guitar-neck-profiles (snippet); Unofficial Warmoth forum, "Exact measurements of Warmoth necks", https://unofficialwarmoth.com/threads/exact-measurements-of-warmoth-necks.3961/ (snippet).
18. Fender, "American Vintage II 1966 Jazzmaster", https://fender.com/en-US/electric-guitars/jazzmaster/american-vintage-ii-1966-jazzmaster/0110340854.html (snippet).
19. StewMac, "Slotted Fingerboard for Fender Guitar, Compound Radius" (item 1164), https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-compound-radius, accessed 2026-12-12.
20. StewMac, "Slotted Fingerboard for Fender Guitar, 12" Radius", https://www.stewmac.com/sale/slotted-fingerboard-for-fender-guitar, accessed 2026-12-12.
21. StewMac, "Slotted Fingerboard for Fender Guitar, 9-1/2" Radius", https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-9-1-2-radius (search listing).
22. StewMac, "StewMac Stainless Steel Fretwire", https://www.stewmac.com/luthier-tools-and-supplies/materials/fretwire/stewmac-stainless-steel-fretwire/, accessed 2026-12-12.
23. StewMac, "Fretwire Size Guide: How to Choose", https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-and-instrument-fretting-and-fretwork/fretwire-size/, accessed 2026-12-12.
24. StewMac, "Fret Slot Depth Gauge" (video), https://stewmac.com/video-and-ideas/tool-demo-videos/luthier-tools-and-supplies-videos/fret-slot-depth-gauge; StewMac Wide Fretwire listing (tang 0.060"), https://www.stewmac.com/luthier-tools-and-supplies/materials/stewmac-wide-fretwire (snippets).
25. Reverb listing, "StewMac Pre-Cut and Pre-Radiused Fretwire Set, Wide/Highest" (crown .053", "tang .074""), https://reverb.com/item/19594998-stewmac-pre-cut-and-pre-radiused-fretwire-set-wide-highest-12-radius-24-pieces-width-110-2-79mm-crown-053-1-35mm-tang-074-1-88mm (snippet).
26. Thomann, "Jescar FS57110S Stainless Steel Set", https://www.thomann.co.uk/jescar_fs57110s_stainless_steel_set.htm; Philadelphia Luthier Tools, Jescar FW57110-S, https://www.philadelphialuthiertools.com/fretwire/jescar-stainless-steel-fretwire-fw57110-s-electric-jumbo-pre-radiused (snippets).
27. Fender Support, "A description of fret sizes" (KA-01914), https://support.fender.com/en-us/knowledgebase/article/KA-01914 (snippet).
28. R. M. Mottola, "Lutherie Myth/Science: conical fretboards", https://www.liutaiomottola.com/myth/conical.htm, accessed 2026-12-12.
29. MIMF forum, "About conical (compound rad) fretboards", https://www.mimf.com/phpbb/viewtopic.php?p=41978; MIMF library, "Figuring out correct radii to fit fretboard taper" (2010-03-18), https://www.mimf.com/library/Figuring_out_correct_radii_to_fit_fretboard_taper-03-18-2010.html (snippets; 403 on fetch).
30. TalkBass, "CAD fretboard builder", https://www.talkbass.com/threads/cad-fretboard-builder.1445120/; Onshape forum, https://forum.onshape.com/discussion/16841/src (snippets).
31. (Reserved; not used.)
32. Jol Dantzig, "Pros & cons of pitched vs. straight headstocks", Premier Guitar, 2021-02-17, https://www.premierguitar.com/gear/pros-cons-of-pitched-vs-straight-headstocks.
33. Gerry Hayes, "String break-angle at nut: a primer", Haze Guitars, 2017-06-12, https://hazeguitars.com/blog/string-break-angle-at-nut-a-primer.
34. Luthiers Forum break-angle threads, https://www.luthiersforum.com/forum/viewtopic.php?p=551640 and https://www.luthiersforum.com/forum/viewtopic.php?p=551240 (snippets: about 5° minimum, 7–7.5° on pitched heads).
35. Strings Direct, "What is string break angle?", https://www.stringsdirect.co.uk/blogs/blog/what-is-string-break-angle (snippet: Strat/Tele about 6°; trees on B and E).
36. Next Gen Guitars, Gotoh SG381 MG-T-07 listings, https://nextgenguitars.ca/products/gotoh-sg381-mgt-07-locking-tuners-6-inline-chrome.html (snippet: 10 mm hole, 6 mm post, 23.5 mm minimum spacing, 15.25 / 13.75 mm maximum headstock thickness).
37. Thomann, "Gotoh SD91 HAP-M locking tuners 6L", https://www.thomann.ie/gotoh_sd91_hapm_locking_tuners_6l_n.htm, accessed 2026-12-12.
38. StewMac, "Hipshot Grip-Lock Open Gear 6-in-line Tuner Upgrade Kit", https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/hipshot-grip-lock-open-gear-6-in-line-tuner-upgrade-kit/ (snippet).
39. Thomann, "Graph Tech PRL-9721 Ratio staggered locking", https://www.thomann.de/be/graph_tech_prl_9721_c0.htm (snippet).
40. Musician's Friend, "Kluson 6-in-line Revolution Series locking, staggered", https://www.musiciansfriend.com/accessories/kluson-6-in-line-revolution-series-h-mount-tuning-machines-with-staggered-posts (snippet).
41. StewMac, "Truss rod channel for Hot Rod Low Profile truss rods", https://www.stewmac.com/video-and-ideas/online-resources/learn-about-truss-rod-installation-and-repair/truss-rod-channel-for-hot-rod-low-profile-truss-rods/, accessed 2026-12-12.
42. StewMac, "Hot Rod Low-profile 2-Way Truss Rod", https://www.stewmac.com/luthier-tools-and-supplies/materials/truss-rods/adjustable-truss-rods/hot-rod-low-profile-2-way-truss-rod/ (snippet).
43. Philadelphia Luthier Tools, "Hosco steel 2-way dual action truss rod", https://philadelphialuthiertools.com/truss-rods-washers-and-nuts/hosco-steel-2-way-dual-action-truss-rod (snippet).
44. Dictum, "Truss rod, dual action, guitar" (571009), https://www.dictum.com/en/truss-rod-dual-action-guitar/571009 (snippet).
45. Bax Music, "Göldo WSMMG guitar truss rod 465 mm", https://bax-shop.co.uk/miscellaneous-guitar-components/goldo-wsmmg-mm-style-guitar-truss-rod-465mm (snippet).
46. StewMac, "How to install a Fender-style (bolt-on) neck", https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/how-to-install-a-fender-style-bolt-on-neck, accessed 2026-12-12.
47. StewMac, "Neck Attachment Screw", https://www.stewmac.com/parts-and-hardware/screws-and-springs/neck-attachment-screw/ (snippet).
48. Warmoth blog, "Guide holes", https://warmoth.com/blog/guide-holes (snippet); MIMF, "Neck installation: drilling holes", https://www.mimf.com/phpbb/viewtopic.php?f=4&t=5974 (snippet: about 2 mm past the screw tip).
49. Unofficial Warmoth forum, "Roasted maple mounting holes", https://unofficialwarmoth.com/threads/roasted-maple-mounting-holes.29759/latest (snippet: one size up for roasted maple).
50. Warmoth, "Guitar body neck pockets" (5/8" depth), https://warmoth.com/guitar-body-neck-pockets (snippet).
51. StewMac, "Mighty Mite Neck for Strat Guitar", https://www.stewmac.com/tonewoods/shop-tonewood-by-instrument/electric-guitar-bodies-and-necks-and-wood/electric-guitar-necks/mighty-mite-neck-for-strat-guitar/ (snippet).
52. Luthiers Forum, neck pocket depth thread, https://www.luthiersforum.com/forum/viewtopic.php?p=669410 (snippet: 9/16"–5/8").
53. MecSoft RhinoCAM 2026 Help, "Flip machining, wood", https://mecsoftcorp.github.io/RhinoCAM-2026/WebHelp/flip-machining-wood.html, accessed 2026-12-12.
54. Carbide 3D Community, "2 sided machining (guitar)", https://community.carbide3d.com/t/2-sided-machining-guitar/15219 and "2 sided milling question", https://community.carbide3d.com/t/2-sided-milling-question/101304 (snippets).
55. Carbide 3D Community, "Rotation error when flipping stock", https://community.carbide3d.com/t/rotation-error-when-flipping-stock/15236 (snippet).
56. OpenBuilds forum post on flip fixtures, https://builds.openbuilds.com/goto/post?id=151274 (snippet).
57. Luthiers Forum CNC neck fixture threads, https://www.luthiersforum.com/forum/viewtopic.php?p=655423, https://luthiersforum.com/forum/viewtopic.php?p=585990, https://www.luthiersforum.com/forum/viewtopic.php?p=622778 (snippets; which quote comes from which thread was not confirmed).
58. Autodesk Fusion Manufacture forum, "Guitar neck top/back CAM alignment", https://forums.autodesk.com/t5/fusion-manufacture/guitar-neck-top-back-cam-alignment/td-p/8030908 (not read: 403).
59. Autodesk Fusion Manufacture forum, "Two sided guitar neck manufacturing", https://forums.autodesk.com/t5/fusion-manufacture-forum/two-sided-guitar-neck-manufacturing/m-p/11021128 (not read: 403).
