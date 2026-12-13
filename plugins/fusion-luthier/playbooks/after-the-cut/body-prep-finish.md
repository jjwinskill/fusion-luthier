# Body preparation and finishing

Sanding after the CNC (computer numerical control) cut, masking, choosing the finish, the finish schedules, the roasted maple neck, and finishing safety. **Finish only after the neck is fitted, every hole is drilled and the strung mock-up has passed** (`README.md`, "The rule that sets the order").

## Fix machining faults

**When:** P24 put a fault in bin (a), cosmetic.
**Reads:** the P24 log entry with the fault locations.

1. **Tabs or a skin:** cut tab stubs with a flexible saw, or bandsaw through a skin, then flush-trim with a bearing bit against a template [C1·1] [C1·2] [E5·43]; spokeshave, file and block also work [E5·43].
   Done when: the edge is continuous with no stub under a fingertip.
2. **A step or ridge between passes:** card scraper, then a block, with the grain [judgement].
   Done when: a straightedge or contour gauge shows no step.
3. **Small tear-out or chips:** pack alder dust from the first sanding into the chip and wick thin CA (cyanoacrylate, super glue) in, in stages; level when hard [E5·15]. Tell Josh a dust fill shows under a clear finish and disappears under solid colour [judgement].
   Done when: the fill is flush and logged by location.
4. **A bigger chunk:** glue in a patch of alder from the blank's waste, grain aligned; level it [E5·15].
   Done when: the patch is flush and logged.
5. **Dents with unbroken fibres:** steam them. Damp lint-free cloth or tissue over the dent, the tip of a hot iron (or soldering gun) on it for 5–7 s, about four times [E5·3] [Koch p.185]. Dry, then 220 on a foam block. Broken fibres need a fill instead (step 3).
   Done when: the dent is gone under raking light.

**Log:** each repair and where it is, so the finish step knows.

## Sand after the CNC

**When:** README step 2 (machining marks off, to about 180–220 grit) and step 11 (final grit, grain raise, clean).
**Reads:** `edge_r_top`, `edge_r_back`, `r_ball`, and what the shop said about cusps and the round-over.

The job is to remove cusps, not to reshape. PRS sands about 1 hour a body, 80 → 150 → 220 → 280, keeping 80 for torn-out spots [D1·1]. Thorn takes about 0.38 mm off by hand [D1·5]. Hobby builds report about 2 hours, 100 → 220 → 320 [C1·2] [C1·18].

1. Set up: a raking light at a low angle; a holding stick screwed into the pocket, or a padded clamp; a dust mask and extraction [E5·3] [Hiscock p.308].
   Done when: the body is held without touching the top.
2. Start grit from what the shop left: fine ball-nose scallops 150; scallops a nail catches on, or flat-cutter terraces, 120 (100 only on terraces); torn-out spots 80, locally [E5 §2.2, judgement] [E5·3]. Koch's all-hand route: 80 at an angle, 100 the other way, 120 with the grain [Koch p.114].
   Done when: the start grit is chosen and logged.
3. Scribble pencil over the area as a guide coat. A grit is finished when the pencil in the bottom of the scallops has gone [E5·42].
4. Sand the open dome with a random-orbit or dual-action sander on a soft pad, kept flat, because rocking makes waves [E5·3] [Koch p.114]; the crease and scoop with paper round a dowel a little smaller than the scoop radius [judgement]; cutaways with a scraper [Koch p.114]; edges with folded paper by hand [E5·3].
   Done when: the guide coat is gone everywhere at this grit.
5. Check under raking light at every grit; shadowed valleys are scratches, fixed at the current grit [E5·3]. Move up 120 → 150 → 180 → 220 with a fresh guide coat each time.
   Done when: no scratch from the previous grit shows.
6. Do the last grit on the top and back by hand, with the grain, on a block: random-orbit swirls show on alder after staining [E5·27] [Koch p.114].
7. Soften every sharp edge slightly at the last grit, so finish covers it and won't sand through; keep pocket edges crisp but not knife-sharp [E5·6].
   Done when: no edge feels sharp to a fingertip.
