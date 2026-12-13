# B1: Carved and contoured guitar bodies in Fusion

Researcher slice B1. Written 2026-12-12. Citations are [n], listed under Sources at the end.

How the sources were read: Autodesk forum threads older than about 2019 are now archived. They redirect to the forum index and also block the fetch tool, so the forum threads marked "(snippet)" were read only through search-engine summaries of those pages, not in full. The Thingiverse page, the two Jeff Strater/CNC Router Parts YouTube transcripts, the Autodesk blog posts and the Fusion help pages were read in full. Anything not backed by a source is marked UNVERIFIED (my own judgement or general knowledge).

---

## 1. Key findings (do's and don'ts)

Acronyms in this section: CAD (computer-aided design), CAM (computer-aided manufacturing), CNC (computer numerical control), BRep (boundary representation, Fusion's normal solid/surface type), G1/G2 (tangent / curvature continuity).

**The best match to our plan is Jeff Strater's own guitar.** Jeff Strater was a Fusion modelling architect at Autodesk. His sculpted guitar, built with CNC Router Parts, used the same flow we have chosen: outline splines, then Extrude (1.75 in, about 44.5 mm, almost exactly our 44 mm), then a Form (T-spline) surface that "starts out as a flat plane" and is shaped by push/pull, then Split Body with that surface, then Remove the top half, then the routes [3]. He described the result as fully parametric: edit the outline sketch or the Form feature and everything recomputes, including the CNC toolpaths [3][5 snippet].

**Do**
- Build the dome as a coarse T-spline started from a plane that is bigger than the outline, then Split Body. This is the standard Fusion route, and it is the one Autodesk's own developer used [3]. Forum users also describe putting the Form on a plane larger than the body [6 snippet].
- Shape flat seats for the bridge and pickups into the carve surface on purpose. Strater says these parts need "a fairly flat area" and that he went back to the Form to make one [3].
- Put edge-consuming features (fillets, chamfers) late in the timeline. Make them as separate features, big radius before small, concave before convex [7].
- Check the surface with Zebra (G0, G1 and G2 show as broken, kinked or smooth stripes), Curvature Map (Gaussian) and Curvature Comb on section curves [11][12][13].
- If a T-spline won't convert or fillet, run Utilities → Repair Body first (it fixes "Error T" and "Error Star" conditions), then Make Uniform. Make Uniform relaxes the surface, so it changes the shape [9][10][18 snippet].
- Do the back of the body first, then flip on dowel pins. Strater's CAM drilled 6 registration holes through the top, the bottom and the spoilboard [4]. Once the top is carved there is no flat face left to clamp [28 snippet].

**Don't**
- Don't use a dense cage. Every extra control point is a place for a lump, and our 352-point fit proved it. A forum warning from loft users says the same: too many spline points plus too many rails gives an uneven surface [6 snippet]. (No source gives a face count for T-splines. The cage size in section 8 is my judgement, UNVERIFIED.)
- Don't use a T-spline loft for a contour-line top. An Autodesk staff member advised a Patch (surface) loft instead, unless you plan heavy reshaping later [6 snippet].
- Don't leave T-points or star points in the dome. Star points are only G1 even in "Better Display" mode, and G0 in "Better Performance" [9]. Bad topology is the usual reason a T-spline won't convert to BRep [10][18 snippet].
- Don't design a valley tighter than the ball-nose radius. A 3-axis ball nose cannot cut a concave radius smaller than its own radius (geometry, UNVERIFIED as a citation). A convex sharp crease is fine.
- Don't let any surface face downward. Anything past vertical is an undercut from the top. The bottom half of a rolled edge belongs to the back-side setup (general CAM knowledge, UNVERIFIED).

---

## 2. Methods compared

Acronyms in this section: BRep (boundary representation), G1/G2 (tangent / curvature continuity), CNC (computer numerical control).

| Method | Typical steps in Fusion | Strengths | Weaknesses | Beginner mistakes | Fit for a coarse, smooth Fly dome with one sharp crease |
|---|---|---|---|---|---|
| **(a) T-spline Form from a plane or box** | Create Form, then Plane (bigger than the outline) at the right height; Edit Form (push/pull in Box display); optionally Crease; Repair Body / Make Uniform; Finish Form (converts to a surface body); Split Body; Remove top [3][9] | Smooth by construction (bicubic) except at star points; few handles; edit later and the model recomputes [3][9] | Hard to hit exact heights by eye; conversion errors from bad topology; Make Uniform changes the shape [9][10] | Too many faces; pulling single points (dimples); symmetry left on for an asymmetric body; T-points and stars; surface not covering the whole outline, so Split fails (UNVERIFIED, general) | **Best for the dome.** Autodesk's own guitar uses it [3]. Do the crease as a BRep feature after the split (see 4), not as a T-spline crease. |
| **(b) "Topographic" contour lines, then Loft/Patch** | Sketch closed contour splines at set heights (one builder used a 5 mm perimeter and about 1.75 mm per contour step); Patch-loft between them, adding rail sketches where it misbehaves; Boundary Fill or Stitch to make a solid [6 snippet][8] | Numeric heights; matches the luthier's contour-map habit (Les Paul / archtop style) [6 snippet] | Loft is "fussy": rails must exactly touch the profiles; gaps between lofts; extra splines make it uneven [6 snippet]. Loft splits more-than-4-sided areas into 4-sided patches, so visible seams appear [8] | Rails not touching profiles; picking a rail as a profile ("Convert to rails" fixes it); not all sketch curves selected, so gaps [6 snippet] | Medium. Good for an archtop. For a free-form dome, the interpolation between rings is where lumps come from (the same failure as our height fields). |
| **(c) Cross-section sketches + rails (loft with rails, sweep)** | Sketch section profiles on planes normal to a path; Loft with the path or crease line as a rail or centreline, or Sweep a profile along a path; use the result as a cutting tool (Split, or Combine-cut) [8][3] | Every section is numeric; ideal for a bevel or scoop along a line. Strater used a sweep along a path for the control-cover shelf [3] | Same loft fussiness as (b); fading to zero needs either a profile that shrinks to a point or a tool surface that leaves the body (UNVERIFIED) | Profiles not perpendicular to the path; rails that don't pierce every profile [6 snippet] | **Best for the bass crease/scoop.** |
| **(d) Offset / fillet / chamfer only** | Extrude the outline; large (variable) fillet on the top edge, chamfer plus fillet for an arm bevel; angled construction plane plus Split or extrude-cut for Strat-style contours [19 snippet][20 snippet][7] | Fully numeric, robust, BRep-native; easiest to edit and to drive through the API | Can't make a free dome; big fillets fail where the radius approaches local thickness or a tight horn curve [7]; a forearm contour that wraps over the top edge may need a separate subtract body [21] | One fillet feature holding many radii (hard to debug); filleting near-tangent edges [7] | **Best for the round-over and the arm bevel**, not the dome. |

### (a) T-spline Form: detail
- Strater's steps, in order: Create Form; a flat plane; push/pull "to make it flatter, more or less sculpted"; Finish Form (Fusion leaves a surface body); Split Body (target the extruded body, tool the surface); Remove Body for the top half [3].
- To restyle it later he edits the Form feature: "typical T-spline push/pulling and everything computes from there." He also hit a problem live: "maybe did a little bit too much push pulling" [3]. Lesson: large pulls can break the downstream features, so make small moves and recheck the Split.
- Utilities [9]:
  - **Display Mode**: Box shows the control cage; Control Frame; Smooth.
  - **Repair Body**: fixes Error T and Error Star conditions. Click to swap star and T-junction, or use Autorepair.
  - **Make Uniform**: evens out star angles, face sizes and knot intervals, and can turn T-points into stars. It relaxes the surface, so it will move the shape.
  - **Convert**: BRep ↔ T-spline, and quad mesh to T-spline.
  - **Better Display vs Better Performance**: G1 vs G0 at star points.
- Conversion errors: the bad faces are highlighted and listed. In a parametric (history) design the conversion happens on Finish Form [10]. One user found that Make Uniform did nothing for artifacts and had to rebuild the cage [17 snippet]. Others fixed failures by turning T-points into stars with Repair Body [18 snippet].
- Fillets on converted T-spline bodies: an Autodesk engineer noted there are rarely planar faces in a T-spline body unless you crease it, and that edge curvature affects whether a fillet works [16 snippet]. This argues for splitting the T-spline surface off and filleting the BRep edges it leaves, rather than filleting the T-spline itself.

### (b) Contour lines: detail
- The long Autodesk thread "Beginner question, arch top guitar model" settles on a contour/topographic map, plus profile and rail sketches where needed, with a patch loft between contour loops. Boundary Fill made the body solid. Trimming the neck and pickup areas last, and patching after each trim, worked best [6 snippet].
- Paul Munford (Autodesk) on how the tools behave: Loft fits a 4-sided surface to its inputs and goes directly from profile to profile "without dips". Patch trims a 4-sided surface to its boundary, can set curvature continuity on its edges, and has a gap Tolerance [8].

### (c) Sections and rails: detail
- Strater's control-cover shelf: a work plane on the cavity's outline path, a small profile sketch (a little more than 1/8 in deep), then "sweep a cut around" [3]. This is the same mechanic as a bevel swept along a crease line.

### (d) Offset, fillet, chamfer: detail
- Strat-style arm contour in Fusion: an angled construction plane plus an associative 3-point arc, so changing the angle or end points reshapes the cut [19 snippet].
- Belly cut: extrude a profile, angle a plane so the cut passes through both faces [20 snippet].
- Strater's control cavity is a neat offset trick: offset the top surface down by 3/16 in (about 4.8 mm), patch/stitch it into a closed body, split a cavity body with it and subtract. The result is a cavity whose roof keeps a constant thickness under the carved top [3].

---

## 3. Jeff Strater's model

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), CC BY-SA (Creative Commons Attribution-ShareAlike licence), PU (pickup), WCS (work coordinate system).

