# E5: From "body off the CNC" to a finished body and neck

Researcher E5, round E. Written 13 Dec 2026. Topic: inspecting and sanding the alder body carved on a CNC (computer numerical control) router, choosing and applying a finish a first-time builder can do at home without a spray booth, finishing the roasted maple neck, masking, fixing mistakes, safety, tools and costs.

Citations are [n], listed under Sources at the end, each tagged [read], [snippet] or [blocked]. Earlier rounds are cited as [D1 §n] and [C2 §n]. "My judgement" marks advice no source gives. Metric comes first, with the source's imperial units in brackets.

**Access notes.**
- WebFetch got HTTP 403 (forbidden) from fender.com, sweetwater.com and the PRS blog. PRS's sanding numbers come from D1, which read that page in the browser pane [D1 §1].
- reranch.com did not resolve (no DNS (domain name system) record) on 13 Dec 2026. A UK lacquer maker's FAQ says Reranch may have stopped trading [44]. Treat Reranch as gone, and use StewMac ColorTone, Mohawk or Behlen cans instead.
- The Behlen aerosol guitar-finishing PDF on shellac.net returned a 404. Mohawk's current data sheet for the same lacquer was read instead (Mohawk now makes the former Behlen product) [16][17].
- **The book "Guitar Finishing Step-by-Step" (Erlewine and MacRostie) was not read.** I read only StewMac's product page and two reviews [10][11][12]. No legitimate preview turned up. Pirate PDF links appeared in the search results and were ignored.
- No luthier-school finishing material was found in the budget. StewMac's free three-part aerosol course [3][4][5] is the closest thing to a course, and it was read in full (Part 1: the first 100,000 of 108,558 characters).

**Downloads** (each in its own folder under `downloads/E5/`, read as PDFs and never run):

| Folder | File | Source URL | Size |
|---|---|---|---|
| `gf-enduro-clear-poly-tds/` | TDS-2023-02-Enduro-Clear-Poly-General-Finishes.pdf | https://generalfinishes.com/sites/default/files/documents/files/2023-02/TDS-2023-02-Enduro-Clear-Poly-General-Finishes.pdf | 1,235,494 bytes |
| `gf-arm-r-seal-tds/` | TDS-2020-03-Arm-R-Seal-General-Finishes.pdf | https://ardec.ca/media/catalog/documents/TDS-2020-03-Arm-R-Seal-General-Finishes.pdf | 277,291 bytes |
| `mohawk-instrument-lacquer-tds/` | 104-1406_MHK_TDS.pdf | https://www.mohawk-finishing.com/mhk_cds/product_pds/104-1406_MHK_TDS.pdf | 115,415 bytes |
| `stewmac-wipe-on-poly-i6150/` | colortone-wipe-on-poly-finishing-set-instructions-i6150.pdf | https://www.stewmac.com/globalassets/video-and-ideas/online-resources/finishing/colortone-wipe-on-poly-finishing-set-instructions/colortone-wipe-on-poly-finishing-set-instructions | 2,382,735 bytes |

A fifth attempt (the Behlen PDF) returned an HTML page instead of a PDF and was deleted.

---

## 1. Summary

The findings that change the playbooks, most important first.

1. **Finish the body only after the neck fits and every hole is drilled.** StewMac strongly recommends assembling an instrument before finishing, so that drilling never chips the finish. Finish also builds up on the edge of the neck pocket and makes it smaller [13]. Our TODO already says to drill the neck-screw pilots through the body with the neck clamped in the pocket. So the build order is: body sanded, then the neck made and fitted, then every hole drilled and the hardware test-fitted in bare wood, then strip down and finish. That changes the build plan (playbook Part 3). If Josh wants to finish the body first, the neck gets fitted to the finished pocket, with holes started in reverse so the bit burnishes through the finish [13].
2. **For a first-timer with no spray booth, a wiped-on finish is the safest default. Aerosol nitrocellulose ("nitro") is the choice if Josh wants gloss, solid colour or a burst and has a safe outdoor space.**
   - Wipe-on oil-based polyurethane (StewMac ColorTone Wipe-On Poly, or General Finishes Arm-R-Seal) needs no spray equipment. It is a moderately tough satin-to-semi-gloss film, and it can be tinted with dye [6][19].
   - Tru-Oil is the easiest of all, but builds a thinner, softer film. It suits the neck best [20].
   - Aerosol nitro is the classic guitar finish, buffs to a high gloss, and is easy to repair. But it is extremely flammable (flash point −60 °C (−76 °F), the highest flammability rating, 4), needs 9–12 coats over several days, and must cure for 1–4 weeks before buffing [1][2][4][16].
   - Water-based lacquer and polyurethane are the low-fume, low-fire-risk choice, but they are made to be sprayed with an HVLP (high-volume, low-pressure) gun, and I found no guitar-grade water-based rattle can [7][8][18]. Shellac is best kept as a sealer or wash coat, not a topcoat [22][45].
