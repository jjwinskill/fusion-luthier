# F7: Round-over practice (Strat and others), and what carries to a carved top

Date: 14 Dec 2026. Procedure: P32 (learning loop). Decision it serves: D-119 (follow the trade, "do what Fender does for the Strat"); stages S9 (back edge) and S10 (top edge) in `playbooks/body/dome-crease-edges.md`.

Tags: [read] page fetched and read; [snippet] search-result text only; [book] Josh's library, page cited; [derived] our own geometry, not a source; [forum] one hobby or forum post is one data point.

## The question

What radius does the trade use for body round-overs, so Josh can pick `edge_r_back` and `edge_r_top`? Five parts: (1) Strat top and back; (2) Tele, Jazzmaster/Jaguar, carved bolt-ons; (3) carved tops; (4) tight horn tips; (5) how it is cut.

## Summary

1. **Strat: about 7/16" to 1/2" (11.1–12.7 mm), one radius all round, tightening to 1/8" (3.2 mm) at the neck heel.** No Fender drawing or spec was found. The best sources are two suppliers (StewMac sells the bit "for Strat" at 7/16" and says the radius tightens to 1/8" round the heel; Warmoth lists 1/2" on every Strat body page). Both are trade sources, but neither is Fender. Grade: B (supplier, consistent, no primary).
2. **Top and back are not given separately** by any source for the Strat. Every source gives one figure. Treat them as equal; that is an absence of evidence, not a finding.
3. **Vintage versus modern:** no measured comparison found. One forum remark says Charvel "Strat" bodies use a sharper 3/8" bit than Fender's 1/2" [forum]. Fender's own "Road Worn", Classic and Deluxe body pages give no radius.
4. **Tele:** 1/8" (3.2 mm) on Blackguards to 1/4" (6.4 mm) on modern bodies [forum, one poster]; StewMac sells 3/16" "for Tele". **Les Paul back: 1/8"** (StewMac bit label). Jazzmaster/Jaguar, PRS, Silver Sky, Parker Fly: not found.
5. **Carved-top rule of thumb:** none published. Our own geometry says the same radius looks smaller as the top slopes toward the edge (F7-7).
6. **Horn tips:** no published Strat plan radius. Bearing-guided round-over bits are the standard tool; a radius at or below the tip's plan radius works, a larger one pinches (F7-8, derived).
7. **Cut:** every book and supplier source says a bearing-guided round-over bit in a hand or table router, two passes, then hand work near the neck and in tight spots. Fender's factory method was not found.

## Findings