**Where it lives**
- Thingiverse thing:1465741, "Parametric Electric Guitar (Customize & Make your own!)", posted by CNCRouterParts on 2016-04-06. Still marked "Work in Progress". Licence CC BY-SA, 3 files [1].
- It is a collaboration between Jeff Strater (Autodesk) and Nathan Skalsky (CNC Router Parts), machined on a CNC Router Parts Benchtop PRO. They tried ash, maple, basswood and Douglas fir, and chose the fir [1].
- The posted file is a "V2". It differs from the videos, with changes to bridge distance and neck depth. You are told to check a 25.5 in scale and the neck/saddle heights against your own parts [1].
- Four videos [1]:
  1. Part I short: customising
  2. Part I extended: "Designing a 3D Sculpted Guitar using Fusion 360", 28 min, 2016-04-06 [3]
  3. Part II: CAM [4]
  4. Part III: machining
- An Autodesk forum thread ("Guitar design and manufacture using Fusion 360 and CNC") links the Thingiverse page and the Autodesk gallery. In it Strater says the model "can withstand customization of the outside shape, the carved top shape, etc." and warns the file is a mess [5 snippet]. The thread is archived, so I could not read it in full.

**Structure, from the design video transcript [3]**
1. Reference: Insert Canvas images of a Telecaster (body and neck separately), sized with Calibrate. A centreline sketch, other reference lines, and early work planes are used as anchors for later features.
2. Outline: a sketch made of a series of splines (a smaller, double-cut Tele-length body), then Extrude 1.75 in.
3. Carve: a Form feature started from a flat plane, then push/pull. It keeps "a fairly flat area" for the bridge and pickups. Finish Form gives a surface body; Split Body; Remove top.
4. Neck pocket: a sketch projected from the outline, on the top work plane. Widths about 1.125 in and 1.0675 in (the pocket tapers). Depth found by trial with the real neck.
5. Scale-length reference sketch (25.5 in) for bridge placement. A "pickup rings" sketch modelled on the mounting rings, so screw holes stay in wood. Pocket depth is a user parameter, `pickup_pocket_depth` = 1.25 in. The comments confirm it can be changed in Modify → Change Parameters [2].
6. Neck-plate holes from a quick model of the Fender plate.
7. Control holes sketched on the back face and cut through. Control cavity: an Offset of the top surface at 3/16 in, patches and stitches to close it, a separate body split by that surface, then subtracted. Result: a constant roof thickness under the carve. Cover shelf: a sweep cut along the cavity path.
8. Wiring: the solid body has no CNC-made channels. He drilled a long 1/4 in hole by hand. A version where the cavity crossed the pickup pocket left too little wood for the pickup screw.
9. Validation: simple models of the bridge (a top-loader, so no string-through holes), switch and pots, to check fit and clearance.
10. Customising: drag the outline splines (stay clear of the neck, pickup and control areas); edit the Form for more sculpt "where your arm rests"; suppress features for fewer pickups or controls.

