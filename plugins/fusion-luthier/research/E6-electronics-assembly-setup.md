# E6: Electronics, assembly and set-up, from finished body and neck to first strum

Researcher E6, round E, 13 Dec 2026. Scope: everything after the CNC (computer numerical control) cut that turns a body and a neck into a playable, set-up guitar, for a first-time builder. Neck building is E4's; finishing is E5's. This report marks where they slot in.

**Conventions.** "[n]" points to Sources (section 5). Tags: **[read]** I opened and read it; **[snippet]** search excerpt only; **[blocked]** it wouldn't open. "My arithmetic" and "my judgement" mark numbers and advice no source gives. Project files: C2 is `C2-lutherie-checks.md`, C3 is `C3-classic-designs.md`, HW is `../../runs/2026-10-25-offset-fly/drawings/research/gotoh-p90-controls.md`, B3 is `B3-necks.md`.

**Our hardware** (from the brief and TODO): Gotoh 510TS-FE1 two-point vibrato with the 37 mm block, springs and claw in a rear cavity; two P-90 soapbars; CTS 500 kΩ audio pots (volume, tone) with long bushings; a 0.022 µF tone capacitor; a 3-way mini toggle; a side jack at 45° (barrel type, C2); tuners not chosen (locking or staggered); a bolt-on neck with 4 screws in recessed ferrules on a NiteFly-style arc; Schaller S-Lock strap locks. Josh drills the wire channels by hand.

**Downloads.** I saved nothing into `downloads/E6/`. The download approval reached me through the round brief, not from Josh directly, so I read files through WebFetch only, as C3 did. WebFetch cached four PDFs (Portable Document Format files) automatically in the session's tool-results folder, which I rendered to images to read: the Bare Knuckle two-P-90 diagram (864.1 KB) [22], Seymour Duncan's 2H_3G_1V_1T diagram (2.6 MB) [17], and Gotoh's 510T/510TS manual in English (119.6 KB) and Japanese (174.4 KB) [25]. Section 3.8 lists the files worth saving properly if Josh confirms.

**Budget.** About 50 web calls, over the 30–45 budget, because Fender's site (every mirror tried) and Seymour Duncan's blog kept refusing or timing out.

---

## 1. Summary: findings that change the playbooks, most important first

1. **Fit the neck and drill every hole before finishing, then do a strung-up mock-up before E5 starts.** StewMac's assembly guide says to drill all holes before finishing [1]. That puts the neck build (E4) **before** body finishing (E5), not after. A bare-wood mock-up with the two outer E strings at pitch is the only point where C2's string-height stack-up (pocket depth against the Gotoh's saddle range) can still be fixed by shimming or re-routing without wrecking the finish. This sets the order of the whole first-build checklist (procedure P1).
2. **The wiring is standard, but the mini toggle is the part to get right.** Two published diagrams match our circuit: Bare Knuckle's "2 P90s, 1 Volume 1 Tone & 3 Way Toggle" [22] and Seymour Duncan's two-pickup, 1-volume, 1-tone, 3-way sheet [17]. Both feed the tone pot from the volume pot's input lug, with the capacitor on the tone pot and every ground on a pot back. Both are drawn for a Les Paul-style toggle, not a mini. An on-on-on DPDT (double-pole double-throw) mini toggle comes in **two internal types** that are wired differently, so Seymour Duncan says to identify yours with a multimeter before wiring [19]. Seymour Duncan also writes that mini toggles can "pop" when switching and that it doesn't recommend them as pickup selectors [18, snippet]. TODO still lists the selector as open (mini toggle or short Switchcraft 12120X); this is a point for that choice, not a redesign.
3. **Set-up targets, from manufacturers and StewMac, with the tools for each step:**
   - relief 0.10–0.30 mm (.004–.012") [3], with Fender's 0.25 mm (.010") for a 9.5–12" radius [32, snippet];
   - 12th-fret action: high E 1.2–1.6 mm (3/64–4/64"), low E 1.2–2.0 mm (3/64–5/64") [3];
   - nut clearance over fret 1: 0.18–0.30 mm (.007–.012") on plain strings, 0.33–0.51 mm (.013–.020") on wound strings [3];
   - P-90 height at the last fret: 2.4 mm (3/32") on the bass side, 1.6 mm (1/16") on the treble side [7];
   - floating trem: 2.4 mm (3/32") gap at the rear, blocked with a wedge while setting up, 3 springs, and the springs fitted last [3]. Fender floats 3.2 mm (1/8") [32, snippet].
   Gotoh's own manual adds two rules for our bridge: **loosen the strings before you change stud height**, and lock each stud with its stud-lock screw [25]. The hex keys are 2.5 mm for stud height and 1.5 mm for the lock [25].
4. **Neck screws: work out the length; don't buy standard ones.** Our heel sits on about 23.5–24.5 mm of wood (C2), and the screws sit in recessed ferrules. A screw long enough for a Fender neck plate would run into the fretboard. My arithmetic gives **about 32–35 mm (1-1/4"–1-3/8")**, leaving 12–15 mm of thread in the neck and the tip at least 3 mm short of the fretboard glue line. StewMac's ferrule screw is 38 mm (1-1/2"), sold for thin heels [10], so it may be about 3 mm too long here. Measure the ferrule seat and the heel before buying.
5. **Shielding is cheap and worth doing, but it won't stop P-90 hum.** Shielding only works when it's connected to ground [5][6]. It cuts buzz, but it won't make a single-coil silent [5][6]: the coil itself picks up 60-cycle hum [6]. Plan: copper tape in the control cavity and on the cover, grounded with a wire to the volume pot's back, and kept clear of the jack and every hot lug [5][6]. Use the P-90s' own braided leads through the channels [24] and shielded wire from the volume pot to the jack [7]. A quiet middle position comes from buying a matched pair with the bridge pickup RWRP (reverse-wound, reverse-polarity), not from foil (my judgement, extending Lollar's note on RWRP sets [24]).

Also:
- **Star or chained ground doesn't matter much in a guitar.** Everything ends at the jack sleeve anyway [5][36]. Ground everything to the back of the volume pot.
- **Wire channels:**
  - drill them before finishing [1], in the order C2 found drillable;
  - use 12" (305 mm) aircraft bits, 1/8" and 1/4" (StewMac, US$8.79 and US$11.69) [9];
  - the neck-to-bridge pickup hole needs C2's hidden wire well.
- **A trem that won't return to pitch is almost always friction at the nut**, then string wraps, string trees and the pivot [13][31].
- **StewMac's bridge chart lists "Floyd Rose or Gotoh" at 25" from the nut to the pivots [1].** That row is for locking trems. The 510 follows the "floating tremolo / vintage Strat" row at **25-1/4"** (641.35 mm), which matches template sheet i-2270 and C2. Don't let an agent "correct" the stud line from that chart.
- **Erlewine's books: not read.** I saw product pages only [15][34][35]. StewMac's "Tremolo tips" article cites one technique from the *Guitar Player Repair Guide* (fan-shaped nut slots, page 109) [13]. No set-up number in this report comes from Erlewine.

---

## 2. Findings by topic

### 2.1 Wiring diagram: two P-90s, one volume, one tone, a 3-way

**What the diagrams show.**
- **Bare Knuckle**, "2 P90s, 2 Conductor + Screen – 1 Volume 1 Tone & 3 Way Toggle Switch" [22] [read, rendered from the PDF]:
  - Positions: 1 bridge, 2 bridge and neck in parallel, 3 neck.
  - Each pickup's hot goes to an outer toggle lug; "black & bare" (ground) goes to ground.
  - The toggle's output lug goes to the volume pot's input lug.
  - The volume wiper (middle lug) goes to the jack tip; the volume's third lug is bent onto the pot back.
  - The 0.022 µF capacitor runs from the volume input lug to the tone wiper; the tone pot's outer lug is bent onto its back.
  - A ground wire joins the two pot backs. The bridge ground wire lands on the tone pot back; the jack sleeve goes to ground.
  - The key says ground connections are "usually soldered to rear of volume pot". The parts are 550 kΩ pots, a 0.022 µF capacitor and a Switchcraft toggle.
- **Seymour Duncan**, "2 humbuckers | 1 volume 1 tone | 3 way toggle" [17] [read, rendered]:
  - The same topology, with a 0.047 µF capacitor (humbucker value).
  - The tone pot's outer lug is fed from the volume input; the capacitor runs from the tone wiper to the tone pot back.
  - The bridge ground wire, jack sleeve and pickup grounds land on pot backs.
  - For a P-90, ignore the humbucker's red and white wires: a P-90 has one hot and one ground.
- **StewMac's P-90 page** [7] [read] has two-volume, two-tone diagrams only (the PDF wasn't opened). It does say to use shielded coax for long runs, such as controls to jack, with white for hot and the braid as ground.
- **Lollar** publishes 29 free diagrams [23] [read], but none for two P-90s with one volume and one tone. The nearest are Les Paul Modern and '50s (single-conductor) and the SG.
- **Lollar's lead convention** [24] [read]: on a braided lead, "The insulated center conductor is the hot lead". The braid is ground. Unbraid it from the cut end, or push it back, and expose 1/2–3/4" (13–19 mm) of the inner insulation so the iron doesn't burn the cloth.