| ID | Finding | Source and grade |
|---|---|---|
| F7-1 | StewMac's Amana bit list: 7/16" radius "for Strat body", 3/16" "for Tele body", 1/8" "back of a Gibson Les Paul", 1" for roughing in a neck. The same page says the 1/8" bit is also needed round the neck heel of Strat and Tele bodies, "where the radius tightens". | [read] StewMac, Amana Tool Round-Over Router Bits (already ref 38 in C3, was [snippet]; now upgraded to [read]). Supplier. |
| F7-2 | Warmoth Strat replacement body pages list 1-3/4" thickness and 1/2" edge radius; none list a separate top and back figure. A second-hand forum report says Warmoth quoted 1/2" against 7/16" for a standard Strat. | [snippet] Warmoth product pages (site blocks fetch, 403); [forum] second-hand. Supplier, single figure. |
| F7-3 | A professional builder on a luthiers' forum gives the body round-over as 7/16". Another poster says his Fender Strat plans call for 1/2" except 1/8" under the neck pocket. A third thread says a Strat is 1/2" and cites StewMac at 7/16". | [read] luthiersforum thread (poster status "Professional" as shown on the page); [read] unofficial Warmoth threads. Forum, three agreeing posts. |
| F7-4 | Radii on Warmoth bodies were a custom option in 1990s catalogues; the values were in an unreadable image. Another poster thinks Warmoth is 3/8". | [read] unofficial Warmoth forum. Forum, unverified; shows the trade has used smaller options. |
| F7-5 | Tele edge radius 1/8" (Blackguard) to 1/4" (modern). | [read] unofficial Warmoth forum, one Senior Member. One data point. Same as C3 ref 39. |
| F7-6 | Books: Koch says use a round-over bit with end-mounted bearing, in two passes (the first not full depth), also on a router table; a pickguard limits the radius to 6 mm (1/4"); with plate or ferrule neck fixing, the radius must end before the neck area and the back there stays flat; the remaining sections are rounded by hand and the radius runs out to a sharp edge at marked points. Waring and Raymond say to round all edges with a quarter-round bit (p. 28, with tape over the sides where the bearing rides). Koch's own one-off build used a 57 mm elliptical round-over bit on wing pieces before glue-up. | [book] Koch, *Building Electric Guitars*, p. 115 (and the build chapter); Waring and Raymond, *Make Your Own Electric Guitar*, p. 28. Books, hobby-builder level. |
| F7-7 | Carved top, derived: for a flat top meeting a vertical side, a fillet of radius r consumes r of the top and r of the side. If the top falls toward the edge at slope angle a, the deflection between top and side is 90° minus a, so the tangent length is r times tan((90° minus a)/2). At a = 20° the fillet takes 0.70 r of the top and 0.70 r of the side, at 30° it takes 0.58 r. To get the same visible width as a flat-body radius you need r divided by that factor: about 1.4 times at 20°, 1.7 times at 30°. | [derived]. No source states a rule. |
| F7-8 | Horn tips, derived: a round-over of radius r insets the top's flat boundary by r. At an outside corner of plan radius p, if r is larger than p, the inset boundary has no corner radius left and the rounded surface pinches into a ridge (CAD fillets also tend to fail there). At r equal to or just below p it works. With p = 6.5 mm: 6.35 mm (1/4") is fine, 9.5 mm (3/8") and 12.7 mm (1/2") pinch. Inside corners: a bearing-guided bit needs the bearing radius to fit; a small-pilot round-over exists for tight inside corners [snippet, Whiteside via a retailer page]. | [derived] plus [snippet]. |
| F7-9 | Practice at the neck heel (Strat and Tele) is to taper to 1/8" where the plate and neck sit, i.e. makers already use a smaller radius at tight or functional spots. | F7-1, F7-3. |
| F7-10 | Not found: any Fender drawing, spec or Custom Shop statement of body round-over; USACG or Allparts figures (searched, none in snippets); a Strat horn-tip plan radius; Jazzmaster/Jaguar, PRS CE, Silver Sky or Parker Fly edge radii; how Fender's factory cuts it (a forum post in D1 says by hand after CNC [D1·28], unchanged). | Searched 14 Dec 2026. |

## Sharp-horn makers (added 14 Dec 2026, for D-119)

Asked: what do makers of sharp-horned guitars do at the horn tips? About 13 fetches and 8 searches (the search tool ignores quotes and OR). **Result: almost nothing numeric is published for any of them.** No maker spec, routing template or body-maker page gives a tip round-over or a tip plan radius. What follows is what exists, graded.

| ID | Finding | Source and grade |
|---|---|---|
| F7-11 | Warmoth Soloist (Jackson-style pointed body): standard edge radius 3/16" (4.8 mm), smaller than the Strat's 1/2" at Warmoth. A member adds that sharper radii were offered as a super-custom option, and that bigger radii cost extra. | [read] unofficial Warmoth forum, "a couple of soloist questions" and "body edge roundover" threads. Forum, one data point each; Warmoth itself blocks fetch. |
| F7-12 | Charvel and Ibanez RG bodies are described as using smaller radii than a Strat ("pointy" look); one poster cites Charvel "Strat" bodies at 3/8" vs Fender 1/2" (F7 summary item 3). No measurement. | [snippet] and [forum]. Weak. |
| F7-13 | Strandberg: maker's pages say CNC milling then sanding by people ("by hand where feel is required"), stages: wood selection, CNC milling, sanding, finishing. Boden outline is "somewhat resembling a Strat" with a compact body; the N2 and N2.6 tops are described as curved or sculpted. No edge radius, tip radius or tip treatment published. Note the Boden is not a sharp-horned shape, so it is a weak model for our tips. | [read] maker pages and Guitar World interview; [snippet] retailer text. Maker, but silent on the question. |
| F7-14 | Gibson Explorer, Flying V, Ibanez Iceman and Xiphos, ESP/LTD, Mayones, Kiesel, Aristides, Parker Fly: no edge radius or tip treatment found in snippets, product pages or forums. | Searched; not found. |
| F7-15 | How tight spots are made, general: Premier Guitar's CNC series uses a 1/2" round-over bit for edges, says CNC blend areas are laborious to draw and often faster by hand, and names the bladder sander for "detailing body horn areas." Forum builders (3/8" and 1/2" bits; bandsaw, spindle-sand, then router-table round-over) never mention horns. Neither book in `library/` says anything on horn-tip edges (grep: horn, point, sharp; only a Koch gluing note about a caul for a pointed horn at the neck pocket, page not recorded). | [read] Premier Guitar, "So You Want to Build a Guitar" pt 8; [read] luthiers' forum; [book] grep. Trade writing, general. |
| F7-16 | Observation from photos: not done. This pass could not view product photos, so nothing is claimed about how the edge runs out at real tips. | Gap. |

### Answers to the five questions

1. **Tip round-over:** not found for any named maker. Only body-wide figure: Soloist 3/16" (F7-11).
2. **Tip plan radius:** not found.
3. **Body-wide radius vs Strat:** sharp-horn Jackson-type bodies are reported smaller (3/16" Soloist vs 7/16–1/2" Strat), by forum only (F7-11, F7-12). Elliptical or soft edge: not found.
4. **Production method:** CNC then hand sanding at Strandberg (F7-13); small builders use a bearing round-over bit and finish tight spots by hand sanding (F7-15). Ball-nose versus bearing bit at tips: not found.
5. **Carved top meeting a sharp tip:** not found; our F7-7 and F7-8 geometry remains the only guidance.

### What this suggests for our 6.5 mm tips (derived, not sourced)

- The one published figure for a pointed-horn body (3/16", 4.8 mm) sits under our 6.5 mm plan radius, so it can run to the tip without pinching (F7-8). Take 4.8 mm as a body-wide candidate for the horns and let it blend up to the Strat-like larger radius along the straights over a long run, about 5 times the difference.
- Keep a constant radius at the tip (rounds it off in plan) rather than tapering to nearly sharp; this is our choice, no maker was found doing either.
- Cut with a ball or round-over tool of 4.8 mm or less at the tips; hand-blend the transition (F7-15).

## Comparison with what we hold

- Our parameters: `edge_r_top` 2.5–5 mm, `edge_r_back` 4–6 mm (estimates). The Strat figure (11–12.7 mm) is two to four times larger; the Tele (3.2–6.4 mm) and Les Paul back (3.2 mm) match our range.
- Fly: Parker's edge is a rolled, no-lip edge [OPEN-15]; no figures published, as before.
- Our top meets the side at a slope (edge heights 25–40 mm), so a Strat-sized fillet would take 8–9 mm of side wall at 1/2" on a 25 mm edge, leaving a thin lip. A 12.7 mm fillet on a 44 mm flat Strat edge leaves 31 mm of wall; on ours it leaves 12–27 mm.

## Proposed playbook text (not applied)

> **The round-over (S9, S10).** The trade's number for a flat body is 7/16–1/2" (11–12.7 mm) on a Strat, 1/8–1/4" (3.2–6.4 mm) on a Tele, 1/8" on a Les Paul back [F7-1, F7-2, F7-5]; the radius tightens to 1/8" at the neck heel [F7-1, F7-3]. On a carved top the same radius looks smaller by tan((90° − slope)/2), about 0.7 at 20° [F7-7]. Round-over bits are bearing-guided and the radius must be at or under the plan radius of the tightest outside corner [F7-8]. Show Josh 3.2, 4.8, 6.35 and 9.5 mm side by side on the top edge at the lower bout and at a horn tip.

## Proposed parameter changes (not applied)

- `edge_r_back`: 4–6 mm, keep the default at 6.35 mm (1/4" bit, matches D-106), allow up to 9.5 mm away from the tips only if Josh wants a Strat feel; taper to 3.2 mm at the neck-screw area, as in practice [F7-6, F7-9].
- `edge_r_top`: widen from 2.5–5 mm to 3.2–8 mm; default 6.35 mm along the straights, falling to 3.2–4.8 mm at the horn tips and the neck pocket. Judge at 1:1.
- Flex limits: `flex_max` for `edge_r_top` 6 to 9.5 if the range is widened.

## Open questions

1. Does Josh want a Strat-sized look (about 11 mm) or a tighter, Tele-like one? The tips cap the radius near 6.35 mm unless the tips taper.
2. Who cuts it: CNC with a ball, or Josh with a bearing bit afterwards? The shop answer (P19) decides whether the taper at the tips must be in the model.
3. Measure a real Strat body (a friend's or a shop's) with a radius gauge to replace supplier figures with a primary measurement.

## Sources

1. StewMac, Amana Tool Round-Over Router Bits. https://www.stewmac.com/luthier-tools-and-supplies/types-of-tools/routers-and-bits/bits/amana-tool-round-over-router-bits/ [read]
2. Warmoth, Strat replacement body listing. https://warmoth.com/ps-16883-stratr-replacement-body [snippet; fetch 403]
3. Luthiers' forum, body edge radius thread. https://luthiersforum.com/forum/viewtopic.php?p=659873 [read]
4. Unofficial Warmoth forum: Valley Arts body edge radius (https://unofficialwarmoth.com/threads/valley-arts-body-edge-radius.19329/), large-diameter round-overs (https://unofficialwarmoth.com/threads/large-diameter-roundovers.23372), Tele edge radius (https://www.unofficialwarmoth.com/threads/edge-radius-on-contoured-tele-bodies.36200/page-2) [read]
5. Koch, *Building Electric Guitars*, p. 115 and build chapter [book]
6. Waring and Raymond, *Make Your Own Electric Guitar*, p. 28 [book]
7. Hiscock, *Make Your Own Electric Guitar*, and Erlewine/MacRostie, *Guitar Finishing*: searched, nothing on the radius; Erlewine says buff lightly on a Strat's large round-overs (finishing, p. not recorded) [book]
8. D1-production-practice.md ref 28 (forum: Fender hand-works CNC edges) [snippet, unchanged]
9. Unofficial Warmoth forum: "a couple of soloist questions" (https://unofficialwarmoth.com/threads/a-couple-of-soloist-questions%E2%80%A6.34586/), "body edge roundover" (https://unofficialwarmoth.com/threads/body-edge-roundover.5599) [read]
10. Premier Guitar, So You Want to Build a Guitar pt 8. https://www.premierguitar.com/articles/so-you-want-to-build-a-guitar-pt-8-1 [read]
11. Strandberg, overseas manufacturing page (https://strandbergguitars.com/en-AT/magazine/-strandberg-overseas-manufacturing) and Guitar World, Boden design interview (https://guitarworld.com/features/ola-strandberg-boden-essential-design) [read]
12. Luthiers' forum, roundover bits thread. https://www.luthiersforum.com/forum/viewtopic.php?p=302752 [read]
