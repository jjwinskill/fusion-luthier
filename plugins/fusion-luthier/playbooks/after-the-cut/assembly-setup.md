# Assembly and set-up

Fitting the neck and drilling its holes (P26), the strung bare-wood mock-up, the stud inserts, the assembly order after the finish, the full set-up with target numbers, and fixes for common first-build mistakes.

## P26. Fit the neck and drill the neck holes through the body

**When:** README step 5; `neck-build.md` stage 9 step 1 (fit before carving); "fit the neck".
**Reads:** `<project>/design/parameters.md`: `heel_w`, `heel_over`, `pocket_clr`, `pocket_w`, `pocket_d`, `clear_d`, `pilot_d`, `heel_thk`, `fb_thk`, `tr_d`, `stud_y`, `screw_pos`, `neck_screw_len`, `ferrule_seat`, `ferrule_cb_d`, `ferrule_cb_depth`, `t_blank`; OPEN-05 #9 (heel fit); the measured screws and ferrules.

1. **Fit.** Sand the heel sides until the heel drops in or is a little snug [E6·1] [B3·46]. If Josh has confirmed Thorn's oversize heel (proposed, OPEN-05 #9), the heel was left `heel_over` oversize a side for this [D1·5]; if not, it was cut to `heel_w` and needs only a touch. Rub chalk or pencil on the heel sides to find tight spots; use a square-edged block [E4 §P2]. Never force it; the flatter and tighter the contact, the better [Koch p.167].
   Done when: the heel goes in by hand or a light push, no gap shows at the walls, and it doesn't rock on the floor.
2. **Align.** Clamp the neck in the pocket with a padded clamp and thin wooden shims [E6·1] [Koch p.166]. Run a string line, or straight strips along both board edges, from the nut to the stud line at `stud_y` [Koch p.166, p.171]. The outer E strings must sit the same distance inside the board edges at fret 22, within 0.3 mm [E4 §P2]. StewMac's chart lists "Floyd Rose or Gotoh" at 25" (635 mm); the 510 follows its 25-1/4" floating row (`stud_to_nut`, which sets `stud_y`), so never "correct" the stud line from that chart [E6·1].
   Done when: the alignment readings are logged.
3. **Body holes and ferrule seats.** The CNC (computer numerical control) cut `clear_d` clearance holes; a screw must pass with finger pressure and never thread into the body [E6·29] [Hiscock p.395]. Koch drills 4 mm [Koch p.170], too tight for StewMac's 11/64" (4.2 mm) screw [E6·10]. If the ferrule counterbores weren't cut, drill them on the drill press to `ferrule_cb_d` × `ferrule_cb_depth`; no source gives these, so set them from the measured ferrule (`ferrule_seat`, P17) first [B3-K8].
   Done when: each screw passes freely and each ferrule sits flush.
4. **Mark the neck.** With the neck clamped and aligned, tap a brad-point bit of the body-hole size, or a screw, through each body hole to centre-mark the heel [Koch p.170] [B3 §7].
5. **Pilot depth.** Push a screw, with its ferrule, through a body hole and measure how far it reaches past the pocket floor; tape the bit or set a stop block to that [E6·1] [C2·6]. MIMF's "2 mm past the tip" is unconfirmed; use this method [C2 §2.8]. The tip must stop at least 3 mm short of the fretboard glue line and clear the rod channel [E6 §P5] [B3 §2.4].
6. **Drill.** Sources: Koch pre-drills 3.5 mm, about 80–90 % of a standard neck screw's diameter, 15 mm deep [Koch p.170]; StewMac uses 1/8" (3.2 mm) for most neck bolts [E6·1]; B3 and C2 go one size up to 3.6 mm because roasted maple is more brittle [B3·49] [C2 §2.5]. Pick: `pilot_d`, to the depth from step 5 rather than Koch's fixed 15 mm, since the ferrules change the reach [judgement]. Either drill through the body hole with the neck clamped [B3·46], or take the neck off and drill each centre mark square on the drill press [Koch p.170] [Hiscock p.619]. Pick: the drill press, because a `pilot_d` bit wanders inside a `clear_d` hole [E6 §P5, judgement]. Drill in steps, clearing chips [E6·1]; two-step holes for smooth-shank screws [B3-K8].
   Done when: four square pilots at the set depth, none near the board.
