# Questions for the shop (P19)

One combined list, most important first. It merges every research round's shop questions and drops the duplicates (source map at the end). The shop knows its machine, software and wood far better than we do, so these are questions, not proposals: we ask how they'd like it, then fit our files to the answer.

Acronyms in this file: CNC (computer numerical control), DXF (drawing exchange format), STEP (standard for the exchange of product model data), CAM (computer-aided manufacturing), STL (stereolithography mesh).

## P19. What do we ask the shop?

**When:** "what do we ask the shop?", "what should I ask the shop?", before any shop conversation. Before the rebuild has a checked model, start with "First conversation" below.
**Reads:** `<project>/shop/answers.md`; `<project>/decisions/OPEN.md`; `<project>/design/parameters.md` (to fill the `{…}` values).

1. **Drop what's answered.** Read `<project>/shop/answers.md`. Strike each question it answers; reword any it half-answers as "to confirm".
   Done when: every question left is unanswered or marked "to confirm".
2. **Check what's changed.** Measured parts (P17) or new decisions can retire a question or change its numbers. Questions that are Josh's decisions go to `<project>/decisions/OPEN.md`, not to the shop (P32 step 3). Anything about the back side, the flip, the blank or hold-down stays off the list while OPEN-04 is pinned.
   Done when: the list matches the current state.
3. **Fill the values.** Replace each `{parameter}` with its current value from `<project>/design/parameters.md`, in mm; give an estimate as "about". A value that's **open** or not set never goes in front of the shop: drop it from the question.
   Done when: no `{…}` is left in the copy Josh will take, and no open value is in it.
4. **Agree the priorities with Josh.** A shop visit may be mostly a conversation, so mark the two or three he must ask, and leave the rest for if there's time. Add a conditional question only if its topic is open (below).
   Done when: Josh has picked.
5. **Hand it over** as a clean page he can print or read on his phone: the numbered questions only, in this file's wording, without the *Why* lines (those are for Josh, in case he's asked). It's written for someone outside the project, so keep it professional.
   Done when: Josh has the page.

After the conversation, record the answers and act on them with P20.

**Log:** in `<project>/decisions/log/YYYY-MM.md`: which questions went to the shop, and when.

## First conversation (before the model exists)

For a meeting before the rebuild has a checked model, such as the 16 Dec meeting with the shop: mainly a consulting conversation, with shop questions only if there's time. It isn't a file package (P18 needs a checked model).

What Josh brings:
- **The outline:** `<project>/design/outline/outline.dxf` and `body-profile.dxf` (outline plus the floor under the neck), labelled "for discussion, not for cutting". Nothing from the old Fusion design, and not `design.json` (its jack note is stale: check C-2).
- **The plan on one page:** what the guitar is (a carved-top, Fly-derived offset, D-001, D-036, in alder with maple still possible, D-035, OPEN-10); that it'll be modelled in Fusion and sent as DXF plus STEP (D-020); the hardware chosen (D-050 to D-056); the order (model, parts measured, then the cut). Settled decisions only, each in plain words; no open value and no depth.
- **The top questions:** the two or three Josh picks from the list below (step 4). Questions 1, 2 and 4 decide the most about our files.

Done when: Josh has the two files, the one-page plan and his picked questions, and none of them states an open value.

### A new machine (a friend's CNC, a maker space, another shop)

Ask these first, in the first conversation, before building files or a program for it; each one changes what we make [F10-4; tested 2026-12-16, when a shop's machine turned out to need its own binary program format and its set-up didn't suit the body, D-128 on offset-fly]:
1. **Who makes the 3D program for the carved top,** and in what CAM? A DXF is 2D and carries only the outline and routes (list question 1).
2. **Work area and Z travel:** does the blank fit (offset-fly needs about 360 × 490 mm), and is there Z travel for the full blank thickness plus the tool's length?
3. **Controller and file format:** which controller, which CAM software, and which file it runs (G-code, Xilog `.pgm`, ShopBot `.sbp`)? Could they share one program that ran well on it, so ours can match its header, units and conventions?
4. **Tool table:** every bit by number, with type (flat, ball-nose, compression), diameter, cutting length and speeds; which ball-nose sizes they have for the finish (list question 4).
5. **Zero and Z sign:** which corner or point is X/Y zero, whether Z = 0 is the top of the blank or the table, and whether Z counts up or down as depth (list question 3).
6. **Hold-down:** vacuum, clamps, screws or a jig, and where clamps sit, so the program keeps clear of them.
7. **Flip and registration** (only if the flip topic is open: OPEN-04 on offset-fly): how they flip the blank and line up the second side (pins, a jig, squared edges), and how much waste that needs round the outline.

Done when: each answer is in `<project>/shop/answers.md`, or listed there as still open.

## The list

1. **3D finishing.** Can your Maestro set-up finish a 3D surface on your 3-axis machine from an imported STEP solid, with ball-nose passes from above? If it can't, how would you approach the carved top? (If you'd run a toolpath made in other software, which controller and post-processor would it need?)
   *Why:* it decides whether the carve goes as STEP or is shaped another way. SCM sells its full 3D module for 5-axis machines, though its base software lists 3-axis surface work, so only the shop's set-up settles it [D1-S5][B2-N5]. If the answer is no, the fallback is Josh's decision, not a default (P20).
2. **File set-up.** How would you like the 2D files? Specifically: your technology names or a sample DXF so our layers match; closed profiles drawn in a set direction; a particular DXF version; and lines and arcs only, or are 2D splines fine? (Fusion writes degree-5 splines; we can convert to degree 3 or arcs.)
   *Why:* Maestro takes its depths from the shop's technology names and cuts opposite sides for opposite profile directions [D2·15], so matching their set-up saves them rework.
