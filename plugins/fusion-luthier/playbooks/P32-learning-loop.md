## P32. The learning loop: a request no procedure covers

**When:** Josh asks for something with no row in `playbooks/INDEX.md`, or a procedure doesn't cover his case.
**Reads:**
- `playbooks/INDEX.md`;
- `playbooks/README.md` (format and precedence);
- `research/README.md` (IDs, superseded register);
- `<project>/decisions/`.

The point of this loop is that Claude learns something once, writes it down, and every future session can then do it.

1. **Restate the request and clarify it first.** Say it back in one line. Ask about any word that could mean two things ("matching" what: the cover, the wood, the Fly?; "the arm": the bass horn or the vibrato arm, `<project>/design/parameters.md` "Words"). Check it against `<project>/decisions/DECISIONS.md`: if it would change the look, a settled decision or the cut files, say which D-numbers it touches and ask Josh before researching method.
   Done when: Josh has confirmed the restated request, and any decision it touches is named.
2. **Search before researching.** Grep the topic and its synonyms in `playbooks/`, `research/`, `<project>/decisions/` and `library/*.txt` (Hiscock and Koch). Git ignores `library/`, so on a fresh clone it's empty: ask Josh to copy the books in.
   Done when: you've either found it (written in the research but missing from a playbook: go to step 7) or confirmed nothing covers it.
3. **Sort the question.** Give it every label that fits; a request is often both a decision and a method question:
   - **Josh's decision:** put it to him with its trade-offs, and log it in `<project>/decisions/OPEN.md`. Don't research the choice itself.
   - **The shop's call** (CAM (computer-aided manufacturing), hold-down, tools): add it to `playbooks/shop/questions.md` (P19).
   - **A settled topic:** keep the decision. Report any conflict as a check in OPEN.md.
   - **CAD (computer-aided design) or guitar-building method:** continue, for the method part only, once any decision label above is answered or logged.
   Done when: the question has its labels, and each label's action is done or started.
4. **Size it, then tell Josh the plan in one line:** the question, roughly how many web calls (15–30 for a narrow question), and whether files will be downloaded. Free public downloads are approved [D-015].
   - **Large scope: ask first and wait** [D-068]. That's any job expected to use more than 2% of the weekly plan limit. Rough guide, measured on 13 Dec 2026: one research agent of about 40 web calls costs about 0.3–0.5% of the weekly limit, so more than about four such agents at once, or a multi-file restructure, is large. Measure each job and update this line.
   - Read the weekly percentage with the usage tool (`get_usage`, where the app offers it) before and after. Report the actual cost.
   Done when: for a small job, the line is sent (then proceed unless he redirects); for a large job, Josh has said yes.
5. **Research, professional sources first,** in this order (`research/E-round-brief-common.md`):
   1. makers' documents and drawings;
   2. Autodesk Help, the API reference, and the MCP server's own `apiDocumentation` read;
   3. the books in `library/`, StewMac, luthier schools and the trade press;
   4. working professional builders;
   5. hobby forums, only where a professional speaks, or labelled as anecdote.

   Read in full where you can, and tag each source [read], [snippet] or [blocked]. Put downloads in `research/downloads/<id>/<name>/`, which git ignores. Record each file's name, URL and size, and never run anything from a download.
   Done when: each claim you'll use has a tagged source, or is marked `[judgement]`.
6. **Write a research note:** `research/<ID>-<slug>.md`, with the next free F-number (F1, F2…). Its sections:
   - the question;
   - a summary;
   - findings, each with an ID (`F1-1`, `F1-2`…);
   - playbook text, ready to paste;
   - open questions;
   - sources.

   Add a line for it to `research/README.md`.
   Done when: the file exists and README lists it.
7. **Update the playbook.** Write the step or procedure in the format of `playbooks/README.md`, tagged with finding IDs.
   - If it contradicts an existing step, replace that step, and record the old one with the reason in the superseded register.
   - A new kind of request gets the next free P-number in the registry, and a row in `playbooks/INDEX.md`.
   - If the change touches this guitar's numbers, update `<project>/design/parameters.md`.

   Done when: an agent reading only `playbooks/INDEX.md` and that file could do the job.
8. **Log it** in `<project>/decisions/log/YYYY-MM.md`: the date, what changed, why, and the finding IDs. If it changes what's next, update `<project>/STATUS.md`.
   Done when: the log entry exists.
9. **Report to Josh:** what you found, what changed in which file, and any decision he now needs to make. Anything that would change a settled decision waits for his say-so.
   Done when: he has the report.

**Our own discoveries:** when a script or test teaches us something (an API quirk, a test result), record it as `[tested YYYY-MM-DD]` in the playbook step and in `research/A3-live-checks.md`.
