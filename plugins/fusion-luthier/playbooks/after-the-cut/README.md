# After the cut: from the body off the machine to the first strum

This folder holds everything Josh does by hand after the CNC (computer numerical control) cut: inspect the body, build the neck, drill the hand holes, finish, wire, assemble and set up. This file routes the request and holds the build sequence (P25) and the shop-day inspection (P24).

## Where each request goes

| Josh says, or the situation is | Go to |
|---|---|
| "The body's off the machine", shop day, "check the body" | P24, below |
| "What's next?" once the body exists; "how long will it take?" | P25, below |
| "Start the neck", "what do I buy for the neck", frets, nut, carving | `neck-build.md` (P25) |
| "Sand it", "how do I finish it?", masking, roasted neck finish, finish safety | `body-prep-finish.md` |
| Wire channels, side jack, ground hole; "wire it"; soldering; shielding; meter tests | `electronics.md` (P27, then the wiring procedures) |
| "Fit the neck", neck holes, stud inserts, assembly, "set it up", "it plays badly" | `assembly-setup.md` (P26, then the set-up procedures) |
| "What tools do I need?", books and videos | `tools.md` |
| Templates for the neck | `playbooks/neck/templates.md` (P23) |
| Anything not covered | `playbooks/P32-learning-loop.md` |

## The rule that sets the order

**Build and fit the neck, drill every hole and string up a bare-wood mock-up before any finish goes on.**
- StewMac says to assemble before finishing and to drill all holes first, so a drill never chips the finish, and because finish builds up on the pocket edges and shrinks the pocket [E5·13] [E6·1].
- Both books work this way: Koch assembles, wires and tests the guitar provisionally, then strips it for finishing [Koch p.178, p.184]; Hiscock drills every body hole, channel and the jack bore before spraying [Hiscock p.392–396].
- The strung mock-up is the last cheap chance to fix string height (pocket depth against the Gotoh's saddle range) while the pocket is bare wood [E6 §1] [C2 §2.2].
- **Conflict, settled here:** Hiscock drills the neck-screw pilots after finishing [Hiscock p.414]. Pick: drill them before, in bare wood, because the mock-up needs the neck bolted on [E6·1] [judgement]. A hole that must go through finish later starts with the drill in reverse [E5·13].
- **Open: stud inserts before or after finishing (OPEN-24).** Josh decides; `assembly-setup.md` sets out both, with the proposal and its reasons.

## P24. Shop day: the body's off the machine

**When:** the shop day; the body comes off the machine; Josh brings the body home.
**Reads:** `<project>/design/parameters.md` (`pocket_w`, `pocket_d`, `stud_sp`, `stud_y`, `insert_d`, `insert_depth`, `pu_d_neck`, `pu_d_bridge`, `cav_d`, `lid_min`, `lid_pot_max`, `lid_toggle`, `pot_hole_d`, `toggle_hole_d`), the depth table (P18), the body's station sheet if Josh chose one (OPEN-17; P23's last branch, `playbooks/neck/templates.md`), otherwise the model's section screenshots, `<project>/parts/parts-list.md`, the hardware Josh has.

Shop set-up and toolpaths are the shop's business. Josh's job on the day is the first-article check: the first part is the body itself, measured against the model with the real parts [D2 §2.5]. No test cuts.

1. Bring: calipers, a depth gauge, a 300 mm rule, a contour gauge, the body's station sheet (P23) or, without one, printed section screenshots from the model, a raking light, a pencil, and every part on hand: Gotoh bridge and inserts, P-90s, pots, toggle, jack, covers. Dummies stand in for anything not bought [E5 §2.1].
   Done when: the kit list is ticked off before leaving for the shop. If the body is already off the machine or home, skip to step 3.
2. If Josh watches the set-up: confirm the origin and faces match the README sent with the files, and after the first through feature, that it lines up from both sides [C1 §2] (E2 §P24). Leave everything else to the shop.
   Done when: Josh has seen both checks or said he won't watch.
