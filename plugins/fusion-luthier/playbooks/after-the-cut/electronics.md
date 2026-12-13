# Electronics: hand-drilled holes, wiring, grounding and tests

The circuit: two P-90 soapbars [D-051], CTS 500 kΩ audio-taper pots (volume, tone) with long bushings and a 0.022 µF tone capacitor [D-052], a 3-way on-on-on mini toggle [D-055], a side jack [D-056] (type: OPEN-08), and the string ground soldered to the Gotoh's spring claw. Josh drills the channels by hand [D-059].

## P27. Drill the hand-drilled holes

**When:** README step 6, in bare wood, before the pots go in and before any finish [E6·1] [C2 §2.4]; Josh asks about the wire channels, the side jack or the ground hole.
**Reads:** `<project>/design/parameters.md`: `chan_lead_d`, `chan_ground_d`, `chan_slopes`, `chan_cover_min`, `jack_bore_d`, `jack_spot_d`, `jack_facing`, `jack_wall`, `claw_screw`, `strap_pilot_d`, `strap_spot_d`, `cover_screw_pilot`, `pu_screw_len`, `pot_lug_d`, `pot_lug_off`, `lid_min`; `<project>/decisions/OPEN.md` (OPEN-07 upper strap button, OPEN-08 jack type); the channel lines in the model's Checks component; the measured jack, strap buttons, pickups and covers.

