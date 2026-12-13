# E3: Industry practice for robust, editable parametric CAD, applied to Autodesk Fusion

Researcher E3, round E. Written 13 Dec 2026.

**Topic.** How professionals build parametric CAD (computer-aided design) models that keep working through years of change, and how that applies to our guitar in Fusion. The aim is a model Josh can keep changing without it breaking: moving outline points, thinning an arm, swapping hardware, adding a belly cut, changing a depth, and reusing the model for the next guitar.

**How to read the tags.** Citations [n] point to the Sources at the end, each tagged [read], [snippet] or [blocked]. Earlier rounds are cited as [A2·n], [B1·n] and so on. In the ready-to-paste playbook text the same sources appear as [E3·n], so they can sit beside the playbooks' existing tags. "My judgement" marks advice that no source gives. "UNVERIFIED" marks an API (application programming interface) name I did not confirm this session: look it up with `apiDocumentation` before using it.

**Access notes.** About 46 web calls. WebFetch got HTTP 403 from autodesk.com blog pages and the forums. The Claude browser pane opened them, and they were read in full. One Autodesk forum thread ("Fusion R.U.L.E #1 and #2") is archived and redirects to the forum index, so I only have search snippets of it. SOLIDWORKS's own methodology blog posts returned 404.

**Download (one file).**

| File | Source URL | Size | Folder |
|---|---|---|---|
| `au2018-under-the-hood-handout.pdf` | https://static.au-uw2-prd.autodesk.com/Class_Handout_MFG196351_Under_the_Hood_with_Fusion_360_Engineers_Phil_Eichmiller.pdf | 4,602,810 bytes, 70 pages | `downloads/E3/au2018-under-the-hood/` |

I read it as text with Ghostscript's text extractor. Nothing in it was run.

**The most important source.** That handout is from Jeff Strater (Fusion developer and architect, later Engineering Director) and Phil Eichmiller (Fusion quality engineer), for Autodesk University 2018 [3]. It explains, from the inside, how Fusion names faces, which references survive edits, and why the timeline behaves as it does. Strater is the same person whose guitar the playbook already uses for its modelling method [B1·3, C0]. His forum advice in [4] says the same things in short form.

---

## 1. Summary

The findings that change the playbooks, most important first.

1. **Fusion tracks every face by the sketch curve that made it. So never delete and redraw sketch geometry: edit it in place.** An extrude's side faces are tagged with the ID of their sketch curve. Delete a line and draw a new one, and every downstream reference to that face is lost, even if it looks identical [3 pp. 15–19]. For us, the outline must be changed by moving the points of the existing spline, never by deleting the sketch and running `s01_outline.py` again. `s01_outline.py` as written also opens a new document every time it runs. The same applies to route sketches.

2. **References come in a known order of stability. Use the most stable one available.** From most to least stable [3 p. 20, 4]:
   - origin planes and axes (they "never" fail);
   - construction planes built only from origin geometry;
   - sketch geometry;
   - whole bodies;
   - faces;
   - edges (an edge is two face references);
   - vertices (three or more faces).

   Strater guesses that about 90% of yellow warnings come from Project failures in sketches [4]. A plane offset from a *face* is only as stable as that face [3 p. 20]. So the `Top of blank` datum must be offset from the origin XY plane by `t_blank`, not from the blank's top face. Autodesk's 2026 sketching guide agrees: project sparingly, never project fillet or changing edges, and use construction geometry as anchors [1].

3. **Never accept a yellow warning.** A yellow warning means Fusion lost a reference and is using a cached copy of the old geometry. The feature still "works", but it no longer follows the design. Strater calls treating these as warnings rather than errors a design mistake in Fusion [3 pp. 22–23]. Our health check already lists warnings. The playbook must say to fix every warning before the next step. It must not report warnings as "healthy enough".

4. **Test as you go: flex every parameter you expect to change, at every stage.** Strater's advice: list the parameters you'll change and their sensible ranges. After each step, push each one across its range and check that nothing breaks while the step is fresh [4]. Onshape's practice is the same: change key inputs on purpose and confirm the model updates [18]. We have no such step. It should become a standard check after every stage (procedure P2 below).

5. **Skeleton (top-down) structure: parameters, datums and layout sketches at the top; bodies in components that reference only the layout.** Experienced users put the "skeleton" sketches at the top level, have every component reference them directly, and avoid chains of references and references between components. One Autodesk forum Mentor calls a chain of references "a house of cards" [4]. Autodesk recommends top-level parameters with derived secondary dimensions, all driven "from a single direction" [1]. Onshape [18] and SOLIDWORKS practice [20] do the same. **This changes playbook 1.2, 1.9 and B3:** the neck pocket should not project the heel from the Neck component. The pocket and the heel should both take their outline from one shared layout sketch, driven by `pocket_w`, `pocket_r` and `pocket_clr`.

6. **Since mid-2026, a Save is no longer a version.** Fusion now records each save in the design history, but only **File > Create version** (formerly called a "milestone") makes a numbered version, with a required description [6, 7]. `fusion-claude-mcp.md` section 9 says "each later save is a version". That may now be wrong on Josh's hub. Test it in the first session. Autodesk's own comparison page also marks "Version control" only on the paid plan [8], so check whether Create version exists on Personal.

7. **Configurations can't be authored on the Personal licence.** An Autodesk developer says so in a March 2026 thread: Configurations "was not available for personal plans for authoring right from the beginning" [5]. Try hardware or depth variants with **parameter sets kept as files in git** (procedure P10). Branching has no current source either. The only branching material found is the 2015–16 preview [25] [snippet], so treat it as unavailable.

8. **Use a Hybrid design (one document) with components.** Since late 2025, a new Fusion design can be a Part, an Assembly or a Hybrid design. Hybrid is the default and mixes internal and external components in one file [9]. For us, one Hybrid design holds Body, Neck, Cover and hardware dummies, sharing one parameter table. That also keeps us inside Personal's 10 editable documents [13] [snippet] and away from fragile cross-document parameters [B3·5]. Create the component structure first. Restructuring later is itself a timeline feature, and it is blocked while the timeline is rolled back [3 pp. 7–10].

9. **Keep the dome Form editable, and keep its topology stable.** The Form feature stays in the timeline, and its output body is the Split tool. A body reference is stable [3 p. 20], and Strater's own guitar updates when its Form is edited [B1·3]. Moving cage vertices keeps the face structure. Inserting edges or creasing changes it, and that can cost the round-over fillet its edge (my judgement from [3]'s naming rules). So add whole loops only in the shaping stage, before the fillets go in. Leaving Form converts the T-spline to a B-rep (boundary representation) solid automatically. A Form that isn't watertight becomes a surface [24] [snippet]. Don't run a separate Convert.

10. **Fusion has no design-template command. Our template should be the scripts plus a parameter file in git.** Users report that "New Design From File" was removed, and Save As of a template design is the workaround [22] [snippet]. Our build is already scripted (`sNN_<stage>.py`). So "start a new guitar" is: a new folder, a copied parameter file, the new outline data, then run the scripts in order into a new Hybrid design (procedure P11).

---

## 2. Findings by topic

### 2.1 Design intent (question 1)

Acronyms in this section: CAD (computer-aided design), API (application programming interface).

