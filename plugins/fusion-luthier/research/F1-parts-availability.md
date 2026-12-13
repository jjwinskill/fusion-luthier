# F1. Parts availability and stock risk

Researched 13 Dec 2026 by researcher F1, for the learning loop (P32), under D-075. **Every stock observation below is dated 13 Dec 2026 unless marked.** Stock changes from week to week, so check again on the day you order.

Tags: [read] means I opened the page myself; [snippet] means a search-engine summary of a page I didn't open; [blocked] means the page wouldn't load. Prices are in US dollars (USD) unless marked: GBP (pounds sterling), EUR (euros).

Acronyms used in this note: CNC (computer numerical control); CTS (CTS Corporation, the pot maker); DPDT (double-pole, double-throw); NS (Gotoh's narrow-spacing models); RWRP (reverse-wound, reverse-polarity); UK (United Kingdom); US (United States).

## 1. Question

For every part in `<project>/parts/parts-list.md`, answer four things:
- how widely it's stocked;
- any signs of stock risk, with dates;
- a drop-in alternative that fits the same routes and holes;
- a rough price.

Then rank the parts as **buy early**, **watch** or **always available**, and give the order to buy them in, taking the parts gate (D-022) and stock risk together.

The owner's brief (D-075): cash is tight. Choose readily available parts that have a history of staying in stock, and flag any part that tends to sell out, so it can be bought early.

## 2. Summary

- **Buy early: the Gotoh 510TS-FE1 with the 37 mm block.**
  - The only mainstream seller I found is Thomann, and only in chrome. It has been listed since September 2024. [F1-1]
  - Thomann's UK and international stores have it in stock (USD 108). Its German store says "13–17 weeks". [F1-1]
  - The NS narrow-spaced versions run 8–13 weeks or "several months", and come only with the 42 mm block. [F1-3][F1-4]
  - No exact drop-in exists. The nearest is Gotoh's EV510T-FE with the 37 mm block. Its drawing shows the same studs, inserts, block width and string spacing, but a slightly different plate, and it too is sold only at Thomann. [F1-5]
  - Buying the bridge also unblocks the design. It is the gate part behind `pocket_d`, `stud_y`, every trem route and `insert_d`. And Gotoh publishes no routing drawing, so measuring the real bridge is the only way to close H1's gap 1.
- **Buy early: the P-90 pair, as soon as the model is chosen.**
  - The Seymour Duncan SP90-1 neck pickup shows "Email when available" at StewMac and "only 1–2 left" at Warmoth and Sweetwater. [F1-7]
  - StewMac's own Modern Soapbar P-90 pair (an RWRP neck and a standard bridge) is all in stock, at USD 77.99 each. [F1-7][F1-8]
  - "Standard soapbar" covers vary by about 2 mm between brands, so the route size waits on the model. [F1-7]
- **Watch:**
  - the StewMac pre-slotted fretboard: one seller, though every wood and radius is in stock today; [F1-14]
  - the on-on-on mini toggle: chrome is out of stock at StewMac, black is in; [F1-11]
  - locking tuners, especially 3+3 sets: Hipshot's 3+3 is out at StewMac; [F1-13]
  - the roasted-maple neck blank; [F1-21]
  - the alder blank; [F1-20]
  - single finishes of the Schaller S-Lock. [F1-18]
- **Always available:**
  - CTS long-bushing pots, the tone capacitor, the barrel jack, the truss rod, stainless fret wire, ferrules and screws, and cover material;
  - commodity items: knobs, screws, copper tape, wire, strings, the nut and side dots. [F1-9, F1-10, F1-12, F1-15–F1-17, F1-19, F1-22]
- **Fix in the parts list.**
  - It names fret wire "#0150". StewMac's **stainless** wide/highest wire is **#0150-S**. Plain #0150 is the nickel-silver wire. [F1-15]
  - The Seymour Duncan pickups at StewMac can't ship outside the US. [F1-7]
- **Rough cost of the first (gate) order:** about USD 320–470 before shipping, from two sellers (Thomann and StewMac), plus USD 98–120 if Josh buys the alder blank himself. [F1-23]

## 3. Findings

### Bridge (gate part)

**F1-1. The Gotoh 510TS-FE1 with the 37 mm block has one mainstream seller.**
- Thomann lists "Gotoh 510TS-FE1 ST-Style 37mm Trem C": chrome only, steel block 37 × 64 mm, 10.8 mm string spacing, 56 mm stud spacing, available since September 2024.
  - International store: USD 108, "In stock … can be shipped immediately" [read, src 1].
  - UK store: GBP 102, article 579281, in stock [read, src 2].
  - German store: EUR 137, "In stock within 13–17 weeks", expected back soon [snippet, src 3].
  - A returned-stock (B-stock) unit: USD 121 [snippet, src 4].
- Gotoh's own page lists the 37 mm and 42 mm blocks and the finishes C, GG, B and CK [read, src 5]. So gold and black 37 mm units exist in Gotoh's range, but I found no seller for them.
- Searches of StewMac, Allparts, Reverb, Philadelphia Luthier Tools and Amplified Parts turned up no 37 mm listing [snippet, srcs 7, 17].

**F1-2. The 42 mm 510TS-FE1 is widely stocked, but it isn't a drop-in for this body.**
- Thomann has stocked it since May 2020 (USD 116, in stock) [read, src 6]. Amplified Parts lists it at USD 119.95 [snippet, src 7].
- D-050 chose the 37 mm block because the body has only about 40 mm at the bridge. So the 42 mm block is a design change (P11), not a substitute.

**F1-3. The NS510TS-FE1 (narrow spacing) waits longer and has only the 42 mm block.**
- Thomann UK: GBP 119, 10.5 mm string pitch (52.5 mm overall), block 42 × 64 mm, available since June 2025, "In stock within 10–13 weeks". No 37 mm version is mentioned [read, src 8].
- Thomann Germany: "8–10 weeks" for the same model [snippet, src 9]. The NS510T-FE1 in chrome says "Available in several months" [snippet, src 10].
- The narrower spread would roughly halve OPEN-14's pole misalignment, from about 1.4 mm to about 0.9 mm per E string [judgement: scaled from OPEN-14's figure]. But the 42 mm block rules it out under D-050.

