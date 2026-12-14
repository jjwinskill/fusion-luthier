# Settled decisions

Every decision Josh has settled, one line each. Values live in `<project>/design/parameters.md`; this file holds the choice and Josh's words. Pending calls are in `OPEN.md`, and history (including every superseded decision) is in `log/`.

**Rules for this file** (procedure P33, `playbooks/decisions.md`):
- A decision here holds until Josh changes it. A playbook step that conflicts with one raises a check in `OPEN.md` and works to the decision meanwhile.
- When Josh changes his mind, add a new line with the next free ID, name the old ID under "Supersedes", and move the old line, word for word, into the month's log entry. Never reuse an ID.
- Quote Josh where he said it; otherwise name the file the decision came from. "TODO" is the old run journal (`archive/README.md`); "brief" is his build brief of 10 Dec 2026 (same place).

IDs are grouped by topic, with gaps left for additions.

## Project and way of working

| ID | Date | Decision | Josh's words or source | Supersedes |
|---|---|---|---|---|
| D-001 | 2026-10-25 | The design is the "Slouch-based offset fly": a Parker Fly-derived body with an offset waist and two P-90s, the winner of the creative-iteration run (Gate 2, option 1). | Goal: "that I took the fly and made it my own" (run report) | — |
| D-002 | 2026-12-10 | The goal is a file package a commercial 3-axis wood CNC (computer numerical control) shop can cut. The CNC routes the pockets, including the control cavity. | Brief | — |
| D-003 | 2026-12-11 | No test cuts, MDF (medium-density fibreboard) or practice blanks. The first cut is the real alder body: about one shop day, and a blank costs about $100. | Dismissed the MDF test cut 11 Dec (memory "no test cuts") | Brief: "a flat version first ... for an MDF test cut" |
| D-004 | 2026-12-12 | Model in Autodesk Fusion on the free Personal licence, driven by Claude through Fusion's local MCP (Model Context Protocol) server. | TODO 12 Dec late, after draft 11: "I'm starting to think we should really be doing this in cad" | Code-first build123d (12 Dec, same day); the editor and height-map carve drafts 1–11 |
| D-005 | 2026-12-12 | Free software only: no paid software or extensions, and no hired modeller. Parts and wood are Josh's call. | "This is for a personal project" (TODO 12 Dec) | — |
| D-006 | 2026-12-12 | Build the body the way professionals build carved bodies in CAD (computer-aided design). Don't port the code-era carve drafts into Fusion. | "the way other guitar bodies are built, following best practices" | Fusion Form fitted to draft 11 (12 Dec) |
| D-007 | 2026-12-12 | Josh sculpts the dome in Fusion's Form workspace. Claude scripts the numeric work, runs the checks and coaches. | TODO 12 Dec, proposed build; Josh: "go with this plan" | — |
| D-008 | 2026-12-12 | Save, close or export the Fusion design, or send anything to the shop, only when Josh says so. | Server guidance "should not be saved unless expressly instructed" [A0]; writing-round brief 13 Dec | — |
| D-009 | 2026-12-13 | Professional and industry practice outranks our own draft-phase lessons. One hobby build report is one data point. | "are we over-indexing on one guy's build report?" (memory "source weight") | Strater-led cutting numbers in the v1 playbook |
| D-010 | 2026-12-13 | Raise build decisions at the stage they belong to. Log early ones in `OPEN.md` with a "deferred until". | "We're not there yet." | — |
| D-011 | 2026-12-12 | Write each decision and research result to a project file in the same turn it happens. | "compaction ... is really concerning" (memory "decisions in files") | — |
| D-012 | 2026-12-12 | Before calling a shape fixed or showing Josh a shape comparison, get a fresh, no-context review on a neutral A/B pack (P16). | "having an agent identify specifics in a design is likely better than me describing it" | — |
| D-013 | 2026-12-12 | Reference models (the Fly scan) may be used privately for comparison, never reproduced. Don't re-check or discuss their licences. | "Please do not waste resources checking licenses" [E1 T23] | — |
| D-014 | 2026-12-12 | Treat the shop's own software, code and files as confidential: copy nothing from them into this project beyond the shop facts. | Memory "offset-fly direction" | — |
| D-015 | 2026-12-13 | Free public research downloads are fine, with no sign-ins or purchases. Each goes in its own folder under `research/downloads/`, and nothing in them is ever run. | "downloads are fine" | — |
| D-016 | 2026-12-13 | The project lives in this self-contained repo. The sandbox run is the archive (`archive/README.md`). | TODO 13 Dec | Playbooks and research in `ci-sandbox/guitar-offset-fly/playbooks/` |
| D-017 | 2026-12-13 | What the playbooks are for: one cohesive way to model the guitar, get to the cut, then build and finish it by hand (his first guitar from scratch). Shop CNC specifics stay light. Every research finding is integrated, and a learning loop (P32) covers anything new. | TODO 13 Dec, "what the playbooks are for" | The round-1 grill |
| D-018 | 2026-12-13 | Fusion work restarts as a rebuild in a new, saved document, from the outline, in timeline order (parameters first). The old "Untitled" design stays as a reference until the new one matches. | Writing-round brief 13 Dec; v1 playbook Part 3; Josh's go-ahead 13 Dec | 12 Dec plan step 1, "clear the draft 11 carve" |
| D-019 | 2026-12-13 | Fusion names: the project (`fusion_project`) is "fusion-luthier", shared by future guitars; the rebuild design (`fusion_doc`) is "offset-fly"; the 12 Dec model is kept read-only as "ref - prev project import - read-only" in Admin Project (Josh saved it himself, in place of the proposed "offset-fly ref 2026-12-12"). Version descriptions take the form `M<nn> <stage>: <one line>`; if test T5 finds no Create version on Personal, the `M<nn>` checkpoints live in our snapshots and log only. | "Use those names" | OPEN-20 |
| D-102 | 2026-12-13 | Each Fusion checkpoint gets an annotated git tag with its name (`M01`, `M02`…) on the commit that holds that version's scripts, snapshot and log, pushed with the commit. `.f3d`, STEP and STL files stay out of git. | "Yes, tag them" | OPEN-21 |
| D-103 | 2026-12-13 | Technical test settings that change nothing on the guitar (the flex ranges, script and check options) are Claude's to set, from the design file. Josh hears about them only when a test finds a problem. Every call that changes the guitar stays his. Flex ranges start at E3's list in `design/parameters.md`. | "Yes, you handle it" | OPEN-22 (Josh to confirm the flex ranges) |