**What design intent is.** Autodesk defines it as the logic behind a model: which dimensions may change, what must stay centred or symmetric, and why [2]. It lives in four places: sketch constraints, user parameters, feature relationships and the timeline. The timeline records how a model was built. Constraints and parameters say how it should behave when something changes [2].

**Top-down (master or skeleton) versus bottom-up.**
- Bottom-up builds parts on their own and brings them together. Top-down starts from one layout that drives every part. Autodesk University framed it as "most designs use both" [26].
- Fusion's own guide: "Define top-level parameters such as width, height, and depth", derive secondary dimensions with formulas, and keep all dimensions "driven from a single direction using top-down logic" [1].
- Forum Mentor laughingcreek, in the thread Strater answered: put the skeleton sketches at the top level; every sketch in a sub-component refers back to them directly; avoid chains of references; avoid references between sub-components; "build low and wide, not tall and narrow" [4]. His example made planes from the top-level sketch rather than from another part's face, so deleting a component broke nothing else [4].
- Onshape: one controlling layout sketch drives many parts. Key dimensions live in the layout, and bought-in parts are referenced by their key dimensions rather than modelled in the part studio [18].
- SOLIDWORKS practice calls this the skeleton sketch or base part, sometimes planes only. Users report far fewer rebuild errors in big assemblies [20] [snippet].

**For our guitar (my judgement, built on [1][4][18]).** The design file already holds the master data: outline, centreline, scale, stud line, pickup centres, control positions, crease line. In Fusion, that becomes:
- the user parameter table;
- datum planes built only from origin planes;
- layout sketches at the top (root) level.

Everything else references those, never each other. Two concrete changes follow:
- The neck pocket and the neck heel both come from a root `LAYOUT_neck_joint` sketch. The pocket doesn't project the heel from the Neck component (playbook 1.2, 1.9, 2.3; B3 §2.2 and step 2).
- Route sketches reference layout points (the stud line, the pickup centres), never other routes.

**Fully constrained sketches.**
- Autodesk: fully constrain before creating features; "a black sketch is far more predictable than a blue one" [1]. Constraints set behaviour and dimensions set size, so avoid "dimension-only" sketches [1]. Apply horizontal, vertical and symmetry constraints early so dimensions don't flip [1].
- Onshape: prioritise constraints over dimensions in production sketches [19] [snippet].
- Caution: Strater found that many Equal, Symmetry and Tangent constraints slow a sketch badly. He prefers equal *dimensions* to Equal constraints, and mirroring a body to mirroring a dense sketch [3 pp. 64–66].
- For splines, a scripted spline isn't "black" unless its points are fixed or dimensioned. B2 recommended fixing the control points [B2 §Parametric]. Strater's handout notes that Fix keeps a finished region locked and fast [3 p. 63].

**Dimensioning to parameters.**
- Use meaningful names [1][2]. Don't mix hard numbers and parameters in one feature, and avoid circular references [1].
- Every feature input with design meaning takes a parameter or expression. That is already `fusion-claude-mcp.md` 6.3.

**What to reference, and what never to reference.**

| Reference | Stability | Source |
|---|---|---|
| Origin planes and axes | never fail | [3 p. 20][4] |
| Construction planes, axes and points built only from origin geometry and parameters | fail only if deleted | [3 p. 20][4] |
| Sketch curves and points | fail only if you delete the curve; "it will absolutely be your fault" | [3 p. 20][4] |
| Whole body | fairly stable | [3 p. 20][4] |
| Face | "relatively stable", but changes with upstream edits | [3 p. 20][4] |
| Edge | two face references, so roughly twice as fragile | [3 p. 20][4] |
| Vertex | three or more faces; the least stable | [3 p. 20][4] |
| A plane offset from a face | only as stable as the face | [3 p. 20] |

Never reference:
- fillet or chamfer edges and faces [1][B1·7];
- faces made late in the timeline [1];
- projected geometry from features later in the timeline [1];
- carved-surface edges for route sketches [B2·12].

A route sketch placed directly on a face projects that face's edges automatically, which adds a fragile dependency [28] [snippet]. Sketch on a datum plane instead.

**Name everything.** Autodesk: name timeline features ("Mounting Hole Pattern", not "Pattern17") [2]. Strater: "name everything". Fusion has no per-feature comments, so he uses the name as the comment [4].

### 2.2 The timeline (question 2)

Acronyms in this section: B-rep (boundary representation), STEP (Standard for the Exchange of Product model data).

**How Fusion names and matches geometry (the "topological naming problem").** Every CAD system must find "the same" edge again after an edit. This is called naming and matching [3 p. 12]. Fusion tags faces with the feature that made them. An extrude has start, end and side ("lateral") faces, and each side face carries the ID of its sketch curve. Edges and vertices are found as intersections of faces. So "everything comes down to face tracking, which comes down to sketch identifiers" [3 pp. 15–19].

Two consequences:
- **Edit sketches in place.** To change a shape, drag or redimension the existing curve. Don't draw a new line, trim and delete the old one. The new line has a new ID, and every downstream reference to its face is lost [3 pp. 17–19].
- **Split faces make ambiguous matches.** If an edit splits a referenced face, an offset plane picks one fragment while a Shell takes both [3 pp. 13–15]. Avoid referencing faces that later edits might split.

**Topology references versus geometry references.**
- A fillet consumes an edge. If the edge can't be found, the fillet fails (red).
- A construction axis only uses an edge's shape. If the edge is lost, Fusion keeps a cached copy and shows yellow. The axis then stops following the model, silently [3 pp. 21–23].
- Strater's recommendation: "Do NOT ignore these warnings. Fix them as soon as they happen" [3 p. 23]. A warning a parameter change caused once may not clear when the parameter goes back. A forum user saw a model end up different after changing a parameter and changing it back [4]. Undo is safer than "changing it back".

**What makes features fail when upstream geometry changes.**
- Lost projections in sketches, the main cause [4].
- Lost target body or profile after a split or restructure [4].
- Fillets placed early, which later edits disturb [B1·7][3 p. 6].
- Fillet radii too large for the local geometry [B1 §5].
- Split tools that no longer cross the body [B1 §8].

A forum bug report shows Split Body failing with "No intersection" after its tool sketch changed. Editing the feature and pressing OK cleared it [24] [snippet]. That fits Fusion keeping stale state, so a Compute All after big edits is worth running.

**How to repair a broken timeline.** Autodesk's 2026 debug workflow [1]:
1. Roll the timeline back to just before the error.
2. Edit the sketch and look for removed or replaced references.
3. Step forward one feature at a time to find the *first* failure.
4. Reattach lost references, or simplify the affected sketch.

Strater adds: replace each lost reference with a more stable one [3 p. 20]. Forum experience adds:
- Redefine Sketch Plane fixes a lost sketch plane, but it can flip the sketch and lose its projections, so check it afterwards [28] [snippet];
- deleting a feature instead of using Remove caused timeline errors in one case [28] [snippet].

The CAM (computer-aided manufacturing) side breaks the same way. Toolpaths need re-picking after edits, and Autodesk says to select larger, stable surfaces rather than small edges [15].

**Grouping and order.** Strater groups each component's features together in timeline groups. He also rolls the marker back while working early in the model, for speed [3 p. 6]. Shells and fillets must sit at the right point, with fillets late [3 p. 6][B1·7]. You can't restructure components while rolled back, and a restructure is itself a timeline feature (it shows as "CutPaste") [3 pp. 7–10].

