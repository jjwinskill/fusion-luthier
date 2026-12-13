# Hardware dimensions for a true-scale top view (millimetres)

Researched 2026-12-10. Every number carries a source URL (Uniform Resource Locator) and a label:

- **VERIFIED**: I read it on the page or drawing myself.
- **APPROXIMATE**: measured by scaling a drawing, taken from a forum, a search-engine summary of a page I could not open, or a typical value.
- **ESTIMATE**: my own derivation where nothing was published. Treat it as a starting point and dry-fit before cutting.

Inches are given where the source used inches (1 in = 25.4 mm). "REF" on a manufacturer drawing means a reference dimension, not a toleranced one.

Pages I could not open: Warmoth's rout pages (HTTP 403, and the archive copy was refused), Fender parts pages (403), Tubes and More (403), and the CTS (Mouser-hosted) 450G datasheet (timed out; I used a third-party copy of the same CTS sheet instead). Where a number relies on one of these, I say so.

---

## 1. Gotoh 510TS-FE1 two-point tremolo

### Sources

- Gotoh product page: https://g-gotoh.com/product/510ts-fe1/
- Gotoh dimension drawing, PDF (Portable Document Format): https://g-gotoh.com/images/pdf/510TS-FE1-Dim.pdf (also as JPG: https://g-gotoh.com/images/510TS-FE1-Dim.jpg)
- Gotoh 510TS-FE2 product page and drawing: https://g-gotoh.com/product/510ts-fe2/ and https://g-gotoh.com/images/pdf/510TS-FE2-Dim.pdf
- Gotoh 510 series list: https://g-gotoh.com/productList/tremolo-510-series-ja/
- Gotoh 510T/510TS manual (Japanese, arm lock and stud lock only, no routing): https://g-gotoh.com/images/pdf/manual/510T-510TS-Manual-Ja.pdf
- StewMac Router Template Set for Traditional Strat Tremolo, instruction sheet i-2270 (PDF): https://www.stewmac.com/globalassets/video-and-ideas/online-resources/routing-and-templates/tremolo-routing-template-instructions/routing-template-set-for-traditional-strat-tremolo

