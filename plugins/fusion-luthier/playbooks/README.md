# Playbook conventions

This is how playbooks in this repo are written and changed. Read it before writing or editing any playbook, including updates made through the learning loop (P32).

## What a playbook is

A playbook holds **method**: the steps an agent follows, and the reference facts those steps need. Other things live elsewhere:

| What | Where |
|---|---|
| This guitar's values | `<project>/design/parameters.md` |
| Decisions, settled and open | `<project>/decisions/` |
| Where the build stands now | `<project>/STATUS.md` |
| Research | `research/` |
| Mapping a request to a procedure | `playbooks/INDEX.md` |

Each playbook file does **one job** and stays at most 250 lines. Split a file that grows past that by branch, so an agent reads only the procedure it needs.

## Procedure format

```markdown
## P<n>. <Title, the job in a few words>

**When:** <Josh's words or the situation that triggers it, one line per distinct case>
**Reads:** <files and parameters this procedure needs>

1. <Imperative step.> [tag]
   Done when: <a condition the agent can check: a number, a file that exists, a check that passes>
2. …

**Log:** <what to write in decisions/log/ and STATUS.md when it's finished>
```

- Every step ends on a **Done when** that the agent can verify: a measurement, a check result, a file, or Josh's stated yes. Avoid vague endings ("understanding reached").
- Write steps as the positive action. Keep "never" lines for hard guardrails, and pair each one with what to do instead.
- Reference material (tables, numbers, rules) sits under its own heading beside the procedure that uses it. If only some branches need it, move it to its own file and point to it.

## Tags

Each step or fact that rests on a source carries a tag:

| Tag | Meaning |
|---|---|
| `[B1·3]` | Source 3 in `research/B1-*.md` |
| `[B1-D3]` | Finding ID from `research/README.md`'s scheme |
| `[Hiscock p.212]` / `[Koch p.88]` | Page of a book in `library/` (the PDF's page number) |
| `[tested 2026-12-13]` | Checked on Josh's Fusion. Record it in `research/A3-live-checks.md` too |
| `[D-012]` | Decision ID in `<project>/decisions/DECISIONS.md` |
| `[judgement]` | No source gives it; say so plainly |

Cite a specific source or finding, not a bare report section. Cite a research report's own procedures with a section mark, `[E6 §P5]`, so they never look like our P-numbers. Where a value belongs to this guitar, cite the parameter name (`pocket_d`), not the number. The number lives only in `<project>/design/parameters.md`. Generic method numbers from a source (cutter sizes in general, the set-up figures sources give) may stay, with their tags.

## Precedence

1. **Settled decisions** (`<project>/decisions/DECISIONS.md`) hold. A playbook that conflicts with one raises it in `<project>/decisions/OPEN.md` and leaves it unchanged.
2. **Professional and industry practice** (makers, Autodesk, StewMac, established builders, the standard books) outranks our own past lessons from drafts 1–11.
3. A single hobby build report is one data point. Label it as such.

## Writing

- Plain English, short sentences.
- Spell out each acronym at its first use in each section, for example "CNC (computer numerical control)".
- Metric first, inches in brackets where the source is imperial.
- Write for an agent that has read only `CLAUDE.md`, `<project>/STATUS.md`, `playbooks/INDEX.md` and this one file.
- **Paths:** core paths (`playbooks/…`, `research/…`, `tools/…`, `fusion/…`) are relative to the plugin root, `plugins/fusion-luthier/` in the repo (`${CLAUDE_PLUGIN_ROOT}` when installed). Project paths start with `<project>/`, meaning the active guitar's folder (`projects/<name>/` in the repo). The sandbox run, outside the repo (`archive/README.md` points to it), holds the old editor and drafts 1–11.

## Changing a playbook

- Replace a step that's wrong. Keep one version only.
- Record the old version and the reason in the **superseded register** in `research/README.md`.
- A new kind of request gets a row in `playbooks/INDEX.md` and the next free P-number below.
- Log every change in `<project>/decisions/log/YYYY-MM.md`.

## Procedure registry

| P | Job | File |
|---|---|---|
| P0 | Start a session: where are we, what's next | `playbooks/session.md` |
| P1 | Start a new guitar project | `playbooks/new-project.md` |
| P2 | Set up Fusion and its MCP (Model Context Protocol) server | `playbooks/fusion/setup.md` |
| P3 | Any change Claude makes in Fusion (the working loop) | `playbooks/fusion/working-loop.md` |
| P4 | Coach Josh through a Fusion dialog | `playbooks/fusion/working-loop.md` |
| P5 | Tweak the dome (after any Form edit) | `playbooks/body/dome-crease-edges.md` |
| P6 | Change the crease or scoop | `playbooks/body/dome-crease-edges.md` |
| P7 | Move outline lines or points | `playbooks/body/changes.md` |
| P8 | Strength: is it strong enough, can the arm or horn be thinner | `playbooks/body/checks.md` |
| P9 | Add or remove a belly cut or forearm bevel | `playbooks/body/changes.md` |
| P10 | Add or remove a pickup or a control | `playbooks/body/changes.md` |
| P11 | Try a different part (bridge, pickups, jack, tuners) | `playbooks/body/changes.md` |
| P12 | Change scale, thickness or wood | `playbooks/body/changes.md` |
| P13 | Does this part fit? | `playbooks/body/checks.md` |
| P14 | Run the checks (before any export) | `playbooks/body/checks.md` |
| P15 | Weight and balance | `playbooks/body/checks.md` |
| P16 | Show me, compare with the Fly, get fresh eyes | `playbooks/fusion/inspection.md` |
| P17 | Parts arrived, or Josh measured something | `playbooks/parts.md` |
| P18 | Get the files ready for the shop | `playbooks/shop/export-package.md` |
| P19 | What do we ask the shop? | `playbooks/shop/questions.md` |
| P20 | The shop gave feedback | `playbooks/shop/after-feedback.md` |
| P21 | Design or change the neck | `playbooks/neck/model.md` |
| P22 | Neck files for the CNC (optional: see `<project>/decisions/OPEN.md`) | `playbooks/neck/cnc.md` |
| P23 | Make full-size templates | `playbooks/neck/templates.md` |
| P24 | Shop day: the body's off the machine | `playbooks/after-the-cut/README.md` |
| P25 | Build, finish, fret, wire, set up | `playbooks/after-the-cut/` (its README routes) |
| P26 | Fit the neck, drill the neck holes | `playbooks/after-the-cut/assembly-setup.md` |
| P27 | Drill the hand-drilled holes (jack, wire channels, ground) | `playbooks/after-the-cut/electronics.md` |
| P28 | Stock and flip geometry (pinned: only when Josh opens it) | `playbooks/shop/export-package.md` |
| P29 | The timeline's broken, everything's red | `playbooks/fusion/recovery.md` |
| P30 | Claude can't reach Fusion, or Fusion updated | `playbooks/fusion/recovery.md` |
| P31 | Save a version, go back to an earlier one | `playbooks/fusion/save-export.md` |
| P32 | Anything not covered: the learning loop | `playbooks/P32-learning-loop.md` |
| P33 | Log a decision, Josh changed his mind | `playbooks/decisions.md` |
| P34 | Build or rebuild the body in Fusion, stages S1–S15 | `playbooks/body/method-timeline.md` |
| P35 | Source a part: choose, check stock, rate the tier, name a backup, order waves | `playbooks/sourcing.md` |
| P36 | Visualise finish options; get a model of each hardware part | `playbooks/fusion/finishes.md` |
| P37 | Make a cutting program: a roughing pass or a CAM draft for a known machine | `playbooks/shop/export-package.md` |
