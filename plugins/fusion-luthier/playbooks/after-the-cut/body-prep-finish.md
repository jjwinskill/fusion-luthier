# Body preparation and finishing

Sanding after the CNC (computer numerical control) cut, masking, choosing the finish, the roasted maple neck, fixing faults, and finishing safety. The schedules themselves (A wipe-on, B oil, C aerosol nitro, colour and bursts, a nitro neck), the grit, sanding and cure tables, and the finishing materials the book adds are in **`finish-schedules.md`**. **Finish only after the neck is fitted, every hole is drilled and the strung mock-up has passed** (`README.md`, "The rule that sets the order"). Erlewine and MacRostie work the same way: string it up and test-fit every part before finishing [Erlewine-GF p.103].

## Fix machining faults

**When:** P24 put a fault in bin (a), cosmetic.
**Reads:** the P24 log entry with the fault locations; the finish, if chosen (OPEN-03), because it decides the fill.

1. **Tabs or a skin:** cut tab stubs with a flexible saw, or bandsaw through a skin, then flush-trim with a bearing bit against a template [C1·1] [C1·2] [E5·43]; spokeshave, file and block also work [E5·43].
   Done when: the edge is continuous with no stub under a fingertip.
2. **A step or ridge between passes:** card scraper, then a block, with the grain [judgement]. A scraper cuts end grain, cutaways and round-overs cleaner than paper [Erlewine-GF p.60].
   Done when: a straightedge or contour gauge shows no step.
3. **Small tear-out or chips under a solid colour:** pack alder dust from the first sanding into the chip and wick thin CA (cyanoacrylate, super glue) in, in stages; level when hard [E5·15]. Under solid colour any filler that doesn't shrink is fine [Erlewine-GF p.106].
   Done when: the fill is flush and logged by location.
4. **Chips under a clear or see-through finish, or any bigger chunk:** glue in a patch of alder from the blank's waste, grain aligned, cut as an ellipse or diamond and run along a grain line; level it [E5·15] [Erlewine-GF p.105]. Don't use CA as a bare-wood fill here: it wicks into the wood round the chip and seals it, so that patch won't take colour and looks different under clear [Erlewine-GF p.106]. Finish not chosen yet: patch it [judgement].
   Done when: the patch is flush and logged.
5. **Dents with unbroken fibres:** steam them. Wet the dent, lay a small piece of wet cotton rag on the dent only, and press the tip of a hot iron, or a 25–40 W soldering iron, on the rag for 5–7 s; repeat 2–4 times [E5·3] [Koch p.185] [Erlewine-GF p.105]. Dry, then 220 on a foam block. Broken fibres need a fill instead (step 3 or 4).
   Done when: the dent is gone under raking light.

**Log:** each repair and where it is, so the finish step knows.

## Sand after the CNC

**When:** README step 2 (machining marks off, to about 180–220 grit) and step 11 (final grit, grain raise, clean).
**Reads:** `edge_r_top`, `edge_r_back`, `r_ball`; what the shop said about cusps and the round-over; the grit table in `finish-schedules.md`.

The job is to remove cusps, not to reshape. PRS sands about 1 hour a body, 80 → 150 → 220 → 280, keeping 80 for torn-out spots [D1·1]. Thorn takes about 0.38 mm off by hand [D1·5]. Hobby builds report about 2 hours, 100 → 220 → 320 [C1·2] [C1·18]. Erlewine and MacRostie treat 60–100 grit as shaping, start finish sanding no coarser than 120, and end most woods at 180–220 [Erlewine-GF p.54, p.95]. Their grits are the US CAMI scale unless marked P [Erlewine-GF p.54].

1. Set up: a raking light at a low angle; a holding stick screwed into the pocket, or a padded clamp; a dust mask and extraction [E5·3] [Hiscock p.308] [Erlewine-GF p.10].
   Done when: the body is held without touching the top.
