# Full-size templates and the facet table (P23)

Josh carves the neck by hand, so the model's main output for the neck is a pack of full-size (1:1) templates and a facet table that tells him where to carve. The same print method makes the body's station sheet for the shop day. Templates are printed from Fusion sketches, by a Fusion Drawing or a script, and every print is checked for scale before anything is cut to it.

Acronyms in this file: PDF (portable document format), DXF (drawing exchange format), GUI (graphical user interface), CSV (comma-separated values).

## The template pack

| Template | Shows | Used at (neck build stage) |
|---|---|---|
| Plan | neck outline, with the heel offset out by `heel_over`; centreline; nut line; fret lines 1, 12, 22 and `fb_end`; tuner centres as 3 mm marks; two `pin_d` holes on the centreline in the waste, for pinning the template; truss-rod channel and adjuster pocket; side-dot positions; the NiteFly arc where the body edge crosses the neck | blank layout, outline routing, tuner drilling [E4·14] |
| Side elevation | glue plane; back depth at each station; headstock face (`hs_drop`) and back (`hs_thk`); the transition, starting behind the adjuster pocket; heel thickness at both ends, with the 1° line | heel pitch, headstock, carving [B3-N4] |
| Station sections | at `ST_nut`, `ST_f1`, `ST_f5`, `ST_f12`, `ST_heel`: the full profile with the board, as female (negative) templates | carving checks [B3-C10][Koch p.163] |
| Facet table | where each facet meets the side and the back, per station (below) | carving [E4·14] |
| Radius gauges | a concave arc 70 mm long at the chosen radius, and at the bought board's radius for comparison | board levelling and radius |
| Headstock | Josh's own outline, tuner centres, the access slot | headstock outline [E4 §P1.3] |
| Truss-rod detail | channel, adjuster pocket and access slot, with depths | channel routing [E4·1] |

## P23. Make full-size templates