**CAM, from the Part II transcript [4]**
- Back setup first: face, pocket, spot-drill marks, then a 3D "spiral" finish so the cavity floor is smooth. One 1/4 in flat end mill for almost everything, to avoid tool changes.
- Front setup:
  1. Adaptive clearing, leaving stock
  2. "Horizontal" for a flat neck-mating surface
  3. Parallel finish on the top, with Avoid/Touch surfaces set so it skips the pickup-pocket floors and the neck pocket
  4. 2D pockets in multiple 1/4 in depths
  5. 2D contour of the outline with tabs
- Front side about 1.5 h.
- Workholding: 6 holes through the top, the bottom and the spoilboard; dowel pins to align and flip.

**What to borrow**
1. The feature order (outline → extrude → Form surface → Split → remove → routes). It is proven on the same thickness as ours.
2. Named user parameters for depths: pocket depths, roof thickness and neck-pocket depth.
3. Flat pads in the carve for the hardware.
4. The offset-surface trick for a cavity under the carved top with constant top thickness. Our treble-side controls need a roof thin enough for pot bushings (Strater used 3/16 in).
5. Avoid/Touch surfaces so the 3D finish doesn't re-cut pocket floors.
6. A "horizontal" operation for the neck seat.
7. Dowel-pin flip registration.

