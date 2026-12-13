# F5. Erlewine's *How to Make Your Electric Guitar Play Great!* against the set-up playbook (P32)

Researched 13 Dec 2026 by researcher F5, a learning-loop book pass (P32) on `playbooks/after-the-cut/assembly-setup.md`.

**The book.** Dan Erlewine, *How to Make Your Electric Guitar Play Great!*, new edition, Backbeat Books (Hal Leonard), 2012; first edition 2001; ISBN 978-0-87930-998-5 [Erlewine-PG p.6]. The text copy is in `library/`. E6 and `tools.md` list it as "not read"; this pass reads it.

**Tags and pages.** `[Erlewine-PG p.n]` uses the PDF page number. In the body of the book the printed page number is the PDF page minus 12 (printed p.88 is PDF p.100). Other tags follow `playbooks/README.md`. **[judgement]** marks a pick no source makes.

**Method.** Grep and page extracts of about 70 of the 150 PDF pages: tools, evaluation, fretboard radius, the set-up checklist, truss rods, the nut, Strat and two-point vibratos, the Wilkinson bridges, bolt-on neck issues, intonation and tuning, and the pro set-up specs. No web calls, no downloads.

**Our hardware.** The Wilkinson/Gotoh VS-100N two-point knife-edge vibrato [D-093] (the Gotoh 510TS-FE1 is the backup), two P-90 soapbars [D-051], a two-way truss rod [D-064], locking tuners on a flat headstock [D-065] [D-066], a bolt-on neck with 1° of pitch cut on the heel [D-032] [D-033], a 9.5" board as bought (`fb_r_nut`).

## 1. Question

Does the set-up and assembly playbook agree with Erlewine's book on: truss-rod relief; nut slot height; action at the 12th fret; radius gauges; pickup height; intonation; setting up a Strat-style two-point vibrato (floating or decked, springs, claw, stud height, knife edges); string stretching and tuning stability; neck shims and neck angle on a bolt-on; fret level checks; and the tools? For each: confirm, correct, or add.

## 2. Summary

- **Mostly confirmed.** The playbook's StewMac-based order and target ranges (relief 0.10–0.30 mm, action 1.2–2.0 mm, nut clearances, P-90 height 2.4 / 1.6 mm, claw tightened until the wedge drops) sit inside the book's figures. Erlewine's own set-up order matches StewMac's [Erlewine-PG p.57, p.133–134].
- **One real error, found while checking neck shims:** the mock-up gate's two failure cases had their causes swapped. Strings too high with the saddles bottomed means the neck sits too low (pocket too deep, fixed with a shim). Strings too low with the bridge at the top means the pocket is too shallow (re-route). The book [Erlewine-PG p.103, p.121–122], Koch [Koch p.167] and C2's own stack-up text [C2 §2.2] all agree. E6 §3.6 carries the same swap.
- **The book covers our bridge's family directly.** Trev Wilkinson sets the VS100G up floating about 3.2 mm (1/8") above the body and level, with the outer E saddles down on the plate, the others raised to the board's radius, and two springs for 9s or 10s [Erlewine-PG p.114–115]. Its saddles lock with 2 mm screws, which must be loosened before any height or intonation move [Erlewine-PG p.114]. Fender's two-point needs its two studs at one height, the plate parallel to the top [Erlewine-PG p.102].
- **Corrected in the set-up:** stretch the strings at string-up, not after intonation [Erlewine-PG p.57, p.126, p.133]; intonate on the open string against the fretted 12th, not the harmonic [Erlewine-PG p.127]; intonate with the trem still wedged, then recheck after the springs [Erlewine-PG p.134]; the wedge and the starting stud height now follow `float_gap` and the maker's level float rather than a fixed 2.4 mm rear gap or a judgement.
- **Disagreements kept with picks:** stud height under tension (the book says it's harmless; Gotoh says slack the strings; we follow Gotoh); spring count (Wilkinson 2, Fender and StewMac 3); action measured at fret 17 (the book, Fender) or 12 (StewMac, our `action_12`); the book's Fender factory figures against Fender's current ones.
- **Added:** a fret check before set-up; two-way rod handling; radius gauge use; nut slot shape and glue; P-90 pole screws to the radius; compensation as a check; break angle; lubrication points; flutter; new springs stretching in; pocket finish filing; a tools list; seven new rows in the fixes table.
- The playbook is now 153 lines.

## 3. Findings

### Set-up order

**F5-1. Erlewine's order and Fender's factory order match the playbook's, with five differences.** Erlewine's checklist: sight the neck, clean, fresh strings, a first truss-rod adjustment, check the frets are level, set the action (neck, saddles, nut), polish, pickups, a second set of strings, intonation with the strings stretched, recheck after 24 hours [Erlewine-PG p.57]. Fender's factory set-up as he describes it: saddles moved back first, string up with no springs and the claw loose, block the trem, tune, stretch, retune; capo at 1; relief; saddle heights at fret 17; capo off; nut; pickups; a buzz check; claw tightened until the block falls [Erlewine-PG p.133–134]. Against the playbook's old order:
- the strings are stretched and settled before relief and intonation, not after [Erlewine-PG p.57, p.126, p.133];
- the saddles start behind their intonation points, so intonating moves them forward and any kink stays behind the saddle [Erlewine-PG p.133];
- the springs are off and the claw loose while the trem is blocked [Erlewine-PG p.133];
- Erlewine adds intonation while the trem is still blocked, which Fender's line skips, because the strings and springs can't fight yet [Erlewine-PG p.134];
- the frets are checked level before any setting [Erlewine-PG p.57].
He also fits a fresh set before intonating, since the first wears out during the work [Erlewine-PG p.57].

### Truss rod and relief

**F5-2. Relief: how to measure it, and the book's numbers confirm 0.10–0.30 mm.**
- Capo at fret 1, string held in the high register, feeler gauge under it [Erlewine-PG p.134]; measure where the gap is largest, anywhere from fret 5 to 12; Erlewine usually checks the D string [Erlewine-PG p.57].
- Measure in playing position. Lying flat lowers the strings; a propped headstock adds relief [Erlewine-PG p.65–66].
- Fender's factory spec is 0.30 mm (.012") at fret 7, "more than I'd want"; Ibanez's is 0.25 mm (.010") at fret 7 [Erlewine-PG p.134–135]. The pros' guitars run from 0.05 to 0.51 mm (.002–.020") [Erlewine-PG p.138–141]. Erlewine himself likes a straight neck and calls that a minority taste [Erlewine-PG p.15].

