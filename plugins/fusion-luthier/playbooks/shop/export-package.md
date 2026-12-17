# The shop package (P18), a cutting program (P37), and stock and flip geometry (P28, pinned)

What we hand a 3-axis CNC's owner (a commercial wood shop, a friend's machine, a maker space): clean geometry, one stated origin, and a depth table. How the owner holds the blank, which tools they use and how they program the cut are their call. We offer, we don't impose [D2-H2]. Before building anything, ask what the files are for and who gets them (rule 22): on offset-fly a presentation deck was half built when the need was files to hand a friend (D-127).

Acronyms in this file: CNC (computer numerical control), CAM (computer-aided manufacturing), DXF (drawing exchange format), STEP (standard for the exchange of product model data), STL (stereolithography mesh), PDF (portable document format).

## What SCM's Maestro accepts

The shop programs in SCM's Maestro. From its user manual (rev. 23, 2021) [D2·15]:
- **3D:** STEP and IGES (initial graphics exchange specification). An assembly is split into parts, and each part is **turned so its longest side runs along X and its thinnest along Z**, whatever our frame was. So the README states our origin in words.
- **DXF:** versions 12 to 2013. Imports LINE, CIRCLE, ARC, POLYLINE2D, LWPOLYLINE, POINT, TEXT, ELLIPSE and SPLINE (2D). **3D splines and 3D polylines are dropped.**
- **Layers:** `XLYP<face>T$<technology>$`, faces 1 (upper) to 6 (lower). Layer order is machining order. **Depth comes from the shop's named technology, not from the layer name.** So the depth table is what the shop keys in.
- **Profile direction matters:** with tool compensation, clockwise and anticlockwise profiles are cut on opposite sides. Imported curves can arrive unjoined or reversed [B2·27].
- Maestro is SCM's own; whether the shop's licence finishes a 3D surface on a 3-axis machine is a question for them (P19).

## CAM by machine

Acronyms here: CAM (computer-aided manufacturing), DXF (drawing exchange format), STEP, STL as above.

- **A DXF is 2D.** It carries the outline and the flat-floored routes, never the carved top. The carve needs 3D CAM working from the STEP (or STL) on the owner's side, or a program we make (P37). Ask who makes the 3D program in the first conversation, before anything else is built (P19, question 1) [F10-4].
- **SCM machines running Xilog** take `.pgm` programs, a binary format with no public description. Xilog converts its plain-text source, `.xxl`, to `.pgm`, so `.xxl` is what we hand over. Autodesk's library post `scm.cps` ("SCM-Prisma 110, generic post") writes `.xxl` for 2.5D drill-and-route work: it linearises 3D moves, refuses cutter compensation and writes the tool as `T=` on each block, so treat it as a base to edit [F10-1, F10-2]. One known-good program from the machine shows its header, tool numbers, origin and Z sign; get one first.
- **Fusion's CAM on a Personal licence** keeps 3-axis milling but has no rapid moves (every link runs at cutting feed: safe, but slow on a deep carve) and no automatic tool changes (one tool per program unless the operator changes tools by hand) [F10-3].
- **Other controllers** (Mach, GRBL, a maker space's ShopBot or similar): find the matching post in Autodesk's library, or use the CAM the machine's owner already runs; many hobby CAM programs take STL for 3D carving [judgement].

## P18. Get the files ready for the shop

**When:** "get the files ready for the shop", "make the package for the shop", before a file review or the shop day, once the model is checked.
**Reads:** `<project>/STATUS.md`; `<project>/design/parameters.md`; `<project>/parts/parts-list.md`; the latest check report; `<project>/shop/answers.md`; `<project>/decisions/OPEN.md`.

**Before you start:**
- A checked, versioned Fusion model exists. Before the rebuild there isn't one: for a first meeting with the shop, use "First conversation" in `playbooks/shop/questions.md` (P19), not this procedure.
- P14 passes, or each failure is a flag Josh has accepted in `<project>/decisions/`.
- The parts gate (P17) is met, or the package is labelled "for review, not for cutting".
- Josh has said to export. Claude never exports or sends without his say-so (CLAUDE.md).

1. **Version.** Ask Josh to create a version named for the package (P31).
   Done when: the version exists and its name is noted for the README.
2. **Origin.** One named origin point on the string centreline, in a root layout sketch. The flip axis is the string centreline. Report how far the body's bounding-box centre sits from it: on our offset body they differ by `bbox_offset_x`, so "centre of stock" is the wrong zero [C1-S1].
   Done when: the script prints the origin and the box-centre offset.
3. **Check the export sketches** (script, read-only):
   - one machining operation per sketch, on a flat datum [B2-D1];
   - closed profiles of lines and true arcs [D2-J1];
   - route corners ≥ `r_tool` + `corner_margin` [B2-D2], and ≤ the part's own corner [B2-R6];
   - cover corners ≥ the ledge's corners [B2-R3];
   - names are labels only; use the shop's technology names once they've given them [D2·15].
   Done when: the script lists every export sketch as closed, with its corner radii passing.
4. **Write the DXFs outside Fusion.** Fusion refused its sketch DXF export through the API (15 Dec), so read each export sketch's curves in a read-only script (points along every curve from its own evaluator) and write plain **R12 DXF** with **one closed POLYLINE per contour**, points no more than 0.2 mm apart, every Z = 0, in mm. Check each against its sketch: within 0.005 mm (offset-fly: 0.003 mm, 25 contours on 17 layers) [tested 2026-12-15]. The writer is `tools/shop/dxf_r12.py` (kept from the 15 Dec run; its input is the sampled-curve JSON from the read-only Fusion script, which wasn't kept: rewrite that part when next needed).
   - **Files:** the outline; the top routes; the back routes, drawn in the same top view as the STEP (state in the README that they flip with the body, X to −X); and one file with everything.
   - **Layers:** until the machine's owner gives a layer scheme, one layer per route, named by what it is and its depth, with `_PROV` for a provisional size and `_BACK` for the back: `NECK_POCKET_D15.9_PROV`, `CAVITY_D35_PROV_BACK`, `POT_HOLE_DIA10_D26.5`. Once they give their own names (for Maestro, technology names), use theirs [D2·15].
   - If the owner wants true arcs, or one LWPOLYLINE with arc bulges per profile, convert (step 5).
   Done when: the files are in a staging folder and every contour is within 0.005 mm of its sketch.
