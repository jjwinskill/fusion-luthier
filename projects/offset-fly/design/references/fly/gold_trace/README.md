# Parker Fly outline traced from the gold photo

Source: `../fly-gold-front.webp` (1932 x 1932 px, nearly square-on). The scripts still read the sandbox
run's identical copy and its `guitarshape` module (a code task in `<project>/STATUS.md`). Run from this folder,
with the shape-tooling venv, in order:

1. `mask.py`: separates the gold body from the wood background by colour (gold hue 31–62°, wood
   19–30°), keeps the largest piece and fills the holes left by the pickups, bridge and knobs.
   - Under the bass horn (the outer armpit) the edge rolls over into a shaded bronze band that the
     gold test misses; it cut a notch up to 7 mm deep into the outline there. The mask adds that band
     back (saturated hue 25–35°) inside a box around the armpit only, because elsewhere the same
     colours include the body's shadow on the wood.
2. `frets.py`: finds the fretboard edges and the fret wires.
3. `trace.py`: sets the scale and the frame.
   - The 14 visible frets fit a 25.5 in scale to 0.3 px rms. That puts the saddle line at y = 1325.5 px
     whatever the fret numbering. Taking the last fret as fret 24 (the Fly has 24) gives 3.8525 px/mm.
   - Checks: both humbuckers then measure 70.3 mm (standard 69.9), and the strings are 55.6 mm
     apart E to E at the saddle.
   - The neck axis comes from the fretboard edges; the strings agree to 0.6 mm. Its 1.07° tilt is
     taken out.
   - The neck is closed with a straight line where the body meets each side of the fretboard.
   - Writes `fly_gold_outline.json` (mm, guitarshape frame).
4. `fit_gold.py`: first fit of the tool's 13 named points, plus added points where needed. Writes
   `fly_gold_fit_raw.json`. (The stored one was fitted to the outline before the armpit fix.)
5. `refine_gold.py`: cleans that fit up and writes `fly_gold_fit.json` (about 2 minutes):
   - refits the bass armpit, with a point on the rounded corner below the horn and `shoulder_bass`
     moved 12 mm up the horn edge so the two dots don't sit on top of each other;
   - drops three points that sat within 2.5 mm of each other on the treble side chasing a dark
     wood-grain line (they made a small spur), and fits that S-bend with one point instead.
   - Result: 0.5 mm from the photo edge on average, 1.04 mm at the 95th percentile, 3.1 mm at worst
     (the grain line, ignored on purpose). The bass armpit is within 1.1 mm everywhere.
6. `overlay.py <design.json>`: draws a design back onto the photo, with crops of the horns and the
   lower bout, and prints the distance to the photo edge.

Limits:
- One photo, so the scale rests on the fret count (24) and the 25.5 in scale.
- Perspective looks small: the two humbuckers, 350 px apart, differ by 1 px in width.
- The edge is the silhouette seen from the front, including the rolled edges.
