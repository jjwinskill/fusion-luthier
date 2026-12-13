# E2: Coverage audit of the playbooks, by workflow and by research finding

Researcher E2 (file auditor), round E, 13 Dec 2026. No web calls.

**Audited:**
- `../fusion-claude-mcp.md`, cited here as **mcp §n**;
- `../fusion-guitar-bodies-necks.md`, cited here as **body n.n**;
- the research files A0–A3, B1–B3, C0–C3, D1–D2 in this folder.

**Also read for context:** `C-round-brief-common.md`, `E-round-brief-common.md`, the run folder's `TODO.md` and `build-brief.md`, the Fusion helper scripts (`drawings/fusion/`), the strength tools (`drawings/strength/`) and `.claude/launch.json`.

**Finding IDs.** Part 2 gives every research finding an ID such as `B1-D3` (file B1, its "Do" list, item 3). Part 3 proposes these as the stable IDs for the research appendix. Source numbers keep their existing form (`B1·3` is source 3 in B1).

---

## 1. Summary

Most important first.

1. **There's no way in.** The project has no CLAUDE.md, no status file and no request index. To answer "what's next?", a fresh agent must read three things:
   - a 102 KB `TODO.md` journal (498 lines; the "Now" section alone is about 310 lines of dated log);
   - two playbooks (86 KB);
   - the research (510 KB).

   Decisions, status, history and method are mixed together:
   - body Part 3 is a plan;
   - body 1.3 holds today's values;
   - TODO holds the decisions and a deferral ("pocket depth vs pitch: don't raise it until the rebuild").

   Nothing tells an agent which version is current. Fix: the structure in section 2.3, procedure P0 and the request index (section 3.1).
2. **The playbooks describe one build, not changes to it.** Of 43 realistic requests, **3 have a full procedure, 25 partial and 15 none**.
   - Nothing covers moving an outline point, adding or removing a feature, swapping a part, or changing scale, thickness or wood.
   - Nothing covers thinning a horn after strength testing. The strength method (FEA, finite element analysis, in `drawings/strength/`) and its results live only in TODO.
   - All of these need only writing. Drafts are in section 3 (P5–P13).
3. **The shop handoff is a list, not a procedure, and nothing covers acting on the shop's feedback.** Body 1.12 says what to send but not how to make, check and package it. Missing:
   - the export round-trip check (B2);
   - the full flip-geometry check (C1);
   - depth-table fields: local depth below the carve, face, profile direction, through-feature cross-checks, the sanding allowance;
   - closed profiles drawn in one direction (D2);
   - one combined list of shop questions. Body 1.12 points to "C1 §4", which is C1's corrections; the questions are in C1 §5. C2 §4, C3 §4, D1 §4 and D2 §5 aren't referenced at all.

   Drafts: P18–P20.
4. **Nothing covers after the cut.** No procedure covers the body coming off the machine, neck fit, by-hand drilling, sanding, finishing, fretwork, wiring or set-up. Some of it is already in research and is drafted here:
   - D2's first-article list;
   - the drill-through-the-body method from B3 and C2;
   - C2's hole sizes;
   - C3's set-up targets.

   Drafts: P24, P26, P27. The rest is for E4–E6.
5. **Finding coverage: 500 findings audited** (one per table row in section 2.2).

   | Verdict | Count |
   |---|---|
   | (i) in a playbook | 298 |
   | (ii) in a playbook but changed by a later round | 35 |
   | (iii) missing but should be in | 115 |
   | (iv) deliberately not used | 52 |

   Of the 35 under (ii), 30 hold the right version. **Four hold a wrong or mixed value**, and one needs a wording fix:
   - `ledge_w` is about 6 mm; C2 says 7–8 mm where screws go.
   - Body 1.9 says "at most 6 mm at each pot". That contradicts body 1.3 and C3: long-bushing pots aren't the limit.
   - Sketch names carry depths. D2 says names are labels only; the shop's technology names win.
   - The neck parameters (body 2.2) lack D1's oversize heel (`heel_over`), although body 1.3 adopted Thorn's method. Body 2.6 still lists pocket clearance as open.
   - Wording: mcp §3 marks rollback "(tested)"; A3 lists full rollback as untested.

   Most of the 115 under (iii) are small. The ones that matter are in items 2–4 and 6.
6. **Research has cut-file items the model plan lacks:**
   - **recessed neck-screw ferrule counterbores.** They're a settled decision in TODO, but no file gives their dimensions, so they need web research;
   - strap-button spot faces and pilots (C2);
   - pot anti-rotation lug holes (C2);
   - `finish_t` for unmasked features (C2);
   - a cover ledge 7–8 mm wide (C2);
   - thickness probes at the tongue edges and the pocket mouth (C1);
   - parameters for the stock rectangle and frame margin (B2);
   - weighing the blank to correct the density (C3).
7. **Recovery procedures are thin.**
   - Broken timeline: only "undo, don't patch forward".
   - Server down: only a one-line fallback.
   - A Fusion update changes the tools: nothing.

   Drafts: P29–P31. E3 will probably add Autodesk's own steps for timeline repair and restoring a version.
8. **Small accuracy fixes:**
   - **Do's and don'ts.** Body 1.13 lacks D2's two new don'ts.
   - **Run-folder paths.** Several playbook paths point into the run folder, which a fresh project folder won't have: `editor/extra.py tongue_poly()` and `editor/edits/og_revisited_2_hornC.json`. Export the outline plus the floor under the neck as starting geometry.
   - **Weak source tags.** Section-level tags such as `[C2 §1]` point to a summary, not a source, so they're hard to trace.

---

## 2. Findings

### 2.1 Part 1: workflow coverage

"Procedure now" means: could a fresh agent follow it as written today? **Full**, **partial** or **none**. "Gap needs" means: **writing** (the knowledge is already in the research files or TODO), or **web research** (a named topic). "Likely filled by": E3 (industry CAD practice in Fusion) or E4–E6 (lutherie after the cut). P-numbers point to the drafts in section 3.

