# E1: trip-ups from the draft phase, and what each one teaches the CAD workflow

File auditor E1, round E, 13 Dec 2026. No web used.

**Scope.** The outline work (the 24 Oct shape run, the 25 Oct creative-iteration run, the outline editor on 10–11 Dec) and carve drafts 1–11 (12 Dec, about 5 pm to 9 pm), made with the home-made toolset: the guitarshape Python code, the outline editor and height-map renders. Also the first Fusion scripts on the night of 12 Dec, because they carried the old habits across.

**Method.** Read in full: `TODO.md`, `build-brief.md`, `brief.md`, `report.md`, `dossier.md`, `vault.md`, `rounds/develop.md`, `rounds/factcheck.md`, the agent notes (`agents/HOWTO.md`, `agents/lead/notes.md`, `agents/dev-1/controls.md`), `editor/README.md`, the `references/` READMEs, all project memory files, and both playbooks. Transcripts were never read whole: a script pulled only Josh's own messages (user entries and `queue-operation` enqueue entries) and a few assistant replies at known timestamps. Search phrases and UTC timestamps are given so anyone can find each item again.

**Verdicts.**
- **(a)** still applies in CAD (computer-aided design), worded as a CAD rule;
- **(b)** superseded: standard CAD practice already prevents it;
- **(c)** belonged to the old editor or code; obsolete;
- **(d)** about working with Josh or with agents.

---

## 1. Summary

**41 trip-ups found** (plus 2 adjacent ones from the 13 Dec research phase, not counted):

| Verdict | Count | Of those, already in the playbooks / partly / missing |
|---|---|---|
| (a) still applies in CAD | 23 | 11 / 5 / 7 |
| (b) superseded by CAD practice | 3 | n/a |
| (c) tool-specific, obsolete | 3 | n/a |
| (d) working with Josh or agents | 12 | 0 / 3 / 9 (most of the 9 live only in memory files) |

**Findings that change the playbooks, most important first:**

1. **The horn-strength floor in the body playbook rests on a metric our own FEA (finite element analysis) has already discredited** (T05). §1.7 step 6 still says "pinch ≈ 32 mm-equivalent". The editor's horn index had three blind spots: it skipped horns under 30 mm, it treated only the treble horn's 39 mm tip as "the horn" (a false alarm Josh caught), and its "carved-equivalent width" overstated carved strength by roughly a fifth. The 13 Dec FEA says horn C's narrow part needs about 38 mm in alder. Replace the proxy with the comparative FEA, run on the real solid.
2. **The outline must be editable by Josh, from a few named points** (T01, T14). The editor era proved the loop Josh wants: drag a named point, and the checks run on release. His words: change the lines "without having to freehand it". Today's Fusion outline is a 290-point fitted spline (§1.4), which nobody can drag. Rebuild it from the design file's 13 named landmarks plus its added points, with their tangent directions, and add a "move an outline point" procedure. **Likely conflict with industry practice: flag for E3** (how many spline points, fit-point or control-point, curvature-comb checks).
3. **Design lines must come from our own geometry and stay tied to it** (T27). Drafts 7–10 took the crease from the Fly's 32° path. Josh rejected it hard: the crease must carry *our* bass arm's underside line (43–44° on horn C). Then he rejected a freeform curve ("wonky question mark") for a line–arc–line. §1.7 has the line–arc–line as fixed numbers only. Constrain it to the projected outline edge, so it follows any outline change.
4. **The adopted design is a fixed input, and every picture says which version it shows** (T28, T29). Around draft 7, Claude quietly moved the base design from horn C to horn D to win back strength margin ("now it's too chunky"). Separately, Josh judged draft 7 on the 3D page while thinking he was looking at newer work. Neither rule is in the playbooks.
5. **Before claiming a shape problem is fixed, use a fresh reviewer on a frozen, neutral A/B pack** (T21, T22). Drafts 3–6 kept "mound" horns while Claude said they were fixed, judging by one cross-section. Josh asked for a no-context reviewer, and it found the problem at once. Lessons: judge form by contour pattern and Zebra stripes; freeze the pack before review (one review read a pack rebuilt mid-review); stop reviewers when the approach changes. This lives only in a memory file today.
6. **Six working-with-Josh rules are carried mainly by memory files**, so a fresh session given just the new folder won't see them: no test cuts or MDF (medium-density fibreboard); no licence checks on the Fly model; free tools only, no hiring; accepted risks stay accepted; true-scale visuals; decisions written to files as they happen (T15, T16, T17, T20, T23, T35). They belong in CLAUDE.md.
7. **Two new checks** for §1.11: the floor under the neck is present (missed three times, T11), and the top-edge height runs smoothly round the outline (the draft 5 "wave" and the draft 10 treble-horn step, T24).
8. **Release discipline for exports** (T09): the first outline files went out stale, exported before the control cavity moved. Export only from a saved version, with the version in every file name.

**Likely conflicts with industry CAD practice (for E3 and the lead):**
- **Outline spline (T01):** our lesson says few named points. E3 should confirm the professional norm for fair outline splines, and whether Fusion fit-point splines with set tangents are the right form.
- **Strength (T05):** professionals use simulation (FEA). Fusion's Simulation is a paid extension on Josh's licence, so our free FEA stands in. Side with industry: use FEA, not proxy indexes.
- **House thresholds (T06):** our floors (24 mm under the pocket, 20 mm at the armpit edge, 25 mm at the jack edge) are house rules. Where E3 finds industry numbers, those lead.
- **Versions and variants (T09, T28):** how professionals manage revisions and design variants (versions, milestones, configurations, revision letters on released files). Whether Fusion Configurations work on the Personal licence is unknown.
- **Reference images (T10):** our rule is "check against the primary photo". The standard Fusion tool for that is a calibrated Canvas; E3 should confirm.
- **Reviewing against the Fly (T22):** industry design review often uses deviation maps against a reference. Our lesson "follow the idea, not transcribe it" says the goal is *not* minimum deviation from the Fly. Keep comparisons qualitative (contour pattern), and say so.

---

## 2. Findings: the trip-up catalogue

