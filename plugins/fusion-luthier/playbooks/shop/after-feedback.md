# After the shop's feedback (P20)

The shop has looked at our files or answered our questions. This procedure records what they said, turns it into parameter and file changes, re-checks, and sends a new package. Machine-side settings (tools, feeds, toolpaths, hold-down) are the shop's and need nothing from us. Geometry problems come back to us, and the scripts re-export in minutes.

Acronyms in this file: CNC (computer numerical control), DXF (drawing exchange format), STEP (standard for the exchange of product model data), CAM (computer-aided manufacturing).

## P20. The shop gave feedback

**When:**
- "the shop said…", "the shop came back", "they want the files differently";
- Josh is back from a shop visit;
- The shop marked up a package.

**Reads:** `<project>/shop/answers.md`; `playbooks/shop/questions.md`; `<project>/design/parameters.md`; `<project>/decisions/OPEN.md`; the last package in `<project>/shop/outbox/`.

1. **Record the answers word for word.** Add an entry at the top of `<project>/shop/answers.md` for each answer: the date, who said it, how (in person, email, marked-up file), the question number from P19, and their words. If Josh paraphrases, write "Josh's summary" and keep his words. Save any file the shop sent into the dated outbox folder it answers, as `from-shop/`.
   Done when: every answer has a dated entry in the same turn Josh gave it.
2. **Sort each answer** into one of four kinds:
   - **Shop-side setting:** record it; nothing changes in our files.
   - **Changes our geometry or files:** map it with the table below.
   - **Needs Josh's decision:** write it in `<project>/decisions/OPEN.md` with its trade-off, and ask him.
   - **Touches the pinned blank-and-flip topic:** ask Josh whether to open P28 first. Don't open it yourself.
   Done when: every answer carries one label.
3. **Plan the changes and show Josh.** List each change: the answer that drives it, the parameters and files it touches, and the checks to re-run. Anything that would change a settled decision waits for Josh's say-so (CLAUDE.md).
   Done when: Josh has said go, or struck items from the plan.
4. **Update the parameters.** In `<project>/design/parameters.md`, set each value, with the source `shop YYYY-MM-DD, Q<n>`. In Fusion, upsert through the working loop (P3), one stage per script, then `computeAll` and the health check. Fix every warning [E3·3 p.23]. Log each decision with P33.
   Done when: the state report shows the new values and no warnings.
5. **Re-run the checks.** First the rows the change touches (table below), then the full P14 run before anything is re-exported.
   Done when: the check report is written, and every failure is fixed or accepted by Josh in `<project>/decisions/`.
6. **Re-export** with P18 into a new folder, `<project>/shop/outbox/YYYY-MM-DD/`. Never overwrite the earlier package: the shop may be holding it.
   Done when: the new folder exists and passes P18's checks.
7. **Write the diff for Josh.** Add `CHANGES.md` to the new folder: what changed since the last package, why, and which answer drove it. Put the same summary at the top of the README for the shop.
   Done when: Josh has read it.
8. **Josh sends it.** Claude never sends.
   Done when: Josh says it's sent.

**Log:** in `<project>/decisions/log/YYYY-MM.md`: the answers received, the changes made and the package sent. In `<project>/STATUS.md`: what's still unanswered, and the next step.

## What each answer changes

| The shop's answer | What changes | Then re-run |
|---|---|---|
| **3D finishing works** on their set-up | Send the STEP per P18. Ask for their simulation (P19 question 10) | P18 |
| **No 3D finishing** | A decision for Josh, not a default. Options: the carve cut as stepped flat terraces from layered DXF contours and faired by hand; the carve shaped wholly by hand; a toolpath from other free CAM software, if they'll run it [judgement]. Log it (P33) | depends on his choice |
| **Technology names, or a sample DXF** | Layer names and layer order (order is machining order) [D2·15] | P18 step 5 |
| **One file or two** | Per-side files, or one file with face layers 1 and 6 [D2-H1] | P18 steps 4–5 |
| **Profile direction, DXF version, splines** | `tools/dxf_check.py` settings | P18 step 5 |
| **Origin and orientation** | The origin point; the README's origin text | P18 steps 2, 8 |
| **Finishing ball and stepover** | `r_ball`. Run Minimum Radius Analysis at it. Each hollow tighter than the ball comes out at the ball's radius: Josh decides whether to open it up in the model or sand it crisp by hand [D1-Q] | P14 radius rows; P6 if the scoop changes |
| **Steep-and-shallow angle** | Re-band the slope map at their angle [D2-D2] | P14 slope row |
| **How they bound the pass; who does the round-over** | Where the README says the 3D surface ends; the by-hand list if the round-over is Josh's | P18 README |
| **Minimum roof** | `lid_min`. Re-probe the wood over the cavity; adjust `cav_d` or the cavity shape if a probe fails | P14 lid rows |
| **Thin areas** | README notes. Any outline change goes through P7 with Josh | P14 floor rows |
| **Pocket tolerance** | `pocket_clr` and `heel_over` [D1-C8] | P21 checks |
| **Smallest corner radius, tool list** | `r_tool`, `corner_margin`; every route corner; Minimum Radius at `r_tool` [B2-R5] | P13, P14 |
| **Reach and Z travel** | Stepped pockets, or the trem opening cut half from each side [B2-R7] | P14 walls; depth table |
| **Holes on the machine, horizontal boring** | The depth table's "machine or by hand" column; the by-hand list; the jack and channels if they can side-bore | P18 lists |
| **Blank, hold-down, pins, tabs or border** | Pinned: ask Josh to open P28 first | P28 |
| **Neck questions** | Only if the neck CNC topic is open (P22) | P22 |
| **Template boards** | P23 exports their outlines as DXF | P23 |

## Good practice

- **One answer, one source.** When the shop changes its mind, add a new dated entry and mark the old one "superseded by <date>". Don't edit old entries.
- **Ask, don't guess.** If an answer is ambiguous, add a "to confirm" question to the next P19 list rather than choosing a reading [B2-N6].
- **Keep cutting choices theirs.** Record their tools and strategy for our checks, but never write them into our files as instructions (P18, "Never").