**Starting out**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W01 | "Start a new guitar from scratch" | none | Body Part 1–2 are mostly generic method, but the values are the offset fly's | Intake questions; folder scaffold; generic vs project values; doing the lutherie checks before the carve (C2's lesson); rules for the outline's source | writing (P1) | — |
| W02 | "Where are we? What's next?" | none | TODO "Now"; body Part 3 | Entry file, status file, reading order, comparison with the last Fusion state, list of deferrals | writing (P0) + restructure (Part 3) | — |
| W03 | "Pick up in Fusion / open the design" | partial | mcp §2.1, §4.1, §7.1 | Which document (it's "Untitled" today); the `document` open/search reads (A0-09); a saved state snapshot to compare (A1-E2) | writing (P0) | — |
| W04 | "Set up Fusion and Claude on this Mac" | full | mcp §2 | For a self-contained folder, a project-scope `.mcp.json` needs `"type": "http"` (A1-S3); the "Fusion Data MCP" trap (A1-N3) | writing (two lines) | — |

**Changing the design**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W05 | "Tweak the dome" | partial | body 1.5; mcp §5, §7.6 | Re-check list after a Form edit (Split health, probes, flat seats, Minimum Radius at `r_ball`, crest ≤ `t_blank`, weight, strength if horn rows moved); "small moves, recheck the Split" (B1-Ma1); before/after shots | writing (P5) | — |
| W06 | "Tweak the crease or scoop" | full | body 1.7 | The re-check after a parameter edit is implicit | writing (in P5) | — |
| W07 | "Move this line or point on the outline" | none | — | Source of truth (design file or Fusion sketch); editing fit points in place; Form plane overhang; floor under the neck; controls ≥ 30 mm from the edge; strength; check on the gold Fly photo | writing (P7) + E3 (practice for editing fitted splines) | E3 |
| W08 | "Make the arm (horn) thinner after strength testing" | none | TODO only (FEA results, `drawings/strength/`) | The whole procedure; minimum thicknesses by wood; caveats | writing (P8) | — |
| W09 | "Add or remove a belly cut or forearm bevel" | partial | body 1.10 (one line); B1 §2(d), §4 | Method steps, reference depths, the cover-area rule, re-checks | writing (P9) + web research: belly-cut and forearm-contour depths on production bodies (B1 found none) | E3, possibly |
| W10 | "Add or remove a pickup or control" | none | — (B1 §3: Strater suppressed features) | Routes, wire paths, cavity, wood over it, walls, balance, control spacing rules (TODO) | writing (P10) | — |
| W11 | "Try a different bridge, pickups, jack or tuners" | partial | body 1.3, 1.12 parts gate; C2 methods | A swap procedure: drawing → tagged parameters → dummy → re-run the checks → parts list | writing (P11) | — |
| W12 | "Change the scale" | partial | body 2.2 (`scale`, `fN`) | The body side: stud offset, pickup positions, board end vs neck pickup, balance | writing (P12) + web research: stud-line offset from the scale point at other scales (StewMac's 6.35 mm is for 25.5") | — |
| W13 | "Change the body thickness" | partial | body 1.3 `t_blank` | What moves and what to re-check | writing (P12) | — |
| W14 | "Change the wood" | partial | body 1.3 `rho_alder`; TODO (FEA wood values) | Density, strength values, minimum horn thickness by species, weight | writing (P12); finishing by species → E4–E6 | E4–E6 |
| W15 | "Change the neck (radius, nut width, profile)" | partial | body 2.2, 2.3, 2.6 | Cone (compound radius) steps (B3-F3); rho per station; reprinting templates | writing (P21 additions) | E3, possibly |

**Checking**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W16 | "Is it strong enough?" | none | TODO only | The procedure | writing (P8) | — |
| W17 | "What does it weigh? Will it neck-dive?" | full | mcp §7.3; body 1.11 weight and balance rows | A list of part weights to fill in (C2-Ba1) | writing (parts list) | — |
| W18 | "Does this part fit?" | partial | body 1.2 group 14, 1.11 Interference | Building a dummy from a drawing; travel states; route corner ≤ the part's own corner | writing (P13) | — |
| W19 | "Run all the checks" | partial | body 1.11 | Running order; which are Josh's (GUI-only, graphical user interface); one report format; missing rows (tongue edges, cover rim, wood under the truss rod, through features) | writing (P14) | — |
| W20 | "Show me / compare with the Fly" | partial | mcp §8 | The 3D viewer page (TODO); the fresh-eyes A/B review (memory rule) | writing (P16) | — |

**Getting to the cut**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W21 | "Prepare the files for the shop" | partial | body 1.12; mcp §9 | Step-by-step; DXF (drawing exchange format) check; round trip; depth-table template; README for the shop; outbox folder; Josh approves and sends | writing (P18) + E3 (Fusion Drawings for PDFs) | E3 |
| W22 | "What do we ask the shop?" | partial | body 1.12 (6 questions + pointers) | One combined list; fix the wrong pointer | writing (P19) | — |
| W23 | "the shop said X: update the files" | none | TODO "What the answers change" (partial) | Answer-to-parameter map; re-check; re-export; diff for Josh | writing (P20) | — |
| W24 | "The parts arrived: measure them" | partial | body 1.12 parts gate; C2 §4; C3 §4 | A measurement sheet per part; source tags; which checks to re-run; weighing the blank | writing (P17) | — |
| W25 | "Set up the stock, pins and flip" (Josh pinned this topic) | partial | body 1.12 flip geometry | Stock component, frame margin, pins, check slot, keying pin, flip check | writing (in P18). Raise it only when Josh takes it up | — |
| W26 | "Make the cavity cover" | partial | body 1.2 group 13, 1.3 | Material (TODO lists the options), corners ≥ the ledge's, clearance, screw pilots | writing (P18 note, P27) | — |

**The neck**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W27 | "Design the neck" | partial | body Part 2 | Script for the fret expressions; cone; heel-blend detail; `heel_over`; set-up targets as checks (C3) | writing (P21 additions) | E3 |
| W28 | "Make templates" | partial | body 2.4 ("print templates and feel them") | How: station sections → 1:1 PDF → check the print; body station sheet (D2) | writing (P23) + E3 (1:1 Fusion Drawings through the server are untested, A1-T3) | E3 |
| W29 | "Prepare the neck files" | partial | body 2.5 | Same pins as the fretboard (C1); hold-down along its length (C1); headstock spacer (B3) | writing (P22 additions) | — |

**After the cut**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W30 | "The body's off the machine. Now what?" | none | — | First-article checks (D2 §2.5); tab removal; sanding (D1, C1); a hand round-over if it wasn't machined | writing for the first-article part (P24); web research for the rest | E4–E6 |
| W31 | "Drill the by-hand holes" | partial | body 1.12 by-hand list; C2 §2.4–2.5 sizes | Procedure, drill sizes and lengths, order (before the pots), a guide for the 45° jack bore | writing (P27) + web research: angled bores and long wire channels | E4–E6 |
| W32 | "Fit and bolt on the neck" | partial | body 2.4 | Sand to fit; drill through the body; depth method; ferrule counterbores | writing (P26) + web research: recessed ferrule sizes | E4–E6 |
| W33 | "Finish the body" | none | — (C2 masking list only) | Grain fill, sealer, colour, clear, cure, buff; alder specifics | web research | E4–E6 |
| W34 | "Fret it, cut the nut, set it up" | none | — (B3 stainless notes; C3 action and relief; C2 pole gaps) | The whole procedure (the targets exist) | writing for the targets + web research | E4–E6 |
| W35 | "Wire it" | none | — (C2 shielding thickness) | Wiring diagram, shielding, grounding | web research | E4–E6 |
| W36 | "Install the bridge" | none | — (C2: press the inserts after finishing; C3: float 0–3.2 mm) | Inserts, springs, claw, float or deck (Josh's call) | web research | E4–E6 |

**Tooling**

| # | Josh says | Now | Where it lives | What's missing | Gap needs | Likely filled by |
|---|---|---|---|---|---|---|
| W37 | "The timeline's broken" | partial | mcp §4.5, §6.4–6.5 | Diagnosis order; `computeAll`; the first failing item; restoring a version | writing (P29) + E3 (Autodesk's repair practice) | E3 |
| W38 | "The Fusion server's down" | partial | mcp §2.2 (`fusion_mcp.py`), §2.4 (Josh runs scripts) | Troubleshooting order; working offline | writing (P30) + E3 (running scripts from Scripts and Add-ins) | E3 |
| W39 | "Fusion updated and the tools look different" | none | — | Re-capture the tool list, diff it with A0, re-run the §12 tests | writing (P30) | — |
| W40 | "Save a version / go back to the earlier one" | partial | mcp §9 | Restore steps; version naming | writing (P31) + E3 | E3 |
| W41 | "Log this / I've changed my mind" | partial | mcp §4 step 6 | Where and how; supersede, don't delete | writing (P33) | — |
| W42 | "How do I...?" (not covered) | none | — | The learning loop | writing (P32) | — |
| W43 | "Get fresh eyes on this" | none | memory rule only | A/B pack procedure | writing (P16) | — |

**Counts:** 43 workflows: 3 full (W04, W06, W17), 25 partial, 15 none.

### 2.2 Part 2: finding coverage

Columns:
- **V** is the verdict:
  - **i**: in a playbook;
  - **ii**: in a playbook but changed or contradicted by a later round;
  - **iii**: missing but should be in;
  - **iv**: deliberately not used.
- **Where (tag)** gives the playbook section, then whether the finding's source tag is there: Y (yes), N (no) or part.

A few rows group several items that share a verdict; each row counts once. Where the same gap appears in two files, it's listed under each.

#### A0: the server's own tool list

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| A0-01 | Four tools, including the electronics read (not for us) | i | mcp §3 Y | |
| A0-02 | Script entry point `run(_context)`; output by `print()`; 1 MiB cap | i | mcp §3 Y | |
| A0-03 | `readOnly` is enforced and runs mid-dialog; no `executeTextCommand` | i | mcp §3 Y | |
| A0-04 | Don't catch exceptions inside `run` | i | mcp §3, §6.1 Y | |
| A0-05 | Python unless Josh asks; don't switch languages to dodge an error | i | mcp §3 Y | |
| A0-06 | Read the API documentation before writing; verify after | i | mcp §4 steps 2, 4 Y | |
| A0-07 | Save only when expressly told to | i | mcp §3, §9 Y | |
| A0-08 | Close: the user must choose to save or discard | i | mcp §3 part | the confirmation flags aren't named |
| A0-09 | `document` reads (search, open, recent); open by file id | iii | — | needed by P0 to confirm the right document is active |
| A0-10 | `purchase` needs an explicit consent flag | i | mcp §3 Y | |
| A0-11 | `editImage`, `generatePowerpoint`, `previewImage` | i | mcp §3 Y | |
| A0-12 | Screenshot directions; 32–4096 px | i | mcp §3 Y | |
| A0-13 | `activeCommand` reads the open dialog | i | mcp §3, §5 Y | |
| A0-14 | `apiDocumentation` needs `searchPattern` and `apiCategory` | i | mcp §3 Y (tested) | |
| A0-15 | Undo and redo fail during interactive commands | i | mcp §3 Y | |
| A0-16 | `licensing` and `projects` reads | i | mcp §3 Y | |

#### A1: Fusion MCP servers

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| A1-D1 | Use the official server | i | mcp §1 Y | |
| A1-D2 | Start Fusion, open the design, then start the session | i | mcp §2.2, §10 Y | |
| A1-D3 | Click Apply after ticking the box | i | mcp §2.1 Y | |
| A1-D4 | One parametric script file plus a loader; rerun on every change | ii | mcp §4 (staged `sNN_` scripts) Y | right: a full rerun would wipe Josh's Form work |
| A1-D5 | `readOnly` for inspection | i | mcp §3 Y | |
| A1-D6 | Verify with numbers, then a screenshot | i | mcp §4 step 4 Y | |
| A1-D7 | Read the inner `success: false` | i | mcp §6.6 Y | |
| A1-D8 | One script = one undo step | ii | mcp §4 step 5, §12 Y | right: the playbook treats it as untested |
| A1-D9 | Output cap; write output to a file and read it back | iii | mcp §3 part | the cap is in; the workaround is missing |
| A1-D10 | Split long jobs; 5-minute idle timeout; don't rerun | i | mcp §6.6 Y | |
| A1-D11 | Guard the document by name | i | mcp §6.1 Y | |
| A1-N1 | Never call `purchase` | i | mcp §3 Y | |
| A1-N2 | No custom-connector URL; no `--web` | i | mcp §2.2 Y | |
| A1-N3 | Don't install "Autodesk Fusion Data MCP Server" by mistake | iii | — | one troubleshooting line (P30) |
| A1-N4 | No dialogs from scripts | i | mcp §6.6 Y | |
| A1-N5 | Don't rebuild over hand edits; edit by name; undo rather than set values back | i | mcp §4 step 5, §6.5 Y | |
| A1-N6 | Always a top-level `run` | i | mcp §6.6 Y | |
| A1-N7 | No save, close or export unless asked | i | mcp §10 Y | |
| A1-N8 | Organic shapes from prompts come back wrong | i | mcp §1 Y | |
| A1-S1 | If the checkbox or port field is missing, update Fusion | iii | — | P30 |
| A1-S2 | Claude Desktop: install from the directory; check Tool permissions | i | mcp §2.3 part | the verification step is missing (minor) |
| A1-S3 | Scopes; `.mcp.json` needs `"type": "http"` | iii | mcp §2.2 part | needed for a self-contained project folder |
| A1-S4 | Big outputs and full-size screenshots are saved to files | iv | — | client detail; nothing to do |
| A1-S5 | Plain-HTTP fallback (`initialize`, session id, `tools/call`) | i | mcp §2.2 part | the protocol lives only in `fusion_mcp.py` |
| A1-S6 | Cursor and VS Code set-up | iv | — | not our clients |
| A1-T1 | Tools are discovered at connect and may change between releases | iii | — | re-capture after a Fusion update (P30) |
| A1-T2 | `apiDocumentation` reports conflict; `help()` fallback | i | mcp §3 Y | |
| A1-T3 | Verified workspaces; CAM, mesh and Drawings untested | iii | — | 1:1 Drawings for templates are untested (P23); E3 |
| A1-T4 | Speed numbers | iv | — | informational |
| A1-T5 | cm and radians, `pi` = 0, XZ sign flip; symmetric extrude is half the total | iii | mcp §6.2 part | all in except the symmetric-extrude half distance |
| A1-Sec | Local, no authentication; untick when idle; outputs go to the chat | i | mcp §1, §2.1 Y | |
| A1-L1 | Personal works today; "subscribers" wording is a risk | i | mcp §2.4 Y | |
| A1-L2 | Personal becomes Starter on 28 Jan 2027 | i | mcp §2.4 Y | |
| A1-L3 | Flex tokens; MCP use not shown to spend them | i | mcp §2.4, §3 part | |
| A1-C1 | Community servers aren't worth installing | iv | — | the official server covers it; the playbook doesn't say why |
| A1-C2 | Selection-annotation idea (frankhommers) | i | mcp §5 Y | |
| A1-C3 | Practices from cmorss, MkGut and hughminhphan | i | mcp throughout Y | |
| A1-E1 | Prismatic, parametric parts work | i | mcp §1 Y | |
| A1-E2 | Turn-based loop with a state diff to catch hand edits | iii | mcp §4 step 1 part | add a saved snapshot and a diff (P0) |
| A1-E3 | Silent failures; health passes on wrong geometry | i | mcp §4 step 4 Y | |
| A1-E4 | API rectangles come unconstrained; constrain sketches | iii | — | with B2-D4b |
| A1-E5 | Don't trust remembered API signatures | i | mcp §4 step 2 Y | |
| A1-E6 | A Simulation dialog blocks the server | iv | — | no Simulation on Personal |
| A1-E7 | No reports of T-spline sculpting through the MCP | i | mcp §5 (Josh sculpts) Y | |
| A1-R1 | Recommended loop includes autosave | ii | mcp §9 Y | right: the tool says save only when told |
| A1-R2 | A separate reviewer agent | iii | — | same as the memory rule "agent design review" (P16) |
| A1-X | Contradictions 1–7 | i | mcp §2, §3 Y | all absorbed |
| A1-O1 | Does `apiDocumentation` work on Josh's Mac? | i | mcp §3 (tested) | resolved in A3 |
| A1-O2 | Does the 1 MiB cap reproduce? Does a restart reset it? | iii | — | add to the mcp §12 tests |
| A1-O3 | MCP on Starter | i | mcp §2.4 Y | |
| A1-O4 | TypeScript behaviour | iv | — | Python only |
| A1-O5 | Can scripts drive T-splines? | i | mcp §6.6 part | `tSplineManager` present |
| A1-O6 | Desktop extension inside Code sessions | iv | — | `claude mcp add` avoids it |
| A1-O7 | Forum threads on the MCP | iv | — | low value |

#### A2: Fusion API patterns

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| A2-D1 | cm and radians; `createByString` | i | mcp §6.2 Y | |
| A2-D2 | Drive features from parameters | i | mcp §6.3 Y | |
| A2-D3 | Upsert parameters; setting one recomputes | i | mcp §6.3 Y | |
| A2-D4 | Let exceptions escape | i | mcp §3 Y | |
| A2-D5 | Check the timeline before writing | i | mcp §6.1 Y | |
| A2-D6 | Name everything; tokens via `findEntityByToken` | i | mcp §6.4 Y | |
| A2-D7 | Named timeline groups (a group can't contain a group) | i | mcp §6.1 part | the nesting limit is missing (minor) |
| A2-D8 | Verify numerically, then visually | i | mcp §4, §7 Y | |
| A2-D9 | The new DXF export | i | mcp §9 Y | |
| A2-D10 | One Form per body; `startEdit`, `finishEdit`, `updateBRep` | i | mcp §6.6 Y | |
| A2-N1 | `createByReal` means cm | i | mcp §6.2 Y | |
| A2-N2 | No modal calls | i | mcp §6.6 Y | |
| A2-N3 | No `doc.save()` inside a script | i | mcp §9 Y | |
| A2-N4 | Boundary Fill: add or cancel | i | mcp §6.6 Y | |
| A2-N5 | Don't switch to direct modelling | i | mcp §6.1 part | the template refuses a non-parametric design |
| A2-N6 | Don't compare token strings | i | mcp §6.4 Y | |
| A2-N7 | Don't use `viewOrientation` for repeatable shots | i | mcp §8 Y | |
| A2-Q1 | `unitsManager` helpers (`evaluateExpression`, `isValidExpression`) | iii | — | needed to read parameters in mm in check scripts (P14) |
| A2-Q2 | Boolean and text parameters | iv | — | not needed; source tags go in the parameters file |
| A2-Q3a | Attributes as a second key | iv | — | names plus re-finding by type are enough |
| A2-Q3b | Browser body and sketch groups (Nov 2026) | iv | — | cosmetic |
| A2-Q3c | Table of strategies for re-runnable scripts | i | mcp §6.5 Y | |
| A2-Q4a | Timeline API (`moveToEnd`, `rollTo`, `deleteAllAfterMarker`) | iii | mcp §6.1 part | needed by P29 |
| A2-Q4b | `computeAll` after a batch of parameter edits | iii | — | P12, P29 |
| A2-Q4c | Components via `addNewComponent` | i | body 1.2 part | |
| A2-Q5 | Plain scripts make one undo entry per change; text-command transactions not recommended | i | mcp §12 Y | |
| A2-Q6a | Physical properties, centre of mass | i | mcp §7.3 Y | |
| A2-Q6b | Oriented bounding box | iv | — | not needed |
| A2-Q6c | Ray thickness, cast both ways | i | mcp §7.2 Y | |
| A2-Q6d | Surface evaluator curvature predicts fillet failure | iii | — | useful before a round-over (P5, P29) |
| A2-Q6e | Tessellation to a point cloud | iv | — | FEA uses its own route |
| A2-Q6f | `TemporaryBRepManager` scratch checks | iii | — | whether `readOnly` allows it is untested (mcp §12) |
| A2-Q7 | Camera and `saveAsImageFile` | i | mcp §8 Y | |
| A2-Q8a | Split: tool must cross; find halves by centre of mass | i | body 1.6 Y | |
| A2-Q8b | Loft `isSolid` defaults to True; differing vertex counts twist | iii | — | crease loft (1.7) and neck loft (2.3) |
| A2-Q8c | `participantBodies` on every cut | i | mcp §6.6 Y | |
| A2-Q8d | A profile on a plane that moves changes depth silently | i | body 1.9 part | the datum rule covers it |
| A2-Q8e | Offset or thicken past the smallest concave radius self-intersects | iii | — | matters for the 3D-roof fallback (1.9) |
| A2-Q8f | Fillet `edgeSetInputs`; the retired calls | i | mcp §4 step 2 Y | |
| A2-Q8g | Fillet setback (`isRollingBallCorner = False`) | iii | body 1.8 part | the causes are in; the setback option is missing |
| A2-Q8h | Use a Remove feature, not `deleteMe` | iii | — | one line in mcp §6.6 |
| A2-Q9 | STEP, STL, DXF and saving | i | mcp §9 Y | |
| A2-Q10a | `doEvents` before a screenshot | iv | — | Autodesk's sample says it isn't needed |
| A2-Q10b | `isComputeDeferred`; projections come back empty while deferred | i | mcp §6.6 part | the projection gotcha is missing |
| A2-Q10c | No numpy; `modelToSketchSpace` | i | mcp §6.2, §6.6 Y | |
| A2-G | Gotchas 1–14 | i | mcp §6 Y | all in except #11 (group nesting) |
| A2-O1 | Open tests 1–3 (undo, rollback, read-only) | i | mcp §12 Y | |
| A2-O4 | Script timeout | iii | — | add to the mcp §12 tests |
| A2-O5 | Does `doc.save()` fail under the server? | iv | — | moot: we never save from scripts |
| A2-O6 | Unverified enum names | i | A3 (tested) | |
| A2-O7 | Can a Form body be the Split tool? | i | body 1.6 (tested) | |
| A2-O8 | How DXF export writes splines | i | mcp §12 Y | |
| A2-O9 | What `EditFormInput` offers | iii | — | could set cage start heights in one call |

#### A3: live checks

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| A3-1 | Fusion 2707, Python 3.14, no numpy | i | mcp §6.6 Y | |
| A3-2 | `apiDocumentation` works with both parameters | i | mcp §3 Y | |
| A3-3 | API names confirmed | i | mcp throughout (tested) | |
| A3-4 | Retired calls still work; use the replacements | i | mcp §4 step 2 Y | |
| A3-5 | The open design: Untitled, no parameters, no components | i | body Part 3 Y | |
| A3-6 | Untested items 1–5 | ii | mcp §3, §12 part | **mixed**: mcp §3 marks rollback "(tested)", A3 lists it untested; the timeout (#4) is missing from §12 |

#### B1: carved bodies

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| B1-K0 | Strater's flow matches ours and is fully parametric | i | body 1.1 Y | |
| B1-D1 | Coarse T-spline from a plane larger than the outline, then Split | i | body 1.5 Y | |
| B1-D2 | Shape flat seats for the bridge and pickups | i | body 1.5 Y | |
| B1-D3 | Fillets late; one per radius; big before small; concave before convex | i | body 1.2, 1.8 Y | |
| B1-D4 | Zebra, Curvature Map, combs | i | body 1.6 Y | |
| B1-D5 | Repair Body, then Make Uniform (it moves the shape) | i | body 1.5 Y | |
| B1-D6 | Back first, flip on dowels | ii | body 1.12 [B1·4] Y | right: given as Strater's choice; the order is the shop's (D1, D2) |
| B1-N1 | No dense cage | i | body 1.5, 1.13 Y | |
| B1-N2 | No T-spline loft for a contour top | i | body 1.13 N; 1.5 Y | |
| B1-N3 | No T-points or star points | i | body 1.5 Y | |
| B1-N4 | No valley tighter than the ball | i | body 1.7, 1.13 Y | |
| B1-N5 | Nothing faces down; the lower roll belongs to the back setup | i | body 1.5, 1.8 Y | |
| B1-M1 | Method (a), a Form, is best for the dome | i | body 1.5 Y | |
| B1-M2 | Method (b), contour lines, makes lumps between rings | i | body 1.5 Y | given as the reason not to use them |
| B1-M3 | Method (c), a sweep or loft on a rail, is best for the crease | i | body 1.7 Y | |
| B1-M4 | Method (d), fillets and chamfers, for the round-over and arm bevel | i | body 1.8, 1.10 part | arm-bevel steps missing (B1-Md1) |
| B1-Ma1 | Big pulls break the downstream features; make small moves and recheck the Split | iii | — | P5 |
| B1-Ma2 | Display modes; Better Display vs Better Performance at stars | iii | — | coaching detail for P5 |
| B1-Ma3 | Conversion errors list faces; Make Uniform may not fix them; rebuild the cage | iii | — | P5, P29 |
| B1-Ma4 | Fillet the split solid, not the T-spline | i | body 1.2 (implicit) N | |
| B1-Mb1 | Archtop thread: contour map, patch, Boundary Fill | iv | — | not our method |
| B1-Mc1 | Strater's cover shelf as a swept cut | iv | — | replaced by B2's two-step 2.5D ledge |
| B1-Md1 | Strat arm contour: angled plane plus an associative 3-point arc | iii | body 1.10 part | P9 |
| B1-Md2 | Belly cut: profile plus an angled plane through both faces | iii | body 1.10 part | P9 |
| B1-Md3 | Offset-top cavity roof of constant thickness | i | body 1.9 Y | the fallback |
| B1-St1 | Strater's V2 file: CC BY-SA licence; check scale and heights | i | sources; C0 | |
| B1-St2 | Reference images placed as a calibrated Canvas | iii | — | gold Fly photo as a canvas for outline edits (P7) |
| B1-St3 | Pocket depth found by trial with the neck | ii | body 1.3 Y | right: the stack-up replaces trial |
| B1-St4 | Pickup ring footprints so the screws land in wood | i | body 1.9 part | |
| B1-St5 | Neck-plate holes from a plate model | ii | body 1.2 group 12 N | right: NiteFly screws with ferrules replace the plate |
| B1-St6 | Control holes sketched on the back and cut through | ii | body 1.9 [C1 §1] Y | right: cut from the top (C1) |
| B1-St7 | A cavity crossing a pickup pocket lost the screw's wood | i | body 1.9 Y | |
| B1-St8 | Simple hardware models to check fit | i | body 1.2 group 14 N | |
| B1-St9 | Customising: drag outline splines clear of hardware; edit the Form; suppress features to drop pickups or controls | iii | — | the basis of P7 and P10 |
| B1-Cam | Strater's CAM (spiral floor, Avoid/Touch, Horizontal, tabs) | iv | body 1.12 ("don't lead with them") | CAM is the shop's |
| B1-W1 | Borrow: the feature order | i | body 1.1 Y | |
| B1-W2 | Borrow: named depth parameters | i | body 1.3 Y | |
| B1-W3 | Borrow: flat pads | i | body 1.5 Y | |
| B1-W4 | Borrow: the offset-surface roof | i | body 1.9 Y | fallback only |
| B1-W5 | Borrow: Avoid/Touch surfaces | iv | — | CAM is the shop's |
| B1-W6 | Borrow: a Horizontal operation for the neck seat | iv | — | CAM is the shop's |
| B1-W7 | Borrow: the dowel-pin flip | ii | body 1.12 Y | right: geometry rules are ours, the method is the shop's |
| B1-NC1 | Don't copy: the messy file; the left-handed controls | iv | — | informational |
| B1-NC2 | Don't copy: a pocket placed before the neck was designed | i | body 1.2, 2.1 Y | the heel projects into the pocket |
| B1-C1 | A separate tool body where a contour wraps over the edge | iii | body 1.7 part | the forearm case (P9) |
| B1-C2 | Sweep cut along the crease path | i | body 1.7 Y | |
| B1-C3 | Loft cut with the crease as a rail; rails touch every profile | i | body 1.7 Y | |
| B1-C4 | Variable fillet with G1 or G2 continuity | i | body 1.7 Y | |
| B1-C5 | Strat arm contour depths (side left at ⅜–½") | iii | — | reference numbers for P9 |
| B1-C6 | Acoustic arm-bevel angles of 20–45° | iv | — | acoustic; low weight |
| B1-C7 | Strat: 1¾" body, ½" edge | i | body 1.8 Y | |
| B1-C8 | No published belly-cut depth | iii | — | web research gap (P9) |
| B1-C9 | Crease recipe 1–6 | i | body 1.7 Y | |
| B1-R1 | Strat 12.7, Tele 3.2; over ⅛" a Tele rounds into the plate area | i | body 1.8 Y | |
| B1-R2 | Guessed Fly round-over of 6–12 mm | iv | — | unsourced; Josh judges (`edge_r_top`) |
| B1-R3 | Pick edges one at a time; the edge without a preview is the culprit | i | body 1.8 Y | |
| B1-R4 | Four reasons fillets fail on carved bodies | i | body 1.8 Y | |
| B1-R5 | Fixes; raise to G2 only if G1 shows a line | i | body 1.8 part | the G2 rule is missing (minor) |
| B1-R6 | Top half from above; bottom half after the flip or by hand | i | body 1.8, 1.10 N | |
| B1-S1 | Zebra routine | i | body 1.5 Y | |
| B1-S2 | Gaussian map, banded; islands mean dents | i | body 1.6 Y | |
| B1-S3 | Combs on sections every 40–50 mm | i | body 1.6 Y | |
| B1-S4 | Section Analysis through the seats | i | body 1.6 Y | |
| B1-S5 | Cusp formula; lumps in the model don't sand out | i | body 1.12 Y | |
| B1-P1 | Split a rolled edge at its widest line | i | body 1.8 N | |
| B1-P2 | Steep areas come out rough; a second pass | i | body 1.11 Y | |
| B1-P3 | Pins; flip errors from a mismatched work origin | i | body 1.12 Y | |
| B1-P4 | Dome ≤ 44 mm; facing allowance | i | body 1.5, 1.12 Y | |
| B1-P5 | Small round-over where it meets the pocket | i | body 1.8 Y | |
| B1-Rec1 | Cage of 6 × 8 faces (judgement) | ii | body 1.5 [C0] Y | right: 6 × 8 or Strater's 8 × 8 |
| B1-Rec2 | Order, including a roof offset from the top | ii | body 1.2, 1.9 Y | right: flat ceiling, offset as fallback |
| B1-Rec3 | Josh drives the Form; the rest is scripted | i | mcp §5 Y | |
| B1-O1 | No Fly numbers found | i | body 1.5 N | answered by our own measurements (TODO) |
| B1-O2 | Is the crease convex? Which ball sizes? | i | body 1.7, 1.12 Y | |
| B1-O3 | Read Strater's .f3d | i | C0 | |
| B1-O4 | Is a belly cut wanted? | i | body 1.10 N | "none planned" |
| B1-O5 | The rolled "no lip" edge vs a fillet's need for a clear edge angle | iii | body 1.8 part | state the trade-off in Josh's open decisions |
| B1-O6 | CAM limits of the Personal licence | iv | — | Maestro does the CAM |
| B1-O7 | Bushing length vs roof thickness | i | body 1.3 Y | |

#### B2: routes, structure and export

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| B2-D1 | Routes on a flat datum; depth from the top of stock | i | body 1.9 Y | |
| B2-D2 | Corner radii in the sketch ≥ the cutter plus a margin; parts still drop in | i | body 1.9 Y | |
| B2-D3 | Routes never reference fillets | i | body 1.2 Y | |
| B2-D4a | A parameter for every number | i | body 1.3; mcp §6.3 Y | |
| B2-D4b | Fully constrain sketches | iii | — | add to mcp §6; E3 may refine |
| B2-D5 | Send STEP and a 2D DXF set; IGES probably paid | i | body 1.12; mcp §2.4 Y | |
| B2-D6 | Flatten splines; closed, joined profiles | ii | body 1.12 Y | right: D2 says 2D splines import and 3D don't; "closed" is still missing (B2-E3) |
| B2-D7 | DXF on Z = 0, in mm, at the agreed origin | i | body 1.12 Y | |
| B2-D8 | Flip geometry in the files | i | body 1.12 Y | |
| B2-D9 | Pre-send checks | i | body 1.11 N | |
| B2-N1 | No "to object" depths | i | body 1.9, 1.13 Y | |
| B2-N2 | Right-click DXF export drops projected geometry | i | mcp §9 Y | |
| B2-N3 | No concave blends tighter than the ball | i | body 1.11 Y | |
| B2-N4 | No STL at default refinement | i | mcp §9; body 1.12 Y | |
| B2-N5 | Don't assume Maestro's 3D module runs on 3 axes | i | body 1.12 Y | |
| B2-N6 | Don't speculate about the shop | i | body 1.12 N | |
| B2-R1 | Two depths per route: from the top of stock and below the carve | iii | body 1.12 part | C3 asks for the same; a depth-table column (P18) |
| B2-R2 | Back routes on Z = 0, cut upward | i | body 1.9 N | |
| B2-R3 | Ledge, then cavity; cover from the ledge; cover corners ≥ ledge corners | i | body 1.3, 1.9 part | the corner rule is missing (P18) |
| B2-R4 | Plate recess, then slot | i | body 1.9 Y | |
| B2-R5 | Tool-radius table; Minimum Radius to choose tools | i | body 1.11 Y | |
| B2-R6 | Route corner ≤ the part's own corner radius | i | body 1.9 Y | |
| B2-R7 | Deep cavities: flute length, stepped pocket; cutting from both sides halves the reach | i | body 1.9 Y | |
| B2-R8 | An arc-floored pocket needs 3D | iv | — | superseded: flat floor, pitch on the heel |
| B2-P1 | Acoustic template with 111 parameters | iv | — | informational |
| B2-P2 | Stock-frame parameters (`blank_L/W`, `frame_margin`, `tab_*`, `min_wall`) | iii | — | for when the pinned flip topic opens |
| B2-P3 | A separate Stock component | iii | — | P18 |
| B2-P4 | Back-side export: Move/Copy the body 180° about the flip axis (export only) | iii | body 1.12 part | how-to for P18 |
| B2-P5 | One sketch per operation, named with its depth | ii | body 1.9 Y | **mixed**: D2 says names are labels; 1.12 is updated, 1.9 still shows depth names |
| B2-P6 | Projected references as construction; export switches | i | mcp §9 Y | |
| B2-E1 | Format table (STEP schema, IGES, 3D-DXF, F3D) | i | mcp §2.4, §9 Y | |
| B2-E2 | Drawing-sheet DXF; a PDF depth table | iii | body 1.12 part | how to make the PDF isn't said (P18; E3) |
| B2-E3 | DXF hygiene: closed, no duplicates; ezdxf to check, flatten and rename | i | mcp §9 part | the closed and duplicate checks are missing (P18) |
| B2-E4 | Reseller's layer syntax | ii | body 1.12 [D2 §1] Y | right: replaced by SCM's manual |
| B2-E5 | One file per side or per-side layers; DXF 2013 | ii | body 1.12 Y | right: the manual's 12–2013 range |
| B2-J1 | Stock flat and square | i | body 1.12 Y | |
| B2-J2 | Either side first | i | body 1.12 Y | |
| B2-J3 | KOZM pins in hidden areas; work origin on the flip axis | i | body 1.12 Y | |
| B2-J4 | Rough, then finish | iv | — | CAM is the shop's |
| B2-J5 | Hobby ½" ball at 0.2–0.4 mm stepover | ii | body 1.12 [D1 §1] Y | right: professional numbers lead |
| B2-J6 | Cycle-time estimate | iv | — | The shop's business |
| B2-J7 | Scallop table | i | body 1.12 Y | |
| B2-J8 | What the files must carry, with 3D per side in the same frame as the DXF | i | body 1.12 part | "3D per side" is missing (P18) |
| B2-M1 | Maestro: coordinates, Z down, Join, reversed curves | i | body 1.9, 1.12 Y | |
| B2-M2 | Maestro's 3D module framed for 5 axes | i | body 1.12 Y | |
| B2-M3 | Xilog Plus: no public documentation | iv | — | nothing to act on |
| B2-C1 | Section Analysis through every deep route | i | body 1.11 N | |
| B2-C2 | Interference with the dummies | i | body 1.11 N | |
| B2-C3 | Accessibility Analysis from +Z and −Z | i | body 1.11 Y | |
| B2-C4 | Draft Analysis | i | body 1.11 Y | |
| B2-C5 | Minimum Radius Analysis | i | body 1.11 Y | |
| B2-C6 | Zebra before export | i | body 1.11 N | |
| B2-C7 | Mass from a custom material | iv | — | replaced by volume × density (mcp §7.3) |
| B2-C8 | Export round trip: STEP volume, STL facets, DXF re-inserted | iii | — | P18 |
| B2-C9 | The STEP `FILE_SCHEMA` line | i | mcp §9 Y | |
| B2-Q | Shop questions 1–12 | i | body 1.12 part | combine (P19); Q11 is superseded |

#### B3: necks

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| B3-D1 | The bought board is the datum; nut face to slot 12 = 323.85 mm | i | body 2.4 part | the measurement belongs in the parts gate (P17) |
| B3-D2 | StewMac radii; no 7.25" board | i | body 2.4 Y | |
| B3-D3 | One design, two components; the heel projects into the pocket | i | body 1.2, 2.1 Y | |
| B3-D4 | Conic profiles with rho; rails touch; tangent rails | i | body 2.3 Y | |
| B3-D5 | Fret expression with `;`; a script writes all 22 | i | body 2.2 Y | |
| B3-D6 | Choose the rod first; channel sizes | i | body 2.2, 2.4 Y | |
| B3-D7 | ≥ 5° break angle without string trees | i | body 2.4 Y | |
| B3-D8 | Heel thickest at its body end | i | body 2.3 N | |
| B3-D9 | Pilots through the body; 3.6 / 4.8 mm | i | body 2.4 Y | |
| B3-D10 | Two centreline pins; "0.2–0.5 mm" offsets | ii | body 2.5 [C1 §1] Y | right: corrected to 2–10 mm |
| B3-N1 | Don't model the neck back in T-splines | iii | — | one line in 2.3 (say why the loft is used) |
| B3-N2 | DXF can't carry the back carve or the heel pitch | i | body 2.5 Y | |
| B3-N3 | Keep screws clear of the rod channel | i | body 2.4 Y | |
| B3-N4 | Start the headstock transition behind the adjuster pocket | iii | body 2.3 part | add |
| B3-N5 | Don't trust published depths; print templates | i | body 2.4 Y | |
| B3-G1 | GuitarEngine as a naming reference | i | sources Y | |
| B3-G2 | Component tree and origin | i | body 2.1 Y | |
| B3-G3 | Extra parameters (`side_flat`, `hs_trans`, `fret_w`, `tuner_pitch_min`) | iii | body 2.2 part | add to the neck table |
| B3-G4 | `pocket_clr` 0.05 mm a side | ii | body 1.3 [D1 §1] Y | right in 1.3; see D1-C8 for the neck side |
| B3-G5 | `heel_thk` from the action stack | ii | body 1.3, 1.11 Y | right |
| B3-G6 | Modelling steps 1–12 | i | body 2.3 part | the heel blend (step 7) is condensed |
| B3-G7 | Claude scripts steps 1–3 and 9–11; Josh drives the lofts | i | body 2.3 Y | |
| B3-Pr1 | Profile depth table | i | body 2.4 Y | |
| B3-Pr2 | Rho per station (V blending to C); asymmetric halves | iii | body 2.3 part | minor |
| B3-F1 | Fret and side-dot position tables | iv | — | derived from the expression; kept in research |
| B3-F2 | Radius sagitta table | iv | — | reference |
| B3-F3 | Compound radius = a cone: loft two arcs with straight edge rails | iii | body 2.2–2.3 part | method for P21 |
| B3-F4 | What the board model carries (taper, end cut, dots, fret bodies, re-radius) | i | body 2.3, 2.4 Y | |
| B3-F5 | Locating pins for the board glue-up | iii | — | with C1-L21 (the same pins as the neck) |
| B3-F6 | Tang depth vs slot depth | i | body 2.4 Y | |
| B3-F7 | Stainless fret tooling | iii | — | after the cut (E4–E6) |
| B3-H1 | An angled headstock needs a scarf joint past 3–5° | iv | — | flat headstock settled |
| B3-H2 | Break-angle formula and levers | i | body 2.4 part | formula missing (minor) |
| B3-H3 | Tuner holes; buy the tuners first; anti-rotation pin | i | body 2.2 part | the pin position is missing (minor) |
| B3-H4 | Adjuster as a milled pocket open at the face | i | body 2.3 N | |
| B3-H5 | No volute | i | body 2.3 Y | |
| B3-T1 | Rod variants (deeper first 102 mm; wider ends) | i | body 2.2 part | "set from the rod bought" |
| B3-T2 | Straight channel; flat side to the board | i | body 2.3 N | |
| B3-T3 | The rod as a cutting body | i | body 2.1 Y | |
| B3-T4 | Wood left under the channel at the heel | iii | — | a check row (with C3-N-A) |
| B3-K1 | Fit: drops in, or a little snug | i | body 2.4 Y | |
| B3-K2 | 0.05–0.10 mm a side | ii | body 1.3 [D1 §1] Y | right |
| B3-K3 | Finish build-up in the pocket | ii | body 1.9 masking [C2 §1] Y | right |
| B3-K4 | Pocket 14.3–15.9 mm deep | ii | body 1.3 Y | right: the stack-up governs |
| B3-K5 | Project the heel, offset, cut; corner cutter ≤ 12.7 mm | i | body 1.9 Y | |
| B3-K6 | Derive links rename parameters | i | body 2.1 N | one design avoids it |
| B3-K7 | Pitch numbers over heel lengths | i | body 2.3 N | |
| B3-K8 | Screws 44.45 mm; two-step holes for smooth shanks; recessed ferrules change the depth | iii | — | **no ferrule counterbore in the body model**; web research for sizes |
| B3-K9 | Drill-through steps: clamp, mark, guide block, wax | iii | body 2.4 part | P26 |
| B3-K10 | Screws ≥ 9 mm off centre; Interference with the rod | i | body 2.4 Y | |
| B3-C1 | Pins in the waste at both ends; mirrored holes need no X/Y re-zero | i | body 2.5 Y | |
| B3-C2 | Other ways to index (tuner holes, cradle, vacuum) | iv | — | two centreline pins chosen (C1) |
| B3-C3 | Op A on the glue face, Op B after the flip | i | body 2.5 Y | |
| B3-C4 | Neck edges 0.5 mm over for flush-trimming | iii | — | P22 note |
| B3-C5 | A spacer under the headstock on the flip if `hs_drop` > 0 | iii | — | P22 note |
| B3-C6 | By hand: glue the board, flush-trim, blend, dots, frets, nut | iii | — | E4–E6 |
| B3-C7 | Carve the back before the board goes on | i | body 2.5 Y | |
| B3-C8 | Machine vs hand table | i | body 2.5 Y | |
| B3-C9 | Neck files: DXF, STEP, a PDF with the zero, pins and tools | i | body 2.5 part | |
| B3-C10 | 1:1 profile templates at frets 1, 5 and 12 and the heel | iii | body 2.4 part | P23 |
| B3-O | Open decisions 1–10 | i | body 2.6 part | 8 (registration) and 10 (volute) are settled |

#### C0: Strater's file

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| C0-1 | Strater's cage: 8 × 8 faces, 81 points | i | body 1.5 Y | |
| C0-2 | Flat end mills only; finish limited to slopes ≤ 25° | ii | body 1.12 Y | right: background only |
| C0-3 | Slope analysis at 25° | ii | body 1.11 Y | right for now: 30° and 45° bands (D1); the shop's angle later (D2-D2) |
| C0-4 | Tabs 10 × 6.35 mm every 127 mm | ii | body 1.12 Y | right: the shop's call |
| C0-5 | IGES levels | iv | — | low value (C0 says so) |
| C0-6 | Reading the parameter names means opening the file in Fusion | iv | — | it would upload to Josh's project; low value now |

#### C1: example builds

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| C1-S1 | Flip failures are origin or pin geometry, in millimetres; offset bounding box | i | body 1.11, 1.12 Y | |
| C1-S2 | Strater: back first, flat finish, control holes from the top, holes only marked | i | body 1.9, 1.12 Y | |
| C1-S3 | Leave stock to face | i | body 1.12 Y | |
| C1-S4 | Keep the 3D finish inside the outline; thin wood near the neck | i | body 1.12 Y | |
| C1-S5 | Our roof is thinner than the worked example | i | body 1.3 Y | |
| C1-A1 | Run times | i | body 1.12 Y | professional times lead (D1) |
| C1-A2 | Wire routes were drilled by hand | i | body 1.9 Y | |
| C1-A3 | WPI's FlyClone work isn't a body analogue | iv | — | informational |
| C1-B1 | Tabs sawn off; a skin bandsawn, then a flush-trim bit | iii | — | after the cut (E4–E6) |
| C1-B2 | Sanding 100 → 220 → 320; raise the grain; about 2 h | iii | body 1.12 part | after the cut (E4–E6) |
| C1-B3 | Round-overs by router bit and spindle sander, about 1 h | iii | — | fallback if the shop doesn't machine it (E4–E6) |
| C1-B4 | Snapped screw heads; long-reach bits | iv | — | anecdote; CAM |
| C1-L1 | Model the dome for the cutter the shop will use | i | body 1.11 Y | |
| C1-L2 | Set the top's Z from the faced back | i | body 1.12 Y | |
| C1-L3 | Big ball, wide stepover | i | body 1.12 Y | |
| C1-L4 | Pot and toggle holes from the top, in their own sketch | i | body 1.9 Y | |
| C1-L5 | Drill the stud holes and neck clearance holes on the machine | i | body 1.3, 1.2 part | |
| C1-L6 | Ask the shop about the thin roof | i | body 1.12 Y | |
| C1-L7 | Each operation's full depth in the depth table; stepped walls are fine | i | body 1.9 part | |
| C1-L8 | Record each channel's length and entry angle (to buy the drill) | iii | body 1.9 part | P27 |
| C1-L9 | Probe the tongue edges and the pocket mouth; mark "thin" for the shop | iii | — | a 1.11 row (P14) |
| C1-L10 | Scripted flip check, including a mirrored-DXF overlay and the stock size | iii | body 1.11 part | 1.11 checks only the origin and pins (P18) |
| C1-L11 | Through features as cross-checks | iii | — | a depth-table column (P18) |
| C1-L12 | Ask for Maestro's simulation | i | body 1.12 Y | |
| C1-L13 | Measure the blank (thickness, flatness, squareness) | iii | — | parts gate (P17) |
| C1-L14 | One origin, drawn and stated in words | i | body 1.12 Y | |
| C1-L15 | Pins drilled through, in one operation, from one side | iii | body 1.12 part | offer to the shop (P18) |
| C1-L16 | A round and a diamond pin, or a keying pin | iii | — | offer to the shop (P18) |
| C1-L17 | An L-shaped check slot in the waste | iii | — | offer to the shop (P18) |
| C1-L18 | Per-side files mirrored left to right | i | body 1.12 Y | |
| C1-L19 | Depth-table header: blank as received, faced 44.0, Z0 per side, crest | iii | body 1.12 part | P18 template |
| C1-L20 | Neck: glue face first | i | body 2.5 Y | |
| C1-L21 | Locate the neck on the same pins the fretboard uses | iii | — | P22 |
| C1-L22 | Hold the neck blank along its length | iii | — | shop question (P19) |
| C1-L23 | One origin for both sides; don't re-home | i | body 2.5 part | |
| C1-L24 | Heel and pocket on one radius parameter | i | body 1.9, 2.3 N | |
| C1-L25 | Feeds from a practice neck | iv | — | CAM is the shop's |
| C1-X1 | B3's "0.2–0.5 mm" has no source | ii | body 2.5 Y | right |
| C1-X2 | Re-cite "back first" and "through pins" away from B1·28 | ii | body 1.12 [B1·4] Y | right in the playbook; B1 still carries the old citation (superseded register) |
| C1-X3 | Strater finished with a flat end mill | ii | body 1.3, 1.12 Y | right |
| C1-X4 | Strater's control holes were cut from the top | ii | body 1.9 Y | right |
| C1-Q | Open questions: 14 for the shop, 4 parts, 4 for Josh | iii | body 1.12 part | wrong pointer ("C1 §4"); combine (P19); Josh's go to his open decisions |

#### C2: lutherie checks

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| C2-S1 | Stack-up conflict; cut deep | i | body 1.3, 1.11 Y | |
| C2-S2 | Trem routes don't fit the Gotoh; place them from `stud_y` | i | body 1.3, 1.9 Y | |
| C2-S3 | Toggle relief from the back | i | body 1.3 Y | |
| C2-S4 | Wire well in the bridge route | i | body 1.9 Y | |
| C2-S5 | Stud line; measure saddle travel; split the pickup depths | i | body 1.3 Y | |
| C2-S6 | Barrel jack; masking; 10 mm pot holes; balance OK | i | body 1.3, 1.9, 1.11 Y | |
| C2-B1 | Template: spring cavity 15.9 mm; claw screws 11.1 mm from the back with a 2.8 mm aircraft bit | iii | body 1.12 part | the numbers are missing (P27) |
| C2-B2 | Compensation ranges; witness points | i | body 1.3 Y | |
| C2-B3 | Low E may run out of travel; shorten the saddle spring | iii | — | set-up (E4–E6) |
| C2-B4 | If the rear limit is short by Δ, move the stud line Δ toward the tail | iii | — | P11, P17 |
| C2-B5 | Stud line to nut 641.35 ± 0.2 mm | i | body 1.11 Y | |
| C2-B6 | Trem route sizes, swing, plate seat; ≥ 1 mm under the plate at 12° dive | i | body 1.3, 1.9, 1.11 Y | |
| C2-H1 | Saddle height from the action and the nut clearance | i | body 1.11 Y | |
| C2-H2 | Fret plane at the saddle tops' lowest setting | i | body 1.11 Y | |
| C2-H3 | Gotoh S_min and S_max (estimates) | i | body 1.3 Y | |
| C2-H4 | Stack-up table; cut deep | i | body 1.3 Y | |
| C2-H5 | Stack parameters `h_sad_lo/hi`, `sad_min/max`, `heel_end_y` | iii | body 1.11 uses them; 1.3 lacks them | add them to the table |
| C2-P1 | Soapbar sizes | i | TODO decisions; body 1.3 N | |
| C2-P2 | Pole gap 1.6–3.2 mm | iii | — | set-up target (E4–E6) and the floor formula |
| C2-P3 | Pickup floor formula and windows | i | body 1.3, 1.11 part | the formula is only in C2 |
| C2-P4 | Pickup cover rim ≥ 2 mm below the surface | iii | — | check row (P14) |
| C2-P5 | Mounting-screw length ≈ floor to cover top + 10 mm | iii | — | parts list |
| C2-W1 | Wire paths and the drill-access rule | i | body 1.9, 1.11 Y | |
| C2-W2 | Drill sizes: ¼" for leads, ⅛–3/16" for ground; 12" aircraft bits | iii | — | parts list; P27 |
| C2-W3 | Shielding-foil thickness; rebate = cover + tape (+ finish) | iii | body 1.3 part | add to the cover parameters |
| C2-W4 | Ledge 7–8 mm wide where screws go | ii | body 1.3 `ledge_w` ~6 [B2] | **wrong version held**: change to 7–8 |
| C2-W5 | Drill-access check script (reverse ray clear) | i | body 1.11 part | |
| C2-W6 | Wire-well size; channels as lines in a Checks component | i | body 1.9 part | |
| C2-Ho1 | Pots: 10 mm holes, no counterbore | i | body 1.3 Y | |
| C2-Ho2 | Pot anti-rotation lug hole (3 mm, 10.4 mm off), or snap the lug off | iii | — | add to the holes group or the by-hand list |
| C2-Ho3 | Toggle: 6.5 mm hole and Ø18 mm relief | i | body 1.3 Y | |
| C2-Ho4 | Barrel jack: 12 mm bore and an 18–19 mm spot face | i | body 1.9 Y | |
| C2-Ho5 | A #11 jack in a counterbore (the alternative) | iv | — | not chosen; Josh hasn't confirmed (C2 owner Q2) |
| C2-Ho6 | Change the design file's "#11 on an edge plate" note | iii | — | status unknown; do it in the design file |
| C2-Ho7 | Strap buttons: 3.0 mm pilot, 24 mm deep, Ø13–14 mm spot face | iii | body 1.12 part | the spot faces belong in the model |
| C2-Ho8 | Cover screws: 1.6–2.0 mm pilots, 10–12 mm deep | iii | — | P27 |
| C2-Ho9 | Stud inserts cut by the CNC from the top; pressed in after finishing | i | body 1.3 part | "after finishing" → E4–E6 |
| C2-Ho10 | Neck clearance holes 4.8 mm, lightly countersunk | i | body 2.2 part | |
| C2-F1 | Nitro builds 0.06–0.1 mm a face | iii | — | basis for `finish_t` |
| C2-F2 | The masking list | i | body 1.9, 1.12 Y | |
| C2-F3 | `finish_t` for unmasked features | iii | — | add the parameter |
| C2-Ba1 | Part weights | iii | — | parts list |
| C2-Ba2 | Balance rule t ≥ 0.25 | i | body 1.11 part | |
| C2-Ba3 | Strap-button points in the model; the upper one at fret 11.7–12.5 on the horn's back | iii | — | model them, after Josh's call |
| C2-Ba4 | Find the neck's balance point on a dowel | iii | — | after the cut |
| C2-X1 | Pocket range 14.8–15.9 mm | iv | — | moot: the stack-up governs |
| C2-X2 | Drop 7–7.5° as a break-angle target | ii | body 2.4 Y | right (5° kept) |
| C2-X3 | Pilot = the screw's root diameter (StewMac) | i | body 2.4 Y | |
| C2-X4 | "2 mm past the tip" is unconfirmed; use StewMac's depth method | iii | — | P26 |
| C2-Q | Open questions: 4 for the shop, 6 parts, 5 for Josh | iii | body 1.12 part | combine (P17, P19, Josh's open decisions) |
| C2-Q5 | Don't port `hardware.py`'s `angle_deg` | iii | — | one line in the don'ts |

#### C3: classic designs

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| C3-S1 | Fender-sized block pocket; arm notch; the slot shows | i | body 1.3 Y | |
| C3-S2 | 6.5 lb is the whole guitar | i | body 1.3, 1.11 Y | |
| C3-S3 | The 1.55 kg allowance is low | i | body 1.3, 1.11 Y | |
| C3-S4 | The 1° pitch adds about 4.4 mm of string height | i | body 1.3 Y | |
| C3-S5 | String-to-floor check | i | body 1.11 Y | |
| C3-S6 | Long-bushing pots aren't the limit; the toggle is (also Note 2F) | ii | body 1.3 Y; body 1.9 N | **mixed**: 1.3 is right; 1.9 still says "at most 6 mm at each pot" |
| C3-S7 | Pocket side walls 9–11 mm | i | body 1.11 Y | |
| C3-S8 | Everything else in range | i | — N | no action |
| C3-T1 | Float the plate 3.2 mm, or deck it | iii | — | Josh's call; sets block clearance and set-up |
| C3-T2 | Spring cavity 18 vs 15.9 mm | iv | — | harmless |
| C3-T3 | StewMac's two-point front route, 28.6 mm deep | iv | — | the Gotoh drawing governs |
| C3-T4 | Pot hole 9.5 mm | ii | body 1.3 (10 mm, C2) Y | right |
| C3-N-A | Wood under the rod channel and screw engagement at the chosen heel | iii | — | check row (with B3-T4) |
| C3-N-B | Notes B, C, D, E, G, H, I (pickup floor, block, notch, plate, holes, walls, weight) | i | body 1.3, 1.9, 1.11 Y | grouped |
| C3-N-J | Weigh the blank; scale the density | iii | — | parts gate (P17) |
| C3-W | Reaching 6.5 lb needs a 1.0–1.1 kg body | iii | — | Josh's call (open decisions) |
| C3-P | Paid plans | iv | — | not bought |
| C3-A9 | Set-up targets as neck checks: action, relief, float | iii | — | P21 + E4–E6 |
| C3-A10 | Gibson, PRS and Fly neck depths; the Fly is 1–2 mm slimmer | iii | body 2.4 part | minor |
| C3-Q | Open questions: 1 for the shop, 6 parts, 4 for Josh | iii | — | combine; Josh's go to his open decisions |

#### D1: production practice

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| D1-S1 | Big ball noses; Minimum Radius at 6.35, 12.7 and 19.05 mm | i | body 1.3, 1.11 Y | |
| D1-S2 | Hand sanding after the CNC (PRS: about 1 h) | i | body 1.12 Y | |
| D1-S3 | Pinned vacuum fixtures; locating holes in areas routed later | i | body 1.12 Y | |
| D1-S4 | Tolerances; Thorn's oversize heel | i | body 1.3 Y | |
| D1-S5 | SCM: no guitar case study; the licence question | i | body 1.12 Y | |
| D1-A1 | No professional minimum for the roof | i | body 1.3 Y | |
| D1-A2 | Masters are carved by hand, then copied | iii | — | one line in mcp §5 ("why this split") |
| D1-A3 | Acclimate 30 days; thickness on a wide-belt sander | i | body 1.12 Y | |
| D1-F1 | A bull nose as an option | iv | — | The shop's call |
| D1-F2 | PRS's outside-in scallop path | i | body 1.12 Y | |
| D1-F3 | Feeds, climb cutting, downcut cutters, burnish marks | iv | — | CAM is the shop's (the burnish question goes in P19) |
| D1-F4 | Band-saw the rough outline first, then a fixture | iii | body 1.12 part | add as an option (P19) |
| D1-F5 | Round-overs: no professional source; keep the fillet in the model | i | body 1.12 Y | |
| D1-F6 | Angled flat cavity floor as a middle option; PRS's knob contours | iii | body 1.9 part | add to the 1.9 fallbacks |
| D1-F7 | Cut the top with the flat back down | iv | — | The shop's call |
| D1-F8 | Taylor's and Fender Custom Shop's neck sequences | iv | — | reference |
| D1-F9 | Warmoth finishes ≤ 0.30 mm | i | body 1.9 masking Y | |
| D1-F10 | Finishing the neck back by hand is normal | iii | — | one line in body 2.5 |
| D1-F11 | Inspection after the CNC (cracks, streaks, dips, lumps) | iii | — | P24 |
| D1-V | Verdict table 3.1 (14 rows) | i | body 1.3, 1.9, 1.11, 1.12 Y | grouped |
| D1-C7 | PDF line: sanding removes 0.3–0.4 mm, so don't leave more | iii | body 1.12 part | depth-table header (P18) |
| D1-C8 | `pocket_clr` 0 and `heel_over` 0.2–0.4 mm in the neck parameters | ii | body 1.3 Y; body 2.2, 2.6 N | **mixed**: 2.2 lacks `heel_over`; 2.6 still lists clearance as open |
| D1-C10 | Plan line: about 1 h of sanding plus the neck fit | iii | body Part 3 | STATUS and plan |
| D1-Q | Open questions: 9 for the shop, 2 parts, 3 for Josh | iii | body 1.12 part | combine (P19; Josh's open decisions) |

#### D2: professional design and handoff

| ID | Finding | V | Where (tag) | Note |
|---|---|---|---|---|
| D2-S1 | Facts from the Maestro manual | i | body 1.12 Y | |
| D2-S2 | The dome method is professional in principle | i | body 1.1 Y | |
| D2-S3 | STEP for 3-axis work; no STL; ask for the shop's template | i | body 1.12 Y | |
| D2-S4 | Our pocket clearance is tighter than shops quote | i | body 1.3 Y | |
| D2-S5 | Contour map and stations; Maestro's simulation | i | body 1.12 Y | |
| D2-A1 | Horizontal holes from edge rectangles | i | body 1.12 Y | |
| D2-A2 | A continuous border instead of tabs | i | body 1.12 Y | |
| D2-A3 | No public account of how the Fly was modelled | iv | — | informational |
| D2-M1 | Software by maker | i | body 1.1 part | |
| D2-M2 | A SubD crease kills curvature (supports the numeric crease) | i | body 1.5, 1.7 N | add a [D2] tag beside B1 |
| D2-M3 | Scan, then surface | iv | — | ruled out: outline from the photo, no scans |
| D2-M4 | Class-A surfacing not needed; G2, Zebra and sections are enough | iii | — | one line in body 1.5 |
| D2-D1 | Concave radius vs the cutter | i | body 1.11 Y | |
| D2-D2 | The slope threshold is a CAM setting (the shop's) | ii | body 1.11 (30°/45° bands, D1) Y | right for now; re-band at the shop's angle (P20) |
| D2-D3 | Flats for hardware are fine | i | body 1.5 N | |
| D2-D4 | Bounding the 3D pass | i | body 1.12 Y | |
| D2-D5 | STEP is the master; a contour map is the human check | i | body 1.12 Y | |
| D2-J1 | Clean, closed vectors; layers by operation; a contour-line layer | iii | body 1.12 part | P18 |
| D2-J2 | Job shops refuse STL; ±0.13 mm | i | body 1.12 Y | |
| D2-J3 | WoodWOP layer conventions | iv | — | not our machine |
| D2-J4 | CAM vendors want STEP from a solid modeller | i | body 1.12 Y | |
| D2-H1 | Maestro's face layers (1 top, 6 back): a one-file option | iii | body 1.12 part | offer both (P18, P19) |
| D2-H2 | The shop owns the fixture, the pins and the zero | i | body 1.12 Y | |
| D2-T1 | Tolerance table | i | body 1.12 Y | |
| D2-T2 | First-article list for the shop day | iii | — | P24 |
| D2-SC1 | Send one closed solid | iii | body 1.12 part | P18 |
| D2-SC2 | Profile direction matters: draw every profile one way | iii | — | P18 |
| D2-SC3 | Absolute coordinates refer to the project's zero | iv | — | The shop's side |
| D2-V | Verdict table (23 rows) | i | body 1.1–1.12 Y | grouped; #11 is B2-P5, #16 is D2-D2 |
| D2-A12 | Depth-table columns for face and direction | iii | body 1.12 part | P18 |
| D2-A13 | 1.13 don'ts: no 3D curves in a DXF; Strater's numbers aren't targets | iii | body 1.13 | missing |
| D2-Q | Open questions: 9 for the shop, 2 parts, 3 for Josh | iii | body 1.12 part | combine |

**Counts:**

| File | i | ii | iii | iv | Rows |
|---|---|---|---|---|---|
| A0 | 15 | 0 | 1 | 0 | 16 |
| A1 | 32 | 3 | 11 | 8 | 54 |
| A2 | 35 | 0 | 11 | 7 | 53 |
| A3 | 5 | 1 | 0 | 0 | 6 |
| B1 | 52 | 7 | 11 | 9 | 79 |
| B2 | 38 | 5 | 7 | 6 | 56 |
| B3 | 37 | 6 | 14 | 4 | 61 |
| C0 | 1 | 3 | 0 | 2 | 6 |
| C1 | 20 | 4 | 15 | 3 | 42 |
| C2 | 26 | 2 | 21 | 2 | 51 |
| C3 | 8 | 2 | 7 | 3 | 20 |
| D1 | 11 | 1 | 8 | 4 | 24 |
| D2 | 18 | 1 | 9 | 4 | 32 |
| **All** | **298** | **35** | **115** | **52** | **500** |

Counted by script from the verdict column above, one per table row; grouped rows count once.

**The (ii) verdicts:** 30 of the 35 hold the right version. Four hold a wrong or mixed value: C2-W4 (`ledge_w`), C3-S6 (the pot lid in 1.9), B2-P5 (depths in sketch names) and D1-C8 (`heel_over` missing on the neck side). A fifth, A3-6, is a wording fix: rollback is marked "tested" in mcp §3.

### 2.3 Part 3: structure that agents can act on

**What gets in the way today**
- **No entry point.** No `CLAUDE.md` in the project. The global CLAUDE.md and auto-memory carry project rules: "no test cuts", "trace from the gold Fly photo", "decisions in files", "agent design review". A fresh session started elsewhere won't see them.
- **Status, decisions, history and method are mixed.** `TODO.md` is a journal; its "Now" section is about 310 lines of dated entries. Body Part 3 is a plan. Body 1.3 holds both generic defaults and this guitar's values. Deferrals ("don't raise until the rebuild") sit inside log paragraphs.
- **Size.** A session that reads TODO and both playbooks spends about 45,000 tokens before doing anything; the research adds about 130,000 more. TODO already sits at the edge of one Read call.
- **Paths point into the run folder** (`runs/2026-10-25-offset-fly/drawings/fusion/…`, `editor/extra.py`). A fresh folder breaks them.
- **Tags are uneven.** Mcp writes `[A2 37]`; body writes `[B1·3]`, `[C2 §1]` or `[D1 §1]`. Section tags such as `[C2 §1]` point to a summary, so an agent can't find the source behind a step.
- **No superseded register.** Corrections live in later files (C1 §4, C2 §2.8, D1 §3.1, D2 §3), so an agent reading B1 or B3 alone picks up the old version.

**Recommendations**
1. **Entry point:** a short `CLAUDE.md` at the project root, about 60–80 lines. It covers what the project is, the reading order, the hard rules and a pointer to the index. Draft below.
2. **One request-to-procedure index:** `playbooks/INDEX.md`, one screen long, mapping Josh's phrases to P-numbers (section 3, item 1).
3. **Decisions and status apart from method:**
   - `STATUS.md` holds the stage, the last thing done, the next three actions and the blockers; at most 60 lines, rewritten at the end of each session;
   - `decisions/DECISIONS.md` holds settled decisions, one line each, with ID, date, Josh's words and what it supersedes;
   - `decisions/OPEN.md` holds Josh's pending calls with their trade-offs and "deferred until" notes;
   - `decisions/log/YYYY-MM.md` is the dated change log, append-only (today's TODO journal goes here as history).
4. **Playbooks: generic method only.** Move this guitar's values into `design/parameters.md`: one table with name, value, unit, source tag (drawing, estimate, measured, decision, research ID) and note. The playbooks keep the rules and the start values with their sources.
5. **File size:** split each playbook by job; aim for 100–250 lines (under about 20 KB) per file, so an agent reads only the procedure it needs. Keep STATUS under 60 lines, the index to one screen and DECISIONS under 200 lines.
6. **Research as an appendix with stable IDs:**
   - keep the files as they are (A0…E6) and add `research/README.md`, which lists each file's scope and date, defines the finding-ID scheme used in this audit (`<file>-<list><n>`, for example `B1-D3`) and keeps the **superseded register** (for example, B3-D10 → C1-X1; B2-R8 → the flat-floor decision; B2-P5 → D2 §1; C0-2, C0-3, C0-4 → D1 and D2);
   - playbook steps cite finding IDs, or source IDs for raw facts (`[C2·1]`), never a bare section.
7. **What a session reads first:**
   - CLAUDE.md (loaded automatically);
   - STATUS.md;
   - INDEX.md, to match the request;
   - the one procedure file it names;
   - the decisions it touches, in DECISIONS.md and OPEN.md;
   - if Fusion is involved, the read-only state report and its comparison with the last saved snapshot (P0).

   Research is read only when a procedure cites it or the learning loop (P32) needs it.
8. **Starting geometry goes in `design/`, not in the editor's code:**
   - `outline.json` (named points);
   - `outline.dxf`;
   - `body-profile.dxf` (outline plus the floor under the neck);
   - `crease-line.dxf`;
   - `edge-heights.csv` (draft 11's design values);
   - the gold Fly photo trace, with its scale.

**Proposed tree for a fresh, self-contained project folder**

```
offset-fly/
├── CLAUDE.md                      entry point: what, read order, hard rules, index link
├── STATUS.md                      stage, last done, next 3, blockers (≤ 60 lines)
├── .mcp.json                      {"mcpServers":{"fusion":{"type":"http","url":"http://127.0.0.1:27182/mcp"}}}
├── playbooks/
│   ├── INDEX.md                   request → procedure (P0–P33)
│   ├── P32-learning-loop.md
│   ├── fusion/                    split of today's fusion-claude-mcp.md
│   │   ├── setup.md               §2, plus P30 troubleshooting
│   │   ├── working-loop.md        §4, §5 (coaching), P0 state check
│   │   ├── script-conventions.md  §6
│   │   ├── inspection.md          §7, §8
│   │   ├── save-export.md         §9, P31
│   │   └── recovery.md            P29, P30
│   ├── body/                      split of today's Part 1
│   │   ├── method-timeline.md     1.1, 1.2, 1.4
│   │   ├── dome-crease-edges.md   1.5–1.8, P5
│   │   ├── routes-holes.md        1.9, 1.10
│   │   ├── checks.md              1.11, P14, P8 strength
│   │   └── changes.md             P7, P9–P13
│   ├── shop/
│   │   ├── export-package.md      1.12, P18, depth-table template
│   │   ├── questions.md           P19 (one combined list)
│   │   └── after-feedback.md      P20
│   ├── neck/
│   │   ├── model.md               Part 2.1–2.4, P21
│   │   ├── cnc.md                 2.5, P22
│   │   └── templates.md           P23
│   ├── after-the-cut/             E4–E6, plus P24, P26, P27
│   └── new-project.md             P1
├── decisions/
│   ├── DECISIONS.md               settled, one line each, with IDs
│   ├── OPEN.md                    Josh's pending calls; deferrals with triggers
│   └── log/2026-12.md             dated change log (today's TODO journal)
├── design/
│   ├── parameters.md              every value with its source tag
│   ├── outline/                   outline.json, outline.dxf, body-profile.dxf, crease-line.dxf, edge-heights.csv
│   └── references/                gold Fly photo + trace, NiteFly heel measurements
├── parts/
│   ├── parts-list.md              part, model, status, drawing, measured values, weight
│   └── drawings/                  makers' PDFs (Gotoh FE1, P-90, CTS, Switchcraft…)
├── fusion/
│   ├── lib/fusion_mcp.py          shell client (fallback)
│   ├── lib/common.py              mm(), V(), ensure_param(), health_report()
│   ├── scripts/sNN_<stage>.py     build stages in timeline order
│   ├── checks/                    state_report.py, probes.py, stackup.py, flipcheck.py …
│   ├── state/last.json            state snapshot written at session end
│   └── shots/                     fixed-view screenshots by stage
├── tools/
│   ├── strength/                  fea.py, horn_test.py (from drawings/strength)
│   ├── dxf_check.py               ezdxf entity/closed/Z check
│   └── templates_pdf.py           1:1 PDF maker for templates and station sheets
├── shop/
│   ├── outbox/YYYY-MM-DD/         every package sent, with its README for the shop
│   └── answers.md
├── research/
│   ├── README.md                  scope per file, ID scheme, superseded register
│   ├── A0 … E6 *.md
│   └── downloads/
└── archive/                       pointer to runs/2026-10-25-offset-fly (editor, drafts 1–11)
```

**Draft `CLAUDE.md` (project root)**

```markdown
# Offset fly: an electric guitar, modelled in Autodesk Fusion, cut on a 3-axis CNC (computer numerical control) router, built by hand

Read first, every session: STATUS.md, then playbooks/INDEX.md, then only the procedure it names.
Decisions: decisions/DECISIONS.md (settled) and decisions/OPEN.md (Josh's pending calls; respect "deferred until").
Values: design/parameters.md. Never hard-code a number a parameter holds.

Hard rules
- Settled, don't reopen: outline (horn C), horns, controls and side jack, neck angle (1° on the heel, flat pocket floor),
  Gotoh 510TS-FE1 37 mm, standard P-90 soapbars. The headstock is Josh's own design (never Parker or Fender shapes).
- No test cuts, MDF (medium-density fibreboard) or practice blanks. The first cut is the alder body.
- Trace and check the outline against the gold Fly photo, never the EGIL 3D model.
- Josh sculpts the dome in Fusion's Form workspace; Claude scripts everything numeric and coaches.
- Never save, close or export to the shop unless Josh says so. Never call purchase, editImage or generatePowerpoint.
- Industry practice outranks our own past lessons. If a request isn't covered: playbooks/P32-learning-loop.md.
- Log decisions as they happen (decisions/), and rewrite STATUS.md before the session ends.
- Visual comparisons with the Fly: a fresh, no-context reviewer on neutral A/B packs before showing Josh.
Fusion: start Fusion, open the design, then start Claude. Server http://127.0.0.1:27182/mcp (.mcp.json).
```

---

## 3. Playbook text, ready to paste

Each procedure says where it belongs. Paths use the proposed tree; until it exists, read `fusion/` as `runs/2026-10-25-offset-fly/drawings/fusion/` and `decisions/` as TODO.md. Tags: `[B1·3]` is a source; `[C2 §2.4]` a research section; `[A1-E2]` a finding ID from Part 2; `[TODO 12 Dec]` the run log; `[memory]` Josh's saved rules; "my judgement" means no source gives it.

### 3.1 Request-to-procedure index (playbooks/INDEX.md)

| Josh says (or means) | Do | Today it lives in |
|---|---|---|
| "Where are we?", "what's next?", start of any session | **P0** | — |
| "Start a new guitar" | **P1** | — |
| "Set Fusion up", "connect Claude to Fusion" | **P2** = mcp §2 | mcp §2 |
| Any change Claude makes in Fusion | **P3** = mcp §4, plus P0's snapshot | mcp §4 |
| "Walk me through this dialog", "what should I pull?" | **P4** = mcp §5 | mcp §5 |
| "Tweak the dome", after any Form edit | **P5** | body 1.5 (part) |
| "Change the crease or scoop" | **P6** = body 1.7, then P5's re-checks | body 1.7 |
| "Move this line/point", "change the outline" | **P7** | — |
| "Is it strong enough?", "make the arm/horn thinner" | **P8** | TODO only |
| "Add/remove a belly cut or forearm bevel" | **P9** | body 1.10 (part) |
| "Add/remove a pickup or a control" | **P10** | — |
| "Try a different bridge/pickups/jack/tuners" | **P11** | body 1.12 (part) |
| "Change the scale / thickness / wood" | **P12** | — |
| "Does this part fit?" | **P13** | body 1.11 (part) |
| "Run the checks", before any export | **P14** | body 1.11 |
| "What does it weigh?", "will it neck-dive?" | **P15** = mcp §7.3 + body 1.11 rows | mcp §7.3 |
| "Show me", "compare with the Fly", "get fresh eyes" | **P16** | mcp §8 (part) |
| "The parts arrived", "I measured X" | **P17** | body 1.12 (part) |
| "Get the files ready for the shop" | **P18** | body 1.12 (part) |
| "What do we ask the shop?" | **P19** | body 1.12 (part) |
| "the shop said…" | **P20** | — |
| "Design the neck", "change the neck" | **P21** = body Part 2, plus additions | body 2 |
| "Neck files for the CNC" | **P22** = body 2.5, plus additions | body 2.5 |
| "Make templates" | **P23** | — |
| Shop day; "the body's off the machine" | **P24**, then the after-the-cut playbook | — |
| "How do I finish/fret/wire/set it up?" | **P25**: after-the-cut playbook (E4–E6) | — |
| "Fit the neck", "drill the neck holes" | **P26** | body 2.4 (part) |
| "Drill the hand holes", "which drill do I buy?" | **P27** | body 1.12 (list) |
| "Build the stock/flip geometry" (pinned: only when Josh opens it) | **P28** = the flip part of P18 | body 1.12 (part) |
| "The timeline's broken", "everything's red" | **P29** | mcp §4 (part) |
| "Claude can't reach Fusion", "Fusion updated" | **P30** | mcp §2.2 (part) |
| "Save a version", "go back to yesterday's" | **P31** | mcp §9 (part) |
| Anything not in this table | **P32**, the learning loop | — |
| "Log that", "I've changed my mind" | **P33** | mcp §4 (part) |

### 3.2 P32: the learning loop (playbooks/P32-learning-loop.md)

When Josh asks for something no procedure covers:

1. **Look before researching.**
   - Search the index, the playbooks, `decisions/` and `research/` (grep the topic and its synonyms).
   - If the research has it but no playbook does, skip to step 6 and write it.
2. **Sort the question.**
   - **Josh's decision:** ask him; don't research it.
   - **The shop's call** (CAM, hold-down, tools): add it to `shop/questions.md` (P19); don't research it.
   - **Settled topic:** don't reopen it. Report a conflict as a check to run.
   - **CAD (computer-aided design) or lutherie method:** go on.
3. **Tell Josh the plan in one line:** the question, how many web calls roughly (15–30 for a narrow question), and whether downloads are needed. Free public downloads are approved (13 Dec); anything else needs his yes.
4. **Research, professional sources first.** In order [E-brief]:
   - maker documents and drawings;
   - Autodesk Help, the API reference and the server's own `apiDocumentation` read;
   - StewMac, luthier schools, well-known books, trade press;
   - working professional builders;
   - hobby forums only where a professional speaks, or as labelled anecdote.

   Read in full where you can. Tag each source [read], [snippet] or [blocked]. Put downloads in `research/downloads/<id>/<name>/`, record name, URL and size, and never run anything from them.
5. **Write a research note:** `research/<ID>-<slug>.md`, with the next free ID (F1, F2…). Sections:
   - question;
   - summary;
   - findings, each with an ID (`F1-1`…);
   - playbook text ready to paste;
   - open questions;
   - sources.

   Metric first, inches in brackets.
6. **Update the playbook.**
   - Add or change the procedure step in the imperative, tagged with the finding IDs.
   - Industry practice outranks our past lessons [E-brief].
   - If it contradicts an existing step, replace the step. Don't leave two versions. Add the old one to the superseded register in `research/README.md` with the reason.
   - If it's a new kind of request, add a row to INDEX.md.
7. **Log it** in `decisions/log/`: date, what changed, why, finding IDs. If it changes what's next, update STATUS.md.
8. **Report to Josh:** what you found, what changed, and any decision it needs from him. Don't act on anything that changes a settled decision until he says so.
9. **Our own discoveries:** when a script teaches us something (an API quirk, a test result), record it as "(tested, date)" in the playbook step and in `research/A3-live-checks.md`.

### 3.3 Missing procedures that need only writing

#### P0. Start a session ("where are we?", "what's next?")

Belongs in: CLAUDE.md (one line) and `playbooks/fusion/working-loop.md`.

1. **Read in order:** STATUS.md; DECISIONS.md and OPEN.md; then the procedure the index names.
   - Until the restructure lands, read instead: TODO.md "Decisions", the last 40 lines of "Now", and `build-brief.md` [memory: decisions in files].
2. **If Fusion is involved:**
   - check the server answers (`/mcp`, or `fusion_mcp.py read '{"queryType":"document","operation":"open"}'`) [A0-09];
   - confirm the active document is the project's (its name is in STATUS);
   - run the state report read-only [mcp §7.1].
3. **Compare** the report with `fusion/state/last.json`: timeline count, last group, parameter values. Any difference is Josh's hand edit. Describe it and never overwrite it [A1-E2, mcp §6.5].
4. **Answer "where are we?" in ten lines or fewer:**
   - the stage;
   - the last thing done;
   - the next three actions;
   - blockers: Josh's open decisions, parts not measured, shop answers pending.
5. **Respect deferrals.** Don't raise an OPEN item before its trigger. Today: "keep the 1° and deepen the pocket, or drop the pitch" waits for the rebuild stage (Josh, 13 Dec) [TODO].
6. **At the end of the session:**
   - write the state snapshot to `fusion/state/last.json`;
   - rewrite STATUS.md;
   - append to the change log.

#### P1. Start a new guitar project

Belongs in: `playbooks/new-project.md`.

1. Create the folder from the tree in section 2.3. Copy the generic playbooks; put no project values in them.
2. **Ask Josh in plain text** (no buttons, since he must type the answers):
   - the idea and reference guitars;
   - scale; neck joint; bridge; pickups; controls and jack;
   - wood and thickness; finish;
   - who makes what;
   - The shop's machine (axes), software and file input;
   - hardware already owned;
   - dates.
3. Record each answer as a decision (P33). Put the open ones in OPEN.md.
4. **Outline.** Get an approved source: Josh's drawing, or a trace on a reference photo calibrated to a known length. Save it as JSON and DXF in `design/outline/`. Frame: x = 0 on the strings, y = 0 at the scale point [body coordinates].
5. **Hardware.** Save each maker's dimension drawing in `parts/drawings/`. Enter its parameters tagged "drawing" [body 1.12].
6. **Run the lutherie checks on paper before modelling the carve:**
   - stud line;
   - string-height stack-up;
   - pickup windows;
   - wood over the cavity at each control;
   - wire-drill access;
   - balance [C2 §2.1–2.7, C3 §2.2].

   On this guitar three conflicts surfaced only after eleven drafts [C2 §1].
7. Send the shop questions early (P19).
8. Build in timeline order (body 1.2), using P3 for every change.

#### P5. After a Form edit (or "tweak the dome")

Belongs in: body 1.5, as a new subsection "After every Form edit".

1. **Coach the edit** (mcp §5). Move rows and loops in small steps. After a big pull, check the Split before going on [B1-Ma1].
2. **When Josh clicks OK:**
   - run the state report;
   - check the health of every item after the Form. The Split, the crease cut and the fillets fail first [mcp §4, A2-G].
3. **Crest and undercuts.** The crest must stay ≤ `t_blank`. Run Draft Analysis from +Z to confirm nothing faces down [body 1.5].
4. **Seats.** Section Analysis through the bridge, both pickups and the pocket: the seats must stay flat and at height [B1·14].
5. **Thickness probes** on the 20 mm grid and at the named floors (body 1.11) [mcp §7.2].
6. **Zebra screenshot** from the fixed raking view, beside the previous version's [mcp §8].
7. **Horns, weight, radius.**
   - If horn rows moved, run P8.
   - Weight [mcp §7.3].
   - Ask Josh to run Minimum Radius Analysis at `r_ball` (it's GUI-only) [body 1.11].
8. **Log the change.** Ask Josh whether to save a version [mcp §4].
9. **If Finish Form fails:**
   - run Repair Body (swap a star or T-point, or Autorepair), then Make Uniform, and look again, since Make Uniform moves the shape;
   - if errors stay, rebuild the cage rather than add points [B1-Ma3, B1·9].
   - Better Display mode shows star points at G1; Better Performance shows them at G0 [B1-Ma2].

#### P7. Move a line or point on the outline

Belongs in: `playbooks/body/changes.md`.

1. **Pin down the change:** which named point (the design file's names), which way, how many millimetres.
   - Show a plan view with the point labelled over the gold Fly photo trace. Never compare with the EGIL model [memory: Fly outline reference].
   - A calibrated Canvas of that photo in Fusion helps Josh judge [B1-St2].
2. **Edit the source of truth first:** the outline JSON in `design/outline/`, using the editor's checks (horn strength index, controls, neck joint) [TODO]. Re-export `outline.dxf` and `body-profile.dxf` (with the floor under the neck).
3. **Change the Fusion sketch in place, in one scripted stage.**
   - Move the fitted spline's fit points to the new coordinates.
   - Don't delete and redraw the spline: the blank's extrude references its profile, and everything downstream follows it [A2-Q3c, mcp §6.5].
   - E3 may refine how best to edit fitted splines through the API.
4. **Form plane.** Check it still overhangs the outline by ≥ 25 mm all round; widen it if not [B1 §8].
5. **Health.** Check every item's health, and that the floor under the neck still closes [body 1.4].
6. **Re-run the checks that move with the outline:**
   - control rims ≥ 30 mm from the edge [TODO 12 Dec];
   - side-jack edge ≥ 25 mm; armpit edge ≥ 20 mm [body 1.11];
   - P8 if a horn or the armpit moved;
   - weight;
   - balance if a horn moved (it carries the strap button) [C2 §2.7].
7. **Origin.** The origin stays on the string centreline. Record the new bounding-box offset for the shop [C1 §1].
8. **Log it** with before and after plan shots.

#### P8. Check strength; make a horn ("arm") thinner

Belongs in: `playbooks/body/checks.md`, as a new section "Strength".

**What we know** (TODO, 12–13 Dec):
- **The tools.** `tools/strength/fea.py` is an orthotropic wood model on Wood Handbook values. `horn_test.py` models the upper bass body, held at its cuts, with 150 N at the strap button along the horn, sideways and on its face. The horn is flattened to a thickness t beyond its root.
- **What governs.** Strap pull is small (about 0.5 MPa); knocks govern. The weak spot is the narrow part on the cutaway side, near design (−92, −262).
- **The reference.** Today's horn (og_revisited_2_final, 31.9 mm pinch, uncarved, alder) breaks at about 2.5 kN on its face and 2.7 kN sideways.
- **To match it,** horn C's narrow part needs about: alder ≥ 38 mm, soft maple ≥ 30 mm, hard maple ≥ 27 mm.
- **Results are comparisons only.** Wood varies 20–30 %, knocks aren't static loads, and the model leaves out grain runout and the strap-button hole.

**Steps:**
1. Ask Josh which horn, how much thinner, and why (look, weight, feel).
2. Probe the horn as it is now across its narrow part and root [mcp §7.2]. Record the minimum.
3. Run `horn_test.py` (shape-tooling venv) at the proposed thickness and wood, against the reference. Report the ratio of breaking forces.
4. If the ratio is ≥ 1.0, or Josh accepts the ratio you've stated:
   - coach the Form edit on that horn's rows (P5), or change the crease parameters (body 1.7);
   - re-probe, and repeat step 3 on the real minimum.
5. If it's < 1.0 and he still wants it thinner, offer what worked before: widen the horn in the outline, as horn options C and D did [TODO 12 Dec]; or a stiffer wood (P12).
6. Log the numbers, the wood and the caveats.

#### P9. Add or remove a belly cut or forearm bevel

Belongs in: body 1.10.

1. **Confirm with Josh:** which (a forearm bevel on the top of the bass lower bout, or a belly cut on the back), where, and how deep. None is planned today [body 1.10].
2. **Forearm bevel:**
   - a tilted construction plane, its angle and depth parameters, plus an associative 3-point arc sketched on it;
   - split or extrude-cut, with the body as the only participant;
   - if the contour wraps over the edge, make a separate tool body and Combine-cut [B1-Md1, B1-C1].
3. **Belly cut:**
   - a profile sketch and an angled plane through both faces, then cut [B1-Md2];
   - keep it off both cover areas, since the back stays flat there (decided 12 Dec) [body 1.10].
4. **Timeline.** Put it in group 8: after the dome and crease, before the round-overs [body 1.2].
5. **Reference depths.**
   - A vintage Strat arm contour leaves about 9.5–12.7 mm (⅜–½") of side at its deepest; budget bodies are shallower [B1-C5].
   - No published belly-cut depth exists [B1-C8]. Run P32 if Josh wants a number.
6. **Re-check:**
   - Accessibility from the side it's cut from;
   - Minimum Radius at `r_ball` where it meets the dome;
   - floors (armpit ≥ 20, jack edge ≥ 25);
   - P8 if it reaches a horn;
   - weight;
   - the cavity roof, for a back cut near the control cavity.
7. **To remove one:** suppress it. Delete it only if Josh says so [mcp §6.5].

#### P10. Add or remove a pickup or control

Belongs in: `playbooks/body/changes.md`.

1. **To remove:**
   - suppress the route, hole and dummy features [B1-St9];
   - delete only stages Claude owns that have nothing after them [mcp §6.5];
   - update the depth table, the by-hand list and the wire channels.
2. **To add a pickup:**
   - route sketch on `Top of blank`, in its own sketch;
   - size from the maker's drawing;
   - corners ≥ `r_tool + corner_margin`;
   - floor depth from the string-to-floor window [body 1.9, C2 §2.3].
3. **To add a control:**
   - hole on the top datum, cut from the top [body 1.9];
   - rims ≥ 30 mm from the edge and about 21 mm apart [TODO 12 Dec];
   - knob tilt ≤ about 8°, or a spot face [body 1.11];
   - extend the cavity to reach it, keeping ≥ 3.2 mm of wood over it, and apply the toggle rule if it's a switch [body 1.3].
4. **Re-check:**
   - walls between routes (`measureMinimumDistance`);
   - drill access for every new wire channel, adding a wire well where a channel can't be drilled straight [C2 §2.4];
   - cavity-roof probes;
   - balance and weight;
   - P8 if the change is near a horn.
5. Update the parts list, the decisions and the depth table.

#### P11. Try a different part

Belongs in: `playbooks/body/changes.md`.

1. **Drawing.** Find the maker's dimension drawing (free and public) and save it to `parts/drawings/` with its URL and date.
2. **Parameters.** Enter or change them, each tagged "drawing", "estimate" or "measured" [body 1.12].
3. **Place it from the right reference:**
   - a vibrato from its stud or pivot line (`stud_y`), never from y = 0 [C2 §2.1];
   - pickups from the string-to-floor window [C2 §2.3];
   - a jack from its wall thickness and spot face [C2 §2.5].
4. **Dummy.** Rebuild its component as simple real-size bodies, with travel states. For a vibrato: at rest, full dive, full pull-up [body 1.2 group 14].
5. **Re-run the checks the part touches:**
   - stack-up and saddle envelope (bridge);
   - pickup windows (pickups);
   - toggle and pot lids;
   - jack wall;
   - tuner break angles (tuners);
   - Interference at each travel state;
   - weight and balance with the part's weight [body 1.11].
6. **Short saddle travel.** If the travel falls short of the low E's witness point by Δ, move the stud line Δ toward the tail [C2-B4].
7. Update the parts list, log the decision, and mark the part "measure before the cut".

#### P12. Change the scale, thickness or wood

Belongs in: `playbooks/body/changes.md`.

**Scale:**
1. Change `scale`; the fret expressions follow [body 2.2].
2. Move the stud line by the bridge maker's rule for that scale. StewMac's 6.35 mm (¼") is for 25.5" [C2·1]; for any other scale, run P32 first.
3. Re-check:
   - neck pickup vs board end (17 mm today);
   - pickup windows and the stack-up;
   - the pocket's arc against the fret positions;
   - balance.

**Thickness:**
1. Change `t_blank`. The `Top of blank` datum moves, and route depths are measured from it, so every floor moves with it [body 1.9].
2. Re-check:
   - crest ≤ `t_blank`;
   - bridge ≥ `bridge_min` (about 40 mm for the 37 mm block);
   - the stack-up, since H_fp depends on `t_blank − pocket_d` [C2 §2.2];
   - the lids; the wood under the pocket floor;
   - weight;
   - what blanks are sold (8/4 alder surfaced two sides can be exactly 1¾") [TODO].
3. Call `design.computeAll()` after a batch of parameter changes, then check health [A2-Q4b].

**Wood:**
1. Set `rho_*` from the real blank (weigh it, P17) [C3-N-J].
2. Re-run P8 with the new wood's values. For reference (specific gravity / modulus of elasticity in GPa / modulus of rupture in MPa) [TODO]:

   | Wood | Specific gravity | MOE (GPa) | MOR (MPa) |
   |---|---|---|---|
   | Red alder | 0.41 | 9.5 | 68 |
   | Soft maple | 0.54 | 11.3 | 92 |
   | Hard maple | 0.63 | 12.6 | 109 |

3. Re-check weight and balance. How finishing differs by wood → the after-the-cut playbook (E4–E6).

#### P13. Check that a part fits

Belongs in: `playbooks/body/checks.md`.

1. **Dummy.** Build it from the drawing (P11, step 4) as its own component. Cuts leave it alone because every cut sets `participantBodies` [mcp §6.6].
2. **Interference.** Ask Josh to run Inspect > Interference with each dummy at each travel state. From a script, measure clearances with `measureMinimumDistance` [mcp §7.4].
3. **Corners.** A route's corner radius must be ≤ the part's own corner radius, or the part sits proud [B2-R6].
4. **Heights.** Section Analysis along the strings with the neck, board, frets and bridge dummy [C2 §2.2].
5. **Report** each clearance with the part's source tag. "Drawing" values are re-checked at the parts gate (P17).

#### P14. Run the checks

Belongs in: `playbooks/body/checks.md` (it frames body 1.11).

1. **Scripted checks.** Run them read-only, one script per group, each printing one JSON (JavaScript Object Notation) line:
   - floors; lids; walls;
   - stack-up; stud line; pickup windows;
   - wire access; weight; balance;
   - flip geometry [body 1.11].

   Read parameters in mm through `unitsManager.evaluateExpression` [A2-Q1].
2. **GUI-only analyses.** Ask Josh to run them, then read his screenshots [mcp §7.5]:
   - Accessibility from +Z and −Z;
   - Draft;
   - Minimum Radius at 6.35, 12.7, 19.05 mm and `r_ball`;
   - Curvature Map.
3. **Add these rows to 1.11:**
   - thickness at the tongue's edges and the walls at the pocket mouth, marked "thin: tabs or a light final pass" for the shop [C1-L9];
   - pickup cover rim ≥ 2 mm below the surface [C2-P4];
   - wood under the truss-rod channel at the heel (heel thickness − 9.53 mm), and screw engagement [B3-T4, C3-N-A];
   - the list of through features that must line up from both sides [C1-L11].
4. **Report.** Write `checks/report-<date>.md`: row, value, target, pass or fail, source.

#### P16. Show, compare, get fresh eyes

Belongs in: `playbooks/fusion/inspection.md`.

1. Use the fixed views [mcp §8]. The true-scale 3D viewer page can be rebuilt (TODO: `export_viewer.py`, `carve-viewer` in `.claude/launch.json`).
2. **To judge the look against the Fly:**
   - build a neutral A/B pack: labels A and B only; same views, scale and contours;
   - start a reviewer agent with only those files;
   - read its report before showing Josh [memory: agent design review; A1-R2].
3. No height-exaggerated 3D views (Josh, 12 Dec) [TODO].

#### P17. Record a measured part (the parts gate)

Belongs in: body 1.12 (parts gate), as a measurement sheet.

1. **Measure what each part needs:**

   | Part | Measure | Source |
   |---|---|---|
   | Gotoh 510TS-FE1 | each saddle's front and rear string contact relative to the studs; string height above the plate's underside with saddles down and up (S_min, S_max); stud lift; insert body and knurl diameters; block thickness and swing; arm-insert depth; weight | [C2 §4, C3 §4] |
   | P-90s | cover height; overall height; pole protrusion; screw spacing and length; spring length free and squashed; weight | [C2 §4] |
   | Pots | bushing length; nut and washer thickness; hole size on their sheet | [C2 §4] |
   | Toggle | thread length; nut thickness; maximum panel | [C2 §4] |
   | Jack | hole size; minimum and maximum wall | [C2 §4] |
   | Strap screws | size S, M or L | [C2 §4] |
   | Blank | thickness at 6–8 points; flatness; squareness; one piece or glued; weight (gives the density) | [C1-L13, C3-N-J] |
   | Fretboard | nut-slot face to slot 12 = 323.85 mm | [B3-D1] |
   | Frets | crown height | [C2 §4] |

2. **Record** each value with the date and the instrument in `parts/parts-list.md`. Change the parameter's tag to "measured".
3. **Re-run the checks** that use it (P11, step 5). Flag any irreversible cut that changes.
4. **Apply the short-travel rule** if it applies [C2-B4]. Log it.

#### P18. Prepare the files for the shop

Belongs in: `playbooks/shop/export-package.md`. It replaces the list in body 1.12, which becomes background.

**Before you start:**
- P14 passes, or every failure is a flag Josh has accepted;
- the parts are measured, or the cuts are on the safe side [body 1.12];
- Josh says go.

**Steps:**
1. **Version.** Ask Josh to save a version named for the package [mcp §9].
2. **Origin.** One named point on the string centreline, with the flip axis and both pins on it. State the bounding-box offset [C1-S1].
3. **Sketches.**
   - One operation per sketch.
   - Closed profiles of lines and true arcs, every profile drawn the same way round (say clockwise; record which) [D2-SC2, D2-J1].
   - Names are labels. Use the shop's technology names if he's given them [D2 §1].
   - Cover corners ≥ the ledge's corners [B2-R3].
4. **Export DXF** per operation, per side: mm, Z = 0, construction, points and projected geometry off [mcp §9].
5. **Check every DXF outside Fusion** with ezdxf (`tools/dxf_check.py`) [D2 §2.6, B2-E3]:
   - only 2D entities: LINE, ARC, CIRCLE, LWPOLYLINE, 2D SPLINE, POINT, TEXT, ELLIPSE;
   - no SPLINE3D or POLYLINE3D;
   - every profile closed; no duplicates; everything at Z = 0;
   - DXF version 12–2013.
6. **Export STEP:** one closed solid per side frame [D2-SC1].
   - For the back, export a Move/Copy of the body turned 180° about the flip axis. It's for export only [B2-P4].
   - Check the `FILE_SCHEMA` line [B2·11].
   - Send STL only if the shop asks [D2 §1].
7. **Round trip** [B2-C8]:
   - re-insert each DXF into a scratch sketch at Z = 0, compare it with its source, then undo;
   - read the STEP with build123d outside Fusion and compare its volume with Fusion's (within 0.1 %, my judgement).

   Don't open the STEP as a new Fusion document: Personal allows 10 active documents.
8. **Flip-geometry check** (script) [C1-L10]:
   - both pin centres on the flip axis (0.00 mm);
   - the origin on the axis;
   - the back's DXF is the top's frame mirrored about the axis: overlay a through feature from both files and get zero offset;
   - the stock rectangle equals the real blank.
9. **Package:**
   - the depth table (template below);
   - the by-hand list [C2 §3];
   - the mask list [C2 §2.6];
   - the through-feature list [C1-L11];
   - a contour map and station sheet, with sections at the bridge, each pickup, the neck pocket, the waist and the crease [D2-S5].
10. **Offer to the shop; don't impose:**
    - pin holes in the waste and in areas routed later; the neck-pocket centre as a datum [D1 §3.2];
    - a round and a diamond pin, or a third keying pin [C1-L16];
    - an L-shaped check slot in the waste [C1-L17];
    - per-side files, or one file with face layers 1 (top) and 6 (back) [D2-H1].
11. **README for the shop:**
    - the origin in words: "X/Y zero = pin 1 centre, never the stock-box centre" [C1 §3];
    - which face is Z = 0 for each side;
    - Maestro will turn the STEP so its longest side runs along X [D2 §1];
    - all units mm.
12. **Outbox.** Put it all in `shop/outbox/<date>/`. Josh reviews it and sends it; Claude never sends [mcp §9].
13. **Log** what was sent.

**Depth table template**

Header:
- package date and the saved version;
- blank as received (measured);
- faced thickness 44.0 mm;
- Z0 face for each side; dome crest height; the origin; units mm;
- the note: "Hand sanding will remove about 0.3–0.4 mm; don't leave more stock than that on the top" [D1-C7].

Columns:

| Op | Sketch/layer | Face (1 top, 6 back) | Profile direction | Depth from that face's top of stock | Floor Z from the back | Local depth below the carve at the route edge | Smallest inside radius | Through/blind | Full depth (for cutter reach) | Mask for finish | Machine / by hand | Lines up with | Parameter |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Sources for the columns: local depth [B2-R1]; face and direction [D2-A12]; full depth [C1-L7]; mask [C2-F2]; lines up with [C1-L11].

#### P19. One shop question list

Belongs in: `playbooks/shop/questions.md`.

1. **Merge into one file**, `shop/questions.md`, removing duplicates:

   | Source | Questions |
   |---|---|
   | TODO "The shop" | 7 |
   | B2 §Open questions | 12 |
   | C1 §5 | 14 |
   | C2 §4 | 4 |
   | C3 §4 | 1 |
   | D1 §4 | 9 |
   | D2 §5 | 9 |
   | body 1.12 | 6 |

2. **Group them:**
   - machine and licence;
   - 3D finishing (ball, stepover, strategy, steep-and-shallow angle, edge bounding, round-over);
   - files (technology names, one file or two, profile direction, DXF version, solid or surfaces);
   - stock and hold-down (blank thickness, acclimation, facing, fixture, pins, tabs or border, band-saw first; the neck blank held along its length) [D1-F4, C1-L22];
   - limits (minimum roof, pocket tolerance, corner radius, reach, burnish marks in alder);
   - holes (inserts in the plate set-up, control holes, side boring);
   - time (body and neck in one day).
3. **Mark answers** with the shop's words and the date.
4. **Fix body 1.12's pointer:** C1's questions are in §5, not §4.

#### P20. Revise after the shop's feedback

Belongs in: `playbooks/shop/after-feedback.md`.

1. **Record** the shop's answers word for word, with the date, in `shop/answers.md`. Tick them off in the question list.
2. **Map each answer:**

   | The shop's answer | What it changes |
   |---|---|
   | Finishing ball | `r_ball`; Minimum Radius at it; open up or accept the tight blends (Josh decides) [D1 §1] |
   | Steep-and-shallow angle | Re-band the slope map at it [D2-D2] |
   | Minimum roof | `lid_min`; re-probe; adjust `cav_d` or the cavity shape |
   | Technology names or a sample DXF | Layer names and layer order [D2 §1] |
   | One file or two | Export layout |
   | Pocket tolerance | `pocket_clr`, `heel_over` [D1 §1] |
   | Blank thickness, facing, acclimation | Depth-table header; what Josh orders |
   | Hold-down, pins, tabs or border | Stock component and pin geometry. That's the pinned flip topic: open it with Josh first [TODO] |
   | Side boring | Jack and wire channels |
   | No 3D on their licence | TODO "What the answers change": stepped terraces faired by hand, or outside toolpaths. A decision for Josh, not a default |

3. **Update the files:** upsert the parameters, re-run the affected checks (P14), re-export (P18) to a new outbox folder.
4. **Give Josh a diff:** what changed, why, and which answer drove it.
5. **Log** the decisions (P33).

#### P21 and P22. Additions to the neck sections

**Add to body 2.2 and 2.3 (P21):**
- **`heel_over` 0.2–0.4 mm a side:** the pocket is cut at nominal, and the heel is sanded to fit [D1-C8]. Remove "pocket clearance" from 2.6 once Josh agrees (D1 owner Q2).
- **Compound radius (a cone):**
  - make station sketches at the nut and the board end, with arcs `fb_r_nut` and `fb_r_end`;
  - keep the arc tops on one straight centreline;
  - make a surface loft with two straight edge rails. Straight lines along it stay straight [B3-F3].
- **Set-up targets as checks:**
  - action at the 12th fret: 1.6–2.0 mm bass, 1.2–1.6 mm treble;
  - relief 0.25 mm;
  - vibrato float 0–3.2 mm (Josh's call) [C3-A9].
- **Don't model the back in T-splines**: they don't update from parameters, so use the loft [B3-N1].
- **Start the headstock transition behind the adjuster pocket** [B3-N4].
- **Check the wood under the rod channel** at the heel [B3-T4].

**Add to body 2.5 (P22):**
- Use the same pins for the neck's CNC set-ups and the fretboard glue-up [C1-L21, B3-F5].
- Ask the shop how he'll hold a long neck blank flat along its length [C1-L22].
- Leave the neck edges about 0.5 mm over for flush-trimming (unverified allowance) [B3-C4].
- If `hs_drop` > 0, put a spacer under the headstock on the flip [B3-C5].
- Production finishes the back's final shape by hand, so "CNC rough, hand finish" is normal [D1-F10].

#### P23. Make templates

Belongs in: `playbooks/neck/templates.md`.

1. **Neck stations.** Make profile templates at fret 1, fret 5, fret 12 and the heel start [B3-C10].
   - The station planes already exist (body 2.3, step 3).
   - Intersect the neck body with each plane in a sketch (Project/Intersect).
   - Export each as a DXF [mcp §9].
2. **Make a 1:1 PDF outside Fusion** (`tools/templates_pdf.py`, shape-tooling venv).
   - Put a 100 mm scale bar on it.
   - Print the station name, fret, depth and rho on it (my judgement).
   - Fusion Drawings through the server are untested [A1-T3]; E3 may give a Fusion route.
3. **Josh prints at 100 % ("actual size").** He checks the scale bar with a ruler and cuts the templates from card.
4. **The body's station sheet** for the shop day: the same method, at the stations in P18 step 9 [D2-S5].

#### P24. Shop day: check the first body

Belongs in: the after-the-cut playbook, as its first step. E4–E6 extend it.

1. **Before cutting,** confirm the shop's set-up matches the README: origin, faces, pins [C1-S1].
2. **After the first through feature,** check it lines up from both sides, using the cross-check list [C1-L11].
3. **Off the machine, measure and record before anything else** [D2-T2]:
   - pocket width, length and depth with calipers, against the parameters;
   - the stud inserts' spacing (56.0 mm) and their distance to the pocket's end;
   - the P-90 covers drop into their routes;
   - a contour gauge at each station, against the station sheet;
   - the pot bushings pass through the roof and the toggle through its relief;
   - the tongue edges and pocket walls are intact.
4. **Inspect** for cracks, mineral streaks, tear-out, dips and lumps [D1-F11].
5. **Then** the after-the-cut playbook (E4–E6). No test cuts.

#### P26. Fit the neck and drill it through the body

Belongs in: the after-the-cut playbook. E4–E6 extend it.

1. **Fit.** Make the heel 0.2–0.4 mm oversize a side and sand it until it "drops in, or is a little snug". Don't force it [D1 §2.5, B3·46].
2. **Mask** the pocket and the heel before finishing [C2 §2.6].
3. **Mark.** Clamp the neck in the pocket. Mark through the body's clearance holes with a screw used as a punch, or an 11/64" bit run in reverse [B3 §7].
4. **Depth.**
   - Measure how far each screw reaches past the pocket floor and mark the bit, or use a depth-stop block.
   - Drill on a drill press through a guide block about 25 mm thick, so the holes are square [C2-X4, B3·46].
5. **Sizes.** Pilots 3.6 mm in roasted maple (3.2 mm in plain maple); clearance holes 4.8 mm in the body [B3·47–49, C2 §2.5].
6. **Wax** the screws [B3·46].
7. **Ferrules.** The recessed ferrule counterbores (diameter and depth) aren't in the model or the research yet: run P32. Then recompute how far the screws reach into the neck [B3-K8].

#### P27. By-hand holes

Belongs in: the after-the-cut playbook. E4–E6 add the technique (guides for angled bores, order of work).

| Hole | Size and angle | Notes | Source |
|---|---|---|---|
| Side jack (Switchcraft 151 barrel) | 12 mm bore at 45°; Ø18–19 mm spot face square to the bore | measure the jack | [C2 §2.5] |
| Neck → bridge pickup | ¼" (6.35 mm) bit, 14.4–16° down from the neck route into the bridge route's wire well | | [C2 §2.4] |
| Bridge pickup → control cavity | ¼" bit at 16.5–24.9°, from the bridge route's treble-rear corner toward the cavity's bass-front corner | drill before the pots go in | [C2 §2.4] |
| Ground: spring cavity ↔ control cavity | ⅛" bit from inside the control cavity, rising about 9° | | [C2 §2.4] |
| Spring-claw screws | 2.8 mm (7/64") pilots, 11.1 mm from the back | long aircraft bit | [C2-B1] |
| Strap buttons (Schaller S-Lock, size M) | 3.0 mm pilot, 24 mm deep; Ø13–14 mm spot face | | [C2-Ho7] |
| Pickup screws | pilots | when the pickups arrive (Josh) | [TODO] |
| Cover screws | 1.6–2.0 mm pilots, 10–12 mm deep | | [C2-Ho8] |
| Neck pilots | see P26 | | |

**Drills to buy:** 12" (305 mm) aircraft bits [C2-W2]. Record each channel's length and entry angle, so Josh buys the right length [C1-L8].

#### P29. Recover a broken timeline

Belongs in: `playbooks/fusion/recovery.md`.

1. **Stop writing.** Run the state report and list the unhealthy items. The first one in timeline order is the cause; the rest usually follow from it [A2 §Q4].
2. **Right after a Claude script:** undo (`fusion_mcp_update`), then count with a read-only check. Don't write a second script to fix it back [mcp §4, A1-N5].
3. **After a parameter change:** undo. If the undo history is gone (Fusion restarted), set the parameter back, run `design.computeAll()` and check health [A2-Q4b].
4. **After Josh's GUI edit** (often a big Form pull that breaks the Split): ask him to undo or pull it back, and coach [mcp §5, B1-Ma1].
5. **Read the first failing item's `errorOrWarningMessage`.** Common causes:
   - the Split tool no longer crosses the body: widen the Form plane or extend the tool [A2-Q8a];
   - a fillet too big, or on a near-tangent edge: use smaller radius points, or fix the dome's edge angle upstream [B1-R4];
   - references lost after a deleted Split: re-find bodies by type and size [mcp §6.4];
   - a profile changed after an outline edit: P7.
6. **Fix it upstream.**
   - Never delete Josh's features.
   - Delete and rebuild only stages Claude owns that have nothing after them, from their `sNN` script [mcp §6.5].
   - The timeline API has `moveToEnd`, `rollTo` and `deleteAllAfterMarker` [A2-Q4a].
7. **Last resort:** Josh opens the last good version from the Data Panel's version history. E3 may confirm the steps.
8. **Record** what broke and why in the lessons list (mcp §11).

#### P30. The server is down, or the tools changed

Belongs in: `playbooks/fusion/setup.md`.

1. **Check in this order:**
   1. Fusion is running, with a design open (not the Home tab) [mcp §2.1].
   2. Preferences > General > API: the box is ticked and Applied; the port is 27182 [A1 §Setup].
   3. `/mcp` or `claude mcp list` shows the server.
   4. The session started after Fusion; if not, restart the session [A1-D2].

   If the box or port field is missing, update Fusion [A1-S1]. Don't install "Autodesk Fusion Data MCP Server": it's a separate cloud server [A1-N3].
2. **Probe from the shell:** `python fusion/lib/fusion_mcp.py read '{"queryType":"licensing"}'` [mcp §2.2].
3. **After a Fusion update:**
   - capture `tools/list` to `research/A0-<date>.md` and diff it with A0;
   - update mcp §3;
   - re-run the first-session tests (mcp §12) [A1-T1].
4. **If it's still down, work offline.**
   - Claude writes scripts to files.
   - Josh runs them from Utilities > Scripts and Add-ins, and pastes back the printed output or screenshots [mcp §2.4]. E3 may say how a script must be packaged for that dialog.
   - Checks that don't need Fusion run outside it on an exported STEP.
5. **After 28 Jan 2027**, if Starter drops the server, step 4 becomes the normal way of working [mcp §2.4].

#### P31. Save or restore a version

Belongs in: `playbooks/fusion/save-export.md`.

1. **Save only when Josh says so,** through `fusion_mcp_execute` `document` `save`; never with `doc.save()` in a script [mcp §9]. Name the milestone in the change log and STATUS.
2. **Keep experiments as versions of one document.** Personal allows 10 active editable documents [mcp §2.4].
3. **To restore:** Josh opens the version from the Data Panel's version history. Then Claude runs the state report, records which version is live, and rewrites `fusion/state/last.json`. E3 may confirm the steps.

#### P33. Log a decision

Belongs in: `playbooks/fusion/working-loop.md`, and the header of `decisions/DECISIONS.md`.

1. **Josh's words decide.** Add one line to DECISIONS.md: ID, date, the decision, a short quote from Josh, why, what it supersedes, and sources.
2. **If it reverses an earlier decision,** mark the old line "superseded by D-nn". Don't delete it.
3. **If it changes method,** update the playbook step and the index (P32, steps 6–7).
4. **Update STATUS.md** ("next three") and append a line to the change log.

### 3.4 Small fixes to the existing playbooks

| # | Where | Fix | Source |
|---|---|---|---|
| F1 | body 1.3 `ledge_w` | "7–8 mm where cover screws go (a #4 screw leaves ~1.6 mm each side on 6 mm)" | [C2 §2.4] |
| F2 | body 1.9, control cavity | Replace "at most 6 mm at each pot and the toggle (bushing length)" with "pots: within the measured bushing's limit (long bushings take far more than 6 mm); toggle: ≤ the measured switch's panel limit, likely about 4 mm, else the Ø18 relief" | [C3 §1 #6, C2 §2.5] |
| F3 | body 1.9, sketch names | "One operation per sketch and layer; names are labels; the shop's technology names win" | [D2 §4] |
| F4 | body 2.2, 2.6 | Add `heel_over` 0.2–0.4 mm; mark pocket clearance as "proposed: Thorn's method, Josh to confirm" | [D1 §3.2] |
| F5 | body 1.3 | Add `h_sad_lo/hi`, `sad_min/max`, `heel_end_y`, `finish_t`, `pot_lug`, strap-button and ferrule parameters (ferrule sizes TBD) | [C2 §3] |
| F6 | body 1.12 | "C1 §4" → "C1 §5", and add C2 §4, C3 §4, D1 §4, D2 §5, or point to `shop/questions.md` | — |
| F7 | body 1.13 | Add "Don't send 3D curves in a DXF; Maestro drops them" and "Don't take Strater's cutting numbers as targets" | [D2 §4] |
| F8 | mcp §3 | "(tested: failed scripts roll back)" → "(seen once: a failed script rolled back; full rollback, including a Form left in edit mode, is untested, §12)" | [A3, A2 §Q5] |
| F9 | mcp §12 | Add tests: the script timeout; whether the 1 MiB cap is cumulative and reset by a restart | [A2-O4, A1-O2] |
| F10 | mcp §6.6 | Add: "Use a Remove feature, not `body.deleteMe()`"; "Projections come back empty while `isComputeDeferred` is on"; "A symmetric extrude's distance is half the total"; "A loft's `isSolid` defaults to True" | [A2 §Q8, §Q10, A1 §Tools] |
| F11 | mcp §6 | New 6.7: "Fully constrain sketches; API rectangles come unconstrained" | [B2-D4b, A1-E4] |
| F12 | body 1.5 | Add: "Class-A surfacing isn't needed for a CNC-cut wooden top; G2 by construction plus Zebra and sections is enough" | [D2 §2.1] |
| F13 | body Part 3 | Add the plan line "about 1 h of careful hand sanding after the CNC, plus the neck fit" | [D1 §3.2] |
| F14 | body 1.2 group 12 | Add strap-button spot faces and pilots, pot lug holes, and the ferrule counterbores on the back | [C2 §2.5, B3 §7] |
| F15 | body 1.4, 1.2 | Replace the run-folder paths with `design/outline/*` once the outline and floor are exported | — |

---

## 4. Open questions

**For Josh**
1. **Restructure.** Build the fresh project folder of section 2.3 beside `runs/`, keeping the run folder as the archive, or reshape in place?
2. **Outline.** From now on, is the source of truth the design JSON (with the editor's checks) or the Fusion sketch? P7 assumes the JSON first.
3. **Pot lid.** Body 1.9 caps it at 6 mm; body 1.3 and C3 say long bushings take more. Settle it with the measured pot (F2).
4. **Strap buttons.** Model them now: the upper one on the back of the bass horn at fret 11.7–12.5, with spot faces (C2)?
5. **Finish and masking.** Nitro or poly, and do you agree to the masking list (C2)? This sets `finish_t`.
6. **Vibrato.** Float the Gotoh (3.2 mm at the rear) or deck it (C3)?
7. **Weight.** About 7.1–7.3 lb with real hardware rather than 6.5 lb: is that fine (C3)?
8. **Handoff.** Include a contour map and station sheet (D2)? It's also your check once the body is cut.
9. **Edge.** The Fly-style rolled edge with no lip vs a fillet's need for a clear edge angle of about 20° or more: which wins where they clash (B1-O5)?
10. **Neck fit.** Thorn's method, with the pocket at nominal and the heel oversize then sanded (D1)?

**To test in Fusion** (need a writing script, so they wait for Josh's go-ahead): the script timeout; whether the 1 MiB output cap is cumulative and reset by a restart; whether moving a fitted spline's fit points keeps the downstream features healthy (P7); whether `readOnly` allows camera changes, `saveAsImageFile` and `TemporaryBRepManager`.

**For E3 (likely):**
- editing fitted splines in place;
- Autodesk's timeline-repair steps and restoring a version;
- 1:1 Drawings to PDF;
- packaging a script for the Scripts and Add-ins dialog;
- practice for fully constrained sketches;
- belly and forearm contours as modelled by professionals.

**Web research gaps not obviously assigned:**
- recessed neck-ferrule counterbore sizes (a cut-file item; probably E4–E6, otherwise run P32);
- the stud-line offset from the scale point at other scales;
- belly-cut and forearm-contour depths on production bodies.

---

## 5. Sources

All local files, read in full unless noted. No web sources.

1. `../fusion-claude-mcp.md`, draft of 12 Dec 2026. [read]
2. `../fusion-guitar-bodies-necks.md`, draft of 12 Dec, updated 13 Dec 2026. [read]
3. `A0-fusion-mcp-tools-list.md`. [read: header, the `script` and `document` descriptions, the `read` and `update` tools, and a grep of directives; the long `generatePowerpoint` workflow was skimmed, since its tool isn't used]
4. `A1-fusion-mcp-servers.md`. [read, apart from the source list]
5. `A2-fusion-api-patterns.md`. [read, apart from the source list]
6. `A3-live-checks.md`. [read]
7. `B1-carved-bodies.md`. [read, apart from the source list]
8. `B2-routes-structure-export.md`. [read, apart from the source list]
9. `B3-necks.md`. [read, apart from the source list]
10. `C0-strater-f3d.md`. [read]
11. `C1-example-builds.md`. [read, apart from the source list]
12. `C2-lutherie-checks.md`. [read, apart from the source list]
13. `C3-classic-designs.md`. [read, apart from the source list]
14. `D1-production-practice.md`. [read, apart from the source list]
15. `D2-pro-design-handoff.md`. [read, apart from the source list]
16. `C-round-brief-common.md`, `E-round-brief-common.md`. [read]
17. `runs/2026-10-25-offset-fly/TODO.md`. [read: Decisions, Done, Body, Controls, CAD, Neck, Shop; the "Now" section skimmed for decisions, FEA results and deferrals]
18. `runs/2026-10-25-offset-fly/build-brief.md`. [read]
19. `runs/2026-10-25-offset-fly/drawings/fusion/state_report.py` and `fusion_mcp.py` (command list); `drawings/strength/` (file list); `.claude/launch.json`. [read]
20. Auto-memory index: Fly outline reference, no test cuts, decisions in files, agent design review. [read: index lines only]
