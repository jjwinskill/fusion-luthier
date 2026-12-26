# Status

**Updated:** 26 Dec 2026: the first print, the neck in gold silk, came out and Josh is happy with it. The fretboard is next, in separate pieces (Josh); a fit test block prints first. Rewrite this file at the end of every session (P0).

## Stage

**The body is whole at M09 in Fusion; a print model runs ahead of it.** The print model (3D Builds page "Offset fly guitar", private; `design/print-model/README.md`) adds a deeper neck pocket, a smoothed crease run-out, and the first complete neck and headstock [D-129, D-130]. Josh prints it, judges the look and lists changes; then the liked changes go into Fusion and the CNC model is finished. Not modelled in Fusion: the cover (S14), hardware dummies (S15), the belly cut (OPEN-30), the neck. No parts are bought.

## Last thing done

- 26 Dec, **the first print is done**: neck and headstock in gold silk (`2b_neck_and_headstock_gold-silk.3mf`), on the settings that worked for Josh in the cold garage. Josh: "The neck printed successfully and I'm happy with it for what I've got". Later, no rush: filler and sanding on the back. He hasn't judged the headstock's shape yet. The other plates now have the same settings and gyroid fill (`…_all-plates_v5.3mf`). Layouts that stand the parts up are tested on paper only (`design/print-model/README.md`); the fretboard on edge is the first trial. It is now separate pieces on separate plates: slotted board, 22 frets, nut and 10 dots, glued together (README, "How they fit"). Order: `3c_fretboard_fit-test.3mf`, then frets, then nut and dots, then the board with the gaps the test picks (`3d_fretboard_pieces.3mf`). Test-sliced, nothing printed. Josh picks the colors (board not orange). The printed bridge stays as drawn, with no string holes (Josh, 26 Dec), so plate 5 is ready to print.
- 26 Dec, **the control cover curves to follow the back** at the corner by the jack (C-17, D-131), in the print model only: plate 6 and the six-plate project replaced (`…_all-plates_v3.3mf`), all six plates test-sliced again. The one-piece cover is still flat and stands off the back at that corner. Picture: `fusion/shots/2026-12-26_print-model_curved-control-cover.png`.
- 24 Dec, **the hardware for the print model**, every part true to size at 80% (D-129): bridge with block and arm, spring claw and springs; two back covers and a one-piece cover to compare; barrel jack; strap buttons; and a new body file with their holes. Six plates in one Bambu Studio project, all test-sliced, nothing printed. New checks C-23, C-24. Pictures: `fusion/shots/2026-12-24_print-model_*.png`.
- 22 Dec, **the print model**: ridge below the crease smoothed (C-20), pocket at a provisional depth (C-15), neck, headstock and hardware stand-ins drawn, four H2S plates test-sliced. The body plate was later replaced with a finer mesh of the same shape (the first one showed a faint trace of the old ridge line). Nothing printed yet. Pictures: `fusion/shots/2026-12-22_print-model_*.png`.
- 17 Dec, **D-128**: the first shop is out; the machine is to be chosen. Lessons of 14–16 Dec written into the playbooks.
- 15 Dec, **M09** saved: curves, routes and holes (provisional). Earlier history: `decisions/log/2026-12.md`.

## Next three actions

1. **Print and judge (Josh):** he chose the first headstock for the print on 22 Dec (the final shape is still open). The neck and headstock are printed; next the fretboard, then the body with holes. Files and notes in `shop/outbox/2026-12-22_print-model/`. Look at the headstock's shape, how the crease fades, the heel, and the body's proportions with a neck on.
   - With it in hand, he can settle: two back covers or one (OPEN-06), the strap button on the horn (OPEN-07), the jack (OPEN-08). Still not modelled: neck screws and ferrules, strings, pots, wiring.
2. **Change what he doesn't like** in the print model, get a fresh-eyes review (P16) before calling any shape final, then settle the neck's open choices one at a time (OPEN-05; checks C-21, C-22) (P21).
3. **Carry the liked changes into Fusion** (P3): the smoothed run-out, the pocket depth once the bridge is measured (OPEN-01), the neck. Alongside: choose the machine (D-128, P19 "A new machine"), and order wave 1, the bridge first.

## Coming up

- Nothing dated. The machine is to be chosen (D-128).

## Blockers

- **Nothing blocks the print.**
- **Before cut files go out:** the parts gate (nothing bought, so nothing measured: `parts/parts-list.md`); Josh's open calls that set cuts (`decisions/OPEN.md`), OPEN-01 first; the chosen machine's answers.

## Fusion state

- **Not running on 22 Dec; nothing in Fusion changed since M09.** The print model's changes are not in it.
- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`): version 13 = **M09** (15 Dec: S11–S13 routes and holes, provisional; healthy; 2851.66 cm³). Version 12 = **M08** (the curves), 11 = **M07**, 10 = **M06**, 9 = **M05**, 8 = **M04**, 5 = **M03**.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 15 Dec, M09 (`fusion/state/versions/M09/`: state report and the `.f3d`, git-ignored; top_grid skipped): version 13, saved, healthy; tag `M09`.

## Code tasks (do each when first needed, not now)

- **Sandbox dependencies** [D-016]: `tools/strength/` is repointed (14 Dec). It and `tools/dome/propose.py`, `viewer_data.py` still run in the sandbox's venv (`~/Documents/ci-sandbox/shape-tooling/.venv`: numpy, scipy, shapely, gmsh, scikit-fem); give the repo its own (a `requirements.txt` and a setup line in P2); the outline editor's curve is vendored (`tools/outline/hobby.py`), its drag-and-check UI and `rebuild.py` checks still run from the sandbox; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Raised:** OPEN-01 pocket depth (final once the bridge is measured); OPEN-04 flip and back cut (ask the chosen machine's owner).
- **Neck:** OPEN-05 details, C-21 string break at the nut, C-22 slim headstock, OPEN-29 how the back flows into the heel.
- **Body, at Josh's pace:** OPEN-30 belly cut; C-16 to C-19; C-12 and C-13 (quick yes or no).
- **Before the shop package:** OPEN-02, 03, 06, 07, 08, 17, and heel fit (OPEN-05 #9).
- **Later:** OPEN-09 to 12, OPEN-24.
- **Lessons to write up (P32):** the 3D Builds route (a STEP export in, a neck drawn as formulas, 3MF plates out) has no playbook or index row yet.

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1], including the mini toggle test (D-100) → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).

- **When sanding the body:** check the scoop under a low raking light for faint ripple bands from the model (D-125); sand them out before any gloss finish.