8. **Round-over by hand, only if the shop didn't cut it:** a bearing round-over bit in two passes, the first not at full depth [Koch p.115], then a spindle sander; one hobby build took about 1 hour for both faces [C1·4]. Where the dome gives the bearing no flat to ride, use a file and blocks [judgement]. Stop the back's radius short of the neck-screw area, which stays flat under the ferrules [Koch p.115]. Do this before the side jack is bored, because a bearing drops into a hole [Hiscock p.396].
   Done when: `edge_r_top` and `edge_r_back` match a radius gauge all round.
9. **Phase B only:** sand to the last grit for the chosen finish (table below). Raise the grain: wipe with a cloth damp with distilled water, dry about 30 min, sand at the last grit; twice under water-based finish or dye [E5·41] [Koch p.186] [E5·6].
   Done when: the surface stays smooth after a damp wipe.
10. **Phase B only:** clean with naphtha on a cloth turned often (it also shows missed scratches), then a tack cloth [E5·3] [Koch p.185]. From now on, gloves or clean hands [E5·6] [Koch p.178]. No steel wool under water-based products: left-behind bits rust into black spots [Koch p.185].
    Done when: the body is dust-free and nobody has touched it bare-handed since.

| Finish | Last grit on bare wood | Source |
|---|---|---|
| Aerosol nitro | 220–320 | [E5·1] [E5·3] [Hiscock p.463] |
| ColorTone Wipe-On Poly | 400, after raising the grain twice | [E5·6] |
| Arm-R-Seal; water-based | no finer than 220 | [E5·19] [E5·18] |
| Tru-Oil | 120 → 180 → 280, then an extra-fine pad | [E5·20] |
| Danish oil, wiping varnish | 150 → 220 | [Koch p.185] |

**Log:** grits, time taken, repairs.

## Mask and hold

**When:** README step 11, before any finish.
**Reads:** `pot_hole_d`, `toggle_hole_d`, `finish_t`; the masking list agreed under OPEN-03.

1. Mask with blue painter's tape pressed flush and trimmed with a razor; redo wrinkles [E5·3]: the pocket floor and walls; the cover rebates; the stud-insert holes, or the inserts themselves if OPEN-24 put them in first (flange tops taped, threads plugged; `assembly-setup.md`); the jack spot face [C2 §2.6]. A socket with tape over its end, trimmed round with a scalpel, makes a neat round mask [Hiscock p.623].
2. Plug the pot and toggle holes, already drilled oversize at `pot_hole_d` and `toggle_hole_d` [C2 §2.5], with foam earplugs or corks [judgement]. Leave strap and cover-screw pilots open [C2 §2.6].
3. Neck: mask the heel [C2 §2.6]. If the board takes no film, mask its face, pressing the tape round each fret end, and its edges [Hiscock p.464].
4. Hold the body on a 6–9.5 mm plywood handle screwed into the pocket through the neck-screw holes, screws just long enough; nick a groove where it meets the body so the finish doesn't bridge; hang it by a wire loop. Never double-sided tape [Hiscock p.469]. Hang a neck by a handle at the heel or through a tuner hole [Hiscock p.469, p.471].
5. Before any wet sanding, seal screw holes and bare end grain with thin CA, and keep water out of the cavities [E5·4] [E5·5] [Hiscock p.494].
6. After the last coat has set, sand the tape edge at 45° with a 400–600 block just down to the wood and peel slowly [E5·5], or score it with a blade [Hiscock p.492].

**Check:** every surface on the masking list is covered; the body hangs free. Anything unmasked takes `finish_t` per face, which depends on the finish chosen (OPEN-03) [E5·18] [E5·19] [C2·33] [E5·38].

## Choose the finish (the decision guide)

**When:** "how do I finish it?"; README step 10, or step 3 when supplies need ordering.
**Reads:** OPEN-03 in `<project>/decisions/OPEN.md` (options and the agreed masking list).

