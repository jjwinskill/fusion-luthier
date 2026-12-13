# A1: Fusion MCP servers (official and community)

Researcher slice A1 for the playbook "Using Claude with Fusion's MCP server". Written 12 Dec 2026. Every claim carries a source number (see Sources at the end). UNVERIFIED marks anything I could not confirm from a primary or first-hand source.

Access note: every autodesk.com blog and campaign page returned HTTP 403 to automated fetches, so for those pages I only had search-engine summaries. Those claims are marked "(via search summary)". Autodesk's help pages (help.autodesk.com) and Autodesk Platform Services (APS) blog fetched fine. I did not contact the local Fusion server; for the live tool schema I used the sibling file `A0-fusion-mcp-tools-list.md` (captured on Josh's Mac the same day).

---

## Key findings (do's and don'ts)

MCP (Model Context Protocol) is the open protocol Claude uses to call tools on a server; here the server lives inside the Fusion desktop app.

**Do**
- **Do use Autodesk's official local server for this project.** It is documented, local-only, needs no add-in, and exposes the whole Fusion Python API (application programming interface) through one `script` feature type [1][2][A0]. Community servers mostly add typed wrappers around the same API (table below); none is needed for a guitar body.
- **Do start Fusion, open the design, and only then start the Claude session.** The server runs only while Fusion is open [1], commands fail with no document or workspace open [3], and Claude Code loads MCP tools at session start, so a session started before Fusion won't see them [18].
- **Do click Apply after ticking the Preferences box.** A third-party bridge author reports the setting is discarded if the dialog is closed or Fusion restarts without Apply, and the port can stay closed while the box looks ticked [14][15].
- **Do keep the model in one parametric script file on disk and run it through a tiny loader**, not pasted into chat. Every size is a user parameter; rerun on change [18]. This is the most consistent pattern among people using Claude with the official server [16][17][18].
- **Do use `readOnly: true` for inspection scripts.** They run even while a command dialog is open; modifying scripts are refused while a dialog is open [A0][17].
- **Do verify after every change with numbers and a screenshot.** Read back parameters, timeline health and body volumes with a read-only script, then take a screenshot from a fixed direction; screenshots cannot prove clearances or dimensions [16][17].
- **Do treat "success" carefully.** The server often returns transport success with an inner `success: false`; `isError` is not set consistently. Parse the inner JSON (JavaScript Object Notation) [16].
- **Do make one script equal one undo step**, so "undo that" is one `fusion_mcp_update` undo [17]. A script that raises is rolled back whole [18].
- **Do keep prints small.** One user reports the server caps returned output at 1 MiB, apparently cumulative for the Fusion process; after that, scripts still run but return empty output. Workaround: also write output to a file and read it back [17]. UNVERIFIED by Autodesk.
- **Do split long jobs.** Claude Code fails an HTTP (Hypertext Transfer Protocol) MCP call with no response for 5 minutes by default (`CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT`) [10]; users report STEP export and interference checks can outlast the call while Fusion keeps working. Don't rerun; check with a follow-up read-only script [17][18].
- **Do guard the document.** Have the build script refuse to run unless the active document has the expected name, so a rebuild never wipes another design [17][18].

**Don't**
- **Don't call `featureType: "purchase"`.** It opens Fusion's in-app Purchase Manager (subscriptions, extensions, Flex tokens) and requires a `userConfirmedOpenPurchaseManager` flag [A0]. On the Personal tier, buying Flex tokens moves you to the commercial version of Fusion (via search summary) [30].
- **Don't add the server as a "custom connector" URL in Claude Desktop or claude.ai.** claude.ai connectors connect from Anthropic's servers, which cannot reach localhost or private addresses [10][13]. In Claude Desktop, install the "Autodesk Fusion" entry from the connector directory instead [1].
- **Don't install "Autodesk Fusion Data MCP Server"** by mistake; it is a separate cloud server for hubs/projects/folders, added by URL with OAuth (Open Authorization) sign-in [1][4].
- **Don't open or terminate command dialogs from scripts.** One user's Fusion exited right after a script opened an Extrude dialog and another terminated it [17].
- **Don't rebuild from scratch over a hand-edited model.** Edit by name, not by timeline index, and undo a failed rebuild rather than setting the value back, because a broken rebuild doesn't heal [17].
- **Don't send a script without a top-level `def run(_context: str):`.** One tester found a payload without it re-ran the previous script's `run` [16].
- **Don't save, close or export unless Josh asks.** The tool description itself says documents should not be saved unless the user explicitly asks [A0][16].
- **Don't expect organic or sculpted shapes to come out right from prompts.** Reports agree that prismatic, dimensioned parts work and freeform shapes don't (see Experience reports).