3. **Off the machine, measure before anything else** and write each number into the log [D2 §2.5] [E6 §P1]:
   - pocket width at both ends, length, depth at all four corners; floor flat (straightedge) and square to the centreline. Depth matters most, because the stack-up is tight [C2 §2.2];
   - insert holes: diameter against the measured insert, depth (`insert_depth`), spacing (`stud_sp`), and distance to the pocket end;
   - every route against the depth table: floor height, corner radii, through or blind; the wire well; the spring cavity;
   - the wood over the control cavity, with calipers: at each pot, inside `lid_min`…`lid_pot_max` (the measured bushing's limit); at the toggle, inside `lid_min`…`lid_toggle` [C2 §2.5] [C3-S6];
   - a contour gauge at each station, against the carve heights on P23's station sheet, or, without one, against the model's section screenshots at the same stations [D2 §2.5].
   Done when: every row of the depth table has a measured value beside it.
4. **Dry-fit the parts:** P-90 covers drop into their routes; the Gotoh on its studs through a full dive with the block clear of its pocket and slot; pot bushings through their holes from inside the cavity; the toggle through its relief; covers on their rebates [D2 §2.5] [E5 §2.1].
   Done when: each part fits, or its tight spot is marked in pencil.
5. **Inspect** under a raking light for cracks, mineral streaks, tear-out, dips and lumps (PRS's checks) [D1·1]. Look hard at the thin tongue under the neck and the pocket mouth, where one hobby builder's finishing pass tore out thin wood [C1·2], and at the horn tips. Note tab stubs and pin holes.
   Done when: each fault is circled in pencil and listed with its location.
6. **Sort every problem** into one bin [E5 Proc. 1]:
   - (a) cosmetic: fix it at home (`body-prep-finish.md`, "Fix machining faults");
   - (b) a fit the hand can fix: a tight pocket or cover (file, sand, or veneer shim);
   - (c) a dimension that changes the neck or the stack-up, such as pocket depth: re-run the stack-up check (P14) before the neck is made. If the shop can re-cut it the same day, ask then.
   Done when: every problem has a bin, and any (c) has been raised with Josh before he leaves the shop.

**Log:** the measurements and bins in `<project>/decisions/log/YYYY-MM.md` ("Body as cut"); STATUS.md: "body cut; next: P25 step 2".

## P25. Build it: the end-to-end sequence

**When:** "what's next?" once the body exists; "how long will this take?"; Josh wants a calendar.
**Reads:** STATUS.md (the last step done), the latest "Build" entries in `<project>/decisions/log/`, `<project>/decisions/OPEN.md`.

Answer "what's next?" by finding the first step below without a logged "Done", then run the procedure it names. Say what it needs (parts, tools, time) and whether any of it can't be undone. Raise a decision only at the step it belongs to.

### Phase A: bare wood

1. **P24 done** and every (c) problem resolved.
   Done when: the "Body as cut" log entry exists with no open (c) item.
2. **Fix machining faults and sand off the machining marks**, up to about 180–220 grit (`body-prep-finish.md`, steps 1–9 of the sanding procedure). PRS sands about 1 hour a body; hobby builds report about 2 hours [D1·1] [C1·18]. Final grit and grain raising wait for Phase B.
   Done when: no tool marks under raking light; repairs logged by location.
3. **Order finishing supplies now** if the finish is chosen; aerosol lacquer ships by ground only [E5·9]. Raise the finish questions (`body-prep-finish.md`) here only if supplies need lead time.
   Done when: supplies are ordered, or Josh has said the finish waits.
4. **Build the neck, stages 1–11** (`neck-build.md`). WAIT: fretboard glue overnight, 24 hours before stressing it [Koch p.149] [E6·41]; frets glued with Titebond clamp overnight [E4·8].
   Done when: stage 11's check is logged.
5. **Fit the neck and drill its holes** (P26 in `assembly-setup.md`).
   Done when: P26's checks are logged.
6. **Drill the hand holes** (P27 in `electronics.md`): wire channels, ground, side jack, claw pilots, strap buttons, pickup and cover pilots, pot lug holes; tuner screw pilots on the neck [Koch p.178].
   Done when: every row of P27's table is ticked.
7. **Stud inserts, if OPEN-24 says before finishing** (`assembly-setup.md`, "Stud inserts"). If it says after, the mock-up runs as that section describes, and the inserts go in at step 14. If OPEN-24 is still open, raise it now: it must be settled before the mock-up.
   Done when: both inserts are flush, square, `stud_sp` apart, or OPEN-24 says after.
8. **Strung mock-up: the stack-up gate** (`assembly-setup.md`). Wire the harness on its card template and meter-test it on the bench (`electronics.md`).
   Done when: the gate passes, or the pocket is fixed and it passes on a re-run.
9. **Strip it down.** Bag and label screws by location [E6 §P1]; store small parts in a magnetic bowl [Koch p.184].
   Done when: body and neck are bare, and every part is bagged.

### Phase B: finish

10. **Choose the finish** with Josh (`body-prep-finish.md`, the decision guide).
    Done when: finish, colour, sheen and neck finish are logged in `<project>/decisions/`.
11. **Final sanding, grain raising, cleaning, masking** (`body-prep-finish.md`).
    Done when: masked body and neck hang on their holding sticks, dust-free.
12. **Apply the schedule** for the chosen finish, and the neck finish.
    Done when: the last coat's date is logged.
13. **WAIT: cure** before buffing, pressing or clamping anything onto the finish: Tru-Oil 7 days; Arm-R-Seal 30 days; aerosol nitro at least 3 weeks, and until no solvent smell [E5·20] [E5·19] [Koch p.199] [Hiscock p.494]. Use the product's own data sheet.
    Done when: the cure time has passed and the smell test passes.

### Phase C: assembly

14. **Unmask, check the pocket, clear holes** (`assembly-setup.md`, "Assembly after the finish", steps 1–2). If OPEN-24 said after finishing, press the stud inserts now.
15. **Level, crown and polish the frets; oil the board** (`neck-build.md`, stage 12).
16. **Shield the control cavity and its cover** (`electronics.md`).
17. **Assemble in order:** strap buttons, claw and ground wire, tuners, neck, wiring with a meter test before strings, pickups, jack, bridge (`assembly-setup.md` and `electronics.md`).
18. **String up and set up** (`assembly-setup.md`, "Set it up"). Glue the nut under string tension; leave it about an hour [E4·13].
19. **Covers on. First strum.**
20. **WAIT 1–2 days,** then recheck tuning, relief, action and intonation: the neck settles under string tension [Koch p.210, p.213] [E6·3].
    Each of steps 14–20 is done when its procedure's check is logged.

### Waiting times at a glance

| Wait | How long | Source |
|---|---|---|
| Fretboard glue (Titebond) | squeeze-out off after about 20 min; clamped overnight; 24 h before load | [Koch p.149] [E6·41] |
| Frets in Titebond (instead of thin CA, cyanoacrylate) | clamped overnight | [E4·8] |
| Glued plug in a stripped hole | about 24 h before re-drilling | [E6·41] |
| Nut glue | about 1 h under string tension | [E4·13] |
| Wipe-on poly coats | ColorTone 2–3 h; Arm-R-Seal 24 h or more | [E5·6] [E5·19] |
| Tru-Oil / Danish oil coats | Tru-Oil 12–24 h; Danish oil several hours to overnight | [E5·20] [Koch p.189] |
| Aerosol nitro coats | at least 1 h apart, at most 3 a day | [E5·4] [E5·16] |
| Finish cure before buffing or assembly | Tru-Oil 7 days; Arm-R-Seal 30 days; nitro at least 3 weeks, longer if cold and damp | [E5·20] [E5·19] [Koch p.199] [Hiscock p.493] |
| Settle after the first set-up | 1–2 days, then recheck | [Koch p.210] |

**Calendars** respect Josh's hours: no work before 9 AM; family time about 5–8 PM; walks are fixed. Aerosol coats fit about 10:00–15:00, so the last coat flashes off before family time [E5 Proc. 4].

**Log:** each finished step as a dated line in `<project>/decisions/log/YYYY-MM.md` under "Build", with its check result; STATUS.md names the last step done and the next one.
