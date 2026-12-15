# Fusion set-up (P2)

How Claude connects to Autodesk Fusion through Fusion's own MCP (Model Context Protocol) server, what the server offers, and what the licence allows. When a working connection fails later, or Fusion updates, use P30 in `recovery.md`. How to use the tools for a change is in `working-loop.md`; how to write scripts is in `script-conventions.md`.

## What the server is

Acronyms here: MCP (Model Context Protocol), API (application programming interface), HTTP (hypertext transfer protocol).

- Autodesk ships an official MCP server inside the Fusion desktop app. While Fusion runs, it listens on this Mac only, with no sign-in, at `http://127.0.0.1:27182/mcp` (Streamable HTTP) [A1·1][A1·2] [tested 2026-12-12].
- It lets Claude read the design (screenshots, documents, the open dialog, the API reference), run Fusion API Python scripts in the live design, and undo or redo [A0].
- Use it rather than a community server. The community servers wrap the same API and add third-party code inside Fusion; none adds anything a guitar body needs [A1-C1].
- It is good at numeric, prismatic work: parameters, sketches built from data, extrudes, cuts, sweeps, fillets, checks, exports. Freeform shapes made from prompts come back wrong [A1-E1][A1·16][A1·17][A1·25][A1·28]. So the dome's shape isn't prompted: Josh describes it, Claude builds it from numbers it can check (`tools/dome/propose.py`) and roughs it into a Form by script, and Josh judges it in 3D (D-108; P5, "Rough in the dome by script"). Hand sculpting with coaching (P4) remains for owners who want it.
- What a tool returns (script output, screenshots, document names) goes into the Claude conversation like any other chat content. The port has no authentication, so any program on the Mac can drive Fusion while the server is on [judgement, from A1·2].

## P2. Set up Fusion and the MCP server

**When:** "set Fusion up", "connect Claude to Fusion"; a new Mac or a fresh Fusion install; a new guitar repository.
**Reads:** this file; `.mcp.json`; `fusion/lib/fusion_mcp.py`; `research/A3-live-checks.md` (the last recorded environment).

1. Ask Josh to turn the server on: in Fusion, Preferences > General > API, tick **"Fusion MCP Server (runs locally on this device)"**, click **Apply**, then OK. Without Apply, a bridge author reports the setting can be lost and the port stays closed while the box looks ticked [A1·14][A1·15].
   Done when: Josh reopens Preferences and the box is still ticked, with port 27182.
2. If the checkbox or the port field is missing, Josh updates Fusion: only recent releases have them [A1·3]. Keep the port at 27182. If it ever changes, change `.mcp.json` and `URL` in `fusion/lib/fusion_mcp.py` to match [A1·1].
   Done when: the box and the port field are visible, and the port matches `.mcp.json`.
3. Ask Josh to open the project's design in the Design workspace (not the Home tab). Commands fail with no design open, and screenshots fail in the Home tab [A1·3] [tested 2026-12-12]. If `fusion_doc` is "not set", the design doesn't exist yet: any design will do for the read-only smoke test, and P34 step 0 creates and names it.
   Done when: Josh confirms the design named `fusion_doc` (`<project>/design/parameters.md`) is open, or that `fusion_doc` isn't set yet.
4. Check the project-scoped MCP (Model Context Protocol) server file at the repository root, `.mcp.json`:
   ```json
   {"mcpServers": {"fusion": {"type": "http", "url": "http://127.0.0.1:27182/mcp"}}}
   ```
   - `"type": "http"` is required. A `url` without it is read as a stdio server and rejected [A1·10] [A1-S3].
   - Project scope travels with the repository, and Claude Code asks once for approval to use it [A1·10]. `claude mcp add --transport http --scope project fusion http://127.0.0.1:27182/mcp` writes the same entry. User scope (`--scope user`) also works [A1·17][A1·18], but the project file keeps the repository self-contained.
   - For a new guitar repository, copy `.mcp.json` across.
   Done when: `.mcp.json` exists with exactly that server entry.
5. Start Claude Code in the repository folder **after** Fusion is running with the design open. MCP tools load when a session starts, so a session started first won't see them [A1·10][A1·18]. Approve the `fusion` server when asked.
   Done when: `/mcp` or `claude mcp list` shows `fusion` connected, and the tools `fusion_mcp_read`, `fusion_mcp_execute` and `fusion_mcp_update` are listed (Claude Code prefixes them `mcp__fusion__`) [judgement on the prefix].