**What not to copy**
- The forum post itself calls the file messy [5 snippet].
- One commenter notes the neck pocket and bridge were placed before the neck was designed [2].
- One user found the controls laid out for a left-hander and had to mirror them. CNCRouterParts replied that the guitar is a right-hander [2]. Check before reusing.

**Open:** downloading the .f3d file to inspect its parameter table needs Josh's OK. It is CC BY-SA, so derivatives must keep the same licence if shared.

---

## 4. Contours as numeric features (with numbers)

Acronyms in this section: BRep (boundary representation), API (application programming interface).

**Fusion methods seen in sources**
- **Angled construction plane plus split, or extrude-cut.** The classic Strat arm contour or belly cut. Tie the plane angle and an associative 3-point arc to parameters, and the cut reshapes when they change [19 snippet][20 snippet].
- **Separate tool body, then subtract.** Needed when the forearm contour wraps over the top edge, where a simple sketch subtract fails [21]. Strater uses the same idea for his cavity [3].
- **Sweep cut along a path.** Strater's shelf [3]. This maps directly onto our crease line: straight 50 mm at 44°, an R40 arc, straight at 112°.
- **Loft cut between section profiles, with the crease as a rail.** Loft goes straight from profile to profile without dips [8]. Rails must exactly touch every profile [6 snippet].
- **Variable-radius fillet.** Several radius values at chosen points along one edge, with G1 or G2 continuity and a tangency weight of 0.1 to 2.0 [15].
- **Form (T-spline) for the arm area.** Strater's customising demo pushed the Form down "where your arm rests" [3]. This is soft and not numeric.

**Numbers found**
- **Strat arm ("rib") contour.** On vintage Strats the cut is deep and wide. The rib (side) at the deepest point comes within about 1/2 in, and 3/8 in "isn't unusual". A shallow budget cut measured about 7/8 in. Depth fell over the years as Fender cut drum-sanding time [22].
  - My reading, UNVERIFIED: on a 1.75 in (44.5 mm) body, a 3/8 to 1/2 in remaining side means the vintage arm contour removes about 1.25 to 1.375 in (32 to 35 mm) at the edge.
- **Bevel angle.** Builders of acoustic arm bevels set them by the player's forearm. One measured about 45° from the top; another used about 20° [23]. These are acoustic bevels, not Strat specs.
- **Strat body.** 1-3/4 in thick, 1/2 in edge radius, forearm contour and tummy cut standard (Warmoth replacement bodies) [24 snippet].
- **Belly (tummy) cut depth or angle: no published figure found.** The sources I reached describe the cut but give no numbers [22][24 snippet]. A contour gauge on a real Strat is the practical way to get one. UNVERIFIED.
- **Parker Fly scoop or edge numbers: none found.** UNVERIFIED.

**For our crease (recommended build, my judgement, UNVERIFIED)**
1. Sketch the crease line in plan on a plane above the body, with numeric segments: 50 mm at 44°, R40, 112°.
2. Build the scoop as a separate tool: either a sweep (profile normal to the path, tilt angle as a parameter), or a loft through 3 to 5 section profiles that use the crease line as a rail.
3. Make the tool cross the dome cleanly. It must leave the body at the ends, not run tangent to the dome, because a tangent intersection is where Split and Combine fail.
4. Fade the ends with a variable-radius fillet on the crease edge: small radius in the middle (crisp), large radius at both ends (fades) [15][7].
5. Keep the crease convex, so a ball nose can cut it crisply.
6. Note that the 44° and 112° are plan directions of the crease line. The scoop's tilt (how steeply it drops) is a separate parameter. Pick it from the Fly photo, not from Strat numbers.

---

## 5. Round-over

Acronyms in this section: G1/G2 (tangent / curvature continuity), CNC (computer numerical control).

