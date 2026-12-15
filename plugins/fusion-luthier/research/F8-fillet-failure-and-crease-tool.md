# F8: Why the top round-over fails on the lofted crease tool, and whether the method cuts corners

Date: 15 Dec 2026. Procedure: P32 (learning loop). Serves: Josh's question of 15 Dec ("why Fusion rejected that tooling and whether we are trying to cut corners"); stages S8 (crease and scoop cut) and S10 (top round-over) in `playbooks/body/dome-crease-edges.md`. Nothing was run in Fusion for this note: it is a read of our scripts, logs and state files plus web sources. Playbooks, scripts and decisions are not edited; changes are proposals.

Tags: [read] page fetched and read; [snippet] search-result text only; [forum] one forum post is one data point; [derived] our own reading of our files, not a source; [untested] proposal, not tried in Fusion.

Access note: the Autodesk Community pages and Autodesk's own fillet blog returned 403 to fetches, and Autodesk's fillet help page was unavailable. Forum evidence below is from search-result text only [snippet]. About 12 fetches or searches were used.

## Summary

1. **Most likely cause (about 50% confidence): the fillet is asked to cross a near-tangent junction, and the tool's cut leaves zero-length edges and slivers there.** Where the crease reaches the body's edge, three things meet: the dome face, the scoop face (3 to 14 degrees apart across the crease), and the side wall. A 1/8" rolling ball has to turn from one near-tangent face pair to the other at that vertex. Our own record agrees: at a 3 degree fold "the round-over built garbage", at about 10 to 15 degrees it built (s10 header, crease_sections.py `EXIT_FOLD_DEG`). The 36-section cut also left four short edges, three of them exactly 0.0 mm, on the scoop's edge (`s10.json`, `short_edges`) [derived].
2. **The "denser loft fails more" pattern is probably not about knot density itself (about 35% that density matters directly).** The denser tool was also the smoother one, and the smoother one has a shallower fold at the edge (the 42-section gate shows the bend easing to 3.25 degrees, 15 Dec log). So section count and fold angle moved together; we never separated them. One practitioner source says the opposite about spans (too few spans on a face can make a fillet fail) [snippet, Alias forum], so "more knots breaks fillets" is not established.
3. **Cutting corners? No in method, partly yes in how it is fed.** A section loft with a rail used as a cut tool, then a variable-radius fillet, is the mainstream Fusion approach for this feature (B1 option c plus d). What is unusual is the density (36 to 48 sections where builders use a handful), the point-fitted splines, and about 235 radius points on one edge set. Density is compensating for noisy section data, not for a shape that needs it.
4. **Best next steps:** (1) stop guessing and list the tool-cut's short edges and faces, and test the fold-angle hypothesis against the section-count hypothesis (cheap, read-only); (2) fix the junction in the fillet plan (split the chain at the crease end, setback corner, bigger fold at the edge); (3) replace the many-section loft with one low-knot fitted surface as the tool. Detail in section 5.
5. **It is partly a known Fusion limit.** Autodesk's own advice for failing fillets is to change the upstream geometry (create a tangent or clean condition), not to find a magic option [snippet]. Fillets crossing a shallow crease at a body edge are the textbook hard case.

## 1. What we do now [derived]

- S8: 42 sections (M07 had 36), each a sketch with one exact cubic B-spline floor (common knots), a corner at the crease, and a 1 mm rail through all corners. Solid loft, tangent edges merged, then Combine (cut). The tool has 7 faces (`s08.json`), so each section does not make a face: the loft is a few big B-spline surfaces whose knot rows follow the sections.
- S10: variable-radius fillet on the top edge, radius points every 5 mm, one edge set per tangent run, rolling ball corners (`SETBACK = False`), `HEAL = True` deletes a notch the S8 cut leaves, positions by length along each edge.
- Recorded outcomes: M07 (36 sections) built with `short_edges` [0.49 mm at s 596.6; 0.0 at 555.4, 541.4, 462.8] and the fillet consumed the crease within 10 mm of the edge ("gone (7.0 mm off)"); a 47 to 48 section tool failed six times; Fusion's own fillet on the crease failed at its ends (14 Dec); an earlier chain failed with `ASM_BL_CAP_COMPLEX` where the side face was split.

## 2. Why the fillet fails: mechanism by mechanism

Fusion's kernel is Autodesk's ASM (an ACIS descendant). No source found documents its tolerances or its blend algorithm; treat the mechanisms as practitioner knowledge plus our evidence.