6. Smoke test, all read-only:
   - `fusion_mcp_read` `{"queryType": "licensing"}`: note the licence type;
   - `fusion_mcp_read` `{"queryType": "document", "operation": "open"}`: the open documents, the active one flagged [A0];
   - `fusion_mcp_read` `{"queryType": "apiDocumentation", "searchPattern": "^SplitBodyFeatures$", "apiCategory": "class"}`: returns the class [A3];
   - `fusion_mcp_execute` `script` with `readOnly: true`, printing `app.version` and `sys.version`.
   Done when: all four answer. If Fusion or Python differ from the last entry in `research/A3-live-checks.md` (Fusion 2707.1.23, Python 3.14.7, 12 Dec), add a dated line there [A3].
7. Before the first writing script in a design, on a fresh install, or on a new Fusion release, run the first-session tests (`recovery.md`) in an unsaved scratch design. For the rebuild this is P34 step 0.
   Done when: each test has a dated result in `research/A3-live-checks.md`.
8. When Fusion work is over for a while, Josh can untick the box, since the port has no authentication [judgement, from A1·2].
   Done when: Josh has been told, once per set-up, that this is his call.

**Log:** a line in `<project>/decisions/log/YYYY-MM.md`: date, Fusion and Python versions, licence type, server answering, tests run. In `<project>/STATUS.md`, note that Fusion is connected.

## Other ways in

- **Shell client.** `fusion/lib/fusion_mcp.py` talks to the same server from the shell: `read '<json>'`, `shot <direction> <file.png>`, `script <file.py> [--readonly]`, `undo`. Every call on 12 Dec was made this way [tested 2026-12-12]. It speaks plain HTTP (hypertext transfer protocol): `initialize`, keep the `MCP-Session-Id` header, send `notifications/initialized`, then `tools/call` [A1·14][A1·18]. Use it when the native tools don't load, or for long jobs you want to run from a script. Native tools are better otherwise: screenshots show inline and calls are logged.
- **Claude Desktop (the chat app).** Settings > Connectors > Browse, install **Autodesk Fusion**; no URL needed [A1·1]. Check Settings > Connectors > Autodesk Fusion > "Tool permissions" is populated. Empty means no connection: start Fusion, turn the server on, then quit and restart Claude Desktop [A1·1][A1·3]. It is a local extension that proxies to the same port, and it doesn't carry over to Claude Code [A1·9].
- **Fusion's Scripts and Add-ins dialog.** If the server is gone, Josh runs the same scripts by hand (P30, `recovery.md`).
- **Never** use `claude mcp add --web` or a claude.ai custom connector. Those connect from Anthropic's servers, which can't reach this Mac's localhost [A1·10][A1·13].
- **Never** install "Autodesk Fusion Data MCP Server" for this. It is a separate cloud server for hubs, projects and folders, added by URL with OAuth (Open Authorization) sign-in [A1·1][A1·4] [A1-N3].

## The tools

Acronyms here: MCP (Model Context Protocol), API (application programming interface).

The server's own list, read on 12 Dec; the full text is in `research/A0-fusion-mcp-tools-list.md` [A0] [tested 2026-12-12]. Autodesk says tools are discovered at connect time and may change between releases [A1·2][A1·4], so re-read the list after an update (P30).

| Tool | What it does | Use it? |
|---|---|---|
| `fusion_mcp_read` | `queryType`: `licensing`, `projects`, `document` (`search` / `open` / `recent`), `apiDocumentation`, `screenshot`, `activeCommand` | Yes, freely: it changes nothing |
| `fusion_mcp_execute` | `featureType`: `script` (Python in the live design), `document` (`open` / `close` / `save`), `purchase`, `editImage`, `generatePowerpoint`, `powerpointSchema`, `previewImage` | `script`: yes. `document`: only when Josh says so. The rest: no |
| `fusion_mcp_update` | `undo`, `redo`; returns `canUndo` / `canRedo`; refuses during a preview or an interactive command | Yes |
| `fusion_mcp_electronics_read` | Fusion Electronics data; needs an Electronics document | Not for us |

