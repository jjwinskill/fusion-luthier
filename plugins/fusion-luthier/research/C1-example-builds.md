# C1: Example builds known to have worked

Researcher C1, round two. Written 13 Dec 2026. Topic: real guitars (bodies, and necks where shown) designed in Fusion or cut on a 3-axis router from a 3D model, that were actually cut. What they did, what went wrong, and what that means for our one shop day at the shop.

Citations are [n], listed under Sources at the end, each tagged [read], [snippet] or [blocked]. Round one's sources are cited as [B1·n], [B2·n], [B3·n]. "My judgement" marks advice no source gives. Inches are converted to mm with the source's inches in brackets.

**Access notes.** The Autodesk forum threads from before about 2019 are archived: they redirect to the forum index, in a normal browser too. The 2018 and 2022 Manufacture and Design threads were still live and were read in full in the browser pane. The WPI (Worcester Polytechnic Institute) wiki host vjmedia.wpi.edu answers on port 80 but times out on HTTPS (port 443) from outside, so its PDFs could not be opened or downloaded (probably campus-only); what is known about them comes from search-engine excerpts. flyclone.com sits behind a bot check, mylespaul.com behind a paid bot gate, and the OpenBuilds and Parker forum hosts no longer resolve. I did not work round any of those. No files were downloaded.

---

## 1. Summary

The findings that would change our model, files or checks, most important first.

