# Status

**Updated:** 15 Dec 2026 (orchestrator session): the crease rebuilt smooth and the round-overs revised, saved as **M07** (Fusion version 11). Next: the scoop streaks, via Josh's armpit idea. Rewrite this file at the end of every session (P0).

## Stage

**The rebuild is under way: S1–S8 done.** The outline, the blank, the dome (option G), the split, and the crease and scoop (L10) are in; saved as **M06** (Fusion version 10). Next: S9–S10, the round-overs. Not modelled yet: round-overs, pockets, holes. Wave 1 parts are chosen; none are bought yet.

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

1. **Finish the armpit build (D-124), no-rail crease** (log 15 Dec, last entry): the 48-section crease without the rail is cut in the open design, unsaved and healthy; Fusion was then stuck on a read-only probe. **Next:** when Fusion answers (or after Josh force-quits it and the cut is redone with `s08_crease_cut.py`, about 4 minutes), build S9–S10, run the radius check (does the low bass side still pinch?) and take the pictures. If it still pinches: draw our own rounding along that stretch (a swept profile or built into the tool), and ask the shop who cuts the rounded edges (round-over bit with a bearing after the CNC, per F7). Then Josh looks; checkpoint **M08** on his say-so; a fresh-eyes review (P16). Pending yes/no from Josh: C-13 and C-12.
2. **Pockets and holes (S11+):** gated by OPEN-01 (pocket depth: the bridge bought and its saddles measured) and C-10 (bridge rows still carry the Gotoh 510's figures).
3. **Josh's errands:** order wave 1 (P35; the bridge first). If he still sees the shop on Wednesday, ask which round-over bits and ball-nose sizes they have (question 8 in `playbooks/shop/questions.md`). The shop pack waits until the body is close to final (D-118); export it from the latest checkpoint then, or from M06 if Josh asks.

**Usage:** about 14% of the weekly allowance left until Wednesday 16 Dec, about 8 AM Pacific. Keep sessions lean.

## Coming up

- **Wed 16 Dec, morning:** Josh may meet the shop. No pack this time (D-118); the first-conversation questions are in `playbooks/shop/questions.md` (P19), round-over bits included.

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Project** "fusion-luthier" (`fusion_project`). **Rebuild design** "offset-fly" (`fusion_doc`): version 11 = **M07** (15 Dec: S8 smooth crease tool, S9–S10 round-overs; healthy; 3391.424 cm³; known defect: the scoop streaks). **Open now, unsaved:** S8–S10 rebuilt for Meets 10 mm down (3388.25 cm³; the top rounding pinches on the low bass side). Version 10 = **M06** (the wavy crease), 9 = **M05**, 8 = **M04**, 5 = **M03**.
- **Reference:** "ref - prev project import - read-only" in Admin Project, the 12 Dec model (outline, blank, layout sketches, Form carve to draft 11; no parameters, no floor under the neck, Fender-sized trem routes). Never build on it.
- **Last snapshot:** 15 Dec, M07 (`fusion/state/versions/M07/`: state report, measured top, and the `.f3d`, 10.2 MB, git-ignored; `last.json` and `top_grid.json` updated): version 11, saved, healthy; tag `M07`. M06, M05 and M04 snapshots sit beside it.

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

- **When sanding the body:** check the scoop under a low raking light for faint ripple bands from the model (D-125); sand them out before any gloss finish.
