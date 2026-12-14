# Status

**Updated:** 14 Dec 2026, the outline changed (D-107), S4–S5 rebuilt as an exact copy (D-104) and saved as M03; S6, the dome's Form, set up for Josh to sculpt; lessons written into the playbooks. Rewrite this file at the end of every session (P0).

## Stage

**Sourcing settled; the rebuild is under way: S1–S5 done and saved as M03 (parameters, components, datums, layout sketches, the blank, on the D-107 outline); S6's Form is set up, unsaved, and Josh sculpts the dome next.** Research rounds A–F are done; the playbooks are in the fusion-luthier plugin (`plugins/fusion-luthier/`). Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 14 Dec, **lessons pass** (Josh: crystallize the learnings before next steps): the last two days' lessons written into the playbooks: presenting shape problems and options (rules 9 and 12), P7, P1, P31, rebuilding stages from scripts, drawn sheets, a tour procedure in P0; new check C-12 (treble horn at the strength bar).
- 14 Dec, **S6 set up**: "Dome (Form)" in `Body`, 8 × 8 faces, starting heights from the design numbers (edge ring at draft 11's heights, a level spine just under 44 mm from the bridge to the pocket). Healthy, flex passes, and a trial Split crosses. Starting shape: crest 43.9 mm, 23% of the top within 1 mm of it (the Fly about 5%); the armpit edge 33.9 mm against draft 11's 27. Sheet `fusion/shots/2026-12-14_S6_dome_start.png`, views `2026-12-14_S6_dome-start_*.png`. **Not saved** (M03 = version 5).
- 14 Dec, **the outline**: Josh's bass-horn tip "Quarter, eased wrist" (D-107), smooth lines with no wobbles (D-104), corners sized for cabinet-shop bits (D-106: outside at least 6.5 mm, inside 7). Fusion now holds the drawing's own curve exactly (test T16), and S4–S5 were rebuilt on it: 8 bends as drawn, tightest corner 6.5 mm, all healthy. Checks C-7 and C-11 closed. Saved as **M03** (Fusion version 5), tagged in git; state in `fusion/state/versions/M03/`. Pictures in `fusion/shots/` (2026-12-13 bass-horn sheets, 2026-12-14 comb).
- 13 Dec, **S5 and M02**: the 44 mm body blank from the outline, probes and flex test pass. The comb picture showed the outline sharper than drawn (18 bends against the drawing's 10, a 1.5 mm corner); retuned to 14 bends, tightest 2.3 mm, 0.76 mm from the drawing. Four corners are still sharper than drawn: check C-11, before S9. Saved as **M02** (Fusion version 4), tagged in git; picture `fusion/shots/2026-12-13_S5_comb_M02.png`.
- 13 Dec, **S1–S4**: 91 parameters from `parameters.md` (M01 = version 2); nine components; datums `Back`, `Top of blank`, `Centreline`; the seven layout sketches (outline 43 named points, D-044; neck joint, pickups, controls, trem studs, crease), all fully constrained. Claude sets test settings (D-103). Check C-10: five bridge rows are still the Gotoh 510's.
- 13 Dec, **P34 step 0 done** (log, 13 Dec): names (D-019); reference saved read-only by Josh; project "fusion-luthier" and design "offset-fly" created and saved through the MCP; tests T1–T6 and T8–T11 run and written into the playbooks (T7 skipped by choice; T12–T15 at P36); health checks look inside timeline groups; guard dry run passed; `_template.py` saved with its report path fixed.
- 13 Dec: **wave 1 stock re-checked** (all in stock at StewMac except the chrome mini toggle, which Allparts has). **Selector settled (D-100):** keep the mini, with the relief and cavity routed so a Switchcraft short fits if the mini fails at the mock-up.
- 13 Dec, sourcing (D-080 to D-094): the policy (P35) and site catalogue; bridge Wilkinson/Gotoh VS-100N (D-093), pickups StewMac Modern P-90 pair (D-094), chrome hardware by default (D-091); finishes playbook (P36).
- 13 Dec, grill rounds 1–2 (D-068 to D-079): the 2% scope rule, standing commit and push, the horn minimum (39 / 30 / 27 mm), the repo published under MIT; acceptance test 1 passed [D-074]; `scripts/privacy-check.sh` blocks private terms. The email to the shop is drafted in `private/` (never tracked).

## Next three actions

1. **Strength test of the carved horn first (Josh 14 Dec: "I'd prefer to give you more wiggle room").** Repoint `tools/strength/horn_test.py` to today's outline (D-107; it still reads the sandbox's pre-D-107 outline) and feed it a carved top h(x, y) in place of the flat horn; run a few smooth horn tilts to find how far the horn can fall at the reference strength (P8, C-12); then draw within that room. Awaiting Josh's go-ahead.
1. **Rough in the dome (D-108, brief D-109).** First a true-scale drawing of the proposed shape (contour map plus cross-sections, against today's sheet), no Fusion change; then, with Josh's OK and the Form closed (Finish Form), move the handle rows by script, then the P5 checks and pictures; Josh fine-tunes by eye. Flats only under the bridge plate and pickups; bass horn ≥ `horn_t_min` at its narrow part; armpit edge full enough for the scoop.
2. **Josh sculpts the dome** (P5, coached by P4): double-click "Dome (Form)" in the timeline. When he clicks Finish Form, run P5 steps 3–9 (health, the Split, seats, heights against the baseline), with P8 extended to the treble horn (C-12). Then S7, the Split. Before S11: check C-10.
3. **Josh's errands:** order wave 1 (P35, stock re-checked 13 Dec: at StewMac the VS-100N bridge #3533, the Modern P-90 pair, two pots #0117; at Allparts the chrome mini toggle EP-0080-010); and at the shop on Wed 16 Dec, ask which bits they stock (question 8 in `playbooks/shop/questions.md`), against D-106.

## Coming up

- **Wed 16 Dec, morning:** Josh meets the shop. Mainly a consulting conversation, not the cut, and there's no finished model yet. What to bring: "First conversation" in `playbooks/shop/questions.md` (P19).

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`), version 6 (Fusion's own "Updated From Offline Mode", 14 Dec 08:15, holding S6) after version 5 = **M03** (S5 on the D-107 outline; M02 = version 4, the old outline; M01 = version 2); parametric, Hybrid, mm. Scripts match on the data file's name ("offset-fly"), not the tab's.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 14 Dec, after S6 (`<project>/fusion/state/last.json`): version 5, timeline 6 items (4 groups, the blank, the Form), 91 parameters, healthy, unsaved. P5's baseline is `fusion/state/top_grid.json` and the S6 pictures. Each checkpoint's is in `versions/M<nn>/`.

## Code tasks (do each when first needed, not now)

- **Sandbox dependencies** [D-016]: repoint `tools/strength/horn_test.py` to `<project>/design/` and `tools/strength/fea.py` (before P8 runs here); the outline editor's curve is vendored (`tools/outline/hobby.py`), its drag-and-check UI and `rebuild.py` checks still run from the sandbox; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (pinned: only when Josh raises it).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **Later:** stud inserts before or after finishing (OPEN-24).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1], including the mini toggle test (D-100) → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).
