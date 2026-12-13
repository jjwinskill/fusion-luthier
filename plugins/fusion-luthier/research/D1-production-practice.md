# D1: How professionals and factories cut solid bodies, carved tops and bolt-on necks

Researcher D1, round three. Written 13 Dec 2026. Topic: production and professional CNC (computer numerical control) practice for solid electric guitar bodies, carved tops and bolt-on necks, set against the Strater-based items in the playbook.

Citations are [n], listed under Sources at the end, each tagged [read], [snippet] or [blocked]. Round one and two sources are cited as [B2·n], [C1·n], [C0]. "My judgement" marks advice no source gives. Inches are converted to mm, with the source's inches in brackets.

**Access notes.** WebFetch got HTTP 403 from Woodworking Network, PRS's EU blog, Modern Machine Shop and Warmoth. Woodworking Network, PRS and Modern Machine Shop opened in the browser pane and were read in full. TalkBass and Warmoth.com showed a Cloudflare bot check in the browser pane too, and I did not try to get past it. No YouTube transcripts were read: the factory-tour videos (Premier Guitar, Fender, Music Man) are cited only from their text pages or search excerpts. **Downloads: none.** No files were saved.

**How old the sources are.** Most professional detail is 2005–2016: Taylor 2005, Thorn 2006, PRS forum 2010, Gibson (posted 2011, interview a few years older), Music Man 2014, PRS blog 2016, Haynes 2016. Fender's Custom Shop source is about 1999. The machines have changed since, but the cutters, the fixtures and the hand work they describe are the parts that matter to us.

---

## 1. Summary

The findings that would change our model, cut files or checks, most important first.

