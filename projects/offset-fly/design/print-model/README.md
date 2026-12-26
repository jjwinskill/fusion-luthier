# The 80% print model (22 Dec 2026, hardware added 24 Dec, control cover curved 26 Dec)

A reduced-size model of the whole guitar to 3D print and judge before the CNC (computer numerical control) model is finished [D-129]. It lives in the private 3D Builds page "Offset fly guitar". Fusion's own design (M09) is unchanged.

- `source/`: the page's part files (Partdown text). The body also needs the reshaped STEP file, which `ridge/` makes.
- `ridge/`: the script that takes the ridge out of the M09 body. It moves only the heights of the scoop's and the round-over's control points, and works only on the M09 export, because it names that file's faces by number:
  `M09_STEP=<repo>/projects/offset-fly/shop/outbox/2026-12-16/offset-fly_body.step python ridge.py out.step` (numpy, scipy; about 15 seconds; checked 22 Dec: gives the same file every time).
- `finer_print_mesh.py` (use the full-size body STEP): run on the body's print file after exporting it from the page. The page's export leaves triangles coarse enough to show a faint trace of the old ridge line; this splits them onto the exact surface.
- Print files, print notes and full-size STEP files: `shop/outbox/2026-12-22_print-model/` (git-ignored).

**The line still drawn on the page** along the old ridge is the border between two surface patches, not a ridge. From the armpit to about level with the gap between the pickups it is the crease, a real corner of 5–13°, kept on purpose. Below that the two sides meet within 0.3° (it was 3.3–4.5° in M09), with up to about 1.5° in the last few millimetres at the rounded edge.

**Laying the parts out for printing (researched 26 Dec, all test-sliced, only the flat neck printed; Josh is happy with it, though its back needs filler and sanding to be smooth).** Steps show on faces that are nearly level, so a gently curved face prints smoother the steeper it stands. "Steps" is the share of the visible face with steps wider than 1 mm.

| Part, layout | Steps | Time, gyroid / rectilinear | Notes |
|---|---|---|---|
| Neck alone, flat, 0.12 mm layers | 22% | 5 h 51 / not run | steps on the curved back |
| Neck alone, on edge, leaning 30° | about 3% | 8 h 00 / 6 h 33 | **not ready:** most of the support sits at the foot and none reaches above 29 of 45 mm, so the lean isn't propped; layers still run along the neck |
| Fretboard, flat, 0.12 mm | 62% | 2 h 52 / not run | 9.5" radius and frets come out in steps |
| Fretboard, on edge, leaning 20° | 0% | 3 h 41 / 3 h 18 | **rejected:** the supports reach only 2 mm up, so the board hangs unpropped |
| **Fretboard, straight up on its bass edge, 0.16 mm (chosen)** | playing face 0%, treble edge stepped | not run / 2 h 53 | Bambu Studio's own 8 mm brim and slow-down by height, no supports; the edge is leveled first, because the board tapers 0.9° each side |
| Body, flat, 0.2 mm | 31% | 16 h 01 / 10 h 59 | grid fill was 11 h 17 |
| Body, flat, 0.12 mm | 26% | 23 h 20 / not run | finer layers barely help |
| Body, standing, leaning 15°, 0.2 mm | 0% | 16 h 35 / 11 h 49 | 309 mm tall, stands almost entirely on supports: the risky one |

- **Tilting the neck lengthwise** (up to about 55° fits) also removes the steps, but the layers then cut across the neck and it can snap. One team's neck with the layers across the strings "broke within minutes" (HackSpace, reprinted by Raspberry Pi magazine; read in full).
- **Where the fretboard-on-edge set-up comes from** (checked 26 Dec, after Josh asked):
  - *Sourced:* printing upright for a smooth playing face is reported by two hobby designers (a travel guitar on MakerWorld, its fretboard in two pieces; an all-printed guitar on Printables), but both pages refuse automated reading, so this rests on search summaries. A WPI student thesis (2025, not peer reviewed) says fretboards should be turned to get a consistent surface, which may need supports. Nobody found printing a one-piece board this long on its edge.
  - *Bambu Studio's own tools* (Josh: it "supports a lot of options"): brim, and slow-down by height (from 200 mm/s at 10 mm up to 80 at 45 mm). A raft also slices, but leaves a rough edge. Its automatic supports only grow under overhangs, so they can't brace an upright wall, and on the leaning layouts they stop near the foot. Check how high supports reach before trusting a leaning layout.
  - *Our own judgment:* straight up instead of leaning, no braces, and the filler under the body end (the only added shape). Snap-off braces were tried and set aside; if an upright part wobbles, copy the print-tested "sway brace" in github.com/gittrahan/support-fins, `docs/FIN-SPEC.md`.
  - *No source gives* a safe height for a wall this thin. General guides favor a wide brim over a raft, and slower printing. One warns that long parts lift at the corners first.
