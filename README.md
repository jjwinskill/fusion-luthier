# fusion-luthier

**Claude + Autodesk Fusion for designing and building electric guitars.**

This repo teaches Claude to work as a guitar-design partner. It drives Autodesk Fusion through Fusion's MCP (Model Context Protocol) server to build a parametric body and neck. It prepares files a CNC (computer numerical control) shop can cut. Then it coaches the hand build: neck, frets, finish, wiring and set-up. The knowledge lives in playbooks built from research, so Claude follows tested procedures rather than guessing from general training.

The first guitar built with it, the **offset fly**, is in `projects/offset-fly/`. It's an offset body in the spirit of the Parker Fly, with a carved alder top, a Gotoh two-point vibrato and two P-90 pickups.

## What's inside

| Part | Where | What it does |
|---|---|---|
| **The plugin** | `plugins/fusion-luthier/` | An installable Claude Code plugin: a skill, the playbooks, the research and the tools |
| **Playbooks** | `plugins/fusion-luthier/playbooks/` | About 35 numbered procedures (P0–P34), routed from plain requests: "move this outline point", "the parts arrived", "get the files ready for the shop", "how do I finish it?" |
| **Research** | `plugins/fusion-luthier/research/` | Five rounds of sourced research, each finding tagged to its source, with a register of what later rounds superseded |
| **Tools** | `plugins/fusion-luthier/tools/`, `fusion/` | A Fusion MCP client, read-only state and inspection checks, and a finite-element strength test for horn thickness |
| **Projects** | `projects/<guitar>/` | One folder per guitar: its brief, status, decisions, parameters, outline, parts and shop files |

## How it works

1. **Ask in plain words.** `playbooks/INDEX.md` maps the request to a procedure.
2. **Follow the procedure.** Each step ends on a check that's either passed or not. Every number comes from the project's `design/parameters.md`, and every claim carries a source tag.
3. **Learn what's missing.** When a request isn't covered, the learning loop (P32) researches it, professional sources first, writes a research note, updates the playbook and logs the change. The next session already knows.
4. **Keep decisions in files.** Settled decisions, open questions with "deferred until", and a dated log, so a fresh session picks up exactly where the last one stopped.

## Install the plugin

In Claude Code:

```
/plugin marketplace add jjwinskill/fusion-luthier
/plugin install fusion-luthier@fusion-luthier
```

Then enable Fusion's MCP server under Preferences > General > API in Autodesk Fusion. The plugin expects it at `http://127.0.0.1:27182/mcp`. Ask Claude to start a new guitar project (P1), and it copies the project template into your working folder.

## Status

As of December 2026, the research and playbooks are done, and the offset fly's outline, hardware layout and strength checks are settled. Next comes the scripted rebuild in Fusion, then the CNC cut and the hand build. Progress is in `projects/offset-fly/STATUS.md`.

## Sources

The playbooks draw on:
- Autodesk's documentation and Fusion API reference;
- StewMac's guides;
- makers' drawings (Gotoh and others);
- professional builders and production write-ups (PRS, Gibson, Taylor, Fender Custom Shop and others);
- Jeff Strater's CC BY-SA parametric guitar for Fusion;
- the standard building books (Melvyn Hiscock, *Make Your Own Electric Guitar*; Martin Koch, *Building Electric Guitars*).

Each playbook step cites its source. The research notes summarise these sources in our own words; the books and downloaded files aren't included.

## Licence

MIT. See `LICENSE`.
