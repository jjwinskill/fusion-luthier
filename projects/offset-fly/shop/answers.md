# Shop answers

What the shop has told us, newest first, with the date and who said it. P20 (`playbooks/shop/after-feedback.md`) turns each answer into parameter and file changes.

## 2026-12-17: not this shop (D-128)

- Josh, after the meeting: this shop's set-up isn't the right one for this body. The next candidates are a friend with a CNC, or a community-college maker space's CNC. Ask each the P19 questions, plus the work area (at least about 360 × 490 mm), the Z travel (44 mm blank plus tool), the controller and CAM, and a ball-nose.

## 2026-12-16: the machine program (relayed by Josh, after the meeting)

- **The shop's machine runs a Xilog program (`.pgm`).** That's the file the router runs; Maestro normally writes it from DXF with the shop's own tools. Open: whether their Maestro can make the 3D top, or whether we supply the 3D toolpaths as a `.pgm` (Fusion CAM with an SCM Xilog post). That needs their tool list, machine set-up and zero, and the post they use.

## 2026-12-16: an example program from the shop (kept private, outside the repo)

- **The format:** a binary Xilog3 (version 8.0) `.pgm`, written by a cabinet-CAM post, with readable blocks inside.
- **The header:** a panel header (`H DX= DY= DZ=`; sheet goods about 2464 × 1245 × 21.4 mm) in millimetres (`*MM`).
- **The moves:**
  - ISO-style G0, G1 and G3 moves;
  - `T=` tool numbers from the shop's own table, with `S=18000` rpm;
  - `V=` feeds: about 4 plunging, about 15 cutting;
  - Z as depth below the panel top, with through cuts 0.1 mm into the spoilboard.
- **What it implies for us:**
  - a program for our body needs their tool numbers and feeds, the blank's DZ (44) and its position on the table;
  - whether to hand over an ASCII `.xxl` for Xilog to convert, or a `.pgm`, is being researched (F10).

## 2026-12-15: files (relayed by Josh from the shop's earlier message)

- **The shop:** they can work with any DXF for files to run, and Maestro applies the CAM to the DXF. That's the same as 12 Dec, now with "any .dxf".
- **What it means for us:** the 2D routes (outline, pockets, cavities) go as DXF, each on a layer named by its depth. The carved top is 3D and can't be a DXF, so ask (P19 question 1) whether their Maestro has the 3D module, or whether the top is carved another way. The 16 Dec file set includes STEP and STL for that (D-127).

## 2026-12-12: the machine and the files (relayed by Josh)

Recorded from the old run journal (TODO, 12 Dec) and D-020; not asked through P19.
- **The shop:** "Maestro can apply the CAM to the dxf." (CAM: computer-aided manufacturing; DXF: drawing exchange format.)
- **Josh:** the machine is 3-axis.
- **The journal's note (source not recorded):** the shop runs SCM's Maestro and Xilog Plus software. Confirm at the next conversation.
- **The journal's note:** Wednesday 16 Dec is mainly a conversation, not the cut.

Still unanswered: everything in P19's list (`playbooks/shop/questions.md`), including whether their set-up finishes a 3D surface (question 1).
