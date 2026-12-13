# Neck build by hand (part of P25)

Josh builds the bolt-on neck himself, after the body is cut [D-060]: one-piece quartersawn roasted maple [D-062], a StewMac pre-slotted 25.5" board [D-061], jumbo stainless frets [D-063], a two-way rod adjusted at the headstock [D-064], locking tuners [D-065], his own flat headstock [D-066], and the 1° pitch on the heel. Whether any of it goes to the CNC (computer numerical control) router is OPEN-02; this file is the all-by-hand route. Templates: P23 (`playbooks/neck/templates.md`). Tools: `tools.md`.

**How to coach it.** One stage at a time. Read the stage to Josh, say what in it can't be undone (drilling, gluing, carving past a template), then ask for the check measurements and log them before the next stage. A failed check goes to "When something goes wrong".

**Order:** 1 blank → 2 rod channel → 3 outline, tuner holes, heel pitch → 4 board prep → 5 glue-up → 6 headstock → 7 board level and radius → 8 frets in → 9 heel fit and back carve → 10 side dots → 11 nut, roughed in → (P26, mock-up, finish) → 12 fret level, crown and polish.
- **Frets before the carve.** Both books fret the uncarved neck, because its flat back supports every fret [Hiscock p.409] [Koch p.159–163]. Bailey's course carves first [E4·14]. Pick: the books, since Josh presses stainless frets with a drill-press caul and the flat back sits on the table [judgement].
- **Levelling after the finish.** Both books level and dress the frets last, with the board masked, so abrasive grime stays off bare wood [Hiscock p.293] [Koch p.202–205]. E4 levelled before finishing. Pick: the books [judgement]; the mock-up works on seated, unlevelled frets.

## Before you start

**When:** Josh is ready to start the neck, or asks what to buy for it.
**Reads:** OPEN-05 in `<project>/decisions/OPEN.md`; `<project>/design/parameters.md` (`nut_w`, `fb_r_nut`, `fb_r_end`, `fb_end`, `fb_end_w`, `fb_thk`, `d1`, `d12`, `hs_thk`, `hs_drop`, `hs_trans`, `tuner_d`, `tr_w`, `tr_d`, `tr_adj_w`, `tr_adj_len`, `heel_thk`, `heel_w`, `heel_len`, `heel_over`, `pitch`, `pin_d`, `fret_h`); `<project>/parts/parts-list.md`.

