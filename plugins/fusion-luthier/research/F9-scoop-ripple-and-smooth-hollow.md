# F9: Why the lofted scoop ripples between sections, how to get a smooth hollow in Fusion, and whether the ripple matters

Date: 15 Dec 2026. Procedure: P32 (learning loop). Serves: Josh's request of 15 Dec ("check for that same sort of waviness ... if it's there, do some research to figure out how we might solve that next problem"); stage S8 (crease and scoop cut) in `playbooks/body/dome-crease-edges.md`. Nothing was run in Fusion: this is a read of our scripts and logs, the installed Fusion API definitions, library books and web sources. Playbooks, scripts and decisions are not edited; changes are proposals.

Tags: [read] page or file read; [snippet] search-result text only; [api] read in the Fusion Python API definitions installed on Josh's machine (`.../Autodesk Fusion 360/API/Python/defs/adsk/*.py`, the shipped reference text); [derived] our own reasoning or arithmetic, not a source; [untested] proposal, not tried in Fusion.

Access note: Autodesk Community pages returned 403 and Autodesk's online API reference was not reachable, so the API facts come from the installed definitions, which carry the same docstrings. About 9 fetches or searches.

## Summary

1. **Cause (about 65% confidence): the ripple is made inside Fusion's loft, from the way a loft is built (a cubic fit across the sections, then approximated), and it is exposed by section data with small height errors.** Our offline loft of the same field predicted 0.3 to 0.9 degrees, Fusion's face shows 3 to 4, so the error is added after our data leaves the script. The ripple's size fits the numbers: a +-0.03 mm wave 5 mm long tilts the surface by up to 2.2 degrees each way [derived, section 1], and its curvature (+-0.05 per mm) matches the measured swing. What I could not find is any document of how Fusion's loft builds its surface, so the split between "cross-direction interpolation" and "approximation tolerance" is a judgement. One read-only test settles it (test A).
2. **Best fix: stop asking Fusion to build the surface. One least-squares-fitted B-spline surface, built through the API, is feasible on paper but not by the route F8 named.** F8 said "NurbsSurface3D + TemporaryBRepManager". The installed API has no such call: `TemporaryBRepManager` has no create-from-surface method. The documented route is `BRepBodyDefinition` with a `core.NurbsSurface` face (section 3.3). Untested; needs a throwaway-document test first.
3. **Cheaper first tries:** a loft through fewer sections (10 to 14) of control-point splines drawn from a smoothed field, with the crease as two spline segments per section (section 3.1 to 3.2).
4. **Does it matter for the guitar? Mostly cosmetic, and probably sandable, but it is the same size as the machine's own scallops and it would show in a gloss finish if left.** It does matter for the round-over: a 3 to 4 degree wobble is as big as the 3.25 degree fold the round-over has to cross (section 4).

## 1. Why an interpolating loft through many sections ripples

**What a loft does [derived from standard surface-skinning theory; Fusion's own algorithm is not documented].** A loft through n section curves makes a surface that passes through each section and fills the space between by interpolating across the sections, normally with a cubic. Three separate things can ripple it:

1. **Section noise, amplified.** Each of our sections is a spline through fit points sampled from the height field. Samples carry small errors (the design grid has a 2 mm staircase; sampling and rounding add more). An interpolating spline must pass through every error, so it shows them as bumps. Curvature is the second derivative, so a height error e over a span h gives a curvature error of order e / h^2 times a few. With h = 5 mm and e = 0.01 mm that is about 0.002 per mm, small. To reach the measured +-0.05 per mm the height error has to be about +-0.03 mm [derived]. So noise this size has to come from somewhere other than rounding in our samples, which agrees with the offline loft staying smooth (0.3 to 0.9 degrees).
2. **The loft's own cross-direction fit.** An interpolating cubic across sections passes through every section exactly and swings between them if neighbouring sections disagree even slightly (the cubic's overshoot dies away by about 0.27 per section, so a bump in one section is felt for two or three sections each side) [derived]. If Fusion instead approximates the loft inside a tolerance, a band of up to that tolerance can lie between sections. The tolerance is not documented; the ripple being 0.03 mm and banded at the section spacing is what either mechanism would show.
3. **The rail.** A rail changes how the loft blends sections (the rail fixes the crease between them). Autodesk's help says rails must be tangent continuous and touch every section [read, F8]. With the rail, the earlier 36-section loft gave streaks; the 23-section loft without one gave a wavy crease. So the rail fixed the crease but not the scoop. The builder's no-rail trial will show whether the rail adds ripple (compare it by test A).
4. **Continuity settings.** G1 and G2 on a loft act at the first and last section only [read, F8 section 2, Autodesk help], so they cannot smooth the interior. Not a cause, not a cure.

