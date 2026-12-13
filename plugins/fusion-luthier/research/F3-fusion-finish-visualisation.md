# F3. Visualising finish options in Fusion (Personal licence)

Researched 13 Dec 2026 by researcher F3, for the learning loop (P32). Scope grew once mid-job, at Josh's request: where ready-made hardware models come from, and the fallback when there isn't one. I used 32 web calls in all (23, then 9 for the added scope), and downloaded nothing. I didn't touch Fusion.

Tags: [read] means I opened the page myself; [snippet] means a search-engine summary of a page I didn't open; [blocked] means the page wouldn't load (403 or 404). **UNVERIFIED** marks an API name I didn't open a page for. Check those with the MCP server's `apiDocumentation` query before relying on them.

Acronyms used in this note: API (application programming interface); MCP (Model Context Protocol); CAD (computer-aided design); STEP (Standard for the Exchange of Product model data, `.step`/`.stp`); STL (stereolithography mesh); F3D (Fusion's own archive format); PNG (Portable Network Graphics); RGBA (red, green, blue, alpha); UI (user interface); EV (exposure value); JSON (JavaScript Object Notation).

## 1. Question

Josh asked what Autodesk Fusion offers on the **free Personal licence**, in December 2026, for **visualising finish choices** on the guitar:
- hardware: chrome, black or gold on the bridge and other hardware;
- body: alder, natural or oiled, solid colours, see-through colours and stains, gloss against satin;
- neck: roasted maple.

He asked about five things: appearances, the Render workspace on Personal (and what costs credits), decals and canvases, scripting it through the API and MCP server, and a practical side-by-side workflow.

**Added scope:** where ready-made 3D models of the hardware come from (the Wilkinson/Gotoh VS-100N first), how to bring one into the design, what to use when there isn't one, and how to keep third-party files out of the public repo.

## 2. Summary

- **Everything we need runs locally on Personal.**
  - Appearances can be applied, edited and textured in the Design workspace. [F3-1–F3-4]
  - Screenshots of the viewport are free. [F3-14]
  - Local rendering, in the Render workspace or by script, runs on Josh's Mac in a separate process. [F3-6][F3-7]
- **Cloud rendering is out.**
  - It uses Flex tokens. [F3-5]
  - Autodesk's personal-use pages list it as subscription-only, though one Autodesk blog table disagrees. [F3-5]
  - Autodesk is discontinuing it in hubs whose data region is the United States in **January 2027**. [F3-5]
  - **Turntable, Rerender, Render on Save, Post-processing and Share** all run on the cloud renderer, so treat them as unavailable. A scripted orbit of local renders gives a do-it-yourself turntable instead. [F3-5][F3-8]
- **Yes, the API can script appearance swaps, colours and pictures.**
  - It can copy a library appearance into the design and assign it to a body (`des.appearances.addByCopy`, `body.appearance = a`). [F3-11]
  - Since July 2026, `Appearance.color` (RGBA) and `Appearance.roughness` (0 mirror, 1 matte) are plain properties. `colorTexture` takes an image file path. [F3-12]
  - It can save viewport images (`viewport.saveAsImageFile`), local renders to a file (`rendering.startLocalRender(path, camera)`, 108–4000 px, quality 25–100) and in-canvas renders (`inCanvasRendering.saveImage`). Scene settings are scriptable: environment, ground plane, reflections, exposure. [F3-13–F3-16]
  - On Josh's MCP server, appearance changes go through a `script`. The served `update` tool has only undo and redo. [F3-16]
- **Decals:** Insert > Decal puts an image on a curved face. An Attached Canvas is flat only. For wood grain, an appearance texture is the better tool. [F3-10]
- **Quick versus worth rendering:**
  - **Quick:** compare colour and layout with fixed-camera viewport captures, laid out as a contact sheet.
  - **Rendered:** judge sheen (gloss against satin, chrome against black) on 2–3 shortlisted looks with local renders at quality 75–100.
  - **Nothing here is worth a cloud render.** [F3-23]
- **Hardware models:**
  - **No maker model for the VS-100N turned up.** Gotoh publishes a dimension drawing, which F2 already downloaded. [F3-17]
  - **Community models exist but are unverified.** GrabCAD search snippets show a "Wilkinson Tremolo VS-100" model (STEP, X_T, SLDASM) and an unofficial caliper-measured Wilkinson vintage trem, but GrabCAD refused my fetch. [F3-17]
  - **Other makers publish drawings, not models,** as far as this pass found: Gotoh, Seymour Duncan, CTS and Switchcraft. [F3-18]
  - **Fusion's own insert options don't help much.** Insert a manufacturer part (400+ certified catalogs) and McMaster-Carr suit screws and springs, not guitar hardware as far as I found. [F3-20]
- **The fallback works well:** a true-size placeholder (plate, block, saddles) built by script from the drawing's main dimensions, wearing the finish appearance. Use any model as a visual and fit dummy only, never as a source of route dimensions. [F3-19][F3-21]
- **Repo:** keep third-party models and photos in a git-ignored `<project>/parts/models/` and `<project>/design/finish/textures/`, each with a tracked `README.md` for provenance. Our own placeholder scripts stay tracked. [F3-22]
- **Stock reality:** the VS-100N is in stock at StewMac in chrome, black and gold [F2-2], so all three hardware looks are buyable. D-091 keeps chrome as the default until Josh picks.

## 3. Findings

### Appearances in the Design workspace

**F3-1. Applying appearances (UI).**
- The Appearance dialog opens from Design > Modify (also Render > Setup). "Apply To" chooses **Bodies/Components** or **Faces**. Drag an appearance onto a face, body or component in the canvas or Browser [snippet, src 22][read, src 21].
- "In This Design" lists appearances already used. "Library" draws from the Fusion appearance library, My Appearances and Favorites [snippet, src 22].
- If faces already carry appearances when one is applied to the whole body, Fusion asks whether to keep the face overrides [snippet, src 22].
- To remove one, right-click it and choose "Unassign and Delete" [read, src 21].
- The library is grouped in folders such as Metal, Paint, Plastic and Wood [judgement: from familiarity with Fusion, not re-read this round]. The discovery script in P36 step 5 lists the real names.

**F3-2. What an appearance holds.** Appearance definitions include colour, patterns, texture images and bump maps [snippet, src 22]. The API exposes the main slots directly: primary colour, roughness, and colour, normal and roughness texture files. Each slot maps onto the surface type: `opaque_albedo` (opaque, such as paint and plastic), `metal_f0` (metal) or `transparent_color` (glass-like) [read, srcs 7, 8].

**F3-3. Appearance against physical material.** A physical material carries density and so changes mass. An appearance override changes only the look. Our weight method computes mass from volume and `rho_alder` (P15), so appearances never touch the weight numbers [judgement; inspection.md].

**F3-4. Visual Style.**
- Fusion's Display Settings offer Shaded, Shaded with Hidden Edges, Shaded with Visible Edges Only, and three wireframe styles. The Environment and Effects settings (ground shadow and so on) are in the same menu [judgement: not re-read this round].
- For finish pictures use plain **Shaded**, so edge lines don't print over the paint.
- The API property is probably `Viewport.visualStyle` (UNVERIFIED). Confirm it with `apiDocumentation`.
- **Configurations** can switch appearances between named configurations (Autodesk page "Configure appearances") [snippet, src 23]. Whether Personal has Configurations is open (section 5), so P36 switches looks by script instead.

### Rendering on Personal

**F3-5. Cloud rendering: tokens, licence, and retirement.**
- "Cloud rendering requires an online connection and uses Flex tokens." The dialog shows the tokens a render needs, the tokens you have, and what's left afterwards [read, src 1].
- Rerender, Render on Save, **Turntable**, Post-processing and Share all use cloud rendering [read, src 1].
- Cloud rendering "aren't available in Fusion hubs with India or Germany selected as their data region" and "will be discontinued in hubs with United States selected as their data region in January 2027" [read, src 1].
- On Personal:
  - Autodesk's personal-use page lists cloud rendering among the features that need a paid subscription [snippet, src 14; page blocked].
  - Its 2020 licence-change FAQ says consumption services aren't included [snippet, src 15; blocked].
  - Hackaday's 2020 report and a 2025-era pricing blog both say Personal renders locally only [snippet, srcs 17, 18].
  - One Autodesk blog comparison table marks cloud rendering as included [snippet, src 16]. I treat it as an outlier: the other pages agree, and the January 2027 shutdown makes it moot.
- The MCP server's `licensing` query returns `flexTokens` (balance, accounts) [A0]. That confirms the token position on Josh's account without asking him.

**F3-6. Local rendering (UI and API).**
- In the UI: choose "Local Renderer" in the Render Settings dialog [read, src 1].
- In the API: `design.renderManager.rendering`. "Provides access to the ability to render in a background process on the local machine." [read, src 3]
  - `startLocalRender(filename, camera)` uses the active viewport or a given camera. Several local renders queue and run one at a time [read, src 3].
  - The render stops if Fusion shuts down [read, src 3].
  - `resolution` is a preset; `resolutionWidth` and `resolutionHeight` run from 108 to 4000 px [read, src 3].
  - `aspectRatio` can be custom, with width and height [read, src 3].
  - `renderQuality` runs from 25 to 100, default 75 [read, src 3].
  - `isBackgroundTransparent` turns on a transparent background [read, src 3].
  - The Render API arrived in May 2023 [read, srcs 2, 3].
- Autodesk's Rendering Sample changes a parameter, then calls `startLocalRender` once per frame inside one loop. So the scene is very likely captured when each render is queued, not when it runs [read, src 6; inference]. Test T13 confirms this before we queue several looks in one script.
- A forum post in my search results says local rendering was broken on macOS for some users [snippet; the thread wasn't pinned down, see the note on src 13; date unclear]. One data point, possibly old. Test T13 settles it on Josh's Mac.

**F3-7. In-canvas rendering (API).**
- `renderManager.inCanvasRendering` renders in the active viewport, "and the user will see the rendering as it takes place" [read, src 4].
- `start` runs it in advanced or fast mode; fast uses simplified lighting and materials. `stop` ends it [read, src 4].
- `saveImage(filename)` saves the current image. "To get the best quality, this should be called after the renderComplete event has fired." That event fires only in advanced mode [read, src 4].
- `limitResolution` sets 20–100 % of the viewport. `lockView` blocks interaction, which would otherwise restart the render. `iterations` and `elapsedTime` show progress [read, src 4]. Introduced September 2023 [read, src 4].
- `renderManager.activateRenderWorkspace()` switches to the Render workspace [read, src 2].

**F3-8. Scene settings, environments and a do-it-yourself turntable.**
- `renderManager.sceneSettings` exposes these [read, src 5]:
  - `backgroundEnvironment` or `backgroundSolidColor`;
  - `brightness` (lux);
  - `cameraExposure` (EV, −15 to 25);
  - `cameraFocalLength`;
  - depth of field;
  - `isGroundDisplayed`, `isGroundReflections`, `groundOffset`, `groundRoughness` and `isGroundFlattened`;
  - `lightAngle`;
  - `saveAsDefaults` and `restoreDefaults`.
- `renderManager.renderEnvironments` lists the environments and allows custom ones [read, src 2]. `lights` gives access to scene lights [read, src 2].
- The Rendering Sample orbits the camera round the model's bounding-box centre in 10 steps, then writes numbered PNG files with `startLocalRender`. It combines them into an animation outside Fusion [read, src 6]. That is a turntable without the cloud.

**F3-9. Resolution limits on Personal.** I found no Personal-specific cap on local-render resolution. The API range is 108–4000 px [read, src 3]. A 2020-era forum thread, seen only in a search summary, tied local renders to screen size [snippet; thread not pinned down]. Test T13 records what Josh's build allows.

### Decals and canvases

**F3-10. Decals wrap curved faces; canvases don't.**
- Insert > Decal in Design, also Render > Setup > Decal: select a face, choose an image, then move, scale, rotate or flip it with manipulators [snippet, src 19].
- "Chain Faces" spans several faces, such as across a fillet. PNG transparency works [snippet, src 19].
- The Decal tool, unlike the Attached Canvas tool, can place an image on a curved face [snippet, src 19].
- A forum reply says a decal distorts on a curved surface, so a correct result needs a pre-distorted image [snippet, src 20; one user].
- For us:
  - **Wood grain** belongs in the appearance's colour texture (F3-12), which maps the whole body.
  - **Decals** suit graphics: a headstock logo, or a burst drawn as a PNG with a transparent centre, laid on the top from above [judgement].
- I found no decal API in this pass. Treat decals as a UI job for Josh (P4) (section 5).

### Scripting through the API and the MCP server

**F3-11. Assigning appearances.**
- Autodesk's Material API Sample:
  - loads a library with `app.materialLibraries.load(path)`;
  - takes `matLib.appearances.item(0)`;
  - copies it into the design with `des.appearances.addByCopy(appear, name)`;
  - assigns it with `body.appearance = appear` [read, src 9].
- `addByCopy` works only into a Design's appearances. Its source can be a library, Favorites or the design itself [snippet, src 10].
- The API can't use appearances that haven't been downloaded. Josh adds such an appearance to the design once by hand, or puts it in Favorites [snippet, src 12].
- Face and occurrence overrides: `BRepFace.appearance` and `Occurrence.appearance` (UNVERIFIED). `Appearance.usedBy` returns "the bodies, faces, or occurrences using this appearance" [read, src 7]. So faces and occurrences can carry appearances; confirm the setter names with `apiDocumentation`.
- `Appearance.deleteMe` deletes an unused appearance [read, src 7].

**F3-12. Changing an appearance's colour, sheen and texture.**
- `Appearance.color` "Gets and sets the appearance's primary color as RGBA". It is introduced in version July 2026 [read, src 8].
  - "The color can only be set for appearances in a Design or the favorites list." So copy first (F3-11), then edit the copy [read, src 8].
  - "Setting an alpha of less than 255 enables translucency on opaque appearances" [read, src 8]. That makes the body see-through, which is **not** a see-through stain (F3-24).
  - "Use appearanceProperties for properties that aren't exposed here", such as emission and index of refraction [read, src 8].
- `roughness`: 0 (mirror) to 1 (matte), settable in a Design or Favorites [read, src 7].
- `colorTexture`, `normalTexture` and `roughnessTexture` take image file paths; an empty string disconnects. Setting `roughnessTexture` resets roughness to 1.0 [read, src 7].
- These members carry no version line of their own; `color` is July 2026. Test T12 checks they exist on Josh's build.
- For an older build, forum code sets colour through `appearanceProperties.itemByName("Color")` cast to `ColorProperty`. Some appearances have two "Color" properties, so set both [snippet, src 12].
- How texture scale and projection are set by script is open (section 5).

**F3-13. Viewport captures.** `viewport.saveAsImageFile(path, w, h)` re-renders at the requested size. Cameras are copies you change and assign back [A2·32][A2·33]. It works in any workspace and costs nothing [judgement].

**F3-14. The MCP screenshot.** `fusion_mcp_read` `screenshot` takes width and height from 32 to 4096 px, `antiAliasing`, `transparentBackground` (default true) and a named `direction` [A0]. It's fine for a quick look. For comparisons use the scripted camera, as P16 does.

**F3-15. Waiting for renders inside MCP scripts.** An MCP script runs once and returns. The Rendering Sample keeps itself alive with `adsk.autoTerminate(False)` and a timer thread [read, src 6]; that pattern belongs to an add-in, not a one-shot MCP call [judgement]. So:
- for local renders, queue them in one call, then check for the files in a later call;
- for in-canvas renders, call `start` in one call, then later read `iterations` or `elapsedTime` and call `saveImage`.

Test T14 confirms the in-canvas split.

**F3-16. Josh's MCP server has no appearance shortcut.**
- The served `fusion_mcp_update` has only `undo` and `redo` [A0].
- The text of `editImage` mentions an `Update materialAppearance` feature type, and `searchPattern` mentions a `materialLibraries` query. Neither is in the served schema [A0]. So every appearance change is a `script` call.
- `fusion_mcp_execute` `editImage` sends a screenshot to an image model with a prompt, and returns a square picture. "The actual design is NOT changed" [A0].
  - It is generative, not a render: it can redraw shapes and invent detail.
  - Whether it costs Flex tokens on Personal is unknown.
  - At most, use it for mood ("on a stage"), labelled as AI-made. Never use it to judge shape, scale or colour (P16's true-scale rule) [judgement].

### Ready-made hardware models

**F3-17. The VS-100N: a drawing, no maker model; community models unverified.**
- Gotoh's VS-100N dimension drawing is the reference. F2 downloaded it to `research/downloads/F2/vs100n/p-ggt_vs100n.jpg` [F2·12].
- Thomann lists the key numbers: 2-point mounting, 56.8 mm between the stud holes, 10.8 mm string spacing, 54 mm total spread [snippet, src 28 search].
- GrabCAD (fetch refused, 403), from search snippets [snippet, src 28]:
  - "Wilkinson Tremolo VS-100 Tremolo": STEP, X_T and SLDASM files, updated 21 May 2025, seen on a user's "likes" page. The author and accuracy are unknown.
  - An "unofficial model of Gotoh Wilkinson vintage style trem for strat guitars", "made with calipers", still missing a few screws (user tvguitar-1). It may be a VSVG-type bridge rather than the VS-100N.
  - A "Wilkinson Bridge" modelled in Fusion, with an F3D (user antonio.loffredo-1). The type isn't stated.
- GrabCAD needs a free account to download [judgement], so Josh downloads it in his own browser.

**F3-18. Makers publish drawings, not models.**
- Gotoh, Seymour Duncan: no official 3D downloads found. Third-party pickup models exist (a paid TurboSquid Seymour Duncan Invader; community P-90 inserts on Printables) [snippet, src 30]. Earlier rounds reached the same conclusion [E3, C3].
- CTS 450G: the product page has no CAD link [snippet, src 29].
- Switchcraft: no STEP found for the 151 jack. SnapMagic (formerly SnapEDA) has 3D pages for some Switchcraft parts [snippet, src 29]. Our jack is a side barrel jack (project memory), so check its own listing.
- Fender: not checked in this pass.
- Liutaio Mottola, a professional luthier, publishes free CAD drawings of instrument parts (2D), and asks hardware makers to publish theirs [snippet, src 31].
- Paid marketplaces (CGTrader, TurboSquid, Blender Market) sell Strat-style trem and whole-Strat models, some with STEP [snippet, src 32]. Their accuracy is unknown, and they cost money (ask Josh).
- Printables and Thingiverse: my search found no matching bridge there [snippet, src 32 search]. Print models are STL meshes.

**F3-19. Community models are approximate.** The one VS-100N-type listing with notes says "made with calipers" and is missing parts [snippet, src 28]. So:
- check any model against the maker's drawing (P36 reference: "Hardware models");
- use it as a visual and fit dummy only;
- never take route dimensions from it.

Route numbers come from the drawing or the measured part, through the parts gate (`playbooks/body/changes.md`, P11) [judgement, consistent with E3 §P5].

**F3-20. Fusion's own insert options.**
- **Insert > Insert a manufacturer part** opens a browser on "catalogs from over 400 certified manufacturers". You log in or register, choose the part, then send it "To Autodesk Fusion 360", where it arrives as a component [read, src 24].
  - The page doesn't name the provider, the formats, or any Personal restriction [read, src 24].
  - It is probably TraceParts [judgement].
  - I didn't search its catalogue for guitar makers (section 5).
- **Insert McMaster-Carr Component** uses McMaster-Carr's site as a standard-parts library [snippet, src 25]. Parts come in unlinked [E3·11]. It's good for screws, springs and washers, and it has no guitar hardware [judgement].
- TraceParts and 3D ContentCentral directly: not checked in this pass (section 5).

**F3-21. Formats, scale and bringing a model in.**
- **STEP:** a true solid that carries its units, so it arrives at the right scale [judgement].
  - Upload it to the Data Panel, then right-click it and choose "Insert Into Current Design" [snippet, src 27].
  - Then Break Link, so the guitar stays one document. Each upload is a hub document, against Personal's 10 editable documents [E3·11][E3·13][E3·15]; E3 §P5 gives the whole method.
  - Place it from layout points by script or with a joint, never by dragging [E3·3].
- **F3D:** a native Fusion file. It opens as its own document; insert it the same way [snippet, src 28].
- **STL or OBJ:** unitless. Opening or uploading one assumes centimetres, so a millimetre file comes in 10 times too big [snippet, src 26].
  - Use Insert > Insert Mesh and choose mm [snippet, src 26].
  - A mesh takes appearances, but it's faceted. Prefer STEP [judgement].

**F3-22. Public repo hygiene.**
- `.gitignore` already keeps `library/`, `research/downloads/`, `private/` and reference photos out of git. It has no rule for third-party models or texture photos [read, `.gitignore`].
- Third-party models usually carry the uploader's licence and shouldn't be redistributed [judgement].
- Proposed rules are in section 4.

### What each look means in Fusion terms

**F3-23. Quick versus rendered, for this guitar [judgement, from F3-5–F3-15].**

| Need | Tool | Cost |
|---|---|---|
| Colour, layout, which hardware colour suits which body | Viewport captures from fixed cameras, Shaded style | Seconds a look; free |
| Sheen: gloss against satin, chrome against black chrome | Local render, quality 75 (draft) to 100 (final) | Minutes each on the Mac; free |
| A view Josh can orbit himself | In-canvas render, which he runs in the Render workspace | Free |
| Turntable | 12–24 local renders on an orbit, joined outside Fusion | Free; slow |
| Cloud render, cloud turntable | Not on Personal; retired in US hubs January 2027 | Flex tokens; skip |

**F3-24. Mapping Josh's looks [judgement; starting points to tune by eye].**
- **Hardware:** start from library metals (chrome, gold, black or dark nickel).
  - Chrome: near-neutral light colour, roughness about 0.05.
  - Gold: warm yellow `metal_f0`, roughness about 0.05–0.1.
  - Black: dark colour, roughness 0.1 (black chrome) to 0.3 (powder-coat look).
- **Alder, natural or oiled:** a wood appearance whose `colorTexture` is a grain photo, ideally Josh's own blank under even light, shot square-on. Roughness about 0.5–0.6 for oil.
- **Solid colours:** a paint (opaque) appearance. Gloss about 0.05; satin about 0.3–0.45.
- **See-through colours and stains:** tint the grain photo outside Fusion, multiplying a colour over it. Use the tinted image as `colorTexture`. Don't use alpha, which makes the body itself translucent [read, src 8]. A burst is a tinted grain image with a radial darkening, or a decal (F3-10).
- **Roasted maple neck:** a maple appearance tinted toward caramel, or a photo of the roasted blank. Satin, about 0.35–0.5, if it gets oil or a satin finish (OPEN-03 lists Tru-Oil as best on the roasted neck).
- **Gloss against satin:** render the same look twice, with only `roughness` changed.

## 4. Playbook text, ready to paste

### Into `playbooks/fusion/inspection.md`, after P16

```markdown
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
```

### Into `.gitignore`

```gitignore
# Third-party CAD models and texture photos: local only (the repo is public)
projects/*/parts/models/**
!projects/*/parts/models/README.md
projects/*/design/finish/textures/**
!projects/*/design/finish/textures/README.md
```

### Into `playbooks/fusion/recovery.md`, the first-session tests table

```markdown
| T12 Appearance API | On Josh's build, do `Appearance.color`, `roughness` and `colorTexture` exist and set? Do face and occurrence overrides work? Is an appearance change a timeline feature, and does `readOnly` refuse it? [F3-11][F3-12] | Scratch body; copy a library appearance; set colour, roughness and a texture; assign to body, then one face; read back; count the timeline | P36 steps 2, 5, 7 |
| T13 Local render | Does `startLocalRender` write a PNG on the Mac under Personal? How long at 1600 × 1000, quality 75? Is the scene captured at queue time (two renders queued with different appearances)? [F3-6][F3-9] | Queue two renders with a colour change between them; check both files in a later call | P36 step 8 |
| T14 In-canvas across calls | Can one call `start` an advanced in-canvas render and a later call `saveImage` it? [F3-7][F3-15] | Start; wait; read `iterations`; save; stop | P36 step 9 |
| T15 Texture mapping | Does a grain `colorTexture` map sensibly on the carved top, and can its scale and rotation be set by script? [F3-12] | Apply a grid image as the texture; take a plan view and a raking view | P36 step 6 |
```

### Into `playbooks/INDEX.md`

```markdown
| "What would it look like in gold / sunburst / satin?", "compare finishes", "show me the hardware in black" | **P36** | `playbooks/fusion/inspection.md` |
```

Also add P36 to the registry in `playbooks/README.md`: "P36 | Visualise finish options | `playbooks/fusion/inspection.md`". The hardware-models block could sit under P11 in `playbooks/body/changes.md` instead. Its step 4 already holds the insert method, and inspection.md would stay shorter.

## 5. Open questions

1. **Local render on macOS under Personal:** does it run, how long does it take, and is there a resolution cap in the UI? One forum post reported a macOS local-render bug, date unclear. Test T13.
2. **Texture scale and projection by script:** `colorTexture` sets only the file. Scale, rotation and projection may sit in `appearanceProperties`, or may be UI-only (Texture Map Controls). Test T15.
3. **Configurations on Personal:** if Personal has them, each look could be a saved configuration instead of a script [F3-4].
4. **Decal API:** none found in this pass. If there isn't one, decals stay Josh's job (P4).
5. **`editImage` cost:** does the MCP image edit use Flex tokens, or work on Personal at all? Mood pictures only, in any case [F3-16].
6. **The GrabCAD "Wilkinson Tremolo VS-100" model:** author, accuracy and licence are unread (fetch blocked). Josh can open it in his browser. Check it against the drawing before use.
7. **Insert a manufacturer part:** is it TraceParts, and does any guitar-hardware maker appear in it? Is it available on Personal? TraceParts and 3D ContentCentral weren't searched directly.
8. **Fender and the side jack maker** weren't checked for models.
9. **For Josh:** which looks go in round one? The pick of the finish itself stays his (OPEN-03, D-091). This note only shows him the options.

## 6. Sources

1. Autodesk Fusion Help, "Rendering in the cloud and locally" (RND-RENDER-CLOUD-LOCAL). https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/RND-RENDER-CLOUD-LOCAL.htm [read]
2. Fusion API, RenderManager Object (introduced May 2023). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_RenderManager.htm [read]
3. Fusion API, Rendering Object (introduced May 2023). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Rendering.htm [read]
4. Fusion API, InCanvasRendering Object (introduced September 2023). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_InCanvasRendering.htm [read]
5. Fusion API, SceneSettings Object (introduced May 2023). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_SceneSettings.htm [read]
6. Fusion API, Rendering Sample. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/RenderSample_Sample.htm [read]
7. Fusion API, Appearance Object. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Appearance.htm [read]
8. Fusion API, Appearance.color Property (introduced July 2026). https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Appearance_color.htm [read]
9. Fusion API, Material API Sample. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/MaterialSample_Sample.htm [read]
10. Fusion API, Appearances.addByCopy Method. https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_Appearances_addByCopy.htm [snippet]
11. Fusion API pages at other URLs: `RenderManager.htm`, `Appearance_color.htm`, `Appearance_colorTexture.htm` [blocked: 404]. The same members are listed on sources 2 and 7.
12. Autodesk Community, Fusion API forum: "Set body appearance" (https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/set-body-appearance/m-p/9768270); "Fusion 360 API editing materials programmatically" (https://forums.autodesk.com/t5/api-and-scripts/fusion-360-api-editing-materials-programmatically/m-p/6950919); "Download an appearance programmatically" (https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/download-an-appearance-programmatically/m-p/10847346) [snippet]
13. Autodesk Community, "Local Render through API". https://forums.autodesk.com/t5/fusion-api-and-scripts-forum/local-render-through-api/m-p/9658625 [snippet]. The macOS local-render bug report came from the same search; the thread wasn't pinned down.
14. Autodesk, "Fusion for personal use". https://www.autodesk.com/products/fusion-360/personal [blocked 403; snippet]
15. Autodesk Support, "Fusion 360 Free License Changes". https://autodesk.com/support/technical/article/Fusion-360-Free-License-Changes [blocked 403; snippet]
16. Autodesk Fusion blog, "Fusion for Personal Use vs Autodesk Fusion". https://www.autodesk.com/products/fusion-360/blog/fusion-for-personal-use-vs-autodesk-fusion/ [snippet; conflicts with 14]
17. Hackaday, "Autodesk Announces Major Changes To Fusion 360 Personal Use License Terms", 16 Sep 2020. https://hackaday.com/2020/09/16/autodesk-announces-major-changes-to-fusion-360-personal-use-license-terms/ [snippet]
18. Vagon blog, "Fusion 360 pricing". https://vagon.io/blog/fusion-360-pricing [snippet]
19. Autodesk Fusion Help, "Add a decal" (https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INS-DECAL.htm; Render version https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-390648E9-6F4D-40BF-AB5C-1E623841E9BE.htm) and "Decal reference" [snippet]
20. Autodesk Community, "Decal to an curved screen". https://forums.autodesk.com/t5/fusion-support-forum/decal-to-an-curved-screen/m-p/8314760 [snippet]
21. Autodesk Fusion Help, "Modify the appearance of the design". https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-118C6889-FCB5-4BC4-A6AD-A2AC1EB62660.htm [read]
22. Autodesk Fusion Help, the Appearance command (https://help.autodesk.com/view/fusion360/ENU/?contextId=MODEL-APPEARANCE-CMD) and "Physical materials and appearances" (https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-55EC2C42-60E1-48C7-B802-D2AA7AB6F0CB.htm) [snippet]
23. Autodesk Fusion Help, "Configure appearances". https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-APPEARANCE.htm [snippet: title and existence only]
24. Autodesk Fusion Help, "Insert manufacturer parts". https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-5A946771-D1A7-4817-A43E-2869EFFC1FA5.htm [read]
25. Autodesk Support, "How to insert a standard part into a Fusion design from McMaster-Carr". https://autodesk.com/de/support/technical/article/How-to-insert-a-standard-part-into-a-Fusion-360-design [snippet]
26. Autodesk Support, "Imported STL file into Fusion is 10x larger than original" (https://help.autodesk.com/view/fusion360/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FImported-STL-file-into-Fusion-360-is-10x-larger-than-original.html) and "How to insert a mesh body into Fusion"; Autodesk Community, "Mesh Import Scales Up 10x" (https://forums.autodesk.com/t5/fusion-support-forum/mesh-import-scales-up-10x/td-p/9219082) [snippet]
27. Autodesk Support, "Is it possible to insert a STEP directly into a design without creating a separate file in Fusion?" (https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Is-it-possible-to-insert-a-STEP-directly-into-a-design-without-creating-a-separate-file-in-Fusion.html); Autodesk Community, "How to import/place an .stp file" (https://forums.autodesk.com/t5/fusion-design-validate-document/how-to-import-place-an-stp-file/td-p/4808707) [snippet]
28. GrabCAD, from search snippets: https://grabcad.com/cz.alex-1/likes ("Wilkinson Tremolo VS-100"); https://print.grabcad.com/tvguitar-1/models (unofficial Gotoh Wilkinson vintage trem); https://grabcad.com/antonio.loffredo-1/likes ("Wilkinson Bridge", F3D); https://grabcad.com/andrew.m-37/likes (Gotoh 1996T) [snippet; fetch blocked 403]. VS-100N numbers from Thomann, https://www.thomannmusic.com/wilkinsongotoh_vs100n_ch_tremolo.htm [snippet]
29. CTS 450G product page (https://www.ctscorp.com/Product-Series/450G.htm); SnapMagic Switchcraft part pages (for example https://www.snapeda.com/parts/L712RA/SWITCHCRAFT/view-part/); RS and Findchips listings for the Switchcraft 151 [snippet]
30. Seymour Duncan, Custom P90 (https://www.seymourduncan.com/single-product/custom-p90); TurboSquid, Seymour Duncan Invader model (https://www.turbosquid.com/de/3d-models/guitar-pickup-seymour-duncan-3d-model/1133119); Printables, "Gibson P90 insert" (https://printables.com/model/186939-gibson-p90-insert) [snippet]
31. Liutaio Mottola, "CAD Drawings of Stringed Instrument Parts". https://liutaiomottola.com/components.htm [snippet]
32. CGTrader, "1962 Fender Stratocaster" (STEP) and "tremolo floating system guitar bridge"; Blender Market, "S-Type Electric Guitar Tremolo Bridge" [snippet]. The Printables and Thingiverse search returned no matching bridge.
33. Internal: `research/A0-fusion-mcp-tools-list.md`: the tool list as served on 12 Dec 2026 (the `licensing` query and `flexTokens`, screenshot limits, `editImage`, the update tool's undo and redo) [read]
34. Internal: `research/A2-fusion-api-patterns.md` (sources 32 and 33, cameras and `saveAsImageFile`); `research/E3-cad-practice.md` (§P5, sources 3, 11, 13 and 15: vendor models, Break Link, the document limit); `research/F2-bridge-sourcing-us.md` (F2-2, VS-100N finishes and drawing); `<project>/decisions/` (D-062, D-091, D-093, OPEN-03); `.gitignore` [read]
