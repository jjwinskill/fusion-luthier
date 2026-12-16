# F10: Can Fusion's CAM post a 3-axis SCM Xilog program, what Personal use allows, and what to get from the shop

Date: 16 Dec 2026. Procedure: P32 (learning loop). Serves: the shop answer of 16 Dec (the machine runs Xilog `.pgm`; `projects/offset-fly/shop/answers.md`), the carved-top question in P19 (question 1), and D-127 (STEP and STL supplied for the 3D top). Nothing was run in Fusion. Playbooks and decisions are not edited; changes are proposals.

Tags: [read] page fetched and read (through a summarising fetch tool, so exact wording is not guaranteed); [snippet] search-result text only; [forum] one user's report, one data point; [derived] our own reasoning; [untested] not tried.

Access note: Autodesk Community, Autodesk support articles, the Autodesk "compare" page and SCM brochures returned 403 to the fetch tool, so the Personal-use limits rest on search-result excerpts of Autodesk's own support article. About 14 fetches and searches. Public repo: the shop is not named.

## Summary

1. **Yes, there is an official post in Autodesk's library, but it is a generic Prisma 110 post and it writes `.xxl`, not `.pgm`.** Library file `scm.cps`, described in its header as "SCM-Prisma 110 (generic post)", vendor SCM, copyright Autodesk, certification level 2, milling only [F10-1]. We have not found a Xilog-named post, and no post that writes `.pgm` directly.
2. **The post is written for a 2.5D drill-and-route workflow, not for 3D finishing.** It does not specially handle 3D: it linearises non-XY-plane moves, refuses cutter-radius compensation, and has no tool-change command (the tool goes in as `T=` on each block) [F10-1]. Treat it as a base to be edited, not a drop-in.
3. **Fusion Personal use keeps 3-axis milling, but drops "Rapid moves" and automatic tool changes.** Every move then runs at cutting feed, so a 3D carve program has long slow links; and a one-tool-per-file split is needed unless the shop changes tools by hand [F10-3].
4. **Recommended route: ask the shop first.** Their Maestro either has a 3D surfacing module that takes our STEP, or they can post for us. Our own Fusion post is the fallback, and it needs a shop-supplied known-good `.pgm`, tool table and zero [F10-5, F10-6].

## 1. The post-processor answer

**F10-1. Library post [read, cam.autodesk.com/posts/posts/scm.cps].** Facts from its header and code:

| Item | Value |
|---|---|
| Name in the file | "SCM-Prisma 110 (generic post)"; the library lists it under "scm" |
| Source | Official: Autodesk's library, vendor tag SCM, Autodesk copyright 2012-2025, revision 44164 (12 Feb 2025), certification level 2 |
| Capability | Milling only (no turning, no probing) |
| Output extension | `.xxl` (Xilog source), not `.pgm` |
| Tolerance | 0.002 mm; minimum chord 0.25 mm; arcs 0.01 to 1000 mm radius, helical disabled |
| Properties | Machine origin (front or rear, default front); write tool list; radius arcs (R instead of centre offsets); Invert Z-axis (default off, "for OSAI machines") |
| Xilog words written | `H` header with DX, DY, DZ; `XPL` work origin and plane; `XG0` rapids; `XL2P` linear; `XA2P` and `XAR2` arcs; `N` home at close; `T=` and `S=` for tool and spindle |
| H block | DX and DY from the workpiece upper bounds, DZ from the workpiece Z span |
| 3D | "Not specially handled": non-XY arcs and helices are linearised |
| Cutter compensation | Not supported; the post raises an error |

What this tells us:
- DX, DY, DZ come from the **stock** defined in the Fusion Setup, so the setup's stock box has to equal the shop's panel definition [derived].
- No post-level limit on file length is documented; the 0.25 mm minimum chord means a fine 3D surface becomes a large number of `XL2P` lines [derived]. Ask the shop for the controller's program-size limit.
- Only this one SCM post was found; the "Prisma" in the name is the machine family, and the post library page itself would not list posts to the fetch tool, so a second SCM or Xilog post may exist. Josh can check `cam.autodesk.com/hsmposts` with vendor "SCM" in a browser [untested].

