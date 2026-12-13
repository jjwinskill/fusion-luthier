# Writing round (13 Dec 2026): shared brief for writers W1 to W5

## Goal

Josh wants playbooks that a **fresh Claude session can act on**. With nothing but this repo, an agent should know exactly what to do when he says, for example:
- "what's next?";
- "move this line";
- "try this part";
- "thin the arm";
- "start a new guitar";
- "how do I finish it?".

It should work from the playbooks, not from training data alone. The scope runs from modelling in Autodesk Fusion, through the CNC (computer numerical control) cut at a commercial 3-axis wood shop, to building and finishing the guitar by hand. It's Josh's first guitar from scratch. Shop and CNC set-up details are the shop's business, so keep them light: a short question list and a clean file package.

## Rules for writers

- **Repo root:** `~/Documents/dev/fusion-luthier`. Read `playbooks/README.md` first. It sets the procedure format, the tags, the file sizes, precedence, the writing style and the **procedure registry** (which P-number goes in which file). Follow it exactly.
- **Write only the files your brief assigns.** If something belongs in another writer's file, put it in your final message as a hand-off note.
- **Ready-made drafts exist.** Each research report from round E (`research/E1`–`E6`) and `research/E2-coverage-audit.md` §3 has a "Playbook text, ready to paste" section. Use those as the base. Fill gaps from earlier research (A0–D2, H1, H2) and from the old playbooks in `archive/playbooks-v1/`. Check E2 §2.2 for findings marked (ii), changed by a later round, or (iii), missing: every (iii) in your area must land in your files, or be named in your final message with the reason.
- **Books:** `library/*.txt` holds Melvyn Hiscock's *Make Your Own Electric Guitar* and Martin Koch's *Building Electric Guitars*, as text with `=== PAGE n ===` markers. Grep them; never read them whole. Cite `[Hiscock p.n]` / `[Koch p.n]` and write in your own words.
- **Old run folder** (journal and history): `~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/`. `TODO.md` there is a long journal; grep it.
- **Values:** this guitar's values live only in `design/parameters.md`, which W5 is writing now. Refer to them by parameter name (`pocket_d`, `stud_y`, `r_ball`…). If you need a parameter that may not exist yet, use a clear name and list it in your final message for W5.
- **Research only, no Fusion.** Don't run `fusion/lib/fusion_mcp.py` or touch Fusion. Writing only.
- **Style:** plain English, short sentences, imperative steps, each ending on a checkable "Done when". Spell out acronyms at their first use per section. Metric first.
- **Tag every sourced step.** Unsourced advice is `[judgement]`.

## State of the build, 13 Dec

**Settled (don't reopen):**
- the outline: horn C, in `design/outline/`;
- the horns, the controls and side jack, and the neck angle (1° on the heel, flat pocket floor);
- Gotoh 510TS-FE1 with the 37 mm block, standard P-90 soapbars, CTS pots, a 3-way mini toggle;
- the headstock is Josh's own design (never Parker or Fender shapes);
- no test cuts or MDF (medium-density fibreboard).

**Open:**
- **pocket depth vs pitch:** deferred until the rebuild; don't push it;
- **does the neck get any CNC, or is it all by hand?** Josh's brief says "I'm making the neck myself"; the old plan had the CNC cut some features;
- **the finish type;**
- **the flip and back cut:** pinned, opened only when Josh raises it.

**Other facts:**
- **No hardware bought yet.** The parts gate: measure before cut files go out.
- **Fusion work restarts as a rebuild** in a new, saved document, from the outline.
- **The outline may still change,** for example a thinner arm after strength tests (`tools/strength/`).

**How we work:**
- Josh sculpts the dome in Fusion's Form workspace. Claude scripts the numeric work, checks and coaches.
- Never save, close or export without Josh's say-so.
- Industry practice outranks our draft-phase lessons.
- The learning loop (P32) handles anything not covered.

## Your final message (under 200 words)

- the files written, with line counts;
- which E2 (iii) findings in your area you didn't place, and why;
- hand-off notes for other writers;
- parameters you need W5 to add;
- conflicts you found between sources, and how you resolved them or left them for Josh.