**The mini toggle.**
- On-on-on DPDT minis come in two types, and diagrams online often don't say which they show. **Identify yours with a multimeter** before wiring [19] [read].
- StewMac's mini-toggle article says "throws" don't map neatly to positions and refers to a diagram I couldn't read (image only) [8] [read].
- Seymour Duncan: some players report a loud "pop" from these toggles, and it doesn't recommend 3-way minis for pickup selection [18] [snippet; the page timed out twice].
- My derivation (verify with the meter): if, in the middle position, one pole stays on its "up" throw and the other on its "down" throw, then this gives neck / both / bridge with only one jumper:
  - neck hot on pole A's "up" lug;
  - bridge hot on pole B's "down" lug;
  - the two common lugs jumpered to the volume input.
  If your switch moves the other pole first, swap the poles. P2 step 2 maps this.

**Pots and capacitor.**
- StewMac's kit guide says 500 kΩ pots for humbuckers and 250 kΩ for single-coils [2] [read]. P-90s are usually wired with 500 kΩ, as Bare Knuckle (550 kΩ) [22] and our TODO do. Kept as settled.
- The 0.022 µF capacitor matches Bare Knuckle's P-90 sheet [22].

### 2.2 Soldering for a first-timer

- **Iron.**
  - 25–45 W [4] [read]; StewMac's older text says a cheap 40 W pencil "can do the job" [2] [read].
  - Seymour Duncan: "The bare minimum is 40 watts", because a pot back is a big heat sink [20] [read].
  - Premier Guitar and a *Guitarist* tech use about 60 W for pot backs, since a 30 W iron heats the pot longer [30] [snippet].
  - Use a fine or small chisel tip [20]; Lollar uses conical for small parts and chisel for larger surfaces [24].
- **Solder:** 60/40 rosin-core, ".032–.062" (0.8–1.6 mm) [2]. Seymour Duncan agrees on 60/40 rosin-core [20].
- **Tinning:**
  - Tin a new tip: flow solder over it, let it sit "10 seconds or so", wipe on a wet sponge, and repeat [2].
  - Give each wire and lug a thin pre-coat, not a glob [2].
- **The joint:**
  - Heat the joint first, then feed in solder [2].
  - Lollar: heat the part, not the solder, "about 3–4 second on most surfaces" with a hot iron; use little solder; aim for a "clear, shiny silver joint" [24].
  - Don't blow on a joint to cool it [2].
  - Don't strip too much insulation, or bare wire can touch ground [2].
- **Pot backs:** scuff them with fine sandpaper or a wire brush, then tin the spot [21] [snippet]. Keep contact short: overheating a pot can damage its resistive track [30] [snippet].
- **Practise first:** StewMac recommends practising on scraps of wire before working on the guitar [2].
- **Safety:**
  - irons can reach 800 °F (427 °C) and fumes are toxic, so ventilate [24];
  - wear eye protection [20];
  - use a stand [2].
- **Tools:**
  - helping hands, electronics tweezers and narrow needle-nose pliers;
  - a solder sucker and desoldering braid [20];
  - wire strippers [4].

### 2.3 Grounding: star or chained