| # | Mechanism | Evidence in our files | Verdict |
|---|---|---|---|
| 1 | **Near-tangent faces meeting at the crease end.** The crease is a 3 to 14 degree fold; the ball must roll off the dome onto the scoop and the side at one vertex. Autodesk's guidance: near-tangent edges fillet unreliably, fix upstream (B1 [7]) [snippet]. | At 3 degrees the round-over "built garbage"; `EXIT_FOLD_DEG = 12` was added to make it build. The smoother 42-section tool brings the fold back down to 3.25 degrees. | **Likely, main cause.** Testable (section 4, test A). |
| 2 | **Zero-length edges and sliver faces from the cut.** Zero-length or 0.49 mm edges, and the notch the cut leaves (two faces under 0.5 cm2), break the edge chain; sliver faces are a standard cause [read, Vector blog; forum threads on a loft solid with a sliver packed into one edge, snippet]. | `s10.json` `short_edges`; `HEAL` exists because of the notch; `tiny_faces` is empty after healing. | **Likely, contributing.** The three 0.0 mm edges are unexplained; list their adjacent faces (test B). |
| 3 | **Knot density and tiny spans.** Many sections mean many knot rows in the loft's surface; the surface-surface intersection with the side wall becomes a fitted curve with many short spans. | None directly. Tool faces stay at 7, so no sliver faces come from the loft itself. | **Unproven.** Forum reports differ: too few spans (Alias) and too many control points (a course page) are both blamed [snippet]. |
| 4 | **Continuity between loft faces.** The loft is smooth inside; the fold is a deliberate G0 corner. Autodesk's help says loft continuity options (G1, G2) act at the first and last section, not between inner sections [read, Autodesk help]. | The crease is meant to be a hard fold, so G1 across it is not wanted. | **Not a cause** in the interior. At the tool's two ends it may matter; not examined. |
| 5 | **Radius points against edge parameterisation.** Fusion sags between radius points (down to 4.8 mm, 3.2 mm under plan, near the treble tip, 15 Dec diag). Dense points were the fix. | s10 comment; `POS_MODE = "length"` checked on S9. | **A real, separate limit.** Dense points trade sag for more constraints. Autodesk's examples use a handful of points [snippet]. |
| 6 | **Modelling tolerance.** Waviness under about 0.05 mm and fold angles near 3 degrees are inside the range where a kernel's tangent test and fitted-curve tolerance decide the outcome. | Streak measure 0.31 degrees; gate wobble 0.05 mm. | **Plausible, unprovable** from our side: no source documents ASM tolerance. |
| 7 | **Corner and setback options.** Setback corners handle corners where several filleted edges meet and conflict [read, Vector blog; Autodesk step-by-step guide, snippet]. | `SETBACK = False` throughout; never recorded as tried on S10. | **Untried.** Cheap. Fusion's chord-length and Rule fillet options are not a fit (they change how the radius is measured, not how a vertex resolves). |

## 3. Are we cutting corners? What practitioners do

- **Carved tops in Fusion, builders:** an Autodesk Community user describes an offset plane at carve depth, projected contour sketches, loft in the Surface workspace, then patch, stitch and fillet; a belly cut by splitting faces, patching and stitching back [snippet, forum]. Another answer recommends a Sculpt (T-spline) body to define the top and Split Body to cut it [snippet, forum]. Both match B1's options (a), (b), (c) (B1 read these in full; this pass saw snippets only).
- **Autodesk staff on loft vs patch:** loft goes profile to profile without dips; Patch can set curvature continuity at its edges and has a gap tolerance (B1 [8]). Autodesk help: rails must be tangent continuous and touch each section; a centerline keeps sections more consistent [read, Autodesk help].
- **Fillet practice:** Autodesk and third parties agree: large radii first, small last; fillet late; split a failing chain into several features so you can see which edge fails; setback corners at conflicts; fix the upstream geometry rather than force the fillet [read, Vector blog; read, Fusion guide site; B1 [7]].
- **Converted T-spline bodies fillet badly:** several threads say fillets on bodies converted from creased T-splines very often fail, and edges can shift [snippet, forum]. So moving the hollow to Form would not by itself fix the fillet. It would help smoothness, not the junction.
- **Loft density:** B1 already found that too many points and rails give uneven surfaces [forum, B1]. Our own streaks show the same: the surface is only as smooth as the section data fed in.
- **Not found:** any source on how professional guitar CAD (Rhino, Alias or CAM-first workflows) handles a crease running into a rounded edge. Many CNC builders do not model the edge round-over at all and cut it with a ball or round-over bit in CAM; I did not find a source for that, so it is a judgement [untested].

**Verdict.** The method is sound, and the failing step is a known hard case, not a bypassed proper tool. We are not skipping a tool that does this better: Form, Patch and Thicken would change how the hollow's surface is made, not how a ball rolls across a 3 degree fold at a body edge. The honest weak points are (a) section density used to chase data noise, (b) a very dense radius-point list, and (c) never separating fold angle from section count when a failure came up.

## 4. Tests that separate the hypotheses [untested]