5. **Clean and check every DXF outside Fusion** with `tools/dxf_check.py` (ezdxf; write it the first time it's needed) [B2-E3]:
   - each profile closed, wound one way (clockwise seen from that face), with the direction recorded [D2-SC2]; arcs or bulges only if the owner asks;
   - flatten splines to lines and arcs within 0.01 mm, unless the shop has said 2D splines are fine [B2-D6][B2·10][judgement on the tolerance];
   - back-side files: mirror x → −x about the flip axis, so each reads as the machine sees it after the flip [C1-L18]. If the shop wants one file with face layers instead, ask how they draw face 6 before mirroring. A review set before that's asked may keep the back in the top view, as long as the README says so (offset-fly, 15 Dec);
   - then check: only Maestro's 2D entity types; every Z = 0; every profile closed; no duplicates or overlaps; units mm; DXF version 2013 or older [D2·15].
   Done when: `dxf_check.py` passes on every file.
6. **Export STEP:** one closed solid per side, in the same frame as that side's DXF [D2-SC1][B2-J8]. Export the Body only: no dummies, Stock or Neck.
   - Back side: Move/Copy the body 180° about the flip axis, export it, then undo. It's for export only [B2-P4].
   - Check the `FILE_SCHEMA` line (AP, application protocol, 214 or 242) [B2-C9].
   - STL at custom refinement, as well as the STEP, when the machine's CAM isn't known yet: many hobby CAM programs carve from STL. The STEP stays the master [D2-S3][B2·5]. Offset-fly, 15 Dec: STEP AP214 11 MB, binary STL 65 MB [tested 2026-12-15].
   Done when: one STEP per side exists and its schema is noted.
6a. **True-scale plan pictures** of the top and the back (a plan view from Fusion, or a sheet drawn from the measured top), labelled with the version, at a stated scale that prints 1:1 at 100% (offset-fly: 0.25 mm per pixel, with a 100 mm bar to check the print). Take them after the routes, or say in the README that they show none [tested 2026-12-15].
   Done when: both pictures exist and the bar measures 100 mm on a 100% print.
7. **Round trip** [B2-C8]:
   - insert each DXF into a scratch sketch at Z = 0, compare entity count and extents with the source (within 0.01 mm), then undo;
   - read each STEP outside Fusion with a free tool (for example build123d) and compare its volume with Fusion's, within 0.1 % [judgement].
   Don't open the STEP as a new Fusion document: Personal allows 10 editable documents [E3·13].
   Done when: every file matches its source.
8. **Two-side check** (script): the origin lies on the flip axis; overlay one through feature (the trem opening or a neck-screw hole) from the top and back files and get 0.00 mm offset [C1-L10]. If P28 is open, run its flip check too.
   Done when: the offsets are zero.
9. **Depth table** (template below), as a PDF, made by a script from `<project>/design/parameters.md` and the check report [B2-E2]. A Fusion Drawing is the other route, untested on Personal and through the server [A1-T3].
   Done when: every exported operation has one row.
10. **Lists:** the by-hand list, the mask list, the through-feature list [C1-L11] and the thin areas (tongue edges and pocket-mouth walls, marked "thin" [C1-L9]).
    Done when: each list is in the README or the PDF.
11. **Contour map and stations, only if Josh says yes to OPEN-17** (its trigger is this package: raise it now if it's still open). A plan with contour lines of the top every 2 mm [judgement on the spacing], plus sections at the bridge, each pickup, the neck pocket, the waist and the crease, each with heights [D2-S5]. Print it with P23's method. It's also Josh's check of the cut body (P24).
    Done when: the PDF exists with a scale bar, or Josh has said no.
12. **README for the shop** (template below).
    Done when: every line of the template is filled.
13. **Outbox.** Copy the package into a new folder, `<project>/shop/outbox/YYYY-MM-DD/`, and zip it (`<project>/shop/outbox/<fusion_doc>_YYYY-MM-DD.zip`) for handing over. The outbox is git-ignored: the files are large and can carry the shop's details. Never overwrite an earlier folder; after a later build, remake the zip. Josh reviews it and sends it; Claude never sends.
    Done when: Josh says it's sent.

**Log:** in `<project>/decisions/log/YYYY-MM.md`: the date, the version, the file list and what was sent. In `<project>/STATUS.md`: "package sent, waiting for the shop".

### Depth table template

**Header:**
- package date, the Fusion version name, and "for review" or "for cutting";
- blank as received (`blank_t_raw`, measured) and faced thickness (`t_blank`) [C1-L19];
- the dome's heights are measured from the back face (Z = 0 in the model), so the top side's Z is set from the faced back [C1-L2];
- the Z = 0 face for each side; the dome's crest height; the origin; units mm;
- "Hand sanding will remove about 0.3–0.4 mm; leave no more stock than that on the top" [D1-C7];
- masked features take no finish allowance; unmasked ones are sized with `finish_t` [C2-F2][C2-F3].

**Columns:**

| Op | Layer | Face (1 top, 6 back) | Profile direction | Depth from that face's top of stock | Floor Z from the back | Local depth below the carve at the route edge | Smallest inside radius | Through or blind | Full depth (for cutter reach) | Mask for finish | Machine or by hand | Lines up with | Parameter |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Sources: local depth [B2-R1]; face and direction [D2-A12]; full depth [C1-L7]; mask [C2-F2]; lines up with [C1-L11].

### By-hand list

Each is modelled and marked "by hand"; sizes are in the parameters.
- Side-jack bore at 45° with its spot face [C2-Ho4].
- Wire channels, with each one's length and entry angle so Josh can buy the drill [C1-L8].
- Spring-claw screw pilots [C2-B1]; the ground hole.
- Strap-button pilots and spot faces [C2-Ho7].
- Pickup-screw and cover-screw pilots [C2-Ho8].
- Neck pilots, drilled through the body (P26) [B3-D9].
- Ferrule counterbores and pot lug holes, if the shop doesn't cut them [B3-K8][C2-Ho2].

### Mask list

Neck-pocket floor and walls; the heel; the stud insert holes; the cover rebates; the pot and toggle holes (plugged); the jack's spot face [C2-F2]. The finish type is open (`<project>/decisions/OPEN.md`) and sets `finish_t`.

### README for the shop

A plain-text file, `README.txt`, written for someone outside the project, in this order [tested 2026-12-15]: what the set is ("a work in progress, not cut-ready", or "for cutting"); the file list, one line each on what it is and its format; the blank and the coordinates (units, which face is Z = 0, the axes and the body's extents); a depth table per side (layer, what it is, floor or ceiling Z, corner radius, bit); what isn't final, in plain words; what's done by hand; and the check results, passes and fails alike. Also:
- The origin in words: "X/Y zero is the origin point on the string centreline (pin 1 if pins are used), never the stock-box centre" [C1-L14].
- Which face is Z = 0 for each side; depths are positive down from that face's top of stock.
- Maestro will turn the STEP so its longest side runs along X; here is where our origin and flip axis are [D2·15].
- Units mm, scale 1:1. Profile direction used.
- Where the 3D surface ends: at the outline, or where the round-over starts. Nothing is cut below the side's top edge [C1-S4].
- The file list, the by-hand list, the thin areas, and the questions still open (P19).
- Per-side files, or one file with face layers 1 and 6: whichever the shop prefers [D2-H1].

### Never

- Never put a 3D curve in a DXF: Maestro drops it [D2-A13]. Planar entities on Z = 0 only.
- Never send STL as the master file: the STEP is [D2-S3].
- Never present our layer names as the owner's scheme. Ask for their technology names or layer template, and switch to it once given [D2·15].
- Never put cutting instructions (tools, stepover, tabs, feeds) in the package. Strater's numbers aren't targets, and those are the shop's choices [D2-A13]. Offer what we know in conversation instead.

## P37. Make a cutting program (a roughing pass, a CAM draft)

**When:** "make the cutting program", "can you output a roughing pass?", "write the G-code", "post it for their machine".
**Reads:** "CAM by machine" above; research F10; `<project>/shop/answers.md`; the latest design grid of the top (`<project>/design/dome/<name>_grid.json`) or the STEP.

The machine's owner normally programs the cut from our STEP or STL, in the CAM they know. A program from us is a draft for them to check, never something to run unseen [F10-4, judgement].
1. **Get the machine facts first** (P19, "A new machine"): controller and file format, work area and Z travel, tool table, zero and Z sign, hold-down. Anything not yet answered is an assumption, listed at the top of the program and in the README.
   Done when: every fact is answered or listed as an assumption.
2. **Pick the route,** in this order: the owner's own CAM from our files; Fusion's Manufacture workspace with the library post for their controller (Personal limits in "CAM by machine"); our own generator for a roughing pass only. `tools/cam/rough_xxl.py` writes a Z-level raster roughing pass with a flat bit as Xilog `.xxl` from the design grid: levels of a set step-down, a set stepover, stock left for the ball-nose finish, the bit's full width checked against the carve so it never cuts the finished shape, and ramped entries. It's a draft for one controller; adapt the writer for another [tested 2026-12-16, untested on a machine].
   Done when: the route is named, with why.
3. **Make it, labelled DRAFT,** with a picture of the toolpath and the assumptions in the file's header and the README (offset-fly: the tool number, spindle speed, feeds, origin, axes and blank size were all assumed).
   Done when: the program, its preview picture and the README section are in the outbox.
4. **Simulate before anything runs,** in the owner's software, and ask them to confirm each assumption.
   Done when: the owner has simulated it, or the README asks them to.

**Log:** the route, the assumptions and where the files are. If the machine changes (offset-fly, D-128), mark the draft shelved and keep the files machine-neutral.

## P28. Stock and flip geometry (pinned)

**When:** only when Josh opens "the body blank and the back cut" himself. Don't raise it. Until then, P18 sends per-side files on one origin, and the shop decides the rest.
**Reads:** `<project>/shop/answers.md` (hold-down, pins, blank); `<project>/decisions/OPEN.md`; C1 §3.

1. **Confirm what Josh wants to settle.** His idea from 12 Dec: a full-width border holds the piece while both sides are cut, then it's cut free by hand. That's a standard frame-and-tabs method with registration pins.
   Done when: the question is written in one line in `<project>/decisions/OPEN.md`.
2. **Stock component.** A separate `Stock` component, never merged with the Body [B2-P3]: the blank rectangle `blank_L` × `blank_W` × `blank_t_raw`, with `frame_margin`, `tab_w`, `tab_h` and `min_wall` from the shop's answers [B2-P2].
   Done when: the component exists and its size equals the measured blank.
3. **Pins on the flip axis.** Two pin holes on the string centreline, in the waste at the head and tail ends, at the shop's dowel size (`pin_d`) [B2-J3].
   Done when: the script reports both pin centres 0.00 mm off the axis.
4. **Offer, each on its own layer:**
   - pins drilled through from one side, in one operation, after the blank is clamped [C1-L15];
   - a round pin and a diamond (slotted) pin, or a third, off-axis keying pin, so the blank goes down only one way [C1-L16];
   - an L-shaped check slot in the waste, to prove the flip before the first top cut [C1-L17];
   - locating holes inside areas routed later (neck-pocket floor, trem route), and the neck-pocket centre as a datum [D1-S3];
   - a continuous border instead of tabs (an archtop maker leaves one about 6 mm thick and 8 mm wide so the vacuum still seals) [D2-A2];
   - band-sawing the rough outline first [D1-F4].
   Done when: each offer is a layer and a README line.
5. **Flip check** (script) [C1-L10]:
   - the origin and both pins on the flip axis;
   - the back's DXF is the top's frame mirrored about the axis (zero offset on a through feature);
   - the stock rectangle equals the measured blank;
   - the pin holes are in the back operation, through.
   Done when: every item reads 0.00 mm or "yes".
6. **Package** through P18. The README adds: "flip about the string centreline; X/Y zero is pin 1".
   Done when: the package is in a new outbox folder.

**Log:** the decision (P33) and `<project>/STATUS.md`. When the topic closes, remove its pin from Josh's pins file (`~/Documents/dev/career/docs/pins.md`).

**Why this matters.** Every documented flip failure was origin or pin geometry, and each was millimetres [C1-S1][C1-X1]:
- the CAM zeroed on the stock box's centre, not the neck centreline: 9.7 mm [C1·7];
- pins not on the work origin: 3.5 mm [C1·10];
- mixed origins between set-ups put a truss-rod slot 2 mm off [C1·6].