1. **Check the order.** Before the body is cut, answer as planning only: skip to step 2, and log the result as a proposal under OPEN-03, not a decision; the masking list is agreed separately, before P18. Once the body exists: neck fitted, every hole drilled, mock-up passed? If not, say so and offer (a) finish later, recommended [E5·13] [Koch p.184]; or (b) finish now, fit the neck to the finished pocket and start every hole in reverse [E5·13].
   Done when: Josh has picked (a) or (b), or this is planning before the cut.
2. **Ask Josh these in plain text, with no buttons;** he answers in his own words [E5 Proc. 4]:
   1. Look: natural, see-through colour, solid colour, or a burst?
   2. Sheen: gloss, satin, or an oiled "bare wood" feel?
   3. Space: is there somewhere outdoors, or a garage with the door open, out of wind and dust? Any pilot light, water heater, furnace or fan heater in it?
   4. Weather there over the next weeks? Spraying wants humidity under 70 % and room temperature or warmer [Koch p.195]; the makers test at 21–25 °C and 45–50 % RH (relative humidity) [E5·16] [E5·18].
   5. Can the body hang for 1–5 weeks before assembly?
   6. The neck: an oiled feel, or the same as the body?
   7. The board: maple or ebony?
   8. Is the shipping address in the contiguous 48 US states? Aerosol lacquer ships by ground only [E5·9].
   Done when: all eight are answered.
3. **Recommend** (the logic is [judgement]; the facts are sourced):

   | Answers | Body | Neck |
   |---|---|---|
   | natural or see-through colour, satin, no safe spray space | **A**, wipe-on: dye-tinted first coats for colour [E5·6] | **B** |
   | an oiled, bare-wood feel | **B** on the body too: thin, less protective [Koch p.188] [Hiscock p.472] | **B** |
   | gloss, solid colour, safe outdoor space, patient | **C**, aerosol nitro [E5·1] [E5·4] [E5·16] | B, or nitro with satin last coats [E5·4] |
   | a burst | warn that cans can't atomise a good burst [Hiscock p.480]; StewMac treats it as practice-hard [E5·4]; offer solid colour or a tinted wipe-on | B |
   | water-clear, low fumes, will buy an HVLP (high-volume, low-pressure) gun | water-based, outside these schedules [E5·7] [E5·18] | B |

   Koch's own pick without special equipment: Danish oil on the body, wiped-on varnish on the neck [Koch p.194].
4. **Point out the trade-offs:** a carved top under dark gloss shows every dip, and white hides the most [E5·4]; alder under clear is plain and pale, which is why it's usually painted or burst [judgement]; pigment stain blotches on alder, so seal first and use dye [E5·40]. Alder is close-grained and needs no grain filler [Koch p.187] [Hiscock p.467]; StewMac's pages disagree with each other on this [E5·1] [E5·3].
   Done when: Josh has chosen body finish, colour, sheen and neck finish.