**F1-4. Gotoh's lead times: the warning signs come from retailers, not forums.**
- Two searches for forum complaints about Gotoh shortages or backorders (2022–2025) found none.
- Retailer signals:
  - the waits in F1-1 and F1-3;
  - the NS510T-FE2: "10–13 weeks" [snippet, src 11];
  - Soundhouse (Japan) lists several Gotoh locking vibratos as made to order, "may take several months" [snippet, src 12];
  - a Soundhouse notice of October 2026 says a range of Gotoh tuners was back in stock with "ample inventory" [snippet; the page itself was blocked, src 13].
- My reading of these signals [judgement]: Gotoh builds its lower-volume versions in batches, and between batches they go out of stock for 2–4 months. The 37 mm chrome unit is one of those versions.

**F1-5. Gotoh's EV510T-FE with the 37 mm block is the nearest drop-in, but it isn't exact.**
- Thomann: "Gotoh EV510T-FE-C Trem 37mm", USD 81, in stock, available since June 2022. Block 37 × 64 mm, 10.8 mm spacing, 2-point mounting [read, src 14].
- Gotoh's page: block 37 mm or 42 mm, Stud Lock 2-point (or 6-point), steel saddles, plate of chrome-molybdenum steel. It names no block material; only the 510TS is said to have a steel block as standard [read, src 15].
- **The same as the 510TS-FE1** [H1 §1], from Gotoh's drawing [read, src 16]:
  - studs 28 + 28 = 56 mm apart, M6 × 23.5 mm;
  - inserts φ10 × 22.5 mm;
  - block 64 mm wide;
  - 54 mm string spread;
  - arm φ5.5 mm.
- **Different:**
  - the plate is 85 × 39 mm against 83.5 × 40, with its edges 37.5 mm (bass) and 47.5 mm (treble) from the centreline against 36.75 and 46.75;
  - the gap from the arm nut to the plate edge is 2.85 mm against 1.85;
  - a 2.5 mm dimension near the stud notches suggests the stud line sits closer to the plate's front edge than the 510's 3.8 mm [read, but approximate: the drawing is ambiguous here].
- The trem routes carry clearance, so the EV510 probably fits them. Confirm that with P13 against its drawing before treating it as a fallback. It is also a different model from the one D-050 names, so it goes through P11 and needs Josh's yes.

**F1-6. A third-party 37 mm block is a last resort only.**
- Musiclily sells a 37 mm solid brass block (MX2257) that it lists as fitting the 510TS-FE1.
- One buyer found it wouldn't mount on a Charvel's Gotoh, because the screw holes didn't line up; buyers also say it is heavier than the stock block [snippet, src 17].
- It comes from a marketplace seller, which conflicts with D-075.

### Pickups (gate part)

**F1-7. The P-90s: widely stocked, but cover sizes differ between brands.**
- **Seymour Duncan SP90-1 (Vintage P90):**
  - StewMac: neck #2390 "Email when available", bridge #2391 in stock, USD 115 each. "Drop-in replacement for any traditional Gibson-sized P90 soapbar". Size 83.82 × 32.51 × 18.79 mm including the baseplate; pole spread 49.2 mm; "cannot ship outside the USA" [read, src 19].
  - The neck pickup elsewhere: USD 115 at Sweetwater, "only 2 left" [snippet, src 20]; USD 115 at Warmoth, "only 1 left" [snippet, src 21]; USD 109–115 at Musician's Friend [snippet, src 22]. In the UK, Guitarguitar has both pickups in stock (GBP 139–159) [snippet, src 23].
- **StewMac Modern Soapbar P-90:**
  - neck RWRP #101578 (black) and #101574 (cream); bridge "original" #101577 (black) and #101575 (cream);
  - USD 77.99 each, all four "In stock, ready to ship!";
  - 84.5 × 35 mm, 50 mm pole spacing on both;
  - sold as drop-ins for Les Paul Juniors and SG Specials [read, src 18].
- **Lollar** (dropped by D-051): cover 85.6 × 34.8 mm [H1 §2].
- **Consequence:** covers sold as "standard" vary by about 1.8 mm in length and 2.5 mm in width. The route is the cover plus 2 × `pu_clr` (P17's measure list), so the route size depends on the model bought. That is why the pickups belong in the first order. [judgement]

**F1-8. Pickup sets wound for a hum-cancelling middle position (RWRP).**
- StewMac's Modern pair is sold for exactly this: an RWRP neck pickup with a standard ("original") bridge pickup, which hum-cancels in the middle position. That is the matched pair OPEN-14 asks for [read, src 18]. (One search summary called this a mismatched pair; StewMac's own page says otherwise.)
- StewMac's Seymour Duncan page doesn't say whether the SP90-1 pair is RWRP [read, src 19].
- The Seymour Duncan Antiquity P90 set is RWRP, at GBP 349 [snippet, src 24]: boutique pricing.