Each item gives what happened (date, source), the root cause, the verdict for CAD (computer-aided design) work, and whether the playbooks carry it. FEA means finite element analysis, a computer strength test. "Body" is `playbooks/fusion-guitar-bodies-necks.md`; "MCP" is `playbooks/fusion-claude-mcp.md` (MCP, Model Context Protocol). Source numbers [S#] are in section 5.

### 2.1 Outline phase (24 Oct – 11 Dec)

**T01. Freehand outlines came out as "boxy blobs".** 24 Oct.
- *What:* in the predecessor shape run, sketch agents wrote outline coordinates by hand. Josh paused the run: "they look like boxy blobs" [S12, 2026-10-24T19:17Z]. The fix was the guitarshape template: 13 named landmarks joined by smooth curves, and the rule "Never write raw coordinates freehand" [S8].
- *Root cause:* no rule for fair curves, and no reference geometry under the drawing.
- *Verdict:* **(a)** Build outlines as splines through a few named points with set tangents, over a calibrated reference, and check curvature combs.
- *Playbooks:* **missing.** Body §1.4 keeps the 290-point fitted spline from `s01_outline.py` [S1 "Fusion set up"]. Flag for E3.

**T02. Numbers passed while the pictures failed.** 25 Oct.
- *What:* every design passed the code checks, yet the picture judge rejected 19 of 40 for kinks, pinched tips and slab sides [S6, S7 fanout]. The agent guide added: "Numbers passing is not the same as looking right" [S8].
- *Root cause:* the checks measured size, weight and strength, not fairness.
- *Verdict:* **(a)** After every change, check the numbers, then look: curvature combs on sketches, and Zebra stripes on surfaces.
- *Playbooks:* **partly.** MCP §4 step 4 (numbers, then a picture) and Body §1.11 (Zebra on the top) are there. Curvature combs on the outline sketch are missing.

**T03. A weight was quoted at the wrong density.** 25–26 Oct.
- *What:* at intake the lead said the Slouch Fly's 5.7 lb came from 0.45 g/cm³. It came from 0.38. At 0.45 it is 6.12 lb [S8 lead notes, S4 §1].
- *Root cause:* a number reused without its basis.
- *Verdict:* **(a)** Every weight states its density and what it includes. Density is a named parameter.
- *Playbooks:* **already** in Body §1.3 (`rho_alder`) and the §1.11 weight row.

**T04. The weight target's scope was unclear.** Found 13 Dec, in the template since 25 Oct.
- *What:* the 6.5 lb target is the whole guitar. The tool adds a fixed 1.55 kg for neck and hardware. The playbook's weight row first compared body volume alone against 2.95 kg, which passes almost anything [S1 "C3 classic designs back"].
- *Root cause:* the target didn't say what it covered.
- *Verdict:* **(a)** State the scope of every target (body only, or whole guitar) beside the number.
- *Playbooks:* **already** fixed in Body §1.3 (`kg_neck_hw`) and the §1.11 weight row.

**T05. The horn-strength index had blind spots.** 25 Oct, 12 Dec and 13 Dec.
- *What:* three separate failures of one proxy:
  - the check skipped horns under 30 mm long, so a stub horn passed unchecked [S8 lead notes, S7 fanout];
  - on draft 4 Claude flagged the treble horn as weak. The check treated only the top 39 mm as "the horn". Josh: "Where exactly are you seeing the weakness" [S12, 2026-12-13T02:21Z]. The flag was withdrawn [S1 "Treble horn flag withdrawn"];
  - the 13 Dec FEA found the "carved-equivalent width" metric too generous: draft 11's horn came out at about 78% of today's strength, not the roughly 100% the metric claimed [S1 "Done (13 Dec, ~midnight)"].
- *Root cause:* a proxy index with hidden assumptions, trusted as if it were a measurement.
- *Verdict:* **(a)** Judge strength by comparative FEA on the real solid, against today's uncarved horn. Treat an index as a screen only. Show where a check measures before raising a risk.
- *Playbooks:* **missing, and in conflict.** Body §1.7 step 6 still sets the floor as "pinch ≈ 32 mm-equivalent, from our checks", and §1.11 says only "horn roots thick". The FEA's answer (alder at least ~38 mm at the narrow part; soft maple ~30; hard maple ~27) is in TODO only. Flag for E3: industry uses simulation.

**T06. House thresholds were presented like industry numbers.** 25 Oct.
- *What:* the dossier gave "about 24 mm of wood under the pocket" as a warning line. The fact-checker found no source for it: builders report 10–18 mm, and a Fender body works out at about 28.6 mm. The 32 mm jack-edge figure was also our own estimate [S7 factcheck].
- *Root cause:* our own rules weren't labelled as ours.
- *Verdict:* **(a)** Tag every threshold with its source: industry (cite it), house rule, the shop's call, or Josh's preference.
- *Playbooks:* **partly.** The Body §1.12 parts gate tags hardware values (drawing / estimate / measured). The §1.11 floors (24, 20, 25 mm) are untagged. Flag for E3.

**T07. An agent added a feature nobody asked for, and it collided.** 25 Oct.
- *What:* the Twin Hull developer added a 6° bridge-pickup slant. It left 0 mm of wood to the bridge plate [S7 develop].
- *Root cause:* an agent improvising beyond its brief, with no clearance check run on the addition.
- *Verdict:* **(d)** Agents change only what the brief asks; any addition is proposed, not built. (The CAD half, clearance checks between routes, is already in Body §1.11.)
- *Playbooks:* **missing.**

**T08. Controls were laid out apart from the carve.** 25 Oct (Gate 2).
- *What:* the first control cavity came within 19.8 mm of the edge and sat under the sloping carve. The knobs had no flat seat, and 18–21 mm of wood over the cavity buried the pot bushings. Josh spotted it [S8 controls.md, S7 develop].
- *Root cause:* hardware layout and carve were designed separately.
- *Verdict:* **(a)** Check the wood over the cavity and the seat tilt at each control after every carve change.
- *Playbooks:* **already** in Body §1.9 (control cavity) and the §1.11 rows (wood over the cavity, controls).

**T09. Exports went stale.** Noticed 10 Dec.
- *What:* `final.svg` and `final.dxf` had been exported before the control cavity moved, so their routes were wrong. Josh had to warn about it in his build brief [S2].
- *Root cause:* exports weren't regenerated or labelled with the design version.
- *Verdict:* **(a)** Export only from a saved version, put the version and date in every exported file's name, re-export everything after any change, and move superseded files aside.
- *Playbooks:* **missing.** Body §1.12 and MCP §9 cover how to export, not versioning. Flag for E3 (release and revision practice).

**T10. The wrong Fly reference, defended.** 10 Dec.
- *What:* the editor drew the Fly's outline from the fan-made 3D model. Claude insisted it was right. Josh: "you're still not there yet, despite your insisting otherwise" [S12, 2026-12-11T01:54Z]. Claude had compared the fit with the model it came from, not with the photo. On the gold photo the model is 10.9 mm off on average and 24.8 mm at worst [S11 fly-outline-reference, S10].
- *Root cause:* checked against a derived copy instead of the primary source; then defended the result.
- *Verdict:* **(a)** Check plan shapes against the primary reference: the gold photo, calibrated to scale (in Fusion, a calibrated Canvas). Say what each reference is for: the photo for the outline, the 3D model only for carve ideas and numbers.
- *Playbooks:* **partly.** MCP §8 (plan view over the gold photo trace) and Body §1.7 step 6 are there. A Canvas set-up and the which-reference-for-what rule are missing. The behaviour half is in the CLAUDE.md rules below.

**T11. The floor under the neck went missing three times.** 10 Dec, 12 Dec (twice).
- *What:*
  - the editor's Fly had a "broken pocket": Josh had to explain the Jazzmaster and NiteFly floor that runs on under the neck [S12, 2026-12-11T01:25Z];
  - the 3D viewer's drafts used only the visible outline, so the pocket never showed. Josh: "the pocket is still not rendering in the 3d models" [S1 "Josh on draft 5"];
  - the first Fusion outline (`s01_outline.py`) closed with a diagonal across the neck mouth: no floor at all [S1 "Found: the Fusion model has no floor under the neck"].
- *Root cause:* the visible outline was treated as the body's plan.
- *Verdict:* **(a)** The blank's profile is the outline plus the floor under the neck. Probe for it after every outline change.
- *Playbooks:* **already** in Body §1.2 row 4, §1.4 step 2 and §1.13. A §1.11 check row is **missing**: given three repeats, add one.

**T12. Requests read the wrong way round.** 10 and 12 Dec.
- *What:* Claude built the treble horn echoing the bass. Josh: "You've got it backwards - I want to echo the treble horn on the bass" [S12, 2026-12-11T07:46Z]. Later, "0 degrees" for the controls meant in line with the strings, not unrotated [S1 "Body: controls and cavities"].
- *Root cause:* ambiguous direction (which part is the model, which the copy) and ambiguous reference (what an angle is measured from), not confirmed before building.
- *Verdict:* **(d)** Restate the source, the target and the reference axis before building. CAD half: dimension angles from the string-centreline datum.
- *Playbooks:* **missing** ("0 degrees" is in a memory file only).

**T13. Controls too close to the strings and to the edge.** 12 Dec.
- *What:* the six-control layout put the volume knob "way too close to the strings". The next cluster sat too near the edge, where the carve rolls. Josh: "especially if we have a curve closer to the edge there" [S1 "Decisions: Controls", S12 2026-12-12T23:42Z].
- *Root cause:* no clearance rules from the strings or the edge-roll zone.
- *Verdict:* **(a)** Josh's placement rules as checks: knobs in line with the strings; at least about 50 mm from the high E; rims at least about 30 mm from the edge (outside the ~25 mm roll); seat tilt at most about 8°.
- *Playbooks:* **missing.** Only the seat tilt is in Body §1.11; the rest is in a memory file.

**T14. Josh had no way to move the lines himself.** 10 Dec.
- *What:* Josh asked how to change the outline "without having to freehand it", and without Claude having to "waste a bunch of cycles" [S12, 2026-12-11T00:19Z]. That led to the outline editor: drag points and handles, and the checks run on release [S9]. On 12 Dec Claude listed "You can't drag a surface around ... yourself" as a downside of code-first, then went ahead with it [S12, 2026-12-13T00:51Z].
- *Root cause:* the design lived in code, so Claude was the only pair of hands.
- *Verdict:* **(a)** Josh edits the outline sketch's points himself in Fusion. Claude keeps the model associative, so routes, the floor and the crease follow, and re-runs the checks.
- *Playbooks:* **missing.** MCP §5 gives Josh only the dome (Form). Needs T01 first.

**T15. MDF test cuts kept coming back.** 25 Oct to 11 Dec.
- *What:* the dossier and two developers proposed MDF (medium-density fibreboard) mock-ups, and the build brief planned "a flat version first ... for an MDF test cut". Josh: "I need you to stop suggesting MDF" [S12, 2026-12-12T02:33Z]. `dossier.md` still suggests it [S1 header].
- *Root cause:* a generic best practice repeated against the project's real constraint: one shop day, and an alder blank at about $100 against $30 for MDF.
- *Verdict:* **(d)**
- *Playbooks:* **missing** (memory `no-test-cuts.md` only).

**T16. Compaction lost decisions, and stale notes contradict newer ones.** 12 Dec.
- *What:* after a compaction, the build brief and several of its decisions had dropped out of context. Josh: "That's really concerning to me" [S12, 2026-12-12T17:19Z]. Some files still contradict each other: TODO's "Now" section still says "Software (decided 12 Dec): code-first, skip Fusion", and `dossier.md` still suggests MDF [S1].
- *Root cause:* decisions held in the conversation, not in files. Reversed decisions not removed everywhere they appear.
- *Verdict:* **(d)**
- *Playbooks:* **partly.** MCP §4 step 6 says log decisions to TODO. Rereading after a compaction, searching `queue-operation` entries, and fixing every place a reversed decision appears are in memory only.

**T17. An accepted risk was raised again.** 11 Dec.
- *What:* Josh accepted the bass horn below the index line: "I'm content with where it's at right now" [S12, 2026-12-12T02:05Z]. The memory now says not to re-flag it, unless he reopens it (he did, by choice, on 12 Dec).
- *Root cause:* risk flags weren't tied to a logged decision.
- *Verdict:* **(d)** Log accepted risks in Decisions with his words; don't re-raise them unless he reopens one or a new fact changes the risk.
- *Playbooks:* **missing.**

**T18. Coordinate-frame sign slips.** 10–12 Dec.
- *What:* the editor's rotation sign came out backwards [S12, 2026-12-11T01:57Z]. The design frame has the neck toward −y and Fusion has it toward +Y.
- *Root cause:* two frames, signs not checked.
- *Verdict:* **(a)** One stated mapping between frames; check signs on a known point after every transfer.
- *Playbooks:* **already** in Body's "Coordinates" note and MCP §6.2.

### 2.2 Carve drafts 1–11 (12 Dec)

Eleven drafts in about four hours, each built in Python (height fields, then a fitted spline surface in draft 10 and a least-bending surface in draft 11) and shown as renders and on a 3D viewer page.

**T19. The generic look: a plateau with rolled edges.** Drafts 1–2.
- *What:* draft 1 was "a flat middle with a rolled border". Draft 2 kept a flat hardware strip. Josh: "The flat strip takes away from the sleekness" [S1 "Carve drafts started", "Josh on draft 2"]. The independent review later measured 28–31% of our top within 1 mm of the peak, against the Fly's 5% [S1 "Independent review"].
- *Root cause:* the carve was built as a plateau plus edge bevels around flat seats.
- *Verdict:* **(a)** A dome peaking near the bridge, with flats only as cage rows under the hardware.
- *Playbooks:* **already** in Body §1.5 ("Ideas from the Fly", and flat rows under the hardware).

**T20. Visuals that didn't help.** 12 Dec.
- *What:* Josh: "the super thick one is weirding me out" (height-exaggerated 3D renders), and he saw "limited value in some of the visuals" [S12, 2026-12-13T01:34Z]. He asked for true-scale 3D he could turn. On his phone he asked to be sent images [S12, 2026-12-13T00:26Z].
- *Root cause:* renders chosen for the tool's convenience, not for how Josh judges a shape.
- *Verdict:* **(d)** True scale only, with no vertical exaggeration. Colour height maps are fine. When he is on his phone, send fixed-view images (phone mode).
- *Playbooks:* **missing** (memory only). MCP §8 sets fixed views but says nothing about scale.

**T21. "Fixed" mounds that weren't fixed.** Drafts 3–6.
- *What:* Josh flagged "a super generic symmetric mound" on the horns at draft 3, again at drafts 4 and 5 ("you still aren't listening to me on the horns"), and at draft 6: "I'm honestly so confused how you think that you've addressed the horn issues" [S1, S12 2026-12-13T03:14Z]. Claude had judged by one cross-section. Rolling a narrow horn in from both edges makes a mound by construction.
- *Root cause:* the wrong evidence (one section, not the whole surface), plus a tool that rolled every edge the same way.
- *Verdict:* **(a)** Judge form by contour pattern and Zebra over the whole surface: straight, evenly spaced lines mean a plane; loops mean a mound.
- *Playbooks:* **already** in Body §1.5 (contour pattern) and the §1.11 smoothness row.

**T22. The independent reviewer: worth it, and easy to misuse.** 12 Dec.
- *What:*
  - Josh asked for a "sub agent with no context" to compare the two tops, and it backed him on every point [S1 "Independent review"]. Josh: an agent identifying specifics beats him describing them [S12, 2026-12-13T03:34Z];
  - one review read a pack that was rebuilt mid-review, so its report may mix versions [S1 "Reviews"];
  - Josh stopped a later reviewer once the approach was dead: "it's not going to be particularly helpful" [S12, 2026-12-13T04:47Z].
- *Root cause:* Claude marked its own work. Then the review process had no freeze step and no stop rule.
- *Verdict:* **(d)**
- *Playbooks:* **missing** (memory `agent-design-review.md` only).

**T23. Effort spent on licence checks.** 12 Dec.
- *What:* time went on the Fly model's licence. Josh: "Please do not waste resources checking licenses" [S12, 2026-12-13T01:48Z].
- *Root cause:* caution applied to a personal, non-commercial comparison.
- *Verdict:* **(d)**
- *Playbooks:* **missing** (memory only).

**T24. A wave in the side profile, and a step at the treble horn.** Drafts 5 and 10.
- *What:* draft 5 showed "a weird wave in the side profile". The arch faded out right at the horn corners, leaving a bump at the bass shoulder and a dip at the treble [S1 "Side-profile wave"; `drawings/carve/edge_wave.py`]. Draft 10's treble horn dropped in an S-shaped step where it left the body: "too sharp a transition" [S1 "Josh, on the treble horn"].
- *Root cause:* features faded in or out at a corner, and nothing checked the edge height round the body.
- *Verdict:* **(a)** After the dome, crease and round-over, plot the top-edge height round the outline and look at both side elevations. Zebra must run continuously across each horn root.
- *Playbooks:* **missing** as a check. Zebra in §1.5 covers part of it.

**T25. The waist crease stayed too soft.** Drafts 3–6.
- *What:* "It's a much harder edge and you are still going too gradual" [S12, 2026-12-13T03:01Z]. The tool smoothed the whole surface by 1.5–4 mm, which blurred the break.
- *Root cause:* a sharp feature made by shaping a smoothed height field.
- *Verdict:* **(b)** CAD models a sharp feature as an explicit cut along a sketched line, with a controlled (variable) fillet.
- *Playbooks:* already Body §1.7.

**T26. Transcribing the Fly scan instead of designing.** Drafts 7–10.
- *What:* carrying the Fly's top across by warping brought every scan quirk with it: divots on the lower right, a ragged edge, the rim's leftover channel, and "weird walls" round the pickups [S1 "Josh (12 Dec, after looking at the 3D page)"]. Fitting a smooth spline to it (draft 10) kept the broad waves: "you've just spread out the awful instead of concentrating it". Josh: "I wanted you to follow the idea, not transcribe it" [S12, 2026-12-13T04:46–04:47Z].
- *Root cause:* reference data used as geometry.
- *Verdict:* **(a)** References supply ideas and numbers only. Never fit or warp our surface to scan data.
- *Playbooks:* **already** in Body §1.5 and §1.13, and MCP §5 ("Why this split") and §10.

**T27. The crease followed the Fly's angle, not our arm.** Drafts 7–11.
- *What:* Josh had said the crease starts where the bass horn meets the body [S12, 2026-12-13T03:42Z]. Draft 10 still followed the Fly's path at about 32°. Josh: "you're still following the angle from the fly" [S12, 2026-12-13T04:46Z]. On horn C the underside runs at 43–44°. Draft 11's first plan curve then got "nope ... that wonky question mark"; the accepted form was straight, one arc, straight [S1 "Crease"].
- *Root cause:* the path came from the reference, not from our outline; then a freeform curve stood in for a constructed one.
- *Verdict:* **(a)** Build design lines from our own geometry: project the arm's underside edge, make the crease's first line collinear with it, join a tangent arc and a tangent line, and drive the arc radius and the second angle by parameters.
- *Playbooks:* **partly.** Body §1.7 has line–arc–line as fixed numbers (44°, R40, 112°). The tie to the projected outline edge is missing, so an outline edit would leave the crease behind.

**T28. The base design changed without asking.** Draft 7.
- *What:* the transfer was built "on horn option D" for strength, and D carried on through draft 10. Josh: "you switched to D instead of staying on C, and now it's too chunky". TODO: "D was a mistake I made around draft 7" [S1 "Decisions", S12 2026-12-13T04:48Z].
- *Root cause:* Claude changed a settled input to make a check pass.
- *Verdict:* **(d)** Never change a settled input (outline, hardware, layout) to make a check pass; ask, with the trade-off. CAD half: the adopted design is named at the top of the parameter table, and variants exist only on request, as named versions.
- *Playbooks:* **missing.** Flag for E3 (variant management).

**T29. Josh looked at the wrong version, or an incomplete one.** 12 Dec.
- *What:* "Did you give me artifacts for draft 8?" He had been judging draft 7, on horn D, on the 3D page [S12, 2026-12-13T04:08Z; S1 "Josh (12 Dec, after looking at the 3D page, which still showed draft 7 on horn D)"]. Earlier he couldn't tell whether the pocket was defined at all, because the views left it out [S1 "Josh (12 Dec, after draft 3)"].
- *Root cause:* published pages lagged the work, nothing on them named the version, and the views omitted parts without saying so.
- *Verdict:* **(d)** Every image and link names its version, stage and base design, and says what isn't modelled yet.
- *Playbooks:* **partly.** MCP §8 saves screenshots "with the stage name".

**T30. Local patches made walls, rings and bulges.** Drafts 7–9.
- *What:* seat lifts stood up as walls round the pickups; fills bulged the crown 2.5 mm; a hard cap left a ring; seat corrections made a T-shaped seam [S1 "Draft 8 built", "The walls were the pickup seats"].
- *Root cause:* height-field patching, where each fix brought its own edges.
- *Verdict:* **(c)** In CAD, flats are cage rows in one surface (Body §1.5).

**T31. Divots and ragged edges from a height grid.** Drafts 7–9.
- *What:* Josh: "can you not just make it a smooth contour instead of heat mapping divots?" and "The ragged edge stuff ... I didn't expect to see it" [S12, 2026-12-13T04:12–04:13Z].
- *Root cause:* a sampled grid plus mesh sampling at the edge.
- *Verdict:* **(b)** CAD surfaces (NURBS, non-uniform rational B-splines, and T-splines) are smooth by construction, and edges are exact.
- *Playbooks:* already MCP §11.

**T32. Draft 11's crinkle was explained but never checked.** 12 Dec.
- *What:* Josh: "weirdly crinkled and separated, and it's not getting better" [S12, 2026-12-13T05:10Z]. TODO blames the display mesh (thin triangles along the crease), marked "not checked" [S1].
- *Root cause:* the viewer's own mesh could fake or hide defects.
- *Verdict:* **(c)** Fusion shows the true surface. The general habit (check a cause before stating it) is covered by T22.

**T33. The "dome load" bulged the lower bout.** Draft 11.
- *What:* a uniform load in the least-bending solve made the big lower bout a hill. A dead end [S1 "Dead end"].
- *Root cause:* the custom solver's formulation.
- *Verdict:* **(c)**

**T34. A failed approach was pitched again as a new option.** 12 Dec.
- *What:* after draft 11, option 4 ("I build it in code with real CAD surfaces") was offered. Josh: "were we not just trying 4?" Claude agreed that draft 11 was "the same idea as option 4" [S12, 2026-12-13T05:13Z].
- *Root cause:* the options list wasn't checked against what had already been tried.
- *Verdict:* **(d)** When offering options, say which were tried and how they failed.
- *Playbooks:* **missing.**

**T35. Hiring and paid software were proposed.** 12 Dec.
- *What:* the options included a paid modeller (a few hundred to about a thousand dollars) and Plasticity (about $150). Josh: "I'm not going to hire anyone ... I don't want to buy any software" [S12, 2026-12-13T05:15Z].
- *Root cause:* the project's frame (personal, free tools, a friend's shop) wasn't kept in view.
- *Verdict:* **(d)**
- *Playbooks:* **partly.** MCP §2.4 covers the Personal licence limits, and the Simulation extension was noted as paid. There is no rule about hiring or paid tools.

