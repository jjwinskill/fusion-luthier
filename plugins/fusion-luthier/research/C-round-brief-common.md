# Round two: rules shared by researchers C1, C2 and C3

You are one of three researchers in a second, targeted research round for an electric-guitar build. The guitar body will be modelled in Autodesk Fusion and cut on a 3-axis CNC (computer numerical control) router at a shop on one shop day. Round one's reports are in this folder (`A*.md`, `B*.md`). The playbook built from them is `../fusion-guitar-bodies-necks.md`. Read the playbook first: it holds our numbers, checks and plan. Don't repeat what round one already established. Add to it, check it, or correct it.

## Our guitar, in brief

An offset body in the spirit of the Parker Fly. These details are settled:
- Alder, 44 mm thick, a carved (domed) top, target weight about 2.95 kg (6.5 lb) for the body.
- 25.5" (647.7 mm) scale, 22 frets, bolt-on maple neck with 1° of pitch cut on the heel. The pocket floor is flat: 56 mm wide, 15.9 mm deep, corner radius 6.35 mm.
- Gotoh 510TS-FE1 two-point vibrato with a 37 mm block.
- Two standard P-90 soapbars. Route 87.3 × 36.5 mm, 19 mm deep, corner radius 4 mm.
- Volume, tone, a 3-way mini toggle and a side jack facing 45°, all on the treble side.
- CTS 500 kΩ pots with long bushings. Only 5–6 mm of wood is left over the control cavity.
- A StewMac pre-slotted fretboard 5.95 mm thick. Jumbo stainless frets.
- Routes are drawn on a flat datum at the top of the blank and cut straight down from it.

Route sizes are in `../../runs/2026-10-25-offset-fly/template/guitarshape/hardware.py`. Decisions are in `../../runs/2026-10-25-offset-fly/TODO.md`; search it for "Neck angle", "Bridge spacing", "Controls (12 Dec)", "Electronics" and "machine is 3-axis".

## Rules

- **Research and writing only.** Write only your own report file. Don't edit other files. Don't run `fusion_mcp.py` or touch Fusion.
- **Web.** WebSearch and WebFetch are fine, including reading public PDFs through WebFetch.
  - Don't download files to disk: no curl or wget, and no model files (.f3d, .stl, .step, .zip).
  - Don't sign in, buy, post, or fill in forms.
  - For paid plans or models, note what they offer and the price, and stop there.
- **Confidential.** Don't use or quote anything from the shop's (the shop's) software or code. Shop facts already in TODO.md are fine to use.
- **Copyright.** Summarise in your own words. Use at most one short quote (under 15 words) per source. Don't reproduce plans or drawings.
- **Tag every source by how you got it:**
  - **[read]** you opened and read it;
  - **[snippet]** you only saw a search-result excerpt;
  - **[blocked]** it wouldn't open.

  Read in full wherever you can. Say so when a claim rests only on a snippet.
- **Settled topics.** Don't reopen them. If you find a conflict with one, report it as a check to run, not a redesign. They are:
  - the outline, neck angle, horn strengths and control positions;
  - the licence of the Fly model.

  The headstock is the owner's own design: never suggest Parker or Fender headstock shapes. Don't suggest test cuts, MDF (medium-density fibreboard) or practice blanks.
- **Writing.**
  - Plain English, short sentences.
  - Spell out each acronym at its first use in each section.
  - Metric first, with inches in brackets where the source is imperial.
  - Give exact numbers with their source.
- **Budget.** Roughly 25–40 web calls. Stop when the marginal source adds nothing.

## Output

Write your report to the file your brief names, with these sections:
1. Summary: the findings that would change our model, cut files or checks, most important first.
2. Findings, by topic.
3. What it changes for us: each item mapped to a playbook section number (for example 1.9 Routes, 1.11 Checks, 2.3 Steps), as an action.
4. Open questions: for the shop, for the parts on hand (things to measure), and for the owner.
5. Sources: numbered, each tagged [read], [snippet] or [blocked], with URL and date where known.

Return a short summary (under 150 words) as your final message: the file path and the top five findings.