**What the trade does about it [snippet, forum and blog sources; one hobby source each is one data point].** Consistent advice from several sources: use fewer, well placed points, because a spline with fewer points gives a cleaner curvature comb, and a smooth comb gives a smooth surface [snippet, SOLIDWORKS reseller guide; read, Fusion surface-problems guide]. Fusion forum users favour control-point splines for loft sections because they are easier to keep fair than fit-point splines, and ask that every section have the same number of points [snippet, forum]. The Fusion guide says: if a surface is wavy, fix the root profile curves or rails and do not cover the area with a filler surface [read, cadartifex.com]. That site's article does not compare spline types. In Alias and Rhino practice (not read here, general knowledge, marked as such) the usual cure is to rebuild a surface with few control points and check it with a curvature comb or zebra stripes, which is the fitted-surface fix.

Why our case is hard: we sample at 4 to 5 mm to follow a crease and a sharp bend, so many sections each with an independent fit; any inconsistency between neighbours is a ripple at the section pitch. A smooth height field needs far fewer sections than a noisy one: for a smooth field, a cubic across sections 12 mm apart is accurate to well under 0.01 mm [derived: error scales with the fourth derivative times h to the fourth].

## 2. Our measurements against that

- Ripple +-0.03 mm, about 5 mm apart: slope amplitude is 2 x pi x 0.03 / 5 = 0.038 rad = 2.2 degrees, so 3 to 4 degrees peak-to-peak [derived]. Curvature amplitude 0.03 x (2 x pi / 5)^2 = 0.047 per mm, against a measured swing of -0.106 to +0.074 [derived]. The height ripple fully explains the tilt and curvature; no hidden second cause is needed.
- "Strongest near the armpit" is where sections are 4 to 5 mm apart and the bend is tight (`crease_sections.py`, SPACING). Closer spacing means each section's error counts for more per millimetre.

## 3. Ways to a ripple-free hollow, ranked

Ranking is by chance of working, effort and risk. All [untested] in Fusion.

### 3.0 First, a read-only test (effort: low; risk: none)

**Test A.** On the existing 42-section tool face, sample the height at the section planes and halfway between, along 5 lines across the scoop. If the ripple is zero at the sections and peaks between: Fusion's cross-direction interpolation or approximation (mechanism 2). If it is present at the sections too: the section splines themselves are noisy (mechanism 1); then fit-point splines were the problem. Compare the no-rail trial the same way. The answer decides how much 3.1 to 3.2 can do. Use the same style of script as `fusion/checks/diag_*.py`.

### 3.1 Few control-point-spline sections (rank 1; effort: medium; risk: low)

- Sample a **smoothed** field (below) at 10 to 14 sections, 10 to 14 mm apart, with each section made of two **control-point splines** (degree 3, 6 to 8 control points each) that meet at the crease corner, so the corner is the shared end point, a true C0 fold.
- Control points come from a least-squares fit of the section data, not an interpolation, so noise is averaged out instead of passed through.
- Section files already exist as exact NURBS (`addByNurbsCurve`); this only changes how they are fitted (fewer knots, fitted not interpolated) and how many there are.
- Keep the rail only if test A shows it does no harm; with fewer sections the rail matters less.
- Success chance: fair to good (about 55%). Weakness: it still hands the interpolation to Fusion's loft, whose behaviour we cannot see.

