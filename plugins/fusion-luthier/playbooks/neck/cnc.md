# Neck files for the CNC (P22): optional, and open

**Status: open. Don't start this unless Josh decides it.** Josh's brief says he's making the neck himself; the older plan had the CNC (computer numerical control) shop cut the heel, the truss-rod channel, the headstock outline and the tuner holes. Which applies is in `<project>/decisions/OPEN.md`. Until he decides, the neck is built by hand from templates (P23, then the neck build in `after-the-cut/`).

If he asks what CNC could do for the neck, give him the table below and the cost (another two-sided job on the shop day), and log his answer (P33). Don't recommend either way unprompted: it's his build.

Acronyms in this file: DXF (drawing exchange format), STEP (standard for the exchange of product model data), PDF (portable document format).

## What a machine could do, and what stays by hand

| Feature | Machine? | Why |
|---|---|---|
| Truss-rod channel and adjuster pocket | Yes, 2.5D (flat-bottomed pockets at set depths) | accuracy and straightness [B3-C8] |
| Headstock outline and tuner holes | Yes, 2.5D | the spacing must match the tuners [B3-C8] |
| Heel outline and end radius | Yes, 2.5D | it must match the pocket from the same layout [B3-C8][E3·4] |
| Heel's 1° underside | 3D, a 1° wedge fixture, or by hand | a DXF can't describe a tilted face [B3-N2] |
| Back carve | optional 3D rough, then hand finish | a DXF can't carry it; production finishes the back's final shape by hand, so "machine rough, hand finish" is normal [D1-F10] |
| Neck screw pilots | by hand, through the body | drilling through the body absorbs any registration error [B3-D9] |
| Transitions, shoulders, board edges | by hand | feel |

A middle option, if the neck stays by hand: ask the shop to cut the template boards from our DXF on the shop day (P19, conditional questions).

## P22. Neck files for the CNC

**When:** only after Josh has decided, in `<project>/decisions/`, that some neck work goes to the shop.
**Reads:** `<project>/decisions/DECISIONS.md` (the scope he chose); `playbooks/neck/model.md`; `playbooks/shop/export-package.md` (P18); `<project>/shop/answers.md`.

1. **Write down the scope.** List the features from the table that the machine cuts, and everything else as "by hand".
   Done when: the list is in the decision entry and in the README draft.
2. **Pins on the neck centreline.** Two pin holes (`pin_d`) on the centreline, in the waste beyond the headstock tip and beyond the heel end. The centreline is the flip axis [B3-C1]. Pins or an origin off the axis put the second side off by twice the error; the documented cases were 2–10 mm, not tenths [C1-X1].
   Done when: a script reports both pin centres 0.00 mm off the centreline.
3. **The same pins for the fretboard.** Use those holes, or holes from the same zero, to locate the board at glue-up, so it ends up square to the neck's centreline [C1-L21][B3-F5].
   Done when: the board's locating holes are drawn from the same origin.
4. **One origin for both sides.** Both set-ups zero on pin 1. Don't re-home or power down between sides [C1-L23].
   Done when: the README says so in words.
5. **Order: the glue face first, then flip** [C1-L20][B3-C3]:
   - **glue face up:** face it flat; drill the pins through into the spoilboard; cut the truss-rod channel and adjuster pocket; step the headstock face down by `hs_drop` if used; drill the tuner holes; cut the outline;
   - **flipped onto the pins:** face the headstock back to `hs_thk`; cut the heel's underside, with the 1° pitch; optionally rough the back.
   Carve the back before the board goes on, so the part sits on a flat glue face for the second side [B3-C7].
   Done when: the operation list is in the depth table, in this order.
6. **Allowances.**
   - Leave the neck edges about 0.5 mm over, for flush-trimming to the board after glue-up. That allowance is unverified [B3-C4].
   - Offset the heel outline outward by `heel_over`, to sand to fit (P21, "The oversize heel") [D1-C8].
   - Keep the heel's end radius on the pocket's radius parameter, so one cutter suits both [C1-L24].
   Done when: each allowance is a parameter in the export sketch.
7. **Support on the flip.** If `hs_drop` > 0, the headstock face doesn't touch the spoilboard after the flip: draw a spacer of that thickness under it [B3-C5].
   Done when: the spacer is drawn, or `hs_drop` is 0.
8. **Ask how it's held.** A long, thin blank held only at its ends bowed and cut deep in the middle; tape and glue under its whole length fixed it on three builds [C1-L22]. Ask the shop what they'd use along the length (P19, conditional). Don't specify it.
   Done when: the question is on the list, or the shop has answered.
9. **Package with P18,** adapted:
   - a DXF per operation and side: outline, channel, adjuster pocket, tuner holes, pin holes, heel outline;
   - a STEP of the neck body, only if the shop machines 3D (the back or the heel pitch);
   - a PDF with the stock size, the X/Y zero and Z zero, the pin positions and the depths;
   - the by-hand list: the screw pilots (through the body, P26), the transitions, the fretboard glue-up, frets, nut.
   Done when: the package is in a new `<project>/shop/outbox/YYYY-MM-DD/` folder and Josh has it.

**Log:** the scope decision (P33), the package sent, and `<project>/STATUS.md`.

## Flip lessons, from builds that were cut

- A neck builder's truss-rod slot landed 2 mm off centre, from mixed origins between the two set-ups [C1·6].
- The sequence that worked: on the glue face, pins, facing, the truss-rod slot, a shallow outline and the headstock face; after the flip, the tuner holes, the outline to full depth, a rough across the neck and a finish along it [C1·6].
- Pins drilled through, in one operation, from one side, put both sides' holes on one line [C1-L15].
- Inside corners carry the cutter's radius: one jig's square inside corner at the neck joint had to be chiselled out [C1·21]. Ours is fine while the heel's end radius matches a 12.7 mm (1/2") cutter.
