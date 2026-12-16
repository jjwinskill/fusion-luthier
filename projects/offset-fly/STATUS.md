# Status

**Updated:** 15 Dec 2026, late (orchestrator session): the body is modelled top and back and saved as **M09** (Fusion version 13): the smooth crease without the rail, round-overs with no pinch, routes and holes at provisional sizes. Files for the shop meeting are in `shop/outbox/2026-12-16/` (D-127). Rewrite this file at the end of every session (P0).

## Stage

**The rebuild has reached a whole body: S1–S13 done, saved as M09.** Outline, blank, dome G, the split, the crease and scoop (Meets 10 mm down, no rail), round-overs (Strat-like, eased at the horns, Crisp fold at the crease), top and back routes and holes (provisional: no part bought, pocket depth open). Not modelled: the cover (S14), hardware dummies (S15), the belly cut (OPEN-30), the neck. Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 15 Dec, **Josh's review of the round-over trial, and the fixes** (log, 15 Dec): the bass horn's top liked; the treble horn's size change too abrupt (a jutting point), the back should ease from the armpit (D-120); a lip on the back at the bass elbow; the crease ugly where it meets the edge, and wavy down the body. Fly study: its crease grows out of the edge rounding (from a fan-made scan), but Josh read the real photo as crisp, so the **Crisp fold** (D-121 revised); round-overs stay Strat-like because our body is thicker (D-122); belly cut idea OPEN-30; heel flow OPEN-29; D-114 reworded (never abrupt, not "even"). Diagnosis: **the waviness is in M06 itself**: the crease tool was lofted through 23 dense sections with nothing keeping the crease aligned, so its sharpness pulses at each section. A helper is rebuilding the crease tool (fewer sections, a corner point and a rail), then S8, S9 and S10, unsaved, for Josh to look at in Fusion.
- 14 Dec, **orchestrator session**: no Wednesday shop pack; keep modelling toward near-final, M06 kept (D-118). Round-overs by industry practice, the Strat as the reference; the sharp tips follow sharp-horn makers (D-119). Research F7 (Strat about 7/16"–1/2", 1/8" at the heel; little published for sharp tips). True-scale sheets of M06's edges (`fusion/shots/2026-12-14_roundover_{plan,sections,tips}.png`). Josh chose to try **option A, "Strat, eased"**: 1/2" top and back, 3/16" into the horn tips, 5/16" at the bass horn's outer corner (3/8" won't build), 3/8" along the low bass side, 1/4" where the crease meets the edge, 1/8" on the back by the neck screws. **Built in Fusion as an unsaved trial** (S9 and S10, healthy); waiting for Josh's look. The S8 cut left a 5.4 mm notch in the top edge, which S10 heals.
- 14 Dec, **the dome drawn, redrawn and roughed in** (D-108 to D-114): proposals A to G compared in a 3D viewer (artifact "Dome in 3D"); Josh's calls: only the bridge plate flat (D-112), no dip-and-rise (D-113), an even fall (D-114); G roughed into Fusion by `s06b_rough_in.py`, matching the preview within 0.004 mm; saved as M04.
- 14 Dec, **horn strength** (D-115, after D-111): the strength test reads the project outline and takes carved tops; a mesh check showed the 13 Dec "39 mm" depended on the mesh; Josh's rule is now that every load case breaks at 100 kg or more on the fine mesh. G's weakest case is about 200 kg (face knock); strap pulls at the elbow about 250 kg.
- 14 Dec, **lessons pass** (Josh: crystallize the learnings before next steps): the last two days' lessons written into the playbooks: presenting shape problems and options (rules 9 and 12), P7, P1, P31, rebuilding stages from scripts, drawn sheets, a tour procedure in P0; new check C-12 (treble horn at the strength bar).
- 14 Dec, **S6 set up**: "Dome (Form)" in `Body`, 8 × 8 faces, starting heights from the design numbers (edge ring at draft 11's heights, a level spine just under 44 mm from the bridge to the pocket). Healthy, flex passes, and a trial Split crosses. Starting shape: crest 43.9 mm, 23% of the top within 1 mm of it (the Fly about 5%); the armpit edge 33.9 mm against draft 11's 27. Sheet `fusion/shots/2026-12-14_S6_dome_start.png`, views `2026-12-14_S6_dome-start_*.png`. **Not saved** (M03 = version 5).
- 14 Dec, **the outline**: Josh's bass-horn tip "Quarter, eased wrist" (D-107), smooth lines with no wobbles (D-104), corners sized for cabinet-shop bits (D-106: outside at least 6.5 mm, inside 7). Fusion now holds the drawing's own curve exactly (test T16), and S4–S5 were rebuilt on it: 8 bends as drawn, tightest corner 6.5 mm, all healthy. Checks C-7 and C-11 closed. Saved as **M03** (Fusion version 5), tagged in git; state in `fusion/state/versions/M03/`. Pictures in `fusion/shots/` (2026-12-13 bass-horn sheets, 2026-12-14 comb).
- 13 Dec, **S5 and M02**: the 44 mm body blank from the outline, probes and flex test pass. The comb picture showed the outline sharper than drawn (18 bends against the drawing's 10, a 1.5 mm corner); retuned to 14 bends, tightest 2.3 mm, 0.76 mm from the drawing. Four corners are still sharper than drawn: check C-11, before S9. Saved as **M02** (Fusion version 4), tagged in git; picture `fusion/shots/2026-12-13_S5_comb_M02.png`.
- 13 Dec, **S1–S4**: 91 parameters from `parameters.md` (M01 = version 2); nine components; datums `Back`, `Top of blank`, `Centreline`; the seven layout sketches (outline 43 named points, D-044; neck joint, pickups, controls, trem studs, crease), all fully constrained. Claude sets test settings (D-103). Check C-10: five bridge rows are still the Gotoh 510's.
- 13 Dec, **P34 step 0 done** (log, 13 Dec): names (D-019); reference saved read-only by Josh; project "fusion-luthier" and design "offset-fly" created and saved through the MCP; tests T1–T6 and T8–T11 run and written into the playbooks (T7 skipped by choice; T12–T15 at P36); health checks look inside timeline groups; guard dry run passed; `_template.py` saved with its report path fixed.

## Next three actions

1. **The shop meeting (Wed 16 Dec, morning):** Josh hands over `shop/outbox/offset-fly_2026-12-16.zip`; re-zip it first (the zip from 22:56 holds the S11-only set). Ask:
   - can their Maestro carve the 3D top from the STEP (the 3D module), or how would they do it?
   - who cuts the round-overs (a bearing bit after, or the machine)?
   - their bits and ball-nose sizes;
   - how they flip and register the two sides (OPEN-04), and whether that needs extra waste for pins;
   - their read on the files (P19 questions).
   Afterwards: record the answers in `shop/answers.md` (paraphrased, no names) and run P20.
2. **Josh's calls, at their stages:**
   - C-15: the stack-up fails at `pocket_d` 15.9; the pocket is likely deeper. Settle when the bridge is measured (OPEN-01);
   - C-16 to C-19: small fits round the bridge and the cover;
   - OPEN-30: the belly cut (P9; a 3D carve on the back);
   - OPEN-29: the heel flow;
   - quick yes or no: C-13 and C-12.
   - C-20: the scoop's wavy run-out edge below the crease end (Josh saw it in shaded mode): draw 2–3 cleaner run-outs in the 3D viewer, then rebuild S8–S10 from M09's scripts.
   Also a fresh-eyes review (P16) before calling the shape final.
3. **Errands:** order wave 1 (P35), the bridge first. Code: fix `fusion/checks/cuttability.py` walls mode (it measures gaps between floor levels, not wood between routes); add routes to the true-scale plan pictures.

**Usage:** the weekly allowance resets Wed 16 Dec, 8 AM Pacific.

## Coming up

- **Wed 16 Dec, morning:** the shop meeting: a consultation on whether the body is cuttable (D-126). Bring the deck; the questions are in `playbooks/shop/questions.md` (P19), round-over bits and balls included.

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`): version 13 = **M09** (15 Dec: S11–S13 routes and holes, provisional; healthy; 2851.66 cm³). Version 12 = **M08** (the curves), 11 = **M07**, 10 = **M06**, 9 = **M05**, 8 = **M04**, 5 = **M03**.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 15 Dec, M09 (`fusion/state/versions/M09/`: state report and the `.f3d`, git-ignored; top_grid skipped): version 13, saved, healthy; tag `M09`.

## Code tasks (do each when first needed, not now)

- **Sandbox dependencies** [D-016]: `tools/strength/` is repointed (14 Dec). It and `tools/dome/propose.py`, `viewer_data.py` still run in the sandbox's venv (`~/Documents/ci-sandbox/shape-tooling/.venv`: numpy, scipy, shapely, gmsh, scikit-fem); give the repo its own (a `requirements.txt` and a setup line in P2); the outline editor's curve is vendored (`tools/outline/hobby.py`), its drag-and-check UI and `rebuild.py` checks still run from the sandbox; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (raised by Josh 15 Dec: ask the shop how they flip and register).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **Later:** stud inserts before or after finishing (OPEN-24).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1], including the mini toggle test (D-100) → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).

- **When sanding the body:** check the scoop under a low raking light for faint ripple bands from the model (D-125); sand them out before any gloss finish.
