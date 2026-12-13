# Finishes and hardware models in Fusion

How to compare finish options on the model, and how to get a model of each hardware part. The research behind it: `research/F3-fusion-finish-visualisation.md`.

## P36. Visualise finish options

**When:** "what would it look like in gold / black / sunburst / satin?"; choosing the body or neck finish (OPEN-03) or the hardware finish (D-091); "show me the roasted neck with …".
**Reads:** this file (Screenshots; P16 step 1); `<project>/decisions/OPEN.md` OPEN-03; D-062, D-091, D-093; `research/F3-fusion-finish-visualisation.md` (F3-24 maps each look to settings); `fusion/checks/shots.py`.

Rules for every step:
- Change **appearances only**, never physical materials: materials change mass, appearances don't [F3-3].
- **No cloud rendering.** Personal doesn't include it, and it ends in US hubs in January 2027. Turntable, Rerender, Render on Save, Post-processing and Share are all cloud features [F3-5]. Never open the Purchase Manager for it.
- **No Save As copy for a finish study.** It costs one of Personal's 10 editable documents [E3·13]. Looks live as named appearances in the guitar design, switched by script.
- Label every picture: look name, version, view, and "appearance preview, not a finish sample".
- Appearance changes are writes: run them as normal scripts, not `readOnly`, with no dialog open [F3-16].

1. Run the state check (`working-loop.md`). Note the version and the active look.
   Done when: you can write every picture's label.
2. **Check the tools,** once per Fusion update:
   - `fusion_mcp_read` `licensing`: note the licence type and `flexTokens` [F3-5];
   - `apiDocumentation` for `Appearance.color`, `roughness`, `colorTexture`, the face and occurrence `appearance` setters, `Viewport.visualStyle` and `Rendering.startLocalRender` [F3-11][F3-12].

   Record what exists in `research/A3-live-checks.md`.
   Done when: each name is marked found or missing in A3, with the date.
3. **Agree the looks with Josh.** Six or fewer a round. Each look names body, neck, fretboard, hardware and sheen, and changes one thing from its neighbour where it can. Write them to `<project>/design/finish/looks.json`, with Josh's words.
   Done when: Josh has said yes to the list.
4. **Give every part something to paint.** Use the S15 `HW_*` dummies. Upgrade the one that matters (the bridge first) by "Hardware models" below.
   Done when: each part named in the looks maps to a named body or component in `looks.json`.
5. **Build the appearances** [F3-11][F3-12]:
   - A discovery script writes the library appearance names matching chrome, gold, black, nickel, maple, alder, ash, paint and plastic to `<project>/fusion/state/appearances.txt`.
   - If a needed appearance isn't downloaded, Josh drags it into the design once (P4).
   - Copy each base with `des.appearances.addByCopy(base, "fin_<part>_<look>")`, then set `color`, `roughness` and `colorTexture`, starting from F3-24.
   Done when: a read-back lists every `fin_` appearance with its colour, roughness and texture path.
6. **Make the textures** outside Fusion: grain photos (Josh's own alder and roasted maple blanks when they arrive, shot square-on under even light), tinted copies for see-through colours, and a burst. Never use alpha for a stain [F3-12][F3-24]. Save them in `<project>/design/finish/textures/` (git-ignored) with a line each in its `README.md`.
   Done when: every texture in `looks.json` exists on disk and in the README.
7. **Quick round: viewport captures** [F3-13][F3-23]:
   - For each look, one script assigns the appearances (body, face or occurrence) and sets the Shaded visual style.
   - Take the fixed cameras from `shots.py`: full front, raking three-quarter, bridge close-up, headstock.
   - Save each with `saveAsImageFile` at 1600 × 1000 to `<project>/fusion/shots/finish/<version>_<look>_<view>.png`.
   - Build a contact sheet, looks by views, outside Fusion.
   Done when: every look has every view at the same size, and the contact sheet exists.
8. **Sheen round: local renders,** for the 2–3 looks Josh shortlists [F3-6][F3-8]:
   - Set the scene once: environment, ground on, ground reflections on, exposure. Keep it with `sceneSettings.saveAsDefaults()`.
   - Set `rendering` to custom 1600 × 1000, quality 75 for drafts and 100 for finals.
   - Per look and view, assign the look, then `startLocalRender(path, camera)` to `<project>/fusion/shots/finish/render/`.
   - Check for the files in a later call [F3-15].
   - Do gloss against satin as pairs, with only `roughness` changed.
   Done when: every queued file exists. If the local render fails (test T13), Josh gets the viewport set and the failure goes in A3.
9. **Optional:**
   - in-canvas render: Josh runs it in the Render workspace to orbit for himself, or a script starts it and a later call runs `saveImage` [F3-7];
   - turntable: 12–24 local renders on an orbit, after the Rendering Sample, joined outside Fusion [F3-8].
   Done when: Josh has it, or has said no.
10. **Show Josh** the contact sheet and renders in one message: same views and size, labelled, one change per comparison. Add the stock note for each hardware finish (F2: VS-100N chrome, black and gold all in stock at StewMac).
    Done when: Josh has picked, narrowed the list, or asked for another round.
11. **Leave the model tidy:**
    - re-apply the chosen look, or the default (chrome, per D-091);
    - keep the `fin_` appearances for next time;
    - save only with Josh's OK (`save-export.md`).
    Done when: the state check matches step 1 (timeline count, health), and STATUS names the active look.

**Log:** in `<project>/decisions/log/`: the looks shown, the version, the image folder, and Josh's words. A finish pick is logged as a proposal under OPEN-03; a hardware pick updates D-091 through P33.

### Hardware models: where they come from, and the fallback

Try these in order, and stop at the first that gives a usable model [F3-17–F3-21]:
1. **The maker's download.** Rare: Gotoh, Seymour Duncan, CTS and Switchcraft publish drawings, not models, as far as F3 found.
2. **Fusion's Insert menu:** Insert a manufacturer part (catalogs from 400+ manufacturers, login), or McMaster-Carr for screws and springs.
3. **GrabCAD,** STEP preferred. Josh downloads it in his browser (free account).
4. **Paid marketplaces** (CGTrader, TurboSquid): only with Josh's yes.
5. **Printables or Thingiverse STL:** last resort. Insert > Insert Mesh, units mm.

**Bring it in** by E3 §P5: upload, Insert Into Current Design as `HW_<part>_<variant>`, Break Link, and place it from layout points by script, never by dragging. Check Josh's editable-document count first [E3·13].

**Check it before trusting it.** Measure the model against the maker's drawing (for the VS-100N, `research/downloads/F2/vs100n/p-ggt_vs100n.jpg`): stud spacing, string spacing, plate length and width, block width, depth and height. Within 0.5 mm, call it a fit dummy. Otherwise mark it **visual only** in its component description [judgement]. Never take a route dimension from any model: routes come from the drawing or the measured part (P11, parts gate).

**The fallback: a true-size placeholder.** A script builds it from the drawing's main dimensions as simple solids: plate, block, six saddles, two studs and the arm. Put it in the existing `HW_` component and give it the finish appearance. That's enough to compare chrome, black and gold [judgement]. The script is ours and is tracked.

**Files:** third-party models go in `<project>/parts/models/` (git-ignored). Its tracked `README.md` records, for each file: part, source URL, author, licence, size, date, and "fit dummy" or "visual only". Never commit a third-party model or texture photo: the repo is public.
