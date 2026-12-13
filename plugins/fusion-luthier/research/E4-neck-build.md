# E4: Building the bolt-on neck by hand, for a first-time builder

Researcher E4, round E, 13 Dec 2026. Scope: Josh builds the neck himself after the body is cut, with a router, a drill press, hand tools and templates printed or cut from the Fusion model. **No CNC (computer numerical control) for the neck.** The neck is one-piece quartersawn roasted maple, with a StewMac pre-slotted board (maple or ebony still open), jumbo stainless frets, a two-way truss rod adjusted at the headstock, Josh's own flat headstock, and a 1° pitch on a NiteFly-style heel.

**Conventions.** Neck frame as in playbook Part 2: x along the centreline, x = 0 at the fret-side face of the nut slot, z = 0 on the glue plane between board and neck. Metric first, inches in brackets where the source is imperial. "[n]" is a source in section 5. "[B3·n]" and "[C2·n]" are sources in round one's and two's reports. Tags: **[read]** opened and read; **[snippet]** search excerpt only; **[blocked]** wouldn't open. "My judgement" marks advice no source gives. Forum posts are labelled as anecdote.

**Books.** I read no passage from Hiscock or Koch, not even a preview. The only full-text copies of Hiscock I found were on hosts that look unauthorised, so I didn't open them. Erlewine is used through StewMac's free pages drawn from his books and videos [12][13].

**Download (approved 13 Dec):** `downloads/E4/stewmac-fret-level-dress-i2656/fret-level-dress-deluxe-tool-set-instructions-i2656.pdf`, StewMac sheet i-2656, 379,929 bytes, from https://www.stewmac.com/globalassets/video-and-ideas/online-resources/fretting/fret-level--dress-tool-set-instructions/fret-level--dress-deluxe-tool-set-instructions . Read; nothing in it was run.

---

## 1. Summary (findings that change the playbooks, most important first)

1. **"No CNC for the neck" conflicts with playbook 2.5 and TODO's Neck section.** Both still say the CNC cuts the heel, the truss-rod channel, the headstock outline and the tuner holes. If the brief is right, playbook 2.5 becomes "templates from the model". The model's job is then a **template pack**: a 1:1 plan template, a side elevation, station sections and a facet table, radius gauges and a truss-rod detail. A new playbook carries the hand build (section 3, P1–P5). Josh or the lead should confirm this.
2. **Build order for a hand-made bolt-on neck, from a professional course and StewMac.** Mark Bailey's 34-lesson bolt-on neck course [14] and StewMac's sheets [1][4] agree on this order:
   - rout the truss-rod channel while the blank is still rectangular;
   - cut the outline and drill the tuner holes, both **before** thinning the headstock, so exit tear-out leaves with the waste;
   - glue the board onto a flat-backed neck;
   - thickness the headstock;
   - carve the back in facets;
   - level the board;
   - fret, then side dots, nut slot and sanding.

   Two additions from our design: cut the **1° heel face while the glue face is still a flat reference**, before the board goes on. **Scribe the body's edge onto the heel** before carving the heel transition, so no wood comes off the part that sits in the pocket (my judgement).
3. **The truss-rod job is fully specified by StewMac, and the $113 reamer isn't needed.** For the 18" (457 mm) Hot Rod Low-profile (#2652, $11.29):
   - a straight channel 6.35 mm wide × 9.53 mm deep (1/4" × 3/8"), measured from the glue plane;
   - rout it before shaping, with a fence;
   - flat side of the rod up;
   - at the adjusting end, a 9.53 mm (3/8") hole 54 mm (2-1/8") deep, with the channel's top widened 1.6 mm (1/16") each side over that length [1][3].

   StewMac's reamer is $113.49 and out of stock [2]. Routing a 9.5 mm flat-bottomed slot over the same 54 mm does the job (my judgement). Check it against the rod in hand.
4. **Re-radiusing 9.5" to 7.25" is a small job with one real risk.** StewMac sells an 8" 7-1/4" radius block for $15.99 [7]. The cut removes 0.29 mm at the board edges at the nut (42 mm wide) and 0.49 mm at the board end (55 mm wide), plus whatever levelling takes (computed). StewMac doesn't publish the slot depth of its boards [5]. So **measure the slot depth at the edges after radiusing**, before fretting. The wire must bottom out in every slot [9]. If slots are shallow, deepen them or reduce the tang [31]. Jumbo stainless on 7.25" is the hardest combination for a first fret job: tight bends, the most edge loss and harder seating. Count it in the radius decision.
5. **Stainless frets for a first-timer:**
   - **Press them in with a drill-press caul ($97 with five radius inserts) [16].** Josh owns a drill press. A Jaws2 costs $170–226. Keep a brass/plastic fret hammer for the ends [9]. Steel hammer faces dent the wire [9].
   - Use stainless-rated nippers: StewMac's standard Fret Tang Nippers aren't rated [10].
   - Glue with thin CA (cyanoacrylate, super glue) wicked in, or with Titebond clamped overnight [8].
   - Bevel the ends at 35° [17].
   - Level with 320 then 400 grit on a straight beam, with the neck set dead straight by the truss rod first. Crown with a Z-file or a diamond file until only a hairline of marker is left, then polish 400→1200 [11].
   - StewMac says stainless needs no overbending [10], while its general hammer guide says overbend slightly [34]. A fit check on slot 23, which gets cut off anyway, settles it (section 3, P2 stage 9).