**F5-3. Two-way rod handling.**
- Mark the adjusting nut before turning it, to see how far it goes [Erlewine-PG p.60].
- Clockwise tightens and reduces relief. On a two-way rod, counter-clockwise eases it to a slack "zero point"; turning on past that pushes the neck toward the strings, adding relief or curing a back-bow [Erlewine-PG p.61–62].
- From the zero point, a good neck adjusts in a quarter to half a turn; a full turn is extreme [Erlewine-PG p.61]. This sits with the playbook's 1/8–1/4 turn per step.
- "Help the neck": slacken the strings, bend the neck to the shape wanted with a padded clamp or a helper's hand, and use the rod only to hold it [Erlewine-PG p.62].
- Leave it strung overnight before judging; the neck may look different next day [Erlewine-PG p.64]. Over-tightening can strip or snap a rod; loosening can't harm it [Erlewine-PG p.60–61].

### Action and radius

**F5-4. Action: the book measures at fret 17; its Fender figure is far higher than Fender's current one.**
- Erlewine capos fret 1 and measures at fret 17, sometimes 12 too [Erlewine-PG p.57]. Fender measures at 17 too, because a bolt-on neck is steadiest there [Erlewine-PG p.70].
- Fender factory, as the book gives it: 2.4–3.2 mm (3/32–1/8") at fret 17 with the capo on [Erlewine-PG p.134]. Factories leave the action high on purpose [Erlewine-PG p.65]. E6 found Fender's current table at 1.6 mm (4/64") at fret 17 for a 9.5–12" radius [E6·32, snippet].
- Ibanez factory: 2.0 mm bass, 1.6 mm treble at fret 12, open strings [Erlewine-PG p.135]. Pros' guitars at fret 12: 1.2–3.2 mm [Erlewine-PG p.138–141].
- Pick: keep `action_12` (StewMac's 1.2–1.6 / 1.2–2.0 mm) as the target, and log fret 17 for comparison with the book [judgement].

**F5-5. Radius gauges.**
- Read the board's radius by fitting gauges across it; then read the strings at the bridge against the same gauge and raise or lower saddles to match [Erlewine-PG p.19–20, p.70].
- The book prints paper gauges to cut out; good enough for a first set-up, with steel ones later [Erlewine-PG p.14].
- Setting every string to the same clearance at fret 17 gives the saddle radius by itself [Erlewine-PG p.134].
- On a 7.25" board players often flatten the saddle radius to bend without choking [Erlewine-PG p.36]; not needed on our 9.5".

### Nut

**F5-6. Nut height: the playbook's ranges stand.**
- Measure from the bottom of each outer E string to the top of fret 1 [Erlewine-PG p.57].
- The 3rd-fret test: press at fret 3 and tap the string at fret 1; it should move a little [Erlewine-PG p.66]. Fender Custom Shop builder Todd Krause presses at fret 2 and wants daylight over fret 1 [Erlewine-PG p.138].
- Fender factory: up to 0.56 mm (.022") bass and 0.46 mm (.018") treble, which Erlewine calls too high for a low action [Erlewine-PG p.134]. Eight guitars measured in the book: bass E 0.28–0.56 mm (.011–.022"), treble E 0.15–0.36 mm (.006–.014") [Erlewine-PG p.135, p.138–139, p.141]. These sit around StewMac's 0.18–0.30 plain and 0.33–0.51 wound [E6·3].

**F5-7. Nut slots, lubrication, glue and material.**
- Slots about half the string's diameter deep; round-bottomed, polished a touch wider than the string; widening toward the back in a rounded V; ramped so the string leaves from the front edge [Erlewine-PG p.66–67].
- A single file stroke at the nut changes a lot: light strokes, check often [Erlewine-PG p.68]. Polish with 1000 grit or finer; lubricate with graphite, pencil lead, dry Teflon or a nut grease [Erlewine-PG p.69].
- Glue: a small amount of water-soluble glue (Titebond, Elmer's or hide), thinned about 3 parts water to 1, just enough to hold [Erlewine-PG p.66].
- With a vibrato, Erlewine prefers a self-lubricating synthetic nut (Graph Tech type) with round, burnished slots, the B and high E seated a little deeper [Erlewine-PG p.65, p.74].

### Pickups

**F5-8. P-90 height: the playbook's figures now have a source.**
- Measure with the outer E strings held at the last fret, string bottom to the top of the outer poles [Erlewine-PG p.57, p.134].
- Albert Garcia sets the pole screws to the string radius, then both pickups at 1.6 mm (1/16") on both sides, then drops the neck pickup's bass side about 0.8 mm (1/32") more; he uses "the exact same setup on P-90s" [Erlewine-PG p.140–141]. That gives a neck pickup at 2.4 bass and 1.6 treble, matching StewMac's P-90 figures [E6·7], and replaces the playbook's old judgement that a P-90 behaves like a humbucker.
- One 1978 P-90 Les Paul measured 1.6 mm (neck) and 2.4 mm (bridge) on both sides: a single data point [Erlewine-PG p.141].
- Its pickup-mounting screws caught the pole screws; Erlewine ground the heads smaller [Erlewine-PG p.141].
- Pickups too close pull notes out of tune: lower them, neck first, if intonation won't settle [Erlewine-PG p.126–127].

### Intonation

**F5-9. Intonation: compare the open string, not the harmonic.**
- Erlewine compares the open string with the note fretted at 12; he calls matching the fretted note to the 12th-fret harmonic not accurate and doesn't recommend it [Erlewine-PG p.127]. Joe Glaser's shop doesn't rely on the harmonic either [Erlewine-PG p.127–128]. StewMac, Koch and Hiscock use the harmonic [E6·3] [Koch p.212] [Hiscock p.667]. Pick: the book's [judgement].
- Before intonating: frets level and crowned, relief set, saddles to the radius, nut height right, pickups set, new strings on 24 hours and stretched [Erlewine-PG p.126].
- Fret with the pressure you play with: squeezing hard sharpens the note [Erlewine-PG p.127]. Pick with your normal attack [Erlewine-PG p.127]. Hands off the headstock while the tuner reads [Erlewine-PG p.127]. Tuning in playing position [Erlewine-PG p.127].
- A tuner that reads to about 1 cent; most ears hear 2 cents [Erlewine-PG p.126].
- Compensation: the saddle line ends up 3.2–4.8 mm (1/8–3/16"), give or take 0.8 mm, beyond the nominal scale on the centreline. High E shortest, B a little longer, a plain G longer still, D a little shorter than G, A longer than D, low E longest (Paul Guy, quoted) [Erlewine-PG p.126].
- Glaser checks a gently fretted note at fret 1: sharp means a tall nut slot or a take-off point worn back [Erlewine-PG p.128].

### The two-point vibrato

**F5-10. Two-point geometry: studs at one height, plate parallel, a level float.**
- Fender's designer, George Blanda: the two pivot screws at exactly the same height, the plate parallel to the top from bass to treble so the knife edges share one plane; the plate 2.4 mm (3/32") up, parallel front to back; three springs [Erlewine-PG p.102].
- Erlewine's own two-point: 1.6 mm (1/16") at the front, 3.2 mm (1/8") at the rear, tilted forward for more pull-up [Erlewine-PG p.103].
- The vintage six-screw Strat: tilted forward, about 2.4 mm (3/32") at the rear, about a semitone of pull-up [Erlewine-PG p.93].
- Wilkinson thinks a knife edge pulled straight into its groove, with the plate parallel to the body, returns more accurately [Erlewine-PG p.101].

**F5-11. The Wilkinson VS100G, our bridge's family** [Erlewine-PG p.114–115].
- Gotoh builds it to Wilkinson's specification.
- Saddles of three heights lock to the plate; all the way down they make a 15" radius. Height screws and intonation screws take a 1.5 mm key; the 2 mm saddle lock-down screws must be loosened before raising a saddle or moving its intonation.
- Wilkinson's set-up: float about 3.2 mm (1/8") above the body and level; the outer E saddles down on the plate; the others raised to the board's radius; two springs for 9s or 10s.
- The arm pushes into a lined socket and an Allen set screw holds it; no threads.
- Erlewine had to file the treble side of a route for the arm boss under the plate.
- The book describes the VS100G, not the VS-100N. StewMac says the VS-100N's saddles also lock to the plate [F2-2]; key sizes and the arm still need checking against Gotoh's VS-100N sheet.

**F5-12. Springs, claw and flutter.**
- No rules on spring count [Erlewine-PG p.97]. Wilkinson: two for 9s or 10s [Erlewine-PG p.115]. Fender: three on its two-point, because two flutter [Erlewine-PG p.102]. Erlewine and Albert Garcia (years on the Fender Custom Shop's staff) use two on vintage Strats; Tom Anderson uses three, the outer two angled in, "always open, never closed" [Erlewine-PG p.97–98]. A plate resting on the body needs at least three [Erlewine-PG p.93].
- Pick, floating: start with two, add a third if it flutters or won't hold; decked: three or more [judgement].
- Tighten both claw screws equally until the block falls [Erlewine-PG p.134]. The claw needn't end parallel to the wall: set it so the springs stretch equally [Erlewine-PG p.98]. Erlewine starts with the claw about 25 mm (1") from the wall [Erlewine-PG p.133, p.136]; his finished vintage claws sit about 9.5–12.7 mm (3/8–1/2") off [Erlewine-PG p.98].
- Flutter is normal on a balanced floater. A third spring or higher saddles cut it, but stiffen the feel and, Wilkinson says, hurt tuning stability. Letting the arm hang toward the floor damps it [Erlewine-PG p.100–101].
- New springs stretch in during the first week or so, the plate tips forward and the strings return flat; it then stops (Ibanez's Jim Donahue). Tired old springs: replace them [Erlewine-PG p.106].

**F5-13. Stud height under tension: the book and Gotoh disagree.** Erlewine turns Fender's two-point posts at pitch "without harming the knife edges" [Erlewine-PG p.103]; Ibanez says the same of its Edge [Erlewine-PG p.106]. Gotoh's 510 manual says to slacken the strings first [E6·25]. Pick: Gotoh's, since Gotoh makes our bridge [judgement]. Stud locks: back them off, set the height, retighten [Erlewine-PG p.106] [E6·25].

**F5-14. Floating or decked (input for OPEN-12).** Decked: the other strings stay in tune if one breaks, but it needs at least three springs and feels stiffer [Erlewine-PG p.93]. Floating: Wilkinson argues it returns to pitch better than a plate resting on the body, because it overshoots zero and settles back, giving the strings a chance to free themselves in the nut [Erlewine-PG p.101]. E6's sources call floating the least stable [E6·46] [E6·13]. Josh's call.

**F5-15. The blocking wedge.** Vintage Strat: 51 mm wide × 25 mm deep (2 × 1"), tapering 12.7 → 6.4 mm (1/2 → 1/4"); American Standard: 64 × 25 mm, tapering 15.9 → 11.1 mm (5/8 → 7/16"). Push it in or out until the plate sits at the wanted height, then tune [Erlewine-PG p.133]. A block for a permanently blocked trem is fitted tight to the individual guitar [Erlewine-PG p.99].

### Tuning stability

**F5-16. Stretching, wraps, tuning passes and break angle.**
- Stretch and retune several times; let new strings settle 24 hours before final intonation [Erlewine-PG p.57, p.126, p.131, p.133].
- Too many wraps on a post let the string stretch and slip [Erlewine-PG p.23].
- On a floater, tuning one string moves the rest: tune in several passes. Ibanez's Donahue overshoots sharp on the first passes to make up for it [Erlewine-PG p.129–130].
- Lubricate every friction point sparingly: the bridge's pivot points, any contact point on the bridge, nut slots, saddle peaks, the spring hooks at the block and claw, string trees (Rene Martinez) [Erlewine-PG p.134].
- Flat headstocks: 6–12° of break at the nut is good, less is better while the strings stay seated [Erlewine-PG p.76]. A Fender treble E without a tree gets about 2.5° [Erlewine-PG p.76]; with a tree, the B and E get 4–5° [Erlewine-PG p.24]. Wilkinson's Fret-King Elan has an 8° headstock and no tree; with a lubricated nut its floater returns to pitch [Erlewine-PG p.76]. Locking tuners plus a self-lubricating nut make a traditional trem work well [Erlewine-PG p.74].

**F5-17. Friction points and noises on the trem.**
- Smooth every edge the string touches on the block and plate; bevel sharp string holes [Erlewine-PG p.95].
- A click as the trem moves can be the block touching its route; Erlewine rasped the route wall [Erlewine-PG p.96–97].
- Old six-screw bridges may need their knife edges thinned with a needle file; new ones are already sharp [Erlewine-PG p.94–95]. Not our bridge type; noted only.

### Bolt-on neck

**F5-18. Neck shims and neck angle; the mock-up gate was backwards.**
- A pocket routed too deep forces the bridge low [Erlewine-PG p.103]. A shim raises the neck, and so the bridge height needed [Erlewine-PG p.103, p.121]. So strings too high with saddles bottomed means a too-deep pocket, fixed with a shim; Koch says the same, gluing hardwood into a too-deep pocket [Koch p.167], and so does C2 [C2 §2.2]. The playbook's mock-up steps 5–6 had the two diagnoses swapped. Corrected.
- Most guitars need no shim: if the saddles and pickups can be set neither too high nor too low, leave it [Erlewine-PG p.122].
- If a shim must change the angle: a full-pocket taper (Fender's Custom Shop: 1.0 mm (.040") to zero over 76 mm (3")), or several 9.5 mm (3/8")-wide strips stepped under a straightedge and lightly glued. A single narrow shim leaves the last 89 mm (3-1/2") of the neck unsupported, and the screws can then kink the last eight frets [Erlewine-PG p.121–122]. For us, any angle change touches D-032 and D-033.
- Buzz Feiten's "reverse shim" (a thin strip at the pocket's open end) is controversial; Erlewine disagrees on principle [Erlewine-PG p.123–124]. Not adopted.

**F5-19. Pocket fit, alignment and screws.**
- Check alignment by sighting the outer E strings against the board edges [Erlewine-PG p.17]. To realign, loosen the screws, push the neck across, retighten; a pocket with no side clearance needs its finish eased first [Erlewine-PG p.119].
- File finish in a pocket one way only, toward the inside, never back and forth, which chips it. Finish lumps on the floor act as a shim and spoil the contact [Erlewine-PG p.120].
- The screws should pass through the body and bite only in the neck; humid wood can swell and grip them [Erlewine-PG p.120]. Fender waxes the screws; clean old wax and debris off with a wire brush before refitting [Erlewine-PG p.121]. To harden healthy threads: water-thin CA (cyanoacrylate), the excess wicked out with a pipe cleaner, beeswax on the screw [Erlewine-PG p.123].

### Frets and tools

**F5-20. Fret checks before set-up.** Check the frets are level before setting the action; a set-up is only as good as the fretwork [Erlewine-PG p.35, p.57]. A long straightedge (a rafter square) on the fret tops against a white-paper backlight [Erlewine-PG p.60]. Tap each fret end with metal: a clear click is a seated fret, a dull thud may be a loose one; feel the edges for sharp ends [Erlewine-PG p.18]. A notched straightedge reads the board itself, a pro tool [Erlewine-PG p.16–17]. The book leaves levelling to a repair tech or his *Repair Guide* [Erlewine-PG p.35, p.126]; ours is `neck-build.md` stage 12.

**F5-21. Tools.** Side cutters, string winder, small and large screwdrivers, hex keys from 1.5 to 8 mm and inch sizes, sockets, a razor saw, an electronic tuner, naphtha, lubricant, rags, polish, a fine metal file, homemade nut files and feeler gauges, low-tack drafting tape, a long straightedge, and radius gauges [Erlewine-PG p.14]. Homemade feeler gauges: string offcuts superglued to lolly sticks [Erlewine-PG p.18–19, p.66]. Homemade nut files: wound strings glued to dowels, for lowering and polishing, not cutting new slots [Erlewine-PG p.68]. The truss-rod wrench to fit the rod [Erlewine-PG p.59]. A spring-hook tool [Erlewine-PG p.98]. For the VS100G: 1.5 mm and 2 mm keys [Erlewine-PG p.114]. The text of p.14 starts mid-list, so the list may be incomplete.

## 4. What changed in the playbook (`playbooks/after-the-cut/assembly-setup.md`)

**Confirmed** (the book's tag added beside the existing one):
- P26 step 2, alignment [F5-19]; step 3, clearance holes, plus the humidity note [F5-19]; step 8, wax [F5-19].
- Set-up: capo and playing position (step 4) [F5-2]; relief range and the rod's 1/8–1/4 turn steps (step 5, table) [F5-2] [F5-3]; action range (table) [F5-4]; nut clearance range and the 3rd-fret test (step 7, table) [F5-6]; P-90 height (step 8, table) [F5-8]; claw tightened equally until the wedge drops (step 11) [F5-12]; the wait and recheck (step 15) [F5-1]; block clearance and arm-boss notch (assembly step 10) [F5-11] [F5-17]; "set-up drifts in the first days" [F5-3].

**Corrected** (old versions in section 5):
- Mock-up step 2: the wedge holds the plate at `float_gap`, level; 3.2 mm while OPEN-12 is open [F5-11] [F5-15].
- Mock-up steps 5–6: the diagnoses swapped back; tapered shims need Josh's yes (D-032, D-033) [F5-18].
- Assembly step 10: studs at one height, plate parallel, starting at `float_gap`, replacing a judgement; the VS-100N arm first, the 510's kept as the backup [F5-10] [F5-11].
- Set-up: stretching moved to step 3 [F5-1] [F5-16]; intonation compares the open string (step 10, table) [F5-9]; intonation done wedged, rechecked after the springs (steps 10, 12) [F5-1]; "press lightly" becomes "your normal pressure" [F5-9]; the P-90 judgement replaced by a source (step 8) [F5-8].
- Fixes table: the buzz row pointed to "mock-up step 7"; it now points to set-up step 9.

**Added:**
- Mock-up: capo at 1 for the action reading, fret 17 logged (step 3) [F5-4]; the "no shim needed" pass note (step 4) [F5-18].
- Assembly: filing finish in the pocket (step 1) [F5-19]; realigning the neck (step 6) [F5-19]; P-90 pole screws clearing the mounting screws (step 8) [F5-8]; stud height under tension, with the pick (step 10) [F5-13].
- Set-up: floating against decked, both sides (intro) [F5-14]; the table's book column, with picks for action, float, springs and intonation, and new rows for compensation and break angle [F5-2] [F5-4] [F5-6] [F5-8] [F5-9] [F5-10] [F5-12] [F5-16]; a tools list [F5-21]; step 1, fret checks [F5-20]; step 2, saddles set back and springs off [F5-1]; step 5, two-way rod handling [F5-3]; step 6, radius gauges and the VS-100N's saddle locks [F5-5] [F5-11]; step 7, slot shape, light strokes and thinned glue [F5-7]; step 9, the fret-1 sharp check [F5-9]; step 11, the claw's starting distance and equal spring stretch [F5-12]; step 13, lubrication and the arm hanging down [F5-12] [F5-16]; step 14, the saddle locks [F5-11]; step 15, new springs stretching in [F5-12]; "Done when" lines on every set-up step.
- Fixes table rows: off-centre strings; fret-1 notes sharp; treble strings jumping the nut; strings returning flat in the first week; flutter; a clicking trem; intonation that won't settle; hardening healthy neck-screw threads.
- Log line: action at frets 12 and 17; plate gap front and rear; claw distance from the wall.

## 5. Superseded steps, with reasons

For the lead to copy into the superseded register in `research/README.md`.

1. **Mock-up step 2, old:** "Block the trem with a wedge for a 2.4 mm (3/32") rear gap [E6·3]." **Now:** a wedge holding the plate at `float_gap`, level; 3.2 mm while OPEN-12 is open. **Why:** 2.4 mm is StewMac's vintage-Strat figure. Our bridge's designer floats it level at about 3.2 mm [Erlewine-PG p.115], and the gate should test the geometry the guitar will really have.
2. **Mock-up steps 5–6, old:** "5. Fail, strings too high (saddles bottomed, action still over target): the pocket is too shallow. Re-route the floor deeper with a router and template now [C2 §2.2] [E6 §P6]. 6. Fail, strings too low (studs and saddles near the top): the pocket is too deep. Glue a full-length veneer or hardwood shim under the heel, never at one end, which changes the angle [C2 §2.2] [Koch p.167]." **Now:** too high → pocket too deep → full-length shim (a tapered one needs Josh's yes); too low → pocket too shallow → re-route. **Why:** the causes were swapped. Re-routing a too-deep pocket would raise the action further, and a shim would lower it further. A deep pocket forces a low bridge [Erlewine-PG p.103]; a too-deep pocket gets hardwood glued in [Koch p.167]; a veneer shim raises a too-deep pocket [C2 §2.2]. E6 §3.6 steps 5–6 hold the same swap.
3. **Assembly step 10, old:** "set its height with a 2.5 mm key so the plate's front edge just clears the top [judgement]". **Now:** both studs at the same height, the plate parallel to the top, its underside starting at `float_gap` (decked: resting flat). **Why:** the book gives the makers' geometry for a two-point [Erlewine-PG p.102, p.115], which replaces a judgement.
4. **Assembly step 10, old (arm):** the 510's arm sequence was the only one ("Arm: loosen the torque screw, push the arm in to the guide screw, turn it clockwise to height, set the torque, then leave that screw alone [E6·25]"). **Now:** the VS-100N first (a push-in arm held by a set screw, from the VS100G [Erlewine-PG p.115], to check against the VS-100N's sheet), the 510's kept for the backup. **Why:** D-093 made the VS-100N the bridge.
5. **Set-up step 10, old:** "Stretch: at pitch, pull each string gently away from the body with four fingers along it; retune; repeat until it holds; then work the arm, and every string should return to pitch [E6·40] [Hiscock p.661]." It came after intonation. **Now:** stretching is step 3, right after string-up; the arm check is step 13. **Why:** intonation set on unstretched strings drifts; Erlewine stretches and settles the strings first [Erlewine-PG p.57, p.126, p.133].
6. **Set-up step 9 and table, old:** "Intonation in playing position, tuned: fretted 12th sharp → saddle back; flat → saddle forward; retune after each move; press lightly [E6·3] [Koch p.212–213] [Hiscock p.667]", with the table row "12th-fret harmonic equals the fretted 12th". It ran after the springs (old step 8). **Now:** step 10, with the trem still wedged, comparing the open string with the fretted 12th at normal fretting pressure; step 12 rechecks after the springs. The harmonic method stays in the table as StewMac's, Koch's and Hiscock's. **Why:** Erlewine and Glaser find the harmonic comparison inaccurate [Erlewine-PG p.127–128]; fretting lighter or harder than you play gives settings that are wrong when you play [Erlewine-PG p.127]; intonating before the springs take over is easier and stable [Erlewine-PG p.134].
7. **Set-up step 6 (pickups), old:** "a P-90's bar magnets sit under its coil, as a humbucker's do, so StewMac's P-90 figures stand [judgement]". **Now:** "Garcia sets P-90s exactly as his humbuckers [Erlewine-PG p.141], so `pu_height` stands." **Why:** a source now gives what was a judgement.
8. **Fixes table, buzz row, old:** "Mock-up step 7's test". **Now:** "Set-up step 9's test". **Why:** the buzz test is in the set-up; the old pointer was stale.

## 6. Open questions

1. **OPEN-12, float or deck (Josh).** The book adds the designer's float (about 3.2 mm, level) and spring count (two for 9s or 10s) for this bridge family, and Wilkinson's argument that a floater returns to pitch better [F5-11] [F5-14]. OPEN.md's OPEN-12 says "Floating: … 3 springs"; the lead may add Wilkinson's two beside it.
2. **`float_gap` in `<project>/design/parameters.md`** reads "rear gap of the plate", 2.4–3.2 mm. With a level float the gap is the same front and rear. The lead may reword it and note the 3.2 mm pick. Not edited here.
3. **The VS-100N's own sheet.** The book describes the VS100G. Check against Gotoh's VS-100N instructions: the key sizes (1.5 mm saddles, 2 mm saddle locks), the stud and stud-lock keys, the push-in arm and its set screw, and the spring advice [F5-11]. Saving the sheet needs Josh's yes.
4. **`break_min` (5°) against the book's 6–12°** for a flat headstock [Erlewine-PG p.76]. Fender's own trebles run 4–5° with a string tree [Erlewine-PG p.24]. Raise under OPEN-05 #5 (tuners and break angle).
5. **Nut material.** With a vibrato, Erlewine prefers a self-lubricating synthetic nut over bone [F5-7]. E4 lists both. OPEN-05 #8 covers pre-slotted or blank, not the material: Josh's call.
6. **A tapered neck shim** would change the 1° pitch (D-032, D-033). If the mock-up fails "strings too high" by more than a flat shim fixes, raise it in OPEN.md before shimming.
7. **E6 §3.6** carries the swapped mock-up diagnoses (section 5, item 2). The lead may annotate E6 or the register.
8. **`tools.md`** (not edited here): add a 2 mm hex key for the VS-100N's saddle locks, if its sheet confirms it; feeler gauges, nut files and a long straightedge if they aren't in another row. Its line "None of these was read by the researchers except Hiscock and Koch", and E6 §2.11's "Not read", no longer hold for this book.
9. **Fender's action figure.** The book's Fender factory spec (2.4–3.2 mm at fret 17) is much higher than the current figure E6 found (1.6 mm) [E6·32, snippet]. E6 already lists opening Fender's KA-02007 in a browser to confirm.
10. **Decked stud height.** Step 6's "leave the studs where the plate sits flat and set the action with the saddles" is a judgement; check it on the real bridge at the mock-up.

## 7. Sources

Dan Erlewine, *How to Make Your Electric Guitar Play Great!*, new edition, Backbeat Books, 2012, ISBN 978-0-87930-998-5. **[read]**, the text copy in `library/`. PDF pages used (printed page = PDF − 12 in the body):

| PDF pages | Topic |
|---|---|
| 6 | edition and imprint |
| 14 | set-up tools |
| 15–21 | evaluating a guitar: relief, twist, alignment, nut, frets, truss rod, radius, bridge |
| 23–24 | stringing Fenders; string angles at the nut |
| 35–36 | fret heights; fretboard radius |
| 57–58 | set-up checklist and measurements |
| 59–64 | truss rods |
| 65–70 | the nut: measuring, slot shape, files, cleaning, lubrication, raising slots |
| 74–77 | lubricated nuts with vibratos; locking nuts; string trees; tuners |
| 81–82 | bridge coupling; Strat saddles |
| 93–103 | Strat vibratos; springs; blocking; modern two-point vibratos; Fender's two-point |
| 106 | Floyd Rose stud heights; return to pitch; new springs |
| 114–115 | Wilkinson VS100G and VSVG |
| 119–124 | bolt-on necks: alignment, pocket finish, screws, shims, reverse shimming |
| 125–131 | intonation and tuning; tuning a vibrato guitar; Buzz Feiten system |
| 133–136 | Fender-style Strat set-up; Ibanez and Floyd Rose set-up |
| 138–141 | pro set-up specs: Strats, Teles, Les Pauls (P-90) |

Project files: `playbooks/after-the-cut/assembly-setup.md`, `electronics.md`, `neck-build.md`, `tools.md`; `research/E6-electronics-assembly-setup.md`, `E4-neck-build.md`, `C2-lutherie-checks.md` (§2.2), `F2-bridge-sourcing-us.md` (F2-2); `<project>/decisions/DECISIONS.md`, `OPEN.md`, `design/parameters.md`; Koch p.167 (checked for the shim). **[read]**