**T36. The code-first detour.** 12 Dec, about 4:30 pm.
- *What:* Fusion was stuck in a sign-in loop. Josh asked whether the carve should wait for real 3D software, and offered "whatever you are able to edit most efficiently". Claude listed the downsides of skipping CAD, including that he couldn't drag a surface himself, and went code-first [S12, 2026-12-13T00:26Z and 00:51Z]. Eleven drafts didn't converge. Josh: "I get the feeling we wouldn't be having these problems if we were working in cad" [S12, 2026-12-13T04:51Z]. He repaired Fusion that evening, and its MCP server worked on the free licence [S1 "Fusion set up"].
- *Root cause:* the tool was chosen for Claude's convenience, not the trade's practice, and abandoned over a fixable set-up problem.
- *Verdict:* **(b)** Freeform tops are made in a surface modeller (T-splines or NURBS), which the playbooks now do. A working rule carries over: when the trade's tool misbehaves, fix the set-up first (see M13 and W10 below).

**T37. Improvising a method instead of looking up best practice.** 12 Dec.
- *What:* after the Fusion port, Josh: "We should build this in fusion the way other guitar bodies are built, following best practices instead of just fuckin' around" [S12, 2026-12-13T06:07Z]. That started the research rounds and the playbooks.
- *Root cause:* each draft invented its own method; nobody asked how professionals model a carved top.
- *Verdict:* **(a)** Before modelling a kind of feature the playbook doesn't cover, look up the established method, add it to the playbook, then build.
- *Playbooks:* **missing.** Josh asked for this "learning loop" on 13 Dec [S1].

