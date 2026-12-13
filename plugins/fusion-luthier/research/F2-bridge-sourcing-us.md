# F2. Bridge and vibrato sourcing in the US

Researched 13 Dec 2026 by researcher F2, for the learning loop (P32) and the sourcing procedure (P35, `playbooks/sourcing.md`). **Every stock observation below is dated 13 Dec 2026.** Stock changes weekly: P35 step 9 says re-check within 7 days of buying.

**Tags:** [read] means I opened the seller's or maker's page myself (by automated read or in the built-in browser pane). [snippet] means a search-engine summary of a page I didn't open. [blocked] means the page refused me. Following P35 step 4, a [snippet] or [blocked] page counts as stock **unknown**, never "in stock". Prices are in US dollars (USD).

**Acronyms used in this note:** AmStd (Fender American Standard); AP (Fender American Professional); AV (Fender American Vintage); CNC (computer numerical control); EU (European Union); JM (Jazzmaster); JSON (JavaScript Object Notation, the data format some shops expose); OEM (original equipment manufacturer); RWRP (reverse-wound, reverse-polarity); SKU (stock-keeping unit); TOM (Tune-o-matic); US (United States).

**Budget:** 44 web calls, including the downloads. That's four over the brief's 40, spent on the review ratings and forum reputation the coordinator added mid-task.

## 1. Question

The bridge in D-050, a Gotoh 510TS-FE1 with the 37 mm block, is sold only by Thomann (in the European Union), with up to 17 weeks' lead time at one of its stores [F1-1]. Josh is in the US. His rule: "I want the most appropriate part, but sourcing is of utmost importance; I can't build what I can't attain."

So: which bridge or vibrato systems fit this guitar **and** can be bought reliably in the US today? Rate each one on P35's tiers, and rank them. The guitar has:
- a carved alder body: `t_blank` 44 mm, about 42.9 mm at the saddles (`z_top_saddle`);
- a 25.5" scale (`scale`);
- two P-90 soapbars;
- a bolt-on neck whose pocket depth is still open (OPEN-01, deferred);
- the control cavity about 29 mm from the vibrato's rear cavity (`cav_w`).

## 2. Summary

**What changed:** the 37 mm block is the whole problem. Nearly every Strat-type vibrato a US buyer can get has a block **41–42 mm** tall. Our carved top leaves about 42.9 mm at the bridge, so the real design question is the body depth at the bridge, not the bridge. [F2-13]

### Ranked shortlist