**Never call:**
- `purchase`. It opens Fusion's Purchase Manager. On Personal, buying Flex tokens moves you to the commercial version [A0][A1·30].
- `editImage`, `generatePowerpoint`, `powerpointSchema`, `previewImage`. These are AI (artificial intelligence) image and slide-deck features that spend a monthly allowance [A0].
- `document` `save` or `close` without Josh's say-so. The tool's own text: documents "should not be saved unless expressly instructed" [A0] [A0-07]. Close needs `userConfirmedSaveAndClose` or `userConfirmedCloseWithoutSave`, set only from Josh's own choice [A0] [A0-08].

**The reads you'll use most:**
- **`document`:** `open` lists open documents with `isActive` and `isModified`; `search` (with `name`, optional `project`) and `recent` return file ids. `fusion_mcp_execute` `document` `open` with a `fileId` opens one [A0] [A0-09]. The state check uses these (`working-loop.md`).
- **`screenshot`:** `direction` is `current`, `top`, `bottom`, `front`, `back`, `left`, `right` or one of four `iso-` corners; width and height 32–4096 px; transparent background is on by default [A0]. A direction change doesn't always frame the whole model [A1·16]. Repeatable images use a scripted camera (`inspection.md`).
- **`activeCommand`:** the open dialog's name and every input: values with their expressions, selections with entity types, checkboxes, dropdowns, tables. Returns `null` with no dialog open [A0]. This is the coaching tool (P4).
- **`apiDocumentation`:** needs `searchPattern` (a regular expression) and `apiCategory` (`class`, `member`, `description` or `all`), plus an optional `filter` [A0] [tested 2026-12-12]:
  ```json
  {"queryType": "apiDocumentation", "searchPattern": "^SplitBodyFeatures$", "apiCategory": "class"}
  {"queryType": "apiDocumentation", "searchPattern": "createInput", "apiCategory": "member", "filter": "adsk.fusion.SplitBodyFeatures"}
  ```
  It returns about five matches per query, so find the class first, then the member [A1·16]. If it comes back empty, use `help(obj)` or `dir(obj)` in a read-only script [A1·17].
- Before concluding a tool is broken, read its schema in `research/A0-fusion-mcp-tools-list.md`. On 12 Dec `apiDocumentation` looked broken only because the call lacked `searchPattern` [E1-T39].

How to write the `script` payload (entry point, `readOnly`, exceptions, output cap) is in `script-conventions.md`.

**What's been proven through the server:**
- Testers verified sketches, extrudes, patterns, fillets, chamfers, holes, shells, components, joints, revolve, loft, sweep, physical properties and interference [A1·16].
- CAM (computer-aided manufacturing), mesh conversion, Drawings and sheet metal are untested [A1·16] [A1-T3]. So 1:1 Drawings for templates (P23) are unproven through the server.
- On Josh's Mac, scripts created a Form plane, moved T-spline vertices and used the Form body as a Split tool [tested 2026-12-12].
- Speed reported on a real project: a trivial script or read-back about 0.3 s, a screenshot about 0.2 s, one component 3–10 s [A1·17].

## Licence

Acronyms here: MCP (Model Context Protocol), API (application programming interface), STEP (Standard for the Exchange of Product model data), STL (stereolithography mesh), IGES (Initial Graphics Exchange Specification).

- **The free Personal licence works today.** The licensing read says "Personal" [tested 2026-12-12].
- **Risk:** Autodesk's launch post says the MCP server is "available to Fusion subscribers" [A1·7]. On 28 Jan 2027 Personal becomes the free "Starter" plan, which keeps Personal's capabilities with "limited AI capacity" [A1·31]. No source says whether Starter keeps the MCP server or the API. If it goes, the fallback is the same scripts run from Fusion's Scripts and Add-ins dialog (P30).
- **Flex tokens:** nothing found says MCP calls spend them; the model running is Claude [A1-L3].
- **Personal limits that matter here:**
  - non-commercial use;
  - 10 active editable documents, so keep experiments as versions of one document [E3·13];
  - STEP and STL export allowed; DXF (drawing exchange format) only from sketches; IGES and 3D DXF probably paid-only [B2·2][B2·3][B2·4];
  - Configurations can't be authored [E3·5], and "Version control" is ticked only on the paid plan [E3·8] (see `save-export.md`);
  - Simulation is a paid extension, so strength runs on our own FEA (finite element analysis) in `tools/strength/` [E1-T05].