| Hole | Size and angle | Notes | Source |
|---|---|---|---|
| a. Bridge pickup → control cavity | `chan_lead_d` (1/4") at the bridge-to-cavity slope in `chan_slopes`, from the bridge route's treble-rear corner toward the cavity's bass-front corner | drill it first, before the pots | [C2 §2.4] |
| b. Neck pickup → bridge route's wire well | `chan_lead_d` at the neck-to-well slope in `chan_slopes` | a narrow window: go slowly | [C2 §2.4] |
| c. Ground, control cavity → spring cavity | `chan_ground_d` (1/8" bit), rising at the ground slope in `chan_slopes`, from inside the control cavity | carries the claw wire | [C2 §2.4] [Koch p.173] |
| d. Side jack | `jack_bore_d` (set by the jack type, OPEN-08; measure the jack bought) at `jack_facing` into the cavity; flat spot face Ø `jack_spot_d` square to the bore | jack type is OPEN-08 (research recommends the barrel, Switchcraft 151 type); `jack_wall` of wood | [C2 §2.5] [D-056] |
| e. Claw screws | `claw_screw` pilots through the spring cavity's front wall, with a 12" aircraft bit | Koch angles them about 6° | [C2·1] [Koch p.173] |
| f. Strap buttons (Schaller S-Lock, size M) | `strap_pilot_d`, `strap_depth` deep; a flat spot face Ø `strap_spot_d` first | screw axis perpendicular to the strap's pull; upper position is OPEN-07 | [C2 §2.5] [E6·1] |
| g. Pickup screws | pilot = the screw's root diameter; depth = its reach + 2 mm; screws `pu_screw_len` | when the pickups are here; use the maker's screws | [C2·6] [E6·24] [C2 §2.3] |
| h. Cover screws | `cover_screw_pilot`, through the cover | | [C2 §2.5] |
| i. Pot anti-rotation lugs | `pot_lug_d` blind, `pot_lug_off` from the bushing centre, from inside the cavity; or snap the lug off | blind depth ≤ the lid minus 1.5 mm | [C2·36]; depth [judgement] |
| j. Tuner screws (neck) | pilots with a tape depth stop; two-step for smooth-shank screws | | [E6·1] [Koch p.178] |
| Neck pilots | see P26 | | |

1. Mark each channel on the body: a pencil line from entry to target projected from the model's Checks component, with its angle. Measure each channel's length and entry angle and log them, so the bit bought is long enough [C1-L8].
   Done when: every channel has a line, an angle and a logged length.
2. Tools: StewMac 12" (305 mm) aircraft bits in 1/4" and 1/8" [E6·9]; a variable-speed drill; leather or tape to pad the route edge where the shank rests [E6·37, anecdote]. Hiscock bores his channels at 5/16" (8 mm) [Hiscock p.395]; C2's windows are computed for 1/4", so don't go bigger without re-running the check [judgement].
   Done when: the bits are in hand.
3. Drill a, then b, then c. Start the tip steeper for 2–3 mm so it bites, then lower to the marked angle and sight along the line; fast speed, slow feed; back out every 10–15 mm; never lever the bit. The usual failure is too shallow an angle, breaking out through the top or back [E6·37, anecdote].
   Done when: a stiff wire passes through each channel with daylight at the target, and no bulge or crack shows on the top or back.
4. The side jack: clamp the body on its side and cut a guide block at `jack_facing` [judgement]. Cut the spot face with a Forstner bit first, then bore through the same guide [judgement]. Go carefully: a wandering bit can split the body or come out through the face [Hiscock p.396]. Do any hand round-over before this [Hiscock p.396].
   Done when: the jack goes in, its outer nut sits flat on the spot face, and the bore reaches the cavity.
5. Small holes (e–j): centre-punch every hole; tape a depth stop on every bit; drill square to the surface; a backer board under through-holes; no spade bits [E6·1]. Spot-face the strap buttons before drilling their pilots [C2 §2.5].
   Done when: every row of the table is ticked.

**If a channel breaks out:** before any finish, glue in a matching plug, flush it, and finish it with the body; re-drill at the steep end of the window [E6 §P10] [C2 §2.4].
**Log:** each channel's actual angle and length; any breakout and its repair.

## Soldering for a first-timer

- **Iron.** Sources differ: Hiscock says about 25 W, warning that a stronger iron can melt plastic-bodied switches [Hiscock p.534]; Koch 30–45 W [Koch p.181]; StewMac 25–45 W [E6·4]; Seymour Duncan at least 40 W, because a pot back soaks up heat [E6·20]; Premier Guitar about 60 W for pot backs [E6·30]. Pick: a temperature-controlled 40–60 W station with a fine chisel tip and a stand, kept briefly on the toggle's lugs [judgement].
- **Solder:** 60/40 rosin-core, 0.8–1.6 mm [E6·2] [E6·20] [Koch p.181]. A solder sucker and desoldering braid [E6·20] [Koch p.182].
- **Tip:** tin it, wipe it on a damp sponge, keep it clean [E6·2] [Koch p.181] [Hiscock p.535].
- **Wire ends:** strip about 6 mm, twist, tin, then trim to about 3 mm from the insulation [Hiscock p.535]. Gather every strand: one stray strand shorts the circuit [Hiscock p.535].
- **The joint:** heat the part, not the solder, then feed a little solder; about 3–4 s on most surfaces [E6·24] [E6·2]. Don't move or blow on it while it cools [E6·2] [Koch p.182]. Good joints are smooth and shiny; a dull lump is a cold joint, so reheat it with a touch of solder [Koch p.182] [Hiscock p.535].
- **Pot backs:** scuff or scrape to bare metal (some are plated) and tin a spot; keep contact short, because heat damages the track [E6·21] [Hiscock p.535] [E6·30].
- **First joints:** tin and join two offcuts of the job's own hook-up wire before the first pot joint [E6·2].
- **Colours:** warm colours (red, yellow) for hot, black or blue for ground [Koch p.65, p.181].
- **Safety:** ventilate, because the fumes are toxic [Koch p.181] [E6·24]; eye protection [E6·20]; the iron in its stand; lay the body on carpet and cover it [Koch p.181]. Burn: cold water at once [Hiscock p.535].

## Wire the controls

**When:** README step 8 (harness on its card, bench test) and step 17 (final wiring in the body); "how do I wire it?"
**Reads:** `<project>/parts/parts-list.md` (each pickup's DCR, direct-current resistance, and the toggle model); Bare Knuckle's "2 P90s, 1 Volume 1 Tone & 3 Way Toggle" and Seymour Duncan's 2H_3G_1V_1T sheets side by side [E6·22] [E6·17].

1. **Gather:** two 500 kΩ audio pots, the 0.022 µF capacitor (Hiscock's suggested start value for guitars [Hiscock p.529]), the on-on-on DPDT (double-pole double-throw) mini toggle, the barrel jack, about 1 m of 22 AWG (American wire gauge) hook-up wire, shielded wire for the volume-to-jack run, heat-shrink [E6 §P2] [E6·7].
   Done when: every part is on the bench.
2. **Map the mini toggle with a multimeter** before wiring it; on-on-on minis come in two internal types that wire differently [E6·19]. Continuity mode. The six lugs sit in two columns (poles) of three, with the commons in the middle row. For each lever position, write which outer lug each common connects to. The middle position is the one where the two commons sit on opposite rows. Then wire: neck hot on the lug pole A touches in "up" and "middle"; bridge hot on the lug pole B touches in "middle" and "down"; jumper the two commons together [E6 §2.1, derivation]. Ask Josh which lever direction means "neck" (OPEN-19); the Les Paul convention is up for neck [E6 §4].
   Done when: the map is drawn in the log and step 10's tests confirm it.
3. **Check each pot** [E6·28]: back toward you, lugs up, lug 1 left, 2 middle, 3 right. Shaft fully clockwise from the front: lugs 2–3 read near 0 Ω and lugs 1–2 about 500 kΩ. If reversed, swap lugs 1 and 3 below.
   Done when: both pots read as expected.
4. **Pre-wire on a card template** with holes at the pot and toggle positions, because the cavity is cramped and the pots mount from inside [judgement]. Tick each connection off on the diagram as it's made [Koch p.65].
5. **Volume pot** [E6·22] [E6·17]: lug 3 is the input, from the toggle's jumpered commons; lug 2 (wiper) is the output, to the jack tip through shielded wire whose braid goes from the volume back to the jack sleeve; lug 1 bent onto the pot back and soldered.
6. **Tone pot** [E6·17]: lug 1 from volume lug 3; lug 2 (wiper) through the capacitor to the tone pot's back; lug 3 unused; a jumper from the tone back to the volume back. Bare Knuckle's layout (capacitor from volume input to tone wiper, tone lug 3 grounded) is electrically the same [E6·22].
7. **Grounds, all to the volume pot back** [E6·22] [E6·5]: both pickup braids, the claw wire, the shielding wire, the tone jumper and the jack cable's braid. On a braided lead the insulated centre is hot and the braid is ground; push the braid back rather than unbraid it, and gather every strand [E6·24] [Hiscock p.548–549]. Don't cut pickup leads short until the pickups are staying [E6·24]. Shielded wire is only worth it on runs over about 10–15 cm, such as volume to jack [Koch p.64, p.181].
   Done when (steps 4–7): the harness matches the diagram, every joint shiny.
8. **Bench test (README step 8):** the pot and toggle checks of the meter-test table on the bare harness.
9. **Final wiring (README step 17):** pots through their holes with the inner nut and washer set so the bushing stands right for the knob; the toggle through its relief; harness in; pickup leads through their channels; claw wire through the ground channel; jack cable to the jack. Solder the pickup hots to the toggle last [E6 §P2]. Tape any pot terminal rivet that could touch a shielded wall [Hiscock p.579].
10. **Test with the meter before any string goes on** (table below).
    Done when: every row passes.

**Log:** each pickup's measured DCR and the toggle map.

## Grounding and shielding

- **Grounding.** Every pot back, the bridge, the pickups, the switch and the shielding need a low-resistance path to the jack sleeve [E6·5]. Star or chained hardly matters in a guitar, since all of it ends at the jack [E6·5] [E6·36]; ground everything to the volume pot back [E6·22].
- **The string ground:** a wire soldered to the spring claw, through channel c [C2·1] [Koch p.64, p.173]. Nearly every passive guitar grounds its strings through the bridge [Hiscock p.547]. If the noise drops when you touch the strings, it's working [E6·5].
- **An option to put to Josh:** Koch fits a 220 kΩ resistor in parallel with a 1 nF (0.001 µF), 500 V or higher capacitor in the string-ground wire, insulated in heat-shrink, to limit current through the player if an amp is faulty [Koch p.64–65]. Most builders wire it straight [Hiscock p.547]. [judgement]: Josh's call; either way, play through a properly earthed amp.
- **What shielding buys:** less electrostatic buzz from the wiring and pots; nothing against the P-90 coil's own 60-cycle hum [E6·5] [E6·6] [E6·45]. Shielding right beside a pickup adds capacitance and dulls it [Koch p.64], and opening a pickup to shield it risks breaking it [Hiscock p.580]. A quiet middle position comes from a pair with the bridge pickup RWRP (reverse-wound, reverse-polarity) [E6 §1, judgement].

**Shield the control cavity (README step 16):**
1. Vacuum the cavity. Cut copper tape with conductive adhesive oversize; overlap the pieces; lap it up the walls with a lip over the cover ledge; smooth it with a card [E6·6] [Hiscock p.578]. Aluminium foil isn't good enough [Hiscock p.578] [Koch p.183].
2. Tape the inside of the cover so it touches the lip when screwed down [E6·6] [Koch p.184].
3. Ground it: a short wire from the foil to the volume pot back, or firm pot-to-foil contact that the meter confirms [E6·2] [E6·5]. Shielding paint instead: an oil-based kind, grounded by a wire under a screw in the cavity [Hiscock p.578–579].
4. Keep foil at least 3 mm back from the jack bore and every hot lug; StewMac skips tight jack bores because the jack shorts on foil [E6·6]; distance [judgement].
   Done when: the meter reads about 0 Ω from any point on the foil to the jack sleeve [Koch p.183].

The tape is `foil_t` thick, doubled at laps, so a flush cover's rebate = cover thickness + tape (+ finish if unmasked) [C2·32].

## Meter tests (before strings)

Plug a cable into the jack and probe its plug, or probe the jack's lugs [E6·47] [E6·28]. Readings with the volume full up are [E6 §2.5, arithmetic].

| Test | Expect |
|---|---|
| Neck position | the neck pickup's DCR, about 2 % low (the volume pot sits across it) |
| Bridge position | the bridge pickup's DCR, about 2 % low |
| Middle position | about half of one pickup's DCR |
| Volume at zero | near 0 Ω |
| Tone turned | no change: the capacitor blocks direct current |
| Hot to ground, volume up, neck or bridge | never 0 Ω (that's a short) |
| Volume back, tone back, claw, foil → jack sleeve | about 0 Ω each [E6·5] [Koch p.183] |
| Each pickup at its own leads, before wiring | its DCR; single coils read about 6–16 kΩ; much lower than the maker's figure suggests a fault [E6·28] |
| Tap test, amp on and quiet | tapping each pickup's poles with a steel screwdriver sounds only in the positions that pickup should |

## When the electronics go wrong

| Symptom | Likely cause | Fix | Source |
|---|---|---|---|
| Silent | the cable | try another cable first | [Koch p.65] |
| Dead in every position | jack tip and sleeve swapped or shorted; volume wiper wire off; jack lug on the foil | hot to ground at the jack; check the volume lugs (step 3); move foil back | [E6·5] [E6·6] [E6·28] |
| One position dead | that pickup's hot off its lug; toggle mapped wrong | DCR at its leads (open = broken lead or coil); re-map (step 2) | [E6·19] [E6·28] |
| Hum that drops when you touch the strings | claw ground missing or broken | continuity claw → sleeve; re-solder | [E6·5] |
| Buzz that doesn't change | a broken ground; a cold joint | continuity from every ground to the sleeve; re-flow dull joints | [E6·5] [Koch p.65] |
| Hum that changes as you turn | normal single-coil hum | turn away from the source; RWRP bridge pickup for a quiet middle | [E6·6] [E6·45] |
| Volume works backwards | input and ground swapped on its outer lugs | swap lugs 1 and 3 | [Koch p.65] [E6 §P2] |
| Tone does nothing | capacitor not grounded, or on the wrong lug | capacitor to tone back and wiper; tone back jumpered | [E6·17] [E6·22] |
| Scratchy or dead pot | overheated while soldering; dirt | contact cleaner; else replace it, with a hotter iron for less time | [Koch p.65] [E6·30] |
| Crackle | a cold joint | reheat it with a touch of solder | [Koch p.65] |
| Pop on switching | the mini toggle itself, a known trait | check the joints; accept it, or fit the short Switchcraft 12120X | [E6·18] |
