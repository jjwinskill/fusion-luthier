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
| Pickups (×2) | P-90 soapbars, standard Gibson size, brand open [D-051]; ask for a matched pair, bridge RWRP (OPEN-14) | to choose | Lollar diagram (H1 §2); Seymour Duncan Vintage P90 at StewMac (C2 §2.3) | **gate** | | 0.13–0.23 kg each / |
| Pickup mounting screws and springs | Supplied with the pickups | to choose | — | — | | — |
| Pots (×2) | CTS 500 kΩ audio taper, long ¾" split-shaft bushing (StewMac #0117, CTS 450S 3486) [D-052] | chosen | CTS 450G data sheet (H1 §5) | **gate** | | |
| Tone capacitor | 0.022 µF [D-052] | chosen | — | — | | — |
| Selector | 3-way mini toggle, on-on-on [D-055] (check C-1 in OPEN) | to choose (model) | maker's sheet when chosen; Switchcraft 12120X short frame is the alternative (H1 §3) | **gate** | | |
| Toggle tip | To match the selector | to choose | — | — | | — |
| Output jack | Side jack, type open (OPEN-08): Switchcraft 151 / Allparts EP-0151 barrel (recommended) or Switchcraft L11 long-thread #11 | to choose | Switchcraft 151 sheet (C2 §2.5); #11 drawing and spec sheet (H1 §4) | — | | 16.5 g (151) / |
| Knobs (×2) | Not chosen | to choose | H1 §6 (sizes) | — | | |
| Strap locks | Schaller S-Lock [D-057]; screw size S, M or L | chosen | Schaller size sheet (H1 §7) | — | | |
| Control cavity cover | CNC-cut [D-058]; material open (OPEN-06) | to choose | — | — | | in 0.15 kg electronics and cover / |
| Spring cavity cover | Separate, or one Fly-style cover over both (OPEN-06) | to choose | StewMac cover 86 × 138 mm (H1 §1) | — | | |
| Cover screws | #4 (2.8 mm) | to choose | — | — | | — |
| Shielding | Copper foil tape, conductive adhesive | to choose | C2 §2.4 | — | | — |
| Wire | Pickups' own braided leads; shielded wire from volume to jack; hook-up wire [E6 §1 #5] | to choose | — | — | | — |
| Strings | 10–46 assumed (OPEN-19) | to choose | — | — | | in 0.08 kg strings and screws / |

## Neck

| Part | Chosen model | Status | Drawing / data source | Gate | Measured | Weight: estimate / weighed |
|---|---|---|---|---|---|---|
| Neck blank | Quartersawn roasted maple, at least 24 × 100 × 760 mm [D-062] | to choose (supplier) | E4 §P1.4 | — | | |
| Fretboard | StewMac pre-slotted 25.5" Fender-style [D-061]; wood and radius open (OPEN-05) | to choose | StewMac listing (B3·19–21) | **gate** (the nut position the stud line is measured from) | | in the 0.59 kg neck / |
| Truss rod | Two-way, adjusted at the headstock [D-064]; model open: StewMac Hot Rod Low-profile 18" #2652, or a 6 × 9 mm rod (OPEN-05) | to choose | StewMac channel table (E4 §2.2) | — | | |
| Frets | Jumbo stainless, `fret_w` × `fret_h` crown (StewMac Wide/highest stainless #0150-S, 3 × 2 ft; #0150 is nickel-silver [F1-15]) [D-063] | chosen | B3 §4.4, E4 §P1.4 | — | | |
| Tuners (×6) | Locking [D-065]; model and layout open (OPEN-05) | to choose | maker's drawing when chosen | — | | 0.22 kg set / |
| Nut | Bone or Tusq; pre-slotted or blank (OPEN-05) | to choose | — | — | | — |
| Neck screws (×4) | Length worked out, not standard: `neck_screw_len` [E6 §1 #4] | to choose | StewMac ferrule screws are 38 mm (E6 §2.7) | — | | in 0.08 kg / |
| Ferrules (×4) | Recessed neck ferrules [D-067]; model open (OPEN-23) | to choose | Koch p.23 (15 mm round, 4 mm thick) | — | | |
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

## Stock checks

| Date | Part | Seller | Result | Price | Method |
|---|---|---|---|---|---|
| 2026-12-13 | Wilkinson/Gotoh VS-100N (chrome shown; chrome, black and gold offered) | StewMac | "In stock, ready to ship!"; site banner "Ships tomorrow" | $104.09 | Browser pane (P35 step 9) |