### 3.2 Smooth the source field (do with 3.1 or 3.3; effort: low to medium; risk: low)

`crease_sections.py` smooths only along the crease (SIG_T, SIG_OUT). The scoop between crease and edge is smooth by design, so fit it in two dimensions with a low-knot least-squares tensor-product B-spline (scipy `make_lsq_spline` in each direction, or a smoothing bivariate spline) and sample sections from the fit. Keep the crease line as a separate dense curve (the fold must stay sharp: fit the two sides separately). This removes the staircase and any sampling error at the source, whichever way the surface is then made.

### 3.3 One fitted B-spline surface through the API (rank 2 for chance, rank 1 if test A blames Fusion's loft; effort: high; risk: medium)

**API feasibility, from the installed definitions [api]:**

- `adsk.core.NurbsSurface.create(degreeU, degreeV, controlPointCountU, controlPointCountV, controlPoints, knotsU, knotsV, weights, propertiesU, propertiesV)` makes a **transient** NURBS surface. Its docstring says it is not displayed or saved, "bounded by its natural boundaries", and arbitrary boundaries are not supported. It is `NurbsSurface`, not `NurbsSurface3D` (that name does not exist in this version; F8's phrase was a slip).
- **`TemporaryBRepManager` has no method that makes a body from a surface.** Its methods are copy, planeIntersection, createRuledSurface (between two wires), createSilhouetteCurves, deleteFaces, booleanOperation, transform, createFromFile, exportToFile, the primitive creators (box, cylinder or cone, elliptical cylinder or cone, sphere, torus, helix), createFaceFromPlanarWires, imprintOverlapBodies, createWireFromCurves, createProjectedBodyOutline. So the F8 route as written does not exist.
- **The documented route is `adsk.fusion.BRepBodyDefinition`:**
  1. `BRepBodyDefinition.create()`; `.lumpDefinitions.add()`; the lump's shells `.add()`; the shell's faces `.add(surfaceGeometry, isParamReversed)`, where the docstring lists `NurbsSurface` as a valid input.
  2. Give the face one loop (`loops.add()`), four co-edges (`coEdgeDefinitions.add(edgeDefinition, isOpposedToEdge)`), four edges from `createEdgeDefinitionByCurve(startVertex, endVertex, curve3D)` (the curve is the surface's boundary iso-curve as a `NurbsCurve3D`, which we already build), and four vertices from `createVertexDefinition(point)`.
  3. `createBody()` returns a temporary `BRepBody` (a sheet if the shell is open). `doFullHealing` defaults on; `outcomeInfo` says why a build failed.
  4. Add it to the design: in a parametric design a **BaseFeature** (`baseFeatures.add`, `startEdit`, `bodies.add(tempBody, baseFeature)`, `finishEdit`) is the forum's recommended route for temporary solids and surfaces [snippet, forum]; features cannot act on temporary bodies directly, only on the imported one [snippet, forum].
- To cut with it: either make the tool a closed solid in the same definition (six faces: the NURBS top, a bottom and four planar sides, with 12 edges) and Combine (cut) as today, or add the sheet and use Thicken then Combine, or Split Body. The closed-solid version avoids a second feature but is more code. [untested]
- **Verdict: feasible, documented, not proven.** I found no worked example of a NURBS face built this way in the sources I could read (the forum thread "Create A Nurbsurface" was 403; search snippets say a base-feature route exists [snippet]). Run it first in a throwaway document: build a 6 by 8 control-point surface, add it as a base feature, Thicken, Combine, then read back the face's curvature with `SurfaceEvaluator` (check A3 style). The surface is then ours to the last control point: the ripple can only be what we fit, and we can check it offline before Fusion sees it.
- Fusion's fillet at the crease end is a separate problem (F8): the fitted surface helps it only by giving a clean, low-knot face for the fillet to cross.
- Success chance: good if the face builds (about 60%), but about 70% that it builds at all.

### 3.4 Form (T-spline) workspace (rank 4; effort: high; risk: high)

Form gives smooth surfaces from few control vertices, so it solves smoothness by construction. Against: the crease must be a held fold at an exact angle, which is awkward in Form; the conversion back to a solid is where fillets fail [snippet, F8 section 3, forum]; D-108 already weighed this. Keep as a fallback only.

### 3.5 Patch with curvature continuity (rank 5)

Patch fills a hole from boundary curves and can match curvature at its edges, with a gap tolerance (B1 [8], F8). Its interior is a minimal-energy fill, but a hollow between two edges and a crease is what we have, and the patch's edge curves are the same section-fed data. It would give a smooth interior only if the edge curves are clean. A reasonable cross-check of 3.3, not a fix by itself.

### 3.6 Other things professionals do [general knowledge, not sourced here]

- **Rebuild with few control vertices and check with a curvature comb or zebra stripes** (Alias, Rhino), which is 3.3. Fusion has curvature-comb and zebra analyses; use them as the acceptance test after any of the above.
- **Model the hollow smooth and let CAM make the crease.** Not recommended: Josh wants the crease in the model (D-124).
- **Skip the hollow in CAD and cut it with a toolpath on a smooth source** (some CNC builders). Not found in sources; a judgement, and it changes the design process.

## 4. Does a +-0.03 mm ripple matter for the real guitar?

**Size in plain terms.** A sheet of printer paper is about 0.1 mm thick. The ripple rises and falls 0.06 mm from top to bottom, about three-fifths of a sheet, over a wavelength of 5 mm (the width of a pencil's lead plus a bit). You could not feel it with a fingertip; you could see it as streaks in reflections.

**The CNC pass.** A ball-nose finishing cutter follows any concave dip whose radius is bigger than the ball's, and bridges it if tighter [derived]. This ripple's troughs are about 21 mm radius at +-0.03 mm (and about 10 mm at the worst measured curvature of 0.1 per mm). A 25.4 mm ball (12.7 mm radius) follows most of it; a 38 mm ball (19 mm radius) follows the gentler part and rounds off the worst. So the cut body carries most of the ripple [derived from D1 §1 ball sizes]. The machine's own scallop marks are of the same height: PRS about 0.05 mm, Thorn 0.10 mm [D1 §1]. So the ripple is no worse in height than the cusps a shop already expects. It is longer (5 mm against a 2.5 to 3.2 mm stepover), which is why it reads as waves and not as a fine texture.

**Sanding.** Thorn hand-sands about 0.38 mm off a top [D1, E5 §3]; PRS about an hour, 80 to 280 grit [E5]. 0.38 mm is six times the ripple's full height, so there is wood to take it. But sanding follows the surface it rides: a foam pad or block 5 cm wide bridges a 5 mm ripple and mostly cuts the high bands, which is what we want, while a soft pad or fingers follow it and leave it. The book says rocking a sander makes waves, so keep it flat [E5 3, Erlewine-PG]. Result: probably most of it sands out, but not guaranteed, and on the scoop (concave, where a flat block does not sit) the sanding is less controlled [derived].

**Gloss.** Erlewine and MacRostie say players look for a "level, mirror-like finish" held to a backlight, free of ripples [Erlewine-GF p.26], and level-sanding is how coats are made flat [Erlewine-GF p.57]. A gloss finish multiplies the problem: the reflected view turns by twice the surface tilt, so 2 degrees of tilt shows as 4 degrees of wobble in the reflection of a window or strip light [derived]. At 5 mm wavelength this is "long-wave" waviness, bigger than orange peel in both height and spacing, and a clear coat of 6 to 12 coats [E5] fills only part of it. If the ripple is still there after sanding, it will show as streaks in a gloss reflection on the scoop, the same place Josh saw them in Fusion's shading. On a satin or oil finish it would not be visible. This is a judgement: no book gives a visibility limit for a 0.03 mm wave.

**For the round-over.** A 3 to 4 degree wobble is as big as the 3.25 degree fold the top round-over has to cross at the crease's end (F8 mechanism 1, the likely cause of the failures). A rippled scoop gives that fold an uncertain angle, so fixing the ripple helps the fillet too [derived, not tested].

**Verdict:** a cosmetic risk, not a structural one. Worth fixing as part of the S8 rebuild, not worth stopping the build to chase if the fitted-surface test is slow. If left, plan for careful block sanding of the scoop and a raking-light check before finish.

## 5. Recommended order

1. **Test A** (read-only): ripple at the section planes against between them, for the 42-section tool and the builder's no-rail trial. Decides 3.1 versus 3.3.
2. **Smooth the field in two dimensions** (3.2), regardless of the route.
3. **Try 3.1** (10 to 14 control-point-spline sections, LSQ-fitted): cheapest path.
4. **In parallel, test 3.3 in a throwaway document** (`BRepBodyDefinition` with a `NurbsSurface` face, base feature, thicken or closed solid, combine). If it builds, it is the robust fix, because the surface is ours.
5. Cross-check the winner with Fusion's curvature comb or zebra analysis; the gate in `crease_tool_check.py` should read the face back (curvature along the scoop, the same measure as today's) instead of trusting the offline prediction, which missed the ripple.

## 6. Open questions

- How Fusion's loft builds its surface (interpolates or approximates, and to what tolerance): not documented in anything I could read.
- Whether `BRepBodyDefinition` accepts a hand-built NURBS face with natural-boundary edges without healing changing it (`doFullHealing`).
- Autodesk Community threads cited as [snippet] were 403 and unread in full.

## Sources

- Fusion Python API definitions on Josh's machine, `adsk/fusion.py` (TemporaryBRepManager, BRepBodyDefinition, BRepFaceDefinitions, BRepCoEdgeDefinitions, BaseFeatures, ThickenFeatures, SketchControlPointSplines) and `adsk/core.py` (NurbsSurface) [api]
- Autodesk Community, "Create A Nurbsurface": https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/create-a-nurbsurface/td-p/12541277 [snippet]
- Autodesk Community, "Nurbs surfaces in Fusion using the API": https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/nurbs-surfaces-in-fusion-using-the-api/td-p/11085482 [snippet]
- Autodesk Community, "How do I turn temporary BRep Surfaces into temporary BRep Solid": https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/how-do-i-turn-temporary-brep-surfaces-into-temporary-brep-solid/td-p/9253446 [snippet]
- Autodesk Community, surface-modelling and loft threads (control-point splines for lofts): https://forums.autodesk.com/t5/fusion-design-validate-document/loft-with-spline-3d-sketch-control-curvature-and-tangency/td-p/11429292 [snippet]
- Hawk Ridge Systems, "SOLIDWORKS: Continuity and Curvature": https://hawkridgesys.com/blog/solidworks-continuity-curvature [read: fewer points give smoother curvature combs]
- CAD Artifex, "10 Common Fusion 360 Surface Modeling Problems and How to Fix Them": https://www.cadartifex.com/blogs/fusion-360-surface-modeling-problems-fixes [read]
- Erlewine and MacRostie, *Guitar Finishing Step-by-Step* [Erlewine-GF p.26, p.57]
- Our research: D1 §1 (cutters, cusps, sanding), E5 §3 (sanding), F8, B1, A3; our files `tools/dome/crease_sections.py`, `fusion/scripts/s08_crease_cut.py`, `projects/offset-fly/decisions/log/2026-12.md` (15 Dec).