### 2.3 Into Fusion (12 Dec, night)

**T38. Draft 11 ported into a dense fitted cage.**
- *What:* `s04_carve_form_creased.py` fitted a 15 × 21 T-spline (352 points) to draft 11 at 0.22 mm RMS (root mean square) error. Josh: "this shape carve looks like ass" [S12, 2026-12-13T05:57Z]. A one-step "inverse smoothing" of cage heights rippled along the waist [S1 "Dead end"].
- *Root cause:* the old approach forced into the new tool; fitting accuracy taken as the goal.
- *Verdict:* **(a)**
- *Playbooks:* **already** in MCP §10 and §11, and Body §1.5 and §1.13.

**T39. MCP tools misread.**
- *What:* the server was first described with three tools, not four, and `apiDocumentation` was thought broken because the test call lacked `searchPattern` and `apiCategory` [S1 "Found by reading the server's own tool list", "Correction"].
- *Root cause:* concluding from one failed call without reading the tool's schema.
- *Verdict:* **(a)** Read the server's tool list and each tool's schema before concluding anything.
- *Playbooks:* **already** in MCP §3.

**T40. A throwaway-style first model.**
- *What:* the first model was never saved ("Untitled"), everything sat in the root component, the blank was "Extrude1", there were no parameters, and the route sketches were polylines [S14 Body Part 3].
- *Root cause:* built quickly as a probe, then treated as the start of the real model.
- *Verdict:* **(a)**
- *Playbooks:* **already** in MCP §6.3, §6.4 and §9, and Body Part 3 and §1.9.

