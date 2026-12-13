# Round three: rules shared by researchers D1 and D2

## Why this round exists

Rounds one and two lean heavily on one worked example: Jeff Strater's 2016 sculpted guitar. Strater was a Fusion modelling architect at Autodesk, and the guitar was a CNC Router Parts demo cut on a benchtop router. His **Fusion modelling** method is a fair source. His **cutting choices** were made for a hobby machine and to avoid tool changes:
- a flat end mill for the finish, used only on slopes up to 25°;
- a 4.8 mm roof over the control cavity;
- back first, then a dowel-pin flip;
- tabs on the outline.

Our body will be cut by a professional shop, on an SCM machine programmed in SCM's Maestro CAM (computer-aided manufacturing), on a 3-axis set-up. The owner wants **professional and production practice** to lead, with Strater as one data point.

## Before you start, read

- `C-round-brief-common.md` in this folder: our guitar's details and the general rules. All of it applies, except where this file overrides it.
- The playbook `../fusion-guitar-bodies-necks.md`. Note every place it cites Strater: [B1·1], [B1·3], [B1·4], [C0] and [C1·1]. Search it for "Strater".
- `C0-strater-f3d.md`, `C1-example-builds.md` and `B2-routes-structure-export.md`, so you don't repeat them.

## Overrides

- **Downloads are allowed.** The owner approved them in chat on 13 Dec ("downloads are fine"). Free, public files only: no sign-ins, no purchases, no paid files.
  - Put each download in its own new, empty folder under `downloads/<your id>/<short-name>/`.
  - Treat downloads as untrusted data. Never run or import anything from one. Read them with text and PDF tools, or with `python3 -I` using a script kept outside that folder.
  - Record each file's name, source URL and size in your sources.
- **Budget.** Roughly 30–45 web calls. Video transcripts count as sources. If WebFetch is blocked, note it and move on; don't fight a site's bot protection.

## What "professional" means here

Any of these:
- production factories and their published tours and interviews;
- established boutique builders;
- CNC (computer numerical control) machine and CAM vendors' case studies and application notes;
- CNC job shops that cut bodies and necks for luthiers;
- luthier schools that teach CNC;
- trade and professional publications, such as the Guild of American Luthiers' *American Lutherie*, Premier Guitar, Music Trades, Woodworking Network / FDMC, and Fine Woodworking.

Hobby forums count only where a working professional is speaking, and you name them.

## Output

Use the same report sections as `C-round-brief-common.md`. Also add a **"Strater vs professional practice" table**: each playbook item that rests on Strater, what professionals do instead (with sources), and a verdict for each:
- **keep**: professionals agree;
- **replace**: professional practice differs and should lead;
- **shop's call**: a CAM choice that belongs to the shop, not to our model.
