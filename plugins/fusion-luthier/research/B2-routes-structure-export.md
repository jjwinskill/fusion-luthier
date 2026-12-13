# B2: Routes, parametric structure, and export to a 3-axis shop

Researcher slice B2 for the offset-fly playbook. Written 12 Dec 2026. Every claim carries a source number (see Sources at the end). UNVERIFIED marks anything I could not confirm from a primary or first-hand source. "My estimate" or "my recommendation" marks arithmetic or judgement of my own, not a sourced fact.

Access note: autodesk.com blog, product and support pages and forums.autodesk.com returned HTTP 403 to automated fetches, so for those I only had search-engine summaries; those claims are marked "(via search summary)". help.autodesk.com pages fetched fine, except some Fusion API (application programming interface) pages that returned 404. SCM sources are public only (SCM's own site, a reseller's help page, a university makerspace handout, a public forum). I did not contact the local Fusion server or the shop.

Context conflict to flag: the auto-memory index says "code-first CAD (no Fusion)", but this brief says the body is being designed in Fusion. This report follows the brief; most advice (datums, absolute depths, DXF hygiene, flip geometry) applies either way.

---

## Key findings (do's and don'ts)

CNC = computer numerical control; CAM = computer-aided manufacturing (toolpath software, here SCM Maestro); DXF = Drawing Exchange Format; STEP = Standard for the Exchange of Product model data; STL = stereolithography triangle mesh.