6. **Fretboard glue-up: use StewMac's two-staple registration.** It's invisible: staples between the nut and fret 1 and between the last two frets, nipped to leave spikes 2.4–3.2 mm (3/32–1/8") proud. Press the board on dry to dent it, then re-align on the dents with glue on. Scuff the glue faces with 80–120 grit, never finer than 180 [4]. Pins through the fret slots also work, but one builder's pins slid through the board and stopped registering [25] (anecdote). Keep pins off the rod channel.
7. **Carving the back:**
   - Use Bailey's facet sequence: side facets, then the back facet that sets the depth, then refine and add smaller facets, then blend [14].
   - Apply Erlewine's rules: remove bulk sparingly with a coarse rasp, re-mark often, define transitions with a knife line, scrape out cross-grain marks, sand 220–320, and raise the grain twice [12].
   - Fusion can supply what a printed template can't: a **facet table**, giving at each station where each facet line meets the side and the back. Claude can compute it from the conic profiles (P1.4).
8. **Headstock thickness comes from the tuner, not a constant.** Bailey's course says 15–15.5 mm for proper tuner fit [14]. Fender's flat head is 13.7 mm [B3·15]. The Gotoh SG381 listings conflict, at 13.75 or 15.25 mm maximum [B3·36]. Read the bought tuner's spec and set `hs_thk` from it.
9. **Board end vs heel width (model check).** The playbook has `fb_end_w` about 55 mm and `heel_w` 56 mm. If the neck sides run flush with the board, there's a 0.5 mm step per side at the heel. Decide in the model: widen the board end to 56, or accept the step (open question).
10. **Maple vs ebony board changes the build order (for E5 to confirm).** A maple board needs finish, so it must be finished before fretting with the slots cleared, or after fretting with the frets scraped. Ebony needs only oil. That makes ebony the simpler first build, for $35 more [5] (my judgement).

---

## 2. Findings by topic

### 2.1 Stock and layout

- **What's on offer.** StewMac's torrefied (roasted) maple blank is **flatsawn**, 23.81 × 101.60 × 762 mm (15/16 × 4 × 30"): plain $88.99, AAA $133.49, AAAA $207.49. All grades were out of stock on 13 Dec. StewMac designs it for a separate fingerboard [21] [read]. No quartersawn grade is listed there, so Josh's quartersawn roasted blank comes from another supplier (not checked).
- **Is 23.8 mm thick enough?** Yes, with room to spare (computed from our parameters):
  - maple under the board at the heel's body end ≈ `heel_thk` 25 − `fb_thk` 5.95 ≈ 19 mm (C2's start value; it moves with the stack-up decision);
  - at fret 12 ≈ 22.4–22.9 − 5.95 ≈ 16.5–17 mm;
  - the headstock 13.7–15.5 mm.
  - So about 4–5 mm is left for flattening the glue face. Length: the headstock tip to the heel end is about 690–720 mm (estimate from the model), so 762 mm leaves waste at each end for template screws and registration holes.
- **StewMac's modern bolt-on recipe** is a 20.6 mm (13/16") maple blank thinned to 19 mm (3/4"), with a 6.35 mm (1/4") slab board and a two-way Hot Rod. That avoids the skunk-stripe jigs [4] [read]. Ours follows the same pattern.
- **Acclimate.** A blank seller recommends a few days in the shop before working it, to avoid unexpected movement [22] [snippet; seller anecdote]. Roasted maple is sold as drier and more stable [21], but no supplier gives a moisture figure. I found no source on how pin moisture meters read on torrefied wood, so don't rely on one. Check straightness and flatness before and after acclimating instead (my judgement).
- **Quartersawn and runout** (my judgement; no source read). Quartersawn for a neck means growth rings roughly perpendicular to the fretboard face, so the end grain shows near-vertical lines with the face up. Runout is grain that leaves a face at an angle along the length. It weakens the neck and makes carving tear out. Look along both the face and the side: grain lines should run near-parallel to the long edges. Reject a blank whose lines leave the face within the headstock or along the heel transition, the two weak points.
- **Glue faces.** Scuff with 80–120 grit; don't sand joints finer than 180 [4] [read].
- **Reference faces** (standard woodworking; my judgement):
  - flatten the glue face first;
  - square one long edge to it;
  - make the two long edges parallel and equidistant from the neck centreline, so a fence-guided router referenced from either edge cuts on the centreline.
- **Templates.** Bailey's course uses the neck-profile pattern as the router template and as the tuner-hole drill guide [14] [read, outline]. StewMac's tuner jig sheet notes that a tapered headstock needs shims on the drill-press table. Ours is flat, so none are needed [24] [snippet].

### 2.2 Truss-rod channel

- **StewMac Hot Rod Low-profile 2-way** [3] [read]:
  - lengths 12-1/4", 14-1/4", 18" and 24"; the 18" (#2652) is the electric-guitar one, $11.29;
  - 4 mm Allen wrench, not included;
  - two-way;
  - shrink-wrapped against rattling;
  - straight channel 6.35 × 9.52 mm (1/4 × 3/8"), "depth measured from the bottom of the fingerboard".
- **Per model** [1] [read]:

  | Model | Channel | Adjuster hole | Extra |
  |---|---|---|---|
  | #2651 / #2652 | 1/4" wide × 3/8" deep | 3/8" diameter × 2-1/8" (54 mm) deep | widen the top of the channel 1/16" each side up to the 2-1/8" mark (score with a knife, pare with a chisel, or use a router and fence) |
  | #2650 / #2653 | 1/4" × 3/8" full length | 3/8" × 2" (51 mm) deep | channel 13/32" (10.3 mm) deep for the first 4" (102 mm) from the adjusting end |

- **Order and method** [1] [read]:
  - rout the channel before cutting the neck to shape, while the blank clamps easily in a vise and a fence can guide the cut;
  - ream the adjuster hole at 200–300 RPM, pilot flat on the channel floor, to the pencil mark;
  - clear the chips;
  - slide the rod in **flat side up toward the fingerboard**; tap it home gently with a mallet if tight.
- **Tools** [2] [read]:
  - StewMac's bit #4604 (1/4" shank) cuts 1/4" × 3/8" in multiple passes, $37.89 ($22.73 on sale);
  - the piloted reamer #4617 cuts a 7/16" hole, $113.49, unavailable.
  - The 7/16" reamer and the 3/8" hole on the instruction sheet disagree. Go by the rod in hand.
- **StewMac's general warnings** [4] [read]:
  - make the jig support the router and limit the cut to waste wood;
  - don't make the channel too large or deep, "especially in the peghead/volute area", or the neck may weaken or the rod push through the back.
- **Metric rods** need a true 6 mm channel: 1/4" is too loose and 7/32" too tight [B3·43].
- **Glue.** Not covered for this rod [1]. Common practice is to keep glue out of the channel and off the rod (my judgement; see P2 stage 5).
- **Bailey's course** drills the "truss rod hole" while the blank is square, routes the slot, and glues a fillet over the rod [14] [read, outline]. That suits a deeper-set rod. With the low-profile rod in a 9.53 mm channel, the rod's top sits at the glue plane and the board covers it, so no fillet is needed (my judgement).
- **Headstock access** (B3 §5.4, and my judgement for hand work). With adjustment at the headstock and a flat face, the adjuster sits under the nut. The 9.5 mm pocket continues past the nut as an open slot in the headstock face, long enough for the short leg of the 4 mm key to enter the socket. Start the back's transition curve behind the pocket, never under it [B3·32].
- **Channel position errors.** A documented neck channel landed 2 mm off centre from mixed origins (a CNC case) [C1·6]. Hand routing from a fence has the same failure if the blank's edges aren't equidistant from the centreline. The end-for-end flip check catches it (P2 stage 2).

### 2.3 Fretboard

**The bought board** [5] [read]:
- 25.5" scale, 9-1/2" (241.3 mm) radius, about 60.32 × 517.53 × 5.95 mm;
- 24 slots 0.58 mm (0.023") wide;
- a flat-bottomed 3.18 mm (1/8") Fender-style nut slot;
- kiln-dried, flat underside, no inlays;
- "ready for trimming";
- ebony $64.99, maple $29.99, Indian rosewood or pau ferro $39.99;
- ebony isn't uniformly black.

**Slot depth isn't published**, and neither is whether the slots run through the edges. StewMac's 12" and compound boards are the same family [5][B3·19].

**Glue-up registration:**
- StewMac's two-staple method [4] [read]:
  - one staple between the nut and fret 1, one between the last two frets;
  - leave them 2.4–3.2 mm (3/32–1/8") proud and nip the backbone to leave spikes;
  - press the board on dry so the spikes dent it, then re-align on the dents with glue on.
- Two pins hold the board while clamping. The critical alignments are frets square to the centreline, the board end at the right distance from the bridge, and the centrelines matched [4].
- Builders' variants (anecdote) [25]:
  - holes drilled in the fret-slot bottoms at slots 1 and 11, kept off-centre to miss the rod, are hidden later by the frets;
  - brads in the neck nipped 2.4 mm (3/32") proud;
  - check the pins actually seat in the neck: one builder's pins slid through the board and stopped registering;
  - wax paper between the caul and the board;
  - as many clamps as fit;
  - don't clamp straight onto a thin board without a caul.
- **Glue:** Titebond (aliphatic resin) or hide glue for the board (forum anecdote [25]). StewMac's page doesn't name one [4].

**Levelling and radiusing** [6] [read] (Erick Coleman, StewMac):
- Start from a roughed-in neck with the board installed.
- Use the longest block you can: Coleman prefers the 18" aluminium beam; 8" wooden blocks also work.
- Use 80–120 grit for heavy removal, then finer. Start at 220 if little needs to come off.
- Use straight, even strokes along the board. Don't twist the block.
- Mark high spots in pencil and sand until the marks go. Check often with a precision straightedge.
- Radius blocks double as clamping cauls for gluing frets (cover them with 0.76 mm (0.030") plastic so frets don't print into the wood).

**Blocks** [7] [read]:
- 8" (203 mm) × 2-3/4" (70 mm) hardwood;
- 7-1/4", 9-1/2", 10", 14", 16" and 20" in stock, 12" out;
- $15.99 each;
- 80–220 grit for shaping boards, 220–400 for levelling frets.

**The board tolerance StewMac's tech works to:** a 0.08 mm (0.003") feeler under a notched straightedge [9] [read].

**Re-radius arithmetic** (computed; sagitta = r − √(r² − (w/2)²)):

| Board width | Drop at 9.5" | Drop at 7.25" | Removed at the edge |
|---|---|---|---|
| 42 mm (nut, if 42) | 0.92 | 1.20 | **0.29 mm** |
| 43 mm (nut, if 43) | 0.96 | 1.26 | **0.30 mm** |
| 55 mm (board end) | 1.57 | 2.07 | **0.49 mm** |

- That's the minimum. Any levelling along the length (typically 0.1–0.2 mm on a fresh glue-up; my estimate) comes off everywhere as well.
- **Effect on slots.** The edge slots lose 0.3–0.5 mm of depth, plus the levelling.
- **The check** [9] [read]:
  - use a fret slot depth gauge, or a homemade one from a piece of fret tang;
  - the wire must bottom out and the gauge's first line must be buried.
  - StewMac's gauge has lines at about 1.52 mm (0.060") and 1.90 mm (0.075") [B3·24].
- **If slots are shallow:**
  - deepen them with a slot saw that has a depth stop;
  - or reduce the tang height, as StewMac's tang-reducer page describes [31] [snippet: title and summary only].

**Side dots:**
- StewMac's jig sheet uses a 3/32" or 1/16" bit, matched to the dot material [23] [snippet].
- Clamp a scrap of plywood to the drill-press table as a disposable backing for clean holes [23] [snippet].
- StewMac's drilling system ($149.99 jig, $29.99 per template) works on glued-up necks or loose tapered boards [23] [snippet/read]. Not needed for one neck.
- Bailey fits side dots **after** the frets, then cleans up the sides [14] [read, outline].
- No source read gives a depth or a height on the board edge. Use the dot length, and centre the dot on the board's edge thickness (my judgement).
- Centres, midway between frets (computed [B3 §4.1]), in mm from the nut:

  | Fret | 3 | 5 | 7 | 9 | 12 (double) | 15 | 17 | 19 | 21 |
  |---|---|---|---|---|---|---|---|---|---|
  | Centre (mm) | 86.9 | 148.0 | 202.6 | 251.1 | 314.2 | 367.3 | 397.9 | 425.1 | 449.4 |

  Mark them midway between the real slots rather than from numbers.

**Fret before or after gluing** (forum anecdote [26]):
- Fretting the loose board is easier, but tang wedging bends it into back-bow. Some builders forward-bow it before gluing.
- Fretting after gluing gives a flatter board and less levelling.
- No consensus. The professional sequences read ([14], and StewMac's refret flow [9]) fret on the neck. So fret after gluing.

**Pre-slotted vs stopped slots.** A professional builder stops slots about 1.1 mm (0.045") short of the edge to avoid visible slots and fret sprout [28] [read]. A pre-slotted board can't do that, so bevel the fret ends well.

### 2.4 Shaping the neck

**Outline.** Bailey [14] [read, outline]:
- bandsaw the neck;
- route the profile with a template (optional in his course);
- drill the tuner holes;
- fit the rod;
- glue the board;
- thickness the headstock;
- shape the board's end;
- mark out, then carve.

**Carving: Bailey's facets** [14] [read, outline]:
1. carve the side facets;
2. carve the top facet, which sets the neck's depth;
3. refine the side facets;
4. carve smaller facets;
5. blend in;
6. carve the heel and volute.

He then levels the board and frets.

**Carving: Erlewine** [12] [read]:
- **Tools:**
  - a coarse hand-cut rasp (StewMac Dragon) for bulk;
  - a half-round bastard file to blend;
  - a marking knife and small chisel for transition lines;
  - a single-edge razor blade burred into a scraper, or scraper blades;
  - 220–320 grit on a firm block;
  - a vise, a straightedge, a locking contour gauge, and shape templates.
- **Sequence:**
  1. mark high spots in pencil under raking light, with a witness line from the board edge round the back;
  2. compare with a reference neck or the gauges;
  3. remove bulk sparingly in short strokes, re-marking often;
  4. score transitions with a knife, set them with a chisel, then file up to the line, rolling the file;
  5. scrape out cross-grain marks;
  6. sand 220–320, not wrapping paper round the board edges yet;
  7. raise the grain with alcohol and re-sand, twice;
  8. sight down the centreline and across the shoulders.
- **Mistakes he names:**
  - removing too much early: you can't add wood back;
  - timid filing that leaves marks;
  - cross-grain scratches that show through finish;
  - oily hands or dirt on the wood before finishing;
  - "a hump meeting a valley".

**Other builders** (anecdote) [27]:
- Mark the depth at about frets 1 and 12 and rasp those two points to thickness first, then join them. Yamaha checks the same two places with a gauge.
- A spokeshave is faster than a rasp but "eats more out of the middle". Check straightness along the neck often.
- Some convert the cross-section to facets and carve them in series, smoothing each facet with the spokeshave.

**Headstock:**
- Thickness: Bailey 15–15.5 mm "for proper tuner fit" [14]; Fender 13.7 mm [B3·15]; the Gotoh SG381 listings conflict, at 13.75 or 15.25 mm maximum [B3·36]. Set it from the bought tuner.
- Thinning the head near the nut can absorb shock, and a volute reinforces the transition [4]. Neither is needed on a flat one-piece head [B3·32].
- **Tuner holes** (forum and retailer guides, anecdote-level) [24]:
  - use a drill press with a depth stop, never a hand drill;
  - a sharp brad-point bit (a lipped 10 mm brad point was preferred to a reamer);
  - drill from the face toward the back;
  - clamp a sacrificial backer under the exit, since drilling into open space chips out;
  - feed lightly, because the press can self-feed and tear out big chips;
  - drill one hole and check it before the rest.
- Bailey drills the tuner holes **before** thicknessing the headstock [14]. Any exit chip-out is then in wood that comes off later (inference from his order).

**Heel and pocket fit:**
- The neck should drop into the pocket or be a little snug [B3·46].
- Lacquer in the pocket makes the fit tighter and chips. Mask the pocket and the heel for finish [C2 §2.6, C2·34].
- Drill the neck pilot holes through the body with the neck clamped in the pocket:
  - 3.2 mm (1/8") pilot in maple, 3.6 mm in roasted maple;
  - 4.8 mm (3/16") clearance in the body;
  - set the depth with a block or tape;
  - wax the screws [B3·46–49, C2·6].
- **1° pitch:** the heel is thickest at its body end. Over 64/72/76 mm of heel, the difference is 1.12/1.26/1.33 mm (computed).

### 2.5 Frets

**Stainless wire from StewMac** [10] [read]:
- three sizes; jumbo is "Wide/highest" (#0150);
- $8.99 per 2-foot piece, or 52 ft for $116.89;
- a guitar needs about 6 ft;
- sized for the 0.58 mm (0.023") slot;
- no overbending needed: "curve it to your fretboard radius, and it stays put";
- "all StewMac fretting tools work except the Fret Tang Nippers";
- StewMac says it doesn't wear files and sandpaper prematurely.
- StewMac recommends its **Deluxe** Fret Tang Nippers for stainless [snippet in 9's search results; page not read].
- The page gives no crown or tang dimensions. Jescar FW57110-S jumbo is 2.79 × 1.45 mm [B3·26].

**Seating** (Gene Imbody, StewMac [9] [read]):
- **Slot prep:** clean the slots with naphtha and a Japanese-style slot-cleaning saw, then rinse again. Check depth with the gauge: the wire must bottom out.
- **Bending:** he used pre-radiused 7-1/4" wire on a 10" board, so pressure goes to the ends. A FretBender is worth it if you fret often.
- **Cutting:** cut at the slot with a flush-ground fret cutter, not a hardware flush cutter. Cut vertically, thumb on the wire.
- **Pressing or hammering:**
  - hammering is "a necessary skill even for those who press";
  - hammer faces brass and plastic, not steel;
  - seat the ends first, then work along;
  - pressing options are a fret press caul in a drill press, the Fret Arbor Press, or vise jaws with press jaws.
- **Gluing:** wax both sides of the fret, wick #10 thin CA under the ends with accelerator, and hold 15–20 s.
- **Levelling and polishing:** clean up with a razor blade, level, touch up with the radius block, crown, then polish with Micro-Mesh and Flitz.

**Glue options** (Erick Coleman, StewMac [8] [read]):
- frets can go in without glue if the slot fits;
- glue fills voids, stops frets creeping up and helps tone;
- **thin CA:** pre-filled with #20 and pressed, wicked in (#10) after seating, or #20 dropped into slots with the neck on end;
- **epoxy:** tape the board, pack the slots, press, leave about 5 min;
- **water-based glues** (Titebond, fish, hide): slippery, so frets creep; clamp with a radius beam overnight.

**Presses** [16] [snippet]:
- Fret Press Caul with 5 inserts (6"–16" radii; 3/8" shank for a drill press or arbor press): $97.07 (list $104.94);
- Jaws2: $226.31, or $169.86 without inserts;
- Jaws: $346.23.

**Fret ends:**
- the Fret Beveling File puts a uniform **35°** bevel on the ends: 3-3/4" $69.49, 7-1/2" $93.99 [17] [snippet];
- StewMac Fret End Dressing File #1175: about $18–30 in reseller listings [18] [snippet].

**Levelling, crowning and polishing** (StewMac i-2656 [11] [read, downloaded]):
1. Straighten the neck with the truss rod and a Fretbar, as straight as possible without back-bow. In a pinch, fret the low E at frets 1 and 17 and watch the gap at 9.
2. Tape off the board (optional).
3. Level with 320-grit Stikit, then a few passes of 400.
4. "Blue" the fret tops with a marker and re-crown with a Z-file, leaving the flat on top as thin as possible.
5. Polish with 400, then 600 to 1200 papers on a foam block, in long strokes.

**Other levelling notes:**
- Don't use a crowning file to remove height, because it leaves frets uneven [search-result snippet from StewMac, see 18].
- The MusicNomad S-File crowning file is $84.99 at Sweetwater [18] [snippet].

### 2.6 Nut

From Dan Erlewine's booklet "Nut Making and Setup" (StewMac I-5350, from his DVD and his book *How To Make Your Electric Guitar Play Great!*) [13] [read]:
- **Neck first:** straighten it before making the nut.
- **Material:** unbleached bone, or slippery synthetics (Slip-Stone, Graph Tech) for tremolos.
- **Fitting the blank:**
  - sand the bottom and sides flat on a board with double-stick paper: 120–150 grit, then 220 before fitting, then 320;
  - leave the ends long;
  - don't over-thin.
- **Height:** slot bottoms start **0.76 mm (0.030") above fret height**. The nut top sits half the thickest string's diameter above the slot bottoms. Erlewine's example: 1.0 mm (0.040") frets give a 1.8 mm (0.070") slot depth target.
- **Spacing:**
  - outer E strings about 1.6 mm (1/16") in from each end of fret 1, measured from the top of the bevelled ends;
  - the String Spacing Rule sets the middle strings.
- **Slotting:**
  - start the slots with a 0.25 mm (0.010") saw;
  - file with gauged files, with the nut in the vise;
  - back-file a ramp toward the peghead of about 6°, never steeper than 12–15°.
- **Final height:** file each slot until the file just nicks a feeler stack. Target about **0.5 mm (0.020") clearance on the low E and 0.25 mm (0.010") on the high E**, with the strings between following the radius. StewMac's general range is 0.18–0.51 mm (0.007–0.020") over fret 1 [C2·5].
- **Finishing:** polish 220→1500, then buff. Glue with 2–3 small drops of Titebond and let the strings clamp it for about an hour.

**Files** [19] [snippet]:
- a StewMac 6-file electric set (light, medium or heavy) is $148.14;
- single files from 0.25 to 1.42 mm (0.010–0.056") are $23.89 each;
- StewMac's own advice: choose files equal to, or a few thousandths larger than, the strings, and **rock a smaller file to widen a slot**. So 3–4 single files can do a whole nut.

**Pre-slotted nuts.** Fender sells pre-slotted bone nuts for 7.25" radius [snippet in the nut search]. A pre-slotted Fender-size nut cuts the job to sanding it to fit and lowering the slots (my judgement).

### 2.7 Books, PDFs and videos worth getting

| Item | Type | Cost | Why |
|---|---|---|---|
| *Fret Work Step-by-Step*, Erick Coleman with Dan Erlewine (StewMac, 2nd edition, 100 pp) [20] | Buy | $24.99 (was on sale at $12.50) [snippet] | The single most useful book for Josh's hardest job: stainless jumbo frets on a new board. Written by StewMac's techs |
| *Guitar Player Repair Guide*, 3rd edition, Dan Erlewine (Hal Leonard, 2007, 320 pp) [20] | Buy or borrow | $34.99 [snippet] | Nut, frets, set-up and truss-rod adjustment in one place, for after the build |
| *How To Make Your Electric Guitar Play Great!*, Dan Erlewine | Borrow | not checked | The source of StewMac's set-up numbers [13]. E6 (set-up) may use it |
| *Building Electric Guitars*, Martin Koch (3rd edition, sold by StewMac, with or without a plan) [29] | Buy or borrow | not checked | A whole-build book. Its contents list sections on fitting one-piece and two-way truss rods and making the peghead [29] [snippet]. **Not read** |
| *Make Your Own Electric Guitar*, Melvyn Hiscock | Borrow (library) | not checked | The classic UK build book. **Not read; no legitimate preview found.** Avoid the free PDF hosts that appear in searches |
| GuitarMaking.co.uk, "How to Make a Bolt On Neck", Mark Bailey (34 lessons) [14] | Paid course | price not shown | The closest match to Josh's job: a bolt-on neck by hand, carved in facets. Lessons behind membership |
| StewMac free sheets: I-2650 truss-rod channel [1]; I-5350 nut making [13]; i-2656 fret levelling [11] (downloaded); Radius Block Basics [6]; How to use glue for frets [8]; Essential Fretting Tools and Techniques [9]; Erlewine neck-shaping tips [12]; Neck Construction Tips [4] | Free | — | Read; the procedure in section 3 is built on them |

---

## 3. Playbook text, ready to paste

**Where it goes.** A new playbook, `playbooks/neck-build-by-hand.md`, or Part 4 of `fusion-guitar-bodies-necks.md` if E2's tree prefers. Plus two edits to Part 2 (P5). Each step names its source; untagged steps are my judgement.

**Log every measured result** in `runs/2026-10-25-offset-fly/neck-build-log.md`, one line per check, dated, as each stage ends. That's the decisions-in-files rule. "What's next?" is answered from that log.

---

### P1. Before you start (neck)

**When Josh says he's ready to start the neck, or asks what to buy for it:**

**P1.1 Confirm the decisions** (playbook 2.6). If any is open, ask; don't assume:
- **radius:** 9.5" as bought, or re-radiused to 7.25";
- **board wood:** maple or ebony. Tell him that maple needs a finishing plan before fretting (E5);
- **nut width:** 42 or 43 mm;
- **profile** and the depths `d1` / `d12`;
- **tuner model:** it sets `hs_thk`, `tuner_d` and the anti-rotation pin position;
- **truss rod:** StewMac #2652 18", or a 6 × 9 mm rod;
- **heel and pocket:** read `pocket_d` and `heel_thk` from the string-height stack-up decision [C2 §2.2].

**P1.2 Get the parts in hand, then measure them.** Enter each measurement into the Fusion user parameters before printing anything.
- **Fretboard:**
  - thickness at the centre;
  - nut-slot face to slot 1, 12 and 22, against 36.35 / 323.85 / 465.95 mm [B3 §4.1];
  - nut-slot width.
  - The real slots win over the model [B3·19].
- **Truss rod:**
  - overall length;
  - adjuster sleeve diameter and length;
  - bar width and depth.
  - Check against StewMac's table [1]: 1/4 × 3/8" channel; 3/8" × 2-1/8" adjuster for #2652.
- **Fret wire:** crown width and height, and tang height including the barbs.
- **Tuners:** hole diameter, maximum headstock thickness, anti-rotation pin or screw position, and post height.
- **Body (already cut):**
  - pocket width at the mouth and at the end;
  - pocket length;
  - depth at four corners.
  - These, not the model, set the heel.
- **Neck screws and ferrules:** screw length and root diameter.

**P1.3 Make the template pack in Fusion.** Make it from a Drawing at 1:1, exported as a PDF (Portable Document Format):
1. **Plan template:**
   - neck outline with the heel **0.25 mm oversize per side** (my judgement: it gets sanded to fit);
   - centreline and the nut line at x = 0;
   - fret lines 1, 12, 22 and `fb_end`;
   - tuner hole centres as 3 mm marks;
   - two 6.35 mm registration holes on the centreline in the waste beyond the headstock tip and the heel end;
   - the truss-rod channel and adjuster-pocket outline;
   - side-dot positions;
   - the NiteFly arc where the body edge crosses the neck.
2. **Side elevation:**
   - glue plane;
   - back depth line at each station;
   - headstock face (`hs_drop`) and back (`hs_thk`);
   - the transition curve, starting behind the adjuster pocket [B3·32];
   - heel thickness at both ends with the 1° line.
3. **Station sections** at frets 1, 5 and 12, the heel start and just behind the nut: each the full profile including the board, as female templates.
4. **Facet table.** At each station, draw lines tangent to the conic profile at 45°, then at 22.5° and 67.5°. Measure where each line meets the side line (distance down from the glue plane) and the bottom line (distance across from the centreline). Print it as a table: station, facet, offset down the side, offset across the back. The 45° facets are the first to carve; the others refine them [14]. Claude scripts this from the station sketches (`fusion-claude-mcp.md` conventions).
5. **Radius gauges** for the chosen radius (and 9.5" for comparison): a concave arc 70 mm long.
6. **Headstock template:** Josh's own design (never Parker's or Fender's), with tuner centres and the access slot.

Print at 100% (actual size). **Check the scale:** a 100 mm square and a 300 mm line on every sheet, measured with calipers, within 0.3 mm. Long templates get tiled; check each tile, and the total length nut-to-heel against the model. Glue the plan, headstock and section templates to 6–12 mm birch plywood or 6 mm acrylic with spray adhesive. Bandsaw and sand to the line. (Ask the shop whether the shop can cut these template boards from the DXF on the shop day; see section 4.)

**P1.4 Tools and materials list.** Show Josh this list. Ask what he already has, and log the gaps.

**Essential, with prices where checked** (USD, StewMac unless noted):

| Item | Price | Notes / cheaper alternative |
|---|---|---|
| Quartersawn roasted maple blank, at least 24 × 100 × 760 mm | not checked (StewMac's flatsawn plain torrefied is $88.99, out of stock [21]) | Quartersawn from another supplier |
| Slotted 25.5" Fender-style board, 9.5" | maple $29.99, ebony $64.99 [5] | |
| Hot Rod Low-profile 2-way, 18" #2652 | $11.29 [3] | 4 mm Allen key not included |
| Stainless wire, Wide/highest #0150, 3 × 2 ft | 3 × $8.99 [10] | |
| Nut blank (bone or Tusq) | not checked | A pre-slotted Fender-size nut saves time |
| Titebond Original; thin (#10) and medium (#20) CA; paste wax; masking tape | not checked | |
| Side-dot rod | not checked | Same diameter as the drill bit [23] |
| Stikit or plain paper 80–400; polishing papers 400–1200 | not checked | Plain paper on double-stick tape works [6] |
| 1/4" (6.35 mm) straight router bit | $37.89 list / $22.73 sale (#4604) [2] | Any good 1/4" straight or spiral bit cuts the same width |
| 3/8" (9.5 mm) straight bit, for the adjuster pocket | not checked | Replaces the $113.49 reamer [2] |
| Flush-trim bit with bearing (spiral if possible) | not checked | |
| 10 mm brad-point bit (or the tuner's size) | not checked | Lipped brad point preferred [24] |
| 8" radius block in the board's radius (and 7.25" if re-radiusing) | $15.99 each [7] | Doubles as the gluing caul |
| Coarse hand-cut rasp, half-round file, scrapers, marking knife | not checked | A razor blade burred on a steel edge makes a scraper [12] |
| Contour gauge | not checked | Printed station templates do most of the job |
| Fret slot depth check | not checked | A short piece of the fret wire works as a gauge [9] |
| Fret slot cleaning saw | not checked | |
| Fret Press Caul with 5 inserts (drill press) | $97.07 [16] | Uses Josh's drill press; the cheapest press option |
| Fret hammer, brass/plastic faces | not checked | Never steel [9] |
| Stainless-rated flush end nippers | not checked | Not StewMac's standard Fret Tang Nippers [10] |
| Fret beveling file (35°) | $69.49 (3-3/4") [17] | Cheaper: a flat mill file screwed into a hardwood block cut at 35° (my judgement) |
| Fret end dressing file | about $18–30 [18] | |
| Levelling beam, notched straightedge, fret rocker | not checked | A dead-straight aluminium bar or level, checked against a straightedge; a short steel rule as a rocker |
| Diamond crowning file or Z-file | S-File $84.99 [18] | |
| Feeler gauges, digital calipers, 300 mm steel rule, square | not checked | Probably already owned |
| Nut files for the strings used | $23.89 each, or $148.14 for 6 [19] | 3–4 single files; rock a smaller file to widen [19] |
| *Fret Work Step-by-Step* | $24.99 [20] | |

**Nice to have:** Jaws2 fret press ($169.86–226.31 [16]); StewMac piloted reamer ($113.49, unavailable [2]); side-dot drilling system ($149.99 [23]); FretBender; 18" aluminium radius beam [6]; Safe Slot nut guard and nut slotting gauge [13]; a neck rest.

**Rough total** for the priced essentials: about US$400–650, depending on board wood, files and the bevel-file choice (computed). Unpriced items are extra.

**Check at the end of P1:**
- every part is measured and logged;
- the parameters are updated;
- the templates are printed at verified scale and mounted;
- Josh has the essentials or a plan for each gap.

---

### P2. The neck build, stage by stage

Coach one stage at a time. At the start of a stage, read its steps to Josh. At the end, ask for the check measurements, log them, and only then move on. If a check fails, go to P3.

**Order:** 1 blank → 2 channel → 3 outline, tuner holes, heel pitch → 4 board prep → 5 glue-up → 6 headstock → 7 carve → 8 board level and radius → 9 frets → 10 side dots → 11 nut → 12 fit to the body.

#### Stage 1. Blank and layout

1. Let the blank sit in the shop for at least a week, on stickers [22].
2. Inspect it:
   - growth rings near-perpendicular to the face;
   - no runout leaving the face at the headstock or the heel transition;
   - no checks or knots.
   Photograph the end grain and both faces for the log.
3. Flatten the glue face. Square one edge to it. Make the long edges parallel. Plane or rip so the planned centreline is exactly midway between them.
4. Scribe the centreline on the glue face, full length. Mark x = 0 (the nut-slot face) from the plan template. Mark the fret 1, 12 and 22 lines, and the heel end.
5. Drill the two registration holes on the centreline in the waste, using the plan template on the drill press.

**Check:**
- glue face flat under a straightedge (no gap over 0.1 mm), lengthways and across;
- centreline equidistant from both edges within 0.2 mm at both ends;
- thickness at least the deepest point plus 2 mm (the heel's maple depth from the side elevation);
- straight and flat again after acclimating (no movement over 0.2 mm).

#### Stage 2. Truss-rod channel (blank still rectangular)

1. Set the router for the 1/4" bit (a true 6 mm bit for a metric rod [B3·43]). Use a router table with a fence, or a handheld router with an edge guide, referenced off the long edge [1][4].
2. Mark both channel ends from the template. The channel stops at both ends so the rod fits snugly end to end.
   - **Check the rod's instruction sheet** for whether the heel end must be closed (unsourced).
   - A handheld plunge router is easier for stopped ends.
3. **Flip check for centring.** Take a first pass about 1 mm deep. Turn the blank end for end, referencing the other edge, and pass again. If the groove widens, the fence is off by half the widening. Re-set before going deeper.
4. Cut to depth 9.53 mm (3/8") in about three passes of about 3 mm [2] (pass depth is my judgement).
5. **Adjuster pocket** (#2652): widen the top of the channel to 9.5 mm (1.6 mm, or 1/16", each side) for the last 54 mm (2-1/8") at the headstock end. StewMac reams a 3/8" round hole there [1]. With a 3/8" straight bit, rout a flat-bottomed slot to the same depth instead (my judgement).
   - **Then the access slot:** continue the pocket past the nut line as an open slot in the headstock face, about 25–30 mm long, sloping up to the face. The short leg of the 4 mm key must seat fully in the adjuster (check with the real key).
6. If the headstock face is dropped (`hs_drop` > 0), rout the step now, square to the centreline at the nut line, while the blank is still flat.
7. Fit the rod [1]:
   - flat side up toward the board;
   - tap it home gently if tight;
   - adjuster end at the nut line, per the model;
   - turn the adjuster both ways a quarter turn to see that it moves, then return it to neutral.
   Don't glue it.

**Check:**
- channel centred within 0.2 mm at both ends (measure from both edges);
- depth 9.53 mm ±0.1 at several points;
- rod top flush with the glue plane or up to 0.2 mm below, never proud;
- no rattle when shaken (the shrink-wrap should prevent it [3]);
- the key reaches the adjuster through the access slot.

#### Stage 3. Outline, tuner holes and the heel pitch

1. Pin the plan template to the blank through the registration holes. Add double-sided tape, plus screws in the waste only.
2. Bandsaw about 1–2 mm outside the line [14].
3. Router flush-trim to the template. In end grain (the headstock tip, the heel end), take light passes and cut so the bit runs downhill with the grain. Bandsaw closer first where the grain runs out.
4. **Tuner holes, before the headstock is thinned** [14]:
   - drill press with a depth stop and a sharp brad-point bit [24];
   - drill from the face, with a backer board clamped tight under the exit [24];
   - light feed [24];
   - drill one hole and check the tuner fits before the rest [24];
   - use the template as the drill guide [14].
   Drill the anti-rotation pin holes from the back after Stage 6, from the tuner's template.
5. **Heel thickness and the 1° pitch, while the glue face is still flat:**
   1. From the side elevation, mark the heel's maple thickness on both heel sides at the body end, and at the heel start (body end minus L × tan 1°: 1.26 mm over 72 mm). The heel is **thickest at its body end** [B3 §2.4].
   2. Remove the waste down to the lines. Either:
      - a router on a bridge sled spanning two rails clamped beside the neck, the rails shimmed to slope 1° along the heel;
      - or saw and block plane, finished on a sanding board.
   3. The same sled thicknesses the headstock in Stage 6 (my judgement).
6. Leave the heel sides 0.25 mm per side oversize (P1.3). They're fitted in Stage 12.

**Check:**
- outline within 0.3 mm of the template;
- headstock outline clean, with no tear-out at the tip;
- tuner holes at the right diameter, square to the face, with the tuner bushing a firm fit;
- heel thickness at all four corners: side to side within 0.05 mm, end to end differing by L × tan 1° ±0.1 mm, **thicker at the body end**;
- heel bottom flat under a straightedge in both directions.

#### Stage 4. Fretboard preparation

1. Confirm the board against the model: nut-slot face to slots 1, 12 and 22 (P1.2).
2. **Fit check on slot 23** (cut off later anyway). Press a 30 mm piece of the fret wire into slot 23 with the press caul. Note:
   - how hard it presses;
   - whether the ends stay down;
   - whether the tang bottoms out [9].
   Then try the nippers and the bevel on it. This checks the slot fit and the overbend question [10][34] before any real fret goes in.
3. Cut the board to length at `fb_end`, between slots 22 and 23. Square the end.
4. Rough-taper the board on the bandsaw to about 1 mm outside the neck outline. Use the plan template's board edges, symmetric about the centreline.
5. Scuff the glue faces with 80–120 grit, never finer than 180 [4]. Vacuum the dust.
6. **Registration** [4]:
   1. Push two staples into the neck's glue face, one between the nut and fret 1 and one between the last two frets, off the rod channel.
   2. Nip each to leave spikes 2.4–3.2 mm proud.
   3. Lay the board on dry, aligned on the centreline and with the nut slot at x = 0. Press it down so the spikes dent it.
   4. Lift it, and check the dents line up when you re-seat it.
   - Alternative: pins through holes in slots 1 and 21, off-centre, checked to seat in the neck [25].

**Check:**
- board centreline on the neck centreline within 0.3 mm at both ends in the dry fit;
- nut-slot face on the x = 0 mark within 0.3 mm;
- the board seats flat, with no rocking on the staples.

#### Stage 5. Glue the board

1. Put masking tape over the rod and channel so no glue gets in. Glue keeps a 2 mm margin from the channel edges.
2. Have ready:
   - as many clamps as fit (one every 50 mm or so) [25];
   - the radius block(s) or a stiff caul;
   - wax paper between caul and board [25].
   The neck's back is still flat and bears on a flat bench or board.
3. Spread a thin, even coat of Titebond on the neck face. Seat the board on the staple dents. Clamp from the middle out [4][25].
4. Re-check the centreline at both ends after the first clamps. The board slides on wet glue [4].
5. Clean the squeeze-out. Leave it clamped overnight.
6. Next day, clean the glue out of the slots with the slot-cleaning saw [9]. Flush-trim the board edges to the neck sides with the flush-trim bit, taking light cuts because slots are exposed at the edges. Or trim with a sanding stick.

**Check:**
- no gaps along either glue line (a 0.05 mm feeler won't enter);
- board centred within 0.3 mm at nut and end;
- slots clear of glue;
- the rod still turns both ways a little (if you can reach it).

#### Stage 6. Headstock thickness and transition

1. Thickness the headstock from the back to `hs_thk`, set from the bought tuner (13.7–15.5 mm [14][B3·15][B3·36]). Use the router sled or saw and plane, finishing flat.
2. Shape the transition curve from the side elevation. Start it **behind** the adjuster pocket, never over it [B3·32]. Rough with a rasp or a drum sander in the drill press. Refine with a file, rolling it along the curve [12].
3. Drill the tuner anti-rotation pin holes from the back, from the tuner template.

**Check:**
- headstock thickness at six points within 0.2 mm of target;
- face flat;
- the tuners fit fully, with bushings seated and pins in;
- wood under the adjuster pocket and access slot at least what the model shows.

#### Stage 7. Carve the back

1. Fit the heel sides to the pocket first: do Stage 12 step 1 now, because the heel was left 0.25 mm oversize per side and won't seat until then. Then seat the heel and scribe the body's edge onto the neck, drawing the line where the body's top meets the neck sides and back. **No wood comes off between that line and the heel end**, the part inside the pocket.
2. Mark the depth at each station on the neck sides. Mark the centreline on the back. Mark the facet lines from the facet table (P1.3, item 4), joined between stations with a flexible batten [14][27].
3. Hold the neck with the board face down on a padded cradle, the headstock clamped. Don't clamp on the board edges.
4. Carve in this order [14]:
   1. the side facets;
   2. the back facet, down to the depth line;
   3. refine the sides;
   4. the smaller facets;
   5. blend.
   - Use a coarse rasp in short strokes, re-marking after every few minutes [12]. A spokeshave is faster but digs into the middle, so check straightness with a rule along the neck often [27].
   - Stop at each station and try its template before going further [12][27].
5. **Heel transition:** knife the line, set it with a chisel, then file up to it, rolling the file so the curve flows [12]. Blend from the carved back into the flat-sided heel outside the scribed line only. **Headstock transition:** the same way.
6. Scrape out cross-grain marks [12]. Sand 220–320 on a firm block, without rounding the board edges yet [12]. Raise the grain with alcohol and re-sand, twice [12].

**Check:**
- each station template fits with no light at the centre or the shoulders;
- depths at frets 1 and 12 within 0.3 mm of `d1` / `d12` (measured with the board, no frets);
- sighting along the neck shows no "hump meeting a valley" [12];
- heel faces inside the scribed line untouched;
- Josh holds it and approves the feel. Feel is his call; the numbers are the guide.

#### Stage 8. Board level, radius, slots

1. Set the truss rod to neutral. Check the board with a notched straightedge.
2. Level with the radius block, or the longest beam available, at 120 grit, then 220 [6]:
   - pencil scribbles across the board;
   - straight strokes along it;
   - never twist the block;
   - sand until the marks go.
3. **If re-radiusing to 7.25"** (only if Josh chose it):
   1. Use the 7-1/4" block [7], starting at 80–120 grit [6]. The block works the edges first.
   2. Keep going until a 7.25" radius gauge fits at the nut, fret 12 and the board end.
   3. Expect to remove at least 0.29 mm at the nut edges and 0.49 mm at the end edges (computed).
   4. Finish at 220.
4. **Slot depth at both edges and the centre of every slot.** Use the depth gauge or a piece of the wire [9]. The tang must bottom out with the crown's feet on the board. Shallow slots: deepen with a depth-stopped slot saw, or reduce the tang [31].
5. Clean the slots again [9].

**Check:**
- straightedge over the full board shows no gap over 0.08 mm (0.003") [9];
- the radius gauge fits along the board;
- every slot passes the depth check at both edges;
- board edges not rolled (straightedge along each edge).

#### Stage 9. Frets (stainless, jumbo)

1. Tape the board between slots if it's ebony, or if a maple board is already finished (E5) [8].
2. Bend the wire to the board's radius [10]. Use the slot-23 fit check (Stage 4) to decide on a slight overbend: if the ends lifted there, bend tighter [9][34].
3. Cut each fret 3–5 mm longer than the slot each side. Cut with stainless-rated nippers [9][10].
4. **Seat** with the press caul in the drill press. Use the insert nearest the board's radius [16]. Support the carved back under each fret on a padded block. Seat the ends first, then the middle [9]. Tap any lifted end with the brass/plastic hammer [9].
5. **Glue** [8][9]:
   - wax the board edges and fret sides;
   - wick #10 thin CA under each end, with accelerator if used;
   - hold 15–20 s;
   - or use Titebond in the slots and clamp with the radius block overnight [8].
6. Nip the ends flush. File them flush with the board edge. Bevel at **35°** with the beveling file or the homemade block [17]. Round and smooth each end with the end-dressing file [18].
7. **Level** [11]:
   - set the neck **dead straight** with the truss rod and a straightedge;
   - support the neck;
   - mask the board;
   - mark the fret tops;
   - level with 320 on the beam until every fret shows a fresh flat, then a few passes at 400.
   - Check with the rocker over every three frets.
8. **Crown:** re-mark the tops and file with the Z-file or diamond crowning file until a hairline of marker remains [11]. Don't use the crowning file to lower a high fret [18].
9. **Polish:** 400 → 600 → 1200 papers on a foam block, in long strokes [11], then metal polish [9].

**Check:**
- no gaps under any fret (a 0.05 mm feeler won't enter at the ends);
- the rocker doesn't rock anywhere;
- smooth ends: slide a hand along both edges;
- crowns round with a hairline top;
- no file marks on the board.
- **Log the fret height after levelling:** it feeds the nut height and C2's stack-up (`fret_h`).

#### Stage 10. Side dots

1. Clamp the neck on its side on the drill press, against a fence, with scrap plywood under it [23].
2. Drill at the centres midway between the real slots (table in 2.3), centred on the board's edge thickness. Use the bit that matches the dot rod [23]. Set the depth with a stop collar.
3. Glue the rod in with CA. Trim it with a flush-cut saw or chisel, then sand flush. This is where Bailey cleans up the sides [14].

**Check:** dots in line, all at the same height, flush, double at fret 12.

#### Stage 11. Nut

1. Neck straight [13]. Clean the nut slot.
2. Sand the blank to fit the 3.18 mm (1/8") slot: 120–150 grit, then 220, then 320, on a flat board. Ends left long [13].
3. **Mark:**
   - the slot-bottom line 0.76 mm (0.030") above the fret height logged in Stage 9, following the radius;
   - the top at half the thickest string's diameter above that [13];
   - outer strings 1.6 mm (1/16") in from the fret-1 ends;
   - the middle strings with a spacing rule or calipers [13].
4. Start the slots with a 0.25 mm saw. File with gauged files, nut in the vise, ramping about 6° (never over 12–15°) toward the headstock [13]. For the vibrato, use a slippery material or lubricate the slots [13].
5. String up. Bring each slot down until the clearance at fret 1 is about 0.5 mm (0.020") on the low E and 0.25 mm (0.010") on the high E, following the radius. Use feeler gauges as a stop [13].
6. Trim, shape and polish (to 1200–1500). Glue with 2–3 drops of Titebond under string tension [13].

**Check:**
- clearance at fret 1 per string, logged;
- no string binds (tune up and down, and dip the vibrato);
- strings sit in the slots and don't pop out on a hard bend.

#### Stage 12. Fit to the body

1. Sand the heel sides to fit the pocket (first done before Stage 7; re-check now). Rub chalk or pencil on the heel sides to find the tight spots, and use a square-edged sanding block. Target: the neck drops in, or is a little snug [B3·46].
2. Check alignment with the neck seated: a straightedge or two strings from the nut centre to the bridge centre. Both outer strings sit the same distance from the board edges.
3. Drill the neck screw pilots **through the body** with the neck clamped in [B3·46][C2·6]:
   - 3.6 mm in roasted maple [B3·49];
   - depth from the screw length, with a stop block or tape;
   - stop well short of the board;
   - keep clear of the rod channel [B3 §7];
   - wax the screws [B3·46].
4. Mask the heel and the pocket before any finish [C2 §2.6].

**Check:**
- fit snug with no visible gap at the pocket walls;
- outer strings equidistant from the board edges within 0.3 mm at fret 22;
- screws pull the heel down flat (no rocking);
- stack-up re-measured with the real parts: string height at the saddles inside the bridge's range [C2 §2.2].
- Set-up then belongs to E6.

---

### P3. When something goes wrong on the neck

**When Josh reports a neck problem:** ask for a photo and the measurement. Find the case below, then log what happened and the fix.

| Problem | Do this | Source |
|---|---|---|
| Channel off-centre (found by the flip check) | Stop. Re-centre the fence. If the error is under 0.5 mm and only 1 mm deep, go on: the board covers the top. More than that: widen evenly and add a glued filler strip on one side (my judgement), or ask before going on | [1] |
| Rod rattles | StewMac rods are shrink-wrapped [3]. Add a strip of tape on the rod's sides, never on top | my judgement |
| Board slid in the glue-up | Unclamp at once, wipe, re-seat on the staple dents, re-clamp | [4][25] |
| Tear-out at a tuner hole exit | If the headstock isn't thinned yet, it comes off in Stage 6 [14]. If it is, fill with matching dust and CA, and use the tuner washer to cover | [24]; fill is my judgement |
| Too much wood off one station | Stop carving there. Re-draw the profile in Fusion at the new depth (the profile follows it) and blend neighbours to match. Never chase symmetry by taking more | [12] |
| Slot too shallow after radiusing | Deepen with a depth-stopped slot saw, or reduce the tang | [9][31] |
| Fret ends won't stay down | Re-press, wick thin CA under the ends, and hold; next frets get a slightly tighter bend | [8][9][34] |
| A high fret after levelling | Re-seat it (press or tap) first; level again only if it stays high. Don't lower it with a crowning file | [9][18] |
| Nut slot too low (buzz on open string) | Shim under the nut, or make a new nut; next time stop on the feeler gauges | [13] |
| Heel too loose in the pocket | A veneer shim on one heel side, glued and re-fitted (my judgement). Never shim under the heel to fix width: that changes the angle [C2 §2.2] | |

---

### P4. When Josh asks "what's next on the neck?"

1. Read `neck-build-log.md` and find the last stage whose check passed.
2. If a check is missing, ask for that measurement first.
3. Read out the next stage's steps from P2, with the tools it needs (P1.4). Say whether anything in it is irreversible: drilling, gluing, carving past the template.
4. If the next stage needs a decision (radius, board finish, tuner), ask for it before the steps (P1.1).

---

### P5. Edits to existing playbook sections

- **`fusion-guitar-bodies-necks.md` §2.5 "CNC for the neck (3-axis)":** if Josh confirms no CNC for the neck, rename it "Templates from the model". Replace its bullets with P1.3 (the template pack and the scale check). Keep the registration-hole idea, but as two 6.35 mm holes on the centreline in the waste for pinning the plan template.
- **§2.3 step 11 (holes):** add "tuner holes drilled through the full blank before the headstock is thinned [E4 P2 stage 3]".
- **§2.6 open decisions:**
  - add "board end width = heel width (56) or a step";
  - add to item 2 (board wood) "maple needs a finishing plan before fretting; ebony doesn't".
- **TODO.md, Neck section:** "CNC the parts that need precision" and "Ask the shop whether the body and the neck both fit in one shop day" go if the neck is hand-built. Add "ask the shop whether he'll cut the template boards from the DXF".

---

## 4. Open questions

**For Josh:**
1. **No CNC for the neck: confirm.** Playbook 2.5 and TODO still plan to CNC the heel, channel, headstock and tuner holes. Or would the shop cut only the template boards (plywood or acrylic) from the DXF on the shop day?
2. **Radius.** Is 7.25" worth it with jumbo stainless frets? It means re-radiusing, tighter bends, the shallowest edge slots and choke-prone bends (B3 §9). 9.5" as bought skips Stage 8 step 3 and its risk.
3. **Board wood.** Maple (needs a finish plan with E5) or ebony ($35 more, oil only).
4. **Tuner model.** It sets `hs_thk` (13.7–15.5 mm), the hole size and the pin position.
5. **Board end width.** Make it 56 mm to match the heel, or accept a 0.5 mm step per side?
6. **Pre-slotted nut**, or a blank cut from scratch?

**Things to measure (P1.2):**
1. StewMac board: slot depth at the centre and edges of slots 1, 12 and 22 (not published [5]); thickness; slot positions.
2. Fret wire: tang height including the barbs; crown height. Then fret height after levelling.
3. Truss rod: adjuster sleeve diameter and length; does the rod need a closed channel end at the heel? (Check its sheet.)
4. The cut body's pocket: width, length and depth at four corners.

**For other researchers:**
- E5 (finishing): roasted maple neck finish; maple board order (before or after frets); masking the heel.
- E6 (set-up): truss-rod relief targets and nut clearance to match P2 stage 11.

---

## 5. Sources

1. StewMac, "Truss Rod Channel for Hot Rod Low Profile Truss Rods" (instructions I-2650). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-truss-rod-installation-and-repair/truss-rod-channel-for-hot-rod-low-profile-truss-rods/ **[read]**
2. StewMac, "Installation Tools for Low-profile Truss Rod" (bit #4604, reamer #4617). https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-truss-rods/installation-tools-for-low-profile-truss-rod/ **[read]**
3. StewMac, "Hot Rod Low-profile 2-Way Truss Rod". https://www.stewmac.com/luthier-tools-and-supplies/materials/truss-rods/adjustable-truss-rods/hot-rod-low-profile-2-way-truss-rod/ **[read]**
4. StewMac, "Neck Construction Tips and Techniques". https://www.stewmac.com/video-and-ideas/online-resources/neck-building-and-repair-and-setup/neck-construction-tips-and-techniques/ **[read]**
5. StewMac, "Slotted Fingerboard for Fender Guitar, 9-1/2" Radius". https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-9-1-2-radius **[read]**
6. StewMac (Erick Coleman), "Radius Block Basics". https://www.stewmac.com/video-and-ideas/online-resources/neck-building-and-repair-and-setup/radius-block-basics **[read]**
7. StewMac, "8" Radius Blocks". https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-sanding/8-radius-blocks/ **[read]**
8. StewMac Trade Secrets #319 (Erick Coleman), "How to use glue for guitar frets", 2 Dec 2018. https://www.stewmac.com/video-and-ideas/trade-secrets/how-to-use-glue-for-guitar-frets/ **[read]**
9. StewMac (Gene Imbody), "Essential Fretting Tools and Techniques" (video transcript). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-and-instrument-fretting-and-fretwork/essential-fretting-tools--techniques/ **[read]** (both parts). The "Deluxe Fret Tang Nippers for stainless" line is from a search-result snippet of a StewMac page **[snippet]**.
10. StewMac, "StewMac Stainless Steel Fretwire". https://www.stewmac.com/luthier-tools-and-supplies/materials/fretwire/stewmac-stainless-steel-fretwire/ **[read]**
11. StewMac, "Fret Level + Dress Deluxe Tool Set Instructions", sheet i-2656 (06/20), PDF. https://www.stewmac.com/globalassets/video-and-ideas/online-resources/fretting/fret-level--dress-tool-set-instructions/fret-level--dress-deluxe-tool-set-instructions **[read]**, downloaded to `downloads/E4/stewmac-fret-level-dress-i2656/` (379,929 bytes).
12. StewMac Trade Secrets, "How to Shape a Guitar Neck: Dan Erlewine's tips". https://www.stewmac.com/video-and-ideas/trade-secrets/dan-erlewines-tips-for-shaping-a-guitar-neck/ **[read]**
13. StewMac, "Nut Making and Setup" (Dan Erlewine, I-5350; from *Nut Making Step-by-Step* and *How To Make Your Electric Guitar Play Great!*). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-nut-and-saddle-setup-and-repair/nut-making-and-setup/ **[read]**
14. Mark Bailey, GuitarMaking.co.uk, "How to Make a Bolt On Neck" (34-lesson course outline and free description). https://guitarmaking.co.uk/course/how-to-make-a-bolt-on-neck/ **[read: outline and free text only; lessons are paid]**. Also "Locate the Fretboard" (free intro only). https://guitarmaking.co.uk/lesson/locate-the-fretboard/ **[read: intro]**
15. (Not used.)
16. StewMac fret presses: Fret Press Caul with 5 inserts (#4365), Jaws (#4431), Jaws2 (#4266/4267), prices via search results. https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-fretting/fret-press-caul-with-5-fret-press-inserts ; https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-fretting/jaws2-fret-press **[snippet]**
17. StewMac, "Fret Beveling File" (35° bevel; #3760, #3775). https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/files/fret-beveling-file/ **[snippet]**
18. Fret end and crowning file prices: StewMac Fret End Dressing File #1175 (eBay resellers), https://www.ebay.com/p/2133148208 ; MusicNomad S-File (Sweetwater), https://www.sweetwater.com/store/detail/MN850--musicnomad-s-file-safe-zone-fret-crowning-file/reviews . The warning against lowering frets with a crowning file is from a StewMac page snippet in the same search **[snippet]**
19. StewMac, "Gauged Nut Slotting File Set for Electric Guitar" (#0881–0883) and single files. https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-nuts-and-saddles/gauged-nut-slotting-file-set-for-electric-guitar/ **[snippet]**
20. Books: StewMac, *Fret Work Step-by-Step* (#1550), https://www.stewmac.com/luthier-tools-and-supplies/supplies/books-plans-dvds/fretting/fret-work-step-by-step/ ; Hal Leonard, *The Guitar Player Repair Guide*, 3rd edition, https://www.halleonard.com/product/331793 **[snippet]**
21. StewMac, "Torrefied Maple Electric Guitar Neck Blanks". https://www.stewmac.com/tonewoods/wood-parts/electric-guitar-necks/torrefied-maple-electric-guitar-neck-blanks **[read]**
22. Madlad Instruments, roasted flame maple neck blank listing (acclimating advice; seller anecdote). https://reverb.com/item/95413058-madlad-instruments-1a-figured-torrified-roasted-flame-maple-guitar-neck-blank-2026-unfinished **[snippet]**
23. StewMac side dots: "How to Drill Fretboard Side Dots" (page has little text), https://www.stewmac.com/video-and-ideas/online-resources/how-to-install-and-repair-instrument-binding-and-purfling/how-to-drill-fretboard-side-dots/ **[read]**; drilling system and bit sizes, https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/jigs-and-fixtures-for-guitar-building-and-repair/stewmac-fretboard-side-dot-drilling-system/ **[snippet]**; "Installing side dots with the help of plywood scraps", https://www.stewmac.com/video-and-ideas/online-resources/how-to-install-and-repair-instrument-binding-and-purfling/installing-side-dots-with-the-help-of-plywood-scraps **[snippet]**
24. Tuner holes: StewMac "Guitar Tuner Drill Jig Instructions", https://www.stewmac.com/video-and-ideas/online-resources/guitar-tuning-machine-installation-and-repair-information/guitar-tuner-drill-jig-instructions-/ ; StewMac Tips du Jour mailbag 64, https://www.stewmac.com/video-and-ideas/tips-du-jour/mailbag-episode64-drilling-tuner-holes/ ; Guitar Kit World guide, https://guitarkitworld.com/blogs/resources/complete-guitar-headstock-drilling-guide ; thefretboard.co.uk, https://thefretboard.co.uk/discussion/80906/shaping-and-drilling-a-headstock **[snippet]** (forum parts are anecdote)
25. Fretboard locating pins and clamping, builder forums (anecdote): luthiersforum.com p=605417, p=726182; guitarmaking.co.uk community thread "not only do i suck at routing…"; MIMF p=65687. https://www.luthiersforum.com/forum/viewtopic.php?p=605417 **[snippet]**
26. Fretting before or after gluing, builder forums (anecdote): thefretboard.co.uk discussion 83344; luthiersforum.com p=743616, p=679534. https://www.thefretboard.co.uk/discussion/83344/putting-frets-into-fretboard-before-attaching-to-neck **[snippet]**
27. Neck carving, builder forums (anecdote): luthiersforum.com p=483175, p=641403; Yamaha, "How the Electric Guitar is Made". https://www.luthiersforum.com/forum/viewtopic.php?p=483175 ; https://www.yamaha.com/en/musical_instrument_guide/electric_guitar/manufacturing/manufacturing002.html **[snippet]**
28. Gene Baker, "Mean Gene's Guitar Chronicles" / "So you want to build a guitar, pt 6", Premier Guitar, 9 Jan 2008. https://www.premierguitar.com/articles/so-you-want-to-build-a-guitar-pt-6-1 **[read]**
29. Martin Koch, *Building Electric Guitars*: contents listing (biggerbooks, ISBN 9783901314070) and StewMac 3rd-edition page. https://www.biggerbooks.com/building-electric-guitars-how-make/bk/9783901314070 ; https://www.stewmac.com/luthier-tools-and-supplies/supplies/books-plans-dvds/building-electric-guitars-3rd-edition/ **[snippet]**. Book not read.
30. Melvyn Hiscock, *Make Your Own Electric Guitar*: no legitimate preview or contents found; search results offered only unauthorised-looking PDF hosts, not opened. **Not read.**
31. StewMac, "Reduce Fret Tang Height for Shallow Fret Slots". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-and-instrument-fretting-and-fretwork/reduce-fret-tang-height-for-shallow-fret-slots/ **[snippet]**
32. StewMac, "Fret Slot Depth Gauge". https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/tools-for-fretting/fret-slot-depth-gauge **[snippet]** (gauge lines from [B3·24])
33. (Not used.)
34. StewMac, "How to use a Fret Hammer" (advises slight overbending). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-repair-tools-and-repair-techniques/how-to-use-a-fret-hammer **[snippet]**

**Reused from earlier rounds** (see those reports for tags): [B3·15] Fender headstock thickness; [B3·19] StewMac boards; [B3·24] slot depth gauge lines; [B3·26] Jescar jumbo; [B3·32] Dantzig on headstock weakness; [B3·36] Gotoh SG381; [B3·43] 6 mm channels; [B3·46–49] neck fit and pilot holes; [C1·6] off-centre channel; [C2·5] StewMac nut clearance; [C2·6] StewMac assembly guide part 3; [C2·34] masking the pocket.

**Not reached:** Fender's and Warmoth's neck guides. Both refused fetches in round one [B3, C2 §3]. I didn't spend calls retrying them.