**Log:** after the cut, the choice through P33 (it settles OPEN-03's finish part); `finish_t` in `<project>/design/parameters.md`. Before the cut, a dated proposal line in OPEN-03 only.

## Schedule A: wipe-on polyurethane or wiping varnish

ColorTone Wipe-On Poly [E5·6], General Finishes Arm-R-Seal [E5·19], or any varnish thinned 50/50 with mineral spirits [Koch p.194]. Use the timings of the product actually bought.

1. Sand to the last grit (table above); mask.
2. Seal: Koch brushes on 1 part varnish to 2 parts spirits, wipes off after a minute and dries it 24 h [Koch p.194]. Skip grain filler on alder [Koch p.187].
3. Colour, ColorTone only: stain into the poly at 1:16, 2–3 tinted coats, not sanded [E5·6]. Try the colour on an offcut of the body blank's own waste first (not a test cut) [E5 Proc. 6].
4. Coat thinly with a lint-free pad or 25 mm foam brush, fresh each coat: small circles, then long strokes with the grain; don't let it pool in the scoop or cutaways [E5·6] [Koch p.194].
5. Recoat after: ColorTone 2–3 h; Arm-R-Seal 24 h or more; Koch's wiping varnish overnight [E5·6] [E5·19] [Koch p.194]. Between coats, knock off high spots with 400 on foam, or a grey pad, and remove the dust [E5·6] [E5·19].
6. Coats: ColorTone 4–8; Arm-R-Seal 3–4; Koch at least 4 [E5·6] [E5·19] [Koch p.194]. Let the last dry 24–48 h, level lightly with 400–600 without cutting into colour, and put one more full coat over everything to hide witness lines [E5·6] [E5·37] [Koch p.194].
7. Cure: Arm-R-Seal 30 days; treat ColorTone the same [E5·19] [judgement]. Optional rub-out: a grey pad, then rottenstone and mineral oil [Koch p.194].

**Check:** even sheen, no runs, no witness lines under raking light. **Log:** each coat's date.

## Schedule B: oil (Tru-Oil or Danish oil)

1. Sand per the table [E5·20]. Optional Tru-Oil slurry fill: flood, dry 24 h, wet-sand in oil in 100 mm squares, wipe across the grain, dry 24 h [E5·20].
2. **Tru-Oil:** thin coats by fingertip; at least 12 h between; knock down runs with 400 or a grey pad; 4–5 coats, the last sparing; after 7 days, Stock Sheen or gunstock wax [E5·20]. Don't rush the build [Hiscock p.473].
3. **Danish oil:** coats 1 and 2 flooded on and wiped off after 10 min, dried several hours or overnight; coat 3 wet-sanded in with 320, wiped after 10 min, dried 24 h [Koch p.189]. Hiscock gives 2–4 h between coats [Hiscock p.474].
4. Wax, optional: paste wax on a grey pad, buffed; re-wax now and then, the neck most [Koch p.189].

**Check:** even sheen; no sticky spots. **Log:** each coat's date.

## Schedule C: aerosol nitrocellulose, no booth

Spray outdoors in shade on a calm, dry, mild day (insects stick to the finish [Koch p.195]), or in a garage with the door open and an exhaust fan pulling out. Run the safety checklist first.

1. Sand to 220–320; mask; naphtha; tack cloth [E5·1] [E5·3].
2. Warm the cans in warm tap water; shake at least a minute after the ball rattles [E5·2] [E5·16] [Koch p.196].
3. Hold 200–250 mm away [E5·2] (Koch says at least 300 mm [Koch p.196]; follow the can's label); start and stop off the body, overlapping each pass by half [E5·4] [Koch p.196]. Clear the nozzle upside down after each session [E5·2].
4. **Sealer:** 3–4 thin coats of the same brand's vinyl sealer, 1–2 h apart (4 h in cool weather); scuff with 320, not on edges; 24 h before level sanding [E5·1] [E5·2] [E5·17]. Koch says one sanding-sealer coat at most, or thinned lacquer instead [Koch p.191]. Pick: the lacquer maker's own system, because sealer and lacquer are matched [judgement].
5. **Colour,** optional: 1–3 light coats about 1 h apart [E5·4].
6. **Clear:** a tack coat, then wet coats 45 min later; at most 3 coats a day, at least 1 h apart; scuff 320 between days [E5·1] [E5·4] [E5·16]. Coats 1–9 over three days; after 24 h, wet level-sand at 400–600 with a drop of dish soap until evenly matte, off the edges; coats 10–12, level at 800; coats 13–14 [E5·4] [E5·5]. Hiscock sprays 9–10 clear coats [Hiscock p.493].
7. **Cure** hanging in a clean, ventilated place away from living areas: at least 3 weeks and until no solvent smell [Koch p.199] [Hiscock p.494] [E5·4]. Keep it from cold-to-warm shocks [E5·36].
8. **Wet sand** 1000 → 1200 → 1500 → 2000 → 3000, checking under raking light between grits; shiny spots are low; stop at 2000–3000 for satin [E5·5] [Koch p.199].
9. **Polish** by hand with silicone-free compounds, or a variable-speed polisher at low speed, one pad per compound, hand weight only, stopping if it warms [E5·5] [Koch p.200] [Hiscock p.497]. Never offer an edge to a buffing wheel [Koch p.201].
10. A nitro neck: gloss coats, satin for the last few, never sanded or buffed [E5·4] [E5·9].

**Check:** even gloss with no sand-through; no blush. **Log:** coat dates, can count, faults.

## The roasted maple neck

- Makers: Music Man oils and waxes roasted necks and boards, renewed yearly [E5·32]; Fender uses satin urethane on the back and gloss on the head face [E5·31]; Warmoth recommends a hard finish [E5·33]. Koch prefers wiped-on varnish on necks because it protects better than oil [Koch p.194]. Bare necks go grey-brown where they're handled [Koch p.184].
- From Josh's answer to question 6: an oiled feel gets Schedule B, Tru-Oil rubbed back to satin, then wax [E5·20] [E5·32]; more protection gets Schedule A's wiping varnish [Koch p.194].
- Sand with 320 on a foam block, with the grain; keep the headstock edges crisp; keep abrasives off the fret tops [E5·3]; grey pads, not steel wool, near the frets [Hiscock p.300].
- Board: ebony gets fingerboard oil only, after the frets are dressed [Koch p.205]. A maple board is oiled with the neck [E5·32], or takes the neck's film over the frets, which stage 12 then levels.

## When the finish goes wrong

| Fault | Fix | Source |
|---|---|---|
| Runs | Never touch a wet run; after 24 h level with 400 on a block | [E5·1] [Koch p.197] |
| Blush (milky nitro) | Blush eraser at once; light blush may clear; else sand back and re-spray on a dry day | [E5·14] [E5·35] |
| Sand-through | Finish the rest, re-colour the spot in light passes 5–10 min apart, resume clear | [E5·4] |
| Witness lines (wipe-on) | One more full coat over everything | [E5·37] |
| Fisheye | Sand back; clean with naphtha; keep oil and silicone away | [E5·3] [Hiscock p.497] |
| Blotchy colour on alder | Restart from a sealer or shellac wash coat; dye, not pigment | [E5·40] |
| Layers blister or crack | Mixed systems: sand back; one brand from sealer to clear; never water-based over oil | [E5·3] [E5·8] |
| Neck too tight after finish | `assembly-setup.md`, fixes table | [E5·13] |

## Safety checklist (read it to Josh before the first coat)

1. **Fire.** Aerosol nitro's flash point is −60 °C, flammability 4 of 4 [E5·16]. Spray outdoors or with an exhaust fan pulling out. Turn off pilot lights, water heaters, furnaces and fan heaters with thermostats; no sparks, no smoking [Koch p.195]. A booth needs explosion-proof fans and lights [E5·3] [Koch p.195]. Keep a class B extinguisher at hand [judgement]. Warm cans only in warm tap water [E5·2].
2. **Breathing.** For spraying any finish, and wiping in a closed room: a NIOSH-approved (US National Institute for Occupational Safety and Health) half mask with organic-vapour cartridges and P95 prefilters, such as 3M 6001 with 5P71, fit-checked each time [E5·2] [E5·23]. A dust mask for all sanding [Hiscock p.308]. Read each product's SDS (safety data sheet) [Hiscock p.481].
3. **Oily rags** self-heat and can ignite: lay them flat outdoors, or under water in a sealed metal can [E5·24] [Koch p.189].
4. **Skin and eyes.** Nitrile gloves when finishing; eye protection with every power tool [Hiscock p.308]. ColorTone cans carry a Proposition 65 warning [E5·9].
5. **The curing guitar** hangs away from living areas, children and pets until the smell has gone [E5·4].
6. **Yourself.** Don't work tired or hungry; Hiscock notes mid-afternoon accidents [Hiscock p.309].

**Log:** that the checklist was read, with the date.
