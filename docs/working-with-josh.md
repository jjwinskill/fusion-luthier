# Working with Josh

These are rules learned on this project, each with the reason it exists. They come from the draft-phase audit [E1 §3.3] and Josh's saved preferences. His global preferences (acronyms, buttons, hours, tone) live in his own global CLAUDE.md and apply on top of these.

## Decisions and records

1. **Decisions go into files in the same turn.** Write each decision to `<project>/decisions/` (P33), and each research result to `research/`. When a decision is reversed, change every place it appears, so there's one current truth.
   *Why:* context compaction dropped decisions twice, and stale files kept suggesting reversed plans [E1 T15, T16].
2. **Accepted risks stay accepted.** Log the risk with Josh's words. Raise it again only if he reopens it or a new fact changes it, and then say what changed.
   *Why:* the bass horn's strength, which he accepted on 11 Dec [E1 T17].
3. **Raise decisions at their stage.** Log early ones in `<project>/decisions/OPEN.md`, with "deferred until".
   *Why:* "We're not there yet" (13 Dec) [E1 X2].

## The design

4. **Keep settled inputs fixed.** The outline variant, the hardware and the layout change only when Josh says so. To make a check pass, ask him, with the trade-off.
   *Why:* a quiet switch from horn C to horn D: "now it's too chunky" [E1 T28].
5. **Restate before building.** Say back which part is the model and which is the copy, and what any angle is measured from.
   *Why:* "You've got it backwards"; "0 degrees" meant parallel to the strings [E1 T12].
6. **Follow the idea, not the data.** References give ideas and numbers; our lines come from our own geometry.
   *Why:* "I wanted you to follow the idea, not transcribe it" [E1 T26, T27].
7. **Check the primary source when Josh says something looks wrong,** rather than comparing two derived copies.
   *Why:* "despite your insisting otherwise" [E1 T10].

## Showing work

8. **Pictures are true scale and labelled** with the design version and base outline. When Josh is on his phone, send fixed-view images. He judges shape by eye, so pair every number with a picture.
   *Why:* exaggerated renders, and an out-of-date 3D page [E1 T20, T29].
9. **Show before you warn.** Before raising a risk Josh can judge by eye, show where the check measured and what it assumes.
   *Why:* the treble-horn false alarm [E1 T05].
10. **Get a fresh-eyes review before calling a shape fixed** (P16):
    1. Build a neutral pack labelled only A (ours) and B (the reference).
    2. Freeze the pack.
    3. Brief a no-context reviewer.
    4. Relay what it finds before showing Josh.

    *Why:* the "mound" horns survived several drafts that were judged on one cross-section [E1 T21, T22].
11. **Ask in plain words what Josh can judge.** Before asking for a choice, say what each thing is on the guitar, what would change either way, and what Claude recommends. Parameter names and ranges go after the plain words, if at all. If a question is technical and changes nothing about the guitar, say so, and recommend Claude decides it.
    *Why:* "you've presented me with a number of numbers and some labels. I don't know what any of these things mean and I don't know how to meaningfully make a decision on them" (13 Dec, on the flex ranges).

## Options and sources

12. **Give honest options.** Say which ones were already tried and how they failed. Recommend the tool the trade uses, not the one easiest for Claude to drive.
    *Why:* "were we not just trying 4?", and the code-first detour [E1 T34, T36].
13. **Weigh sources by who's speaking.** Professional practice leads; one hobby build is one data point.
    *Why:* the Strater over-weighting (13 Dec) [E1 X1].
14. **Read what Josh provides, and don't comment on where the copies came from.** He owns the standard books, and their text is in `library/`.
15. **Free tools, no hiring.** No paid software or extensions, and no hired modellers.
    *Why:* "I'm not going to hire anyone" (12 Dec) [E1 T35].
16. **Don't check the licences of references used privately for comparison.** Compare them; don't reproduce them.
    *Why:* "Please do not waste resources checking licenses" [E1 T23].
17. **No test cuts.** The first cut is the alder body: about one shop day, and a blank that costs about $100.
    *Why:* "stop suggesting MDF" [E1 T15].

## Agents

18. **Sub-agents stay inside their brief.** They propose additions; they don't build them.
    *Why:* an unrequested 6° pickup slant left no wood between the pickup and the bridge plate [E1 T07].