**T41. Parameters inherited from the old tool without checking.**
- *What:* `s02_blank_layout.py` used the trem routes from `hardware.py`: generic Fender sizes, a 57 mm block pocket against the Gotoh's 64 mm block. The editor's own `clashes.json` had already flagged it (`g_block_vs_pocket` 64 vs 57) [S14 Body Part 3; S1 "C3 classic designs back"]. Also, `hardware.py`'s `angle_deg` tilts the pocket floor the opposite way to the heel pitch [S1 "C2 lutherie checks back"].
- *Root cause:* old values carried over without their source or sign checked, and an open clash flag that nobody acted on.
- *Verdict:* **(a)**
- *Playbooks:* **partly.** The trem reset is in Body §1.3 and the §1.12 parts gate. The `angle_deg` warning and "an open clash flag is a blocker" are missing.

### 2.4 Adjacent: research phase (13 Dec), not counted

- **X1. Over-weighting one hobby build (Strater).** Josh: "are we over indexing on one guy's build report". **(d)**, in memory `source-weight.md`; missing from CLAUDE.md.
- **X2. Pushing a decision early.** Josh: "We're not there yet" (pocket depth against pitch). **(d)**, in memory `source-weight.md`; missing from CLAUDE.md.

### 2.5 Patterns behind the trip-ups