**Do**
- **Do sketch every route on a flat datum plane, never on the carved face.** Put pockets on a construction plane parallel to the blank (top datum or floor plane) and cut with Extrude so the floor lands at an absolute Z (height) that does not move when the carve changes [12][13]. Depths for the shop are then "from the top of the stock", which is how Maestro measures Z (positive downward from the top surface) [27].
- **Do draw internal corner radii in the route sketches, not as 3D fillets.** The DXF then carries them. Make each concave corner radius at least the cutter radius plus a margin (my recommendation: cutter radius + 0.5 mm), and check every hardware part (P-90 soapbar corners, Gotoh block, neck heel) still drops into a route whose corners are rounded. Shops cut most neck pockets and control cavities with 1/2" (12.7 mm) bits and drop to 3/8" or 1/4" only for tight pickup corners (via search summary) [33c].
- **Do keep the perimeter round-over and other edge fillets late, and keep routes independent of them.** Autodesk's own advice is to put edge-consuming features (fillets, chamfers) late in the timeline so projected edges don't break; do larger and concave fillets first (via search summary) [14]. Because our routes are sketched on datums, they don't reference fillet edges, so "outline, blank, carve, back contours, edge fillets, routes, holes, export transforms" is a stable order (details below).
- **Do fully constrain sketches and use user parameters for every number the shop or Josh might change** (thickness, pocket depths, round-over radius, neck pitch, cutter radius, frame margin, pin diameter). Autodesk says fully constrained sketches are far less likely to break downstream features (via search summary) [15]; the Jeff Strater/CNC Router Parts parametric carved-top body was reported to survive outline and carve changes without errors (via search summary) [17].
- **Do send both a STEP and a 2D DXF set.** STEP export is still available in Fusion for personal use; STL is too; IGES appears to be paid-only; DXF is limited to sketch export (right-click a sketch) (via search summary) [2][3][4]. Maestro's 3D module lists STEP, IGS, 3D-DXF and STL as inputs (via search summary) [26]; Maestro maps 2D DXF layers to machining [24][28].
- **Do convert splines to polylines/arcs (or confirm the shop's CAM reads them) and send closed, joined profiles.** Many low-end cutting programs only read degree-3 splines, and Fusion can export degree-5 splines (via search summary, user reports) [10]. A Maestro tutorial shows imported vectors arriving unjoined and needing a "Join", and mirrored curves arriving with reversed direction [27].
- **Do put all DXF geometry on Z = 0, in mm, with the origin where the shop wants it.** Maestro keeps the imported geometry's position relative to the source model's origin, and a DXF not on the Z = 0 plane affects the CAM output [27].
- **Do make the files flip-friendly:** a blank rectangle, a drawn flip axis, two registration pin holes on that axis (or four placed symmetrically about it), tab positions, and one route set per side in that side's own coordinate frame [30][32].
- **Do run the pre-send checks** (section analysis through every deep route, Accessibility Analysis from +Z and −Z, Minimum Radius Analysis at the ball-nose radius, interference with hardware, mass with alder at about 450 kg/m3) [19][20][21][23].

**Don't**
- **Don't measure pocket depth from the carved surface** (for example an Extrude "To Object" offset from the carve). The floor would follow the carve, which a 3-axis flat-bottom pocket cannot cut, and depth numbers would stop matching the shop's top-of-stock Z [12][27].
- **Don't rely on right-click "Save As DXF" for projected geometry.** Users report it can omit projected geometry, and the whole sketch is exported (construction lines and points included unless switched off) (via search summary) [7][10]. The API (`DXFSketchExportOptions`, January 2025) has switches for construction, points, projected geometry and units [8].
- **Don't put sharp inside corners or concave 3D blends tighter than the ball-nose radius.** A ball nose leaves its own radius there; Minimum Radius Analysis finds these [21].
- **Don't send an STL at default refinement for the carve.** Facets show under a fine ball-nose stepover. Use Custom refinement (surface deviation, normal deviation, maximum edge length) [5][6] (values below are my recommendation).
- **Don't assume Maestro's 3D module runs on a 3-axis machine.** SCM pitches Maestro 3D at 5-axis centres (via search summary) [26]; its Maestro lab page separately lists "3/5-axis machining on geometries and surfaces" [25]. Whether the shop's licence and machine will cut a 3D carve is the Wednesday question.
- **Don't speculate about the shop's internal setup.** Everything about their layers, tools, vacuum table and zero is a question for them (list at the end).

---

## Routes in Fusion

Acronyms in this section: CNC (computer numerical control), DXF (Drawing Exchange Format), CAM (computer-aided manufacturing), API (application programming interface).

### Sketch plane: datum above the carve vs carved face

- Fusion's Extrude has a Start setting (Profile Plane, Offset, From Object) and an Extent setting (Distance, All, To Object, with an optional offset from the object) [12].
- Sketches need a flat face or a construction plane; the carved top is curved, so routes on the top side must live on a construction plane anyway. Create offset planes from the blank's flat top or from the XY origin plane [12c].
- **Recommended pattern (my recommendation, based on [12]):**
  - Datum `TopDatum` = offset plane at Z = `t_blank` (44 mm) above the back face (Z = 0). This is the top of stock as the shop sees it.
  - For each top-side route, sketch on `TopDatum` and Extrude Cut downward by `Distance = depth_from_stock_top`. The floor is then at an absolute Z regardless of the carve.
  - Equivalent alternative: sketch on a floor plane (offset from `TopDatum` by −depth) and Extrude Cut upward with Extent "All". Useful when one floor plane serves several routes.
  - Write each route's depth in two numbers in the shop sheet: depth from top of stock (what CAM uses) and local depth below the carved surface at the route edge (what the hardware needs). On a carved top these differ.
- Back-side routes (control cavity, spring cavity) sketch on the XY plane (the back face, Z = 0) and cut upward by distance.

### Two-step cuts: ledge and cavity

- Control cavity with a cover on a ledge = two Extrude Cuts from the back datum: (1) the ledge pocket at the cover outline, depth = cover thickness; (2) the cavity at the cover outline offset inward by the ledge width, depth 35 to 40 mm. Both are plain 2.5D pockets the shop can cut with flat bits (my recommendation).
- Drive the cover from the same sketch: cover outline = ledge outline offset inward by a fit clearance (my recommendation: about 0.2 to 0.3 mm per side; ask the shop what their process holds). Cover corner radii must be at least the ledge pocket's corner radii, or the cover won't seat.
- Same pattern for the Gotoh bridge plate recess over the through-slot: recess first (shallow, wide), slot second (narrow, through).

### Internal corner radius and tool sizes

- A cutter cannot make a concave corner tighter than its radius: 1/4" bit = 3.175 mm radius, 6 mm = 3 mm, 1/8" = 1.59 mm, 3 mm = 1.5 mm. Fusion's Minimum Radius Analysis takes a maximum tool radius and highlights concave areas tighter than a set minimum, to help choose tool sizes [19][21].
- Practice reported by builders: neck pockets and control cavities are usually cut with 1/2" bits; some pickup cavities need 3/8" or 1/4" for smaller corners (via search summary) [33c]. So expect the shop to use a big bit for volume and a small bit only where corners demand it.
- Hardware fit check: a route's corner radius must be no larger than the part's own corner radius (P-90 soapbar, neck heel, Gotoh block), or the part sits proud on the corners. UNVERIFIED for our parts: measure the P-90 cover and neck heel corner radii and record them as parameters.

### Deep cavities (40 mm) and tool reach

- A 35 to 40 mm control cavity in a 44 mm blank needs a cutter whose flute (cutting) length covers the depth, or the shop cuts it as a stepped pocket so the shank doesn't rub. Builders report shank rub and burning where a shank is slightly larger than the flutes, and suggest offsetting the pocket slightly as a stepped pocket (via search summary; a Carbide 3D thread) [33].
- Long 1/4" bits with 2" (50.8 mm) cutting length exist and are used by builders (via search summary) [33d], but long, thin bits deflect; builders advise the shortest cutting length that does the job, and note that cutting from both sides halves the reach needed (via search summary) [33b].
- For our body: the Gotoh through-slot can be cut half from each side (top routing and back spring cavity meet), so neither side needs full-thickness reach (my recommendation, based on [33b]).
- The neck pocket's arc floor (NiteFly style) is not a 2.5D feature. It must travel in the 3D file (STEP/STL), with a note that the floor is curved; a DXF cannot carry it (my recommendation).

---

## Parametric structure (recommended timeline for our body)

Acronyms in this section: STEP (Standard for the Exchange of Product model data), DXF (Drawing Exchange Format), CAM (computer-aided manufacturing), API (application programming interface).

### What the sources support

- Fillets and chamfers late in the timeline; larger and concave fillets before convex ones; don't build further features off fillet geometry (via search summary) [14].
- Fully constrained sketches; constraints define behaviour, dimensions define size; constrain before creating features (via search summary) [15].
- Working with components is best practice for organisation and later edits (via search summary) [16].
- Guitar examples: an arch-top thread drove the carve from offset planes controlled by a user parameter, used loft for a smooth arch, and fixed gaps after stitching lofts with Boundary Fill (via search summary) [18]. Jeff Strater's (Autodesk) parametric carved-top body, made with CNC Router Parts and published on Thingiverse ("3D Sculpted Electric Guitar"), was reported to update cleanly when the outline and carve were changed (via search summary; Thingiverse page not opened) [17]. A parametric Fusion acoustic guitar template exposes 111 parameters, a useful naming reference (via search summary) [31].
- No source I found states a canonical order for routes versus fillets on a guitar body; the order below is my recommendation built on [14][15][16].

### User parameters worth having (my recommendation)

| Parameter | Example | Why |
|---|---|---|
| `t_blank` | 44 mm | blank thickness; top-of-stock datum |
| `blank_L`, `blank_W` | outline + 2 × `frame_margin` | stock rectangle the shop loads |
| `frame_margin` | per shop | room for frame, tabs, pins, hold-down |
| `pin_d`, `pin_depth` | per shop dowel | registration holes |
| `tab_w`, `tab_h` | per shop | tab size |
| `r_tool_pocket`, `r_tool_small`, `r_ball` | 6.35, 3.175, 6.35 | minimum corner radii; Minimum Radius Analysis |
| `roundover_r` | per design | perimeter fillet |
| `neck_pocket_depth` | 15.9 mm (local) | plus `neck_pocket_floor_z` (absolute) |
| `neck_pitch` | per design | drives arc floor / pocket |
| `pu_len`, `pu_w`, `pu_depth` | 87.3, 36.5, per pickup | P-90 routes |
| `trem_*` | per Gotoh sheet | recess, slot, block 37 mm, spring cavity |
| `cav_depth`, `ledge_w`, `cover_t`, `cover_clear` | 35-40, ~6, per cover, 0.2-0.3 | control cavity and cover |
| `min_wall` | per check | target minimum wood left |
| `rho_alder` | 450 kg/m3 | mass check [23] |

### Recommended timeline (my recommendation)

Group each block with a timeline group named as below.

1. **Setup:** user parameters; set Z-up before creating geometry so exports come out with thickness along Z (UNVERIFIED which orientation is Fusion's default today; check Preferences). Construction planes: back face Z = 0, `TopDatum` Z = `t_blank`, flip axis (a construction line along the blank centreline at mid-thickness).
2. **Reference sketches:** centreline, neck datum, bridge/scale datum (constrained to the origin). Outline spline traced from the gold Fly photo (per project memory), mirrored or symmetric about the centreline; fix spline control points so the sketch reads fully constrained.
3. **Stock component:** blank rectangle (`blank_L` × `blank_W` × `t_blank`), frame/tab and pin-hole geometry. Separate component so it exports separately and never merges with the body.
4. **Body component:** extrude the outline full thickness.
5. **Carve:** build the top surface (loft/patch/form), then Split Body or Replace Face. Keep its driving sketches on datum planes and the outline.
6. **Back contours** (belly/forearm, if any): same method from the back.
7. **Edge fillets** (perimeter round-over), largest first [14]. Routes come after so the neck pocket and jack area cut cleanly through the rounded edge, and route sketches never reference fillet edges.
8. **Top routes** (sketches on `TopDatum`, one sketch per machining operation): neck pocket (with arc floor as a separate 3D feature), P-90 routes, bridge recess, trem slot, wire channels.
9. **Back routes** (sketches on Z = 0): control cavity ledge, control cavity, spring cavity, slot from the back.
10. **Holes:** control holes (volume, tone, toggle), Gotoh stud/anchor holes, neck screw holes, registration pin holes. The side jack is drilled by hand, so model it but mark it "by hand" (it is horizontal; 3-axis can't reach it, see Accessibility).
11. **Cover component:** derived from the ledge sketch with clearance.
12. **Hardware reference components** (P-90, Gotoh with block travel, neck heel) for interference only; exclude from exports.
13. **Export group:** sketches and copies for the shop: per-side DXF sketches projected from the final body at Z = 0 in each side's frame; for the back side, a Move/Copy of the body rotated 180° about the flip axis so its back is up (export only, not for further modelling).

Sketch hygiene (my recommendation, with sources where noted):
- One sketch per machining operation per side, named for the operation and depth (e.g. `TOP_PU_NECK_d18.0`). Save As DXF exports the whole sketch [7], so separate sketches give clean single-purpose files.
- Projected references as construction only; switch construction, points and projected geometry off on export (`isConstructionExported`, `isPointsExported`, `isProjectedGeometryExported`, `units`) [8].
- Corner radii drawn in sketch (fillet in sketch), not 3D fillets on pocket walls.

---

## Export formats

Acronyms in this section: STEP (Standard for the Exchange of Product model data; AP = application protocol), IGES (Initial Graphics Exchange Specification), STL (stereolithography mesh), DXF (Drawing Exchange Format), CAM (computer-aided manufacturing), PDF (Portable Document Format).

| Format | In Fusion Personal? | Carries | Use for this body | Notes |
|---|---|---|---|---|
| STEP | Yes; Autodesk kept STEP export for personal use (via search summary) [2][3] | exact solid/surface (B-rep, boundary representation) | Primary 3D file: carved body with all routes, one per side orientation | Fusion reportedly writes AP214; AP242 support unclear (via search summary, older forum post) [11]. Check the `FILE_SCHEMA` line in the exported file. Maestro 3D lists STEP as an input (via search summary) [26]. |
| IGES | Appears paid-only (listed among extra paid export types) (via search summary) [4] | surfaces | Skip unless the shop insists | UNVERIFIED in the app. SCM asked one 2018 customer for STL and IGES test files [29]. |
| STL | Yes (via search summary) [2][3] | triangle mesh, no units in the file (general format knowledge) | Backup 3D file for the carve | Use Custom refinement: surface deviation, normal deviation, maximum edge length, aspect ratio [5][6]. Presets reset all four values [5]. API surface deviation is in cm, normal deviation in radians [5]. |
| 3D-DXF | Fusion's full-design DWG/DXF export appears paid-only (via search summary) [4] | 3D faces | Skip | Maestro 3D reads it (via search summary) [26], but we can't make it on Personal. UNVERIFIED. |
| 2D DXF from a sketch | Yes: right-click sketch, Export/Save As DXF; choose units [7]; API `DXFSketchExportOptions` [8] | 2D curves on the sketch plane | Outline, routes, holes, pins, tabs: one sketch (or one layer) per operation, per side | Splines may export as degree-5; convert to polylines/arcs or confirm the CAM reads them [10]. Projected geometry may be dropped by right-click export [10]. |
| 2D DXF from a Drawing sheet | UNVERIFIED on Personal | 2D views of the current sheet, DXF 2013 format [9] | Alternative for a dimensioned outline | Check views are 1:1 and only one sheet exports per file [9]. |
| PDF drawing | Yes (general) | dimensioned human-readable sheet | Shop check sheet: every operation, depth from top of stock, corner radius, side | Not machine input. |
| F3D/F3Z (Fusion archive) | Yes | native model | Not for the shop unless they run Fusion | Listed export formats [1]. |

### STL refinement for a ball-nose finish (my recommendation)

- Keep the chordal (surface) deviation an order of magnitude below the scallop height you intend to leave. For a 1/2" ball at 0.5 to 1.0 mm stepover the scallop is 0.005 to 0.020 mm (table below), so a surface deviation of about 0.005 to 0.01 mm, normal deviation 2 to 5 degrees, and maximum edge length 2 to 5 mm is a reasonable start. Then check facet visibility in the STL viewer and the file size. These values are not from a source; the setting names and units are [5][6].

### DXF hygiene (my recommendation, with sources where noted)

- Units mm [7][8]; everything on Z = 0 [27]; origin at the agreed reference (likely a blank corner or the flip-axis centre, see next section) [27][32].
- Closed profiles, no duplicate or overlapping entities, no construction lines or sketch points [8][27].
- Splines flattened to polylines with arcs (LWPOLYLINE), or ask the shop first [10][27]. A script (for example Python with the open-source ezdxf library) can flatten splines, merge per-operation files and rename layers to the shop's convention (my recommendation; not tested here).
- Layer names: Maestro maps DXF layers to machining. One public reseller guide shows names like `XLYP1T$OUTLINE$`, where `P1` is the upper face and `T$NAME$` names a Maestro "Technology" whose settings (including depth) actually drive the cut; the depth in the layer name is only a label [28]. The shop's own technology names decide this, so ask for their template rather than guessing.
- One file per side (top, back), or one file with per-side layers, as the shop prefers. The Fusion Drawing exporter writes DXF 2013 [9]; ask whether Maestro needs an older version (UNVERIFIED).

---

## 3-axis job anatomy and what our files must carry

Acronyms in this section: CNC (computer numerical control), WCS (work coordinate system, the zero the program runs from), CAM (computer-aided manufacturing), DXF (Drawing Exchange Format), STEP (Standard for the Exchange of Product model data).

### How builders run a two-sided carved body on a 3-axis router (public sources)

1. **Stock prep:** the blank must be flat and square; small saw errors throw off two-sided work (via search summary) [32].
2. **Side order:** either is used. MecSoft's bottom-side example machines the bottom first, including two registration pin holes, then flips to machine the top; its profile uses two large tabs (via search summary) [30b]. KOZM Guitars' published method machines the top first, then flips onto a fixture [30].
3. **Registration:** two 1/4" dowel pins are common. KOZM puts pin and screw holes in the bridge and neck areas of the top (areas later hidden by hardware) and uses the neck pin as work zero for the top and the same dowel on the fixture to zero the back [30]. Builders warn that two holes must sit exactly on the flip axis, or four must straddle it symmetrically (via search summary) [32], and one traced a rotation error after flipping to pin holes not aligned with the WCS origin; the advice was to put the WCS origin on the flip axis near the stock centre (via search summary) [32b].
4. **Holding:** tabs to a frame, or a dowelled fixture plate that avoids tabs (KOZM) [30]. A Carbide 3D builder drills reference holes in the wasteboard after zeroing Z and flips onto dowels (via search summary) [32]. Hold-down on the shop's machine (vacuum or clamps) is theirs to choose; ask.
5. **Roughing:** builders recommend a separate roughing pass, then a finishing pass, rather than finishing from solid (via search summary) [35].
6. **Finishing the carve:** 1/2" two-flute ball nose is the common choice; reported stepovers are about 0.008" to 0.015" (0.2 to 0.4 mm) with a 1/2" ball (via search summary) [35].
7. **2.5D routes:** pockets and through cuts with flat bits sized for corner radius and reach (see Routes) [33].
8. **Cycle time:** stepover and tool size dominate. Anecdotes: a radius dish estimated at 13 h with a 1/4" ball; a woodworking relief with a 30 min rough and a 9 h fine finish at 5% stepover with a small tapered ball (via search summary) [35]. My estimate for our top: about 0.09 m2 of carved area ÷ 1 mm stepover ≈ 90 m of path, ≈ 20 to 30 min at 3 to 5 m/min; at 0.3 mm stepover, about three times that. Machine acceleration on 3D paths will lengthen this. Not sourced.

### Scallop height (cusp left between ball-nose passes)

Formula h = R − √(R² − (s/2)²), approximately s²/(8R), with R the ball radius and s the stepover [34][34b]. My calculation:

| Stepover s | 1/4" ball (R 3.175 mm) | 1/2" ball (R 6.35 mm) |
|---|---|---|
| 0.25 mm | 0.0025 mm | 0.0012 mm |
| 0.5 mm | 0.010 mm | 0.005 mm |
| 0.8 mm | 0.025 mm | 0.013 mm |
| 1.0 mm | 0.040 mm | 0.020 mm |
| 1.5 mm | 0.090 mm | 0.044 mm |
| 2.0 mm | 0.162 mm | 0.079 mm |

Halving the stepover quarters the scallop [34]. For a carved top that will be sanded, the 1/2" ball at 0.5 to 1.0 mm is a sensible ask; the shop decides.

### What our files must carry (my recommendation, built on [27][28][30][32])

- **Blank rectangle** (stock outline) at true size, on its own layer, with the origin at the agreed reference.
- **Flip axis** as a line on its own layer, and the statement of which axis the blank flips about (along the body centreline is natural).
- **Registration pin holes:** two on the flip axis in the frame waste at each end (head end and tail end), diameter = the shop's dowel. Optional extra pair inside areas that get routed away (neck pocket, bridge/trem route), as KOZM does [30].
- **Tab positions** on their own layer as short marks on the outline: where the edge is flattest and least visible, away from the neck pocket and jack. Number and size are the shop's call.
- **Per-side route sets** in each side's own frame: the top-side DXF as seen from above; the back-side DXF mirrored about the flip axis as the machine will see it after the flip (or one file plus the stated flip, whichever the shop prefers).
- **3D model per side** (STEP, plus STL backup) in the same coordinate frame as that side's DXF, so DXF and 3D overlay with no transform.
- **Depth table** (PDF): each operation with side, depth from top of stock, floor Z, minimum corner radius, through or blind.
- **Units** mm everywhere; DXF on Z = 0 [27].

---

## SCM Maestro (public info only)

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (Drawing Exchange Format), STEP (Standard for the Exchange of Product model data), IGS/IGES (Initial Graphics Exchange Specification), STL (stereolithography mesh).

- **Product line:** SCM's current office programming system is "Maestro lab" (CAD drawing, DXF import, tool management, toolpath simulation, cycle-time calculation, technology database), with add-on modules including Maestro 3D, Maestro pro view (simulation), Maestro msl connector, Maestro nesting [24].
- **2D DXF:** SCM says 2D drawings can be imported or converted directly into complete programs "via layer assignment" [24], and lists "advanced DXF import and management" [25]. A university makerspace handout (UQ Innovate) shows "Import 2D dxf"; the import dialog is the only point where layers can be selected; an import report shows entities "Loaded" or "Not Loaded" [27].
- **Coordinates:** in that handout, piece data is Length = X, Height = Y, Thickness = Z; X is positive left to right, Y positive front to back, Z positive downward from the top surface; DXF files should be on Z = 0; imported geometry keeps its position relative to the source model's origin, so align the origin in CAD before export [27].
- **Geometry clean-up:** imported vectors may arrive unjoined and need "Join"; Maestro treats a curve as a start and end point around an axis, so mirrored curves can come in reversed [27].
- **Layer-to-machining convention (reseller example, not SCM):** names such as `XLYP1H<thickness>` for the panel and `XLYP1T$NAME$` for machining, where `$NAME$` matches a Maestro Technology file; the Technology, not the layer name, holds the real depth; the drill tool is chosen from hole diameter [28]. Example names in that page are inconsistent; treat as illustrative.
- **3D import:** SCM describes a 3D module for programming three-dimensional objects on 5-axis machining centres that imports STEP, IGS, 3D-DXF and STL and auto-detects holes and channels (via search summary) [26]. The Maestro lab page also lists "3/5-axis machining on geometries and surfaces" [25]. So 3-axis surface work appears in SCM's marketing, but I found no public document showing a 3-axis surface finishing workflow in Maestro. UNVERIFIED.
- **Real-world anecdote:** in 2018 SCM asked a prospective 5-axis customer for STL and IGES test files to check Rhino imports into Maestro3D; the thread never reports the result [29].
- **Xilog Plus:** I found no public import documentation in this pass. UNVERIFIED.

---

## Pre-send checks

Acronyms in this section: STEP (Standard for the Exchange of Product model data), STL (stereolithography mesh), DXF (Drawing Exchange Format), API (application programming interface).

Fusion's Inspect menu has Measure, Section Analysis, Interference, Center of Mass, Curvature Comb/Map, Draft, Zebra, Isocurve, Accessibility and Minimum Radius analyses, among others [19].

1. **Section Analysis** through the neck pocket, each P-90 route, the trem slot and the control cavity [19]. Measure:
   - wood under the neck pocket floor (44 mm minus floor depth, minus any back contour under it);
   - wood between the control cavity floor and the carved top surface, at the cavity's shallowest-top point. The carve lowers the top near the edge, so a 35-40 mm cavity can get thin or break through there. Compare with the pot bushing length on the pot datasheet (UNVERIFIED target; depends on the pots chosen);
   - walls between neighbouring routes (neck pocket to neck pickup, slot to bridge pickup, cavity to spring cavity).
2. **Interference** between the body and hardware reference components (P-90s, Gotoh with block at full travel, neck heel, cover in the ledge) [19].
3. **Accessibility Analysis:** run from +Z for the top-side body and from −Z for the back-side body; green = reachable, red = not reachable from that direction [20]. Every red area must be green from the other side, or be a deliberate hand operation (the side jack).
4. **Draft Analysis:** colours faces by draft angle and finds undercuts [19]. Vertical route walls (0°) are fine on 3-axis; negative draft means an undercut.
5. **Minimum Radius Analysis:** set the maximum tool radius to the finishing ball radius (6.35 mm for 1/2", 3.175 mm for 1/4") and the minimum radius to the pocket cutter radius; anything flagged gets the tool's radius, not the designed one [21]. Check carve-to-flat blends, back contours and route corners.
6. **Surface quality** (optional): Zebra or Curvature Map on the carve before export [19].
7. **Mass:** make a custom material by copying an existing wood and setting density about 450 kg/m3 (red alder average dried weight [23]); the Properties dialog shows mass, volume and density, and the API's density is in kg/cm3 (0.00045) and mass in kg (via search summary) [22]. My estimate: roughly 1.3 to 1.7 kg for this body after carve and routes. Not sourced.
8. **Export round trip:** re-open the STEP in a new design and compare volume with the source; open the STL and look for facets on the carve; insert each DXF back into Fusion on Z = 0 and confirm closed profiles, mm units and origin (my recommendation).
9. **STEP header:** read the `FILE_SCHEMA` line to confirm AP214 or AP242 [11].

---

## Open questions for the shop (Wed 16 Dec)

Questions only; no assumptions about their setup.

1. Will your Maestro licence and 3-axis machine run a 3D surface finishing pass from an imported model? If yes, do you prefer STEP or STL, and what STL tolerance?
2. If 3D is not possible in Maestro, would you accept a 3D toolpath from another source, or should the carve be done by hand from 2D routes? (We don't write G-code; this is to plan the files.)
3. DXF: do you have a layer naming template (technology names) we should follow? One file per side, or one file with per-side layers? Splines OK, or polylines and arcs only? Which DXF version?
4. Origin and axes: which corner (or centre) is X/Y zero, and is Z zero the top of stock? Which way should the body lie on the table (neck toward X+ or Y+)?
5. Depth convention: depth from top of stock, or absolute Z?
6. Tooling: which flat bits (diameter, flute length) and ball noses do you stock? Smallest corner radius you'd like us to allow? Longest reach for a 35-40 mm cavity?
7. Hold-down: vacuum, pods, clamps or screws? Is a full-width frame with tabs right for you, or a dowelled fixture board?
8. Flip: which side first, which axis do you flip about, what dowel diameter, and how do you re-zero after the flip?
9. On the top side: carve before or after the pickup and neck routes?
10. Blank margins: how much waste around the body do you need for the frame, tabs, pins and hold-down?
11. The neck pocket has a curved (arc) floor: can you cut it from the 3D file, or should we flatten it?
12. Would a PDF depth table and a 1:1 print help your check?

---

## Sources

Fetched = page opened. Via search summary = only a search engine's summary was available (403 or not opened). For groups 32, 33 and 35 the search summary did not always say which thread a point came from, so the text cites the group; sub-letters are given only where the thread is clear from its title.

1. Autodesk Help, "Export designs" (formats list), https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-EXPORT-DESIGN.htm (fetched, undated)
2. Autodesk Fusion blog, "UPDATE Sept. 25, 2020: STEP Export stays in Fusion for personal use", https://www.autodesk.com/products/fusion-360/blog/changes-to-fusion-360-for-personal-use/ (2020, via search summary)
3. Autodesk Support, "Fusion 360 Free License Changes", https://autodesk.com/support/technical/article/Fusion-360-Free-License-Changes (search summary says dated Feb 2025; via search summary)
4. Autodesk, "Compare Autodesk Fusion for personal use vs. Autodesk Fusion" and personal-use product page, https://www.autodesk.com/products/fusion-360/personal/compare (via search summary)
5. Autodesk Fusion API, "STLExportOptions.meshRefinement Property", https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/STLExportOptions_meshRefinement.htm (via search summary; fetch returned 404)
6. Autodesk Community, "Need docs for Save As Mesh > Refinement Settings", https://forums.autodesk.com/t5/fusion-design-validate-document/need-docs-for-save-as-mesh-gt-refinement-settings/m-p/13169820 (via search summary)
7. Autodesk Help, "Export sketch as DXF", https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-BC1A5C26-F7DC-499B-8411-5C191784BA3D.htm (via search summary)
8. Autodesk Fusion API, "DXFSketchExportOptions Object" (introduced January 2025), https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_DXFSketchExportOptions.htm (fetched)
9. Autodesk Help, "Export to DXF" (Drawing), https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-EXPORT-DXF.htm (fetched)
10. Autodesk Community threads on DXF export (via search summary): "DXF fit point export problems", https://forums.autodesk.com/t5/fusion-support-forum/dxf-fit-point-export-problems/m-p/9000343 ; "Save sketch as .DXF missing projected geometry", https://forums.autodesk.com/t5/fusion-design-validate-document/save-sketch-as-dxf-missing-projected-geometry-also-fusion-dxf/td-p/9546205 ; "Missing spline when exporting sketch as DXF", https://forums.autodesk.com/t5/fusion-support-forum/missing-spline-when-exporting-sketch-as-dxf/td-p/12074429
11. Autodesk Community, "C++ addon for custom STEP export" (AP214 note), https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/c-addon-for-custom-step-export/m-p/8551703 (2019, via search summary)
12. Autodesk Help, "Extrude reference", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-EXTRUDE.htm ; 12b "Extrude a surface body" (Start options), https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-EXTRUDE.htm ; 12c "Create an offset plane", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CONSTRUCT-OFFSET-PLANE.htm (via search summary)
13. Autodesk Fusion API, "OffsetStartDefinition Object", https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_OffsetStartDefinition.htm (via search summary)
14. Autodesk Fusion blog, "Get Smart With Fusion 360 Part 5: Fillet Best Practices", https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-fillet-best-practices/ (via search summary)
15. Autodesk Fusion blog, "Sketching basics in Autodesk Fusion", https://www.autodesk.com/products/fusion-360/blog/sketching-basics-in-autodesk-fusion/ (via search summary)
16. Autodesk Fusion blog, "Designing a Bail Component in Fusion & Advanced Modeling Tips (Part 5)", https://www.autodesk.com/products/fusion-360/blog/constraints-in-fusion-2/ (via search summary)
17. Autodesk Community, "Guitar design and manufacture using Fusion 360 and CNC" (Jeff Strater), https://forums.autodesk.com/t5/fusion-design-validate-document/guitar-design-and-manufacture-using-fusion-360-and-cnc/m-p/7216744 (2017, via search summary)
18. Autodesk Community, "Beginner question, arch top guitar model", https://forums.autodesk.com/t5/fusion-design-validate-document/beginner-question-arch-top-guitar-model/m-p/5592351 (2015-2017, via search summary)
19. Autodesk Help, "Analysis tools", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INSPECT-TOOLS.htm (fetched)
20. Autodesk Help, "Evaluate the accessibility", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-ACCESSIBILITY-ANALYSIS.htm and "Accessibility Analysis reference", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-ACCESSIBILITY-ANALYSIS.htm (via search summary)
21. Autodesk Help, "Analyze minimum tool radius", https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MINIMUM-RADIUS-ANALYSIS.htm (fetched)
22. Autodesk Fusion API, "PhysicalProperties.density", https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/PhysicalProperties_density.htm ; Autodesk Community, "How to assign a new weight (mass) to a component", https://forums.autodesk.com/t5/fusion-design-validate-document/how-to-assign-a-new-weight-mass-to-a-component/m-p/9774830 ; "Add and edit custom material through API", https://forums.autodesk.com/t5/fusion-api-and-scripts/add-and-edit-custom-material-trough-api/m-p/10045985 (via search summary)
23. The Wood Database, "Red Alder", https://www.wood-database.com/red-alder/ (fetched)
24. SCM, "Software for CNC programming" (machining centres for panel and solid wood), https://www.scmgroup.com/en_US/scmwood/products/maestro-digital-systems/software.c102273/cnc-machining-centers-for-panel-and-solid-wood.102275 (fetched, undated)
25. SCM, "maestro lab", https://scmgroup.com/en/scmwood/landing-wood/maestro-lab (fetched, undated)
26. SCM, "Software for drilling solutions" (Maestro 3D description), https://www.scmgroup.com/en/scmwood/products/maestro-digital-systems/software.c102273/drilling-solutions.102276 (via search summary)
27. UQ Innovate (University of Queensland), "TU-036-A Maestro CAM Part 1 - Getting Started", https://makerspace.uq.edu.au/files/2136/TU-036-A%20Maestro%20CAM%20part%201%20-%20Getting%20Started.pdf (fetched, undated)
28. Wood Designer, "SCM Maestro set up with PolyBoard / OptiNest", https://wooddesigner.org/help-centre/scm-maestro-set-up-with-polyboard-optinest/ (fetched, undated; reseller)
29. McNeel Discourse, "Testing export to SCM Maestro3D for 5 axis CNC machining", https://discourse.mcneel.com/t/testing-export-to-scm-maestro3d-for-5-axis-cnc-machining/67647 (Jul-Aug 2018, fetched)
30. MecSoft RhinoCAM 2026 help, "Flip Machining, Wood" (KOZM Guitars method), https://mecsoftcorp.github.io/RhinoCAM-2026/WebHelp/flip-machining-wood.html (fetched); 30b MecSoft, "The Bottom Side Machining Job", https://mecsoft.com/?p=19741 (via search summary)
31. Instructables, "How to Design an Acoustic Guitar in Fusion 360 Using a Parametric Modeling Project", https://www.instructables.com/How-to-Design-an-Acoustic-Guitar-in-Fusion-360-Usi (via search summary)
32. Carbide 3D Community (via search summary): 32a "2 Sided Machining (Guitar)", https://community.carbide3d.com/t/2-sided-machining-guitar/15219 ; 32b "Rotation error when flipping stock", https://community.carbide3d.com/t/rotation-error-when-flipping-stock/15236 ; 32c "Build Log: Ampeg AEB/AMB inspired 5 String Bass", https://community.carbide3d.com/t/build-log-ampeg-aeb-amb-inspired-5-string-bass/73549?page=2
33. Tool reach and bit choice (via search summary): 33a Carbide 3D, "Electric Guitar Pockets", https://community.carbide3d.com/t/electric-guitar-pockets/75389 ; 33b Onefinity forum, "Profile cutting", https://forum.onefinitycnc.com/t/profile-cutting/22108 ; 33c TalkBass, "Essential bits for the CNC noob", https://www.talkbass.com/threads/essential-bits-for-the-cnc-noob.1674289/ ; 33d Luthiers Forum, https://www.luthiersforum.com/forum/viewtopic.php?p=379948
34. Modern Machine Shop, "Basic Math For Ballnose Tools", https://mmsonline.com/articles/basic-math-for-ballnose-tools ; 34b Calculator Academy, "Scallop height calculator", https://calculator.academy/scallop-height-calculator/ (via search summary)
35. Carved-top finishing anecdotes (via search summary): 35a Luthiers Forum, https://www.luthiersforum.com/forum/viewtopic.php?p=365960 ; 35b Luthiers Forum, https://www.luthiersforum.com/forum/viewtopic.php?p=365946 ; 35c Sawmill Creek, "Roughing pass or no roughing pass for 3D project", https://sawmillcreek.org/archive/index.php/t-287197.html ; 35d IndustryArena, "Radius dish carve estimated 13 hours", https://en.industryarena.com/forum/radius-dish-carve-estimated-13-hours--434972.html