## Shop and parts

| ID | Date | Decision | Josh's words or source | Supersedes |
|---|---|---|---|---|
| D-020 | 2026-12-12 | The shop works from DXF (drawing exchange format) files, plus STEP for the carve, and its own CAM (computer-aided manufacturing) makes the toolpaths. We write no toolpaths or G-code. The shop runs SCM's Maestro and Xilog Plus on a 3-axis machine. | The shop: "Maestro can apply the CAM to the dxf"; Josh: the machine is 3-axis | — |
| D-021 | 2026-12-13 | Plan for a commercial 3-axis shop with an assortment of bits, the shop or another. Hold-down, tooling and CAM are the shop's business: we send a clean file package and a short question list. | TODO 13 Dec | Deep CNC specifics for the shop |
| D-022 | 2026-12-13 | Parts gate: model from the makers' drawings, tag every hardware value `drawing`, `estimate` or `measured`, and measure the parts that set irreversible cuts before the cut files go to the shop. If a part can't arrive in time, cut on the safe side. | "I have no hardware at all yet." | — |

## Outline and body

| ID | Date | Decision | Josh's words or source | Supersedes |
|---|---|---|---|---|
| D-030 | 2026-12-12 | The outline is `og_revisited_2_final` (11 Dec, bass-horn tip echoing the treble horn's) with bass-horn option C: armpit point 10 mm out and 8 mm down, horn top 10 mm out. File: `<project>/design/outline/design.json`. | "I'll go with C if the carve means we can contour the beefier arm back in." | Horn D ("now it's too chunky"); the 11 Dec acceptance of the weaker horn |
| D-031 | 2026-12-11 | Trace and check the outline against the gold Fly photo, never the EGIL 3D model. | The model's outline is "quite a bit different" (memory) | — |
| D-032 | 2026-12-11 | The neck is square to the body, with 1° of pitch. | TODO "Done" | — |
| D-033 | 2026-12-12 | The 1° pitch is cut on the neck's heel; the pocket floor is flat. | TODO "Decisions" | `hardware.py`'s tilted pocket floor (`angle_deg`) |
| D-034 | 2026-12-11 | Neck joint: a NiteFly heel, so the floor under the neck ends in an arc at about fret 16.6. NiteFly arc screws: the rear pair straight across, the front pair following the arc. It needs an undrilled neck. | "neither square nor diamond" | Strat-style rectangular pocket |
| D-035 | 2026-12-12 | Body wood: two-piece alder, from 8/4 stock about 1¾" (44.5 mm) thick. The model's finished thickness is `t_blank`. | TODO "Decisions" (see OPEN-10: Josh floated maple) | The brief's 45.3 mm design thickness |
| D-036 | 2026-12-12 | A carved top, Fly-like. The deep carve in the bass-side (left) armpit matters most; the rest of the body curves and looks cohesive. No raised lip along the lower treble edge. | "close to what PRS does, but plus ... the armpit curve out"; "We won't need to do the lip that appears on the right side" | The flat slab |
| D-037 | 2026-12-12 | Keep Josh honest about how much wood comes off: the Fly had carbon fibre and ours won't. Flag thin spots plainly. | "please keep me honest" | — |
| D-038 | 2026-12-12 | Horns needn't be as aggressive as the Fly's: keep today's bass-horn strength. Each horn is low and sloped, following the body's carve, never a symmetric mound. | "neither of the horns should have symmetrical carves, they should follow the carves of the rest of the body" | — |
| D-039 | 2026-12-12 | The top is a smooth surface we design. References give ideas and numbers; nothing is transcribed from a scan. No pads or walls round the pickups. | "I wanted you to follow the idea, not transcribe it"; "I can't abide the weird walls" | Drafts 7–10 (the Fly scan carried across) |
| D-040 | 2026-12-12 | The bass crease follows our bass arm's underside, at the angle it enters the body, then curves and runs straight down the waist before fading: line, arc, line. Not the Fly's path. | "it needs to follow the angle of the bass arm as it enters the guitar body"; "it needs to curve into a straight line" | The Fly's 32° path (drafts 7–10) |
| D-041 | 2026-12-12 | The treble horn falls gradually and continuously from the body along the horn, with no stepped transition. | "it's too sharp a transition" | — |
| D-042 | 2026-12-12 | The back stays flat under the control cavity and the spring cavity, so both covers are flat. | TODO 12 Dec | — |
| D-043 | 2026-10-26 | Weight target: 6.5 lb (2.95 kg) at 0.45 g/cm³ for the whole guitar, body plus neck and hardware. | Run brief: "raised from 6 at the person's choice"; whole-guitar reading [C3-W] (see OPEN-11) | 6 lb |
| D-044 | 2026-12-13 | The Fusion outline may differ from the editor's drawing (`body-profile.dxf`) by up to `outline_tol`. Accepted fit: 43 named points (the 17 from the editor, the floor apex, and `fit_1`–`fit_25` added on the drawing), 0.82 mm worst, 0.13 mm average. | "Accept 0.8 mm" (13 Dec), after seeing the overlay | E1's proposed 0.5 mm |

## Hardware and electronics

| ID | Date | Decision | Josh's words or source | Supersedes |
|---|---|---|---|---|
| D-050 | 2026-12-12 | Bridge: Gotoh 510TS-FE1 two-point vibrato with the 37 mm steel block. The body needs about 40 mm at the bridge. | TODO "Decisions" | The Jazzmaster vibrato with a Mastery M1 [H2]; the 42 mm block |
| D-051 | 2026-12-12 | Pickups: two P-90 soapbars, brand open. Routes follow the standard Gibson soapbar size; Josh drills the mounting-screw pilots when the pickups arrive. | "not married to the Lollars"; "if there's a more standard p90 measurement we can adopt it" | Lollar P-90s (brief) |
| D-052 | 2026-12-10 | Pots: CTS 500 kΩ audio taper with long bushings. Tone capacitor 0.022 µF. | Brief | — |
| D-053 | 2026-12-12 | Controls: volume, tone and a 3-way selector on the treble side. Volume and tone sit in a line parallel to the strings, with the toggle beside the gap. Every rim is at least 30 mm from the edge, and the cluster stays well clear of the high E string. | "I want it to look straight up and down"; "0 degrees" means lined up with the strings | Row C layout; the 10° layout |
| D-054 | 2026-12-12 | The Jazzmaster rhythm circuit is dropped for now. | "the lead volume is way too close to the strings. Let's get rid of the rhythm circuit for now" | The brief's Jazzmaster-style layout |
| D-055 | 2026-12-13 | The selector is a 3-way mini toggle (on-on-on). | Writing-round brief 13 Dec lists it settled; TODO 12 Dec still had it open (OPEN, check C-1) | The brief's Les Paul-style Switchcraft toggle |
| D-056 | 2026-12-12 | Jack: a side jack on the lower treble edge, facing out and down at 45°. Its bore into the cavity is drilled by hand. (Jack type: OPEN-08.) | "I'd like to go with a side jack" | The brief's top-mounted #11; the endpin option |
| D-057 | 2026-12-10 | Strap locks: Schaller S-Lock. | Brief | — |
| D-058 | 2026-12-10 | The rear cavity cover is cut on the CNC. (Material: OPEN-06.) | Brief | — |
| D-059 | 2026-12-10 | Josh drills the wire channels by hand. | Brief: "I'll drill the wiring channels by hand" | — |
| D-100 | 2026-12-13 | **Selector: keep the mini toggle (D-055), but route for both.** The hole is the mini's (`toggle_hole_d`); the relief (`toggle_relief_d`) and cavity also fit the Switchcraft short straight 3-way (12120X), with the lever throwing across the strings. If the mini pops or feels flimsy in the bare-wood mock-up, drill out to `toggle_alt_hole_d` and fit the Switchcraft before the finish. Settles check C-1. | "C: route for both" | Check C-1's options A (mini only) and B (Switchcraft only) |
| D-101 | 2026-12-13 | The wood left under the toggle (`lid_toggle`) follows standard practice: as thick as the measured switch allows with its nut fully engaged, set from the part in hand (P17), never below `lid_min`; no thinner target. No maker publishes a fixed figure; Koch routes "deep enough to allow screwing the mounting nut onto the thread" [Koch p.177]. | "whatever is industry standard" (asked: thickest the switch allows, or keep the 3.2 mm target) | `lid_toggle`'s 3.2 mm target [C2-Ho3] |

## Neck

| ID | Date | Decision | Josh's words or source | Supersedes |
|---|---|---|---|---|
| D-060 | 2026-12-10 | Josh makes the neck himself: a custom neck built to fit this pocket, after the body. (Whether any of it is CNC-cut: OPEN-02.) | "I'm making the neck myself" | — |
| D-061 | 2026-12-10 | Scale 25.5" (647.7 mm), 22 frets, on a StewMac pre-slotted Fender-style fretboard. | Brief; run brief | — |
| D-062 | 2026-12-12 | Neck wood: quartersawn roasted maple. | TODO 12 Dec | Hard maple (brief) |
| D-063 | 2026-12-12 | Frets: jumbo stainless steel, installed by Josh. | TODO 12 Dec | — |
| D-064 | 2026-12-10 | A two-way truss rod, adjusted at the headstock. (Model: OPEN-05.) | Brief | — |
| D-065 | 2026-12-12 | Locking tuners. (Model and layout: OPEN-05.) | TODO 12 Dec | The brief's 6-in-a-row layout |
| D-066 | 2026-12-12 | A flat headstock of Josh's own design, never based on Parker or Fender shapes. | "must be original" (memory) | — |
| D-067 | 2026-12-10 | Four neck screws in recessed ferrules, no neck plate. | Brief | — |
| D-068 | 2026-12-13 | The learning loop (P32) runs on its own after a one-line heads-up. **Ask Josh first for any job expected to use more than 2% of the weekly plan limit** (check with the usage tool before and after, and report the actual cost). | Grill R1 Q1: "if it is a large scope item that I'm consulted first … more than 2% of a weekly ultra plan's worth of tokens" | — |
| D-069 | 2026-12-13 | Standing OK in this repo: commit at the end of each session, and push once a remote exists. The repo will be **public** on GitHub, as a portfolio piece. | Grill R1 Q2: "standing okay is a yes … I will want this to be a public repo … we'll also do a standing push as okay" | Global "commit only when asked", for this repo only |
| D-070 | 2026-12-13 | Every session ends by rewriting the project STATUS and adding a dated log entry. The repo is a resource for **this and future guitars**, built to expand. | Grill R1 Q3 | — |
| D-071 | 2026-12-13 | The horn-strength reference is the uncarved horn before option C. Minimums: alder 39, soft maple 30, hard maple 27 mm. **Goal: thin the horns to the minimum, so they look sleek.** | Grill R1 Q4: "figure out what our minimum is there so that we can keep the horns looking sleek" | Check C-9 |
| D-072 | 2026-12-13 | Rename the repo as a **Claude + Fusion resource for designing electric guitars**, with one tracked folder per guitar project, and a consumable artifact others can use without the projects. (Name and structure: OPEN-25.) | Grill R1 Q5 | OPEN-20's project names |
| D-073 | 2026-12-13 | For the shop: draft a concise email to the shop with the 4–5 most important questions, answerable in under 5 minutes. More questions can follow in person. | Grill R1 Q6 | — |
| D-074 | 2026-12-13 | Acceptance tests: (1) before the rebuild, a fresh session asked "what's next?" from the repo alone; (2) after the rebuild, a fresh session starts a new guitar project. A Telecaster is used to check accuracy; that test project is **never committed**. | Grill R1 Q7 | — |
| D-075 | 2026-12-13 | Parts: choose readily available parts with a history of staying in stock, not custom ones. Flag any needed part that tends to go out of stock, so Josh can buy it early. Cash is tight, and a finishing set-up will be costly. | Grill R1 Q8 | — |
| D-076 | 2026-12-13 | The old sandbox (`ci-sandbox/guitar-offset-fly`) is frozen read-only history; all new work happens in this repo. | Grill R1 Q9 | — |
| D-077 | 2026-12-13 | Later-stage decisions stay parked until their stage: OPEN-01, 02, 04, 17, 22 and 24. | Grill R1 Q10 | — |
| D-078 | 2026-12-13 | The repo is **fusion-luthier**: a shared core in `plugins/fusion-luthier/` (also an installable Claude Code plugin with a skill, playbooks, research, tools and the project template), one folder per guitar under `projects/`, and test projects in an untracked `projects/_scratch/`. It's public on GitHub under jjwinskill, after Josh checks the file list. Private items never go in: correspondence, contacts, books, downloads, third-party photos, and the shop's and its owner's names. The working-preferences file stays public, with nothing from Josh's other projects. | Grill R2 Q1–Q7 | OPEN-25 |
| D-079 | 2026-12-13 | Publish fusion-luthier as a public GitHub repo, jjwinskill/fusion-luthier, under the MIT licence. | "Publish under MIT" | OPEN-26 |
| D-080 | 2026-12-13 | Sourcing (P35) starts from the buyer's location. Josh buys in the United States; other users state theirs first. Non-domestic sellers are a last resort, used only with the buyer's OK. | Sourcing S1 | — |
| D-081 | 2026-12-13 | Proof, not memory: a part is chosen only on live vendor evidence, dated and recorded, then re-checked before buying and before cut files. A **site catalogue** records which sites can be checked automatically. Where a site blocks automated reads, use the browser pane, and Josh clears any human check himself. | Sourcing S2 | — |
| D-082 | 2026-12-13 | **Sourcing tiers.** Tier 1 meets everything: in stock at 2 or more independent domestic sellers, including a major one; ships within about 2 weeks; current; about 3 years or more with a good stock history. Tier 2 is in stock with a good stock history but misses one or two of those (a new product; a maker-direct or boutique-only store). Tier 3 is a single seller, or otherwise hard to get. Tier 4 is a one-off, such as an eBay listing. The design may depend on Tier 1–2; Tier 3–4 needs Josh's explicit OK. | Sourcing S3 | the strict 2-seller / 3-year proposal |
| D-083 | 2026-12-13 | Parts that set geometry name a qualified backup and what would change if we switched to it, wherever possible. A bespoke build may waive this, with Josh's OK. | Sourcing S4 | — |
| D-084 | 2026-12-13 | **Part classes.** *Fitted* parts (specific to this guitar's geometry: bridge, pickups, nut, tuners, truss rod, fretboard, neck hardware, jack, switch, pots) are sourced fully, before their routes. *Commodity* parts (strings, fret wire, screws, wire, solder, finishing supplies) need no sourcing beyond the spec. Parts that only matter later (tuners before the headstock is designed) get a feasibility check now and full sourcing at their stage. | Sourcing S5 | — |
| D-085 | 2026-12-13 | Claude never buys. At each order wave: a list by seller, with live prices and the total, and fragile stock flagged for early purchase. | Sourcing S6 | — |
| D-086 | 2026-12-13 | **Present options; cheapest isn't the default.** Show 2–3 qualified options with fit, tier, price and review reputation, especially where reviews differ. Josh chooses. | Sourcing S7 | the "prefer the cheaper" proposal |
| D-087 | 2026-12-13 | P35, "Source a part", is a shared core procedure; the buyer's settings live in each project's PROJECT.md. | Sourcing S8 | — |
| D-088 | 2026-12-13 | After the bridge, run P35 on every fitted part already chosen. | Sourcing S9 | — |
| D-089 | 2026-12-13 | Keep the top at the full `t_blank` (44 mm) over the bridge plate and block, as a flat bridge seat, so a 41–42 mm block keeps 2–3 mm of margin. | Bridge B2 | the carve at about 42.9 mm at the saddles |
| D-090 | 2026-12-13 | Accept about 1.35 mm from each E string to a standard bridge P-90's outer pole with a 54 mm bridge. Settle it when the pickups are sourced (F-spaced if available). | Bridge B3 | — |
| D-091 | 2026-12-13 | Hardware finish defaults to chrome, because it has the widest stock. The final choice waits for the finish decisions (OPEN-03) and the Fusion visualisation options (F3). | Bridge B4 | — |
| D-092 | 2026-12-13 | Buy the chosen bridge soon, once OPEN-27 is settled, after a fresh stock check (P35 step 9). Josh buys. | Bridge B5 | — |
| D-093 | 2026-12-13 | **Bridge: Wilkinson/Gotoh VS-100N** (two-point knife edge, 41 mm block), Tier 1 (StewMac and Amplified Parts in stock 13 Dec). Backup: Gotoh 510TS-FE1 with the 42 mm block; route the shared envelope [F2]. Chrome by default (D-091). | "we'll go with Wilkinson/Gotoh VS-100N Tremolo" | D-050 (Gotoh 510TS-FE1, 37 mm block) |
| D-094 | 2026-12-13 | **Pickups: StewMac Modern Soapbar P-90 pair**: neck #101578 (RWRP) and bridge #101577, $155.98, in stock, rated 4.9 from 55 reviews, Tier 2 (StewMac only). Standard 50 mm spacing, accepted (D-090). Backup: Seymour Duncan SP90-1 (Tier 2). Cover colour, black or cream, goes with the finish decisions (OPEN-03). | "StewMac pair" | OPEN-14's brand choice |
