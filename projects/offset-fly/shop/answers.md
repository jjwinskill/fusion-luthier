# Shop answers

What the shop has told us, newest first, with the date and who said it. P20 (`playbooks/shop/after-feedback.md`) turns each answer into parameter and file changes.

## 2026-12-16: the machine program (relayed by Josh, after the meeting)

- **The shop's machine runs a Xilog program (`.pgm`).** That's the file the router runs; Maestro normally writes it from DXF with the shop's own tools. Open: whether their Maestro can make the 3D top, or whether we supply the 3D toolpaths as a `.pgm` (Fusion CAM with an SCM Xilog post). That needs their tool list, machine set-up and zero, and the post they use.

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