2. Start grit from what the shop left: fine ball-nose scallops 150; scallops a nail catches on, or flat-cutter terraces, 120; torn-out spots and coarse terraces 80–100, locally, as shaping [E5 §2.2, judgement] [E5·3] [D1·1]. Koch's all-hand route: 80 at an angle, 100 the other way, 120 with the grain [Koch p.114]. Everything else starts at 120 [Erlewine-GF p.95].
   Done when: the start grit is chosen and logged.
3. Scribble pencil over the area as a guide coat. A grit is finished when the pencil in the bottom of the scallops has gone [E5·42].
4. Sand the open dome with a random-orbit or dual-action sander on a soft pad, kept flat, because rocking makes waves [E5·3] [Koch p.114]. Glide it on running and lift it off before switching off; never start or stop it on the body [Erlewine-GF p.94]. The crease and scoop: a block with give (felt or soft cork) shaped to the curve, or paper round a dowel a little smaller than the scoop radius [Erlewine-GF p.96] [judgement]. Cutaways: a scraper or a flexible rubber pad [Koch p.114] [Erlewine-GF p.96]. Flat areas and long curves: a flat block, never bare fingers, which dig hollows [Erlewine-GF p.96]. Edges: folded paper by hand [E5·3]. By hand, sand with the grain, or at a long angle to it and then with it [Erlewine-GF p.94].
   Done when: the guide coat is gone everywhere at this grit.
5. Check under raking light at every grit; shadowed valleys are scratches, fixed at the current grit [E5·3]. Move up 120 → 150 → 180 → 220 with a fresh guide coat each time.
   Done when: no scratch from the previous grit shows.
6. Do the last grit on the top and back by hand, with the grain, on a padded block: random-orbit swirls show on alder after staining [E5·27] [Koch p.114] [Erlewine-GF p.95]. Under a stain or dye, use garnet paper for that grit: it burnishes blotch-prone alder so colour takes more evenly [Erlewine-GF p.56].
   Done when: no swirl shows under raking light.
7. Soften every sharp edge slightly at the last grit, 180–220 on a cloth or foam backing, or rolled into a tube, so finish covers it and won't sand through; keep pocket edges crisp but not knife-sharp [E5·6] [Erlewine-GF p.95]. Leave edges alone from then until the final wet sand [Erlewine-GF p.95].
   Done when: no edge feels sharp to a fingertip.
8. **Round-over by hand, only if the shop didn't cut it:** a bearing round-over bit in two passes, the first not at full depth [Koch p.115], then a spindle sander; one hobby build took about 1 hour for both faces [C1·4]. Where the dome gives the bearing no flat to ride, use a file and blocks [judgement]. Stop the back's radius short of the neck-screw area, which stays flat under the ferrules [Koch p.115]. Do this before the side jack is bored, because a bearing drops into a hole [Hiscock p.396].
   Done when: `edge_r_top` and `edge_r_back` match a radius gauge all round.
9. **Phase B only, first:** the mock-up handled the body, and playing or handling leaves contaminants [Erlewine-GF p.103, p.112]. Wipe it with three clean rags, damp not wet, turned often: naphtha (wax), then mineral spirits (silicone), then about 60 ml household ammonia in 1 litre of warm water (¼ cup to a quart) [Erlewine-GF p.104].
   Done when: the third rag comes away clean.
10. **Phase B only:** sand to the last grit for the chosen finish (`finish-schedules.md`, grit table). Raise the grain before each of the last two grits: wipe with a rag damp with distilled water and wrung out, let it dry (about 30 min), and sand lightly at that grit, cutting only the raised fibres. Do it a third time under a water-based dye or finish [E5·41] [Koch p.186] [E5·6] [Erlewine-GF p.39, p.95]. The book raises the grain between every grit [Erlewine-GF p.95].
    Done when: the surface stays smooth after a damp wipe.
