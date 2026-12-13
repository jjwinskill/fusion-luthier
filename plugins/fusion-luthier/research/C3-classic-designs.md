# C3: Classic designs as a cross-check

Researcher C3, round two, 13 Dec 2026. The topic: published or measured numbers from guitars known to work (Stratocaster, Telecaster, Jazzmaster, Les Paul Junior and SG Special, Les Paul Standard, PRS (Paul Reed Smith) Custom 24, and the Parker Fly), set beside ours, flagging where we fall outside the known-good range. These are numbers only; no shapes are suggested. The outline and headstock are ours.

**How to read it.** Sources are numbered [n] in section 5 and tagged there as [read], [snippet] or [blocked]. [L1]–[L6] are our own run files. [B3 §x] means round one's report. "My arithmetic" marks numbers I computed; "my estimate" marks judgement. Metric first, inches in brackets.

**Access.** Warmoth, Fender Support, The Fretboard, TDPRI (it redirects bots to a paid gateway) and the Parker PDFs on zZounds refused automated fetches. Their figures rest on search excerpts and are tagged [snippet]. Gibson's Japanese spec archive, the Unofficial Warmoth forum, the Seymour Duncan forum, Luthiers Forum and ManualsLib opened and were read. I used about 50 web calls, more than the brief's budget, because so many primary pages were blocked.

**Downloads.** Mid-task, the lead relayed that the owner now allows downloads. I didn't download anything into `downloads/C3/`. My rules need a download approved by the owner directly, not passed on by another agent, and the free sources I needed had already been read. WebFetch automatically cached two Gibson PDFs in the session's tool-results folder; they're listed in section 5 [19][20]. If Josh confirms downloads himself, the most useful files would be StewMac's routing-template instruction PDFs and Gibson's spec sheets ("one sheets").

---

## 1. Summary: what would change our model, cut files or checks

Most important first.