1. **Professionals finish carved tops with big ball-nose cutters, not flat end mills.**
   - PRS: a 38.1 mm (1.5") ball at about 2.54 mm (0.100") stepover, in an outside-in scallop path, climb cut, about 6 minutes a top [2].
   - Ron Thorn: a 25.4 mm (1") ball over the whole top, leaving 0.10 mm (0.004") cusps; hand sanding then takes off about 0.38 mm (0.015") [5].
   - Gibson: a scanned, hand-carved Les Paul top cut with a large ball nose, then hand finished and sanded [4]. The article says "6-inch", almost certainly a misprint.
   - Strater's 6.35 mm (1/4") flat end mill, limited to slopes up to 25°, was a hobby-machine choice. **Drop it as a reference.**
   - The catch for our model: **a big ball can't reach into tight hollows.** Every concave radius it has to finish (the crease scoop, the dome-to-shelf blends beside the neck pocket, the flats under the hardware) must be at least the ball's radius, or the ball leaves its own radius there. With a 25–38 mm ball that's 12.7–19 mm, not the 6.35 mm in `r_ball` today.
   - Action: run Minimum Radius Analysis at 6.35, 12.7 and 19.05 mm, and ask the shop which ball he would use.
2. **Every professional source has skilled hand sanding after the CNC, and PRS gives numbers.**
   - PRS: about 1 hour of sanding per body. One sander does 8 bodies a day. Grits go 80 → 150 → 220 → 280, and the 80 is only for maple tops, which come off the machine with tool-path marks and tear-out [1].
   - Thorn takes about 0.38 mm off by hand [5]. Music Man has a final body-sanding station for machining marks [9]. Gibson hand finishes every carved top [4]. Haynes says there's "still some hand finishing" after a 45-minute machine carve [8].
   - Plan on about 1 hour of careful sanding for our body after a ball-nose finish, and more after a flat-cutter finish.
3. **Production holds bodies on pinned vacuum fixtures, locating on holes in the part, not on tabs in a frame.**
   - Music Man traces a template, band-saws the rough outline and drills locating holes before the CNC [9].
   - Early Fender bodies show small filled locating holes [11].
   - Thorn bolts the body to a tooling plate through holes set out by an acrylic template, and uses a locating hole at the neck pocket as the datum for every other feature [5].
   - PRS carves on vacuum fixtures [2]. A professional's fixture set uses medium-density fibreboard (MDF) or phenolic plates with Viton seals, steel locating pins, and two dowels that index each fixture to the bed [12] (excerpt only).
   - Tabs (Strater's 10 × 6.35 mm every 127 mm) are a hobby method. How the shop holds the part is his call. Our files should still offer locating holes in areas that later get routed away, beside the pins in the waste.
4. **Professional tolerances in wood are ±0.025–0.13 mm (±0.001–0.005"), and the neck fit is finished by hand.**
   - Taylor holds neck pockets to ±0.025 mm (±0.001") on Fadal machining centres [6]. Gibson claims ±0.025 mm for its routers [4]. Fender's Custom Shop held ±0.13 mm (±0.005") in wood, in a room held to ±1 °F and ±2 points of humidity [7].
   - Thorn mills the heel 0.38 mm (0.015") oversize and hand-sands it to fit just before assembly, because wood moves [5].
   - Our `pocket_clr` of 0.05 mm a side is below a wood router's own tolerance. Since Josh builds the neck after the body, Thorn's method fits us: cut the pocket at nominal, make the heel a little oversize, and sand it to fit.
5. **SCM: no guitar case study found, and SCM's own page is split on 3D surfaces with 3 axes.**
   - SCM's Maestro lab page lists "3/5-axis machining on geometries and surfaces" as a basic feature, but describes the Maestro 3d module as being "on 5-axis machining centers" [16].
   - SCM's only musical-instrument case study found is Bösendorfer piano soundboards on a 5-axis Morbidelli M800 [17].
   - Elsewhere, 3D carved tops on 3-axis machines are normal professional practice: PRS on Fadal machining centres [2], Thorn on a 3-axis Haas [5], Caldwell on a 3-axis Thermwood surfacing arched tops [19]. So the machine is fine; the open question is still the shop's Maestro licence.

Also useful:
- **No professional source gives a minimum for the wood left over a control cavity under a carved top.** Neither the factories nor the boutique builders publish one. What exists is forum rules of thumb (about 6 mm (1/4") from one bass build [26]), and two practices: Les Paul-style cavities routed with angled floors so the pots sit square to the carve [26], and PRS's small "knob contours" sanded around the knobs [1]. `lid_min` stays a question for the shop.
- **Duplicating carvers came before CNC, and CNC files often come from hand-made masters.** Gibson scanned a hand-carved Les Paul top to make its CNC surface [4]. Heritage shapes domed tops on a carving machine designed by Jim Deurloo [22] (excerpt only). Joe Knaggs carved the digitizing jigs for PRS neck shapes [24] (excerpt only). That supports the playbook's approach: Josh shapes a coarse Form by eye, and the CNC copies it.
- **Wood prep in production is about stable moisture, not a facing allowance.** Music Man lets wood acclimate at least 30 days and thickness-sands bodies on a wide-belt sander [9]. Fender's Custom Shop controls the room's humidity [7]. No professional source I read gives a moisture percentage or a thickness allowance.

---

## 2. Findings, by question

Acronyms in this section:
- CNC: computer numerical control;
- CAM: computer-aided manufacturing;
- VMC: vertical machining centre, a metalworking-style CNC mill;
- MDF: medium-density fibreboard;
- RPM: revolutions per minute;
- IPM: inches per minute.

### 2.1 Carved-top finishing in production

| Maker | Source date | Machine | Finishing cutter | Stepover / cusp | Strategy | Time | After the CNC |
|---|---|---|---|---|---|---|---|
| PRS (Paul Reed Smith) | 2010 forum [2]; 2016 blog [1] | Fadal machining centres, vacuum fixtures [2] | 38.1 mm (1.5") ball | ~2.54 mm (0.100"); cusp ~0.05 mm (0.002") | outside-in scallop, climb cut, first passes slowed; slower over hand-carved areas [2] | ~6 min a top [2] | ~1 h sanding per body, 80 → 150 → 220 → 280; air-powered dual-action sanders; drills for the knob contours [1] |
| Gibson (Les Paul) | posted 2011 [4] | six CNC routers at Nashville, one a four-head Northwood with two 1.5 × 3 m (5 × 10 ft) tables; Mastercam | "large ball-nosed end mill" (printed as 6-inch, likely a misprint) | not given | top surface from a scan of a hand-carved Les Paul | not given | "hand finish and sand them" [4] |
| Thorn Custom Guitars (boutique) | 2006 [5] | Haas VF-0E 3-axis VMC, 8,000 RPM, Onsrud downcut cutters | 25.4 mm (1") ball | cusp 0.10 mm (0.004"); implied stepover ≈ 3.2 mm (my calculation, s ≈ √(8Rh)) | Mastercam 3-axis paths | not given | hand sanding removes ~0.38 mm (0.015") before spraying |
| Haynes Guitars (boutique; also cuts bodies and necks for other luthiers) | 2016 [8] | Felder Format Profit H08, Alphacam | not given | not given | not given | carved top ~45 min; 2D front and back ~30 min | "still some hand finishing" |
| Andrew Caldwell Co. (job shop for Nashville builders) | 2011 [19] | Thermwood Model 40, 3-axis, Mastercam | not given | not given | Mastercam surfacing and finishing paths "for surfacing the arched top" | not given | not given |
| Music Man | 2014 [9] | not named | not given | not given | not given | not given | final body-sanding station for "subtle machining marks" |

**What this says:**
- **Ball or bull nose?** Every professional who names a cutter uses a ball nose, and a large one: 25–38 mm. No professional source mentions a bull nose (a flat cutter with a corner radius) for a guitar top. One hobby post says a bull nose run up and down the slope can beat a ball [30] (excerpt only). Treat it as an option for the shop, not a professional practice.
- **Strategy:** the one named production strategy is PRS's outside-in scallop: constant-spacing offsets working inward from the edge, climb cut [2]. No professional guitar source names parallel, steep-and-shallow or spiral. Autodesk's help says ball and bull-nose cutters suit scallop finishing best [32] (excerpt only).
- **How many passes:** PRS's description reads as one finishing path, slowed for its first (outer) loops [2]. Nobody gives a roughing recipe.
- **Why the stepover can be so wide:** cusp height ≈ stepover² / (8 × ball radius). A 38 mm ball at 2.54 mm leaves 0.04 mm, about 1/20 of what sanding removes (Thorn takes 0.38 mm off). Production uses a big ball and a wide stepover, and then sands. Small balls at tiny stepovers (the hobby norm of a 12.7 mm (1/2") ball at 0.19–0.38 mm (0.0075–0.015") [29], excerpt only) cost hours for a cusp nobody sees after sanding.
- **Cycle times:** 6 minutes (PRS, industrial machine, big ball) [2], 45 minutes (Haynes, boutique) [8], against 1 h 22 min to 13 h in the hobby builds [C1].
- **Duplicating carvers to CNC:** Gibson's CNC top came from scanning a hand-carved original [4]. Heritage, in Gibson's old Kalamazoo building, shapes domed tops on a carving machine designed by Jim Deurloo [22] (excerpt only; date unknown). I found no dated account of when PRS or Gibson moved from copy carvers to CNC.
- **Not found:** Parker (the Fly), Knaggs, Suhr, Tom Anderson, Strandberg and Fender Custom Shop carved-top cutters.
  - Ken Parker's site says he devised the production tooling for the Wilmington, Massachusetts factory, which made about 30,000 guitars and basses [23]. *American Lutherie* #149 shows him shaping a Fly prototype with a hand plane [23]. Both are excerpts only, and neither says how production bodies were cut.
  - Knaggs: only that Joe Knaggs carved digitizing jigs at PRS [24] (excerpt).
  - I did not search Suhr, Tom Anderson, Galloup or Roberto-Venn; the budget went to sources with numbers.

### 2.2 Workholding and registration

- **Production holds the body on a dedicated vacuum fixture, located by pins in holes in the part:**
  - PRS: vacuum fixtures on Fadal machining centres [2]. Holding the part was the hardest part of the job, per the ex-employee [C1·13].
  - Music Man: each blank gets its template outline band-sawn and **locating holes drilled for the CNC** before machining [9].
  - Early Fender bodies carry small filled locating holes, the sign of pin-located fixtures; Dantzig says parts are located by eye or by pins in holes in the part [11].
  - Thorn: an acrylic template marks bolt holes in the blank, the blank bolts to a tooling plate, and **a locating hole at the neck pocket is the datum for every other feature** [5].
  - A professional's photographed fixture set: body fixtures of 19 mm (3/4") MDF with routed grooves for Viton seals and vacuum passages, a hose fitting at the edge, and steel locating pins. Neck fixtures of 19 mm phenolic with 3.2 mm (1/8") Viton O-ring cord in milled grooves. Each fixture indexes to the bed on two dowels and bolts down [12] (excerpt only; the thread is behind a bot check).
  - Taylor: bodies go into fixtures on its machining centres to cut the neck pockets [6].
- **The flip in production.** No factory source describes flipping a raw blank the way hobby builders do. Production bodies are rough-cut to shape first and then go from fixture to fixture, each one locating on the same holes in the part. The nearest professional one-off method is KOZM Guitars': two 6.35 mm (1/4") dowels fixed into the part, in areas routed later, and into a base plate, with no tabs [B2·30].
- **Tolerances:**
  - Taylor neck pockets ±0.025 mm (±0.001"); Fadal positioning ±0.005 mm (±0.0002") [6].
  - Gibson routers ±0.025 mm (±0.001"), "of course" allowing for wood's variability [4].
  - Fender Custom Shop ±0.13 mm (±0.005") in wood [7].
  - For scale, the hobby flip that was fixed reached 0.25 mm [C1·10].
  - Nobody publishes a separate tolerance for front-to-back registration.

### 2.3 Order of operations for a solid body

- **Rough outline first, then the CNC.** Music Man traces and band-saws the outline and drills locating holes, then the CNC cuts the outline and routes [9]. Heritage band-saws, then carves on its carving machine [22] (excerpt only). Neither leaves the body in a frame.
- **Which side first:** no production source says. The one-off sources are split: Strater and MecSoft cut the back first, KOZM the top first [C1·1, B2·30].
- **Routes before or after the carve:** Thorn uses one datum (the neck-pocket hole) for all features on the tooling plate [5]. Taylor cuts neck pockets on finished, assembled bodies [6]. Neither settles the order for a carved solid body.
- **Round-overs:**
  - No professional source says whether body edges are machined or done by hand on a carved solid body.
  - A non-professional forum post says Fender's CNC bodies get their edges worked by hand [28] (excerpt only).
  - PRS's sanders shape and blend the whole body, and the CNC leaves only the rough shape [1].
  - This is the shop's call; keep the fillet in the model so the shop can machine it if his path reaches.
- **Blank prep:**
  - Music Man lets wood acclimate for at least 30 days even though it arrives seasoned, and sands bodies to thickness on a wide-belt "time saver" [9].
  - Fender's Custom Shop holds the room to ±1 °F and ±2 points of humidity [7].
  - Thorn works in a climate-controlled shop, and still oversizes heels because the wood moves [5].
  - No source I read gives a target moisture content or a thickness allowance for facing.

### 2.4 Thin areas

- **Wood over the control cavity:** no factory or boutique builder publishes a minimum. What there is:
  - one bass builder left "a bit over 0.25 inch" (6.35 mm) and it held [26] (excerpt; not a professional);
  - Les Paul control cavities are routed with floors at two angles, so the pots sit square to the carve [26] (excerpt; not a professional);
  - PRS sands "knob contours" with handheld drills [1]. Those are small local carves around the knobs, so the knob area isn't simply the dome.
  - Strater's 4.8 mm is still the only measured roof cut over a hollow cavity, and it was on a benchtop machine.
- **Walls between routes:** no published minimums.
- **Tear-out at thin edges and near the neck joint:**
  - PRS: climb cut; first passes slowed; feed per tooth kept in range, since too slow burnishes and too fast tears; a deep cut at the contour line reduces rip-out, because "cutters need something to do" [2, via C1·13].
  - Thorn: downcut cutters only, so the top edge doesn't fray, at a lower feed and depth of cut [5].
  - PRS reserves its 80 grit for the maple tops' tear-out [1].
  - Full support from a vacuum fixture under the part is the production answer to thin areas [2][12]. For us, that favours cutting the top while the flat back is down on the table (my judgement).

### 2.5 Bolt-on and other necks in production

- **Taylor** (2005; bolt-on NT neck) [6]. Its neck sequence on Fadal machining centres:
  1. profile the blanks and cut them in two;
  2. cut finger joints and glue the headstock angle;
  3. dual-head rotary shaper;
  4. tuner holes and truss-rod slots;
  5. truss rods set and fillers glued by hand;
  6. cut the tops;
  7. headstock veneer;
  8. sand the 229 mm (9") radius with drums in a two-machine cell;
  9. profile, fret, chamfer the frets and slot the nut;
  10. glue on the heel block;
  11. profile the backs.
  - Bodies are laser-cut and assembled in aluminium moulds; neck pockets are cut with eight cutters to ±0.025 mm. Neck angle is set with laser-cut shims.
- **Fender Custom Shop** (about 1999) [7]: a Haas VF-4 cuts three bodies or four necks a set-up on an aluminium tooling plate, with fret-slot sawing and face-dot drilling done on the machine. Feeds went from 0.64–0.76 m/min (25–30 IPM) to 3.8–5.1 m/min (150–200 IPM). The shop makes "virtually all" its own fixtures.
- **Thorn** (set neck) [5]: a custom 10° fixture for the headstock. The heel is milled 0.38 mm (0.015") oversize and hand-sanded to fit seconds before gluing. The VMC could cut it to size, but the wood moves before assembly.
- **Warmoth** [13][14][15]:
  - says it follows Fender's USA vintage heel and pocket dimensions [13] (excerpt; the site is behind a bot check);
  - finishes are seldom thicker than 0.30 mm (0.012") [13] (excerpt).
  - Owners describe the fit as snug to press-fit, and report CNC heels and pockets that rarely fit without some sanding, and one pocket 17.5 mm deep against 16 mm [15] (excerpts; owners, not Warmoth).
  - The forum thread asking Warmoth's tolerances has no staff answer [14].
- **What stays hand work on necks:** the back carve's final shape (Yamaha says the underside curve is shaped by hand after machining [27], excerpt only); Music Man's final neck-sanding station [9]; fret ends, dots and setup.
- **Not found:** Musikraft and Strandberg (one search, nothing).

### 2.6 SCM specifically

- **No SCM case study for guitars or guitar makers** turned up in three searches of SCM's site and the trade press.
- **The nearest SCM instrument case study is Bösendorfer** [17]. A special 5-axis Morbidelli M800, used since 2016, takes piano soundboards down layer by layer. It holds up to 48 tools. CNC time is 14–17 of about 400 hours per piano. No software or tolerances are named.
- **What SCM says about 3D on 3 axes** [16]:
  - The Maestro lab page lists "3/5-axis machining on geometries and surfaces" among its basic features.
  - The Maestro 3d module is described as programming surfaces and 3D models "on 5-axis machining centers".
  - Maestro 3Drill (drilling machines) mentions "surface machining application".
  - Read together, the base software claims some surface machining on 3 axes, while the full 3D-model module is sold for 5 axes. Nothing public shows a 3-axis ball-nose finish of an imported STEP surface. B2's finding stands, now read first-hand: **the evidence points both ways, and only the shop's licence settles it.**
- **The rest of the trade does 3D tops on 3 axes routinely:** PRS on Fadal machining centres [2], Thorn on a 3-axis Haas [5], Caldwell on a 3-axis Thermwood [19]. A 3-axis SCM can physically do it.

### 2.7 Hand work after the CNC

| Shop | What people do after the machine | How much |
|---|---|---|
| PRS [1] | inspect for cracks and mineral streaks; sand toolpath marks and tear-out; shape the knob contours; supervisor checks the carve for dips and lumps | ~1 h per body; 8 bodies per sander per day; 9 months to train a sander; under 5% of bodies scrapped |
| Thorn [5] | sand off ~0.38 mm; hand-fit the heel; spray, assemble, set up | not given |
| Gibson [4] | hand finish and sand the carved top | not given; "much less effort" than before the CNC |
| Music Man [9] | final body sanding for machining marks; final neck sanding; inlay dots; fret ends | not given |
| Haynes [8] | "some hand finishing" | not given; machine time ~45 min a carved top |
| Huss & Dalton (acoustic) [21] | building and binding the body; all finishing; setup | not given |

---

## 3. What it changes for us

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (drawing exchange format), STEP (standard for the exchange of product model data), PDF (portable document format).

### 3.1 Strater vs professional practice

| Playbook item (section) | Strater's choice | What professionals do | Verdict |
|---|---|---|---|
| `r_ball` 6.35 mm, with the note "Strater finished with a 1/4" flat, slopes ≤ 25° only" (1.3) | 6.35 mm (1/4") flat end mill for the finish, 25° limit; steeper areas left rough and sanded [C0] | a ball nose over the whole top, 25.4–38.1 mm (1–1.5") [2][5]; Gibson "large" [4]; hobby shops 12.7 mm (1/2") [29] | **Replace** the flat-mill reference with a ball-nose one. The value itself is **shop's call**: keep `r_ball` a parameter, set from the shop's tool, and check the model at 6.35, 12.7 and 19.05 mm |
| `lid_min` 3.2 mm; "Strater's roof was 4.8 mm" (1.3) | 4.8 mm (3/16") roof, survived rough and finish over the hollow [C1·1] | no published minimum anywhere; forum ~6 mm [26]; angled cavity floors so pots sit square [26]; local knob contours [1] | **Shop's call.** Strater's 4.8 mm is a hobby data point, not a standard. Keep the probe check; ask the shop for his minimum over a hollow, on his hold-down |
| 3D roof following the top as a fallback (1.9) | cavity roof offset from the top, cleared in 3D from the back [B1·3] | no professional source; the Les Paul practice is 2.5D floors at angles [26] (excerpt) | **Keep** the flat ceiling as the plan and the 3D roof as the fallback. Add an angled flat floor as a middle option (my judgement) |
| Knob and toggle holes from the top after the carve, 3.2 mm (1/8") flat contour (1.9) | cut through the thin roof after the top finish [C1·1] | no professional source on the order; PRS sands knob contours after the CNC [1]; Thorn positions all features from one datum [5] | **Shop's call** for the order and the tool. Keep the holes as top-side features in their own sketch |
| Neck and bridge holes marked, not drilled; "drill them next time" (1.9) | marked only [C1·1] | production drills on the machine from one datum [5][7] | **Keep** the playbook's fix (drill on the machine) |
| Pickup-screw clash where the cavity crossed a pickup pocket (1.9) | lost the screw's wood [B1·3] | modelling lesson, not a cutting choice | **Keep** |
| Wire channels drilled by hand (1.9) | by hand [C1·1] | no professional source found | **Keep** (modelling) |
| Slope map banded at 25° (1.11) | his flat-mill finish limit [C0] | ball-nose finish over the whole top [2][5] | **Replace.** Band it to show where a ball-nose parallel pass gets coarse on steep ground, or drop it. Use 30° and 45° bands (my judgement). Pair it with Minimum Radius at the real ball, which matters more |
| Wood over the cavity ≥ 3.2 mm, "Strater's was 4.8" (1.11) | as `lid_min` | as `lid_min` | **Shop's call**; keep the check |
| Back first, then a dowel-pin flip (1.12) | back first; dowels through the blank into the spoilboard [B1·4, C1·1] | production: dedicated vacuum fixtures, pins in locating holes drilled in the part, often in areas later routed or hidden [5][9][11][12]; one-offs: either side first [B2·30] | **Shop's call** for side order and hold-down. **Keep** our geometry rules (one origin on the string centreline, pins on it); they apply whatever the shop chooses. Back first still suits a flat table, because the carved side can't sit flat afterwards unless a frame is left (my judgement) |
| Tabs 10 × 6.35 mm every 127 mm on the outline (1.12) | tabs, sawn off afterwards [C0] | production rough-cuts the outline first and holds by vacuum and pins; no production source mentions tabs [9][2]; KOZM pins through the part instead of tabs [B2·30] | **Replace** as a reference. Tabs, onion skin, or band-saw-then-fixture is **shop's call**. Offer pin holes in areas routed later as well as in the waste |
| Stock and facing: blank thicker than 44 mm, both faces faced (1.12) | faced on the machine first [C1·1] | thickness-sanded on a wide-belt before the CNC [9]; climate-controlled rooms [7]; 30-day acclimation [9] | **Keep** (professionals agree the blank is brought to thickness first). How (planer, wide-belt or CNC facing) is **shop's call**. Add: let the blank acclimate in the shop |
| Strater's CAM numbers: adaptive 1/4" flat, 3.8 mm steps, 0.5 mm stock; parallel finish 1/4" flat at 1.27 mm, ≤ 25°; outline 1/2" flat with tabs (1.12) | as listed [C0] | PRS 38.1 mm ball, 2.54 mm stepover, outside-in scallop, climb, ~6 min [2]; Thorn 25.4 mm ball, ~3.2 mm stepover, 0.10 mm cusp, 0.38 mm sanded [5]; Haynes 45 min a carved top [8] | **Replace** as the reference set with the professional numbers. All values are **shop's call** |
| Run times (1.12) | 1.5 h front side (Strater); hobby 1 h 22 min to 13 h [C1] | 6 min (PRS) [2]; 45 min carved top + 30 min 2D front and back (Haynes) [8] | **Replace**: lead with the professional times, and keep the hobby ones as the slow end |

### 3.2 Other changes, by playbook section

- **1.3 Parameters**
  - `r_ball`: change the note to "set from the shop's finishing ball; professionals use 25–38 mm (1–1.5") [2][5]". Keep 6.35 mm as the default until the shop answers.
  - `lid_min`: change the note to "no professional minimum found; shop's call". Strater's 4.8 mm becomes one data point.
  - `pocket_clr`: see 2.2 below.
- **1.5 Dome / 1.7 Crease and scoop**
  - The concave radius rule (`scoop_r ≥ r_ball`) becomes much stricter if the shop finishes with a big ball. Check every concave blend, not just the scoop: dome into the flat hardware rows, the Fly-style shelves beside the neck pocket, and the crease fade.
  - Anything tighter than the ball comes out at the ball's radius. Either accept that and sand, or ask for a second, smaller ball pass in those areas only.
- **1.8 Round-over:** no change to the model. Add it to the shop questions: machined by the ball, a round-over cutter, or by hand? Professional sources don't settle it [1][28].
- **1.9 Routes**
  - Offer **locating holes inside areas that get routed later** (neck pocket floor, trem route, pickup routes) as well as pins in the waste. This is the production and KOZM pattern [5][11][B2·30] and needs no frame.
  - Give the shop the neck-pocket centre as a candidate datum, as Thorn uses it [5].
- **1.11 Checks**
  - Replace the 25° slope row as in 3.1.
  - Add Minimum Radius Analysis at 12.7 and 19.05 mm alongside 6.35 mm.
  - The roof check stays, with the target "the shop's number".
- **1.12 Export**
  - Swap Strater's CAM numbers for the professional set in 3.1, all marked "shop's call".
  - Add a line to the PDF depth table: "Hand sanding after the CNC will remove about 0.3–0.4 mm; don't leave more stock than that on the top." This is Thorn's figure [5], and my judgement that it suits our top too.
- **1.12 Run times:** lead with PRS 6 min and Haynes 45 min [2][8].
- **2.2 Neck parameters**
  - `pocket_clr`: set the pocket at the heel's nominal width (0 mm clearance in the model).
  - Add `heel_over` ≈ 0.2–0.4 mm a side on the neck, to sand to fit by hand. Thorn mills 0.38 mm over [5]. Professional routers hold ±0.025–0.13 mm in wood [4][6][7], so a 0.05 mm modelled gap is lost in the noise.
  - Allow for finish in the pocket if the body is finished before the neck goes in. Warmoth quotes finishes up to 0.30 mm thick [13] (excerpt).
- **2.5 Neck CNC:** no change to the order. Add that production hand-shapes the back's final curve and sands necks at a dedicated station [9][27], so "back carve on the CNC, then hand finish" is normal, not a compromise.
- **Part 3, plan:** add a planning line for about 1 hour of careful hand sanding of the body after the CNC [1], plus the neck fit.

---

## 4. Open questions

### For the shop (the shop; SCM Maestro on a 3-axis machine)

These add to B2's list, C1's list and TODO "The shop".
1. **Finishing ball:** which diameter would you finish a carved top with? PRS used 38 mm and Thorn 25 mm, at about 2.5–3.2 mm stepover. We'll check every hollow in our model against your ball's radius.
2. **3D on your machine:** SCM lists "3/5-axis machining on geometries and surfaces" as a basic Maestro feature, but sells the Maestro 3d module for 5-axis centres. Does your licence finish an imported STEP surface on your 3-axis machine?
3. **Strategy:** scallop working in from the edge (PRS), or parallel? A second, smaller ball pass in tight hollows, or do we sand those?
4. **Hold-down and locating:** vacuum table with a spoilboard, or a fixture? Would you rather locate on holes in the body itself, in areas routed later (neck pocket, trem route), on pins in the waste, or both?
5. **Outline:** band-saw the rough shape first and then cut the outline on the machine, a frame with tabs, or an onion skin?
6. **Blank:** acclimate it in your shop for how long? Bring it to thickness on a planer, a wide-belt sander, or facing on the CNC?
7. **Wood over the cavity:** what's the thinnest roof you'd cut a carved top over, with the cavity already hollow underneath? Or should we cut the top first?
8. **Neck pocket:** what width tolerance does your machine hold in alder? We plan to cut the pocket at nominal and sand an oversize heel to fit.
9. **Stock left for sanding:** we expect to sand off about 0.3–0.4 mm by hand. Is that compatible with your finishing pass?

### Parts on hand (things to measure)

- The neck heel width, after any finish, against the pocket as cut.
- The pots' and toggle's bushings (as C1), since `lid_min` is now the shop's number and the pots set the upper limit.

### For the owner (Josh)

1. Budget about 1 hour of careful sanding for the body after the CNC (PRS's figure for a skilled sander), and more if the shop finishes with a flat cutter.
2. Neck fit: model the pocket at nominal and make the heel 0.2–0.4 mm oversize to sand to fit (Thorn's method)? Or keep a modelled 0.05 mm clearance and accept whatever the router gives?
3. If the shop's ball is large (25–38 mm), are you happy for tight hollows (the scoop and the shelf blends) to come out at the ball's radius and be sanded crisp by hand? Or should the model open them up?

---

## 5. Sources

Accessed 13 Dec 2026. "Browser pane" means WebFetch was refused and the public page was read in the browser pane.

1. PRS Guitars, "An Inside Look at PRS Body Sanding", PRS blog, 6 May 2016 (WebFetch 403 on the EU host; read in the browser pane). https://prsguitars.com/blog/post/behind_the_scenes_prs_body_sanding **[read]**
2. Trevor Lewis, Bob Garrish, Stuart Gort and others, "PRS CNC body carving", Official Luthiers Forum, Apr–May 2010. Read in full by C1 (its source 13); I used C1's notes and did not re-read it. https://www.luthiersforum.com/forum/viewtopic.php?p=365960 **[read, via C1·13]**
3. Joe Coffey, "How to Build a PRS Guitar", Premier Guitar, 30 Jul 2008 (text intro only; the four videos were not watched). https://www.premierguitar.com/how-to-build-a-prs-guitar **[read]**
4. "Gibson Guitars - How Today's Guitar Legends Are Made" (Kenny Tucker, Gibson manufacturing engineer), Woodworking Network, posted 14 Aug 2011 (WebFetch 403; browser pane). https://www.woodworkingnetwork.com/magazine/gibson-guitars-how-todays-guitar-legends-are-made **[read]**
5. Derek Korn, "CNC Machining Fuels Guitar Innovations" (Ron Thorn, Thorn Custom Guitars), Modern Machine Shop, 20 Oct 2006 (WebFetch 403; browser pane). https://www.mmsonline.com/articles/cnc-machining-fuels-guitar-innovations **[read]**
6. "Machining beautiful music" (Taylor Guitars), American Machinist, 30 Jun 2005. https://www.americanmachinist.com/features/machining-beautiful-music **[read]**
7. Haas Automation UK, Fender Custom Shop VF-4 story (Steve Boulanger, John Page), undated, about 1999. https://www.haas.co.uk/?p=808 **[read]**
8. CIMdata, "Alphacam is music to guitar maker's ears – a Vero success story" (Neil Haynes, Haynes Guitars), 28 Apr 2016. https://www.cimdata.com/en/industry-summary-articles/item/6075-alphacam-is-music-to-guitar-maker-s-ears-a-vero-success-story **[read]**
9. The Music Zoo, "Factory Tour: Ernie Ball Music Man, Part 1", 14 Mar 2014. https://themusiczoo.com/blogs/news/factory-tour-ernie-ball-music-man-part-1 **[read]**
10. Music Man factory, other pages: Premier Guitar factory-tour video (2023), https://www.premierguitar.com/videos/factory-tour/ernie-ball-music-man-2023 ; Music Man, "The Making of a Majesty" (WebFetch 403), https://www.music-man.com/blog/instruments/the-making-of-a-majesty/ ; guitarguitar visit (Nov 2025), https://www.guitarguitar.co.uk/news/142403/ **[snippet; Majesty blocked]**
11. Jol Dantzig, "Jol Dantzig's Esoterica Electrica: Tooling Up", Premier Guitar, 29 Oct 2015. https://www.premierguitar.com/pro-advice/jol-dantzigs-esoterica-electrica-tooling-up **[read]**
12. "CNC Fixtures & Tooling", TalkBass (a professional luthier photographing a colleague's 17 production fixtures, per the excerpt). Bot check in WebFetch and the browser pane, not passed. https://www.talkbass.com/threads/cnc-fixtures-tooling.1528941/ **[blocked; snippet]**
13. Warmoth, "Guitar neck fit" and FAQ pages (Fender USA vintage heel and pocket dimensions; finishes seldom over 0.012"). Bot check in WebFetch and the browser pane. https://warmoth.com/guitar-neck-fit ; https://warmoth.com/faq **[blocked; snippet]**
14. Twigman, Wyliee and others, "What tolerances does Warmoth work to?", Unofficial Warmoth forum, Apr 2012 (no staff reply, no figures). https://unofficialwarmoth.com/threads/what-tolerances-does-warmoth-work-to.19444/ **[read]**
15. Owner reports on Warmoth pocket fit: "Extremely tight pocket", Unofficial Warmoth, https://unofficialwarmoth.com/threads/extremely-tight-pocket.40866/post-519861 ; "Warmoth build fitment issues", Seymour Duncan forum, https://forum.seymourduncan.com/forum/the-guitar-shop/6069352-warmoth-build-fitment-issues **[snippet]**
16. SCM, "maestro lab" (feature list; Maestro 3d, 3Drill, pro view). https://scmgroup.com/en/scmwood/landing-wood/maestro-lab **[read]**
17. SCM, "The grand piano – a prized piece of furniture" (Bösendorfer, Morbidelli M800), undated. https://www.scmgroup.com/en/scmwood/news-events/case-studies/h159868/bosendorfer **[read]**
18. SCM searches for guitar or luthier customer stories (Morbidelli, Accord, Pratix; SCM site and trade press): nothing found. Not a source; recorded so the gap is visible.
19. Brad Walseth, "Nashville Company Caters to Country Music Stars" (Andrew Caldwell Co., Thermwood Model 40 3-axis), Woodworking Network, 14 Aug 2011 (browser pane). https://www.woodworkingnetwork.com/archived/custom/nashville-company-caters-country-music-stars **[read]**
20. "Woodworking CNC for Archtop Guitars" (Fernando Alonso Jaén, Techno LC router, RhinoCAM), Woodworking Network, 15 Aug 2011 (browser pane; little process detail, not used above). https://www.woodworkingnetwork.com/magazine/woodworking-cnc-archtop-guitars **[read]**
21. Mark Dalton, "CNC Technology in Guitar Making" (Huss & Dalton, Fadal 4020, Mastercam, vacuum hold-down), Premier Guitar, 4 Apr 2014. https://www.premierguitar.com/pro-advice/acoustic-soundboard/cnc-technology-in-guitar-making **[read]**
22. Premier Guitar, "Builder Profile: Heritage Guitar" (band saw, then a carving machine conceived by Jim Deurloo). https://www.premierguitar.com/gear/builder-profile-heritage-guitar **[snippet]**
23. Ken Parker, "A note about Parker guitars (Flys, etc.)", https://kenparkerarchtops.com/parker-flys ; Mike Doolin, "Meet Ken Parker", *American Lutherie* #149 web extras (2023), https://luth.org/?p=148194 **[snippet]**
24. Knaggs: Premier Guitar, "Knaggs Guitars", https://www.premierguitar.com/gear/knaggs-guitars ; Guitar Player, "Joe Knaggs interview" (2023), https://www.guitarplayer.com/gear/joe-knaggs-interview-2023 (digitizing jigs at PRS) **[snippet]**
25. Brian R (rbuddy), Mike_P, Freeman Keller, Chris Pile and others, "Drop Top question for Les Paul Builders", Official Luthiers Forum, Jan 2026 (top thickness; no cavity-roof numbers). https://luthiersforum.com/forum/viewtopic.php?p=747292 **[read]**
26. Control-cavity rules of thumb: "Top thickness around controls cavity", TalkBass (bot check), https://www.talkbass.com/threads/top-thickness-around-controls-cavity.1011147/ ; "Les Paul control cavity rout", thefretboard.co.uk (WebFetch 403), https://thefretboard.co.uk/discussion/82858/les-paul-control-cavity-rout **[blocked; snippet]**
27. Yamaha, "How the Electric Guitar is Made" (neck underside shaped by hand after machining). https://www.yamaha.com/en/musical_instrument_guide/electric_guitar/manufacturing/manufacturing002.html **[snippet]**
28. Fender Corona body edges: "How is this done", homerecording.com forum (not a professional), https://homerecording.com/bbs/threads/how-is-this-done.420693/ ; Wallpaper, Fender American Professional Classic factory visit, https://www.wallpaper.com/tech/fender-american-professional-classic-guitars-california-factory-visit **[snippet]**
29. Luthiers Forum excerpt: start at about 0.0075–0.015" stepover with a 1/2" ball or flat (same thread family as B2·35). https://www.luthiersforum.com/forum/viewtopic.php?p=365946 **[snippet]**
30. "Any tips for avoiding ball nose lines in the finished piece?", Carbide 3D Community (bull nose run up and down the slope; hobby). https://community.carbide3d.com/t/ball-nose-lines-in-the-finished-piece-with-3d-finish/24272 **[snippet]**
31. Mastercam, "Madtown Guitars" success story (Laguna router; fixtures). https://www.mastercam.com/success-stories/madtown-guitars/ **[snippet]**
32. Autodesk Help, "Scallop Finishing reference" (Fusion CAM: ball and bull-nose cutters best suited to scallop). https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID77067110-3D88-4DA7-B171-6B27F04CF8B3.htm **[snippet]**

**Searched, nothing usable found:** Strandberg production, Musikraft, Fender Corona round-overs, a Parker Fly production CNC account, SCM guitar case studies, the Maestro 3D module on 3 axes, a production minimum for wood over a control cavity.

**Not searched (budget):** Suhr, Tom Anderson, Galloup and Roberto-Venn CNC courses, Vectric and Techno CNC guitar case studies, *American Lutherie* back issues.

**My own calculations:**
- Thorn's implied stepover: s ≈ √(8 × R × h) = √(8 × 12.7 × 0.1016) ≈ 3.2 mm.
- PRS's cusp: 2.54² / (8 × 19.05) ≈ 0.042 mm, matching the source's 0.05 mm.
- Unit conversions throughout.
