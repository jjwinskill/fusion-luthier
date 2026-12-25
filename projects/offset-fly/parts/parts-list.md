# Parts list

Every part the guitar needs: the chosen model, its status, where its numbers come from, what to measure when it arrives, and its weight. **Nothing is bought yet (13 Dec 2026).**

**The parts gate** [D-022]: before the cut files go to the shop, measure the parts that set irreversible cuts (marked **gate**) and update `<project>/design/parameters.md` through P17 (`playbooks/parts.md`). If a gate part can't arrive in time, cut on the safe side (P17's gate table): the trem routes with full dive clearance, the toggle relief, and the jack and channels by hand afterwards. The pocket depth is OPEN-01, deferred until the rebuild models the pocket.

**What to measure** on each part is in one place: the measure list in `playbooks/parts.md` (P17). The **Gate** column says whether the part sets an irreversible cut.

**Status values:** `to choose` (model open), `chosen` (not bought), `ordered`, `in hand`, `measured`. **Measured** and **Weighed** stay empty until a part is in hand; enter the value, the date and the tool (calipers, scale).

Drawings and data sheets go in `<project>/parts/drawings/` when downloaded. Sources are in `research/H1-gotoh-p90-controls.md` (H1) unless noted.

## Body and hardware

| Part | Chosen model | Status | Drawing / data source | Gate | Measured | Weight: estimate / weighed |
|---|---|---|---|---|---|---|
| Body blank | Two-piece alder, 8/4, `blank_stock` [D-035] | chosen (OPEN-10: Josh floated maple) | — | **gate** | | about 3.7 kg as bought / |
| Bridge | **Wilkinson/Gotoh VS-100N**, chrome, 41 × 63 mm block [D-093]; backup Gotoh 510TS-FE1 with the 42 mm block | chosen, Tier 1 | Gotoh VS100N drawing (`research/downloads/F2/`), StewMac template #2270 | **gate** | | |
| Vibrato springs and claw | Supplied with the bridge | chosen | — | — | | in the bridge weight / |
| Pickups (×2) | **StewMac Modern Soapbar P-90 pair**: RWRP neck #101578 and original bridge #101577, 84.5 × 35 mm, 50 mm spread, Tier 2, $155.98 [D-094, F4-1]; backup Seymour Duncan SP90-1 (Tier 2). Cover colour open (OPEN-14) | chosen | Lollar diagram (H1 §2); StewMac Modern and SD listings (F4-1, F4-2) | **gate** | | 0.13–0.23 kg each / |
| Pickup mounting screws and springs | Supplied with the pickups | to choose | — | — | | — |
| Pots (×2) | CTS 500 kΩ audio taper, long ¾" split-shaft bushing: StewMac #0117 (CTS 450S 3486), Tier 1; backup Allparts EP-0686-000 [D-052, F4-6] | chosen | CTS 450G data sheet (H1 §5) | **gate** | | |
| Tone capacitor | 0.022 µF [D-052] | chosen | — | — | | — |
| Selector | **3-way mini toggle, on-on-on DPDT** [D-055, D-100]: Allparts EP-0080-010 (chrome, Tier 2, D-091) or StewMac #1224 (black, Tier 1; chrome #1223 out). Identify the internal type with a meter before wiring [F4-7]. **Fallback, routed for (D-100):** Switchcraft short straight 3-way, StewMac #1242 chrome or Allparts EP-4066-000, Tier 1; buy only if the mini fails at the mock-up. Drawing: Switchcraft 12120X rev B (`research/downloads/selector/`, not tracked) | chosen | no maker sheet for the mini; StewMac specs (F4-7); Switchcraft 12120X drawing | **gate** | | |
| Toggle tip | Not needed: both candidates have a fixed flat or round bat [F4-7] | not needed | — | — | | — |
| Output jack | Side jack, type open (OPEN-08): Allparts EP-0151 (Switchcraft 151 barrel), Tier 2 (one US seller confirmed 13 Dec); backup Switchcraft 152 stereo barrel; the #11 long-thread is a design change [F4-8] | to choose | Switchcraft 151 sheet (C2 §2.5); #11 drawing and spec sheet (H1 §4) | — | | 16.5 g (151) / |
| Knobs (×2) | Not chosen | to choose | H1 §6 (sizes) | — | | |
| Strap locks | Schaller S-Lock [D-057]; screw size S, M or L | chosen | Schaller size sheet (H1 §7) | — | | |
| Control cavity cover | CNC-cut [D-058] or 3D printed, curved if needed [D-131]; material open (OPEN-06) | to choose | — | — | | in 0.15 kg electronics and cover / |
| Spring cavity cover | Separate, or one Fly-style cover over both (OPEN-06) | to choose | StewMac cover 86 × 138 mm (H1 §1) | — | | |
| Cover screws | #4 (2.8 mm) | to choose | — | — | | — |
| Shielding | Copper foil tape, conductive adhesive | to choose | C2 §2.4 | — | | — |
| Wire | Pickups' own braided leads; shielded wire from volume to jack; hook-up wire [E6 §1 #5] | to choose | — | — | | — |
| Strings | 10–46 assumed (OPEN-19) | to choose | — | — | | in 0.08 kg strings and screws / |