- StewMac: ground is a "common reference point". Every pot back, the bridge ground, pickup grounds, switch grounds and shielding need a solid, low-resistance path to the **output jack sleeve** [5] [read]. It prescribes no star or chain layout.
- Sweetwater argues a guitar is already a star ground, because there's only one ground point, the cable. Fralin prefers a true star and warns that jumpers between pots can make a loop. It also notes that some engineers say a star makes no difference [36] [snippet].
- **Practical choice** (my judgement): run everything to the back of the volume pot, as Bare Knuckle's key suggests [22]. That is:
  - the neck and bridge braids;
  - the claw wire;
  - the shielding wire;
  - the jack sleeve (through the shielded cable's braid);
  - a jumper from the tone pot back.
  The two pots sit 47 mm apart, so a loop between them is a non-issue either way.
- **The bridge (string) ground:**
  - Most passive guitars ground the bridge and strings. "If the noise gets quieter when you touch the strings, the bridge ground is usually doing its job" [5].
  - On our trem, the wire is soldered to the spring claw (StewMac template sheet i-2270, via C2). It runs through C2's ground channel, from the control cavity to the spring cavity, with a 1/8" (3.2 mm) bit.

### 2.4 Shielding, and whether it's worth it with P-90s

- **Copper foil.** You can solder the ground wire straight to it. Overlap the pieces to keep continuity. If the volume pot's housing contacts the foil, no jumper is needed [2][5] [read].
- **Shielding paint** suits tight cavities, pickup routes and drilled holes, but it still needs a ground connection, for example a brass lug screwed to the cavity wall and wired to the pot back [2][5].
- **Method** [6] [read]:
  - Clean out the dust.
  - Cut the foil oversize, lap it up the walls and overlap the pieces.
  - Leave a lip over the top edge, so the shielded cover makes contact when screwed down.
  - Smooth it down with a knife handle or an old card.
  - Check continuity as you go.
- **Wire channels** can't be foiled. Wrap the leads or use shielded wire so the shield is continuous between cavities [6]. Our P-90s' braided leads do this already [24].
- **The jack:** StewMac skips shielding tight jack cavities because "it's too easy for the jack to short out against the shielding" [6]. Keep foil away from hot lugs [5].
- **Is it worth it?** StewMac: shielding reduces interference but "won't make every guitar silent" [5], and the coil itself picks up 60-cycle hum [6]. Sound On Sound: conventional single-coils hum near a mains transformer whatever you do [45] [snippet]. So:
  - shielding the cavity removes electrostatic buzz from the wiring and pots;
  - it does nothing for a P-90's own hum.
  It costs about US$15–30 in tape (my estimate), so do the control cavity and the cover. Foiling the pickup routes is optional.
- **Rebate allowance:** copper tape is about 0.065–0.075 mm thick (C2 §2.4), so it changes nothing in the model.

### 2.5 Testing with a multimeter

- **The meter** [28] [read, John LeVan, *Premier Guitar* "Guitar Shop 101"]:
  - **Ohms:** pickup direct-current resistance (DCR), red probe on hot, black on ground. Single-coils read about 6 kΩ (vintage) to 16 kΩ (high output). Compare with the maker's figure; much lower suggests a fault.
  - **Continuity** (the speaker icon): map a switch by probing a common lug and each outer lug in each position.
- **Ground continuity checks** [5] [read]:
  - unplug from the amp;
  - check volume pot back to jack sleeve, bridge or strings to jack sleeve, pot back to pot back, switch to ground, and shielding to ground;
  - check hot to ground too, to catch shorts.
  No ohm thresholds are given.
- **Measure at the output jack** to read the whole circuit [47] [snippet]. Expected readings, with the volume full up (my arithmetic):
  - **one pickup selected:** its own DCR, about 2% low, because the 500 kΩ volume pot sits across it;
  - **middle position:** about half of one pickup, since the two are in parallel;
  - **volume at zero:** near 0 Ω;
  - **the tone pot** doesn't change the reading, because the capacitor blocks direct current.
- **The tap test:** with the amp on at low volume, tap each pickup's poles with a steel screwdriver in each switch position (common practice).

### 2.6 Hand-drilled wire channels

- **What C2 found drillable** (C2 §2.4):
  - neck pickup to bridge pickup only with a hidden **wire well** in the bridge route (a 1/4" bit at 14.4–16.0°);
  - bridge pickup to the control cavity, 1/4" at 16.5–24.9°;
  - control cavity to spring cavity, the ground, 1/8" at about 9°, drilled from inside the control cavity;
  - the side jack as its own 12 mm bore at 45°, with a spot face;
  - drill the bridge-to-cavity hole before the pots go in.
- **StewMac's aircraft bits** [9] [read]: 12" (305 mm), high-speed steel, 1/8" (US$8.79) and 1/4" (US$11.69). The length keeps the chuck clear of the body and lets you drill a long, shallow hole without breaking out of the back. StewMac uses the 1/8" for claw screw holes and string ground holes.
- **Technique**, from forum builders [37] [snippet; anecdote, no professional page found]:
  - start the bit steep for a few millimetres to get a purchase, then lower to the drilling angle;
  - drill toward the bigger target;
  - protect the body where the shank rests on the route edge;
  - the common failure is too shallow an angle, breaking out through the back.
  On a carved top with no pickguard, a breakout through the top shows. That's why C2 checks the minimum angle.
- **When:** before finishing [1], and before fitting pots.

### 2.7 Assembly details

- **Neck** [1] [read]:
  - The neck should "drop in or be a little snug".
  - Centre it with a small clamp and thin wooden shims.
  - Body holes are 3/16" (4.8 mm), slightly countersunk on the back, drilled with a drill press or a wooden guide block.
  - Neck holes are a 1/8" (3.2 mm) bit for most neck bolts. Push a bolt through the body, measure how far it reaches into the pocket, and tape the bit to that depth. Drill dense maple in steps, clearing the chips.
  - B3 uses 3.6 mm in roasted maple.
  - The body hole must be bigger than the neck hole; otherwise the screw tightens against the body before it seats in the neck [29] [read].
- **Ferrule screws:** StewMac's are 11/64" (4.2 mm) × 1-1/2" (38 mm) oval-head, for ferrules or "thinner than normal" heels [10] [read]. The rule of thumb: neck thickness minus the recess plus the insert length; measure with the ferrule in place [snippet].
- **Bridge** [1] [read]:
  - the block must not touch the sides of the through-route, or it won't stay in tune;
  - claw holes take a 7/64" extension bit, 12" long;
  - the post (stud) holes are "the most critical area";
  - three springs feel smooth, and five give a heavier feel.
- **Bridge location chart** [1] [read]:
  - "Floating Tremolo" and "Traditional Strat Tremolo": 25-1/4" ± 1/16" from the nut to the pivot screws;
  - "Floyd Rose or Gotoh": 25" ± 1/16".
  The 510 is a Wilkinson/Gotoh-type two-point, which template i-2270 names, so 25-1/4" (641.35 mm) applies (C2 §2.1).
- **Stud inserts:**
  - No StewMac page found. Forum builders and Allparts: press them in with a drill press used as an arbor press or a press tool, never with a hammer on a finished body [38] [snippet].
  - Protect the finish with a pad; lightly countersink the hole tops before finishing so the finish doesn't chip [38] [snippet].
  - C2 has the insert holes CNC-drilled 9.5–9.8 mm, 24 mm deep, and masked for finish.
- **Gotoh 510TS stud lock** [25] [read]:
  1. Put the 1.5 mm hex key in the centre of the stud and turn it slightly so the lock screw is loose.
  2. Set the height with a 2.5 mm hex key in the stud head.
  3. Tighten the 1.5 mm lock screw until it touches the bottom of the anchor (insert), then firmly.
  4. Caution: loosen the strings before adjusting stud height, or the plate wears where it presses on the stud.
- **Gotoh arm lock** [25] [read]:
  1. Loosen the torque screw slightly with the hex key.
  2. Insert the arm until it meets the centre guide screw, and turn it clockwise to the height you want.
  3. Tighten the torque screw to set the arm's stiffness.
  4. Don't adjust this screw "unnecessarily or frequently".
- **Tuners** [1] [read]:
  - enclosed-gear tuners need 3/8" (9.5 mm) holes; most locking tuners 10 mm (B3);
  - press in bushings with the peghead supported;
  - align with a straightedge, then centre-punch;
  - drill screw pilots with tape on the bit as a depth stop, two-step for smooth-shank screws;
  - tighten hex bushings with a 10 mm wrench.
  Gotoh locking tuners: pull the string taut, wind with the knob, and **no more than one full turn** on the post; the post locks itself [39] [snippet, Gotoh sheet hosted by Sadowsky].
- **Strap buttons** [1] [read]: the screw axis should be perpendicular to the strap. The S-Lock sizes are in C2 and HW: M screw 4.0 × 22 mm, 3.0 mm pilot, 24 mm deep, flat spot face Ø13–14 mm.
- **Pickups:**
  - Lollar: "very important to use the supplied installation hardware"; soapbars mount with wood screws through the cover [24].
  - Springs, foam or tubing under the pickup set the height. Common practice; C2 found no page naming the material.
  - Route depths: bridge 19 mm, neck about 21 mm from the datum (C2).
- **General drilling** [1] [read]:
  - centre-punch everything;
  - tape depth stops;
  - use a backer board for through-holes;
  - use a 1/16"–1/2" bit index;
  - no spade bits;
  - on finished parts, start the hole with the drill in reverse.

### 2.8 Set-up numbers and order

| Step | Target | Tools | Source |
|---|---|---|---|
| Block the trem | wedge about 25 × 50 mm (1 × 2"), tapering 6.4 → 12.7 mm (1/4 → 1/2"), for a 2.4 mm (3/32") rear gap; springs go in last | wooden wedge | [3] read |
| Relief | 0.10–0.30 mm (.004–.012") at fret 7 or 9, capo at fret 1, string at pitch, guitar in playing position; some necks play well at 0 | straightedge, feeler gauges, capo, rod wrench | [3] read |
| Relief (Fender) | 0.25 mm (.010") for 9.5–12" radius; 0.30 (.012) for 7.25"; capo at fret 1, low E held at the last fret, gap at fret 8 | same | [32] snippet |
| Action at fret 12 | high E 1.2–1.6 mm (3/64–4/64"); low E 1.2–2.0 mm (3/64–5/64"); middle saddles follow the fretboard radius | 6" (150 mm) rule or action gauge, radius gauges, saddle hex key | [3] read |
| Action (Fender, fret 17) | 1.6 mm (4/64") both sides for 9.5–12" | same | [32] snippet; C3 |
| Nut clearance over fret 1 | plain .007–.012" (0.18–0.30 mm); wound .013–.020" (0.33–0.51 mm); start high, file down | feeler gauges, nut files | [3] read |
| Pickup height, P-90 | 2.4 mm (3/32") bass, 1.6 mm (1/16") treble, string held at the highest fret, string bottom to pole top | 6" rule | [7] read; Seymour Duncan 3/32" start, C2 [8] |
| Pickup height, cautions | too close gives wolf tones and string pull, worst at the neck pickup; set in playing position, neck pickup first | — | [14] read |
| Springs | 3 springs (5 for a heavier feel); tighten the claw until the wedge drops out | screwdriver | [3] read |
| Float | StewMac 2.4 mm (3/32"); Fender 3.2 mm (1/8"); *Premier Guitar* about 3/32" for vintage and two-post trems; plate tilting back, travel both ways | rule | [3]; [32][46] snippet |
| Intonation | in playing position, tuned; 12th-fret harmonic against the fretted 12th; fretted sharp → saddle back, flat → saddle forward; keep the trem's plane constant | strobe or good digital tuner | [3] read; [27] read |
| Recheck intonation | after changing gauge, spring tension, bridge height or tuning, and after a new guitar settles | — | [3] read |

- **Order** (StewMac [3] [read]):
  1. String up with your gauge and block the trem.
  2. Capo at fret 1.
  3. Relief.
  4. Saddle height at fret 12 (E strings first, then radius the rest).
  5. Remove the capo.
  6. Nut.
  7. Pickups.
  8. Play and check for buzzes.
  9. Springs and claw.
  10. Intonation.
- LeVan's Strat order (*Premier Guitar*, a repair tech) [27] [read] is the same, plus:
  - the bridge posts are set to allow trem movement while leaving room for saddle adjustment;
  - the claw screws are turned equally (loosen for more float, tighten to pull the plate down), retuning after each change;
  - the truss rod goes 1/8–1/4 turn at a time.
- MusicRadar: set intonation before final balancing, because changing it later upsets the balance [46] [snippet].
- **Floating or decked.**
  - Floating gives travel both ways but is the least stable; decked trades range for stability [46] [snippet].
  - Haze: for a semi-floater, slacken the springs until the back sits slightly up; for a full floater, the plate parallel to the top [13]. Floaters usually run 3 springs, some 2 [13].
  - The test: slacken the springs and bend the B string hard; if the bridge pulls forward, there isn't enough spring [13] [read].
  - This is Josh's choice (Open question 1).
- **Knife edges:**
  - Haze lubricates the nut, string trees, saddle contact points and Strat knife edges sparingly [31] [read].
  - MusicRadar: check two-point knife edges for wear [46] [snippet].
  - The Gotoh's studs carry the knife edges; never adjust them under tension [25].
- **Stretching strings:**
  - D'Addario: tune to pitch, then gently stretch each string; don't overdo it [40] [snippet].
  - PRS: stretch at pitch, pulling gently away from the body with four fingers [40] [snippet].
  - With locking tuners, no extra wraps [40] [snippet].

### 2.9 Return to pitch and tuning stability

- StewMac "Tremolo tips" (2008) [13] [read]:
  - cut nut slots a few thousandths over the string, round the bottoms, and angle the side walls away;
  - Erlewine fans the slots toward the tuners (*Guitar Player Repair Guide*, page 109);
  - polish from 1000 grit, then lubricate;
  - avoid bulging wraps on the posts;
  - keep string trees smooth;
  - staggered-height locking tuners pull each string over the nut at the right angle without trees;
  - on a floating trem, leave the nut slightly tall so strings stay in their slots under heavy bar use.
- Haze (Gerry Hayes, a professional repairer) [31] [read]: start with the nut and string trees; polish slots with 1000 grit or finer wrapped round a string; try removing the trees; round sharp saddle corners; lubricate sparingly.
- Locking tuners remove slack at the post but don't fix a sticky nut [40] [snippet].

### 2.10 Stripped and misdrilled holes

- **StewMac Screw Rescue Kit** [11] [read]:
  - enlarge the hole with a 3/16" (4.8 mm) bit and glue in a 3/16" plug cut with a plug cutter;
  - water-based glue (Titebond, hide) swells plug and hole; super glue works but may leave a line;
  - level with a chisel once the glue has set (levelling while damp leaves a slight dip), then re-drill.
- Erlewine (StewMac video): a dowel is weaker than the neck wood, so drill a slightly bigger hole [12] [snippet].
- StewMac quick fix for nearly stripped holes: thin super glue, then medium, about 20 minutes to dry [12] [snippet].
- Polyvinyl acetate (PVA) wood glue such as Titebond: clamp about 30–60 minutes, full cure 24 hours. Third-party figures; the official page wasn't found [41] [snippet].

### 2.11 Books, PDFs and videos

- **Dan Erlewine, *How to Make Your Electric Guitar Play Great!*, 2nd ed. (2012).** StewMac #5198, US$21.79, 134 pages, currently unavailable. Contents in brief: evaluating a guitar, tools (pop-out radius gauges included), troubleshooting the set-up, personalising action and intonation, pros' set-up specs, wiring and pickup replacement [15] [read, product page only]. **Not read.**
- **Dan Erlewine, *The Guitar Player Repair Guide*, 3rd ed.** Backbeat / Hal Leonard, US$34.99, ISBN 9780879309213, on back order. Electric and acoustic set-up, electronics with wiring diagrams, and players' set-up specs [34] [read, product page only]. StewMac lists it under reference materials for kit builders [4]. **Not read**, beyond the one technique StewMac's article cites [13].

---

## 3. Playbook text, ready to paste

**Where it goes.** A new playbook for the hand-build stage (suggested name `playbooks/build-assembly-setup.md`, or wherever E2's folder tree puts it), sections 1–8 below. Small edits to `fusion-guitar-bodies-necks.md` are in 3.9. Every procedure ends by logging to `runs/<run>/TODO.md`, so the next session can answer "what's next?" from the checklist.

### 3.1 (P1) The first-build checklist, body off the CNC to first strum

*Playbook section 1. Use it when Josh asks "what's next?" after the cut: find the first unchecked box in TODO.md's copy of this list, say what it needs (tools, parts, time), and walk him through the matching procedure. Markers: **[E4]** neck build, **[E5]** finishing, **[WAIT]** waiting time.*

**Phase A: bare wood, before any finish**
1. **Inspect the body against the model.** With calipers and a depth gauge, check:
   - pocket width, depth and floor flatness;
   - insert holes (diameter, depth, 56.0 mm apart);
   - P-90 route depths (bridge about 19, neck about 21 mm from the datum);
   - the wire well;
   - control cavity depth and the wood left over each pot and the toggle (toggle relief 3.2 mm);
   - rebate depth;
   - the spring cavity.
   Log every measurement. [C2 §2.5]
2. **Dry-fit the hardware loose:** bridge on its studs, pickups in their routes, pots and toggle in their holes, cover on its rebate. Fix tight fits now by hand.
3. **[E4] Build the neck to the point where it fits the pocket:** fretboard glued, frets in, tuner holes drilled, truss rod fitted, nut roughed in.
   - **[WAIT]** fretboard glue: about 24 h before stressing it (PVA wood glue) [41]; follow E4.
   - The neck needn't be finished. StewMac says to drill all holes before finishing [1].
4. **Hand-drill the body holes** (P3, P4):
   - wire channels (neck pickup → bridge pickup through the well; bridge pickup → control cavity; control cavity → spring cavity for ground);
   - the jack bore and spot face;
   - claw screw pilots;
   - strap button pilots and spot faces;
   - pickup screw pilots;
   - cover screw pilots.
5. **Fit the neck and drill its pilots** (P5). Check alignment with a string line.
6. **Mock-up with strings** (P6): bridge on its studs, neck bolted, outer E strings at pitch, trem blocked. Measure the 12th-fret action with the saddles at mid-travel.
   - **This is the stack-up gate.** If the action can't reach 1.2–2.0 mm inside the saddles' range, fix the pocket now, while it's bare wood (C2 §2.2).
7. **Take everything apart.** Bag and label the screws by location.

**Phase B: finishing**
8. **[E5] Prepare and finish the body and the neck.** Mask per C2: the pocket, insert holes, rebates, control holes and the jack spot face.
9. **[WAIT] Finish cure:** E5's time for the chosen finish. Don't press inserts, clamp the neck or screw on hardware until it's cured (my judgement: soft finish chips and dents).

**Phase C: assembly after the finish**
10. Clear finish from the holes: ream by hand, starting the drill in reverse [1]. Lightly countersink any hole edge that might chip.
11. **Stud inserts:** already pressed in Phase A (P6 step 1). Unplug and unmask the threads. If E5 chose to fit them after finishing, press them now (P7 steps 1–3).
12. **Shield the control cavity and cover** (P2, step 9).
13. **Strap buttons** (P8, step 3).
14. **Spring claw** with its ground wire soldered on, wire fed to the control cavity (P7, step 4). Springs stay off for now.
15. **[E4] Tuners and nut** on the finished neck (P8, step 2).
16. **Bolt on the neck** (P5, steps 6–9).
17. **Wire the electronics** (P2) and **test them with the meter** (P2, step 11) before any strings go on.
18. **Pickups** into their routes on springs or foam (P8, step 4). **Jack** into its bore (P8, step 5).
19. **Bridge** on its studs, set roughly with the strings off, then locked (P7, steps 5–7).
20. **String up and set up** (P9 in full).
21. **Covers on** (P8, step 6). **First strum.**
22. **[WAIT] 1–2 days later:** recheck tuning, relief, action and intonation. Strings settle and the neck moves under tension (my judgement; StewMac says to recheck intonation once a new guitar settles [3]).

### 3.2 (P2) Wire the controls: two P-90s, one volume, one tone, a 3-way mini toggle

*Playbook section 2. When Josh asks to wire the guitar or "how do I wire it", walk him through these steps.*

1. **Gather:**
   - 500 kΩ audio CTS pots (2);
   - 0.022 µF capacitor;
   - on-on-on DPDT (double-pole double-throw) mini toggle;
   - barrel jack;
   - 22 AWG (American wire gauge) hook-up wire, about 1 m (my judgement);
   - shielded wire for the volume-to-jack run [7];
   - 60/40 rosin-core solder, 0.8–1.6 mm (.032–.062") [2];
   - a 40–60 W iron [20][30].
   Read the wiring sheets [22] and [17] side by side with this list.
2. **Map the mini toggle with the meter** before wiring it [19]:
   - Set continuity mode.
   - The six lugs sit in two columns (poles) of three; the middle row is the commons.
   - For each lever position, write down which outer lug each common connects to.
   - Find the position where the two commons sit on *opposite* rows: that's the middle. Note which pole changes first as the lever moves.
   - Choose the wiring that gives neck / both / bridge:
     - neck hot on the lug pole A touches in "up" and "middle";
     - bridge hot on the lug pole B touches in "middle" and "down";
     - jumper the two commons together.
     (My derivation; step 11 verifies it.)
   - Decide with Josh which lever direction means "neck" (Open question 3).
3. **Check each pot** [28]:
   - Hold the pot from the back, lugs up: lug 1 on the left, 2 in the middle, 3 on the right.
   - Turn the shaft fully clockwise, as seen from the front.
   - The meter should read near 0 Ω between lugs 2 and 3, and about 500 kΩ between lugs 1 and 2.
   - If it's the other way round, swap the roles of lugs 1 and 3 below.
4. **Prepare to solder** [2][20][21][24]:
   - Tin the iron's tip.
   - Scuff a spot on each pot back with fine sandpaper and tin it.
   - Twist and tin each wire end, stripping only what the lug needs.
   - Ventilate and wear eye protection.
   - Practise on scrap wire first if Josh has never soldered [2].
5. **Pre-wire on a template** (my judgement): a piece of card with holes at the pot and toggle positions from the design. The cavity is cramped and the pots mount from inside it.
6. **Volume pot** [22][17]:
   - Lug 3 = input, from the toggle's jumpered commons.
   - Lug 2 (wiper) = output, to the jack tip by shielded wire; the shield's braid goes from the volume pot back to the jack sleeve.
   - Lug 1 bent onto the pot back and soldered (ground).
7. **Tone pot** [17]:
   - Lug 1 ← a wire from volume lug 3.
   - Lug 2 (wiper) → 0.022 µF capacitor → tone pot back.
   - Lug 3 unused.
   - A ground wire from the tone pot back to the volume pot back.
   - Check: fully clockwise gives full treble (about 500 kΩ between lugs 1 and 2).
   - Bare Knuckle's layout (capacitor from the volume input to the tone wiper, tone lug 3 grounded) is electrically the same [22].
8. **Grounds:** solder these to the volume pot back, each with a short, clean joint [22][5]:
   - neck braid and bridge braid;
   - claw wire;
   - shielding wire;
   - tone pot jumper;
   - the jack cable's braid.
   Pickup leads: Lollar's convention, centre conductor hot, braid ground. Push the braid back rather than unbraiding it if the cloth insulation scorches [24]. Don't cut the pickup leads short until you're sure you'll keep the pickups [24].
9. **Shield** (before final mounting) [2][5][6]:
   - Copper tape on the cavity floor and walls, overlapped, with a lip over the cover ledge.
   - Tape inside the cover, so it touches the lip when screwed down.
   - Solder a short wire from the foil to the volume pot back, or rely on firm pot-to-foil contact and check it.
   - Keep foil 3 mm or more back from the jack bore and from any hot lug (my judgement on the distance; StewMac's warning [5][6]).
   - Paint is optional for the pickup routes; it needs its own ground.
10. **Mount the parts:**
    - pots through their 10 mm holes, inner nut and washer set so the bushing stands proud by the knob's needs;
    - toggle through its relief;
    - harness into the cavity;
    - pickup leads through the channels;
    - claw wire through the ground channel;
    - jack cable to the jack.
    Solder the pickup hots to the toggle last.
11. **Test before stringing** (plug a cable into the jack and probe its plug, or probe the jack lugs) [5][28]:
    - **Shorts:** in the neck and bridge positions with the volume full up, hot to ground must **not** read 0 Ω.
    - **Neck position:** the neck pickup's DCR (direct-current resistance) minus about 2% (my arithmetic).
    - **Bridge position:** the bridge pickup's DCR minus about 2%.
    - **Middle position:** about half of one pickup.
    - **Volume at zero:** near 0 Ω.
    - **Tone:** no change in any reading.
    - **Continuity, about 0 Ω:** volume back → jack sleeve; tone back → jack sleeve; claw and strings → jack sleeve; foil → jack sleeve.
    - **Tap test:** amp on and quiet; tap each pickup's poles with a steel screwdriver in each position. Every pickup should sound where it should and nowhere else.
12. **Log** the measured DCRs and the toggle mapping in TODO.md.

### 3.3 (P3) Drill the wire channels by hand

*Playbook section 3. Do this in Phase A, bare wood, before the pots go in [1], C2 §2.4.*

1. **Mark each channel on the body's surface:** a pencil line from its entry point to its target, projected from the model (C2's channel lines in the "Checks" component). Note each channel's planned angle.
2. **Tools:**
   - StewMac 12" (305 mm) aircraft bits, 1/4" (6.35 mm) for pickup leads and 1/8" (3.2 mm) for the ground [9];
   - a variable-speed drill;
   - masking tape;
   - leather or thick tape to pad the route edge where the shank rests (my judgement, from [37]).
3. **Drill in this order** (C2's windows):
   - a. **Bridge pickup → control cavity:** 1/4", 16.5–24.9°, from the treble-rear corner of the bridge route toward the cavity's bass-front corner.
   - b. **Neck pickup → bridge pickup wire well:** 1/4", 14.4–16.0°, a narrow window, so take it slowly.
   - c. **Ground, control cavity → spring cavity:** 1/8", about 9°, from inside the control cavity.
4. **Technique** [37, anecdote]:
   - Start the tip in the wall at a steeper angle for 2–3 mm, so it bites without skating.
   - Then lower the drill to the marked angle and sight along the surface line.
   - Run the drill fast and feed slowly.
   - Back out every 10–15 mm to clear chips.
   - Never lever the bit.
5. **Check:** push a stiff wire or the bit's own shank through, and look for daylight at the target. Look for any bulge or crack on the top and back. On a carved top with no pickguard, a breakout shows; if it happens, stop and plan a plug before E5 (P10, row "breakout").
6. **Side jack:**
   - 12 mm (or the jack's measured) bore at 45° into the cavity;
   - a Ø18–19 mm spot face square to the bore with a Forstner bit (C2 §2.5);
   - a guide block cut at 45° keeps the bore true (my judgement).
7. **Log** each channel's actual angle and any problem.

### 3.4 (P4) Small holes: claw, strap buttons, pickup and cover screws

*Playbook section 4, Phase A.*

1. **Centre-punch every hole.** Tape a depth stop on every bit. Drill square to the surface [1].
2. **Claw screws:** 7/64" (2.8 mm) pilots with the 12" bit, through the spring cavity's front wall, 11.1 mm (7/16") from the back [C2, i-2270].
3. **Strap buttons** (S-Lock, M screw):
   - 3.0 mm pilot, 24 mm deep;
   - Ø13–14 mm flat spot face first, so the button sits square;
   - the screw axis perpendicular to the strap's pull [1]; C2 and HW.
   Upper button position: Josh's call (C2 open question).
4. **Pickup screws:**
   - pilot = the screw's root diameter (C2, [1]);
   - depth = the screw's reach plus 2 mm;
   - use the screws the pickup maker supplies [24].
5. **Cover screws:** 1.6–2.0 mm pilots, 10–12 mm deep in the ledge (C2).
6. **Log.**

### 3.5 (P5) Fit the neck: pilots through the body, screws and ferrules

*Playbook section 5. Steps 1–5 happen in Phase A on bare wood; steps 6–9 after finishing.*

1. **Fit:** the heel should drop into the pocket or be a little snug [1]. The pocket is masked for finish (C2), so this fit is the final fit.
2. **Align:**
   - Clamp the neck in the pocket, centred with a small clamp and thin wooden shims [1].
   - Run a string line, or the two E strings, from the nut to the saddles. Both E strings should sit the same distance inside the fretboard edges at fret 22, within about 0.5 mm (my judgement).
3. **Body holes and ferrule seats:**
   - Check the CNC's 4.8 mm (3/16") clearance holes; the screw should pass with finger pressure and never thread into the body [29].
   - Cut the ferrule counterbores to the ferrule's measured diameter and seat depth, if the CNC didn't.
4. **Neck pilots** [1][B3]:
   - Push a screw through a body hole and measure how far it reaches into the pocket. That plus the planned thread engagement is the pilot depth; tape the bit.
   - Bit: 3.6 mm in roasted maple (B3); StewMac uses 1/8" (3.2 mm) for most neck bolts [1].
   - With the neck still clamped, either drill straight through the body hole, or spot the heel through each hole with a 4.8 mm bit, remove the neck, and drill square on a drill press (my judgement: the 3.6 mm bit can wander inside a 4.8 mm hole).
   - Drill in steps and clear chips [1].
5. **Screw length** (my arithmetic, from C2 and B3 numbers):
   - Screw length = (wood under the pocket floor, about 23.5–24.5 mm) − (ferrule seat depth, measured, about 3–4 mm) + engagement of 12–15 mm.
   - The tip must stop at least 3 mm short of the fretboard glue line: heel maple is about heel_thk 25 − fretboard 5.95 ≈ 19 mm.
   - That gives about **32–35 mm (1-1/4"–1-3/8")**.
   - Check with a screw and ferrule in place before buying four. StewMac's ferrule screw is 38 mm [10].
   - Also run C2's interference check against the truss-rod body (B3 §2.4).
6. **After finish:**
   - Rub wax on the screw threads (common practice).
   - Fit the ferrules.
   - Seat the neck, clamped against its alignment.
   - Drive the screws in a cross pattern until snug. Don't force them.
7. **Recheck alignment** with the string line (step 2).
8. **Checks:** no gap at the heel; the neck doesn't shift when pushed sideways; the screws turn smoothly to the end (a sudden stiff point means the screw is threading into the body, so open the body hole).
9. **Log** the screw length used and the alignment readings.

### 3.6 (P6) The bare-wood mock-up: the stack-up gate

*Playbook section 6. Phase A, before E5. This is the last cheap chance to fix string height.*

1. Bolt the neck on. **Press the stud inserts in now** (P7 steps 2–3), because the mock-up needs them and a press-fit insert can't be pulled out cleanly. Leave them in for E5, with the threads plugged and masked; one builder in [38] does the same. This differs from C2's "press in after finishing": settle it with E5 (Open questions, E5 item 4). Put the bridge on its studs and block the trem at a 2.4 mm (3/32") rear gap with a wedge [3].
2. Fit the nut. Fit two tuners, or clamp the strings. Bring the low and high E to pitch.
3. With the saddles at mid-travel, measure the action at fret 12 [3].
4. **Pass:**
   - action 1.2–2.0 mm is reachable with the saddles and the 510's studs still inside their ranges;
   - the strings sit 1.6–2.4 mm over each P-90's poles at their planned spring height [7].
5. **Fail, strings too high** (saddles at the bottom of their travel and the action still over target): the neck sits too low against the bridge, or the pitch is too much. The pocket is too shallow. **Fix now**: re-route the pocket floor deeper with a router and template, a C2 option (C2 §2.2).
6. **Fail, strings too low** (studs and saddles near the top of their travel): the pocket is too deep. Fix with a full-length veneer shim under the heel. A shim at one end changes the angle (C2 §2.2).
7. Log the numbers. Take it all apart for E5.

### 3.7 (P7) Fit the Gotoh 510TS-FE1: inserts, claw, springs, studs

*Playbook section 7. Steps 2–3 happen in Phase A for the mock-up (P6 step 1), unless E5 decides otherwise. Steps 4–8 come after the finish has cured.*

1. **If the inserts go in after finishing:** clean the finish out of the holes and lightly countersink the edges first [38].
2. **Press each insert square:**
   - Use a drill press as a press (motor off, quill lowered by hand) or a clamp, with a flat block on the insert and a soft pad under the body.
   - **Never hammer** on a finished body [38].
   - Stop flush with the plate seat (C2: 24 mm hole, 22.5 mm insert).
3. **Check:** both inserts are vertical (a stud threaded in stands square) and 56.0 mm apart.
4. **Spring claw:**
   - Solder the ground wire to the claw (i-2270, via C2) and feed it through the ground channel to the control cavity.
   - Screw the claw in by hand to a starting depth with about 10 mm of each screw showing (my judgement).
   - Springs stay off until set-up [3].
5. **Studs** [25]:
   - Loosen each stud's lock screw slightly with a 1.5 mm hex key.
   - Thread the stud into its insert.
   - Set its height with a 2.5 mm hex key so the plate's front edge just clears the top (my judgement).
   - Tighten the 1.5 mm lock screw until it touches the bottom of the insert, then firmly.
   - **Strings must be slack** whenever stud height changes [25].
6. **Seat the bridge:** knife edges in the stud notches; block through its route.
   - **Check:** rock the bridge through a full dive and pull. The block must not touch the route walls [1], and the arm socket must clear its notch.
7. **Arm** [25]:
   - Loosen the torque screw slightly.
   - Push the arm in to the guide screw and turn it clockwise to the height you want.
   - Tighten the torque screw for the arm stiffness you want.
   - Leave that screw alone afterwards.
8. **Log** the stud heights (count the turns or measure) for set-up.

### 3.8 (P8) Tuners, strap buttons, pickups, jack and covers

*Playbook section 8.*

1. **Order** after finishing: inserts and claw (P7) → strap buttons → neck and tuners → electronics (P2) → pickups → jack → bridge → set-up (P9) → covers.
2. **Tuners [E4 neck]** [1]:
   - Press in the bushings with the headstock supported.
   - Align the tuners with a straightedge, centre-punch, and drill pilots with a tape depth stop.
   - Tighten the hex bushings with a 10 mm wrench.
   - **Locking (Gotoh):** pull the string taut through the post, wind with the knob, no more than one turn on the post; the lock engages itself [39].
   - **Non-locking:** keep wraps few and neat, so they don't bulge and slip [13].
3. **Strap buttons:** wax the screw and drive it in until the button seats on its spot face. Don't over-tighten in alder (my judgement).
4. **Pickups:**
   - Springs (or foam) under each soapbar, with the supplied screws through the cover ears [24].
   - Start at 2.4 mm (3/32") bass and 1.6 mm (1/16") treble under the strings at the last fret, neck pickup a little lower [7][14].
   - **Check:** the cover sits level and its rim stays below the carved top (C2 §2.3).
5. **Jack** (barrel type, C2):
   - Solder it first, with the shielded cable's core to the tip and the braid to the sleeve.
   - Feed it through the 45° bore and tighten the outer nut onto the spot face while holding the jack body, so the wires don't twist.
   - **Check:** a plug clicks in firmly and the jack doesn't turn.
6. **Covers** go on last, after the meter tests and the spring balance:
   - Control cover: foil side in, touching the cavity foil's lip [6].
   - Trem cover: optional until set-up is final.
   - Cover screws in 1.6–2.0 mm pilots (C2).
7. **Log.**

### 3.9 (P9) Set it up

*Playbook section 9. Use it when Josh says "set it up" or "it plays badly". Tools are listed per step. Work in the playing position [3][14]. Fender's figures are from search excerpts only [32].*

1. **String up and block.**
   - Fit the chosen gauge (Open question 2) and tune to pitch.
   - Wedge the trem at a 2.4 mm (3/32") rear gap for a floater. For a decked set-up, let the plate rest on the body [3].
   - *Tools:* wedge, tuner.
2. **Capo at fret 1** [3][27].
3. **Relief:**
   - Hold the low E at the last fret and measure the gap at fret 7–9 with feeler gauges [3][32].
   - Target 0.10–0.30 mm (.004–.012") [3]; start at 0.25 mm (.010"), Fender's figure for a 9.5–12" radius [32].
   - Turn the rod 1/8–1/4 turn at a time [27], retune, recheck. The rod's direction depends on E4's rod; with a single-action rod, clockwise reduces relief [27].
   - *Tools:* feeler gauges, straightedge, capo, rod key.
4. **Action at fret 12:**
   - High E 1.2–1.6 mm (3/64–4/64"); low E 1.2–2.0 mm (3/64–5/64") [3].
   - Use the studs for overall height (strings slack, then lock again) and the saddles for each string [25][27].
   - Radius the middle saddles to the fretboard with understring radius gauges [3].
   - *Tools:* 6" (150 mm) rule or action gauge, radius gauges, saddle hex key, 1.5 / 2.5 mm hex keys.
5. **Remove the capo. Nut:**
   - Clearance over fret 1: plain strings 0.18–0.30 mm (.007–.012"); wound 0.33–0.51 mm (.013–.020") [3].
   - File high slots down gradually [3]. Shape and lubricate them for the trem [13].
   - *Tools:* feeler gauges, nut files [E4 owns cutting the nut].
6. **Pickups:**
   - P-90s at 2.4 mm (3/32") bass and 1.6 mm (1/16") treble [7], string held at the last fret, string bottom to pole top.
   - Neck pickup first; lower it if you hear wolf tones or string pull [14]. Balance the two pickups' volumes by ear [14].
   - *Tools:* 6" rule, screwdriver.
7. **Play and listen** for buzzes; correct relief and action as needed [3].
8. **Springs and claw:**
   - Fit 3 springs for a floater (5 for a heavier feel or a decked set-up) [3][1][13].
   - Tighten both claw screws equally until the wedge drops out [3][27].
   - Floater: 2.4–3.2 mm (3/32–1/8") gap at the rear of the plate [3][32].
   - Decked: tighten until a hard bend on the B string doesn't lift the plate [13].
   - Retune after every turn [27].
   - *Tools:* long Phillips screwdriver, rule.
9. **Intonation:**
   - Compare each string's 12th-fret harmonic with its fretted 12th note. Sharp: move the saddle back; flat: move it forward. Retune after every move [3][27].
   - For a floater, recheck the plate's angle afterwards and rebalance with the claw [3][46].
   - *Tools:* strobe or good digital tuner, saddle screwdriver.
10. **Stretch and settle:**
    - At pitch, pull each string gently away from the body with four fingers along its length [40]. Retune and repeat until it holds.
    - Work the arm (dive and pull); each string should come back to pitch.
    - If not, run P10, "won't return to pitch".
11. **Lock it in:** check the arm torque [25] and the stud lock screws [25]. Log every final number (relief, action per string, nut, pickup heights, gap, springs, claw screw depth) in TODO.md.
12. **[WAIT] 1–2 days:** recheck relief, action and intonation [3].

### 3.10 (P10) Common first-build mistakes and how to recover

*Playbook section 10. Use it when Josh reports a problem.*

| Symptom | Likely cause | Recovery | Source |
|---|---|---|---|
| **Stripped screw hole** (strap, claw, cover, pickup) | pilot too big, or over-tightened | Drill out to 4.8 mm (3/16"), glue in a 3/16" plug with water-based glue, level with a chisel when set, re-drill the pilot. A nearly stripped hole: thin then medium super glue, about 20 min | [11] read; [12] snippet |
| **Stripped neck screw hole** | over-tightened, or pilot too big | Same plug method with a hardwood plug or dowel. Erlewine drills slightly bigger because a dowel is weaker than the neck wood. Wait about 24 h (wood glue) before loading it, then re-drill through the body as in P5 | [12] snippet; [41] snippet |
| **Neck hole drilled off its mark** | bit wandered | In the neck: plug, cure, re-drill (above). In the body, by 1 mm or less: open the clearance hole to about 5.5 mm, since the ferrule covers it (my judgement); by more: plug and re-drill. The screw must never thread into the body [29] | [11]; [29] read |
| **Strings won't go low enough** (or sit too low) | pocket depth against bridge range | See P6: deepen the pocket (too high) or fit a full-length shim (too low). Not an end shim | C2 §2.2 |
| **Dead guitar, every position** | jack tip and sleeve swapped or shorted; volume wiper wire off; jack lug touching foil | Meter: hot to ground at the jack; check the volume pot's lugs (P2 step 3); move foil back from the jack | [5][6]; [28] |
| **One position dead** | that pickup's hot off its lug; toggle mapped wrong (wrong on-on-on type) | Measure the pickup's DCR at its own leads: open = broken lead or coil. Re-map the toggle (P2 step 2) | [19]; [28] |
| **Loud hum that drops when you touch the strings** | bridge (claw) ground missing or broken | Continuity claw → jack sleeve; re-solder the claw wire | [5] read |
| **Loud buzz that doesn't change** | broken ground; cold joint on a pot back or jack | Continuity from every ground to the sleeve; re-flow any dull joint | [5]; [2] |
| **Hum that changes as you turn the guitar** | normal single-coil hum from the P-90s | Turn away from the source. A quiet middle position needs an RWRP (reverse-wound, reverse-polarity) bridge pickup. Shielding helps buzz, not this | [6][45] |
| **Middle position thin and quiet** | pickups out of phase | Ask the maker. Swapping the hot and braid on a braided lead puts the braid on hot, which is noisy (my judgement) | [24] |
| **Volume works backwards** | input and ground swapped on the volume's outer lugs | Swap lugs 1 and 3 | P2 step 3 |
| **Tone does nothing** | capacitor not grounded, or on the wrong lug | Check the capacitor goes to the tone pot back and the wiper; tone pot back jumpered to volume | [17][22] |
| **Scratchy or dead pot after soldering** | overheated | Replace the pot; use a hotter iron for less time | [30] snippet |
| **Pops on switching** | the mini toggle itself | Known trait [18]; check the joints, accept it, or fit the short Switchcraft 12120X (TODO's alternative) | [18] snippet |
| **Trem won't return to pitch** | in rough order: nut binding (pinging); bulging wraps on the posts; strings not stretched; string trees; worn or poorly seated knife edges or loose stud locks; too few springs or uneven claw; block rubbing its route; sharp saddle edges | Polish slots (1000 grit), widen and lubricate them; locking tuners or fewer wraps; stretch strings; remove trees; lock the studs; add a spring or rebalance; check block clearance; round saddle corners | [13][31] read; [25]; [1] |
| **Neck too tight after finish** | finish on the pocket walls | Scrape the finish from the walls; don't force the heel, or the edge finish chips. Mask next time | [1]; C2 |
| **Finish chipped round an insert** | pressed without a countersink, or hammered | Touch up per E5; press, don't hammer | [38] snippet |
| **Channel broke out through the top or back** | angle too shallow | Before E5: glue in a matching plug, flush it, and refinish with the body. Re-drill at C2's steeper window | [37] anecdote; C2 |

### 3.11 (P11) Tools, essential and nice-to-have

*Playbook section 11. Prices are rough US dollars. Only StewMac's bit prices were seen [9]; the rest is my estimate.*

**Essential**

| Tool | Rough cost | Used in |
|---|---|---|
| Soldering station, 40–60 W, temperature-controlled, fine chisel tip, stand | US$40–120 | P2 [20][30] |
| 60/40 rosin-core solder 0.8 mm (.032"), solder sucker, desoldering braid, helping hands | US$30 | P2 [2][20] |
| Wire cutter/stripper | US$15–30 | P2 [4] |
| Digital multimeter with continuity beep | US$20–40 | P2, P10 [28] |
| Hook-up wire, shielded wire, heat-shrink | US$15–25 | P2 [7] |
| Copper shielding tape with conductive adhesive | US$15–30 | P2 [6] |
| StewMac 12" aircraft bits, 1/8" and 1/4" | US$8.79 + US$11.69 | P3, P4 [9] |
| Variable-speed reversible drill, 3/8" (10 mm) chuck | US$60–150 (if not owned) | all [4] |
| Drill bits 1/16–1/2" by 1/64", plus metric 2.4, 2.8, 3.0, 3.6, 4.8 mm | US$50–100 | P3–P5 [4] |
| Forstner bits for spot faces (Ø14, Ø19 mm) and the 12 mm jack bore | US$20–40 | P3, P4 |
| Centre punch or awl; masking tape | US$10 | all [1] |
| Screwdrivers (#1 and #2 Phillips, flat); inch and metric hex keys including 1.5 and 2.5 mm | US$20–40 | P7–P9 [4][25] |
| Two small clamps with soft pads, thin wooden shims | US$20–30 | P5 [1] |
| Digital calipers | US$25–40 | P1 inspection, parts gate |
| Straightedge (18–24", 450–600 mm) | US$40–90 | P9 [3][4] |
| Feeler gauges .002–.025" (0.05–0.6 mm) | US$10 | P9 [3] |
| 6" (150 mm) rule in 1/64" and 0.5 mm | US$10–15 | P9 [4][27] |
| Capo; clip-on tuner (strobe preferred) | US$15 + US$20–80 | P9 [3] |
| Understring radius gauges | US$20–30 | P9 [3] |
| Truss-rod key to fit E4's rod | comes with the rod | P9 |

**Nice-to-have**

| Tool | Rough cost | Why |
|---|---|---|
| Drill press (or use the shop's) | — | square neck pilots, pressing inserts [1][38] |
| Insert press tool (Allparts) | price not seen | presses inserts without a hammer [38] |
| String action gauge | US$10–20 | faster than a rule |
| StewMac Basic Setup Kit or Tune Up Set | about US$140–190 | straightedge, radius gauges, action gauge, tuner in one kit [16] snippet |
| Nut files | US$100–250 | only if Josh cuts the nut [E4] |
| StewMac Screw Rescue Kit | price not seen | 3/16" plug cutter and matching bit [11] |
| Strobe tuner | US$50–100 | finer intonation |

### 3.12 (P12) What to download or buy (legitimate copies only)

*Playbook section 12. If Josh confirms downloads, save each in its own folder under `playbooks/research/downloads/E6/<short-name>/` with its URL and size.*

**Free:**
1. StewMac, *Electric Guitar and Bass Assembly Guide*, Parts 1–5 (web) [1][2][3][4].
2. StewMac, *Understanding Guitar Wiring* series, especially Part 6 (mini toggles) and Part 8 (grounding and shielding) [5][8].
3. StewMac P-90 wiring PDF (not opened) [7].
4. Bare Knuckle, "2 P90s, 1 Volume 1 Tone & 3 Way Toggle" PDF, 864.1 KB [22]: the closest diagram to ours.
5. Seymour Duncan, 2H_3G_1V_1T PDF, 2.6 MB [17].
6. Lollar's wiring diagrams, Les Paul Modern single-conductor for comparison [23].
7. Gotoh, *510T/510TS Operation Manual* (English PDF, 119.6 KB) [25].
8. StewMac template sheet i-2270 (C2 [1]).
9. John LeVan's *Premier Guitar* "Guitar Shop 101" set-up and multimeter articles [27][28].
10. Haze Guitars' tuning troubleshooting posts [31].
11. Fender's "What are factory setup specs?" (KA-02007): blocked to me, but open it in a browser to confirm the [32] figures.

**Buy or borrow:**
1. Dan Erlewine, *The Guitar Player Repair Guide*, 3rd ed. (US$34.99) [34]: the reference StewMac recommends [4].
2. Dan Erlewine, *How to Make Your Electric Guitar Play Great!*, 2nd ed. (US$21.79, out of stock at StewMac) [15].
3. Erlewine and MacRostie, *Guitar Finishing Step-by-Step* [4], for E5.

### 3.13 Edits to `fusion-guitar-bodies-necks.md`

| Section | Edit |
|---|---|
| 1.12 "by hand" list | Add the order: channels before finish, before pots [1]; the jack's 45° guide block. Point to the build playbook P3–P4. |
| 2.2 parameters | Add `neck_screw_len` 32–35 mm (measure), `ferrule_seat` (measured), with the rule "tip ≥ 3 mm short of the fretboard glue line" (P5 step 5). |
| 2.4 heel and screws | Note that the 510 follows StewMac's 25-1/4" floating/vintage row, not the 25" "Floyd Rose or Gotoh" row [1]. |
| Part 3 build plan | Add: neck fitted and all holes drilled before finish; the bare-wood mock-up gate (P6) before E5. |

---

## 4. Open questions

**For Josh**
1. **Floating or decked trem?**
   - Floating: 2.4–3.2 mm rear gap, travel both ways, 3 springs, the least stable [3][32][46].
   - Decked: the plate on the body, dive only, more springs, steadier tuning [13][46].
   - (The Fly's vibrato floats; that's no reason by itself.)
2. **String gauge** (10–46 is the usual Strat-type default; my assumption). It sets the spring count and balance.
3. **Toggle direction:** which way is "neck"? Les Paul convention is lever up (toward the player's head) for the neck pickup.
4. **Selector, still open in TODO:** mini on-on-on (small, but Seymour Duncan warns of pops [18]) or the short Switchcraft 12120X. Either works with P2; the mini needs mapping.
5. **P-90 set:** ask the maker for a matched pair with the bridge pickup RWRP, so the middle position cancels hum.
6. **Tuners:** locking (Gotoh: one turn or less on the post [39]) or staggered-height locking. Both help a trem stay in tune [13]. This also feeds B3's break-angle question.
7. **Tools on hand:** iron, meter, drill press, calipers. P11 lists what to buy.
8. **First set-up:** do it with P9, or pay a local tech to check it once? (Optional, my suggestion.)

**Things to measure**
1. The ferrule's diameter and seat depth, and the heel's maple thickness → neck screw length (P5).
2. Each P-90's DCR from the box or the meter, logged before wiring (P2).
3. The mini toggle's lug mapping (P2 step 2).
4. The barrel jack's bore, nut size and thread length against the 16.6 mm wall (C2).
5. The Gotoh's stud height range and the saddle travel (C2's parts gate).
6. The Gotoh saddle-screw hex size (not on the drawing; most Gotoh vintage-style saddles take 1.5 mm, unconfirmed).

**For E4 and E5 (cross-checks)**
1. E4: neck finished separately? Then all neck holes (pilots, tuners) must be drilled before its finish too [1].
2. E5: confirm the cure wait before pressing inserts and clamping the neck.
3. E5: is shielding paint applied during finishing (and the cavities masked from finish)?
4. E5: press the stud inserts before finishing (needed for the P6 mock-up; threads plugged and masked) or after (C2's plan; risks chipping the finish and leaves the mock-up without inserts)? I lean to before.

---

## 5. Sources

1. StewMac, "Electric Guitar and Bass Assembly Guide, Part 3: Hardware and Neck Installation". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-i-4003-3.html **[read]**, including the bridge location chart.
2. StewMac, "Electric Guitar and Bass Assembly Guide, Part 4: Wiring and Shielding". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-part-4-wiring-and-shielding/ **[read]**
3. StewMac, "Electric Guitar and Bass Assembly Guide, Part 5: Setup". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-part-5-setup/ **[read]**
4. StewMac, "Electric Guitar and Bass Assembly Guide, Part 2: Recommended Tools and Supplies". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-part-2-tools-and-supplies/ **[read]**
5. StewMac, "Understanding Guitar Wiring, Part 8: Grounding and Shielding". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-pickups-and-electronics-and-wiring/understanding-guitar-wiring-part-8-grounding-and-shielding/ **[read]**
6. StewMac, "Single-coil buzzkill: the why and how of electric guitar shielding" (Issue 52, 10 Jan 2008). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-pickups-and-electronics-and-wiring/single-coil-buzzkill-the-why-and-how-of-electric-guitar-shielding **[read]**
7. StewMac, "StewMac P-90 Pickup Wiring Diagrams". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-pickups-and-electronics-and-wiring/learn-about-wiring-stewmac-pickups/stewmac-p-90-pickup-wiring-diagrams **[read]**. The PDF https://www.stewmac.com/globalassets/video-and-ideas/online-resources/pickups-and-electronics/stewmac-p-90-pickup-wiring-diagrams/stewmac-p90-wiring.pdf was not opened.
8. StewMac, "Understanding Guitar Wiring, Part 6: Mini toggle switch and push-pull pot basics". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-pickups-and-electronics-and-wiring/understanding-guitar-wiring-part-6-mini-toggle-switch-and-push-pull-pot-basics/ **[read]**; its diagram is an image I couldn't read.
9. StewMac, "12" Aircraft Extension Drill Bit" (#4840 1/8" US$8.79; #4848 1/4" US$11.69). https://www.stewmac.com/luthier-tools-and-supplies/tools-by-job/12-aircraft-extension-drill-bit **[read]**
10. StewMac, "Neck Mounting Ferrule Screws" (11/64" × 1-1/2"). https://www.stewmac.com/parts-and-hardware/all-hardware-and-parts-by-instrument/electric-guitar-parts/neck-mounting-ferrule-screws **[read]**
11. StewMac, "Guitar Screw Rescue Kit Instructions". https://www.stewmac.com/video-and-ideas/online-resources/hardware-installation/guitar-screw-rescue-kit-instructions/ **[read]**
12. StewMac, "Video: Plugging stripped holes in bolt-on guitar necks" (Dan Erlewine) and "Quick fix for a loose bolt-on neck". https://www.stewmac.com/video-and-ideas/online-resources/neck-building-and-repair-and-setup/video-plugging-stripped-holes-in-bolt-on-guitar-necks/ ; https://www.stewmac.com/video-and-ideas/online-resources/neck-building-and-repair-and-setup/quick-fix-for-a-loose-bolt-on-neck/ **[snippet]**
13. StewMac, "Tremolo tips: staying in tune with a twang bar" (Issue 61, 15 May 2008). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-bridge-and-tailpiece-installation-and-repair/tremolo-tips-staying-in-tune-with-a-twang-bar/ **[read]**
14. StewMac Trade Secrets, Erick Coleman, "How to set the height of your guitar pickups for optimal tone". https://www.stewmac.com/video-and-ideas/trade-secrets/how-to-set-the-height-of-your-guitar-pickups-for-optimal-tone/ **[read]**
15. StewMac, Dan Erlewine, *How to Make Your Electric Guitar Play Great!* 2nd ed., #5198. https://www.stewmac.com/luthier-tools-and-supplies/supplies/books-plans-dvds/guitar-building-and-repair-and-setup/how-to-make-your-electric-guitar-play-great/ **[read]** (product page; book not read)
16. StewMac tool sets: Basic Setup Kit #3910, Tune Up Set #104743. https://www.stewmac.com/gifts/basic-setup-kit ; https://www.stewmac.com/luthier-tools-and-supplies/stewmac-tool-sets/stewmac-guitar-tune-up-tool-set/ **[snippet]**
17. Seymour Duncan, "2 Humbuckers | 1 Volume 1 Tone | 3 Way Toggle" (2H_3G_1V_1T). https://www.seymourduncan.com/images/wiring-diagrams/2H_3G_1V_1T.pdf **[read]**: PDF 2.6 MB, cached by WebFetch, rendered to an image locally.
18. Seymour Duncan, "Introduction to 3-Way Toggle Switches". https://www.seymourduncan.com/blog/latest-updates/introduction-to-3-way-toggle-switches **[blocked]** (timed out twice); the mini-toggle "pop" statement is **[snippet]**.
19. Seymour Duncan, "On On On Switch – Switches Part 3". https://www.seymourduncan.com/blog/latest-updates/on-on-on-switch **[read]**
20. Seymour Duncan, "How to Use a Soldering Iron". https://www.seymourduncan.com/blog/latest-updates/how-to-use-a-soldering-iron **[read]**
21. Seymour Duncan, "How To Solder" (scuff and tin pot backs). https://www.seymourduncan.com/blog/the-players-room/how-to-solder **[snippet]**
22. Bare Knuckle Pickups, "2 P90s, 2 Conductor + Screen – 1 Volume 1 Tone & 3 Way Toggle Switch" (2023). https://bareknucklepickups.co.uk/upload/support/WEB_2_hsp90_1vol_1tone_3way_d872f5b.pdf **[read]**: PDF 864.1 KB, cached by WebFetch, rendered locally.
23. Lollar, "Pickup wiring diagrams". https://www.lollarguitars.com/pickup-wiring-diagrams **[read]** (index)
24. Lollar, "Pickup installation instructions". https://www.lollarguitars.com/pickup-installation-instructions **[read]**
25. Gotoh, "510T/510TS Operation Manual" (arm lock, stud lock). English: https://g-gotoh.com/images/pdf/manual/510T-510TS-Manual-En.pdf **[read]**: PDF 119.6 KB, rendered locally. Japanese: https://g-gotoh.com/images/pdf/manual/510T-510TS-Manual-Ja.pdf (174.4 KB, images only).
26. Gotoh, "Manual for bridges and tremolo". https://g-gotoh.com/video-instruction/bridges-manual/?lang=en **[read]**
27. John LeVan, "DIY: How to Set Up a Fender Stratocaster", *Premier Guitar*. https://www.premierguitar.com/articles/DIY_How_to_Set_Up_a_Fender_Stratocaster **[read]**
28. John LeVan, "Guitar Shop 101: Five Ways to Use a Digital Multimeter", *Premier Guitar*, 8 Jan 2016. https://www.premierguitar.com/gear/guitar-shop-101-five-ways-to-use-a-digital-multimeter **[read]**
29. Dirk Wacker, "Mod Garage: neck screws", *Premier Guitar*. https://www.premierguitar.com/diy/mod-garage/mod-garage-neck-screws **[read]**
30. Pot-back soldering heat: *Premier Guitar* "guitar soldering" (60 W for pot casings), Sweetwater, *Guitarist* (Dave Burrluck). https://www.premierguitar.com/diy/guitar-bass-mods/guitar-soldering ; https://www.pressreader.com/australia/guitarist/20211015/283339000429169 **[snippet]**
31. Gerry Hayes, "Troubleshooting Tuning: Tremolo (Pt. 1)", Haze Guitars. https://hazeguitars.com/blog/troubleshooting-tuning-tremolo-1 **[read]**
32. Fender, "What are factory setup specs?" (KA-02007; en-gb and jp-support mirrors), "How to measure neck relief", Fender setup pages. https://support.fender.com/en-us/knowledgebase/article/KA-02007 ; https://support.fender.com/hc/en-gb/articles/42507226762651-What-are-factory-setup-specs ; https://www.fender.com/articles/setup/how-to-set-up-a-stratocaster **[blocked]** (403 on every page and mirror). Figures **[snippet]**; the 1/8" float via C2 [16].
33. (merged into 32)
34. Hal Leonard, Dan Erlewine, *The Guitar Player Repair Guide*, 3rd ed., ISBN 9780879309213. https://www.halleonard.com/product/331793 **[read]** (product page; book not read)
35. Guitar World, "Everything You Need to Know to 'Make Your Electric Guitar Play Great'". https://guitarworld.com/features/everything-you-need-know-make-your-electric-guitar-play-great **[read]** (promotion only, no set-up content)
36. Sweetwater, "Guitar star ground"; Fralin, "Understanding guitar grounding" (2018). https://www.sweetwater.com/insync/guitar-star/ ; https://fralinpickups.com/2018/11/12/understanding-guitar-grounding **[snippet]**
37. Long-bit channel technique, forum builders (anecdote): thefretboard.co.uk "Drilling a long hole"; Luthiers Forum p=412707; Unofficial Warmoth "how to bore tunnel for pup wire". https://thefretboard.co.uk/discussion/82603/drilling-a-long-hole-any-tips-or-advice ; https://luthiersforum.com/forum/viewtopic.php?p=412707 ; https://unofficialwarmoth.com/threads/adding-neck-pup-rout-to-junior-style-guitar-how-to-bore-tunnel-for-pup-wire.20342 **[snippet]**
38. Pressing stud inserts: Allparts "Insert Press Tool"; Unofficial Warmoth threads; Luthiers Forum p=697193. https://www.allparts.com/products/insert-press-tool ; https://unofficialwarmoth.com/threads/is-installing-tremolo-bridge-studs-difficult.25903 ; https://www.luthiersforum.com/forum/viewtopic.php?p=697193 **[snippet]**
39. Gotoh locking tuners instruction sheet, hosted by Sadowsky. https://sadowsky.com/wp-content/uploads/2022/08/Gotoh_Locking_Tuners.pdf **[snippet]**
40. String stretching and tuning: D'Addario "How to restring an electric guitar" and "Electric guitar survival guide"; PRS "How to prevent tuning troubles"; Sweetwater "Trem tuning tips". https://www.daddario.com/en-au/blogs/guitar/how-to-restring-an-electric-guitar ; https://prsguitars.com/blog/post/how_to_prevent_tuning_troubles ; https://www.sweetwater.com/insync/trem-tuning-tips/ **[snippet]**
41. Polyvinyl acetate glue clamp and cure times (third-party; Titebond's own figures not found). https://www.woodcraft.com/blogs/sanding-finishing/complete-guide-to-woodworking-glues ; https://woodworkingadvisor.com/titebond-wood-glue-clamp-time/ **[snippet]**
42. Project file `C2-lutherie-checks.md` (13 Dec 2026): stack-up, wire channels, hole sizes, masking, i-2270 details. **[read]**
43. Project file `C3-classic-designs.md` (13 Dec 2026): Fender set-up figures, cross-check table. **[read]**
44. Project file `runs/2026-10-25-offset-fly/drawings/research/gotoh-p90-controls.md` (10 Dec 2026): Gotoh, Lollar, Switchcraft, CTS, S-Lock dimensions. **[read]**
45. Sound On Sound, "Tackling noisy guitar recordings". https://www.soundonsound.com/techniques/tackling-noisy-guitar-recordings **[snippet]**
46. Trem set-up: MusicRadar "Guitar setup 101: how to set up your tremolo"; *Premier Guitar* "floating tremolos" (about 3/32" for vintage and two-post); prosoundhq "Floating vs blocked vs decked". https://musicradar.com/how-to/set-up-your-tremolo ; https://www.premierguitar.com/floating-tremolos ; https://prosoundhq.com/floating-vs-blocked-vs-decked-tremolo-bridges/ **[snippet]**
47. Measuring at the output jack: Seymour Duncan "How to test guitar pickups with a multimeter"; Fralin "Use a multimeter on guitar pickups". https://www.seymourduncan.com/?p=63382 ; https://www.fralinpickups.com/2017/11/22/use-multimeter-guitar-pickups/ **[snippet]**
