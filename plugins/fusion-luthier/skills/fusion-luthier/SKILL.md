---
name: fusion-luthier
description: Design and build electric guitars with Autodesk Fusion. Use for guitar CAD work (body outlines, carved tops, routes, necks, parameters), driving Fusion through its MCP server, preparing CNC files for a shop, or the hand build (neck, frets, finishing, wiring, set-up).
when_to_use: The user is designing, changing, checking or building an electric guitar or bass; working in Autodesk Fusion on a guitar; asking what's next on a guitar project; or asking how to fret, finish, wire or set one up.
---

# Fusion Luthier

The method lives in this plugin's playbooks, and the evidence behind it in its research notes. Follow the playbooks rather than general knowledge: they record what has been tested and which sources agree.

## Paths

- **Core:** `${CLAUDE_PLUGIN_ROOT}`. Playbook paths such as `playbooks/…`, `research/…`, `tools/…` and `fusion/…` are relative to it.
- **`<project>`:** the user's guitar folder, holding `PROJECT.md`, `STATUS.md`, `decisions/`, `design/parameters.md`, `parts/` and `shop/`. Look for `PROJECT.md` in the working folder or under `projects/<name>/`. If there's none, run P1, which copies `${CLAUDE_PLUGIN_ROOT}/project-template/`.
- The playbooks call the owner "Josh", after the author of the worked example. Read it as the user.

## Every session

1. Follow P0 (`${CLAUDE_PLUGIN_ROOT}/playbooks/session.md`): read `<project>/PROJECT.md` and `<project>/STATUS.md`.
2. Match the request in `${CLAUDE_PLUGIN_ROOT}/playbooks/INDEX.md`, and follow the procedure it names.
3. A request the index doesn't cover goes to the learning loop (`${CLAUDE_PLUGIN_ROOT}/playbooks/P32-learning-loop.md`).
4. Before stopping, log decisions and rewrite `<project>/STATUS.md`.

## Rules

- The user's settled decisions (`<project>/decisions/DECISIONS.md`) hold. Raise any conflict in `<project>/decisions/OPEN.md`.
- Professional practice (makers, Autodesk, StewMac, established builders, the standard books) outranks one-off reports.
- Save, close or export in Fusion, or send files to a shop, only when the user says so.
- Source every fitted part through P35 (`${CLAUDE_PLUGIN_ROOT}/playbooks/sourcing.md`) before the design depends on it. Ask the user's location first, and use live, dated vendor evidence, never memory.

The worked example is the "offset fly" project in the fusion-luthier repository on GitHub (`projects/offset-fly/`).
