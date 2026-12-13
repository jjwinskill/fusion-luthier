# F4. US re-check of the offset fly's chosen parts (P35)

Researched 13 Dec 2026 by researcher F4, for the learning loop (P32) and the sourcing procedure (P35, `playbooks/sourcing.md`), as D-088 requires. **Every stock observation below is dated 13 Dec 2026.** Stock changes weekly: P35 step 9 says re-check within 7 days of buying.

**Tags:** [read] means I opened the seller's or maker's page myself; the access method follows it (WebFetch, the browser pane, or a store's JSON (JavaScript Object Notation) route read in the browser pane). [F1 read] means researcher F1 opened the page earlier today and I didn't re-read it. [snippet] means a search-engine summary. Following P35 step 4, a [snippet] or a blocked page counts as stock **unknown**, never "in stock". Prices are in US dollars (USD).

**Acronyms used in this note:** CTS (CTS Corporation, the pot maker); DPDT (double-pole, double-throw); GC (Guitar Center); JSON (JavaScript Object Notation); RWRP (reverse-wound, reverse-polarity); SD (Seymour Duncan); US (United States).

**Budget:** about 38 web or page reads (9 searches, 13 automated page reads, 16 browser-pane reads or store-JSON reads); no downloads (see open question 7).

## 1. Question

D-088: after the bridge, run P35 on every fitted part already chosen, for a buyer in the United States (D-080). Scope by class (D-084):
- **Body-stage fitted parts, full P35:** the P-90 soapbar pair, the CTS 500 kΩ audio pots with long bushings, the 3-way mini toggle (on-on-on, DPDT), the barrel side jack (Switchcraft 151 type), and the recessed neck ferrules and neck screws (OPEN-23). For each: 2–3 options with fit, tier, price, reviews and a backup.
- **Neck-stage parts, feasibility only:** is there at least one Tier 1–2 option buyable in the US today?
- **Commodities, spec only.**

The bridge (Wilkinson/Gotoh VS-100N, D-093) is done and skipped.

## 2. Summary

| Part | Recommended option | Tier | Price | Backup | Buy early? |
|---|---|---|---|---|---|
| P-90 pair | **StewMac Modern Soapbar P-90**, RWRP neck #101578 + original bridge #101577 (black; cream #101574 / #101575) | 2 (one seller, StewMac's own brand) | 155.98 the pair | SD SP90-1n/b Vintage P90 (Tier 2 today, 230); alignment option: Lollar with the F-spaced bridge (Tier 2, 280, lead time unknown) | **Yes:** gate part; it sets the route fit and `pu_d` |
| Pots ×2 | **StewMac #0117**, CTS 450S 3486, 500 kΩ, long split shaft | 1 | 10.89 each | Allparts EP-0686-000, the same CTS part (12.59) | No |
| Mini toggle | **StewMac #1224** on-on-on DPDT, black; for chrome, **Allparts EP-0080-010** | 1 black; 2 chrome | 5.49 black; 17.14 chrome | The other seller's switch; Allparts EP-4180 round-bat on-on-on (12.84) | **Yes, in wave 1:** a gate part (`lid_toggle`), and chrome is out at StewMac |
| Side jack | **Allparts EP-0151** (Switchcraft 151) | 2 (only one US seller confirmed today) | 16.79 | Switchcraft 152 stereo barrel (not checked today); the #11 long-thread jack is a design change (OPEN-08) | No, but confirm a second seller |
| Ferrules ×4 | **StewMac #4184** recessed ferrules, chrome, pack of 12 | 1 (chrome) | 9.79 | Allparts AP-5260-010 recessed bushings, 4 (6.44) | **Yes, if the counterbores are machined** (OPEN-23): no maker publishes the flange size |
| Neck screws ×4 | **Allparts GS-3005-010**, #8 × 1-3/8" (34.9 mm), chrome | 2 (one seller for this length) | 6.44 for 4 | StewMac #4183 ferrule screws, 11/64" × 1-1/2" (38 mm), 0.39 each | No; the length waits on the measured ferrule |
| Fretboard (neck stage) | StewMac pre-slotted 25.5", 9-1/2" or compound | 2 (one seller) | 29.99–69.99 | none found in the US | Watch: one seller [F1] |
| Truss rod (neck stage) | StewMac Hot Rod Low-profile 18" #2652 | 2 (one seller) | 11.29 | not found today | No |
| Nut blank (neck stage) | Allparts bone nut blank BN-0297 or BN-2205 | 1–2 | 6.44–7.49 | StewMac bone or Tusq blanks [F1 snippet] | No |
| **Neck blank (neck stage)** | **None qualifies today** | **below 2** | — | — | **Yes: decide now** (open question 3) |
| Locking tuners (neck stage) | 6 in line: Hipshot Grip-Lock at StewMac; 3+3: Gotoh SG381-MGT 3×3 at Allparts | 2 (each read at one seller) | 96.99 / 77.69 | Grover 505 / 502 and Allparts Top Lock sets at Allparts | No |

**Below Tier 2:** only the **roasted, quartersawn maple neck blank**. StewMac's torrefied blanks are all "unavailable for purchase or backorder", and they are flatsawn and 23.81 mm thick, under D-062's 24 mm minimum [F4-13]. F1's "in stock" note for them was a snippet, and it's wrong today.

**Fragile:** the SD Vintage P90 neck pickup is out at StewMac and backordered at Sweetwater (estimated 22 Dec) [F4-2]. Chrome mini toggles are out at StewMac [F4-6]. Black Allparts ferrules are out [F4-9].

**F-spaced bridge P-90s really are buyable in the US (D-090):** Lollar (F-spaced bridge, 52.3 mm spread) and Fralin (an F-spaced hum-cancelling set, 50 mm neck and 52 mm bridge, quoted at 2–3 weeks). Both are maker-direct only, so Tier 2 at best [F4-3, F4-4].

## 3. Findings

### P-90 soapbar pair (gate part)

**Fit baseline.** The route is 87.3 × 36.5 mm (`pu_l_bridge` × `pu_w_bridge`), drawn as Lollar's 85.6 × 34.8 mm cover plus `pu_clr` 0.85 mm a side. At the bridge pickup the E-to-E string span is 52.7 mm (`string_span`). So each E sits this far outside the outer pole:
- a 49.2 mm pole spread: 1.75 mm;
- 50 mm: 1.35 mm (the figure D-090 accepted);
- 52 mm: 0.35 mm;
- 52.3 mm: 0.2 mm.

**F4-1. StewMac Modern Soapbar P-90: in stock, a matched RWRP pair, fits the route as drawn.** [read, WebFetch]
- **Stock:** all four variants (neck RWRP black #101578, cream #101574; bridge "Original" black #101577, cream #101575) are $77.99 each and "In stock, ready to ship!". The pair costs $155.98.
- **Fit:**
  - The cover is 84.5 × 35 mm, which leaves 1.4 mm at each end and 0.75 mm each side in the 87.3 × 36.5 route. It fits without a change. The side gap is 0.1 mm under `pu_clr`, which is harmless.
  - The pole spread is 50 mm on both pickups, so 1.35 mm per E at the bridge (D-090).
  - The height isn't published. Measure it for `pu_d` (gate).
- **Tone specs:** Alnico 5; neck "8K ohm range", bridge "8.7K ohm range".
- **RWRP:** the **neck** is RWRP. The parts list and OPEN-14 say "bridge RWRP". Either works, as long as one pickup of the pair is reversed against the other; the wording needs fixing (open question 2).
- **Tier 2:** it's StewMac's own brand, so StewMac is the only seller. It was also in stock when F1 read it earlier today.
- **Reviews:** 55 on the page. The automated read didn't return the rating or the review text, so I can't say where reviewers disagree. One search summary in F1 called the pair "mismatched"; StewMac's own page says it's a hum-cancelling pair [F1-8].

**F4-2. Seymour Duncan SP90-1 Vintage P90: the most sellers, but the neck pickup is out or backordered.**
- **Stock:**
  - **StewMac** [read, WebFetch]: neck #2390 "Email when available"; bridge #2391 "In stock, ready to ship!". $115 each. "Cannot ship outside the USA".
  - **Sweetwater**, neck SP901NBlk [read, browser pane, no human check]: $115, "Backordered - More On The Way! … Estimated December 22, 2026", with "Notify me when in stock". The page offers both the neck and bridge models.
  - **Guitar Center**, neck, black [read, WebFetch]: $115 and an "Add to Cart" button, but no stock text, so **unknown**.
- **Tier 2 today.** It is sold widely, but the neck pickup is in stock at none of the sellers read. Sweetwater's date is 9 days away. F1 also found the neck at "only 1–2 left" at two sellers [F1-7], so neck stock is thin and recurring.
- **Fit:**
  - StewMac gives 83.82 × 32.51 × 18.79 mm, "including baseplate", and a 1-15/16" (49.2 mm) pole spread, which puts each E 1.75 mm outside its pole.
  - In the drawn route that leaves a gap of about 1.7 mm at each end and 2.0 mm each side, which shows around the cover. If this brand is chosen, the route could shrink (P11) after checking SD's own dimension diagram, which I didn't read.
- **RWRP:** SD's page [read, WebFetch] says only to buy the set "so they're not out of phase". It doesn't say either pickup is RWRP, so a hum-cancelling middle position is **unknown**. My searches found RWRP only on other SD models (the Phat Cat neck, the Antiquity set) [snippet].
- **Reviews:** thin. Sweetwater has 3, StewMac 1, and GC 1 (5/5, about 16 years old).

**F4-3. Lollar P-90 Soapbar with the F-spaced bridge: buyable, but lead time and RWRP unknown.** [read, WebFetch and browser pane]
- **Price and stock:** $140 a pickup, whether neck, bridge or "F-Spaced Bridge"; the pair costs $280. Black or cream. There's an "Add to Cart" button, but no stock or lead-time text, so the lead time is **unknown**.
- **Tier 2 at best.** Lollar's own store is the only US seller I found. StewMac's Lollar is a different, StewMac-only model with a 49.2 mm spread (H1 §2). Thomann isn't a US seller.
- **Fit:**
  - The cover is 85.6 × 34.8 mm, exactly what the route is drawn for.
  - The F-spaced bridge spreads its poles 52.3 mm (0.2 mm per E), and its mounting screws 21.1 mm instead of 19.8 mm (H1 §2). Josh drills the screw pilots on arrival (D-051), so the routes don't change.
- **RWRP:** the page doesn't mention it. Ask Lollar when ordering.
- **History:** Josh dropped Lollar as the default in D-051 ("not married to the Lollars"), not for fit.

**F4-4. Fralin hum-cancelling P-90s: a buyable F-spaced set, made to order.** [read, browser pane; WebFetch got a 403]
- **The Alnico Rods model:**
  - $175–350, rated 5.00 from 84 ratings, "Estimated Lead Time: 2-3 Weeks".
  - Spacing options: "F-Spaced Set - 50mm Neck / 52mm Bridge", "Standard - 50mm", "Fender Bridge Spaced Single - 52mm".
  - The 52 mm option is "Black & Cream Soapbar only".
- **The steel-pole Hum-Cancelling P90:** $175 a pickup, rated 4.95 from 303 ratings. It appeared as a pairing card only; I didn't read its spacing options.
- **Fralin's regular P90:** Gibson spacing only [snippet].
- **Tier 2:** maker-direct, made to order. A 2–3 week lead sits at the edge of Tier 1's "about 2 weeks".
- **Fit:** 0.35 mm per E at the bridge. I didn't read the cover size or the height (the "See dimensions" tab didn't load as text). A hum-cancelling P-90 may be taller than a single coil, so check `pu_d` against Fralin's drawing before choosing.
- **What reviewers and the maker disagree on:** Fralin itself says the Alnico Rods model is "not a traditional P-90" and sounds "brighter, more Fender-like". So that's a change of voice, not just hum cancelling. It needs no RWRP, because each pickup cancels hum on its own.

**F4-5. Other wide-spaced P-90s found:**
- a Reverb listing of an unbranded set with a 52 mm bridge (Tier 4);
- the Dragonfire "H90", which is humbucker-sized and doesn't fit a soapbar route;
- Bare Knuckle (UK) [snippet].

None is a Tier 1–2 soapbar.

### Pots

**F4-6 (pots). CTS 500 kΩ long-bushing pots: Tier 1.**
- **StewMac #0117**, "Long split shaft, 500K-ohm (CTS #450S 3486)" [read, WebFetch]:
  - $10.89, "In stock, ready to ship!"; 329 reviews (no rating returned);
  - 3/8-32 thread, thread height 3/4" (19.05 mm);
  - split shaft for 24-spline knobs.
  - The read didn't return the word "audio". Confirm the taper on the variant when ordering (D-052).
- **Allparts EP-0686-000**, "CTS 500K Long Split Shaft Audio Potentiometer" [read, browser pane plus `.js`]: $12.59, page "In stock", `available: true`. It has been listed on the store since January 2019.
- **History:** the CTS 450-series long bushing is a long-running catalogue part, at two major US sellers. That's Tier 1.
- **Backup:** each seller is the other's backup. Both sell the same CTS part, so the lid geometry doesn't change.

### Mini toggle

**F4-7. 3-way mini toggle, on-on-on DPDT: Tier 1 in black; chrome only at Allparts today.**
- **StewMac** [read, WebFetch]:
  - on-on-on chrome #1223 "Email when available"; on-on-on black #1224 "In stock, ready to ship!"; $5.49 each;
  - 1/4" (6.35 mm) hole, thread height 8.8 mm, cavity depth 14.28 mm;
  - two hex nuts and washers included; no maker and no lug map given; 60 reviews (no rating returned).
- **Allparts EP-0080**, "On-On-On mini switch, DPDT, flat bat, with mounting hardware" [read, browser pane, `.js`]: chrome -010 $17.14, black -003 $20.34 and gold -002 $21.39, all `available: true`. The black 15-pack is out.
- **Allparts EP-4180** on-on-on round-bat mini: $12.84, available [read, store search JSON].
- **Fit:** the 1/4" bushing matches `toggle_hole_d` 6.5 mm, `lid_toggle` and the Ø18 relief. Both are flat or round bats, so **no toggle tip is needed** (the parts list's "Toggle tip" row can go).
- **Risk that doesn't depend on the seller:** on-on-on minis come in two internal types, and neither seller publishes a lug map. Identify the type with a multimeter before wiring [E6 §1 #2]. SD's warning about minis "popping" still stands (C-1).
- **Tier:** black is Tier 1 (two major sellers in stock). Chrome is Tier 2 today (Allparts only). The finish defaults to chrome (D-091).

### Side jack

**F4-8. Barrel side jack, Switchcraft 151: Tier 2 today (one US seller confirmed).**
- **Allparts EP-0151-000**, "Switchcraft® 151 Mono Long Threaded Jack" [read, browser pane plus `.js`]: $16.79, page "In stock", `available: true`. Listed since January 2019.
- **No second seller confirmed:**
  - Amplified Parts doesn't seem to list the 151. A site-limited search found only the Switchcraft 152B stereo deep-panel jack, the 11 long-bushing and the 12A [snippet].
  - Mouser timed out to an automated read and returned 403 in the browser pane: blocked.
  - Music & Arts (EP-0151, $16.99) is a snippet from F1 only.
- **Backup:**
  - the Switchcraft 152 stereo version in the same barrel (no stock read today);
  - or the #11 long-thread jack, which is OPEN-08's option 2 and a design change (a counterbore and cup).
- **Fit:** `jack_bore_d` 12 mm for the barrel. Measure the jack bought (C2 §2.5).

### Ferrules and neck screws (OPEN-23)

**F4-9. Recessed ferrules: Tier 1 in chrome. Neither maker publishes the flange size.**
- **StewMac #4184**, Neck Mounting Ferrules, pack of 12 [read, WebFetch]:
  - chrome $9.79, black #4184-B $10.79, gold #4184-G $11.29, all "In stock, ready to ship!"; 22 reviews.
  - "5/8"-diameter counterbored holes required"; the recess is "3/16" standard" (4.76 mm), "may vary".
  - Use a 5/8" bit if the hole is drilled before finishing, or a 15 mm bit for an unfinished recess.
  - The flange diameter and thickness aren't given.
- **Allparts AP-5260**, "Recessed neck screw bushings (4 pcs.)" [read, browser pane, `.js`]: chrome -010 $6.44 available; gold -002 $8.54 available; **black -003 out**. No dimensions given.
- **Not a candidate:** the Göldo NP225 bushings at Allparts ($21.99 for 6, available) are 22 mm across, 3.6 mm tall, with a flat underside made for surface mounting. They aren't recessed, so they don't meet D-067.
- **Fit:** StewMac's 15–16 mm counterbore agrees with Koch's 15–16 mm (`ferrule_cb_d`). The recess depth (about 4.8 mm) is a little deeper than `ferrule_seat`'s 4 mm start value. Measure the part, then update `ferrule_seat` and `ferrule_cb_depth` (P17).
- **Buy early, if the counterbores are machined** (OPEN-23): neither seller gives the flange size, so it has to be measured first.

**F4-10. Neck screws: one length fits `neck_screw_len`.**
- **Allparts GS-3005**, "Short neck plate screws (4 pcs.), phillips head, #8 x 1-3/8"" (34.9 mm) [read, `.js`]: chrome -010 $6.44, black -003 $7.49 and gold -002 $8.54, all available. The 50-pack is out.
- **StewMac #4183**, Neck Mounting Ferrule Screws, 11/64" × 1-1/2" (4.2 × 38 mm), Phillips oval head [read, WebFetch]: $0.39 each in chrome, black and gold, all "In stock, ready to ship!". StewMac pairs them with its #4184 ferrules.
- **Allparts GS-0005:** #8 × 1-3/4" (44.5 mm), available [read]. Too long for this guitar.
- **Fit:**
  - `neck_screw_len` is 32–35 mm, from E6 §1 #4 (the tip at least 3 mm short of the fretboard glue line).
  - GS-3005 (34.9 mm) fits that window. StewMac's 38 mm screws do only if the heel and the ferrule seat add up.
  - The head shape matters in a ferrule cup. StewMac's are oval heads; Allparts doesn't say what GS-3005's head is.
  - Final choice after the ferrule is measured.

### Neck-stage parts (feasibility only)

**F4-11. Fretboard: feasible, Tier 2.**
- F1 read StewMac's pre-slotted 25.5" boards earlier today: every wood in stock for both the 9-1/2" and the compound (10"–14-1/2") radius, $29.99–69.99 [F1 read, F1-14]. A 12" radius listing also exists [snippet].
- No second US seller found: Allparts' store search shows no pre-slotted board [read, store search JSON], and a search for one at LMI (Luthiers Mercantile International) returned nothing.
- It stays one seller. **Watch.**

**F4-12. Two-way truss rod: feasible, Tier 2.**
- StewMac Hot Rod Low-profile 18" #2652, $11.29, in stock [F1 read, F1-16]. It's StewMac's own product.
- Allparts' search showed no two-way guitar rod. The Göldo "MM Style" 465 mm rod there is available, but its type wasn't read.

**F4-13. Roasted maple neck blank: no Tier 1–2 option today.**
- StewMac torrefied maple neck blanks, Plain #5140 $88.99, AAA #5141 $133.49, AAAA #5142 $207.49 [read, WebFetch]:
  - **all** "Sorry, this item is unavailable for purchase or backorder at this time" ("Email when available");
  - **flatsawn**;
  - 15/16" × 4" × 30" (23.81 × 101.6 × 762 mm).
- So even when they're back in stock they miss D-062 twice: they aren't quartersawn, and they're 0.2 mm under the 24 mm minimum thickness.
- **Other finds:**
  - roasted and quartersawn blanks on eBay [snippet]: Tier 4;
  - a Reverb maker who roasts blanks to order [snippet]: Tier 3;
  - unroasted, quartersawn hard maple at Exotic Wood Zone, "In stock – 30 items" [snippet, unknown].
- LMI and other wood dealers weren't checked (budget).
- **This is the one part that fell below Tier 2** (open question 3).

**F4-14. Nut blank: feasible, Tier 1–2.**
- Allparts [read, store search JSON]: Bone Nut Blank BN-0297 $7.49 available; Radiused Bone Nut Blank for Fender BN-2205 $6.44 available. Two of the unbleached vintage-style blanks are out.
- StewMac sells bone and Tusq blanks too [F1 snippet].

**F4-15. Locking tuners: feasible in both layouts.**
- **Six in line:**
  - StewMac Hipshot Grip-Lock open gear [read, WebFetch]: chrome regular 4202-C and chrome staggered 4202-CS $96.99, black staggered 4203-BS $105.99, all "In stock, ready to ship!". They fit 10 mm (13/32") holes.
  - Allparts [read, store search JSON]: Grover 505 6-in-line locking $163 and Allparts Top Lock 6-in-line sets $86.39–91.79 available. The **Gotoh SG381-MGT 6-in-line is out**.
- **3+3:** Allparts [read, store search JSON] has these available:
  - Gotoh SG381-MGT 3×3, $77.69;
  - Gotoh SG360-MGT 3×3, $94.49;
  - Gotoh 510 MGT Delta 3×3, $125.99;
  - Grover 502 3×3, $158.00.
  StewMac's Hipshot 3+3 wasn't re-read (F1's snippet said out).
- **Tier 2** (each model read at one seller). Full P35 when the headstock is designed.

### Commodities (spec only, no stock checks)

**F4-16. Specs to buy to:**
- **Strings:** 10–46 nickel-wound, the gauge assumed in OPEN-19. Use the same gauge from setup onward: the VS-100N's spring balance is set to it.
- **Fret wire:** stainless jumbo with a tang for a 0.023" (0.58 mm) slot, to match StewMac's boards. StewMac **#0150-S** (not #0150, which is nickel-silver) × 3 at 2 ft, or Jescar FW57110-S [F1-15].
- **Wire:**
  - the pickups' own braided leads;
  - single-conductor shielded wire from the volume pot to the jack;
  - 22 AWG (American wire gauge) push-back or PTFE (polytetrafluoroethylene) hook-up wire for the rest.
- **Solder:** rosin-core 60/40 or 63/37 tin-lead, about 0.8 mm (0.031"). Lead-free works but flows less easily.
- **Strap locks:** Schaller S-Lock (D-057). Buy the locks and the strap buttons together, from the same generation: Schaller's new lock with the patented thread, sold since December 2025, wants its matching parts [F1-18].

## 4. Playbook text, ready to paste

### For `projects/offset-fly/parts/parts-list.md`

Replace these rows in "Body and hardware":

```markdown
| Pickups (×2) | P-90 soapbars, brand open [D-051]. P35 options (F4, 13 Dec): **StewMac Modern Soapbar pair**, RWRP neck #101578 + original bridge #101577, 84.5 × 35 mm, 50 mm spread, Tier 2, $155.98 (recommended); SD SP90-1n/b, Tier 2, neck backordered, $230; Lollar with the F-spaced bridge (52.3 mm), Tier 2, lead time unknown, $280; Fralin hum-cancelling F-spaced set (50/52 mm), Tier 2, 2–3 weeks, $350. **One** of the pair RWRP (OPEN-14) | to choose (OPEN-14) | Lollar diagram (H1 §2); StewMac Modern and SD listings (F4-1, F4-2) | **gate** | | 0.13–0.23 kg each / |
| Pots (×2) | CTS 500 kΩ audio taper, long ¾" split-shaft bushing: StewMac #0117 (CTS 450S 3486), Tier 1; backup Allparts EP-0686-000 [D-052, F4-6] | chosen | CTS 450G data sheet (H1 §5) | **gate** | | |
| Selector | 3-way mini toggle, on-on-on DPDT [D-055] (check C-1): StewMac #1224 (black) or Allparts EP-0080-010 (chrome); Tier 1 black, Tier 2 chrome. Identify the internal type with a meter before wiring [F4-7] | to choose (finish) | no maker sheet; StewMac specs (F4-7) | **gate** | | |
| Toggle tip | Not needed: both candidates have a fixed flat or round bat [F4-7] | not needed | — | — | | — |
| Output jack | Side jack, type open (OPEN-08): Allparts EP-0151 (Switchcraft 151 barrel), Tier 2 (one US seller confirmed 13 Dec); backup Switchcraft 152 stereo barrel; the #11 long-thread is a design change [F4-8] | to choose | Switchcraft 151 sheet (C2 §2.5); #11 drawing and spec sheet (H1 §4) | — | | 16.5 g (151) / |
```

Replace these rows in "Neck":

```markdown
| Neck blank | Quartersawn roasted maple, at least 24 × 100 × 760 mm [D-062]. **No Tier 1–2 source on 13 Dec:** StewMac torrefied #5140–5142 are out, flatsawn and 23.81 mm thick [F4-13] | to choose (open: Josh) | E4 §P1.4 | — | | |
| Fretboard | StewMac pre-slotted 25.5" Fender-style [D-061], Tier 2 (one seller; in stock 13 Dec [F1-14]); wood and radius open (OPEN-05) | to choose | StewMac listing (B3·19–21) | **gate** (the nut position the stud line is measured from) | | in the 0.59 kg neck / |
| Tuners (×6) | Locking [D-065]; layout open (OPEN-05). Feasible both ways (F4-15): six in line, Hipshot Grip-Lock at StewMac; 3+3, Gotoh SG381-MGT 3×3 at Allparts | to choose | maker's drawing when chosen | — | | 0.22 kg set / |
| Nut | Bone or Tusq; pre-slotted or blank (OPEN-05). Allparts BN-0297 or BN-2205 in stock [F4-14] | to choose | — | — | | — |
| Neck screws (×4) | `neck_screw_len` 32–35 mm: Allparts GS-3005, #8 × 1-3/8" (34.9 mm); alternative StewMac #4183, 11/64" × 1-1/2" (38 mm) oval head [F4-10] | to choose | — | — | | in 0.08 kg / |
| Ferrules (×4) | Recessed [D-067]: StewMac #4184 (12-pack; 5/8" counterbore, 3/16" recess), Tier 1 chrome; backup Allparts AP-5260 (black out) (OPEN-23) [F4-9] | to choose | StewMac listing (F4-9); Koch p.23 | — | | |
```

Under "Stock risk", add:

```markdown
- **Buy early (F4, 13 Dec):** the P-90 pair once chosen (the SD neck is backordered; StewMac's Modern pair is in stock); the mini toggle in wave 1 (a gate part; chrome is out at StewMac); the ferrules if the counterbores are machined (OPEN-23).
- **Below Tier 2: the roasted, quartersawn neck blank.** No US seller has one that meets D-062; F1's "in stock" was a snippet [F4-13]. Josh decides (relax roasted or quartersawn, or OK a Tier 3–4 seller).
```

Append to "Stock checks":

```markdown
| 2026-12-13 | StewMac Modern Soapbar P-90, neck RWRP #101578 / #101574, bridge #101577 / #101575 | StewMac | all four "In stock, ready to ship!" | $77.99 each | WebFetch |
| 2026-12-13 | SD SP90-1 Vintage P90, neck #2390 / bridge #2391 | StewMac | neck "Email when available"; bridge "In stock, ready to ship!" | $115 each | WebFetch |
| 2026-12-13 | SD SP90-1n, black (SP901NBlk) | Sweetwater | "Backordered - More On The Way!", estimated 22 Dec 2026 | $115 | Browser pane (no human check) |
| 2026-12-13 | SD SP90-1n, black | Guitar Center | "Add to Cart", no stock text: unknown | $115 | WebFetch |
| 2026-12-13 | Lollar P-90 Soapbar (neck, bridge, F-spaced bridge) | Lollar (maker) | "Add to Cart"; no stock or lead text: unknown | $140 each | WebFetch + browser pane |
| 2026-12-13 | Fralin Hum-Cancelling P-90 with Alnico Rods, F-spaced set option | Fralin (maker) | "Estimated Lead Time: 2-3 Weeks" | $175–350 | Browser pane (WebFetch 403) |
| 2026-12-13 | CTS 500K long split shaft, #0117 (450S 3486) | StewMac | "In stock, ready to ship!" | $10.89 | WebFetch |
| 2026-12-13 | CTS 500K long split shaft audio, EP-0686-000 | Allparts | "In stock"; `available: true` | $12.59 | Browser pane + `.js` |
| 2026-12-13 | Mini toggle on-on-on, chrome #1223 / black #1224 | StewMac | chrome "Email when available"; black "In stock, ready to ship!" | $5.49 | WebFetch |
| 2026-12-13 | On-On-On mini switch EP-0080 (chrome -010, black -003, gold -002) | Allparts | all `available: true` | $17.14 / 20.34 / 21.39 | Browser pane + `.js` |
| 2026-12-13 | Switchcraft 151, EP-0151-000 | Allparts | "In stock"; `available: true` | $16.79 | Browser pane + `.js` |
| 2026-12-13 | Switchcraft 151 | Mouser | blocked (timeout, then 403): unknown | — | WebFetch, browser pane |
| 2026-12-13 | Switchcraft 151 | Amplified Parts | not listed (site search 404; domain search found no 151) | — | Browser pane, web search |
| 2026-12-13 | Neck Mounting Ferrules, #4184 (chrome, -B, -G) | StewMac | all "In stock, ready to ship!" | $9.79 / 10.79 / 11.29 per 12 | WebFetch |
| 2026-12-13 | Recessed neck screw bushings, AP-5260 | Allparts | chrome and gold available; black out | $6.44 / 8.54 per 4 | Browser pane + `.js` |
| 2026-12-13 | Ferrule screws #4183, 11/64" × 1-1/2" | StewMac | all finishes "In stock, ready to ship!" | $0.39 each | WebFetch |
| 2026-12-13 | Short neck plate screws GS-3005, #8 × 1-3/8" | Allparts | chrome, black, gold available; 50-pack out | $6.44 per 4 (chrome) | Browser pane + `.js` |
| 2026-12-13 | Torrefied maple neck blanks #5140 / #5141 / #5142 | StewMac | all "unavailable for purchase or backorder"; flatsawn; 23.81 × 101.6 × 762 mm | $88.99 / 133.49 / 207.49 | WebFetch |
| 2026-12-13 | Hipshot Grip-Lock open gear 6-in-line, 4202-C / 4202-CS / 4203-BS | StewMac | all "In stock, ready to ship!" | $96.99 / 96.99 / 105.99 | WebFetch |
| 2026-12-13 | Locking tuners (Gotoh SG381-MGT 3×3 and 6-in-line; Grover 502 / 505; Top Lock) and bone nut blanks | Allparts | SG381-MGT 3×3 available, 6-in-line out; Grover and Top Lock available; BN-0297 and BN-2205 available | see F4-14, F4-15 | Browser pane, store search JSON |
```

### For `plugins/fusion-luthier/playbooks/sourcing-sites.md`

Replace or extend these rows in the US table ("Access is as observed…" stays):

```markdown
| StewMac (stewmac.com) | Luthier supplier, major | Automated read (WebFetch) returns the variant stock text on product pages too (13 Dec 2026, 8 pages); it doesn't return review ratings or dates | "In stock, ready to ship!", "Email when available", "unavailable for purchase or backorder" | Also publishes routing templates and drawings |
| Sweetwater (sweetwater.com) | Retailer, major | **Blocked** (403) to automated reads. The browser pane read a product page with no human check on 13 Dec 2026; the "Press & Hold" check may still appear | "In Stock!"; "Backordered - More On The Way!" with "Estimated <date>" (out, dated) | Search snippets aren't evidence [F2-19] |
| Amplified Parts | Parts retailer | **Blocked** (403); the browser works. `/search?keywords=` returns 404: find product URLs with a web search limited to the domain | "In Stock" for the selected variant; "will be placed on backorder" | Didn't list the Switchcraft 151 (13 Dec 2026) |
| Allparts (allparts.com) | Parts distributor, major | Rate-limited (429); the browser works. In the pane, `fetch('/products/<handle>.js')` and `/search/suggest.json` give `available` per variant | Page "In stock" / "Add to cart" | `created_at` shows when the item was listed on this store (many say Jan 2019, the store's migration date): a floor, not the product's age |
| Guitar Center / Musician's Friend | Retailer, major | Automated read works (13 Dec 2026) | The page may show "Add to Cart" with **no** stock text: treat that as unknown | Same parent company, so they count as one seller |
| Mouser (mouser.com) | Electronics distributor | **Blocked:** automated read times out; the browser pane gets 403 | | Owner check needed. Stocks Switchcraft parts |
| Lollar (lollarguitars.com) | Maker store | Automated read works | No stock or lead-time text; "Add to Cart" only | Lead time unknown: ask Lollar. Maker-only, so Tier 2 at best |
| Fralin (fralinpickups.com) | Maker store | 403 to automated reads; the browser works | "Estimated Lead Time: N Weeks" (made to order) | `/product/p-90/` redirects to the humbucker-cover model; the soapbar is `/product/p90/` |
| Seymour Duncan (seymourduncan.com) | Maker site | Automated read works on `/pickup/<model>`; `/single-product/<name>` can land on the home page | No stock signal | Gives specs; buy at dealers |
| Exotic Wood Zone (exoticwoodzone.com) | Wood dealer | Untested | "In stock - N items available" (snippet) | Quartersawn hard maple neck blanks; no roasted ones seen |
```

Add to "Reading US stock signals", in the signal table:

```markdown
| "Backordered - More On The Way! … Estimated <date>" (Sweetwater) | Out, with a date. Within about 2 weeks it can still meet Tier 1's shipping test; treat repeat backorders as fragile |
| "Estimated Lead Time: N Weeks" (maker stores such as Fralin) | Made to order: a lead time, not stock |
| "Add to Cart" with no stock text (Guitar Center, Lollar) | Unknown. The button isn't a stock signal |
```

## 5. Open questions for Josh

1. **Pickup brand (OPEN-14, D-090).** This fixes the route fit and the depth. The choices:
   - **StewMac Modern pair:** in stock now, an RWRP pair, fits the route as drawn, $156. Standard 50 mm spread, so 1.35 mm per E (D-090 accepts it). I recommend it on sourcing and fit, not on price.
   - **Lollar with the F-spaced bridge:** 0.2 mm per E, and its cover is the one the route is drawn for. $280; lead time and RWRP unknown.
   - **Fralin hum-cancelling F-spaced set:** quiet in every position, 0.35 mm per E. $350, 2–3 weeks; a brighter, non-traditional voice; height unknown.
   - **SD Vintage P90:** sold widely, but the neck is backordered. $230. RWRP isn't stated, and the smaller footprint leaves a gap in the route.
2. **The RWRP wording.** The parts list and OPEN-14 say "bridge RWRP". The StewMac pair makes the **neck** RWRP. Either gives a hum-cancelling middle position, provided one pickup is reversed against the other. Change it to "one of the pair RWRP (StewMac: the neck)"?
3. **The neck blank is below Tier 2.** StewMac's roasted blanks are out, flatsawn and 23.81 mm thick. Choose one:
   - relax "quartersawn", and D-062's 24 mm minimum, and wait for StewMac's restock;
   - relax "roasted" (quartersawn hard maple exists at a wood dealer; snippet only);
   - OK a Tier 3–4 source (a maker who roasts blanks to order, or an eBay seller);
   - or have the next run check LMI and other wood dealers in the browser pane.
4. **The toggle finish.** Chrome (the default in D-091) is in stock only at Allparts ($17.14). Black is in stock at both StewMac ($5.49) and Allparts.
5. **The jack's second seller.** Only Allparts is confirmed. Could you check Mouser (it blocks me) or Music & Arts for the Switchcraft 151? That would make it Tier 1.
6. **Neck screws.** GS-3005 (34.9 mm) fits `neck_screw_len`, but its head shape isn't given. StewMac's oval-head screws are made for its ferrules but are 38 mm long. Pick after the ferrule is measured.
7. **Spec sheets weren't downloaded.** Downloading needs your OK. If you say yes, the next run saves these to `research/downloads/F4/`:
   - the Switchcraft 151 sheet;
   - SD's Vintage P90 dimension diagram;
   - Fralin's hum-cancelling P-90 dimensions;
   - StewMac's Modern Soapbar page.
8. **Housekeeping for the caller.**
   - `research/README.md` needs its F4 line.
   - The parts-list and sourcing-sites edits above are not applied.
   - F1-21's neck-blank "in stock" should carry a pointer to F4-13.

## 6. Sources

All were checked on 13 Dec 2026.

**Pickups**

1. StewMac, Modern Soapbar P-90. https://www.stewmac.com/electronics/pickups/shop-all-our-pickups/electric-guitar-pickups/stewmac-modern-soapbar-p-90-pickups/ [read, WebFetch]
2. StewMac, Seymour Duncan Vintage P90 Soapbar. https://www.stewmac.com/electronics/pickups/shop-all-our-pickups/electric-guitar-pickups/seymour-duncan-vintage-p90-soapbar-pickup/ [read, WebFetch]
3. Sweetwater, SP90-1n black. https://www.sweetwater.com/store/detail/SP901NBlk--seymour-duncan-sp90-1n-vintage-p90-soapbar-pickup-neck [read, browser pane]
4. Guitar Center, SP90-1N black. https://www.guitarcenter.com/Seymour-Duncan/SP90-1N-Pickup-Black-1274034493527.gc [read, WebFetch]
5. Seymour Duncan, Vintage P90. https://www.seymourduncan.com/pickup/vintage-p90-neck [read, WebFetch]
6. Lollar, P-90 Soapbar. https://www.lollarguitars.com/lollar-p-90-pickups/p-90-soapbar [read, WebFetch and browser pane]
7. Fralin, Hum-Cancelling P-90 with Alnico Rods. https://www.fralinpickups.com/product/hum-cancelling-p-90-alnico-rods/ [read, browser pane; WebFetch 403]
8. Fralin, P90 (Gibson spacing only). https://www.fralinpickups.com/product/p90/ [snippet]
9. Search, F-spaced soapbars (Reverb unbranded 52 mm set, Dragonfire H90). https://reverb.com/item/95860761-p90-soapbar-pickup-bridge-and-neck-single-coil-pickups-set-for-electric-guitar-parts-replacement-cream [snippet]

**Controls, jack, neck hardware**

10. StewMac, CTS control pots. https://www.stewmac.com/electronics/components-and-parts/cts-control-pots [read, WebFetch]
11. Allparts, EP-0686. https://www.allparts.com/products/ep-0686-cts-500k-long-split-shaft-audio-pot [read, browser pane + `.js`]
12. StewMac, Mini Toggle Switches, DPDT. https://www.stewmac.com/electronics/amps/mini-toggle-switches-dpdt [read, WebFetch]
13. Allparts, EP-0080 On-On-On Mini Switch. https://www.allparts.com/products/ep-0080-on-on-on-mini-switch [read, `.js`]; EP-4180 round bat [read, store search JSON]
14. Allparts, EP-0151 Switchcraft 151. https://www.allparts.com/products/ep-0151-switchcraft-151-mono-long-threaded-jack [read, browser pane + `.js`]
15. Mouser, Switchcraft 151. https://www.mouser.com/ProductDetail/Switchcraft/151 [blocked: timeout, then 403]
16. Amplified Parts, site search (404) and jacks listing. https://www.amplifiedparts.com/products/jacks-plugs?filters=2341a2452 [snippet]
17. StewMac, Neck Mounting Ferrules. https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-bass-parts/neck-mounting-ferrules [read, WebFetch]
18. StewMac, Neck Mounting Ferrule Screws. https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-guitar-parts/neck-mounting-ferrule-screws [read, WebFetch]
19. Allparts, AP-5260 neck screw bushings; Göldo NP225 bushings; GS-3005 and GS-0005 screws. https://www.allparts.com/products/ap-5260-neck-screw-bushings, https://www.allparts.com/products/goldo-bushings-for-standard-neck-screws, https://www.allparts.com/products/gs-3005-short-neck-plate-screws, https://www.allparts.com/products/gs-0005-neckplate-screws [read, `.js`]

**Neck stage**

20. StewMac, torrefied maple neck blanks. https://www.stewmac.com/tonewoods/wood-parts/torrefied-maple-electric-guitar-neck-blanks [read, WebFetch]
21. Search, roasted quartersawn neck blanks (eBay, Reverb, Exotic Wood Zone). https://exoticwoodzone.com/products/hard-maple-guitar-neck-blanks [snippet]
22. StewMac, Hipshot Grip-Lock open gear 6-in-line. https://www.stewmac.com/parts-and-hardware/tuning-machines/solid-peghead-guitar-tuning-machines/hipshot-grip-lock-open-gear-6-in-line-tuner-upgrade-kit/ [read, WebFetch]
23. Allparts store search: locking tuners (6 in line, 3×3), bone nut blanks, truss rods, slotted fingerboards. https://www.allparts.com/search/suggest.json [read, store search JSON in the browser pane]
24. StewMac, slotted fingerboards, 9-1/2" and compound; Hot Rod Low-profile. [F1 read, F1 sources 45, 46, 50]; 12" radius listing https://www.stewmac.com/tonewoods/wood-parts/slotted-fingerboard-for-fender-guitar [snippet]
