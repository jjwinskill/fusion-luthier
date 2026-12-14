"""save_version.py: P31 steps 2-3 and the archive in step 5. Only on Josh's say-so [D-008].
Checks the document guard and that Fusion is online, recomputes, refuses a timeline with errors or warnings, saves
with DESCRIPTION (every save is a numbered version on Personal, so this is the checkpoint [tested 2026-12-13, A3]),
then exports a Fusion archive (.f3d, git-ignored) to <project>/fusion/state/versions/<M##>/.
Set DESCRIPTION ("M<nn> <stage>: <one line>", D-019) before each run. Standalone (MCP or Scripts and Add-ins)."""
import adsk.core, adsk.fusion, json, os, datetime

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
DESCRIPTION = "<M##> <stage>: <one line>"
H = adsk.fusion.FeatureHealthStates

def features(tl):
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    if not doc.isSaved or doc.dataFile.name != DOC_NAME: raise RuntimeError(f"wrong document {doc.name!r}")
    tag = DESCRIPTION.split()[0]
    if not (tag.startswith("M") and tag[1:].isdigit()): raise RuntimeError("set DESCRIPTION to 'M<nn> <stage>: ...'")
    if app.isOffLine: raise RuntimeError("Fusion is offline: it can't save to the cloud (P30)")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError("timeline rolled back: move the marker to the end first")
    design.computeAll()
    bad = [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
           if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]
    if bad: raise RuntimeError(f"not saving a broken model (P31 step 2): {bad}")
    was = doc.dataFile.versionNumber
    if not doc.save(DESCRIPTION): raise RuntimeError("save returned False")
    folder = os.path.join(PROJECT, "fusion", "state", "versions", tag)
    os.makedirs(folder, exist_ok=True)
    f3d = os.path.join(folder, f"{DOC_NAME}_{tag}_{datetime.date.today().isoformat()}.f3d")
    em = design.exportManager
    em.execute(em.createFusionArchiveExportOptions(f3d))
    print(json.dumps({"saved": DESCRIPTION, "version_before": was, "modified": doc.isModified,
                      "f3d": f3d.split("/fusion/")[-1], "f3d_bytes": os.path.getsize(f3d)}))
