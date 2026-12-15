# New guitar project (P1)

A new guitar is a new **project folder**, not a new repo. The core (playbooks, research, tools, Fusion scripts) is shared by every guitar. Each guitar gets its own `projects/<name>/`, copied from `project-template/` in the core [D-072]. Autodesk Fusion has no design-template command, and a Save As copy keeps references to the original, so **the template is scripts plus data in git** [E3·22, E3·18]. Plugin users who don't have this repo copy `${CLAUDE_PLUGIN_ROOT}/project-template/` into their own working folder.

A variant of an existing guitar isn't a new project: a different part is P11, and a different scale, thickness or wood is P12 (`playbooks/body/changes.md`).

## What's shared, and what each guitar has

| Shared core (`plugins/fusion-luthier/`) | Each guitar (`projects/<name>/`) |
|---|---|
| `playbooks/` (method), `research/` (evidence, IDs, superseded register) | `PROJECT.md` (brief and rules), `STATUS.md` |
| `tools/`, `fusion/lib/`, `fusion/checks/`, `fusion/scripts/` (stage scripts, driven by the project's parameters) | `design/parameters.md` (names from the template; values its own), `design/outline/`, `design/references/` |
| `library/` at the repo root (books, never tracked) | `decisions/`, `parts/`, `shop/`, `fusion/state/`, `fusion/shots/` |

Test projects, such as the Telecaster accuracy test [D-074], go in `projects/_scratch/<name>/`, which is never committed.

## P1. Start a new guitar project

**When:** "start a new guitar"; "the next build"; "use this as a template".
**Reads:** this file; `playbooks/README.md`; `playbooks/body/method-timeline.md`; `<project>/decisions/DECISIONS.md` (for the topic numbering).

1. **Confirm it's a new guitar,** and agree a short folder name (kebab-case). If it's really a change to an existing guitar, go to P7–P12 instead.
   Done when: the name is agreed, and whether it's a real project or a test project.
2. **Copy the template.** Copy `project-template/` to `projects/<name>/`, or to `projects/_scratch/<name>/` for a test.
   Done when: the folder exists, with `PROJECT.md`, `STATUS.md`, `decisions/`, `design/`, `parts/` and `shop/`.
3. **Take the parameter names from a worked project.** Copy the rows of `projects/offset-fly/design/parameters.md` into the new project, keep the names and units, and clear the values and sources to "unset". The scripts and playbooks use those names [E3·1].
   Done when: every name exists, and none still carries the old guitar's value.
4. **Write the brief** in `PROJECT.md` from Josh's description: body style, wood, neck, bridge, pickups, controls, and the rules for this build.
   Done when: Josh has read it and said yes.
5. **Ask Josh the intake questions** in plain text, with no buttons, since he must type the answers:
   - the idea, and the reference guitars;
   - scale; neck joint and heel; bridge; pickups; controls and jack;
   - body wood and thickness; finish;
   - who makes what (the neck by hand, or partly on the CNC, computer numerical control, router);
   - The shop: machine axes, software, the files it takes, and the cutters it stocks (they set the tightest corners the outline may have; D-106 on offset-fly);
   - hardware already owned;
   - the weight target, and whether it's for the body or the whole guitar [E1-T04];
   - which way-of-working decisions carry over (D-001 to D-019: no test cuts, free tools, save only when told, and so on; and who shapes freeform parts: offset-fly moved from "Josh sculpts" (D-007) to "Claude roughs it in from his description" (D-108));
   - dates.

   Done when: Josh has answered, or said "later", for each.
6. **Record the answers as decisions** (P33). Keep `DECISIONS.md`'s topic numbering: the outline is D-030, the bridge D-050, the pickups D-051, the scale D-061, and so on. Then the playbooks' citations point at the new guitar's equivalent decision. Copy the way-of-working rows Josh carries over, under their IDs. Unanswered or deferred items go in `OPEN.md`, each with its "deferred until" [D-010].
   Done when: every answer is a decision row or an OPEN item.
7. **Get the outline from an approved source:** Josh's drawing, or a trace on a reference photo calibrated to a known length (the frets, say). Never trace from a derived 3D model [D-031, E1-T10].
   - Shape it as named points with tangent directions and tensions, in the outline editor (the offset fly's sandbox run, `archive/README.md`), whose checks run on release [E1-T14]. Its tools stay there; copying `editor/` and `template/guitarshape/` into `tools/` is Josh's call.
   - Save `<project>/design/outline/design.json`, `outline.dxf` and `body-profile.dxf`. Include the floor under the neck if the joint has one [E1-T11].
   - Check it exactly with `tools/outline/hobby.py` (the editor's curve maths in plain Python): smooth, with no bend the design doesn't mean; outside corners at least `outline_min_r_out` and inside curves at least `outline_min_r_in`, from the shop's cutters. Then `python3 tools/outline/hobby.py nurbs <design.json> <outline-nurbs.json>` writes the exact curve S4 builds in Fusion [D-104, D-106 on offset-fly; tested 2026-12-14].
   - Frame: x = 0 on the strings, y = 0 at the scale point, the neck toward −y.

   Done when: the files exist (`design.json`, both DXFs, `outline-nurbs.json`), `hobby.py` finds no unintended bend and no corner under the minimums, and Josh approves the outline on the photo or drawing.
8. **Collect the hardware drawings:** each maker's dimension drawing in `<project>/parts/drawings/`, with URL and date. Enter each value in `<project>/design/parameters.md`, tagged "drawing", "estimate" or "measured", and add a row to `<project>/parts/parts-list.md` (P17) [D-022].
   Done when: every hardware parameter has a value and a status.
9. **Run the lutherie checks on paper, before modelling the carve.** On the offset fly, three conflicts (the stack-up, the vibrato routes, the toggle's lid) surfaced only after eleven drafts [C2-S1, C2-S2, C2-S3]. From the parameters and outline alone, work out:
   - the stud line, and the saddle envelope;
   - the string-height stack-up;
   - the pickup floor windows;
   - the wood over the cavity at each control;
   - drill access for each wire channel;
   - balance (P15), and horn strength in the editor's outline (P8).

   Use the P14 formulas (`playbooks/body/checks.md`).
   Done when: each is reported, and every conflict is a decision or an OPEN item.
10. **Set the flex ranges** in `<project>/design/parameters.md` for the parameters Josh expects to change [E3·4]. Claude sets the ranges from the design file; they're test settings, not design choices (D-103 on offset-fly).
    Done when: each listed parameter has `flex_min` and `flex_max`.
11. **Send the shop questions early** (P19).
    Done when: Josh has the list to send.
12. **Make the Fusion design** with P34 step 0 (`playbooks/body/method-timeline.md`). Count Josh's editable documents first: Personal allows 10 [E3·13]. Josh names the project and the design; record them as `fusion_project` and `fusion_doc` in `<project>/design/parameters.md`. With his OK, a script creates the project and a new **Hybrid design** in mm (the new-design default) and saves it under that name (P34 step 0.3) [E3·9, D-008; tested 2026-12-13]. Run the first-session tests in an unsaved scratch design if this Fusion install hasn't passed them.
    Done when: the saved, empty design is open, its name equals `fusion_doc`, and STATUS names it.
13. **Build it** in timeline order, stage S1 to S15 (`playbooks/body/method-timeline.md`), each stage through P3, with the flex test after each. Stage S2 creates the `Neck` component with the rest. The neck's root layouts, `LAYOUT_neck_side` and `LAYOUT_neck_plan`, come with P21 (`playbooks/neck/model.md`); they share `LAYOUT_neck_joint` with the pocket [E3·4].
    Done when: P14 passes on the finished body, apart from rows waiting on parts or the shop.

**Log:**
- in the new repo's `<project>/decisions/log/YYYY-MM.md`: the template tag it started from, and the decisions recorded;
- `<project>/STATUS.md`: stage "outline and parameters", and the next three actions.

Improvements to the method go back to the template repo (this one) as playbook changes (P32), kept apart from each guitar's own files [E3·22].

## Which values each stage needs

Fill `<project>/design/parameters.md` in this order, so the build never waits on a value. Each value carries its status [D-022] and its Fusion column (yes only once it's one settled number).

| Before stage | These need values |
|---|---|
| S1–S5 (parameters to blank) | `fusion_project`, `fusion_doc`, `t_blank`, `scale`, `stud_y`, `stud_sp`, `pocket_w`, `pocket_r`, `tongue_apex_x`, `tongue_tip_y`, `outline_min_r_out`, `outline_min_r_in` |
| S6 (dome) | the starting edge heights `edge_h_*` (a start Josh shapes from, not targets), `bridge_min` |
| S8 (crease) | the `crease_*`, `scoop_*` and `fade_r_*` parameters |
| S9–S10 (round-overs) | `edge_r_top`, `edge_r_back` |
| S11 (top routes) | `pocket_d`, `pu_*`, `plate_*`, `trem_*`, `r_tool`, `corner_margin` |
| S12 (back routes) | `cav_d`, `ledge_w`, `cover_t`, `lid_min`, `lid_toggle`, `toggle_relief_d`, `spring_*` |
| S13–S15 (holes, cover, dummies) | the hole sizes, `cover_clr`, `ferrule_d`, `ferrule_seat`, and each part's dummy sizes |
| Checks (P14, P15) | the house floors (`floor_*_min`, `min_wall`), `r_ball`, `rho_alder`, `kg_neck_hw`, `target_guitar_kg` |

A value can be "estimate" when its stage starts. It must be "measured" before the cut files go out, if it sets an irreversible cut (the parts gate, P17).

## Don't carry these over unchecked

- **The offset fly's own parts.** Steps that name the Gotoh, the P-90s or the NiteFly heel apply only if the new guitar uses them. For any other part, run P11 to place it from its own drawing. If no playbook covers its kind of feature, run P32 [E1-T37].
- **House rules.** The floors under the pocket, at the armpit and at the jack edge are our own rules, not industry numbers. Revisit them for the new body, and let any industry figure replace them [E1-M7].
- **Old tool values.** Nothing ported without its source and a sign check [E1-M12].
- **Accepted risks.** The offset fly's accepted risks belong to it. Raise the new guitar's afresh, at their stage [D-010].
