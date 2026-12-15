# fusion-luthier

Claude plus Autodesk Fusion for designing and building electric guitars. Claude drives Fusion through its MCP (Model Context Protocol) server, guided by playbooks built from research. The guitar is then cut on a 3-axis CNC (computer numerical control) router and finished by hand. Josh owns this repo; each guitar he builds is a project in it.

## Paths

- **Core** = `plugins/fusion-luthier/`. That folder is also the installable Claude Code plugin. Paths in the playbooks such as `playbooks/…`, `research/…`, `tools/…` and `fusion/…` are relative to it.
- **`<project>`** = the active guitar's folder, `projects/<name>/`. Today the only active project is `projects/offset-fly/`; use it unless Josh names another.
- **Never tracked:** `projects/_scratch/` (test projects, such as the Telecaster accuracy test), `library/` (Josh's books, as PDFs and searchable text) and `private/` (correspondence, contacts).

## Every session

1. **Start with P0** (`playbooks/session.md`). Read `<project>/PROJECT.md` and `<project>/STATUS.md`, then match Josh's request in `playbooks/INDEX.md`.
2. **Do the procedure the index names.** Read only that procedure, plus the parameters and decisions it touches.
3. **Request not in the index:** run the learning loop, P32 (`playbooks/P32-learning-loop.md`). For a job expected to use more than 2% of the weekly plan limit, ask Josh first [D-068].
4. **Before you stop:**
   - log what happened (`<project>/decisions/log/`);
   - rewrite `<project>/STATUS.md`;
   - run `scripts/privacy-check.sh` after staging (it must pass; see `docs/publishing.md`);
   - then commit and push. Josh has given a standing OK for both in this repo [D-069].

## Where things live

| What | Where |
|---|---|
| The guitar's brief and its own rules | `<project>/PROJECT.md` |
| Its numbers | `<project>/design/parameters.md`, the one place a value lives. Cite parameters by name |
| Its decisions | `<project>/decisions/DECISIONS.md` (settled); `<project>/decisions/OPEN.md` (Josh's pending calls, with "deferred until"); `<project>/decisions/log/` |
| Its outline, references, parts, shop files and Fusion state | `<project>/design/`, `<project>/parts/`, `<project>/shop/`, `<project>/fusion/` |
| Method | `playbooks/`: start at `playbooks/INDEX.md`; conventions and the P-number registry are in `playbooks/README.md` |
| Evidence | `research/`, with IDs and the superseded register in `research/README.md`. Josh's books are in `library/`: grep them and cite pages |
| Scripts and tools | `fusion/` (the client, checks and build scripts); `tools/strength/` (FEA, finite element analysis) |
| New guitar | P1 copies `project-template/` (in the core) to `projects/<name>/` |
| Repo history | `archive/`: the old playbooks, the review and writing notes, and a pointer to the old sandbox run |

## Rules

- **Settled decisions hold.** If you find a conflict, raise it in `<project>/decisions/OPEN.md` as a check, and keep working to the decision. Respect every "deferred until". Josh can change any decision himself (P33).
- **Professional practice leads.** Makers, Autodesk, StewMac, established builders and the standard books outrank our own past lessons. One hobby report is one data point.
- **Fusion is Josh's.** He decides every shape; Claude builds freeform shapes from his description by script (the dome: D-108), scripts the numeric work and runs checks, and he judges the result in 3D. Fusion is his view: he edits through Claude (rule 19). Save, close or export in Fusion, or send anything to a shop, only when Josh says so. Use the MCP for modelling only: its `purchase` feature stays unused.
- **Free tools.** Free software only, and no hired modellers. Parts, wood and any outside help are Josh's call.
- **Sourcing first.** No part sets the design until it's been sourced through P35 (`playbooks/sourcing.md`), with live, dated stock evidence from sellers in the buyer's country, never from memory. The design may depend on Tier 1–2 parts; Tier 3–4 needs Josh's explicit OK [D-081, D-082].
- **Public repo.** Shop and contact names, correspondence, third-party photos, books and downloads stay out of git (`docs/publishing.md`).
- **Working with Josh:** `docs/working-with-josh.md` holds the full rules, numbered, with their reasons. A "rule n" anywhere in the repo means that file's number. The short form:
  - write each decision to a file in the same turn it's made;
  - restate before building: which is the model and which is the copy;
  - show true-scale pictures, each labelled with its design version;
  - get a fresh-eyes review before calling a shape fixed (P16);
  - raise decisions at the stage they belong to;
  - say which options were already tried;
  - read the books and files Josh provides, and don't comment on where the copies came from.

## Fusion

Start Fusion and open the design. Enable the MCP under Preferences > General > API, then start Claude in this folder. The server is set in `.mcp.json`. Set-up and troubleshooting: P2 and P30.