### Controls and jack

**F1-9. CTS 500 kΩ audio pots with the long bushing: always available.**
- StewMac #0117, "Long split shaft, 500K-ohm (CTS #450S 3486)": USD 10.89, in stock. The long bushing's thread is 3/4" (19.05 mm) [read, src 25].
- Allparts EP-0686-000 is the same CTS part. Allparts' Australian store shows it sold out [snippet, src 26]. Musician's Friend, Music Arts, Chicago Music Exchange and Reverb list it [snippet, src 27].
- **Drop-in:** any 24 mm CTS 450G-series pot with a 3/4" bushing (3/8-32 thread), or the WD Music 500K long-bushing pot [snippet, src 28].

**F1-10. The 0.022 µF tone capacitor: always available.**
- StewMac Orange Drop .022 µF, #1281: USD 4.99, in stock. StewMac says Cornell Dubilier (CDE) makes all Orange Drops today [snippet, src 29].
- DiMarzio: USD 5.49 [snippet, src 30]. Allparts' Sprague 715P is sold at Thomann [snippet, src 31].
- **Drop-in:** any 0.022 µF film or ceramic capacitor.

**F1-11. The 3-way mini toggle (on-on-on): generic, but the chrome one is out of stock at StewMac.**
- StewMac's DPDT mini toggles:
  - on-on-on chrome #1223, "Email when available";
  - on-on-on black #1224, "In stock, ready to ship!";
  - USD 5.49 each.
