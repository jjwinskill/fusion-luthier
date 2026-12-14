# Status

**Updated:** 13 Dec 2026, S4 done (layout sketches); S5 next. Rewrite this file at the end of every session (P0).

## Stage

**Sourcing settled; the rebuild is under way: S1–S4 done (parameters, components, datums, layout sketches); S5, the blank, is next.** Research rounds A–F are done; the playbooks are in the fusion-luthier plugin (`plugins/fusion-luthier/`). Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 13 Dec, **S4 part 2**: the other five layout sketches (neck joint, pickups, controls, trem studs, crease), all fully constrained; unsaved since version 3. Picture in `fusion/shots/`.
- 13 Dec, **S4 part 1**: `LAYOUT_centre_scale` and `LAYOUT_outline` (43 named points, 0.82 mm worst / 0.13 mm average from the drawing, D-044; same 8 bends as the drawing), fully constrained. Saved as Fusion version 3 (interim).
- 13 Dec, **S2–S3**: nine components and the root datums (`Back`, `Top of blank` at `t_blank`, `Centreline`), two healthy groups; flex test on `t_blank` passed; not saved since M01. Claude now sets test settings (D-103).
- 13 Dec, **S1 parameters**: 86 loaded from `parameters.md` (`s01_parameters.py`), verified, saved as M01 (version 2, local `.f3d`). Check C-10: five bridge rows are still the Gotoh 510's.
- 13 Dec, **P34 step 0 done** (log, 13 Dec): names (D-019); reference saved read-only by Josh; project "fusion-luthier" and design "offset-fly" created and saved through the MCP; tests T1–T6 and T8–T11 run and written into the playbooks (T7 skipped by choice; T12–T15 at P36); health checks look inside timeline groups; guard dry run passed; `_template.py` saved with its report path fixed.
- 13 Dec: **wave 1 stock re-checked** (all in stock at StewMac except the chrome mini toggle, which Allparts has). **Selector settled (D-100):** keep the mini, with the relief and cavity routed so a Switchcraft short fits if the mini fails at the mock-up.
- 13 Dec, sourcing (D-080 to D-094): the policy (P35) and site catalogue; bridge Wilkinson/Gotoh VS-100N (D-093), pickups StewMac Modern P-90 pair (D-094), chrome hardware by default (D-091); finishes playbook (P36).
- 13 Dec, grill rounds 1–2 (D-068 to D-079): the 2% scope rule, standing commit and push, the horn minimum (39 / 30 / 27 mm), the repo renamed fusion-luthier and published under MIT, the acceptance tests planned.
- 13 Dec: acceptance test 1 passed [D-074]. The public git history was rewritten to remove library file names, and `scripts/privacy-check.sh` now blocks commits that stage private terms. The email to the shop is drafted in `private/` (never tracked).

## Next three actions

1. **Josh orders wave 1** (P35, "Order waves"; stock re-checked 13 Dec): at StewMac, the VS-100N bridge #3533 (D-093), the Modern P-90 pair (D-094; cover colour waits on OPEN-14) and two pots #0117; at Allparts, the chrome mini toggle EP-0080-010 (D-100, D-091). Measuring them clears the parts gate for the body.
2. **Rebuild, S5 the blank** (P34 step 5): extrude `LAYOUT_outline`'s closed profile from `Back` by `t_blank` in `Body`; ray probes at Fusion X 0, Y 230 and 240; the curvature-comb picture of its top edge (P34 step 4.5); flex `t_blank`; save as checkpoint `M02`.
3. **Rebuild, S6 the dome** (P34 step 6, `dome-crease-edges.md`): Claude sets up the Form; Josh sculpts. Before S11: check C-10.

## Coming up

- **Wed 16 Dec, morning:** Josh meets the shop. Mainly a consulting conversation, not the cut, and there's no finished model yet. What to bring: "First conversation" in `playbooks/shop/questions.md` (P19).

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`), version 3 (interim, after S4 part 1; M01 = version 2); parametric, Hybrid, mm. Fusion shows it as "offset-fly v1"; scripts match on the data file's name.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 13 Dec, after S3 (`<project>/fusion/state/last.json`); M01's is in `versions/M01/`.

## Code tasks (do each when first needed, not now)

- **Sandbox dependencies** [D-016]: repoint `tools/strength/horn_test.py` to `<project>/design/` and `tools/strength/fea.py` (before P8 runs here); vendor the outline editor (P7 step 2) into `tools/`; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (pinned: only when Josh raises it).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **Later:** stud inserts before or after finishing (OPEN-24).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1], including the mini toggle test (D-100) → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).