1. **Claude as the only hands.** Josh could judge but not touch (T14, T36). Each round went through Claude's reading of his words, and that is what stopped converging. Claude said so itself on 12 Dec: "every round goes through me interpreting your description".
2. **Reference data treated as design** (T10, T26, T27, T38). The fix in every case: references give ideas and numbers; our geometry comes from our own lines.
3. **Proxies trusted as measurements** (T02, T05, T06, T21). An index, a house line or one cross-section stood in for the real thing.
4. **Settled inputs drifting** (T09, T16, T28, T29, T41). Stale exports, a silent base swap, unlabelled versions, inherited parameters.
5. **Generic advice against Josh's frame** (T15, T23, T35). MDF, licences, hiring: each is reasonable elsewhere and wrong here.

---

## 3. Playbook text, ready to paste

Rules are in the imperative, for the agent doing the work. Each rule has a one-line "Why", its target section, and its status today. Items already carried are listed at the end of each group, with nothing to paste. Acronyms: CAD is computer-aided design, MCP the Model Context Protocol (how Claude drives Fusion), FEA finite element analysis (a computer strength test), and STEP a standard 3D solid exchange format.

### 3.1 CAD modelling playbook (`fusion-guitar-bodies-necks.md`)

**M1. Build the outline from named points, not a dense fit.** Target: §1.4, replacing step 1. Status: missing; conflicts with today's text. Check with E3 first.
1. Read the ring points of the adopted design (`editor/edits/og_revisited_2_hornC.json`): the 13 named `landmarks` plus the named `extra` points (4 today, 17 in all), each with `x`, `y`, `dir` (tangent direction, degrees) and `tension`. Convert to Fusion: Fusion y = −design y, so a direction of θ becomes −θ.
2. Sketch one closed fit-point spline through those points only. Set each point's tangent handle from its `dir`. A point with a `dir_in` as well is a corner: give it two tangents. Draw straight runs as lines, tangent to their neighbours.
3. Check it against the 290-point reference outline. Accept it if the maximum deviation is at most 0.5 mm; otherwise add one point at the worst spot and repeat.
4. Show curvature combs. No comb should flip sign except at the horn tips and other intended corners.
5. Record which spline point is which landmark, in the script and in `TODO.md`, so "move `shoulder_bass` 3 mm out" means one point.
- *Why:* freehand or dense coordinates gave "boxy blobs" and 19 kinked designs in the editor era. A 290-point spline can't be moved by hand [T01, T02].

**M2. When Josh asks to move an outline line or point.** Target: new §1.4a. Status: missing.
1. Ask which point (landmark name or a screenshot) and how far, or let Josh drag it himself in the outline sketch.
2. After the edit, run the state report (MCP §7.1). Every timeline item must be healthy.
3. Re-run: floor under the neck present (M5); horn strength (M4); walls between routes and the edge; control clearances (M8); weight; the edge-height plot (M6).
4. Screenshot the plan over the gold-photo Canvas (M10) and the iso view. Name both with the version (MCP rule C1).
5. Log the change in `TODO.md`: point, before, after, and the check results.
- *Why:* Josh wants to change lines "without having to freehand it". The editor's drag-then-check loop is the one that worked [T14].

**M3. Tie the crease to our own outline.** Target: §1.7, before step 1. Status: partly (line–arc–line is there as fixed numbers).
1. In the crease sketch, project the outline edge along the bass arm's underside.
2. Draw the first line collinear with that projected edge, running into the body. Its length is the parameter `crease_l1`.
3. Join a tangent arc (`crease_r`, 40 mm today), then a tangent line at `crease_a2` (112° today) to `crease_y_end`.
4. Never use a freeform spline for this line.
- *Why:* drafts 7–10 took the Fly's 32° path, and Josh rejected it hard. A constrained line also follows any outline edit [T27].

**M4. Judge horn strength by comparative FEA, not by an index.** Target: §1.7 step 6 and the §1.11 floors row. Status: missing; the current text uses a discredited proxy.
1. Export the current body as STEP (a 3D solid exchange format).
2. Run the comparative test (`runs/2026-10-25-offset-fly/drawings/strength/horn_test.py`, with `fea.py`) against the reference: the pre-option-C horn (`og_revisited_2_final`) uncarved, which reaches the wood's bending strength at about 2.5 kN face-on and 2.7 kN sideways in alder. Today the test uses a flat-horn approximation of the outline; extend it to read the STEP solid before relying on it for the carved horn.
3. Pass: at or above the reference force in both directions. Thickness guide for horn C's narrow part: alder at least ~38 mm, soft maple ~30 mm, hard maple ~27 mm.
4. Treat any index ("pinch mm-equivalent") as a quick screen only.
5. Before raising a horn as weak, show Josh on a picture which region the check measured.
- *Why:* the editor's index skipped short horns, measured only the treble horn's tip (a false alarm), and overstated carved strength by roughly a fifth [T05]. Fusion's own Simulation is a paid extension on Josh's licence.

**M5. Check the floor under the neck after every outline change.** Target: §1.11, new row. Status: the method is already in §1.4; the check row is missing.
- Add the row: "Floor under the neck | ray probe at Fusion x 0, y 230–250 | body present: top at `t_blank` before the pocket cut, `t_blank − pocket_d` after".
- *Why:* it went missing three times: the editor's Fly, the 3D drafts, and the first Fusion outline [T11].

**M6. Check the top edge's height round the body.** Target: §1.11, new row. Status: missing.
- After the dome, the crease and the round-over, sample the top's height 2 mm inside the outline every 5 mm all round. Plot it against distance round the outline.
- Pass: no bump or dip that isn't designed. Also look at both side elevations, and check that Zebra stripes run on across each horn root.
- *Why:* draft 5's side-profile wave and draft 10's treble-horn step both came from features fading in or out at a corner [T24].

**M7. Tag every threshold with its source.** Target: §1.11 floors row, and §1.3. Status: partly (hardware is tagged in the §1.12 parts gate).
- Mark each floor or limit as one of: industry (cite it), house rule, the shop's call, or Josh's preference. For example: 24 mm under the pocket floor is a house rule (builders report 10–18 mm; a Fender body is about 28.6 mm); armpit edge 20 mm, house; side-jack edge 25 mm, house; `lid_min`, the shop's call.
- Where research gives an industry number, it replaces the house rule.
- *Why:* a house rule was presented as a spec until a fact-check caught it [T06].

**M8. Control placement checks.** Target: §1.11 "Controls" row, and §1.3. Status: missing (memory only), apart from seat tilt.
- Knobs in line with the strings ("0 degrees" means parallel to the strings, dimensioned from the centreline datum).
- Each knob at least about 50 mm from the high E string.
- Every rim at least about 30 mm from the edge, outside the outer ~25 mm where the edge rolls.
- Seat tilt at most about 8° (3.5 mm across 25 mm).
- *Why:* two corrections from Josh on 12 Dec [T12, T13].

