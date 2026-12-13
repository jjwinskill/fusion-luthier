# Playbook: electric guitar bodies and necks in Autodesk Fusion

For the offset fly, and for any later solid-body build. Draft of 12 Dec 2026, updated 13 Dec with research rounds two and three, for Josh to review (grill pending). How Claude drives Fusion is in `fusion-claude-mcp.md`; this playbook is about what to build and in what order.

**Sources:** references like [B1·3] mean source 3 in `research/B1-carved-bodies.md`; B2 is `research/B2-routes-structure-export.md`, B3 is `research/B3-necks.md`. Round two:
- C0 is `research/C0-strater-f3d.md` (Strater's own file, read directly);
- C1 is `research/C1-example-builds.md` (builds that were cut and finished);
- C2 is `research/C2-lutherie-checks.md`;
- C3 is `research/C3-classic-designs.md` (classic guitars' numbers beside ours);
- D1 is `research/D1-production-practice.md` (how factories and professional builders cut guitars);
- D2 is `research/D2-pro-design-handoff.md` (how professionals model carved tops and hand files to a shop, including SCM's Maestro manual). The key sources, with links, are at the end. Lines marked **(tested)** were checked on Josh's Fusion; "my judgement" marks advice no source gives.

**Coordinates:** the design file uses mm with x = 0 on the strings (bass side negative) and y = 0 at the saddles, the neck toward −y. The Fusion model is Z-up with the neck toward **+Y**, so Fusion y = −design y. The back of the body is Z = 0 and the top of the blank is Z = 44 mm.

---

## Part 1: the body

### 1.1 The method in one line

Outline sketch → solid blank → one coarse sculpted surface → Split Body → remove the top → numeric bevels and fillets → routes cut down from a flat datum → checks → export.

This is how Jeff Strater built his parametric sculpted guitar in Fusion. He was a Fusion modelling architect at Autodesk, and his 1.75 in (44.5 mm) blank is almost exactly ours [B1·1, B1·3]. Change the outline sketch or the sculpted Form and everything downstream recomputes [B1·3]. The same flow shows up in Autodesk forum guitar threads, which add one caution: dense lofts and many-point splines make lumpy tops [B1·6].

**Professionals agree on the modelling, not on Strater's cutting.** Rhino's surfacing experts model a carved top as one oversized, low-point, degree-3 surface trimmed by the outline, with sharp features cut separately and blended. A coarse T-spline Form gives the same thing in Fusion. PRS (Paul Reed Smith) designs in SOLIDWORKS; Gibson's Custom Shop scanned original guitars; class-A (automotive) surfacing appears in no guitar source [D2 §1]. So the modelling method stays. Strater's cutting choices (flat-bit finish, 25° limit, roof, flip, tabs) are the shop's call; see 1.12 [D1, D2].

### 1.2 Timeline, in order

Group each block in a named timeline group (`fusion-claude-mcp.md`, section 6).

| # | Group | What's in it | Who |
|---|---|---|---|
| 1 | Parameters | every number below (1.3) | Claude |
| 2 | Datums | back plane Z 0; `Top of blank` at `t_blank`; flip axis (a line on the centreline) | Claude |
| 3 | Reference sketches | centreline, saddle line, scale, pickup centres, control holes, crease line | Claude |
| 4 | Outline + floor | the outline **plus the floor under the neck** out to the NiteFly arc, extruded `t_blank` | Claude |
| 5 | Dome | one Form feature (coarse cage), Josh shapes it | Claude sets up, Josh sculpts |
| 6 | Split and remove | Split Body by the Form surface; Remove the offcut | Claude |
| 7 | Crease and scoop | a swept or lofted tool body cut along the crease line; variable fillet to fade it | Claude |
| 8 | Back contours | the back's edge round; any belly or forearm cut (none planned) | Claude |
| 9 | Top round-over | variable fillet, one feature per radius | Claude, Josh judges |
| 10 | Top routes | neck pocket, P-90 routes, bridge plate recess, trem slot | Claude |
| 11 | Back routes | control cavity (ledge + cavity), trem block pocket, spring cavity | Claude |
| 12 | Holes | pots, toggle, Gotoh studs, neck screws; the side jack modelled and marked "by hand" | Claude |
| 13 | Cover | rear cover from the ledge sketch, minus clearance | Claude |
| 14 | Hardware dummies | P-90s, Gotoh with block travel, pots, neck heel: separate components, for interference only | Claude |
| 15 | Export | per-side sketches and copies for the shop | Claude, Josh approves |

Why this order:
- Fillets and chamfers go late, one per radius, big before small, concave before convex. That's Autodesk's own advice [B1·7].
- Routes come after the round-over, so the neck pocket trims the fillet cleanly instead of the fillet having to run round a pocket corner [B1 §5, B2 §Parametric]. That's my judgement on top of [B1·7].
- Route sketches live on the flat datum, never on carved or filleted faces, so nothing references a fillet edge [B2·12].

**Components:** put the body in a "Body" component, the hardware in their own components, and later the neck in a "Neck" component in the same design. Then the pocket can project the heel outline and both parts follow one parameter table [B3 §2.2, B3·5]. Cuts take `participantBodies` so they never touch hardware dummies.

### 1.3 User parameters for our body

Names follow `fusion-claude-mcp.md` 6.3. Values are today's design unless marked.

| Parameter | Value | Note |
|---|---|---|
| `t_blank` | 44 mm | finished blank (S2S, surfaced two sides, 8/4 alder can come at 1¾") |
| `bridge_min` | 40 mm | body needed at the bridge for the Gotoh 37 mm block |
| `pocket_w` / `pocket_d` / `pocket_r` | 56 / 15.9 / 6.35 mm | neck pocket; the floor is **flat** (the 1° pitch is on the heel). **Conflict, Josh to decide before the rebuild:** the string-height stack-up (1.11) says that with the 1° back pitch, a normal 25 mm heel and the top at 42.94 mm at the saddles, the fret plane sits about 14.5–14.7 mm above the top at the saddles. The Gotoh needs it about 3–5 mm lower [C2 §1, C3 §1, my arithmetic]. Fixes: a pocket about 19.5–20.5 mm deep (cut deep: too deep takes a veneer shim, too shallow means re-routing), a thinner heel (limited by neck depth, about 23–24 mm), or less pitch. Two methods agree without any parts on hand. C2 worked from Gotoh's drawing. C3 worked relative to a Strat: the Gotoh 510 is made for Strat-style two-point routes with a 15.9 mm pocket and no pitch, and our 1° adds about 3.1 mm, our lower bridge seat 1.1 mm and taller frets 0.25 mm, so about 4.4 mm. **Roughly 20 mm with the 1° pitch, or about 17 mm with none.** Confirm on the real Gotoh before the cut files go out (parts gate, 1.12) |
| `stud_y` / `stud_sp` | −6.35 / 56 mm | the Gotoh's stud line, 6.35 mm (1/4") toward the nut from the theoretical scale point (y = 0): StewMac's rule for a 25.5" scale, also in our editor. **Every trem route is placed from `stud_y`, not y = 0.** Final value from the measured saddle travel: the low E needs its witness point 9.9–11.4 mm behind the studs, at or past the Gotoh's estimated rear limit (about 10.6) [C2 §1] |
| `insert_d` / `insert_depth` | 9.5–9.8 (measure) / 24 mm | stud insert holes, cut from the top in the plate-recess set-up [C2 §3] |
| `heel_thk` / `fret_h` | 25 / 1.45 mm | heel at its body end, and fret crown height. Both feed the stack-up with `pocket_d` [C2 §3] |
| `pocket_clr` | 0 (pocket at nominal) | 0.05 mm a side is below a wood router's own tolerance (±0.025–0.13 mm in production). Do what Ron Thorn does: cut the pocket at nominal, make the heel about 0.38 mm oversize, and hand-sand it to fit, since Josh builds the neck after the body [D1 §1] |
| `pu_l` / `pu_w` / `pu_d` / `pu_r` | 87.3 / 36.5 / 19 / 4 mm | P-90 soapbar routes. Once the stack-up is fixed, split the depth: bridge about 19, neck about 21 mm [C2 §1]. Check string-to-floor at each pickup (1.11). Final depths from the pickups bought |
| `pot_hole_d` / `toggle_hole_d` | 10 / 6.5 mm | through the roof, cut from the top after the carve [C2 §3, C1 §1] |
| `toggle_relief_d` / `lid_toggle` | Ø18 / 3.2 mm | round relief from the back inside the control cavity, because a mini toggle has only 7.9–8.7 mm of thread and won't mount through 5–6 mm of wood [C2 §1, C3 §1] |
| `trem_*`, `spring_*`, `plate_*` | **reset from Gotoh's drawing** | `hardware.py` holds generic Fender sizes that **don't fit the Gotoh** [C3 §1, `drawings/research/gotoh-p90-controls.md`]. Its 57 mm block pocket is narrower than the Gotoh's **64 mm** block, its 24 mm length allows only about 6° of dive, its 78 mm slot is wider than the **73.5 mm** plate (the slot would show), and it has no notch for the arm insert. From the FE1 drawing: plate 73.5 × 40 with a 10 mm arm boss on the treble side (83.5 overall); block 64 wide, 37 tall (42 option), front face 13.7 mm behind the stud line; studs 56 mm apart in φ10 × 22.5 mm inserts. Set the slot narrower than the plate but wider than the block, the block pocket long enough for full dive (prove it with the Interference check at full travel), the spring cavity wide enough for the block, and the flat seat over the full 83.5 × 40 |
| `cav_d` | 35 mm | control cavity from the back (design 40; draft 11 routed 35 to keep 4.7–8.2 mm of wood over it) |
| `lid_min` / `lid_max` | 3.2 / 6 mm | wood over the cavity: everywhere / at the toggle. Our CTS pots have long (19 mm) bushings, so they aren't the limit; **the mini toggle is**: typical bushings are 8.9 mm, and one catalogue model takes only a 4.1 mm panel, against 5.8 mm in draft 11. Measure the toggle bought [C3 §1]. No professional source publishes a minimum for wood over a cavity, so `lid_min` is **the shop's call** on his hold-down. Strater's 4.8 mm (3/16") is one hobby data point [D1 §1, C1 §1] |
| `ledge_w` / `cover_t` / `cover_clr` | ~6 / per cover / 0.2–0.3 mm | cover ledge [B2 §Routes] |
| `edge_r_top` | 2.5–5 mm | top round-over; drafts used 2.5 and 5. Josh judges |
| `edge_r_back` | about 4–6 mm | back round-over; drafts used an 8 × 4 mm elliptical round |
| `r_ball` | 6.35 mm (default) | finishing ball radius, **set from the shop's tool**. Professionals finish carved tops with **big ball noses over the whole top**: PRS a 38.1 mm (1.5") ball at about 2.5 mm stepover, Ron Thorn a 25.4 mm (1") ball [D1 §1]. A big ball can't reach into tight hollows, so every concave blend the ball finishes must be at least its radius (12.7–19 mm for those balls). Strater's flat end mill was a hobby choice; don't use it as a reference [D1 §3.1] |
| `r_tool` | 3.175 mm | smallest flat cutter, 1/4" (ask the shop) |
| `corner_margin` | 0.5 mm | route corner radius ≥ `r_tool` + this [B2 §Routes] |
| `crease_*` | see 1.7 | crease tool |
| `rho_alder` | 0.45 g/cm³ | for the weight check (red alder about 450 kg/m³) [B2·23] |
| `kg_neck_hw` | 1.55 kg (template) | neck and hardware allowance added to the body for the 6.5 lb **whole-guitar** target. Realistic is 1.7–2.2 kg [C3 §1] |

### 1.4 Outline and floor

1. The outline comes from the design file (`editor/edits/og_revisited_2_hornC.json`), exactly as `s01_outline.py` does now: one closed fitted spline, 310.5 × 438.4 mm.
2. **Add the floor under the neck.** The visible outline closes with a diagonal across the neck mouth, from the treble cutaway near (29, 200) to the bass mouth at (−28, 240) in Fusion coordinates. The body needs the tongue under the neck, out to the NiteFly arc (tip at Fusion y 248.3, about fret 16.6). Today's Fusion model doesn't have it **(tested: no body at x 0, y 230–250)**. Get it from `editor/extra.py` `tongue_poly()` on the horn C design. It's the same shape `body-profile.dxf` carries for the final outline. Sketch it in the outline sketch so the blank's profile is outline + floor.
3. Extrude the profile `t_blank`. Name it "Body blank". The neck pocket (1.8) later cuts down to the flat floor, so the floor stands at `t_blank − pocket_d` = 28.1 mm.

### 1.5 The dome (one coarse Form)

**Method:** a T-spline Form started from a flat plane, shaped by push and pull. It's smooth by construction (curvature-continuous, G2, everywhere except star points) and stays editable: edit the Form and the split body updates [B1·3, B1·9]. Contour lines lofted or patched between rings suit archtops. On a free dome they bring back the lumps between rings, the same failure as our height fields [B1 §2].

**Set-up (Claude scripts it):**
- A plane about 360 × 490 mm, centred on the outline, overhanging it by at least 25 mm all round, so the Split always crosses the whole body [B1 §8].
- **6 × 8 faces (7 × 9 = 63 control points) or 8 × 8 (9 × 9 = 81)**, all four-sided, symmetry off. Strater's own body, read from his file, is a single 8 × 8 grid of faces with 81 points: the one known-good count we have [C0]. Grow only by inserting whole edge loops where a feature needs one (the bridge flat, the bass side), and stop at about 8 × 10. For scale: our failed fit had 352 points.
- Starting heights from a **few design numbers, not from a height map**: the edge heights round the outline from draft 11's design (below), the crest near the bridge just under 44 mm, flat rows under the hardware. That gives Josh a sensible start to shape, not a copy of any draft.

**Draft 11's designed edge heights** (mm above the back, before the round-over), used as targets for the outer rows. They're design intent, so Josh can change any of them:

| Point | Height | Point | Height |
|---|---|---|---|
| bass horn, inner edge | 40.0 | tail | 38.5 |
| bass horn tip | 33.0 | lower treble bout | 37.0 |
| bass shoulder | 30.0 | treble waist | 36.0 |
| bass waist (armpit edge) | 27.0 | treble shoulder | 24.0 |
| lower bass bout | 23.0 | treble horn tip | 23.0 |
| neck mouths | 38.5 | treble cutaway | 36.0 |

**Ideas from the Fly** (ideas and numbers, not data to transcribe): the dome peaks near the bridge and falls about 29 mm to the bass edge and only about 11 mm to the treble edge. Only about 5% of the top sits within 1 mm of the peak; our drafts' plateaus had 28–31% (independent review, 12 Dec). The bass horn reads as one tilted plane carrying on the upper bout's slope, not a mound; judge it by its contour pattern, where straight, evenly spaced lines mean a plane and loops mean a mound. No treble-edge lip. We keep today's bass-horn strength, so our horns sit higher than the Fly's.

**Josh shapes it (coaching loop, `fusion-claude-mcp.md` section 5):**
- Move rows and loops, not single points; single-point pulls make dimples [B1 §1].
- Keep rows flat under the bridge plate and both pickups, and keep the neck-pocket and heel zone level. Strater went back into his Form to make "a fairly flat area" for the hardware [B1·3].
- Nothing above 44 mm, or the split leaves nothing to cut. The bridge area needs about 40 mm.
- Keep the surface a single height at every point seen from above: no folds, nothing facing down. A 3-axis cutter only comes from above [B1 §7].
- Check Zebra (raking stripes, then turned 90°) after every few moves. A wobble or pinch in a stripe is a lump the cutter will reproduce [B1·11].
- Finish: Utilities > Repair Body (clears T-points and star errors), then Make Uniform. Make Uniform relaxes the surface and **moves the shape**, so look again after it. Then Finish Form [B1·9, B1·10].
- **No crease in the Form.** The crease is a separate, numeric cut (1.7). B1 advises against a T-spline crease for this, and our draft 11 port put one in the cage.

### 1.6 Split and remove

Split Body with the blank as the target and the Form surface as the tool. Then Remove the upper piece; find it by position (the higher centre of mass), not by order [A2]. `SplitBodyFeatures.createInput(body, tool, isSplittingToolExtended)` **(tested: in the API reference)**. A Form body works directly as the tool: `s04_carve_form_creased.py` did exactly that **(tested)**.

Then check:
- Zebra and a Gaussian Curvature Map over the whole top. A smooth dome is one colour family shading toward the edges; islands of the opposite colour are dents or saddles [B1·11, B1·13].
- Curvature Combs on section cuts every 40–50 mm, both ways. The comb outline should be smooth, with no spikes [B1·12].
- Section Analysis through the bridge, the pickups and the neck pocket: seats flat, at the right heights [B1·14].
- Thickness probes at the floors (1.11).

### 1.7 The crease and armpit scoop (numeric)

**What it is:** a sharp crease carrying the bass arm's underside line into the body. It runs straight at 44° for 50 mm, turns on a 40 mm radius, then runs straight at 112° to y −40 (design coordinates) and fades. Outboard of it, a scoop falls to the armpit edge; inboard, the dome carries on. This line is already in Fusion as the sketch "Crease line (arm angle, curve, straight)": one line, one arc, one line.

**Method:** a tool body cut along the crease line [B1 §2(c), §4]:
1. **Tool:** sweep a profile along the crease path (one profile, constant tilt). Or, if the depth must change along the path, loft through 3–5 section profiles on planes normal to the path, with the crease line as a rail. Rails must touch every profile exactly. Use Project/Intersect to make sure [B1·6].
2. **Profile:** its top edge starts at the crease and falls outboard at `crease_tilt` (a parameter). For a hollow scoop, make it a concave arc of radius `scoop_r` at least `r_ball`. No valley may be tighter than the finishing ball, or the cutter leaves its own radius there [B1 §7].
3. **Make the tool leave cleanly.** At the horn end it runs out past the outline. At the fade end it passes just above the dome. It must cross the dome at a clear angle along the crease. Tangent intersections are where Split and Combine fail [B1 §4].
4. **Cut:** Combine (cut) with the body as the only participant.
5. **Fade:** a variable-radius fillet on the crease edge: small in the middle (crisp), larger toward both ends. Fusion's variable fillet takes radius points along the edge with G1 or G2 continuity [B1·15].
6. **Floors:** armpit edge at least 20 mm thick, bass-horn root kept thick, and the bass horn's narrow point at today's strength (pinch ≈ 32 mm-equivalent, from our checks). Judge the crease by eye against the gold Fly photo: crisp near the horn, softer through the turn.

Parameters: `crease_tilt`, `scoop_r`, `scoop_depth_edge` (how far below the dome at the waist edge), `fade_r_start`, `fade_r_mid`, `fade_r_end`. The line itself comes from the sketch (44°, R40, 112°, to y −40).

### 1.8 Round-over

- One variable fillet on the top's perimeter edge, smaller where it meets the neck pocket and waist and larger at the lower bout. Then a separate feature for the back edge, since that side is cut after the flip [B1 §5].
- Autodesk's rules: fillets late; one feature per radius; big before small; concave before convex. At awkward junctions, pick edges one by one, because the edge with no preview is the culprit [B1·7].
- **Why fillets fail on carved bodies:** the dome runs into the side at a shallow, nearly tangent angle; the radius is bigger than a tight concave curve (waist, scoop, horn tips); or the edge chain runs into a pocket corner [B1 §5]. The fix is upstream: let the dome meet the side at a clear angle (my judgement: about 20° or more), and use smaller radius points where it's tight.
- Typical radii for scale: Strat 12.7 mm (1/2"), Tele about 3 mm (1/8"); bigger on a Tele rounds into the neck-plate area [B1·24, B1·25]. No published Fly numbers. Our drafts used 2.5–5 mm on top, with the dome doing the visible rolling.

### 1.9 Routes

**The rule: sketch every top route on the flat `Top of blank` plane and cut down by distance.** Each floor then lands at an absolute height that doesn't move when Josh reshapes the dome. That's also how Maestro measures depth: positive down from the top of the stock [B2·27]. Never cut "to object" from the carved surface: the floor would follow the carve, which a flat-bottom pocket can't [B2 §Key findings].

- **One sketch per machining operation**, named for it and its depth (for example `TOP_neck_pocket_d15.9`). Then each DXF (drawing exchange format) export is single-purpose [B2 §Parametric].
- **Corner radii drawn in the sketch** as true arcs, at least `r_tool + corner_margin`. Check every part still drops in: P-90 cover corners, the Gotoh block, the neck heel's 6.35 mm end radius. The cutter at the pocket's end corners must be ≤ 12.7 mm (1/2") [B2 §Routes, B3 §7].
- **Two-step cuts:** bridge plate recess, then the slot; cover ledge, then the cavity [B2 §Routes].
- **Neck pocket:** 56 mm wide, 15.9 mm deep, **flat floor**, its far end following the NiteFly arc in plan. It's a plain 2.5D pocket (flat floor, vertical walls) that a DXF carries. Later the pocket sketch projects the heel outline from the Neck component, offset by `pocket_clr` [B3 §7].
- **Control cavity from the back:** a flat ceiling at `cav_d`. Then check the wood over it with probes: at most 6 mm at each pot and the toggle (bushing length), at least 3.2 mm everywhere. If the dome leaves a pot too thick, spot-face it from the top rather than giving the cavity a 3D ceiling. Strater roofed his cavity with an offset of the top for constant thickness [B1·3]. That needs a 3D finishing pass inside the cavity from the back, so keep it as a fallback (my judgement).
- **Deep cavities:** 35–40 mm needs a long-reach bit or a stepped pocket. The trem slot can be cut half from each side [B2·33].
- **Trem routes from the stud line:** plate seat, slot, stud inserts, block pocket and spring cavity are all placed from `stud_y`, sized from Gotoh's drawing (1.3):
  - the plate seat covers design y −10.15 to +29.85, and reaches x +46.75 for the arm boss;
  - the block pocket and spring cavity are at least 66–72 mm wide at the block [C2 §3].
- **Side jack:** modelled at (134.4, 83.8) design, facing 45°, marked "drill by hand". A 3-axis machine can't drill sideways. Use a **barrel jack** (Switchcraft 151 type): a 12 mm bore with an 18–19 mm spot face, not a #11 on an edge plate, which won't seat on a carved edge [C2 §1]. Measure the jack bought.
- **Wire wells:** the hole from the neck pickup to the bridge pickup can't be drilled straight. Under a flat 19 mm floor, a 1/4" bit has to start at least 14.4° steep to stay under the top, and arrives about 4 mm below the bridge route's floor. So add a hidden well (about 12 mm wide, deeper) inside the bridge pickup route, under the cover, and optionally one in the neck route [C2 §1]. The bridge-pickup-to-cavity hole and the ground hole drill fine by hand.
- **Finish masking:** mask the neck pocket and heel, the cover rebates, the insert holes, the control holes and the jack spot face rather than adding a finish allowance to them [C2 §1]. The depth table carries a "mask" column (1.12).
- **Knob and toggle holes from the top, after the carve:** Strater cut them with a 1/8" flat end mill through the thin roof, after the top finish. He only marked the neck and bridge holes, and said he'd drill them through next time [C1 §1].
- **Wire channels: model them now.** Every documented build drilled its wire routes by hand, and one builder called his long drilled route "incredibly stressful" [C1 §1]. Draw each channel as a body (pickups to cavity, toggle, jack, bridge ground), mark which the machine cuts from above and which are hand-drilled, and check they clear the pickup screws: Strater lost the wood for a pickup screw where his cavity crossed a pickup pocket [B1·3].
- **Today's route sketches are polylines** (many short lines where the corners are), from `s02_blank_layout.py`. Rebuild them as lines and true arcs driven by parameters. Cleaner sketches, cleaner DXF, and corner radii that are actually radii.

### 1.10 The back

- Keep it flat under the control cavity and the spring cavity, so the covers stay flat (decided 12 Dec).
- The back edge round is its own feature, for the after-flip setup.
- No belly or forearm cut is planned. If one comes back, it's a tilted plane or a profile cut [B1 §4], kept clear of the cover areas.

### 1.11 Checks before anything goes to the shop

| Check | Tool | Target |
|---|---|---|
| Smoothness | Zebra, Curvature Map, combs (Josh, GUI) | long gentle stripes; no islands; no comb spikes |
| Reach from above and below | Inspect > Accessibility Analysis from +Z and −Z | every face green from one side, except the side jack (by hand) [B2·20] |
| Undercuts | Draft Analysis | no negative draft on the carve [B2·19] |
| Valleys vs cutters | Minimum Radius Analysis at 6.35, 12.7 and 19.05 mm, and at `r_tool` | shows which concave blends (the scoop, the crease fade, the dome into hardware flats and the shelves beside the neck pocket) each likely ball can finish. Anything flagged at the shop's ball comes out at that ball's radius: accept and sand, or ask for a smaller ball there [B2·21, D1 §3.2] |
| Floors | thickness probes (script) | bridge ≈ 40; under the pocket floor ≥ 24, or ≥ 23.5 if the pocket deepens to 20.5 (fails under 18); armpit edge ≥ 20; side-jack edge ≥ 25; horn roots thick |
| Wood over the cavity | probes + Section Analysis | ≥ `lid_min` everywhere (the shop's call; 3.2 until the shop answers); at the toggle, within the measured switch's panel limit |
| Walls between routes | `measureMinimumDistance` | neck pocket ↔ neck pickup, slot ↔ bridge pickup, cavity ↔ spring cavity |
| Neck-pocket side walls | probes at the pocket's outer edges | the carve falls to Fly-style shelves beside the pocket, leaving walls only about 9–11 mm tall where a Fender has 15.9 all round [C3 §1]. Record it and Josh decides; a check, not a redesign |
| Interference | Inspect > Interference with the hardware dummies | none: the Gotoh at full dive and full pull-up, the arm insert, the block in its pocket and the spring cavity |
| **String-height stack-up** | script: fret plane extended to the saddles (`pocket_d`, `heel_thk`, `pitch`, `fret_h`, the top at the saddles) against the Gotoh dummy's measured saddle range | `sad_min − 0.5 ≤ H_fp ≤ sad_max − h_sad_hi`, where `h_sad_hi` is about 3.5 mm of string height at the bridge for a normal action. Run it before any route is cut [C2 §3] |
| Stud line and intonation | measurement | stud line 641.35 ± 0.2 mm from the nut (647.7 − 6.35), and every saddle's witness point inside the measured travel after compensation [C2 §3] |
| Pickup floors | probes | string-to-floor at each P-90 inside the pickup's adjustment window. Kinman suggests about 34 mm from the low E to the floor, and a Warmoth 19 mm route at Strat height gives about 30–32 [C3 §1, C2 §3] |
| Wire channels | ray from each channel's start | the drill can reach: at least 3 mm of wood above it, and it lands above the target floor [C2 §3] |
| Toggle roof | probe | wood at the toggle ≤ 4.5 mm (target 3.2) [C2 §3] |
| Bridge seat | measurement | flat, with at least 1 mm under the plate's front edge at 12° of dive [C2 §3] |
| Balance | `getPhysicalProperties` centre of mass, with the neck, tuners and hardware as weighted bodies | centre of mass on the bridge side of the upper strap button. C2's estimate is about 200 mm toward the bridge with the button at about fret 12, which is fine; recheck with weighed parts [C2 §1] |
| Slope map | Draft Analysis from +Z, banded at 30° and 45° | shows where a ball-nose parallel pass gets coarse on steep ground, for the conversation with the shop. Less important than the radius check [D1 §3.1] |
| Flip origin | sketch measurement | the origin and both pins sit on the string centreline. The body's bounding-box centre is about 2.3 mm bass-side of it, so "centre of stock" is the wrong zero [C1 §1] |
| Weight | body volume × 0.45 g/cm³ **+ 1.55 kg** | ≤ 6.5 lb (2.95 kg) for the **whole guitar**, so the body alone is ≤ 1.40 kg; drafts were 1.27–1.34 kg. A body-only mass against 2.95 kg would pass almost anything. With a realistic 1.7–2.2 kg for the neck and hardware, the guitar lands about 3.2–3.3 kg (7.1–7.3 lb) [C3 §1] |
| Controls | seat tilt | knobs tilt at most about 8° (3.5 mm across 25 mm) |

### 1.12 Export for the shop

- **What Maestro accepts** (SCM's Maestro CNC user manual, revision 23, 2021) [D2 §1]:
  - **3D:** STEP and IGES. An assembly of solids is split into parts, and **each part is turned so its longest side runs along X and its thinnest along Z**. So the body arrives with its 438 mm length on X, whatever our Fusion frame is. Tell the shop where our origin and flip axis are, in words as well as in the file.
  - **DXF (drawing exchange format):** versions 12–2013, **2D entities only**: lines, arcs, circles, ellipses, points, text, 2D polylines and 2D splines. **3D splines and 3D polylines are dropped.**
  - **Layers:** the advanced syntax is `XLYP<face>T$<technology>$`, with faces 1 (upper) to 6 (lower). Layer order sets machining order, and **depth comes from the shop's named technology, not the layer name**. So the depth table is what the shop keys in. Ask him for his technology names or a sample DXF before naming layers; don't invent a template.
  - Maestro can recognise horizontal holes from a rectangle drawn against the panel edge, if his machine has horizontal boring. Our 45° side jack on a curved edge probably stays by hand.
- **2D files:** DXF per operation, per side, in mm, on Z = 0, from sketches via `createDXFSketchExportOptions`, with construction, points and projected geometry off [B2·8]. Fusion may write degree-5 splines, so check the entity types outside Fusion: they must be planar (2D) entities, and convert them to polylines and arcs if the shop needs that [B2·10]. Maestro can bring curves in unjoined or reversed, and keeps their position relative to the origin [B2·27].
- **3D files:** a STEP solid for the carved body. CAM vendors say to send surfaces or solids as STEP for 3-axis work rather than DXF or STL, and a router job shop refuses STL [D2 §1]. Keep an STL only as a viewing backup, at custom refinement (surface deviation about 0.005–0.01 mm, normal deviation 2–5°, maximum edge 2–5 mm) [B2·5]. STEP is on the Personal licence [B2·2–4].
- **A carve check pack:** a contour map and a set of stations (sections across and along the body, with heights). Professionals check a carve with sections before cutting: PRS builds a complete virtual prototype, and an archtop maker runs X and Y sections to find thickness anomalies. Ask the shop to show Maestro's simulation against the model [D2 §1].
- **A depth table** (PDF): each operation, its side, depth from top of stock, floor height, corner radius, through or blind, and whether to mask it for finish.
- **A "by hand" list:** side-jack bore, wire channels, spring-claw screws, ground hole, strap buttons, pickup screw pilots, neck pilots [C2 §3].
- **Parts gate (Josh has no hardware yet, 13 Dec).** Model from manufacturers' drawings now. Each hardware parameter in 1.3 carries its source: "drawing", "estimate" or "measured". Before the cut files go to the shop, measure the parts that set irreversible cuts and update the parameters:
  1. **The Gotoh:** saddle height range and travel, which set `pocket_d` and `stud_y`; block size and swing; insert diameter.
  2. **The P-90s:** height, which sets `pu_d`.
  3. **The toggle and jack:** thread and bore.
  4. **The pots.**

  If a part can't arrive in time, cut on the safe side:
  - the pocket deep (a too-deep pocket takes a veneer shim; a too-shallow one has to be re-routed);
  - trem routes with the full dive clearance;
  - the toggle relief;
  - the jack and wire channels by hand afterwards.
- **Flip geometry** (the pinned blank and back-cut topic, when Josh takes it up): blank rectangle, flip axis, two pin holes on the axis in the waste, tab marks, and per-side files in each side's own frame [B2 §3-axis]. Strater cut the back first and flipped on dowel pins through the blank into the spoilboard [B1·4].
  - **Every documented flip failure was origin or pin geometry, and each was millimetres:**
    - zeroing on the stock box's centre instead of the neck centreline cost one builder 9.7 mm;
    - pins not on the work origin gave 3.5 mm;
    - mixed origins between setups put a truss-rod slot 2 mm off [C1 §1].
  - Our body is offset, so its bounding-box centre isn't on the strings. **Name one origin on the string centreline in every file**, and put the pins on it.
- **Stock and facing:** 44 mm is the finished thickness, so the blank must arrive thicker and be brought to thickness first. Production thickness-sands on a wide belt and lets wood acclimate at least 30 days in the shop; how is the shop's call [D1 §1]. One builder designed 39.4 mm in 41.3–41.9 mm stock for exactly this; another didn't set the model's height in thicker stock and lost his top laminate [C1 §1]. Tell the shop the back face is Z = 0 and the dome is measured from it.
- **Keep the 3D finish inside the outline.** One builder's parallel finish ran past the body and grooved its sides, and thin wood near his neck joint tore out [C1 §1]. Our dome runs right to the round-over and the tongue under the neck is thin at its edges, so ask the shop how Maestro bounds the pass.
- **How professionals cut it** (all CAM (computer-aided manufacturing) choices are the shop's; these are for the conversation) [D1 §1]:
  - **Finish:** a big ball over the whole top. PRS uses a 38.1 mm ball at about 2.5 mm stepover in an outside-in scallop path, about 6 minutes a top. Thorn uses a 25.4 mm ball, leaving 0.10 mm cusps. Haynes reports about 45 minutes for a carved top.
  - **Hand sanding always follows:** about 1 hour a body at PRS (80 → 150 → 220 → 280 grit); Thorn takes off about 0.38 mm by hand.
  - **Hold-down:** pinned vacuum fixtures, locating on holes drilled in the part itself, often in areas routed away later. No production source mentions outline tabs.
  - **Tolerances:** ±0.025–0.13 mm in wood (Taylor, Gibson, Fender Custom Shop).
  - **Strater's numbers are the hobby end:** a 1/4" flat finish at 1.27 mm up to 25°, tabs 10 × 6.35 mm every 127 mm, about 1.5 h for the front side [C0]. Don't lead with them.
- **Offer locating holes** inside areas that get routed later (the neck-pocket floor, the trem route, the pickup routes), as well as pins in the waste, and offer the neck-pocket centre as a datum, as Thorn uses. They all sit on the string centreline [D1 §3.2].
- **Ball-nose scallops** are tiny: a 1/2" ball at 0.5–1.0 mm stepover leaves 0.005–0.02 mm [B2·34]. So the model's smoothness matters far more than the stepover: a 0.5 mm lump in the model gets machined in faithfully.
- Questions for Wednesday are in B2's last section, C1 §4 and TODO "The shop". The big ones:
  1. Will their Maestro finish a 3D surface on the 3-axis machine? SCM sells the Maestro 3D module for 5-axis machines, but its feature list includes 3-axis surfaces. Three-axis carved tops are normal in professional shops (PRS, Thorn, Caldwell), so the question is the shop's licence, not the machine [D1 §1].
  2. Which finishing ball, and at what stepover? That sets `r_ball` and the radius check.
  3. How do they bound the pass at the edge? Who does the top round-over: the ball, a round-over cutter, or Josh by hand?
  4. What's their minimum wood over a hollow cavity on their hold-down?
  5. How do they hold the part: a fixture with pins in locating holes, tabs, or a continuous border (an archtop maker leaves one about 6 mm thick and 8 mm wide so the vacuum still seals [D2 §1])? What blank thickness do they want?
  6. Their Maestro technology names or a sample DXF, their steep-and-shallow switch angle, and what they hold on a pocket in hardwood [D2 §4].

### 1.13 Body do's and don'ts

**Do**
- Start from parameters and datums; one stage at a time; name everything.
- Use one coarse Form for the dome, sculpted by eye with rows and loops, and checked with Zebra.
- Do the crease, scoop, round-over and routes as numeric features after the split.
- Cut routes down from the flat datum, with corner radii drawn in the sketch.
- Include the floor under the neck.
- Check reach, radii, floors, weight and interference before exporting.

**Don't**
- Don't fit a cage to scan or height-map data, and don't add points to chase a shape.
- Don't make a T-spline crease, a T-spline loft for contours, or a dense contour stack.
- Don't measure pocket depth from the carve.
- Don't let the surface fold or face down, or rise above 44 mm.
- Don't make a valley tighter than the ball nose.
- Don't fillet before the shape is settled, or route before the round-over.

---

## Part 2: the neck

Josh builds the neck himself, after the body, to fit the pocket. This part sets up the model so the CNC (computer numerical control) can cut the precise bits.

### 2.1 Structure

One design, two components: Body and Neck, driven by one parameter table [B3 §2.2]. The Neck holds: the shaft (one piece of maple: shaft, heel and headstock), the fretboard (the bought board), frets (crown bodies, for clearance checks only), the truss rod (a body used as the channel tool), tuner posts at real heights (for break angles), and screws and ferrules (for clash checks).

Neck origin: x along the centreline, x = 0 at the fret-side face of the nut slot, z = 0 on the glue plane between board and neck [B3 §2.2]. In body terms, y = 0 is the theoretical scale point, 647.7 mm from the nut; the Gotoh's studs sit at y = −6.35 and the saddles move back from there to compensate [C2 §3].

### 2.2 Parameters (start values)

| Parameter | Start | Note |
|---|---|---|
| `scale` | 647.7 mm | 25.5" |
| `fN` | `scale - scale / 2 ^ (N / 12)` | Fusion expression; arguments are separated by `;`, never commas [B3·11]. A short script writes all 22 |
| `f12` / `f22` | 323.85 / 465.95 mm | |
| `fb_end` | 472 mm | between slots 22 and 23. In body terms y ≈ −175.7, about 17 mm clear of the neck pickup route |
| `nut_w` | 42 or 43 mm | open |
| `fb_end_w` | about 55 mm | same edge margin as the nut (assumes 10.5 mm saddle spacing; check the 510TS-FE1) |
| `heel_w` | 56 mm | fixed by the pocket |
| `fb_thk` | 5.95 mm | StewMac board; measure the real one |
| `fb_r_nut` / `fb_r_end` | 241.3 / 241.3 mm | 9.5"; different values make a compound (cone) |
| `d1` / `d12` | 21.0 / 22.4–22.9 mm | depth with the board, without frets: a C between Modern C and '60s C [B3 §3] |
| `rho1` / `rho12` / `rho_heel` | 0.45 | conic shape of each back-profile station |
| `hs_thk` | 13.7 mm | Fender flat headstock 0.540" [B3·15]; check the tuners' maximum |
| `hs_drop` | 0–3 mm | headstock face below the glue plane (break angle) |
| `tr_w` / `tr_d` / `tr_len` | 6.35 / 9.53 / 457 mm | StewMac Hot Rod Low-profile 18"; set from the rod bought [B3·41] |
| `tr_adj_w` / `tr_adj_len` | 9.53 / 54 mm | adjuster pocket at the headstock [B3·41] |
| `pitch` | 1° | on the heel |
| `pilot_d` / `clear_d` | 3.6 / 4.8 mm | roasted maple pilot (one size up from 3.2); body clearance [B3·47, B3·49] |
| `tuner_d` | 10 mm | most locking tuners; Gotoh SD91 H.A.P.-M is 8.8 mm [B3 §5.3] |
| `pin_d` | 6.35 mm | 1/4" registration dowels |

### 2.3 Steps

1. **Plan sketch (glue plane):** centreline, nut line, fret lines from the parameters, board edges from ±`nut_w`/2 to ±`fb_end_w`/2, the heel (56 mm wide, 6.35 mm end radius, its end on the NiteFly arc) and the headstock outline. Claude scripts it.
2. **Side sketch:** the back's centreline depth line (−(`d1` − `fb_thk`) at fret 1, −(`d12` − `fb_thk`) at fret 12), the heel, and the headstock face and back. This becomes the centre rail.
3. **Station planes** at fret 1, fret 12 and the heel start, plus one just behind the nut.
4. **Profiles:** at each station, a short vertical side under the board edge, then a **conic curve** to the centre-bottom point, tangent vertical at the shoulder and horizontal at the bottom, with rho as the one shape number. Mirror it, or draw both halves for an asymmetric neck [B3 §3.2, B3·9, B3·10].
   - C: rho about 0.41–0.45 (0.414 is a true quarter-ellipse)
   - D: 0.5–0.6
   - U: 0.6–0.7
   - V: release the bottom tangent and set an angle
5. **Loft** the stations with the centre rail and both board-edge rails. "Rail doesn't intersect the profile" means Project/Intersect the rail into each profile sketch; "rail isn't smooth" means the rail needs tangent constraints [B3·5, B3·6, B3·8]. Josh drives the loft and transitions in the GUI (graphical user interface) with coaching; they're easier to see than to script [B3 §2.4].
6. **Headstock:** extrude the outline `hs_thk` from the face, and join it to the shaft with a short loft (tangent, G1). No volute is needed on a flat one-piece head [B3·32]. **The headstock design is Josh's own, not Parker's or Fender's.**
7. **Heel:** extrude to the heel thickness. Blend the carved back into it along the body floor's arc.
8. **Pitch:** a plane at 1° through the heel's body-end bottom edge; Split Body and remove the wedge. The heel stays thickest at its body end. Over our ~72 mm heel that's about 1.3 mm [B3 §2.4].
9. **Truss-rod channel:** a straight rectangle on the glue plane, cut `tr_d` deep, with the adjuster pocket open onto the headstock face [B3 §6].
10. **Fretboard component:** extrude 5.95 mm, cut the radius (a cylinder, or a cone for a compound), the nut slot (3.18 mm) and the side dots.
11. **Holes:** tuners, screw pilots (marked "drill through the body"), registration pins in the waste.
12. **Checks:** Section Analysis at each station against printed templates; Interference between screws, the rod and the neck; string height over the last frets; the break angle at each tuner.

### 2.4 Numbers that matter

- **Profiles, depth with the board** [B3 §3.1]:
  - Fender Modern C: 20.8 / 22.1 mm at frets 1 / 12
  - '60s C: 20.8 / 22.9
  - '57 soft V: 21.6 / 25.1
  - '52 U: 25.1 / 25.1
  - Warmoth Standard Thin: 20.3 / 21.6
  Published depths vary by sample, so print templates and feel them [B3·17].
- **Fretboard:** StewMac's pre-slotted Fender-scale boards come in 9.5", 12" and compound 10"→13"→14.5", all 5.95 mm thick, 60.3 mm wide before tapering, slotted 0.58 mm for 24 frets, with a 3.18 mm nut slot. **No 7.25" board was found.** "Match the Jazzmaster" at 7.25" means re-radiusing a 9.5" board by hand. That takes about 0.3–0.5 mm off the edges, and the edge slots get that much shallower [B3·19–21, B3 §4.3]. Model the bought board as the datum: its real slots win over the model.
- **Frets:** jumbo stainless about 2.79 × 1.45 mm crown, sized for 0.58 mm slots [B3·22, B3·26]. Tang depth isn't confirmed, so check slot depth against the wire bought.
- **Break angle on a flat headstock:** aim for about 5° or more on every string, rising evenly [B3·34, B3·35]. With a vibrato, string trees add friction, so get it from:
  1. the tuner layout (posts for the high strings nearest the nut);
  2. staggered or height-adjustable locking posts (for example Gotoh H.A.P.-M at 16.5–21.5 mm);
  3. dropping the headstock face (`hs_drop`).
  B3's angle table uses assumed string-hole heights, so read the real tuner drawing first [B3 §5.2].
- **Truss rod:** StewMac Hot Rod Low-profile needs a 6.35 × 9.53 mm straight channel; common 6 × 9 mm rods need a true 6 mm channel [B3·41, B3·43].
- **Heel and screws:** the neck should drop into the pocket or be a little snug [B3·46]. Pilot 3.6 mm in roasted maple, 4.8 mm clearance in the body; drill the neck **through the body** with the neck clamped in the pocket [B3·46–49]. Our front treble screw sits 8.8 mm off the centreline: a 3.6 mm pilot there clears a 6.35 mm channel by about 3.8 mm. That works, but run an Interference check between the screws and the rod body.

### 2.5 CNC for the neck (3-axis)

- **Two pins on the neck centreline,** in waste beyond the headstock tip and beyond the heel end. The centreline is then the flip axis. Pins or an origin off the axis are the usual cause of a side-to-side offset, and the documented errors are 2–10 mm, not tenths. Round one's "0.2–0.5 mm" figure isn't in its sources [C1 §1, §4]. One neck builder's truss-rod slot landed 2 mm off centre from mixed origins between the two setups [C1·6].
- **Glue face up first:** face it flat, drill the pins through into the spoilboard, cut the truss-rod channel and adjuster pocket, the tuner holes and the outline. **Then flip:** the headstock back, the 1° heel face and, optionally, the back carve with a ball nose, before the board goes on [B3 §8.2].
- **What DXF can't carry:** the back carve and the 1° heel face are 3D. They need STEP, a 1° wedge fixture, or hand work [B3 §8].
- **What the CNC should do (Josh's plan):** heel, truss-rod channel, headstock outline and tuner holes; the back only if the shop day allows. The bought board's slots and the hand-drilled screw holes take up any registration error.

### 2.6 Open decisions for the neck (Josh's)

Each with its trade-off; details in B3 §9:
1. Radius: 9.5" as bought; 7.25" re-radiused by hand ("match the Jazzmaster"; shallower edge slots, harder bends with jumbo frets); or compound.
2. Fretboard wood: maple or ebony.
3. Nut width: 42 or 43 mm.
4. Profile and depths.
5. Break-angle strategy and tuner model (staggered vs height-adjustable posts; `hs_drop`).
6. Truss-rod model.
7. How much the CNC does.
8. Pocket clearance.

---

## Part 3: our build plan, checked against the research

The plan from 12 Dec, step by step, and what changes. Logged in `TODO.md`.

| Step (12 Dec plan) | Verdict | Change |
|---|---|---|
| — | **New step 0** | Josh saves the design first (it's "Untitled", never saved). Then run the first-session tests on a scratch sketch: undo steps per script, rollback, read-only limits, DXF splines (`fusion-claude-mcp.md` section 12). |
| 1. Clear the draft 11 carve; keep outline, blank, layout sketches | **Changed** | Rebuild rather than clear. The current model has no floor under the neck, everything sits in the root component, the blank is "Extrude1", there are no parameters, and the route sketches are polylines. It's all scripted, so rebuild in the saved document in timeline order (1.2): parameters, datums, components, outline + floor, then the parametric route sketches. The current Untitled design stays as a reference until the new one matches; Josh decides whether to keep it. |
| 2. Named user parameters | **Keep, moved first** | Parameters come before any geometry, so every feature references them (1.3). |
| 3. Coarse Form dome (~6×9), Claude sets up the cage, Josh shapes | **Keep, refined** | 6 × 8 faces (or Strater's 8 × 8) on a ~360 × 490 mm plane, all quads, symmetry off; grow by whole loops only, cap ~8 × 10. Start heights from draft 11's edge-height numbers and flat hardware rows, not a fitted map. No T-spline crease. Repair Body → Make Uniform (re-check, it moves the shape) → Finish Form. Zebra after every few moves (1.5). |
| 4. Bass crease/scoop as a numeric bevel swept along the crease sketch | **Keep, refined** | A sweep (or a 3–5 section loft on the crease rail) as a tool body. It crosses the dome at a clear angle, runs off past the outline at the horn and above the dome at the fade. Combine-cut, then a variable-radius fillet fades the ends. Concave scoop radius at least the ball radius (1.7). |
| 5. Round-over, routes, back; STEP export and our checks | **Split and reordered** | Top round-over (variable, one feature per radius) **before** the routes. Routes sketched on the flat top datum, cut down by distance, corner radii drawn in the sketch. Back routes from Z 0 with flat ceilings, wood over the cavity checked at each pot. Back edge round as its own feature. Hardware dummies for interference (1.8–1.10). |
| 6. (was part of 5) Checks and export | **Expanded** | Add Accessibility (±Z), Draft and Minimum Radius analyses to our thickness, weight and strength checks. Export DXF per operation and side (check splines), STEP + STL, and a depth table (1.11–1.12). |
| Neck | **Later, same design** | The Neck component goes into the same design, sharing parameters, so the pocket projects the heel (Part 2). |
| — (new, round two) | **Decide before the rebuild** | (1) The string-height stack-up: with the 1° pitch, the 15.9 mm pocket puts the strings 3–5 mm higher than the Gotoh reaches. Deepen the pocket to about 19.5–20.5 mm, thin the heel, or reduce the pitch; measure the Gotoh first [C2, C3]. (2) The trem routes: reset every one from Gotoh's drawing and place them from the stud line at y −6.35. The open design's sketches use generic Fender sizes, as `hardware.py` and the editor's own `clashes.json` (`g_block_vs_pocket` 64 vs 57, `g_block_past_slot` 4.4) already showed [C2, C3]. (3) Weight: the 6.5 lb target is the whole guitar [C3]. |
| — (new, round two) | **Add to the model** | Toggle relief from the back; wire wells under the pickup covers; a barrel-jack bore for the side jack; a mask column and a by-hand list in the depth table; one named origin on the string centreline for the flip [C1, C2]. |

---

## Key sources

Full lists, with access notes, are in the research files.

- Jeff Strater / CNC Router Parts, "Parametric Electric Guitar (Customize & Make your own!)", Thingiverse thing:1465741, 2016. https://www.thingiverse.com/thing:1465741 [B1·1]
- "Designing a 3D Sculpted Guitar using Fusion 360" (Jeff Strater), YouTube, 2016. https://www.youtube.com/watch?v=TrLUaoIe48A [B1·3]
- "Creating CNC G-Code for the 3D Sculpted Guitar using Fusion 360", YouTube, 2016. https://www.youtube.com/watch?v=-t9ByUkrreI [B1·4]
- Autodesk forum, "Beginner question, arch top guitar model" (read via search excerpts). https://forums.autodesk.com/t5/fusion-design-validate-document/beginner-question-arch-top-guitar-model/td-p/5564290 [B1·6]
- Paul Munford, "Fillet Best Practices", Autodesk Fusion blog, 2023. https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-fillet-best-practices/ [B1·7]
- Paul Munford, "Loft vs. Patch", Autodesk Fusion blog, 2023. https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-loft-vs-patch/ [B1·8]
- Autodesk Help, "T-Spline utilities". https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/FRM-UTILITIES.htm [B1·9]
- Autodesk Help, "Zebra Analysis". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm [B1·11]
- Autodesk Help, "Fillet reference". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-FILLET.htm [B1·15]
- Autodesk Help, "Extrude reference". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-EXTRUDE.htm [B2·12]
- Autodesk Help, "Evaluate the accessibility". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-ACCESSIBILITY-ANALYSIS.htm [B2·20]
- Autodesk Help, "Analyze minimum tool radius". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MINIMUM-RADIUS-ANALYSIS.htm [B2·21]
- Autodesk Fusion API, "DXFSketchExportOptions". https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_DXFSketchExportOptions.htm [B2·8]
- UQ Innovate, "Maestro CAM Part 1 – Getting Started" (public handout). https://makerspace.uq.edu.au/files/2136/TU-036-A%20Maestro%20CAM%20part%201%20-%20Getting%20Started.pdf [B2·27]
- SCM, "maestro lab". https://scmgroup.com/en/scmwood/landing-wood/maestro-lab [B2·25]
- MecSoft RhinoCAM help, "Flip Machining, Wood". https://mecsoftcorp.github.io/RhinoCAM-2026/WebHelp/flip-machining-wood.html [B2·30]
- Modern Machine Shop, "Basic Math For Ballnose Tools". https://mmsonline.com/articles/basic-math-for-ballnose-tools [B2·34]
- The Wood Database, "Red Alder". https://www.wood-database.com/red-alder/ [B2·23]
- BradAndersonJr, GuitarEngine (Fusion fretboard add-in). https://github.com/BradAndersonJr/GuitarEngine [B3·1]
- Autodesk Help, "Create conic curves in sketches". https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-CONIC-CURVE.htm [B3·9]
- Autodesk Help, "Parameters reference". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-76272551-3275-46C4-AE4D-10D58B408C20.htm [B3·11]
- StewMac, slotted Fender fingerboards (compound radius). https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-compound-radius [B3·19]
- StewMac, "Truss rod channel for Hot Rod Low Profile truss rods". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-truss-rod-installation-and-repair/truss-rod-channel-for-hot-rod-low-profile-truss-rods/ [B3·41]
- StewMac, "How to install a Fender-style (bolt-on) neck". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/how-to-install-a-fender-style-bolt-on-neck [B3·46]
- Jol Dantzig, "Pros & cons of pitched vs. straight headstocks", Premier Guitar, 2021. https://www.premierguitar.com/gear/pros-cons-of-pitched-vs-straight-headstocks [B3·32]
- Gerry Hayes, "String break-angle at nut: a primer", 2017. https://hazeguitars.com/blog/string-break-angle-at-nut-a-primer [B3·33]
- R. M. Mottola, "Conical fretboards". https://www.liutaiomottola.com/myth/conical.htm [B3·28]

Round two (13 Dec):
- Jeff Strater and Nathan Skalsky, "3D_Sculpted_Guitar_Solid_Body_v2.f3d" and ".iges", Thingiverse thing:1465741 (CC BY-SA), downloaded 13 Dec and read as text (T-spline cage, CAM settings). [C0]
- "Making a 3D Sculpted Guitar using the Benchtop PRO CNC Machine" (Part III, Strater and Skalsky), YouTube, 2016. https://www.youtube.com/watch?v=DNav8UiiqUY [C1·1]
- KozyWhiskey, "CNC Guitar Using Fusion 360 and a Shapeoko XL", Instructables, 2020. https://www.instructables.com/CNC-Guitar-Using-Fusion-360-and-a-Shapeoko-XL/ [C1·2]
- "Help me figure out why I can't flip my guitar and it stay straight", Autodesk Fusion forum, 2022. https://forums.autodesk.com/t5/fusion-design-validate-document/help-me-figure-out-why-i-can-t-flip-my-guitar-and-it-stay/m-p/11139442 [C1·7]
- "Two Sided Guitar Neck manufacturing", Autodesk Fusion Manufacture forum, 2022. https://forums.autodesk.com/t5/fusion-manufacture-forum/two-sided-guitar-neck-manufacturing/m-p/11021128 [C1·6]
- "Rotation error when flipping stock", Carbide 3D Community, 2019. https://community.carbide3d.com/t/rotation-error-when-flipping-stock/15236 [C1·10]
- "PRS CNC body carving", Official Luthiers Forum, 2010. https://www.luthiersforum.com/forum/viewtopic.php?p=365960 [C1·13]
- Gotoh, 510TS-FE1 dimension drawing. https://g-gotoh.com/images/pdf/510TS-FE1-Dim.pdf (read in `runs/2026-10-25-offset-fly/drawings/research/gotoh-p90-controls.md`) [C3 L5]
- Unofficial Warmoth forum, "Kinman P90 in Warmoth Jazzmaster". https://unofficialwarmoth.com/threads/kinman-p90-in-warmoth-jazzmaster.24014/ [C3·9]
- Unofficial Warmoth forum, "Possible to build a sub 6lb strat with a good trem?". https://unofficialwarmoth.com/threads/possible-to-build-a-sub-6lb-strat-with-a-good-trem.14490/ [C3·11]
- StewMac, "Router Template Set for Traditional Strat Tremolo", instruction sheet i-2270 (pivot line 25-1/4" from the nut for a 25.5" scale). https://www.stewmac.com/globalassets/video-and-ideas/online-resources/routing-and-templates/tremolo-routing-template-instructions/routing-template-set-for-traditional-strat-tremolo [C2·1]
- Luthiers Forum, "all strings almost touching the frets", 2018 (the fret plane against bridge height). https://www.luthiersforum.com/forum/viewtopic.php?p=669410 [C2·3]
- StewMac, mini toggle switches (thread length). https://www.stewmac.com/electronics/amps/mini-toggle-switches-spdt [C2·15]

Round three (13 Dec), professional practice:
- PRS Guitars, "An Inside Look at PRS Body Sanding", PRS blog, 2016. https://prsguitars.com/blog/post/behind_the_scenes_prs_body_sanding [D1·1]
- "Gibson Guitars - How Today's Guitar Legends Are Made", Woodworking Network, 2011. https://www.woodworkingnetwork.com/magazine/gibson-guitars-how-todays-guitar-legends-are-made [D1·4]
- Derek Korn, "CNC Machining Fuels Guitar Innovations" (Ron Thorn), Modern Machine Shop, 2006. https://www.mmsonline.com/articles/cnc-machining-fuels-guitar-innovations [D1·5]
- "Machining beautiful music" (Taylor Guitars), American Machinist, 2005. https://www.americanmachinist.com/features/machining-beautiful-music [D1·6]
- Haas Automation UK, Fender Custom Shop VF-4 story. https://www.haas.co.uk/?p=808 [D1·7]
- The Music Zoo, "Factory Tour: Ernie Ball Music Man, Part 1", 2014. https://themusiczoo.com/blogs/news/factory-tour-ernie-ball-music-man-part-1 [D1·9]
- SCM, "Maestro CNC User manual", rev. 23, 2021, public copy on SlideShare. https://www.slideshare.net/slideshow/maestro-editor-manual-cnc-description/269050876 [D2·15]
- "Primary surfacing (NURBS) questions (archtop guitar top)", McNeel Discourse (Rhino), 2022–2023. https://discourse.mcneel.com/t/primary-surfacing-nurbs-questions-archtop-guitar-top/150508 [D2·5, D2·6]
- "Paul Reed Smith (PRS) Guitars: Commitment to Innovation", SOLIDWORKS blog, 2014. https://blogs.solidworks.com/products/solidworks/paul-reed-smith-prs-guitars-commitment-to-innovation [D2·1]
- MecSoft, "Best Practices in 3 Axis Machining" (e-book), 2017, downloaded to `research/downloads/D2/`. https://mecsoft.com/wp-content/uploads/2017/11/MecSoft-Ebook-Best-Practices-in-3-Axis-Machining.pdf [D2·18]