**Gotoh publishes no routing drawing for the 510.** I checked the product page, the drawing, the manual page (https://g-gotoh.com/video-instruction/bridges-manual/) and the technical notes page. The route figures below therefore come from StewMac's template instructions (depths and placement) plus my own derivation from the Gotoh drawing.

### Product-page specs (VERIFIED, https://g-gotoh.com/product/510ts-fe1/)

| Item | Value | Label |
|---|---|---|
| String spacing (saddle pitch) | 10.8 mm | VERIFIED |
| Block height options | 37 mm or 42 mm (steel block) | VERIFIED |
| Pivot type | "2 Points (Stud Lock-PAT.)" | VERIFIED |
| Arm | A7 | VERIFIED |
| Left-handed version | available | VERIFIED |

### Baseplate outline (drawing: https://g-gotoh.com/images/pdf/510TS-FE1-Dim.pdf)

| Item | mm | Label |
|---|---|---|
| Overall width across strings, including arm boss | 83.5 | VERIFIED |
| Main plate width (symmetric about string centreline) | 73.5 (36.75 each side) | VERIFIED |
| Arm-boss extension on treble side | 10 (plate edge reaches 46.75 from centreline) | VERIFIED |
| Length along strings | 40 | VERIFIED |
| Arm boss exists only on the rear part of the plate | rear 23.5 mm; front 16.5 mm of that corner is cut away | VERIFIED |
| Plate thickness | 2.6 | VERIFIED |
| Stud-notch centre (pivot line) behind plate front edge | 3.8 | VERIFIED |

**Shape (read from the drawing, VERIFIED as a description):** a rectangle 73.5 × 40 with radiused corners; two U-shaped notches in the front (neck-side) edge, centred on the studs; a rectangular arm boss 10 mm wide on the treble side, rear 23.5 mm only; a narrow lip along the rear edge where the saddle screws pass through.

### Studs, pivot spacing and inserts (VERIFIED, same drawing)

| Item | Value | Label |
|---|---|---|
| Stud spacing | 56 mm (28 + 28, centred on the string centreline) | VERIFIED |
| Stud thread and length | M6, 23.5 mm long | VERIFIED |
| Insert (bushing) | φ10 mm × 22.5 mm, knurled | VERIFIED |
| Arm diameter | φ5.5 mm | VERIFIED |

Cross-checks:

- StewMac's Traditional Strat template set #2270 is listed for "2-3/16" (55.56mm) mounting stud spacing" and "2-7/32" (56.36mm) mounting screw spacing", and names the Gotoh Traditional Tremolo and the Wilkinson/Gotoh VS-100N. VERIFIED on https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/routing-templates/tremolo-routing-templates/. For the Gotoh, draw 56.0 mm.
- Warmoth's Gotoh 510 rout is reported as a 2.2 in (55.9 mm) stud span, drilled for a .388 in (9.86 mm) insert. APPROXIMATE: this comes from search-engine summaries of https://warmoth.com/guitar-bridge-routs, which returned 403 to me.
- A forum poster says Warmoth's American Standard route uses a 0.375 in (9.5 mm) insert hole and its Wilkinson route 0.382 in (9.7 mm). APPROXIMATE, forum: https://unofficialwarmoth.com/threads/gotoh-510-tremolo-bridge-routing-question.25370/

### String spacing, and how FE1 differs from FE2

| Item | Value | Label | Source |
|---|---|---|---|
| FE1 outer E-to-E spread (low E to high E) | 54 mm (10.8 × 5) | VERIFIED | FE1 drawing |
| FE2 outer E-to-E spread | 54 mm (10.8 × 5) | VERIFIED | https://g-gotoh.com/images/pdf/510TS-FE2-Dim.pdf |
| FE2 pivot | six screws, 56 mm outer span (11.2 × 5), on a line 4 mm behind the plate front edge (40 − 36) | VERIFIED | FE2 drawing |
| FE2 pivot screws | 3.5 mm × 25 mm wood screws | VERIFIED | FE2 drawing |
| FE2 plate, block, saddles, arm position | same as FE1 (83.5 × 40 plate, 64 × 42 block, 10.8 × 20 saddles) | VERIFIED | FE2 drawing |
| Narrow-spaced versions | "NS" prefix models: 10.5 mm saddle pitch (52.5 mm E-to-E by arithmetic) | VERIFIED (10.5 mm) | https://g-gotoh.com/productList/tremolo-510-series-ja/ |

**FE1 and FE2 differ in pivot type, not string spacing.** FE1 is the two-stud, knife-edge version (M6 studs in φ10 inserts, 56 mm apart). FE2 is the vintage six-screw version. Both use 10.8 mm saddles (54 mm E-to-E). For a narrower spread you would need an NS510 model (10.5 mm pitch).

### Saddles (VERIFIED, FE1 drawing)

| Item | mm | Label |
|---|---|---|
| Saddle width | 10.8 | VERIFIED |
| Saddle length (along strings) | 20 | VERIFIED |
| Saddle body height (side profile) | 6 | VERIFIED (the drawing's side view shows 6; I read it as height) |

The side profile has a radiused top-front corner, which is where the string breaks. That puts the witness point at the saddle's front edge.

### Placing the bridge against scale length

- **StewMac rule (VERIFIED):** for a 25-1/2 in (Fender) scale, put the template's pivot line, which is where the Wilkinson/Gotoh pivot posts go, **25-1/4 in (641.35 mm) from the front of the nut.** The nominal scale point therefore sits **1/4 in (6.35 mm) behind the stud line.** Source: StewMac sheet i-2270, https://www.stewmac.com/globalassets/video-and-ideas/online-resources/routing-and-templates/tremolo-routing-template-instructions/routing-template-set-for-traditional-strat-tremolo
- **Gotoh drawing as drawn (APPROXIMATE, scaled from the PDF at 11.6 px/mm):** saddle front edges sit about **5.6 mm (high E) to 8.1 mm (low E) behind the stud line**, with the other saddles staggered in between. The StewMac 6.35 mm rule lands close to the high-E saddle front edge, which leaves the saddles room to move back for compensation.
- For another scale, ESTIMATE: put the stud line at (scale length − 6.35 mm) from the nut and keep the same compensation room.

### Sustain block

| Item | mm | Label | Notes |
|---|---|---|---|
| Width across strings | 64 | VERIFIED | Centred on the string centreline (4.75 from the plate's bass edge + 32 = 36.75) |
| Height below plate | 42 (37 mm option exists) | VERIFIED | Product page and drawing |
| Front face behind plate front edge, where block meets plate | 17.5 (13.7 behind stud line) | VERIFIED | Side view, first 17.5 dimension; the block has a small chamfer here |
| Front face below the chamfer | about 19.5 (15.7 behind stud line) | APPROXIMATE | Scaled from the side view |
| Rear face | about 32.5 behind plate front edge (28.7 behind stud line) | APPROXIMATE | Scaled |
| Thickness along strings | about 13 (15 at the top, including the chamfer) | APPROXIMATE | Scaled from the side view; not dimensioned by Gotoh |

### Arm socket position

The arm socket on the 510 is a threaded insert with a hex nut. It hangs below the plate **outside the block, on the treble side**, so the body cavity has to clear it.

| Item | mm | Label | Source and notes |
|---|---|---|---|
| Hex nut's treble-side extent from plate bass edge | 81.65 (4.75 + 64 + 12.9), i.e. 44.9 treble of centreline | VERIFIED | Rear view dimensions |
| Gap from hex nut to plate treble edge | 1.85 | VERIFIED | Rear view |
| Hex nut's rear extent behind plate front edge | 35.0 (17.5 + 17.5), i.e. 31.2 behind stud line | VERIFIED | Side view |
| Socket centre | about 39.0 treble of string centreline; about 29.0 behind plate front edge (25.2 behind stud line) | APPROXIMATE | Scaled; the top, rear and side views agree within 0.5 mm |
| Hex nut across flats | about 12 | APPROXIMATE | Scaled |
| Insert diameter below the nut | about 8.5 | APPROXIMATE | Scaled |
| Insert depth below the plate underside | about 28 | APPROXIMATE | Scaled; the rear and side views agree |

### Coordinates for drawing (from the Gotoh drawing)

Origin is where the stud line meets the string centreline. +y runs toward the tail, +x toward the treble side.

- Plate: front edge y = −3.8; rear edge y = +36.2; main plate x = ±36.75; arm boss x = +36.75 to +46.75 for y = +12.7 to +36.2. VERIFIED
- Studs: (±28, 0). VERIFIED
- Strings at the saddles: x = ±5.4, ±16.2, ±27.0. VERIFIED (10.8 pitch)
- Nominal scale point: y ≈ +6.35. VERIFIED as StewMac's rule
- Block: x = ±32; y = +13.7 (at plate) or about +15.7 (below chamfer) to about +28.7. Edges VERIFIED, y extents partly APPROXIMATE
- Arm socket centre: about (+39.0, +25.2); hex nut envelope reaches x = +44.9 and y = +31.2. Envelope VERIFIED, centre APPROXIMATE

### Body routes

Published facts (VERIFIED, StewMac sheet i-2270, URL above, written for 25-1/2 in scale solidbodies with a template "aligned for Wilkinson/Gotoh vibrato"):

| Item | Value | Label |
|---|---|---|
| Front (top) cavity depth | rout inside the front template "to a depth of 1-1/8"" (28.6 mm) | VERIFIED |
| Rear spring cavity depth | 5/8" (15.9 mm) from the back | VERIFIED |
| Rear block cavity | from the back "to within 3/16" of guitar top" (4.8 mm of wood left under the top) | VERIFIED |
| Spring-claw screw holes | 7/16" (11.1 mm) from the back of the guitar, drilled with a 7/64" (2.8 mm) bit | VERIFIED |
| Index hole tying the two templates | 1/2" (12.7 mm) through-hole, 1/4" (6.35 mm) in from a corner of the front cavity | VERIFIED |

Related figures:

- StewMac spring-cavity cover is 3-3/8" × 5-7/16" (86 × 138 mm), with a string-hole spacing of 2-3/16" (55.5 mm). The rear cavity has to fit under it. VERIFIED: https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-guitar-parts/electric-guitar-covers-and-plates/spring-cavity-cover
- A Fender-style rear "trem rout" was measured by one forum user at W 2.23" × L 4.91" (56.6 × 124.7 mm). APPROXIMATE, forum, and for a Fender block, which is narrower than the Gotoh's 64 mm: https://unofficialwarmoth.com/threads/anyone-know-the-exact-size-of-the-route-for-tremolo-spring-cavity-cover-plate.37548
- **Cavity outlines (length and width) were not found** from Gotoh, StewMac (its templates carry them, but the web pages don't), or Warmoth (blocked).

ESTIMATE of routes for the 510TS-FE1 with the 42 mm block, in the coordinate frame above. My working: Gotoh envelope + 1 mm side clearance + swing clearance of (depth × sin of tilt), allowing about 12° of dive and 6° of pull-up. **Dive raises the rear of the plate and swings the block bottom toward the tail.**

1. **Front (top) route**, 28.6 mm deep per StewMac:
   - Block area: x = −34 to +34, y = +11.5 to +35, which is 68 × 23.5 mm.
   - Treble-side notch for the arm-socket insert: x = +34 to +46, y = +17 to +36, deepened to about 31–32 mm, because the insert reaches about 28 mm below the plate underside.
   - All of this stays hidden under the plate and its arm boss.
2. **Rear block cavity**, from the back to 4.8 mm below the top:
   - x = −36 to +36 (72 mm wide), y = +8 to +42.
   - The block bottom sits about 44 mm below the pivot, so it moves about 9 mm toward the tail in a 12° dive and about 4.6 mm forward in a 6° pull-up.
3. **Spring channel**, 15.9 mm deep from the back:
   - About 57–60 mm wide, running forward (−y) from the block cavity.
   - Total rear-cavity length about 125–130 mm, so it fits under the standard 86 × 138 mm cover with at least 4 mm of margin all round.
4. **Body thickness:**
   - With the 42 mm block and the plate floating 1.5–3 mm above the top, the block bottom sits about 39–40.5 mm below the top surface, leaving about 4–5.5 mm above the back of a 44.5 mm (1.75 in) body. ESTIMATE.
   - Use the 37 mm block for a thinner body.

---

## 2. Lollar P-90 Soapbar

### Sources

- Lollar product page: https://www.lollarguitars.com/lollar-p-90-pickups/p-90-soapbar
- Lollar dimension diagram (image on that page): https://www.lollarguitars.com/p90-pickups/Soapbar_Comparison_Diagram_Web_2up.webp
- StewMac's Lollar Soapbar P-90 (a StewMac-exclusive model): https://www.stewmac.com/electronics/pickups/shop-all-our-pickups/electric-guitar-pickups/lollar-soapbar-p-90-pickups-exclusively-for-stewmac/

### Lollar diagram (VERIFIED, read from the image)

| Item | Standard | F-spaced | Label |
|---|---|---|---|
| Cover length | 3.37 in (85.6 mm) | 3.37 in (85.6 mm) | VERIFIED |
| Cover width | 1.37 in (34.8 mm) | 1.37 in (34.8 mm) | VERIFIED |
| Cover height (top to cover rim) | 0.65 in (16.5 mm) | 0.65 in (16.5 mm) | VERIFIED |
| Overall height (pole tops to pole/screw tips below the baseplate) | 0.82 in (20.8 mm) | 0.82 in (20.8 mm) | VERIFIED |
| Pole spread, E to E | 1.97 in (50.0 mm) | 2.06 in (52.3 mm) | VERIFIED |
| Adjacent pole spacing (poles 1–2) | 0.39 in (9.9 mm) | 0.41 in (10.4 mm) | VERIFIED |
| Mounting-screw spacing (two screws through the cover, between poles 2–3 and 4–5) | 0.78 in (19.8 mm) | 0.83 in (21.1 mm) | VERIFIED |

- Positions offered: Neck, Bridge, F-Spaced Bridge. In Lollar's FAQ on the product page: "All of our Soapbar P-90 bridge pickups are available as F-spaced, except for our P-90 Staple", and "there is no need for F-spaced neck pickups". VERIFIED, product page.
- **Lollar's F-spaced version moves the mounting screws apart too** (0.83 in vs 0.78 in), so the screw holes in the body differ. VERIFIED from the diagram.
- Lollar's page does not list a separate "wide" spacing; the options are standard and F-spaced. VERIFIED.

### StewMac's Lollar listing (VERIFIED, StewMac URL above)

- Length 3.37 in (85.59 mm), width 1.37 in (34.79 mm), height 0.65 in (16.51 mm). This matches Lollar's diagram.
- Pole-piece spread "1-15/16"" (49.19 mm) for both neck and bridge. This differs slightly from Lollar's own 1.97 in (50.0 mm); the StewMac-exclusive model may be built differently, or the figures are just rounded differently.

### Baseplate and bobbin footprint

- **Not dimensioned by Lollar.**
- Scaled from Lollar's side view, the baseplate showing below the cover rim is about 2.58 in (65.6 mm) long. Pole-screw tips stick out about 0.12 in (3 mm) below the cover rim, and pole heads about 0.05 in (1.3 mm) above the cover top. APPROXIMATE (scaled from the image above).
- The bobbin and baseplate have to fit inside the cover. A generic soapbar cover (WD Music, sold by Long & McQuade) measures inside 81.4 × 30.57 mm (3-13/64 × 1-13/64 in), 14.15 mm (9/16 in) deep. Outside, it measures 85.4 × 34.6 mm (3-23/64 × 1-23/64 in) and 16.06 mm (5/8 in) tall, with mounting holes 20 mm (25/32 in) apart. This is VERIFIED for that cover (https://www.long-mcquade.com/377932/Guitars/Guitar-Accessories-Parts-Tools/WD-Music/Soap-Bar-P-90-Pickup-Cover-Black.htm), and APPROXIMATE as a ceiling for Lollar's bobbin footprint.

### Route size and depth

- **Not found from Lollar.** Its installation page (https://www.lollarguitars.com/pickup-installation-instructions) only says soapbars body-mount with wood screws. Its routing-template page (https://www.lollarguitars.com/lollar_routing_templates) has no P-90 template. StewMac's P-90 template page (https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/routing-templates/pickup-routing-template-for-p-90/) says only that depths are "etched right on the template".
- A Seymour Duncan staff member advised taking the pickup outline and adding "about a mm or so", more if the lead wire runs under the pickup. APPROXIMATE, forum: https://forum.seymourduncan.com/threads/what-are-the-dimension-for-an-sd-p90-route.333674
- ESTIMATE for a body with Strat-type string height, where the 16.5 mm cover must sit partly below the top:
  - Route about 86.6 × 35.8 mm (cover + 0.5 mm each side), corner radius about equal to the cover's.
  - Depth about 19 mm (3/4 in). A Seymour Duncan forum thread mentions 3/4 in, but only as hearsay. Adjust the depth to your string height. The pickup needs about 3 mm below the cover rim plus room for height springs.
  - If the cover sits on the top instead (Les Paul Junior-style, which needs a neck angle), the route must stay smaller than the cover: between 81.4 × 30.6 and 85.4 × 34.6 mm.

---

## 3. Switchcraft three-way toggle switch (Les Paul style)

### Sources (Switchcraft customer drawings, all dimensions in inches [mm])

- Long frame, straight (the original "tall" Les Paul switch), **12010X**: https://switchcraft.com/assets/1/24/12010X_CD.pdf
- Short frame, straight ("thin body"), **12120X**: https://switchcraft.com/assets/1/24/12120X_CD.pdf (product page: https://www.switchcraft.com/short-frame-thin-body-les-paul-style-3-way-selector-switch-pre-tinned-solder-lugs/12120x/)
- Right-angle, **12013X**: https://switchcraft.com/assets/1/24/12013X_CD.pdf
- StewMac Switchcraft toggles (tall and short): https://www.stewmac.com/electronics/components-and-parts/switches/switchcraft-toggle-switches/
- StewMac Switchcraft right-angle: https://www.stewmac.com/electronics/components-and-parts/switches/switchcraft-right-angle-toggle-switch/
- StewMac knurled toggle nut: https://www.stewmac.com/electronics/components-and-parts/knurled-toggle-switch-nut/

### Comparison (VERIFIED unless marked)

| Item | Long straight 12010X | Short straight 12120X | Right-angle 12013X |
|---|---|---|---|
| Bushing thread | 15/32-32 | 15/32-32 | 15/32-32 |
| Bushing (threaded) length | 0.205 in [5.21 mm] REF | 0.350 in [8.89 mm] REF | 0.205 in [5.21 mm] REF |
| StewMac "thread height" | 7/32 in (5.56 mm) | 11/32 in (8.74 mm) | "threaded portion" 3/16 in (4.76 mm) |
| Mounting hole (StewMac) | 1/2 in (12.70 mm) | 1/2 in (12.70 mm) | 1/2 in (12.70 mm) |
| Body depth behind panel (Switchcraft) | 1.53 in [38.8 mm] | 0.93 in [23.5 mm] | 0.86 in [21.8 mm] below panel; body lies along the panel |
| Required cavity depth (StewMac) | 1-1/2 in (38.10 mm) | 7/8 in (22.23 mm) | 13/16 in (20.64 mm) |
| Overall length, frame end to lever tip | 2.15 in [54.6 mm] | 1.72 in [43.8 mm] | lever tip 0.63 in [15.9 mm] above frame face (the drawing's 0.63 in; I read its datum as the frame face) |
| Frame width (body) | 0.75 in [18.9 mm] | 0.69 in [17.5 mm] | round frame φ0.75 in [19.1 mm]; body 0.73 in [18.6 mm] MAX wide |
| Width across mounting ears / lugs | 0.36 + 0.75 + 0.22 = 1.33 in (33.8 mm), my sum | 1.29 in [32.7 mm] | n/a |
| Stack thickness, including screw heads | 0.71 in [18.0 mm] | 0.56 in [14.3 mm] | see frame-width row |
| Footprint length along the panel | n/a | n/a | StewMac "switch length" 2 in (50.80 mm); Switchcraft 0.53 + 1.00 + 0.38 = 1.91 in (48.5 mm), my sum |
| Round collar / knurled nut OD (outside diameter) | φ0.625 in [15.88 mm] REF | φ0.625 in [15.88 mm] REF | n/a |
| Lever tip thread | #8-32, 0.25 in [6.4 mm] min full thread | #8-32, 0.28 in [7.1 mm] min full thread | #8-32, 0.25 in [6.4 mm] min full thread |
| Lever travel | 30° each side REF | 30° each side REF | 30° each side REF |

### Nut

Knurled, recessed style. VERIFIED, StewMac nut page:

- Thread 15/32-32
- OD 5/8 in (15.88 mm)
- Inner flange 1/2 in (12.70 mm), 1/8 in (3.18 mm) tall
- Overall height 3/16 in (4.76 mm)

StewMac's switches ship with a "15/32" x 32 thread recessed knurled nut" and a "Flat knurled nut". VERIFIED, StewMac toggle page.

### Maximum panel thickness

**Not published** by Switchcraft or StewMac. ESTIMATE, from bushing length minus the nut's thread engagement:

- Long frame and right-angle: about 1/8 in (3 mm) of wood or panel
- Short frame: about 1/4 in (6 mm)

This is why the toggle is usually mounted through a thin top over a back-routed cavity.

### Toggle tip (cap)

- Thread #8-32 for Switchcraft. VERIFIED: https://www.stewmac.com/stewmac-essentials/toggle-switch-knob (StewMac lists no diameters).
- Switchcraft tip for Gibson selectors: bottom 0.266 in (6.8 mm), top 0.309 in (7.8 mm), length 0.55 in (14.0 mm). APPROXIMATE: from a search-engine summary of https://www.tubesandmore.com/products/W-SC-W0X, which returned 403 to me. A buyer review there says the base measured slightly larger than drawn.

---

## 4. Switchcraft #11 long-thread mono jack

### Part numbers

- Allparts lists it as **EP-055L-000** ("Switchcraft® 11 Long Thread Input Jack"). EP-0055 is the standard-thread #11.
- Switchcraft's own long-bushing series is **L11**.

### Sources

- Switchcraft customer drawing for the standard #11 (rev F): https://www.switchcraft.com/assets/1/24/11_cd.pdf
- Switchcraft jack specification sheet (hosted by RS): https://docs.rs-online.com/28ae/0900766b8141ad99.pdf
- Switchcraft catalog page, 1/4 in enclosed jacks, same 3/8-32 hardware (hosted by DigiKey): https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2465/.25in.%20enclosed%20telephone%20jacks.pdf
- Allparts EP-055L: https://www.allparts.com/collections/allparts/products/ep-055l-switchcraft-11-long-thread-input-jack

### Dimensions

| Item | Value | Label | Source |
|---|---|---|---|
| Mounting hole | .375 in (9.53 mm) | VERIFIED | Switchcraft spec sheet; Allparts says 3/8 in (9.53 mm) |
| Thread | 3/8-32 UNEF-2A (Unified National Extra Fine) | VERIFIED | Switchcraft #11 drawing; Allparts "3/8 x 32" |
| Bushing length, standard #11 | 0.276 in (7.01 mm) | VERIFIED | Switchcraft drawing and spec sheet |
| Bushing length, L11 long | .375 in (9.53 mm) | VERIFIED | Spec sheet: "Same as Series 11*, except bushing is .375" long" |
| Allparts thread heights | standard 1/4 in (6.35 mm); long 3/8 in (9.53 mm) | VERIFIED | Allparts page |
| Max panel thickness, standard #11 | .156 in (3.96 mm) | VERIFIED | Spec sheet |
| Max panel thickness, L11 long | .25 in (6.35 mm) | VERIFIED | Spec sheet |
| Body depth behind panel | 1.00 in (25.4 mm) MAX | VERIFIED for #11; APPROXIMATE for L11 | #11 drawing; the spec sheet says L11 differs only in its bushing |
| Frame diameter | φ0.75 in (19.1 mm) | VERIFIED | #11 drawing |
| Tip-terminal reach from jack axis | 0.56 in (14.3 mm) MAX | VERIFIED | #11 drawing |
| Plug opening | φ0.25 in (6.5 mm) | VERIFIED | #11 drawing |
| Allparts overall size | 1-5/16 in L × 3/4 in W (33.3 × 19.1 mm) | VERIFIED | Allparts page |
| Hardware supplied | one P10001 locknut, one S10221 washer | VERIFIED | Spec sheet |
| Hex nut across flats | .500 in (12.70 mm) | VERIFIED on the catalog page; APPROXIMATE for #11 | Catalog page shows this for 3/8-32 jacks |
| Washer OD | .625 in (15.87 mm) MAX | VERIFIED on the catalog page; APPROXIMATE for #11 | Same catalog page |

---

## 5. CTS 500k audio-taper pot, long (3/4 in) bushing

### Sources

- CTS Series 450G Guitar Series data sheet, 01/05/10. Third-party copy (planetz.com) of the CTS sheet: https://www.planetz.com/guitar/450G_1-6-10.pdf. CTS's own copy via Mouser (https://www.mouser.com/datasheet/2/96/450g-786248.pdf) timed out for me.
- CTS Series 450 Stock Pot data sheet, the industrial version on the same 24 mm frame (DigiKey-hosted): https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2496/450%20Series%20Potentiometer.pdf
- StewMac CTS pots, including item 0117, "Long split shaft, 500K-ohm (CTS #450S 3486)": https://www.stewmac.com/electronics/components-and-parts/cts-control-pots
- Allparts EP-0686-000, CTS 500K long split shaft, via Long & McQuade: https://www.long-mcquade.com/438701/Guitars/Guitar-Accessories-Parts-Tools/All-Parts/CTS-500K-Long-Split-Shaft-Audio-Potentiometer.htm

### Dimensions

| Item | Value | Label | Source |
|---|---|---|---|
| Body diameter | Ø23.8 mm (0.937 in) | VERIFIED | 450G sheet; industrial 450 sheet gives 23.83 mm (.938 in) |
| Body depth, back to mounting surface | 11.3 mm (0.445 in) | VERIFIED | 450G sheet (industrial sheet: 11.51 mm / .453 in) |
| Depth behind panel including bent lugs | 12.7 mm (0.500 in) MAX | VERIFIED | 450G sheet |
| Terminal span (outer lugs) | 20.4 mm (0.804 in) | VERIFIED | 450G sheet |
| Centre to lug tips | 19.8 mm (0.781 in) MAX | VERIFIED | 450G sheet |
| Bushing thread | 3/8-32 UNEF (Unified National Extra Fine) | VERIFIED | 450G sheet; StewMac "3/8 x 32" |
| Standard bushing lengths | .250, .375, .500 in | VERIFIED | 450G sheet |
| **Long bushing (threaded) length** | 3/4 in (19.05 mm) | VERIFIED | StewMac "Thread height, long shaft"; Allparts "threaded section 3/4"" |
| Mounting hole | 3/8 in (9.52 mm) | VERIFIED | StewMac |
| Split knurled shaft | Ø6.00 mm (0.236 in) over the knurl, 24 teeth, knurl length 8.74 mm (0.344 in), slot 1.57 mm (0.062 in) wide | VERIFIED | 450G sheet "K - Slot & Knurled" |
| StewMac split shaft | diameter 0.235 in (5.95 mm), height 3/8 in (9.52 mm) | VERIFIED | StewMac |
| Solid shaft | 1/4 in (6.35 mm) round, or flatted (flat 9.53 mm / .375 in long, 3.96 mm / .156 in across the flat) | VERIFIED | 450G sheet; StewMac solid shaft 1/4 in (6.35 mm) |
| Shaft type, long-bushing StewMac and Allparts parts | split, knurled | VERIFIED | Both pages |
| Shaft length from mounting surface, long version | about 1-1/8 in (28.6 mm), i.e. about 3/8 in (9.5 mm) proud of the bushing | APPROXIMATE | Derived: Allparts overall 1-9/16 in (39.7 mm) minus 11.3 mm body |
| Allparts overall size | 1-9/16 in × 7/8 in (39.7 × 22.2 mm) | VERIFIED as listed | Allparts via L&M. Its 7/8 in diameter conflicts with CTS's 0.937 in; trust CTS |
| Allparts hardware | flat washer, lock washer, two hex nuts | VERIFIED | Allparts via L&M |
| Audio taper codes | 2 = 10% audio (A), 4 = 15% audio (B), and others | VERIFIED | 450G sheet. StewMac only says "CTS precision audio taper" |
| Anti-rotation (locating) lug | 2.03 mm (.080 in) above mounting surface | VERIFIED for the industrial 450 frame; APPROXIMATE for 450G | Industrial sheet. Its panel-piercing pattern puts lug slots 10.41 mm (.410 in) from the bushing centre |
| **Max panel thickness** | not published; about 14–15 mm (9/16 in) with one outer nut and washers, about 12 mm with an inner nut too | ESTIMATE | 19.05 mm bushing − about 2.4 mm nut − about 1.5 mm washers − thread margin |

---

## 6. Typical knob sizes

| Knob | Diameter | Height | Label | Source |
|---|---|---|---|---|
| Strat-style (push-on, 24-spline) | base 25 mm | 13 mm | VERIFIED (retailer listing) | https://nextgenguitars.ca/products/strat-knob-volume-24-spline-white.html |
| Strat-style (another listing) | base 26 mm, top 17 mm | 14 mm | APPROXIMATE (search summary; page returned 429) | https://www.alegree.co.uk/products/stratocaster-control-knobs |
| Telecaster dome, Gotoh VK1-19 | φ19 mm (6 mm bore) | 18.4 mm | VERIFIED (Gotoh drawing) | https://g-gotoh.com/images/pdf/VK1-19-Dim.pdf (product: https://g-gotoh.com/product/vk1-19/) |
| Telecaster dome, Fender-spec | 0.755 in (19.2 mm) | 0.73 in (18.5 mm) | APPROXIMATE (search summary; Fender's pages returned 403; I inferred that the figures came from this listing) | https://www.tubesandmore.com/node/2821/report/1298 |
| Witch hat (Kluson USA, Jazzmaster/Jaguar style) | base 1-9/64 in (28.9 mm); centre cap 29/64 in (11.6 mm) | 39/64 in (15.9 mm) | VERIFIED (retailer page quoting Kluson specs) | https://www.long-mcquade.com/375540/Guitars/Guitar-Accessories-Parts-Tools/Kluson/Witch-Hat-USA-Tone-Knob-Black.htm |
| Gibson-style speed ("hatbox") | 1.03 in (26.2 mm) | 0.49 in (12.4 mm) | VERIFIED (replica, retailer) | https://www.cbgitty.com/guitar-instrument-parts/2pc-black-gibson-tm-style-acrylic-speed-knobs |
| Gibson-style top hat / bell | about 1.0 in (25.4 mm) base | about 0.5–0.57 in (12.3–14.5 mm) | APPROXIMATE (search summaries of retailer listings; I inferred the exact listing) | https://www.amplifiedparts.com/node/40221/answer/7926 |
| "Barrel" / knurled flat-top metal | not found | not found | Not found. ESTIMATE: draw it like the Tele knob, about 19 mm diameter | n/a |

For a top view, the diameter is what matters. Witch hats are the widest at about 29 mm; Strat and speed knobs come in around 25–26 mm and Tele domes at 19 mm.

---

## 7. Schaller S-Lock strap lock

| Item | Value | Label | Source |
|---|---|---|---|
| Strap button (pin) | one size for all three screw sizes | VERIFIED | Schaller size sheet: https://schaller.info/media/6f/c3/35/1788943960/S-Locks_sizes_14_05-2025-v3.pdf |
| Button outer diameter | 12 mm | VERIFIED | Schaller "Buttons for S-Lock Classic": https://schaller.info/en/buttons-for-s-lock-classic/2409 |
| Button height | 10 mm | VERIFIED | Same page |
| Max screw-head diameter | 6.8 mm; screw hole in button 3.8 mm | VERIFIED | Same page |
| Screw S | 3.5 mm thread OD, 2.4 mm root, 18 mm long | VERIFIED | Size sheet |
| Screw M | 4.0 mm thread OD, 3.0 mm root, 22 mm long | VERIFIED | Size sheet; Thomann M set also says 4 mm × 22 mm: https://www.thomann.co.uk/schaller_security_s_locks_pin_set_m_n.htm |
| Screw L | 4.5 mm thread OD, 3.2 mm root, 27 mm long | VERIFIED | Size sheet |

Schaller notes on its page that it takes no responsibility for the accuracy of its technical drawings.

---

## Gaps to close before cutting

1. **Gotoh 510 cavity outlines.** No published routing drawing exists. The route numbers above are my estimates. Buy StewMac template #2270, which is engraved with outlines and depths and listed for Gotoh, or measure the actual bridge, especially the block's along-string thickness (scaled at about 13 mm) and the arm-socket insert.
2. **P-90 route.** Not published by Lollar. Decide whether the cover sits on the top or drops into the route, then size it from the cover (85.6 × 34.8 mm).
3. **Toggle and pot maximum panel thickness.** Not published; my figures are estimates.
4. **Warmoth figures** (2.2 in stud span, .388 in insert hole) come from search summaries only; the page blocked me.