---

## Setup steps

### In Fusion (once)
1. Preferences > General > API > tick "Fusion MCP Server (runs locally on this device)", then click Apply and OK [1][14][15].
2. Default port 27182; endpoint `http://127.0.0.1:27182/mcp`; transport Streamable HTTP. The port can be changed in Preferences; clients must match [1].
3. If the checkbox or port field is missing, update Fusion; only recent releases have it [3].
4. Open a design before connecting [1][3].

### Claude Desktop (Autodesk-documented)
1. Settings > Connectors > Add > Browse connectors, search "Fusion", install **Autodesk Fusion** ("Create, modify, and inspect CAD geometry in Fusion"). No URL needed [1].
2. Verify: Settings > Connectors > Autodesk Fusion > "Tool permissions" list is populated. Empty means no connection; start Fusion, enable the server, then quit and restart Claude Desktop [1][3].
3. Test prompt from Autodesk: "Create a 10 mm cube." [1]
4. How it works under the hood: the directory entry is an MCPB (MCP Bundle, Claude Desktop's local extension format) that runs Node.js and wraps the `mcp-remote` package as a stdio-to-HTTP proxy to `http://127.0.0.1:<port>/mcp`, with a user-configurable port (default 27182). Source is a public mirror of the bundle whose manifest names Autodesk as author [9]; it matches Autodesk's own statement that Claude Desktop needs a small local proxy because it doesn't connect to local HTTP servers directly (via search summary) [6]. Practical consequence (my inference): it works only in the Claude Desktop app, not claude.ai in a browser or mobile; a vendor review says the same [29].

### Claude Code (not in Autodesk's docs)
Autodesk's connecting page covers Claude Desktop, Cursor and VS Code (Visual Studio Code) and says other clients should use the same URL and their own MCP docs [1]. Claude Code's documented syntax for an HTTP server is `claude mcp add --transport http <name> <url>` [10]. Two independent users run the official server this way [17][18]:

```bash
claude mcp add --transport http --scope user fusion http://127.0.0.1:27182/mcp
```

- Scopes: `local` (default, this project, stored in `~/.claude.json`), `project` (shared `.mcp.json`, needs approval), `user` (all projects) [10]. In `.mcp.json`, an entry needs `"type": "http"`; a `url` without `type` is read as a stdio server and rejected [10].
- Verify with `claude mcp list` or `/mcp` [10].
- Don't use `claude mcp add --web`: it only takes `https://` addresses, and claude.ai connectors connect from Anthropic's servers; the docs' fix for that error is `--transport http` [10].
- The Claude Desktop directory connector does not carry over: claude.ai connectors reach Claude Code from claude.ai, and the Fusion connector is a local desktop extension [9][10]. Whether the Claude desktop app's own local Code sessions receive desktop extensions in-process is UNVERIFIED; adding the server with `--transport http` avoids the question.
- Screenshots: Claude Code shows MCP image results inline and also saves the full-resolution PNG (Portable Network Graphics) to the session's `tool-results` folder (v2.1.283+) [10]. Text results over 25,000 tokens (`MAX_MCP_OUTPUT_TOKENS`) or 50,000 characters are saved to a file instead of shown inline [10].
- If the tools don't load, the server still answers plain HTTP: `initialize`, keep the `MCP-Session-Id` header, send `notifications/initialized`, then `tools/call` [14][18].

### Other clients (Autodesk-documented)
- Cursor: `~/.cursor/mcp.json` with `{"mcpServers": {"autodesk-fusion": {"url": "http://127.0.0.1:27182/mcp"}}}`; use Agent mode [1].
- VS Code: `.vscode/mcp.json` with top-level `servers` and `"type": "http"`; a `mcpServers` block is silently ignored; use Copilot Chat Agent mode [1][3].

---

## Tools and limits

### Tools as served on Josh's Mac (12 Dec 2026)
From the verbatim `tools/list` capture [A0], cross-checked with two independent write-ups from Aug 2026 [14][16]. There are **four** tools, not three:

| Tool | What it does |
|---|---|
| `fusion_mcp_read` | `queryType`: `licensing` (licence summary, extensions, Flex tokens), `projects`, `document` (`search` / `open` / `recent`), `apiDocumentation`, `screenshot`, `activeCommand` [A0] |
| `fusion_mcp_execute` | `featureType`: `script` (Python `def run(_context: str):` or TypeScript; `print()` output returned; optional `readOnly`, enforced), `document` (`open` by file id / `close` / `save`), `purchase` (opens Purchase Manager) [A0][16] |
| `fusion_mcp_update` | `featureType` `undo` or `redo`; returns `canUndo`/`canRedo`; may fail during previews or interactive commands [14][16] |
| `fusion_mcp_electronics_read` | Read-only view of Fusion Electronics data (49 entity types); needs an active Electronics document [A0][14]. Irrelevant for the guitar body. |

Server identity reported by testers: "MCP Server Adapter 1.0.0", negotiating protocol `2024-11-05` [14][16]. Autodesk says tools are discovered at connect time and may change between releases [2][4], which explains differences between write-ups.

**Screenshot:** `direction` = `current`, `front`, `back`, `top`, `bottom`, `left`, `right`, or four `iso-*` corners; `width`/`height` 32 to 4096 px; anti-aliasing and transparent background default on [A0][14]. A direction change alone doesn't guarantee the whole model is framed; one tester fits the camera in a script first [16].

**`apiDocumentation`:** required `searchPattern` (a regular expression over class/member names); optional `apiCategory` (`class`, `member`, `description`, `all`) and `filter` (dotted namespace, for example `adsk.fusion.ExtrudeFeatures`) [A0][16]. Reports conflict: one Windows tester (Aug 2026) got results, capped at about five matches per query, and advises finding the class first, then querying the member with a class filter [16]; one Mac user on Fusion 2706.x reports it "returns no text" and learns signatures from `obj.__doc__` / `help()` in a read-only script instead [17]. Our empty result may be a missing `searchPattern`, or the same Mac behaviour. See Open questions.

### Documented and reported limits
- Desktop only; not the Fusion web client [2]. Fusion must be running; local-only, no authentication [2][4].
- A document or workspace must be open or commands don't execute [3].
- Workspaces: Autodesk documents no workspace restriction. Testers verified parametric modelling (sketches, extrudes, patterns, fillets, shells, holes, components, joints, revolve, loft, sweep, physical properties, interference); simulation only partly; CAM (computer-aided manufacturing), mesh conversion, drawings and sheet metal untested [16].
- Timeouts and script size: none documented by Autodesk. Client side: Claude Code's 5-minute idle limit for HTTP servers [10]; one user reports a 5-minute client timeout per script and 1 MiB cumulative output cap [17] (UNVERIFIED by Autodesk).
- Speed reported on a real project: trivial script or read-back about 0.3 s, screenshot about 0.2 s, one component 3 to 10 s [17].
- The API works in centimetres and radians internally; `pi` silently evaluates to 0 in parameter expressions; symmetric extrude distance is half the total; on an XZ-plane sketch, sketch +Y is world -Z [17][18]. (Full pitfall lists in [17] and [18].)

### Security and privacy
- Autodesk: runs on the same machine, "no remote connections or authentication required" [2]; the Claude listing says local-only keeps design data private [8].
- APS blog: connecting Fusion to Claude "does not change how Autodesk handles your data" and execution stays within Fusion [7].
- My inference (not stated by Autodesk): anything a tool returns (script output, screenshots, document and project names, licence summary) goes into the Claude conversation and so to Anthropic like any other chat content. And because the port has no authentication, any local process can drive Fusion while it's enabled; leave the checkbox off when not in use.

### The `purchase` feature type
Opens the in-app Purchase Manager on a tab chosen by `purchaseInterest` (`fusion_subscription`, `extension`, `flex`), only after the user explicitly agrees (`userConfirmedOpenPurchaseManager: true`); the description tells the model to call `licensing` first [A0]. It opens a dialog; it doesn't itself charge anything (per its description). Never needed for this project.

---

## Licence notes

- **Personal works in practice** (Josh, 12 Dec 2026). Autodesk's own wording is narrower: the APS launch post says the Fusion MCP is "available to Fusion subscribers" [7], and a third-party bridge says Autodesk gates it to subscribers [14][15]. Neither mentions the free tier explicitly. Treat Personal access as current behaviour that could change.
- **Personal becomes "Fusion Starter" on 28 Jan 2027.** Autodesk says Starter keeps the same capabilities as Personal, stays free and non-commercial, and includes "limited AI capacity" (via search summary) [31][32]. No source mentions MCP, scripts or the API for Starter; the last explicit statement that personal users keep API and add-in access is from 2020 (via search summary) [31]. UNVERIFIED for 2027.
- **AI capacity / Flex tokens:** since 6 Oct 2026, eligible Fusion products get a monthly Flex token allowance for Autodesk Assistant (Fusion's built-in AI), reportedly 10 per month for personal use vs 20 commercial (from a Japanese page, UNVERIFIED); buying Flex tokens on Personal moves you to the commercial version (via search summary) [30]. Nothing I found says the MCP server consumes Flex tokens; the model running is Claude, billed by Anthropic. UNVERIFIED.
- No MCP-specific usage caps are documented by Autodesk.

---

## Community servers

Searched GitHub for "fusion 360 mcp", "fusion360 mcp", "fusion mcp server", "autodesk fusion mcp" (12 Dec 2026). Stars and last push from the GitHub API. Nothing installed.

| Repo | How it works | What it exposes | Stars / last push | Adds value over official for us? |
|---|---|---|---|---|
| faust-machines/fusion360-mcp-server [19] | Fusion add-in listens on TCP (Transmission Control Protocol) port 9876; a stdio Python server (`uvx fusion360-mcp-server`) forwards to it. Beta. | 93 typed tools: sketch, extrude/revolve/loft/sweep, fillet, patterns, user-parameter CRUD (create/read/update/delete), measure, physical properties, interference, STL/STEP export, `render_view`, CAM setup and post, plus `execute_code`. Tools carry `readOnlyHint`/`destructiveHint` annotations. | 160 / 2026-10-06; MIT; 14 open issues | Typed tools and hints are nice for auto-approval, but everything is reachable via official `script`. Adds an unauthenticated socket and third-party code in Fusion. Not worth it. |
| frankhommers/autodesk-fusion-mcp [20] | Add-in inside Fusion serving Streamable HTTP on `127.0.0.1:8765/mcp`; standard library only; main-thread work queue. | 14 tools: `execute_python`, generic dotted-path API calls, `capture_viewport` (cropping, temporary views), `get/set_viewport`, **`get_active_selection`** and **selection annotations** (user selects geometry, adds a note, agent processes it), runtime and online API docs, saved scripts. | 51 / 2026-11-29; MIT | The selection-annotation workflow is the one real idea for GUI (graphical user interface) coaching. Official `script` can read `ui.activeSelections` read-only, though one tester advises avoiding it [16]. Worth borrowing the idea, not installing. |
| AuraFriday/Fusion-360-MCP-Server [21] | Add-in that connects to Aura Friday's separate "MCP-Link" server; listed on Autodesk App Store. | Generic API calls, arbitrary Python, online docs, plus SQLite, browser and desktop automation, OpenRouter models. | 131 / 2026-01-28; licence unstated | Very broad reach (desktop automation) is the opposite of what we want. No. |
| JustusBraitinger/Autodesk-Fusion-360-MCP-Server [22] | Add-in plus Python MCP server for Claude Desktop. Educational project. | Conversational sketches and extrudes, parameter control. | 58 / 2026-07-01 | No. |
| ArchimedesCrypto/fusion360-mcp-server [23] | FastAPI or stdio server that **generates** Fusion scripts from toolbar-level tool calls; doesn't execute them. For Cline. | Script generation only. | 83 / 2026-06-19 | No (pre-dates the official server's execution). |
| rahayesj/ClaudeFusion360MCP [24] | Add-in polling a local folder for commands; Claude Desktop stdio server. | Sketches, extrudes, assemblies, measure, STL/STEP/3MF export. | 15 / 2025-12-17 | No. |

Projects built **on top of the official server** are more useful to us than the alternatives above:
- cmorss/claude-fusion-mcp [17]: Claude Code client, helper library prepended to scripts, read-only print check, state diff to detect hand edits, SSH tunnel for a remote Fusion host. Excellent pitfall and workflow docs (0 stars, pushed 2026-12-01).
- MkGut/fusion-master-skill [16]: Claude Code / Codex skill with a validating MCP client, a ledger of tested vs merely documented capabilities, and the "sharp edges" list (1 star, pushed 2026-09-01; tested on Windows).
- hughminhphan/agentic-hardware-stack [18]: Claude Code skill "fusion-agentic-cad" with the one-script pattern and a long gotcha list (16 stars, pushed 2026-10-23).

Older or minor: Joe-Spencer/fusion-mcp-server (50 stars, last push Apr 2025), Joelalbon/Fusion-MCP-Server (41, Jun 2025), jaskirat1616/fusion360-mcp (23, Oct 2025).

---

## Experience reports (2025 to 2026)

**What works**
- Parametric, prismatic parts driven by one Python script: one developer designed two soccer-robot chassis "in one night" with Claude Code (Opus 5.5) driving the official server; every build ends with an interference check and mass report [18].
- A turn-based loop where the user looks and hand-edits between Claude's turns, with Claude reading state back and diffing it, is called "the strongest thing about this setup" by its author (3D-printed parts) [17].
- Testers verified constrained sketches, extrudes (new/join/cut), patterns, fillets, chamfers, holes, shells, components, joints, revolve, loft and sweep through the official server [16].
- Lee Hutchinson (Ars Technica) designed a clock case with Fusion's MCP: a local Qwen model got most of the way, Claude models finished it (Hackaday, 26 Jul 2026) [25][26].
- Scripts for tedious repetitive tasks (for example applying finishes to many faces) are a common win in reader comments [25].

**What fails or bites**
- Organic, loosely specified and freeform shapes: vendor-adjacent reviews say organic shapes, freeform blends and guide-curve lofts come back wrong more often than not, and quality drops as complexity rises [28][29] (biased sources; consistent with the user reports). A Hackaday reader's summary: AI CAD "still means babysitting fillets" [25].
- Silent failures: wrong pattern compute types silently drop instances; oversized fillets can erase the intended envelope; health checks pass on wrong geometry [16][17].
- Sketch coordinate traps (XZ plane sign flip, YZ axis swap), API rectangles added with no constraints, cuts hitting other components' bodies unless `participantBodies` is set [17][18].
- Remembered API signatures: testers advise not trusting the model's memory of Fusion signatures; check docs or introspect inside Fusion [16][17].
- Fusion exiting after scripts opened/terminated dialogs [17]; simulation studies opening a modal that blocks the MCP request [16].
- T-spline (Form workspace) sculpting through the MCP: no report found either way. UNVERIFIED.

**Recommended loops**
- Read state, then edit by name, one script per undo step, autosave, review, report [17].
- Screenshot from a chosen direction for the claim (iso for overall form, orthographic for alignment), paired with API numbers [16].
- Parameters for every size; fully constrained sketches anchored to projected geometry; one component and timeline group per part [17][18].
- Separate builder and reviewer: one project uses a second agent to review [18].

---

## Contradictions with "what we already know"

1. **Four tools, not three.** The server also serves `fusion_mcp_electronics_read` (Electronics documents only) [A0][14].
2. **`fusion_mcp_execute` has a `document` feature type** (open by file id, close, save) as well as `script` and `purchase` [A0][16]. Earlier write-ups (Aug 2026) didn't list `purchase`, so it was probably added later [14][16].
3. **`purchase` is now explained**: it opens the in-app Purchase Manager (subscriptions, extensions, Flex tokens) after explicit user consent [A0].
4. **`apiDocumentation` does work for some users** when given a regex `searchPattern` (up to about five matches) [16]; another Mac user reports it returns no text [17]. Our empty result is not unique.
5. **Licence:** Autodesk's launch post says "available to Fusion subscribers" [7], and a third-party bridge says it's gated to subscribers [14]. Josh's Personal licence works today, so this is a risk to note, not a blocker.
6. **Claude Code command confirmed** in practice by two users [17][18] and by Claude Code's own syntax [10]; still absent from Autodesk's docs [1]. No contradiction.
7. **Claude Desktop connection is a local proxy bundle** (MCPB wrapping `mcp-remote`), not a direct HTTP connection [6][9]. Consistent with "directory, Anthropic verified, May 2026" [8], but it means the directory install doesn't help Claude Code or claude.ai.

---

## Open questions

- Does `apiDocumentation` return results on Josh's Mac with a proper call, for example `{"queryType":"apiDocumentation","searchPattern":"^ExtrudeFeatures$","apiCategory":"class"}`? If not, use `help()` in a read-only script [17].
- Does the 1 MiB cumulative output cap [17] reproduce on Josh's Fusion build, and does restarting Fusion reset it?
- Will the MCP server remain available on Fusion Starter after 28 Jan 2027, and do MCP calls count against Starter's "limited AI capacity"? No source found.
- Does Fusion's TypeScript script option behave like Python (same `run` entry point, rollback)? Not covered by any source I found.
- Can scripts drive T-spline Form bodies usefully for a carved top or arm contour? No reports found.
- Do the Claude desktop app's local Code sessions receive the directory's Fusion desktop extension, or only `claude mcp add` servers?
- Autodesk forum threads: my searches surfaced no forums.autodesk.com threads about the MCP server; a direct forum search may find some.

---

## Sources

A0. Sibling research file `A0-fusion-mcp-tools-list.md`: verbatim `tools/list` from Josh's Fusion, 12 Dec 2026. ~/Documents/ci-sandbox/guitar-offset-fly/playbooks/research/A0-fusion-mcp-tools-list.md
1. Autodesk Help, "Connecting to the Autodesk Fusion MCP Server" (undated, read 12 Dec 2026). https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html
2. Autodesk Help, "Autodesk Fusion MCP Server" (undated). https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html.html
3. Autodesk Help, Fusion MCP Server troubleshooting (undated). https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_troubleshooting_html.html
4. Autodesk Help, "Autodesk Fusion MCPs Overview" (undated). https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm
5. Autodesk Fusion Blog, "Introducing the Fusion MCP: Opening Fusion to AI-Powered Workflows" (2026; 403, via search summary). https://www.autodesk.com/products/fusion-360/blog/introducing-the-fusion-mcp-opening-fusion-to-ai-powered-workflows/
6. Autodesk Fusion Blog, "Autodesk Fusion MCP Explained" (2026; 403, via search summary). https://www.autodesk.com/products/fusion-360/blog/autodesk-fusion-mcp-explained-connect-ai-workflows/
7. Autodesk Platform Services blog, "Bringing Fusion onto Claude for Creative Work", 28 Apr 2026. https://aps.autodesk.com/blog/bringing-fusion-claude-creative-work
8. Claude connector directory, "Autodesk Fusion" (Anthropic verified, added May 2026). https://claude.com/connectors/autodesk-fusion
9. Mirror of the directory bundle (manifest.json, index.js), yazdipour/ant.dir.gh.autodesk.fusion-mcp, created 4 May 2026. https://github.com/yazdipour/ant.dir.gh.autodesk.fusion-mcp
10. Claude Code docs, "Connect Claude Code to tools via MCP" (read 12 Dec 2026). https://code.claude.com/docs/en/mcp
11. Anthropic support, "Getting started with local MCP servers on Claude Desktop" (via search summary). https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop
12. Claude docs, "Desktop extensions" (via search summary). https://claude.com/docs/connectors/custom/desktop-extensions
13. anthropics/claude-ai-mcp issue #208: claude.ai connectors run on Anthropic infrastructure; private addresses blocked (Apr to May 2026). https://github.com/anthropics/claude-ai-mcp/issues/208
14. Adom wiki, "Autodesk's Fusion MCP server" (third-party bridge, undated). https://wiki.adom.inc/api/pages/adom/fusion-bridge/files/fusion-mcp-server.md
15. Adom wiki, "fusion-mcp-and-preferences" skill (undated). https://wiki.adom.inc/api/pages/adom/fusion-bridge-macos/files/skills/fusion-mcp-and-preferences/SKILL.md
16. MkGut/fusion-master-skill, README and references/fusion-mcp.md (observed 26 Aug 2026). https://github.com/MkGut/fusion-master-skill
17. cmorss/claude-fusion-mcp, docs/fusion-api-pitfalls.md and docs/workflow.md (Fusion 2706.x; pushed 1 Dec 2026). https://github.com/cmorss/claude-fusion-mcp
18. hughminhphan/agentic-hardware-stack, skills/fusion-agentic-cad/SKILL.md (pushed 23 Oct 2026). https://github.com/hughminhphan/agentic-hardware-stack
19. faust-machines/fusion360-mcp-server README (updated 16 Sep 2026). https://github.com/faust-machines/fusion360-mcp-server
20. frankhommers/autodesk-fusion-mcp README (pushed 29 Nov 2026). https://github.com/frankhommers/autodesk-fusion-mcp
21. AuraFriday/Fusion-360-MCP-Server README (Jan 2026). https://github.com/AuraFriday/Fusion-360-MCP-Server
22. JustusBraitinger/Autodesk-Fusion-360-MCP-Server README (Jul 2026). https://github.com/JustusBraitinger/Autodesk-Fusion-360-MCP-Server
23. ArchimedesCrypto/fusion360-mcp-server README (Jun 2026). https://github.com/ArchimedesCrypto/fusion360-mcp-server
24. rahayesj/ClaudeFusion360MCP README (Dec 2025). https://github.com/rahayesj/ClaudeFusion360MCP
25. Hackaday, "Ever Seen Claude Use Fusion 360?", Emma Scheffers, 26 Jul 2026 (article and comments). https://hackaday.com/2026/07/26/ever-seen-claude-use-fusion-360/
26. Ars Technica, Lee Hutchinson clock build, Jul 2026 (not read; cited via [25]). https://arstechnica.com/gadgets/2026/07/i-wanted-a-clock-that-never-needed-setting-things-escalated/
27. Fabbaloo, "Natural Language Mechanical Design: FusionMCP Demonstrates AI-Driven CAD" (via search summary). https://www.fabbaloo.com/news/natural-language-mechanical-design-fusionmcp-demonstrates-ai-driven-cad
28. adam.new, "Fusion MCP" (competitor page; via search summary). https://adam.new/fusion-mcp
29. getleo.ai, Claude + Autodesk Fusion review (vendor page; via search summary). https://www.getleo.ai/blog/claude-autodesk-fusion-3d-models-review
30. Autodesk Fusion Blog, "Changes to Autodesk Assistant in Fusion beginning October 6th" (2026; 403, via search summary). https://www.autodesk.com/products/fusion-360/blog/changes-to-autodesk-assistant-in-autodesk-fusion-beginning-october-6th/
31. Autodesk Fusion Blog, "Introducing the New Autodesk Fusion Plans" (2026; via search summary). https://autodesk.com/products/fusion-360/blog/introducing-new-autodesk-fusion-plans-what-you-need-to-know
32. Autodesk, "Updates to Fusion subscriptions" campaign page (403, via search summary). https://www.autodesk.com/uk/campaigns/fusion-plans
33. DEVELOP3D, "Autodesk announces updates to AI expansion" (2026). https://develop3d.com/featured/autodesk-announces-updates-to-ai-expansion/
34. Autodesk Fusion Blog, "Introducing the Autodesk Fusion Data MCP Server", 2 Jul 2026 (via search summary). https://www.autodesk.com/products/fusion-360/blog/introducing-the-autodesk-fusion-data-mcp-server/
35. Autodesk Fusion Blog, "Autodesk Fusion Compute MCP: Public Beta" (2026; via search summary). https://www.autodesk.com/products/fusion-360/blog/fusion-compute-mcp/
