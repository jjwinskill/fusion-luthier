# D2: How professionals model carved bodies in CAD, and what they hand to a CNC shop

Researcher D2, round three. Written 13 Dec 2026. Topic: how production makers and established builders model carved tops and sculpted bodies in CAD (computer-aided design), how they design a carve for machining, and what CNC (computer numerical control) job shops ask customers to send. It also re-weights the playbook's Strater-based items against professional practice.

Citations are [n], listed under Sources at the end, each tagged [read], [snippet] or [blocked]. Earlier rounds are cited as [B1·n], [B2·n], [C0], [C1·n]. "My judgement" marks advice no source gives. Inches are converted to mm, with the source's inches in brackets.

**Access notes.** About 44 web calls. Warmoth's own pages, PRS's blog, Modern Machine Shop and the CNC Arena (old CNCZone) Maestro thread returned HTTP 403; I didn't work round them. SOLIDWORKS's Fender case-study PDF timed out. One file was downloaded (the MecSoft e-book, below) and read as text with Ghostscript's text extractor; nothing in it was run. SCM's Maestro manual was read as SlideShare's text layer, which carries only part of the 613 pages.

---

## 1. Summary

The findings that would change our model, cut files or checks, most important first.

1. **SCM's own Maestro manual settles several file questions** [15]. Its 3D import takes **STEP and IGES**; an assembly of solids is split into parts, and each part is **turned so its longest side runs along X and its thinnest along Z**. So our body arrives in Maestro with its 438 mm length on X, whatever our Fusion frame says. Its DXF (drawing exchange format) import reads only **2D entities**: lines, arcs, circles, ellipses, points, text, 2D polylines, lightweight polylines and 2D splines. **3D splines and 3D polylines are not imported.** DXF versions 12 to 2013 are accepted. The "advanced" layer syntax is `XLYP<face>T$<technology>$`, with faces numbered 1 upper to 6 lower. The **layer order sets the machining order**, and the depth comes from the named technology, not from the layer name [15][16]. Our depth table is therefore what the shop will key in, and our layer names are labels unless he gives us his technology names.
2. **The playbook's dome method matches professional practice in principle; Strater's cutting choices do not need to lead.** Rhino's experts model a carved top as **one oversized, low-control-point, degree-3 surface, trimmed by the outline**, with sharp features (a cutaway) cut separately and blended [5][6]. That is what a coarse T-spline Form gives in Fusion. PRS (Paul Reed Smith) designs in SOLIDWORKS and adds the carve to a layout [1][2]; Madtown (an ex-Gibson engineer) builds contours as Mastercam surfaces from simple lines [12]; Gibson's Custom Shop scanned original guitars for a reissue [4]. Class-A surfacing (automotive G2/G3 practice) appears in no guitar source; one forum view is that a guitar top's modest curvature doesn't need it [8]. **Verdict: keep the coarse Form and the numeric crease; treat Strater's finishing tool, 25° limit, roof, flip and tabs as the shop's call.**
3. **No guitar CNC job shop I could reach publishes file requirements.** Warmoth's pages are blocked to fetches; nothing public turned up for Musikraft, USACG (USA Custom Guitars), Guitar Kit Builder, Precision Guitar Kits, Crimson Guitars or the UK and EU shops. What does exist: a CAM (computer-aided manufacturing) vendor's rules (**send surfaces or solids as STEP for 3-axis work, not DXF, and avoid STL if better data exists**) [18]; a general online router shop (DXF or STEP, **no STL**, ±0.13 mm (±0.005"), 2D through-cuts only) [19]; and industry layer conventions that put the operation, and sometimes the depth, in the layer name [15][26][27]. **Ask the shop for his template; don't invent one.**
4. **Our neck-pocket clearance is tighter than a wood job shop quotes.** Taylor cuts neck pockets to ±0.025 mm (±0.001") on metal-working VMCs (vertical machining centres) in fixtures [10]. A general router shop quotes ±0.13 mm (±0.005") [19]. Warmoth-style parts vary by "a few thousandths" from hand sanding, and pairs are test-fitted [20][22]. Our `pocket_clr` is 0.05 mm a side. That's a check, not a redesign: ask the shop what he holds on a pocket, and plan the heel fit by hand (Josh makes the neck after the body anyway).
5. **Professionals check a carve before cutting with virtual tools and sections, not by eye alone.** PRS builds "a complete virtual prototype" before shop-floor work [1]. A professional archtop builder runs contour sections in X and Y to find thickness anomalies, which also gives a network of curves to check [6]. CAM vendors compare the simulated part against the model to show deviation [18]. **Add a contour map and a set of stations (sections) to the handover, and ask the shop to show Maestro's simulation.**

Also useful:
- **Maestro can recognise horizontal holes** from a DXF rectangle drawn against the panel edge: the rectangle's size gives depth and diameter, at half the panel thickness [15]. That only matters if the shop's machine has horizontal boring. Our side jack faces 45° on a curved side, so it probably stays "by hand". Ask.
- **A border instead of tabs.** A professional archtop maker cuts the outside first and leaves a continuous border about 6 mm thick and 8 mm wide, so a vacuum table still seals for the inside cut [6]. That's another option beside Strater's tabs; the shop chooses.
- **Parker Fly:** I found no public account of how the Fly body was modelled. The 1987 prototype already had the production body shape [25], and Ken Parker trained as a toolmaker [24]. Nothing says CAD was involved.

---

## 2. Findings, by topic

### 2.1 How production carved tops and sculpted bodies are modelled

Acronyms in this section: CAD (computer-aided design), CAM (computer-aided manufacturing), CNC (computer numerical control), NURBS (non-uniform rational B-splines, the standard CAD surface type), SubD (subdivision surfaces), PRS (Paul Reed Smith), VMC (vertical machining centre), DXF (drawing exchange format).

#### Software, by maker

| Maker | What the sources show | Method for the carve | Tag |
|---|---|---|---|
| **PRS** | SOLIDWORKS since 1998 for "complete guitar designs" and for tooling and fixtures [2]. About 90% of design work is in it; before that, they designed mainly in their CAM software [1]. | Start from a layout (outline, neck, bridge, pickups), then "add a carved shape to the top", then build the finished body [1]. Some designs start from an existing guitar and are tweaked [1]. Models carry design intent to contract makers where prints fail for "complex guitar shapes/carves" [1]. CNC carve, then hand sanding [29][30]; a 38 mm (1.5") ball nose on Fadal machines [C1·13]. | [read] |
| **Gibson** | Custom Shop made "3D scans of late 1950s models and exacting measurements" for the 2026 L-5 CES reissue [4]. Les Paul top workflow: nothing public found. | Scan, then rebuild (scan-to-model). How the scans were surfaced isn't said. | [read] (L-5); Les Paul [snippet] |
| **Fender** | A SOLIDWORKS case study says Fender used SOLIDWORKS to design a recent Stratocaster [3]. The PDF timed out. | Unknown. | [blocked; snippet] |
| **Taylor** (acoustic, for production context) | Drawings and cutpaths in SOLIDWORKS and Mastercam; 33 Fadal VMCs; neck pockets held to ±0.025 mm (±0.001") in fixtures [10]. | Not a carved top. | [read] |
| **Madtown Guitars** (Anthony Bragg, formerly at Gibson and Teye Guitars, where he used Mastercam; "a decade" at Gibson per a search excerpt) | Mastercam Mill on a Laguna CNC router; all programming in-house [12]. | Arm, tummy and neck-plate contours as **Mastercam Surfaces built from simple lines**; a fully drafted CAD model isn't always needed [12]. | [read] |
| **Marsh Guitars** | AutoCAD models, Vectric Cut3D and Cut2D [13]. | Not described. Two sides on jigs located by steel and aluminium dowel pins [13]. | [read] |
| **High-end μsic** (Osaka) | Fusion for design, jigs and CAM [C1·19]. | Not described. | via C1 |
| **Guitar Craft Academy Nashville** (Mark Lacey, faculty) | Rhino; outline from a traced photo; DXF exported to separate CAM [9]. | 2D only in the tutorial. | [read] |
| **Abraham Wechter** (professional builder, archtops) | Rhino; CNC [6]. | Contour sections in X and Y to find thickness anomalies; a network of curves to check before carving; "then your hands take over" [6]. | [read] |
| **Parker (Fly)** | Nothing found. Designed by Ken Parker with Larry Fishman; 1987 prototype has the production body [25]. | Unknown. | [snippet] |
| **Strandberg, Mayones, Ibanez, Ernie Ball Music Man, Fender Custom Shop** | Nothing public found in three searches (no interviews, case studies or job posts naming CAD tools or methods). | Unknown. | [snippet: none] |

What this says: the production makers that publish anything use **mainstream mechanical CAD (SOLIDWORKS) or CAM-side surfacing (Mastercam)**, and the reissue programmes use **scans of originals**. Boutique builders use Rhino, Fusion, AutoCAD or Mastercam. None publishes face counts, surfacing recipes or class-A claims.

#### Methods

- **Who's speaking.** McNeel makes Rhino. Pascal Golay and Kyle Houchens are McNeel staff and David Cockey is a long-time Rhino surfacing expert; Abraham Wechter runs Wechter Guitars. Those roles are my knowledge; the thread itself doesn't state them, except that Wechter and Mesrobian describe themselves as builders.
- **One big trimmed surface.** In McNeel's archtop thread, Pascal Golay made an **oversized main body surface and trimmed it back**, then did the cutaway cuts separately; those cuts "had to be 'semi crisp'" [5]. David Cockey says a large degree-3 surface gives **automatic curvature continuity with fewer control points** than many patches, adding that fewer points shouldn't cost the shape [5]. Abraham Wechter (a builder) advised modelling symmetric, then cutting the cutaway and blending, and called Pascal's layout excellent [5].
- **Network surfaces and contour lofts are where amateurs struggle.** A Luthiers Forum poster spent long hours on Rhino's NetworkSrf for a carved top; another warned that a network surface for the lower body "would never quite come out right" [7]. That matches B1's warning about contour lofts [B1 §2].
- **SubD (the Rhino equivalent of T-splines).** Kyle Houchens (McNeel) recommends SubD for guitar bodies and necks [5]. Cockey warns that McNeel's SubD **drops curvature to zero across a sharp crease**, which can show on a guitar top; NURBS can keep curvature next to a crease [5][6]. That is the same reasoning as the playbook's "no T-spline crease" (1.5, 1.7).
- **Scan, then surface.** Gibson's reissue work uses 3D scans [4]. Houchens describes the general path: scan, mesh, quad remesh, SubD, NURBS [6]. Another poster suggests a scan as a guide for building surfaces [6]. Our memory rules this out for the outline (trace from the gold Fly photo), so it's context only.

#### Is a coarse T-spline cage professional?

- **The principle is.** Few control points, one surface overhanging the outline, trimmed, with crisp features cut and blended afterwards: that's exactly what Rhino's experts do in NURBS [5][6]. Fusion's Form is a T-spline, which converts to a NURBS boundary model on Finish Form [B1·9]. The shop receives NURBS in a STEP file either way.
- **The tool is mainly a Fusion and concept-stage one.** Industry write-ups describe SubD and T-splines as fast concept tools, with **a deliberate NURBS rebuild for class-A production surfaces** where G2/G3 (curvature and curvature-rate continuity) and reflections matter, as on car panels [28]. No guitar source asks for that. One forum view: a guitar top has modest curvature, so any valid model that feeds CAM is enough, not class-A [8].
- **Smoothness checks professionals use:** contour sections in X and Y [6]; tangency and curvature checks after mirroring [6]; surface quality judged for a high-gloss finish, which still needs bench work [6]. Zebra and curvature maps (our 1.5, 1.11) are the same idea in Fusion.
- **My judgement:** for a wooden body that's CNC-cut, sanded and lacquered, G2 by construction (T-spline, no stars) plus Zebra and sections is professional enough. Class-A surfacing would cost far more than it adds.

### 2.2 Designing a carve for machining

Acronyms in this section: CAM (computer-aided manufacturing), CNC (computer numerical control), DXF (drawing exchange format), STEP (standard for the exchange of product model data).

- **Minimum concave radius against cutter size.** CAM can't cut a concave radius smaller than the tool's; even a negative stock allowance can't exceed the tool's smallest radius [18]. WPI's (Worcester Polytechnic Institute) Fly jig needed a chisel for a square inside corner [C1·21]. Our 1.7 and 1.11 already say this. The cutter is the shop's choice, so run Minimum Radius Analysis at his ball's radius.
- **Draft and steep areas.** Parallel finishing projects the tool straight down, so steep areas get wider real spacing and more stock left; it suits parts "more horizontal than vertical" [18]. Horizontal (Z-level) finishing suits steep walls and skips flats. CAM practice pairs the two, or runs two parallel passes 90° apart [18]. Undercuts can't be reached from above at all [B1 §7]. **So the slope threshold is a CAM setting, not a design rule.** Strater's 25° was the limit of a flat end mill on a benchtop machine [C0].
- **Flats for hardware.** CAM can "clear flats" (horizontal areas) in roughing and finishing [18]. Strater used a "horizontal" operation for the neck seat [B1·4]. No professional source contradicts building flat seats into the carve.
- **Bounding the 3D pass.** CAM contains a 3D finish with machining regions or by selecting the surfaces themselves, with "on, to or past" end conditions at the boundary [18]. That's how the shop would keep the finish inside the outline [C1·2].
- **How carve heights are specified.**
  - **Templates (traditional):** mechanical duplicating carvers followed a physical template; post-war factories mechanised carving that way; CNC came later [23]. Archtop makers still sell arching template sets for top and back [34].
  - **Contour lines (2D files):** a luthier file vendor's 2D sets include a "Contour Lines" layer only for arched or carved bodies, alongside the outline, pockets and channels [14].
  - **Sections and contour networks (3D):** Wechter's X and Y contours [6].
  - **3D model as the master:** PRS conveys carves to contract makers with the model because prints describe them poorly [1].
  - **Our case:** the STEP is the master; a contour map and station sections are the human-readable check (my judgement, built on [1][6][14]).
- **How professionals check before cutting.**
  - Virtual prototype with assembly fit [1].
  - Contour sections [6].
  - CAM simulation, comparing the simulated part against the model to show deviation [18].
  - Machining a mock-up of a new toolpath strategy to check it runs clear of clamps (Marsh) [13]. Reported here as what they do; not a recommendation for us (no test cuts).

### 2.3 What CNC job shops ask customers to send

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (drawing exchange format), DWG (AutoCAD drawing), STEP (standard for the exchange of product model data), IGES (initial graphics exchange specification), STL (stereolithography mesh), USACG (USA Custom Guitars).

**Guitar shops.** I found no published file requirements from Warmoth (pages 403 [21]), Musikraft, USACG, Guitar Kit Builder, Precision Guitar Kits, Guitar Build Company, Crimson Guitars or any EU shop. Searches returned file sellers and freelancers, not shops that cut a customer's design. **This is a real gap, not a search miss I could fix.** The nearest guitar-specific conventions:
- **GenOne Luthier Services** (sells 2D and 3D files to luthiers): DWG and DXF together; **clean, closed vector entities** with text, dimensions and extra lines stripped; layers by part and operation (body cutout, neck pocket, wiring channels, pickup pockets, and contour lines for carved bodies); 3D files as STEP [14]. Depth conventions aren't stated on the page.
- **A Mastercam guitar tutorial**: two programs, one for the top and one for the bottom [snippet in search excerpts; not used further].

**General wood and router job shops.**
- **SendCutSend** (online router service): DXF preferred, also DWG, AI, EPS and STEP; **STL not accepted**; minimum internal hole 3.2 mm (0.125"); tolerance ±0.13 mm (±0.005") in wood; 3.0–12.7 mm (0.118–0.5") thick sheet; **2D perpendicular cuts only**, no 3D contours or partial depths; small tabs about 4.8 mm (0.1875") wide left on edges [19]. Price drivers named: material, geometry, quantity, with bulk discounts [19].
- **Layer conventions on industrial machines.** Homag's WoodWOP maps DXF layer names to operations, with depth in the name for pockets (for example `V_Pocket_<depth>`) [26]. One engineering standard encodes operation, bit diameter and depth in the layer name [27]. SCM Maestro uses `XLYP<face>T$<technology>$`, and the technology holds the depth [15][16].
- **CAM vendor's view of what to receive** (MecSoft) [18]:
  - order of preference: native files, Parasolid, ACIS, **STEP**, IGES;
  - from a solid modeller (Fusion is one), ask for STEP; from a free-form surfacer (Rhino), IGES;
  - "avoid mesh data files such as STL" where better data exists;
  - **for 3-axis work, avoid DXF and DWG: "You NEED surfaces, NOT 2D drawings"**;
  - check every tolerance: CAD geometry, CAM global tolerance, arc fitting, post-processor.

**Origin, orientation, Z = 0, units.** No guitar shop source states one. Maestro: DXF on Z = 0, depth positive down from the top face, geometry keeps its position relative to the CAD origin [B2·27]; 3D imports are re-oriented longest-on-X [15]. Router shops vary on inches versus mm and ask for 1:1 [search excerpts, 19]. So: mm, 1:1, origin drawn and named, and say which face is Z = 0.

**Minimum features and pricing.** Minimum hole and inside radius follow the smallest bit [19][18]. Run time is driven by tool size, stepover and air-cutting [C1 §1]; the job shop sources add material, geometry and quantity [19].

### 2.4 Handover for two-sided work

Acronyms in this section: DXF (drawing exchange format), CAM (computer-aided manufacturing), CNC (computer numerical control).

- **Maestro numbers faces in the layer name**: 1 upper, 2 right, 3 left, 4 front, 5 rear, 6 lower, 7 and up user planes [15]. Each face with geometry needs a layer holding a rectangle of that face's size, and one `H` layer (upper face only) gives the panel thickness [15]. **So Maestro's native way to describe a two-sided panel is one file with face layers**, not necessarily two files. Whether the shop uses face 6 for a manual flip on his 3-axis router, or two programs, is his call. Ask.
- **Registration by the maker's own jigs.** Marsh holds material in jigs referenced to the bed with steel dowel pins, with aluminium pins on the jig board for the flip [13]. Wechter cuts the outside first, leaving a continuous border for vacuum [6]. Taylor locates bodies in fixtures for pocket machining [10]. **In every professional case the shop owns the fixture, pins and zero.** The designer's job is a clean model with one stated origin, which is C1's main finding [C1 §1].
- **What we should draw anyway** (B2 and C1 already list it): blank rectangle, flip axis on the string centreline, pin positions on that axis, tab or border zone, per-face operations. Offer them as a proposal; the shop may set up his own.

### 2.5 Production tolerances and first-article checks

Acronyms in this section: VMC (vertical machining centre), CNC (computer numerical control), FAI (first article inspection), CMM (coordinate measuring machine).

| Item | Number | Source |
|---|---|---|
| Neck pocket, production acoustic (VMC, fixture) | ±0.025 mm (±0.001") | Taylor [10] [read] |
| Machine positioning, same VMCs | ±0.005 mm (±0.0002"), repeat ±0.0025 mm (±0.0001") | [10] [read] |
| Online router job shop, wood | ±0.13 mm (±0.005") | SendCutSend [19] [read] |
| Warmoth-type heel width, as measured by owners | 55.56 mm (2-3/16") ±0.08 mm (±0.003"); third-party "Fender spec" heels 56.0–56.4 mm | [22] [snippet] |
| Warmoth variation | "a few thousandths" from hand sanding; body and neck ordered together are test-fitted | forum, poster not identified as staff [20] [read] |
| Pickup and control routes, bridge stud placement | **No published tolerance found** | — |

**First-article practice.** I found no guitar maker's FAI document. General practice: inspect a representative first part from each routing, with go/no-go gauges for attributes and a CMM for geometry [33] [snippet]. Guitar-specific checks that are published:
- a full virtual prototype before the shop floor [1];
- scans and "exacting measurements" of reference instruments [4];
- matched body and neck test-fitted before shipping [20];
- the neck pocket as the datum: one shop's body template locates on a hole at the pocket, from which all features are placed [snippet in search excerpts, source unclear; low weight].

**For us (my judgement):** the first article is the body itself, checked against the model with the parts on hand: the heel in the pocket, the Gotoh studs on the plate, P-90 covers in their routes, a contour gauge at the stations, and the pot bushings through the roof. That's a measurement list for the shop day, not a cut.

### 2.6 SCM Maestro, beyond B2

Acronyms in this section: DXF (drawing exchange format), STEP (standard for the exchange of product model data), IGES (initial graphics exchange specification), STL (stereolithography mesh), CAD (computer-aided design).

From SCM's "Maestro CNC User manual", Rev. 23 of 21 Jun 2021 [15] (partial text):
- **3D model import (§3.1.5):** Home > Import > Import 3D model, IGES (`.igs`, `.iges`) and STEP (`.stp`, `.step`). An assembly of several solids becomes a multi-part project. **Parts are tilted automatically: largest dimension along X, smallest along Z.**
- **STL import (§3.1.6):** a separate command. In an empty project it creates a workpiece just big enough to hold the model.
- **Solids versus surfaces:** the manual talks about solids for 3D import; it doesn't say how loose surfaces behave. Its surface-editing section can **invert a surface's normal**, and geometric property edits don't apply to 3D surfaces and curves (§3.4.11–3.4.12). **My judgement: send one closed solid**, so normals and inside/outside are unambiguous. MecSoft says the same for any CAM: solids keep the topology between faces; IGES trimmed surfaces don't [18].
- **DXF import (§3.4.6):** needs a project with a workpiece first. DXF versions 12, 13, 14, 2000, 2004, 2007, 2010, 2013. Imports Line, Circle, Arc, Polyline2D, LwPolyline, Point, Text, Ellipse, **Spline 2D**. **Doesn't import SPLINE3D or POLYLINE3D.** Layers are picked at import and mapped to a face; an XML (extensible markup language) import report can be saved.
- **Advanced DXF layers (§3.4.6.2):**
  - names start `XLY`; `P` face number; `T$name$` technology; `H` panel thickness (face 1 only, no technology, one layer only);
  - valid: `XLYP1H18`, `XLYP3T$FRESA LAMA$`; invalid: `XLYP1H18T$FORA1$`, `XLYP1TFORA1`;
  - no spaces outside the `$` signs;
  - **layer order is machining order**;
  - closed profiles can define an extruded workpiece, and closed profiles inside it become holes;
  - **profile direction matters**: with left tool compensation, clockwise and anticlockwise profiles are cut on opposite sides.
- **Horizontal holes (§3.4.6.1):** drawn as a rectangle touching the panel edge; its size gives depth and diameter; Maestro puts the hole at half the thickness.
- **Coordinates:** absolute coordinates refer to the project's 3D zero, not the face the geometry was drawn on (§3.4.11).
- **From B2, still valid:** Z positive down from the top; DXF on Z = 0; imported curves may need Join and may come in reversed [B2·27]; the technology, not the layer's depth label, sets the real depth [B2·28].
- **Field report:** one user found layer-matched operations on the top face imported fine, but horizontal holes didn't [17] [snippet].
- **Not found:** any public SCM document showing a 3-axis surface-finishing workflow, or which finishing strategies Maestro 3D offers. B2's question to the shop stands.

---

## 3. Strater vs professional practice

Each playbook item that rests on Strater ([B1·1], [B1·3], [B1·4], [C0], [C1·1]), what professionals do, and a verdict:
- **keep**: professionals agree;
- **replace**: professional practice differs and should lead;
- **shop's call**: a CAM choice that belongs to the shop, not to our model.

| # | Playbook item (section) | Strater basis | Professional practice | Verdict |
|---|---|---|---|---|
| 1 | Method: outline → blank → one sculpted surface → Split → numeric features → routes from a flat datum (1.1) | [B1·1, B1·3] | PRS: layout, then carve added to the top, then finished body in SOLIDWORKS [1]. Rhino experts: one oversized surface, trimmed, crisp cuts separate [5]. Madtown: contours as surfaces from simple lines [12]. | **keep** |
| 2 | Fully parametric: edit outline or Form and everything recomputes (1.1) | [B1·3] | PRS uses parametric CAD and top-down design for fixtures [1]. | **keep** |
| 3 | Dome as a T-spline Form from a plane, push and pull (1.5) | [B1·3] | Pros use one low-point-count degree-3 NURBS surface [5], or SubD for guitar bodies [5]; industry rebuilds SubD in NURBS only for class-A [28], which no guitar source asks for [8]. A Form is Fusion's version of the same idea. | **keep** |
| 4 | Cage 6 × 8 or 8 × 8 faces; Strater's 81 points as "known good" (1.5) | [C0] | No professional source gives a count. Cockey: fewer points, but not at the cost of the shape [5]. | **keep** (start value only; still the only number we have) |
| 5 | Plane overhanging the outline by 25 mm (1.5) | [B1 §8] | Golay's oversized surface, trimmed back [5]. | **keep** |
| 6 | Flat rows under hardware; Strater's "fairly flat area" (1.5) | [B1·3] | CAM "clear flats" in roughing and finishing [18]; no source contradicts. | **keep** |
| 7 | Smoothness: G2 by construction; Zebra; Make Uniform (1.5) | [B1·3, B1·9] | Contour sections in X and Y [6]; tangency and curvature checks [6]. No class-A practice in guitar sources [8]. | **keep**, add contour sections (see 4, 1.11) |
| 8 | No T-spline crease; crease as a numeric tool cut after the split, faded by a variable fillet (1.7) | [B1 §2, §4] | Golay: cutaway cuts separate and "semi crisp" [5]; Wechter: cut, then soften and blend [5]; Cockey: a SubD crease kills curvature next to it, NURBS doesn't [5][6]. | **keep** |
| 9 | Scoop radius at least `r_ball` (1.7) | [B1 §7] | Tool radius limits any concave radius [18]. Which ball is the shop's. | **keep** (rule); **shop's call** (the radius) |
| 10 | Routes sketched on the flat top datum, cut down by distance (1.9) | [B2 §Key findings] (B2's own, Strater consistent) | Maestro: depth from the top face, set by the technology [B2·27–28][15]. | **keep** |
| 11 | One sketch per operation, named with its depth (1.9) | [B2 §Parametric] | Maestro maps layers to technologies; layer order = machining order; depth in the name is a label [15][16]; WoodWOP puts depth in the name [26]. | **shop's call** (naming); keep one operation per layer |
| 12 | Roof over the cavity: Strater 4.8 mm; ours `lid_min` 3.2 mm (1.3, 1.9, 1.11) | [B1·3, C1·1] | No professional number found. | **shop's call** |
| 13 | Strater's offset-top cavity roof as a fallback (1.9) | [B1·3] | Needs a 3D pass inside a cavity from the back: a CAM decision. | **shop's call** |
| 14 | Knob and toggle holes cut from the top after the carve with a 1/8" end mill (1.9) | [C1·1] | Maestro picks drill or mill from the technology; drill tool chosen from hole diameter [B2·28]. | **shop's call** (we model the holes, the shop picks the cut) |
| 15 | Wire channels modelled; Strater drilled by hand (1.9) | [B1·3, C1·1] | Maestro recognises horizontal holes from edge rectangles, if the machine can bore sideways [15]. | **keep** (model them); side-boring is the shop's call |
| 16 | Slope map banded at 25° (1.11) | [C0] | 25° is a flat-end-mill limit. Pro CAM pairs parallel finishing (shallow) with Z-level finishing (steep), ball or corner-radius tools [18]; PRS used a 38 mm ball [C1·13]. | **replace** the 25° band with the shop's steep/shallow threshold; keep the slope map |
| 17 | `r_ball` 6.35 mm; Strater finished with a 1/4" flat (1.3) | [C0, C1·1] | PRS 38 mm ball at 2.54 mm stepover [C1·13]; a Mastercam shop's 25.4 mm (1") ball for contoured tops, 0.1 mm (0.004") scallops [11] [snippet]. | **shop's call** |
| 18 | Back first, then flip on dowel pins through the blank (1.12) | [B1·4, C1·1] | Shops own the fixture: Marsh's pinned jigs [13]; Wechter's outside-first border [6]; Taylor's fixtures [10]; Maestro's face numbering [15]. | **shop's call** (we still draw one origin on the string centreline, from C1) |
| 19 | Tabs 10 × 6.35 mm every 127 mm (1.12) | [C0] | A continuous 6 × 8 mm border for vacuum [6]; small edge tabs at a job shop [19]; Josh's frame idea (TODO). | **shop's call** |
| 20 | Strater's CAM numbers as reference: 1/4" flat rough and finish, 1.27 mm stepover, 3.8 mm steps (1.12) | [C0] | Industrial runs use large balls and wide stepovers [C1·13][11]. | **shop's call** (keep only as background) |
| 21 | STEP for the carve, STL backup (1.12) | B2, not Strater | Maestro imports STEP/IGES as 3D and STL separately [15]; MecSoft prefers STEP from a solid modeller and avoids STL [18]; a job shop refuses STL [19]. | **keep** (STEP primary, one closed solid; STL only if the shop asks) |
| 22 | DXF per operation, per side, Z = 0, splines checked (1.12) | B2, not Strater | Maestro reads 2D entities only, incl. 2D splines, not 3D ones; layer order = machining order; faces in the layer name [15]. | **keep** the content; file and layer layout is the **shop's call** |
| 23 | Depth table PDF (1.12) | B2 | Maestro's depths live in technologies the shop sets [15][16]; PRS sends models because prints fail on carves [1]. | **keep**, and add a contour map and stations |

Net result: of 23 items, **11 keep, 1 replace, 8 shop's call, 3 split** (keep the rule or content, leave the number or layout to the shop). Items 10 and 21–23 come from B2 rather than Strater; they're listed because they sit in the same sections. Nothing in Strater's *modelling* is contradicted by professional practice. His *cutting* choices (tool, slope limit, roof, flip order, tabs, CAM numbers) all move to the shop.

---

## 4. What it changes for us

Acronyms in this section: STEP (standard for the exchange of product model data), DXF (drawing exchange format), PDF (portable document format), CAM (computer-aided manufacturing).

| Playbook section | Action |
|---|---|
| **1.1 Method** | Add one line: this is also how Rhino's surfacing experts model a carved top (one oversized, low-point, trimmed surface, crisp features cut after) [5]; PRS works in SOLIDWORKS [1]. Strater stays as the Fusion worked example, not the authority. |
| **1.5 Dome** | Keep as written. Add: "Class-A surfacing isn't needed for a CNC-cut wooden top [8]; G2 by construction plus Zebra and sections is enough (my judgement)." Add contour sections in X and Y as a check, after Wechter [6]. |
| **1.7 Crease** | Keep. Cite [5][6] beside B1: professionals cut crisp features after the main surface and blend them. |
| **1.9 Routes** | Keep the flat-datum rule. Change the sketch-naming line to: "one operation per sketch and layer; names are labels; the shop's technology names win" [15][16]. Mark knob and toggle holes, the cavity roof and any side-boring as the shop's to choose; keep modelling them. Draw each closed profile in a consistent direction (all clockwise, say) and note it, since Maestro cuts opposite sides for opposite directions [15]. |
| **1.11 Checks** | Replace "Slope map … banded at 25°" with "Slope map banded at the shop's steep/shallow threshold (ask); 25° was Strater's flat-end-mill limit". Add **contour map and stations** (sections at the bridge, each pickup, the neck pocket, the waist and the crease) as a check and a handover sheet [1][6][14]. Add: ask the shop to run Maestro's simulation and compare it with the model [18]. |
| **1.12 Export** | 1) **STEP:** one closed solid per side frame; tell the shop Maestro will rotate it longest-on-X [15]; STL only on request [18][19]. 2) **DXF:** every entity 2D on Z = 0; no 3D splines or 3D polylines (they don't import) [15]; DXF version 2013 or older [15]; closed profiles; consistent direction. 3) **Layers:** one operation per layer, ordered in machining order; offer to rename to `XLYP<face>T$<tech>$` if the shop gives his technology names [15]. 4) **Two-sided:** offer per-side files or one file with face layers (1 upper, 6 lower) [15]; the shop picks. 5) **Strater's CAM numbers and tabs:** move under "background only; the shop decides". 6) **Depth table:** add a "face" column (1 or 6), a "direction" column, and the contour map. |
| **1.3 Parameters** | `pocket_clr` 0.05 mm a side: note that wood job shops quote ±0.13 mm [19] and production VMCs ±0.025 mm [10]; the fit is by hand (B3, C2). `r_ball` and `lid_min`: "the shop's call". |
| **1.13 Do's and don'ts** | Add "Don't send 3D curves in a DXF; Maestro drops them" and "Don't take Strater's cutting numbers as targets". |

---

## 5. Open questions

### For the shop (the shop, Wed 16 Dec)

New, beyond B2, C1 and TODO:
1. **Technology names.** Can you give us your Maestro technology names (or a sample DXF), so our layers read `XLYP1T$…$` directly? Or do you prefer to assign layers yourself at import?
2. **One file or two?** For a two-sided body, do you want one DXF with face layers (1 upper, 6 lower), or a file per side? On your 3-axis router, is face 6 cut after a manual flip in the same project?
3. **3D import.** STEP of one closed solid, or separate surfaces? Maestro turns parts longest-on-X: which way should the neck point on your table?
4. **Profile direction.** Do you want closed profiles drawn in a set direction, or do you set the compensation side yourself?
5. **Steep/shallow threshold.** What slope do you switch from parallel to Z-level (or a second pass) on a 3D finish, and with which ball or corner-radius tool? We'll band our slope map at that angle.
6. **Pocket tolerance.** What do you hold on a 2.5D pocket in hardwood: width and depth? (Our heel clearance is 0.05 mm a side.)
7. **Horizontal boring.** Does your machine have side-boring heads? If so, could it bore the jack or a wire channel, and at what angles?
8. **Simulation.** Can you show us Maestro's simulation of the 3D pass on our model before the shop day?
9. **Contour map.** Would a printed contour map and station sections help you check the carve, or do you go by the model alone?

### Parts on hand (things to measure)

- The neck heel and the pocket after cutting, with calipers, against `pocket_w` (unchanged from C1/C2).
- A contour gauge at each station on the finished body, against the station sheet.

### For the owner (Josh)

1. Accept the verdicts table: Strater's modelling method stays, his cutting choices go to the shop?
2. Contour map and station sheet in the handover: yes or no? (It's extra drawing work for Claude, but it's also Josh's post-cut check.)
3. Heel fit: plan it as a hand fit from the start, given shop tolerances?

---

## 6. Sources

Accessed 13 Dec 2026 unless noted.

1. Robert Benenato, "Paul Reed Smith (PRS) Guitars: Commitment to Innovation" (interview with Jon Wasserman, PRS R&D project engineer), SOLIDWORKS blog, 24 Apr 2014. https://blogs.solidworks.com/products/solidworks/paul-reed-smith-prs-guitars-commitment-to-innovation **[read]**
2. Brad Williamson, "PRS Guitars: Engineered for Musicians", SOLIDWORKS blog, 27 Jul 2015. https://blogs.solidworks.com/products/solidworks/prs-guitars-engineered-for-musicians/ **[read]**
3. SOLIDWORKS, Fender case study (PDF). https://files.solidworks.com/casestudies_eng/pdf/Fender_FINAL1.pdf **[blocked]** (timed out); search excerpt only: Fender used SOLIDWORKS to design a recent Stratocaster **[snippet]**
4. Phil Weller, Gibson Custom 1957 L-5 CES reissue, Guitar World, 7 Oct 2026. https://www.guitarworld.com/gear/electric-guitars/gibson-custom-1957-l5-ces-reissue **[read]**
5. Carl Mesrobian, Abraham Wechter, Pascal Golay, David Cockey, Kyle Houchens and others, "Primary surfacing (NURBS) questions (archtop guitar top)", McNeel Discourse, 2022–2023, page 1. https://discourse.mcneel.com/t/primary-surfacing-nurbs-questions-archtop-guitar-top/150508 **[read]**
6. Same thread, page 2. https://discourse.mcneel.com/t/primary-surfacing-nurbs-questions-archtop-guitar-top/150508?page=2 **[read]**
7. Luthiers Forum, carved-top modelling in Rhino (NetworkSrf). https://www.luthiersforum.com/forum/viewtopic.php?p=398123 **[snippet]**
8. McNeel Discourse search excerpts on class-A versus CNC needs for a guitar top (thread not pinned down; candidates: 150508 and "Getting to the root cause of my problems with primary surfaces", https://discourse.mcneel.com/t/getting-to-the-root-cause-of-my-problems-with-primary-surfaces/185414). **[snippet]**
9. Mark Lacey, "Tech tip: designing a guitar body using Rhinoceros", Guitar Craft Academy Nashville. https://nashville.mi.edu/tech-tip-from-mark-lacey-designing-a-guitar-body-using-rhinoceros/ **[read]**
10. "Machining beautiful music" (Taylor Guitars), American Machinist, 30 Jun 2005. https://www.americanmachinist.com/features/machining-beautiful-music **[read]**
11. "CNC Machining Fuels Guitar Innovations", Modern Machine Shop. https://mmsonline.com/articles/cnc-machining-fuels-guitar-innovations **[blocked]** (403); search excerpt: Mastercam 3-axis milling of contoured tops with a 1" ball, 0.004" scallops **[snippet]**
12. Mastercam, "Madtown Guitars" success story (Anthony Bragg). https://www.mastercam.com/success-stories/madtown-guitars/ **[read]**
13. Vectric, "Cutting Custom Guitars with Cut3D" (Joel and Gary Marsh, Marsh Guitars). https://www.vectric.com/vectric-community/case-study/CuttingCustomGuitarswithCut3D **[read]**
14. GenOne Luthier Services, "2D CNC Files – Electric Guitars". https://genone-luthier-supply.com/blogs/news/2d-cnc-files-electric-guitars **[read]**
15. SCM, "Maestro CNC User manual", Rev. 23 of 21 Jun 2021, via SlideShare (text layer read in three parts; sections 3.1.5–3.4.12 reached, not all 613 pages). https://www.slideshare.net/slideshow/maestro-editor-manual-cnc-description/269050876 **[read]**
16. Wood Designer, "SCM Maestro set up with PolyBoard / OptiNest" (reseller). https://wooddesigner.org/help-centre/scm-maestro-set-up-with-polyboard-optinest/ **[snippet]** here; read in full as [B2·28]
17. "About importing predefined dxf on SCM Maestro", CNCZone, now CNC Arena. https://en.cncarena.com/forum/thread/336388-about-importing-predefined-dxf-on-scm-maestro/ **[blocked]** (403); search excerpt only **[snippet]**
18. MecSoft, "Best Practices in 3 Axis Machining" (e-book), 2017. https://mecsoft.com/wp-content/uploads/2017/11/MecSoft-Ebook-Best-Practices-in-3-Axis-Machining.pdf **[read]**. **Downloaded:** `downloads/D2/mecsoft-3axis-ebook/MecSoft-Ebook-Best-Practices-in-3-Axis-Machining.pdf`, 2,338,522 bytes; text extracted with Ghostscript (`txtwrite`) into the scratchpad.
19. SendCutSend, "CNC routing services". https://sendcutsend.com/services/cnc-routing/ **[read]**
20. Twigman, Wyliee and others, "What tolerances does Warmoth work to?", Unofficial Warmoth forum, 2012. https://unofficialwarmoth.com/threads/what-tolerances-does-warmoth-work-to.19444/ **[read]**
21. Warmoth, "Guitar neck fit" and "Guitar body neck pockets". https://warmoth.com/guitar-neck-fit ; https://warmoth.com/guitar-body-neck-pockets **[blocked]** (403)
22. Search excerpts from Unofficial Warmoth heel and pocket threads and TalkBass (±0.003" heels; 56.0–56.4 mm third-party heels; "never fit without a little sanding"). https://unofficialwarmoth.com/threads/heel-and-neck-pocket-width.34948 ; https://www.talkbass.com/threads/neck-pocket-sizing.972002/ **[snippet]**
23. Jol Dantzig, "Esoterica Electrica: arched, carved and laminate tops", Premier Guitar. https://www.premierguitar.com/articles/24028-jol-dantzigs-esoterica-electrica-arched-carved-and-laminate-tops **[read]**
24. "Builder Profile: Ken Parker Archtops", Premier Guitar. https://www.premierguitar.com/gear/builder-profile-ken-parker-archtops **[read]** (no Fly design detail)
25. Parker Fly searches: Wikipedia "Parker Fly"; The Met, "Parker Fly" 1987 prototype. https://en.wikipedia.org/wiki/Parker_Fly ; https://www.metmuseum.org/art/collection/search/671509 **[snippet]**
26. Stiles Machinery / WoodWeb, "WoodWOP layer names to DXF geometry" (Homag). https://www.woodweb.com/images_forums_public/cad/WoodWOP_Layer_Names_to_DXF_Geometry.pdf **[snippet]**
27. CWKA Engineering, "Standard layers". https://cwka-engineering.github.io/standards/layer-organization/standard-layers.html **[snippet]**
28. SubD and T-splines versus class-A NURBS: Novedge, "Continuity in Freeform CAD…", https://novedge.com/blogs/design-news/design-software-history-continuity-in-freeform-cad-why-nurbs-patchcraft-gave-way-to-subdivision-and-t-splines ; SOLIDWORKS blog, "Surfacing with Parametric Modeling Versus Subdivision Modeling", https://blogs.solidworks.com/products/solidworks/lets-get-down-and-nerdy-surfacing-with-parametric-modeling-versus-subdivision-modeling/ ; McNeel, "SubD to NURBS workflow", https://discourse.mcneel.com/t/subd-to-nurbs-workflow/174665 **[snippet]**
29. PRS, "An Inside Look at PRS Body Sanding". https://eu.prsguitars.com/blog/post/behind_the_scenes_prs_body_sanding **[blocked]** (403); excerpt: the CNC carve comes before body sanding **[snippet]**
30. Crutchfield, "PRS Guitars USA factory tour". https://www.crutchfield.com/learn/prs-guitars-usa-factory-tour.html **[snippet]**
31. Searches for Strandberg, Mayones, Ibanez, Ernie Ball Music Man and Fender Custom Shop CAD practice (three queries, 13 Dec): no relevant result. **[snippet: none]**
32. Searches for Musikraft, USACG, Warmoth, Guitar Kit Builder, Precision Guitar Kits and Crimson Guitars custom-file services (four queries, 13 Dec): no published file requirements found. **[snippet: none]**
33. General first-article inspection, go/no-go and CMM practice (search excerpts, non-guitar). **[snippet]**
34. StewMac, "Benedetto Archtop Guitar Templates". https://www.stewmac.com/shop-by-brand/benedetto/benedetto-archtop-guitar-templates **[snippet]**

**Downloads:** one file, [18] above. No model files, no sign-ins.
