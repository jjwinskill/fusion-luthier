# Status

**Updated:** 13 Dec 2026, after the wave 1 stock re-check. Rewrite this file at the end of every session (P0).

## Stage

**Playbooks done, sourcing settled, before the rebuild.** Research rounds A–F are done; the playbooks are in the fusion-luthier plugin (`plugins/fusion-luthier/`). Wave 1 parts are chosen; none are bought yet.

## Last thing done

- 13 Dec: **wave 1 stock re-checked**, all in stock at StewMac except the chrome mini toggle; **the selector reopened** at Josh's request (check C-1, options A–C).
- 13 Dec: **acceptance test 1 passed** [D-074]. A fresh session asked "what's next?" followed P0 from the repo alone and proposed wave 1, then P34 step 0. Its three record slips are fixed (log, 13 Dec).
- 13 Dec, sourcing (D-080 to D-094):
  - the sourcing policy (P35, `playbooks/sourcing.md`) and the site catalogue (`playbooks/sourcing-sites.md`);
  - the bridge is now the Wilkinson/Gotoh VS-100N (D-093), replacing the Gotoh 510 block, which failed US sourcing; the pickups are the StewMac Modern Soapbar P-90 pair (D-094); hardware is chrome by default (D-091); the finishes playbook (P36) is written.
- 13 Dec, grill rounds 1–2 (D-068 to D-079): the 2% scope rule, standing commit and push, the horn minimum (39 / 30 / 27 mm), the repo renamed fusion-luthier and published under MIT, the acceptance tests planned.
- 13 Dec: the public git history was rewritten to remove library file names, and `scripts/privacy-check.sh` now blocks commits that stage private terms. The email to the shop is drafted in `private/` (never tracked).

## Next three actions

1. **Josh picks the selector, then orders wave 1.** Check C-1 in `<project>/decisions/OPEN.md` has options A (keep the mini), B (Switchcraft short straight) and C (mini hole, cavity routed for both); record the pick through P33 and update the toggle parameters. Stock was re-checked on 13 Dec (P35, "Order waves"): the VS-100N bridge (D-093), the StewMac Modern P-90 pair (D-094), the pots and the selector, all at StewMac. Measuring them clears the parts gate for the body.
2. **Rebuild, step 0** (P34 step 0, `playbooks/body/method-timeline.md`): the reference design, the names (OPEN-20), the new saved design, the first-session tests.
3. **Rebuild, stages S1–S5** (P34).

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
- **Project document and snapshot:** none yet (`fusion_doc` not set; P34 step 0 creates it, and `<project>/fusion/state/last.json` is written at the end of each Fusion session).

## Code tasks (do each when first needed, not now)

- `fusion/checks/state_report.py`: print one JSON line (volumes, parameters, placeholders flagged), read-only, before the first snapshot (`playbooks/fusion/working-loop.md`).
- **Sandbox dependencies** [D-016]: repoint `tools/strength/horn_test.py` to `<project>/design/` and `tools/strength/fea.py` (before P8 runs here); vendor the outline editor (P7 step 2) into `tools/`; point the Fly trace scripts at `<project>/design/references/fly/fly-gold-front.webp`. P16's old pack builder and 3D viewer stay in the run; the Fly height maps stay private [D-013].
- `tools/dxf_check.py`: doesn't exist yet; P18 and P23 use it.

## Open, in short

Full list with trade-offs: `<project>/decisions/OPEN.md`.
- **Deferred or pinned:** OPEN-01 pocket depth versus pitch (until the rebuild); OPEN-04 flip and back cut (pinned: only when Josh raises it).
- **Before the shop package:** neck CNC or all by hand (OPEN-02), masking list (OPEN-03), heel fit (OPEN-05 #9), cover material (OPEN-06), upper strap button (OPEN-07), jack type (OPEN-08), handover extras (OPEN-17).
- **At the rebuild's first save and stage:** Fusion names and the version scheme, git tags, flex ranges (OPEN-20 to OPEN-22).
- **Later stages:** finish type, neck details, horn thickness and wood after strength tests (OPEN-09, OPEN-10), weight, float or deck.
- **Now:** confirm the selector, mini toggle (check C-1), before the wave 1 order.
- **Later:** stud inserts before or after finishing (OPEN-24).

## The plan after the cut

Body off the machine and inspected (P24) → about 1 hour of careful hand sanding [D1-C10] → neck built and fitted, every hole drilled, bare-wood strung mock-up [E6 §1 #1] → finish and cure, 3–5 weeks [E5 §1 #4] → wiring, assembly and set-up (P25).