1. **Every documented flip failure was an origin or pin geometry error, not the machine, and each one was millimetres, not tenths.** A body flipped about the stock-box centre instead of the neck centreline came out 9.7 mm (0.38") off; the two pin holes were 155.6 and 146.1 mm (6.125" and 5.75") from the "centre", and the mismatch equalled their difference [7]. Pin holes not on the work origin gave a 3.5 mm error [10]; mixed origin references between the two setups put a truss-rod slot about 2 mm off centre [6]. **Our body is an offset: its bounding-box centre sits about 2 mm to the bass side of the string centreline** (my computation from the horn C outline's knot points), so a shop that zeroes on "centre of stock" would put the back about 4 mm off the top. Our files must name one origin on the flip axis, and our checks must prove the pins sit on it. This also corrects round one: B3's "0.2–0.5 mm offset" figure is not in the threads it cites (section 4).
2. **Jeff Strater's guitar, our main reference, was cut back first, and its top was finished with a 6.35 mm (1/4") flat end mill, not a ball nose** [1]. The back op faced the blank, pocketed the control cavity and gave it a 3D-cleared roof that mirrors the top, cut the cover shelf, then drilled the indexing holes. After the flip: 3D adaptive rough, 3D parallel finish with the same flat cutter, then a 3.175 mm (1/8") flat cut the knob and switch holes *from the top through the thin roof*, and a 12.7 mm (1/2") flat cut the outline with tabs. The neck and bridge holes were only marked, and the builders said they'd drill them through next time. Round one hadn't seen this video.
3. **Leave stock to face both sides.** KozyWhiskey designed his body 39.4 mm (1.55") thick in 41.3–41.9 mm (1.625–1.65") stock, so a facing pass could true the top [2]. Griff didn't set the model's position in thicker stock and cut away too much of his top laminate [17]. Harold's flip errors were partly stock that wasn't flat or square [10]. Our 44 mm is the finished thickness; the blank must arrive thicker, and the shop must know which face the dome's 44 mm is measured from.
4. **Contain the 3D finish inside the outline, and watch thin wood near the neck.** KozyWhiskey's parallel finish ran past the body edge and grooved the sides, and he got tear-out where the body was thin near the neck joint [2]. Our Fly-style dome runs right to the round-over and our tongue under the neck is thin at its edges. Ask the shop how Maestro bounds the 3D pass, and check our thinnest walls before sending.
5. **Our planned roof over the control cavity is thinner than the only worked example.** Strater's roof was 4.8 mm (3/16") and survived a 3D rough and finish cut over an already-hollow cavity on a benchtop machine [1][B1·3]. Ours is `lid_min` 3.2 mm. That's a check to run and a question for the shop (hold-down and first-pass feed over the cavity), not a redesign.

Also useful:
- **Run times** range from 6 minutes for a PRS (Paul Reed Smith) top on an industrial machine with a 38.1 mm (1.5") ball nose [13], to 1 h 22 min for a hobby top finished with a 6.35 mm flat [2], to 13 hours when the CAM (computer-aided manufacturing) didn't suit the machine, cut to a few hours after changing software [19]. Tool size, stepover and air-cutting decide the day, not the shape.
- **Wire routes were drilled by hand on every build** [1][2][18]. One builder called his long masonry-bit route "incredibly stressful" [18]. Model them now.
- **The WPI FlyClone work was about neck and fretboard jigs, not a body carve** (excerpts only) [20–23]. It isn't a body analogue for us.

---

## 2. Findings, build by build

Acronyms in this section: CNC (computer numerical control), CAD (computer-aided design), CAM (computer-aided manufacturing), WCS (work coordinate system, the zero a program runs from), DSP (digital signal processor, here a stand-alone CNC controller), MDF (medium-density fibreboard), DOC (depth of cut), IPM (inches per minute), PRS (Paul Reed Smith).

### 2.1 Strater and Skalsky's 3D sculpted guitar, Part III: the actual cut [1] [read, video transcript]

Our main reference (B1 §3). Round one read the design and CAM videos but not the machining video.

- **Made:** the solid body (Douglas fir; ash, maple and basswood were tried, and maple was too heavy) [1][24].
- **Machine:** CNC Router Parts Benchtop PRO, 2.2 kW spindle with a VFD (variable-frequency drive) [1].
- **Software:** Fusion design and CAM [1][B1·3, B1·4].
- **Stock and prep:** blank faced on the machine as the first operation of the back side.
- **Bits:** 6.35 mm (1/4") flat end mill for almost everything, including the 3D finish; 3.175 mm (1/8") flat for the control-hole contours; 12.7 mm (1/2") flat for the outline, chosen so the spindle clears the uncut stock at depth.
- **Stepover, stepdown, feeds:** not given in Part III. Part II showed multiple 1/4" depths for 2D pockets [B1·4].
- **Operation order:**
  1. Spoilboard: indexing features cut into it first.
  2. Stock on dowels, clamped (vacuum mentioned as an option).
  3. Back: face; control-cavity pocket as a 2D cut, then a 3D clearing so its roof follows the top that will be carved later; the first pass sets the cover shelf; cavity to full depth; neck-screw holes **marked only**; indexing holes drilled.
  4. Flip onto the dowels; re-zero the tool.
  5. Top: 3D adaptive clearing, leaving a little stock; 3D parallel finish with the 1/4" flat, using the cutter's edge instead of a ball nose because the shape allowed it.
  6. Tool change to 1/8": 2D contours open the knob and switch holes through the roof into the cavity; bridge holes **marked only**.
  7. Tool change to 1/2": outline cut with tabs.
  8. Off the machine: tabs cut with flexible saws.
- **Workholding and flip:** dowels in matching holes in the stock and spoilboard; clamps.
- **Run time:** front side about 1.5 h (Part II) [B1·4].
- **Surface and sanding:** they call the body ready for sanding and finish; no times given.
- **What went wrong / do differently:** they'd drill the neck holes all the way through and drill the bridge holes, not just mark them. By hand afterwards: the wire hole between the pickups, and the electronics cover. On the forum, Strater said his first carved top was in MDF and an early run was in cheap glued-up pine, and that the model "can withstand customization" of outline and top [3] [snippet].

### 2.2 KozyWhiskey, "CNC Guitar Using Fusion 360 and a Shapeoko XL" (Instructables, Jan 2020) [2] [read in the browser pane]

- **Made:** a Tele/SG-style body with two humbuckers and a bought 25.5" neck. Single-sided: the back stayed flat, so there's no flip.
- **Machine:** Shapeoko 3 XL, run from Carbide Motion.
- **Software:** Fusion design and CAM. Cutaways made by sweeping a triangle along a line and cutting (one used a 15.9° triangle about 91 mm (3.6") long).
- **Stock and prep:** two maple boards glued and bookmatched, 508 × 381 × 41.3 mm (20 × 15 × 1.625"), measured at about 41.9 mm (1.65"). He designed the body 39.4 mm (1.55") thick so a facing pass could clean the top. WCS origin at the stock centre, lined up with the glue line.
- **Bits:** one tool for everything: Carbide 3D #201, 6.35 mm (1/4") flat, 19 mm (0.75") cutting length.
- **Stepover and feeds:** not given; the parallel finish used a "very fine" stepover.
- **Operation order and times (total 3 h 36 min):**
  1. 2D face, with extra stock offset to clear the next contour: 21 min.
  2. 2D contour, leaving a 6.35 mm (0.25") skin at the bottom: 38 min.
  3. 2D pockets (pickups, control, neck), multiple depths: 29 min.
  4. Drill the 4 neck-screw holes: 1 min.
  5. 2D pocket to remove the cutaways, leaving a little stock: 45 min.
  6. 3D parallel finish of the top with the flat bit: 1 h 22 min.
- **Workholding:** blue painter's tape on the spoilboard and the blank, superglued together. No clamps to hit.
- **Body release:** bandsaw through the skin, then a flush-trim router bit.
- **Surface and sanding:** orbital sander, 100 grit (burrs from the flat bit and grooves) then 220 and 320; water to raise the grain before dye.
- **What went wrong:**
  - The stepover was finer than needed; a coarser one would have cut the run time a lot.
  - The parallel toolpath ran past the body edges and cut small grooves that had to be sanded out.
  - Tear-out near the neck joint, where the wood under the neck connection was thin.
  - Cheap hardware: three screw heads snapped.
- **Do differently:** coarser finishing stepover; adjust the design and toolpaths. Jack hole and wire holes drilled by hand.

### 2.3 Bonakdar and Roberts, "Double-Sided Guitar Build – Edge-Glued Ash" (Carbide 3D, Aug 2025) [4] [read]

- **Made:** a Frankenstrat-style body for a friend, two-sided; plus Jim Roberts's walnut Strat/Les Paul bodies.
- **Machine:** Shapeoko.
- **Software:** Carbide Create, from a bought STL (stereolithography mesh) body scaled to size, plus SVG artwork. Some trouble "translating the G-code", fixed with tweaks (no detail).
- **Stock:** edge-glued ash.
- **Bits and feeds:** a roughing bit; 3D roughing at about 2.5 m/min (100 IPM) baseline, pushed to about 3.8 m/min (150 IPM). No stepover given.
- **Order:** 3D roughing, then 3D finishing zones isolated and run as separate passes. Front and back as two files that must be mirror images.
- **Flip and registration:** zero at the centre; flip left to right, never diagonally; index against a square, with pins for more accuracy. Squared wood alone was accurate enough for him.
- **Run time:** 3–4 h for the whole job.
- **Roberts's tip:** cut the front first, drill a small hole at the exact centre of the bridge opening, and use it as the zero for the back-pocket file.
- **Roberts's hybrid:** CNC for pockets and the rough outline; front and back contours with round-over router bits and a spindle sander, about 1 h of shaping before sanding.

### 2.4 J. Schrier, "Making an Electric Guitar" (2023) [5] [read]

A short log, little process detail.
- **Made:** a Tele-style body and a neck (no truss rod in the prototype; bought fretboard).
- **Software:** a Fusion Tele file bought on Etsy, cavities moved and parts redesigned. The neck started from an Etsy file but ended as his own design.
- **Stock:** 44.5 mm (1.75") ash block; 19 mm (3/4") maple for the neck.
- **Bits:**
  - 6.35 mm × 25.4 mm (1/4" × 1") cutting-length downcut for tight-radius interior pockets;
  - a tapered ball mill to **mark** string-through and neck-screw holes;
  - 9.5 mm × 50.8 mm (3/8" × 2") downcut for the deep pocket and the outline.
- **Two-sided neck:** no detail beyond a linked Fusion video.

### 2.5 Scott Lipsham's neck, "Two Sided Guitar Neck manufacturing" (Autodesk Manufacture forum, Mar 2022) [6] [read in the browser pane]

- **Made:** a Tele neck, two-sided, from a bought Fusion model.
- **Machine:** a generic Chinese "QuickCNC" with a RichAuto DSP controller.
- **Software:** Fusion CAM, two setups (top and back).
- **Workholding:** blank centred on a fixture board, held with tape and superglue; registration pins.
- **Order:**
  - Top (glue face): machine pin holes, face, truss-rod slot, shallow outline to headstock height, rough parallel and finish parallel on the headstock face.
  - Flip onto the pins, tape and glue down: tuner holes, outline to full depth, rough across the neck, finish along the neck.
- **What went wrong:** the truss-rod slot came out about 2 mm off centre relative to the back.
- **Causes found** (by another luthier who opened the file):
  1. the bought model wasn't centred in its own stock;
  2. one setup used a stock-box point as origin, the other a model-box point, and one finishing pass had an extra tool-orientation override, so the origin moved between setups;
  3. one side used stock "from preceding setup", the other "from solid";
  4. the fixture's pin holes had been drilled from both sides and didn't line up.
- **Fix:** one model; same stock-box corner for both setups (rotate the view, pick the diagonally opposite corner, flip the axes) or Fusion's Manufacturing Model; stock from solid on both sides; registration holes drilled **all the way through from one side**; a new fixture. Next neck: "bang on perfect".
- **Other advice in the thread:** on old stepper machines, lost steps in heavily loaded corners (a 6 mm cutter in a 6 mm-radius inside corner, in maple or ebony) and re-homing between sides also cause flip errors. Don't power the machine off between sides.

### 2.6 Evan's body, "help me figure out why I can't flip my guitar…" (Autodesk forum, Apr 2022) [7] [read in the browser pane]

- **Made:** a guitar body, two-sided, with the fixture modelled in the sketches.
- **Software:** Fusion CAM, program-generated stock box.
- **Flip:** about the Y axis, with Z flipped.
- **What went wrong:** three runs, each about 12.7 mm (half an inch) off; measured 9.7 mm (0.38").
- **Cause:**
  - the origin was the centre of the program-generated stock box, which wasn't on the guitar's neck centreline (the intended flip axis);
  - his pin holes measured 155.6 mm and 146.1 mm (6.125" and 5.75") from where he zeroed, a 9.5 mm (0.375") difference, which matched the error;
  - he set X/Y zero from the stock's centreline rather than from the zero used to drill the wasteboard index holes.
- **Advice (marked solved):** create your own origin geometry whenever you flip; X/Y zero is the zero used to drill the wasteboard holes, not anything on the stock; keep the fixture-hole toolpaths in the model; check the drilling template.
- **The rule it shows:** a pin or origin set off the flip axis by *d* puts the second side 2*d* off.

### 2.7 TOwens777's neck, "Guitar Neck – Top/Back CAM Alignment" (Autodesk Manufacture forum, 2018) [8] [read in the browser pane]

- **Plan:** top and truss-rod slot first, then flip for the back contour.
- **Advice received:**
  - A jig with tabs and stock left on all sides, so the blank stays a rectangle that registers easily (Autodesk community manager).
  - Locate the neck on fixture plates with **the same pins the fretboard locates on**, so the board ends up square to the neck centreline.
  - Add the jig to the setup's model list so 3D strategies avoid it, and use Avoid/Touch surfaces.
- **What he did:** glued end blocks to the neck blank to carry the alignment pins. No result was posted.
- **Note:** this thread doesn't contain the "back first" or "pins through the full stock" advice that round one attributed to it from an excerpt [B1·28] (section 4).

### 2.8 Carbide 3D community flip threads (2019–2026) [9][10][11][12] [all read]

**"2 Sided Machining (Guitar)", James Sturner, Shapeoko XL, Fusion, Jul 2019 [9]:**
- Two pins on the stock centreline, one at each end; zeroed at one end of the centreline. The second side skewed along X.
- Another member, Thomas Stevens, saw a 1.5° clockwise rotation after a left-right flip on two dowels.
- **Fix that worked:** plunge a 3.175 mm (1/8") hole on the centreline between the dowels and zero on it. A photo of the finished body was posted.
- **Other advice:**
  - three asymmetric dowels, so the part can only go down one way;
  - don't re-home between sides (limit switches aren't repeatable enough); reset Z only;
  - one tool, no re-zeroing: pins, bottom, then top;
  - a Fusion stock-rounding difference between metric and imperial shifted results;
  - use the newest post processor to fix arc errors.

**"Rotation error when flipping stock", Harold, ThinLine Tele, Shapeoko and Fusion, Jul 2019 [10]:**
- Setup: two 6.35 mm (1/4") dowels on Y plus six 12.7 mm (0.5") reference holes, in MDF.
- **Error:** about 3.5 mm, as a rotation about X/Y zero.
- **Causes:**
  - registration holes not aligned with the WCS origin in X and Y;
  - stock not flat or square;
  - dowels too loose in MDF;
  - cam clamps compressing the stock so it wasn't where the program assumed.
- **Fix:**
  - WCS origin on a modelled point at the stock centre;
  - stock clamped firm, sides and face squared;
  - a grid toolpath on the wasteboard to see what the machine thinks is square;
  - L-shaped reference slots in the waste to fine-tune.
- **Result:** back matched front within 0.25 mm; only minor sanding needed.
- **Carbide 3D's advice:** industry practice is one round pin and one diamond pin; add an L-shaped slot to re-probe after the flip and a hole at the opposite corner to verify.
- **Another member:** one dowel hole as X0Y0 for both sides, Z from a 1-2-3 block, and careful stock prep (square, flat) gives "virtually no XY error".

**"Electric Guitar Pockets", Kevin White, Shapeoko 4 XL, 50 school kits, Mar 2024 [11]:**
- Stock 45.7 mm (1.8"); control pocket needs 35.6 mm (1.4"), and some say 39.4 mm (1.55"). His 6.35 mm bit cut only 19 mm (0.75").
- **Long-reach options offered:**
  - 1/4" 2-flute downcut, 47.6 mm (1-7/8") cut length;
  - Cadence 1/4" extended-reach upcut, 38.1 mm (1.50") flute, relieved shank for 50.8 mm (2.00") DOC, listed at 2.0 m/min (80 IPM) feed, 1.0 m/min (40 IPM) plunge, 13,000 rpm, 40% stepover;
  - SpeTool W04022, 50.8 mm (2") cutting length, 101.6 mm (4") overall.
- **Techniques:**
  - a stepped pocket, each step offset about 0.13 mm (0.005"), so the shank doesn't rub deep down;
  - long bits magnify runout, so seat them higher in the collet (not bottomed), stop and reseat if the start sounds wrong, and retighten periodically.
- No outcome posted.

**"2 sided milling question", Dan Allen, Tele neck, Feb 2026 [12]:**
- 19 mm (3/4") MDF fixture; four 6.35 mm (1/4") pins at the blank's corners, later two on the centreline. The centrelines didn't line up either way.
- **Advice:**
  - four holes must straddle the flip axis exactly symmetrically; two must sit exactly on it; any asymmetry doubles;
  - drill the registration holes *after* the raw stock is in place, by jog or MDI (manual data input) moves, through the blank into the spoilboard, so they're on the axis by construction.
- Unresolved in the thread. No size of error was given.

### 2.9 OpenBuilds flip posts (151272, 151274, 151282, 151286, 151349) [14] [snippet; host no longer resolves]

From search excerpts only:
- **The usual workflow:** cut side A, drill the holes copied from side A into the spoilboard, insert pins, flip, re-zero Z only. If the holes are in the model and mirrored, X and Y don't need re-zeroing.
- **The fixture trap:** a fixture that isn't exactly the expected width (example 177.8 mm (7")) gives a mismatch on the flip. A part 12.7 mm (0.5") off centre on a flipped fixture gives a 25.4 mm (1") mismatch.
- **Tips:** use at least three pins; broken end mills make good pins, especially the same diameter as the cutter that drilled the holes. One member shared a Fusion test file with deliberately offset pins.
- **Don't reset position between sides.**

### 2.10 PRS factory carve, "PRS CNC body carving" (Official Luthiers Forum, 2010) [13] [read]

Both post links in the brief (p=365960 and p=365946) open the same 7-post thread. A former PRS employee describes the factory process.
- **Machine:** Fadal machining centres; vacuum fixtures.
- **Bit:** 38.1 mm (1.5") ball nose.
- **Stepover:** about 2.54 mm (0.100"), keeping the scallop near 0.05 mm (0.002"). (Check: s²/8R = 2.54² / (8 × 19.05) = 0.042 mm. Consistent.)
- **Toolpath:** outside-in scallop pattern, climb cut, first passes slowed to limit chip-out; slower again over the hand-carved areas.
- **Run time:** about 6 min to carve a top.
- **Feed lesson:** feed per tooth matters both ways. Too slow leaves compression (burnish) marks; too fast tears out. Both cost sanding.
- **Sanding:** sand, wipe with a wet rag to raise compression marks, sand again; repeat until no marks come back.
- **Outline:** the large ball cuts the profile aggressively; a deep cut reduces rip-out at the contour line, a light one can cause it ("cutters need something to do").
- **Hardest part:** holding the part securely.

### 2.11 Griff, "Guitar build; first ever. Learn with me" (Carbide 3D, 2020) [17] [read, all 3 pages]

- **Made:** practice fretboards and three practice necks, then a Strat-style body (his 19th design) with rear comfort cuts, a mahogany neck and a wenge fretboard. All CNC work was finished by 29 Jul 2020; the thread ends at oiling, with fretwork and assembly still to do, so it doesn't reach a playable guitar.
- **Machine:** Shapeoko 3 XL. An X belt started failing during a flip-side cut and the run was aborted.
- **Software:** Fusion, with the Audiohotshot fret add-in and Brad Anderson's GuitarEngine.
- **Neck numbers (roughing):** 10 mm DOC, 2 mm stepover, 2,000 mm/min, 24,000 rpm.
- **Neck toolpaths:** adaptive on each side; contours for the truss-rod slot and the outline with tabs; a bore for the holes; a 3D parallel clean-up on each side.
- **Neck tools:** 101.6 mm (4") long 6.35 mm (1/4") flat, and a 6.35 mm (1/4") ball.
- **Fretboard:** a 0.61 mm (0.024") end mill for the slots.
- **Workholding:**
  - the body blank sat on four dowels in the wasteboard, held by four screws;
  - a melamine scrap confirmed the dowel holes matched the wasteboard before the real blank;
  - contour with tabs cut about halfway, then adaptive to expose the top radius.
- **What went wrong:**
  - fretboard stock held only at its ends bowed, so the middle slots cut deepest (fixed with tape and superglue);
  - a neck too long for the end mill (longer mill, re-zero Z);
  - an edge-grain glue line showed on a neck (next time a solid blank);
  - **the model wasn't raised in thicker stock, so too much of the top laminate was cut away**. His lesson: plane the blank close to finished size first.
- **Sanding:** 120 and 150 grit on the neck; hand shaping of the horns.

### 2.12 Yohan's bass, MIT (Massachusetts Institute of Technology) "How To Make (Almost) Anything", 2023 [18] [read]

A bass, not a guitar, but a complete two-sided body-and-neck job with times.
- **Software:** Shapr3D for the model, Fusion for the CAM.
- **Stock:** ash body blank at least 381 × 559 × 44.5 mm (15 × 22 × 1.75"), two boards glued, planed and jointed; maple neck.
- **Machine:** an unnamed shop CNC router.
- **Bits:** a 9.5 mm (3/8") end mill for most of the job; a 3.175 mm (1/8") V-bit for fret slots at 381 mm/min (15 IPM), 12,000 rpm, depth stepped 0.25–1.27 mm (0.01–0.05").
- **Order:** 2D facing; bore alignment holes; 2D contour with tabs; 3D parallel shaping.
- **Registration:** four 15.9 mm (5/8") through holes bored into the stock and slightly into the wasteboard; dowels hammered in; flipped onto them. He reports very accurate alignment.
- **Other holding:** brass screws placed where the cutter can't reach; tabs cut on the bandsaw.
- **Run time:** about 5 h machine time in all; the body about 2.5 h.
- **Sanding:** orbital, about 2 h, 60 then 220 grit.
- **What went wrong:**
  - V-bit fret slots came out shallow (cleaned with a knife rather than cut deeper);
  - the jack hole was done on a drill press;
  - the long internal wire route was drilled with a masonry bit, "incredibly stressful";
  - 3D-printed tuners broke under bass tension.

### 2.13 High-end μsic (Autodesk case study, Oct 2025) [19] [read in the browser pane]

Mostly marketing; three concrete points.
- An Osaka maker cutting its own bodies and necks on an AXIOM CNC router. With the CAD/CAM software that came with the router, data compatibility problems and unnecessary cutting made a body take **13 hours**.
- After moving to Fusion with a standard post processor, a body took "a few hours", and simpler models about 1 hour.
- Fusion also designs their jigs. Their neck joint ("Kogic Logic", three tenons into the body) lets them thin the body's back near the neck.

### 2.14 WPI FlyClone (Worcester Polytechnic Institute, Electric Guitar Innovation Lab) [20–23, 25, 26]

**What I could and couldn't reach.**
- The wiki PDFs on vjmedia.wpi.edu time out on HTTPS from outside WPI, in WebFetch, in the browser pane and with curl. Nothing was downloaded. [blocked]
- The Fly Clone forum is behind a bot check. [blocked]
- The lab's own project page [25] and the GitHub repository [26] were read; neither describes machining.
- I searched digital.wpi.edu and digitalwpi.wpi.edu for "Parker Fly", "FlyClone" and "guitar". They hold a vibrato-spring reverse-engineering report, an autonomous-tuning project and "Fretology", but no body or neck machining report.

**What the search excerpts say the wiki documents are** (all [snippet], so treat each detail as unconfirmed):
- **"FlyClone Fretboard to Neck Jig"** (May 2020; Julia DeLo and Niall Lynch, per the excerpt) [20]: a jig for gluing a carbon-fibre fretboard onto a neck, to help recreate Fly-style guitars. It's based on a jig seen in a factory video on the "WPI Parker Fly Project" wiki page.
  - Prof. Manzo's addendum questions whether the jig needs an exact inverse of the neck, given normal CNC variation.
  - He says CNC may not be the best way to make some parts (the hose-to-neck adapter block), and that moulds taken from real necks would be better.
  - Several pages warn that the Fly neck model used for the cavity may be inaccurate.
- **"FlyClone Cam Path"** [21]: the toolpath write-up for that neck and fretboard jig, programmed in Fusion's Manufacture workspace. It notes that the neck joint's inside corner must be chiselled square, because a cutter can't cut a square inside corner.
- **"FlyClone Fusion CAM File Aquisition"** [22]: the first operation (`6003.nc`) machines the jig from a 610 × 76 × 31.8 mm (24 × 3 × 1.25") aluminium bar. The Fusion CAM files aren't public; they're available by email.
- **"FlyClone Fret to Fretboard Jig"** (Gavin Lee) [23]: the Fly's frets are tangless and epoxied to the board.

**What this means.**
- The WPI work found so far is **fixtures for the Fly's carbon-fibre fretboard and frets, machined in aluminium, with Fusion CAM**. There's no sign that they carved a Fly body on a router.
- The lab's GitHub repository has a "Fly Body" folder (CC BY-NC 4.0, the Creative Commons non-commercial licence) [26]. Our memory notes rule out using the EGIL (Electric Guitar Innovation Lab) model for the outline, and the licence topic is settled, so I didn't open it.
- **Lessons we can use:**
  1. inside corners take the cutter's radius, so design them that way (our heel and pocket already use a 6.35 mm radius);
  2. don't trust a neck model you haven't measured;
  3. a fixture that is an exact inverse of a wooden part is fragile against normal machining variation.

### 2.15 Not reached

- The Autodesk thread "Guitar design and manufacture using Fusion 360 and CNC" (td-p/6264026, page 2, and posts 7050770, 7216744, 7391593) is archived and redirects to the forum index in every client [3]. [blocked]
  - Excerpts say it has 34 replies, started by Strater. It covers his MDF and pine trials, the model's tolerance of customisation, the messy file, and replies encouraging other members' builds. In one, he said a plastic cover is simplest on a first attempt, though splitting the body is cleaner.
  - The excerpts don't show what 7216744 or 7391593 contain.
- Two mylespaul.com carved-top threads (a paid bot gate) [15]. [blocked] Excerpts give one builder's settings:
  - roughing: an 8 mm end mill, 3 mm per pass with the grain, 80% stepover;
  - finishing: an 8 mm ball nose at 15% (1.2 mm) stepover.
  - Another Les Paul builder roughed the top on the machine in 1.6 mm (1/16") terraces and finished by hand. [snippet]
- A Parker forum build from a salvaged CNC-shaped Fly body, which needed its "CNC grooves" sanded off [16]. The host doesn't resolve. [blocked; snippet]

---

## 3. Lessons for us, mapped to the playbook

Acronyms in this section: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (drawing exchange format), STEP (standard for the exchange of product model data), WCS (work coordinate system), MDF (medium-density fibreboard).

### 1.5 Dome

1. **Model the dome for the cutter the shop will use, and find out which one.** Strater finished his top with a 6.35 mm flat end mill, and it worked because his carve was gentle [1]. KozyWhiskey's flat-bit finish needed 100 grit to take off the steps [2]. Our dome falls about 29 mm to the bass edge, steeper than Strater's. A flat cutter on a slope leaves a stair of ridges about as tall as the stepover times the slope. So the bass side is where a ball nose earns its time (my judgement). Action: ask the shop which finishing cutter Maestro would use (questions below), and run Minimum Radius Analysis (1.11) with that cutter's real radius, not an assumed 1/2".
2. **The dome's 44 mm must be measured from a machined face.** Two builds left facing allowance or wished they had [2][17]. Keep the crest just under `t_blank`, as now. Write in the depth table (1.12) that the back is faced first and Z on the top side is set from that faced back. Then a blank that arrives 46–48 mm thick just loses a facing pass, rather than shifting the whole dome (my judgement on the numbers).
3. **Big ball, wide stepover, tiny scallop.** PRS's 38.1 mm ball at 2.54 mm stepover leaves about 0.04 mm [13]. That's the same lesson as playbook 1.12: the model's smoothness matters far more than the stepover. Nothing to change, but it supports keeping valleys well above `r_ball`.

### 1.9 Routes

1. **Cut the pot and toggle holes from the top, after the carve.** Strater opened the knob and switch holes as 3.175 mm (1/8") contours from the top, through the thin roof, after finishing [1]. A drill on a domed surface tends to walk; a small end mill on a contour doesn't (my judgement). Action: draw the pot (9.5 mm for long-bushing CTS, measure) and toggle holes as top-side through-contours in their own sketch, `TOP_controls_thru`, with the spot-faces (if any) as a shallow pocket above them.
2. **Drill what you can on the machine; mark nothing.** Strater and Skalsky only marked neck and bridge holes and would drill them next time [1]; Schrier marked with a tapered ball [5]. Action:
   - Drill on the machine: the Gotoh stud holes (they set the scale) and the 4.8 mm neck-screw clearance holes in the body, from the back side, through.
   - By hand through the body, as B3 says: the neck pilots.
3. **Thin roof over a pre-cut cavity.** Strater's 4.8 mm (3/16") roof was carved over an already-hollow cavity and survived [1][B1·3]. Ours is `lid_min` 3.2 mm, with 5–6 mm at the pots. Action: report the minimum roof thickness and where it falls (probe grid, 1.11). Ask the shop whether that's safe for the 3D rough and finish passes over the hollow, and at what feed. If not, raise `lid_min` toward 4.8 mm where it isn't at a pot.
4. **Deep cuts need named tools.** Our control cavity is 35 mm; the outline is 44 mm plus any skin. Hobby builders hit the 19 mm flute limit and moved to 38–50 mm (1.5–2") reach 1/4" bits, or stepped pockets [11]. Strater used a 1/2" cutter for the outline so the spindle cleared the stock [1]; Schrier used a 3/8" × 2" [5]. Action: in the depth table, list the full depth of each operation so the shop can pick cutters. Allow a stepped wall in the cavity (0.1–0.2 mm per step is invisible inside a cavity).
5. **Plan the wire routes now.** Every build drilled them by hand, one with a masonry bit [1][2][18]. Action:
   - Model each wire channel (neck P-90 to bridge P-90, bridge P-90 to the control cavity, cavity to the side jack, trem claw ground) as a straight cylinder of the drill's size.
   - Check that it stays inside wood: Interference against the body's outer faces.
   - Record each channel's length and entry angle, so Josh knows the drill length to buy.
   - Where a channel can be a 2.5D trench hidden under a pickup or the cover, draw it as a route so the CNC does it.
6. **Thin wood near the neck tears out.** KozyWhiskey's tear-out was at the thin wood under the neck joint [2]. Our floor under the neck (the tongue out to the NiteFly arc) is the equivalent. Action: add a wall-thickness probe at the tongue's edges and beside the pocket mouth (1.11). Mark that area on the PDF (portable document format) for the shop as "thin: tabs or light final pass".

### 1.11 Checks

1. **Flip-geometry check (new, highest value).** The read threads show millimetre-scale errors from four causes: an origin off the flip axis [7], holes not on the WCS origin [10], mixed origin references between setups [6], and pins not symmetric about the axis [12][14]. Our body is offset, with its bounding-box centre about 2 mm bass-side of the string centreline (horn C knot points; the spline's true extent may move this slightly). Add a scripted check that proves all of these:
   - both pin centres lie on the flip axis (distance 0.00 mm);
   - the two-side origin lies on the flip axis;
   - the back-side DXF is the top-side frame mirrored about that same axis (overlay any through-feature from both files and get zero offset);
   - the stock rectangle in the files is the real blank size, centred where we say.
2. **Through features as cross-checks.** The trem-block pocket (57 × 24 mm, through), the neck-screw holes and the pot holes are cut from one side and meet features from the other. Roberts used a hole at the bridge centre as his back-side zero [4]. Action: list in the depth table which top and back features must line up. The shop can then see a misalignment at the first through-cut, not at the end.
3. **3D-pass containment.** KozyWhiskey's parallel finish grooved the sides [2]. Action: check in our own Fusion simulation (if Josh wants it) or ask the shop to show Maestro's simulation. The 3D finish must stop at the outline, or at the start of the round-over, with nothing cut below the side's top edge.
4. **Stock-prep check.** Flat and square stock was part of every fix [9][10][17]. Action: before the shop day, measure the real blank: thickness at several points, flatness and squareness. Record the numbers in TODO.

### 1.12 Export

1. **One origin, stated in words and drawn.** Mark it on every DXF and the 3D file as a point on the flip axis, and say in the PDF "X/Y zero = pin 1 centre (or the origin point), never the stock-box centre". Evan's 9.7 mm error came from letting the CAM pick the stock-box centre [7]. Scott's 2 mm came from two setups referencing different boxes [6].
2. **Pins: drilled through, in one operation, from one side.** Through-drilling from one side [6], or drilling in place after the blank is clamped [12], puts both sides' holes on one line. Strater drilled the indexing holes at the end of the back op into holes already in the spoilboard [1]. Action: in the files, put the pin holes in the back-side operation, through, with a note that the spoilboard holes come from the same zero.
3. **Offer a round pin and a diamond (slotted) pin, or one offset pin, so the blank can only go down one way.** The diamond pin is industry practice [10]; three asymmetric dowels mistake-proof the flip [9]. Action: draw one pin on the axis at the tail end and one at the head end, and offer a third, deliberately off-axis "keying" pin in the waste. The shop picks.
4. **Add an L-shaped check slot in the waste.** Cut it on the back side; after the flip, probe it or cut a matching light pass from the top to verify before the first real top cut [10]. Draw it on its own layer.
5. **Per-side files are mirror images about one axis, flipped left to right** [4][14]. That's already in B2; the builds confirm it.
6. **Tell the shop where the carved top sits in the stock.** Griff lost his top laminate because the model wasn't placed in the stock [17]. Action: the depth table gives the blank thickness as received, the faced thickness (44.0 mm), which face Z0 is on for each side, and the dome crest height.

### 2.5 Neck CNC

1. **Glue face first, then flip, matches what worked.** Scott's corrected sequence [6]:
   - glue face: pins, face, truss-rod slot, shallow outline, headstock face;
   - flip: tuner holes, outline to full depth, rough across the neck, finish along it.
   That's playbook 2.5's order. TOwens planned the same [8].
2. **Locate the neck on the same pins the fretboard will use.** Then the board ends up square to the neck centreline [8]. Glued-on end blocks can carry the pins beyond the headstock and heel [8]. Action: in the neck files, make the registration pins and the fretboard's locating pins the same holes, in the end blocks or the waste.
3. **Hold the neck blank along its length, not just at its ends.** A board held only at its ends bowed and cut deep in the middle [17]. Tape and superglue under the whole blank was the fix in three builds [2][6][17]. Ask the shop what Maestro's machine uses for a long thin blank (vacuum pod spacing).
4. **One origin for both sides, set from the pins.** In Fusion terms: same stock-box point, stock "from solid" on both setups, no tool-orientation overrides [6]. In Maestro terms (my translation): both programs zeroed on pin 1. Don't re-home between sides or power down mid-job [6][9].
5. **Inside corners carry the cutter radius.** WPI's jig doc says the square inside corner of the neck joint had to be chiselled [21]. Ours is fine: the heel's 6.35 mm end radius equals a 1/2" cutter. Keep the neck's heel and the body pocket on the same radius parameter.
6. **Numbers from a finished practice neck** (hobby machine, for scale only) [17]: roughing 10 mm DOC (depth of cut), 2 mm stepover, 2,000 mm/min, 24,000 rpm; 1/4" ball for the 3D parallel finish along the neck.

---

## 4. Corrections and checks on round one

1. **B3 key finding 10 and §8.1, and playbook 2.5: "Pins off the axis are the usual cause of a 0.2–0.5 mm side-to-side offset [B3·54–56]."** The threads it cites, now read in full, give no such figure: 15219 reports a skew and a 1.5° rotation [9]; 101304 gives no number [12]. The read threads report 2 mm [6], 3.5 mm [10] and 9.7 mm [7], and the OpenBuilds excerpt an example of 25.4 mm [14]. 0.25 mm was what Harold *achieved after* fixing his setup [10]. Action: change playbook 2.5 to say "pins or origin off the flip axis put the second side off by twice the error, and the documented cases were 2–10 mm".
2. **B1 §1 and §7, citing the 2018 neck-alignment thread [B1·28]: "do the back first", "bore the flip-pin holes the full stock thickness", "once the top is carved there is no flat face left to clamp".** The thread, now read [8], doesn't say any of these. The advice still stands, but from other sources:
   - back first: Strater's Part III [1];
   - through-drilled pins from one side: the 2022 neck thread [6].
   Action: re-cite them.
3. **Playbook 1.12 and B1 §3 imply Strater finished with a ball nose.** Part III shows a 1/4" flat end mill for the 3D finish [1]. Nothing to change in our model, but it matters for the question to the shop.
4. **B1 §3 says Strater's control holes were "sketched on the back face and cut through".** On the machine they were cut from the top side after the carve, with a 1/8" flat [1]. Our 1.9 should follow the machining, not the sketch.
5. **B1·27 (Instructables, previously a snippet)** is now read [2]. The snippet was right: fine stepover with a flat bit, long run (1 h 22 min of a 3 h 36 min job).

---

## 5. Open questions

### For the shop (the shop; SCM Maestro on a 3-axis machine)

New questions, beyond B2's list and the TODO list:

1. **Blank thickness.** What thickness should our alder blank be, so you can face both sides and finish at 44.0 mm? Do you face the back first and set the top's Z from it?
2. **Flip axis and zero.** Will you flip about the string centreline we mark (the flip axis), with X/Y zero on a pin or our origin point, rather than the stock centre? Our body is offset: its bounding box centre is about 2 mm off the centreline, so the two aren't the same.
3. **Pins.** Round and diamond (slotted) pin, or two round ones? Drilled through the blank and into your spoilboard in one operation after the blank is clamped? Do you want a third keying pin so it can only go down one way?
4. **Check slot.** Can we add an L-shaped check slot in the waste, to verify the flip before the first top cut?
5. **3D finishing cutter.** Which cutter and stepover would you finish the top with: a ball nose (what diameter?) or a flat end mill like Strater's? We'll check our valleys and slopes against that exact cutter.
6. **Edge of the 3D pass.** How does Maestro stop the 3D finish at the body edge? Do you cut the outline before or after the top finish? Who cuts the top round-over: the 3D pass, a round-over cutter, or Josh by hand?
7. **Thin roof.** Our roof over the back control cavity can be as thin as 3.2 mm. Is that safe for your rough and finish passes over the hollow, and does your hold-down still work with the cavity under the blank? Should we raise it?
8. **Control holes.** Pot and toggle holes from the top after the carve, as small-cutter contours, or drilled? Spot-faces if the top is tilted there?
9. **Holes on the machine.** Will you drill the Gotoh stud holes and the neck-screw clearance holes (4.8 mm, through from the back), rather than just marking them?
10. **Outline.** Full 44 mm depth from one side with a long cutter, or half from each side? Tabs or a thin skin to bandsaw? Where would you put the tabs on a carved edge?
11. **Thin areas.** Our tongue under the neck and the walls beside the pocket mouth are thin. Any feed or strategy you'd change there (lighter last pass, climb vs conventional)?
12. **Alder finish.** Any feed-per-tooth guidance to avoid burnish marks on alder? PRS fought compression marks and needed repeated grain-raising.
13. **Through features as checks.** The trem-block pocket, neck-screw holes and pot holes are cut from one side to meet the other. Would you like them listed so you can check alignment early?
14. **Neck blank hold-down.** For a long, thin neck blank, what holds it flat along its length (vacuum pods, a fixture board)? Can the neck's registration pins be the same holes the fretboard locates on?

### Parts on hand (things to measure)

- The alder blank: thickness at 6–8 points, flatness, squareness, and whether it's one piece or glued.
- CTS long-bushing pots: the bushing's threaded length and diameter, against `lid_max` 6 mm and the hole size.
- The mini toggle's bushing length and hole diameter.
- Gotoh 510TS-FE1: stud diameter and the depth of the stud holes, for the on-machine drilling.

### For the owner (Josh)

1. Accept a flat-end-mill finish on the gentle treble side and a ball nose only on the steeper bass side, if the shop offers it to save time? Or one ball-nose pass everywhere?
2. `lid_min` 3.2 mm vs Strater's 4.8 mm: keep 3.2 and ask the shop, or raise it now where it isn't at a pot?
3. Wire channels: hand-drill all of them (and buy a long drill), or redesign any that can be a CNC trench under a pickup or the cover?
4. Who removes the tabs and sands: is about 1–2 h of orbital sanding (60/100 → 220 → 320) plus a grain-raise cycle in the plan, in line with the builds above [2][13][18]?

---

## 6. Sources

Accessed 12–13 Dec 2026 unless noted. "Browser pane" means read in a real browser because the fetch tool was refused; the pages were public.

1. "Making a 3D Sculpted Guitar using the Benchtop PRO CNC Machine" (Part III; Strater and Skalsky, CNC Router Parts / Avid CNC), YouTube, 2016, transcript read in the browser pane. https://www.youtube.com/watch?v=DNav8UiiqUY **[read]**
2. KozyWhiskey, "CNC Guitar Using Fusion 360 and a Shapeoko XL", Instructables, 15 Jan 2020 (WebFetch got only the title; read in full in the browser pane). https://www.instructables.com/CNC-Guitar-Using-Fusion-360-and-a-Shapeoko-XL/ **[read]**
3. "Guitar design and manufacture using Fusion 360 and CNC", Autodesk Community, 2016–2017 (td-p/6264026, page 2, m-p/7050770, 7216744, 7391593). Archived: redirects to the forum index in WebFetch and the browser pane; facts from search excerpts only. https://forums.autodesk.com/t5/fusion-design-validate-document/guitar-design-and-manufacture-using-fusion-360-and-cnc/td-p/6264026 **[blocked; snippet]**
4. Michael Bonakdar and Jim Roberts, "Double-Sided Guitar Build – Edge-Glued Ash", Carbide 3D Community, Aug 2025. https://community.carbide3d.com/t/double-sided-guitar-build-edge-glued-ash/92921 **[read]**
5. J. Schrier, "Making an Electric Guitar", 4 Mar 2023. https://jschrier.github.io/blog/2023/03/04/Making-an-Electric-Guitar.html **[read]**
6. scott_lipsham, chrisQX8DX, seth.madore, "Two Sided Guitar Neck manufacturing", Autodesk Fusion Manufacture forum, 21–28 Mar 2022 (browser pane). https://forums.autodesk.com/t5/fusion-manufacture-forum/two-sided-guitar-neck-manufacturing/m-p/11021128 **[read]**
7. evanDXG2P, laughingcreek, "Help me figure out why I can't flip my guitar and it stay straight", Autodesk Fusion forum, 29–30 Apr 2022 (browser pane). https://forums.autodesk.com/t5/fusion-design-validate-document/help-me-figure-out-why-i-can-t-flip-my-guitar-and-it-stay/m-p/11139442 **[read]**
8. TOwens777, jodom4, gmdimarzio88, "Guitar Neck – Top/Back CAM Alignment", Autodesk Fusion Manufacture forum, May–Aug 2018 (browser pane). https://forums.autodesk.com/t5/fusion-manufacture/guitar-neck-top-back-cam-alignment/td-p/8030908 **[read]**
9. James Sturner and others, "2 Sided Machining (Guitar)", Carbide 3D Community, Jul 2019. https://community.carbide3d.com/t/2-sided-machining-guitar/15219 **[read]**
10. Harold (gavloguy), Neil Ferreri, William Adams and others, "Rotation error when flipping stock", Carbide 3D Community, Jul 2019. https://community.carbide3d.com/t/rotation-error-when-flipping-stock/15236 **[read]**
11. Kevin White and others, "Electric Guitar Pockets", Carbide 3D Community, Mar 2024. https://community.carbide3d.com/t/electric-guitar-pockets/75389 **[read]**
12. Dan Allen, Randy Gordon-Gilmore, "2 sided milling question", Carbide 3D Community, Feb 2026. https://community.carbide3d.com/t/2-sided-milling-question/101304 **[read]**
13. Trevor Lewis, Bob Garrish, Stuart Gort and others, "PRS CNC body carving", Official Luthiers Forum, Apr–May 2010 (both p=365960 and p=365946 open this thread). https://www.luthiersforum.com/forum/viewtopic.php?p=365960 **[read]**
14. OpenBuilds forum posts 151272, 151274, 151282, 151286, 151349 (two-sided machining and flip fixtures). The host builds.openbuilds.com doesn't resolve (WebFetch and browser pane); excerpts only. https://builds.openbuilds.com/goto/post?id=151274 **[blocked; snippet]**
15. "Les Paul CNC Build" and "for those into cnc/cad guitar making", MyLesPaul forum. Redirect to a paid bot gate (tollbit), not followed; excerpts only. https://www.mylespaul.com/threads/les-paul-cnc-build.421828/ ; https://www.mylespaul.com/threads/for-those-into-cnc-cad-guitar-making.378192/ **[blocked; snippet]**
16. "Building a Custom Parker fly!", Parker Guitars forum. Host doesn't resolve; excerpt only. http://forums.parkerguitars.com/index.php?topic=15434.0 **[blocked; snippet]**
17. Griff and others, "Guitar build; first ever. Learn with me", Carbide 3D Community, Jan–Jul 2020, pages 1–3. https://community.carbide3d.com/t/guitar-build-first-ever-learn-with-me/18886 (plus ?page=2, ?page=3) **[read]**
18. Yohan, "Final Project" (electric bass), MIT How To Make (Almost) Anything 2023. https://fab.cba.mit.edu/classes/863.23/EECS/people/Yohan/final **[read]**
19. Emily Suzuki, "Japanese Carpentry Meets Modern CAD/CAM: High-end μsic Reimagines the Art of Guitar Making", Autodesk Fusion blog, 21 Oct 2025 (WebFetch 403; browser pane). https://www.autodesk.com/products/fusion-360/blog/hi-end-music-guitar-manufacturing/ **[read]**
20. "FlyClone Fretboard to Neck Jig" (WPI, May 2020), PDF on the vjmedia wiki. HTTPS times out from outside WPI (WebFetch, browser pane, curl); excerpts only. Download attempted, nothing saved. https://vjmedia.wpi.edu/images/e/ea/FlyClone_Fretboard_to_Neck_Jig.pdf **[blocked; snippet]**
21. "FlyClone Cam Path" (WPI), PDF on the vjmedia wiki. Same access failure; download attempted (curl timed out after 40 s, no file kept). https://vjmedia.wpi.edu/images/5/5d/FlyClone_Cam_Path.pdf **[blocked; snippet]**
22. "FlyClone Fusion CAM File Aquisition" (WPI), PDF on the vjmedia wiki. Same access failure. https://vjmedia.wpi.edu/images/c/c2/FlyClone_Fusion_CAM_File_Aquisition.pdf **[blocked; snippet]**
23. "FlyClone Fret to Fretboard Jig" (WPI), PDF on the vjmedia wiki. Same access failure. https://vjmedia.wpi.edu/images/7/72/FlyClone_Fret_to_Fretboard_Jig.pdf **[blocked; snippet]**
24. Nathan Skalsky, "3D Sculpted Guitar Project (or what I did at work this week)", LinkedIn, 6 Apr 2016 (wood choice, V2 changes). https://www.linkedin.com/pulse/3d-sculpted-solid-body-guitar-project-what-i-did-work-nathan-skalsky **[read]**
25. Electric Guitar Innovation Lab, "Fly Clone: an open-access research, preservation, and adaptation effort" (WPI). https://electricguitarinnovationlab.org/project_Fly_Clone.html **[read]**
26. ElectricGuitarInnovationLab, "flyclone" repository (parts folders including "Fly Body"; CC BY-NC 4.0). Folder list read; no files opened. https://github.com/ElectricGuitarInnovationLab/flyclone **[read]**
27. Fly Clone forum topic t=6 (project thread) and t=315 (factory tour). Bot check, not passed; excerpts only. https://flyclone.com/viewtopic.php?f=3&t=6 **[blocked; snippet]**
28. Searches of digital.wpi.edu and digitalwpi.wpi.edu for "Parker Fly", "FlyClone" and "guitar". Found "Reverse Engineering the Parker Fly Guitar Vibrato Spring", "Autonomous String Tuning" and "Fretology"; no body or neck machining report. https://digital.wpi.edu/concern/student_works/ws859m02t **[snippet]**
29. Carbide 3D Community, "Working up toolpaths for a guitar body from an STL or DXF", Jan 2024 (one vendor walkthrough of DXF clean-up and a 44.5 mm (1.75") outline: a long tool, a flip, or a router table; not a finished build, so not used above). https://community.carbide3d.com/t/working-up-toolpaths-for-a-guitar-body-from-an-stl-or-dxf/72596 **[read]**

**Downloads:** none. The only attempt was [21] with curl into `research/downloads/C1/wpi-flyclone-campath/`. It timed out, and the empty folder was removed.

**My own computation:** the horn C outline's knot points (`editor/edits/og_revisited_2_hornC.json`, `outline_lock`) span x −156.1 to +152.3 mm, so the bounding-box centre is at x ≈ −1.9 mm (bass side) of the string centreline. Read with `python3 -I`; no files changed.