| Rank | Bridge | Type | Tier (P35) | Price | Block | String spread |
|---|---|---|---|---|---|---|
| **1 (recommended)** | **Wilkinson/Gotoh VS-100N** | 2-point knife edge | **1** | 88–130 | 41 × 63 mm | 54 mm |
| 2 (backup to 1) | Gotoh 510TS-FE1, standard 42 mm block | 2-point knife edge | 1 if Sweetwater is confirmed; one seller confirmed today | 126–160 | 42 × 64 mm | 54 mm |
| 3 | Fender American Professional Strat bridge, #0992004000 | 2-point | 2–3: Fender's own store confirmed; intermittent at dealers | 161–179 | not published | 52.4 mm |
| 4 | Six-screw vintage: Gotoh "Traditional" (StewMac #1264) or Fender American Vintage (#0992049000) | six-screw | 1 (Fender AV: two sellers read); Gotoh: one read, two snippets | 83–199 | not published | 56.4 mm |
| 5 (fallback) | Fixed, string-through: Hipshot 6-string fixed bridge (.175" floor) or a Strat hardtail | fixed | 2 (maker's store) | 57–187 | none | 52.5 mm (Hipshot) |

### The three recommended options

**Option 1, recommended: Wilkinson/Gotoh VS-100N.**
- **Sourcing: Tier 1.** [F2-2]
  - Read in stock at StewMac in chrome, black and gold, "ready to ship" (USD 104.09 chrome).
  - Read in stock at Amplified Parts (USD 87.95 black, 100.95 chrome).
  - Sweetwater shows "In Stock!" in a snippet (USD 129.99); Allparts is out.
  - StewMac's reviews run from January 2017 to February 2025, so it has been on sale for at least 8 years.
- **Reviews: the strongest of the field.** [F2-2]
  - StewMac rates it 4.87 out of 5 from 47 reviews.
  - Forum posters call it "rock stable". Where reviews disagree, it's on taste: several prefer the Gotoh 510 by a small margin, and nobody reports a defect.
- **Fit:**
  - Made by Gotoh, with the **same M6 studs and Ø10 × 22.5 mm inserts as the 510**, so the insert holes don't change.
  - Block 41 × 63 mm; plate 88.8 × 38 mm; arm socket close to the 510's position.
  - StewMac's routing template #2270 names it, and Gotoh's dimension drawing is downloaded. [F2-2, F2-18]
- **Design changes:**
  - `block_h` 37 → 41; `block_w` 64 → 63.
  - `bridge_min` 40 → 44, to keep D-050's 3 mm margin. That means the carve must stay at the datum over the block (or `t_blank` goes to 45–46), or Josh accepts about 1.9 mm of margin, which is 1.5 mm less than a Strat gives (F2-13).
  - The plate seat grows 4.5 mm on the bass side.
  - `stud_sp`: measure it (55.6–56.8 mm).
  - OPEN-14 and the stack-up stay as they are (54 mm spread). [F2-13–F2-16]
- **Backup:** option 2. It shares the studs, inserts, string spread and arm area. A switch changes only the block height (+1 mm), the plate seat outline and the arm notch, so both can be routed for one envelope (F2-16).

**Option 2: Gotoh 510TS-FE1 with the standard 42 mm block.** This is the same model as D-050, with its normal block.
- **Sourcing:** read in stock at Amplified Parts (USD 125.95). Sweetwater ("In Stock!", USD 159.99) and Warmoth ("only 1 left", USD 140) are snippets only. Allparts' chrome steel-block version is out. It counts as **Tier 1 once Josh confirms Sweetwater's page**; until then, one confirmed seller. It has been on sale since at least May 2020 [F1-2]. [F2-3]
- **Reviews:**
  - Often the recommended choice on forums.
  - One Thomann reviewer blames its saddle design for poor tuning stability, so reviews disagree on the saddles [snippet].
  - Amplified Parts has no reviews.
- **Fit:** every number already in `parameters.md` holds except the block height.
- **Design changes:**
  - `block_h` 37 → 42.
  - `bridge_min` 40 → 45 for D-050's margin. Today's carve leaves 0.9 mm, the tightest of the three.
  - `trem_top_route` goes back to H1's estimate, which H1 sized for this 42 mm block.

**Option 3: Fender American Professional Strat bridge (#0992004000), the genuine Fender part.** Fender sells no American Professional II bridge on its own; this one is the nearest [F2-5].
- **Sourcing: Tier 2–3.** Read as available on Fender's US store (USD 161.09 on sale; regularly 178.99). Sweetwater shows "In Stock" in a snippet. Dealer stock comes and goes: StewMac's sibling assembly, the AmStd '08 (#10039), shows "Email when available", and Adorama showed "On Backorder". [F2-5, F2-17]
- **Reviews:** thin evidence. StewMac's AmStd '08 assembly has 4.5 out of 5 from 2 reviews; Sweetwater's reviews were [blocked].
- **Fit:**
  - The best P-90 match: its **2-1/16" (52.4 mm) spread** puts each E string about 0.6 mm outside a standard 50 mm bridge pole, against 1.35 mm for options 1 and 2 (F2-14).
  - Mounting 2-7/32" (56.36 mm).
  - No published drawing, block size or insert size.
- **Design changes:**
  - New plate, studs and inserts, all measured from the part.
  - The block height must be measured before the cut, so the part must arrive first (D-022).
  - OPEN-14 eases: F-spaced pickups become unnecessary.

### Not qualified, or missing narrowly

- **Narrow misses: each has only one seller confirmed today.**
  - Fender's Vintage/Narrow six-screw (#0992070000): 52.4 mm spread, cold-rolled steel block, USD 75.59.
  - Fender's Deluxe Series 2-point (#0992079000): USD 75.59.
  - Gotoh 510T-FE1: Allparts, gold and black.
  - Gotoh EV510T-FE: on backorder at Amplified Parts.
  - Hipshot's 2-point "US Contour" vibrato: USD 198, from Hipshot only.
  - Wilkinson WVS50IIK: 52.5 mm spread, 40 mm block, about USD 70. Only marketplace sellers were found, and WD Music, its US distributor, was [blocked].
  - [F2-4, F2-6, F2-9, F2-12]
- **Not qualified for the US:**
  - the 37 mm 510TS-FE1 (Thomann only);
  - Callaham (orders direct, with no stock signal online);
  - Kluson (Reverb dealers only);
  - PRS-style MannMade units (Reverb and eBay only);
  - Mastery (its own store only; USD 425–465 for a vibrato and bridge, and a Jazzmaster route);
  - Duesenberg Les Trem II (no new US stock found).
  - [F2-10]
- **Qualified to buy, poor fit:** the Bigsby B5, in stock at StewMac and Allparts. It needs a separate TOM-type bridge and a flat seat on the carved top. A TOM-height bridge is the only family on this list that would suit today's shallow stack-up, and it changes the look. [F2-11, F2-15]

**My recommendation:** option 1, the VS-100N from StewMac, with option 2 as the backup. Route the body for the envelope of both. It is the best-reviewed, best-stocked bridge that keeps D-050's character: a Gotoh-built two-point knife-edge with the same inserts. The decisions it opens are listed in section 5: replacing D-050, and how to give a 41 mm block its margin.

## 3. Findings

### Qualification table

**F2-1. Every candidate against P35's tiers (13 Dec 2026).** "Read" means a seller page opened and showed the status; anything else is unknown.

| Candidate | US sellers read in stock | Unknown or out | Tier |
|---|---|---|---|
| Wilkinson/Gotoh VS-100N | StewMac (all 3 finishes); Amplified Parts | Sweetwater (snippet: in stock); Allparts **out** | **1** |
| Gotoh 510TS-FE1, 42 mm | Amplified Parts (chrome) | Sweetwater, Warmoth (snippets: in stock / 1 left); Allparts steel-block chrome **out** | 1 pending a Sweetwater check |
| Fender AP Strat bridge #0992004000 | Fender US store | Sweetwater (snippet: in stock); Adorama (snippet: backorder) | 2–3 |
| Fender AV six-screw #0992049000 (StewMac #3218-C) | Fender US store (chrome; gold out); StewMac | — | **1** |
| Gotoh Traditional (StewMac #1264) | StewMac (all 4 finishes) | Sweetwater GE101T / GE101TS, Philadelphia Luthier Tools (snippets) | 1 pending a Sweetwater check |
| Wilkinson/Gotoh VSVG | StewMac; Amplified Parts | — | **1** (six-screw-style; not shortlisted, spread 54 mm) |
| Bigsby B5 | StewMac; Allparts | — | **1** (poor fit, F2-11) |
| Fender Vintage/Narrow #0992070000 | Fender US store | Amazon (listing found, stock not shown) | 3 today (one seller) |
| Fender Deluxe 2-point #0992079000 | Fender US store | Amazon (listing, stock not shown) | 3 today |
| Gotoh 510T-FE1 (not TS) | Allparts (gold, black) | American Musical Supply (snippet) | 3 today |
| Gotoh EV510T-FE | — | Amplified Parts: **backorder**; Sweetwater (snippet, price only) | 3 |
| Hipshot 6-string fixed bridge | Hipshot (all variants) | Allparts **out** | 2 (maker's store) |
| Hipshot US Contour 2-point | Hipshot | Allparts' Hipshot fulcrum trem **out** | 2–3 |
| Wilkinson WVS50IIK | — | Amazon and Reverb marketplace sellers; WD Music [blocked] | 3 |
| Gotoh 510TS-FE1, 37 mm | — | Thomann only (EU) [F1-1] | 3 for a US buyer |
| Mastery M1 + OMV / MV | Mastery's own store | none found | 2 at best (maker's store), costly |
| Callaham | — | orders direct; no stock signal | 3 |
| Kluson K2PT | — | Reverb dealers [snippet] | 3–4 |
| MannMade (PRS-style) | — | Reverb, eBay distributor [snippet] | 3–4 |
| Duesenberg Les Trem II | — | Thomann, eBay, Sweetwater used [snippet] | 4 in the US |

### The shortlist, part by part

**F2-2. Wilkinson/Gotoh VS-100N: Tier 1, with a full drawing.**
- **StewMac** [read]: #3533 chrome USD 104.09, #3533-B black USD 124.89, #3533-G gold. All "In stock, ready to ship!" (schema.org `InStock`).
  - The page says it "fits American Standard Strat® and Strat Plus guitars without modifications". It points to routing template #2270 "for other installations".
  - It gives 2-1/8" (53.97 mm) string spread, 2-3/16" (55.56 mm) stud spacing, and saddles "that lock to a hardened steel baseplate".
  - Weight 0.57 kg.
- **Amplified Parts** [read]: black USD 87.95, chrome USD 100.95, "In Stock", free shipping within the continental US. String spacing 10.8 mm.
- **Sweetwater** [snippet]: chrome USD 129.99 "In Stock!"; black USD 127.99, with page metadata about 272 days old. The page itself is behind a human check [blocked].
- **Allparts** [read]: SB-5310, `available: false`.
- **Gotoh's drawing** (via Amplified Parts, downloaded) [read]:
  - block 63 wide × 41 below the plate;
  - plate 88.8 wide (41.2 bass, 47.6 treble of centre) × 38 long, with an arm boss on the treble rear;
  - studs drawn 28.4 + 28.4 (56.8) from the centreline to the notch centres;
  - studs M6 × 23.5; inserts Ø10 × 22.5 knurled;
  - arm Ø5.5;
  - string spread 54 (10.8 × 5);
  - saddles 10 wide × 31.8 long, 5.6 mm tall for strings 1 and 6, 6.0 for 2 and 5, 6.3 for 3 and 4;
  - a 3.2 dimension in the side view, which I read as plate thickness [approximate].
- **Arm socket:** scaled from the plan view at about +38.6 mm treble and about 22 mm behind the stud line [approximate]. The 510's is about +39.0, +25.2 [H1 §1].
- **Stud spacing differs between sources:** StewMac 55.56, Gotoh's drawing 56.8 at the notch centres. Fender's 2-point uses 56.36, and StewMac says the VS-100N fits it unmodified. My reading is that the knife-edge notches accept about 55.5–57 mm [judgement]. Measure before setting `stud_sp`.
- **Saddle travel isn't dimensioned.** StewMac's "fits American Standard Strat" implies normal 25.5" intonation from a stud line at 25-1/4", but check C2's witness targets on the real part (`witness_targets`, P17).
- **Reviews** [read]:
  - StewMac 4.87/5, 47 reviews, dated 16 Jan 2017 to 20 Feb 2025. Of the 20 most recent, one gave 3 stars and the rest 5.
  - Forums [snippet]: "almost identical in usage" to the Gotoh 510; one poster would pick the 510 given the choice; Washburn USA owners call it "rock stable".
- **Maker's catalogue:** Gotoh's own page wasn't read this round (gap). Soundhouse (Japan) lists the HC (chrome) version as made to order, "may take several months" [snippet]. US dealers stock it today.

**F2-3. Gotoh 510TS-FE1 with the 42 mm block: one seller read, others likely.**
- **Amplified Parts** [read]: P510TS-FE1-C (the standard block), USD 125.95, "In Stock". Its "Dimensions" file is Gotoh's own drawing "510TS-FE1-Dim" (downloaded; the same drawing as H1 §1).
- **Sweetwater** [snippet]: 510TSFE142CR (42 mm, chrome) USD 159.99 "In Stock!"; 510TSFE142GG (gold) USD 164.99 "In Stock!", page about 486 days old.
- **Warmoth** [snippet]: USD 140, "In stock … only one left".
- **Allparts** [read]: the "Chrome, steel block 510TS-FE1" variant (SB-5330-S10) shows `available: false`.
- **History:** Thomann has listed the 42 mm unit since May 2020 [F1-2]. Gotoh's catalogue lists both block heights [F1-1].
- **Reviews:** no reviews at Amplified Parts [read]. On Thomann, a reviewer says the 510 "always gets high praise" when people ask for a recommendation. Another says its saddle design defeats the tuning stability Gotoh's patented features aim for [snippet]. That's the main point where reviews disagree.

**F2-4. Other Gotoh units: narrow misses.**
- **510T-FE1** (Allparts SB-5330: 2-1/8" spread, 2-3/16" posts) [read]:
  - gold USD 141.74 and black USD 131.24 are in stock;
  - nickel and chrome are out;
  - American Musical Supply shows it in stock [snippet].
  - Allparts lists "steel block 510TS-FE1" as a separate variant, so the 510T's block isn't steel [judgement from the naming].
- **EV510T-FE:** Amplified Parts USD 101.95. The black version is "currently out of stock and will be placed on backorder" [read]. Item depth 42 mm. Sweetwater lists it at USD 149.99 [snippet, stock not shown].
- **510T-FE2** (six-screw) at Amplified Parts: USD 99.95, In Stock [read]. Not shortlisted.

**F2-5. Genuine Fender 2-point bridges: current, but dealer stock is patchy.**
- **Fender US store** [read]. Fender's store now runs on Shopify, so each product's JSON gives its `available` flag:
  - **American Professional Strat Bridge Assembly #0992004000:** chrome, USD 161.09 (sale; regularly 178.99), available. "2-7/32" (2.220") mounting and modern 2 1/16" (2.0625") string spacing", a pop-in arm, six bent-steel saddles and a "steel tremolo block". For most American Professional and American Standard Stratocasters from 2008 to the present.
  - **American Standard '08–present #0075091049:** USD 142.19, available.
  - **American Ultra #0077092049:** USD 170.09, available; "modern narrow string spacing", block saddles.
  - **American Series '86–'07 #0992050000 / -200:** USD 142.19 / 175.49, available.
- **No American Professional II bridge is sold separately.** A store search for "professional ii bridge" returned only #0992004000 [read].
- **StewMac** [read]: Fender American Standard Strat Tremolo Bridge Assembly #10039, USD 115.49, "**Email when available** … unavailable for purchase or backorder at this time". It gives 2-1/16" (52.37 mm) spread and 2-7/32" (56.33 mm) posts. Reviews 4.5/5 from 2 (2021–2022).
- **Sweetwater** [snippet]: #0992004000 "In Stock!" at about USD 119.92. Its page is behind a human check [blocked].
- **Adorama** [snippet; the page refused me]: #0992004000 "On Backorder", expected 03/2026, which is stale.
- **Not published anywhere I read:** block height, block width, insert size, plate size, saddle heights.

**F2-6. Fender's narrow-spaced economy units: good spacing, one seller.** Fender US store [read]:
- **Vintage/Narrow Strat Tremolo #0992070000:** USD 75.59, available. "Vintage 2-7/32" mounting spacing meets modern 2-1/16" string spacing", "cold-rolled steel bridge block", six screws, fits "any Stratocaster routed for a six-screw vintage tremolo". Fender lists it for the American Performer.
- **Deluxe Series 2-Point Tremolo #0992079000:** USD 75.59, available. "2-1/16″ string spacing and 2-7/32″ post spacing"; for Player, Deluxe, Classic Player and Vintera Modified. Block material not stated.
- Amazon has a #0992079000 listing, with no stock shown [snippet]. No second seller was confirmed for either.

**F2-7. Fender American Vintage six-screw: Tier 1.**
- **Fender US store** [read]: American Vintage Series Stratocaster Tremolo Assembly #0992049000, chrome USD 170.09 available; gold #0992049200 not available.
- **StewMac** [read]: #3218-C, USD 199.49, "In stock, ready to ship!", "vintage-style 2-3/16" mounting spacing". No reviews.
- Also at Fender: Pure Vintage Stratocaster Tremolo #0094247049, nickel, USD 188.99, available [read].
- The string spread is vintage, about 2-7/32" (56.4 mm) [judgement: Fender's "Vintage/Narrow" page contrasts its 2-1/16" spread with this]. No block height published.

**F2-8. Gotoh "Traditional" six-screw (StewMac #1264): well reviewed and cheap.**
- **StewMac** [read]:
  - chrome USD 82.69, relic chrome 100.99, black 99.89, gold 101.49, all "In stock, ready to ship!";
  - "string spread and mounting screw spread is 2-7/32" (56.36mm)";
  - steel block; 0.47 kg;
  - 4.76/5 from 50 reviews, dated 31 Dec 2017 to 19 Jan 2023.
- **Sweetwater** [snippet]: GE101T chrome USD 74.99 "In Stock!", described with a **zinc** block; the GE101TS (steel) also in stock.
- **Philadelphia Luthier Tools** lists the GE101T [snippet].
- StewMac's template #2270 names the "Gotoh Traditional Tremolo" [H1 §1].
- The **Wilkinson/Gotoh VSVG** is similar: StewMac nickel USD 118.89, in stock, 4.64/5 from 56 reviews, with several 3-star ratings [read]; Amplified Parts in stock, block 41 mm, 56 mm mounting [read]. Its 54 mm spread puts it between the Gotoh Traditional and the VS-100N; not shortlisted.

**F2-9. Wilkinson WVS50IIK: good spec, no reputable US seller confirmed.**
- Spec [snippet, several retailers]: 10.5 mm pitch (52.5 mm spread), 2-point, steel saddles, "40mm depth full steel block", posts 53–62 mm.
- Amazon US listings come from marketplace sellers, Musiclily among them [snippet]. Reverb shows new units from various shops (USD 68.72–69.90, "3" to "10+" in stock) [snippet].
- WD Music, the US Wilkinson distributor, put up a bot check [blocked].
- If WD Music or a major shop shows it in stock, it becomes a strong value candidate: the 40 mm block leaves 2.9 mm at today's carve, and the 52.5 mm spread suits P-90s.

### Not qualified

**F2-10. The rest of the brief's candidates.**
- **Callaham** [read]: the catalogue pages show complete vintage bridges, a "narrow spaced" American Standard hardtail "now in stock", and a Mexican Standard II block-and-saddle kit (USD 133.75). It orders through an "Order Direct" page, with no stock or lead time shown online.
- **Kluson K2PT** 2-point steel block: Reverb dealers ("Authorized Kluson Dealer"), "Made In Korea" [snippet].
- **PRS-style:** MannMade USA bridges, from Reverb and an eBay distributor [snippet]. One listing says it "does NOT fit PRS … Gen III" (2017 and later). It's a different footprint from a Strat-type vibrato.
- **Mastery** [read]:
  - M1-KIT USD 220; OMV USD 225; OMV Kit USD 425; OMV-P Kit USD 445; MV USD 225, "In stock*".
  - The MV is "not intended for retrofitting on a standard Offset-style footprint", meaning it's an OEM part for new builds.
  - No second US seller found. It would need the Jazzmaster route (about 35 mm deep) and thimbles [H2]. D-050 already passed over it.
- **Duesenberg Les Trem II:** fits TOM and stop-tail guitars, 81.5 mm stud spacing. Found only at Duesenberg's German store, Thomann, eBay and Sweetwater's used section [snippet].
- **Fender AV Jaguar/Jazzmaster tremolo** (USD 123.29) and the **AP Jazzmaster bridge** (USD 113.39): both available at Fender [read]. A route change; not pursued.

**F2-11. Bigsby B5: easy to buy, poor fit.**
- **StewMac** [read]: #5462 polished aluminium USD 165.99, #5462-G gold USD 197.99, and #4952 with a Vibramate V5 (USD 233.98), all in stock. "Cannot ship outside the USA". 5/5 from 9 reviews (2010–2020).
- **Allparts** [read]: TP-3640 USD 149.99, available; the Vibramate V5 is available, the V5-ST is not.
- **Fit:** the B5 is a surface-mount tailpiece for flat-top solid bodies. It needs a separate bridge (a TOM on posts, or a roller) and a flat seat at the tail of a carved top. It gives a gentle, dive-mostly vibrato. A different look from the Fly.

**F2-12. Fixed bridges: a fallback with several makers.**
- **Hipshot** [read]:
  - 6-String Fixed Guitar Bridge: 41060 (.125" floor) and 41065 (.175" floor), USD 134.13–186.60, every variant available. Brass base plate, stainless saddles, string-through.
  - Its "6 String Hardtail" (41200, Strat hardtail retrofit) comes only in 11 and 11.5 mm spacing (55–57.5 mm spread), which is poor for P-90s.
- **Allparts** [read]:
  - Hipshot non-tremolo SB-5105 **out**;
  - Gotoh non-tremolo SB-5115 USD 28.50 and non-tremolo steel bridge for Strat SB-0100 USD 56.69 **in stock**;
  - Badass HT1 USD 139.99 in stock.
- **Fender US store** [read]: American Vintage Hardtail Strat bridge USD 72.89 and American Hardtail '86–'07 USD 94.49, both available.
- Spacing: retailers give the Hipshot 41060 a 10.5 mm pitch [snippet].
- Floor height: Hipshot's .125" floor is "for … non angled, low profile necks"; the .175" is for angled or raised necks [snippet]. With the 1° pitch, the .175" floor fits better [judgement].

### Fit to this guitar

**F2-13. Block height against body depth: the deciding fit question.**
- The block hangs below the plate. Its lowest point is with the plate flat on the body.
  - A dive lifts the plate's rear and swings the block bottom toward the tail and up.
  - Pull-up can only return a floating plate to flat.
  - So the clearance to the back plane is z_top − `block_h`, decked [judgement from the pivot geometry; H1 §1].
- The block sits inside the rear cavity, under a cover screwed to the back. So "routed through" is already the case: the risk is the block reaching the back plane or the cover.

| Block | Bridges | At `z_top_saddle` 42.94 | At the datum, 44.0 | Body needed for D-050's 3 mm margin |
|---|---|---|---|---|
| 37 | 510TS-FE1 37 mm (Thomann only) | 5.9 | 7.0 | 40 (today's `bridge_min`) |
| 40 | WVS50IIK ("40mm depth", snippet) | 2.9 | 4.0 | 43 |
| 41 | **VS-100N** (drawing), VSVG | **1.9** | 3.0 | **44** |
| 42 | 510TS-FE1 standard, EV510 | 0.9 | 2.0 | 45 |
| not published | Fender AP, AmStd, AV; Gotoh Traditional | measure | measure | block + 3 |

- **For comparison, a Strat body is 1¾" (44.45 mm) thick** [C2 §2.2]. A 41 mm block there clears by 3.45 mm, and a 42 mm block (sold as a Strat drop-in) by 2.45 mm.
- **Ways to give a 41–42 mm block room:**
  - (a) keep the carved top at or near the datum over the plate seat and block;
  - (b) a thicker blank: `t_blank` 45–46 mm, inside its flex range (42–46). D-035's 1¾" stock from 8/4 boards may allow it; that's the supplier's and the shop's call;
  - (c) accept a smaller margin. 1.9 mm with the VS-100N is mechanically workable, because the cover sits on the back, but it is 1.5 mm less than a Strat [judgement].

**F2-14. String spread against P-90 pole spacing.**
- From `string_span` (saddles 54.0, bridge pickup 52.7, neck pickup 49.9), the E-to-E spread at the nut works out at about 34.9 mm.
- Scaling to the pickup centres (`pu_y_bridge`, `pu_y_neck`) gives each bridge's E-to-E spread at each pickup [computed]:

| Bridge spread at the saddles | At the bridge pickup | Each E vs a 50 mm pole | vs a 52.3 mm F-spaced pole | At the neck pickup | Each E vs 50 mm |
|---|---|---|---|---|---|
| 52.4 (Fender 2-1/16") | 51.2 | **+0.6** | −0.6 | 48.6 | −0.7 |
| 52.5 (WVS50IIK, Hipshot fixed) | 51.3 | +0.7 | −0.5 | 48.7 | −0.65 |
| 54.0 (VS-100N, Gotoh 510, VSVG) | 52.7 | +1.35 | +0.2 | 49.9 | −0.05 |
| 56.4 (vintage six-screw) | 54.9 | **+2.45** | +1.3 | 51.7 | +0.85 |

- Plus means the string sits outside the pole. The Seymour Duncan SP90-1's 49.2 mm spread adds 0.4 mm to each figure [F1-7].
- 54 mm is OPEN-14's existing case. The 2-1/16" Fender spread suits a standard pair best. The vintage spread is the worst, and would push OPEN-14 toward F-spaced or wide-spaced pickups.

**F2-15. Saddle height and the stack-up (OPEN-01): no Strat-type bridge changes it.**
- **VS-100N saddles fully down:** about 3.2 + 5.6 = **8.8 mm** for the E strings, decked; 1–1.7 mm more if floating, so **8.8–10.5 mm** [estimate from the drawing, C2's method].
- **Gotoh 510:** 8.6–10.3 mm [C2-H3].
- **Fender's 2-point and six-screw bridges:** C2's Strat reference implies about 10.7 mm with the saddles down [C2 §2.2].
- So every Strat-type bridge on the list wants the fret plane about 10–11 mm above the top at the saddles. Today's stack gives 14.7 mm, as before. Pocket depth is deferred (OPEN-01).
- A TOM-height bridge (the Bigsby or Duesenberg route) sits higher: the string must be 16.8–18.2 mm above the top with today's stack [C2 §2.2]. That is the only family here that would leave the stack-up as it is, and it changes the look [judgement].

**F2-16. Routes against the current layout.**
- **VS-100N:**
  - Block 1 mm narrower than the Gotoh's (63 against 64), so the rear block cavity stays 72 wide, and the **control-cavity clearance stays about 29 mm** (+0.5).
  - Spring cavity unchanged: `spring_cav_d` 15.9; cover 86 × 138.
  - The top route needs re-sizing for a 41 mm block. H1's 42 mm estimate (68 × 23.5, 28.6 deep) is the closer start, not the stale 37 mm note on `trem_top_route`.
  - Plate seat: x about −41.2 to +47.6, against −36.75 to +46.75 today.
  - The arm notch stays on the treble rear, about 3 mm further forward [approximate].
  - StewMac template #2270 applies.
- **Shared envelope for options 1 and 2:**
  - a block cavity for 64 × 42;
  - the union of the two plate seats;
  - an arm notch covering both socket positions.
  - Check it with P13 before committing [judgement].
- **Fender AP and six-screw units:** the arm screws into the block, so there is no outboard arm notch [judgement]. Fender's blocks are narrower than Gotoh's (a forum-measured Fender rear route is 56.6 wide [H1 §1]), so the control-cavity clearance grows. Six-screw units swap the two insert holes for six 3.5 mm screw pilots over 56.36 mm, which makes OPEN-24 moot.
- **Fixed bridge:** no top route, rear cavity or springs; six ferrule holes through the back instead.

### History, drawings and method

**F2-17. Stock history signals.**
- **No forum shortage reports found** for the VS-100N, the 510TS-FE1 or Fender's assemblies, in two searches [snippet].
- **Fender:** stock moves in and out at dealers.
  - StewMac's AmStd assembly is out today [read].
  - Adorama showed a backorder [snippet].
  - A Fender page snippet said "Back In Stock" for the AmStd '08, and one showed "Notify Me" for the '86–'07, which is available today [snippet].
- **Gotoh:**
  - Japanese made-to-order notes for some versions [snippet];
  - F1's batch pattern [F1-4];
  - the narrow and 37 mm variants have long lead times [F1-3];
  - the standard versions are in stock at several US dealers today [read].
- **Review dates as a proxy for years on sale** [read, StewMac]:
  - VS-100N, 2017–2025;
  - Gotoh Traditional, 2017–2023;
  - VSVG, 2020–2023 among the recent 20;
  - Bigsby B5, 2010–2020;
  - Fender AmStd, 2021–2022.

**F2-18. Drawings and route templates.**
- **VS-100N:** Gotoh's dimension drawing, downloaded. StewMac template #2270 names it [H1 §1].
- **510TS-FE1:** Gotoh's drawing, in H1, and downloaded again via Amplified Parts.
- **Gotoh Traditional:** template #2270.
- **Fender AP / AmStd:** StewMac's page gives the spread and post spacing only. Fender gives no drawing. Template #2270 matches the 2-7/32" mounting.
- **WVS50IIK:** none found.
- **Mastery:** none [H2].
- **Downloads** (`research/downloads/F2/`, git-ignored; nothing run):
  - `vs100n/p-ggt_vs100n.jpg`: 55,772 bytes, 900 × 900, from https://www.amplifiedparts.com/sites/default/files/associated_files/p-ggt_vs100n.jpg
  - `510ts-fe1/p-ggt-119-c.pdf`: 280,258 bytes, titled "510TS-FE1-Dim", from https://www.amplifiedparts.com/sites/default/files/associated_files/p-ggt-119-c.pdf

**F2-19. How each US seller site could be reached, for `playbooks/sourcing-sites.md`** (13 Dec 2026).

| Seller | Automated read (WebFetch) | Built-in browser pane | Notes and stock signals |
|---|---|---|---|
| StewMac | Works (the category page; it doesn't show stock there) | Works | Product pages: "In stock, ready to ship!", "Email when available", "unavailable for purchase or backorder at this time", schema.org `InStock` / `PreOrder`; "cannot ship outside the USA". The product HTML carries `aggregateRating` and review dates |
| Sweetwater | **Blocked** (HTTP 403) | **Human check** ("Press & Hold"): the owner must clear it, or read it himself | Snippets show "In Stock!" with the page's index age; treat them as unknown |
| Amplified Parts | **Blocked** (403) | Works | "In Stock" (selected variant); "currently out of stock and will be placed on backorder"; a "Dimensions" file link on many product pages |
| Allparts | Rate-limited (HTTP 429) | Works | Shopify: `/products/<handle>.js` gives `available` per variant, and `/search/suggest.json?q=` lists products with `available`. The page's "Availability" shows only the selected variant |
| Fender US store | Not tried this round (403 in earlier rounds) | Works | Now Shopify (`fender.com/products/<handle>`): the same `.js` and `suggest.json` routes. `available: true` means it can be added to the cart, and may include backorder; the page shows "ADD TO CART" or "Notify Me" |
| Hipshot | Not tried | Works | Shopify, same JSON routes |
| Mastery | Not tried | Works | "Add to cart"; "In stock*" on some items |
| Callaham | Not tried | Works | No stock signal; orders through "Order Direct" |
| WD Music (US Wilkinson and Kluson distributor) | **Blocked** (403) | **Human check** (Cloudflare) | Owner check needed |
| Adorama | **Blocked** (403) | Not tried | Snippet only |
| Warmoth, Guitar Center / Musician's Friend, Amazon, Philadelphia Luthier Tools, Reverb, American Musical Supply | Not tried | Not tried | Search snippets only this round |

## 4. Playbook text, ready to paste

Josh's P35 (`playbooks/sourcing.md`) already holds the procedure and the tiers, so this round adds reference material only. It has two parts:
- (a) **Reading US stock signals**, a section for `playbooks/sourcing-sites.md` under "United States";
- (b) the access results of F2-19, which update that file's table.

Both stay generic: they hold no part names.

```markdown
### Reading US stock signals (F2, Dec 2026)

Acronyms in this section: JSON (JavaScript Object Notation); SKU (stock-keeping unit); US (United States).

**Count sellers correctly.**
- Guitar Center, Musician's Friend and Music & Arts are one company: count them as one seller.
- A maker's own store is one seller; with nobody else, the part is Tier 2 at best.
- A distributor (Allparts, WD Music) and the retailers it supplies count as separate sellers.
- Amazon counts only when "Ships from / Sold by" names Amazon, the maker or an authorised dealer. An overseas marketplace seller doesn't count.
- Reverb counts only for new stock from a shop marked as an authorised dealer.
- Thomann's US site ships from Germany, so it isn't a US seller.

**Read the signal, not the button** [F2-19].

| Signal | Meaning |
|---|---|
| "In stock, ready to ship!" (StewMac), "In Stock!" (Sweetwater), "In Stock" (Amplified Parts), `available: true` (Shopify JSON) | In stock today. Check the variant (finish, block size) you need: pages often show only the selected one |
| "Only N left" | In stock, fragile: buy now or plan for a gap |
| "Backorder" with a date | Out, with an expected date; it can slip. Over about 4 weeks means Tier 3 |
| "Email when available", "Notify Me", "unavailable for purchase or backorder", schema.org `PreOrder` | Out, with no date |
| "Made to order", "special order", "may take several months" | A lead time, not stock |
| A search snippet saying "In Stock" | Unknown. Note the page's index age; confirm on the page or ask the owner |
| A bot check or a 403 page | Unknown. P35's access order: browser pane, then the owner |

**Shopify stores** (Allparts, Fender, Hipshot and others, Dec 2026):
- `/products/<handle>.js` returns every variant with its SKU, price and `available` flag.
- `/search/suggest.json?q=<words>&resources[type]=product` lists matching products with `available`.
- Read these as a shopper would, one product or search at a time, in the browser pane when automated reads are refused.
- `available: true` can include "continue selling when out of stock". Confirm "Add to cart" against "Notify me" on the page.

**History in one pass.**
- Review dates on the product page (StewMac's HTML carries them) show the years on sale.
- Thomann's "available since" dates help too, even for a US buyer.
- Search snippets that say "back in stock" or "backorder" date past gaps.
- So does a maker's "made to order" note.
- Record what you found, with dates, in the parts list.

**Drawings.**
- Note whether the maker publishes a dimension drawing.
- Some sellers host the maker's drawing as a "Dimensions" file (Amplified Parts).
- StewMac's routing templates name the parts they fit.
- A part with no drawing must be bought and measured before the cut files go out (D-022).
```

## 5. Open questions for Josh

1. **Replace D-050?** Change the bridge from the 510TS-FE1 with the 37 mm block to the VS-100N (option 1), keeping the 510TS-FE1 with the 42 mm block as the backup. It goes through P11 and P33; it touches D-050, `bridge_min` and the block parameters.
2. **Room for a 41–42 mm block.** Which way?
   - (a) keep the carved top at the datum (44 mm) over the bridge and block;
   - (b) a thicker blank, `t_blank` 45–46 mm, which needs the stock and the shop's say;
   - (c) accept about 1.9 mm of margin with the VS-100N, against D-050's 3 mm.
3. **P-90 spacing.** With a 54 mm bridge (options 1 and 2), each E string sits about 1.35 mm outside a standard 50 mm bridge pole. Accept that, buy an F-spaced bridge pickup (rare: OPEN-14), or take the Fender 2-1/16" bridge (option 3), which halves it but has patchier stock?
4. **Finish:** chrome, black or gold. Stock differs by finish (Allparts' 510T-FE1 is out in chrome but in stock in gold and black).
5. **Sweetwater check.** Sweetwater's pages sit behind a "Press & Hold" human check, which Claude doesn't clear. Will you open the 510TS-FE1 (42 mm, chrome) and VS-100N pages, or clear the check in the browser pane? That decides option 2's tier.
6. **Buy now?** Under D-022, the bridge is the gate part: its block, studs and saddle heights set the cut files. Once you choose, StewMac had the VS-100N in stock today. Claude doesn't order [D-085].
7. **If none of these suits:** is the vintage six-screw look acceptable (rank 4, Tier 1), or a fixed bridge without a vibrato (rank 5)?

**Not done (left for the caller):**
- The note's line in `research/README.md`;
- the stock rows in `<project>/parts/parts-list.md`;
- the `sourcing-sites.md` update from F2-19.

I was asked to write only this report.

## 6. Sources

All checked 13 Dec 2026.

1. StewMac, Tremolos category (21 products): https://www.stewmac.com/parts-and-hardware/bridges-and-tailpieces/bridges-and-tailpieces-for-electric-guitar/tremolos/ [read]
2. StewMac, Wilkinson/Gotoh VS-100N Tremolo, #3533: …/tremolos/wilkinson-gotoh-vs-100n-tremolo [read; ratings from the page's HTML]
3. StewMac, Gotoh Traditional Tremolo for Strat, #1264: …/tremolos/gotoh-traditional-tremolo-for-strat [read]
4. StewMac, Fender American Standard Strat Tremolo Bridge Assembly, #10039: …/tremolos/fender-american-standard-strat-tremolo-bridge-assembly [read]
5. StewMac, Wilkinson/Gotoh VSVG Vintage Tremolo, #3534: …/tremolos/wilkinsongotoh-vsvg-vintage-tremolo [read]
6. StewMac, Bigsby B5 Vibrato, #5462: …/tremolos/bigsby-b5-vibrato [read]
7. StewMac, Fender 6-Saddle American Vintage Strat Tremolo Assembly, #3218-C: …/tremolos/fender-6-saddle-american-vintage-strat-tremolo-assembly [read]
8. Amplified Parts, Gotoh 510TS-FE1 chrome: https://www.amplifiedparts.com/products/gotoh-guitar-bridge-510ts-fe1-tremolo-chrome [read in the browser; WebFetch 403]
9. Amplified Parts, Wilkinson by Gotoh VS-100N: https://www.amplifiedparts.com/products/gotoh-tremolo-wilkinson-vs-100n-two-point [read]
10. Amplified Parts, Gotoh EV510T-FE: https://www.amplifiedparts.com/products/gotoh-guitar-bridge-ev510t-fe-two-point-tremolo [read]
11. Amplified Parts, VSVG and 510T-FE2: https://www.amplifiedparts.com/products/gotoh-tremolo-wilkinson-vsvg-vintage and https://www.amplifiedparts.com/products/gotoh-tremolo-510t-fe2-chrome-low-friction-retrofit [read]
12. Gotoh VS100N dimension drawing (via Amplified Parts): https://www.amplifiedparts.com/sites/default/files/associated_files/p-ggt_vs100n.jpg [read, downloaded]
13. Gotoh 510TS-FE1 dimension drawing (via Amplified Parts): https://www.amplifiedparts.com/sites/default/files/associated_files/p-ggt-119-c.pdf [downloaded; the same drawing as H1 §1]
14. Allparts, SB-5330 Gotoh 510T-FE1, and its product JSON: https://www.allparts.com/products/sb-5330-gotoh-510t-fe1-fulcrum-tremolo [read in the browser; WebFetch 429]
15. Allparts store search (`/search/suggest.json`) for VS100N, Wilkinson, Gotoh, Kluson, Hipshot, Bigsby B5, Mastery, Callaham, Fender tremolo and hardtail [read]
16. Fender US store, American Professional Strat Bridge Assembly: https://www.fender.com/products/american-professional-strat-bridge-assembly [read]
17. Fender US store, product JSON and search for the AmStd '08, American Ultra, American Series, American Vintage, Pure Vintage, Vintage/Narrow, Deluxe 2-point and hardtail bridges: https://www.fender.com/products/<handle>.js [read]
18. Hipshot store, Fixed Guitar Bridge and 6-String Hardtail (with JSON and search): https://hipshotproducts.com/products/fixed-guitar-bridge [read]
19. Mastery: https://masterybridge.com/product/m1-kit/, /product/omv/, /product/mv/, /products/vibratos/ [read]
20. Callaham: https://www.callahamguitars.com/strat_catalog.htm, /strat_bridges_catalog.htm, /strat_trem_mexican2upkit_catalog.htm [read]
21. Sweetwater: the AP bridge page (StTremAP) [blocked: human check]; search snippets for 510TSFE142CR, 510TSFE142GG, VS100NHC, VS100NHB, GE101TCR and GE101TS [snippet]
22. Warmoth, Gotoh 510TS-FE1: https://warmoth.com/510ts-fe1 [snippet]
23. Philadelphia Luthier Tools, Gotoh NS510TS-FE1 and GE101T pages [snippet]
24. American Musical Supply, Gotoh 510T-FE1: https://www.americanmusical.com/p/gotoh-510t-fe1-fulcrum-tremolo [snippet]
25. Adorama, Fender #0992004000: https://www.adorama.com/fe992004000.html [blocked 403; snippet]
26. Amazon US, Fender Deluxe 2-point (B099FLX5WK) and Wilkinson WVS50IIK listings [snippet]
27. Reverb: Wilkinson WVS50IIK, Kluson K2PT and MannMade listings [snippet]
28. WD Music, Wilkinson IIK 2 Post Knife Edge Tremolo: https://www.wdmusic.com/wilkinson-iik-2-post-knife-edge-tremolo-details.html [blocked: Cloudflare human check]
29. WVS50IIK specs at Northwest Guitars, Van der Zwaag and Musiclily (UK, EU and China sellers, for the spec only) [snippet]
30. Thomann: VS100N (block 41 × 63), EV510T-FE (42 × 64), NS510T-FE2 (42 × 62), and VS100N and 510 reviews [snippet]
31. Soundhouse, Gotoh VS100N HC: https://www.soundhouse.co.jp/en/products/detail/item/42530/ [snippet]
32. Duesenberg Les Trem II: store.duesenberg.de, Thomann US, eBay, Sweetwater used [snippet]
33. Hipshot fixed bridge: Bax, Reverb, Equipboard and Long & McQuade listings (spacing and floor-height notes) [snippet]
34. Fender page snippets: AmStd '08 "Back In Stock"; '86–'07 "Notify Me When Available" [snippet]
35. Seymour Duncan forum, "Gotoh 510 vs VS-100 trems": https://forum.seymourduncan.com/threads/gotoh-510-vs-vs-100-trems.6193144, and "Gotoh VS100 Tremolo - Thoughts?": https://forum.seymourduncan.com/threads/gotoh-vs100-tremolo-thoughts.291781 [snippet]
36. StewMac template sheet i-2270, as read in H1 §1 and C2 [1]