- **Fill:** grid lays two directions in one layer, so its lines cross. Gyroid and rectilinear don't. Checked in the sliced files.
- **Brim on the standing fretboard:** it touches the lower ends of the frets, so it gets cut there, not pulled. A filler up to 0.7 mm thick sits under the body end, where the edge rises off the plate.
- Pictures: `fusion/shots/2026-12-26_print-model_layout-layers.png`, `…_layout-standing.png` (both show earlier ideas; the first one draws full-height supports that the slicer doesn't make), `…_fretboard-on-edge.png` (with the braces that were set aside).
- **Frets, nut and dots on the print:** one piece with the board, so all one color. 22 frets stand 1.16 mm above the board, the nut 1.96 mm. The dots are only dents, 4.8 mm across and 0.43 mm deep. The page draws board, frets and nut as separate parts; `print_board` joins them for printing.
- **Coloring the frets, nut and dots (compared 26 Dec, test slices only, warm-up included). Josh chose separate pieces, on different plates:**

| How | Time | Plastic | Playing face |
|---|---|---|---|
| One piece on edge, one color (3b), frets and dots painted by hand | 2 h 53 | 65 g | smooth |
| One piece flat, the printer changes colors (56 changes, 0.12 mm) | 4 h 04 | 87 g | stepped, and hard to sand between the frets |
| One piece on edge, the printer changes colors (499 changes) | 19 h 11 | 319 g | smooth |
| **Separate pieces (chosen):** slotted board on edge, frets on their sides, nut and dots flat | 3 h 20 + 0 h 46 + 0 h 23 | 72 g | smooth |

  - *How they fit* (`fretboard_pieces.py` draws them, `fretboard_plates.py` lays out the plates; nothing printed yet). Josh: "My biggest concern here is not fitting them too snugly or too loosely so that we can easily glue them in without trying to force or break the parts."
    - A fret is a crown 2.2 mm wide with a tongue 1.64 mm wide and 1.3 deep. The tongue is flush with one side, so the fret lies flat to print, and on the other side the crown reaches 0.56 mm past it and hides the gap. The crown rests on the board, so slot depth doesn't change fret height; 0.2 mm is left under the tongue for glue.
    - Slots stop 1.6 mm short of the board's edges: no slot shows from the side, and the brim can't get into them. At least 2.6 mm of board is left under a slot.
    - The nut's slot runs right across. Dots taper by 0.3 mm so they start easily.
    - **The gap is set by a test, not by the numbers below.** The test block (`3c_fretboard_fit-test.3mf`) prints standing up like the board, with 0.10, 0.15, 0.20 and 0.25 mm of room each side for frets, 0.10 to 0.25 for the nut and 0.10 to 0.30 for the dots. The board file is drawn at 0.20 (nut 0.17) until then: rerun `fretboard_plates.py` with the winning gaps.
    - *Read, 26 Dec:* Sovol gives 0.15–0.25 mm each side for PLA parts that slide together, and says a bulged first layer binds first; a University of Florida makerspace guide gives 0.15–0.20 for sliding and 0.20–0.25 for loose (it doesn't say whether that is each side), and advises eased edges. Bambu forum users report holes about 0.2 mm under size, and disagree about slots. No source gives a gap for gluing.
    - *Caught in the sliced files:* the first frets touched the plate along a strip only about 1 mm wide (now about 1.7); and the board's layer start marks all fell on the playing face, so it is turned half round to put them on the glue side. The earlier `3b` file has that fault too.
    - The 3D Builds page still joins board, frets and nut for printing (`print_board`). Update it once the gaps are settled.
  - *Sourced:* a 2025 paper on printed acoustic guitars lists about 0.13 mm for a tight fit (arXiv 2510.12823, search summary only). Loose printed frets in slots, tried smaller first and sanded to fit, are reported by one designer (Behance; page refuses automated reading, summary only). Hackaday (2019, read): printed frets never match polished metal. *Our own judgment:* the bar shape, printing the frets on their sides, and the choice itself. No source compares ways of coloring a fretboard.
  - *Real wire is possible after all:* an earlier note to Josh said real fret wire is too wide at 80%. True of jumbo, but the smallest common guitar wire (Dunlop 6230, 1.98 × 1.09 mm on lutherie.net's chart) is close to our 2.23 × 1.16. Not sourced or priced.
  - Picture: `fusion/shots/2026-12-26_print-model_fretboard-pieces.png`.

**What differs from M09:** the pocket is 19.5 mm deep instead of 15.9; the ridge below the crease is gone (the surface moved at most 0.27 mm below the bridge pickup, up to about 0.8 mm near the armpit).

**Placeholders, not decisions:** nut 43 mm; neck depth 21.0 / 22.5 mm; radius 9.5"; heel 25 mm with the board; headstock 13.7 mm thick, 3 mm below the board line; ebony-coloured board; knobs and tuners (not chosen yet), drawn at typical sizes.

**Hardware is true to size at the body's 80%** [D-129, clarified 24 Dec]. Printed thicker than true scale so it survives: spring hooks and loops 1.76 mm (true 1.04), claw metal 1.28 mm (true 1.04). Claw screws are 17 mm long, not 36; the stud inserts are 7.2 mm across, not 8.0, so they drop in.