**Capture design history versus direct modelling.**
- Preferences > Design > Default Modeling Mode offers Parametric (records the timeline), Direct (no history, faster edits) or Prompt. It applies to new designs [14].
- Imported STEP, IGES (Initial Graphics Exchange Specification) and SAT files arrive as history-free bodies, edited with Move, Press Pull, Delete Face or Replace Face [15]. That's fine for hardware dummies.
- Keep the guitar parametric. Turning history off throws away the timeline [A2 Q4].

**Derive and insert.**
- **Derive** links chosen components, bodies, sketches, construction geometry and parameters from one design into another. It shows as a Derive feature in the destination timeline. **Break Link** turns the derived items into base features. Deleting a Derive deletes everything it brought in [10].
- **Insert Component** places another design as an external, associative component. Edits to the source show up wherever it's used [11].
- Use Derive or Insert only for things that should stay in step with another document. For one guitar in one Hybrid design, neither is needed (my judgement).

### 2.3 Components and assemblies (question 3)

Acronyms in this section: STEP (Standard for the Exchange of Product model data), SAT (ACIS solid file), BOM (bill of materials).

**Bodies or components.** Autodesk: components for movable parts, assemblies or manufactured parts; bodies for simple single parts or early concepts [15]. The forum's long-standing "Rule #1" is to create (and activate) a new component before modelling. One user adds that restructuring the root later is limited, so make the structure first [21] [snippet][27] [snippet]. Autodesk's late-2025 Part, Assembly and Hybrid design types exist partly so users no longer have to remember Rule #1 [9].

**One design or several.**
- Part designs plus an Assembly design is the "structured" route [9]. On Personal, each part would be a separate document, against a limit of 10 editable at once (read-only external references don't count) [13] [snippet].
- Cross-document parameters caused forum trouble [B3·5].
- So: one Hybrid design, with a component each for Body, Neck (later), Cover and each hardware dummy (my judgement, consistent with [9][13][B3]).

**Joints.**
- Joints relate *components*, not bodies, through local coordinate systems called joint origins [3 pp. 24–28].
- As-Built joints join components that are already in place [3 pp. 33–40]. A Rigid Group computes faster than many pairwise rigid joints [3 p. 40].
- Moving a component by hand creates a Capture Position in the timeline. Strater says many customer models have far too many. His tips: model components in place, use As-Built joints, use Revert rather than Capture when the position doesn't matter, and delete stray captures [3 pp. 45–46].
- For us (my judgement): create hardware dummies in place by script, positioned from layout sketch points. No joints are needed. If Josh places a part by hand, tie it with a rigid joint to a layout sketch point (sketch references are stable [3 p. 20]). Never drag components.

**External references and their pitfalls.**
- Links break when files are moved or renamed outside Fusion's Data Panel. Use Relink External References, and always move files inside Fusion [15].
- Save As keeps external references pointing at the original designs and breaks Assembly Contexts [22] [snippet].
- A forum user notes that Break Link makes an inserted part internal, which frees a document slot but stops updates [13] [snippet].

**Purchased parts.**
- Insert McMaster-Carr Component downloads a SAT or STEP file from the product page and adds it as a new, unlinked component. Only part number, name and description can be edited [11][12] [snippet].
- Fusion also offers "Insert a manufacturer part" (over 400 catalogues) and TraceParts [11].
- Gotoh and the P-90 makers publish drawings, not models, as far as earlier rounds found [C3]. So our dummies are built by script from drawing numbers, each parameter tagged "drawing", "estimate" or "measured" (playbook 1.12, parts gate). If a vendor STEP turns up, upload it, insert it, then Break Link so the guitar design stays self-contained (my judgement, from [11][13][15]).
- Onshape's advice suits dummies: don't model bought parts in detail; carry their key dimensions [18].

### 2.4 Parameters at scale (question 4)

Acronyms in this section: CSV (comma-separated values), JSON (JavaScript Object Notation).

**Names and expressions.**
- Meaningful names [1][2]: our lowercase, group-prefixed convention (`pocket_d`, `pu_w`, `trem_slot_w`) holds.
- Derive secondaries from primaries [1].
- No mixed literals, no circular references [1].
- Arguments are separated by `;` [B3·11].
- `UserParameters.add` takes a comment [A2·3]. Use it to record the source and status of each number, for example `src: Gotoh FE1 drawing; status: drawing`. That is the parts gate's "drawing / estimate / measured" tag (1.12), kept where Josh sees it in Change Parameters (my judgement).
- Fusion can't flag unused parameters. One user found them by changing each one and watching for no effect [4].

**Configurations on Personal: no.**
- Configurations make a Configured Design: one document with a Configuration Table of variants. Rows can change parameters and other aspects, and creating a version makes one per configuration [7] [snippet][5].
- They suit families of parts or hardware variants.
- Autodesk's developer, March 2026: Configurations "was not available for personal plans for authoring right from the beginning". Personal users can only use configured designs made elsewhere [5]. Search snippets add that Configurations need a Team hub [snippet, in [5]'s search set].
- **So variants are parameter sets kept outside Fusion** (procedure P10).

**Driving the outline from data, and what happens downstream when spline points change.**
- `s01_outline.py` holds 290 points (every 5 mm) as one closed *fitted* spline (read 13 Dec).
- Fusion's fit-point splines are degree-5, multi-span curves [17] [snippet]. That matches B2's warning about degree-5 splines in DXF (drawing exchange format) [B2·10].
- Control-point splines are shaped by a frame of points and usually pass only through the end points [16]. Users report control-point splines give cleaner surfaces and fillets than fit-point splines [17] [snippet].
- Professionals model a carved top's driving curves with few points [D2 §1].