**Typical radii**
- Strat: 1/2 in (12.7 mm) on Warmoth Strat bodies [24 snippet]. Fender gave the Strat more rounded edges than the squarer Tele [26].
- Telecaster: about 1/8 in (3.2 mm). A TDPRI thread warns that going much past 1/8 in on a Tele rounds into the neck pocket enough that a standard neck plate stops fitting. Some builders use a 1/2 in bit only at the forearm, blended into a smaller round-over elsewhere [25 snippet]. Treat this as forum practice, not a factory spec.
- Parker Fly: no source found. UNVERIFIED. The Fly reads as having very soft, large edges. A variable round-over of roughly 6 to 12 mm, tighter near the neck pocket and bigger at the lower bout, is a starting guess to test against the photo.

**Fillet order and failures (Autodesk guidance [7])**
- Fillets and chamfers go late in the timeline, so projected edges aren't lost.
- One fillet feature per radius, so you can see which one fails and suppress some for CAM.
- Big before small, concave before convex.
- At complex junctions, turn off automatic edge chaining and pick edges one at a time. The edge with no preview is the culprit.
- Near-tangent edges fillet unreliably. Test by trying to select the edge in the Fillet command (truly tangent edges can't be selected). The real fix is upstream geometry.

**Why fillets fail on carved bodies in particular** (sources [7][16 snippet], plus my reasoning, UNVERIFIED)
1. Where the carve meets the side wall at a very shallow angle (the dome running "down" to the edge), the edge is nearly tangent and the rolling ball has nothing to sit against.
2. Where the radius is bigger than the local concave curvature (the waist, the armpit scoop, tight horn tips), the fillet surface self-intersects.
3. T-spline-derived faces have few planar areas and changing edge curvature [16 snippet].
4. Where the top edge meets the neck pocket, the chain runs into a pocket corner.

**Fixes**
- Keep a defined edge, meaning the carve meets the side at a clear angle (UNVERIFIED target: 20° or more).
- Use a variable fillet with smaller radius points at the waist, scoop and horns.
- Split the job into several fillet features.
- Do the round-over before the neck-pocket cut, so the pocket cleanly trims the fillet, or leave the pocket edges out of the chain (my judgement).
- Raise G2 continuity only if G1 shows a visible line in Zebra [15][11].

**3-axis reality:** the top half of the round-over (down to the widest point) is cut from the top. The bottom half is cut after the flip, or by hand with a bearing round-over bit (UNVERIFIED, general practice). Model the top and back round-overs as separate features so each CAM setup can select its own.

---

## 6. Smoothness checks

Acronyms in this section: G0/G1/G2 (position / tangent / curvature continuity), CAM (computer-aided manufacturing).

**Fusion tools (all under Inspect, saved in the browser's Analysis folder)**
- **Zebra Analysis.** Stripes on the body. Edges that don't meet mean a step (G0), a sharp turn in the stripes means only tangent (G1), smooth stripes mean curvature continuous (G2). It updates live while you edit, and you can lock the stripes or change direction and count [11].
- **Curvature Map Analysis.** A colour gradient. Gaussian, Principal Min or Principal Max, with smooth or banded display and limit thresholds [13].
- **Curvature Comb Analysis.** Teeth along edges or curves, with adjustable density and scale [12].
- **Section Analysis.** Cuts the view on a plane, with adjustable distance and angle [14].

**A beginner's routine for this body (my synthesis, UNVERIFIED)**
1. Zebra with about 20 to 30 horizontal stripes, viewed low across the top like light raking across a finish. Any wobble or pinch in a stripe is a lump the cutter will reproduce. On a single smooth dome, stripes should bend in long gentle arcs. Turn the stripes vertical and repeat.
2. Curvature Map, Gaussian, banded. A smooth dome is one colour family (positive, dome-like) shading off toward the edges. Small islands of the opposite sign in the middle of the dome are dents or saddles. The crinkled height-field drafts would have lit up here.
3. Curvature Comb on section curves. Make planar cuts every 40 to 50 mm, both lengthwise and across, as sketch intersection curves, and comb them. The comb outline should be smooth with no spikes. A sign flip should appear only where you meant an inflection (for example the edge of the scoop).
4. Section Analysis through the bridge, pickups and neck pocket, to confirm the seats are flat and at the right heights.

**What G1/G2 means for a ball-nosed carve**
- The cutter follows whatever lumps are in the model. Anything bigger than the stepover gets machined in faithfully, so the model must be smooth itself.
- G1 (no kinks) is the minimum for a carve that sands and finishes cleanly.
- G2 matters for how reflections run in a glossy finish. A G1-only blend can show as a visible line in Zebra and under a lacquer sheen.
- T-spline surfaces are G2 everywhere except star points, which are G1 at best [9]. That is another reason to keep stars out of the dome.

**Cusp (scallop) height left by a ball nose:** h = R − √(R² − (s/2)²), where R is the tool radius and s is the stepover. This is plain geometry; the arithmetic is mine.
- 6.35 mm (1/4 in) ball, 1.0 mm stepover: h ≈ 0.04 mm
- 6.35 mm (1/4 in) ball, 0.5 mm stepover: h ≈ 0.01 mm
- 12.7 mm (1/2 in) ball, 1.0 mm stepover: h ≈ 0.02 mm

Light sanding removes cusps of this size. Model lumps of 0.2 to 1 mm do not go away with sanding, which is why the model's smoothness matters more than the stepover.

---

## 7. 3-axis pitfalls

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), WCS (work coordinate system).

- **Undercuts.** A tool coming straight down can't reach any surface whose normal points below horizontal. A rolled edge that wraps under the body must be split at its widest line, with the upper part cut from the top and the lower part from the back after the flip (UNVERIFIED, general CAM).
- **Steep and vertical walls on the carve.** Parallel finishing spaces passes by stepover in plan. On steep faces the actual spacing along the surface grows, so steep zones come out rougher (UNVERIFIED, general CAM). Strater's parallel finish visibly "hit the edge of the stock" a little [4]. Fixes: a second parallel pass at 90°, or a steep-and-shallow or scallop strategy (strategy names in Fusion CAM UNVERIFIED in this pass). Better still, keep the carve away from near-vertical except at the round-over.
- **Flat back and flip.**
  - Machine the back (cavities) first, while the blank is flat. After the top is carved there is no flat face to clamp [28 snippet].
  - Use dowel pins in holes drilled through the blank into the spoilboard [4][29 snippet].
  - A common flip error is registration holes that don't match the WCS origin, so the second side comes out rotated or offset [30 snippet].
  - Bore the flip-pin holes the full stock thickness [28 snippet].
- **Hardware seats.**
  - Keep flat areas for the bridge and pickups in the carve [3].
  - Use Avoid/Touch surfaces so the 3D finish doesn't re-sculpt pocket floors [4].
  - Model pickup surround and ring footprints, so screws land in wood [3].
  - Pocket depth is a parameter, and you must leave enough wood so you don't break through the back [3][2].
- **Neck pocket.**
  - The neck-mating floor wants a dedicated flat ("horizontal") finishing operation [4].
  - The top around the pocket must sit at a known height for neck and fret height. Strater found his pocket depth by trial with the real neck [3].
  - Keep the round-over small where it meets the pocket [25 snippet].
- **Wire routes.** A carved solid body made by CNC gives no easy wire paths. Plan drilled channels (Strater drilled by hand) or cavities that touch, but keep wood for the pickup screws [3]. The comments show the deep 1.25 in PU (pickup) pockets were there partly to make that drilling possible [2].
- **Tabs and outline.** The final 2D contour around the outline uses tabs so the body doesn't break free [4].
- **Stock height.** The dome's highest point must be at or below 44 mm, so the carve fits the blank. Leave a few millimetres of flat facing allowance if the blank isn't planed true (UNVERIFIED).

---

## 8. Recommendation for our body

Acronyms in this section: BRep (boundary representation), API (application programming interface), MCP (Model Context Protocol), DXF (Drawing Exchange Format), CAM (computer-aided manufacturing).

**Method:** a hybrid of the approaches above.
- Dome: (a), a coarse T-spline Form, as Strater did [3].
- Scoop/crease: (c), a sweep or loft tool body, plus (d), a variable fillet fade.
- Edges: (d), round-over fillets.
- Don't use contour lines for the dome. They bring back the interpolation lumps.

**Cage size (judgement, UNVERIFIED; no source gives a count)**
- Start from a Form Plane of about 360 × 490 mm, centred on the outline, so it overhangs everywhere by 25 mm or more.
- Use **6 × 8 faces (7 × 9 = 63 vertices)**, symmetry off.
- Grow only by inserting whole edge loops where a feature needs one: the scoop side or the bridge flat. Stop at about 8 × 10. Above that, smoothness starts to depend on hand placement.
- Move rows and loops, not single points. Check Zebra after every few moves [11].
- Keep it all-quad: no T-points, no stars. Run Repair Body, then Make Uniform, before Finish Form [9].

**Order (each step a named feature, with user parameters for depths, angles and radii)**
1. Outline sketch, from the DXF and the Fly-photo trace, plus a centreline and reference sketch (neck centreline, scale and bridge line, pickup centres) [3].
2. Extrude 44 mm.
3. Form Plane, then a coarse dome. Flatten the vertex rows under the bridge, the pickup footprints and the neck-pocket and heel zone to constant heights (for example with numeric moves in Edit Form). Repair Body, Make Uniform, Finish Form [3][9].
4. Split Body with the surface, then Remove the top. Check with Zebra, Curvature Map, combs on section cuts, and Section Analysis through the seats [11][12][13][14].
5. Scoop tool body (sweep or loft along the crease line, tilt as a parameter), then Combine-cut or Split + Remove [3][8].
6. Variable-radius fillet on the crease edge: small in the middle, large at the fades [15].
7. Top round-over: a variable fillet, small near the neck pocket and waist and larger at the lower bout. One fillet feature per radius. Big before small [7].
8. Routes: neck pocket, pickup pockets, bridge holes, control holes. Then a control cavity from the back, roofed by an offset of the top surface at a constant thickness that suits the pot bushings [3].
9. Back: the back round-over as its own feature, so it belongs to the flip setup. Neck-plate holes and the side-jack bore.
10. CAM:
    - Back setup: cavities, plus flip-pin holes through into the spoilboard.
    - Front setup: adaptive rough; horizontal finish for the neck seat; ball-nose parallel finish with Avoid/Touch on the pocket floors; 2D pockets; outline contour with tabs [4].

**API/MCP note:** steps 1, 2 and 4 to 10 are numeric and scriptable. Step 3 (Form editing) is the part Josh should drive in the GUI with coaching, the way Strater pushes and pulls by eye [3]. The script can then read back vertex heights and run the checks.

---

## 9. Open questions

1. **Parker Fly numbers.** Real edge radii, scoop depth and dome height. Nothing found. Measure off the photo or a real Fly.
2. **Is the crease convex along its whole length?** If any part is a valley, the finish ball radius sets its minimum radius. Which ball sizes does the shop stock?
3. **Strater's .f3d file.** Download and inspect its parameter table? Needs Josh's OK. CC BY-SA [1].
4. **Belly cut.** Is one wanted at all (the plan doesn't list it)? No verified depth was found.
5. **Rolled edge vs a defined edge.** The Fly look wants the dome to roll into the side with "no lip". That fights the fillet's need for a clear edge angle. Decide the minimum carve-to-side angle, or build the roll into the T-spline and accept a vertical wall below it.
6. **Fusion Personal licence CAM limits** (for example tool changes and rapids in the post processor). Outside this slice, UNVERIFIED. Check with the CAM researcher.
7. **Pot bushing length vs roof thickness** for the 3 treble-side controls (Strater used 3/16 in) [3].

---

## 10. Sources

1. "Parametric Electric Guitar (Customize & Make your own!)", CNCRouterParts (Jeff Strater and Nathan Skalsky), Thingiverse thing:1465741, 2016-04-06. https://www.thingiverse.com/thing:1465741
2. Comments on thing:1465741 (CNCRouterParts reply on `pickup_pocket_depth`, 2016-04-06; berdeter, 2021-05-14; HicWic, 2017-05-09; TobyCWood, 2016-04-06). https://www.thingiverse.com/thing:1465741/comments
3. "Designing a 3D Sculpted Guitar using Fusion 360" (Jeff Strater), Avid CNC / CNC Router Parts, YouTube, 2016-04-06, 28 min (auto-transcript read). https://www.youtube.com/watch?v=TrLUaoIe48A
4. "Creating CNC G-Gode for the 3D Sculpted Guitar using Fusion 360", Avid CNC / CNC Router Parts, YouTube, 2016-04-06, 10 min (auto-transcript read). https://www.youtube.com/watch?v=-t9ByUkrreI (Part I short: https://youtu.be/KKSKrj4b-b8; Part III: https://youtu.be/DNav8UiiqUY. Not viewed.)
5. "Guitar design and manufacture using Fusion 360 and CNC", Autodesk Community forum, c. 2016–2017 (snippet; thread archived). https://forums.autodesk.com/t5/fusion-design-validate-document/guitar-design-and-manufacture-using-fusion-360-and-cnc/td-p/6264026 and https://forums.autodesk.com/t5/design-validate-document/guitar-design-and-manufacture-using-fusion-360-and-cnc/m-p/7050770
6. "Beginner question, arch top guitar model", Autodesk Community forum, 2015–2017 (snippet; archived). https://forums.autodesk.com/t5/fusion-design-validate-document/beginner-question-arch-top-guitar-model/td-p/5564290 (posts m-p/5673536, 5576660, 5592351, 6870690)
7. Paul Munford, "Get Smart With Fusion 360 Part 5: Fillet Best Practices", Autodesk Fusion blog, 2023-06-09. https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-fillet-best-practices/
8. Paul Munford, "Get Smart With Fusion 360 Part 4: What's the Difference Between Loft vs. Patch?", Autodesk Fusion blog, 2023-06-05. https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-loft-vs-patch/
9. "T-Spline utilities", Autodesk Fusion Help. https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/FRM-UTILITIES.htm
10. "Handling conversion errors", Autodesk Fusion Help. https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-D1A24FEE-1E67-4254-ACBC-EEECBE1CB97D.htm
11. "Zebra Analysis", Autodesk Fusion Help. https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm
12. "Curvature Comb Analysis reference", Autodesk Fusion Help. https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-45E6FC17-EF98-4BD5-9ECE-BD18CF3948C7.htm
13. "Curvature Map Analysis reference", Autodesk Fusion Help. https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-11FD0802-0100-4131-88D7-37A41F74C6FB.htm
14. "Section Analysis", Autodesk Fusion Help. https://help.autodesk.com/view/fusion360/ENU/?guid=SLD-SECTION-ANALYSIS
15. Fusion fillet docs: "Fillet reference" https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-FILLET.htm ; "Create a fillet" (G1/G2 continuity) https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-FILLET-SOLID.htm ; API `VariableRadiusFilletEdgeSet.tangencyWeight` (0.1–2.0) https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/VariableRadiusFilletEdgeSet_tangencyWeight.htm
16. "Unable to fillet BRep", Autodesk Community forum, c. 2018 (snippet). https://forums.autodesk.com/t5/fusion-design-validate-document/unable-to-fillet-brep/m-p/8259743
17. "[BUG] T-Spline cannot be fixed using Utilities/Make Uniform", Autodesk Community forum, c. 2022 (snippet). https://forums.autodesk.com/t5/fusion-360-support/bug-t-spline-cannot-be-fixed-using-utilities-make-uniform/td-p/11110992
18. "Unable to convert T-Spline into BRep", Autodesk Community forum, c. 2018 (snippet). https://forums.autodesk.com/t5/fusion-design-validate-document/unable-to-convert-t-spline-into-brep/m-p/8116154
19. "Arm rest strat guitar", Autodesk Community forum, c. 2017 (snippet). https://forums.autodesk.com/t5/fusion-design-validate-document/arm-rest-strat-guitar/m-p/7344628
20. "Contour a rectangular model", Autodesk Community forum, c. 2016 (snippet; belly-cut method attribution approximate). https://forums.autodesk.com/t5/fusion-360-design-validate/contour-a-rectangular-model/m-p/5969580
21. "Tapered, chamfered contours", Shapr3D community forum (snippet). https://discourse.shapr3d.com/t/tapered-chamfered-contours/38569
22. Tony Ravenscroft, "the Strat shape and the 'Fullerton carve'", Joy of Cheap Guitars forum, 2020-04-27 (plus 2022 follow-ups). https://cheapguitars.boards.net/thread/40/strat-shape-fullerton-carve
23. Luthiers Forum, arm-bevel angle discussion (acoustic) (snippet). https://luthiersforum.com/forum/viewtopic.php?p=708593
24. Warmoth Strat replacement body listings (1-3/4 in thick, 1/2 in edge radius, contours standard) (snippet; site blocks fetch). https://warmoth.com/ps-16883-stratr-replacement-body
25. "Edge radius question", TDPRI forum (snippet; site gated). https://www.tdpri.com/threads/edge-radius-question.871941
26. "Fender Telecaster vs. Stratocaster – What's the difference?", American Musical Supply blog (snippet). https://www.americanmusical.com/blog/telecaster-vs-stratocaster
27. "CNC Guitar Using Fusion 360 and a Shapeoko XL", Instructables (snippet: fine stepover on a flat bit gave a smooth top but long run times; page did not render). https://www.instructables.com/CNC-Guitar-Using-Fusion-360-and-a-Shapeoko-XL
28. "Guitar neck top/back CAM alignment", Autodesk Community Fusion Manufacture forum (snippet: back first, pins through full stock). https://forums.autodesk.com/t5/fusion-manufacture/guitar-neck-top-back-cam-alignment/td-p/8030908
29. OpenBuilds forum post on the flip sequence (cut side A, pin holes into spoilboard, flip, re-zero) (snippet). https://builds.openbuilds.com/goto/post?id=151274
30. "Rotation error when flipping stock", Carbide 3D community (snippet: registration holes not matching the WCS origin). https://community.carbide3d.com/t/rotation-error-when-flipping-stock/15236