3. **Origin and orientation.** Which point should be X/Y zero, and which face Z zero? We'd suggest one origin on the string centreline (our body is offset, so its bounding-box centre is about {bbox_offset_x} mm off it), with depths measured down from the top of stock. Which way should the neck point on your table?
   *Why:* on an offset body, a zero at the stock's centre is millimetres off the strings, and documented builds went wrong exactly there [C1-S1].
4. **Finishing tool and surface.** Which ball nose and stepover would you finish the top with, and at what slope do you change strategy? We'll check every hollow and slope in our model against that tool. Any feed guidance to avoid burnish marks in alder? We plan to sand about 0.3–0.4 mm off by hand afterwards.
   *Why:* any hollow tighter than the ball's radius comes out at that radius [B2-N3][D2-D1]. Professionals use 25–38 mm balls [D1-S1].
5. **Edge of the carve.** How do you stop the 3D pass at the outline, and do you cut the outline before or after the top? Would the top round-over be part of the 3D pass, a round-over cutter, or left for hand work?
   *Why:* one builder's finishing pass ran past the outline and grooved the sides [C1-S4]; no professional source settles who does the round-over [D1-F5].
6. **Thin wood.** The roof over our control cavity can be as thin as {lid_min} mm, carved with the cavity already hollow underneath. What's the thinnest roof you'd be comfortable with? The tongue under the neck and the walls beside the neck pocket are also thin: would you change anything there?
   *Why:* no professional source gives a minimum roof, so it's the shop's number [D1-A1]; thin wood near a neck joint tore out on one build [C1-L9].
7. **Pocket tolerance.** What do you hold on a flat-bottomed pocket in alder, in width and depth? The neck pocket is {pocket_w} mm wide, with a flat floor and {pocket_r} mm corners, and the heel is fitted to it by hand.
   *Why:* wood routers hold about ±0.025–0.13 mm [D2-T1], which sets how much oversize the heel needs (`heel_over`) [D1-C8].
8. **Machine, cutters and reach.** Which machine is it, with what bed size and Z travel? What's the smallest corner radius you'd like us to allow, and your longest-reach cutter for a {cav_d} mm cavity and the full-thickness outline? Are small features inside the cavity fine: a Ø{toggle_relief_d} mm relief, Ø{pot_lug_d} mm lug holes, and a small wire well inside a pickup route ({wire_well_bridge})?
   *Why:* corner radii, deep cavities and small features all depend on the cutters they stock [B2-R5][B2-R7].
9. **Holes on the machine.** Would you drill the two bridge-stud insert holes (Ø{insert_d} × {insert_depth} mm) from the top in the same set-up as the plate recess, and the neck-screw clearance holes? Pot and toggle holes from the top after the carve: small-cutter contours, or drilled? Does your machine have horizontal boring heads (for the side jack)?
   *Why:* the stud holes set the bridge's spacing and the intonation baseline; drilled holes beat marked ones [C1-L5][C2-Ho9].
10. **Checking before the cut.** Could you show us Maestro's simulation of the 3D pass on our model before the cutting day? Would a depth table, or a contour map with station sections, help your check?
    *Why:* professionals check a carve with sections before cutting [D2-S5]. Whether we make the contour map is Josh's call (OPEN-17); the answer informs it.

### Conditional: ask only if the topic is open

- **Blank and flip** (pinned; only after Josh opens P28): What blank thickness and margins do you need so you can face both sides and finish at {t_blank} mm, and how long should it acclimate in your shop? How would you hold and flip it: pins (round and diamond, or a third keying pin), tabs or a continuous border, band-saw first? Could we add an L-shaped check slot in the waste?
- **Neck CNC** (only if Josh decides some neck work goes to the shop; see `<project>/decisions/OPEN.md`, P22): Would the body and neck fit in one day? What holds a long, thin neck blank flat along its length? Can the neck's registration pins be the holes the fretboard locates on?
- **Templates** (if the neck is all by hand): Could you cut our neck template boards from DXF on the cutting day?

## Where each question came from

| # | Sources merged |
|---|---|
| 1 | B2 open questions 1–2 [B2-Q]; D1 shop question 2 [D1-Q]; archive TODO shop questions 2 and 4; archive playbook §1.12 question 1 |
| 2 | D2 shop questions 1, 2, 4 [D2-Q]; B2 question 3; TODO question 3 |
| 3 | C1 shop question 2 [C1-Q]; B2 questions 4–5; D2 question 3 |
| 4 | D1 questions 1, 3, 9; C1 questions 5, 12; D2 question 5; §1.12 question 2 |
| 5 | C1 question 6; §1.12 question 3 |
| 6 | C1 questions 7, 11; D1 question 7; §1.12 question 4 |
| 7 | D2 question 6; D1 question 8; C2 shop question 2 [C2-Q] |
| 8 | TODO questions 1, 5, 6; B2 question 6; C2 questions 3–4; C3 shop question 1 [C3-Q] |
| 9 | C2 question 1; C1 questions 8–9; D2 question 7 |
| 10 | D2 questions 8–9; C1 question 13; B2 question 12 |
| Blank and flip | C1 questions 1, 3, 4, 10; D1 questions 4–6; B2 questions 7, 8, 10; §1.12 question 5 |
| Neck CNC | TODO question 7; C1 question 14 [C1-L22, C1-L21] |
| Templates | E4 open question 1 |

**Dropped:**
- B2 question 9 (carve before or after the routes): the shop's call; it doesn't change our files.
- B2 question 11 (an arc-floored pocket): superseded, since the pocket floor is flat and the 1° pitch is on the heel [B2-R8].
- B2 question 1's STL tolerance: we send STEP; STL only on request [D2-S3].