**Downstream behaviour (my judgement, built on [3]'s naming rules).**
- The blank's side wall is one lateral face, tagged with the spline's ID.
- Moving fit points keeps the curve, so the side face keeps its identity. The perimeter round-over and back round-over keep their edges, *as long as the topology doesn't change*: the profile stays one closed region and the tongue lines still meet the spline the same way.
- Deleting and re-adding the spline (what `s01_outline.py` does when run again) makes a new face, and every fillet on it fails.
- A big point move can also change *where* the fillet fits. A tighter waist curve can make a radius impossible [B1 §5]. That's a design failure, not a naming one, and the health check catches both.

Moving fit points by script needs an API call I didn't confirm: possibly `SketchPoint.move` on the spline's `fitPoints` (UNVERIFIED). Look it up first.

### 2.5 Organic (Form) work inside a parametric model (question 5)

Acronyms in this section: B-rep (boundary representation), NURBS (non-uniform rational B-spline).

**How professionals combine them.**
- Rhino's surfacing experts model a carved top as one oversized, low-point surface trimmed by the outline, with sharp features cut separately [D2 §1].
- In Fusion, Strater used one coarse Form, a Split Body, then parametric features, and the whole chain recomputed when he edited the Form [B1·3][C0].
- The Fusion pattern: the Form feature sits in the timeline; its body is the tool for a parametric Split; everything after is numeric.

**What survives editing a Form upstream (my judgement, from [3] and [B1·3]).**
- *Survives:* moving vertices, rows and loops; changing heights; anything that keeps the face and edge structure. The Split references the Form *body*, the second most stable kind of reference [3 p. 20].
- *Risky:* inserting edges or points, adding creases, star points or T-points. These change how many B-rep faces the Form converts to, so edges on the split top can be renamed. Fillets on the top's perimeter are the likely casualties.
- *Breaks:* the Form dropping below the blank somewhere, so the split no longer crosses (B1 §8: overhang the plane at least 25 mm); the Form folding or facing down; deleting and recreating the Form feature.

**When to finish and when to keep editing.**
- Finish Form only closes the Form workspace. The feature stays editable in the timeline (B1·9).
- On leaving Form, Fusion converts the T-spline to a B-rep body automatically. A Form that isn't watertight becomes a NURBS surface [24] [snippet]. A surface is what the Split needs.
- Keep the Form editable for the life of the project. Do the topology work (Repair Body, Make Uniform, which moves the shape, then whole-loop inserts) *before* the round-over goes in, as playbook 1.5 already orders.
- Later shape tweaks are vertex moves only, each followed by procedure P8's checks.

**Converting T-splines and patch surfaces.**
- A separate Convert step isn't needed: the Form body worked directly as a Split tool on Josh's machine **(tested, `s04_carve_form_creased.py`)**.
- Converting to a base feature would freeze the dome. Don't.
- Patch (surface) lofts suit contour-line tops such as archtops; on a free dome they bring back lumps between contour lines [B1 §2][B1·8].

### 2.6 Versions and change management (question 6)

Acronyms in this section: STEP (Standard for the Exchange of Product model data), CE (collaborative editing).

**Saves and versions changed in 2026.**
- Fusion's June 2026 change, for designs on its new collaborative-editing (CE) hubs: a Save captures work and appears in the design history with a timestamp, but "does not create a version" [6].
- **Create version** "marks a meaningful, shareable design state". It is "formerly called a milestone", needs a description, and gets a version number [6][7].
- Autodesk's advice: save often; create a version before a review, at a release checkpoint, at a major decision or at a hand-off; name versions clearly, for example "Phase B – Supplier Review" [6].
- Help: File > Create version, or right-click a component > Create version. Milestones remain only in Fusion for education, and "aren't available for single-user (personal) storage accounts" [7].
- Whether Josh's Personal hub is a CE hub, and whether Create version appears for him, is unknown. Autodesk's comparison page puts its "Version control" tick only in the paid column [8].
- **Test it in the first session** (Open questions).

**Comparing versions.**
- Fusion's "Compare Versions" tip is a video. Autodesk says the method works best for assemblies [23] [snippet], and users report it failing [23] [snippet].
- So compare *numerically, from our own files*: the state report, the parameter dump, the thickness grid, the volume and fixed-camera images, stored per version in the run folder (my judgement; the tools exist in `fusion-claude-mcp.md` 7–8).

**Branching.** Fusion's branch-and-merge was a 2015–16 preview [25] [snippet]. It isn't on today's plan comparison [8], and I found no current source. Treat it as unavailable. Alternatives:
- parameter sets in git (P10);
- versions with clear descriptions;
- a Save As copy, which costs one of 10 editable slots, so set the old one read-only.

**Scripts and decisions outside Fusion, in git.**
- The playbook keeps scripts in `drawings/fusion/sNN_<stage>.py` and decisions in `TODO.md`.
- The project folder is **not a git repository** today (checked 13 Dec). Ask Josh.
- Onshape's practice: link subsystems to a specific, unchanging version [18][19] [snippet]. Our equivalent: tag a git commit with the same name as the Fusion version.
- Personal's future is uncertain: on 28 Jan 2027 it becomes "Starter" [fusion-claude-mcp §2.4]. So also export a Fusion archive (`.f3d`) at each version. The API has `createFusionArchiveExportOptions` [A3].

**A change log.** Autodesk: add descriptions to saves and versions so the history reads clearly [6]. Ours: one model log in the run folder (one line per change: date, what, parameters old → new, checks, version name). Decisions still go to `TODO.md` (my judgement; it matches the "decisions in files" rule in project memory).

### 2.7 Templates for a new project (question 7)

- **No design-template command.** A 2018 forum thread reports "New Design From File" was removed. The workaround is opening a template design and using Save As, and users were still asking for design templates in 2025 [22] [snippet].
- Drawing templates exist, but those are for 2D drawings [22] [snippet].
- New-design defaults are limited to the document type (Part, Assembly, Hybrid) and units in the new-design prompt [9], and the default modelling mode [14].
- **Save As caveats:** external references still point at the originals, and Assembly Contexts break [22] [snippet].
- **Template as code (my judgement).** Our build is a numbered script series plus data, so the template is:
  - a `template/` folder with the stage scripts, generic over the outline;
  - a parameter file (JSON) with every user parameter, its units, comment and source tag;
  - an outline file;
  - a checklist.

  A new guitar copies the folder, swaps in the outline and the hardware parameter blocks, and runs the stages into a new Hybrid design. This is how Onshape's variable studios and SOLIDWORKS's base parts work [18][20], without needing Fusion features Personal lacks.

### 2.8 Common beginner mistakes Autodesk warns about (question 8)

| Mistake | Why it hurts | Source |
|---|---|---|
| Modelling in the root component; making components later | restructure is limited, is itself a timeline feature, and is blocked while rolled back | [21] [snippet][27] [snippet][9][3 pp. 7–10] |
| Unconstrained or dimension-only sketches | geometry drifts and dimensions flip | [1][2] |
| Projecting fillet edges, changing edges, or faces made later | lost projections, the main cause of yellow warnings | [1][4] |
| Sketching directly on faces; planes offset from faces | auto-projected face edges; only as stable as the face | [28] [snippet][3 p. 20] |
| Ignoring yellow warnings | the cached geometry no longer follows the design | [3 pp. 22–23] |
| Deleting and redrawing sketch curves to "edit" them | new curve ID, so downstream references are lost | [3 pp. 17–19] |
| Chains of references between parts | "house of cards" | [4] |
| One giant sketch; many Symmetry, Equal or Tangent constraints | slow and fragile; split into purpose-made sketches | [1][3 pp. 62–66] |
| Fillets early; one fillet feature with many radii | breaks when anything upstream changes | [B1·7] |
| Dragging components (Capture Position clutter) | slow computes, positions baked into history | [3 pp. 45–46] |
| Not naming features | can't tell what a failing feature was for | [2][4] |
| Moving or renaming files outside the Data Panel | breaks external references | [15] |
| Deleting a feature instead of Remove; ignoring the delete warning | timeline errors where the deleted geometry was used | [28] [snippet] |
| Changing a parameter and "changing it back" to undo | the model may not return to the same state | [4] |

---

## 3. Playbook text, ready to paste

These procedures are written to the agent that will do the work. Where each one goes:
- `fusion-claude-mcp.md` (MCP is Model Context Protocol, the link Claude uses to drive Fusion): a new section **13, "Changing the model safely"**. Its existing sections 4 (the working loop), 6.5 (editing) and 9 (saving) gain cross-references.
- `fusion-guitar-bodies-necks.md`: P1, P3, P5, P6, P8 and P11 attach to Part 1 sections 1.2–1.10.

If E2's new folder structure is adopted, they can become one "model change" playbook.

Every procedure assumes the working loop in `fusion-claude-mcp.md` section 4: look first, look up the API, one stage per script, verify, keep or undo, log, checkpoint. Tags: [E3·n] is source n of this report; other tags are the playbooks' own.

### 3.0 Which procedure (router)

| Josh says | Procedure |
|---|---|
| "start a new guitar" | P11, then P1 |
| "move this line", "tweak the outline", "thin the arm" | P3 |
| "make it deeper", "change X to Y" | P4 |
| "try this part", "what if we used the 42 mm block" | P5 (one part) or P10 (a variant to compare) |
| "add a belly cut", "add a forearm bevel" | P6 |
| "something's red/yellow", or a script reports unhealthy items | P7 |
| "reshape the top", any Edit Form | P8 |
| "save this", "this is good", end of a stage | P9 |
| "what's next?" | read `TODO.md` and the model log, then the next stage in 1.2 |

### 3.1 Reference rules (paste into `fusion-claude-mcp.md` 6.4, "Naming and finding")

When a sketch or feature needs a reference, use the most stable one available, in this order [E3·3 p. 20][E3·4]:
1. origin planes and axes;
2. construction planes, axes and points built only from origin geometry and parameters (for example `Top of blank` = the XY origin plane offset by `t_blank`, not the blank's top face);
3. layout sketch curves and points;
4. a whole body;
5. a face;
6. an edge;
7. a vertex (avoid).

Never reference:
- fillet or chamfer edges or faces [E3·1][B1·7];
- faces or edges of the carved top;
- faces created later in the timeline [E3·1].

Never sketch directly on a face: sketch on a datum plane [E3·28][B2·12]. Components reference the root layout, not each other [E3·4].

### P1. Set up a new guitar design from the outline (`fusion-guitar-bodies-necks.md` 1.2, replaces the opening of the timeline table)

1. Confirm with Josh which run folder and parameter file this design belongs to. Ask him to create the design as a **Hybrid Design** (the new-design prompt's default), units mm, and to save it into the project before any script writes [E3·9][fusion-claude-mcp §9].
2. Run the state script (7.1). Stop if the design isn't empty and parametric [A2 Q4][E3·14].
3. **Stage 1, parameters:** upsert every user parameter from the guitar's parameter file. Each gets units and a comment holding its source and status (`src: …; status: drawing|estimate|measured`) [A2·3][E3·1]. Derive secondaries from primaries by expression; no literals in features [E3·1].
4. **Stage 2, structure, before any geometry:** create components `Body`, `Cover` and one per hardware dummy (`HW_trem`, `HW_pu_neck`, `HW_pu_bridge`, `HW_pots`). Add `Neck` now or later. Restructuring later is itself a timeline feature and can't be done while rolled back [E3·3 pp. 7–10][E3·21][E3·27].
5. **Stage 3, datums at root, built only from origin geometry:** `Back` (the XY plane), `Top of blank` (XY offset by `t_blank`), and the centreline axis. Never offset from a body face [E3·3 p. 20].
6. **Stage 4, layout sketches at root**, each small and single-purpose [E3·1]:
   - `LAYOUT_centre_scale` (centreline, saddle line, `stud_y`);
   - `LAYOUT_outline` (the outline spline plus the floor tongue);
   - `LAYOUT_neck_joint` (pocket and heel outline from `pocket_w`, `pocket_r`, `pocket_clr`; both the pocket cut and the heel use it);
   - `LAYOUT_pickups`;
   - `LAYOUT_controls`;
   - `LAYOUT_crease`.

   Constrain each fully: horizontal and vertical first, then dimensions tied to parameters [E3·1]. Fix the spline's points once placed [B2 §Parametric][E3·3 p. 63].
7. **Stage 5 onward:** follow 1.2's order inside the `Body` component: blank, Form, split, crease, back contours, round-over, routes, holes. Every sketch is on a root datum plane and projects only from root layout sketches [E3·4][B2·12].
8. Wrap each stage in a timeline group named for it, keeping each component's features together [E3·3 p. 6][A2·11].
9. After each stage, run P2 (flex test), then P9's checkpoint question.

### P2. Flex test: test as you go (new `fusion-claude-mcp.md` 4.8; run after every stage)

1. Keep the list of parameters Josh is likely to change, with ranges, in the parameter file (`flex_min`, `flex_max`). Start with:

   | Parameter | Range |
   |---|---|
   | `t_blank` | 42–46 mm |
   | `pocket_d` | 15.9–20.5 mm |
   | `pu_d` | 17–21 mm |
   | `cav_d` | 32–38 mm |
   | `edge_r_top` | 2.5–6 mm |
   | `edge_r_back` | 3–8 mm |
   | crease and scoop parameters | ±30% |

   Ranges are my judgement from 1.3; Josh adjusts them [E3·4].
2. Record a baseline with the state report: health, body volumes, parameter values.
3. For each parameter on the list, one script at a time: set it to its minimum, recompute (`design.computeAll()` [A3]), record unhealthy items. Then the maximum, same again.
4. **Put it back with undo** (`fusion_mcp_update`), not by typing the old value back. A forum case shows a model left different after change-and-restore [E3·4]. After the undos, rerun the state report and compare it with the baseline: same volumes, same health, same parameters.
5. Any feature that fails inside the range is a fragile reference. Fix it now with the reference rules (3.1) while the stage is fresh [E3·4]. Log it in the model log.
6. First-session idea, untested: a script that sets values, records health, then deliberately raises may be rolled back by the server **(failed scripts roll back, tested)**. Try it on a scratch stage before relying on it.

### P3. Move outline points safely, including thinning an arm (`fusion-guitar-bodies-necks.md` 1.4)

1. Get the change in design coordinates: which points, which way, how far. For an arm thinned after strength tests, take the new outline from the strength check's output and the design file, not from the screen.
2. Update the design file (`editor/edits/…json`) first, with a backup, as the run's rules require. The outline lives in data, and Fusion follows it.
3. State report. Note the outline sketch, the profile count, body volume, and the round-over features' health.
4. **Edit the existing spline in place.** Move its points to the new positions. Never delete the sketch or spline and redraw it, and never run `s01_outline.py` again: the side faces are tagged by the spline's ID, and a new spline loses every downstream reference [E3·3 pp. 17–19]. Look up how to move a fitted spline's points with `apiDocumentation` first (UNVERIFIED: `SketchFittedSpline.fitPoints`, `SketchPoint.move`).
5. If the number of points must change, stop and ask Josh. Adding points to an existing spline is untested, and recreating it means re-picking the round-over edges (P7).
6. Check the profile is still one closed region with the tongue (Show Profile; closed-profile causes in [E3·1]).
7. Health check. Fix every warning, yellow included [E3·3 p. 23].
8. Re-run the checks the outline drives (1.11): floors at the armpit and horn roots, weight, balance, walls near the edge, the side-jack edge. Run the strength check for an arm change. Take a plan screenshot overlaid on the gold Fly photo trace (project memory: trace from the photo).
9. Run P2 on the round-over radii, since a tighter curve can make a fillet impossible [B1 §5].
10. Log old and new points, the reason and the check results in the model log and `TODO.md`. Ask Josh about a version (P9).

### P4. Change a parameter and re-verify (for example a pocket depth; `fusion-claude-mcp.md` 6.3)

1. Find the parameter by name in the state report. If no parameter exists, the number is hard-coded somewhere. Fix that first: make it a parameter and point the feature at it [E3·1].
2. Write down what it drives: which features, and which checks in 1.11. For example, `pocket_d` drives the pocket cut, the floor under the pocket, the string-height stack-up and the pocket-to-pickup wall.
3. Upsert the new expression, with a comment noting the reason and the source [A2·3].
4. `computeAll`, then the health check. Fix every warning [E3·3 p. 23].
5. Re-run the checks it drives, numbers first, then a section screenshot [fusion-claude-mcp §4].
6. If it fails and Josh doesn't want it, undo. Don't type the old value back [E3·4].
7. Log old → new, the reason and the checks in the model log. A depth that sets a cut also updates the depth table (1.12).

### P5. Swap a hardware part (`fusion-guitar-bodies-necks.md` 1.12, parts gate)

1. Identify the parameter block (`trem_*`, `pu_*`, `pot_*`, `toggle_*`, `jack_*`) and the dummy component (`HW_…`).
2. Get the new part's numbers from its maker's drawing, or from measuring the part. Record each with its status in the parameter comment [1.12 parts gate].
3. **If the dummy is script-built from parameters** (the default): update the parameters. The dummy and the routes follow.
4. **If a vendor model exists** (STEP or SAT): upload it, insert it as a new component `HW_<part>_<variant>`, then Break Link, so the guitar stays one self-contained document [E3·11][E3·13][E3·15]. McMaster-Carr parts come in unlinked already [E3·11]. Position it in place from layout sketch points by script, or with a rigid joint to a layout point. Never drag it, and never leave a Capture Position [E3·3 pp. 45–46].
5. Suppress, don't delete, the old dummy until the checks pass. Then Remove it [E3·28].
6. Re-run: Interference at the part's travel limits, the route walls, the floors, the stack-up for the bridge, and the wood over the cavity for the controls (1.11).
7. Log the part, its source and the parameter changes. Ask Josh about a version (P9).

### P6. Add a feature mid-timeline, for example a belly cut (`fusion-guitar-bodies-necks.md` 1.10)

1. Decide where it belongs in 1.2's order. A belly cut goes in group 8 (Back contours), before the round-overs and routes, so later features trim cleanly round it [B1·7][E3·3 p. 6].
2. Add its parameters first (P4 style): for example `belly_angle`, `belly_depth`, `belly_start_y`, `belly_end_x`.
3. Build its reference geometry from origin geometry and parameters only: an axis and an angled plane defined from the root datums and a `LAYOUT_back_contours` sketch, not from body faces [E3·3 p. 20]. Keep it clear of the cover areas [1.10].
4. Roll the marker to just after the Back contours group (`TimelineObject.rollTo(False)` on that group, collapsed) [A2 Q4]. The standard script template refuses to run rolled back, so use its insert variant: name the group to insert after, roll there, build, group the new items, then `timeline.moveToEnd()`.
5. Make the cut with `participantBodies = [body]` [A2·39].
6. Move to the end. Health check across the *whole* timeline: round-overs and routes after the new feature are the likely casualties. Fix in timeline order (P7).
7. Run P2 on the new parameters. Re-run floors, weight, cavity covers flat (1.10, 1.11), and a Zebra screenshot if the cut blends into the back.
8. Log and checkpoint.

### P7. Repair a broken timeline (new `fusion-claude-mcp.md` 13.7)

1. Stop adding features [E3·1].
2. If your last script caused it, undo (`fusion_mcp_update`) and rethink the step. A broken rebuild doesn't heal [fusion-claude-mcp §4].
3. Otherwise run the health report and take the **earliest** unhealthy item. Later failures often cascade from it [E3·1].
4. Read its message:
   - "Lost projections" or "reference failures" in a sketch: a projected entity lost its source [E3·4].
   - "Target body is lost" or "profile reference is lost": a feature lost its input [E3·4].
   - "Using cached geometry": a yellow warning; the feature no longer follows the model [E3·3 pp. 22–23].
5. Roll back to just before it, then fix it with a **more stable** reference from 3.1. Re-project from a root layout sketch or datum instead of a face or edge. Re-pick the body or profile. For a lost sketch plane, use Redefine Sketch Plane, then check the sketch didn't flip [E3·28].
6. Step forward one feature at a time and fix the next failure the same way [E3·1].
7. If a Split, fillet or other feature fails with nothing visibly wrong, edit it and press OK without changes. A forum case cleared this way [E3·24].
8. `computeAll`, then the health check: zero errors and zero warnings [E3·3 p. 23].
9. Anything Josh made in the GUI: show him the failing item and coach the fix. Don't rebuild his work [fusion-claude-mcp 6.5].
10. Log the cause and the reference you replaced in the model log. If it came from a playbook step, add a "never do" line.

### P8. Edit the dome after downstream features exist (`fusion-guitar-bodies-necks.md` 1.5)

1. Before Josh edits: state report, a thickness grid and a fixed raking screenshot as the baseline (7.2, 8).
2. Josh edits with Edit Form, moving rows and loops [B1 §1]. Claude coaches with `activeCommand`.
3. After topology is settled (Repair Body, Make Uniform, whole-loop inserts), allow **vertex moves only**. Inserting edges or creases after the round-over exists can rename the top's edges and break the fillet (my judgement from [E3·3]). If an insert is needed, warn Josh and expect P7 on the round-over.
4. After OK: health check. Confirm the Body component holds one solid and the volume is plausible. Confirm the Split still crosses everywhere: the plane must overhang the outline by at least 25 mm, and nothing may go above `t_blank` [B1 §8][1.5].
5. Re-run the thickness grid, the floors, Zebra and the Minimum Radius check. Compare with the baseline.
6. Log and checkpoint.

### P9. Save a milestone (version) (`fusion-claude-mcp.md` 9, replaces "each later save is a version")

1. Only with Josh's OK [fusion-claude-mcp §9].
2. `computeAll`, then the health check: zero errors, zero warnings. Don't make a version of a broken model [E3·3 p. 23].
3. Save through `fusion_mcp_execute` `document` `save` [A0].
4. Ask Josh to click **File > Create version** with the description you give him. A save alone may not be a version any more [E3·6][E3·7]. Format: `M<nn> <stage>: <one line>`, for example `M04 Dome shaped: Zebra clean, bridge 40.2 mm`. Autodesk advises clear, purpose-named versions [E3·6]. If Create version isn't offered on Personal, write the description into the save's history description, and record that in the model log.
5. Write a snapshot to `drawings/fusion/snapshots/M<nn>/`:
   - the state report (parameters, health, volumes);
   - the thickness grid;
   - the fixed-camera images;
   - a `.f3d` Fusion archive (`createFusionArchiveExportOptions` [A3]);
   - for cut-ready milestones only, STEP (Standard for the Exchange of Product model data) plus DXF (drawing exchange format) per 1.12.

   This is our comparison and backup, independent of Fusion's version tools [E3·23] and of the licence change [fusion-claude-mcp §2.4].
6. Add a model-log line: date, `M<nn>`, what changed, parameters old → new, check results, scripts used.
7. If the folder is a git repository and Josh has said to commit: commit the scripts, data, snapshot (not large exports, unless Josh wants them) and log, with a tag named `M<nn>`. Otherwise list what's ready to commit.

### P10. Try a variant without Configurations (new `fusion-claude-mcp.md` 13.10)

1. Configurations can't be authored on Personal [E3·5], and branching isn't available [E3·25]. So a variant is a **parameter set**: a small file in `drawings/fusion/variants/<name>.json` listing only the parameters that differ, with sources.
2. Make sure the current state is a version (P9), so there's a clean way back.
3. Apply the variant's parameters by script (P4), recompute, health check, run the checks, then take fixed screenshots and numbers.
4. Compare with the baseline snapshot, numbers first. Show Josh side by side.
5. Josh picks. To keep the variant, log it and checkpoint. To drop it, undo, or re-apply the baseline parameter file, then confirm with the state report that it matches the snapshot [E3·4].
6. Only for something that can't be a parameter change (a different topology): Save As a copy. Tell Josh it uses one of his 10 editable documents, and set the old copy read-only afterwards [E3·13].

### P11. Start a new guitar from the template (new playbook section, "New guitar")

1. Make a new run folder. Copy the template folder: the stage scripts, the parameter file, the checklist and the model-log header. The template is code plus data, since Fusion has no design-template command [E3·22].
2. Put the new outline into the design data. Trace it from the reference photo (the project's outline rule). Use the editor's tools and checks, not Fusion, for shape work.
3. Edit the parameter file. Change scale, blank thickness and hardware blocks from the new parts' drawings, each with source and status. Keep the names, so the scripts still work [E3·1].
4. Review the flex ranges (P2) for this guitar.
5. Ask Josh to create a new **Hybrid Design** and save it [E3·9]. Check his editable-document count first: Personal allows 10 [E3·13].
6. Run P1, stage by stage, with P2 after each.
7. Log that this guitar started from template revision X. Keep the template's own changes in git, separately from each guitar's run.

### P12. Never do (append to `fusion-claude-mcp.md` 10 and `fusion-guitar-bodies-necks.md` 1.13)

- Never delete and redraw sketch geometry to change a shape. Move or redimension the existing curve [E3·3 pp. 17–19].
- Never re-run a "create" script (such as `s01_outline.py`) on a design that already has that stage. Edit in place [E3·3][A2 Q3].
- Never reference fillet edges, carved-top edges, vertices, or faces made later in the timeline [E3·1][E3·3 p. 20].
- Never sketch on a face, or offset a datum from a face, when an origin-based plane will do [E3·3 p. 20][E3·28].
- Never let one component's sketch project another component's geometry. Both reference the root layout [E3·4].
- Never leave a yellow warning "for later" [E3·3 p. 23].
- Never undo a parameter change by typing the old value back. Use undo [E3·4].
- Never put bodies in the root component. Root holds parameters, datums and layout sketches only [E3·9][E3·21].
- Never restructure components or drag them about. Set the structure first; position by script or joint [E3·3 pp. 7–10, 45–46].
- Never put a fillet or chamfer before the features it should follow [B1·7][E3·3 p. 6].
- Never Convert the Form to a base feature, and never insert edges into it after the round-over exists without warning Josh [E3·24][my judgement].
- Never move or rename Fusion files outside the Data Panel [E3·15].
- Never assume a Save is a version [E3·6].
- Never plan on Configurations, branching or design templates on Personal [E3·5][E3·22][E3·25].
- Never delete a feature when Remove (or suppress) does the job [E3·28].

---

## 4. Open questions

**For the first Fusion session (add to `fusion-claude-mcp.md` section 12):**
1. **Versions:** after Josh's first save, is there a File > Create version command on Personal? Does a plain save appear in History as a save or as a numbered version? Does the API's `Document.save(description)` still "save a version" [A2·49]? This settles P9.
2. **Moving spline points by script:** which call moves an existing fitted spline's points in place, and does the extrude's side face keep its identity, so the fillets survive? Test on a scratch extrude plus fillet, then move one fit point.
3. **Rollback as a flex tool:** does a deliberately raised script restore parameter changes exactly (P2, step 6)?
4. **Insert variant of the template:** does `rollTo(False)` on a collapsed group put the marker just after it, and do new features land there (P6)?

**For Josh:**
1. **git:** may the project folder (or the new folder from E2) become a git repository, with commits at each version? Your CLAUDE.md says to commit only when asked, so this needs your say-so.
2. **Outline representation:** today's outline is a 290-point fitted (degree-5) spline. Professionals drive surfaces with few points [D2 §1], and control-point splines fillet more cleanly [E3·17]. Do you want it refitted as a control-point spline of about 20–40 points, accepted only if it stays within a tolerance you set (for example 0.2 mm) of the design file's outline? The outline itself is settled. This would change only how it's stored, and it's worth doing before downstream features exist.
3. **Flex ranges:** confirm or change the starting ranges in P2.
4. **Version names:** is `M<nn> <stage>: <one line>` OK?

**To measure or check:**
1. After the rebuild, run P2 on the full model once and record which parameters it can't flex. That's the model's real "safe edit" list.
2. The playbook's planned Neck-to-Body pocket projection (1.9, B3 step 2) should be redesigned to the shared root layout before the Neck component is built.

---

## 5. Sources

Numbered as cited. [read] = opened and read; [snippet] = search-result excerpt only; [blocked] = would not open. Dates where known.

1. James Krenisky, "Sketching and Parametric Basics in Autodesk Fusion: How to Avoid Common Failures and Build Stable Models", Autodesk Fusion blog, 19 May 2026. https://www.autodesk.com/products/fusion-360/blog/sketching-basics-in-autodesk-fusion/ [read]
2. Shannon McGarry, "Intent-Driven Design in Autodesk Fusion: What It Is and How It Changes Your Modeling Workflow", Autodesk Fusion blog, 7 Sep 2026. https://www.autodesk.com/products/fusion-360/blog/intent-driven-design-guide-autodesk-fusion/ [read]
3. Jeff Strater and Phil Eichmiller, "Under the Hood with Fusion 360 Engineers", Autodesk University 2018, class MFG196351, handout (70 pages). https://static.au-uw2-prd.autodesk.com/Class_Handout_MFG196351_Under_the_Hood_with_Fusion_360_Engineers_Phil_Eichmiller.pdf, downloaded to `downloads/E3/au2018-under-the-hood/` (4,602,810 bytes) [read]. Class page: https://www.autodesk.com/autodesk-university/class/Under-Hood-Fusion-360-Engineers-2018 [read]. Page numbers cited are the handout's.
4. Autodesk Community, "Best practices for robust parametric designs", Oct 2019: posts by jeff_strater (signed Engineering Director), laughingcreek (Mentor), davebYYPCU and the original poster, pages 1–2. https://forums.autodesk.com/t5/fusion-design-validate-document/best-practices-for-robust-parametric-designs/td-p/9112280 [read]
5. Autodesk Community, "The 'Configuration Table' feature - Personal Plan?", Mar 2026, replies by gautham_kattethota (Autodesk Software Development). https://forums.autodesk.com/t5/fusion-support-forum/the-configuration-table-feature-personal-plan/m-p/14067379 [read]
6. Cyan Perry, "Toward Smarter Collaboration: Save Freely, Version Intentionally in Fusion", Autodesk Fusion blog, 1 Jun 2026. https://www.autodesk.com/products/fusion-360/blog/smarter-collaboration-autodesk-fusion/ [read]
7. Autodesk Help, "Create versions" (TPD-DESIGN-MS-CREATE). https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/TPD-DESIGN-MS-CREATE.htm [read, via WebFetch; the help viewer URL itself returned "page not found"]
8. Autodesk, "Compare Autodesk Fusion for personal use vs. Autodesk Fusion". https://www.autodesk.com/products/fusion-360/personal/compare [read; the ticks are icons, checked by screenshot: "Version control" ticked only for the paid plan]
9. Richard Stubley, "Start Your Designs Right: Intent-Driven Design in Fusion", Autodesk Fusion blog, 20 Nov 2025. https://www.autodesk.com/products/fusion-360/blog/intent-driven-design/ [read]
10. Autodesk Help, "Derive" (ASM-DERIVE). https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-DERIVE.htm [read]
11. Autodesk Help, "Insert tools" (SLD-INSERT-TOOLS). https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INSERT-TOOLS.htm [read]
12. Autodesk Help, "Reference: Insert McMaster-Carr Component dialog". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-90FD5419-A8AF-4A7C-AB1E-75D027077709.htm [snippet]
13. Autodesk Fusion blog, "The 10 Document Limit for Personal Use Explained in 7 Steps". https://www.autodesk.com/products/fusion-360/blog/the-10-document-limit-for-personal-use-explained-in-7-steps/ [snippet]; Autodesk Community, "Personal use active document limits" (Break Link remark). https://forums.autodesk.com/t5/fusion-support-forum/personal-use-active-document-limits/m-p/9822630 [snippet]
14. Autodesk Help, "Adjust Design History preference for new designs". https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-DESIGN-HISTORY-PREFERENCE.htm [read]
15. Shannon McGarry, "Top 20 Autodesk Fusion Technical Questions Answered: Your Complete Troubleshooting FAQ", Autodesk Fusion blog, 28 Jan 2026. https://www.autodesk.com/products/fusion-360/blog/autodesk-fusion-top-technical-faq/ [read]
16. Autodesk Help, "Splines in sketches" (SKT-SKETCH-CREATE-SPLINES). https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-SKETCH-CREATE-SPLINES.htm [read]
17. Autodesk Community spline threads (fit-point splines are degree-5 multi-span; control-point splines advised for clean surfaces): "Fusion curves vs DXF curves", https://forums.autodesk.com/t5/fusion-design-validate-document/fusion-curves-vs-dxf-curves/m-p/12765864 ; "Spline drawing issue", https://forums.autodesk.com/t5/fusion-support-forum/spline-drawing-issue/m-p/13636342 [snippet]
18. The Onshape Team (webinar by Cody Armstrong and Greg Brown), "How to Build Flexible Parametric CAD Models that Adapt to Change", 18 Sep 2024. https://www.onshape.com/en/blog/build-flexible-parametric-cad-models-adapt-change [read]
19. Onshape, "Top-down design in cloud CAD" and "How to avoid 3 common CAD sketching mistakes". https://www.onshape.com/en/blog/top-down-design-cloud-cad-software ; https://www.onshape.com/en/resource-center/tech-tips/how-to-avoid-3-common-cad-sketching-mistakes [snippet]
20. SOLIDWORKS skeleton or base-part practice: Dassault "SolidPractices: Efficient Modeling", https://3dswym.3dexperience.3ds.com/wiki/solidworks-news-info/solidpractices-efficient-modeling_vALx6dC8Rd6aFw-9LVk9Qg ; University of Pennsylvania MEAM.Design "SolidWorks Best Practices", https://medesign.seas.upenn.edu/index.php/Software/SolidWorksBestPractices ; Visiativ "SolidWorks CAD Best Practice Guide" (2025), https://visiativ.co.uk/wp-content/uploads/2025/12/Visiativ-SolidWorks-CAD-Best-Practice-Guide.pdf [snippet]. SOLIDWORKS blog "Modeling Methodology Part 2", https://blogs.solidworks.com/solidworksblog/2013/07/solidworks-modeling-methodology-part-2.html [blocked: 404 after redirect]
21. Autodesk Community, "Fusion R.U.L.E #1 and #2" (create and activate a component first). https://forums.autodesk.com/t5/fusion-design-validate-document/fusion-r-u-l-e-1-and-2/m-p/13218990 [blocked: archived, redirects to the forum index; content from snippets]
22. Autodesk Community, "New design from template" (2018), https://forums.autodesk.com/t5/fusion-design-validate-document/new-design-from-template/td-p/8478365 ; "Design template" (2025), https://forums.autodesk.com/t5/fusion-support-forum/design-template/td-p/13649821 ; Autodesk Help, "Save a design as a new design", https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-SAVE-AS-DESIGN.htm ; drawing templates, https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-USE-TEMPLATE.htm [snippet]
23. Autodesk Fusion blog, "QUICK TIP: Compare Versions", https://www.autodesk.com/products/fusion-360/blog/quick-tip-version-version-comparison/ ; Autodesk Community, "Unable to use compare versions feature on Fusion 360 web", https://forums.autodesk.com/t5/fusion-support-forum/unable-to-use-compare-versions-feature-on-fusion-360-web/m-p/11703824 [snippet]
24. Autodesk Community, "Edit Form doesn't update model" (T-splines convert to B-rep on leaving Form; non-watertight becomes a surface), https://forums.autodesk.com/t5/fusion-design-validate-document/edit-form-doesn-t-update-model/m-p/9594343 ; "Split body bug - changes to splitting tool break the timeline", https://forums.autodesk.com/t5/fusion-support-forum/split-body-bug-changes-to-splitting-tool-break-the-timeline/m-p/9743290 [snippet]
25. Autodesk Fusion blog, "Branching and Merging in Fusion 360" (2015), https://www.autodesk.com/products/fusion-360/blog/branching-and-merging-in-fusion-360/ ; "The Fusion Forecast: Branching & Merging", https://www.autodesk.com/products/fusion-360/blog/fusion-forecast-branching-merging/ [snippet]
26. Autodesk University, "Fusion 360 Workflows for Design Success: Top Down Versus Bottom Up" (2015), class page. https://www.autodesk.com/autodesk-university/class/Fusion-360-Workflows-Design-Success-Top-Down-Versus-Bottom-2015 [read; description only]
27. Autodesk Fusion blog, "Getting Started with Fusion 360 – 10 Tips" (create a new component first, "95% of the time"), https://www.autodesk.com/products/fusion-360/blog/getting-started-fusion-360/ ; Autodesk Community, "Fusion Rule #0 - How to effectively learn Fusion", https://forums.autodesk.com/t5/fusion-design-validate-document/fusion-rule-0-how-to-effectively-learn-fusion/m-p/13793264 [snippet]
28. Autodesk Community timeline-repair threads: "The project source is lost, need help" (sketch on a face auto-projects its edges), https://forums.autodesk.com/t5/fusion-design-validate-document/the-project-source-is-lost-need-help/m-p/8013194 ; "Redefine sketch plane: preview looks fine, then flip", https://forums.autodesk.com/t5/fusion-design-validate-document/redefine-sketch-plane-preview-looks-fine-then-flip/m-p/8030776 ; "Face 1 Missing" (delete vs Remove), https://forums.autodesk.com/t5/fusion-design-validate-document/face-1-missing/m-p/13193464 [snippet]

Earlier-round sources used: [A0], [A2·3, ·11, ·39, ·49] and A2 Q3–Q4, [A3] (live API name checks), [B1·3, ·7 (Paul Munford, "Fillet Best Practices", Autodesk Fusion blog, 2023), ·8, ·9, §1, §2, §5, §8], [B2·10, ·12, §Parametric], [B3·5, ·11, §2.2], [C0], [C3], [D2 §1].