7. **Screw length:** `neck_screw_len` = wood under the pocket floor (`t_blank` − `pocket_d`) − `ferrule_cb_depth` + 12–15 mm of thread in the neck, with the tip at least 3 mm short of the board glue line, by E6's arithmetic. StewMac's 38 mm ferrule screw is probably about 3 mm too long here [E6·10] [E6 §P5]. Try one screw and ferrule before buying four.
8. **Bolt it on.** Wax or soap the threads [B3·46] [Hiscock p.414]. Tighten in a diagonal pattern, each screw just snug first, then progressively [Hiscock p.414]. Don't force them.
   Done when: the heel pulls down flat with no gap; the neck doesn't shift when pushed sideways; every screw turns smoothly to the end (a sudden stiff point means it's threading into the body, so open that body hole [E6 §P5]).

**Log:** heel fit, alignment readings, pilot depth, screw length in `<project>/decisions/log/`; `neck_screw_len` into the parameters.

## Stud inserts: before or after finishing? (OPEN-24, Josh's call)

This is open: Josh decides it under OPEN-24, before the mock-up. The two options:
- **Before:** E6, because the strung mock-up needs the bridge on its real studs; one builder does the same [E6 §P6] [E6·38]. For finishing, tape the flange tops and plug the threads; after the cure, score round each flange with a sharp blade before unmasking [E5·39].
- **After:** E5 and C2 (countersink, then press) [E5·39] [C2 §2.5]; Hiscock masked the post holes of a two-post Wilkinson before spraying [Hiscock p.622]. The mock-up then uses only the straightedge check, or studs in bare holes.
- **Proposed [judgement]: before**, for this build: the mock-up's gate needs the real bridge height, and pressing into a finished top is where chips happen [E5·39]. A proposal only, until Josh decides.

Pressing them, whichever he picks:
1. Measure the insert's knurl against the hole (`insert_d`) [C2 §2.5].
2. After finishing only: clear finish from the hole and lightly countersink its lip [E5·39] [E6·38].
3. Press it square with the drill press as an arbor (motor off, quill lowered by hand) or a clamp: a flat pusher no wider than the flange, card on top, a pad under the body. Never a hammer [E5·39] [E6·38].
4. Stop flush with the plate seat: hole `insert_depth`, insert length from `insert` [C2·2].

**Check:** each insert vertical (a stud threaded in stands square), flush, and `stud_sp` apart. **Log** it.

## The strung mock-up: the stack-up gate

**When:** README step 8, after P26, P27 and (if OPEN-24 says before) the inserts, before any finish. It's the last cheap chance to fix string height [E6 §1].
**Reads:** `pocket_d`, `heel_thk`, `fret_h`, `stud_y`, `sad_min`, `sad_max`.

