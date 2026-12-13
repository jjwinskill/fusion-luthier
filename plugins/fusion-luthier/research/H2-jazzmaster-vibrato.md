# Jazzmaster vibrato + Mastery M1: dimensions for a true-scale top view

Researched 2026-12-10. All lengths in millimetres (mm), inches (in) where the source gives inches.

## How to read the labels

- **VERIFIED**: I read the number on the page or drawing cited.
- **APPROXIMATE**: measured by me from a published drawing, a third-party clone part, a retailer listing, a forum post, or a search-result snippet of a page I could not open. Each one says which.
- **ESTIMATE**: my own calculation or judgement, with nothing published to check it against.

Fender publishes no dimensioned drawing of the Jazzmaster vibrato plate or its body route. fender.com, offsetguitars.com, TDPRI (Telecaster Discussion Page Reloaded), Reverb and Warmoth all refused automated fetches (HTTP 403 (Forbidden) errors, or a redirect to a paid bot gateway). Numbers from those sites appear here only as search-result snippets and are marked that way.

### The three best sources, and why I used them

1. **StewMac Golden Age Jaguar/Jazzmaster tremolo, item 1303: dimensioned spec drawings** (mm and inch versions). This is a reproduction built to fit stock Fender routes and the standard six-screw footprint. It is the only fully dimensioned published drawing of a Jazzmaster-style plate I found.
   - Product page: https://www.stewmac.com/parts-and-hardware/bridges-and-tailpieces/bridges-and-tailpieces-for-electric-guitar/tremolos/golden-age-bridge-and-tremolo-for-jaguarjazzmaster
   - mm drawing: https://www.stewmac.com/globalassets/product-images/m002000/m002600/m002693-golden-age-bridge-and-tremolo-for-jaguar/001303-spec-mm.jpg
   - inch drawing: https://www.stewmac.com/globalassets/product-images/m002000/m002600/m002693-golden-age-bridge-and-tremolo-for-jaguar/001303-spec-in.jpg
   - bridge drawing (item 1301): https://www.stewmac.com/globalassets/product-images/m002000/m002600/m002693-golden-age-bridge-and-tremolo-for-jaguar/001301-spec.jpg