**F10-2. Forum reports on the library post [snippet, forum, Autodesk HSM post forum]:**
- Named "scm-cps - Generic SCM Prisma 110"; one user cut on an SCM Accord 30 FX-M and struggled with the output compared with the Maestro post [snippet].
- One user ran a Record 5-axis machine with it and "I use xilog plus" [snippet]. Another got a Xilog error that the tooling file set was not in the main directory [snippet].
- Z sign: one user's Morbidelli got negative Z; the fix reported was the Invert Z property or changing Maestro's "work depth" setting to Z positive [snippet].
- A forum member offers a paid Xilog 3 and Maestro XCS (Xilog Maestro scripting) post; not a free route, and not a library item.
- Autodesk's support article says Autodesk does not write or support custom posts; it points users to the open-source library and the VS Code post editor (cam-posteditor on GitHub) [snippet].

**F10-2a. `.xxl` versus `.pgm` [forum, snippets].** `.xxl` is Xilog Plus source text. Reports say it has to be converted to `.pgm` with the XConverter that ships with Xilog Plus/Maestro (run as administrator on some Windows versions); one report says the `.pgmx` route failed while `.pgm` worked [forum, wooddesigner.org]. Another source calls `.xxl` the source data and `.pgm` the machine input, produced by a converter [snippet, industrialmonitordirect.com]. So the chain is Fusion post to `.xxl`, then the shop's Xilog Plus converts to `.pgm` [derived, from these reports]. That means **the shop must be involved even on our route**: only they have the converter and their machine's tooling file.

## 2. Fusion Personal use and CAM

**F10-3. What Autodesk says [snippet of Autodesk support article "Changes to Autodesk Fusion for personal use"; page itself 403].**
- Kept: 2, 2.5 and 3-axis milling (named: Adaptive Clearing), turning, cutting profiles, FFF printing; NC programs, templates, tool libraries and free post processors remain.
- Removed: probing, 3+2 (tool orientation) milling, multi-axis milling, **rapid moves**.
- "Rapid moves" removed means all toolpaths use High Feed, with linking moves at the cut feedrate [snippet, Autodesk FAQ via search]. A user notes 3D carving then returns to the start at cut speed, which can add considerable time [forum].
- Autodesk's wording elsewhere: generating code with **automatic tool changes** and rapid moves needs a paid subscription [snippet].
- Toolpaths made earlier with now-restricted features can still be post-processed but not edited [snippet].
- Not found: a primary statement that 3D finishing strategies (Parallel, Scallop, Pencil, Morphed Spiral) are removed. Autodesk's own snippets say 3-axis milling stays and our F8/F9 work rests on Fusion's 3D model, so assume they are present but **check in the Manufacture workspace [untested]**. A forum report of a one-toolpath-per-NC-file limit conflicts with another user in the same thread [forum, unverified].

**Consequence [derived].** A safe `.xxl` from Personal use would contain no `XG0` rapids that Fusion wrote itself; every link move would be an `XL2P` at feed. That is safe (no fast move through a clamp) but slow for a 44 mm-deep block, and the shop's operator may not like a program with no rapid clearance moves. Two ways round it: a post edit that turns the high-feed links into `XG0` above a safe Z, or the shop adds its own rapids. Both need the shop's say-so.

## 3. What to get from the shop (the list for a safe `.pgm`)

**F10-4. Asked for, in priority order [derived from F10-1 and F10-2; D2 §P19 already holds the DXF-side questions].**

1. **Who makes the 3D carve program.** Their Maestro 3D module, the shop posting it, or us. This one answer decides everything else.
2. **A known-good `.pgm` (and the `.xxl` it came from, if any)** from a recent routed job on that machine, with its H line. This is the best single document: it shows their words, header, tool call, units, origin and Z sign.
3. **Machine and control:** exact model and Xilog version (Xilog Plus or Maestro), 3-axis confirmation, travel limits, spindle limits (rpm), spindle feed limit, and whether the post library's "Prisma 110" matches their machine family.
4. **Tool table:** every tool by number: type (ball, flat, compression), diameter, flute length, stick-out/holder, rpm, feed limit, and the tooling file name they load (the Xilog tooling set must be in the program directory, see F10-2).
5. **Workpiece zero and origin convention:** which corner (front/rear, left/right) is X0 Y0 for our `Machine origin` property; whether Z0 is the table or the top of the blank; whether Z is positive up or "depth" positive down (the Invert Z property).
6. **Panel/stock definition in the H block:** DX, DY, DZ meaning (is DZ the blank thickness 44 mm, the clamped stock, or the spoil board offset?), and any `-A`, `*MM`, `/DEF` flags they require.
7. **Hold-down:** vacuum, clamps, pins or a jig; the exact clamp, pod and pin positions and heights as no-go zones, and how they orient the blank (longest side along X [D2]).
8. **Two-sided order and flip:** registration method and where its holes go (this is OPEN-04).
9. **Feeds and speeds limits for the carve:** maximum feed, maximum engagement/step-down, preferred stepover on the ball, any "no plunge" rule, and whether they permit `XG0` rapids from our post.
10. **Cutter compensation and arcs:** whether they use G41-style compensation (the library post refuses it) and whether they want arcs or all-line output.
11. **Program size limit** and how they load files (USB, network); and a dry run or simulation before cutting (Maestro simulation of our program).

