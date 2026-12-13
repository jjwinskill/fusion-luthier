"""Read-only state report for the open Fusion design: the state check in playbooks/fusion/working-loop.md.
Run from the repo root: python3 fusion/lib/fusion_mcp.py script fusion/checks/state_report.py --readonly"""
import adsk.core, adsk.fusion
def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    print("doc:", doc.name, "saved:", doc.isSaved, "modified:", doc.isModified)
    d = adsk.fusion.Design.cast(app.activeProduct)
    print("designType:", d.designType, "(1 = parametric)")
    print("units:", d.unitsManager.defaultLengthUnits)
    tl = d.timeline
    print("timeline:", tl.count, "items, marker at", tl.markerPosition)
    for i in range(tl.count):
        it = tl.item(i)
        e = it.entity
        print(f"  {i:2d} {it.name!r:60} {type(e).__name__ if e else '-':28} health={it.healthState} suppressed={it.isSuppressed} group={it.isGroup}")
    r = d.rootComponent
    print("bodies:", [(b.name, b.isSolid, b.isVisible) for b in r.bRepBodies])
    print("sketches:", [(s.name, s.isVisible) for s in r.sketches])
    print("planes:", [p.name for p in r.constructionPlanes])
    print("user parameters:", [(p.name, p.expression) for p in d.userParameters])
    print("occurrences:", r.occurrences.count)
