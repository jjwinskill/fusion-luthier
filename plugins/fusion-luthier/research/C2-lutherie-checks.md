# C2: Lutherie checks that end up in the cut files

Researcher C2, round two, 13 Dec 2026. Scope: things that must be right in the Fusion model before the shop cuts the body, because they can't be fixed afterwards. Fretting, setup, finishing technique and wiring are out of scope unless they set a dimension.

**Conventions.** Design frame as in the playbook: x = 0 on the strings (bass side negative), y = 0 at the theoretical scale point, neck toward −y. Fusion y = −design y. Back of the body is z = 0, top of the blank z = 44 mm. "[n]" points to Sources (section 5). Tags: **[read]** opened and read, **[snippet]** search excerpt only, **[blocked]** wouldn't open. "My judgement" or "estimate" marks numbers no source gives. Hiscock's and Koch's books are not cited: I read no passage from either.

---

## 1. Summary (most important first)

1. **String-height stack-up: conflict.** With a 15.9 mm pocket, the 1° pitch, the carved top at 42.94 mm and a normal 25 mm heel, the fret plane sits about **14.7 mm above the top at the saddles**. A Strat-type bridge wants it level with its saddle tops at their lowest setting [3]: about **8.6–10.3 mm** for the Gotoh (estimate from Gotoh's drawing [2]). The strings would need to sit 16.8–18.2 mm above the top, about **3–5 mm more than the bridge can give**. Shimming can't fix it, because a heel shim adds angle and makes it worse. The fix is in the cut: a **pocket about 19.5–20.5 mm deep** with a 25 mm heel, or a heel about 5 mm thinner than the neck allows. Cut deep: a too-deep pocket takes a full-length veneer shim, while a too-shallow one has to be re-routed. Final numbers wait on measuring the real bridge (section 2.2).
2. **The trem routes don't fit the Gotoh: conflict.** The Gotoh's block is **64 mm** wide (drawing [2]). The playbook's block pocket is 57 mm, and its slot ends 4.4 mm short of the block's rear face, before any dive swing. The project's own `clashes.json` already flags both (`g_block_vs_pocket` [64, 57]; `g_block_past_slot` 4.4). Every trem route also has to be positioned from the **stud line at y = −6.35 mm** (25-1/4" from the nut [1]), not from y = 0.
3. **The mini toggle won't mount through 5–6 mm of wood: conflict.** A mini toggle has 7.9–8.7 mm of thread [15]. Washer and nut take about 3 mm, so the wood can be at most about 4.5–5.5 mm, and less if an inner nut is used. Add a **round relief pocket from the back** at the toggle that leaves 3.2 mm of wood. The CNC (computer numerical control) router can cut it in the back setup. The long-bushing pots are fine (19 mm bushing).
4. **The neck-to-bridge pickup wire hole can't be drilled straight: needs model features.** With 19 mm flat route floors, a 1/4" (6.35 mm) bit has to start at least 14.4° steep to stay under the top. It then arrives about 4 mm below the bridge route's floor. Add a hidden **wire well** (a deeper pocket inside each pickup route, under the cover). The bridge-pickup-to-cavity hole and the ground hole drill fine by hand.
5. **Stud line, saddle travel and pickup depth: measure the parts.** The stud line at y = −6.35 mm matches StewMac's template [1] and our own bridge drawing tool. But the low E needs its witness point about 9.9–11.4 mm behind the studs, which is at or past my estimate of the Gotoh's rear limit (about 10.6 mm). Measure the real saddle travel before fixing `stud_y`. Pickup route floors depend on finding 1: with today's stack the 19 mm routes are 3–8 mm too deep, and with the corrected stack the bridge stays at 19 mm and the neck should go to about 21 mm.

Also: use a **barrel jack** (Switchcraft 151 type, 15/32–1/2" (11.9–12.7 mm) bore) for the 45° side jack, not a #11 on an edge plate. **Mask** the pocket, the cover rebates, the insert holes and the control holes for finish, and drill the pot holes 10 mm. Balance looks fine: the estimated centre of mass sits about 200 mm toward the bridge from an upper strap button at about the 12th fret.

---

## 2. Findings by topic

### 2.1 Bridge placement and intonation

**Rule.**
- StewMac's Strat trem template sheet i-2270 [1] [read] is written for 25-1/2" (647.7 mm) scale. It puts the template's line **25-1/4" (641.35 mm) from the front of the nut**. Its two countersunk holes mark the outer Fender pivot screws, or "the pivot posts of a Wilkinson/Gotoh vibrato". So the stud line sits **6.35 mm in front of the theoretical scale point**, and the saddles take up compensation behind it.
- Same sheet: rear spring cavity 5/8" (15.9 mm) deep; block cavity to within 3/16" (4.8 mm) of the top; claw screw holes 7/16" (11.1 mm) from the back, drilled with a long 7/64" (2.8 mm) "aircraft" bit; ground wire soldered to the claw [1].
- **Compensation for 25.5" with 10–46 strings** (no manufacturer table found):
  - high E about **1.5 mm** (1/16") and low E about **4.5 mm** (3/16") behind the scale point, from a forum rule of thumb [18] [snippet];
  - a university physics handout puts the low E saddle **3.0–4.0 mm** behind the high E [18] [snippet];
  - electric saddles often fall into two groups, plain and wound strings [18] [snippet];
  - Fender says to start the high E saddle at the measured scale length, nut to saddle centre [17] [snippet; page blocked].
  - I use **high E +1.5 to +2.5 mm** and **low E +3.5 to +5.0 mm** as the range to provide.
- The low E is the string that runs out of rearward travel:
  - Haze Guitars on Strats: the bottom string sometimes won't go back far enough, and you can shorten or remove the saddle spring for a little more travel [7] [read];
  - forum threads on Gotoh and other trems say the same [19] [snippet].
- **Gotoh's own data** [2] [read, drawing image]:
  - studs M6 × 23.5 mm in knurled inserts Ø10 × 22.5 mm, 56 mm apart;
  - plate 2.6 mm thick and 40 mm long, from 3.8 mm in front of the stud line to 36.2 mm behind it;
  - saddles 10.8 mm wide, 20 mm long, 6 mm tall;
  - block 64 mm wide × 42 mm tall (37 mm option);
  - **no saddle travel and no saddle height range** on the drawing. The g-gotoh.com PDF (Portable Document Format) version wouldn't decode here [2].
- Round zero's reading of the same drawing: saddle front edges drawn **5.6 mm (high E) to 8.1 mm (low E) behind the stud line** (`drawings/research/gotoh-p90-controls.md` [36]).

**How our layout defines it.**
- `drawings/make_bridge_compare.py` labels y = 0 "saddle line: 25.5 in scale" and sets `GOTOH["stud_y"] = -6.35` [37]. So **y = 0 is the uncompensated scale point**, 647.7 mm from the nut face, not where the saddles end up.
- The playbook's "nut about 647.7 mm from the saddles (before compensation)" (section 2.1) means the same thing. I suggest rewording it to "y = 0 is the theoretical scale point; the studs sit at y = −6.35 mm".
- **The stud position needs an offset from y = 0** (−6.35 mm). Our studs aren't in the Fusion model yet: `s02_blank_layout.py` has no stud holes [37].

**Arithmetic.**
- Stud line: 647.7 − 641.35 = 6.35, so design y = −6.35 mm (Fusion y = +6.35 mm), x = ±28 mm.
- Where each witness point (the string's contact point on the saddle) needs to be, measured behind the stud line:
  - high E: 6.35 + 1.5…2.5 = **7.9–8.9 mm**;
  - low E: 6.35 + 3.5…5.0 = **9.9–11.4 mm**.
- Against Gotoh's drawn positions (5.6 / 8.1 mm), every saddle needs to move back 1.8–3.3 mm.
- Rear limit (estimate from the drawing): plate rear edge 36.2 − rear lip 2.6 − compressed spring about 3 − saddle 20 ≈ **10.6 mm** behind the studs for the saddle's front edge. The low E sits at or past that limit, unless the string's contact point is behind the front edge. The high E has about 5 mm spare toward the front, where the limit is about 2–3 mm behind the studs.
- **If the measured rear limit is short by Δ, move the stud line toward the tail by Δ** (for example −6.35 → −5.0). The high E then needs 6.5–7.5 mm, still inside its range.

**Check in Fusion.**
- Parameters: `stud_y` (design −6.35, from the measured part), `stud_sp` = 56.
- A script measures the nut plane (Neck component, x = 0) to the stud sketch points with `app.measureManager.measureMinimumDistance(a, b)` [A2·27]. Target: 641.35 mm, or 647.7 − abs(`stud_y`), ±0.2 mm.
- Saddle-envelope row in the check table: the needed witness range (high E 7.9–8.9, low E 9.9–11.4 mm behind the studs) must lie inside the measured saddle travel minus 0.5 mm at each end.

**What it changes.**
- New parameters `stud_y`, `stud_sp`.
- Two stud holes (section 2.5).
- **All trem routes referenced to `stud_y`**: slot, block pocket, spring cavity, plate seat, arm-socket notch.
- Replace `trem_block_w` / `trem_block_l` (57 / 24) and `trem_slot_w` / `trem_slot_l` (78 / 14):
  - the 64 mm block needs a through route at least 66–72 mm wide;
  - its rear face is about 28.7 mm behind the studs at the plate (design y +22.35), against our slot's end at y +18;
  - in a 12° dive the bottom of a 37 mm block swings about 8 mm toward the tail.
  - Round zero's stud-relative estimate is a starting point: top route 68 × 23.5 mm from +11.5 to +35, rear block cavity 72 wide from +8 to +42, plus the arm-socket notch on the treble side [36]. Confirm it on the real bridge.
- Plate seat: `hardware.py` uses a plate footprint ±22 mm about y = 0. The real plate runs from design y −10.15 to +29.85, and the arm boss reaches x = +46.75. The flat seat must cover that whole footprint.
  - In a dive, the plate's front edge (3.8 mm ahead of the knife edge) dips about 3.8 × sin 12° ≈ 0.8 mm. Keep at least 1 mm under it (my judgement).

**Status.**
- Stud line: OK as planned (−6.35), but not yet in the model.
- Saddle travel: **needs a real-part measurement**.
- Trem route sizes: **conflict with our numbers**.

### 2.2 String-height stack-up

**Method.**
- The fret plane is a straight line on the fret crowns. Extend it to the saddle line and take its height above the carved top there: H_fp.
- The string runs straight from the nut to the saddle. At the 12th fret, halfway, its height above the fret plane is the average of its heights at the nut and at the saddle. So the height needed at the saddle is **h_sad = 2·a12 − h_nut**.
  - a12, the 12th-fret action: StewMac gives **1.2–1.6 mm (3/64–4/64") high E and 1.2–2.0 mm (3/64–5/64") low E** [5] [read]. Fender's table gives 4/64" (1.6 mm) both sides for 9.5–12" radius, and 5/64 / 4/64" for 7.25" [16] [snippet].
  - h_nut: StewMac's nut clearance over fret 1 is .007–.020" (0.18–0.51 mm) [5] [read].
  - So **h_sad ≈ 2.1–3.5 mm**.
- **The bridge datum.** A Luthiers Forum builder: with most Strat bridges, the string plane should just reach the top of the saddles at their lowest setting, leaving room to raise the action [3] [read]. So aim for **H_fp ≈ S_min**, the string height above the top with the saddles all the way down.
- **Gotoh S_min and S_max (estimate; not on the drawing [2]).**
  - Plate 2.6 + saddle 6.0 = **8.6 mm** above the plate's underside with the saddles down.
  - Floating, the plate sits about 1–1.7 mm up at the saddle line (Fender floats 1/8" (3.2 mm) at the rear [16] [snippet]; StewMac blocks at 3/32" [5]), so **S_min ≈ 8.6–10.3 mm**.
  - The height screws add maybe 3–5 mm, and the studs can lift the whole bridge a few mm. So S_max ≈ 12.6–14.3 mm before raising the studs.

**Our numbers.**
- H_fp = (t_blank − pocket_d) + heel_thk + fret_h + L·tan(pitch) − z_top(saddle), where:
  - heel_thk is maple plus board at the heel's body end;
  - L = 176 mm, from the heel's body end (design y −176, the pocket's closed end in `s02`) to y = 0;
  - tan 1° = 0.01746, so L·tan(pitch) = 3.07 mm.
- Today: (44 − 15.9) + 25 + 1.45 + 3.07 − 42.94 = **14.68 mm**.
- Strat reference (0°, flat 44.45 mm top, 15.9 mm pocket, about 25.4 mm heel, 1.2 mm frets): 25.4 + 1.2 − 15.9 = **10.7 mm**. That's about what Strat saddles at their lowest give, which is why Fender's numbers work.
- Ours is **4 mm higher** than that reference. It comes from the 1° pitch over 176 mm (3.07), the carve leaving the top 1.06 mm below the datum at the saddles, and the taller jumbo frets (0.25).
- Needed string height above the top at the saddles: 14.68 + 2.1…3.5 = **16.8–18.2 mm**. Against S_max of about 12.6–14.3, that's **short by about 2.5–5.6 mm**.
- Why 25 mm for the heel: the neck's depth near the heel is about 23–23.7 mm (d12 22.4–22.9, playbook 2.2, growing slightly toward fret 16.6). The 1° wedge removes 1.26 mm over the 72 mm heel, so a heel 25 mm thick at its body end is about 23.7 mm at the arc, which blends into the neck.

**H_fp (mm) by pocket depth and total heel thickness** (computed; the last column is wood under the pocket floor, target ≥ 24, fail < 18):

| pocket_d | heel 22 | heel 23 | heel 24 | heel 25 | heel 26 | wood under floor |
|---|---|---|---|---|---|---|
| 15.9 | 11.68 | 12.68 | 13.68 | **14.68** | 15.68 | 28.1 |
| 17.5 | 10.08 | 11.08 | 12.08 | 13.08 | 14.08 | 26.5 |
| 18.3 (Warmoth's ".720 mod" [35]) | 9.28 | 10.28 | 11.28 | 12.28 | 13.28 | 25.7 |
| 19.5 | 8.08 | 9.08 | 10.08 | **11.08** | 12.08 | 24.5 |
| 20.0 | 7.58 | 8.58 | 9.58 | **10.58** | 11.58 | 24.0 |
| 20.5 | 7.08 | 8.08 | 9.08 | **10.08** | 11.08 | 23.5 |

- Targeting H_fp of about 10–11 mm (S_min plus 0–1 mm, so the saddles have travel both ways) gives **pocket 19.6–20.3 mm with a 25 mm heel**, leaving 23.7–24.4 mm under the floor. Or keep 15.9 and make the heel 20.3–21.3 mm, which is thinner than the neck there, so not practical.
- **Shimming doesn't help.** A shim under the heel's body end adds angle and raises H_fp. The only shim that helps is a full-length flat one, and it raises the neck. So the asymmetric rule is: **cut the pocket at the deep end of the window**. A veneer shim can raise a too-deep pocket later; deepening a finished pocket means re-routing.
- The 1° pitch stays as settled. This is a check on the pocket and heel depths only.

**Check in Fusion.**
- A read-only script ray-casts the carved top at (0, 0) with `root.findBRepUsingRay` [A2·25]. Lengths come from `des.userParameters.itemByName(n).value × 10` (cm to mm; angles are in radians). It prints H_fp and the needed string height, and passes if `sad_min − 0.5 ≤ H_fp ≤ sad_max − h_sad_hi`.

```python
zf  = P('t_blank') - P('pocket_d')
Hfp = zf + P('heel_thk') + P('fret_h') + (-P('heel_end_y')) * math.tan(A('pitch')) - z_top(0, 0)
need = (Hfp + P('h_sad_lo'), Hfp + P('h_sad_hi'))
ok = P('sad_min') - 0.5 <= Hfp <= P('sad_max') - P('h_sad_hi')
```

- Visual check: a centreline Section Analysis with the Neck component (heel, board and fret crown bodies) and a Gotoh dummy set to the measured saddle heights. Draw the string line from the nut to the saddle and measure it at fret 12.

**What it changes.**
- Parameters: `pocket_d` (start 19.5–20.5, final after measuring the bridge), `heel_thk` (neck 2.2; start 25), `fret_h` (1.45; about 1.2–1.3 after levelling), `h_sad_lo` / `h_sad_hi` (2.1 / 3.5), `sad_min` / `sad_max` (measured), `heel_end_y` (−176).
- Check-table row "stack-up".
- The playbook's "under the pocket floor ≥ 24" check becomes 23.5–24.5 mm, still above the 18 mm fail line.

**Status.** **Conflict with our numbers** (15.9 mm pocket), and **needs a real-part measurement** (Gotoh S_min / S_max).

### 2.3 Pickup height against route depth

**Rule.**
- **Soapbar size** (round zero, from Lollar's diagram [36]): cover 85.6 × 34.8 mm, **16.5 mm tall**; **20.8 mm** overall from the pole tops to the pole-screw tips below the baseplate; poles about 1.3 mm above the cover; mounting screws 19.8 mm apart (21.1 mm F-spaced), through the cover between poles 2–3 and 4–5.
  - Seymour Duncan's Vintage P90 at StewMac: 83.8 × 32.5 × **18.79 mm including the baseplate**, height screws included [10] [read].
- **Mounting.** Soapbars body-mount with wood screws through the cover [9] [read]. Height is set by springs, foam or tubing under the pickup. That's common practice; none of the pages I read names the material. Josh drills the two screw pilots by hand (TODO).
- **Pole gap**, string fretted at the last fret, measured from the string's underside to the pole top:
  - Seymour Duncan: start at **3/32" (2.4 mm)** [8] [read];
  - Lollar: about 1/8" (3.2 mm) for non-adjustable poles, closer for adjustable poles [9] [read];
  - Fralin: 1/8" bass, 1/16" treble for P-90s [20] [snippet; page blocked];
  - Gibson humbuckers: 3/32" bass, 1/16" treble [21] [snippet].
  - Working range: **g = 1.6–3.2 mm**.

**Formula.**
- floor_z = Z_fp(y_pu) + h_sad·(y_pu − y22)/(0 − y22) − g − p − H_below − s
- Route depth from the datum: **D = t_blank − floor_z**.
- Terms:
  - Z_fp(y) = z_top(saddle) + H_fp + y·tan(pitch) (y is negative toward the neck);
  - y22 = −181.75 mm, the 22nd fret: the fretted string touches it and rises to h_sad at the saddle;
  - p = pole height above the cover (0–1.5 mm);
  - H_below = cover top to the pickup's lowest point, about 19.5 mm (Lollar 20.8 minus 1.3 mm of pole);
  - s = compressed spring or foam height, which should sit at 3–8 mm (my judgement).
- On a carved top the route floor is flat at an absolute z. The carve only sets how much of the cover shows and where its rim sits against the surface.

**Results** (nominal g 2.4, p 0.75, h_sad 2.8; carved top about 42.9 mm at the bridge pickup and 42.5 mm at the neck pickup, estimated):

| Stack | Pickup | Cover top above the carved top | Rim below the top | Floor depth window from the datum |
|---|---|---|---|---|
| Today (H_fp 14.7) | bridge (y −44) | 12.9 mm | 3.6 mm | **10.7–15.7 mm** |
| Today | neck (y −140) | 10.2 mm | 6.3 mm | **13.8–18.8 mm** |
| Pocket ~19.6–20.3, heel 25 (H_fp 10.3–11) | bridge | 8.5–9.2 mm | 7.3–8.0 mm | **14.4–20.1 mm** |
| same | neck | 5.8–6.5 mm | 10.0–10.7 mm | **17.5–23.2 mm** |

- With today's stack, the 19 mm routes are 3–8 mm too deep. The pickups would ride on 8–11 mm of spring, and the bridge cover's rim nearly shows.
- With the corrected stack, **19 mm suits the bridge pickup** and **about 21 mm suits the neck pickup**. The 1° tilt and the string's rise toward the saddle put the neck pickup about 3 mm lower than the bridge pickup.
- Cut at the deep end: foam or shims fix a deep floor, but a shallow floor means re-routing.

**Check in Fusion.** A script ray-casts z_top at each pickup centre and seat corner, computes floor_z for the full g / p / h_sad range, and prints the window beside `pu_d_neck` / `pu_d_bridge`. Pass: the cut floor sits inside the nominal window, and the cover rim stays at least 2 mm below the surface (my judgement).

**What it changes.** Split `pu_d` into `pu_d_neck` and `pu_d_bridge`, each driven by the stack formula (start 21 / 19 mm). Add the check row. Pickup mounting-screw length ≈ cover top to floor + 10 mm of thread (my judgement).

**Status.** **Conflict** while the stack stays at 15.9 mm, OK once the stack is fixed. **Measure the pickups bought** (cover height, overall height, spring length).

### 2.4 Wire paths and grounding

**Paths.**
- Neck pickup → bridge pickup → control cavity (two hand-drilled holes).
- Toggle and pots sit over the cavity, so they need no channel.
- The side jack bore is its own channel.
- Ground: spring claw → control cavity.
- TODO already says Josh drills the channels by hand. A 3-axis machine can't drill sideways, and a top-routed channel would show on a carved top with no pickguard.

**Drill-access rule** (my geometry):
- The bit enters a route from above and rests on the route's far top edge, so it can only slope down from the entry wall. Its axis passes r above that edge (r = bit radius).
- Lower bound: to keep c mm of wood over the hole at the entry wall, the slope **s ≥ (2r + c) / L1**, where L1 is the lever, the route's length along the drill direction.
- Upper bound: to arrive above the target's floor z_tf, **s ≤ (z_edge − z_tf) / (L1 + L2)**, where L2 is the distance between the routes.
- The hole is drillable only if the lower bound is below the upper bound.

| Channel | Bit | L1 / L2 (mm) | Window | Result |
|---|---|---|---|---|
| Neck → bridge pickup, floors at z 25 (19 mm) | 1/4" (r 3.18), c 3 | 36.5 / 59.5 | needs s ≥ 0.256 (14.4°), allows ≤ 0.182 (10.3°) | **not drillable** |
| same, 3/16" (r 2.38) | | | ≥ 0.213 vs ≤ 0.182 | not drillable |
| same, with a wire well to z 15 in the bridge route | 1/4" | | 0.256–0.286 (14.4–16.0°) | drillable, narrow |
| Bridge pickup → control cavity (treble-rear corner of the route toward the cavity's bass-front corner) | 1/4" | 31.6 / about 45 | 0.296–0.464 (16.5–24.9°); arrives at about z 23, cavity spans z 0–35 | **drillable** |
| Ground: spring cavity ↔ control cavity, from inside the control cavity (shank on its far back edge) | 1/8" | 62 lever / 29–37 wall | rises about 9°, arriving at about z 14, spring cavity is 18 deep | **drillable** |

- The bridge-to-cavity path passes clear of the stud insert (x 28), the arm-socket insert (about x 39, y +19) and the plate route.
- It arrives beside the volume pot, so drill before fitting the pots.

**Sizes.**
- 1/4" (6.35 mm) for the pickup leads (braided single-conductor leads [10]) and 1/8"–3/16" (3.2–4.8 mm) for the ground wire. Common practice, not sourced.
- Long bits: StewMac uses a 12" (305 mm) 7/64" aircraft bit for the claw holes [6] [read]. Use the same kind for the channels.

**Shielding and the cover rebate.**
- Copper foil tape with conductive adhesive is about **0.065–0.075 mm (2.6–3 mil)** thick in total, doubled at overlaps [32] [snippet]. No shielding-paint thickness was found.
- Neither changes cavity sizes. On the cover ledge it adds about 0.07–0.15 mm.
- **Rebate depth = cover thickness + tape on the ledge + finish if not masked** (about +0.1–0.2 mm for a flush cover).
- A #4 cover screw (2.8 mm) on a 6 mm ledge leaves about 1.6 mm of wood each side of its hole. 7–8 mm suits screwed covers better (my judgement, against B2's ~6 mm).

**Check in Fusion** (scriptable, read-only):
1. Model each channel as a sketch line: entry point E on the route wall, direction d, radius r.
2. **Access:** cast `findBRepUsingRay` from E − 0.1·d backward along −d, and from 4 points offset ±r around the axis. No ray may hit the body: the shank's path must be air.
3. **Cover:** sample 10 points along the hole and ray-cast up (+Z). z_top − (z + r) ≥ c (3 mm).
4. **Target:** the forward ray from E hits its next face at the target route's or cavity's wall, inside its footprint and above its floor + r.
- `TemporaryBRepManager.createCylinderOrCone` (UNVERIFIED signature) can make a scratch cylinder for an interference test against inserts and other routes.

**What it changes.**
- A new top route **`TOP_wire_well_bridge`**: about 12 × 20 mm inside the bridge route footprint at its front wall, to z 15 (29 mm from the datum), at a pickup end away from the mounting screws. A matching well in the neck route is optional.
- Both wells are hidden by the covers.
- Channel lines in a "Checks" component, marked "drill by hand".
- Check rows for each channel. Cover ledge 7–8 mm wide where screws go.

**Status.** Neck-to-bridge: **conflict** (add the well). Bridge-to-cavity and ground: OK as planned (by hand).

### 2.5 Hole sizes for the cut file

| Hole | Size | Depth / note | CNC or by hand | Source / status |
|---|---|---|---|---|
| CTS long-bushing pots (3/8-32, 19.05 mm bushing) | Book size **3/8" (9.53 mm)**, "very tight"; drill **10 mm** (or 25/64", 9.9 mm) for finish | Through 5–6 mm of wood. **No counterbore.** Arithmetic: 19.05 − 6 (wood) − about 4.2 (washer, nut, 1 thread) ≈ 8.8 mm below the wood for an inner nut and washer, so the pot hangs about 21.5 mm below the lid's underside. With `cav_d` 35 that's z ≈ 13.5, clear of the cover. | CNC from the top | [36] VERIFIED 3/8"; [25] snippet "tight". OK |
| Pot anti-rotation lug | 3 mm (1/8") blind hole 10.4 mm from the bushing centre, or snap the lug off | The lug stands 2.0 mm proud; drill it from inside the cavity | CNC from the back, or by hand | [36] (CTS industrial sheet). OK |
| 3-way mini toggle (on-on-on) | **1/4" (6.35 mm)**; drill 6.5 mm for finish | Thread 5/16"–11/32" (7.9–8.7 mm); cavity 9/16" (14.3 mm). Washer about 0.8 + nut about 2.0–2.4 + 1 thread leaves at most about 4.5–5.5 mm of wood. **Add a back relief Ø18 mm to leave 3.2 mm.** | CNC: hole from the top, relief from the back | [15] snippet. **Conflict** with the 5–6 mm lid |
| Side jack, recommended: **Switchcraft 151 / Allparts EP-0151** mono "thick panel" long-threaded barrel jack | Single **15/32" (11.9 mm)** hole (Switchcraft); retailers say 1/2" (12.7 mm) | Panels up to 1.25" (31.75 mm), at least 7/16" (11.1 mm). Our edge-to-cavity wood is 16.6 mm. 60 × 16 mm, 16.5 g. The outer nut and washer (about 16 mm) need a flat **spot face Ø18–19 mm square to the bore** on the 45° edge. | By hand: bore at 45°, Forstner spot face | [12] read, [13][14] snippet. Measure the part |
| Side jack, alternative: Switchcraft #11 long-thread (L11) | 3/8" (9.53 mm) | Panel at most 0.25" (6.35 mm) [36], so 16.6 mm of wood needs an outside counterbore of about Ø19–22 mm, about 10–11 mm deep, with a cup or ferrule. More hand work. | By hand | [11] read, [36] |
| Side jack, rejected: Electrosocket / edge plate | — | A flat plate won't seat on a carved 45° edge. The design file's "Switchcraft #11 jack on an edge plate" note needs changing. | — | Brief. **Conflict** with the design-file note |
| Schaller S-Lock strap buttons | Pilot = screw root (StewMac rule [6]): S 2.4 / **M 3.0** / L 3.2 mm | Depth = screw length + 2 mm (M: 22 + 2). The 12 mm button needs a **flat spot face Ø13–14 mm** square to the screw on the carved horn and tail. | By hand (on the carve) | [36] VERIFIED screw sizes; OK |
| Cover-plate screws (#4, 2.8 mm) | **1/16"–5/64" (1.6–2.0 mm)** in alder | 10–12 mm deep in the ledge | CNC can spot them; drill by hand through the cover | [25] snippet; OK |
| Gotoh stud inserts (Ø10 × 22.5 mm knurled) | **9.5–9.8 mm** (reports: Warmoth 0.388" (9.86 mm) for the 510; 9.5 / 9.7 mm on other routes) | **24 mm** from the plate seat (insert flush), 56.0 mm apart at `stud_y`. Press in after finishing. | **CNC from the top** (vertical; precise spacing) | [2] read; [36] snippet sizes. **Measure the insert** |
| Spring claw screws | **7/64" (2.8 mm)** pilot, 7/16" (11.1 mm) from the back | Through the spring cavity's front wall with a 12" aircraft bit | By hand | [1][6] read; OK |
| Neck screws | Body clearance **3/16" (4.8 mm)**, slightly countersunk on the back; neck pilot 1/8" (3.2 mm), 3.6 mm in roasted maple | Neck pilots drilled through the body by hand (playbook 2.4) | Body holes by CNC | [6] read; OK |
| Ground wire | 1/8"–3/16" | See 2.4 | By hand | OK |

**Check in Fusion.**
- Parameters `pot_hole_d` 10, `toggle_hole_d` 6.5, `insert_d` (measured), `insert_depth` 24, `toggle_relief_d` 18, `lid_toggle` 3.2.
- Holes are sketch circles on the top datum, cut by distance; the relief sits on the back datum.
- A ray-cast lid probe at each pot and the toggle: pots 3.2–6 mm; **toggle ≤ 4.5 mm** (target 3.2).

**What it changes.** Group 12 (holes) gets the stud inserts, pot and toggle holes, the toggle relief and the pot lug holes. The side jack becomes a 12 mm bore + spot face, "by hand". The design file's jack note changes.

### 2.6 Finish allowance

**Rule.**
- Measured nitro builds reported by builders: about **0.06–0.1 mm (0.0025–0.004") after buffing**; one forum post puts Martin's regular lacquer at 0.18–0.2 mm (0.007–0.008") [33] [snippet].
- Polyurethane goes on in thicker coats [33] [snippet]. I found no measured number.
- Finish builds on every face, so a hole or pocket **shrinks by 2·t_f** across.
- Kit instructions say to **mask the neck pocket**, pressing the tape tight to the edges, and warn that lacquer makes the neck fit tighter and chips. Some builders never mask; others mask after the colour coats [34] [snippet].
- B3 found a neck fit target of "drop in, or a little snug" (playbook 2.4).

**Arithmetic.** With t_f of 0.1–0.25 mm, the pocket loses 0.2–0.5 mm of width. Our `pocket_clr` is 0.05 mm a side (0.1 mm total), so the neck would no longer go in.

**The rule to adopt (masking, not allowance)** for the depth table:
- **Mask:** pocket floor and walls; the heel; the stud insert holes; the cover rebates (ledge floor and walls); the pot and toggle holes (plug them); the jack's spot face.
- **Drill oversize instead of masking:** pot holes 10 mm, toggle 6.5 mm.
- **Fine with finish:** strap and cover screw pilots.
- Anything not masked: add `finish_t` (0.15 mm for nitro, 0.3 mm for poly; my judgement) per face to hole diameters and to cover clearance.

**Check in Fusion.** A `finish_t` parameter, used only by unmasked features. A "mask" column in the depth table (playbook 1.12).

**Status.** OK as planned, with the masking rule added.

### 2.7 Balance and neck dive

**Weights** (all [snippet]; weigh the real parts):
- Strat-type maple neck without tuners 555–580 g [30];
- a six-piece Gotoh locking tuner set about 220 g [29];
- Gotoh NS510TS-FE1 (steel block) 637 g [28] (the 37 mm block is a little lighter);
- P-90 soapbars about 130–230 g [31].
- Body: 2.86 kg (6.3 lb, draft 10, TODO).

**Rule.**
- Neck dive happens when the centre of mass falls out along the neck rather than between the two strap points [27] [snippet].
- Warmoth: guitars may dive if the neck-side button isn't around the 12th fret [26] [snippet]. A forum view: near the 12th fret, a normal guitar would struggle not to balance [27] [snippet].
- No published numeric pass rule was found.
- My statics rule: project the centre of mass onto the line from the upper button A to the tail button B. With **t = (CoM − A)·(B − A) / |AB|²**, pass if **0.25 ≤ t < 1**. The 0.25 margin is my judgement.

**Our estimate** (point masses in the design frame):

| Part | kg | y (mm) |
|---|---|---|
| body | 2.86 | −68.5 (outline centroid) |
| Gotoh | 0.60 | +10 |
| springs and claw | 0.10 | −45 |
| 2 × P-90 | 0.30 | −92 |
| electronics and cover | 0.15 | +40 (x 96) |
| neck | 0.59 | −466 (estimate: shaft, heel, board, frets, rod, headstock) |
| tuners | 0.22 | −740 |
| strings and screws | 0.08 | −200 |

- Total **4.9 kg (10.8 lb)**. Centre of mass at about **(−2, −137)**, beside the neck pickup.
- Upper button A on the back of the bass horn at (−95, −315). That's fret 12.5; the horn reaches y −330, fret 11.7. Tail button B at (61, 108).
- **t = 0.44**: about 200 mm along the strap line from A. With a neck 0.2 kg heavier and tuners 0.15 kg heavier, t = 0.38. **Pass.**
- The upper button can sit anywhere from fret 11.7 to 12.5 on the horn's back. That's right at Warmoth's 12th-fret guideline.

**How to compute it in Fusion** (read-only script; `getPhysicalProperties` and `centerOfMass` are from A2, the property name still UNVERIFIED):

```python
rho = {'Body': 0.45, 'Neck': 0.68, 'Fretboard': 0.80}            # g/cm3, per component
pts = [('tuners', 0.22, (0, 74.0, 0)), ('Gotoh', 0.60, (0, -1.0, 4.3))]   # kg, cm, Fusion frame
M = 0; S = [0, 0, 0]
for occ in root.allOccurrences:
    for b in occ.bRepBodies:                                    # proxies: root coordinates
        r = rho.get(occ.component.name)
        if r is None: continue
        pp = b.getPhysicalProperties(adsk.fusion.CalculationAccuracy.HighCalculationAccuracy)
        m = pp.volume * r / 1000; c = pp.centerOfMass
        M += m; S = [S[0] + m*c.x, S[1] + m*c.y, S[2] + m*c.z]
for _, m, (x, y, z) in pts:
    M += m; S = [S[0] + m*x, S[1] + m*y, S[2] + m*z]
com = [v / M for v in S]
# then t from the strap-button sketch points A, B (plan view)
```

Use per-body densities rather than Fusion materials (A2's advice). Point masses come from the weighed parts. Find the neck's own balance point by laying the finished neck across a dowel.

**What it changes.** Strap-button points in the model (upper on the back of the horn at fret 11.7–12.5, lower at the tail), each with a spot face. A check row "balance t ≥ 0.25". Hardware dummies carry their weighed masses.

**Status.** OK as planned (estimate). Confirm with weighed parts.

### 2.8 Round one's snippet-only sources, now read

| Source | Round one took | Now | Verdict |
|---|---|---|---|
| Luthiers Forum p=669410 [3] [read] | "Builders use 14.3–15.9 mm (9/16–5/8") pockets with Fender-type bridges" | A July 2018 troubleshooting thread ("all strings almost touching the frets"). One builder: the standard Strat/Tele pocket is **0.625" (15.9 mm)**, flat and parallel to the top; one plan set shows **0.584" (14.8 mm)**. No 9/16". Also: **with most Strat bridges, the string plane should just reach the top of the saddles at their lowest setting**; shim only once saddle travel runs out. | **Correct the range to 14.8–15.9 mm.** The thread adds the bridge datum used in 2.2 |
| Luthiers Forum p=551640 and p=551240 [4] [read] | "About 5° minimum, 7–7.5° on pitched heads" | Both open the same 2013 thread, "Angle for slotted headstock" (acoustic and classical). Alan Carruth: **"a five degree break angle at either end ought to suffice"**, from bridge experiments where 6° "seemed to be just enough"; about 10° is more than needed; more angle adds friction. The 7.5° is Trevor Gore's **headstock pitch** on classicals (about 10° of break), not a break-angle target. Gore's Strat (minimal angle, no trees) has had no problems. | **5° stands as one experienced builder's opinion. Drop 7–7.5° as a break-angle figure.** Nothing here is specific to flat electric headstocks |
| Warmoth "Guide holes" [22] | Pilot equals the screw's root diameter | **[blocked]**: 403 direct, and the archive is unreachable. The snippet gives the method only: clearance holes in the body for neck screws, pilots for other hardware, test one hole first. No sizes. The root-diameter rule is confirmed by StewMac's assembly guide [6] [read]: "same as, or just slightly larger than the minimum diameter of the screw". StewMac also gives a 1/8" neck pilot and 3/16" body clearance. | **Confirmed, via StewMac** |
| MIMF "Neck installation: drilling holes" [23] | About 2 mm past the screw tip | **[blocked]** (403). StewMac sets depth by measuring how far the bolt reaches into the pocket and marking the bit, with a depth block [6] [read]. | **2 mm stays unconfirmed (snippet only).** Use StewMac's method |

---

## 3. What it changes for us (actions by playbook section)

| Playbook section | Action |
|---|---|
| 1.3 Parameters | Add `stud_y` (−6.35 design, final from the measured saddle travel), `stud_sp` 56, `insert_d` (measured, 9.5–9.8), `insert_depth` 24. |
| 1.3 | Replace `trem_block_w/l` 57/24 and `trem_slot_w/l` 78/14 with routes sized for the 64 mm block plus clearance and dive swing, positioned from `stud_y` (start from round zero's estimate [36]). |
| 1.3 | Change `pocket_d` 15.9 to **19.5–20.5** (deep end; final after measuring the Gotoh S_min / S_max). Add `heel_thk` 25, `fret_h` 1.45, `h_sad_lo/hi` 2.1/3.5, `sad_min/max` (measured), `heel_end_y` −176. |
| 1.3 | Split `pu_d` into `pu_d_bridge` 19 and `pu_d_neck` 21 (stack-driven). |
| 1.3 | Add `pot_hole_d` 10, `toggle_hole_d` 6.5, `toggle_relief_d` 18, `lid_toggle` 3.2, `finish_t` (unmasked features only), `ledge_w` 7–8 where screws go. |
| 1.2 Timeline, group 10 (top routes) | Add `TOP_wire_well_bridge` (optionally a neck well). Re-place the plate recess and slot from `stud_y`. Make the plate seat cover design y −10.15 to +29.85 and the arm boss to x +46.75. |
| 1.2 group 11 (back routes) | Block pocket and spring cavity from `stud_y`, at least 66–72 mm wide at the block. Toggle relief Ø18 inside the control cavity. Pot lug holes. |
| 1.2 group 12 (holes) | Stud inserts (CNC, from the top, 24 mm). Pots 10 mm. Toggle 6.5 mm. Side jack as a 12 mm barrel-jack bore + Ø18–19 spot face, "by hand". Strap buttons (M pilot 3.0 mm + spot faces), "by hand". |
| 1.2 group 14 (dummies) | Gotoh with measured saddle heights and travel. P-90s at the nominal height. Neck with its weighed mass and balance point. Point masses for tuners. |
| 1.9 Routes | Note that every trem route references the stud line, not y = 0. Wire wells hidden under the covers. Channels drawn as "drill by hand" lines in a Checks component. |
| 1.11 Checks | Add rows: stud line to nut (641.35 ±0.2, or 647.7 − abs(`stud_y`)); saddle envelope inside the measured travel; stack-up `sad_min − 0.5 ≤ H_fp ≤ sad_max − h_sad_hi`; pickup floor windows; drill access per channel (reverse ray clear, ≥ 3 mm cover, lands above the target floor); toggle lid ≤ 4.5 (target 3.2); plate seat flat with ≥ 1 mm under the front edge in a 12° dive; balance t ≥ 0.25. Change "under the pocket floor ≥ 24" to "≥ 23.5 (fail < 18)" if the pocket goes to 20.5. |
| 1.12 Export | Depth table gains a "mask" column (pocket, heel, rebates, insert holes, control holes, jack spot face) and a "by hand" list (side jack bore, wire channels, claw screws, ground hole, strap buttons, pickup screw pilots, neck pilots). |
| 2.1 / 2.2 Neck | Reword: y = 0 is the theoretical scale point; studs at y = −6.35. `heel_thk` = 25 at the body end (23.7 at the arc), tied to `pocket_d` through the stack formula. |
| 2.3 step 12 | String-height check uses the stack script and the Gotoh dummy. |
| Design file | `hardware.control.side_jack.part`: change "Switchcraft #11 jack on an edge plate" to a barrel jack (Switchcraft 151 type). |

---

## 4. Open questions

**For the shop**
1. Can the machine drill the two Ø9.5–9.8 mm insert holes 24 mm deep from the top in the same setup as the plate recess? (They set the 56 mm spacing and the intonation baseline.)
2. A 19.5–20.5 mm flat pocket is still 2.5D (flat floor, vertical walls). Any problem with the depth or the 12.7 mm corner cutter?
3. Small back-side features inside the control cavity (Ø18 toggle relief, 3 mm lug holes): one more operation in the back setup?
4. Wire wells about 12 mm wide inside the pickup routes: fine with their smallest cutter?

**For the parts on hand (measure before fixing the numbers)**
1. **Gotoh 510TS-FE1:**
   - each saddle's front-most and rear-most string-contact point relative to the stud centres;
   - string height above the plate underside with saddles fully down and fully up (S_min / S_max);
   - stud lift range;
   - insert smooth-body and knurl diameters;
   - block thickness along the strings and its swing at full dive and pull-up;
   - weight.
2. **P-90s:** cover height, overall height, pole protrusion, mounting-screw spacing and length, spring free and compressed length, weight.
3. **CTS pots:** bushing length, nut and washer thickness. **Mini toggle (on-on-on):** thread length and nut thickness.
4. **Side jack:** the actual hole size, and the minimum and maximum wall it takes. **Strap screws:** S, M or L.
5. **Neck (later):** heel thickness that blends with the chosen profile at fret 16.6; total weight with tuners; balance point.
6. **Frets:** crown height after levelling (1.45 new).

**For the owner (Josh)**
1. Fix the stack by deepening the pocket to about 19.5–20.5 mm (23.5–24.5 mm left under the floor), or by a thinner heel? The heel can't go much below the neck's depth (about 23–24 mm).
2. Side jack: barrel jack through a 12 mm bore with a spot face (recommended), or a #11 in a counterbore with a cup?
3. Finish type (nitro or poly), and agreement to the masking list.
4. Upper strap button on the back of the bass horn at fret 11.7–12.5 (the Fly also puts it on the back of the horn).
5. Note for whoever ports old code: `hardware.py` models `angle_deg` as a pocket floor that deepens toward the heel end, which tilts the neck the opposite way from the heel pitch. The playbook's flat floor plus the pitched heel supersedes it. Don't port it.

---

## 5. Sources

Accessed 13 Dec 2026 unless noted. No files were downloaded. Two files below are WebFetch's own saved copies (in the session's tool-results folder), read in place.

1. StewMac, "Router Template Set for Traditional Strat Tremolo", sheet i-2270 (updated 10/17). https://www.stewmac.com/globalassets/video-and-ideas/online-resources/routing-and-templates/tremolo-routing-template-instructions/routing-template-set-for-traditional-strat-tremolo **[read]**: PDF, 169.5 KB, WebFetch's saved copy; text extracted locally with a stdlib script.
2. Gotoh, 510TS-FE1 dimension drawing, image version. https://g-gotoh.com/images/510TS-FE1-Dim.jpg **[read]**: JPG, 32.1 KB, WebFetch's saved copy, read as an image. PDF version https://g-gotoh.com/images/pdf/510TS-FE1-Dim.pdf **[blocked]**: 273.7 KB, compressed, couldn't be decoded here.
3. Luthiers Forum, "all strings almost touching the frets", 1–4 July 2018. https://www.luthiersforum.com/forum/viewtopic.php?p=669410 **[read]**
4. Luthiers Forum, "Angle for slotted headstock", 31 Oct – 6 Nov 2013, page 1. https://www.luthiersforum.com/forum/viewtopic.php?p=551640 and https://www.luthiersforum.com/forum/viewtopic.php?p=551240 (same thread) **[read]**
5. StewMac, "Electric Guitar and Bass Assembly Guide, Part 5: Setup". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-part-5-setup/ **[read]**
6. StewMac, "Electric Guitar and Bass Assembly Guide, Part 3: Hardware and Neck Installation". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-i-4003-3.html **[read]**
7. Gerry Hayes, "Setting intonation on a Strat", Haze Guitars. https://hazeguitars.com/blog/setting-intonation-on-a-strat **[read]**
8. Seymour Duncan, "Adjusting Pickup Height". https://www.seymourduncan.com/blog/latest-updates/adjusting-pickup-height **[read]**
9. Lollar, "Pickup installation instructions". https://www.lollarguitars.com/pickup-installation-instructions **[read]**
10. StewMac, "Seymour Duncan Vintage P90 Soapbar Pickup". https://stewmac.com/electronics/seymour-duncan-vintage-p90-soapbar-pickup **[read]**
11. StewMac, "Switchcraft Output Jack". https://www.stewmac.com/electronics/components-and-parts/jacks/switchcraft-output-jack/ **[read]**
12. Long & McQuade, Allparts EP-0151-000 "1/4'' Mono Long Threaded Barrel Input Jack". https://www.long-mcquade.com/438906/Guitars/Guitar-Accessories-Parts-Tools/All-Parts/1-4-Mono-Long-Threaded-Barrel-Input-Jack.htm **[read]**
13. Switchcraft, 151 "1/4 Mono 2-Conductor Thick Panel Mount Jack" (single .469" hole; panels up to 1.25"). https://switchcraft.com/1-4-mono-2-conductor-thick-panel-mount-jack-w-cable-clamp-nickel-finish/151 **[snippet]**
14. Retailer listing for EP-0151 ("1/2"-diameter mounting hole", "at least 7/16" wood thickness"), seen only in search results; seller page not opened. **[snippet]**
15. StewMac mini toggle switches #7465 / #7466 (1/4" hole; thread 11/32" / 5/16"; cavity 9/16"). https://www.stewmac.com/electronics/amps/mini-toggle-switches-spdt **[snippet]**
16. Fender setup tables (string height by radius; 1/8" floating gap), via retailer reproductions in search results. Fender's page https://jp-support.fender.com/hc/en-us/articles/212774806 **[blocked]** (403). Figures **[snippet]**.
17. Fender, "Intonation 101". https://www.fender.com/articles/maintenance/intonation-101 **[blocked]** (403). Snippet only.
18. Compensation figures: jazzguitar.be forum, "archtop setup question 2" https://www.jazzguitar.be/forum/guitar-amps-gizmos/24582-archtop-setup-question-2-you-experts-out-there.html ; UIUC PHYS406 slides https://timan.cs.illinois.edu/pdfjs_csintro//static/slides/PHYS406/Fourier_Analysis4/PHYS406---Fourier_Analysis4---slide5.pdf **[snippet]**
19. Low E travel reports: Ernie Ball forum https://forums.ernieball.com/threads/low-e-intonation-always-sharp.74374/ ; Thomann 510 reviews https://www.thomann.de/be/gotoh_510t_fe1_st_style_tremolo_c_reviews.htm **[snippet]**
20. Fralin, "The correct way to set P-90 pickup height", 10 Oct 2024. https://www.fralinpickups.com/2024/10/10/the-correct-way-to-set-p-90-pickup-height/ **[blocked]** (403). Figures **[snippet]**.
21. Gibson forum and Sweetwater on Gibson pickup heights (3/32" bass, 1/16" treble). https://forum.gibson.com/topic/158864-p90-pickup-height ; https://www.sweetwater.com/insync/high-set-pickups/ **[snippet]**
22. Warmoth, "Guide holes". https://warmoth.com/blog/guide-holes **[blocked]** (403; the archive is unreachable from here). Method **[snippet]**.
23. MIMF, "Neck installation: drilling holes". https://www.mimf.com/phpbb/viewtopic.php?f=4&t=5974 **[blocked]** (403).
24. Haze Guitars, "What size hole?". https://hazeguitars.com/blog/what-size-hole-in-guitar-or-pickguard **[read]** (method only, no sizes)
25. Unofficial Warmoth forum, pickguard pilot (1/16") and CTS hole ("very tight 3/8""). https://unofficialwarmoth.com/threads/drilling-for-pickguard.9255 **[snippet]**
26. Warmoth, "How to fix a neck heavy guitar or bass". https://warmoth.com/blog/how-to-fix-a-neck-heavy-guitar-or-bass **[snippet]**
27. Neck-dive heuristics: thefretboard.co.uk https://thefretboard.co.uk/discussion/comment/3261975 ; killerguitarrigs https://killerguitarrigs.com/what-is-neck-dive-and-how-to-fix-it/ **[snippet]**
28. Banzai Music, Gotoh NS510TSFE1G (637 g). https://www.banzaimusic.com/gotoh-tremolo-ns510tsfe1g.html **[snippet]**
29. StewMac, Gotoh Magnum Lock-Trad tuners (0.485 lb set). https://www.stewmac.com/item/7105-C **[snippet]**
30. Strat neck weights (555–580 g), Thomann and StewMac listings in search results. https://www.thomann.co.uk/fender_player_ii_strat_neck_mn.htm **[snippet]**
31. P-90 weights: Mojotone https://mojotone.com/products/clone-p-90-soapbar-pickup ; Bax https://www.bax-shop.co.uk/guitar-pickups/gibson-p-90-soapbar-black-cover-electric-guitar-pickup **[snippet]**
32. Copper tape thickness: L-com 2.6 mil https://l-com.com/d-sub-copper-foil-shielding-tape-26-mil-x-3-4-width-x-18-yards ; 3M 1181 https://www.digikey.com/en/products/detail/3m/1181-X-1-4-/30708 **[snippet]**
33. Finish thickness: UMGF "Finish thickness affect on tone?" https://umgf.com/finish-thickness-affect-on-tone-t154281.html ; Luthiers Forum https://luthiersforum.com/forum/viewtopic.php?p=688578 ; Andertons "Nitro vs Poly" https://blog.andertons.co.uk/labs/nitro-vs-poly-guitar-finishes **[snippet]**
34. Masking the pocket: Grizzly H3123 kit manual https://www.manualsdir.com/manuals/110812/grizzly-h3123.html?page=11 ; Seymour Duncan forum https://forum.seymourduncan.com/threads/installing-a-neck-without-damaging-finish.327092 ; Luthiers Forum https://www.luthiersforum.com/forum/viewtopic.php?p=598155 **[snippet]**
35. Warmoth, "Guitar body neck pockets" (5/8"; ".720 mod") and "Guitar neck fit". https://warmoth.com/guitar-body-neck-pockets ; https://warmoth.com/guitar-neck-fit **[snippet]**
36. Project file `runs/2026-10-25-offset-fly/drawings/research/gotoh-p90-controls.md` (10 Dec 2026): Lollar P-90 diagram, CTS 450G sheet, Switchcraft #11 / L11 sheet, Schaller S-Lock sheet, round zero's Gotoh route estimates. **[read]**
37. Project files: `drawings/make_bridge_compare.py` (`GOTOH`, y = 0 label), `drawings/clashes.json`, `drawings/fusion/s02_blank_layout.py`, `template/guitarshape/hardware.py`, `editor/edits/og_revisited_2_hornC.json`. **[read]**
- A2·25, A2·27: API (application programming interface) names from `A2-fusion-api-patterns.md` sources 25 and 27 (`findBRepUsingRay`, `measureMinimumDistance`).
