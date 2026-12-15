# Status

**Updated:** 14 Dec 2026: the dome redrawn and checked in 3D with Josh (D-108 to D-115), roughed into Fusion by script and saved as **M04**; lessons written into the playbooks. Rewrite this file at the end of every session (P0).

## Stage

**Sourcing settled; the rebuild is under way: S1–S5 done (M03); S6, the dome, roughed in from option G and saved as M04 (only the bridge plate flat, falls only outward from the bridge, steepening evenly).** Research rounds A–F are done; the playbooks are in the fusion-luthier plugin (`plugins/fusion-luthier/`). Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 14 Dec, **the dome drawn, redrawn and roughed in** (D-108 to D-114): proposals A to G compared in a 3D viewer (artifact "Dome in 3D"); Josh's calls: only the bridge plate flat (D-112), no dip-and-rise (D-113), an even fall (D-114); G roughed into Fusion by `s06b_rough_in.py`, matching the preview within 0.004 mm; saved as M04.
- 14 Dec, **horn strength** (D-115, after D-111): the strength test reads the project outline and takes carved tops; a mesh check showed the 13 Dec "39 mm" depended on the mesh; Josh's rule is now that every load case breaks at 100 kg or more on the fine mesh. G's weakest case is about 200 kg (face knock); strap pulls at the elbow about 250 kg.
- 14 Dec, **lessons pass** (Josh: crystallize the learnings before next steps): the last two days' lessons written into the playbooks: presenting shape problems and options (rules 9 and 12), P7, P1, P31, rebuilding stages from scripts, drawn sheets, a tour procedure in P0; new check C-12 (treble horn at the strength bar).
- 14 Dec, **S6 set up**: "Dome (Form)" in `Body`, 8 × 8 faces, starting heights from the design numbers (edge ring at draft 11's heights, a level spine just under 44 mm from the bridge to the pocket). Healthy, flex passes, and a trial Split crosses. Starting shape: crest 43.9 mm, 23% of the top within 1 mm of it (the Fly about 5%); the armpit edge 33.9 mm against draft 11's 27. Sheet `fusion/shots/2026-12-14_S6_dome_start.png`, views `2026-12-14_S6_dome-start_*.png`. **Not saved** (M03 = version 5).
- 14 Dec, **the outline**: Josh's bass-horn tip "Quarter, eased wrist" (D-107), smooth lines with no wobbles (D-104), corners sized for cabinet-shop bits (D-106: outside at least 6.5 mm, inside 7). Fusion now holds the drawing's own curve exactly (test T16), and S4–S5 were rebuilt on it: 8 bends as drawn, tightest corner 6.5 mm, all healthy. Checks C-7 and C-11 closed. Saved as **M03** (Fusion version 5), tagged in git; state in `fusion/state/versions/M03/`. Pictures in `fusion/shots/` (2026-12-13 bass-horn sheets, 2026-12-14 comb).
- 13 Dec, **S5 and M02**: the 44 mm body blank from the outline, probes and flex test pass. The comb picture showed the outline sharper than drawn (18 bends against the drawing's 10, a 1.5 mm corner); retuned to 14 bends, tightest 2.3 mm, 0.76 mm from the drawing. Four corners are still sharper than drawn: check C-11, before S9. Saved as **M02** (Fusion version 4), tagged in git; picture `fusion/shots/2026-12-13_S5_comb_M02.png`.
- 13 Dec, **S1–S4**: 91 parameters from `parameters.md` (M01 = version 2); nine components; datums `Back`, `Top of blank`, `Centreline`; the seven layout sketches (outline 43 named points, D-044; neck joint, pickups, controls, trem studs, crease), all fully constrained. Claude sets test settings (D-103). Check C-10: five bridge rows are still the Gotoh 510's.
- 13 Dec, **P34 step 0 done** (log, 13 Dec): names (D-019); reference saved read-only by Josh; project "fusion-luthier" and design "offset-fly" created and saved through the MCP; tests T1–T6 and T8–T11 run and written into the playbooks (T7 skipped by choice; T12–T15 at P36); health checks look inside timeline groups; guard dry run passed; `_template.py` saved with its report path fixed.

## Next three actions

1. **Wednesday shop pack (due Wed 16 Dec, morning; Josh's first meeting at the CNC shop).** In `<project>/shop/`: a STEP export of the carved body from M06 ("Body blank"; Josh asked for it, D-008), the outline DXF checked against the D-107 outline, and a one-page handout (true-scale plan with the dome and crease, two 3D views, key facts: two-piece alder, 44 mm, 3-axis carve of the top, pockets cut straight down later; what isn't modelled yet: routes, pocket depth OPEN-01; the first-conversation questions from `playbooks/shop/questions.md`: bits stocked, ball-nose size, hold-down and flip, formats). Plus the 3D viewer link for his phone (artifact "Dome in 3D"). Never name the shop or its owner in git.
2. **S9–S10, the round-overs** (back, then top; Josh judges the radius: `edge_r_back` 4–6, `edge_r_top` 2.5–5; OPEN-15 rolled edge vs fillet). Fillets fail at shallow edges (the crease blend did), so plan to build some into a tool. Ask Josh once before S10 whether to strength-test the treble horn (C-12; no routine runs, D-116).
3. **Josh's errands:** order wave 1 (P35; the bridge first: OPEN-01, the pocket depth, waits on its measured saddle range); at the shop Wednesday, ask about bits (question 8). Then S11+ routes, gated by OPEN-01 and C-10 (bridge rows still carry the Gotoh 510's figures).

**Usage:** Josh has about 14% of his weekly allowance left until Wednesday morning (14 Dec): keep sessions lean, delegate heavy work to subagents with tight briefs, check usage before and after.

## Coming up

- **Wed 16 Dec, morning:** Josh meets the shop. Mainly a consulting conversation, not the cut, and there's no finished model yet. What to bring: "First conversation" in `playbooks/shop/questions.md` (P19).

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`), version 10 = **M06** (14 Dec: S8, the crease and scoop L10, healthy). Version 9 = **M05** (the crisp-cut fallback), 8 = **M04** (the dome), 5 = **M03**.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 14 Dec, M04 (`<project>/fusion/state/last.json`, copy in `fusion/state/versions/M04/`): version 8, saved, timeline 6 items (4 groups, the blank, "Dome (Form)" 10 × 9 faces from option G), healthy. Measured top `fusion/state/top_grid.json`; the S6 starting sheet kept as `design/dome/s6_start_grid.json`.

## Code tasks (do each when first needed, not now)

- **Sandbox dependencies** [D-016]: `tools/strength/` is repointed (14 Dec). It and `tools/dome/propose.py`, `viewer_data.py` still run in the sandbox's venv (`~/Documents/ci-sandbox/shape-tooling/.venv`: numpy, scipy, shapely, gmsh, scikit-fem); give the repo its own (a `requirements.txt` and a setup line in P2); the outline editor's curve is vendored (`tools/outline/hobby.py`), its drag-and-check UI and `rebuild.py` checks still run from the sandbox; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (pinned: only when Josh raises it).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **Later:** stud inserts before or after finishing (OPEN-24).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1], including the mini toggle test (D-100) → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).