## Neck

| Part | Chosen model | Status | Drawing / data source | Gate | Measured | Weight: estimate / weighed |
|---|---|---|---|---|---|---|
| Neck blank | Quartersawn roasted maple, at least 24 × 100 × 760 mm [D-062]. **No Tier 1–2 source on 13 Dec:** StewMac torrefied #5140–5142 are out, flatsawn and 23.81 mm thick [F4-13] | to choose (open: Josh) | E4 §P1.4 | — | | |
| Fretboard | StewMac pre-slotted 25.5" Fender-style [D-061], Tier 2 (one seller; in stock 13 Dec [F1-14]); wood and radius open (OPEN-05) | to choose | StewMac listing (B3·19–21) | **gate** (the nut position the stud line is measured from) | | in the 0.59 kg neck / |
| Truss rod | Two-way, adjusted at the headstock [D-064]; model open: StewMac Hot Rod Low-profile 18" #2652, or a 6 × 9 mm rod (OPEN-05) | to choose | StewMac channel table (E4 §2.2) | — | | |
| Frets | Jumbo stainless, `fret_w` × `fret_h` crown (StewMac Wide/highest stainless #0150-S, 3 × 2 ft; #0150 is nickel-silver [F1-15]) [D-063] | chosen | B3 §4.4, E4 §P1.4 | — | | |
| Tuners (×6) | Locking [D-065]; layout open (OPEN-05). Feasible both ways (F4-15): six in line, Hipshot Grip-Lock at StewMac; 3+3, Gotoh SG381-MGT 3×3 at Allparts | to choose | maker's drawing when chosen | — | | 0.22 kg set / |
| Nut | Bone or Tusq; pre-slotted or blank (OPEN-05). Allparts BN-0297 or BN-2205 in stock [F4-14] | to choose | — | — | | — |
| Neck screws (×4) | `neck_screw_len` 32–35 mm: Allparts GS-3005, #8 × 1-3/8" (34.9 mm); alternative StewMac #4183, 11/64" × 1-1/2" (38 mm) oval head [F4-10] | to choose | — | — | | in 0.08 kg / |
| Ferrules (×4) | Recessed [D-067]: StewMac #4184 (12-pack; 5/8" counterbore, 3/16" recess), Tier 1 chrome; backup Allparts AP-5260 (black out) (OPEN-23) [F4-9] | to choose | StewMac listing (F4-9); Koch p.23 | — | | |
| Side dots | Rod, same diameter as the drill bit | to choose | E4 §P1.4 | — | | — |

## Totals

| | Estimate | Weighed |
|---|---|---|
| Body (carved, at `rho_alder`) | ≤ `body_max` to meet `target_guitar_kg`; drafts 1.27–1.34 kg [C3-S2] | |
| Neck and hardware | `kg_neck_hw` (template); `kg_neck_hw_real` realistic [C3-S3] | |
| Whole guitar | about 3.2–3.3 kg (7.1–7.3 lb) [C3]; target `target_guitar_kg` [D-043, OPEN-11] | |

Tools and consumables for the build (radius blocks, fret press, files, aircraft bits) are listed in the after-the-cut playbooks, from E4 §P1.4, E5 §2.7 and E6 §P11. Drill bits for the channels: 305 mm (12") aircraft bits, 1/8" and 1/4" [C2-W2, E6 §1].

## Stock risk (13 Dec 2026, F1)

- **Superseded (D-093):** the Gotoh 510TS-FE1 with the 37 mm block was dropped for US sourcing. History: Only Thomann sells it, in chrome only. In stock at its UK and international stores, but 13–17 weeks at its German store. There's no exact drop-in: Gotoh's EV510T-FE 37 mm is also Thomann-only, with a slightly different plate. Buying it unblocks the pocket depth, stud position and trem routes [F1-1, F1-5].
- **Buy early: the P-90 pair, once the model is chosen (OPEN-14).** The Seymour Duncan neck pickup is out or low at three US sellers; StewMac's own Modern Soapbar pair is in stock. Covers vary by about 2 mm between brands, so the route waits on the choice [F1-7, F1-8].
- **Watch:** the fretboard, the mini toggle, the alder blank, 3+3 locking tuners, and the neck blank. **Always available:** everything else.
- The order in waves, and the live-stock check before ordering: `playbooks/parts.md`, "What to order next".

## Bridge candidates (P35, 13 Dec 2026, F2)

| Option | Tier | Evidence (US) | Price | Block | Notes |
|---|---|---|---|---|---|
| Wilkinson/Gotoh VS-100N | 1 | StewMac in stock (chrome, black, gold); Amplified Parts in stock | $88–130 | 41 × 63 mm | Same studs and inserts as the 510; 4.87/5 from 47 reviews; Gotoh drawing downloaded |
| Gotoh 510TS-FE1, 42 mm block | 1 if Sweetwater is confirmed | Amplified Parts in stock; Sweetwater and Warmoth snippets only | $126–160 | 42 × 64 mm | Backup to the VS-100N; route one envelope for both |
| Fender American Professional two-point (#0992004000) | 2–3 | Fender store; dealers intermittent | $161–179 | not published | 52.4 mm spread, the best match for P-90s |

## Stock risk, re-check (F4, 13 Dec)

- **Buy early (F4, 13 Dec):** the P-90 pair once chosen (the SD neck is backordered; StewMac's Modern pair is in stock); the mini toggle in wave 1 (a gate part; chrome is out at StewMac); the ferrules if the counterbores are machined (OPEN-23).
- **Below Tier 2: the roasted, quartersawn neck blank.** No US seller has one that meets D-062; F1's "in stock" was a snippet [F4-13]. Josh decides (relax roasted or quartersawn, or OK a Tier 3–4 seller).

## Stock checks

| Date | Part | Seller | Result | Price | Method |
|---|---|---|---|---|---|
| 2026-12-13 | Wilkinson/Gotoh VS-100N (chrome shown; chrome, black and gold offered) | StewMac | "In stock, ready to ship!"; site banner "Ships tomorrow" | $104.09 | Browser pane (P35 step 9) |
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
| 2026-12-13 | Wave 1 re-check: VS-100N chrome #3533 (black -B, gold -G) | StewMac | all "In stock, ready to ship!" | $104.09 / 124.89 / 134.49 | WebFetch |
| 2026-12-13 | Wave 1 re-check: Modern Soapbar P-90, #101578 / #101577 (black), #101574 / #101575 (cream) | StewMac | all four "In stock, ready to ship!" | $77.99 each | WebFetch |
| 2026-12-13 | Wave 1 re-check: mini toggle on-on-on, chrome #1223 / black #1224 | StewMac | chrome "Email when available"; black "In stock, ready to ship!" | $5.49 | WebFetch |
| 2026-12-13 | Wave 1 re-check: On-On-On mini switch EP-0080 (chrome -010, black -003, gold -002) | Allparts | all `available: true`; black 15-pack out | $17.14 / 20.34 / 21.39 | Browser pane + `.js` |
| 2026-12-13 | Switchcraft toggles: Short chrome #1242, Short gold #1244, Tall chrome #1240, Tall gold #1241 | StewMac | all "In stock, ready to ship!"; Short: 1/2" hole, thread height 8.74 mm, cavity depth 22.23 mm; 88 reviews | $36.99 / 38.99 / 29.99 / 36.49 | WebFetch |
| 2026-12-13 | Switchcraft short straight toggle EP-4066-000 (nickel, black tip, knurled nut; 11/16" wide × 2" overall) | Allparts | "In stock", "Add to cart"; `available: true` | $41.99 | Browser pane + `.js` |