A. Build the 36-section tool with its end fold deliberately set to 3 degrees, and the 47-section tool with a 12 degree end fold; run the same S10. If the failure follows the fold, it is mechanism 1; if it follows the section count, mechanism 3.
B. On the cut body before S10, list every edge under 1 mm and every face under 0.5 cm2, with each one's neighbouring faces and which tool face it came from (read-only, like `fusion/checks/diag_*.py`). The zero-length edges are the cheapest lead.
C. Fillet only the dome-side and scoop-side runs, stopping 10 mm short of the crease end; fillet the last 10 mm as its own feature, with a setback corner and a constant radius.

## 5. Ranked recommendations

1. **Tests A and B, then split the crease-end fillet (effort: low; risk: low).** One session, no design change. Also try `SETBACK = True` and a constant radius for the last 10 to 15 mm. Likely outcome: tells us whether to keep dense tools at all. If the fold angle is the cause, restore a 10 to 12 degree fold over the last 25 mm (already done in crease_sections.py as `EXIT_FOLD_DEG`) and keep it, and accept the streaks being fixed by smoothing the data, not by adding sections.
2. **Replace the many-section loft with one fitted surface as the tool (effort: medium; risk: medium) [untested].** Fit a tensor-product cubic B-spline surface (for example 8 to 12 rows by 30 to 40 columns) to the smoothed height data offline (scipy is already in use), then make it in Fusion from a `NurbsSurface3D` as a temporary BRep body (`TemporaryBRepManager`; check in a throwaway document that this exists and builds a stitchable face, as A3 does). Make the crease the boundary between two such surfaces (dome side and scoop). Few knots means few spans in any intersection edge, and smoothness is set by the fit instead of by 42 independent sketches. This is the surface-modelling route in the question, without Patch's gap tolerance. If it cannot be built, fall back to a loft through 6 to 8 sections of the same fitted surface, rail included.
3. **Do not round the 1/8" crease-end region in CAD (effort: low; risk: low-medium, and Josh's call).** If Fusion will not take it, leave the crease end sharp in the model and let the CNC finishing pass with a ball nose round it (a 3-axis router cuts a 1/8" round-over from the surface directly), or finish it by hand. This removes the junction from the CAD problem. It changes what the CAD model shows, so decide with Josh.
4. **Later, not first: moving the hollow to Form (effort: high; risk: high).** B1 and D-108 already weigh this. Form gives smoothness, but the conversion and fillet problems on converted bodies are well reported [snippet, forum], and an exact crease angle is harder to hold.
5. **Do not pursue** loft G1 or G2 end conditions, Rule fillet or chord-length fillets for this problem: they do not address the junction.

## 6. Open questions

- The cause of the three 0.0 mm edges (test B).
- Whether `TemporaryBRepManager` can make a NURBS surface body that stitches (recommendation 2).
- Fusion's tangent-angle threshold: nothing found.
- Autodesk's own fillet help, and the Community pages cited here as [snippet], were not read in full (403 or unavailable). Read them before relying on a detail.

## Sources

- Autodesk Fusion help, Loft (Surface) reference: https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm [read]
- Vector, "Fusion 360 fillet failed?": https://heyvector.co/blog/fusion-360-fillet-failed [read]
- Fusion Guide, Fillet and Replace Face: https://fusion-guide.vercel.app/docs/06-surface-modeling/fillet-and-replace-face/ [read]
- Autodesk Community, "Fillet size error on solid created from loft": https://forums.autodesk.com/t5/fusion-360-design-validate/fillet-size-error-on-solid-created-from-loft/td-p/9558534 [snippet]
- Autodesk Community, "Carved guitar top - using offset plane": https://forums.autodesk.com/t5/fusion-360-design-validate/carved-guitar-top-using-offset-plane/td-p/7949605 [snippet]
- Autodesk Community, variable radius fillet on a near-tangent edge: https://forums.autodesk.com/t5/fusion-design-validate-document/variable-radius-problem/td-p/9290317 [snippet]
- Autodesk Community, fillets on converted T-spline bodies: https://forums.autodesk.com/t5/fusion-360-design-validate/modify-brep-converted-from-t-splines-fillet-issues/td-p/8293117 [snippet]
- Autodesk Community, Alias "Can't Fillet": https://forums.autodesk.com/t5/alias-forum/can-t-fillet-any-ideas/td-p/9829321 [snippet]
- Autodesk, "Get Smart With Fusion 360 Part 5: Fillet Best Practices": https://www.autodesk.com/products/fusion-360/blog/get-smart-with-fusion-360-fillet-best-practices/ [snippet only, 403]
- Our files: `tools/dome/crease_sections.py`, `fusion/scripts/s08_crease_cut.py`, `fusion/scripts/s10_top_roundover.py`, `projects/offset-fly/fusion/state/s08.json`, `s10.json`, `projects/offset-fly/decisions/log/2026-12.md` (14 and 15 Dec); research B1, A2, F7.