1. **The vibrato block pocket is a Fender size, not a Gotoh size (real clash).** Playbook 1.3 and `hardware.py` cut the through block pocket 57 × 24 mm [L1]. That width matches a Fender rear route measured at 56.6 mm (2.23") [L5]. The Gotoh 510TS-FE1 37 mm block is **64 mm wide** [31][L5], so it can't pass through a 57 mm pocket. The 24 mm length is also short: it allows only about 6° of dive before the block's lower rear corner meets the wall (my arithmetic, assuming design y = 0 at the saddles). There's no notch for the arm insert, which hangs about 28 mm below the plate on the treble side [L5]. The 78 mm through-slot is wider than the 73.5 mm Gotoh plate, so about 2 mm of slot could show at each side [L5]. Fix the parameters before any cut file goes out.
2. **The 2.95 kg (6.5 lb) "body" target is really a whole-guitar figure.** The template weighs the body wood at 0.45 g/cm³ and then adds a fixed 1.55 kg for the neck and hardware [L2][L3]. So the body-alone limit is **1.40 kg (3.08 lb)**, and the drafts' body wood is 1.27–1.34 kg (my arithmetic from their 6.22–6.38 lb). A Fusion mass check against 2.95 kg would pass almost anything. That body is **light**: lighter than every solid classic body found (alder Strats 1.6–2.3 kg, SG Special 1.9 kg, solid Les Paul 2.7 kg), and close to a chambered swamp-ash Strat body (1.3–1.4 kg) [11][12][15][18].
3. **The 1.55 kg neck-and-hardware allowance looks low.** A forum breakdown of a Strat's neck, vibrato, electronics and pickups comes to 4.0 lb (1.82 kg) without the body [11]. My parts estimate for ours is 1.7–2.2 kg. So the finished guitar is likely **2.9–3.6 kg (6.5–8.0 lb), most likely about 3.2–3.3 kg (7.1–7.3 lb)**. That's light for a Strat-class guitar (Strats 3.2–3.9 kg, PRS CE 24 3.4–3.7 kg) and about 0.5–1 kg heavier than a Fly (2.2–2.7 kg) [13][24][25].
4. **The 1° heel pitch raises the bridge height we need.** With our flat pocket floor 15.9 mm under the datum and the bridge seat about 1.1 mm under it, a heel as thick as a Fender's puts the strings about **4.4 mm higher above the bridge plate** than on a Strat (3.1 mm from the 1°, 1.1 mm from the seat, 0.25 mm from taller frets; my arithmetic). Either the heel is about 4.4 mm thinner at its body end, which leaves less wood under the truss-rod channel and less screw engagement, or the Gotoh saddles sit about 4.4 mm higher than usual. Settle it against the Gotoh's measured saddle range. This sets `heel_thk` (2.2).
5. **Our P-90 depth matches Warmoth, but the test that matters is depth below the string.** 19 mm from the datum equals Warmoth's 19.05 mm (¾") P-90 route [5][9]. Measured from our carved surface it's only 15–17 mm, but that's an artefact of measuring from the datum. Kinman recommends 34 mm (1¼") from the bottom of the thickest string to the cavity floor [9]. A Warmoth ¾" route at Strat string height gives roughly 30–32 mm (my estimate). Ours is 28–35 mm, depending on heel thickness, and tightest at the neck pickup. Add a string-to-floor check at each pickup.
6. **The "6 mm at most over each pot" rule only applies to short-bushing pots.** Short CTS bushings (⅜", 9.5 mm) suit tops up to about 5–6.35 mm [33][34]. Our chosen long ¾" (19 mm) bushings handle 5–6 mm with the inner nut run down, and much thicker tops too. **The mini toggle is the tighter part:** typical ¼-40 mini toggles have 8.9 mm (0.35") bushings, and one catalogue model allows only a 4.1 mm (0.16") panel [37]. Draft 11 left 5.8 mm over the toggle [L4]. Measure the toggle bought.
7. **Neck pocket in range, side walls short by design.** 56 mm wide, 15.9 mm deep and about 72 mm long, against Fender's 55.6–55.9 × 15.9 × 76.2 mm [7][8]. Wood under the floor is 28.1 mm against a Strat's 28.6 mm. But beside the pocket the carve falls to Fly-style shelves, so the walls are only about 9–11 mm tall at their outer edge [L4], where a Fender has 15.9 mm all round. That's a check, not a redesign.
8. **Everything else falls in the known-good range.** That covers body and edge thickness, carve height, scale, neck angle for a Fender-style bridge, neck depth and round-over. Our neck depth start (21.0 / 22.4–22.9 mm) sits mid-range. The Fly is about 1 mm slimmer at fret 1 and 1.5–2 mm slimmer at fret 12 [25]. For the action check use Fender's 1.6/1.6 mm at the 17th fret, Gibson's 2.0/1.2 mm and the Fly's 1.8/1.3 mm at the 12th, with 0.25 mm relief [1][4][27].

---

## 2. Findings

### 2.1 The cross-check table

"—" means not found in this round. "set" means a glued-in neck, so a pocket number doesn't apply. Verdicts: **in** = in range, **OUT** = outside, **n/c** = not comparable.

**Body and weight**

| Quantity | Ours | Strat | Tele | Jazzmaster | LP Jr / SG Special | LP Standard | PRS Custom 24 | Fly | Known-good range | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Body thickness (peak) | 44 blank; ~42.9 at saddles [L4] | 44.5 (1¾"), standard figure, not re-checked | — | ~41 (inferred: a Warmoth JM is ~⅛" thicker than stock [9]) | — | 57.2 (2¼") centre [14] | 47.6 (1⅞") [22] | 38.5–41 (our Fly model) [L4]; catalogue ½–1½" (12.7–38.1) [26] | 38–57 | in |
| Edge thickness (carved tops) | 23–40 designed; thinnest ~17; armpit ≥ 20 [L4] | flat | flat | flat | flat | 50.8 (2") [14] | — (back 28.6 (1⅛") + cap) [22] | ~12 at bass edge [L4]; ½" (12.7) min [26] | 12.7–50.8 | in |
| Carve height (peak − edge) | up to ~20 | 0 | 0 | 0 | 0 | ~6.4 (¼") [14] | cap 19 (¾") at peak [22] | ~29 to bass edge, ~11 to treble [playbook 1.5] | 0–29 | in |
| Body weight | **1.27–1.34 kg** drafts; limit 1.40 (3.08 lb) at 0.45 g/cm³ [L2] | alder 1.6–2.3 (3.6–5 lb); ≤ 1.8 (4 lb) "light" [12] | — | 1.6 (3.6 lb), one light alder body [40] | SG Special 1.9 (4.2 lb) [18] | 2.7 (6 lb) solid [15]; 2.0 relieved [16] | — | — | 1.6–2.7 solid; 1.3–1.4 chambered [11] | **OUT** (lighter) |
| Whole guitar | 2.82–2.95 (template); **~2.9–3.6 realistic** | 3.2–3.9 (7–8.5 lb), ~3.4 average [13] | — | — | LP Jr 3.45–3.51 (7.6–7.73 lb) [21] | — | CE 24: 3.43–3.69 [24] | 2.24–2.69 (4 lb 15 oz–5 lb 15 oz) [25]; "around 5 lb" [30] | 2.2–3.9 | in (light end) |
| Neck + hardware allowance | **1.55 kg** fixed [L3] | ~1.82 (4.0 lb) forum breakdown [11] | — | — | — | — | — | — | 1.7–2.2 (my estimate) | **OUT** (low) |

**Neck joint**

| Quantity | Ours | Strat | Tele | Jazzmaster | LP Jr / SG Special | LP Standard | PRS Custom 24 | Fly | Known-good range | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Pocket width | 56 | 55.6 (2³⁄₁₆") [7]; 55.6–55.9 (2.1875–2.200") [7] | Fender family | — | set | set | set (CE 24 bolt-on: —) | set; NiteFly bolt-on: — | 55.6–55.9 | in |
| Pocket depth | 15.9 from the datum | 15.9 (⅝") [7] | 15.9 [B3 §7] | — | set | set | set | set | 14.3–15.9 [B3 §7] | in (from datum) |
| Pocket side-wall height (local) | **~9–11 at outer edge** [L4] | 15.9 all round | 15.9 | — | n/c | n/c | n/c | n/c | 15.9 (flat-top bolt-ons) | **OUT** (by design) |
| Pocket length / heel | ~72 on centreline (NiteFly arc) | 76.2 (3") ± 0.8 [7][8] | — | — | n/c | n/c | n/c | n/c | 72–76 | in |
| Wood under pocket floor | 28.1 | 28.6 (my arithmetic) | — | — | n/c | n/c | n/c | n/c | ≥ 24 (playbook) | in |
| How depth is measured | down from the flat top-of-blank datum | from the flat top (same thing) | same | same | set neck: angle + tenon | set neck: angle + tenon | set neck: angle; joint depth 33.3 (1⁵⁄₁₆") [22] | set neck | — | n/c |
| Neck angle | 1° on the heel | 0° floor; shims when needed [B3 §1] | 0° | 0° | SG Special 4.25° [18] | 5.0° [15][16] | 3.5° (2008, measured) [22] | — | Fender-style bridge 0 to ~1.5° (my judgement); tall bridges 3.5–5° | in |

**Routes (depth from the top surface unless stated)**

| Quantity | Ours | Strat | Tele | Jazzmaster | LP Jr / SG Special | LP Standard | PRS Custom 24 | Fly | Known-good range | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Single-coil route | (16 in `hardware.py`, unused) | 15.9 (⅝") vintage [6]; 19.05 (¾") modern [5]. From body top; pickguard-mounted | — | — | n/c | n/c | n/c | — | 15.9–19.05 | in |
| P-90 soapbar route | 19 from datum; **15–17 below the carved seat** | — | — | Warmoth JM 19.05; Kinman P-90s needed ~4.8 (³⁄₁₆") more [9] | Warmoth P-90 19.05 [5]; a Junior build: 15 + 7 shelf (unclear) [45] | — | — | — | 17.5 (Thinline) [44] to 19.05 [5] | in by datum; local depth OUT (artefact) |
| P-90 depth below string | 28–35 (my arithmetic; depends on heel) | — | — | Kinman: 34 (1¼") from bottom of thickest string [9] | — | — | — | — | ≥ ~30 (my estimate at Warmoth depth); 34 Kinman | check |
| P-90 dog-ear | n/a | — | — | — | not found | — | — | — | — | n/c |
| Humbucker route | (19 in `hardware.py`, unused) | 19.05 main + deeper screw wells [5] | — | — | — | — | — | — | 19.05 | in |
| Vibrato front route depth | none: a 78 × 14 through-slot instead | 28.6 (1⅛") for a Gotoh/Wilkinson two-point template [32] | n/a | — | n/a | n/a | — | — | 28.6 | n/c |
| Rear block cavity | 57 × 24, through | to 4.8 (³⁄₁₆") under the top [32]; Fender rear route 56.6 wide [L5] | n/a | — | n/a | n/a | — | — | Gotoh block is 64 wide [31] | **OUT** (real) |
| Spring cavity depth (from back) | 18 | 15.9 (⅝") [6][32] | n/a | — | n/a | n/a | — | — | 15.9 | OUT (deeper, harmless) |
| Body at the bridge | ~40–42.9 with 37 mm block | 44.5 with a taller block | n/a | — | n/a | n/a | — | 38.5–39.5 (leaf spring, no block) [L4] | 38.5–44.5 | in |
| Plate float (rear gap) | not set | 3.2 (⅛") Fender spec [1][3] | n/a | — | n/a | n/a | — | — | 0 (decked) to 3.2 | question |

**Controls**

| Quantity | Ours | Strat | Tele | Jazzmaster | LP Jr / SG Special | LP Standard | PRS Custom 24 | Fly | Known-good range | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Control cavity | 35 deep from back, flat ceiling | from top, under the guard (depth not found) | — | — | — | older LPs: cavity follows the top; newer LPs: constant depth [33] | — | — | constant-depth cavity goes with long-shaft pots [33] | in |
| Wood over cavity at pots | 4.7–8.2 (draft 11); cap ≤ 6 [L4] | pickguard | — | — | — | short ⅜" bushing ≈ ¼" (6.35) top + ⅛" nut [33]; long ¾" bushing for thick carved tops [34] | — | — | short: ≤ ~5–6.35; long: up to ~15 (my arithmetic) | in (long bushings) |
| Wood at the toggle | 5.8 (draft 11) [L4] | n/a | — | — | — | — | — | — | mini toggle: 8.9 (0.35") bushing; one model max panel 4.1 (0.16") [37] | **check** (may be OUT) |
| Pot hole | not in playbook | 9.5 (⅜") [35] | — | — | — | — | — | — | 9.5 (one long-shaft listing: 11.1, ⁷⁄₁₆" [36]) | add |

**Edges, neck and setup**

| Quantity | Ours | Strat | Tele | Jazzmaster | LP Jr / SG Special | LP Standard | PRS Custom 24 | Fly | Known-good range | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Top round-over | 2.5–5 | 11.1 (⁷⁄₁₆" bit sold "for Strat") [38] to 12.7 (½") [B1·24] | 3.2–6.4 (⅛" early to ¼" modern) [39]; ³⁄₁₆" bit [38] | — | n/c (flat edge) | n/c (carve meets rim) | n/c | — | 3.2–12.7 | in (Tele end) |
| Neck depth, fret 1 / fret 12 (with board) | 21.0 / 22.4–22.9 | 20.8 / 22.1–22.9 Fender C shapes [B3 §3.1]; Clapton 20.6 / 23.1 [41] | same family | AO '60s ~21.0 / 24.8 [41] | SG Special Slim Taper 20.3 / 22.2 [18] | 20.8 / 24.5 Trad [15]; 20.3 / 22.2 Std 2017 [16] | 21.0 / 22.6 at the ½ and 12½ fret [23] | 19.8–20.3 / 20.8–21.3 [25] | 19.8–21.6 / 20.8–25.1 | in |
| Fretboard thickness | 5.95 (StewMac) | StewMac sells it as the Fender replacement [B3 §4.3] | — | — | — | — | — | glass and carbon-fibre board, thickness — [28] | — | in (by construction) |
| Radius | 241.3 (9.5") | 7.25–9.5" [B3] | 7.25–9.5" | 7.25" [B3·18] | 12" [18] | 12" [15] | 10" (CE 24) [24] | 10–13" conical [28][29] | 7.25–13" | in |
| Scale | 647.7 (25.5") | 25.5" | 25.5" | 25.5" (Jaguar 24") | 24.75" [18] | 24.75" [15] | 25" [23] | 25.5" [28] | 24–25.5" | in |
| Action as shipped, bass / treble | not set | 1.6 / 1.6 (⁴⁄₆₄") at the **17th** fret, 9.5–12"; 2.0 / 1.6 for 7.25" [1] | same [2] | same | — | 2.0 / 1.2 (⁵⁄₆₄ / ³⁄₆₄") at the 12th [4] | — | 1.8 / 1.3 (0.070 / 0.050") at the 12th [27]; 2.0 / 1.5 in another manual [29] | 1.2–2.0 | use in checks |
| Relief | not set | 0.25 (0.010") for 9.5–12"; 0.30 for 7.25" [1][2] | same | same | — | — | — | — | 0.2–0.3 | use in checks |
| String height above the bridge plate | heel-dependent: +4.4 vs a Strat with the same heel (my arithmetic) | baseline | — | — | n/c | n/c | n/c | n/c | Gotoh saddle range (measure) | **check** |

### 2.2 Notes under the table

#### Note 1: each "OUT", explained

- **Body weight (lighter).** *Benign.* Our outline is smaller than a Strat's (about 852–870 cm² [L6]; it fits a Strat footprint by requirement R5), and the carve takes off about 0.2 kg (6.73 → ~6.3 lb in the drafts [L4]). The one unknown is the density of the real blank. The 0.45 g/cm³ figure is red alder's average [B2·23]. At 0.50 the body would be 1.41–1.56 kg; at 0.55, 1.55–1.71 kg (my arithmetic). Even then it's light-to-typical against alder Strats.
- **Neck + hardware allowance (low).** *Real, but only for the weight check.* The 1.55 kg is a fixed template number [L2][L3]; I found no record of where it came from. A Strat-type breakdown gives about 1.82 kg [11]. A Gotoh NS510TS-FE1 with the 42 mm block is listed at 637 g [31]. Locking tuner sets weigh 130–272 g (4.6–9.6 oz) [11]. My parts sum for ours is 1.67–2.22 kg: neck 0.60–0.75, tuners 0.13–0.27, Gotoh with springs, claw and arm 0.60–0.70, two P-90s 0.18–0.25, electronics 0.06–0.10, screws, ferrules, covers, strap locks and strings 0.10–0.15. It makes no structural difference, but the guitar will probably weigh more than the brief's 6.5 lb.
- **Pocket side walls about 9–11 mm tall at the outer edge (Fender: 15.9).** *Real, by design.* The floor is where it should be (28.1 mm above the back against a Strat's 28.6). But the carve's shelves beside the pocket leave less wall to locate the heel sideways [L4]. The Fly's heel stands proud the same way [L4]. The four NiteFly-pattern screws carry the load, and the walls only locate the heel. I found no published wall height for the NiteFly, so this rests on our Fly model, not a source. Risk: a little sideways play of the neck if the heel fit is loose.
- **P-90 local depth 15–17 mm against Warmoth's 19.05.** *Artefact.* We measure 19 mm from the datum, and the carved seats sit 2–4 mm below it [L4]. What the pickup needs is room below the string. A standard soapbar is 20.8 mm from pole tops to screw tips [L5]. Add a 2.5–3 mm gap to the string and a few millimetres for springs or foam, and it needs about 26–30 mm below the string (my arithmetic). Kinman's 34 mm is a generous version of the same idea [9]. Ours is 28.4–34.8 mm, depending on the heel (Note 2, check B).
- **Rear block cavity 57 × 24 mm against a 64 mm block.** *Real.*
  - The block is 37 × 64 mm (height × width) [31]. Our hardware notes put its front face 13.7 mm behind the stud line and its rear face about 28.7 mm behind it [L5].
  - `hardware.py` puts the through-slot at +4 to +18 mm and the block pocket at +2 to +26 mm from the bridge's y [L1].
  - If that y is the saddle line, as the playbook's frame says, the block runs +7.35 to +22.35 mm (my arithmetic). Its lower rear corner reaches the +26 mm wall at about 6° of dive. Dive swings the block bottom toward the tail by 37 × sin(dive): 7.7 mm at 12° [L5].
  - If y is the stud line, the block overruns the pocket even at rest.
  - Either way the 57 mm width clashes at both sides by 3.5 mm.
- **No arm-insert notch.** *Real.* The 510's arm insert hangs about 28 mm below the plate's underside, centred about 39 mm treble of the centreline, outside the 78 mm slot (±39 mm). Our hardware notes estimate a notch at x +34 to +46 and y +17 to +36 (stud-line frame), 31–32 mm deep [L5].
- **Through-slot 78 mm against a 73.5 mm plate.** *Real, cosmetic.* The plate is 73.5 mm wide, plus an arm boss to +46.75 mm on the treble side for its rear 23.5 mm only [L5]. Where the boss doesn't cover, about 2.25 mm of slot shows beyond each plate edge (my arithmetic). Fender's front route sits under the plate; I didn't find its width.
- **Spring cavity 18 mm against 15.9.** *Benign.* Deeper gives the springs more room. Our back is flat there, so both numbers are from the back. If the shop wants a standard depth, 15.9 mm works; StewMac drills the spring-claw screws 11.1 mm (⁷⁄₁₆") from the back [32].
- **Toggle lid 5.8 mm.** *Possibly real.* It depends on the switch. A ¼-40 mini toggle's bushing is about 8.9 mm (0.35") long [37]. After a nut (~2–2.5 mm) and a washer, that leaves room for about 4–6 mm of wood (my arithmetic). One catalogue model states 4.1 mm (0.16") [37].
- **String height above the bridge plate (+4.4 mm against a Strat with the same heel).** *Real design consequence, not an error.* The settled 1° pitch (a Fender shim built in) raises the needed saddle height. That's the known effect of a shim [B3 §1]. The playbook already leaves `heel_thk` to the action stack [B3 §7]. This puts a number on it (Note 2, check A).

#### Note 2: each real risk as a check or question

| # | Risk | Check or question | Playbook section |
|---|---|---|---|
| A | Bridge too high with a Fender-thick heel, or heel too thin for the rod and screws | Compute the string height at the saddles from the stack. String z ≈ floor (28.1) + heel maple at its body end + board (5.95) + fret (1.45) + 3.07 (1° over the last 175.7 mm) + 2.7 (action line at the saddle). Example: a 15.0 mm heel gives 13.4 mm above the plate seat (a Strat-like figure); 19.45 mm gives 17.8 mm. Keep it within the Gotoh's measured saddle range. Then check the wood under the truss-rod channel (heel − 9.53) and the screw engagement at the chosen heel. | 2.2 `heel_thk`; 2.4; 1.11 Interference |
| B | P-90 too deep or too shallow for the strings | New 1.11 row: string-to-floor at each pickup ≥ 30 mm (≥ 34 mm for tall P-90s such as Kinman's). With a 15 mm heel the neck pickup gives 28.4 mm, too tight; with 19.45 mm it gives 32.8 mm (my arithmetic). If it's short, deepen the route from the datum (`pu_d` 19 → 21–22 mm; wood under the floor stays above 20 mm). | 1.3 `pu_d`; 1.9; 1.11 |
| C | Block can't pass; dive limited | Set `trem_block_w` ≥ 66 (64 + 1 a side) and `trem_block_l` from the Gotoh drawing plus swing, roughly +8 to +40 mm in the stud-line frame. The hardware notes' estimate for the 42 mm block is 72 × 34 mm, y +8 to +42 [L5]; the 37 mm block swings 1–1.5 mm less. Put the frame (stud line or saddles) in the parameter note. Run 1.11 Interference with the Gotoh dummy at 12° dive and at full pull-up. | 1.3; 1.9; 1.11 |
| D | Arm insert hits wood | Add a top-side notch `trem_arm_notch` (x +34 to +46, y +17 to +36 in the stud-line frame, 31–32 mm deep) [L5], hidden under the plate's arm boss. | 1.3; 1.9 |
| E | Slot shows beside the plate | Keep the through-slot's width under the plate (≤ 73.5 − 2 × margin), or check that the boss covers the treble overhang and accept the bass side. Set `plate_w` to 73.5 (+ boss), not 72. | 1.3; 1.9; 1.11 |
| F | Toggle bushing too short | Measure the bought toggle (bushing length, nut and washer). Set its lid limit (likely about 4 mm) and spot-face or pocket to it. Pots on long bushings: relax the 6 mm cap (they handle 5–6 mm with the inner nut run down, and up to about 15 mm). Keep ≥ 3.2 mm everywhere. | 1.3 `lid_max`; 1.11 Controls |
| G | Pot and toggle holes undefined | Add `pot_hole_d` 9.5 mm (⅜") [35], or as the bought pot's sheet says, and `toggle_hole_d` per part (a ¼-40 bushing is 6.1 mm across [37], so about 6.4–6.5 mm). | 1.3; 1.9 |
| H | Neck sideways play with short walls | 1.11: report the pocket wall height and contact length on each side (Fender reference: 15.9 mm full length). Keep the heel fit at "drops in or a little snug" [B3 §7]. | 1.11; 1.9 |
| I | Weight check mis-defined | 1.11 weight row: body mass from Fusion at 0.45 ≤ **1.40 kg** (that's the brief's 6.5 lb minus 1.55 kg). Report the whole guitar twice: with 1.55 kg (the brief's rule) and with about 1.95 kg (realistic). | 1.3 (add `m_hw`); 1.11 |
| J | Real density unknown | Weigh the blank before the shop day. A 14 × 20½ × 1¾" blank is 8,230 cm³: 3.70 kg at 0.45 g/cm³, 3.29 kg at 0.40, 4.12 kg at 0.50 (my arithmetic). Scale the body mass by measured density ÷ 0.45. | 1.3 `rho_alder`; 1.11 |

#### Note 3: weight

- **Body: light.** Ours is 1.27–1.40 kg (2.8–3.1 lb) at 0.45 g/cm³. Classic solid bodies run 1.6–2.3 kg for alder Strats (≤ 1.8 kg, 4 lb, counts as light [12]), 1.6 kg for a light alder Jazzmaster [40], 1.9 kg for an SG Special [18] and 2.7 kg for a solid Les Paul [15]. Weight-relieved Les Pauls are 2.0 kg [16][17], and chambered swamp-ash Strat bodies 1.3–1.4 kg [11]. Ours sits with the chambered bodies.
- **Whole guitar: light to typical.** With the brief's 1.55 kg, the drafts are 2.82–2.89 kg (6.2–6.4 lb). With a realistic 1.7–2.2 kg of neck and hardware, they're about 2.9–3.6 kg (6.5–8.0 lb), centrally about 3.2–3.3 kg (7.1–7.3 lb). For comparison:
  - Fly: 2.24–2.69 kg [25];
  - Strat: 3.2–3.9 kg, about 3.4 kg on average [13];
  - Les Paul Junior: 3.45–3.51 kg [21];
  - PRS CE 24: 3.43–3.69 kg [24].
- **Where the weight goes.** The gap to the Fly is mostly hardware and the thicker body. The Gotoh's steel block alone is about 0.6 kg [31]. The Fly has a thin poplar or basswood body [25] and a leaf-spring vibrato with no tall block [L4].
- **What it changes.** Hitting 6.5 lb with real hardware would need about 1.0–1.1 kg of body, about 15–25% less wood than the drafts. That's the owner's call (R13 says "as long as it's strong enough") and a question, not a recommendation.

### 2.3 Findings by guitar

**Stratocaster (and Fender in general).**
- **Pocket:** 2³⁄₁₆" (55.6 mm) wide, 3" (76.2 mm) long and ⅝" (15.9 mm) deep. Warmoth says it follows Fender's USA vintage pocket and heel, but warns that pockets aren't universal even among Fenders [7]. Another source gives the length as 3" ± ¹⁄₃₂" [8].
- **Routes:** vintage pickup and rear-vibrato routes are ⅝" (15.88 mm) deep; Warmoth says modern ¾" pickups won't fit them [6]. For a Gotoh or Wilkinson two-point, StewMac routes the front 1⅛" (28.6 mm) deep, the spring cavity ⅝" from the back, and the rear block cavity to within ³⁄₁₆" (4.8 mm) of the top [32].
- **Setup:** Fender measures action at the **17th** fret: ⁴⁄₆₄" (1.6 mm) both sides for 9.5–12" boards, ⁵⁄₆₄ / ⁴⁄₆₄" for 7.25", ⁴⁄₆₄ / ³⁄₆₄" for 15–17". Relief is 0.012 / 0.010 / 0.008" (0.30 / 0.25 / 0.20 mm) at the 8th fret [1][2]. The vibrato floats with a ⅛" (3.2 mm) gap at the rear [1][3]; StewMac blocks it at ³⁄₃₂" while setting up [3].
- **Weight:** alder bodies 3.6–5 lb, with 4.6 lb called average [12]; whole guitars 7–8.5 lb, about 7.5 lb on average [13].

**Telecaster.** Pocket ⅝" deep [B3 §7]. Edge radius ⅛" on early Blackguards to ¼" on modern bodies [39]; a ³⁄₁₆" bit is sold "for Tele" [38]. No weights found in budget.

**Jazzmaster and Jaguar.**
- **Neck:** an American Original '60s Jazzmaster neck is listed at about 21.0 mm at fret 1 and 24.8 mm at fret 12 [41].
- **Body:** a Warmoth Jazzmaster body is about ⅛" thicker than a stock one [9], so stock is about 1⅝" (41 mm) if Warmoth's is 1¾". That's inferred, not measured. One light alder Jazzmaster body weighed 3.6 lb [40].
- **P-90s:** Kinman P-90s in a Warmoth Jazzmaster needed the ¾" routes deepened by about ³⁄₁₆" [9].
- **Not found:** route depths, edge radius, the Jaguar specifically.

**Les Paul Junior and SG Special (P-90).**
- **SG Special 2017 T:** flat mahogany body averaging 4.2 lb (1.91 kg) alone; joint angle 4.25°, headstock 17°; Slim Taper neck 0.800" / 0.875" (20.3 / 22.2 mm); 12" radius; 24¾" scale [18]. That year has humbuckers, and the 2018 sheet has mini-humbuckers [19], so these are body and neck numbers only.
- **P-90 routes:**
  - Warmoth's wood-mounted P-90 route is ¾" (19.05 mm) [5][9].
  - A Les Paul Junior build gave "15 mm as per vintage" plus a 7 mm shelf where the baseplate sits [45]. It's a snippet and it's unclear which body it was.
  - A Thinline P-90 neck route measured ¹¹⁄₁₆" (17.5 mm) [44].
- **Not found:** a Gibson dog-ear route depth. Junior whole-guitar weights are 7.6–7.73 lb [21].

**Les Paul Standard.**
- **Body:** citing Hiscock's book, a forum post gives a 1¾" (44.5 mm) mahogany back and a ½" (12.7 mm) maple cap, 2¼" (57.2 mm) at the centre tapering to 2" (50.8 mm) at the edges. Another poster estimates the cap at ⅝" [14]. Both are second-hand; no carve or recurve numbers were found.
- **Gibson archive (2017):** Traditional 2017 T, solid, no weight relief: body alone averages 6 lb (2.72 kg); joint angle 5.0°; headstock 17°; neck 0.818" / 0.963" (20.8 / 24.5 mm) [15]. Standard 2017 T, weight-relieved: body 4 lb 6.7 oz (2.0 kg); 5.0°; 0.800" / 0.875" [16].
- **Control cavity:** older Les Pauls' cavities follow the top's contour and use short-shaft pots; newer ones have constant-depth cavities [33], which call for long shafts on thick tops [34]. Our flat ceiling is the newer approach, which fits our long-bushing choice.

**PRS Custom 24.**
- **Measured (one 2008 guitar):** body 1⅞" (47.6 mm), mahogany back 1⅛" (28.6 mm), maple cap ¾" (19 mm); neck angle 3.5°; headstock 13°; neck joint depth 1⁵⁄₁₆" (33.3 mm) [22]. One guitar, so treat it as indicative.
- **Published:** Pattern Thin neck ⁵³⁄₆₄" (21.0 mm) at the ½ fret and ⁵⁷⁄₆₄" (22.6 mm) at the 12½ fret, violin carve, 25" scale [23].
- **CE 24 (the carved-top bolt-on with a vibrato):** 10" radius, Pattern Thin, 7 lb 9 oz to 8 lb 2 oz [24]. No pocket or route numbers found.

**Parker Fly.**
- **Neck and board:** glass and carbon-fibre fingerboard; 10–13" conical radius; 25½" scale. The NiteFly has 22 medium-jumbo stainless frets, a mahogany neck in a glass and carbon skin, and an ash or mahogany body [28].
- **Action:** 0.070" bass, 0.050" treble (1.8 / 1.3 mm) at the 12th fret, fretting the 1st [27]. Another manual says 2 mm and 1.5 mm [29]. The NiteFly ships at 0.080" / 0.070" at the 14th fret, open [28].
- **Body:** Parker's catalogue gives ½–1½" (12.7–38.1 mm) thickness [26]. Our own Fly model reads 38.5–41 mm near the bridge and about 12 mm at the bass edge [L4].
- **Neck depth (listings):** 0.78–0.80" at fret 1 and 0.82–0.84" at fret 12 (19.8–20.3 / 20.8–21.3 mm) [25].
- **Weight:** 4 lb 15 oz to 5 lb 15 oz (2.24–2.69 kg) [25]; "around 5 pounds" [30].
- **Not found:** the NiteFly pocket, its screws or shims, and the Fly's fretboard thickness.

### 2.4 Paid plans and models (listed only; nothing bought)

- **Electric Herald, "Guitar DXF" plans:** Stratocaster ('57), Telecaster ('72 Custom), Jazzmaster, Les Paul Custom, Mustang and others. Each listing shows $10.00 beside $20.00, probably a sale price. Formats are DXF (drawing exchange format), DXF + PDF, or DXF + PDF + AI (Adobe Illustrator). The FAQ steers custom requests to a template service from $150 [42]. Outlines and routes only. I didn't see whether depths are included.
- **Hotmart, "Electric Guitar Plans Collection 3.0":** a bundle of plans; I didn't see the price [43].
- **CGTrader and similar 3D model stores** (Fly, Les Paul): not searched within budget.
- **StewMac routing templates** (Strat, P-90, vibrato): physical templates with "depth measurements etched right on the template" [5]. The instruction sheets are free; prices not captured.

---

## 3. What it changes for us

| # | Action | Section |
|---|---|---|
| 1 | Replace `trem_block_w` / `trem_block_l` 57 / 24 with Gotoh-based values: ≥ 66 wide, length from the drawing plus 12° dive swing (about 32–34 mm). State the frame (stud line or saddles). | 1.3, 1.9 |
| 2 | Add `trem_arm_notch` (x +34 to +46, y +17 to +36 in the stud frame, 31–32 deep) to the top routes. | 1.3, 1.9 |
| 3 | Set `plate_w` 73.5 (+ arm boss) and keep the through-slot under the plate, or accept and check the overhang. | 1.3, 1.9, 1.11 |
| 4 | Rewrite the weight row: body ≤ 1.40 kg at 0.45 g/cm³. Add `m_hw` = 1.55 kg (brief) and report a realistic total with about 1.95 kg. Weigh the blank and correct `rho_alder`. | 1.3, 1.11 |
| 5 | Add a stack check: string height above the plate at the saddles, from `heel_thk`, `fb_thk`, fret height, `pitch` and action. Compare with the measured Gotoh saddle range. Choose `heel_thk` with it, and re-check the wood under the rod channel and the screw engagement. | 2.2, 2.4, 1.11 |
| 6 | Add a string-to-floor check at both P-90s (≥ 30 mm; ≥ 34 mm for tall P-90s). Deepen `pu_d` from the datum if it falls short. Show local depth below the carve in the shop depth table. | 1.3, 1.9, 1.11, 1.12 |
| 7 | Split `lid_max`: pots (long bushing) up to about 12–15 mm; toggle per the measured part (likely about 4 mm). Add `pot_hole_d` 9.5 and `toggle_hole_d` per part. | 1.3, 1.11 |
| 8 | Add a pocket-wall report (height and contact length per side; Fender reference 15.9 full length). | 1.11 |
| 9 | Add setup targets to the neck checks: action 1.6–2.0 bass, 1.2–1.6 treble at the 12th; relief 0.25; vibrato float 0–3.2. | 2.2, 2.4 |
| 10 | Add Gibson, PRS and Fly depths to the profile list, noting that the Fly is about 1 mm slimmer at fret 1 and 1.5–2 mm at fret 12. | 2.4 |
| 11 | No change: pocket width and depth, wood under the floor, body thickness, round-over, spring cavity, scale, radius, board thickness. | — |

---

## 4. Open questions

**For the shop.**
1. Can the vibrato's through-opening be cut half from each side at the wider Gotoh size (≥ 66 mm), with the arm notch about 31–32 mm deep from the top? The tools are those already asked about in B2.

**For the parts on hand (measure).**
1. **Gotoh 510TS-FE1:** block width (64?), block thickness along the strings, plate width, arm-insert depth below the plate, and the saddles' lowest and highest string height above the plate.
2. **P-90s:** height from pole tops to screw tips (Lollar 20.8 mm), and cover height.
3. **Mini toggle:** bushing length, nut and washer thickness, and the stated maximum panel.
4. **CTS pots:** bushing length (⅜" or ¾") and the hole size on their sheet.
5. **Blank:** weigh it (3.70 kg means 0.45 g/cm³).
6. **Later:** weigh the neck blank and tuners, to replace the 1.55 kg allowance with real numbers.

**For the owner (Josh).**
1. With real hardware the guitar will likely weigh about 7–7.3 lb, not 6.5. Is that fine, or should the carve take more wood?
2. Bridge height: a thinner heel (Strat-like bridge height, less wood under the rod) or higher saddles (Fender-thick heel)?
3. Float the Gotoh (Fender's ⅛" rear gap) or deck it? That sets the block pocket's front clearance and how flat the plate seat must be.
4. Neck depth: keep 21.0 / 22.4–22.9 mm, or go nearer the Fly's 20 / 21 mm?

---

## 5. Sources

Accessed 13 Dec 2026 unless stated.

1. Fender Support, "What are factory setup specs?" (KA-02007; also https://support.fender.com/hc/en-gb/articles/42507226762651 and the jp-support mirror). https://support.fender.com/en-us/knowledgebase/article/KA-02007 [snippet]; direct fetches [blocked] (403).
2. Fender Support, "How do I set up my Telecaster guitar properly?" (KA-01939). https://support.fender.com/en-us/knowledgebase/article/KA-01939 [snippet].
3. StewMac, "Electric Guitar and Bass Assembly Guide, Part 5: Setup". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-part-5-setup/ [snippet].
4. Sweetwater inSync, "Les Paul factory specs". https://www.sweetwater.com/insync/lp-factory-specs/ [snippet].
5. Warmoth, "Guitar Body Pickup Routs". https://warmoth.com/guitar-pickup-routs [blocked] (403); figures from [snippet].
6. Warmoth, Vintage Strat replacement body listings. https://warmoth.com/s-14616-vintage-stratr-replacement-body and https://warmoth.com/ps-16712-vintage-stratr-replacement-body [snippet].
7. Warmoth, "Guitar body neck pockets". https://www.warmoth.com/guitar-body-neck-pockets [blocked] (403); figures from [snippet].
8. Guitarchalk, "Fender Stratocaster Dimensions". https://www.guitarchalk.com/stratocaster-dimensions/ [snippet].
9. Unofficial Warmoth forum, "Kinman P90 in Warmoth Jazzmaster". https://unofficialwarmoth.com/threads/kinman-p90-in-warmoth-jazzmaster.24014/ [read].
10. Unofficial Warmoth forum, "Pickup rout specifications". https://unofficialwarmoth.com/threads/pickup-rout-specifications.6352/ [read] (no numbers in it).
11. Unofficial Warmoth forum, "Possible to build a sub 6lb strat with a good trem?". https://unofficialwarmoth.com/threads/possible-to-build-a-sub-6lb-strat-with-a-good-trem.14490/ [read].
12. Seymour Duncan forum, "Alder Strat Body Weight (perhaps one for Lew)". https://forum.seymourduncan.com/threads/alder-strat-body-weight-perhaps-one-for-lew.85143 [read].
13. Seymour Duncan forum, "Stratocaster type guitars: average weight?". https://forum.seymourduncan.com/threads/stratocaster-type-guitars-average-weight.53070/ [snippet].
14. Seymour Duncan forum, "Thicknesses of woods in LP's" (citing Hiscock, *Make Your Own Electric Guitar*). https://forum.seymourduncan.com/forum/the-guitar-shop/3161-thicknesses-of-woods-in-lp-s?p=361465 [read].
15. Gibson Japan archive, Les Paul Traditional 2017 T. https://archive.gibson.jp/electric-guitars/3938 [read].
16. Gibson Japan archive, Les Paul Standard 2017 T. https://archive.gibson.jp/electric-guitars/4067 [read].
17. Gibson Japan archive, Les Paul Studio 2017 HP. https://archive.gibson.jp/electric-guitars/4211 [read].
18. Gibson Japan archive, SG Special 2017 T. https://archive.gibson.jp/electric-guitars/5128 [read].
19. Gibson, "SG Special 2018 One Sheet" (PDF). https://archive.gibson.jp/wp/wp-content/uploads/2017/12/SG-Special-2018_One-Sheet.pdf [read]. Cached automatically by WebFetch as `webfetch-1797152189783-p9xexe.pdf` (4,022,282 bytes) in the session's tool-results folder; text extracted with PyMuPDF (`python3 -I`, script in the scratchpad). No weights or angles in it.
20. Gibson, "Les Paul Junior 2018" one sheet (PDF). https://images.gibson.com/Products/Electric-Guitars/2018/USA/Les-Paul-Junior-2018/Documents/LPJRH18VSNH1.pdf [blocked] (fetched file held only logo metadata). Cached automatically as `webfetch-1797152179378-hzukae.pdf` (2,133,885 bytes); not used.
21. Les Paul Junior listings: Guitar Center, 1957 Les Paul Junior Single Cut Reissue VOS (7.73 lb), https://www.guitarcenter.com/Gibson-Custom/1957-Les-Paul-Junior-Single-Cut-Reissue-VOS-Electric-Guitar-Vintage-Sunburst-1500000331569.gc ; Reverb, Gibson Les Paul Junior (7.6 lb), https://reverb.com/item/98100854-gibson-les-paul-junior-electric-guitar-tv-yellow [snippet].
22. Luthiers Forum, "PRS Custom 24 measurements" (2010, a measured 2008 guitar). https://www.luthiersforum.com/forum/viewtopic.php?p=375423 [read].
23. PRS Guitars, Custom 24 model page. https://prsguitars.com/electrics/custom_24 [snippet].
24. PRS CE 24 listings (Reverb, zZounds, Guitar Center), e.g. https://reverb.com/item/31192499-paul-reed-smith-prs-ce-24-electric-guitar-faded-blue-smokeburst-w-gig-bag and https://www.zzounds.com/item--PAUCE24 [snippet].
25. Parker Fly Deluxe listings: Reverb, https://reverb.com/p/parker-fly-deluxe-vibrato-1993-2002 ; Chicago Music Exchange, https://chicagomusicexchange.com/products/parker-fly-deluxe-1995-1825007 ; The Music Zoo, https://www.themusiczoo.com/products/1993-parker-fly-deluxe-hardtail-black [snippet]; the Chicago Music Exchange fetch was [blocked] (429).
26. Parker Guitars 2010 catalogue on SlideShare. https://www.slideshare.net/slideshow/parker-catalog2010-11-5043828/5043828 [snippet].
27. Parker Fly user manual, ManualsLib 306030, page 3. https://www.manualslib.com/manual/306030/Parker-Fly.html?page=3 [read].
28. Parker Nite-Fly Player's Guide, ManualsLib 306034. https://www.manualslib.com/manual/306034/Parker-Fly.html [read].
29. Parker manuals on zZounds: https://c3.zzounds.com/media/fly_manual-eab53373ccd0b0884750b07d863aa866.pdf and https://cf3.zzounds.com/media/nitefly_players_guide-3d0230061f580884f063866bf677168b.pdf [blocked] (403); figures (2 mm / 1.5 mm action; 10–13" conical) from [snippet].
30. Wikipedia, "Parker Fly" and a Ken Parker article. https://en.wikipedia.org/wiki/Parker_Fly [snippet].
31. Gotoh 510 listings: Thomann, 510TS-FE1 37 mm (block 37 × 64 mm), https://www.thomann.co.uk/gotoh_510ts_fe1_st_style_37mm_trem_c.htm ; Banzai Music, NS510TSFE1G (637 g), https://www.banzaimusic.com/gotoh-tremolo-ns510tsfe1g.html ; Amplified Parts, 510TS-FE1 (42 × 64 mm), https://www.amplifiedparts.com/products/bridge-gotoh-510ts-fe1-tremolo-chrome [snippet].
32. StewMac, routing template set for the traditional Strat tremolo, sheet i-2270. https://www.stewmac.com/globalassets/video-and-ideas/online-resources/routing-and-templates/tremolo-routing-template-instructions/routing-template-set-for-traditional-strat-tremolo [snippet] this round; read in full in [L5].
33. Lollar Pickups blog, "Size does matter" (2018). https://www.lollarguitars.com/blog/2018/01/size-does-matter/ [snippet].
34. Home of Tone, "Short shaft or long shaft for my Les Paul". https://www.homeoftone.co.uk/blogs/news/short-shaft-or-long-shaft-for-my-les-paul-which-will-i-need [snippet].
35. StewMac, "CTS Control Pots". https://www.stewmac.com/electronics/components-and-parts/cts-control-pots [snippet].
36. Next Gen Guitars, CTS A500K long split-shaft pot. https://nextgenguitars.ca/products/cts-a500k-long-split-shaft-pot.html [snippet].
37. Mini toggle data: Carling mini toggle (shop.app), https://shop.app/products/8023520968949/carling-mini-toggle-switch-3pdt ; TE Connectivity 1-1825137-5 datasheet, https://datasheets.globalspec.com/ds/TE-Connectivity/1-1825137-5/e157bace-7475-4f34-899c-cc7e4f326492 ; McMaster-Carr miniature toggle switches, https://www.mcmaster.com/miniature-toggle-switches [snippet].
38. StewMac, "Amana Tool Round-Over Router Bits". https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/routers-and-bits/amana-tool-round-over-router-bits [snippet].
39. Unofficial Warmoth forum, "Edge radius on contoured Tele bodies". https://www.unofficialwarmoth.com/threads/edge-radius-on-contoured-tele-bodies.36200/page-2 [snippet].
40. Offset Guitars forum, "Rollover on Belly Carve (3.6 lb Alder JM Body)". https://offsetguitars.com/forums/viewtopic.php?p=1806348 [snippet] (title only).
41. FindMyGuitar, Eric Clapton Stratocaster vs American Original '60s Jazzmaster. https://findmyguitar.com/compare/Fender-Eric-Clapton-Stratocaster-vs-Fender-American-Original-60s-Jazzmaster-comparison.php [snippet].
42. Electric Herald, "Guitar DXF" listings and FAQ. https://electricherald.com/shop/guitar-dxf-fender-stratocaster-57 , https://www.electricherald.com/?p=7482 (Jazzmaster), https://www.electricherald.com/faq/ [snippet].
43. Hotmart, "Electric Guitar Plans Collection 3.0". https://hotmart.com/en/marketplace/products/electric-guitar-plans-collection-2-0/N85851973B [snippet].
44. TDPRI, "P90 Cavity Depth On A Thinline". https://www.tdpri.com/threads/p90-cavity-depth-on-a-thinline.681894/post-7258558 [blocked] (redirects to a paid bot gateway); figure from [snippet].
45. The Fretboard (UK), Les Paul Junior P-90 comment. https://www.thefretboard.co.uk/discussion/comment/1920659/ [blocked] (403); figure from [snippet].
46. Guitarchalk, "Gibson Les Paul Junior dimensions". https://www.guitarchalk.com/gibson-les-paul-junior-dimensions/ [snippet] (0.85" P-90 height; not used in the table).

**Our files (read):**
- [L1] `runs/2026-10-25-offset-fly/template/guitarshape/hardware.py`
- [L2] `template/guitarshape/carve.py` (`stats`: kg = volume × density + `neck_hardware_kg`) and `checks.py` (`weight_lb`)
- [L3] `runs/2026-10-25-offset-fly/offset-fly.json` (`max_weight_lb` 6.5, `neck_hardware_kg` 1.55), `brief.md` and `agents/block-full.md` (R5, R13)
- [L4] `runs/2026-10-25-offset-fly/TODO.md`
- [L5] `runs/2026-10-25-offset-fly/drawings/research/gotoh-p90-controls.md`
- [L6] `runs/2026-10-25-offset-fly/drawings/horn/horn_options.json` (outline area 852–870 cm²)