2. **Electric Herald free 1:1 Jazzmaster vector PDFs (Portable Document Format)** from https://www.electricherald.com/fender-jazzmaster-guitar-templates/ . The site says "Exact accuracy cannot be guaranteed".
   - `Fender-Jazzmaster-Front&Back.pdf` (https://www.electricherald.com/diagrams/fenderjazzmaster/Fender-Jazzmaster-Front%26Back.pdf) is a full-guitar front view with neck, frets, bridge thimbles, vibrato plate and the body route drawn hidden.
   - `Fender-Jazzmaster-Body-Route-Pickguard.pdf` (https://www.electricherald.com/diagrams/fenderjazzmaster/Fender-Jazzmaster-Body-Route-Pickguard.pdf) is a CNC (computer numerical control) route drawing. Its metadata title is "JAZZMASTER ROUTE AND PICKGUARD.MCX", a Mastercam file by "ehawley", 2009.
   - I pulled the vector coordinates out of both files (72 points per inch).
   - **Scale check:** in the front view, nut to fret 1 measures 1.4308 in against a theoretical 1.4313 in for 25.5 in scale, and the 12th and 21st frets fall exactly where they should. So the drawing really is 1:1 at 25.5 in scale.
   - The two files agree with each other on the route to within 0.3 mm.
   - Everything measured from them is **APPROXIMATE (measured from a hobbyist 1:1 drawing)**.
3. **Mastery's own site**:
   - specs: https://masterybridge.com/spec/
   - FAQ (frequently asked questions): https://masterybridge.com/products/faq/
   - vibratos: https://masterybridge.com/products/vibratos/
   - products: https://masterybridge.com/product/m1-mastery-bridge/ , /product/m1-kit/ , /product/m2-mastery-bridge/ , /product/m10/ , /product/omv/ , /product/omvn/ , /product/mv/

### Coordinate convention used below

- Origin is the **midpoint between the two bridge thimble centres**.
- **+y runs toward the tail (strap button)** along the string centreline.
- **+x is the treble side**, for a right-handed guitar seen from the front with the neck up.

---

## 1. Fender Jazzmaster vibrato tailpiece (vintage "floating tremolo")

### 1a. Which way round it sits (important for the drawing)

The plate's **narrow, rounded end faces the bridge**. The **wider, flatter end faces the tail**.

- The **lock button** sits at the front centre, nearest the bridge.
- The **arm socket** sits on the treble side, toward the front.
- The **string plate** (the rocking piece the strings anchor in) sits in a slot at the **rear** of the plate.
- So the strings run from the bridge **over the plate** to the string plate.

What supports this:

- **Mastery, VERIFIED:** "The internal fulcrum plate is secured by three flat head Phillips machine screws so your E strings will not rest against the top of the screws." Those three screws sit just in front of the rear slot, so the strings pass over the plate. (https://masterybridge.com/spec/ and https://masterybridge.com/products/vibratos/)
- **Mastery, VERIFIED:** the string-plate cutout is "deeper to prevent the ball ends of your strings from touching the back end of the plate when the arm is moved upward."
- **APPROXIMATE:** both the StewMac drawing and the Electric Herald front view draw it this way. Electric Herald places it on a real body this way round.

### 1b. Plate outline

| Item | Value | Label / source |
|---|---|---|
| Overall length **across** the strings | **98.45 mm (3.876 in)** | VERIFIED on StewMac Golden Age 1303 drawing. APPROXIMATE as a proxy for Fender. |
| Overall width **along** the strings | **92.20 mm (3.630 in)** | VERIFIED, StewMac 1303 drawing |
| Plate thickness | 2.00 mm (0.079 in) | VERIFIED, StewMac 1303 drawing |
| Same, from Electric Herald front view | 98.55 mm across × 91.46 mm along | APPROXIMATE (measured from drawing) |
| Alegree (UK) replica unit | 98 mm across × 93 mm along | APPROXIMATE (search snippet only, page not opened): https://alegree.co.uk/products/jazzmaster-tremolo-bridge-unit |

**Shape**, measured from the Electric Herald front view. All APPROXIMATE. The StewMac drawing shows the same shape.

- **Front (bridge) end:** one broad arc, roughly R50 mm (radius 50 mm), from about (±41.5, 22.8) through (0, 0). It is slightly flattened across the middle (about ±6 mm) where the lock button sits.
- **Sides:** almost straight, flaring outward to a maximum half-width of 49.3 mm at about 60 mm behind the front edge.
- **Rear corners:** radius about 8 to 10 mm.
- **Rear edge:** a shallow convex arc, roughly R250 mm, that bulges about 3 mm at the centre.

**Outline points** (mm). Origin is the plate's front-centre, x+ is treble, y+ is toward the tail. Mirror the right side for the left. Source: Electric Herald front view, APPROXIMATE.

`(6.3,0.0) (9.5,0.1) (12.7,0.5) (15.8,1.1) (18.8,2.0) (21.8,3.2) (25.1,4.9) (27.7,6.6) (30.4,8.6) (33.4,11.6) (35.7,14.2) (37.8,16.9) (39.8,19.8) (41.8,23.4) (43.3,26.6) (44.6,29.8) (45.6,33.1) (46.4,36.5) (47.2,40.1) (47.9,43.8) (48.5,47.4) (48.9,51.1) (49.1,54.8) (49.3,58.5) (49.3,62.1) (49.2,64.0) (49.0,67.7) (48.6,71.4) (48.2,75.0) (47.4,79.5) (46.5,82.6) (45.0,85.2) (42.7,87.1) (39.9,88.3) (36.7,88.8) (33.1,89.3) (28.2,89.9) (24.5,90.3) (20.8,90.6) (17.2,90.9) (13.5,91.1) (9.8,91.3) (6.1,91.4) (2.5,91.4) (0,91.5)`

To place these in guitar coordinates (origin at the thimble midpoint), add 44.0 to every y (see 1e).

### 1c. Features on the plate

Positions are measured from the plate's front-centre (y+ is toward the tail).

**Screw holes: 6 wood screws, VERIFIED** (StewMac drawing; Mastery: "every standard six wood-screw footprint")

| Pair | Spacing | Position along the strings |
|---|---|---|
| Front pair (either side of the lock button) | 34.30 mm (1.350 in) centre to centre, VERIFIED | about 7.5 mm (StewMac) to 8.4 mm (Electric Herald) behind the front edge, APPROXIMATE |
| Middle pair (widest) | 84.00 mm (3.307 in), VERIFIED. Electric Herald 83.8 mm. | about 55.0 to 55.6 mm behind the front edge, APPROXIMATE |
| Rear pair | 79.60 mm (3.134 in), VERIFIED. Electric Herald 79.3 mm. | about 80.6 (Electric Herald) to 82.7 mm (StewMac) behind the front edge, APPROXIMATE |

- Offsets are 24.85 mm (0.978 in) from the middle hole in to the front hole, and 2.20 mm (0.087 in) from the middle hole in to the rear hole. VERIFIED.
- Holes are Ø4.00 mm (0.157 in). Screws are 25.30 mm (0.996 in) long with a Ø6.85 mm (0.270 in) head. VERIFIED, StewMac.

**Lock button:** on the centreline at the front (bridge) end, about Ø11 to 13 mm.

- StewMac: centre about 7 mm behind the front edge, level with the front screws.
- Electric Herald: Ø12.7 mm, centre 13.1 mm behind the front edge.
- APPROXIMATE (measured). The two drawings differ by about 6 mm.

**Arm socket:** treble side, centre about +20.4 mm (StewMac) to +22.4 mm (Electric Herald) off the centreline and 28.5 to 29 mm behind the front edge. Visible collar about Ø11 to 12 mm. APPROXIMATE.

**Spring-tension screw:** on the centreline, about 28.3 to 28.5 mm behind the front edge. APPROXIMATE.

**Fulcrum-plate screws:** 3, in a row about 61.6 to 61.9 mm behind the front edge, at x = 0 and ±27.7 to 27.9 mm. APPROXIMATE.

**String-plate slot:** about 66.7 to 66.9 mm wide (across the strings), from about 73 to 87 mm behind the front edge. APPROXIMATE.

**Height and depth** (StewMac side view, VERIFIED):

- The string-plate housing stands 9.36 mm (0.369 in) above the plate top.
- The spring assembly hangs 31.20 mm (1.228 in) below the plate.

### 1d. String anchor

| Item | Value | Label / source |
|---|---|---|
| String spacing at the anchor, E to E (hole centres) | **50.00 mm (1.969 in)**. Holes Ø3.50 mm (0.138 in). | VERIFIED for the Golden Age (StewMac side view). Fender's own figure not found. APPROXIMATE as a Fender proxy. |
| Anchor centred on the plate? | Yes, the hole row is symmetric about the plate centreline | APPROXIMATE (StewMac drawing) |
| Anchor line behind the plate's front edge | about 73 to 76 mm (front face of the string plate, at the front of the slot). Ball ends sit about 3 to 6 mm further back. | APPROXIMATE (measured from StewMac + Electric Herald) |
| Height of string holes | about 3.3 mm above the plate top, so about 5.3 mm above the body top | APPROXIMATE (measured from the StewMac side view) |

### 1e. Where the plate sits relative to the bridge

Source: Electric Herald front view, APPROXIMATE (measured from drawing).

| Item | Value |
|---|---|
| Thimble line to the plate's **front edge** | **44.0 mm (1.73 in)** |
| Thimble line to the plate's **rear edge** | 135.5 mm (5.33 in) |
| Thimble line to the **string-plate slot** | front edge 116.4 mm, rear about 131 mm |
| Thimble line to the **string anchor** | **about 117 to 120 mm (about 4.6 to 4.7 in)**. Combines Electric Herald's 44.0 mm with 73 to 76 mm (1d), so APPROXIMATE / ESTIMATE. |
| Centred or offset? | **Centred.** The plate, route, bridge and neck centrelines all fall on the same line (x = 0) to within 0.03 mm in the drawing. No source suggesting a bass or treble offset was found. |
| Square to the strings? | **Yes.** Symmetric and square to the centreline in the drawing. |

### 1f. Body route under the plate

Fender does not publish this. All numbers below are APPROXIMATE.

**Electric Herald route PDF** (the front-view PDF agrees to within 0.3 mm). Outline in guitar coordinates:

- **Main pocket:**
  - width across the strings 69.87 mm (2.751 in), x = ±34.93
  - from y = **64.7 mm** (front, bridge side) to y = **130.0 mm** (rear), so **65.3 mm (2.57 in)** along the strings
- **Corner radii:** rear corners R3.3 mm (about 1/8 in), front corners R6.35 mm (1/4 in).
- **Front notch** (clears the lock mechanism under the lock button):
  - 15.88 mm (0.625 in) wide, centred, with a full-radius (R7.94 mm) end
  - the tip reaches y = **50.8 mm**, so overall length including the notch is **79.2 mm (3.12 in)**
- **How the plate covers the route:**
  - plate front edge (y = 44.0) is about 6.5 mm ahead of the notch tip
  - plate rear edge (135.5) is about 5.5 mm beyond the route
  - about 14.3 mm of overlap on each side
  - all six screws land in wood: the rear pair clears the route sides by about 5 mm
- **Route centreline** = bridge centreline.

**Depth: about 1-3/8 in (34.9 mm), all one depth.**

- Forum: surfguitar101 thread "How deep do you rout a Jag/Jazzmaster vibrato tailpiece?", user duncanjames, 13 Oct 2013: "1 3/8" for the whole cavity seems to be the general suggested depth", and advises going a little deeper. https://surfguitar101.com/forums/post/296395
- An offsetguitars.com post of late-1960s measurements gives "trem cavity - 1 3/8"" (search snippet only, page refused fetch): https://www.offsetguitars.com/forums/viewtopic.php?p=1797000

**Minimum depth for the hardware:**

- WD Music Jazzmaster/Jaguar trem: "Requires minimum depth for tension adjustment spring: 1 3/16 in. (29.8mm)", "Minimum Cavity depth for trem bar: 3/4 in. (19mm)". VERIFIED on the retailer page: https://www.long-mcquade.com/518197/Guitars/Guitar-Accessories-Parts-Tools/WD-Music/Tremolo-for-Fender-Jazzmaster-or-Jaguar-Chrome.htm
- StewMac Golden Age spring assembly hangs 31.20 mm below the plate. VERIFIED.

**Cross-check, retailer body listing** (Reverb item 98152985, search snippet only, page refused fetch): "tremolo cavity length – 78.5mm, tremolo cavity width – 69.5mm, tremolo cavity depth – 34.5mm", "bridge centre-to-centre spacing – 73.0mm". https://reverb.com/item/98152985-jazzmaster-guitar-body-black-gloss-2-piece-american-alder . This agrees with the Electric Herald route: 79.2 including the notch × 69.9 mm.

---

## 2. Jazzmaster bridge mounting

| Item | Value | Label / source |
|---|---|---|
| Thimble (post) spacing, centre to centre | **2-7/8 in = 73.0 mm** | VERIFIED. Mastery: "The post to post spacing is vintage JM spec 2 & 7/8”" (https://masterybridge.com/spec/). Also: WD Music "Bridge Post ctr to ctr: 2 7/8 in. (73.15mm)" (Long & McQuade page above); Thomann's Fender bridge "Bolt spacing (centre to centre): 73 mm" (https://www.thomann.co.uk/fender_jaguar_jazzmaster_bridge_9.5.htm); StewMac Golden Age 2.878 in (73.10 mm). Electric Herald drawings: 2.875 in exactly. |
| Vintage thimble OD (outside diameter) | **.374 in (9.50 mm)** | VERIFIED. Mastery FAQ: "our .374” vintage spec OD thimbles" (https://masterybridge.com/products/faq/) |
| Thimble hole diameter | **3/8 in (9.525 mm)** | VERIFIED. Mastery: open holes "using a 3/8” bit and drilling in REVERSE". The Electric Herald route PDF draws both holes at Ø0.375 in (APPROXIMATE). |
| Thimble ID (inside diameter), USA | .310 in (7.87 mm) | VERIFIED, Mastery spec page |
| Thimble ID, MIJ (made in Japan) | .323 in (8.20 mm). Mastery's post photo says "approx .315"". | VERIFIED, Mastery spec page and photo https://masterybridge.com/wp-content/uploads/2016/07/specs-posts.jpg |
| Fender American Vintage thimbles (part 005-4447-049) | OD ".353" (8.97 mm)", ID ".316" (8.3 mm)" | VERIFIED on the retailer page, but conflicts with Mastery's .374 in OD (Long & McQuade shows only one OD; .353 may be the barrel below a knurl). Note .316 in is really 8.03 mm, so the retailer's mm figure is wrong. https://www.long-mcquade.com/47544/Guitars/Parts/Fender-Musical-Instruments/American-Vintage-Bridge-Posts-Jaguar-Jazzmaster-US-2.htm . A search snippet of the Fender page gives ".372" OD / .312" ID", not opened. |
| Thimble hole depth | **about 1-3/16 in (30.2 mm)** | APPROXIMATE (forum). offsetguitars late-1960s measurements "thimble hole depth - 1 3/16"" (snippet, p=1797000). A TDPRI thread gives the same figure (snippet, https://www.tdpri.com/threads/jaguar-jazzmaster-cavity-hole-depths.628888/). |
| Clone thimble, for comparison | StewMac Golden Age: hole 11/32 in (8.73 mm) × 13/16 in (20.64 mm) deep. Thimble OD 8.95 mm, ID 7.95 mm, flange Ø12.00 mm, length 19.95 mm (21.45 mm with flange). | VERIFIED, StewMac 1301 page and drawing. This is not Fender spec. |

**Where the thimble line sits relative to scale length**

- **Not found** in any Fender or manufacturer source.
- Electric Herald 1:1 front view: nut to thimble centreline = **648.8 mm (25.545 in)**. That is about **1.1 mm behind** the nominal 25.5 in (647.7 mm). APPROXIMATE (measured from drawing).
- With the stock bridge and its saddle travel, Fender evidently placed the posts at, or a hair behind, 25.5 in and left the compensation to the saddles. ESTIMATE.

**Neck heel to thimble line**

- Electric Herald route PDF: from the apex of the rounded neck-pocket end to the thimble line = **180.7 mm (7.11 in)**. Pocket length 76.1 mm (3.00 in), width 2.18 in. APPROXIMATE.
- Forum reply: "something like 182 mm" from the end of the neck pocket to the centre of the bridge thimble on a US Jazzmaster (offsetguitars search snippet, p=1797000, APPROXIMATE).

---

## 3. Mastery M1 bridge

| Item | Value | Label / source |
|---|---|---|
| Post spacing | **2-7/8 in (73.0 mm)** | VERIFIED, https://masterybridge.com/spec/ |
| String spacing at the saddles | **52 mm E to E**. Two saddles, four intonation screws. | VERIFIED, spec page: "On the 52mm string spacing from E to E" |
| Radius | No fixed options. Saddles adjust to "any common fingerboard radius, from 7.25″ onward". | VERIFIED, spec page |
| Height adjustment | Each post adjusts and comes off through "a vented 6-32 button head screw" that gives "internal access to the adjustable bass/treble height screws". Saddle-height screws take a .05 in hex wrench; others take 5/64 in and 3/32 in. **Range not published.** | VERIFIED (mechanism and wrench sizes). Range: not found. |
| Rocking? | No. The posts "fit snugly" in the thimbles for "full contact between the bridge/thimble/body". Woodland: "I didn't want the bridge to rock." | VERIFIED, spec page; Premier Guitar, 15 May 2014, https://www.premierguitar.com/articles/20833-john-woodland-mastery-bridge-mastermind |
| Overall length × width × height | **Not published by Mastery.** Dealer Deimel Guitarworks lists the M1-KIT as "9 × 2 × 2,7 cm", 0.06 kg. Likely 90 mm long × 20 mm deep × 27 mm tall including posts, but the listing does not say which is which. | APPROXIMATE (retailer listing): https://deimelguitarworks.com/?p=2778 |
| Baseplate | CNC water-cut 304 stainless steel, bent to profile | VERIFIED, spec page |
| Downforce claim | "over 50 lbs. of downward string tension on each saddle" versus about 18 lb on others | VERIFIED, spec page |

**Fit in stock thimbles** (all VERIFIED on the Mastery pages above)

- **M1 alone:** fits USA thimbles with .310 in ID. The product page says "1958-2011"; the Which-to-Buy entry says "prior to 2013". Mastery contradicts itself by a year.
- **M1-KIT** (M1 plus two stainless MT thimbles, $220): for USA guitars from 2012 or 2013 onward. Mastery's Which-to-Buy recommends it for:
  - American Original '60s Jazzmaster
  - American Vintage II 1966 Jazzmaster
  - "60s" reissues
  - Johnny Marr Jaguar
  - Squier Classic Vibe '60s Jazzmaster
  - Japanese guitars made in 2012 or later
- **American Professional Jazzmaster:** "There are plastic washers inside of the thimbles on these guitars," so Mastery says swap them for MT thimbles.
- **Mexican guitars:** need MT thimbles. If needed, open the holes "by drilling in REVERSE with a 3/8” bit".
- **AOM/TOM-equipped guitars** (Fender's "adjusto-matic" and Gibson-style Tune-o-matic threaded-post bridges): need the M10.1 with MTAOM thimbles, or a dowel-and-redrill job.

**Other Mastery models** (VERIFIED)

- **M2:** "Same M1 Mastery Bridge … but comes with an additional set of larger mounting posts", for pre-2012 Japanese guitars with .323 in ID thimbles.
- **M10:** same performance with a machined aluminium, nickel-plated baseplate. M10-KIT adds MT thimbles.
- **M10.1:** for AOM/TOM-post guitars.

**Neck angle and bridge height**

- **Mastery says nothing** about neck angle, shims or bridge height on its spec, FAQ, vibrato or product pages (I searched the saved text for "shim", "angle", "height").
- Its only angle statement is about the vibrato: string and fulcrum plates are "machined for proper downward angle after the saddle". VERIFIED, https://masterybridge.com/products/vibratos/
- Premier Guitar (Michael Adams, 12 Apr 2017): "If you happen to be using a Mastery or Staytrem bridge, one or two shims should work just fine." He starts with "two shims" of business-card thickness, cut "3/8" by 1 1/2"". VERIFIED, https://www.premierguitar.com/diy/guitar-bass-mods/jazzmaster-setup

---

## 4. Mastery vibratos

**OMV / OMV-P / OMVN** ("Offset Mastery Vibrato"; stainless brushed / polished / nickel-plated aluminium)

- "require no modifications to the guitar and will fit on every standard six wood-screw footprint. New, used, vintage and imported." VERIFIED, https://masterybridge.com/spec/ and https://masterybridge.com/product/omv/
- So it **drops into the stock Jazzmaster route and screw holes**.
- **Plate dimensions are not published.** Draw it to the standard footprint in section 1.
- Differences from vintage (VERIFIED, no numbers given): thicker body plate; deeper and wider string-plate cutout; a "tabless" full-contact fulcrum plate held by three flat-head screws; brake-formed arm with zero free play.

**MV (Mastery Vibrato)**

- "custom shaped body plate … for new builds only. These models are not intended for retrofitting on a standard Offset-style footprint", "with our body plate design that has a different wood screw location". VERIFIED, https://masterybridge.com/product/mv/
- **Dimensions, screw pattern and route requirement: not found.** Mastery would need to supply them (sales@masterybridge.com).

---

## 5. Neck angle and bridge height

**Fender's own specification: not found**

- Fender support and product pages were not reachable, and no search result showed a Fender neck-angle number for the Jazzmaster.
- Vintage-style Jazzmasters use a flat pocket plus shims. Premier Guitar: "Fender used to employ leftover fiberboard pickup bobbin material".
- "Newer Fender models such as the Classic Player and American Professional series even boast angled neck pockets". VERIFIED quote, no degree figure given.

**StewMac tapered shims** (VERIFIED: https://www.stewmac.com/stewmac-essentials/stewmac-neck-shims-for-guitar)

- "0.5-degree shim is the one you'll reach for most often. It works great on Fender and many other solidbodies."
- Tapers: 0.25° = 0.76 → 0.48 mm; 0.5° = 0.71 → 0.20 mm; 1° = 1.52 → 0.25 mm.
- Guitar World (Huw Price, 20 Apr 2024) mentions the same 0.25, 0.5 and 1 degree set. VERIFIED.

**Luthier practice**

- Owners on the offsetguitars thread "How much shim are y'all runnin'?" report **0.5° to 1°** on Jazzmasters. APPROXIMATE (forum, search snippet only): https://offsetguitars.com/forums/viewtopic.php?p=1810982
- Haze Guitars (Gerry Hayes, 10 Jul 2017): "Only use a tapered/wedge-shaped full pocket shim." VERIFIED, https://hazeguitars.com/blog/offset-fenders-curing-bridge-buzzes-and-rattles

**How much a shim raises the bridge** (ESTIMATE, my geometry)

- The neck pivots about the body end of the pocket, about 76 + 181 = 257 mm from the thimble line.
- So **0.5° raises the string plane at the bridge by about 2.2 mm, and 1° by about 4.5 mm**.

**Typical bridge height above the top**

- **Not found** as a published number.
- A Thomann customer review measured a stock Jazzmaster bridge as "bloß 11,5mm hoch" (only 11.5 mm high), against about 14 mm for roller bridges. APPROXIMATE (user review); it is unclear what was measured to. https://www.thomann.co.uk/fender_jaguar_jazzmaster_bridge_9.5.htm
- **ESTIMATE:**
  - flat pocket: string height at the saddles roughly **11 to 13 mm above the top**
  - with a 0.5° to 1° shim: roughly **13 to 17 mm**
- For the drawing, it is better to compute it from your neck: fretboard height above the top at the heel, plus fret height, plus action at the last fret, plus the shim rise above.
- The string anchor is only about 5 mm above the top and about 117 to 120 mm behind the bridge (section 1d). That is why the stock Jazzmaster break angle over the bridge is shallow, and why everyone shims.

---

## Not found (and what I'd do instead)

| Missing | Best estimate |
|---|---|
| Fender's own plate drawing | Use the StewMac 1303 drawing plus the Electric Herald outline (above). |
| Fender string spacing at the anchor | Assume 50 mm (Golden Age). |
| Mastery M1 overall dimensions and height range | Assume about 90 × 20 × 27 mm (Deimel listing, unconfirmed axes). Ask sales@masterybridge.com for a drawing. |
| Mastery OMV and MV plate dimensions | OMV = standard footprint. MV unknown. |
| Fender neck-angle spec | Use 0.5° to 1° (StewMac guidance and forum practice). |
| A sourced bridge height | See the estimate in section 5. |
| A sourced thimble-line offset from 25.5 in | About +1.1 mm, from the Electric Herald drawing. |
