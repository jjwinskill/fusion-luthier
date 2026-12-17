# Inspection, screenshots and fresh eyes (P16)

How Claude looks at the Fusion model without changing it, how it takes pictures Josh can trust, and how it gets an independent review. The targets the numbers are checked against (floors, clearances, weight) are in `playbooks/body/checks.md` and `<project>/design/parameters.md`; this file gives the method.

## Inspection recipes

Acronyms here: API (application programming interface), JSON (JavaScript Object Notation), CSV (comma-separated values).

Run each as a script with `readOnly: true` [A0]. Print one compact JSON line, give every number in mm, and write bulky results (grids) to a file in `<project>/fusion/state/` rather than printing them [A1-D9]. A read-only script may write files with Python's `open()` [tested 2026-12-13, T3]. It may not call `design.computeAll()`, which counts as a write. Keep reusable checks as files in `fusion/checks/`. Pair every picture with numbers, and every number with a picture when Josh is judging shape (`docs/working-with-josh.md`, rule 8).

| Question | Recipe |
|---|---|
| What's in the model, is it healthy, what did Josh change? | State |
| How thick is it here? Is the floor under the neck there? | Thickness and top height |
| Does the carve's shape match what we meant? | Top height grid, then P16 |
| What does it weigh? Where's the centre of mass? | Weight and centre of mass, then P15 |
| How much wood is between two features? | Clearances |
| Will this fillet fit? | Curvature before a fillet |
| Is the surface smooth? | Surface quality |
| What has Josh done to the cage? What is he pointing at? | The Form cage; Selections |

**State.** The state check in `working-loop.md` (`fusion/checks/state_report.py`).

**Parameter values in mm.** `design.userParameters.itemByName(name).value` is in cm; multiply by 10. Or `design.unitsManager.evaluateExpression(expr, "mm")`, which also returns cm [A2·1][A2·2].

**Thickness and top height at a point.** `rootComponent.findBRepUsingRay(origin, direction, BRepFaceEntityType, -1, False, hitPoints)` [A2·25]:
- each face is reported once, at its first hit, so cast once from above and once from below and subtract;
- hidden bodies are skipped unless `visibleEntitiesOnly` is False (the fifth argument above);
- compare the hit's `body` with your body object, not names.

```python
def z_hit(root, body, x_mm, y_mm, down=True):           # first hit on `body`, in mm, or None
    hits = adsk.core.ObjectCollection.create()
    ents = root.findBRepUsingRay(adsk.core.Point3D.create(x_mm / 10, y_mm / 10, 100.0 if down else -100.0),
                                 adsk.core.Vector3D.create(0, 0, -1 if down else 1),
                                 adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hits)
    for i in range(ents.count):
        if ents.item(i).body == body:
            return round(hits.item(i).z * 10, 2)
    return None
# thickness = z_hit(..., down=True) - z_hit(..., down=False)
```

Run it on a grid (every 20 mm) and at the named probe points in `playbooks/body/checks.md`. Write the grid to `<project>/fusion/state/thickness_<version>.csv`. The top heights alone (`down=True`) make the height grid used for contour images and review packs [A2-Q6c].

**Weight and centre of mass.** `body.getPhysicalProperties(adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy)` gives `volume` in cm³ and `centerOfMass` in cm [A2·24][A3]. Weight in kg = volume × `rho_alder` (g/cm³) ÷ 1000. That avoids assigning materials by script [A2-Q6a]. The whole-guitar sum and the balance check are P15 (`playbooks/body/checks.md`).

**Clearances.** `app.measureManager.measureMinimumDistance(a, b)` returns `MeasureResults` with `value` (cm), `positionOne` and `positionTwo` [A2·27][A3]. It accepts occurrences, bodies, faces, edges, construction geometry and sketch entities [A2·27]. Use it for wood between routes, bridge studs to the carve, and the cavity roof.

**Curvature before a fillet.** `face.evaluator.getCurvature(point)` returns a tuple with a success flag first, probably `(ok, maxTangent, maxCurvature, minCurvature)`. Print the raw tuple once to confirm the order (UNVERIFIED in A2). Curvature is in 1/cm, so radius in mm = 10 ÷ curvature. Sample along the band where a round-over will run: a concave radius smaller than the fillet radius predicts the fillet will fail [A2-Q6d].