- Its specs: 1/4" (6.35 mm) mounting hole, thread height 11/32" (8.8 mm), body cavity 9/16" (14.28 mm) deep. It ships with two hex nuts and washers. No maker is named, and no lug map is given [read, src 32].
- Warmoth sells an on-on-on mini for USD 8.50, in stock [snippet, src 33]. Allparts sells a DPDT mini on-on-on in chrome (Music Store, Germany) [snippet, src 34].
- On-on-on minis come in two internal types, and only one gives neck / both / bridge [E6 §1 #2]. Check the lug map before buying.
- **Not a drop-in:** the Switchcraft 12120X needs a 1/2" (12.7 mm) hole and a 22.23 mm cavity [H1 §3]. That's a design change (C-1).
- **Toggle tip:** many minis have a fixed bat lever and take no tip. The parts list's "toggle tip" row may not apply [judgement].

**F1-12. The barrel side jack (Switchcraft 151 type): always available.**
- Allparts EP-0151 (Switchcraft 151): USD 16.79, in stock at Allparts. Also USD 16.99 at Music Arts, and in stock at Music City (Canada). Chicago Music Exchange is out of its bulk pack [snippet, srcs 35, 36].
- The Switchcraft 151 itself is stocked by RS and element14 [snippet, src 37], and Thomann lists the EP-0151 [snippet, src 39].
- **Drop-in:** the Switchcraft 152 / Allparts EP-0152, the stereo version in the same barrel [snippet, src 38].

### Body hardware and materials

**F1-18. Schaller S-Lock strap locks: always available. Watch a single finish only.**
- Widely listed at Thomann and Sweetwater [snippet, src 53].
- One chrome item at a UK retailer shows "in stock within 7–9 weeks" [snippet, src 53].
- Schaller has offered a new lock with a "special patented thread" since December 2025. It says to use the new lock with its lock wheel for compatibility [snippet, src 53].
- I found no news of insolvency or supply trouble (one search).
- **Drop-in:** any other finish of the S-Lock. Other strap-lock systems need their own strap hardware; the holes are drilled by hand either way [judgement].

**F1-19. Cavity cover material: always available.**
- StewMac 3-ply black/white/black pickguard material #1037: USD 35.49, in stock [snippet, src 54].
- Tubes and More: a 12 × 17.5" sheet, 0.095" (2.4 mm) thick [snippet, src 54]. WD Music: oversized blanks in many colours [snippet, src 54].
- Aluminium sheet from a metals supplier, or the blank's own offcut, works too [judgement].
- `cover_t` sets the CNC rebate (OPEN-06), so buy the sheet and measure it before the cut files go out.

**F1-20. The alder body blank: watch.**
- StewMac "Alder Body Blank": 2-piece #0369 USD 119.49, 3-piece USD 110.49, 4-piece USD 98.49, all in stock. Each about 520 × 355 × 44 mm (1-3/4") [read, src 55].
- StewMac's one-off "Woodstax" pieces sell out one at a time ("Email when available") [snippet, src 55].
- 44 mm is right at D-035's nominal thickness, so P17's rule applies: if the measured thickness is less than `t_blank` plus the facing allowance, stop.
- Whether the shop supplies the blank is open (open question 6).

### Neck parts

**F1-13. Locking tuners: depends on the layout.**
- **6-in-line, widely stocked:**
  - Hipshot Grip-Lock at StewMac: open gear USD 87.49–97.99, closed gear USD 105.99, in stock [snippet, src 40];
  - Gotoh SG381-07 MG-T 6-in-line: in stock at Thomann (single units) and at Bax, where 1 is in the warehouse and 6 at the supplier [snippet, src 44];
  - StewMac's Gotoh Magnum Lock-Trad 6-in-line: in stock [snippet, src 44].
- **3+3, thinner:**
  - Hipshot Grip-Lock 3+3 at StewMac (#4210-B): "Email when available" [snippet, src 40];
  - Long & McQuade's Hipshot nickel 6-in-line kit: out at the supplier, with a restock date of 31 Dec 2025, now passed [snippet, src 41];
  - Graph Tech Ratio locking 3+3: in stock at Sweetwater (USD 136.79; gold "only 6 left"), Musician's Friend and Music Arts [snippet, src 42].
- **Drop-in rule:** stay with modern 10 mm bushings. Graph Tech's Retro line uses vintage 11/32" holes, so it isn't a drop-in [snippet, src 43]. On a new headstock the holes are drilled to suit whichever tuner is chosen, so any locking set works if it's bought before drilling [judgement].

**F1-14. The StewMac pre-slotted fretboard: every option is in stock today, but it has one seller.**
- **9-1/2" radius:** ebony #102261 USD 64.99; Indian rosewood #102262 USD 39.99; maple #102263 USD 29.99; pau ferro #102264 USD 39.99. All "In stock, ready to ship!" [read, src 45].
- **Compound radius (10" → 14-1/2"):** ebony #1164 USD 69.99; Crelicam ebony #1164-CE USD 64.99; Indian rosewood #1164-R USD 44.99; maple #1164-M USD 34.49; pau ferro #1164-PF USD 44.99. All in stock [read, src 46].
- **Both:**
  - 25.5" scale;
  - 24 slots plus the nut slot;
  - slots 0.023" (0.58 mm) wide; nut slot 1/8" (3.18 mm), flat-bottomed;
  - about 60.32 × 517.53 × 5.95 mm;
  - flat underside, unfretted.
- The 9-1/2" boards carry new six-digit item numbers, which suggests a recent relisting [judgement].
- I didn't check other sellers of pre-slotted Fender-scale boards this round (open question 4).

**F1-15. Stainless jumbo fret wire: always available. The parts list has the wrong item number.**
- StewMac stainless wide/highest: **#0150-S**, 2 ft, USD 8.99; #0150-SLB, 52 ft, USD 116.89. Both in stock, and "sized to fit a 0.023" (0.58 mm) fret slot", which matches F1-14's boards [read, src 47].
- The page doesn't give the crown size, so `fret_w` and `fret_h` stay estimates until measured.
- Plain #0150 sits in StewMac's nickel-silver "Wide Fretwire" family; #0148 is the nickel-silver medium [snippet, src 48]. **Order #0150-S, not #0150.**
- **Alternative:** Jescar FW57110-S (2.79 mm wide, about 1.45 mm high). Thomann sells a set of 25 pre-cut pieces for GBP 39, in stock [snippet, src 49].

**F1-16. The two-way truss rod: always available.**
- StewMac Hot Rod Low-profile, 18" #2652: USD 11.29 (on sale at 6.77), in stock. Other lengths are in stock too.
- Channel 1/4" × 3/8" (6.35 × 9.52 mm); 4 mm Allen key [read, src 50].
- The standard Hot Rod needs a different channel, so it isn't a drop-in [snippet, src 50].
- The 6 × 9 mm option in OPEN-05 wasn't priced.

**F1-17. Recessed ferrules and neck screws: always available.**
- StewMac (Golden Age) Neck Mounting Ferrules: a pack of 12, set in 5/8" (15.9 mm) counterbores, recessed about 3/16" (4.8 mm), "may vary" [snippet, src 51].
- StewMac's matching Neck Mounting Ferrule Screws are 11/64" × 1-1/2" (38 mm), sold for thinner heels too [snippet, src 51].
- Allparts sells recessed neck-screw bushings (4); WD Music and guitarelectronics.com sell sets of 4 in chrome or black [snippet, src 52].
- Prices weren't read. The counterbore agrees with Koch's 15–16 mm [Koch p.23].
- If the counterbores are machined, the ferrule must be bought before the shop package (OPEN-23).

**F1-21. The roasted-maple neck blank: watch.**
- StewMac torrefied maple neck blanks: Plain #5140 USD 88.99, AAA #5141 USD 133.49, both in stock [snippet, src 56].
- An older cached copy showed AAA as "Email when available", and the bass AAAA is "No longer available" [snippet, src 56].
- The listings don't say the blanks are quartersawn, and I didn't read their sizes. Check both against D-062 (at least 24 × 100 × 760 mm) before buying.

### Everything else

**F1-22. Commodity parts: always available** [judgement].
- knobs, cover screws, copper foil tape, shielded and hook-up wire, strings, a bone or Tusq nut, side-dot rod;
- the pickup screws and springs, and the vibrato springs and claw, which come with their parts.

### Cost

**F1-23. Rough cost of the first (gate) order,** from the prices read above:

| Item | Low (USD) | High (USD) |
|---|---|---|
| Gotoh 510TS-FE1 37 mm | 108 | 108 |
| P-90 pair: StewMac Modern (low) or Seymour Duncan SP90-1 (high) | 156 | 230 |
| CTS pots × 2 | 21.78 | 21.78 |
| Mini toggle | 5.49 | 5.49 |
| Fretboard: maple 9-1/2" (low) or ebony compound (high) | 29.99 | 69.99 |
| Cover sheet: offcut (low) or StewMac 3-ply (high) | 0 | 35.49 |
| **Total, before shipping** | **about 321** | **about 471** |

- Add USD 98–120 if Josh buys the alder blank himself.
- Shipping from Germany (Thomann) and any import duty are unknown (open question 1).
- Thomann also lists the jack, strap locks, Orange Drop capacitors and Jescar wire. If Thomann suits, those could ride in the bridge order and save a second shipping charge [judgement].

### Ranking by stock risk

| Rank | Part | Why | Gate? | Does buying it early unblock the design? |
|---|---|---|---|---|
| **Buy early** | Gotoh 510TS-FE1, 37 mm | One seller, chrome only; one Thomann store at 13–17 weeks; NS versions at 8–13 weeks or several months; no exact drop-in [F1-1–F1-5] | Yes | **Yes:** `pocket_d` (its inputs for OPEN-01), `stud_y` through the saddle travel, every trem route, `insert_d`, the arm notch. Gotoh publishes no routing drawing [H1 gaps] |
| **Buy early** | P-90 pair, once the model is chosen | The Seymour Duncan neck pickup is out or nearly out at three US sellers; covers differ between brands [F1-7] | Yes | **Yes:** route size and `pu_d_bridge` / `pu_d_neck` |
| Watch | StewMac pre-slotted fretboard | One seller; wood stock varies; all in stock today [F1-14] | Yes (the nut position) | Yes: the stud line is measured from its nut slot. OPEN-05 (radius and wood) must be answered first |
| Watch | On-on-on mini toggle | Chrome out at StewMac; generic, with many sellers [F1-11] | Yes | Yes: `lid_toggle`, `toggle_relief_d` |
| Watch | Alder blank | Stock items in; one-off pieces sell out [F1-20] | Yes | Yes: the depth-table header |
| Watch | Locking tuners (3+3 most of all) | Hipshot 3+3 out; Graph Tech in stock [F1-13] | No (neck stage) | Sets `tuner_d` and `hs_thk` for the neck |
| Watch | Roasted-maple neck blank | Grades come and go; quartersawn not confirmed [F1-21] | No | No |
| Watch | One finish of the Schaller S-Lock | One item at 7–9 weeks [F1-18] | No | No |
| Always | CTS long-bushing pots | In stock at StewMac [F1-9] | Yes (light) | Yes, a little: wood over the cavity |
| Always | Cover sheet | Many sellers [F1-19] | Sets `cover_t` | Yes: the rebate depth (OPEN-06) |
| Always | Ferrules and screws | Many sellers [F1-17] | Only if the counterbores are machined | Yes, then (OPEN-23) |
| Always | Barrel jack, tone capacitor, truss rod, #0150-S wire, commodity items | [F1-10, F1-12, F1-15, F1-16, F1-22] | No | No |

**Parts with no good drop-in:** the Gotoh 510TS-FE1 37 mm. Its nearest match (EV510T-FE 37 mm) is also sold only at Thomann, needs a P13 check, and needs Josh's yes through P11 [F1-5].

## 4. Playbook text, ready to paste

For `playbooks/parts.md`, after "The parts gate". It's about 40 lines, which keeps the file under 250.

```markdown
## What to order next: the gate first, then stock risk

Acronyms in this section: CNC (computer numerical control); CTS (the pot maker); RWRP (reverse-wound, reverse-polarity); US (United States).

**Rule:** order in waves. Wave 1 holds every gate part and every part ranked "buy early", because buying them early also unblocks the cut files [F1 ranking]. Choose parts that stay in stock, over custom or boutique ones [D-075]. Stock notes are from 13 Dec 2026: before Josh orders, check live stock at the first-choice seller and at one other [F1-4].

**Before suggesting an order:**
1. Check that the open item for each part (column below) is answered, or log it in `<project>/decisions/OPEN.md` for Josh.
   Done when: every part in the wave has its open item answered or logged.
2. Check live stock and price for each part, and write them with the date in `<project>/parts/parts-list.md`.
   Done when: each row has a dated stock note.
3. Group the wave by seller, give Josh the total before shipping, and say which part is the long pole.
   Done when: Josh has the list, the total and the long pole. Josh buys; Claude never orders.

| Wave | Part | First choice | Drop-in if it's out | Stock risk | Answer first |
|---|---|---|---|---|---|
| 1 | Vibrato | Gotoh 510TS-FE1, 37 mm block, chrome (Thomann only) [F1-1] | None exact. Gotoh EV510T-FE 37 mm: same studs, inserts and block width, slightly different plate. Run P13 on its drawing, then P11 [F1-5] | **Buy early** | — |
| 1 | P-90 pair | StewMac Modern Soapbar: RWRP neck + original bridge [F1-7][F1-8] | Seymour Duncan SP90-1n/b; check the cover size against the route [F1-7] | **Buy early** | OPEN-14 (brand, RWRP) |
| 1 | Fretboard | StewMac pre-slotted 25.5", 9-1/2" or compound [F1-14] | Another maker's pre-slotted 25.5" board with 0.023" slots | Watch | OPEN-05 (radius, wood) |
| 1 | Mini toggle, on-on-on | StewMac DPDT mini, either finish [F1-11] | Any mini with a 6.35 mm hole and the right lug map [E6 §1 #2] | Watch | C-1 |
| 1 | Pots × 2 | StewMac #0117, CTS 500 kΩ audio, long bushing [F1-9] | Allparts EP-0686 (the same CTS part) | Always | — |
| 1 | Cover sheet | Pickguard blank or offcut [F1-19] | Any 2–3 mm sheet | Always | OPEN-06 |
| 1 | Alder blank (if Josh supplies it) | StewMac 2-piece stock blank [F1-20] | A local 8/4 alder board, measured | Watch | OPEN-10 |
| 1 | Ferrules (only if the counterbores are machined) | StewMac neck ferrules [F1-17] | Allparts recessed bushings | Always | OPEN-23 |
| 2 | Barrel side jack | Allparts EP-0151 (Switchcraft 151) [F1-12] | Switchcraft 152 (stereo), same barrel | Always | OPEN-08 |
| 2 | Strap locks | Schaller S-Lock, size chosen by `strap_pilot_d` [F1-18] | Another S-Lock finish | Always | — |
| 3 | Truss rod | StewMac Hot Rod Low-profile 18" #2652 [F1-16] | A 6 × 9 mm two-way rod (a different channel) | Always | OPEN-05 |
| 3 | Fret wire | StewMac stainless wide/highest **#0150-S** × 3 (not #0150, which is nickel-silver) [F1-15] | Jescar FW57110-S | Always | — |
| 3 | Tuners | 6-in-line: Hipshot Grip-Lock or Gotoh SG381-07 MG-T; 3+3: Graph Tech Ratio locking [F1-13] | Any locking set with 10 mm bushings, bought before drilling | Watch (3+3) | OPEN-05 (layout) |
| 3 | Neck blank | StewMac torrefied maple, if quartersawn and big enough [F1-21] | Another roasted, quartersawn blank | Watch | D-062 size check |
| 3 | Neck screws, nut, side dots | — | — | Always | `neck_screw_len` after the ferrules are measured |
| 4 | Tone capacitor, knobs, wire, foil, cover screws, strings | — | — | Always | — |

If a wave-1 part can't arrive before the cut files go out, use the safe side in the gate table above, and get Josh's yes in writing.
```

## 5. Open questions

1. **Where does Josh order from?** Thomann ships from Germany, and the delivery cost and any duty to his address are unknown. The Seymour Duncan pickups at StewMac can't ship outside the US. [F1-1][F1-7]
2. **Should the EV510T-FE 37 mm become the documented fallback?** Two things are needed first:
   - its block material (Gotoh doesn't say whether it's steel), from Gotoh or Thomann;
   - a P13 check against its drawing.

   It's a different model from D-050's, so it needs Josh's yes through P11. [F1-5]
3. **Which pickup?** StewMac Modern (in stock, an RWRP pair, USD 156) or Seymour Duncan SP90-1 (USD 230; the neck pickup is out at StewMac). This is Josh's call (D-051, OPEN-14), and it fixes the route size. [F1-7][F1-8]
4. **The fretboard has one seller.** Other sellers of pre-slotted 25.5" boards with 0.023" slots weren't checked. Radius and wood (OPEN-05) must be answered before the board, a gate part, can be ordered. [F1-14]
5. **The mini toggle's internal type.** StewMac gives no lug map, so confirm the type before buying [E6 §1 #2]. Whether a tip is needed at all is in F1-11. C-1 is still to be confirmed with Josh.
6. **Does the shop supply the alder blank,** or does Josh? If Josh, the StewMac stock blank is 44 mm thick, right at D-035's nominal. [F1-20]
7. **The neck blank:** whether StewMac's torrefied blanks are quartersawn, and their sizes, weren't read. [F1-21]
8. **Housekeeping for the caller.** This run was told to write only this file. So:
   - `research/README.md` still needs its F1 line (P32 step 6), and the next free ID is now F2;
   - the parts-list fix (#0150 → #0150-S) is not applied.
9. **Web budget.** This run used about 42 web calls, against a guide of 30–40: 24 searches; 17 page fetches, one of which was blocked and one a redirect; and 1 download.

## 6. Sources

All were checked on 13 Dec 2026.

**Bridge**

1. Thomann (international store), Gotoh 510TS-FE1 ST-Style 37mm Trem C. https://www.thomannmusic.com/gotoh_510ts_fe1_st_style_37mm_trem_c.htm [read]
2. Thomann UK, the same item, article 579281. https://www.thomann.co.uk/gotoh_510ts_fe1_st_style_37mm_trem_c.htm [read]
3. Thomann Germany, the same item. https://www.thomann.de/gr/gotoh_510ts_fe1_st_style_37mm_trem_c.htm [snippet]
4. Thomann, the same item as B-stock. https://www.thomannmusic.com/gotoh_510ts_fe1_st_style_37m_b_stock.htm [snippet]
5. Gotoh, 510TS-FE1 product page. https://g-gotoh.com/product/510ts-fe1/ [read]
6. Thomann, Gotoh 510TS-FE1 ST-Style Tremolo C (42 mm block). https://www.thomannmusic.com/gotoh_510ts_fe1_st_style_trem_c.htm [read]
7. Amplified Parts, guitar parts listing (510TS-FE1 at USD 119.95). https://www.amplifiedparts.com/products/guitar_parts?page=20 [snippet]
8. Thomann UK, Gotoh NS510TS-FE1 ST-Style Tremolo C. https://www.thomann.co.uk/gotoh_ns510ts_fe1_st_style_tremolo_c.htm [read]
9. Thomann Germany, the same item. https://www.thomann.de/be/gotoh_ns510ts_fe1_st_style_tremolo_c.htm [snippet]
10. Thomann UK, Gotoh NS510T-FE1 Tremolo C. https://www.thomann.co.uk/gotoh_ns510t_fe1_tremolo_c.htm [snippet]
11. Thomann, Gotoh NS510T-FE2 Tremolo C. https://www.thomann.de/ie/gotoh_ns510t_fe2_tremolo_c_reviews.htm?rating=3 [snippet]
12. Soundhouse, Gotoh made-to-order listing. https://www.soundhouse.co.jp/en/products/detail/item/248406/ [snippet]
13. Soundhouse, Gotoh restock notice (October 2026). https://www.soundhouse.co.jp/en/news/detail?NewsNo=24265 [blocked: timed out; snippet only]
14. Thomann, Gotoh EV510T-FE-C Trem 37mm. https://www.thomannmusic.com/gotoh_ev510t_fe_c_trem_37mm.htm [read]
15. Gotoh, EV510T-FE product page. https://g-gotoh.com/product/ev510t-fe/ [read]
16. Gotoh, EV510T-FE dimension drawing. https://g-gotoh.com/images/pdf/EV510T-FE-Dim-ja.pdf [read]
    - Downloaded to `research/downloads/F1/gotoh-ev510t-fe/EV510T-FE-Dim-ja.pdf` (303,935 bytes; a 1-page PDF, rendered to an image for reading; nothing run).
17. Musiclily, 37 mm brass block MX2257. https://musiclily.com/de/collections/quick-order/products/musiclily-ultra-54mm2-1-8-inch-full-solid-brass-block-for-gotoh-510ts-series-tremolo-bridge-37mm-tall-mx2257 [snippet]

**Pickups**

18. StewMac, Modern Soapbar P-90. https://www.stewmac.com/electronics/pickups/shop-all-our-pickups/electric-guitar-pickups/stewmac-modern-soapbar-p-90-pickups/ [read]
19. StewMac, Seymour Duncan Vintage P90 Soapbar. https://www.stewmac.com/electronics/pickups/shop-all-our-pickups/electric-guitar-pickups/seymour-duncan-vintage-p90-soapbar-pickup/ [read]
20. Sweetwater, SP90-1N. https://www.sweetwater.com/store/detail/SP901NBlk--seymour-duncan-sp90-1n-vintage-p90-soapbar-pickup-neck [snippet]
21. Warmoth, SP90-1N. https://warmoth.com/11301-05-vintage-p90-neck [snippet]
22. Musician's Friend, SP90-1N. https://www.musiciansfriend.com/accessories/seymour-duncan-sp90-1n-pickup [snippet]
23. Guitarguitar, SP90-1B. https://www.guitarguitar.co.uk/product/170116306208021--seymour-duncan-sp90-1b-vintage-bridge-p90-soapbar-black [snippet]
24. Guitarguitar, Antiquity P90 set. https://guitarguitar.co.uk/product/211215378419008--seymour-duncan-antiquity-p90-soapbar-pickup-set-cream [snippet]

**Controls and jack**

25. StewMac, CTS control pots. https://www.stewmac.com/electronics/components-and-parts/cts-control-pots [read]
26. Allparts Australia, EP-0686. https://www.allparts.com/en-au/products/ep-0686-cts-500k-long-split-shaft-audio-pot [snippet]
27. Musician's Friend, Allparts CTS long-shaft pot. https://www.musiciansfriend.com/accessories/allparts-cts-500k-split-shaft-long-3-4-bushing-audio-taper-pot/m00427000000002 [snippet]
28. Long & McQuade, WD Music 500K long-bushing pot. https://www.long-mcquade.com/85310/Guitars/Parts/WD-Music/500K-Pot---Split-Shaft---Long-Bushing.htm [snippet]
29. StewMac, Orange Drop caps. https://www.stewmac.com/electronics/components-and-parts/capacitors-and-resistors/orange-drop-caps [snippet]
30. DiMarzio, Orange Drop capacitor. https://www.dimarzio.com/hardware/capacitors-resistors/orange-drop-capacitor [snippet]
31. Thomann, Allparts .022 Orange Drop. https://www.thomann.co.uk/allparts_.022_f_orange_drop_capacitors.htm [snippet]
32. StewMac, Mini Toggle Switches, DPDT. https://www.stewmac.com/electronics/amps/mini-toggle-switches-dpdt [read]
33. Warmoth, mini toggle. https://warmoth.com/ms2 [snippet]
34. Music Store, Allparts DPDT Mini Switch on-on-on. https://musicstore.de/en_DE/EUR/Allparts-DPDT-Mini-Switch-on-on-on-Chrome/art-GIT0033980-000 [snippet]
35. Allparts, EP-0151. https://www.allparts.com/collections/allparts/products/ep-0151-switchcraft-151-mono-long-threaded-jack [snippet]
36. Music Arts, EP-0151. https://www.musicarts.com/allparts-switchcraft-long-threaded-barrel-jack-mono-main0520088?variantid=1582106 [snippet]
37. RS and element14, Switchcraft 151 [snippet]:
    - https://us.rs-online.com/product/switchcraft/151/70214530/
    - https://au.element14.com/switchcraft-conxall/151/socket-1-4-jack-long-reach-2pole/dp/971248
38. eBay, EP-0152 stereo barrel jack. https://www.ebay.com/p/1900170935 [snippet]
39. Thomann, Allparts EP0151. https://www.thomannmusic.com/allparts_switchcraft_ep0151_buchse_reviews.htm?rating=5 [snippet]

**Tuners**

40. StewMac, Hipshot Grip-Lock kits [snippet]:
    - 6-in-line, closed gear: https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/hipshot-grip-lock-closed-gear-6-in-line-tuner-upgrade-kit/
    - 6-in-line, open gear: https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/hipshot-grip-lock-open-gear-6-in-line-tuner-upgrade-kit/
    - 3+3: https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/hipshot-grip-lock-open-gear-33-tuner-upgrade-kit/
41. Long & McQuade, Hipshot nickel 6-in-line kit. https://long-mcquade.com/269756/Guitars/Parts/Hipshot-Products-Inc/Tuner-Upgrade-Kit-for-6-Inline-Headstocks-Nickel.htm [snippet]
42. Sweetwater, Graph Tech Ratio locking 3+3. https://www.sweetwater.com/store/detail/PRL-8341-C0--graph-tech-ratio-locking-tuned-machine-heads-33-vintage-chrome [snippet]
43. Musician's Friend, Graph Tech Ratio Retro. https://www.musiciansfriend.com/accessories/graph-tech-ratio-33-retro-tuning-machine-heads/m02012000001001 [snippet]
44. Gotoh locking tuners at three sellers [snippet]:
    - Thomann, SG381-07 MG-T: https://thomannmusic.com/gotoh_sg381_07_mg_t_locking_6l_c.htm
    - Bax, SG381-07 MG-T: https://www.bax-shop.co.uk/electric-steel-string-guitar-machine-heads/gotoh-sg381-07-mg-t-chrome-6-in-line-locking-tuners
    - StewMac, Magnum Lock-Trad: https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/gotoh-magnum-lock-trad-6-in-line-tuners/

**Neck**

45. StewMac, slotted fingerboard, 9-1/2" radius. https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-9-1-2-radius [read]
46. StewMac, slotted fingerboard, compound radius. https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar-compound-radius [read]
47. StewMac, stainless steel fretwire. https://www.stewmac.com/luthier-tools-and-supplies/materials/fretwire/stewmac-stainless-steel-fretwire/ [read]
48. StewMac's nickel-silver fretwire [snippet: listing titles only]:
    - Wide Fretwire: https://www.stewmac.com/luthier-tools-and-supplies/materials/stewmac-wide-fretwire
    - Medium Fretwire, #0148: https://www.stewmac.com/item/0148
49. Thomann, Jescar FS57110S stainless set. https://www.thomann.co.uk/jescar_fs57110s_stainless_steel_set.htm [snippet]
50. StewMac, Hot Rod Low-profile 2-Way Truss Rod. https://www.stewmac.com/luthier-tools-and-supplies/materials/truss-rods/adjustable-truss-rods/hot-rod-low-profile-2-way-truss-rod/ [read]
51. StewMac, neck mounting ferrules and screws [snippet]:
    - ferrules: https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-bass-parts/neck-mounting-ferrules
    - screws: https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-guitar-parts/neck-mounting-ferrule-screws
52. Other ferrule sellers [snippet]:
    - Allparts: https://www.allparts.com/collections/hardware/application-guitar
    - WD Music: https://www.long-mcquade.com/377856/Guitars/Guitar-Accessories-Parts-Tools/WD-Music/Bushing-for-Neck-Joint-Screw-Installation-Gold.htm
    - guitarelectronics.com: https://guitarelectronics.com/neck-mounting-screw-ferrules-4-chrome

**Body hardware and materials**

53. Schaller S-Lock [snippet]:
    - Thomann: https://www.thomann.co.uk/schaller_locks_for_s_locks_nickel.htm
    - Schaller: https://schaller.info/en/lock-for-s-locks/2408
    - Sweetwater: https://www.sweetwater.com/store/detail/StrapLkSchN
54. Pickguard sheet [snippet]:
    - StewMac #1037: https://www.stewmac.com/shop-by-brand/golden-age/black-and-white-laminated-pickguard-materials
    - Tubes and More: https://www.tubesandmore.com/products/pickguard-blanks-12-x-18-sheet-0095-thickness
    - WD Music: https://www.long-mcquade.com/238786/Guitars/Parts/WD-Music/Pickguard-Blank-Black-Oversized.htm
55. StewMac, alder body blanks:
    - stock blanks: https://www.stewmac.com/tonewoods/shop-tonewood-by-instrument/electric-guitar-bodies-and-necks-and-wood/electric-guitar-body-blanks/alder-body-blank/ [read]
    - a one-off Woodstax piece: https://www.stewmac.com/tonewoods/wood-parts/alder-body-blank-2-piece---615 [snippet]
56. StewMac, torrefied maple neck blanks. https://www.stewmac.com/tonewoods/wood-parts/torrefied-maple-electric-guitar-neck-blanks [snippet]