## 4. Alternatives (free tools only)

**F10-5. Maestro's own 3D route [snippet, SCM page; McNeel thread; D2].**
- SCM's page lists modules: Maestro lab (draws workpieces, imports DXF, simulates; 2D drawings converted by layer assignment), **Maestro 3D** ("unique in the creation of 3D objects"), Maestro pro view (simulation), Maestro msl connector (third-party software to machine), nesting, label, edge, power TMS, active [read, scmgroup.com]. Maestro cnc, Xilog Plus and `.pgm` are not on that page.
- A 2015 Maestro3D brochure is said to list import of individual 3D models, but the format list is not confirmed [snippet]. A Rhino user was asked by SCM to send STL and IGES test files for Maestro3D 5-axis work [forum, McNeel]. D2 §3.1.5 (SCM manual) says the 3D import takes **STEP and IGES** [D2-15].
- **So the module to ask about is "Maestro 3D"**, and our STEP is the file that fits it. Whether it does 3-axis surface finishing from a solid is not documented publicly (D2 already noted this) [F10-6].
- Cost to Josh: nothing; the shop's module.

**F10-6. Alternatives table.**

| Route | Who needs what | Trade-off |
|---|---|---|
| **A. Shop's Maestro 3D from our STEP** | Shop has the module and an operator who can make a ball-finish pass | Best fit if present; they own tools, zero and the post, so the `.pgm` matches the machine. Unknown if their licence includes it |
| **B. Shop posts our toolpaths** | We send a Fusion toolpath as neutral output: `.nc` ISO or Fusion's own NCI-style; the shop runs it through their Xilog or Maestro msl connector or a converter | Needs their willingness. Fusion Personal can emit generic ISO G-code if a generic ISO post exists in the library [snippet]; ISO input to Xilog Plus is not documented publicly [UNVERIFIED]. Maestro lab's post list is theirs to say |
| **C. Fusion CAM, library SCM post, `.xxl`, shop converts** | Shop gives tool table, zero, tool file, converter | Free, in the tool Josh knows. Risks: generic post unproven on their machine, rapids and tool-change limits (F10-3), file size, Z sign. A dry run in their simulator is mandatory |
| **D. Other free 3D CAM producing ISO/G-code** | Vectric Aspire/Cut3D are paid, so not allowed; free options such as FreeCAD Path, Kiri:moto and CAMotics exist [derived, from general knowledge, not fetched] | Not SCM-aware; output would still need a Xilog conversion by the shop. Weaker than C |
| **E. Cut the carve by hand or on a different machine** | n/a | Josh's rule: free tools only, parts and outside help are his call; mention only if A to C fail |

**F10-7. Verdict on cost and risk [derived].** A is cheapest and lowest-risk; B is the next easiest if the shop takes ISO; C is the one we can prepare now but should not hand over as a `.pgm` without a shop-checked dry run.

## 5. How small shops run carved tops on SCM machines

- **No public source found** for carved electric-guitar tops cut on a Xilog or Maestro machine. Searches for SCM + guitar + carve returned only generic 3-axis results [snippet].
- What the guitar sources agree on, from other 3-axis routers [snippet, mmsonline; mecsoft; Vectric Marsh case study; D1]: rough with a large cutter, finish the carved zones with a ball (PRS 38.1 mm ball, Thorn 25.4 mm [D1]), cut the back first with registration pin holes so the part can be flipped for the top [mecsoft snippet], and drive 3D from a CAD/CAM package rather than the machine's own panel software. Thorn's shop uses Mastercam on a metal machining centre with a tool changer [mmsonline snippet].
- Woodworking panel routers like SCM's are programmed mostly for 2D and 2.5D (drill, route, edge) in Maestro; 3D surfacing is the add-on [F10-5, derived]. So a small shop asked for a carved top will usually either have Maestro 3D, or run the finish through a third-party CAM post [derived].

## 6. Open questions and proposals

