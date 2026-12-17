# Research

The evidence behind the playbooks. Playbooks cite it; read a research file only when a procedure cites it, or when the learning loop (P32) needs it. Where a later round changed an earlier finding, the **superseded register** below says which version holds. Check it before quoting any finding from A0–D2.

## Files

| ID | File | Scope | Date |
|---|---|---|---|
| H1 | `H1-gotoh-p90-controls.md` | Hardware dimensions: Gotoh 510TS-FE1 (plate, studs, block, arm, estimated routes), Lollar P-90 soapbar, Switchcraft toggles, Switchcraft #11 jack, CTS long-bushing pots, knobs, Schaller S-Lock | 10 Dec 2026 |
| H2 | `H2-jazzmaster-vibrato.md` | Jazzmaster vibrato and Mastery M1 bridge, for the bridge comparison. Reference only: the Gotoh won [D-050] | 10 Dec 2026 |
| A0 | `A0-fusion-mcp-tools-list.md` | The Fusion MCP (Model Context Protocol) server's own tool list, verbatim (four tools) | 12 Dec 2026 |
| A1 | `A1-fusion-mcp-servers.md` | Fusion MCP servers, official and community; set-up, scopes, limits | 12 Dec 2026 |
| A2 | `A2-fusion-api-patterns.md` | Fusion API (application programming interface) scripting patterns for an agent: units, parameters, timeline, undo, Split, lofts, fillets | 12 Dec 2026 |
| A3 | `A3-live-checks.md` | Read-only checks on Josh's Fusion (2707.1.23, Python 3.14, no numpy). Our own test results are added here, "(tested, date)" | 12 Dec 2026, ongoing |
| B1 | `B1-carved-bodies.md` | Carved and contoured bodies in Fusion: T-spline Form, contours, round-overs, smoothness checks, 3-axis pitfalls | 12 Dec 2026 |
| B2 | `B2-routes-structure-export.md` | Routes from a flat datum, parametric structure, export to a 3-axis shop, SCM basics | 12 Dec 2026 |
| B3 | `B3-necks.md` | Modelling a bolt-on neck: parameters, profiles, fretboard, headstock, truss rod, heel fit, neck CNC (computer numerical control) | 12 Dec 2026 |
| C0 | `C0-strater-f3d.md` | Jeff Strater's own Fusion file, read directly: 8 × 8 cage, CAM (computer-aided manufacturing) choices | 13 Dec 2026 |
| C1 | `C1-example-builds.md` | Builds actually cut on 3-axis routers: what went wrong, flip failures, corrections to round one | 13 Dec 2026 |
| C2 | `C2-lutherie-checks.md` | Lutherie checks that land in the cut files: stud line, string-height stack-up, pickup depth, wire paths, hole sizes, finish allowance, balance | 13 Dec 2026 |
| C3 | `C3-classic-designs.md` | Classic designs (Strat, Tele, Jazzmaster, Les Paul, SG, PRS, Fly) as a numeric cross-check; weight | 13 Dec 2026 |
| D1 | `D1-production-practice.md` | How factories and professional builders cut bodies, carved tops and necks (PRS, Gibson, Thorn, Taylor, Fender Custom Shop) | 13 Dec 2026 |
| D2 | `D2-pro-design-handoff.md` | How professionals model carved tops in CAD (computer-aided design) and what they hand a CNC shop; SCM Maestro's manual | 13 Dec 2026 |
| E1 | `E1-draft-phase-lessons.md` | Audit of drafts 1–11 and the outline work: trip-ups and what each teaches the CAD workflow | 13 Dec 2026 |
| E2 | `E2-coverage-audit.md` | Coverage audit: 43 workflows and 500 findings against the v1 playbooks; finding IDs; the proposed repo structure | 13 Dec 2026 |
| E3 | `E3-cad-practice.md` | Industry practice for robust, editable parametric CAD in Fusion: design intent, references, timeline repair, components | 13 Dec 2026 |
| E4 | `E4-neck-build.md` | Building the bolt-on neck by hand: order, truss rod, fretboard, carving, stainless frets, nut, template pack | 13 Dec 2026 |
| E5 | `E5-body-prep-finishing.md` | Body off the CNC to finished body and neck: inspection, sanding, finish options and schedules, masking, safety | 13 Dec 2026 |
| E6 | `E6-electronics-assembly-setup.md` | Wiring, shielding, wire channels, assembly, set-up targets, tuning stability | 13 Dec 2026 |
| F1 | `F1-parts-availability.md` | Parts availability and stock risk (learning loop): buy-early list, drop-ins, ordering waves | 13 Dec 2026 |
| F2 | `F2-bridge-sourcing-us.md` | US bridge sourcing under P35: ranked shortlist, block-height finding, US seller access | 13 Dec 2026 |
| F3 | `F3-fusion-finish-visualisation.md` | Finish visualisation on the Personal licence: appearances, local renders, decals, the API, hardware models | 13 Dec 2026 |
| F4 | `F4-parts-us-recheck.md` | P35 US re-check of the offset fly's chosen parts: pickups, pots, toggle, jack, ferrules, neck-stage feasibility | 13 Dec 2026 |
| F5 | `F5-erlewine-play-great.md` | Book pass: Erlewine, *How to Make Your Electric Guitar Play Great!*, against the set-up and assembly playbook | 13 Dec 2026 |
| F6 | `F6-erlewine-finishing.md` | Book pass: Erlewine and MacRostie, *Guitar Finishing Step-by-Step*, against the finishing playbook | 13 Dec 2026 |
| F7 | `F7-roundover-practice.md` | Body round-over radii (Strat, Tele, Les Paul, others), carved-top and horn-tip geometry, how it is cut; sharp-horn makers (Soloist 3/16" only figure; tips otherwise not published); for S9 and S10 (D-119) | 14 Dec 2026 |
| F8 | `F8-fillet-failure-and-crease-tool.md` | Why Fusion's top round-over fails on the lofted crease tool; whether lofted tool plus scripted variable fillet is sound practice; ranked fixes (S8, S10) | 15 Dec 2026 |
| F9 | `F9-scoop-ripple-and-smooth-hollow.md` | Why Fusion's loft ripples the scoop between sections; ranked ways to a smooth hollow (fewer control-point sections, 2D-smoothed field, one fitted NURBS surface via `BRepBodyDefinition`); whether +-0.03 mm matters physically (S8) | 15 Dec 2026 |
| F10 | `F10-fusion-cam-xilog-post.md` | Fusion CAM to SCM Xilog: the library SCM post (`scm.cps`, writes `.xxl`), Personal-use CAM limits (no rapids, no tool changes), what to get from the shop, Maestro 3D and other routes | 16 Dec 2026 |

**Briefs:** `C-round-brief-common.md`, `D-round-brief-common.md` and `E-round-brief-common.md` hold the rules each round worked to, including how sources are weighted.

**Next free ID** for a new research note (P32): **F11**. Name it `F11-<slug>.md`, with findings `F11-1`, `F11-2`…

## Finding IDs and tags

Finding IDs come from E2's Part 2 (`E2-coverage-audit.md` §2.2), which lists every finding of A0–D2 with its ID, its verdict and where it landed.

- **Scheme:** `<file>-<list><n>`. The letters name the list or section of the source report that holds the finding; the number counts within it. For example, `B1-D3` is the third item of B1's "Do" list, `C2-H4` the fourth stack-up finding in C2, `A2-Q8b` part b of A2's eighth question.
- **Files with one list** use a number only: `A0-09`, `A3-6`, `C0-2`.
- **Group rows** cover several items: `C1-Q`, `C2-Q`, `C3-Q`, `D1-Q`, `D2-Q` (each file's open questions), `D2-V` and `D1-V` (verdict tables), `B3-O` (the neck's open decisions).
- **Look an ID up** with `grep -n '^| B1-D3 ' research/E2-coverage-audit.md`.
- **Reports after E2** have no E2 IDs. E1 has its own catalogue: `E1 T01`–`T41` (trip-ups), `E1 M1`–`M14` (method additions), `E1 X1`–`X2`. Cite E3–E6 by source number (`[E3·4]`, `[E4·14]`) or by section (`E5 §2.3`, `E6 §P5`). A report's own procedures always take the section mark (`E6 §P5`, `E4 §P1.3`), so they never look like our P-numbers.
- **Source numbers:** `[B1·3]` is source 3 in B1's own source list. A bare `§` reference (`[C2 §1]`) points to a summary, so prefer a finding ID or a source number in playbook steps.

**E2's verdicts:** (i) in a playbook; (ii) in a playbook but changed by a later round (the register below); (iii) missing and should be in (placed by the writing round of 13 Dec); (iv) deliberately not used.

## Superseded register

One row per finding that a later round, a decision or our own testing replaced. **The right-hand side holds.** When a playbook step changes (README "Changing a playbook"), add its old version here with the reason.

### E2's (ii) findings (35)

| Old finding | It said | What holds now | Source of the change |
|---|---|---|---|
| A1-D4 | One parametric script file plus a loader, rerun on every change | Staged `sNN_` scripts; a full rerun would wipe Josh's Form work | v1 mcp §4; E2 |
| A1-D8 | One script is one undo step | One script is one undo step [tested 2026-12-13, T1] | v1 mcp §12; A3 13 Dec |
| A1-R1 | The recommended loop includes autosave | Save only when Josh says so | A0 server guidance; D-008 |
| A3-6 | Items 1–5 untested (v1 marked rollback "tested") | All five answered on 13 Dec: one undo step (T1); full rollback, a Form in edit mode included (T2); `readOnly` allows camera changes and `saveAsImageFile` (T3); the call gives up at about 60 s (T4); DXF splines are true SPLINE entities (T6) (A3) | E2 §3.4 F8–F9; A3 13 Dec |
| A2 [A2·30], analyses | Curvature Map, Draft, Minimum Radius and Accessibility are GUI-only | The API offers all of them through `design.analyses` (`createInput`, `add`); only combs and Zebra tried so far | A3, 14 Dec |
| B1-D6 | Cut the back first, flip on dowels | Strater's choice only; side order and fixture are the shop's call | D1-S3, D2; OPEN-04 |
| B1-St3 | Find the pocket depth by trial with the neck | The string-height stack-up sets `pocket_d` | C2-H4; OPEN-01 |
| B1-St5 | Neck-plate holes from a plate model | NiteFly arc screws in recessed ferrules, no plate | D-034, D-067 |
| B1-St6 | Control holes sketched on the back and cut through | Cut from the top, after the carve | C1-X4 |
| B1-W7 | Borrow the dowel-pin flip | The geometry rules are ours; the method is the shop's | C1-S1; OPEN-04 |
| B1-Rec1 | A cage of 6 × 8 faces (judgement) | 6 × 8, or Strater's known-good 8 × 8 (81 points) | C0 |
| B1-Rec2 | Feature order including a roof offset from the top | A flat cavity ceiling; an offset roof only as a fallback | v1 1.9; D1-F6 |
| B2-D6 | Flatten splines; closed, joined profiles | 2D splines import into Maestro, 3D splines and polylines are dropped; profiles must still be closed [B2-E3] | D2 §1 |
| B2-P5 | One sketch per operation, named with its depth | Names are labels only; depth comes from the shop's technology names and the depth table | D2 §1, D2 §4 |
| B2-E4 | A reseller's layer syntax | SCM's manual: `XLYP<face>T$<technology>$`; ask the shop for its technology names | D2 §1 |
| B2-E5 | One file per side or per-side layers; DXF 2013 | Maestro reads DXF versions 12–2013; Maestro face layers (1 top, 6 back) are a one-file option | D2 §1, D2-H1 |
| B2-J5 | A hobby ½" ball at 0.2–0.4 mm stepover | Professional numbers lead: PRS 38.1 mm ball at about 2.5 mm stepover, Thorn 25.4 mm; the shop chooses (`r_ball`) | D1-S1 |
| B3-D10 | Two centreline pins; "0.2–0.5 mm" offsets | Documented flip errors are 2–10 mm; the 0.2–0.5 mm figure has no source | C1-X1 |
| B3-G4 | `pocket_clr` 0.05 mm a side | Pocket at nominal, heel oversize and hand-fitted (`heel_over`); proposed, Josh to confirm | D1-C8; OPEN-05 |
| B3-G5 | `heel_thk` from the action stack | Confirmed; the formula is C2's | C2 §2.2 |
| B3-K2 | 0.05–0.10 mm clearance a side | As B3-G4 | D1-C8 |
| B3-K3 | Allow for finish build-up in the pocket | Mask the pocket instead | C2 §2.6 |
| B3-K4 | Pocket 14.3–15.9 mm deep | The stack-up governs; the forum range was 14.8–15.9 mm anyway | C2-H4, C2 §2.8 |
| C0-2 | Flat end mills only; finish only slopes ≤ 25° | Background only (a hobby machine's choice); professionals finish with big balls | D1-S1 |
| C0-3 | Slope analysis at 25° | Bands at 30° and 45°, re-banded at the shop's threshold | D1 §3.1, D2-D2 |
| C0-4 | Tabs 10 × 6.35 mm every 127 mm | Hold-down is the shop's call; production uses pinned fixtures | D1-S3 |
| C1-X1 | (Correction of B3-D10) | Holds | — |
| C1-X2 | Re-cite "back first" and "pins through the stock" | B1 §1 and §7 still cite [B1·28], which doesn't say it. Cite Strater's Part III [C1·1] and the 2022 neck thread [C1·6] | C1 §4 |
| C1-X3 | Strater finished with a flat end mill | Holds; see C0-2 | C1 §4 |
| C1-X4 | Strater's control holes were cut from the top | Holds; see B1-St6 | C1 §4 |
| C2-W4 | Ledge 7–8 mm where screws go (v1 held about 6 mm) | `ledge_w` 7–8 mm | C2 §2.4 |
| C2-X2 | Drop 7–7.5° as a break-angle target | 5° kept (`break_min`); 7.5° was a classical headstock pitch | C2 §2.8 |
| C3-S6 | Long-bushing pots aren't the limit; the toggle is (v1 1.9 said "at most 6 mm at each pot") | Pots: up to about 12–15 mm (`lid_pot_max`); toggle ≤ 4.5 mm or the Ø18 relief | C3 §1 #6, C2-Ho3 |
| C3-T4 | Pot hole 9.5 mm | 10 mm, for finish (`pot_hole_d`) | C2-Ho1 |
| D1-C8 | `pocket_clr` 0 and `heel_over` 0.2–0.4 mm (v1 2.2 lacked `heel_over`) | Both in `design/parameters.md`, proposed | OPEN-05 |
| D2-D2 | The slope threshold is a CAM setting | 30°/45° bands for now; re-band at the shop's angle (P20) | D2 §2 |

### Other superseded items

- **P34 "What each stage flexes" (13 Dec):** it said not to rely on a failing script to restore flexed values, and to use undo until T9 passed. T9 passed, so flexing is done by rollback (`working-loop.md`).
- **P34 step 0 (13 Dec):** it said only Josh could name, place and save a document, and that he would open and close the scratch design. The MCP did all of it by script (A3); his say-so is still needed (D-008).
- **First-session tests, 13 Dec (A3):** P3 step 8 said one script's undo count was untested (it's one step). P3 step 5 and the long-jobs rule said Claude Code waits 5 minutes (the call gives up at about 60 s). The flex test put values back with undo and offered "raise on purpose" only as a shortcut to try (rollback is now the method, T9). Inspection said picture and file-writing scripts couldn't be assumed read-only (they can; `computeAll` can't). Rollback with a Form in edit mode, the insert variant, moving fit points and DXF splines were untested (now tested: T2, T10, T8, T6).
- **P31 steps 3–4 and "Go back" step 2 → tested 13 Dec (A3):** they said the first save had to be Josh's, by hand, because scripts can't save, and that he would click File > Create version. `Document.saveAs` from an MCP script saved the new design, and Personal has no Create version, so the save is the checkpoint. The guard's untested `doc.name` comparison became `doc.dataFile.name`.
- **P34's fitted outline (D-044) → the exact copy (D-104, A3 14 Dec):** P34 step 4 fitted a spline through 43 named points with tuned handles; it rippled. Fusion now holds the drawing's own curve (`tools/outline/hobby.py`, `outline-nurbs.json`, a fixed spline) and P7 swaps it in place (`replaceGeometry`). `fusion-handles.json` and the tuners in `tools/outline_fit/` (`ring_tune.py`, `corner_tune.py`, `bends.py`) are history; `drawing_ref.py` and `corner_sheet.py` are still used.
- **A3's S4 bends check → A3's S5 section (13 Dec):** S4 said the Fusion outline "bends exactly where the drawing does (8 places)", from `tools/outline_fit/bends.py`'s ±6 mm resample, and fixed a wiggle by turning `fit_22` 4°. Fusion's exact curvature showed 18 bends (the drawing has 10 on a finer count) and that the turn forced an S-bend. Judge bends with `fusion/checks/edge_radii.py`, spot by spot against the drawing. (Tuning with `tools/outline_fit/ring_tune.py` was itself retired the next day by D-104.)
- **E6 §3.6 (the mock-up's fail cases) → F5:** E6 had the causes swapped. Strings too high means the pocket is too deep, so shim it; the playbook follows F5 [Erlewine-PG]. The full lists of steps superseded by the book passes are in F5 §5 and F6 §5.
- **S8 step 2, the crease tool (lessons pass, 17 Dec):** it said to sweep one profile along the crease, or loft 3–5 sections on planes normal to the path with the crease as a rail [B1-C2, B1-C3]. A tool built from a design grid needs about 48 sections in parallel planes, each with the crease as a corner point, and no rail: the rail rippled the scoop and pinched the round-over; 23 point-fitted sections with no corner pulsed at every plane (tested 15 Dec, F8, F9; `dome-crease-edges.md`).
- **S10's round-over scale line (17 Dec):** "a Strat is 12.7 mm, a Tele about 3.2 mm; nobody publishes Fly numbers" [B1-R1, B1-O1] → F7's ranges (Strat 7/16"–1/2" tightening to 1/8" at the heel, Tele 1/8"–1/4"), the carved-top factor and the tip rule.
- **P18 step 4 and two "Never" lines (17 Dec):** export DXF from the sketches through Fusion; never send STL unless asked; never invent a layer template. Fusion refused the sketch DXF export through the API on 15 Dec, so DXFs are written outside Fusion as R12 closed polylines; STL goes alongside the STEP (still the master) when the machine's CAM is unknown; layers are named by route and depth until the owner gives their own scheme.

| Old | It said | What holds now | Source of the change |
|---|---|---|---|
| B2-R8 (iv) | An arc-floored pocket needs 3D machining | Flat pocket floor, pitch on the heel | D-033 |
| C2-X1 (iv) | Pocket range 14.8–15.9 mm | Moot: the stack-up governs | C2-H4 |
| C2 §2.6 | `finish_t` 0.15 mm nitro, 0.3 mm poly (judgement) | Manufacturer figures: nitro 0.10, wipe-on poly 0.13, Tru-Oil 0.18 mm a face | E5 Procedure 12 |
| A2 §Saving [A2·48–49]; v1 mcp §9 | "Each save is a version" (`doc.save(description)` saves a version) | Each save is a numbered version on Personal, and `doc.save(description)` puts the description in Fusion's history [tested 2026-12-13, A3; M02 and M03 were saved this way] | E3 §2.6 [E3·6, E3·7]; A3 13 Dec |
| A1, early | The server has three tools | Four tools, including `fusion_mcp_electronics_read`; `execute` also has `document`, `editImage`, `generatePowerpoint`, `previewImage` | A0 |
| TODO, drafts | Horn strength by "carved-equivalent width" and the pinch index | Comparative FEA (finite element analysis); the index is a quick screen only | E1 M4; `tools/strength/` |
| E1 §1 #1, T05; E2 (FEA note); log 13 Dec | Horn C's narrow part needs about 38 mm in alder (interpolated) | `horn_t_min`: alder 39, from direct runs | Log 13 Dec (late); `tools/strength/horn_results_og_revisited_2_hornC_38_40_32_28.json` |
| C3 §1 #2, template | The 6.5 lb target applies to the body | It's the whole guitar; the body alone ≤ 1.40 kg | C3-S2; D-043 |
| `hardware.py`, v1 1.3 | Trem routes 57 × 24 block pocket, 78 × 14 slot (Fender sizes) | Sized from Gotoh's drawing and placed from `stud_y` | C3-S1, C2-S2 |
| `hardware.py` | Pocket floor tilted by `angle_deg` | Flat floor; never port it | C2-Q5; D-033 |
| Run brief, v1 2.1 | "y = 0 at the saddles" | y = 0 is the theoretical scale point; the studs sit at `stud_y` | C2 §2.1 |
| H1 §1 | Route estimates for the 42 mm block | Recheck for the 37 mm block chosen | D-050 |
| H1 §2 | Lollar-specific soapbar | The standard Gibson soapbar size, brand open | D-051 |
| H1 §3 | Les Paul-style Switchcraft toggle | A 3-way mini toggle | D-055 |
| H1 §4, brief | A top-mounted #11 jack | A side jack; barrel jack recommended; edge plate rejected | D-056, C2-Ho4; OPEN-08 |
| H2 | The Jazzmaster vibrato option | Not chosen; reference only | D-050 |
| H1 §2 | Pickup route about 0.5 mm a side round the cover | `pu_clr`, the standard route's own clearance; per-position names `pu_*_bridge`, `pu_*_neck` | Review I11, I19 (13 Dec) |
| P34 S1 (13 Dec) | "Upsert every parameter in `parameters.md`" | Only rows marked Fusion "yes"; open values wait or take a placeholder Josh gives | Review B2 (13 Dec) |
| `script-conventions.md` (13 Dec) | `DOC_NAME` is "Untitled" until the new design is saved | Never "Untitled": the guard needs a saved document named `fusion_doc`; P34 step 0 creates it | Review B1; D-018 |
| `dome-crease-edges.md` S6 (13 Dec) | Outer rows match the draft-11 edge heights within 0.5 mm, as targets | `edge_h_*` are starting heights Josh shapes from, not targets | Review I15; D-006, D-039 |
| `assembly-setup.md` (13 Dec) | Stud inserts: "Pick: before" finishing | Open: OPEN-24, with "before" as a proposal | Review I8 |
| `routes-holes.md` (13 Dec) | Offer locating holes and pins to the shop | Pinned with OPEN-04 (P28) | Review I20 |
| P32 step 2 (13 Dec) | Exactly one label per question | Every label that fits, after restating and clarifying (new step 1) | Review I12 |

## Old paths

Files written before 13 Dec cite paths in the sandbox run. Read them as follows. "Run" is `~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/` (see `archive/README.md`).

| Old path or name | Now |
|---|---|
| `drawings/research/gotoh-p90-controls.md`, "HW" in E6 | `research/H1-gotoh-p90-controls.md` |
| `drawings/research/jazzmaster-vibrato-mastery.md` | `research/H2-jazzmaster-vibrato.md` |
| `guitar-offset-fly/playbooks/research/*.md`; `playbooks/research/` | `research/` (same file names) |
| `../fusion-claude-mcp.md`, "mcp §n" | `archive/playbooks-v1/fusion-claude-mcp.md` (replaced by `playbooks/fusion/`) |
| `../fusion-guitar-bodies-necks.md`, "body n.n", "playbook 1.3" | `archive/playbooks-v1/fusion-guitar-bodies-necks.md` (replaced by `playbooks/body/`, `shop/`, `neck/`) |
| `drawings/fusion/fusion_mcp.py` | `fusion/lib/fusion_mcp.py` |
| `drawings/fusion/state_report.py` | `fusion/checks/state_report.py` |
| `drawings/fusion/s01_outline.py`, `s02`–`s04`, `*.tsm` | `archive/fusion-scripts-v1/` (reference only; don't rerun) |
| `drawings/strength/` | `tools/strength/` |
| `agents/dev-1/final_controls.json`, `editor/edits/og_revisited_2_hornC.json` | `design/outline/design.json` (identical) |
| `editor/edits/og_revisited_2_final/outline.dxf`, `body-profile.dxf` | `design/outline/` (horn C versions, with `check.json` and `clashes.json`) |
| `references/fly/`, `references/nitefly/` | `design/references/fly/`, `design/references/nitefly/` |
| `references/images/fly-gold-front.webp` (the gold Fly photo) | `design/references/fly/fly-gold-front.webp`, an identical copy and the one to use. The trace scripts still read the run's copy until they're repointed (`STATUS.md`) |
| `TODO.md` "Decisions", "Now", "Done" | `decisions/DECISIONS.md`, `decisions/OPEN.md`, `decisions/log/2026-12.md`, `STATUS.md` |
| `build-brief.md`, `editor/`, `drawings/carve/` (drafts 1–11), `template/`, `seeds/` | Run folder only (`archive/README.md`) |
| `downloads/<who>/<name>/` | `research/downloads/` (same) |

## Books (`library/`)

Josh owns these books. Their text is in `library/` for searching, and git ignores that folder. To find a book's text file, list `library/` and match on the title (`ls library/ | grep -i <word>`). Grep the text, never read it whole, and cite the PDF page from the `=== PAGE n ===` markers, for example `[Hiscock p.212]`. Write in our own words. **Never write a library file name into a tracked file:** cite the book by its title and tag.

| Book | Tag | Pages | Notes |
|---|---|---|---|
| Melvyn Hiscock, *Make Your Own Electric Guitar* (2021 edition) | `[Hiscock p.n]` | 696 | The text holds some non-text bytes, so use `grep -a` |
| Martin Koch, *Building Electric Guitars* (2001 eBook edition) | `[Koch p.n]` | 235 | |
| Dan Erlewine, *How to Make Your Electric Guitar Play Great!* (2012) | `[Erlewine-PG p.n]` | 150 | Used in F5 |
| Dan Erlewine and Don MacRostie, *Guitar Finishing Step-by-Step* (2nd edition, 2005) | `[Erlewine-GF p.n]` | 204 | Used in F6 |
| Melvyn Hiscock, *Make Your Own Electric Guitar & Bass* (shorter edition) | — | 95 | Not yet used |

**On a fresh clone, `library/` is empty,** because git ignores it. Copy the books in from Josh's machine before P32 greps them.

## Downloads (`research/downloads/`)

Free public files, one folder each, treated as untrusted data and never run [D-015]. Git ignores the folder.

| Folder | File | Used by |
|---|---|---|
| `lead/strater-thing-1465741/`, `lead/strater-iges/` | Jeff Strater's `3D_Sculpted_Guitar_Solid_Body_v2.f3d` and `.iges` (CC BY-SA) | C0 |
| `D2/mecsoft-3axis-ebook/` | MecSoft, *Best Practices in 3-Axis Machining* | D2 |
| `E3/au2018-under-the-hood/` | Autodesk University 2018 handout (Strater and Eichmiller) | E3 |
| `E4/stewmac-fret-level-dress-i2656/` | StewMac fret level and dress instructions | E4 |
| `E5/` (four folders) | General Finishes Enduro and Arm-R-Seal data sheets, Mohawk instrument lacquer data sheet, StewMac Wipe-On Poly instructions | E5 |