**When:**
- "make templates", "print the neck template";
- before the neck build starts;
- after any neck change that moves a printed template (P21's log says so);
- for the body's station sheet before the shop day, if Josh said yes to it (OPEN-17; the branch at the end).

**Reads:** `playbooks/neck/model.md`; `<project>/design/parameters.md`; `<project>/parts/parts-list.md`; P21's last check results.

1. **Check the inputs.** P21's checks pass. The parts that shape the neck are measured (P17): the fretboard, truss rod, tuners and fret wire, and, for the heel, the cut pocket. Templates from unmeasured parts are labelled "draft". Josh has said to print.
   Done when: each template's inputs are "measured" or the template is marked "draft".
2. **Make the template sketches** (script), in a `Templates` timeline group at the end of the timeline, so nothing depends on them [judgement, from E3·3 p.6]:
   - `TPL_<station>`: on each station plane, Project/Intersect the neck body (shaft and board) into a sketch [E4 §P1.3];
   - `TPL_plan`: the plan layout, with the heel outline from `LAYOUT_neck_joint` offset out by `heel_over` (P21, "The oversize heel");
   - `TPL_side`, `TPL_headstock`, `TPL_rod`: from the side and plan layouts.
   Done when: each sketch exists and is healthy.
3. **Export each as a DXF**, in mm, construction and points off. Turn projected geometry **on** for the `TPL_` sketches, since their curves are intersections; that export setting drops them otherwise [B2-N2][judgement]. Check the entities outside Fusion with `tools/dxf_check.py`.
   Done when: one DXF per template exists and passes the check.
4. **Compute the facet table** (script, from each station's profile; method below).
   Done when: the table has a row per facet per station, in mm, and a CSV copy sits beside the PDF.
5. **Make the 1:1 PDF.** Two routes:
   - **Fusion Drawing** at scale 1:1, output to PDF. It's untested on Josh's Personal licence and through the server [A1-T3], so Josh tries it in the GUI the first time. If it works, record it as `[tested YYYY-MM-DD]` here and in `research/A3-live-checks.md`.
   - **Script outside Fusion,** from the DXF files, with a free Python library (ezdxf's drawing add-on, for example) [judgement].

   Every sheet carries: a 100 mm square and a straight scale line as long as the sheet allows; the template's name, station, fret, depth and rho; the design version and date; and "print at 100 %". Tile long templates across sheets with a 10 mm overlap, crosshair alignment marks and tile numbers [judgement].
   Done when: the PDF exists and every sheet has its scale marks.
6. **Josh prints and checks the scale.** Print at 100 % ("Actual size"), never "Fit to page". With calipers, measure the 100 mm square both ways and the scale line. Every reading must be within 0.3 mm [judgement, from E4 §P1.3]. If it's off, fix the printer setting and reprint; never rescale by hand. For tiled templates, tape the tiles on their crosshairs and check the total length, nut to heel end, against the model.
   Done when: Josh reports the readings and each is within 0.3 mm.
7. **Mount them.** Spray-glue the prints to plywood or acrylic (6–12 mm birch plywood or 6 mm acrylic), bandsaw just outside the line and sand to it [E4 §P1.3]. Router templates want hard plywood: in soft plywood the bearing can dent the edge and change the shape. A 3 mm plywood master is easier to shape, then copied to the working template [Koch p.91]. Take time over the edges: every dent in a template transfers to the wood [Koch p.91].
   Done when: each template is cut and its edge sits on the printed line all round.
8. **Label and store.** Write the design version on each template. When the model changes, reprint only the templates it moves.
   Done when: every template carries its version.

**Log:** in `<project>/decisions/log/YYYY-MM.md`: the design version printed, the scale readings and the mounting material. In `<project>/STATUS.md`: "templates ready" or what's still draft.

## The facet table

**Why facets.** Hand carvers work in facets: the side facets first, then the back facet that sets the depth, then the sides refined and smaller facets added, then blended [E4·14]. Koch starts with 45° chamfers between the body end and the headstock, then planes further chamfers, checking with the negative templates [Koch p.163, p.165]. Hiscock shapes each end first, then joins the two in straight lines [Hiscock p.424, p.427]. The table gives Josh numbers to mark, instead of judging each facet by eye.

**How Claude computes it** [judgement, from E4 §P1.3]:
1. At each station, take the profile: the glue plane, the board edge, `side_flat`, and the conic to the centre-bottom point.
2. Draw the line tangent to the conic at 45°. Find where it meets the side line and the bottom line.
3. Draw the tangent lines at 67.5° (near the shoulder) and 22.5° (near the bottom). Find where each meets its neighbours: the 67.5° line meets the side and the 45° facet; the 22.5° line meets the 45° facet and the bottom.
4. Report each facet's two end points as (across from the centreline, down from the glue plane), and its width.

| Station | Facet | Start: across, down (mm) | End: across, down (mm) | Width (mm) | Carve order |
|---|---|---|---|---|---|
| `ST_f1` | 45° | … | … | … | 1 |
| `ST_f1` | 67.5° | … | … | … | 2 |
| `ST_f1` | 22.5° | … | … | … | 2 |

**Marking up.** Mark each facet line at each station on the neck's side and back, and join the marks between stations with a flexible batten [E4·14][E4·27]. The heel-start station's lines stop at the body-edge line scribed on the heel: no wood comes off inside it (P21 step 9). Some builders rasp the depths at frets 1 and 12 first, then join everything to them (forum anecdote) [E4·27].

## Branch: the body's station sheet

Only if Josh has said yes to OPEN-17 (a contour map and station sheet). For the shop day, and Josh's check of the cut body (P24) [D2-S5]:
1. Stations: across the body at the bridge, each pickup centre, the neck pocket and the waist, and along the crease.
2. Make each section the same way as steps 2–3: Project/Intersect the body on a plane at the station, into a `TPL_body_<station>` sketch.
3. Print at 1:1 with heights every 20 mm along each section [judgement], and check the scale as in step 6.
4. P18 step 11 puts this sheet, with the contour map, in the shop package.

Done when: the sheet passes the scale check and sits in the package folder. If OPEN-17 is no, there's no sheet: P24 checks the carve against the model's section screenshots instead.