1. **Straightedge first.** With the neck bolted on and the bridge on its studs at their lowest, saddles fully down, lay a straightedge on the frets out to the saddles. It should just meet the saddle tops: with the bridge at its lowest, the strings should touch the frets [Koch p.167] [C2·3]. Log the gap.
2. **String it.** Block the trem with a wedge for a 2.4 mm (3/32") rear gap [E6·3]. Rough nut in; two tuners; low and high E at pitch [E6 §P6]. Don't clip the strings; leave spare wound on the posts for restringing [Koch p.179].
3. Saddles at mid-travel; measure the action at fret 12 [E6·3].
4. **Pass:** action 1.2–2.0 mm is reachable with saddles and studs inside their ranges, and the strings sit 1.6–3.2 mm over the poles at a normal spring height [E6·7] [C2 §2.3].
5. **Fail, strings too high** (saddles bottomed, action still over target): the pocket is too shallow. Re-route the floor deeper with a router and template now [C2 §2.2] [E6 §P6].
6. **Fail, strings too low** (studs and saddles near the top): the pocket is too deep. Glue a full-length veneer or hardwood shim under the heel, never at one end, which changes the angle [C2 §2.2] [Koch p.167].
7. **Koch's checks** before finishing: every part fits easily; the guitar sits comfortably; the neck carve needs nothing more; a low action is possible; the circuit works (bench test); it sounds as hoped [Koch p.184]. Find the neck's own balance point on a dowel and log it [C2 §2.7].
8. Strip it down; bag and label the screws by location [E6 §P1].

**Check:** the gate passes. **Log:** straightedge gap, action, stud and saddle positions, the gate result.

## Assembly after the finish

**When:** README steps 14–19, once the finish has cured.

1. **Pocket.** Unmask. Measure the pocket width at both ends against the heel; scrape or sand any finish off the floor to bare wood, and level-sand the walls lightly if the heel is tight [E5·29] [E5·38]. The neck drops in or is a little snug; forcing it chips the edge finish [E5·13] [E6·1].
2. **Holes.** Clear finish from every hole, starting the drill in reverse, then forward [E5·13] [E6·1]; lightly countersink any edge that might chip [E6 §P1].
3. **Strap buttons:** wax the screw and drive it until the button seats on its spot face; don't over-tighten in alder [E6 §P8].
4. **Spring claw:** solder its ground wire on and feed it to the cavity [C2·1]; screw the claw in with about 10 mm of each screw showing; springs stay off for now [E6 §P7] [E6·3]. The screws set spring tension, so never drive them home [Koch p.173].
5. **Tuners:** press the bushings with the headstock supported; align the tuners with a straightedge, centre-punch, drill pilots with a tape stop; tighten hex bushings with a 10 mm spanner, without overtightening [E6·1] [Koch p.178] [Hiscock p.414].
6. **Neck:** bolt it on (P26 step 8) and recheck alignment [E6 §P5]. Nut seated, not yet glued.
7. **Electronics:** wire and meter-test before strings (`electronics.md`).
8. **Pickups:** springs or foam under each soapbar, the maker's screws through the cover ears [E6·24] [Koch p.179]; screw length about cover top to route floor + 10 mm [C2 §2.3]. **Check:** the cover sits level with its rim below the carve [C2 §2.3].
9. **Jack:** cable core to tip, braid to sleeve; feed it through the 45° bore and tighten the outer nut onto the spot face while holding the jack body so the wires don't twist [E6 §P8]. **Check:** a plug clicks in firmly and the jack doesn't turn.
10. **Bridge (a Gotoh-made two-point, such as the VS-100N or 510)** [E6·25]: loosen each stud's lock screw slightly with a 1.5 mm hex key; thread the stud in; set its height with a 2.5 mm key so the plate's front edge just clears the top [judgement]; tighten the lock screw until it touches the insert's bottom, then firmly. **Slack the strings whenever stud height changes.** Seat the knife edges and rock the bridge through a full dive and pull: the block must not touch its route, and the arm socket must clear its notch [E6·1]. Arm: loosen the torque screw, push the arm in to the guide screw, turn it clockwise to height, set the torque, then leave that screw alone [E6·25].
11. **Covers** go on last, after the meter tests and the spring balance; control cover foil side in [E6 §P8].

**Log:** each step's check.

## Set it up

**When:** README step 18; "set it up"; "it plays badly"; a new string gauge.
**Reads:** `relief`, `action_12`, `nut_clear`, `pu_height`, `float_gap` (OPEN-12), `fb_r_nut`, `fret_h`; the string gauge (OPEN-19).

First ask Josh, in plain text: the string gauge (OPEN-19; 10–46 is assumed [E6 §4]) and floating or decked (OPEN-12). Floating gives travel both ways and is the least stable; decked rests the plate on the body, dive only, steadier tuning [E6·46] [E6·13]. Log both as decisions, and `float_gap`.

This guitar's targets are the parameters named in the first column; the sources' figures sit beside them for context.

| Measure (parameter) | What the sources give | Source |
|---|---|---|
| Relief (`relief`), capo at 1, string fretted at the last fret, gap at fret 7–9 | 0.10–0.30 mm; start at 0.25 mm | [E6·3] [E6·32] [Koch p.208] [Hiscock p.663] |
| Action at fret 12 (`action_12`), string bottom to fret top | high E 1.2–1.6 mm; low E 1.2–2.0 mm; middle strings follow the radius | [E6·3] [Koch p.210] |
| Nut clearance over fret 1 (`nut_clear`) | plain strings 0.18–0.30 mm; wound 0.33–0.51 mm (Erlewine: 0.25 high E, 0.5 low E) | [E6·3] [E4·13] |
| P-90 height (`pu_height`), string fretted at the last fret, string bottom to pole top | 2.4 mm bass, 1.6 mm treble; working range 1.6–3.2 mm | [E6·7] [C2 §2.3] |
| Rear gap, floating (`float_gap`) | 2.4 mm (StewMac); 3.2 mm (Fender); 2.5–3 mm (Hiscock) | [E6·3] [E6·32] [Hiscock p.143] |
| Springs | 3 for a floater; 5 for a heavier feel or decked | [E6·3] [E6·1] |
| Intonation | 12th-fret harmonic equals the fretted 12th | [E6·3] [Koch p.212] [Hiscock p.667] |

1. **String up.** Gotoh locking tuners: pull taut, wind, no more than one turn on the post [E6·39]; trim the ends [Hiscock p.648]. Tune up to pitch from below [Koch p.207]. Wedge the trem for a floater [E6·3]. Leave it tuned overnight before setting relief [Koch p.208].
2. **Capo at fret 1;** guitar in playing position, never lying flat [E6·3] [Koch p.208].
3. **Relief.** Turn the rod 1/8–1/4 turn at a time, never more than 1/4, retune and recheck [E6·27] [Koch p.208]. Koch slackens the strings before each turn [Koch p.208]. Rods differ in sensitivity [Hiscock p.664]. Check the rod's sheet for direction; on a single-action rod clockwise reduces relief [E6·27]. The rod sets relief, never action [Koch p.208].
4. **Action at fret 12:** the studs set overall height (strings slack, then re-lock), the saddles each string; radius the middle saddles with understring radius gauges [E6·3] [E6·25] [E6·27].
5. **Capo off. Nut:** file each slot down to the clearance target, with feeler gauges of fret height plus the target under the file as a stop [Hiscock p.659] [Koch p.209]. Feel check: fretted at the 3rd fret, the string just clears fret 1 [Hiscock p.657]. Polish slots with 1000 grit or finer round a string; lubricate with pencil graphite, never oil [E6·31] [Hiscock p.659–660]; on a floating trem leave the nut slightly tall [E6·13]. Glue it with 2–3 drops of Titebond under string tension, about 1 h [E4·13].
6. **Pickups:** neck pickup first; lower one that gives wolf tones or pulls the strings; balance the two by ear [E6·14] [Hiscock p.669]. Koch keeps Strat-type single coils 3 mm or more away and humbuckers 1.5–3 mm [Koch p.211]; a P-90's bar magnets sit under its coil, as a humbucker's do, so StewMac's P-90 figures stand [judgement].
7. **Play every string at every fret.** Find a buzz's cause before raising the action: a buzz that stops when you press behind the nut is the nut slot; one that stops when you fret higher is a high fret [Koch p.211].
8. **Springs and claw:** tighten both claw screws equally until the wedge drops out, retuning after every turn [E6·3] [E6·27]. Decked: until a hard bend on the B string doesn't lift the plate [E6·13].
9. **Intonation** in playing position, tuned: fretted 12th sharp → saddle back; flat → saddle forward; retune after each move; press lightly [E6·3] [Koch p.212–213] [Hiscock p.667]. A floater's plate angle moves, so rebalance the claw afterwards [E6·46]. A low E short of rear travel: shorten or remove its saddle spring [C2·7].
10. **Stretch:** at pitch, pull each string gently away from the body with four fingers along it; retune; repeat until it holds; then work the arm, and every string should return to pitch [E6·40] [Hiscock p.661].
11. **Lock it in:** check the arm torque and the stud locks [E6·25].
12. **WAIT 1–2 days,** then recheck relief, action and intonation [Koch p.210] [E6·3].

**Log:** every final number (relief, action per string, nut clearances, pickup heights, rear gap, springs, claw screw depth) and the string set.

## Fixes for common first-build mistakes

| Symptom | Likely cause | Fix | Source |
|---|---|---|---|
| Stripped screw hole (strap, claw, cover, pickup) | pilot too big; over-tightened | Drill to 4.8 mm (3/16"), glue in a 3/16" plug with wood glue, chisel it flush once set, re-drill. Nearly stripped: thin then medium CA (cyanoacrylate), about 20 min | [E6·11] [E6·12] |
| Stripped neck-screw hole | over-tightened | The same, a slightly bigger hardwood plug (a dowel is weaker than the neck); wait about 24 h, then re-drill as in P26 | [E6·12] [E6·41] |
| Neck hole off its mark | the bit wandered | In the neck: plug and re-drill. In the body, by 1 mm or less: open the clearance hole to about 5.5 mm under the ferrule [judgement]; more: plug and re-drill. A screw must never thread into the body | [E6·11] [E6·29] |
| Strings can't go low enough, or sit too low | pocket depth against the bridge's range | Mock-up steps 5–6. After the finish, the same fixes, with touch-up | [C2 §2.2] |
| Neck too tight after the finish | finish on the pocket walls | Scrape the walls and floor bare; never force the heel | [E5·13] [E6·1] |
| Finish chipped round an insert | pressed without a countersink, or hammered | Touch up (`body-prep-finish.md`); press, never hammer | [E6·38] [E5·39] |
| Buzz | nut slot, a high fret, or low action | Mock-up step 7's test; fix the cause, not the action | [Koch p.211] |
| Trem won't return to pitch | in rough order: nut binding, bulging post wraps, strings not stretched, worn or loose knife edges and stud locks, uneven claw, block touching its route, sharp saddle corners | Polish, widen and graphite the slots; fewer wraps; stretch; lock the studs; rebalance; check block clearance; round the saddle corners | [E6·13] [E6·31] [E6·25] [E6·1] |
| Low E won't intonate, saddle all the way back | the saddle's travel | Shorten or remove its spring | [C2·7] |
| Set-up drifts in the first days | the neck settling under tension | Recheck after 1–2 days; that's normal | [Koch p.213] |