- **Q1 (for the shop):** the list in section 3, starting with "who makes the carve program".
- **Proposal 1 (D-127 follow-up):** keep STEP as the master and STL as the backup; add the per-feature DXFs unchanged [P19].
- **Proposal 2:** after the shop's answer to question 1 of section 3, if route C is chosen, copy `scm.cps` into a local post, set its properties to the shop's convention, and test post output in the shop's simulator before any cut. Josh decides; nothing is changed now.
- **Proposal 3:** check in Fusion (Josh's Manufacture workspace, not the MCP) that Parallel and Scallop finishing exist under Personal use [untested].

## 7. Addendum (16 Dec): the shop's example program

Josh holds one example `.pgm` from the shop (private; kept outside the repo, not quoted here). Facts he relayed, with what they mean [derived unless tagged]:
- **Format:** a binary "Xilog3-8.0" `.pgm` written by a cabinet-software post, with readable ASCII blocks inside. So the machine takes the Xilog 3 binary form; the ASCII source is what a post writes before conversion.
- **Header shape:** `H DX= DY= DZ= -AD C=1 T=0 R=1 *MM /"DEF" BX=0 BY=0 BZ=0`. Our library post writes `H` with DX, DY, DZ, `-A`, `*MM`, `/DEF` [F10-1], the same family; the other flags (`C`, `T`, `R`, `B*`) and `-AD` versus `-A` are for the shop to confirm.
- **Moves:** ISO-style `G0`/`G1`/`G3` with `X= Y= Z=`, `V=` (feed code), `T=` tool, `S=` rpm, `E=1`, arcs with `I= J=` plus a radius comment. The library post's `XG0`/`XL2P`/`XA2P` are the Xilog Plus names for the same moves; whether Xilog Plus accepts both spellings is not documented publicly.
- **Z:** depth below the panel top; negative is clearance above. A through cut goes 0.1 mm past DZ. The library post's "Invert Z-axis" property exists for exactly this sign question [F10-1]; the post must be set so Z = 0 is the panel top and cuts are positive.

**What public sources confirm [snippet]:**
- `.xxl` is ASCII Xilog source; a converter (WinIso, XConverter) makes the `.pgm`, and Xilog 3 looks for the `.pgm` on its drive [forum, industryarena; wooddesigner.org].
- Xilog 3 and Xilog Plus accept plain `G0`/`G1` lines with `V=` and parameters, e.g. a loop of `G0 X= Y= Z= V=3` then `G1 Y=DY` [forum, cnczone].
- **Not found publicly:** the formal `.xxl` grammar (header flags, tool-call syntax, `E`, `V` units, arc forms). The Xilog Plus manual is not free online; a Scribd copy exists but its language chapter was not readable. `V` as metres per minute is plausible for the numbers seen (V=4 for plunge, V=15 for cutting) but **unconfirmed**.

**Answers.**
- (a) Yes in principle: the shop's own conversion chain takes ASCII `.xxl` source to `.pgm`, and the example program's blocks are ASCII ISO-style. The exact syntax must come from the shop's manual or from the ASCII blocks of their example; do not guess `V` units.
- (b) The binary Xilog 3 `.pgm` is not publicly documented. No free tool that writes it was found. Always hand over ASCII `.xxl` and let their converter produce the `.pgm` [derived].
- (c) Library post `scm.cps` ("SCM-Prisma 110 (generic post)") writes `.xxl` [F10-1]. No post that writes `.pgm` directly was found.

## Sources

1. cam.autodesk.com/posts/posts/scm.cps (SCM-Prisma 110 generic post, revision 44164) [read].
2. cam.autodesk.com/hsmposts (library; listing not shown to the fetch tool) [read, empty].
3. Autodesk support, "Changes to Autodesk Fusion for personal use" (`autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html`) [snippet; page 403].
4. Autodesk support, "How to find or customize Post Processors for Fusion, Inventor CAM, and HSMWorks" [snippet].
5. Autodesk HSM post forum threads: "SCM post modification" (m-p/10742731, 7388440), "SCM post proccessor" (td-p/6805772), "Post processor for SCM morbidelli" (td-p/7795206) [snippet, forum; pages 403].
6. wooddesigner.org forum, "SCM XILOG ISO .PGM output" [read, forum].
7. industrialmonitordirect.com, "SCM iCut post processor: selecting XXL or PGM output" [read].
8. scmgroup.com, Maestro software page [read].
9. McNeel forum, "Testing export to SCM Maestro3D for 5 axis CNC machining" [read, forum].
10. wtp.hoechsmann.com, "scm xilog maestro 2015" brochure [snippet; page 403].
11. mmsonline.com, "CNC machining fuels guitar innovations"; mecsoft.com bottom-side machining job; vectric.com Marsh Guitars case study [snippet].
12. D1 and D2 (this repo's research) for production practice and SCM manual facts.
