# NiteFly heel and neck screws (reference for the final neck joint)

Moved here from scratch on 12 December 2026, so it survives the scratch folder being cleared.

**Source photo:** a 2006 Parker NiteFly V4 (sunburst), back view, from a Chicago Music Exchange listing:
https://www.chicagomusicexchange.com/cdn/shop/products/parker-electric-guitars-solid-body-parker-nitefly-v4-sunburst-2006-u05252154-28260297113735.jpg?v=1647112092
The photo itself is not saved here. The traced pixel coordinates are in `nitefly_ref.py`.
Also see `../images/nitefly-back-white.png` and `../images/nitefly-neck-screws-closeup.png`, which Josh supplied.

**Scale:** 3.86 px/mm, set from the rear screw spacing (taken as 38.1 mm) and the neck back width (56 mm).
**Origin:** the neck centre line and the rear screw row.
Parker publishes no drawing, so treat these as photo measurements.

**Files:**
- `nitefly_ref.py`: the traced heel edge (`EDGE`) and the four screws (`SCREWS`), in front-view mm.
- `heelarc.py`: the two-segment Hobby arc. It runs from the treble mouth to the apex and then to the bass mouth, and is tangent to the outline at both mouths.
- `opt.py`: fits that arc to the NiteFly trace. It writes `best.json`: mouth_bass y, dir, tension; mouth_treble dir, tension; apex x.
- `build_final.py`, `verify.py`, `figure.py`: build and check the final design and draw the before/after figure.
  - `figure.py` overwrites `editor/edits/og_revisited_2_final.png`.
  - These read `og_revisited_2_echo.json` as the starting point.

**Result:**
- The arc sits within about 0.5 mm of the NiteFly trace on average. Its apex (−247) matches our floor tip (−248.3).
- The final design is `editor/edits/og_revisited_2_final.json`, adopted as `agents/dev-1/final_controls.json`.
- Screw pattern: `ARC_DEFAULT` in `editor/extra.py`. The rear pair are 38.1 mm across, 9.5 mm from the pocket end. The front pair are at x −14.5 and +8.8, each 14 mm in from the body edge.
