# Status

**Updated:** 13 Dec 2026, after sourcing was settled and the public history was cleaned. Rewrite this file at the end of every session (P0).

## Stage

**Playbooks done, sourcing settled, before the rebuild.** Research rounds A–F are done; the playbooks are in the fusion-luthier plugin (`plugins/fusion-luthier/`). Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 13 Dec, sourcing (D-080 to D-094):
  - the sourcing policy (P35, `playbooks/sourcing.md`) and the site catalogue (`playbooks/sourcing-sites.md`);
  - the bridge is now the Wilkinson/Gotoh VS-100N (D-093). It replaces the Gotoh 510 block, which failed US sourcing;
  - the pickups are the StewMac Modern Soapbar P-90 pair (D-094); hardware is chrome by default (D-091);
  - the finishes playbook (P36) and the finish schedules are written.
- 13 Dec, grill rounds 1–2 (D-068 to D-079): the 2% scope rule, standing commit and push, the horn minimum (39 / 30 / 27 mm), the repo renamed fusion-luthier and published under MIT, the acceptance tests planned.
- 13 Dec: the public git history was rewritten to remove library file names; `scripts/privacy-check.sh` now blocks any commit that stages private terms.
- 13 Dec: the email to the shop is drafted in `private/` (never tracked).

## Next three actions

1. **Wave 1 to buy** (Josh orders after a stock re-check): the VS-100N bridge (D-093), the StewMac Modern P-90 pair (D-094), and the chrome mini toggle (Allparts). Measuring them clears the parts gate for the body.
2. **Acceptance test 1** [D-074]: a fresh session in this repo asks "what's next?". It should reach P0, then P34 step 0, from the repo alone. Fix whatever it stumbles on.
3. **Rebuild, step 0** (P34 step 0, `playbooks/body/method-timeline.md`): the reference design, the names (OPEN-20), the new saved design, the first-session tests. Then stages S1–S5.

## Coming up

- **Wed 16 Dec, morning:** Josh meets the shop. Mainly a consulting conversation, not the cut, and there's no finished model yet. What to bring: "First conversation" in `playbooks/shop/questions.md` (P19).

## Blockers

- **Nothing blocks publishing or the rebuild.**
- **Before cut files go out:**
  - the parts gate: nothing is bought, so nothing is measured (`<project>/parts/parts-list.md`);
  - Josh's open calls that set cuts (`<project>/decisions/OPEN.md`), including OPEN-01, pocket depth versus pitch, **deferred until the rebuild models the pocket**;
  - The shop's answers: finishing ball, 3D licence, technology names (`<project>/shop/answers.md`).

## Fusion state

- **Open design:** "Untitled", never saved. It holds the 12 Dec starting model: the outline, a blank, layout sketches, and a Form carve fitted to draft 11. No parameters, no floor under the neck, Fender-sized trem routes. Reference only; don't build on it. P34 step 0 saves it under its own name.
- **Project document:** not created yet (`fusion_doc` not set). P34 step 0 creates it.
- **Last snapshot:** none yet (`<project>/fusion/state/last.json` is written at the end of each Fusion session).

## Code tasks (do each when first needed, not now)

- `fusion/checks/state_report.py`: print one JSON line (volumes, parameter values and comments, placeholders flagged), still read-only, before the first snapshot (`playbooks/fusion/working-loop.md`).
- **Sandbox dependencies** (the repo isn't self-contained yet [D-016]):
  - `tools/strength/horn_test.py`: its `RUN` path imports `fea`, `guitarshape` and `extra` from the sandbox run and writes there; it also hard-codes the blank and pocket. Repoint it to `<project>/design/` and `tools/strength/fea.py`. Needed before P8 runs here;
  - the outline editor (P7 step 2) lives only in the run: vendor it into `tools/`, or keep using it there;
  - the Fly trace scripts (`<project>/design/references/fly/gold_trace/`: `mask.py`, `frets.py`, `overlay.py`, `fit_gold.py`, `refine_gold.py`) read the photo and `guitarshape` from the run: point them at `<project>/design/references/fly/fly-gold-front.webp`;
  - P16's old review-pack builder and 3D viewer are in the run; the Fly height maps stay private in `shape-tooling` [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (pinned: only when Josh raises it).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **At the rebuild's first save and stage:** Fusion names and the version scheme, git tags, flex ranges (OPEN-20 to OPEN-22).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **At the grill:** stud inserts before or after finishing (OPEN-24); confirm the selector, mini toggle (check C-1), and which horn D-038's "today's strength" means (check C-9).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1] → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).
