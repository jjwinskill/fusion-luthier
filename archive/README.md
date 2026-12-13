# Archive

History, not instructions. What came before this repo, and where to find it. Current decisions are in `decisions/`, current method in `playbooks/`. Draft-phase lessons from this material are summarised in `research/E1-draft-phase-lessons.md`; industry practice outranks them [D-009].

## In this folder

| Path | What it is |
|---|---|
| `playbooks-v1/fusion-claude-mcp.md` | The first Claude + Fusion MCP (Model Context Protocol) playbook (12–13 Dec). Research files cite it as "mcp §n". Replaced by `playbooks/fusion/` |
| `playbooks-v1/fusion-guitar-bodies-necks.md` | The first body and neck playbook (12–13 Dec). Cited as "body n.n" or "playbook 1.3". Replaced by `playbooks/body/`, `shop/`, `neck/`; its values moved to `design/parameters.md` |
| `fusion-scripts-v1/` | The scripts that built the unsaved "Untitled" Fusion design on 12 Dec: `s01_outline.py`, `s02_blank_layout.py` (Fender-sized trem routes), `s03a`/`s03b`/`s04` (a T-spline Form fitted to draft 11) and two `.tsm` cages. Reference only: don't rerun them [D-006, D-018] |
| `writing-round-brief.md` | The brief for the 13 Dec writing round that built this repo |

## The sandbox run

**Where:** `~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/` ("the run"). Treat it as read-only. The whole sandbox project is `~/Documents/ci-sandbox/guitar-offset-fly/`.

| In the run | What it holds |
|---|---|
| `TODO.md` | The journal, 25 Oct to 13 Dec 2026 (102 KB): "Now" (dated log), "Done", "Decisions", body, controls, CAD, neck and shop sections. Condensed into `decisions/log/2026-12.md`; its decisions are in `decisions/DECISIONS.md` and `OPEN.md`. Grep it; don't read it whole |
| `build-brief.md` | Josh's build brief of 10 Dec, word for word, with a note of what later changed |
| `brief.md`, `dossier.md`, `report.md`, `vault.md`, `metrics.json`, `offset-fly.json`, `gate2-sheet.png`, `menu-sheet.png` | The 25 Oct creative-iteration run that chose the design [D-001]. `offset-fly.json` is the run brief: scale, pocket, weight limit, horn-index line, pickup positions |
| `agents/`, `rounds/`, `cache/`, `seeds/` | That run's agents, rounds and candidate designs. `agents/dev-1/final_controls.json` is the adopted design, identical to `design/outline/design.json`, with `final_controls.before-*.json` backups. `seeds/` holds the Parker Fly and Slouch Fly fits |
| `editor/` | The outline editor (`server.py`, `index.html`, `rebuild.py`, `extra.py`). `editor/edits/` holds every outline and carve variant: `og_revisited*`, `horn_A`–`horn_D`, `carve_v1`–`carve_v11` |
| `drawings/carve/` | Carve drafts 1–11: `carve_draft.py`, `transfer_fly*.py`, `smooth_top.py`, `design_top.py`, renders, height maps (`maps/`), review packs and reports (`review/`), plan drawings (`plan/`) and the 3D viewer (`viewer/`) |
| `drawings/horn/`, `drawings/controls/` | Horn options A–D and the treble-pinch study; control and jack layouts |
| `drawings/strength/` | The FEA (finite element analysis) strength test; copied to `tools/strength/` |
| `drawings/fusion/` | The Fusion client and scripts; copied to `fusion/` and `archive/fusion-scripts-v1/` |
| `drawings/research/` | The originals of `research/H1` and `H2` |
| `drawings/bridge-compare-*` | The Gotoh versus Jazzmaster comparison sheet (10 Dec), printable at full size |
| `references/fly/`, `references/nitefly/` | Copied to `design/references/`. `references/fly/carve/` (armpit measurements) and `references/fly/controls/` stay here |
| `references/images/` | Josh's reference photos, including **the gold Fly photo `fly-gold-front.webp`** that the outline is checked against [D-031]. Only here |
| `template/` | The guitarshape tool (`core`, `carve`, `hardware`) and its guide |
| `backups/` | Tool and design backups taken before drafts 3–7 |

**Elsewhere in the sandbox:**
- `~/Documents/ci-sandbox/guitar-offset-fly/playbooks/`: the v1 playbooks and research before the move (copies are in this repo).
- `~/Documents/ci-sandbox/shape-tooling/.venv`: the Python environment for the editor, guitarshape, build123d, gmsh, scikit-fem and meshio.
- `~/Documents/ci-sandbox/shape-tooling/references/flyclone/`: the Fly scan model and height maps (private comparison only [D-013]).
- A private 3D viewer page of the drafts: https://claude.ai/artifact/2qYEuzLrKmaD5dHo6uCmRb, rebuilt by `drawings/carve/export_viewer.py`.

## Running the old tools (only if ever needed)

From the run's own notes (TODO, "How to run things"). Run everything from the run folder.

- **Outline editor:** start the `outline-editor` preview in `~/Documents/ci-sandbox/guitar-offset-fly/.claude/launch.json` (port 8765), or run `~/Documents/ci-sandbox/shape-tooling/.venv/bin/python editor/server.py` and open http://localhost:8765. `editor/README.md` explains the controls.
- **Rebuild and check a design:** `~/Documents/ci-sandbox/shape-tooling/.venv/bin/python editor/rebuild.py editor/edits/<name>.json --flat`. Adding `--adopt` makes it the run's current design (`agents/dev-1/final_controls.json`) and backs up the old one. It does **not** touch this repo: copy a change into `design/outline/design.json` only through P7, and log it.
- **3D carve viewer:** the `carve-viewer` preview in the same `launch.json` (port 8766).
- **Control-layout scripts:** `drawings/controls/`. **Fly carve measurements:** `references/fly/carve/armpit.py`.
- **Strength test:** `tools/strength/horn_test.py` in this repo still imports from the run (`template/`, `editor/extra.py`) and writes its results there. Run it with the shape-tooling Python; `DESIGN=<edit name>` picks the outline from `editor/edits/`.

**Don't** reuse the editor's carve values (`design.json` `carve`, check C-3 in `decisions/OPEN.md`), the old trem route sizes (C-5) or `hardware.py`'s tilted pocket floor (C-4).
