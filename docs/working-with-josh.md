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

8. **Pictures are true scale and labelled** with the design version and base outline. When Josh is on his phone, send fixed-view images. He judges shape by eye, so pair every number with a picture. **For a 3D shape, show it in 3D he can turn** (the dome viewer, `tools/dome/viewer/`), rebuilt from the current files every time; height maps and slices are for the record and the reviewers.
   *Why:* exaggerated renders, and an out-of-date 3D page [E1 T20, T29]. On 14 Dec: "I am seeing the topography map but that doesn't do a whole lot for me in terms of actually visualizing this. What I would like is to see these as 3D models."
9. **Show before you warn, and point at the spot.** Before raising a risk Josh can judge by eye, show where the check measured and what it assumes. For a problem in a shape, circle and number each spot on a true-scale plan, zoom in on it, and say what it means for the guitar there: what the cutter or the round-over does, and what he'd see or feel.
   *Why:* the treble-horn false alarm [E1 T05]; and "I don't know which specific places are the problem areas … give me a drawing with circles on it … tell me the implications of those particular areas" (13 Dec, the outline's corners).
10. **Get a fresh-eyes review before calling a shape fixed** (P16):
    1. Build a neutral pack labelled only A (ours) and B (the reference).
    2. Freeze the pack.
    3. Brief a no-context reviewer.
    4. Relay what it finds before showing Josh.

    *Why:* the "mound" horns survived several drafts that were judged on one cross-section [E1 T21, T22].
11. **Ask in plain words what Josh can judge.** Before asking for a choice, say what each thing is on the guitar, what would change either way, and what Claude recommends. Parameter names and ranges go after the plain words, if at all. If a question is technical and changes nothing about the guitar, say so, and recommend Claude decides it.
    *Why:* "you've presented me with a number of numbers and some labels. I don't know what any of these things mean and I don't know how to meaningfully make a decision on them" (13 Dec, on the flex ranges).
    **Strength in kilograms.** Say what it takes to break a part as a pull or weight in kilograms; ratios, kilonewtons and mesh settings go in the record. Josh set the horn rule that way ("unless it's below 100 kilograms, I say go for it", D-115). And name the physical thing a limit protects: "the cover's bottom edge must stay hidden below the wood", not "rim below top" (14 Dec: "I'm so confused by this").

## Options and sources

12. **Give honest options.** Say which ones were already tried and how they failed. Recommend the tool the trade uses, not the one easiest for Claude to drive. For a shape, draw each option over today's at true scale, already smooth and within the corner rules, with a plain name (Slim, Halfway). Once Josh narrows it down, show the finalists on the whole body before he picks: a part that looks right alone can look wrong next to its neighbours.
    *Why:* "were we not just trying 4?", and the code-first detour [E1 T34, T36]; and the bass-horn tip, where Halfway looked "a little … circumsized with that big burly arm just below it" until the whole body was shown (13 Dec, D-107).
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

## Fusion

19. **Do it through the MCP where it can be done; ask Josh only for what it can't.** Saving, closing and exporting still wait for his say-so (D-008). The dome's shape is his call, and Claude roughs it in by script (D-108). **Josh edits through Claude; Fusion is his view.** If an edit mode (Edit Form, a sketch) is open and he says he isn't editing, close it through the API (`FormFeature.finishEdit()`) instead of asking him to click.
   *Why (14 Dec):* "I have not touched anything there … feel free to knock me out of whatever editing mode I'm in. I'm editing through you, not myself. It's just a view."
    *Why:* "use MCP where you can, ping me only on the things you can't" (13 Dec, P34 step 0).
20. **Josh is new to Fusion: talk about the guitar and his screen, not our names for things.** Name each thing by what it is on the guitar and where it is on his screen (the list on the left, the strip along the bottom), never by our internal names (`LAYOUT_outline`, "the s04 layout group", "timeline item 5"). For anything he must do in Fusion, say which button, where it is, and what he'll see when it works. Before asking him to shape something, show what it will become after the steps that follow.
    *Why:* "you are working with somebody who does not know how to use fusion … I can't even figure out how to get a 360 degree view … I don't really know what the timeline is" (14 Dec, the first tour).

## Plans and long jobs

21. **Keep Josh's real-world dates in front of every plan.** Meetings, deadlines and hand-offs set what "done" means this week. Restate the next one at the top of any plan, and check each plan reaches it; when he sets one, write it in `<project>/STATUS.md`. In git, write "the shop", never its name.
    *Why (15 Dec):* "You seem to be forgetting that tomorrow is when I'm meeting with [the shop] … I was hoping to have the curves done and the pockets done today." A plan had dropped the next day's meeting.
22. **Ask what a deliverable is for, and who gets it, before building it.** Then make the plainest thing that serves it: files to hand a friend need a README, not slides.
    *Why (15 Dec):* a presentation deck was built for the shop meeting before Josh said "I don't want to worry about the deck … This is a buddy who I'm going to hand some files to and he'll tell me how far off I am" (D-127).
23. **On long jobs, check in at each milestone:** a stage built, a check passed or failed, before a save. Numbers and a picture, then carry on unless he redirects (`playbooks/fusion/working-loop.md`, "Long jobs").
    *Why (15 Dec):* "Please check in with me along the way … once you're done, I want you to check for that same sort of waviness".
24. **Estimate usage honestly, and high.** Before a long job, say what it will likely cost of the weekly limit and what gets cut if it runs over; read the usage before and after, and report the real figure (P32 step 4).
    *Why:* past estimates ran low. On 15 Dec the overnight build left 4% of the weekly allowance at 22:40 with S12–S13 still to do.