3. **Sanding a top carved on a CNC (computer numerical control) router: production takes about an hour, and the job is to remove cusps, not to reshape.** PRS (Paul Reed Smith) sands each body for about 1 hour, from 80 → 150 → 220 → 280 grit, with the 80 kept for torn-out maple [D1 §1]. Ron Thorn (Thorn Custom Guitars) takes about 0.38 mm (0.015") off by hand [D1 §1]. StewMac starts at 150–180 grit for tool marks and goes to 80 only for deep spots, with caution [3]. Use a pencil guide coat so you stop when the cusps are gone [42], check every grit under raking light [3], and keep sanders flat, because rocking makes waves [3]. On alder, do the last grit by hand with the grain on a block: one professional builder warns that random-orbit swirl marks show up on alder after staining [27].
4. **Cure time sets the calendar: allow 3–5 weeks from first coat to assembly** (my reckoning from the figures below).
   - Aerosol nitro: at least 10–14 days before wet sanding and buffing (StewMac), with 2 weeks to a month recommended [1][2][4]; Mohawk says at least 1 week [16].
   - Tru-Oil: at least 12 hours between coats and 7 days before buffing [20].
   - Arm-R-Seal: 24 hours or more between coats, and 30 days to full cure [19].
   - Water-based Enduro Clear Poly: 2 hours between coats, 21 days to full cure [18].
5. **Masking and assembly details.** Mask C2's list: the pocket floor and walls, the cover rebates, the insert holes, the control holes and the jack spot face [C2 §2.6]. Press the Gotoh stud inserts in after finishing. First countersink each hole lightly, which trims any finish hanging over the edge and gives a chip a place to stop. Then press the insert in square with a drill press or clamp, not a hammer [39][C2 §2.5]. Level-sand the pocket floor back to bare wood before the neck goes on [38][29].
6. **Alder blotches under pigment stain, so seal before colouring.** Use a shellac wash coat or a vinyl sealer, then dye or tinted lacquer [40][3]. StewMac's own pages disagree about grain filler on alder. The schedule lists alder with the non-porous woods [1], while the aerosol course calls it in between and says filling "doesn't hurt" [3]. Under a gloss nitro finish, the sealer coats plus level sanding are normally enough, and under oil, skip the filler (my judgement).
7. **The roasted maple neck: oil and wax is a professional choice, and so is a thin satin film.** Music Man lists "gunstock oil and hand-rubbed special wax blend" on its roasted maple necks, including roasted maple fretboards [32]. Fender finishes roasted necks in satin urethane, with a gloss headstock face [31]. Warmoth reportedly recommends a hard finish [33] (snippets only for all three).
8. **Supply warning.** StewMac's aerosol lacquer costs US$24.99 a can. It ships by ground only, and only within the contiguous 48 US states [9]. ColorTone's water-clear "Modern" nitro was out of stock on 13 Dec 2026, and only the ambering "Classic" was available [9].

---

## 2. Findings by topic

### 2.1 Inspecting the body when it comes off the machine

**What professionals check.** PRS's sanders inspect each body for cracks and mineral streaks. A supervisor then checks the carve for dips and lumps [D1 §2.6, via D1·1]. Music Man has a final sanding station for "subtle machining marks" [D1 §2.1].

**What to check on ours** (my judgement, built from C2's parts list and the playbook's checks):
- the routes: depth and floor height against the depth table (playbook 1.12), and the corner radii;
- the neck pocket: width, length and depth, and the floor flat and square to the centreline. The pocket depth matters most, because C2's stack-up is tight [C2 §1];
- the two stud-insert holes: diameter against the measured insert, 24 mm deep, 56.0 mm apart [C2 §2.5];
- the hardware dummies, or better the real parts:
  - the P-90s in their routes;
  - the Gotoh through a full dive, with the block clear of the block pocket and slot;
  - the pots through their 10 mm holes from inside the cavity;
  - the toggle in its relief;
  - the cover plates on their rebates;
  - the jack in its bore;
- the wood left over the control cavity at each pot (callipers, at least 3.2 mm) [C2 §2.5];
- the thin edges of the tongue under the neck, where one hobby builder's finishing pass tore out the thin wood beside his neck joint [C1 §1];
- holding marks: tab stubs, frame stubs or pin holes in the waste.

**Fixing small machining faults.**
- **Tear-out and chips.** StewMac's repairers fill chips with thin super glue (CA, cyanoacrylate) mixed with sawdust from the same wood, added in stages and levelled once dry [15]. Super glue is brittle, so it's for cosmetic fills, not structural repairs [15]. For a bigger chunk, StewMac fitted a hand-cut patch of matching wood, glued in [15]. A sawdust fill shows under a clear finish, but disappears under solid colour (my judgement). Save alder dust from the first sanding for this.
- **Dents** where the fibres aren't broken: steam them out. Put a damp, lint-free towel over the dent, press only the tip of a hot iron on it for 5–7 seconds, and repeat about four times. Then let it dry and sand with 220 on a foam block [3]. Broken fibres need filler instead [3].
- **Tabs and steps.** A flush-trim router bit on a bearing, run against a template, removes tab stubs. Then clean up the marks it leaves [43]. Builders also trim to the line with spokeshaves [43]. A card scraper or a block takes down a step between machining passes (my judgement; no source found for scrapers on CNC steps).
- **Never** suggest test cuts or practice pieces for any of this (project rule).

### 2.2 Sanding a carved top

**Production numbers** [D1 §1–2]:
- PRS (Paul Reed Smith): about 1 hour of sanding per body, 8 bodies a day per sander, with air-powered dual-action sanders, and handheld drills for the knob contours. Grits go 80 → 150 → 220 → 280. The 80 is used only on maple tops with tool-path marks and tear-out.
- Thorn: hand sanding removes about 0.38 mm (0.015") before spraying. His 25.4 mm (1") ball leaves 0.10 mm (0.004") cusps.
- So the depth to sand is set by the cusps the shop leaves: 0.04 mm for PRS's big ball and wide stepover, about 0.10 mm for Thorn's. The playbook's depth table already says not to leave more than 0.3–0.4 mm of stock (playbook 1.12).

**Starting grit** (StewMac's aerosol course [3]):
- 220 for a good kit body;
- 150 or 180 for tool marks or deep sanding marks;
- 80 only for deep spots, and with caution;
- finish at 320. The goal is to remove scratches, not to make the wood glassy;
- use P-grade (European-graded) paper, for even grit.

**Matching the start grit to what the shop leaves** (my judgement, from the cusp figures above):
- ball-nose scallops you can feel but not catch a nail on: start at 150;
- scallops you can catch a nail on, or flat-cutter terraces: start at 120, and 100 only on the terraces;
- tear-out: fill it first (2.1), then sand.

**Technique** [3][6][27]:
- Sand in even passes, parallel to the grain, and never dwell in one spot. Do the whole top in one session [3].
- On the top and back, use a dual-action sander or a foam block. Keep a sander flat: rocking digs in and leaves waves [3].
- On edges and curves, fold the paper in half and sand by hand, following the contours [3].
- StewMac's wipe-on kit supplies a dense block for flats and a flexible block for curves [6].
- One professional builder (Jeffrey Earle Terwilliger, JET Guitars, writing in Premier Guitar) fits his random-orbit sander with a thicker, rounder pad for the recurve of a carved top [27]. He warns that a random-orbit palm sander leaves swirl marks on plain-grained woods such as alder, which show after staining. His answer is to finish by hand with the grain on a block [27].
- For the crease and the armpit scoop, wrap the paper round a dowel or tube a little smaller than the scoop radius (my judgement). The scoop radius is at least the shop's ball radius (playbook 1.7).

**A pencil guide coat tells you when to stop.**
- Cover the area with light pencil scribbles. The high points lose their marks first, and marks that survive sit in the low spots [42].
- Once the pencil is gone, check under a low, raking light for anything it missed [42].
- On a ball-nose top: when the pencil in the bottom of each scallop is gone, the cusps are gone. Stop there for that grit (my judgement, from [42] and the cusp figures).

**Raking light** [3]:
- Use a lamp at a low, glancing angle: a gooseneck lamp, a clamp light or a window.
- Scratches show as shadowed valleys. Go back for deep ones at the current grit before moving up.
- Trust your hand as well: a spot that feels smooth may only be a dark patch in the wood.

**The round-over and the dome-to-edge blend.**
- StewMac says to soften sharp edges slightly at the last grit. Softened edges take finish evenly and are less likely to sand through later [6].
- Erlewine's sealer advice: don't sand on the edges during finishing. Let the finish build up there, so you won't sand through later [1] (search excerpt of StewMac's sealer page).
- Edges, sides and the horns burn through quickest when wet sanding [5].
- If the round-over arrives uncut (an open question for the shop, playbook 1.12, question 3), shape it with a file and blocks. A router with a bearing bit needs a flat surface to ride on, and the dome may not give it one near the edge (my judgement).

**Raising the grain.**
- StewMac's wipe-on poly sheet [6]: after a complete sanding at 150, wipe the body with a damp cloth and let it dry. Sand the raised fibres off with 220. Raise the grain again, then sand with 320, and once more with 400.
- Use distilled water, so the wood doesn't spot [41].
- It matters most under water-based finishes and water-based dyes, which raise the grain themselves (my judgement, consistent with [41]).

**Cleaning before finish** [3]:
- Wipe with naphtha on a clean cloth, turning the cloth often. Naphtha also lifts oils and shows up missed scratches.
- Then use a tack cloth.
- From here on, handle the wood with clean hands or gloves [6].
- Keep oily tools away from the work area, because oil spoils adhesion [3].

**The last grit depends on the finish:**

| Finish | Last grit on bare wood | Source |
|---|---|---|
| Aerosol nitro (StewMac) | 220 (schedule and kit); 320 (course) | [1][2][3] |
| Mohawk instrument lacquer | not stated; scuff between coats at 320 | [16] |
| Water-based Enduro Clear Poly | "no finer than 220" | [18] |
| Arm-R-Seal | up to 220; finer is not recommended | [19] |
| ColorTone Wipe-On Poly | 400, after raising the grain twice | [6] |
| Tru-Oil | 120 → 180 → 280, then extra-fine steel wool | [20] |

### 2.3 Finish options for a first-timer at home without a spray booth

General background:
- **Two families.**
  - Evaporative finishes (nitro, shellac, most water-based lacquers) soften in their own solvent, so each new coat "burns in" to the last [37][26].
  - Reactive finishes (oil-based varnish and polyurethane, and catalysed factory finishes) cure by reaction. They are tougher and resist solvents, but each coat sits on top of the last [26][37].
- **What the factories use.**
  - Fender: polyurethane on American, Korean and Chinese guitars; polyester bodies with polyurethane necks on Mexican and Japanese ones; nitro on the American Vintage and American Original series [31] (snippet).
  - Gibson: nitro, with 3 to 7 coats depending on the acoustic line [34] (snippet).
  - Factory polyester and two-part polyurethane need spray booths and are not home finishes (my judgement).

#### 2.3.1 Oils and wipe-on finishes

What's in the can matters more than the name. Bob Flexner [21]:
- Many cans sold as "tung oil" or "tung oil finish" are really wiping varnish: varnish thinned about half with mineral spirits.
- Danish, antique and teak oils are oil-and-varnish blends.
- If the label lists "mineral spirits" or "petroleum distillate", it is a wiping varnish or a blend, because real linseed and tung oil are sold full strength.
- His test: put a puddle on glass and let it cure for a couple of days. Hard and smooth means wiping varnish. Soft and wrinkled means a blend.

| Option | Durability | Difficulty | Cure | Notes |
|---|---|---|---|---|
| **Pure tung oil** | low; some water resistance, no film [21] | tedious: sand after every coat, 5–7 coats for a smooth sheen [21] | 2–3 days between coats [21] | Little real protection on a guitar body. Not recommended. |
| **Danish oil / oil-varnish blends** | low; must stay thin, so offers little protection [21] | easy | overnight between coats [21] | Soft film. A "bare wood" look and feel. |
| **Tru-Oil** (Birchwood Casey gunstock finish) | moderate; builds a thin film, glossy unless rubbed back | easy, by fingertip [20] | at least 12 h between coats; up to 24 h to dry; 7 days before buffing [20] | 4–5 coats for "good overall protection" [20]. Popular on necks. Music Man's FAQ reportedly names it for their necks [32]. One builder measured about 0.18 mm (0.007") of build from 13 coats [38] (snippet). |
| **Wiping varnish / wipe-on polyurethane** (Arm-R-Seal, ColorTone Wipe-On Poly) | good: the toughest no-spray film | easy to moderate. Thin coats; level between coats | Arm-R-Seal: touch-dry 12+ h, recoat 24+ h, full cure 30 days [19]. ColorTone: 2–3 h between coats, 24 h after the last coat [6] | Arm-R-Seal: 3–4 coats, by rag; spraying isn't recommended (drips and runs); it ambers over time; dry film up to 0.13 mm (5 mils) [19]. ColorTone: 4–8 coats, by cotton pad or foam brush; tint the first 2–3 coats with stain at 1:16 [6]. |

- **Safety for all oils and wipe-ons.** Rags soaked in drying oils (linseed, tung, and products containing them, which includes Tru-Oil, Danish oil and oil-based wipe-ons) heat up as they cure and can catch fire on their own [21][24]. General Finishes says to put rags and brushes in a fireproof container [19]. Fire departments say to lay rags flat outdoors to dry, or keep them under water in a sealed metal can [24]. All of these products are flammable. Arm-R-Seal's VOC (volatile organic compound) content is under 577 g/L [19]. Ventilate the room and wear an organic-vapour respirator if the room is closed (my judgement).
- **Cost** (rough estimates, not checked against live prices): Tru-Oil about US$12–20 a bottle; Arm-R-Seal about US$30–40 a quart; ColorTone Wipe-On Poly set price not read. One bottle or quart does the whole guitar.
- **Look on alder** (my judgement unless tagged):
  - Oil-based wipe-ons and Tru-Oil warm alder to a light honey tan. They amber further with age (Arm-R-Seal "will amber over time" [19]).
  - Alder's grain is mild, so a clear oil finish looks plain. That is why alder bodies are traditionally painted solid or sunburst (my judgement).
  - For colour, tint the first coats of wipe-on poly with dye-based stain [6]. Don't use a pigment stain straight on alder: it blotches [40].
- **Grain filling.** StewMac's wipe-on kit includes filler but calls it optional. Without it, the finish can sink into the grain and look uneven [6]. On alder under a satin wipe-on, skip it (my judgement).
- **Witness lines.** Wipe-on poly doesn't burn in. If a level-sanding cuts through one coat into the one below, a faint outline shows [37]. Level gently, and finish with a full coat over everything.

#### 2.3.2 Aerosol nitrocellulose lacquer (StewMac ColorTone, Mohawk/Behlen; Reranch-type cans)

- **Products.**
  - StewMac ColorTone, US$24.99 a can [9]. "Classic" clear has a slight amber tint that warms with age, and melts into earlier coats. "Modern" clear is water-white, cures faster and contains anti-crazing agents, but was out of stock on 13 Dec 2026 [9]. Can count for a solid body: 1 sealer and 3–4 lacquer [9]. Another StewMac page says at least 1 sealer and 4–6 lacquer cans finish a complete guitar [1] (search excerpt). Buy 5–6, plus colour if any (my judgement).
  - Mohawk Stringed Instrument Lacquer (M113-1406, the former Behlen product) [16][17]. Seal with Mohawk E-Z Vinyl Sealer; Behlen calls vinyl sealer the only sealer to use under it [17].
  - Reranch: website gone; see access notes [44].
- **Durability.** Moderate. Nitro stays somewhat soft and is softened by solvents such as alcohol [25][26]. It is the easiest finish to repair, because new lacquer melts into old [25][26]. It yellows, thins and checks with age [25].
- **Difficulty.** Moderate to hard for a first-timer. The skills are thin, even coats without runs, level sanding without sand-through, and patience through the cure.
- **Safety.**
  - Mohawk's aerosol: flash point −60 °C (−76 °F); HMIS (Hazardous Materials Identification System) health 2, flammability 4 (the maximum); VOC about 700 g/L [16].
  - StewMac: work only in well-ventilated areas and wear a NIOSH-approved (US National Institute for Occupational Safety and Health) respirator [2]. The ColorTone cans carry a California Proposition 65 cancer and reproductive-harm warning [9].
  - StewMac's own booth uses explosion-proof fans and lights; Erlewine uses a 450 mm (18") exhaust fan with filters [3].
- **Cure.**
  - Mohawk: recoat in 1 hour, up to 3 coats a day, then dry overnight. Scuff with 320 as needed, and repeat to 9–12 coats. Wait at least 1 week after the last coat, then rub out [16].
  - StewMac: 10–14 days before wet sanding and buffing [1][2]. The course recommends at least 2 weeks and up to a month, and to keep curing until the lacquer smell has gone [4].
- **Coats.** 6–12 in total (sealer, colour and clear together), and beginners should spray 10–12 so they don't sand or buff through [1][2]. The course built 14 clear coats [4].
- **Film per can.** Mohawk's aerosol is only about 6 % solids by volume [16]. That's why a body takes several cans and many coats.
- **Look on alder.**
  - Classic clear gives a warm, slightly amber tone (my judgement).
  - Colour can be added as tinted lacquer (toner) over sealed wood, or as solid colour [4][9].
  - The vinyl sealer is what stops colour going on blotchy, so don't skip it [3].
  - Pore fill on alder is optional: StewMac calls it non-porous in one place [1] and recommends filling in another [3].
  - Darker colours show sanding faults more than white [4]. That matters on a carved top, where every dip catches the light (my judgement).
- **Checking.** Nitro shrinks as the last solvent leaves, which causes fine checking [25]. Thick builds and sudden temperature changes (a cold car, then a warm room) cause cracking [36]. One luthier puts the practical limit at about 0.10 mm (4 mils) [36] (snippet). Classic nitro checks more readily than Modern, which has anti-crazing agents [9].

#### 2.3.3 Water-based lacquer and polyurethane

- **Products.**
  - Target Coatings EM6000, sold by StewMac. Its sanding sealer is a polyester-urethane with an unlimited window for recoating. The clear gloss is an acrylic lacquer with about a 100-hour window in which new coats burn in. Full chemical cure takes 150 hours [8].
  - General Finishes Enduro Clear Poly, a water-based acrylic-urethane [18].
  - StewMac's waterbase schedule: 3–4 clear base coats 90 minutes apart, 1–3 colour coats, then 6–8 clear coats at 3–4 a day. Wait one week, then wet sand from 1200 and buff [7].
- **Application.**
  - Enduro is "recommended for spray application only", though brush, foam and roller settings are listed on the same sheet [18].
  - Target's sheet gives spray-gun settings only: 1.3 mm tip at 40–60 psi on a gravity gun [8].
  - I found no guitar-grade water-based aerosol. **So this route really means buying an HVLP (high-volume, low-pressure) spray gun.** That's outside a no-booth first build (my judgement).
- **Durability.** Good. Enduro is General Finishes' most durable single-part interior finish, pencil hardness F [18].
- **Difficulty.** Moderate. Water-based finish doesn't look wet while you spray it, so it's easy to put on too thick [7][8]. It raises the grain, so raise and sand it off first [41]. Target's products don't work over oils of any kind [8].
- **Safety.**
  - Much lower solvent content: Target 62 g/L actual VOC [8], Enduro under 233 g/L [18].
  - Still wear a NIOSH respirator when spraying [8].
  - Low fire risk compared with nitro (my judgement).
- **Cure.** Enduro: touch-dry 30 minutes, recoat 2 hours, full cure 21 days at 21 °C (70 °F) and 50 % RH (relative humidity). Rub out after the cure with wet-or-dry paper lubricated with GF Finishing Wax or mineral spirits, **not water** [18].
- **Film.** Enduro: 0.064–0.127 mm (2.5–5 mils) dry, over several coats [18].
- **Look on alder.** Water-clear, with no ambering. Alder stays pale and slightly cool or grey (my judgement). Over white, use a non-yellowing product: GF points white surfaces to its Enduro White Poly [18].

#### 2.3.4 Shellac

- **As a sealer: good.** Zinsser SealCoat is 100 % dewaxed shellac sold as a universal sanding sealer. Zinsser's UK sheet claims it works under all clear finishes, including solvent- and water-based polyurethane and lacquer [22] (snippet; test first). Zinsser's own plain shellac is not recommended under polyurethane, and its sheet points users to SealCoat for that job [22].
- **As a wash coat on alder: good.** Thinned shellac under colour is the standard cure for blotching [40].
- **As a topcoat: poor for an electric body.** It is thin, easily marked by water, alcohol and heat, and has little scratch resistance [45]. French polishing is a slow, skilled hand method (my judgement). Mixed shellac goes off in weeks, so mix it fresh [45].
- **Safety.** Alcohol solvent: flammable; ventilate.

#### 2.3.5 Polyurethane (summary)

For home use, "polyurethane" means one of two things:
- oil-based polyurethane, best thinned and wiped on (2.3.1). Brushing full-strength poly over a dome invites runs and brush marks (my judgement; General Finishes also warns that its thin wipe-on runs if sprayed [19]);
- water-based (2.3.3).

Factory polyurethane and polyester (Fender) are two-part, catalysed spray finishes. They are not home finishes (my judgement).

#### 2.3.6 The roasted maple neck

- **What the makers do** (all snippets; Fender's pages returned 403):
  - Fender roasted maple necks: satin urethane on the back, gloss urethane on the headstock face [31].
  - Ernie Ball Music Man: retailer spec sheets list "gunstock oil and hand-rubbed special wax blend" on roasted maple necks and roasted maple fretboards. A forum post quoting Music Man's FAQ names Tru-Oil and gunstock wax, renewed about once a year [32].
  - Warmoth reportedly calls roasted maple extremely stable but still "strongly" recommends a hard finish [33].
- **Owners' reports.** Some run roasted necks bare. Most add a light oil or wax for feel, and oil needs renewing [33] (anecdote).
- **So a thin oil-and-wax finish on a roasted neck is a professional choice, not a shortcut.** A thin satin film matching the body is the other.
- **Fretboard** (still open: maple or ebony, TODO "Neck, still to choose"):
  - Ebony takes no film finish (my judgement).
  - A maple board on a maple neck is sprayed whole, with no masking, in StewMac's course [3].
  - Music Man oils its roasted maple boards [32].
  - When to finish relative to fretting is E4's topic (neck by hand).
- **Neck sanding** [3]:
  - Skip 220 and sand the neck with 320 on a foam block, with the grain.
  - Keep the headstock edges crisp.
  - Keep paper off the frets.
- **Neck satin with nitro.** Use gloss for most coats and satin for the last few only [4]. Don't sand or buff the final satin coat, because it levels itself [9].

### 2.4 Schedules (detail in the playbook text, section 3)

Three schedules suit Josh: wipe-on polyurethane (A), Tru-Oil (B) and aerosol nitro (C). Water-based is option D, only if he buys an HVLP (high-volume, low-pressure) spray gun. The steps are in procedures 6–8 below.

**Level sanding between coats** [4][6][16][18]:
- Nitro: scuff with 320 between days [16]. Do the first wet level-sand after about 9 coats, at 400 or 600 on a block, wet with a drop of dish soap. Sand in small circles with light pressure and rinse the paper often. Shiny spots are low; stop when the surface is evenly matte. Do a second level-sand after 12 coats, at 800 [4].
- Wipe-on poly: fold 400 round a foam block and knock off the high spots only [6]. General Finishes uses a 220–320 foam pad or a grey non-woven pad [18][19].

**Final wet sand and polish** (nitro [5]; similar for cured wipe-on poly):
- 1000 → 1200 → 1500 → 2000 → 3000 → 5000. 800 is the coarsest acceptable at this stage. Stop at 2000–3000 for satin.
- Move on from 1000 once about 50–60 % of the orange peel is gone.
- Check under raking light between grits. Each grit should give an even sheen; if one doesn't, go back a grit [5].

**Buffing by hand or by machine** [5]:
1. By hand with compounds: cheap, quiet and slow, and less professional-looking.
2. A drill with buffing pads: faster and better, but hard to control.
3. A buffing arbor with dry compounds: StewMac's shop method and the best result, but expensive, bulky, and easy to burn through.
4. StewMac's video uses an automotive polisher with wet compounds, about US$50–200. Order: fine, then medium if fine does little, then swirl remover, with one labelled pad per compound. Start the buffer on the surface and stop it before lifting. Use only the weight of your hand with 50 % overlap, and stop if it warms the lacquer.
- Do the sides, the neck and the cutaways by hand with cloths [5].
- **For our carved top:** hand polishing, or a variable-speed polisher with foam pads at low speed (my judgement). A spinning arbor wheel can grab a guitar out of your hands, which is a known shop hazard (my judgement).

### 2.5 Masking, finish build-up and the neck pocket

- **What to mask** [C2 §2.6]:
  - mask the pocket floor and walls, the heel, the stud-insert holes, the cover rebates (floor and walls), the pot and toggle holes (plug them) and the jack spot face;
  - drill the pot holes (10 mm) and toggle hole (6.5 mm) oversize instead of relying on masking;
  - strap and cover screw pilots are fine with finish.
- **Tape** [3][5]:
  - Use blue painter's tape, which peels cleaner than masking tape. Press it flush to the edge, trim it with a razor, and redo any wrinkled section.
  - To remove it after finishing, sand the tape edge at 45° with a 400 or 600 block just down to the wood, then peel gently so the clear doesn't lift.
- **Build-up** [13][38][18][19][C2 §2.6]:
  - StewMac: finish builds up on the edge of a route and makes the pocket smaller, so a neck that is snug in bare wood will be too tight once finished [13].
  - Manufacturer dry-film figures: Enduro 0.064–0.127 mm [18]; Arm-R-Seal up to 0.13 mm [19].
  - Builders' figures: 13 coats of Tru-Oil about 0.18 mm [38]; nitro 0.06–0.10 mm after buffing [C2 §2.6].
  - It is standard practice to level-sand the pocket after finishing, and the pocket floor should carry no finish [38]. Premier Guitar's pocket clean-up scrapes the pocket out with a razor and sands it level [29].
- **Stud inserts: after finishing** [C2 §2.5][39]:
  - Countersink each hole lightly. This trims finish hanging over the lip and gives any chip a place to stop [39].
  - Press the insert in squarely with a drill press (spindle off) or a clamp. A pusher wider than the insert can mark the top [39].
  - To take an insert out later, score the finish round it first so the finish doesn't lift [39].
  - The alternative, inserts in before finishing with their threads stuffed with paper, still risks chipping round the flange [39].
- **Holes drilled after finishing:** start the drill in reverse so the bit burnishes through the finish [13].
- **Before wet sanding:** seal screw holes and bare end grain with thin super glue and accelerator, so water can't swell them. Keep water out of the cavities [4][5].

### 2.6 Common first-finish mistakes and how to recover

| Fault | Cause | Prevention | Recovery | Source |
|---|---|---|---|---|
| Runs and sags | coats too heavy, especially on edges and in tight areas | thin coats; can held 200–250 mm (8–10") away | let it harden 24 h, then level with 400 on a backing block | [1][2] |
| Blushing (milky haze in nitro) | moisture trapped in the film, in humid weather; worst where the finish is thick, such as edges | spray on dry days; keep humidity low | spray blush eraser (a solvent that re-flows the surface) as soon as it appears, or a light coat of thinner with retarder; light blush may clear as it cures; otherwise sand back, clean with naphtha and re-spray | [2][4][14][35] |
| Sand-through | sanding edges, ridges and horns | let finish build on edges; don't linger on ridges; soften edges before finishing | finish the rest, then re-colour the spot in very light passes 5–10 minutes apart, and resume the clear schedule | [4][5][6] |
| Witness lines | sanding through one coat of a finish that doesn't burn in (poly, varnish, some water-based) | level gently; follow the recoat window | another full coat over the whole surface (my judgement) | [37] |
| Checking and cracking (nitro) | solvents leaving over time; thick builds; temperature shock | stay at about 10–12 coats; don't take a cold guitar into a warm room straight from its case | small checks: drop-fill or leave them; widespread: strip and refinish (my judgement) | [25][36] |
| Fisheye | silicone or oil on the surface | naphtha wipe; keep oily tools and hands away | course gives no fix; sand back and clean (my judgement) | [3][4] |
| Orange peel | normal in early coats | same technique; it flattens | wet sand | [4][5] |
| Blotchy colour on alder | pigment stain soaking in unevenly | sealer or shellac wash coat first; dye, not pigment | strip or sand back and restart with a wash coat; a glaze softens mild blotching | [3][40] |
| Swirl marks on alder | random-orbit sander, seen after staining | last grit by hand with the grain on a block | re-sand by hand | [27] |
| Incompatible layers (blistering, cracking) | mixed brands or chemistries | stay in one brand's system; never put water-based over oil | sand back and re-spray | [3][4][8] |
| Buffing too soon | uncured nitro drags and softens | wait 10–14 days or more; smell test | let it cure longer, then re-level | [2][4] |
| Neck too tight after finishing | finish built up in the pocket | mask the pocket; fit the neck to bare wood with room for finish | wet sand the pocket walls lightly; scrape the floor bare | [13][38] |

### 2.7 Tools and materials, with rough costs

Prices: StewMac lacquer and the book were read on 13 Dec 2026 [9][10]. Everything else is a rough US retail estimate (my judgement), to be checked before buying.

**For every option:**

| Item | Rough cost (US$) |
|---|---|
| P-grade sandpaper: 100, 120, 150, 180, 220, 320, 400 (sheets, or 125 mm (5") discs if Josh owns a random-orbit sander) | 25–45 |
| Foam blocks, dense and flexible; a soft interface pad for the sander | 15–35 |
| Card scraper | 10–20 |
| Raking light: LED work light or clamp lamp | 15–30 |
| Pencil (guide coat), callipers (probably owned) | 0 |
| Thin CA (cyanoacrylate, super glue) and accelerator | 15–25 |
| Blue painter's tape, razor blades, foam earplugs or corks to plug holes | 10–15 |
| Naphtha, tack cloths, lint-free cotton rags | 15–25 |
| Nitrile gloves, safety glasses | 15–20 |
| Respirator: 3M 6000-series half mask with 6001 organic-vapour cartridges, 5P71 P95 prefilters and 501 retainers [23] | 35–55 |
| A sealable metal can for oily rags; a class B (flammable liquid) fire extinguisher | 40–90 |
| Spray or holding stick screwed into the neck pocket; a hook and wire to hang the body | 0 (scrap) |

**Option A, wipe-on polyurethane:**
- ColorTone Wipe-On Poly finishing set (price not read), or Arm-R-Seal by the quart (about 30–40);
- cotton pads or 25 mm (1") foam brushes, a new one per coat [6];
- optional: ColorTone liquid stain for tint;
- optional: hand polishing compounds.

**Option B, Tru-Oil (neck, or body):**
- Tru-Oil, about 12–20 a bottle;
- gunstock wax, about 10;
- extra-fine steel wool or grey synthetic pads, about 5–10.

**Option C, aerosol nitro:**

| Item | Rough cost (US$) |
|---|---|
| ColorTone sealer, 1 can, and clear, 4–5 cans, at 24.99 each [9]; colour cans extra | 125–200 |
| Micro-finishing or wet-or-dry papers, 800–5000 | 20–35 |
| Polishing compounds (medium, fine, swirl remover) and foam pads | 25–45 |
| Blush eraser can | 15–20 |
| A bucket of warm tap water to warm the cans | 0 |
| Optional: variable-speed automotive polisher [5] | 50–200 |

**Totals** (rough):
- The items for every option: about US$200–350.
- Option A in all: about US$230–400.
- Option C in all: about US$380–650, before a polisher.
- Most of the money goes on abrasives and safety gear, which serve every option.

### 2.8 Books, PDFs and videos worth getting (legitimate copies only)

1. **Dan Erlewine and Don MacRostie, "Guitar Finishing Step-by-Step"**, StewMac, expanded 2nd edition 2012, softcover, US$21.19 at StewMac [10].
   - Covers nitro in depth, plus varnish, oil, French polish and a waterbase essay, with recipes for Fender and Gibson finishes and stain charts [10].
   - Frank Ford's 1998 review calls it the first book devoted to luthier finishing [11].
   - **Not read** (product page and reviews only). Buy or borrow it. Libraries may have it.
2. **StewMac's free Aerosol Guitar Finishing Course**, Parts 1–3 (web text and video) [3][4][5]. Read here. The best free, step-by-step source for Schedule C.
3. **StewMac sheet i-6150, ColorTone Wipe-On Poly Finishing Set** (free PDF, saved in `downloads/E5/`) [6]. The best free source for Schedule A.
4. **Manufacturers' data sheets** (free; saved in `downloads/E5/`): Mohawk M113-1406 [16], GF Arm-R-Seal [19], GF Enduro Clear Poly [18]. **Birchwood Casey's Gun Refinishing Guide** (free web page) [20].
5. **Bob Flexner, "Understanding Wood Finishing"** (Fox Chapel). The standard reference for what's really in the can. **Not read**: I read his Popular Woodworking article [21], and the edition and publisher here are from memory, so check them.

---

## 3. Playbook text, ready to paste

**Where it goes.** There is no build-by-hand playbook yet. I suggest a new file, `playbooks/body-prep-and-finishing.md`, holding procedures 1–11, or whatever home E2's proposed folder tree gives it. Procedure 12 lists edits to `playbooks/fusion-guitar-bodies-necks.md`. Every procedure ends by logging decisions to `runs/2026-10-25-offset-fly/TODO.md`, per the project rule that decisions live in files.

### Procedure 1. When the body comes back from the shop ("what's next?" after the cut)

1. Ask Josh to lay out the body, the depth table (playbook 1.12) and the real hardware: Gotoh bridge and inserts, P-90s, pots, toggle, jack, cover plates. Use dummies only where a part isn't bought yet.
2. Have him check in this order, writing each measurement into TODO.md under "Body as cut":
   1. **Cracks, mineral streaks, dips and lumps** in the carve, under raking light. This is PRS's first check [D1 §2.6].
   2. **The neck pocket**: width at both ends, length, depth at both ends, and the floor flat (straightedge) and square to the centreline. Compare with the model. Depth matters most [C2 §1].
   3. **Stud-insert holes**: diameter against the measured insert, depth 24 mm, centres 56.0 mm apart [C2 §2.5].
   4. **Every route** against the depth table: floor height, corner radii, through or blind.
   5. **Hardware fit**:
      - P-90s with their covers;
      - the Gotoh through a full dive, with the block clear of the pocket and the slot;
      - the pots through their 10 mm holes from inside the cavity;
      - the toggle in its relief;
      - the covers on their rebates;
      - the jack bore.
   6. **Wood over the control cavity** at each pot and the toggle: callipers, at least 3.2 mm, at most 6 mm at the pots [C2 §2.5].
   7. **The thin tongue under the neck and the horn tips**: look for tear-out [C1 §1].
   8. **Holding marks**: tab stubs, frame stubs, pin holes.
3. Sort each problem into one of three bins:
   - (a) cosmetic: fix it in Procedure 2;
   - (b) a fit problem the hand can fix: a tight pocket or a tight cover (file, sand, or shim with veneer [C2 §2.2]);
   - (c) a dimension that changes the neck or the stack-up, such as pocket depth: re-run C2's stack-up check before the neck is made.
4. Never suggest a test cut or a practice piece (project rule).
5. Log the results and the next step in TODO.md.

### Procedure 2. Fixing small machining faults

1. **Tab or frame stubs:** remove them with a flush-trim bit on a bearing against a template, or with a spokeshave, file and block. Then clean up the marks [43].
2. **Steps between passes, or a ridge:** card scraper, then a block, working with the grain (my judgement).
3. **Small tear-out or chips:**
   1. Keep alder dust from the first sanding in a jar [15].
   2. Pack dust into the chip and wick thin CA (cyanoacrylate, super glue) in. Build it up in stages.
   3. Level it once hard: blade or scraper, then the current grit [15].
   4. Warn Josh that a dust fill shows under a clear finish, but not under solid colour (my judgement).
4. **A bigger chunk:** cut a patch of matching alder from the blank's waste, grain aligned. Glue it in, then level it [15].
5. **Dents with unbroken fibres:**
   1. Put a damp, lint-free towel over the dent (distilled water).
   2. Press only the tip of an iron on its hottest setting on it for 5–7 seconds. Repeat about four times.
   3. Let it dry fully, then sand with 220 on a foam block [3].
   4. Broken fibres need filling instead (step 3) [3].
6. Log each repair and its location in TODO.md, so the finish step knows where the fills are.

### Procedure 3. Sanding the carved top, back and sides after the CNC

Budget about 1 to 1.5 hours of steady sanding for the body (PRS: about 1 hour for a trained sander [D1 §1]). Plan more for a first time.

1. **Set up** [3]:
   - a raking light at a low angle;
   - a spray stick bolted into the neck pocket, or a padded clamp, to hold the body;
   - a respirator or dust mask, and dust extraction if Josh has it.
2. **Choose the start grit from what the shop left** (my judgement, from D1's cusp figures):
   - fine ball-nose scallops: 150;
   - coarse scallops or terraces: 120 (100 only on terraces);
   - only torn-out patches: 80, local, with caution [3][D1 §1].
3. **Guide coat:** scribble pencil lightly over the area [42].
4. **Sand:**
   - Flats and the open dome: a dual-action or random-orbit sander with a soft interface pad, kept flat and never rocked, or a foam block. Do even passes with the grain, never dwelling [3][27].
   - The crease and the scoop: paper on a dowel or tube a little smaller than the scoop radius (my judgement).
   - The round-over and edges: folded paper by hand, following the contour [3].
5. **Stop that grit** when the last pencil in the bottom of the scallops has gone [42]. Don't chase a "perfect" surface at a coarse grit: Thorn takes off only about 0.38 mm in all [D1 §1].
6. **Check under raking light.** Shadowed valleys are scratches; fix them at this grit before moving on. Feel with a flat hand too [3].
7. **Move up a grit:** 120 → 150 → 180 → 220. Use a fresh guide coat at each grit (my judgement, from [42]). PRS goes 80 → 150 → 220 → 280 [D1 §1]; StewMac finishes at 320 [3].
8. **Do the last grit on the top and back by hand** on a block, with the grain. Alder shows random-orbit swirls after staining [27].
9. **Soften every sharp edge slightly** at the last grit: the body's outer edges, pocket edges, route edges and horn tips. Finish then covers evenly and is less likely to sand through [6]. Keep the pocket edges crisp but not knife-sharp (my judgement).
10. **Raise the grain:**
    1. Wipe with a cloth dampened with distilled water [6][41].
    2. Let it dry fully.
    3. Sand the fibres off with the last grit on a block.
    4. For water-based finishes or dyes, do it twice. For StewMac's wipe-on, go on to 320 and then 400 [6].
11. **Stop at the last grit set by the finish** (section 2.2 table): nitro 220–320 [1][3]; water-based and Arm-R-Seal no finer than 220 [18][19]; ColorTone Wipe-On 400 [6]; Tru-Oil 280 plus extra-fine steel wool [20].
12. **Clean:** naphtha on a clean cloth, turning it often (it also shows missed scratches). Then a tack cloth [3]. From now on, handle the body with gloves or clean hands [6].
13. Log the grits used, the time taken and any repairs in TODO.md.

### Procedure 4. When Josh asks "how do I finish the body?" (the decision guide)

1. **Check the order first.** Has the neck been made and fitted, and has every hole been drilled with the hardware test-fitted in bare wood?
   - StewMac recommends assembling before finishing [13].
   - Our neck-screw pilots are drilled through the body with the neck clamped in place (TODO).
   - If not, say so and offer two paths: (a) finish later (recommended); (b) finish now, then fit the neck to the finished pocket and start every hole in reverse [13].
2. **Ask Josh these questions, in plain text and without buttons** (he answers in his own words):
   1. Look: natural wood (clear), see-through colour, solid colour, or a burst?
   2. Sheen: mirror gloss, satin, or an oiled "bare wood" feel?
   3. Space: is there somewhere outdoors or in a garage, with the door open, out of the wind and dust, where he can spray? Are there gas appliances, pilot lights, a water heater or a furnace in that space?
   4. Weather: what temperature and humidity will it be in that space over the next weeks? Mohawk's lab conditions are 25 °C (77 °F) at 45 % RH (relative humidity) [16]; General Finishes' are 21 °C (70 °F) at 50 % RH [18][19].
   5. Patience: can the body hang for 2–5 weeks before assembly?
   6. Neck: an oiled feel, or the same finish as the body?
   7. Fretboard: maple or ebony? It's still open in TODO.
   8. Shipping: is his address in the contiguous 48 US states? Aerosol lacquer ships by ground only, within those states [9].
3. **Recommend from the answers** (the logic is my judgement; the facts are sourced):

   | Answers | Body | Neck |
   |---|---|---|
   | natural or translucent colour, satin, no safe spray space | **Schedule A**, wipe-on poly, dye-tinted first coats for colour [6] | **Schedule B**, Tru-Oil and wax [20][32] |
   | gloss, solid colour or burst, a safe outdoor space, patient | **Schedule C**, aerosol nitro [1][2][4][16] | Schedule B, or nitro with satin last coats [4] |
   | wants the most "bare wood" feel | Schedule B on the body too (thin; less protection) | Schedule B |
   | wants water-clear, low fumes, and will buy an HVLP gun | water-based (Target or Enduro) [7][8][18]; outside this playbook's schedules | Schedule B |
   | solid colour but no spray space | explain that opaque colour really needs spraying; offer Schedule C outdoors on a calm, dry day, or a local refinisher | Schedule B |

4. **Point out the trade-offs:**
   - A carved top under dark gloss shows every dip, and white hides the most [4]. Satin and lighter colours forgive sanding faults.
   - Alder under a clear finish is plain and pale; it's traditionally painted or burst (my judgement).
   - Pigment stain blotches on alder [40].
5. **Respect Josh's hours** in any calendar. No work before 9 AM; family time about 5–8 PM; walks fixed. Aerosol coats one to two hours apart fit roughly 10:00–15:00, so the last coat can flash off before family time.
6. **Log the choice** (finish, colour, sheen, neck finish) in TODO.md under a "Finish" decision. Add the masking list and `finish_t` to the depth table (Procedure 12).

### Procedure 5. Masking and plugging before any finish (all schedules)

1. **Mask** with blue painter's tape pressed flush to the edge and trimmed with a razor; redo any wrinkles [3]:
   - the neck pocket floor and walls;
   - the cover rebates (ledge floor and walls);
   - the stud-insert holes;
   - the jack spot face [C2 §2.6].
2. **Plug** the pot and toggle holes (foam earplugs, corks or rolled tape; my judgement). They are already drilled oversize, at 10 and 6.5 mm [C2 §2.5].
3. **Leave** the strap and cover screw pilots open; they're fine with finish [C2 §2.6].
4. **Mount** the body on a spray or holding stick screwed into the neck pocket. Don't glue the stick on [3].
5. **Before any wet sanding:** seal screw holes and exposed end grain with thin CA and accelerator, and keep water out of the cavities [4][5].
6. **Remove the tape** after the last coat has set. Sand the tape edge at 45° with a 400–600 block just down to the wood, then peel slowly [5].

### Procedure 6. Schedule A: wipe-on polyurethane (ColorTone Wipe-On Poly or Arm-R-Seal)

Use the timing for the product Josh actually bought. They differ a lot.

1. **Prep:** Procedure 3, ending at 400 after raising the grain (ColorTone [6]) or at 220 (Arm-R-Seal [19]). Mask per Procedure 5.
2. **Optional grain filler.** On alder under satin, skip it (my judgement). If used: mix ColorTone filler 1 part water to 2 parts powder. Apply with the grain, then across it, and squeegee off at 45° after 5–10 minutes. Sand at 320 after 1 hour; do 2–3 applications; wait 2–4 hours before finishing [6].
3. **Optional colour** (ColorTone only): mix stain into the poly at 1:16, about 7 ml (1/4 oz) of stain to 120 ml (4 oz) of poly for the body [6]. Make a colour sample on an offcut of the body blank's own waste, which needs nothing extra bought or machined and isn't a test cut. Do 2–3 tinted coats and **don't sand the colour coats** [6].
4. **Apply** thin coats with a cotton-ball pad wrapped in t-shirt cotton, or a 25 mm foam brush, using a fresh applicator each coat. Pad: small circles, then long strokes the length of the body and sides. Don't let finish pool in the cutaways or the scoop [6]. Arm-R-Seal: thin coats with a rag [19].
5. **Wait between coats:** ColorTone 2–3 hours [6]; Arm-R-Seal at least 24 hours [19].
6. **Between coats:** knock off high spots with 400 folded round a foam block (ColorTone [6]), or a 220–320 foam pad or grey non-woven pad (General Finishes [19]). Remove all dust.
7. **Coat count:** ColorTone 4–8 [6]; Arm-R-Seal 3–4 [19].
8. **Last coat:** let it dry 24 hours. If it's uneven, level lightly with 400 on a block, without cutting into the colour coats, and apply one more full coat [6]. A full coat over everything hides witness lines [37].
9. **Cure before rubbing out or hard use:** Arm-R-Seal 30 days [19]. ColorTone doesn't give a cure time; treat it like Arm-R-Seal (my judgement). Gentle assembly can come earlier; handle the body with care meanwhile (my judgement).
10. **Optional rub-out** after the cure: wet-or-dry from 1500 up, then compound and wax by hand (my judgement, from [5]).
11. **Rags:** lay them flat outdoors, or put them under water in a sealed metal can [19][24].
12. Log the coat dates in TODO.md.

### Procedure 7. Schedule B: Tru-Oil (the roasted maple neck, or the body for a thin oiled look)

1. **Sand:** 120 → 180 → 280 with the grain, then extra-fine steel wool, then a tack cloth [20]. On the neck, start at 320 on a foam block and keep the headstock edges crisp [3]. Keep abrasives off the fret tops [3][6]. Use a grey synthetic pad instead of steel wool near the stainless frets, so no fibres catch (my judgement).
2. **Optional slurry fill** (closes the grain for a smoother film) [20]:
   1. Flood the wood with Tru-Oil, wipe off the excess, and let it dry 24 hours.
   2. Working in 100 × 100 mm (4 × 4") sections, wet-sand with oil so the slurry fills the pores. Work it in small circles with your fingers.
   3. Wipe off across the grain and dry 24 hours. Repeat if pores still show.
   4. Smooth with 280–400 and extra-fine steel wool.
3. **Coats:** pour a little into a small container. Put on smooth, gliding, thin coats with a fingertip; overcoating causes runs [20].
4. **Dry** until thoroughly dry, up to 24 hours, and **at least 12 hours between coats** [20]. Knock down runs and rough spots with 400 or steel wool, then a tack cloth [20].
5. **4–5 coats** for good protection [20]. On a neck, many players prefer fewer coats rubbed back to satin (anecdote [33]). Make the final coat sparing [20].
6. **Wait at least 7 days**, then rub with Birchwood's Stock Sheen for satin, or apply gunstock wax and polish [20]. Music Man renews oil and wax about yearly on its necks [32].
7. **Rags:** flat outdoors to dry, or under water in a sealed metal can [21][24].
8. Log it in TODO.md.

### Procedure 8. Schedule C: aerosol nitrocellulose (ColorTone or Mohawk), no booth

Spray outdoors in shade on a calm, dry, mild day, or in a garage with the door open and an exhaust fan pulling air out. **No pilot lights, heaters, sparks or smoking anywhere near** (Procedure 11).

1. **Prep:** Procedure 3, ending at 220–320 [1][3]. Mask per Procedure 5. Clean with naphtha and a tack cloth [3].
2. **Warm the cans** in warm tap water [2][9]. The course used about 66 °C (150 °F) water with a thermometer for 15–20 minutes [3]; use the gentler warm tap water, and never heat a can any other way (my judgement). Shake each can for at least one minute after the ball rattles [2][16].
3. **Spray technique** [2]:
   - hold the can 200–250 mm (8–10") away;
   - use the vertical fan for the top and back and the horizontal fan for the sides;
   - make full passes that start and stop off the body [4];
   - clear the nozzle upside down after each session, and soak tips in lacquer thinner [2].
4. **Sealer:** 3–4 thin coats of vinyl sealer from the same brand: ColorTone sealer [2], or Mohawk E-Z Vinyl Sealer [16][17].
   - Spacing: 1–2 hours apart (StewMac schedule [1]; Mohawk recoat 1 hour [16]). The kit sheet says at least 4 hours [2]; use the longer gap in cool weather.
   - Scuff lightly with 320 on a block to remove fuzz and lint, without cutting through. Don't sand edges [1][2].
   - Wait 24 hours before level sanding [2].
5. **Colour (optional):** 1–3 light coats about 1 hour apart; the first looks blotchy and the third should cover [4]. Bursts take practice; the Erlewine book has recipes [10].
6. **Clear:** first a light tack coat, then about 45 minutes later begin wet coats [1][2]. **No more than 3 coats a day, at least 1 hour apart** [4][16]. Dry overnight and scuff with 320 between days [16].
   - Days 1–3: coats 1–9 [4].
   - Wait 24 hours. First wet level-sand at 400–600 on a block, with water and a drop of dish soap: small circles, light pressure, rinse the paper often. Wipe dry to check; shiny spots are low. Stop when the surface is evenly matte. Keep off the edges [4][5]. Dry thoroughly and wipe with naphtha [4].
   - Coats 10–12, then a second level-sand at 800 with even less pressure [4].
   - Coats 13–14 [4]. Total: 10–12 coats or more for beginners [1][2]; Mohawk says 9–12 [16].
7. **Cure:** hang the body in a clean, ventilated place away from living areas, for at least 10–14 days. Better 2 weeks to a month, until there's no lacquer smell [2][4]. Record the date of the last coat [4]. Keep it out of cold-to-warm shocks [36].
8. **Final wet sand:** 1000 → 1200 → 1500 → 2000 → 3000 → 5000, on a foam block, with raking-light checks between grits. Stop at 2000–3000 for satin [5].
9. **Polish:** by hand with medium, fine and swirl-remover compounds on cloths. Or use a variable-speed automotive polisher with one foam pad per compound, using the weight of your hand only and stopping if it gets warm [5]. Do the sides, cutaways and edges by hand [5].
10. **Neck in nitro:** gloss coats, then satin for the last few, and don't sand or buff the satin [4][9].
11. Log the coat dates, can count and any faults in TODO.md.

### Procedure 9. After the finish: neck pocket, inserts and assembly

1. **Remove the masking** (Procedure 5, step 6).
2. **Check the pocket:** measure the width at both ends against the heel. Scrape or sand any finish off the pocket floor down to bare wood, and level-sand the walls lightly if the heel is tight [29][38]. The neck should drop in or be a little snug, never forced [13].
3. **Stud inserts** [39][C2 §2.5]:
   1. Lightly countersink each insert hole to trim overhanging finish.
   2. Line the insert up square and press it in with a drill press (spindle off) or a clamp. Use a pusher no wider than the insert's flange, and protect the top with card.
   3. Press it flush to the plate seat at 24 mm.
4. **New holes through finish:** start the drill in reverse, then forward [13].
5. **Hand off** to the electronics and set-up procedures (E6).
6. Log the pocket and heel measurements in TODO.md.

### Procedure 10. When something goes wrong

Use the table in section 2.6. The rules that matter most:
1. **Runs:** don't touch a wet run. Wait 24 hours, then level with 400 on a block [1][2].
2. **Blush:** spray blush eraser straight away [14]. Light blush may clear as it cures; if not, sand back and re-spray [35].
3. **Sand-through:** finish the rest first. Then re-colour the spot in very light passes 5–10 minutes apart, and resume the clear schedule [4].
4. **Witness lines** in wipe-on poly: one more full coat over the whole surface (my judgement, from [37]).
5. **Checking** in nitro: prevention is thin builds and no temperature shocks [25][36].
6. **Never mix systems:** one brand from sealer to clear; no water-based over oil [3][4][8].
7. Log the fault, its cause and the fix in TODO.md, so the next build learns from it.

### Procedure 11. Safety checklist (read it to Josh before the first coat)

1. **Fire (nitro, solvents, oils).**
   - Aerosol nitro: flash point −60 °C (−76 °F), flammability 4 of 4 [16]. StewMac's booth uses explosion-proof fans and lights [3]; a household fan or heater is not.
   - Spray outdoors, or with the door open and an exhaust fan pulling out.
   - Turn off and keep well away from pilot lights, water heaters, furnaces, space heaters and sparks. No smoking.
   - Keep a class B fire extinguisher at hand (my judgement).
   - Store cans away from heat. Warm cans only in warm tap water [2].
2. **Breathing.**
   - For spraying any finish, including water-based, and for wiping in a closed room: a NIOSH-approved (US National Institute for Occupational Safety and Health) half mask with organic-vapour cartridges and particulate prefilters, such as 3M 6001 with 5P71 (P95) [2][8][23]. Fit-check it every time. Replace cartridges on the maker's schedule [23].
   - A particulate mask for sanding dust.
   - Keep the mask on while curing lacquer is off-gassing in an enclosed space [44].
3. **Oily rags** (Tru-Oil, Danish oil, tung oil, Arm-R-Seal, wipe-on poly): they can self-heat and ignite. Never leave them balled up. Lay them flat outdoors to dry, or put them under water in a sealed metal can, then dispose per local rules [19][21][24].
4. **Skin and eyes:** nitrile gloves when finishing; safety glasses always; eye protection and a respirator when power polishing [2][5].
5. **Health labels:** read each product's SDS (safety data sheet) [16][18][19]. The ColorTone cans carry a Proposition 65 cancer and reproductive-harm warning [9].
6. **The curing guitar:** hang it in a ventilated space away from living areas, children and pets, until the smell has gone [4].
7. **Water and bare wood:** seal holes with CA before wet sanding, and keep water out of the cavities [4][5].

### Procedure 12. Edits to `fusion-guitar-bodies-necks.md`

1. **1.12 Export, the depth table:** keep the "mask" column [C2]. Set `finish_t` (used only by unmasked features) from the chosen finish's data:
   - wipe-on poly or water-based: 0.13 mm a face [18][19];
   - nitro: 0.10 mm a face [C2 §2.6];
   - Tru-Oil: 0.18 mm a face [38] (snippet).
   - These replace C2's judgement values (0.15 nitro, 0.3 poly) where a manufacturer figure exists.
2. **1.8 Round-over:** add "Soften every edge slightly before finishing; sharp edges sand through [5][6]. The 2.5–5 mm `edge_r_top` range is fine for finishing (my judgement)."
3. **Part 3, build plan:** add the steps after the cut:
   - (a) inspect (Procedure 1);
   - (b) sand, about 1–1.5 h (Procedure 3);
   - (c) make and fit the neck; drill every hole; test-fit all hardware in bare wood [13];
   - (d) finish, then cure 1–5 weeks depending on the finish;
   - (e) pocket and inserts (Procedure 9);
   - (f) electronics and set-up (E6).
4. **2.6 Open decisions for the neck:** add "neck finish: Tru-Oil and wax [20][32], or a satin film matching the body [31]". Note that a maple fretboard changes the neck's finishing order (E4).

---

## 4. Open questions

**For Josh:**
1. Look: natural, see-through colour, solid colour, or burst? Gloss, satin, or oiled?
2. Where could you spray, if you choose nitro? Is there a pilot light, water heater or furnace in that space?
3. Will you finish the body before or after the neck is made and fitted? StewMac recommends after [13].
4. Neck feel: oiled, or the same film as the body?
5. Fretboard: maple or ebony (open in TODO)?
6. Is your shipping address in the contiguous 48 US states (aerosol lacquer shipping) [9]?
7. Do you own a random-orbit or dual-action sander, and an LED work light?
8. Which season will you finish in? Cold, damp weather slows every cure and causes nitro blush [4][16].

**For the shop (add to the shop questions only if Josh wants):**
1. Will the round-over be machined, or left for hand work (playbook 1.12, question 3)?
2. Roughly what cusp will the finishing pass leave? It sets the starting grit (Procedure 3).

**To measure:**
1. The pocket width and depth as cut, and again after finishing (Procedures 1 and 9).
2. The heel width before finishing, to plan the hand fit (`heel_over`, playbook 2.2).
3. The insert's knurl diameter against the hole [C2 §2.5].
4. The wood over each pot after sanding (sanding removes up to about 0.4 mm from the top).

**Gaps in this research:**
1. No luthier-school finishing course was found.
2. The Erlewine book was not read.
3. Fender's own finish pages blocked WebFetch; Fender facts here are search excerpts.
4. No published data on how much a ball-nose cusp costs in sanding time, beyond PRS's hour.
5. Reranch's status was not confirmed beyond a dead domain and one supplier's remark.

---

## 5. Sources

1. StewMac, "Nitrocellulose Finishing Schedule". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/nitrocellulose-finishing-schedule **[read]**. Search excerpts from StewMac's "Finishing a Blue Guitar, Sealer and scuff-sand" page (Erlewine: don't sand edges; let finish build there) and an older StewMac page (4–6 cans) **[snippet]**.
2. StewMac, "ColorTone Aerosol Finishing Kit Instructions". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/colortone-aerosol-finishing-kit-instructions/ **[read]**
3. StewMac, "Aerosol Guitar Finishing Course, Part 1: Prep Sanding, Pore Filling and Sealer Coats". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/aerosol-guitar-finishing-course/aerosol-guitar-finishing-course-part-1-prep-sanding-pore-filling-and-sealer-coats/ **[read]** (the first 100,000 of 108,558 characters)
4. StewMac, "Aerosol Guitar Finishing Course, Part 2: Spraying Color Coats and Clear Coats". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/aerosol-guitar-finishing-course/aerosol-guitar-finishing-course-part-2-spraying-color-coats-and-clear-coats/ **[read]**
5. StewMac, "Aerosol Guitar Finishing Course, Part 3: Final Wet Sand, Buffing and Polishing". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/aerosol-guitar-finishing-course/aerosol-guitar-finishing-course-part-3-final-wet-sand-buffing-and-polishing/ **[read]**
6. StewMac, "ColorTone Wipe-On Poly Finishing Set", sheet i-6150, updated 03/20 (PDF, 3 pages). https://www.stewmac.com/globalassets/video-and-ideas/online-resources/finishing/colortone-wipe-on-poly-finishing-set-instructions/colortone-wipe-on-poly-finishing-set-instructions **[read; downloaded to `downloads/E5/stewmac-wipe-on-poly-i6150/`, 2,382,735 bytes]**
7. StewMac, "Waterbase Finishing Schedule". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/waterbase-finishing-schedule/ **[read]**
8. StewMac, "Target Waterbase Spraying Lacquer Instructions". https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/target-waterbase-spraying-lacquer-instructions/ **[read]**
9. StewMac, "ColorTone Aerosol Guitar Lacquer" product page (US$24.99 a can; Classic and Modern clears; can counts; shipping limits; Proposition 65). https://www.stewmac.com/luthier-tools-and-supplies/colortone-aerosol-guitar-lacquer.html **[read, 13 Dec 2026]**
10. StewMac, "Guitar Finishing Step-By-Step" (Erlewine and MacRostie, expanded 2nd edition 2012, US$21.19). https://www.stewmac.com/luthier-tools-and-supplies/supplies/books-plans-dvds/guitar-finishing-step-by-step **[read: product page only; book not read]**
11. Frank Ford, review of "Guitar Finishing Step-by-Step", frets.com, 1 Nov 1998. https://mail.frets.com/FretsPages/Reviews/Books/GuitarFinishing/guitarfinishing.html **[read]**
12. John Calkin, review of "Guitar Finishing Step-by-Step", Guild of American Luthiers. https://search.luth.org/review-guitar-finishing-step-by-step-by-dan-erlewine-and-don-macrostie **[snippet]**
13. StewMac, "Electric Guitar and Bass Assembly Guide, Part 3: Hardware and Neck Installation" (assemble before finishing; finish shrinks the pocket; reverse drilling). https://www.stewmac.com/video-and-ideas/online-resources/learn-about-building-instruments-and-kits/electric-guitar-and-bass-assembly-guide-i-4003-3.html **[read]**
14. StewMac, "Blush Eraser" product page. https://www.stewmac.com/luthier-tools-and-supplies/blush-eraser.html **[snippet]**
15. StewMac Trade Secrets: "Fixing a badly chipped fretboard on a '52 Les Paul" (super glue and same-wood dust); "Routing for guitar binding: fixing a mistake" (fitted patch); "Real Repairs: Fixing a broken SG neck" (super glue is brittle). https://www.stewmac.com/video-and-ideas/trade-secrets/fixing-a-badly-chipped-fretboard-on-a-52-les-paul/ ; https://www.stewmac.com/video-and-ideas/trade-secrets/routing-for-guitar-binding-fixing-a-mistake/ ; https://www.stewmac.com/video-and-ideas/online-resources/neck-building-and-repair-and-setup/realrepairs-fixing-a-broken-sg-neck/ **[snippet]**
16. Mohawk Finishing Products, Technical Data Sheet M113-1406, "Stringed Instrument Lacquer Aerosol" (2 pages). https://www.mohawk-finishing.com/mhk_cds/product_pds/104-1406_MHK_TDS.pdf **[read; downloaded to `downloads/E5/mohawk-instrument-lacquer-tds/`, 115,415 bytes]**
17. Behlen, Product Data Sheet B104-1406, "Stringed Instrument Lacquer Aerosol" (vinyl sealer the only sealer to use), via Ardec, https://ardec.ca/media/catalog/specs/48954---Data-Sheet.pdf **[snippet]**. Behlen, "Guitar Finishing Instructions Using Aerosols", https://www.shellac.net/Behlen_Guitar_Finishing_Instructions_Using_Aerosols.pdf **[blocked: HTTP 404]**
18. General Finishes, Technical Data Sheet, "Enduro Clear Poly", Feb 2023. https://generalfinishes.com/sites/default/files/documents/files/2023-02/TDS-2023-02-Enduro-Clear-Poly-General-Finishes.pdf **[read; downloaded to `downloads/E5/gf-enduro-clear-poly-tds/`, 1,235,494 bytes]**
19. General Finishes, Technical Data Sheet, "Arm-R-Seal", Mar 2020. https://ardec.ca/media/catalog/documents/TDS-2020-03-Arm-R-Seal-General-Finishes.pdf **[read; downloaded to `downloads/E5/gf-arm-r-seal-tds/`, 277,291 bytes]**
20. Birchwood Casey, "Gun Refinishing Guide" (Tru-Oil directions). https://www.birchwoodcasey.com/gun-refinishing-guide/ **[read]**
21. Bob Flexner, "Oil Finishes: Their History and Use", Popular Woodworking, 14 Mar 2011. https://popularwoodworking.com/finishing/oil-finishes-their-history-and-use **[read]**
22. Zinsser SealCoat data sheets: UK, https://zinsseruk.com/wp-content/uploads/2016/12/Sealcoat.pdf ; US, via Rust-Oleum and PaintSupply; Zinsser Bulls Eye Shellac sheet (not under polyurethane). **[snippet]**
23. 3M product pages, 6001 organic-vapour cartridge, 5P71 P95 prefilter, 6022 kit, 501 retainer. https://www.3m.com/3M/en_US/p/d/b5005625032/ and related pages **[snippet]**
24. Oily-rag guidance: Bend (Oregon) Fire Department, https://bendoregon.gov/home/showdocument?id=16299 ; Piedmont (California), https://piedmont.ca.gov/news/oily_rag_safe_disposal_june_2026 ; University of Western Ontario WP-82, https://www.uwo.ca/fm/pdf/policies/work_procedures/WP-82_Disposal_of_Oily_Rags.pdf ; Massachusetts, https://www.mass.gov/info-details/disposing-of-oily-rags **[snippet]**
25. Gerry Hayes (Haze Guitars, professional repairer and builder), "Guitar Finishes: Nitrocellulose", 30 Mar 2022. https://hazeguitars.com/blog/guitar-finishes-nitrocellulose **[read]**
26. Jol Dantzig (Hamer co-founder), "Quick and Dirty on Guitar Finishes", Premier Guitar, 17 Aug 2023. https://www.premierguitar.com/pro-advice/esoterica-electrica/quick-and-dirty-on-guitar-finishes **[read]**
27. Jeffrey Earle Terwilliger (JET Guitars), "Abrasive Personality, Pt. 2", Premier Guitar, 12 May 2008. https://www.premierguitar.com/articles/abrasive-personality-pt-2-2 **[read]**
28. Gene Baker (b3 / Fine Tuned Instruments), "So You Want to Build a Guitar? Pt. 8", Premier Guitar, 9 Apr 2008 (sanding can be up to 70 % of a build). https://www.premierguitar.com/articles/so-you-want-to-build-a-guitar-pt-8-1 **[read]**
29. Dirk Wacker, "Neck Pocket Cleanup", Premier Guitar Mod Garage, 8 Oct 2025. https://www.premierguitar.com/diy/mod-garage/neck-pocket-cleanup **[read]**
30. WOODWEB Knowledge Base, "Sanding CNC Carvings", 20 May 2009 (flap sanders, soft pads, hand sanding). https://www.woodweb.com/knowledge_base/Sanding_CNC_Carvings.html **[read]**
31. Fender: support article "What kind of finish do you use on your instruments?", https://support.fender.com/en-us/knowledgebase/article/KA-01950 ; "The Science and Style of Finishes", https://www.fender.com/articles/behind-the-scenes/the-science-and-style-of-finishes ; roasted maple neck pages, e.g. https://www.fender.com/en-US/parts/necks/roasted-maple-stratocaster-neck-22-jumbo-frets-12-flat-oval-shape/0990402920.html **[snippet; the article and neck page returned 403]**
32. Ernie Ball Music Man roasted maple neck spec ("gunstock oil and hand-rubbed special wax blend"), via zZounds listings (e.g. https://www.zzounds.com/item--MUMLUKE4HHMP), and an Ernie Ball forum post quoting the FAQ (Tru-Oil and gunstock wax) **[snippet]**
33. Warmoth's roasted maple statements, as quoted on unofficialwarmoth.com and TDPRI, for example https://unofficialwarmoth.com/threads/recommendations-on-roasted-maple-neck-finishing-done.33021/ and https://www.talkbass.com/threads/do-roasted-maple-necks-really-not-need-a-finish.1629794/ **[snippet; owners' anecdote]**
34. Gibson TV, "The Process" (nitro coat counts by acoustic line), via kramerguitars.com mirror **[snippet]**
35. Blushing: WOODWEB, "Correcting Lacquer Blush", https://woodweb.com/knowledge_base/Correcting_Lacquer_Blush.html ; "Avoiding Blush in a Clear Lacquer Finish", https://woodweb.com/knowledge_base/Avoiding_Blush.html ; Rothko & Frost, "Guitar finishing troubleshooting", https://rothkoandfrost.com/blogs/stuff-you-should-know/guitar-finishing-troubleshooting-blushing-orange-peel-runs **[snippet]**
36. Checking: Luthiers Forum, https://luthiersforum.com/forum/viewtopic.php?p=713886 and p=705413 ; MIMF, "Hairline cracks in new lacquer finish" (2010), https://mimf.com/library/Hairline_cracks_in_new_lacquer_finish-10-23-2010.html **[snippet; forum luthiers]**
37. Witness lines and burn-in: Fine Woodworking, "Burn-in of waterbase topcoats", https://finewoodworking.com/forum/100-burn-in-of-waterbase-topcoats ; UMGF, "'witness' lines in nitro??", https://umgf.com/witness-lines-in-nitro-t130493.html ; Luthiers Forum p=622874 **[snippet]**
38. Finish in the neck pocket (13 coats of Tru-Oil measured at 0.007"; level-sand the pocket after finishing): Luthiers Forum, https://luthiersforum.com/forum/viewtopic.php?p=599466 , p=737024 , p=462508 **[snippet; builders' anecdote]**
39. Stud inserts after finishing (countersink first; press, don't hammer; score before removing): Luthiers Forum, https://www.luthiersforum.com/forum/viewtopic.php?p=697181 and p=697193 ; Seymour Duncan forum, "Installing tune-o-matic bridge studs" **[snippet; builders' anecdote]**
40. Blotch-prone alder: Fine Woodworking, "Avoid Color Mistakes and Learn How to Fix a Blotchy Stain", https://www.finewoodworking.com/SkillsAndTechniques/SkillsAndTechniquesArticle.aspx?id=30452 ; WOODWEB, "Finishing Techniques for Blotch-Prone Wood", https://woodweb.com/knowledge_base/Finishing_Techniques_for_BlotchProne_Wood.html **[snippet]**
41. Raising the grain with distilled water: Fine Woodworking forum, "water based dye question", https://finewoodworking.com/forum/water-based-dye-question ; Woodcraft, "Free distilled water" **[snippet]**
42. Pencil guide marks and raking light: Fine Woodworking, "Reach for the Belt Sander" (PDF excerpt), https://www.finewoodworking.com/membership/pdf/473946/Reach-for-the-Belt-Sander_325.pdf ; eQualle sanding guides (vendor) **[snippet]**
43. Tab removal and edge clean-up: George Vondriska, "Remove CNC tabs", WWGOA, https://wwgoa.com/video/remove-cnc-tabs-016433 ; Acoustic Guitar Construction Forum, "Spokeshave for overlap", https://acousticguitarconstructionforum.com/viewtopic.php?p=26104 **[snippet]**
44. Reranch: https://www.reranch.com/ **[blocked: DNS did not resolve, 13 Dec 2026]**; Manchester Guitar Tech, "Nitrocellulose lacquer frequently asked questions" (Reranch may have stopped trading; wear a respirator while nitro dries), https://www.manchesterguitartech.co.uk/shop/lacquer-faqs/ **[snippet]**
45. Shellac as a topcoat (poor water, alcohol and heat resistance; mix fresh): StewMac, "How and why to mix fresh shellac", https://www.stewmac.com/video-and-ideas/online-resources/learn-about-instrument-finishing-and-finish-repair/how-and-why-to-mix-fresh-shellac/ ; Classical Guitar Academy, "Classical Guitar Finishes: A Complete Guide", https://www.classicalguitaracademy.co.uk/?p=19346 **[snippet]**

Earlier rounds used: D1 §1, §2.1, §2.6 (PRS sanding, Thorn, Music Man, via D1·1 [read in the browser pane]); C2 §1, §2.2, §2.5, §2.6 (stack-up, inserts, holes, masking); C1 §1 (tear-out at the neck tongue).