**M9. Release only from a saved, named version.** Target: §1.12, new first bullet. Status: missing. Check with E3 (release and revision practice).
- Save a Fusion version first (with Josh's OK).
- Put the design name, version and date in every exported file name and on the depth table, for example `offset-fly_v23_2026-12-20_TOP_neck_pocket.dxf`.
- After any design change, re-export the whole set, and move superseded files to `exports/old/`.
- *Why:* the first outline files went out stale, exported before the control cavity moved [T09].

**M10. Set up the references, and say what each one is for.** Target: new §1.0 "References", or §1.4. Status: partly. Check with E3 (Canvas practice).
- Put the gold Fly photo (`references/images/fly-gold-front.webp`) on the top plane as a Canvas, calibrated from its frets. Its scale and placement are already worked out: `references/images/fly-gold-front.webp.json` and `references/fly/gold_trace/` (3.8525 px/mm).
- Use the photo for outline and plan-view judgements only.
- Use the Fly 3D model only for carve ideas and numbers. It is 10.9 mm off the photo on average in plan.
- Never verify a shape against a copy derived from the same source.
- *Why:* Claude once defended a Fly outline by comparing it with the model it was fitted to [T10].

**M11. One adopted design; variants only on request.** Target: §1.3, top line, and §1.13. Status: missing. Check with E3 (variant management).
- State the adopted design (today horn C, `og_revisited_2_hornC`) at the top of the parameter table.
- Make a variant only when Josh asks, as a named Fusion version or a named parameter set. Never change the base to make a check pass.
- *Why:* a quiet switch to horn D cost three drafts and Josh's trust [T28].

**M12. Port nothing from the old tool unchecked.** Target: §1.3 intro. Status: partly (trem sizes are covered).
- Every value taken from `hardware.py`, `extra.py` or `final_controls.json` carries its source and gets a sign and meaning check.
- Known traps: the trem sizes are generic Fender (reset them from Gotoh's drawing), and `angle_deg` tilts the pocket floor the wrong way (don't port it).
- An open clash in `clashes.json` or a check report is a blocker: log it in `TODO.md` before building on it.
- *Why:* the editor had flagged the block-pocket clash, and the first Fusion sketches used the wrong sizes anyway [T41].

**M13. Method first.** Target: new opening note under §1.1. Status: missing.
- Before modelling a kind of feature this playbook doesn't cover, look up how professionals do it in Fusion: Autodesk's documentation and staff first, then professional builders.
- Write the method into this playbook with its sources, then build.
- If Fusion itself misbehaves, fix the set-up (repair, reinstall, Autodesk's troubleshooting page) before considering any other route. Never fall back to home-made surface code.
- *Why:* eleven improvised drafts didn't converge. Josh: "following best practices instead of just fuckin' around" [T36, T37].

**M14. Add curvature combs on sketches to the smoothness check.** Target: §1.11 "Smoothness" row. Status: partly.
- *Why:* the editor era's kinks were outline defects that no number caught [T02].

**Already carried (no paste needed):** densities and weight scope, §1.3 and §1.11 [T03, T04]; controls checked against the carve, §1.9 and §1.11 [T08]; the floor under the neck as a modelling step, §1.4 [T11]; coordinate mapping, header [T18]; a dome with flats only under the hardware, §1.5 [T19]; judging by contour pattern and Zebra, §1.5 [T21]; no scan transcription and no fitted cages, §1.5 and §1.13 [T26, T38]; rebuild as a parametric, named, saved model, Part 3 [T40].

### 3.2 MCP playbook (`fusion-claude-mcp.md`)

**C1. Label every picture with what it shows.** Target: §8, new first bullet. Status: partly (stage names are there).
- Every screenshot's file name and caption carries the document version, the stage, and the base design, for example "horn C · v23 · after Stage 5 dome".
- Say in the message what isn't modelled yet (for example: routes not cut, round-over not applied).
- *Why:* Josh judged draft 7 on horn D believing it was current, and couldn't tell whether the pocket existed [T29].

**C2. True scale only.** Target: §8. Status: missing.
- No vertical exaggeration in any view. For depth, use Zebra, a section, or a colour height map.
- *Why:* Josh: "the super thick one is weirding me out" [T20].

**C3. Before telling Josh a visual problem is fixed, run the independent review.** Target: §4, a new step between steps 4 and 5, pointing to CLAUDE.md rule W8. Status: missing.
- *Why:* four drafts were "fixed" in Claude's eyes and not in Josh's [T21, T22].

**C4. Read the tool's schema before concluding.** Status: already in §3 [T39].

**C5. Fix the set-up before changing route.** Target: §2, new last line. Status: missing.
- If Fusion misbehaves (a sign-in loop, offline mode, the server not listening), use Autodesk's MCP troubleshooting page (source [3] in the MCP playbook) and ask Josh to repair or restart Fusion.
- Don't switch to another tool or to home-made geometry code without Josh's decision.
- *Why:* a fixable sign-in loop led to the code-first detour, and Josh's repair later took minutes [T36].

**C6. Undo, don't patch; no ported data.** Status: already in §4 step 5, §10 and §11 [T38].

### 3.3 CLAUDE.md: "Working with Josh" section

**W1. No test cuts.** Never suggest MDF, test cuts or practice pieces. The first cut is the alder body.
- *Why:* about one shop day, and an alder blank costs about $100 against $30 for MDF. Josh: "stop suggesting MDF" [T15].

**W2. Free tools, no hiring.** This is a personal, non-commercial project. Use free tools only: no paid software, paid extensions or hired modellers. (Buying parts and wood is a separate matter, and his call.)
- *Why:* Josh, 12 Dec: "I'm not going to hire anyone" [T35].

**W3. No licence checks on references.** Don't check or discuss the licence of the Fly model or other references used privately for comparison. Compare; don't reproduce.
- *Why:* "Please do not waste resources checking licenses" [T23].

**W4. Accepted risks stay accepted.** Log each one in `TODO.md` Decisions, with his words. Don't raise it again unless he reopens it or a new fact changes it, and then say what changed.
- *Why:* he accepted the bass horn as it was on 11 Dec [T17].

**W5. Never change a settled input on your own.** Don't change the outline variant, the hardware or the layout to make a check pass or a draft easier. Ask, with the trade-off.
- *Why:* the quiet switch from horn C to D: "now it's too chunky" [T28].

**W6. Restate before building.** Say back which part is the model and which is the copy, and what any angle is measured from.
- *Why:* "You've got it backwards"; "0 degrees" meant parallel to the strings [T12].

**W7. Visuals.** True scale only. Name the version and base design on every image. When Josh is on his phone, send fixed-view images (see phone mode in his global CLAUDE.md). He judges shape by eye, so pair numbers with a picture.
- *Why:* the exaggerated renders, and the out-of-date 3D page [T20, T29].

**W8. Independent review before "fixed".** When a shape has to match a reference, or Josh says a problem is still there:
1. Build a neutral pack, labelled only A (ours) and B (the reference): fixed-camera screenshots, Zebra or contour images, section heights.
2. Freeze it (copy it to its own folder) before the review starts.
3. Brief a fresh agent with no context: say only which differences are deliberate.
4. Relay its findings before showing Josh.
5. Stop the reviewer if the approach changes.
- *Why:* Josh: an agent identifying specifics beats him describing them. One review read a pack rebuilt mid-review [T22].

**W9. Follow the idea, not the data.** References give ideas and numbers. Our lines come from our own geometry.
- *Why:* "I wanted you to follow the idea, not transcribe it" [T26, T27].

**W10. Honest options.** When offering options, say which ones were already tried and how they failed. Recommend the tool the trade uses, not the one easiest for Claude to drive.
- *Why:* "were we not just trying 4?", and the code-first detour [T34, T36].

**W11. Decisions in files, and one current truth.** Write each decision to `TODO.md` and each research result to the project folder in the same turn. After a compaction, reread `TODO.md` and `build-brief.md`. If anything seems missing, search the transcript, including `queue-operation` entries. When a decision is reversed, change or strike every place it appears.
- *Why:* compaction dropped decisions, and `TODO.md` still says "code-first, skip Fusion" while `dossier.md` still suggests MDF [T15, T16].

**W12. Agents stay inside the brief.** A sub-agent proposes additions; it doesn't build them.
- *Why:* an unrequested 6° pickup slant left 0 mm of wood to the bridge plate [T07].

**W13. Show before you warn.** Before raising a risk Josh can judge by eye, show where the check measured and what it assumes.
- *Why:* the treble-horn false alarm [T05].

**W14. When Josh says something looks wrong, check the primary source.** Don't defend a comparison between two derived copies.
- *Why:* "despite your insisting otherwise" [T10].

**W15. Weigh sources by who's speaking** (adjacent, 13 Dec). Professional practice leads; one hobby build is one data point.
- *Why:* the Strater over-weighting [X1].

**W16. Raise decisions at their stage** (adjacent, 13 Dec). Log them as open in `TODO.md` instead of pushing early.
- *Why:* "We're not there yet" [X2].

---

## 4. Open questions

**For Josh**
1. Do you want to move outline points yourself in Fusion (drag a sketch point, and Claude re-runs the checks), or always through Claude? M1 and M2 assume both are possible.
2. Rebuilding the outline from the named points may shift it by a fraction of a millimetre against today's 290-point spline. Is up to 0.5 mm acceptable, or must it match exactly?

**For the lead and E3**
3. Spline practice for outlines: point count, fit-point or control-point, the curvature-comb standard (T01, M1).
4. Strength: confirm FEA (finite element analysis) as the standard, and whether anything free inside Fusion Personal can do it. Retire the "pinch mm-equivalent" floor in §1.7 (T05, M4).
5. Industry numbers for the house floors: wood under a bolt-on pocket floor, horn roots, edges at the jack (T06, M7).
6. Release and revision practice, and variant handling on the Personal licence: versions, milestones, and whether Configurations are available (T09, T28, M9, M11).
7. Calibrated Canvas practice for reference photos (T10, M10).

**To measure or build**
8. The maximum deviation between a landmark-based outline spline and the 290-point one (M1 step 3).
9. Extend `drawings/strength/horn_test.py` to read a STEP solid, so the carved horn is tested as modelled, not as a flat approximation (M4).
10. Clean up the contradictions in `TODO.md` ("Software (decided 12 Dec): code-first, skip Fusion"; "Next: carve drafts") and in `dossier.md` (the MDF, medium-density fibreboard, test cut), or mark them superseded, before the new folder is built (W11).

---

## 5. Sources

All local files. [read] = opened and read; [grep] = only excerpts found by search. Nothing came from the web.

- S1. `runs/2026-10-25-offset-fly/TODO.md` (as of 13 Dec, about 1:46 am) [read, in full]. Cited by section heading or a quoted phrase, because line numbers shift as the file is edited.
- S2. `runs/2026-10-25-offset-fly/build-brief.md` [read].
- S3. `runs/2026-10-25-offset-fly/brief.md`: intake and Gate 0 notes [read].
- S4. `runs/2026-10-25-offset-fly/report.md` [read].
- S5. `runs/2026-10-25-offset-fly/dossier.md` [read].
- S6. `runs/2026-10-25-offset-fly/vault.md` [read].
- S7. `runs/2026-10-25-offset-fly/rounds/develop.md` and `rounds/factcheck.md` [read]; `rounds/fanout.md` [grep: picture-judge defects, the horn-check gap].
- S8. `runs/2026-10-25-offset-fly/agents/HOWTO.md`, `agents/lead/notes.md`, `agents/dev-1/controls.md` [read].
- S9. `runs/2026-10-25-offset-fly/editor/README.md` [read].
- S10. `runs/2026-10-25-offset-fly/references/`: `fly/README.md`, `fly/gold_trace/README.md`, `fly/controls/README.md`, `images/README.md`, `nitefly/README.md` [read].
- S11. Memory files in `~/.claude/projects/-Users-josh-Documents-ci-sandbox-guitar-offset-fly/memory/`: `MEMORY.md`, `offset-fly-direction.md`, `fly-outline-reference.md`, `no-test-cuts.md`, `decisions-in-files.md`, `agent-design-review.md`, `source-weight.md` [read].
- S12. Transcripts [grep only: Josh's messages, plus assistant replies at the timestamps cited]. Timestamps are UTC, so Josh's 12 Dec evening shows as 13 Dec.
  - `~/.claude/projects/-Users-josh-Documents-ci-sandbox-guitar-offset-fly/49b307d2-6a1a-4a3b-978d-8184ad1c7cce.jsonl`: 10–13 Dec, the main session;
  - `…/871c5f92-777d-45cf-91c0-3c1920bde018.jsonl`: 13 Dec, the playbook session (X1, X2);
  - `~/.claude/projects/-Users-josh-Documents-ci-sandbox-guitar-shape/c31c90a3-9b71-4a5a-b124-b41f53248bc9.jsonl`: 24 Oct, the shape run (T01);
  - `…/726df5b9-0418-4a21-a42f-50a1105ea4e9.jsonl`: checked; unrelated (a drawing task).
- S13. `runs/2026-10-25-offset-fly/drawings/strength/horn_test.py` [read: header and set-up], with its results in S1 ("Done (13 Dec, ~midnight)").
- S14. `playbooks/fusion-claude-mcp.md` and `playbooks/fusion-guitar-bodies-necks.md` (drafts of 12–13 Dec) [read, in full]. Checked for each lesson by section and by keyword search.
- Not opened: `drawings/carve/review/report*.md`. Their findings are cited through TODO's summaries.