11. **Phase B only:** blow or brush the dust off, keeping any vacuum nozzle off the wood [Erlewine-GF p.107]. Wipe with naphtha on a cloth turned often (it also shows missed scratches and glue smears, and doesn't raise the grain), then a tack cloth pressed lightly so it leaves no residue [E5·3] [Koch p.185] [Erlewine-GF p.104, p.107]. From now on, gloves or freshly scrubbed hands [E5·6] [Koch p.178] [Erlewine-GF p.107]. Keep steel wool out of the finishing area: its hairs rust under water-based finish, stick to pickups and carry oil. Use grey abrasive pads [Koch p.185] [Erlewine-GF p.61].
    Done when: the body is dust-free and nobody has touched it bare-handed since.

**Log:** grits, time taken, repairs.

## Mask and hold

**When:** README step 11; masking is the last job before any finish [Erlewine-GF p.107].
**Reads:** `pot_hole_d`, `toggle_hole_d`, `finish_t`; the masking list agreed under OPEN-03.

1. Mask with fresh tape: old or cheap tape grips too hard, lifts fibres and finish, and its adhesive can wrinkle the finish beside it [Erlewine-GF p.50]. Blue painter's tape pressed flush and trimmed with a razor; redo wrinkles [E5·3]. Fine-line (pinstripe) tape for tight curves; plain paper, not newspaper, for large areas, taped at the edges [Erlewine-GF p.51, p.108]. Cover the pocket floor and walls; the cover rebates; the stud-insert holes, or the inserts themselves if OPEN-24 put them in first (flange tops taped, threads plugged; `assembly-setup.md`); the jack spot face [C2 §2.6]. A socket with tape over its end, trimmed round with a scalpel, makes a neat round mask [Hiscock p.623].
   Done when: every surface on the masking list is covered and no tape edge has lifted.
2. Plug the pot and toggle holes, already drilled oversize at `pot_hole_d` and `toggle_hole_d` [C2 §2.5], with foam earplugs or corks [judgement]. Leave strap and cover-screw pilots open [C2 §2.6].
   Done when: every pot and toggle hole is plugged.
3. Neck: mask the heel [C2 §2.6]. If the board takes no film, mask its face, pressing the tape round each fret end, and its edges [Hiscock p.464]. An all-maple neck with a film finish is finished whole (`finish-schedules.md`, "Nitro neck").
   Done when: the heel is covered, and the board too if it takes no film.
4. Hold the body on a 6–9.5 mm plywood or 19 mm scrap handle in the pocket, held by two screws through the handle that bite into the neck-screw holes from the pocket side, screws just long enough [Hiscock p.469] [Erlewine-GF p.50]. Screws driven in from the back would have to be moved between coats to coat evenly, and get in the way when sanding [Erlewine-GF p.50]. Nick a groove where the handle meets the body so the finish doesn't bridge; hang it by a wire loop, or by an eye-screw in a strap-button pilot [Hiscock p.469] [Erlewine-GF p.49]. Never double-sided tape [Hiscock p.469]. Hang a neck by a handle at the heel or a wire loop through a tuner hole [Hiscock p.469, p.471] [Erlewine-GF p.49].
   Done when: the body hangs free and can be turned without touching a finished face.
5. Before any wet sanding, seal screw holes and bare end grain with thin CA, and keep water out of the cavities: water swells the wood and lifts the finish round holes [E5·4] [E5·5] [Hiscock p.494] [Erlewine-GF p.100]. Black electrician's tape next to the CA stops it wicking underneath [Erlewine-GF p.51].
   Done when: every open hole is sealed or plugged.
6. After the last coat has set, sand the tape edge at 45° with a 400–600 block just down to the wood and peel slowly [E5·5], or score it with a blade [Hiscock p.492]. For a single thin coat the book pulls the tape within an hour, before the lacquer hardens and chips [Erlewine-GF p.133]; for a full body build, score or sand [judgement].
   Done when: the tape is off with no lifted finish at its edge.

**Check:** anything unmasked takes `finish_t` per face, which depends on the finish chosen (OPEN-03) [E5·18] [E5·19] [C2·33] [E5·38]. For scale, Erlewine measures about 0.15–0.20 mm of lacquer on a neck, as much again rolled over the pocket edges, and 0.05–0.10 mm down the pocket walls: 0.64–0.76 mm across a finished neck and pocket [Erlewine-GF p.106–107].

## Choose the finish (the decision guide)

**When:** "how do I finish it?"; README step 10, or step 3 when supplies need ordering.
**Reads:** OPEN-03 in `<project>/decisions/OPEN.md` (options and the agreed masking list); D-035 (two-piece alder); D-075 (cash is tight).

1. **Check the order.** Before the body is cut, answer as planning only: skip to step 2, and log the result as a proposal under OPEN-03, not a decision; the masking list is agreed separately, before P18. Once the body exists: neck fitted, every hole drilled, mock-up passed? If not, say so and offer (a) finish later, recommended [E5·13] [Koch p.184] [Erlewine-GF p.103]; or (b) finish now, fit the neck to the finished pocket and start every hole in reverse [E5·13].
   Done when: Josh has picked (a) or (b), or this is planning before the cut.
2. **Ask Josh these in plain text, with no buttons;** he answers in his own words [E5 Proc. 4]:
   1. Look: natural, see-through colour, solid colour, or a burst?
   2. Sheen: gloss, satin, or an oiled "bare wood" feel? For gloss: rubbed out by hand, which is cheap but a little less glossy than a machine buff, or with a polisher [Erlewine-GF p.63–65]?
   3. Space: is there somewhere outdoors, or a garage with the door open, out of wind and dust? Any pilot light, water heater, furnace or fan heater in it?
   4. Weather there over the next weeks? Spraying wants humidity under 70 % and room temperature or warmer [Koch p.195]; the makers test at 21–25 °C and 45–50 % RH (relative humidity) [E5·16] [E5·18]; Erlewine keeps nitro, body and room at 24 °C (75 °F) or more [Erlewine-GF p.84].
   5. Can the body hang for 1–5 weeks before assembly?
   6. The neck: an oiled feel, or the same as the body?
   7. The board: maple or ebony?
   8. Is the shipping address in the contiguous 48 US states? Aerosol lacquer ships by ground only [E5·9].
   9. See-through colour or a burst only: lay the two alder halves side by side (D-035). Do they match in colour? Alder varies piece to piece, and Fender bleached its glued-up bodies, or later tinted the yellow with white, to hide it [Erlewine-GF p.180–181].
   10. A burst or a mixed colour only: will he buy refillable aerosol units (Preval type), or borrow a small spray gun and compressor? The book sprays bursts with a gun [Erlewine-GF p.122, p.136].
   Done when: questions 1–8 are answered, and 9–10 where they apply.
3. **Recommend** (the logic is [judgement]; the facts are sourced). Offer P36 (`playbooks/fusion/finishes.md`) to preview the shortlist on the model.

   | Answers | Body | Neck |
   |---|---|---|
   | natural or see-through colour, satin, no safe spray space | **A**, wipe-on: dye-tinted first coats for colour [E5·6]; a gel polyurethane is the book's easiest hand finish for a novice, satin or buffed to semi-gloss [Erlewine-GF p.18] | **B** |
   | an oiled, bare-wood feel | **B** on the body too: thin, less protective [Koch p.188] [Hiscock p.472] [Erlewine-GF p.17] | **B** |
   | gloss, solid colour, safe outdoor space, patient | **C**, aerosol nitro: the same nitro as factory guitars, but rougher from a can, so more coats and more sanding [Erlewine-GF p.42] [E5·1] [E5·4] [E5·16] | B, or nitro (`finish-schedules.md`) [E5·4] [Erlewine-GF p.191] |
   | a burst | the book sprays bursts with a small gun over a sealed clear base, where a mistake can be wiped or sanded back to the clear [Erlewine-GF p.119, p.122–123]; it gives no can method, Hiscock says cans can't atomise a good burst [Hiscock p.480], StewMac treats it as practice-hard [E5·4]. Offer solid colour, a tinted wipe-on, or a burst only with question 10's kit | B |
   | see-through colour, halves don't match (question 9) | solid colour; or a yellow toner with a touch of white over sealer, as Fender did after 1964 [Erlewine-GF p.180–181, p.187] | B |
   | water-clear, low fumes, will buy an HVLP (high-volume, low-pressure) gun | water-based, outside these schedules [E5·7] [E5·18] [Erlewine-GF p.21, p.102] | B |

   Koch's own pick without special equipment: Danish oil on the body, wiped-on varnish on the neck [Koch p.194].
4. **Point out the trade-offs:**
   - A carved top under dark gloss shows every dip, and white hides the most [E5·4]. Alder under clear is plain and pale, which is why it's usually painted or burst [judgement].
   - Pigment wiping stain blotches on alder [E5·40]. For see-through colour, put the colour in a toner over a sealed, levelled base: easier and repairable, while stain on bare wood shows every fill and glue mark [Erlewine-GF p.109, p.119]. Staining bare alder anyway: dye, the last grit in garnet, the end grain pre-wet with the stain's solvent, a water stain sprayed rather than wiped [Erlewine-GF p.38, p.56, p.111].
   - Alder is closed-grained and needs no grain filler [Koch p.187] [Hiscock p.467] [Erlewine-GF p.26, p.143]. StewMac's web pages disagree with each other [E5·1] [E5·3]; their own book is explicit, so skip it. Alder does soak up sealer, so it takes extra sealer coats [Erlewine-GF p.143].
   - Oil, varnish and polyurethane are tougher than nitro, but each coat must be sanded to bond, and repairs leave a line; nitro melts into earlier coats and repairs invisibly [Erlewine-GF p.11, p.16].
   Done when: Josh has chosen body finish, colour, sheen and neck finish.

**Log:** after the cut, the choice through P33 (it settles OPEN-03's finish part); `finish_t` in `<project>/design/parameters.md`. Before the cut, a dated proposal line in OPEN-03 only.

## The schedules

Schedule A (wipe-on polyurethane or wiping varnish), Schedule B (Tru-Oil or Danish oil), Schedule C (aerosol nitro, no booth), solid colour and bursts, hand rubbing, and the nitro neck: **`finish-schedules.md`**. Run the safety checklist below before the first coat.

## The roasted maple neck

- Makers: Music Man oils and waxes roasted necks and boards, renewed yearly [E5·32]; Fender uses satin urethane on the back and gloss on the head face [E5·31]; Warmoth recommends a hard finish [E5·33]. Koch prefers wiped-on varnish on necks because it protects better than oil [Koch p.194]. Bare necks go grey-brown where they're handled [Koch p.184].
- From Josh's answer to question 6: an oiled feel gets Schedule B, Tru-Oil rubbed back to satin, then wax [E5·20] [E5·32]. Erlewine: a light tung oil keeps the wood's feel on a maple neck; Tru-Oil feels more like a finish and protects well over several coats [Erlewine-GF p.18]. More protection: Schedule A's wiping varnish [Koch p.194], or the nitro neck (`finish-schedules.md`) [Erlewine-GF p.191].
- Sand with 320 on a foam block, with the grain; keep the headstock edges crisp, a scraper does it best [E5·3] [Erlewine-GF p.60]; keep abrasives off the fret tops [E5·3]; grey pads, not steel wool, near the frets [Hiscock p.300].
- Board: ebony gets fingerboard oil only, after the frets are dressed [Koch p.205]. A maple board is oiled with the neck [E5·32], or takes the neck's film over the frets, which stage 12 then levels. Film over frets goes on in thin coats: thick lacquer traps air along the frets [Erlewine-GF p.83, p.191].

## When the finish goes wrong

| Fault | Fix | Source |
|---|---|---|
| Runs | Never touch a wet run. Let it harden 24 h, then level it: 400–600 on a block; or a 6–10 mm strip of 320 pulled across the run only; or a razor blade taped at both ends so only its middle scrapes. Re-coat. Prevent: thinner coats, the face level after spraying | [E5·1] [Koch p.197] [Erlewine-GF p.97, p.99, p.125] |
| Blush (milky nitro) | Blush eraser, or a light mist of retarder with a little lacquer, at once; light blush may clear; else sand back and re-spray on a dry day. Prevent: retarder in humid weather | [E5·14] [E5·35] [Erlewine-GF p.85, p.124] |
| Sand-through | Uncoloured wood or sealer: re-spray sealer on the spot. Colour: finish the rest, re-colour in light passes 5–10 min apart, resume clear; if the touch-up won't match, re-coat the whole colour | [E5·4] [Erlewine-GF p.115, p.117–118] |
| Witness lines | Wipe-on poly or varnish doesn't melt into earlier coats: one more full coat over everything. Nitro melts in, so the next coat clears it | [E5·37] [Erlewine-GF p.11, p.16] |
| Pits or sinks in the clear | Drop-fill with lacquer on a fine brush; next day, level with a 320 strip or the taped razor | [Erlewine-GF p.80] |
| Fisheye | Sand back; clean with naphtha, then mineral spirits, then ammonia water (naphtha alone leaves silicone); a thin shellac coat seals in what's left; never fisheye eliminator | [E5·3] [Hiscock p.497] [Erlewine-GF p.92–93] |
| Blotchy colour on alder | Restart from a sealer or shellac wash coat; colour as a toner over the sealer, or dye, not pigment stain | [E5·40] [Erlewine-GF p.119] |
| Layers blister or crack | Mixed systems, or thick sanding sealer under the clear: sand back; one brand from sealer to clear; never water-based over oil | [E5·3] [E5·8] [Erlewine-GF p.12–13, p.116] |
| Neck too tight after finish | `assembly-setup.md`, fixes table | [E5·13] |

## Safety checklist (read it to Josh before the first coat)

1. **Fire.** Aerosol nitro's flash point is −60 °C, flammability 4 of 4 [E5·16]. Spray outdoors or with an exhaust fan pulling out; even aerosols indoors need one [Erlewine-GF p.91]. Turn off pilot lights, water heaters, furnaces and fan heaters with thermostats; no sparks, no smoking [Koch p.195]. A booth needs explosion-proof fans and lights [E5·3] [Koch p.195]; spraying out of a window, the fan sits at least 1.5 m from you behind a furnace-filter baffle, with a window open across the room for fresh air [Erlewine-GF p.47]. Dried overspray is highly flammable: clean it off nearby surfaces after each session [Erlewine-GF p.47], or cover them with paper you throw away [judgement]. Fire extinguishers in every room, checked routinely [Erlewine-GF p.10], class B (flammable liquid) [judgement]. Warm cans only in warm tap water [E5·2]. Store finishes cool and dry, away from heat, sparks and children, ideally in a locked steel cabinet [Erlewine-GF p.10].
2. **Breathing.** For spraying any finish, and wiping in a closed room: a NIOSH-approved (US National Institute for Occupational Safety and Health) half mask with organic-vapour cartridges and P95 prefilters, such as 3M 6001 with 5P71, fit-checked each time [E5·2] [E5·23]. Wear it while the solvents evaporate too, so near the curing body [Erlewine-GF p.10]; builders have retired over lacquer fumes [Erlewine-GF p.91]. A dust mask for all sanding, wood or dry finish [Hiscock p.308] [Erlewine-GF p.10]. Read each product's SDS (safety data sheet) [Hiscock p.481].
3. **Rags.** Oily rags self-heat and can ignite: lay them flat outdoors, one layer thick, or under water in a sealed metal can [E5·24] [Koch p.189] [Erlewine-GF p.23]. Solvent rags dry outdoors, then go in the trash; keep a metal bin with a lid [Erlewine-GF p.52, p.89].
4. **Skin and eyes.** Nitrile gloves for finishes, solvents and CA; eye protection with every power tool and chemical [Hiscock p.308] [Erlewine-GF p.10]. A face shield for any machine buffing [Erlewine-GF p.100]. ColorTone cans carry a Proposition 65 warning [E5·9].
5. **The curing guitar** hangs away from living areas, children and pets until the smell has gone [E5·4].
6. **Yourself.** Don't work tired or hungry; Hiscock notes mid-afternoon accidents [Hiscock p.309].

**Log:** that the checklist was read, with the date.