**Surface quality.**
- Section and Zebra analyses can be made by script (`design.analyses`; `SectionAnalyses.add`, `ZebraAnalyses.createInput` then `add`). They are display overlays with no numbers: add them, then take a screenshot [A2·28][A2·29][A2·31]. Adding one changes the design, so run it as a normal script, not read-only [judgement].
- Curvature Map, Accessibility, Draft and Minimum Radius: the API offers them all (`design.analyses`, each with `createInput` and `add`), but only combs and Zebra have been tried by script [A3, 14 Dec; superseding A2·30's "GUI-only"]. Until a script is tested, Josh runs them from the Inspect menu (P4), and Claude reads the screenshot.
- Judge form by the contour or Zebra pattern over the whole surface, never one cross-section: straight, evenly spaced lines mean a plane; loops mean a mound [E1-T21].

**The Form cage.** Read `formFeature.tSplineBodies`: vertex count, positions, `smoothGeometry`, creased edges [A2·14] [tested 2026-12-12]. Use it to describe Josh's cage back to him in numbers.

**Scratch geometry.** `adsk.fusion.TemporaryBRepManager.get()` can copy a body and run booleans and plane intersections in memory, with no timeline entry: good for "section area at y = 120 mm" [A2·50] [A2-Q6f]. `readOnly` allows it [tested 2026-12-13, T3]. It lives in `adsk.fusion`, not `adsk.core`.

**Selections.** Josh selects and says "this"; read `app.userInterface.activeSelections` (P4, `working-loop.md`).

## Screenshots

- **Quick look:** `fusion_mcp_read` `screenshot` with a `direction`: `top` for plan, `iso-top-right` for overall form. A direction change doesn't always frame the whole model [A1·16].
- **Comparisons:** a script with an explicit camera [A2·32][A2·33]:
  - a `Camera` is a copy: change `eye`, `target`, `upVector` and `cameraType` (`OrthographicCameraType` for plan and side), set `isSmoothTransition = False` and `isFitView`, then **assign it back** to `viewport.camera`;
  - then `viewport.saveAsImageFile(path, w, h)`, which re-renders at that size;
  - avoid `viewOrientation` for repeatable images; the reference says it may not be consistent.
  Both the camera change and `saveAsImageFile` are allowed under `readOnly` [tested 2026-12-13, T3], so picture scripts run read-only.
- **Fixed views for the body.** Keep the camera presets in one script, `fusion/checks/shots.py`, so every image uses the same camera [judgement] (written 14 Dec at S6; it always rolls itself back):
  - plan, orthographic, looking down −Z with +Y up (for overlays) [A2·33];
  - side elevation from the bass side, orthographic (the crease and the waist);
  - a low raking three-quarter view, perspective, with light across the top;
  - the same raking view with Zebra on.
- **Same size every time** (1600 × 1000 px), saved as `<project>/fusion/shots/<date>_<stage>_<topic>_<view>.png`, for example `2026-12-14_S6_dome-start_plan.png`; the version goes in the caption and the log line ("M03 plus S6, not saved").
- **Label every picture** in its file name and caption with the version, the stage and the base design ("horn C · M04 · after s05 dome"). Say what isn't modelled yet ("routes not cut, no round-over") [E1-C1][E1-T29].
- **True scale only.** No vertical exaggeration. To show depth, use Zebra, a section or a colour height map [E1-C2][E1-T20].
- Hide sketches, construction planes and hardware dummies before plan shots [judgement, from A2-Q7].
- When Josh is on his phone, send the fixed-view images themselves (`docs/working-with-josh.md`, rule 8).

## Drawn sheets

Some pictures are drawn from our own numbers rather than taken in Fusion: plain Python writes an SVG, and macOS `qlmanage -t -s <width>` turns it into a PNG. The system Python has no PIL or numpy, so the tools use neither [tested 2026-12-13].
- **Make the canvas square.** `qlmanage` makes a square thumbnail and crops anything else [tested 2026-12-13].
- **True scale,** with a 100 mm bar, a title line naming the version, the outline decision and the date, and plain words in the labels (rule 11).
- **The sheets so far**, each a pattern to copy:
  - problem spots: `tools/outline_fit/corner_sheet.py` circles and numbers each spot on the plan, zooms in on it, and says what it means for the cut (rule 9);
  - shape options: `tools/outline/horn_options.py` draws each option over today's, then the finalists on the whole body (rule 12);
  - heights: `tools/dome/contour_sheet.py` draws `top_grid.json` (`fusion/checks/top_grid.py`) as a contour map, light to dark in one hue, with the cage points' heights and the edge height all the way round against draft 11's (or a proposal's own edge heights). Give sheets you mean to compare the same colour range;
  - options side by side: `tools/dome/plans_sheet.py` (from above, one scale and colour range) and `sections_sheet.py` (true-scale slices, today's dashed);
  - a part in place: `tools/dome/pickup_side.py` draws each P-90 in its pocket, side on, against the wood: it answered "I'm so confused" about the cover-rim limit in one picture (rule 9);
  - strength: `tools/strength/horn_sheet.py` draws horn tops with their results and a slice across the narrow part.
- **Keep `plans_sheet.py` on 5 mm grids:** at 2 mm (crease options) its SVG reached 8.7 MB; keep the PNG and delete the SVG [tested 2026-12-14].
- **Trust the lines, not the colour.** A reviewer read the colour cells as terraces and a "pyramid" that weren't there; each colour band spans about 1.7 mm, so it doesn't match the 1 mm lines [tested 2026-12-14].

## The 3D viewer

Josh judges a shape in 3D he can turn, not from height maps (rule 8, 14 Dec). `tools/dome/viewer/index.html` is a page (three.js 0.128 from jsdelivr) that loads `data.json` beside it: the outline meshed into triangles (about 6,300 points), each version's heights on it, the hardware and the crease draped on the wood, side walls and back. Buttons switch versions and views; a slider swings a low raking light round; height lines on request.
1. Build the data with `tools/dome/viewer_data.py <out> "<id>|<name>|<caption>|<grid>" …` from any grids in `top_grid.py`'s format: today's measured top, a proposal's preview, the S6 start kept as `design/dome/s6_start_grid.json`.
2. Look at it yourself first, locally: a temporary `.claude/launch.json` serving a scratch folder (`python3 -m http.server`), `preview_start`, and in the scratch copy only, a hook (`window.__v = {camera, controls}`) to aim the camera at the spot in question. Remove the launch file afterwards; it isn't committed.
3. Publish the page and the data as one artifact (`publish_files`, `index.html` and `data.json`); later, republish `data.json` alone and the link stays the same.
- **The design frame is a mirror image of the physical one** (x bass −, y neck −, z up is left-handed; Fusion's X, Y = −y, Z is right-handed). Map it into a right-handed 3D library as (x, height, y). The first build used (x, height, −y) and drew the guitar mirrored; check the view from above: neck up, bass horn left, knobs right [tested 2026-12-14].
- **Give a small feature its own view button** (a camera, a target and a light angle in `VIEWS`): at the standard views the crease barely showed; "Bass waist, close" and "Along the bass edge, low" frame it with the light set low across it [tested 2026-12-14].
- **A raking light finds shoulders a contour map hides.** E's sharp turn just past the bridge showed as a dark band across the bass side; Josh saw it first. Measure the fall rate along lines out from the peak to confirm (`propose.py`'s `even_fall`) [tested 2026-12-14].

## P16. Show me, compare with the Fly, get fresh eyes

**When:** "show me", "what does it look like now?"; "compare with the Fly"; "get fresh eyes"; before telling Josh a visual problem is fixed (P3, step 9); Josh says a problem is still there.
**Reads:** this file; `<project>/design/references/fly/README.md` and `<project>/design/references/fly/gold_trace/README.md`; `docs/working-with-josh.md`, rules 6–10.

Step 2 answers "show me"; steps 3–4 answer "compare with the Fly"; step 5 answers "get fresh eyes" and comes before calling any visual fix done. Step 1 comes first every time.

1. Run the state check (`working-loop.md`) and note the version and stage.
   Done when: you can write the label for every picture.
2. **Show.** Take the fixed views, labelled and at true scale. Give the key numbers beside them: thickness grid summary, weight, the floors from `playbooks/body/checks.md`, and what isn't modelled yet.
   Done when: Josh has the images and the numbers in one message.
3. **Compare the outline with the Fly (plan view).** Use the gold photo trace only: `<project>/design/references/fly/fly_gold_outline.json`, in mm in the design frame. Never use the EGIL 3D model for the outline: on the photo it misses by 10.9 mm on average [E1-T10] (`<project>/design/references/fly/README.md`).
   - Plot our outline and the trace in the same mm frame. Report the distance at each named landmark.
   - To draw on the photo itself, use `gold_trace/overlay.py` after rebuilding its data files with that folder's README steps 1–3. The photo is `<project>/design/references/fly/fly-gold-front.webp`, the one copy to use. The trace scripts still read the sandbox run's copy and its `guitarshape` module until they're repointed (a code task in `<project>/STATUS.md`).
   - For Josh to judge by eye inside Fusion, he can place the photo on the top plane as a Canvas and calibrate it, as Strater did with his reference images [B1·3] [B1-St2]. The trace's scale is 3.8525 px/mm (`gold_trace/README.md`).
   - Name the deliberate differences (horn C, our crease). The goal is not minimum deviation: "follow the idea, not transcribe it" [E1-T26].
   Done when: Josh has the overlay and a short table of distances, with the deliberate differences named.
4. **Compare the carve.** Use the contour and Zebra pattern over the whole top [E1-T21]. The Fly's 3D model gives carve ideas and numbers only; its height maps are outside the repo, in `~/Documents/ci-sandbox/shape-tooling/references/flyclone/`, kept private there [E1-M10, D-013].
   - **Before reading a shape off a reference photo, work out its camera angle,** and say it when you describe what you see. A photo taken even slightly off square shows the side as a lip under the top edge. On 15 Dec Claude read such a lip as part of the carve, and Josh corrected it: "the little lip that you see underneath it is the side" [tested 2026-12-15].
   - **A fan-made scan or clone is rough:** trust its pattern (where things happen, which way they go), not its sizes. Where it disagrees with the owner's reading of the real photo, the photo and his reading win (rule 7).
   - When you draw options from a reference, name each in plain words and say which earlier option it repeats, if any (rule 12).
   Done when: both tops are shown at the same scale, contour interval and view, with the photo's viewing angle stated.
5. **Fresh eyes.** Do this whenever a shape has to match the reference, whenever Josh says a problem is still there, and always before calling a visual problem fixed. One other Claude-and-Fusion project also uses a second agent as reviewer [E1-W8][E1-T22][A1·18] [A1-R2]:
   1. Build a neutral pack in `<project>/fusion/shots/review/<date>_<topic>/`, labelled only A (ours) and B (the reference). Use the same views, scale and contour interval for both: relief or Zebra images, 1 mm contour close-ups, section heights, and the raw height grids. Nothing in a file name or image says which is ours or what changed. A's grid comes from the height recipe above; B's from the Fly height maps (carve) or the gold trace (plan). The old pack builder, `drawings/carve/review/make_review_pack.py` in the sandbox run, shows a working layout to adapt [judgement].
   2. Freeze it: don't touch the folder until the review ends. One review read a pack rebuilt mid-review, so its report mixed versions [E1-T22].
   3. Start a fresh agent with no context. Give it only the pack folder and a neutral brief: two guitar tops, A and B; which differences are deliberate; the question ("compare the horns' top contours"). Say nothing about what Claude thinks it fixed [E1-W8].
   4. Read its report and relay the findings to Josh before giving your own view. Josh: an agent naming specifics beats him describing them [E1-T22].
   5. Stop the reviewer if the approach changes mid-review [E1-T22].
   Done when: the frozen pack and the reviewer's report are in the review folder, and Josh has the findings.
6. Show shapes in the 3D viewer, "The 3D viewer" above: Josh judges shape there (rule 8). It reads our own grids, so no export from Fusion is needed. (The sandbox run's STL page, `drawings/carve/export_viewer.py`, is retired.)
   Done when: Josh has the viewer at true scale, labelled with the version.

**Log:** in `<project>/decisions/log/`: what was shown, at which version, the reviewer's verdict and the path of its report. If Josh judged a stage right, record his words.