1. Confirm the open neck choices (OPEN-05), asking rather than assuming: radius (9.5" as bought, or re-radiused to 7.25"); board wood (a maple board needs a finish plan, ebony takes oil only); nut width; profile and `d1` / `d12`; tuner model (sets `hs_thk`, `tuner_d` and the pin position); rod model; and the heel fit (#9: Thorn's oversize heel, proposed) [E4 §4].
   Done when: each is in `<project>/decisions/` or Josh has named a start value.
2. Measure the parts (P17) and update the parameters before any template is printed [E4 §P1.2]: board thickness; nut-slot face to slots 1, 12 and 22 (`f1`, `f12`, `f22`); slot depth at the centre and both edges of slots 1, 12 and 22 (StewMac doesn't publish it [E4·5]); rod length, adjuster diameter and length; fret crown width and height, tang height with barbs; tuner hole size, maximum headstock thickness, pin position; the cut pocket (width at both ends, length, depth at four corners); neck screws and ferrules. The real board's slots win over the model [B3·19].
   Done when: each value is in `<project>/design/parameters.md` marked "measured".
3. Get the template pack from P23: plan template (heel offset by `heel_over` if Josh confirmed it), side elevation, station sections, facet table, radius gauges, headstock template. Check every sheet's scale square with calipers.
   Done when: templates are printed at verified scale and mounted on 6–12 mm plywood or acrylic.
4. Check the tools against `tools.md`. Stainless wire wears ordinary nippers and files, and is harder to bend and seat than nickel silver [Hiscock p.302] [E4·10], so stainless-rated cutters and diamond files are essential.
   Done when: Josh has each essential tool, or a plan for it.

## Stage 1. Blank and layout

1. Let the blank sit in the shop at least a week, on stickers [E4·22, seller anecdote]. Inspect: growth rings near-perpendicular to the face; no runout leaving the face at the headstock or heel transition; no checks or knots. Photograph the end grain and both faces [E4 §2.1, judgement].
2. Plane one edge straight and square; it's the base for every measurement [Hiscock p.397]. Flatten the glue face, then make the long edges parallel with the planned centreline exactly midway [E4 §2.1, judgement].
3. Scribe the centreline, x = 0 (nut-slot face), the fret 1, 12 and 22 lines and the heel end. Drill the two `pin_d` registration holes in the waste through the plan template.

**Check:** glue face flat to 0.1 mm both ways; centreline midway within 0.2 mm at both ends; thickness at least the deepest point plus 2 mm; no movement over 0.2 mm after acclimating.

## Stage 2. Truss-rod channel (blank still rectangular)

1. Rout with a fence or edge guide off the reference edge [E4·1] [Hiscock p.244]: bit `tr_w` (1/4" (6.35 mm) for the StewMac rod; a true 6 mm bit for a metric rod [B3·43]).
2. **Flip check:** cut 1 mm deep, turn the blank end for end against the other edge, pass again. If the groove widens, the fence is off by half the widening; reset it [E4 §P2].
3. Cut to `tr_d` in passes of about 3 mm [E4·2]. Go by the rod's own sheet: Koch's 11 mm channel was for an older, taller Hot Rod [Koch p.141].
4. Adjuster pocket, `tr_adj_w` × `tr_adj_len`, at the headstock end [E4·1]. A flat-bottomed slot from a 3/8" (9.5 mm) straight bit replaces StewMac's US$113 reamer [judgement]. Continue it past the nut as an open access slot about 25–30 mm long, so the short leg of the 4 mm key seats [judgement]. Rout the `hs_drop` step now if it's above 0.
5. Fit the rod, flat side up toward the board; tap it home; turn the adjuster a quarter turn each way and back to neutral. Don't glue it [E4·1]. It must move without rattling, and a rod rammed in can distort the neck [Hiscock p.244]. Against rattle, tape the rod's sides (that also keeps glue off) [Hiscock p.246]; keep silicone away, because it spoils finish adhesion [Hiscock p.245].

**Check:** centred within 0.2 mm at both ends; depth `tr_d` ±0.1 mm; rod top flush or up to 0.2 mm below the glue plane; no rattle; the key seats in the adjuster.

## Stage 3. Outline, tuner holes, heel pitch

1. Pin the plan template through the registration holes; double-sided tape, screws in waste only. Bandsaw 1–2 mm outside the line, then flush-trim to the template with light passes, cutting downhill with the grain at the end grain [E4·14] [Koch p.150].
2. **Tuner holes now, before the headstock is thinned** [E4·14] [Hiscock p.400]: drill press, sharp brad-point bit, from the face, the head pressed hard on a backer board, light feed; drill one hole and test the bushing before the rest [Koch p.151] [E4·24]. Hiscock drills just past the head-depth line so thinning reveals clean exits [Hiscock p.400].
3. **Heel and pitch while the glue face is still a flat reference:** mark the heel's maple thickness at both ends. It's thickest at the body end; the heel start is lower by `heel_len` × tan(`pitch`), about 1.26 mm [B3 §2.4]. Take the waste off with a router on a bridge sled over rails shimmed to `pitch`, or saw and block plane [judgement].
4. If the oversize heel is confirmed (OPEN-05 #9), leave the heel sides `heel_over` oversize a side, to sand to fit in P26 [D1·5]; otherwise cut them to `heel_w`.

**Check:** outline within 0.3 mm of the template; headstock tip clean; tuner holes the right size, square, bushing a firm fit; heel thickness equal side to side within 0.05 mm, end to end differing by `heel_len` × tan(`pitch`) ±0.1 mm, thicker at the body end; heel bottom flat.

## Stage 4. Fretboard preparation

1. Confirm the board against the model (Before you start, step 2).
2. **Fit check on slot 23**, which is cut off anyway: press 30 mm of the wire into it with the caul. Note the force, whether the ends stay down and whether the tang bottoms out [E4·9]; try the nippers and the bevel file on it. This stands in for the books' practice board [Hiscock p.280–281], which the project's no-practice-pieces rule rules out.
3. Cut the board at `fb_end` and square the end. Rough-taper it 1 mm outside the outline.
4. Scuff both glue faces with 80–120 grit, never finer than 180; vacuum [E4·4].
5. **Registration:** push two staples into the neck's glue face, one between nut and fret 1 and one between the last two frets, off the channel; nip them to 2.4–3.2 mm spikes; press the board on dry to dent it, lift it, and check the dents re-seat [E4·4]. Or Koch's brads through holes drilled in slots 1 and 15, hidden later by the frets [Koch p.148–149]; check that pins actually seat in the neck [E4·25].

**Check:** board centreline on the neck centreline within 0.3 mm at both ends; nut face on x = 0 within 0.3 mm; the board seats flat.

## Stage 5. Glue the board

1. Mask the rod and channel with tape; keep glue 2 mm from the channel edges [Koch p.149] [E4 §P2].
2. Ready: a clamp every 50 mm or so, the radius block or a caul (slotted to clear any brads), wax paper; the neck's flat back on a flat bench [E4·25] [Koch p.148].
3. Spread thin, even Titebond. Seat the board on its registration and clamp from the middle out; re-check the centreline after the first clamps, because the board slides on wet glue [E4·4].
4. Remove squeeze-out after about 20 minutes; leave it clamped overnight [Koch p.149]. Don't stress it for 24 hours [E6·41].
5. Next day, clear glue from the slots with the slot saw [E4·9]. Flush-trim the board's edges to the neck in light cuts (slots are open at the edges), or use a sanding stick.

**Check:** a 0.05 mm feeler won't enter either glue line; centred within 0.3 mm at nut and end; slots clear; the rod still turns.

## Stage 6. Headstock thickness and transition

1. Thickness the head from the back to `hs_thk`, set from the bought tuner (13.7–15.5 mm in the sources) [E4·14] [B3·15]: router sled, or a router jig fine-set with a feeler gauge under the depth stop [Koch p.151], finishing flat.
2. Shape the transition from the side elevation, starting **behind** the adjuster pocket, never over it [B3·32]. Rough with a rasp or drum sander; refine by rolling a file along the curve [E4·12].
3. Drill the tuner anti-rotation pin holes from the back, from the tuner's template.

**Check:** thickness at six points within 0.2 mm of `hs_thk`; face flat; tuners seat fully with pins in; wood under the adjuster pocket and access slot at least what the model shows.

## Stage 7. Board level, radius and slots

1. Rod at neutral. Level with the radius block or the longest beam: pencil across the board, 120 then 220 grit, straight strokes along it, never twisting the block, turning the neck end for end now and then so one side doesn't take more [E4·6] [Koch p.156].
2. **Only if Josh chose 7.25":** the 7-1/4" block from 80 grit; move to 120 when the marks cover all but a narrow centre strip [Koch p.156]. Expect at least 0.29 mm off the nut edges and 0.49 mm off the end edges [E4 §2.3, computed].
3. Check flatness with a straightedge parallel to the centreline against a light [Koch p.156–157].
4. **Slot depth at both edges and the centre of every slot:** the tang must bottom out with the crown's feet on the wood. Radiusing always leaves the edge slots shallower [Koch p.159]. Deepen with a depth-stopped slot saw, or reduce the tang [E4·9] [E4·31].
5. Chamfer each slot's edges lightly with a small three-corner file: frets go in more easily and come out later without splinters [Koch p.159]. Clean the slots.

**Check:** no gap over 0.08 mm under a straightedge [E4·9]; the radius gauge fits at nut, fret 12 and end; every slot passes at both edges; board edges not rolled.

## Stage 8. Frets in

1. Wipe the wire with naphtha [Koch p.159]. Bend it to the radius, slightly tighter than the board, as both books advise [Koch p.159–160] [Hiscock p.281]; StewMac says stainless needs no overbend [E4·10]. The slot-23 check decides.
2. Cut each fret 3–5 mm long each side with stainless-rated nippers [E4·9] [E4·10]. Wear eye protection: cut ends fly [Hiscock p.292].
3. **Seat** with the press caul in the drill press, insert nearest the radius, the neck's flat back on a padded board; ends first, then the middle [E4·16] [E4·9] [Koch p.160]. Tap a lifted end with a brass or plastic hammer, never steel [E4·9]; wear ear defenders when hammering [Hiscock p.309].
4. **Glue:** wax the board edges, wick #10 thin CA (cyanoacrylate, super glue) under each end, hold 15–20 s [E4·8] [E4·9]; or Titebond in the slots, clamped with the radius block overnight [E4·8]. Never hammer a fret over CA: it splashes, and it must stay out of eyes [Hiscock p.292].
5. Nip the ends flush and file them flush with the board edge. Bevel them: StewMac's beveling file sets 35° [E4·17]; Hiscock bevels about 45° to the board [Hiscock p.292]; Koch holds the file at 70° or more to the board so the outer strings keep room [Koch p.162]. Pick: the 35° file, for one consistent angle [judgement]; stage 11 checks the outer strings' room. Round each end with the end-dressing file [E4·18].

**Check:** a 0.05 mm feeler won't enter under any fret end; ends smooth to a hand slid along both edges; no file marks on the board.

## Stage 9. Heel fit and back carve

1. Fit the heel first (P26 step 1). Seat it, then scribe the body's edge onto the neck: **no wood comes off between that line and the heel end** [E4 §P2].
2. Mark the depth at each station on the sides, the centreline on the back, and the facet lines from P23's facet table, joined with a flexible batten [E4·14].
3. Hold it board-down on a padded cradle, headstock clamped, body end higher [Koch p.163]. Never clamp on the board edges.
4. Carve each end to shape first, then join them with straight lines: a straightedge laid along the back touches along its length [Hiscock p.407]. Facet sequence: side facets at 45°, the back facet to the depth line, refine, smaller facets, blend [E4·14] [Koch p.163–165]. Use a spokeshave or coarse rasp in short strokes, re-marking often; the spokeshave digs in mid-neck, so sight along it often [E4·12] [E4·27] [Koch p.165].
5. Leave at least 3 mm of wood over the rod at the nut [Koch p.165]. Try the station templates often [E4·12].
6. Transitions: knife the line, set it with a chisel, file up to it, rolling the file [E4·12]. Blend from the carved back into the flat heel only outside the scribed line.
7. Scrape cross-grain marks, sand 80 → 120, then with the grain to 220–320 on a firm block; raise the grain with a damp cloth and re-sand, twice [E4·12] [Koch p.165]. Factories finish neck backs by hand too [D1·27].

**Check:** each station template fits without light at the centre or shoulders; depth at frets 1 and 12 within 0.3 mm of `d1` / `d12` (board on, frets off the gauge); no "hump meeting a valley" [E4·12]; heel faces inside the scribe untouched; Josh holds it and approves the feel.

## Stage 10. Side dots

1. Clamp the neck on its side against a fence on the drill press, scrap plywood under it [E4·23]. Brad-point bit matched to the dot rod (1.5–2 mm), depth stop [Koch p.154].
2. Drill midway between the real slots at frets 3, 5, 7, 9, 12 (two), 15, 17, 19 and 21 [Hiscock p.278], centred on the finished edge's thickness [judgement].
3. Glue the rod with gel CA, trim, and scrape or sand flush [Hiscock p.278] [Koch p.154].

**Check:** dots in line, all at one height, flush, double at 12.

## Stage 11. Nut, roughed in

1. Neck straight [E4·13]. Sand the blank to fit the 3.18 mm slot, 120–150 → 220 → 320, ends left long [E4·13].
2. Mark the slot-bottom line 0.76 mm above fret height, following the radius; the top half the thickest string's diameter above that [E4·13].
3. Outer strings 1.6 mm in from the bevelled tops of fret 1's ends [E4·13]; Koch sets them at least 3.5 mm from the nut ends [Koch p.180]. Space the middle strings by equal gaps between strings, not equal centres [Koch p.180] [Hiscock p.652–654].
4. Start the slots with a 0.25 mm saw; file with gauged files, ramped about 6° toward the head, never over 12–15° [E4·13]. The string bears only at the front edge; round bottoms, string at most half sunk [Koch p.180, p.209]. **Stop high:** final depth is set at set-up [Koch p.181]. Don't glue it yet.

**Check:** every slot started, all above final height; no string binds when tuned up and down.

## Stage 12. Fret level, crown and polish (after the neck finish cures)

1. Neck dead straight on the rod, checked with a straightedge, on a neck rest; mask the board [E4·11] [Koch p.202–203].
2. Mark the tops; level with 320 on a straight beam until every fret shows a fresh flat, then a few passes of 400; keep strokes parallel to the centreline on a cylindrical board [E4·11] [Koch p.203]. Rock a short straightedge over every three frets [Koch p.205]. A high fret is re-seated before it's levelled further [E4·9].
3. Crown: re-mark and file with a Z-file or diamond crowning file until a hairline of marker remains. Never lower a fret with a crowning file [E4·11] [Hiscock p.298].
4. Polish 400 → 600 → 1200 on a foam block, then metal polish [E4·11]. Use synthetic pads, not steel wool: strands catch under frets [Hiscock p.300].
5. Unmask; oil an ebony or oiled maple board before final assembly [Koch p.205].

**Check:** the rocker doesn't rock anywhere; crowns round with a hairline top; ends smooth; no marks on the board. Log the levelled height as `fret_h` (it sets the nut).

## When something goes wrong

| Problem | Do this | Source |
|---|---|---|
| Channel off centre (flip check) | Stop and reset the fence. Under 0.5 mm and only 1 mm deep: go on, the board covers it. More: widen evenly and glue a filler strip on one side, or ask | [E4·1]; fix [judgement] |
| Rod rattles | Tape the rod's sides, never its top | [Hiscock p.246] |
| Board slid in the glue-up | Unclamp at once, wipe, re-seat on the registration, re-clamp | [E4·4] [E4·25] |
| Tear-out at a tuner exit | Before thinning: it comes off in stage 6. After: fill with maple dust and CA; the washer covers it | [E4·14]; fill [judgement] |
| Too much off one station | Stop there; re-draw that profile in Fusion at the new depth and blend neighbours to it; never chase symmetry by taking more | [E4·12] |
| Slot too shallow after radiusing | Depth-stopped slot saw, or reduce the tang | [E4·9] [E4·31] |
| Fret won't seat | Slot too wide: splay the tang slightly with a hammer's side, re-bend, re-seat; or thin CA under the end, clamped 5 min | [Hiscock p.289–290] [Koch p.162] |
| High fret after levelling | Re-seat it first; level again only if it stays high | [E4·9] [E4·18] |
| Nut slot too low | Fill with bone dust and CA, let it cure, re-cut; all slots low: hardwood veneer under the nut (never card) or a new nut | [Hiscock p.659] [Koch p.209] |
| Heel loose in the pocket | Glued veneer on one heel side, re-fitted; never a shim under the heel to fix width | [judgement] [C2 §2.2] |
| Any other surprise | Stop; photo and measurement; P32 | — |

**Log:** each stage's check as a dated line in `<project>/decisions/log/YYYY-MM.md` under "Neck build"; measured values into `<project>/design/parameters.md` (P17); STATUS.md names the last stage passed.
