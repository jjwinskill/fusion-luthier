"""reset_from.py: delete a built stage and everything after it, so the stage scripts can rebuild them (P34).
Refuses unless the design is saved with nothing unsaved, so the deleted features are still in the last version (P31's
"go back" can restore them). Deletes from the end of the timeline back to the group named FROM, contents included.
Only for script-built stages: never past anything Josh made by hand (a Form, a sketch he drew), which the scripts can't
rebuild. Set FROM before each run. Standalone (MCP or Scripts and Add-ins). Added 14 Dec 2026 for D-104."""
import adsk.core, adsk.fusion, json

DOC_NAME = "offset-fly"
FROM = "<group name>"                           # e.g. "s04 layout": that group and everything after it
HAND_MADE = (adsk.fusion.FormFeature.classType(),)   # refuse to delete these
SAME_AS_SAVED = False   # True only after a state report matched the last version's snapshot in everything but
                        # "modified" (a rolled-back script leaves the flag set though nothing changed) [A3, 14 Dec]

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}")
    if doc.isModified and not SAME_AS_SAVED: raise RuntimeError("unsaved changes: save first (with Josh's OK), so the deleted stages stay in a version")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back")
    idx = next((i for i in range(tl.count) if tl.item(i).isGroup and tl.item(i).name == FROM), None)
    if idx is None: raise RuntimeError(f"no timeline group named {FROM!r}")
    gone = []
    for i in range(tl.count - 1, idx - 1, -1):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            kids = [g.item(j) for j in range(g.count)]
            if any(k.entity is not None and k.entity.objectType in HAND_MADE for k in kids):
                raise RuntimeError(f"group {g.name!r} holds hand-made work: stop")
            gone.append({"group": g.name, "items": [k.name for k in kids]})
            if not g.deleteMe(True): raise RuntimeError(f"could not delete group {g.name!r}")
        else:
            if it.entity is not None and it.entity.objectType in HAND_MADE: raise RuntimeError(f"{it.name!r} is hand-made: stop")
            gone.append({"feature": it.name})
            if not it.entity.deleteMe(): raise RuntimeError(f"could not delete {it.name!r}")
    print(json.dumps({"deleted": gone, "timeline_now": tl.count,
                      "sketches_left": [s.name for s in design.rootComponent.sketches],
                      "bodies_left": [(c.name, b.name) for c in design.allComponents for b in c.bRepBodies]}))
